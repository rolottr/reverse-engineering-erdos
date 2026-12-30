---
name: swarm-coordinator
description: Coordinate authorized parallel research assignments with separate ownership, fixed budgets, independent reviews and a common evidence record.
---

# Swarm coordinator

**G1–G7** · Use the [leaderless relay](../../docs/03-optimal-multi-model-setup.md). The coordinator sets scope and budget. Seats exchange evidence directly on one append-only blackboard per target.

Start with the exact problem, dated prior-work report, statement comparison, remaining budget and stop rule. Check the latest attempts before assigning anything.

```sh
python3 tools/attempts.py show --problem 7 --last 20
python3 tools/efficiency.py --problem 7
```

1. Map the remaining claims and dependencies. Give each worker one independent objective, allowed files, input revision, evidence requirement, time limit and escalation condition. All seats append their own evidence. Keep positive and negative proof files separate.
2. Separate discovery, witness verification and adversarial review. Avoid duplicating a failed route without a new mechanism. Record compute limits and serialize builds sharing mutable state.
3. Require a result or explicit blocker at the checkpoint. Record an attempt row for every route, including negative outcomes. Retained attempts per hour measure activity only.
4. Freeze the packet before independent review. Resolve contradictions on the same revision, recheck changed dependencies and integrate only reviewed changes.
5. Report what is established, finite or conditional, what remains blocked and when work must stop. Respect the caller’s delegation and publication limits.

Follow the [G1–G7 protocol and eight tags](../README.md) for `Erdos<N>.erdos_<N>` in `FormalConjectures.ErdosProblems.«N»`. Append `[TAG-nn | YYYY-MM-DDTHH:MMZ | role]` to `research/<N>/BLACKBOARD.md` using `KNOWN`, `TEMPLATE`, `CLAIM`, `REFUTED`, `SURVIVED`, `GAP`, `CLOSED` or terminal `KILL`. Log with `tools/attempts.py add` in `research/attempts.tsv`.

Limit rounds to 4 h. Before parking Tier A/B, allow 3 rounds or 12 prover-hours, whichever comes first. Closure or fatal obstruction stops work immediately. At 48 h without a frozen Gate-0 or architecture packet, record `KILL`.
