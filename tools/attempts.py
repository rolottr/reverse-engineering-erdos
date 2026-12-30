#!/usr/bin/env python3
"""Append, inspect or validate a 12-column research log."""

import argparse
import csv
import datetime as dt
import math
import os
import sys
from pathlib import Path

try:
    import fcntl
except ImportError:
    fcntl = None

DEFAULT = Path("research/attempts.tsv")
FIELDS = [
    "date",
    "lane",
    "problem",
    "hypothesis",
    "what_was_run",
    "result",
    "kept_or_reverted",
    "commit",
    "stage",
    "route",
    "outcome",
    "duration_sec",
]
STAGES = ("prior-work", "statement-check", "proving", "review", "lean", "search", "release")
OUTCOMES = ("pass", "fail", "no-objection", "objection", "retraction", "inconclusive", "timeout")


def validate(row):
    if any(not v.strip() or any(c in v for c in "\t\r\n\0") for k, v in row.items() if k != "commit" or v):
        raise ValueError("use nonempty single-line fields without tabs")
    if dt.date.fromisoformat(row["date"]).isoformat() != row["date"]:
        raise ValueError("expected YYYY-MM-DD")
    if not row["problem"].isdecimal() or int(row["problem"]) < 1:
        raise ValueError("expected a positive problem number")
    if row["stage"] not in STAGES or row["outcome"] not in OUTCOMES:
        raise ValueError("unknown stage or outcome")
    if row["kept_or_reverted"] not in ("yes", "no", "kept", "reverted"):
        raise ValueError("invalid disposition")
    seconds = float(row["duration_sec"])
    if not math.isfinite(seconds) or seconds < 0:
        raise ValueError("duration must be finite and nonnegative")


def records(stream):
    rows = csv.reader(stream, delimiter="\t", strict=True)
    if next(rows, []) != FIELDS:
        raise ValueError("expected the 12-column attempts header")
    for cells in rows:
        try:
            if len(cells) != len(FIELDS):
                raise ValueError("wrong number of fields")
            row = dict(zip(FIELDS, cells))
            validate(row)
            yield row
        except ValueError as exc:
            raise ValueError(f"line {rows.line_num} - {exc}") from exc


def read(path):
    with path.open(encoding="utf-8", newline="") as stream:
        if fcntl:
            fcntl.flock(stream, fcntl.LOCK_SH)
        return list(records(stream))


def append(path, row):
    validate(row)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a+", encoding="utf-8", newline="") as stream:
        if fcntl:
            fcntl.flock(stream, fcntl.LOCK_EX)
        stream.seek(0)
        writer = csv.DictWriter(stream, FIELDS, delimiter="\t", lineterminator="\n")
        if os.fstat(stream.fileno()).st_size:
            for _ in records(stream):
                pass
            stream.seek(os.fstat(stream.fileno()).st_size - 1)
            if stream.read() != "\n":
                raise ValueError("incomplete final line")
        else:
            writer.writeheader()
        writer.writerow(row)
        stream.flush()
        os.fsync(stream)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="action", required=True)
    add = sub.add_parser("add", aliases=["append"])
    show = sub.add_parser("show")
    for cmd in (add, show, sub.add_parser("check")):
        cmd.add_argument("--file", type=Path, default=DEFAULT)
    for cmd in (add, show):
        cmd.add_argument("--problem", type=int, required=cmd is add)
    show.add_argument("--last", type=int)
    add.add_argument("--date", default=dt.datetime.now(dt.timezone.utc).date().isoformat())
    add.add_argument("--lane")
    add.add_argument("--seat")
    add.add_argument("--family")
    add.add_argument("--hypothesis", required=True)
    add.add_argument("--run", "--ran", dest="what_was_run", required=True)
    add.add_argument("--result", required=True)
    add.add_argument("--kept", dest="kept_or_reverted", required=True)
    add.add_argument("--commit", "--evidence", default="")
    add.add_argument("--stage", choices=STAGES, required=True)
    add.add_argument("--route", required=True)
    add.add_argument("--outcome", choices=OUTCOMES, required=True)
    add.add_argument("--duration-sec", required=True)
    args = parser.parse_args()
    if args.action in ("add", "append"):
        if args.lane and (args.seat or args.family):
            parser.error("choose --lane or --family with --seat")
        if not args.lane:
            if not (args.family and args.seat):
                parser.error("provide --lane or both --family and --seat")
            args.lane = f"{args.family}/{args.seat}"
        append(args.file, {k: str(getattr(args, k)) for k in FIELDS})
    else:
        rows = [] if args.action == "show" and not args.file.exists() else read(args.file)
        if args.action == "check":
            print(f"PASS ({len(rows)} attempts)")
            return
        if args.last is not None and args.last < 1:
            parser.error("--last must be positive")
        if args.problem is not None:
            rows = [r for r in rows if int(r["problem"]) == args.problem]
        writer = csv.DictWriter(sys.stdout, FIELDS, delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows[-args.last :] if args.last else rows)


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, csv.Error) as error:
        sys.exit(f"attempts: {error}")
