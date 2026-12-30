---
name: lemma-map
description: Maintain a dependency graph of mathematical claims and evidence across multiple proof routes or revisions.
---

# Lemma map

**G3–G5** · Update `research/<N>/LEMMA_MAP.md` from the blackboard. Link each `CLOSED` event to its `GAP` and independent check.

Keep a table with one stable claim ID per precise statement. Include route, dependency IDs, earned status, evidence revision and unresolved objection. Use separate rows for different quantifiers or hypotheses.

1. Start at the target and work backwards. Represent alternative proofs as separate routes so an invalid premise blocks only the dependent route.
2. Reject duplicate IDs, missing dependencies and cycles. Traverse premises first. Mark a dependent claim blocked if any premise failed or was retired. Carry unreviewed premises and finite range restrictions through every dependent claim.
3. Attach a witness to a failure, a tested domain and receipt to a finite check, an independent report to a reviewed claim, and the gate output and statement comparison to a Lean result. Keep local evidence distinct from the conclusion warranted by all dependencies.
4. List the unresolved claims shared by all viable routes. Choose the next assignment from that list when possible. Keep retired routes and their failure witnesses visible.
5. Update after every round. A changed definition or proof invalidates dependent sign-offs until the affected chain is rechecked.

Follow the [G1–G7 protocol and eight tags](../README.md) for `Erdos<N>.erdos_<N>` in `FormalConjectures.ErdosProblems.«N»`. Append `[TAG-nn | YYYY-MM-DDTHH:MMZ | role]` to `research/<N>/BLACKBOARD.md` using `KNOWN`, `TEMPLATE`, `CLAIM`, `REFUTED`, `SURVIVED`, `GAP`, `CLOSED` or terminal `KILL`. Log with `tools/attempts.py add` in `research/attempts.tsv`.

Limit rounds to 4 h. Before parking Tier A/B, allow 3 rounds or 12 prover-hours, whichever comes first. Closure or fatal obstruction stops work immediately. At 48 h without a frozen Gate-0 or architecture packet, record `KILL`.
