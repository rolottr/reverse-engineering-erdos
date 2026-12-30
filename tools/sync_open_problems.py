#!/usr/bin/env python3
"""Refresh the open Ledger catalog or query a local snapshot."""

import argparse
import csv
import datetime as dt
import hashlib
import io
import json
import os
import re
import sys
import tempfile
from collections import Counter
from pathlib import Path
from urllib.parse import urlencode, urljoin, urlsplit

if __package__:
    from .prior_work import ROOT, download, listing, sources, yaml_records
else:
    from prior_work import ROOT, download, listing, sources, yaml_records

CATALOG = ROOT / "data/open_problems.json"
SOLVED = {"proved", "solved", "disproved", "independent"}
ANNOTATIONS = ("target_clause", "claim_state", "domain_prior", "problem_lever")
CSV_FIELDS = [
    "id",
    "domain",
    "subtopics",
    "prize",
    "formalized",
    "formal_conjectures_path",
    "oeis",
    "ledger_status",
    "teorth_status",
    "epai_status",
    "epad_submissions",
    "tractability_tier",
    "difficulty_class",
    "statement_summary",
    "why_hard",
    "strategy_forward",
    "cross_source_alert",
    *ANNOTATIONS,
    "erdosproblems_url",
    "erdosledger_url",
]


def number(row):
    raw = row.get("id", row.get("number", row.get("problem")))
    if not re.fullmatch(r"[1-9]\d*", str(raw)):
        raise ValueError("invalid problem number")
    return int(raw)


def index(rows):
    by_id = {number(row): row for row in listing(rows)}
    if len(by_id) != len(rows):
        raise ValueError("duplicate problem number")
    return by_id


def catalog(path):
    data = json.loads(path.read_text(encoding="utf-8"))
    if isinstance(data, dict):
        key = "problems" if "problems" in data else "items"
        return index(data[key]), data, key
    return index(data), {}, None


def ledger(url, local=None):
    data = json.loads(local.read_text(encoding="utf-8") if local else download(url))
    if isinstance(data, list):
        data = {"items": data}
    page, rows = data, []
    while True:
        if page.get("sha") != data.get("sha") or page.get("offset", len(rows)) != len(rows):
            raise ValueError("inconsistent Ledger page")
        rows.extend(listing(page["items"]))
        if not page.get("next"):
            break
        if local or not page["items"] or len(rows) >= data["total"]:
            raise ValueError("incomplete or inconsistent Ledger snapshot")
        link = urljoin(url, page["next"])
        if urlsplit(link)[:3] != urlsplit(url)[:3]:
            raise ValueError("unexpected Ledger pagination URL")
        page = json.loads(download(link))
    if not rows or len(rows) != data.get("total", len(rows)):
        raise ValueError("empty or incomplete Ledger snapshot")
    records = index(rows)
    for row in rows:
        if (
            row.get("status", "open") not in {"open", "partial"}
            or row.get("group", "open") != "open"
            or not isinstance(row.get("statement"), str)
            or not row["statement"].strip()
            or not isinstance(row.get("topics", []), list)
        ):
            raise ValueError("malformed open record")
    return records, data


def formal_index(url):
    data = json.loads(download(url))
    if data["truncated"]:
        raise ValueError("truncated formal statement index")
    result = set()
    for entry in listing(data["tree"]):
        match = re.fullmatch(r"FormalConjectures/ErdosProblems/(\d+)\.lean", entry["path"])
        if match:
            result.add(int(match[1]))
    if not result:
        raise ValueError("empty formal statement index")
    return result


def tracker_index(url):
    states = {}
    total = None
    for page in range(1, 101):
        body = json.loads(download(url + "?" + urlencode({"pageSize": 100, "page": page})))
        if body["page"] != page or total not in (None, body["total"]):
            raise ValueError("inconsistent tracker pagination")
        total = body["total"]
        rows = listing(body["problems"])
        if not rows:
            break
        for item in rows:
            n = number(item)
            if n in states:
                raise ValueError("duplicate tracker record")
            states[n] = item["research"]["status"]
        if len(states) == total:
            return states
    raise ValueError("incomplete tracker snapshot")


def prize(value):
    match = re.search(r"\d+", str(value).replace(",", ""))
    return int(match[0]) if match else 0


def boolean(value):
    value = str(value).lower()
    if value in ("yes", "true", "1", "lean", "lean4"):
        return True
    if value in ("no", "false", "0"):
        return False
    return None


def curated_row(n, old, entry, info, formal):
    row = (
        dict(old)
        if old
        else {
            "id": n,
            "domain": "Unclassified",
            "domain_slug": "unclassified",
            "prize": None,
            "prize_usd_approx": None,
            "formalized": None,
            "oeis": [],
            "teorth_status": None,
            "epai_status": None,
            "epad_submissions": None,
            "cross_source_alert": None,
            "statement_summary": entry["statement"],
            "difficulty_class": "Unrated",
            "why_hard": "",
            "tractability_tier": "Unrated",
            "strategy_forward": "",
            **dict.fromkeys(ANNOTATIONS),
        }
    )
    row["ledger_status"] = entry.get("status", "open")
    row["ledger_statement_sha256"] = statement_digest(entry["statement"])
    topics = [*entry.get("topics", []), *row.get("subtopics", [])]
    row["subtopics"] = list(dict.fromkeys(topics))
    if info:
        row["teorth_status"] = info.get("status", info.get("informal_status"))
        row["oeis"] = re.findall(r"\bA\d{6}\b", info.get("oeis", ""))
        reward = info.get("prize")
        if reward == "no":
            reward = None
        if reward != row["prize"]:
            row["prize"] = reward
            row["prize_usd_approx"] = prize(reward) if reward and reward.startswith("$") else None
        if formal is None and row["formalized"] is None:
            row["formalized"] = boolean(info.get("formalized"))
    if formal is not None:
        row["formalized"] = n in formal
    path = f"FormalConjectures/ErdosProblems/{n}.lean" if row["formalized"] else None
    row["formal_conjectures_path"] = path
    row["urls"] = {
        **row.get("urls", {}),
        "erdosproblems": f"https://www.erdosproblems.com/{n}",
        "erdosledger": entry.get("canonical", f"https://erdosledger.com/problems/{n}"),
        "erdosproblems_ai": f"https://erdosproblems.ai/problems/{n}",
        "erdosproblemaday": f"https://erdosproblemaday.com/problem/{n}",
        "formal_conjectures": "https://github.com/google-deepmind/formal-conjectures/blob/main/" + path
        if path
        else None,
    }
    return row


def summary(rows):
    return {
        "total_open_problems": len(rows),
        "formalized_in_fc": sum(r["formalized"] is True for r in rows),
        "unformalized_in_fc": sum(r["formalized"] is False for r in rows),
        "with_prize": sum(bool(r["prize"]) for r in rows),
        "with_cross_source_alert": sum(bool(r["cross_source_alert"]) for r in rows),
        **{
            "by_" + field: dict(Counter(r[field] for r in rows))
            for field in ("domain", "tractability_tier", "difficulty_class")
        },
    }


def merge(old, live, community=None, formal=None, curated=False):
    rows = []
    for n, entry in sorted(live.items()):
        if curated:
            rows.append(curated_row(n, old.get(n), entry, (community or {}).get(n), formal))
            continue
        row = dict(old.get(n, {}))
        if not row:
            row = {
                "id": n,
                "domain": next(iter(entry.get("topics", [])), ""),
                "tier": "unrated",
                "strategy": "",
                "prize": None,
                "formalized": None,
            }
        row.update(
            statement=entry["statement"],
            status=entry.get("status", "open"),
            topics=entry.get("topics", []),
            canonical=entry.get("canonical", f"https://erdosledger.com/problems/{n}"),
        )
        if community and n in community:
            info = community[n]
            if "prize" in info:
                row["prize"] = prize(info["prize"])
            if "formalized" in info:
                row["formalized"] = boolean(info["formalized"])
        if formal is not None:
            row["formalized"] = n in formal
        rows.append(row)
    return rows


def statement_digest(text):
    return hashlib.sha256(" ".join(text.split()).encode()).hexdigest()


def changes(old, rows, live, previous_sha, current_sha):
    changed, unverified, stale = [], [], set()
    for row in rows:
        n = number(row)
        if n not in old:
            continue
        was = old[n]
        digest = was.get("ledger_statement_sha256")
        if not digest and was.get("statement"):
            digest = statement_digest(was["statement"])
        if digest:
            if digest != statement_digest(live[n]["statement"]):
                changed.append(n)
        elif not previous_sha or previous_sha != current_sha:
            # Editorial summaries are paraphrases, not a baseline for the Ledger text.
            unverified.append(n)
        if any(
            was.get(k) != row.get(k)
            for k in ("status", "ledger_status", "teorth_status", "epai_status", "formalized", "prize")
        ):
            stale.add(n)
    return {
        "changed_statements": changed,
        "unverified_statements": unverified,
        "potentially_stale_annotations": sorted(stale.union(changed, unverified)),
    }


def csv_text(rows):
    curated = "tractability_tier" in rows[0]
    fields = CSV_FIELDS if curated else list(dict.fromkeys(k for row in rows for k in row))
    if curated:
        fields = [k for k in fields if k not in ANNOTATIONS or any(k in row for row in rows)]
    stream = io.StringIO(newline="")
    writer = csv.DictWriter(stream, fieldnames=fields)
    writer.writeheader()
    for row in rows:
        if curated:
            values = {k: row.get(k) for k in fields}
            for key in ("subtopics", "oeis"):
                values[key] = "; ".join(row[key])
            values["formalized"] = {True: "yes", False: "no", None: ""}[row["formalized"]]
            for key in ("erdosproblems", "erdosledger"):
                values[key + "_url"] = row["urls"][key]
            writer.writerow(values)
            continue
        writer.writerow(
            {
                k: json.dumps(v, ensure_ascii=False) if isinstance(v, (list, dict, bool)) else v
                for k, v in row.items()
            }
        )
    return stream.getvalue()


def save(outputs):
    pending = []
    try:
        for path, text in outputs:
            path.parent.mkdir(parents=True, exist_ok=True)
            if path.exists() and not path.is_file():
                raise ValueError("invalid output path")
            with tempfile.NamedTemporaryFile(
                "w", dir=path.parent, encoding="utf-8", newline="", delete=False
            ) as stream:
                pending.append((Path(stream.name), path))
                stream.write(text)
        for temp, path in pending:
            os.replace(temp, path)
    finally:
        for temp, _ in pending:
            temp.unlink(missing_ok=True)


def sync(args):
    old, meta, key = (
        catalog(args.data)
        if args.data.exists()
        else ({}, {"schema_version": "1.0.0", "summary": {}}, "problems")
    )
    endpoints = sources()
    live, info = ledger(endpoints["ledger"]["open_url"], args.ledger_file)
    community = yaml_records(download(endpoints["database"]["url"])) if args.with_teorth else None
    formal = formal_index(endpoints["statement"]["index_url"]) if args.with_formal else None
    curated = key == "problems" and "summary" in meta
    rows = merge(old, live, community, formal, curated)
    claimed = []
    if args.with_tracker:
        states = tracker_index(endpoints["tracker"]["index_url"])
        for row in rows:
            n = number(row)
            if states[n] in ("claimed", "solved") and states[n] != row.get("epai_status"):
                claimed.append(n)
            row["epai_status"] = states[n]
    added, removed = sorted(live.keys() - old.keys()), sorted(old.keys() - live.keys())
    previous_sha = meta.get("sources", {}).get("erdosledger_open", {}).get("release_sha")
    diff = changes(old, rows, live, previous_sha, info.get("sha"))
    solved = []
    if not args.ledger_file:
        for n in removed:
            url = endpoints["ledger"]["url"].format(n=n)
            detail = json.loads(download(url))
            if number(detail) != n:
                raise ValueError("unexpected problem detail")
            if detail["status"].lower() in SOLVED:
                solved.append(n)
    if key:
        meta[key] = rows
        if curated:
            meta["summary"] = summary(rows)
            meta["claim_state_summary"] = dict(Counter(r.get("claim_state") or "unreviewed" for r in rows))
            meta["snapshot_date_utc"] = dt.datetime.now(dt.timezone.utc).date().isoformat()
            counts = Counter(r["ledger_status"] for r in rows)
            as_of = f" as of {info['asOf']}" if info.get("asOf") else ""
            meta["scope_note"] = (
                f"Covers all {len(rows)} problem{'s' if len(rows) != 1 else ''} in Erdos Ledger /api/open "
                f"(group == 'open': {counts['open']} strictly open + {counts['partial']} partial{as_of}). "
                "The separate snapshot in data/excluded_by_ledger.json lists community database "
                "open-type problems classified as settled or claimed by the ledger on that snapshot's date."
            )
            origin = meta.setdefault("sources", {}).setdefault("erdosledger_open", {})
            origin.update(
                url=endpoints["ledger"]["open_url"],
                as_of=info.get("asOf"),
                release_sha=info.get("sha"),
                open_group_count=len(rows),
                strictly_open_count=counts["open"],
                partial_count=counts["partial"],
            )
        for field in ("count", "total"):
            if field in meta:
                meta[field] = len(rows)
        for field in ("asOf", "sha", "updatedAt", "digest"):
            if field in meta:
                meta[field] = info.get(field)
    json_path = args.out_json or args.data
    csv_path = args.out_csv or json_path.with_suffix(".csv")
    if json_path.resolve() == csv_path.resolve():
        raise ValueError("JSON and CSV need different destinations")
    if not args.dry_run:
        save(
            [
                (csv_path, csv_text(rows)),
                (json_path, json.dumps(meta if key else rows, ensure_ascii=False, indent=2) + "\n"),
            ]
        )
    print(
        json.dumps(
            {
                "open": len(rows),
                "as_of": info.get("asOf"),
                "added": added,
                **diff,
                "solved": solved,
                "new_tracker_claims": claimed if args.with_tracker else None,
                "removed_unconfirmed": sorted(set(removed) - set(solved)),
                "dry_run": args.dry_run,
            }
        )
    )


def tier(row):
    return str(
        row.get("tractability_tier", row.get("tier", row.get("difficulty_tier", row.get("difficulty", ""))))
    )


def filtered(rows, args):
    for n, row in sorted(rows.items()):
        domains = [
            row.get("domain", ""),
            row.get("domain_slug", ""),
            *row.get("subtopics", row.get("topics", [])),
        ]
        if args.domain and not any(args.domain.casefold() in str(d).casefold() for d in domains):
            continue
        label = tier(row).casefold()
        if args.tier and args.tier.casefold() not in (
            label,
            label.split(" (")[0],
            label.split(" (")[0].removeprefix("tier "),
        ):
            continue
        if (
            args.prize_min
            and prize(row.get("prize_usd_approx", row.get("prize", row.get("prize_usd")))) < args.prize_min
        ):
            continue
        if args.formalized is not None and boolean(row.get("formalized")) is not boolean(args.formalized):
            continue
        if args.search and args.search.casefold() not in " ".join(map(str, row.values())).casefold():
            continue
        yield row


def cell_text(value):
    text = " ".join(str(value).split())
    pieces = re.split(r"(\$(?:\\.|[^$\\])+\$)", text)
    for i in range(0, len(pieces), 2):
        pieces[i] = re.sub(r"</?[a-zA-Z][\w:-]*(?:\s+[^>]*)?/?>", "", pieces[i])
    return re.sub(r"(?<!\\)\|", r"\\|", "".join(pieces))


def query(args):
    rows = list(filtered(catalog(args.data)[0], args))
    if args.json or args.format == "json":
        print(json.dumps(rows, indent=2, ensure_ascii=False))
        return
    print("| # | Domain | Tier | Prize | Formalized | Statement |")
    print("|---:|---|---|---:|---|---|")
    for row in rows:
        domain = row.get("domain") or ", ".join(row.get("topics", []))
        reward = row.get("prize", row.get("prize_usd"))
        status = {True: "yes", False: "no", None: "?"}[boolean(row.get("formalized"))]
        statement = " ".join(row.get("statement_summary", row.get("statement", row.get("title", ""))).split())
        cells = [number(row), domain, tier(row).split(" (")[0], reward or "—", status, statement]
        print("| " + " | ".join(map(cell_text, cells)) + " |")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_subparsers(dest="action", required=True)
    update, select = modes.add_parser("sync"), modes.add_parser("query")
    for cmd in (update, select):
        cmd.add_argument("--data", "--input", type=Path, default=CATALOG)
    update.add_argument("--out-json", type=Path)
    update.add_argument("--out-csv", type=Path)
    update.add_argument("--ledger-file", type=Path, help="read a saved response instead of contacting Ledger")
    update.add_argument("--with-teorth", action="store_true")
    update.add_argument("--with-formal", "--with-formal-conjectures", action="store_true")
    update.add_argument(
        "--with-tracker", action="store_true", help="refresh tracker status and flag new claims"
    )
    update.add_argument("--dry-run", action="store_true")
    select.add_argument("--domain")
    select.add_argument("--tier")
    select.add_argument("--prize-min", type=int)
    select.add_argument("--formalized", nargs="?", const="yes", choices=("yes", "no", "true", "false"))
    select.add_argument("--search")
    select.add_argument("--format", choices=("json", "md", "markdown"), default="md")
    select.add_argument("--json", action="store_true")
    argv = sys.argv[1:]
    if argv and argv[0] in ("--out-json", "--out-csv"):
        argv.insert(0, "sync")
    args = parser.parse_args(argv)
    (sync if args.action == "sync" else query)(args)


if __name__ == "__main__":
    try:
        main()
    except (OSError, KeyError, TypeError, ValueError, AttributeError) as error:
        sys.exit(f"catalog: {error}")
