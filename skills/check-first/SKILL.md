---
name: check-first
description: Test a new lemma, transfer step or numerical inequality on a stated finite domain and produce reproducible Gate 0 evidence.
---

# Check first

**G3–G4** · A different seat records `SURVIVED` with its exact range or `REFUTED` with a minimal witness.

Write the quantifiers, exact tested range and the consequence of each possible result. For a transfer argument test both the base cases and their images.

- Use integers, rationals or rigorously enclosing intervals for decisions. Print exact margins, units and the first failing input. Use explicit error exits even when assertions are disabled.
- Drive the real verification function with a deliberately false input. Lower an upper bound or raise a lower bound until the witness fails. Require a distinct violation exit and diagnostic. Restore the original and require a passing control.
- Probe parity, rounding boundaries, sparse and dense inputs, and scales on both sides of any predicted crossover. Identify which probes are sampled.
- Put the read-only witness, manuscript and verifier in a dedicated directory. Review the script before running it.

```sh
python3 tools/packet_gate.py run --script research/7/packet/verify.py --verify-self-tests --timeout 10 --mem 2G
python3 tools/packet_gate.py check --packet-dir research/7/packet --require-doc --require-self-tests
```

Report a verified witness, an exhausted finite range, or an inconclusive run. Record the receipt, the controls and any claims that remain untested. A finite pass alone cannot establish an unbounded claim.

Follow the [G1–G7 protocol and eight tags](../README.md) for `Erdos<N>.erdos_<N>` in `FormalConjectures.ErdosProblems.«N»`. Append `[TAG-nn | YYYY-MM-DDTHH:MMZ | role]` to `research/<N>/BLACKBOARD.md` using `KNOWN`, `TEMPLATE`, `CLAIM`, `REFUTED`, `SURVIVED`, `GAP`, `CLOSED` or terminal `KILL`. Log with `tools/attempts.py add` in `research/attempts.tsv`.

Limit rounds to 4 h. Before parking Tier A/B, allow 3 rounds or 12 prover-hours, whichever comes first. Closure or fatal obstruction stops work immediately. At 48 h without a frozen Gate-0 or architecture packet, record `KILL`.
