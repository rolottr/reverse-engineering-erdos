# Blackboard — Erdős Problem `#<N>`

> **Protocol:** Append-only (`research/<N>/BLACKBOARD.md`). Read top-to-bottom before every round. Never edit or delete prior lines; supersede earlier entries by referencing their ID. See [`prompts/blackboard-protocol.md`](../../prompts/blackboard-protocol.md).

## Target & Frozen Pins

- **Problem:** Erdős `#<N>` (`https://www.erdosproblems.com/<N>` · `https://erdosledger.com/problems/<N>`)
- **Pinned Upstream Declaration:** `Erdos<N>.erdos_<N>` (`FormalConjectures.ErdosProblems.«<N>»` at commit `<SHA>`)
- **CLOSES:** `<Exact upstream declaration and part>`
- **LEAVES:** `<What stays open if this target succeeds>`
- **MEASURE:** `<Exact command whose output decides the sub-goal>`
- **KILL:** `<Specific mathematical finding>, or 48 h without a frozen Gate-0 or architecture packet (minimum 3 rounds or 12 prover-hours before parking a Tier A/B lead after 3 consecutive rounds with no new SURVIVED lemma; KILL fires only on closure, fatal obstruction target ⇒ landmark, the kill finding, or the 48 h cap)`
- **Dated Prior-Work Baseline (Gate G1):** `research/<N>/prior_work.json` (`<YYYY-MM-DD>`, `20/20` checked)

---

## Event Stream (Append Below)

<!-- Unified 8-tag grammar (ISO-8601 UTC timestamp; KILL is the sole terminal stop state):
- [KNOWN-01 | YYYY-MM-DDTHH:MMZ | <family>/<role>] ...
- [TEMPLATE-01 | YYYY-MM-DDTHH:MMZ | <family>/<role>] ...
- [CLAIM-01 | YYYY-MM-DDTHH:MMZ | <family>/<role>] ...
- [REFUTED-01 | YYYY-MM-DDTHH:MMZ | <family>/<role>] Ref: `CLAIM-01`. ...
- [SURVIVED-01 | YYYY-MM-DDTHH:MMZ | <family>/<role>] Ref: `CLAIM-01`. ...
- [GAP-01 | YYYY-MM-DDTHH:MMZ | <family>/<role>] ...
- [CLOSED-01 | YYYY-MM-DDTHH:MMZ | <family>/<role>] Ref: `GAP-01`. ...
- [KILL-01 | YYYY-MM-DDTHH:MMZ | <family>/<role>] ...
-->
