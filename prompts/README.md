# Prompts Library

Model-agnostic prompt templates for triaging, solving, falsifying, auditing, and coordinating work on open Erdős problems. Works with **OpenAI Codex CLI (`codex`)**, **Claude Code (`claude`)**, and **Antigravity CLI (`agy`)**.

Fill every `<...>` placeholder before launching a run; delete clauses that do not apply. All prompts follow the unified workspace layout (`research/<N>/...` + shared 12-column `research/attempts.tsv` managed by `tools/attempts.py`), the 8-tag blackboard grammar (`KNOWN`, `TEMPLATE`, `CLAIM`, `REFUTED`, `SURVIVED`, `GAP`, `CLOSED`, `KILL`), and Gates `G1`–`G7`.

## Prompt Index

| Prompt | Gate / Stage | Purpose | Default Role / Family |
|---|---|---|---|
| [`prior-work-audit.md`](prior-work-audit.md) | **G1** | 20-source novelty, partial-progress, stale-tag, and `NOORIG` anti-duplication audit | Triage / Bridge before starting and again on release day |
| [`triage.md`](triage.md) | **G1–G2** | Feasibility filters F0–F5, signature scorecard S1–S5, and 4-line `CLOSES / LEAVES / MEASURE / KILL` block | Triage agent (`claude` or `agy`) |
| [`statement-check.md`](statement-check.md) | **G2** | Pre-proof and pre-release audit verifying statement fidelity, non-vacuity witnesses, and blind back-translation | Different family from prover (`claude` or `agy`) |
| [`counterexample-hunt.md`](counterexample-hunt.md) | **G3–G4** | Exact-arithmetic falsification, SAT/MILP/CAS witness hunting, `--self-test-control` / `--self-test-fault`, and `packet_gate.py` | Falsifier / compute driver (`agy` or `codex`) |
| [`proving-round.md`](proving-round.md) | **Rounds 1..k** | One bounded proving or formalization round (`<= 4 h`) with 7-part brief, dual-stub split, and anti-defeatism calibration | Long-horizon prover (`codex` max effort; `claude` / `agy` secondary) |
| [`new-pathways.md`](new-pathways.md) | **Pivot / R0** | Structured barrier diagnosis, known-half mapping, and 3 orthogonal pathways with `<= 2 h` kill tests | Literature bridge / architect (`claude` or `agy`) |
| [`blackboard-protocol.md`](blackboard-protocol.md) | **Relay loop** | Leaderless multi-agent coordination rules (`KNOWN`, `TEMPLATE`, `CLAIM`, `REFUTED`, `SURVIVED`, `GAP`, `CLOSED`, `KILL`) | Every participant in a shared-blackboard relay |
| [`obstruction-note.md`](obstruction-note.md) | **Stop / Park** | Recording why a stopped route fails (with minimal defeating example) so no later run repeats it | Any stopping seat |
| [`blind-referee.md`](blind-referee.md) | **G5 (in-loop)** | Independent cross-family blind review of frozen architecture or intermediate packets (`no-objection` / `objection`) | Different model family from author |
| [`hostile-verifier.md`](hostile-verifier.md) | **G5–G7 (pre-release)** | Full 5-section adversarial audit (clean rebuild, kernel bridge, one-sided mutation control, out-of-band `.olean` audit, 20-source originality check -> `VERIFIED | PARTIAL | UNVERIFIED | REFUTED`) | One pre-release cross-family referee (blind to the in-loop `blind-referee` `no-objection` pass; two independent clean cross-family reviews total) |

---

## Anatomy of a Weak Brief vs. a Strong 7-Part Brief

Suppose you are working on an invented open problem **Problem P**: *"Prove $f(n) \le 2 g(n)$ for every $n \ge 1$."*

### Weak Brief (Avoid)
> You are a world-class mathematician. Make decisive progress on Problem P. Read the notes in the other agent's working folder. Consider $D(n) = f(n) - 2 g(n)$ and bound it by counting; this is clearly the right approach. Write a Lean file with the statement and proof. At the end report `VIABLE: YES` or `VIABLE: NO`. Keep checking the shared board every few minutes for updates.

Why this fails:
- **No closing line:** "Decisive progress" has no falsifiable finish line.
- **Self-grading:** Asking an author for `VIABLE: YES/NO` invites overconfidence; require raw evidence and let an independent referee grade.
- **Anchoring:** Dictating one mathematical idea traps the solver. Give the known *obstructions* and let the solver choose.
- **Text-checked statement:** Re-typing a statement invites silent weakening. Require a kernel-checked bridge to the pinned upstream declaration.
- **Mutable coupling:** Reading another worker's live working tree mixes unstable edits. Share pinned commits or an append-only blackboard.
- **Polling:** Polling loops burn context and tokens; use blocking waits or turn-based rounds.
- **No budget, no stop rule, no attempt log.**

### Strong 7-Part Brief (Matches [`docs/03`](../docs/03-optimal-multi-model-setup.md#the-brief) & [`templates/brief/brief.md`](../templates/brief/brief.md))
```text
1. CLOSES / LEAVES
   CLOSES: ErdosP.erdos_P for every n <= 1000 (pinned FormalConjectures.ErdosProblems.«P» at <SHA>).
   LEAVES: n > 1000 remains open.

2. KNOWN
   Prior work: research/P/prior_work.md (dated today, 20/20 ok).
   Blackboard: research/P/BLACKBOARD.md; attempt log: python3 tools/attempts.py show --problem P --last 20.
   Obstructions: greedy construction fails at n = 7 (f(7) = 5, g(7) = 2).

3. SUB-GOAL
   Prove Lemma L in Lean against ErdosP.erdos_P, or exhibit a verified counterexample.
   MEASURE: python3 tools/lean_gate.py --root research/P/positive --module Solution --theorem ErdosPProof.erdos_P --bridge UpstreamCheck:ErdosPProof.UpstreamCheck.matches_upstream --bridge-target ErdosP.erdos_P prints RESULT: PASS.

4. DIRECTION
   Seat owns the positive stub (research/P/positive/Target.lean). The disproof stub (research/P/negative/Disproof.lean) remains live in parallel.

5. PERSISTENCE
   Round budget is 4 hours; campaign minimum is 3 rounds or 12 prover-hours before parking a lead (immediate override only on closure or a fatal obstruction: a proof of target ⇒ landmark for a named open conjecture; landmark ⇒ target alone is not a barrier, record it as KNOWN). A missing Mathlib lemma is a task, not a wall. Do not conclude infeasibility before minimum effort is spent.

6. STOP
   Park the lead (write a GAP + obstruction note) after 3 consecutive rounds with no new SURVIVED lemma once minimum persistence is met; parking a lead does not end the target.
   KILL only on closure, a fatal obstruction (a proof of target ⇒ landmark for a named open conjecture; landmark ⇒ target alone is not a barrier, record it as KNOWN), the scorecard kill finding, or 48 h without a frozen Gate-0 or architecture packet.

7. OUTPUT
   Write Lean files and research/P/round_1_openai.md; append [CLAIM-nn | ...] or [REFUTED-nn | ...] to research/P/BLACKBOARD.md; log attempt via python3 tools/attempts.py add ...; label output 'claimed' until G5/G6 pass. Do not self-grade.
```

---

## Universal Before-Finishing Footer

Include this block at the bottom of every worker brief (including custom prompts):

```markdown
## Before finishing

Append blackboard updates to `research/<N>/BLACKBOARD.md`, log the attempt via `python3 tools/attempts.py add`, and commit your deliverables on your working branch. Report the commit SHA and any pending checks. Keep personal paths, secrets, and private hostnames out of every committed file. Do not post, comment, or open external pull requests automatically — leave release submission to a human review step.
```
