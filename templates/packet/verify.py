#!/usr/bin/env python3
"""Minimal exact-arithmetic Gate-0 verifier template for tools/packet_gate.py.

Replace the example check below with the exact finite witness or inequality check
for your target Erdős problem. Standards enforced:
- Exact integer or Fraction arithmetic only (no uncertified floats).
- Explicit `if ...: raise SystemExit(10)` checks (never `-O`-strippable `assert`).
- Explicit `--self-test-control` (exit 0, prints CONTROL_OK) and
  `--self-test-fault` (exit 10, prints VIOLATION: ...).
- `tools/packet_gate.py run` refuses any `--self-test*` argument as a real receipt.
"""

import argparse
from fractions import Fraction
import json
from pathlib import Path
import sys


def verify_witness(entries):
    """Example exact check: verify a finite set of distinct odd-denominator unit fractions sums to 1."""
    if not isinstance(entries, list) or not entries:
        return "empty or non-list denominator list"
    seen = set()
    total = Fraction(0, 1)
    for raw in entries:
        if not isinstance(raw, int) or isinstance(raw, bool):
            return f"non-integer denominator {raw!r}"
        if raw <= 1 or raw % 2 == 0:
            return f"denominator {raw} is not an odd integer > 1"
        if raw in seen:
            return f"duplicate denominator {raw}"
        seen.add(raw)
        total += Fraction(1, raw)
    if total != Fraction(1, 1):
        return f"exact reciprocal sum is {total}, expected 1"
    return None


def main():
    parser = argparse.ArgumentParser(description="Gate-0 exact verifier template.")
    parser.add_argument("--witness", type=Path, help="Optional JSON witness file")
    parser.add_argument("--self-test-control", action="store_true", help="Run positive control (exit 0)")
    parser.add_argument("--self-test-fault", action="store_true", help="Run planted fault (exit 10)")
    args = parser.parse_args()

    # Known valid odd Egyptian-fraction representation of 1 (9 distinct odd denominators > 1)
    control_witness = [3, 5, 7, 9, 11, 15, 35, 45, 231]

    if args.self_test_control and args.self_test_fault:
        print("VIOLATION: pass at most one self-test mode")
        sys.exit(2)

    if args.self_test_control:
        err = verify_witness(control_witness)
        if err is not None:
            print(f"VIOLATION: control unexpectedly failed: {err}")
            sys.exit(10)
        print("CONTROL_OK exact_sum=1 count=9")
        sys.exit(0)

    if args.self_test_fault:
        faulty = list(control_witness)
        faulty[-1] = 233  # planted single-denominator perturbation
        err = verify_witness(faulty)
        if err is None:
            print("INTERNAL_ERROR: planted fault was not detected")
            sys.exit(1)
        print(f"VIOLATION: planted fault detected ({err})")
        sys.exit(10)

    if args.witness:
        witness = json.loads(args.witness.read_text(encoding="utf-8"))
    else:
        witness = control_witness

    err = verify_witness(witness)
    if err is not None:
        print(f"VIOLATION: {err}")
        sys.exit(10)
    print(f"VERIFIED count={len(witness)} exact_sum=1")


if __name__ == "__main__":
    main()
