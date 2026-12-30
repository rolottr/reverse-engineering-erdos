---
name: statement-check
description: Check whether a formal statement faithfully captures the intended problem before a proof attempt or after a definition changes.
---

# Statement check

**G2** · Keep isolated candidates under `positive/` and `negative/`. Record a scope mismatch as `GAP` before G3.

Create a comparison sheet with the dated informal wording, upstream repository and commit, declaration name, full local type and unfolded definitions.

1. Match each binder to its domain, order and dependency. Examine empty sets, coercions, strict endpoints, eventual thresholds, units and conventions for zero. Separate an answer slot from the proposition obtained after fixing its value.
2. Exhibit an object satisfying the hypotheses together. Test a boundary case and a nontrivial instance. With inconsistent premises a true implication can be vacuous.
3. Give only the formal type and definitions to a fresh reader for a translation into ordinary mathematical language. Compare that text to the source before sharing the intended interpretation.
4. For a pinned upstream theorem, run the Lean gate with a bridge and target. On a disposable copy, change one upstream endpoint while preserving well-formedness. Confirm the type comparison fails and restoration passes.
5. Record witnesses, discrepancies, mutation and the exact revisions. Label a manual comparison as such. Stop on any unresolved change in meaning.

Follow the [G1–G7 protocol and eight tags](../README.md) for `Erdos<N>.erdos_<N>` in `FormalConjectures.ErdosProblems.«N»`. Append `[TAG-nn | YYYY-MM-DDTHH:MMZ | role]` to `research/<N>/BLACKBOARD.md` using `KNOWN`, `TEMPLATE`, `CLAIM`, `REFUTED`, `SURVIVED`, `GAP`, `CLOSED` or terminal `KILL`. Log with `tools/attempts.py add` in `research/attempts.tsv`.

Limit rounds to 4 h. Before parking Tier A/B, allow 3 rounds or 12 prover-hours, whichever comes first. Closure or fatal obstruction stops work immediately. At 48 h without a frozen Gate-0 or architecture packet, record `KILL`.
