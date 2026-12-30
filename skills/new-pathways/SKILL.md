---
name: new-pathways
description: Plan a bounded search for a different mathematical approach after repeated attempts reach the same obstruction.
---

# New pathways

**G3** · Inspect `python3 tools/attempts.py show --problem 7 --last 20`, then attach a `TEMPLATE` or a `CLAIM` to an unresolved `GAP`.

Freeze the target, strongest known result, unresolved gap, caller’s resource ceiling and stopping date. Read the attempt log and write a short list of retired mechanisms, each with a smallest failure or missing estimate.

Explore two kinds of proposals where relevant.

- **Witness search**. Calibrate on known values, then probe extremal families, sharp transitions or finite counterexamples. Keep a separate exact replay for each hit.
- **Structural proof**. Name a new invariant, estimate or reduction. Show how it bypasses a recorded obstruction and give the implication back to the target. Check whether the proposed premise quietly contains the whole conclusion.

For each candidate require a falsifying test, a scale where the conjectured behavior could change and a measurable reduction of the gap. If a finite bound and an asymptotic estimate must meet, write their exact thresholds and remaining numerical slack.

Run the cheapest decisive test first. Record rejected approaches and the reason. Promote a survivor only after independent scrutiny of the new bridge. At budget expiry return the best obstruction or a bounded next experiment and stop.

Follow the [G1–G7 protocol and eight tags](../README.md) for `Erdos<N>.erdos_<N>` in `FormalConjectures.ErdosProblems.«N»`. Append `[TAG-nn | YYYY-MM-DDTHH:MMZ | role]` to `research/<N>/BLACKBOARD.md` using `KNOWN`, `TEMPLATE`, `CLAIM`, `REFUTED`, `SURVIVED`, `GAP`, `CLOSED` or terminal `KILL`. Log with `tools/attempts.py add` in `research/attempts.tsv`.

Limit rounds to 4 h. Before parking Tier A/B, allow 3 rounds or 12 prover-hours, whichever comes first. Closure or fatal obstruction stops work immediately. At 48 h without a frozen Gate-0 or architecture packet, record `KILL`.
