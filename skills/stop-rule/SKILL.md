---
name: stop-rule
description: Define and apply measurable stopping conditions for a research route before spending another round of effort.
---

# Stop rule

**G1–G7** · Review `python3 tools/efficiency.py --problem 7` alongside the last independent checks. Record the evidence for any terminal decision.

Before starting the next round write down the target, outcomes that would settle it, the smallest useful partial result, the resource ceiling and a dated checkpoint.

Define a pass condition that can be inspected on a fixed revision. Examples include closing a named shared lemma, reducing a certified numerical gap below a fixed threshold or verifying a counterexample independently. Count neither elapsed effort nor additional drafts as progress.

- Set a retirement condition for recurring obstructions. After two attempts blocked on the same premise, log the obstacle and pass it to the next round.
- Pause on a misread statement or exhausted budget. Stop a campaign immediately for confirmed closure or a fatal obstruction. Recheck prior work before extending a route.
- At the checkpoint compare the written criterion to the evidence, then log the outcome and decision. Record any authorized change to the criterion separately.

For a parked route leave the last valid claim, exact obstruction, smallest witness, failed repairs and the specific new fact that would justify reopening.

Follow the [G1–G7 protocol and eight tags](../README.md) for `Erdos<N>.erdos_<N>` in `FormalConjectures.ErdosProblems.«N»`. Append `[TAG-nn | YYYY-MM-DDTHH:MMZ | role]` to `research/<N>/BLACKBOARD.md` using `KNOWN`, `TEMPLATE`, `CLAIM`, `REFUTED`, `SURVIVED`, `GAP`, `CLOSED` or terminal `KILL`. Log with `tools/attempts.py add` in `research/attempts.tsv`.

Limit rounds to 4 h. Before parking Tier A/B, allow 3 rounds or 12 prover-hours, whichever comes first. Closure or fatal obstruction stops work immediately. At 48 h without a frozen Gate-0 or architecture packet, record `KILL`.
