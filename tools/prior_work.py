#!/usr/bin/env python3
"""Check twenty public sources for a numbered problem. Hits need independent reading."""

import argparse
import datetime as dt
import email.utils
import gzip
import html
import http.client
import json
import math
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "data/sources.json"
FIXTURES = ROOT / "tests/fixtures/prior_work.json"
GITHUB = "https://api.github.com/"
PAGE_SIZE = 100
MAX_PAGES = 10
MAX_FILES_CHECKS = 60
MAX_REGISTRY_PAGES = 250
_next_request = {}
_warned = False


def pace(url):
    parts = urllib.parse.urlsplit(url)
    host = parts.hostname
    interval = 3.0 if host in ("erdosproblems.com", "www.erdosproblems.com", "export.arxiv.org") else 1.0
    limits = {host: interval}
    if host == "api.github.com" and parts.path == "/search/code":
        limits["github-code"] = 6.1
    delay = max(_next_request.get(key, 0) for key in limits) - time.monotonic()
    if delay > 60:
        raise ValueError(f"{host} requested a longer cooldown, retry later")
    if delay > 0:
        time.sleep(delay)
    now = time.monotonic()
    for key, seconds in limits.items():
        _next_request[key] = now + seconds


def retry_delay(value):
    if value and value.isdecimal():
        return int(value)
    if value:
        try:
            return max(0, email.utils.parsedate_to_datetime(value).timestamp() - time.time())
        except (ValueError, TypeError, OverflowError):
            pass
    return 5


def sources():
    data = json.loads(MANIFEST.read_text(encoding="utf-8"))
    index = {entry["id"]: entry for entry in data["sources"]}
    if data["schema_version"] != 1 or len(data["sources"]) != 20 or set(index) != set(HANDLERS):
        raise ValueError("unexpected source manifest")
    return index


def download(url, timeout=15):
    global _warned
    request = urllib.request.Request(url, headers={"User-Agent": "erdos-research-toolkit/1.0"})
    if url.startswith(GITHUB):
        request.add_header("Accept", "application/vnd.github.text-match+json")
        token = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
        if token:
            request.add_unredirected_header("Authorization", "Bearer " + token)
        elif not _warned:
            print(
                "Warning: GH_TOKEN/GITHUB_TOKEN unset. GitHub code search requires authentication "
                "and anonymous API rate limits apply.",
                file=sys.stderr,
            )
            _warned = True
    for attempt in range(2):
        pace(url)
        try:
            with urllib.request.urlopen(request, timeout=timeout) as response:
                stream = (
                    gzip.GzipFile(fileobj=response)
                    if response.headers.get("Content-Encoding") == "gzip"
                    else response
                )
                raw = stream.read(32 * 1024 * 1024 + 1)
                if len(raw) > 32 * 1024 * 1024:
                    raise ValueError("response too large")
                return raw.decode("utf-8-sig")
        except urllib.error.HTTPError as error:
            if error.code not in (408, 429, 500, 502, 503, 504):
                raise
            delay = retry_delay((error.headers or {}).get("Retry-After"))
            host = urllib.parse.urlsplit(url).hostname
            _next_request[host] = max(_next_request[host], time.monotonic() + delay)
            if attempt or delay > 60:
                raise


def query(url, **params):
    return url + "?" + urllib.parse.urlencode(params)


def listing(items):
    if not isinstance(items, list) or not all(isinstance(item, dict) for item in items):
        raise ValueError("expected a list of objects")
    return items


def plain(markup):
    text = re.sub(r"<(style|script)\b.*?</\1>", "", markup, flags=re.DOTALL | re.IGNORECASE)
    return " ".join(html.unescape(re.sub(r"<[^>]*>", " ", text)).split())


def yaml_records(text):
    """Extract the numbered subset of the community database. Never execute YAML tags."""
    entries = re.split(r"(?m)^- number:\s*['\"]?(\d+)['\"]?[ \t]*$", text)
    if len(entries) < 3:
        raise ValueError("missing YAML problem entries")
    records = {}
    for number, body in zip(entries[1::2], entries[2::2]):
        record = {}
        for match in re.finditer(r"(?m)^  (\w+):[ \t]*([^\n]*)(?:\n    state: ([^\n]*))?", body):
            key, value, state = match.groups()
            record[key] = (state or value).strip().strip("\"'")
        if int(number) in records:
            raise ValueError("duplicate YAML problem")
        records[int(number)] = record
    return records


class Search:
    def __init__(self, number, title="", oeis=(), fixtures=None, timeout=15, skip_problem_page=False):
        self.n = number
        self.title = title
        self.oeis = set(oeis)
        self.fixtures = fixtures
        self.timeout = timeout
        self.skip_problem_page = skip_problem_page
        self.pattern = re.compile(
            rf"(?i)(?<!\w)erd[oő]s(?:problems?\.com/|[\s_./#:-]*(?:problems?[\s_./#:-]*)?){number}(?!\d)"
        )

    def get(self, url, optional=False):
        if self.fixtures is not None:
            if not self.replies:
                raise ValueError("missing fixture reply")
            body = self.replies.pop(0)
            if body is None and optional:
                return None
            return body if isinstance(body, str) else json.dumps(body)
        try:
            return download(url, self.timeout)
        except urllib.error.HTTPError as error:
            if optional and error.code == 404:
                return None
            raise

    def json(self, url):
        return json.loads(self.get(url))

    def mentions(self, text):
        if self.pattern.search(text) or (self.title and self.title.casefold() in text.casefold()):
            return True
        if re.search(rf"(?i)\b(?:problems?|audits?)[\s_./:#-]+{self.n}(?!\d)", text):
            return True
        ranges = re.findall(r"(?i)(?:erd[oő]s|problems?|audits?)\s*#?(\d+)\s*(?:-|–|—|\.\.)\s*#?(\d+)", text)
        return any(int(a) <= self.n <= int(b) <= int(a) + 1300 for a, b in ranges)

    def check(self, source):
        self.spec = {k: v.replace("{n}", str(self.n)) for k, v in source.items()}
        self.url = self.spec["url"]
        key = source["id"]
        hits = []
        record = {"id": key, "name": source["name"], "url": self.url, "status": "ok", "hits": hits}
        if key == "problem" and self.skip_problem_page:
            return dict(record, status="skipped", error="Human reference check required", checked_at=None)
        try:
            if self.fixtures is not None:
                self.replies = list(self.fixtures[key])
            for title, url in HANDLERS[key](self):
                if (
                    not url.startswith(("https://", "http://"))
                    or not isinstance(title, str)
                    or not title.strip()
                ):
                    raise ValueError("malformed result")
                item = {"title": " ".join(str(title).split())[:400], "url": url}
                if item not in hits:
                    hits.append(item)
            if self.fixtures is not None and self.replies:
                raise ValueError("unused fixture replies")
        except (
            OSError,
            http.client.HTTPException,
            ValueError,
            KeyError,
            TypeError,
            AttributeError,
            IndexError,
            ET.ParseError,
        ) as exc:
            record.update(status="error", error=f"{type(exc).__name__}: {str(exc)[:160]}")
        record["checked_at"] = (
            None if self.fixtures is not None else dt.datetime.now(dt.timezone.utc).isoformat()
        )
        return record

    def page(self):
        daily = self.spec["id"] == "daily"
        raw = self.get(self.url, optional=daily) or ""
        text = plain(raw)
        if not (self.mentions(text) or re.search(rf"#{self.n}\b", text)):
            if daily:
                yield from self.daily_report(required=True)
                return
            raise ValueError("missing problem marker")
        badge = r"(open|partial|solved|claimed|disproved|proved|independent)"
        if self.spec["id"] == "problem":
            status = re.search(r"\b" + badge.upper() + r"\b", text)
        else:
            status = re.search(r"(?:\bstatus\s*:?\s*|—\s+)" + badge + r"\b", text, re.IGNORECASE)
        summary = status[1] if status else "status not shown"
        if self.spec["id"] == "problem":
            self.oeis.update(re.findall(r"\bA\d{6}\b", text))
            summary += " " + " ".join(sorted(self.oeis))
        yield summary, self.url
        if daily:
            found = False
            for path, label in re.findall(
                r"<a\b[^>]*href=['\"]([^'\"]*/(?:submission|report|writeup)/[^'\"]+)['\"][^>]*>(.*?)</a>",
                raw,
                re.DOTALL,
            ):
                link = urllib.parse.urljoin(self.url, path)
                found |= link.split("?")[0].rstrip("/") == self.spec["report_url"]
                yield plain(label) or "reader submission or report", link
            if not found:
                yield from self.daily_report()
        if self.spec["id"] == "tracker":
            data = self.json(self.spec["discussion_url"])
            if "repoClaims" not in data and "claims" not in data:
                raise ValueError("missing claim lists")
            for item in listing(data.get("repoClaims", [])):
                yield self.claim(item["claim"], "archived" if item.get("archived") else "")
            for item in listing(data.get("claims", [])):
                if not item.get("hidden"):
                    yield self.claim(item, "withdrawn" if item.get("withdrawn") else "")

    def daily_report(self, required=False):
        url = self.spec["report_url"]
        report = self.get(url, optional=not required)
        if report is None:
            if required:
                raise ValueError("missing daily index and report")
            return
        if not (self.mentions(plain(report)) or re.search(rf"#{self.n}\b", plain(report))):
            raise ValueError("missing daily report marker")
        yield "working report", url

    def database(self):
        row = yaml_records(self.get(self.url))[self.n]
        self.oeis.update(re.findall(r"\bA\d{6}\b", row.get("oeis", "")))
        state = row.get("status") or row["informal_status"]
        details = [f"{k}: {row[k]}" for k in ("formalized", "tags", "oeis") if row.get(k)]
        yield " · ".join([state, *details]), self.url

    def claim(self, item, prefix=""):
        title = " ".join(
            str(item[k])
            for k in ("status", "claim", "scope", "title", "name", "summary", "math")
            if item.get(k)
        )
        link = next((v["url"] for v in listing(item.get("links") or []) if v.get("url")), None)
        return prefix + " " + title, link or item.get("url") or self.url

    def ledger(self):
        data = self.json(self.url)
        if str(data["id"]) != str(self.n) or not data["status"]:
            raise ValueError("unexpected ledger record")
        details = [data["status"], data.get("asOf"), data.get("sha")]
        yield " · ".join(filter(None, details)), data.get("canonical") or self.url
        for key in ("parts", "claims", "reports"):
            for item in listing(data.get(key, [])):
                yield self.claim(item, key)
        raw = self.get(self.url + "/bounds", optional=True)
        if raw is not None:
            bounds = json.loads(raw)
            if str(bounds["id"]) != str(self.n) or "current" not in bounds:
                raise ValueError("unexpected bounds record")
            if bounds["current"]:
                yield self.claim(bounds["current"], "current bound")
            for item in listing(bounds.get("timeline", [])):
                yield self.claim(item, "historical bound")

    def mining(self):
        body = self.get(self.url)
        raw = re.search(r"\bconst\s+RAW\s*=\s*\x60([^\x60]+)\x60", body)
        flags = re.search(r"\bconst\s+NOORIG\s*=\s*", body)
        if not raw or not flags:
            raise ValueError("missing submissions or attribution table")
        reasons, _ = json.JSONDecoder().raw_decode(body, flags.end())
        for row in raw[1].strip().splitlines():
            sid, number, date, _, claim, verdict = row.split("|")
            if int(number) == self.n:
                yield (
                    f"{date} {claim}/{verdict} {reasons.get(sid, '')}",
                    "https://erdosproblemaday.com/submission/" + sid,
                )

    def statement(self):
        text = self.get(self.url, optional=True)
        if text is not None:
            if not re.search(r"\b(?:theorem|lemma|def)\b", text):
                raise ValueError("unexpected Lean file")
            yield "formal statement available", self.url

    def github_search(self, endpoint, terms):
        total, seen = None, set()
        for page in range(1, MAX_PAGES + 1):
            data = self.json(query(endpoint, q=terms, per_page=PAGE_SIZE, page=page))
            items = listing(data["items"])
            if data["incomplete_results"] or total not in (None, data["total_count"]):
                raise ValueError("incomplete or changing GitHub index")
            total = data["total_count"]
            for item in items:
                if item["html_url"] in seen:
                    raise ValueError("duplicate GitHub search result")
                seen.add(item["html_url"])
                yield item
            if len(seen) == total:
                return
            if len(items) < PAGE_SIZE:
                break
        raise ValueError("GitHub search truncated")

    def indexed(self):
        repo = self.spec["id"] == "repos"
        if repo:
            terms = [f"erdos{sep}{self.n} in:name is:public" for sep in ("-", "", "_")]
        elif self.spec["id"] == "agents":
            terms = [
                f'repo:{self.spec["name"]} path:proofs/ "{term}" in:file,path'
                for term in (f"Erdos{self.n}.erdos_{self.n}", f"ErdosProblems/{self.n}")
            ]
        else:
            terms = [f'"erdos_{self.n}" language:Lean is:public']
        if self.title and self.spec["id"] != "agents":
            terms.append(f'"{self.title}" is:public' + ("" if repo else " language:Lean"))
        for term in terms:
            for item in self.github_search(self.url, term):
                label = item["full_name"] if repo else item["path"]
                text = label + " " + " ".join(m["fragment"] for m in item.get("text_matches", []))
                if self.mentions(text):
                    yield label, item["html_url"]

    def pages(self, endpoint, **params):
        for page in range(1, 51):
            items = listing(self.json(query(endpoint, **params, per_page=PAGE_SIZE, page=page)))
            yield from items
            if len(items) < PAGE_SIZE:
                return
        raise ValueError("pagination limit reached")

    def pulls(self):
        if "audits_url" in self.spec:
            raw = self.get(self.spec["audits_url"], optional=True)
            for item in listing(json.loads(raw) if raw is not None else []):
                yield "default branch audit " + item["name"], item["html_url"]
        seen, pending = set(), []
        for pr in self.pages(self.url, state="open", sort="updated"):
            number = pr["number"]
            if type(number) is not int or number in seen:
                raise ValueError("invalid or duplicate PR")
            seen.add(number)
            labels = " ".join(label["name"] for label in listing(pr.get("labels", [])))
            text = " ".join([pr["title"], pr.get("body") or "", pr.get("head", {}).get("ref", ""), labels])
            if self.mentions(text) or re.search(rf"#{self.n}\b", pr["title"]):
                yield "open PR " + pr["title"], pr["html_url"]
            elif self.batch_candidate(pr["title"], labels, pr.get("body") or ""):
                pending.append(pr)
        for pr in pending[:MAX_FILES_CHECKS]:
            url = self.url + f"/{pr['number']}/files"
            for item in self.pages(url):
                if self.mentions(item["filename"]) or self.mentions(item.get("previous_filename", "")):
                    yield "open PR (files) " + pr["title"], pr["html_url"]
                    break
        terms = f'repo:{self.spec["repo"]} "Erdos" "{self.n}"'
        for item in self.github_search(GITHUB + "search/issues", terms):
            if item["number"] not in seen and self.mentions(item["title"] + " " + (item.get("body") or "")):
                yield item["state"] + " " + item["title"], item["html_url"]
        if len(pending) > MAX_FILES_CHECKS:
            raise ValueError("open PR file inspection cap reached")

    @staticmethod
    def batch_candidate(title, labels, body):
        topic = title + " " + labels
        if re.search(r"(?i)\b(?:batch|bulk|multi[- ]?problems?|multiple problems)\b", topic):
            return True
        if re.search(
            r"(?i)\b(?:batch of|multiple|several|many|bulk|multi)[ -]+(?:erd[oő]s |problem )?"
            r"(?:problems|audits|statements|conjectures)\b",
            body,
        ):
            return True
        if re.search(r"(?i)erd[oő]s|\baudits?\b", topic):
            if re.search(r"\d+\s*(?:,|and|–|\.\.)\s*#?\d+", title):
                return True
            return not re.search(r"\d", title)
        return bool(
            re.search(r"(?i)\b(?:erd[oő]s problems|erd[oő]s audits|batch audits)\b", body)
            and not re.search(r"\d", title)
        )

    def palomar(self):
        for attempt in range(2):
            params = {"q": f"Erdos {self.n}"}
            cursors = set()
            for _ in range(MAX_REGISTRY_PAGES):
                try:
                    data = self.json(query(self.url, **params))
                except urllib.error.HTTPError as error:
                    if error.code == 409 and cursors and not attempt:
                        break
                    raise
                for item in listing(data["entries"]):
                    if self.mentions(item["title"] + " " + (item.get("abstract") or "")):
                        yield (
                            item["title"],
                            urllib.parse.urljoin(self.url, "/" + item["path"].lstrip("/"))
                            if not item["path"].startswith("http")
                            else item["path"],
                        )
                if not data.get("next"):
                    return
                cursor = data["next"]
                if not isinstance(cursor, str) or cursor in cursors:
                    raise ValueError("invalid or repeated registry cursor")
                cursors.add(cursor)
                params["cursor"] = cursor
            else:
                raise ValueError("registry truncated")

    def indexes(self):
        epoch = self.spec["id"] == "epoch"
        urls = [self.url] if epoch else [self.url, self.spec["index_url"]]
        for url in urls:
            text = self.get(url, optional=url != self.url)
            if text is None:
                continue
            if not text.strip() or text.lstrip().startswith(("<!DOCTYPE", "<html")):
                raise ValueError("invalid index")
            seen = active = False
            for number, line in enumerate(text.splitlines(), 1):
                if epoch:
                    if not line.startswith("|"):
                        active = False
                        continue
                    cells = line.strip("|").split("|")
                    line = cells[-1].strip()
                    if line in ("Accepted", "Conjectures resolved"):
                        active = True
                    if not active or not re.match(r"\d", line):
                        continue
                    seen = True
                if self.mentions(line):
                    yield line, url + f"#L{number}"
            if epoch and not seen:
                raise ValueError("missing acceptance table")

    def hexagon(self):
        for spelling in ("Erdos", "Erdős", "Erdos Problem", "Erdős Problem"):
            page = self.get(query(self.url, q=f"{spelling} {self.n}")).split("</main>")[0]
            count = re.search(r'class="result-count">\s*(\d+)', page)
            matches = re.findall(r'<h3[^>]*>\s*<a href="(/[\w.-]+)"[^>]*>(.*?)</a>', page, re.DOTALL)
            for path, name in matches:
                if self.mentions(plain(name)):
                    yield plain(name), urllib.parse.urljoin(self.url, path)
            if not count or len(matches) != int(count[1]):
                raise ValueError("missing or incomplete preprint results")

    def sequences(self):
        for term in [f'"Erdos problem {self.n}"', *("id:" + code for code in sorted(self.oeis))]:
            data = self.json(query(self.url, q=term, fmt="json"))
            for entry in listing(data if data is not None else []):
                code = f"A{int(entry['number']):06}"
                yield code + " " + entry["name"], "https://oeis.org/" + code

    def papers(self):
        terms = [f'"{name} problem {self.n}"' for name in ("Erdos", "Erdős")]
        terms += [f'"Erdos #{self.n}"', f'"Erdos-{self.n}"']
        if self.title:
            terms.append(f'"{self.title}"')
        if self.spec["id"] == "arxiv":
            feed = ET.fromstring(
                self.get(
                    query(
                        self.url,
                        search_query=" OR ".join("all:" + t for t in terms),
                        max_results=100,
                        sortBy="submittedDate",
                        sortOrder="descending",
                    )
                )
            )
            if feed.tag != "{http://www.w3.org/2005/Atom}feed":
                raise ValueError("missing Atom feed")
            entries = feed.findall("{*}entry")
            for item in entries:
                if item.findtext("{*}title") == "Error":
                    raise ValueError("invalid arXiv query")
                yield item.findtext("{*}title"), item.findtext("{*}id")
            total = int(feed.findtext("{*}totalResults", str(len(entries))))
        else:
            hits = self.json(query(self.url, q=" OR ".join(terms), size=25))["hits"]
            entries = listing(hits["hits"])
            for item in entries:
                yield item["metadata"]["title"], f"https://zenodo.org/records/{item['id']}"
            total = hits["total"]
            if isinstance(total, dict):
                total = total["value"]
        if total != len(entries):
            raise ValueError("publication results truncated")

    def overflow(self):
        for term in (f"Erdos {self.n}", f"Erdos #{self.n}", f"Erdos problem {self.n}"):
            data = self.json(query(self.url, site="mathoverflow", q=f'"{term}"', pagesize=100))
            for item in listing(data["items"]):
                title = html.unescape(item["title"])
                if self.mentions(title):
                    yield title, item["link"]
            if data["has_more"] or data.get("backoff"):
                raise ValueError("incomplete MathOverflow search or API backoff")


HANDLERS = {
    "problem": Search.page,
    "database": Search.database,
    "ledger": Search.ledger,
    "tracker": Search.page,
    "daily": Search.page,
    "mining": Search.mining,
    "statement": Search.statement,
    "upstream": Search.pulls,
    "review": Search.pulls,
    "palomar": Search.palomar,
    "repos": Search.indexed,
    "code": Search.indexed,
    "math": Search.indexes,
    "hexagon": Search.hexagon,
    "agents": Search.indexed,
    "epoch": Search.indexes,
    "oeis": Search.sequences,
    "arxiv": Search.papers,
    "zenodo": Search.papers,
    "overflow": Search.overflow,
}


def escape(value):
    return re.sub(r"([\\\[\]|\x60*_])", r"\\\1", html.escape(" ".join(value.split())))


def markdown(report):
    label = "OFFLINE FIXTURES" if report["offline"] else report["checked_at"]
    lines = [
        f"# Prior work for Erdős #{report['problem']} ({label})",
        "",
        "Third-party leads only. Read the underlying work before drawing conclusions.",
        "",
        "| Source | Coverage | Evidence |",
        "|---|---|---|",
    ]
    for row in report["sources"]:
        name = f"[{row['name']}]({row['url']})"
        status = "Checked" if row["status"] == "ok" else "Not checked"
        if row.get("error"):
            lines.append(f"| {name} | {status} | {escape(row['error'])} |")
        elif not row["hits"]:
            lines.append(f"| {name} | {status} | No matches returned |")
        for hit in row["hits"]:
            url = urllib.parse.quote(hit["url"], safe="/:?&=%#.-_+")
            lines.append(f"| {name} | {status} | [{escape(hit['title'])}]({url}) |")
    return "\n".join(lines) + "\n"


def new_hits(baseline, report):
    if (
        baseline.get("schema_version") != 1
        or baseline.get("problem") != report["problem"]
        or baseline.get("offline") != report["offline"]
    ):
        raise ValueError("baseline must use the same schema, problem and live/fixture mode")
    previous = listing(baseline["sources"])
    old = {row["id"]: listing(row["hits"]) for row in previous}
    if len(old) != len(previous) or set(old) != {row["id"] for row in report["sources"]}:
        raise ValueError("baseline source set differs")
    return [
        {"source": row["id"], **hit}
        for row in report["sources"]
        for hit in row["hits"]
        if hit not in old[row["id"]]
    ]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("number", nargs="?", type=int)
    parser.add_argument("--problem", type=int)
    parser.add_argument("--title", default="")
    parser.add_argument("--oeis", default="", help="comma-separated sequence IDs")
    parser.add_argument("--timeout", type=float, default=15)
    parser.add_argument("--out-json", "--save", type=Path)
    parser.add_argument("--out-md", "--out", type=Path)
    parser.add_argument("--skip-problem-page", action="store_true", help="leave source 1 for human review")
    parser.add_argument("--diff-baseline", type=Path, help="compare hits with an earlier JSON report")
    parser.add_argument("--refresh", action="store_true", help="live runs always fetch fresh results")
    parser.add_argument("--offline-fixtures", nargs="?", const=FIXTURES, type=Path, metavar="FILE")
    args = parser.parse_args()
    if (args.problem is None) == (args.number is None):
        parser.error("provide a single problem number")
    if args.problem is None:
        args.problem = args.number
    if args.refresh and args.offline_fixtures:
        parser.error("--refresh requires a live search")
    ids = args.oeis.split(",") if args.oeis else []
    if (
        args.problem < 1
        or not math.isfinite(args.timeout)
        or args.timeout <= 0
        or any(not re.fullmatch("A[0-9]{6}", i) for i in ids)
    ):
        parser.error("expected a positive problem number, positive timeout and valid sequence IDs")
    if args.out_json and args.out_md and args.out_json.resolve() == args.out_md.resolve():
        parser.error("JSON and Markdown need different paths")
    fixtures = None
    if args.offline_fixtures:
        path = args.offline_fixtures
        if path.is_dir():
            path /= "prior_work.json"
        fixtures = json.loads(path.read_text(encoding="utf-8").replace("{n}", str(args.problem)))
        if not isinstance(fixtures, dict):
            raise ValueError("expected a fixture object")
    if args.diff_baseline:
        if any(p and p.resolve() == args.diff_baseline.resolve() for p in (args.out_md, args.out_json)):
            parser.error("do not overwrite the baseline")
        baseline = json.loads(args.diff_baseline.read_text(encoding="utf-8"))
        if not isinstance(baseline, dict):
            parser.error("invalid baseline")
    search = Search(args.problem, args.title, ids, fixtures, args.timeout, args.skip_problem_page)
    rows = [search.check(item) for item in sources().values()]
    report = {
        "schema_version": 1,
        "problem": args.problem,
        "title": args.title,
        "offline": fixtures is not None,
        "checked_at": rows[-1]["checked_at"],
        "sources": rows,
    }
    if args.diff_baseline:
        added = report["new_hits"] = new_hits(baseline, report)
        print(f"NEW HITS ({len(added)})" if added else "NO NEW HITS")
        for hit in added:
            print(hit["source"], hit["title"], hit["url"])
    for path, contents in (
        (args.out_json, json.dumps(report, indent=2, ensure_ascii=False) + "\n"),
        (args.out_md, markdown(report)),
    ):
        if path:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(contents, encoding="utf-8")
    if not args.out_md:
        print(markdown(report), end="")
    failures = [r["id"] for r in rows if r["status"] != "ok"]
    if failures:
        print("Not checked:", ", ".join(failures), file=sys.stderr)
    return int(bool(failures))


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, KeyError, ValueError, TypeError) as error:
        sys.exit(f"prior_work: {error}")
