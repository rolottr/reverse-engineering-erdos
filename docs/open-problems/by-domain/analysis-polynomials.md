# Open Erdős Problems — Analysis & Polynomials

Part of the [Open Erdős Problems Catalogue](../README.md) · [Master Table](../CATALOGUE.md) · Snapshot: `2026-12-30` (Erdős Ledger `open` + `partial` release `2026-12-26`).

## Domain Summary

- **Total problems in this domain:** 5 (3 strictly open, 2 partial)
- **Tier breakdown:** Tier A: 0 · Tier B: 1 · Tier C: 4 · Tier D: 0
- **Claim state:** unclaimed: 2 · partial-claim: 0 · main-claimed: 3
- **Formalized in `google-deepmind/formal-conjectures`:** 5 / 5
- **Prizes:** 1
- **Historical domain prior:** no winning tag in the 2026-12-29 census (0/36 wins; docs/01 §6)

## Quick Index

| # | Tier | Claim State | Prize | FC | Ledger | EPAD Subs | Obstruction Class | Statement Summary |
|---:|---|---|---:|:---:|---|---:|---|---|
| [#120](#problem-120) | Tier C | `unclaimed` | USD 100 | Yes | open | 5 | Complex / Real Analytic Extremal Barrier | Asks whether, for every infinite set $A$ of reals, some set of positive measure contains no affine copy $aA+b$... |
| [#256](#problem-256) ⚠️ | Tier C | `main-claimed` | — | Yes | partial | 5 | Complex / Real Analytic Extremal Barrier | Asks for estimates of the largest $f(n)$ such that... |
| [#989](#problem-989) ⚠️ | Tier C | `main-claimed` | — | Yes | partial | 0 | Complex / Real Analytic Extremal Barrier | Asks whether the discrepancy $f(r)$ of an infinite plane sequence, measured against circles of radius $r$ and... |
| [#1045](#problem-1045) ⚠️ | Tier B | `main-claimed` | — | Yes | open | 2 | Complex / Real Analytic Extremal Barrier | Asks for the maximum of $\prod_{i\neq j}\|z_i-z_j\|$ over $z_1,\ldots,z_n\in\mathbb{C}$ with all... |
| [#1120](#problem-1120) | Tier C | `unclaimed` | — | Yes | open | 5 | Complex / Real Analytic Extremal Barrier | Asks for the shortest length of a path from $0$ to $\|z\|=1$ inside $\{z:\|f(z)\|\le1\}$, where $f$ is a monic... |

## Detailed Problem Profiles

### <a id="problem-120"></a>Problem #120

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos120.erdos_120`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `5`
- **Prize:** $100 · **Formalized:** `FormalConjectures/ErdosProblems/120.lean` · **OEIS:** None
- **Subtopics:** Combinatorics · **Obstruction class:** `Complex / Real Analytic Extremal Barrier`
- **Statement:** Asks whether, for every infinite set $A$ of reals, some set of positive measure contains no affine copy $aA+b$ with $a\neq0$.
- **Why hard:** The Erdős similarity conjecture asks whether every infinite set A ⊂ R is non-universal (avoided by some positive-measure set E under all affine maps aA+b); proved for slow-decaying and Cantor-like sets (Kolountzakis, Gao–Li–Wang), but rapidly decaying sequences (like 2^{-n^2}) resist Fourier/measure-density arguments.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Attack the canonical test case A = {2^{-n}} (geometric sequence) via multi-scale Cantor/random-tile constructions with explicit Lebesgue-measure lower bounds, or formalize new non-universal sequence classes in Lean.
- **Links:** [erdosproblems.com/120](https://www.erdosproblems.com/120) · [erdosledger.com/problems/120](https://erdosledger.com/problems/120) · [erdosproblems.ai/problems/120](https://erdosproblems.ai/problems/120) · [erdosproblemaday.com/problem/120](https://erdosproblemaday.com/problem/120) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/120.lean)

### <a id="problem-256"></a>Problem #256

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `main-claimed` · **Target clause:** `Erdos256.erdos_256`
- **Statuses:** Ledger `partial` · `teorth` `open` · `erdosproblems.ai` `solved` · EPAD submissions: `5`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/256.lean` · **OEIS:** None
- **Subtopics:** Analysis · **Obstruction class:** `Complex / Real Analytic Extremal Barrier`
- **Statement:** Asks for estimates of the largest $f(n)$ such that $\max_{\lvert z\rvert=1}\lvert\prod_i(1-z^{a_i})\rvert\geq f(n)$ for every choice of $n$ integers $1\leq a_1\leq\cdots\leq a_n$.
- **Why hard:** Determining the minimal max_{|z|=1} |∏_{i=1}^n (1 - z^{a_i})| saw the stretched-exponential guess log f(n) >> n^c disproved (Bourgain–Chang / Belov–Konyagin / recent erdosproblems.ai disproof), while pinpointing the exact sub-polynomial growth rate of log f(n) remains open.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Audit the existing disproof of log f(n) >> n^c, then optimize cyclotomic/smooth-exponent tuples (a_1,...,a_n) computationally to narrow the true order of log f(n).
- **Alert (⚠️):** Cross-tracker alert (verified 2026-12-30): erdosproblems.ai (https://erdosproblems.ai/problems/256) marks 'solved/disproved' for log f(n) >> n^c; Erdos Ledger keeps 'partial' because the sharp asymptotic order of f(n) remains open.
- **Links:** [erdosproblems.com/256](https://www.erdosproblems.com/256) · [erdosledger.com/problems/256](https://erdosledger.com/problems/256) · [erdosproblems.ai/problems/256](https://erdosproblems.ai/problems/256) · [erdosproblemaday.com/problem/256](https://erdosproblemaday.com/problem/256) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/256.lean)

### <a id="problem-989"></a>Problem #989

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `main-claimed` · **Target clause:** `Erdos989.erdos_989`
- **Statuses:** Ledger `partial` · `teorth` `solved (Lean)` · `erdosproblems.ai` `solved` · EPAD submissions: `0`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/989.lean` · **OEIS:** None
- **Subtopics:** Discrepancy · **Obstruction class:** `Complex / Real Analytic Extremal Barrier`
- **Statement:** Asks whether the discrepancy $f(r)$ of an infinite plane sequence, measured against circles of radius $r$ and their area, is always unbounded, and how fast it grows.
- **Why hard:** Unboundedness of circle discrepancy f(r) = max_C | |A ∩ C| - pi r^2 | for every planar point sequence A was proved (a 1987 lower bound gives Ω(r^{1/2 - ε}), formalized in Lean on teorth/epai), leaving the exact optimal growth rate (around r^{1/2} vs r^{1/2} (log r)^c) open.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Audit the Lean proof linked in teorth/erdosproblems; focus only on tightening the logarithmic factor between the 1987 lower bound and perturbed-lattice upper bounds.
- **Alert (⚠️):** Cross-tracker alert (verified 2026-12-30): teorth marks 'solved (Lean)' and erdosproblems.ai (https://erdosproblems.ai/problems/989) marks 'solved/answered' for unboundedness; Erdos Ledger keeps 'partial' for exact growth rate.
- **Links:** [erdosproblems.com/989](https://www.erdosproblems.com/989) · [erdosledger.com/problems/989](https://erdosledger.com/problems/989) · [erdosproblems.ai/problems/989](https://erdosproblems.ai/problems/989) · [erdosproblemaday.com/problem/989](https://erdosproblemaday.com/problem/989) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/989.lean)

### <a id="problem-1045"></a>Problem #1045

- **Tier:** `Tier B (Targeted Structural / Computational)` · **Claim state:** `main-claimed` · **Target clause:** `Erdos1045.erdos_1045`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `2`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/1045.lean` · **OEIS:** None
- **Subtopics:** Analysis · **Obstruction class:** `Complex / Real Analytic Extremal Barrier`
- **Statement:** Asks for the maximum of $\prod_{i\neq j}|z_i-z_j|$ over $z_1,\ldots,z_n\in\mathbb{C}$ with all $|z_i-z_j|\le2$, and whether a regular polygon attains it.
- **Why hard:** Maximizing prod_{i!=j} |z_i - z_j| over n complex points of diameter <= 2 (and whether a regular n-gon maximizes it): regular even polygons were disproved in Lean 4 on 2026-12-26 (spiderduckpig/erdos-1045-lean), and large-n maximizer claims are posted in Rogerhu12/Erdos1045.
- **Technical lever:** Bounded computational, algebraic, or structural sub-problem lever (see strategy_forward).
- **Strategy forward:** Audit spiderduckpig/erdos-1045-lean (https://github.com/spiderduckpig/erdos-1045-lean) and Rogerhu12/Erdos1045 (https://github.com/Rogerhu12/Erdos1045) to determine what remains open in 1045.lean (odd n and exact asymptotic Delta(n)).
- **Alert (⚠️):** Main-claim alert (verified 2026-12-30): regular even polygons disproved in Lean 4 on 2026-12-26 (https://github.com/spiderduckpig/erdos-1045-lean) and large-n maximizers claimed (https://github.com/Rogerhu12/Erdos1045); audit exact scope of 1045.lean.
- **Links:** [erdosproblems.com/1045](https://www.erdosproblems.com/1045) · [erdosledger.com/problems/1045](https://erdosledger.com/problems/1045) · [erdosproblems.ai/problems/1045](https://erdosproblems.ai/problems/1045) · [erdosproblemaday.com/problem/1045](https://erdosproblemaday.com/problem/1045) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1045.lean)

### <a id="problem-1120"></a>Problem #1120

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos1120.erdos_1120`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `5`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/1120.lean` · **OEIS:** None
- **Subtopics:** Analysis · **Obstruction class:** `Complex / Real Analytic Extremal Barrier`
- **Statement:** Asks for the shortest length of a path from $0$ to $|z|=1$ inside $\{z:|f(z)|\le1\}$, where $f$ is a monic polynomial of degree $n$ with all roots in $|z|\le1$.
- **Why hard:** Erdős–Herzog–Piranian lemniscate path-length problem: shortest path from 0 to |z| = 1 inside {z : |f(z)| <= 1} for monic degree-n f with all roots in |z| <= 1 (conjectured uniformly bounded by 2 or O(1), while general analytic bounds struggle to eliminate slow growth in n).
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Analyze harmonic-measure and subharmonic gradient-descent paths of log |f(z)| from 0 to |z| = 1, testing extremal root placements numerically to see whether path length stays bounded by 2 (or pi) uniformly in n.
- **Links:** [erdosproblems.com/1120](https://www.erdosproblems.com/1120) · [erdosledger.com/problems/1120](https://erdosledger.com/problems/1120) · [erdosproblems.ai/problems/1120](https://erdosproblems.ai/problems/1120) · [erdosproblemaday.com/problem/1120](https://erdosproblemaday.com/problem/1120) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1120.lean)
