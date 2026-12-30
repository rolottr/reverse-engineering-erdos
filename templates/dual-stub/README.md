# Dual-Stub Lean 4 Template (`target` + `target.disproof`)

Use [`DualTarget.lean.tmpl`](DualTarget.lean.tmpl) when starting any open problem so you attack **both** proof (`P`) and disproof (`¬ P`) systematically without tunnel vision. The template uses the `.lean.tmpl` extension so every `.lean` file in the repository remains strictly `sorry`-free under `tools/release_check.py`.

> **Safety Rule:** `DualTarget.lean.tmpl` contains two intentional placeholder stubs (`target` and `target.disproof`). Together they admit `False`. Always split them into separate files and delete the unused declaration before writing any proof step, and never import one stub into the other.

## Workflow

1. **Complete Gates G1 and G2 first:**
   - Run a dated 20-source prior-work audit (`prompts/prior-work-audit.md`) and statement check (`prompts/statement-check.md`).
   - Pin `google-deepmind/formal-conjectures` at an exact commit SHA and confirm the target declaration name (for example `Erdos1169.erdos_1169` imported from `FormalConjectures.ErdosProblems.«1169»`).
   - For an `answer(sorry)` declaration, isolate the underlying proposition with your explicit answer term (`tools/lean_gate.py --answer ...`).
2. **Materialize into two isolated scratch directories:**
   - `research/<N>/positive/Target.lean`: copy `DualTarget.lean.tmpl`, replace `1169` / `Erdos1169.erdos_1169`, and **delete `target.disproof`** before writing any proof step.
   - `research/<N>/negative/Disproof.lean`: copy `DualTarget.lean.tmpl`, replace `1169` / `Erdos1169.erdos_1169`, and **delete `target`** before writing any proof step.
3. **Test small cases and boundary witnesses before generalizing (Gate G3/G4):**
   - Check small cases and boundary hypotheses with exact arithmetic (`prompts/counterexample-hunt.md` and `templates/packet/`).
   - Log every attempt (kept or reverted) via `python3 tools/attempts.py add ...` into `research/attempts.tsv` and append events to `research/<N>/BLACKBOARD.md`.
4. **Promote only the winning `sorry`-free direction to `templates/result-repo/` (Gate G6/G7):**
   - Delete the unused stub directory before packaging.
   - Verify the kernel bridge in `UpstreamCheck.lean` (`type_of% @Erdos<N>.erdos_<N>` or `¬ type_of% @Erdos<N>.erdos_<N>`), pass a one-sided mutation control, pass `leanchecker`, and confirm the out-of-band `.olean` axiom audit allows only `{propext, Classical.choice, Quot.sound}`.

## Anti-Defeatism Calibration

A problem's age, an `open` label, or a failed first tactic tells you nothing about whether the next lemma works. Start every direction with a concrete, falsifiable test:
- **Positive track:** Write the smallest useful invariant and test whether it survives the hardest extremal case.
- **Negative track:** Negate the full proposition and hunt for the smallest witness satisfying all side conditions.

When blocked, pinpoint the first unproved implication and the evidence against it, vary one hypothesis in a scratch test, isolate a finite subproblem, or pivot polarity. Never weaken the statement silently, never infer general truth from finite checks, and never treat a missing proof as evidence of ZFC independence.
