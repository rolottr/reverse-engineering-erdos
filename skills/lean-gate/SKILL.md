---
name: lean-gate
description: Verify a Lean 4 theorem with Lake, kernel replay, an axiom audit and an optional bridge to a pinned upstream statement.
---

# Lean gate

**G6** · Freeze the architecture at G5 before multi-seat Lean. Verify pins and a clean checkout separately with the result project’s verification script and comparator.

Inspect the Lake project, toolchain and dependency revisions before executing project code. Use a clean checkout and confirm the named theorem is the intended public statement.

```sh
python3 tools/lean_gate.py --root research/7/positive --module Proof.Main --theorem Proof.result \
  --bridge Proof.Bridge:Proof.matches --bridge-target Erdos7.erdos_7
```

Use `--answer True` only for an audited legacy answer slot. Use `--bridge-refutes` for the exact negation and `--src-dir` for a nonstandard source root. The bridge must reach the claimed theorem. Compare the printed axiom set with the allowed subset of `propext`, `Classical.choice` and `Quot.sound`.

Require exit zero and `RESULT: PASS`. For a statement comparison also require `statement fidelity: kernel-checked`. Save the command, output, toolchain, commit and upstream pin. Resolve missing executables, source violations, replay errors and axiom failures before review.

Separately verify that the pinned upstream declaration captures the intended mathematics. Check for empty domains, answer slots and changed definitions. Repeat after any repair.

Follow the [G1–G7 protocol and eight tags](../README.md) for `Erdos<N>.erdos_<N>` in `FormalConjectures.ErdosProblems.«N»`. Append `[TAG-nn | YYYY-MM-DDTHH:MMZ | role]` to `research/<N>/BLACKBOARD.md` using `KNOWN`, `TEMPLATE`, `CLAIM`, `REFUTED`, `SURVIVED`, `GAP`, `CLOSED` or terminal `KILL`. Log with `tools/attempts.py add` in `research/attempts.tsv`.

Limit rounds to 4 h. Before parking Tier A/B, allow 3 rounds or 12 prover-hours, whichever comes first. Closure or fatal obstruction stops work immediately. At 48 h without a frozen Gate-0 or architecture packet, record `KILL`.
