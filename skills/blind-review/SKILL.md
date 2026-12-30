---
name: blind-review
description: Review a frozen mathematical proof or certificate independently and report reproducible objections tied to its exact revision.
---

# Blind review

**G5** · Write to `research/<N>/reviews/`. Return `no-objection` or `objection` in the loop. Incomplete review blocks clearance. The separate pre-release hostile report uses `VERIFIED`, `PARTIAL`, `UNVERIFIED` or `REFUTED`.

Give the reviewer the target, definitions, proof, cited results, verifier, data and replay instructions at one digest. Withhold earlier verdicts, proposed repairs and author confidence. Use a different model family from the author.

1. Translate the statement independently. Check scope, non-vacuity and all conditionals before reading the proof strategy.
2. Attack the weakest transition first. Test boundary examples, equality cases, implicit dependencies, limiting interchanges and uniformity. Match cited theorems to the exact hypotheses used.
3. Replay computational evidence from reviewed source. Test a planted violation and inspect pruning and coverage. Identify any trusted components shared by supposedly independent checks.
4. Write a verdict before reading other reports. For every issue give the location, classification, precise failure, supporting calculation or witness, and whether a proposed repair was checked.
5. Distinguish an objection, no objection found, and incomplete review. Freeze a repaired revision under a new digest and revisit affected claims. Keep dissent visible until resolved.

Follow the [G1–G7 protocol and eight tags](../README.md) for `Erdos<N>.erdos_<N>` in `FormalConjectures.ErdosProblems.«N»`. Append `[TAG-nn | YYYY-MM-DDTHH:MMZ | role]` to `research/<N>/BLACKBOARD.md` using `KNOWN`, `TEMPLATE`, `CLAIM`, `REFUTED`, `SURVIVED`, `GAP`, `CLOSED` or terminal `KILL`. Log with `tools/attempts.py add` in `research/attempts.tsv`.

Limit rounds to 4 h. Before parking Tier A/B, allow 3 rounds or 12 prover-hours, whichever comes first. Closure or fatal obstruction stops work immediately. At 48 h without a frozen Gate-0 or architecture packet, record `KILL`.
