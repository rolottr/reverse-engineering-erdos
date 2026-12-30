# Statement Fidelity & Non-Vacuity Audit (Gate G2)

Run this audit **before** investing proving budget on a target (and again after any upstream definition changes). Its purpose is to verify that the Lean 4 formal statement accurately captures Erdős's actual mathematical question and cannot be closed trivially by a formalization bug, vacuous hypothesis, or degenerate answer slot.

## Inputs

- **Problem number:** `#<N>`
- **Canonical problem text:** `https://www.erdosproblems.com/<N>` and `https://erdosledger.com/problems/<N>`
- **Pinned Lean file:** `FormalConjectures/ErdosProblems/<N>.lean` (`import FormalConjectures.ErdosProblems.«<N>»`, target `Erdos<N>.erdos_<N>`) at commit `<SHA>`
- **Existing audits:** Check `BoltonBailey/formal-conjectures-ai-review` (`audits/FormalConjectures/ErdosProblems/<N>/` and open PRs)

## 8-Point Statement Checklist

Inspect every declaration tagged `@[category research open]` in `<N>.lean` and answer all 8 checks explicitly:

1. **Quantifier order & domains:** Check every `∀` and `∃`, their nesting order, and types (`ℕ` includes `0`; check whether `n : ℕ` accidentally allows `n = 0` or `n = 1`, whether `ℕ` subtraction truncates `a - b = 0` when `a < b`, and whether integer division `/` truncates silently).
2. **Boundary & endpoint fidelity:** Verify strict vs non-strict inequalities (`<` vs `≤`), open vs closed intervals (`Set.Ioo` vs `Set.Icc`), finite vs infinite sets (`Finset` vs `Set`), and whether "sufficiently large" (`∀ᶠ n in atTop`) vs "for all $n$" matches the literature.
3. **Custom definition audit:** Unfold every local `def` in the file and its imports. Write concrete positive AND negative Lean `example` witnesses (`Witnesses.lean`) proving each predicate is neither identically `True` nor identically `False`.
4. **Blind back-translation (cross-family):** Have a seat from a **different model family**, which has seen no proof attempt and no intended summary, translate the Lean statement and unfolded definitions back into ordinary mathematical English, then compare that text line-by-line against the canonical statement.
5. **Vacuity & edge-case stress test:** Try for 10 minutes to trivially prove or trivially refute the declaration using a formalization bug (setting `n = 0`, `A = ∅`, `c = 0`, or exploiting `Nat.sub` / `0 / 0 = 0`). If a trivial exploit works, stop immediately and report a formalization bug rather than claiming a solution.
6. **Answer-slot degeneracy check:** If the file uses `answer(sorry)` (`Set ℕ → Prop`, `ℕ → ℝ`, `Set ℕ`, etc.), specify what counts as a mathematically non-degenerate answer vs a tautological `by rfl` filler or vacuous $O$-bound.
7. **Known-theorem / implication check:** Check whether any `@[category research open]` declaration is already implied by a classical theorem or by another solved Erdős problem.
8. **Multi-part alignment:** Map every declaration (`erdos_<N>`, `parts.i`, `parts.ii`, `variants.*`) to the exact subquestions in the problem statement so there is zero ambiguity about what proving one declaration settles.

## Output (`research/<N>/statement_check.md`)

- **Summary verdict:** `CLEAN` | `NEEDS_CLARIFICATION` | `FORMALIZATION_BUG` | `ALREADY_IMPLIED`
- **Declaration-by-declaration table** (`Declaration`, `Math Meaning`, `Quantifier/Nat-Sub Hazards`, `Vacuity Check`, `Back-Translation Match?`)
- **Non-vacuity witnesses:** Lean snippet or `research/<N>/Witnesses.lean` proving positive and negative small instances.
- **Recommended target declaration(s)** and exact `CLOSES` / `LEAVES` wording for `research/<N>/scorecard.md`.

## Before Finishing

Log the statement check via `tools/attempts.py`:
```sh
python3 tools/attempts.py add --problem <N> --family <openai|anthropic|google> --seat statement-checker \
  --hypothesis "Statement fidelity and non-vacuity audit of Erdos<N>.erdos_<N> at <SHA>" \
  --run "8-point statement check + blind back-translation + Witnesses.lean" \
  --result "<CLEAN|NEEDS_CLARIFICATION|FORMALIZATION_BUG|ALREADY_IMPLIED>" \
  --kept yes --commit "$(git rev-parse --short HEAD)" \
  --stage statement-check --route R0 --outcome <pass|fail> --duration-sec <SECONDS>
```
Commit `research/<N>/statement_check.md`, `Witnesses.lean` (if created), and `research/attempts.tsv` on your working branch. Keep personal paths, secrets, and private hostnames out of every committed file.
