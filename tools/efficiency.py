#!/usr/bin/env python3
"""Summarize elapsed researcher time, retained attempts and outcomes per problem and route."""

import argparse
import csv
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

if __package__:
    from . import attempts
else:
    import attempts


def summarize(rows, problem=None, stage=None):
    groups = defaultdict(list)
    for row in rows:
        number = int(row["problem"])
        if (problem is None or number == problem) and (not stage or row["stage"] == stage):
            groups[number, row["route"]].append(row)
    for (number, route), group in sorted(groups.items()):
        seconds = sum(float(r["duration_sec"]) for r in group)
        kept = sum(r["kept_or_reverted"] in ("kept", "yes") for r in group)
        yield {
            "problem": number,
            "route": route,
            "attempts": len(group),
            "kept": kept,
            "duration_sec": seconds,
            "kept_per_hour": round(3600 * kept / seconds, 3) if seconds else None,
            "outcomes": dict(Counter(r["outcome"] for r in group)),
        }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--attempts", "--file", type=Path, default=attempts.DEFAULT)
    parser.add_argument("--problem", type=int)
    parser.add_argument("--stage", choices=attempts.STAGES)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    rows = list(summarize(attempts.read(args.attempts), args.problem, args.stage))
    if args.json:
        print(json.dumps(rows, indent=2, allow_nan=False))
        return
    print("Problem\tRoute\tAttempts\tKept\tSeconds\tKept/hour\tOutcomes")
    for row in rows:
        outcomes = ", ".join(f"{key}={value}" for key, value in sorted(row["outcomes"].items()))
        print(
            *list(row.values())[:5], row["kept_per_hour"] if row["duration_sec"] else "-", outcomes, sep="\t"
        )


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, csv.Error) as error:
        sys.exit(f"efficiency: {error}")
