# Seat Brief — Erdős Problem `#<N>` (Round `<k>`)

Every dispatched seat receives only the seven parts below (matching [`docs/03-optimal-multi-model-setup.md`](../../docs/03-optimal-multi-model-setup.md#the-brief)). Never include author self-verdicts for a reviewer, unfenced text fetched from the web, or history from other targets.

- **Seat / Role:** `<prover-a | prover-b | bridge | falsifier | statement-checker | referee-blind | referee-hostile>`
- **Model Family / CLI:** `<openai (codex) | anthropic (claude) | google (agy)>`
- **Round Budget:** `<N <= 4>` hours

---

## 1. CLOSES / LEAVES
```text
CLOSES:   Erdos<N>.erdos_<N>, part <...> (pinned FormalConjectures.ErdosProblems.«<N>» at <SHA>)
LEAVES:   <what stays open if this succeeds>
```

## 2. KNOWN
- **Prior work (Gate G1):** `research/<N>/prior_work.md` (dated `<YYYY-MM-DD>`, `20/20` sources checked).
- **Blackboard & Lemma Map:** Read `research/<N>/BLACKBOARD.md` and `research/<N>/LEMMA_MAP.md`.
- **Attempt log:** Run `python3 tools/attempts.py show --problem <N> --last 20`.
- **Recorded obstructions:** `<one line per dead end with smallest counterexample or link to research/<N>/obstructions/>`.

## 3. SUB-GOAL & MEASURE
- **Sub-goal:** `<one concrete, checkable deliverable for this round>`
- **MEASURE:** `<exact command whose output decides the sub-goal, e.g., tools/packet_gate.py check or tools/lean_gate.py ... printing RESULT: PASS>`

## 4. DIRECTION
- **Assigned direction:** `<positive stub (research/<N>/positive/Target.lean) | negative stub (research/<N>/negative/Disproof.lean) | literature bridge | falsifier | blind review>`.
- **Parallel status:** The opposite proof/disproof direction stays live in parallel; do not import across stubs.

## 5. PERSISTENCE
You have a bounded `<N <= 4>` hour round inside a campaign with a minimum persistence floor of **3 rounds or 12 prover-hours** before **parking a lead** (immediate override only on closure or a fatal obstruction: a proof of `target ⇒ landmark` for a named open conjecture; `landmark ⇒ target` alone is not a barrier — record it as `KNOWN`). A problem's age, an `open` label, or a missing Mathlib lemma is a task, not a wall. Test small cases with exact arithmetic before generalizing.

## 6. STOP
```text
KILL:     <specific mathematical finding>, or 48 h without a frozen Gate-0 or architecture packet
```
After minimum persistence, 3 consecutive rounds with no new `SURVIVED` lemma **park** the lead (write a `[GAP-nn]` + obstruction note; parking a lead does not end the target). `KILL` fires only on closure, a fatal obstruction (`target ⇒ landmark`), the kill finding above, or 48 h without a frozen Gate-0 or architecture packet. Stop within this round and write `prompts/obstruction-note.md` if two consecutive structural repairs fail for the same provable mathematical reason. Never poll builds or solvers in tight loops; use one blocking wait or end the turn.

## 7. OUTPUT
- **Files to write:** `<e.g., research/<N>/round_<k>_<family>.md, Lean/Python artifacts>`
- **Blackboard update:** Append `[KNOWN|TEMPLATE|CLAIM|REFUTED|SURVIVED|GAP|CLOSED|KILL-nn | YYYY-MM-DDTHH:MMZ | <family>/<role>]` to `research/<N>/BLACKBOARD.md`.
- **Attempt log:** Append one 12-column row via `python3 tools/attempts.py add ...`.
- **Evidence label:** Label all unreviewed outputs **`claimed`** until Gate G5 / G6 passes. Do not self-grade.

---

## Before Finishing

Commit your deliverables, notes, blackboard updates, and `research/attempts.tsv` on your working branch. Report the commit SHA and any pending checks. Keep personal paths, secrets, and private hostnames out of every committed file. Do not post, comment, or open external pull requests automatically.
