# Open Erdős Problems — Discrete Geometry

Part of the [Open Erdős Problems Catalogue](../README.md) · [Master Table](../CATALOGUE.md) · Snapshot: `2026-12-30` (Erdős Ledger `open` + `partial` release `2026-12-26`).

## Domain Summary

- **Total problems in this domain:** 37 (31 strictly open, 6 partial)
- **Tier breakdown:** Tier A: 1 · Tier B: 11 · Tier C: 19 · Tier D: 6
- **Claim state:** unclaimed: 23 · partial-claim: 7 · main-claimed: 7
- **Formalized in `google-deepmind/formal-conjectures`:** 35 / 37
- **Prizes:** 4
- **Historical domain prior:** geometry: 3.7% of tagged (4/108; distances: 7.3% of 55; docs/01 §6)

## Quick Index

| # | Tier | Claim State | Prize | FC | Ledger | EPAD Subs | Obstruction Class | Statement Summary |
|---:|---|---|---:|:---:|---|---:|---|---|
| [#91](#problem-91) | Tier C | `unclaimed` | — | Yes | open | 4 | Incidence Geometry & Metric Configuration Barrier | Asks whether, for large $n$, there are at least two non-similar $n$-point sets in the plane that minimize the... |
| [#102](#problem-102) ⚠️ | Tier C | `main-claimed` | — | Yes | partial | 3 | Incidence Geometry & Metric Configuration Barrier | For fixed $c>0$, at least $cn^2$ lines through four or more of $n$ planar points force the maximum number of... |
| [#103](#problem-103) | Tier C | `unclaimed` | — | Yes | open | 1 | Incidence Geometry & Metric Configuration Barrier | Asks whether the number of incongruent $n$-point sets in the plane with minimum distance $1$ and the least... |
| [#107](#problem-107) | Tier D | `unclaimed` | USD 500 | Yes | open | 4 | Incidence Geometry & Metric Configuration Barrier | Asks whether $2^{n-2}+1$ points in the plane, no three on a line, always contain the vertices of a convex $n$-gon. |
| [#130](#problem-130) ⚠️ | Tier C | `partial-claim` | — | Yes | open | 2 | Incidence Geometry & Metric Configuration Barrier | Asks how large the chromatic and clique numbers can be for the graph joining points at integer distance in an... |
| [#188](#problem-188) | Tier A | `unclaimed` | — | Yes | open | 2 | Finite Verification & Threshold-Collapse Gap | Asks for the least $k$ such that the plane can be colored red and blue with no two red points at unit distance and... |
| [#217](#problem-217) ⚠️ | Tier B | `partial-claim` | — | Yes | open | 4 | Incidence Geometry & Metric Configuration Barrier | Asks for which $n$ there are $n$ points in the plane, no three on a line and no four on a circle, that determine... |
| [#503](#problem-503) | Tier B | `unclaimed` | — | Yes | open | 3 | Incidence Geometry & Metric Configuration Barrier | Asks for the largest size of a set $A\subseteq\mathbb{R}^d$ in which every three points form an isosceles triangle. |
| [#507](#problem-507) | Tier C | `unclaimed` | — | Yes | open | 1 | Incidence Geometry & Metric Configuration Barrier | Asks to estimate the smallest area $\alpha(n)$ such that every set of $n$ points in the unit disk contains three... |
| [#508](#problem-508) | Tier D | `unclaimed` | — | Yes | open | 0 | Incidence Geometry & Metric Configuration Barrier | Asks for the fewest colors needed to color the plane so that no two points at distance $1$ share a color. |
| [#528](#problem-528) | Tier D | `unclaimed` | — | No | open | 2 | Incidence Geometry & Metric Configuration Barrier | Asks for the limiting growth rate per step, $C_k=\lim_{n\to\infty}f(n,k)^{1/n}$, of the number $f(n,k)$ of... |
| [#529](#problem-529) | Tier D | `unclaimed` | — | Yes | open | 0 | Incidence Geometry & Metric Configuration Barrier | Asks whether the expected end-to-end distance $d_k(n)$ of an $n$-step self-avoiding walk in $\mathbb{Z}^k$... |
| [#589](#problem-589) | Tier C | `unclaimed` | — | Yes | open | 4 | Incidence Geometry & Metric Configuration Barrier | Asks to estimate $g(n)$, the size of the largest subset with no three points on a line that can always be found... |
| [#604](#problem-604) ⚠️ | Tier D | `partial-claim` | USD 500 | Yes | open | 8 | Incidence Geometry & Metric Configuration Barrier | Asks whether any $n$ distinct points in the plane must include a point with $\gg n^{1-o(1)}$ distinct distances to... |
| [#634](#problem-634) | Tier B | `unclaimed` | USD 25 | Yes | open | 10 | Characterization / Answer-Slot Ambiguity | Asks for all $n$ such that some triangle can be cut into $n$ congruent triangles. |
| [#654](#problem-654) ⚠️ | Tier C | `main-claimed` | — | Yes | partial | 4 | Incidence Geometry & Metric Configuration Barrier | Among $n$ planar points with no four on a circle, some point sees more than $(1/3+c)n$ distinct distances for an... |
| [#657](#problem-657) ⚠️ | Tier C | `main-claimed` | — | Yes | open | 2 | Incidence Geometry & Metric Configuration Barrier | Asks whether $n$ planar points with no isosceles triangle must determine at least $f(n)n$ distinct distances, for... |
| [#660](#problem-660) | Tier B | `unclaimed` | — | Yes | open | 4 | Incidence Geometry & Metric Configuration Barrier | Asks whether the $n$ vertices of a convex polyhedron in $\mathbb{R}^3$ always determine at least $(1-o(1))n/2$... |
| [#661](#problem-661) | Tier C | `unclaimed` | USD 50 | Yes | open | 9 | Incidence Geometry & Metric Configuration Barrier | Asks whether, for all large $n$, two sets of $n$ planar points can have only $o(n/\sqrt{\log n})$ distinct... |
| [#668](#problem-668) ⚠️ | Tier B | `partial-claim` | — | Yes | open | 2 | Incidence Geometry & Metric Configuration Barrier | Asks whether the number of incongruent $n$-point planar sets maximizing the number of unit distances tends to... |
| [#669](#problem-669) | Tier C | `unclaimed` | — | Yes | open | 1 | Incidence Geometry & Metric Configuration Barrier | Asks for bounds on how many lines can pass through at least $k$, or through exactly $k$, of $n$ points in the... |
| [#704](#problem-704) ⚠️ | Tier C | `partial-claim` | — | Yes | open | 2 | Incidence Geometry & Metric Configuration Barrier | Asks to estimate the chromatic number of the unit distance graph in $\mathbb{R}^n$, whose edges join points at... |
| [#706](#problem-706) ⚠️ | Tier C | `main-claimed` | — | Yes | partial | 2 | Incidence Geometry & Metric Configuration Barrier | Asks for an estimate of $L(r)$, the largest chromatic number of a graph on finitely many points in $\mathbb{R}^2$... |
| [#769](#problem-769) ⚠️ | Tier C | `main-claimed` | — | Yes | partial | 4 | Incidence Geometry & Metric Configuration Barrier | Asks for bounds on the least $c(n)$ such that the $n$-dimensional unit cube splits into $k$ homothetic cubes for... |
| [#827](#problem-827) | Tier B | `unclaimed` | — | Yes | open | 42 | Incidence Geometry & Metric Configuration Barrier | Asks how many points in general position in the plane force $k$ of them whose triples all determine circles of... |
| [#831](#problem-831) | Tier B | `unclaimed` | — | Yes | open | 7 | Incidence Geometry & Metric Configuration Barrier | Asks to estimate the least number of distinct radii among circles through three of $n$ points in the plane, with... |
| [#953](#problem-953) | Tier C | `unclaimed` | — | No | open | 0 | Incidence Geometry & Metric Configuration Barrier | Asks how large the measure of a set in a disc of radius $r$ can be if no two of its points are at an integer... |
| [#959](#problem-959) | Tier C | `unclaimed` | — | Yes | open | 3 | Incidence Geometry & Metric Configuration Barrier | Asks to estimate the largest possible gap between the two highest distance multiplicities determined by a set of... |
| [#982](#problem-982) | Tier B | `unclaimed` | — | Yes | open | 12 | Incidence Geometry & Metric Configuration Barrier | Asks whether $n$ points in convex position in the plane always include a vertex with at least $\lfloor n/2\rfloor$... |
| [#1066](#problem-1066) | Tier B | `unclaimed` | — | Yes | open | 6 | Incidence Geometry & Metric Configuration Barrier | Asks to estimate $g(n)$, the largest $g$ such that every graph on $n$ points in the plane at pairwise distance at... |
| [#1082](#problem-1082) ⚠️ | Tier B | `partial-claim` | — | Yes | open | 3 | Finite Verification & Threshold-Collapse Gap | Asks whether $n$ points in the plane with no three collinear always determine at least $\lfloor n/2\rfloor$... |
| [#1084](#problem-1084) | Tier C | `unclaimed` | — | Yes | open | 4 | Incidence Geometry & Metric Configuration Barrier | Asks to estimate the largest number of pairs at distance exactly $1$ among $n$ points in $\mathbb{R}^d$ that are... |
| [#1085](#problem-1085) | Tier D | `unclaimed` | — | Yes | open | 4 | Incidence Geometry & Metric Configuration Barrier | Asks to estimate the largest number of pairs at distance exactly $1$ among $n$ points in $\mathbb{R}^d$. |
| [#1086](#problem-1086) ⚠️ | Tier B | `partial-claim` | — | Yes | open | 7 | Finite Verification & Threshold-Collapse Gap | Asks to estimate the largest number of triangles of equal area whose vertices come from a set of $n$ points in the... |
| [#1088](#problem-1088) ⚠️ | Tier C | `main-claimed` | — | Yes | partial | 4 | Incidence Geometry & Metric Configuration Barrier | Asks for estimates of the least $f_d(n)$ such that any $f_d(n)$ points in $\mathbb{R}^d$ contain $n$ points with... |
| [#1207](#problem-1207) ⚠️ | Tier C | `main-claimed` | — | Yes | partial | 1 | Incidence Geometry & Metric Configuration Barrier | Preprint arXiv:2607.05374 proves $P_2(n)<n^{1-c}$ for some $c>0$ and all large $n$, counting collinear midpoint... |
| [#1208](#problem-1208) | Tier C | `unclaimed` | — | Yes | open | 4 | Incidence Geometry & Metric Configuration Barrier | Asks for an estimate of $F_d(n)$, the largest number of points with all distances distinct that every set of $n$... |

## Detailed Problem Profiles

### <a id="problem-91"></a>Problem #91

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos91.erdos_91`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `4`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/91.lean` · **OEIS:** A186704
- **Subtopics:** Geometry, Distances · **Obstruction class:** `Incidence Geometry & Metric Configuration Barrier`
- **Statement:** Asks whether, for large $n$, there are at least two non-similar $n$-point sets in the plane that minimize the number of distinct distances.
- **Why hard:** Showing there are at least two non-similar n-point planar sets minimizing distinct distances for all large n requires exact structural characterization of minimizers (conjectured to be lattice/triangular-grid sections), which is far sharper than Guth–Katz's Ω(n / log n) asymptotic.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Probe small-n exact distinct-distance minimizers computationally to classify non-similar ties, and test perturbation lemmas on lattice minimizers to see whether local boundary moves preserve exact distance counts.
- **Links:** [erdosproblems.com/91](https://www.erdosproblems.com/91) · [erdosledger.com/problems/91](https://erdosledger.com/problems/91) · [erdosproblems.ai/problems/91](https://erdosproblems.ai/problems/91) · [erdosproblemaday.com/problem/91](https://erdosproblemaday.com/problem/91) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/91.lean)

### <a id="problem-102"></a>Problem #102

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `main-claimed` · **Target clause:** `Erdos102.erdos_102`
- **Statuses:** Ledger `partial` · `teorth` `open` · `erdosproblems.ai` `solved` · EPAD submissions: `3`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/102.lean` · **OEIS:** None
- **Subtopics:** Geometry · **Obstruction class:** `Incidence Geometry & Metric Configuration Barrier`
- **Statement:** For fixed $c>0$, at least $cn^2$ lines through four or more of $n$ planar points force the maximum number of collinear points to tend to infinity. The rate remains open.
- **Why hard:** For fixed c > 0, cn^2 4-rich lines force max collinearity h_c(n) -> ∞ (proved via Solymosi–Stojaković / Green–Tao orchard/cubic-curve methods — marked solved on erdosproblems.ai), while determining the true quantitative growth rate of h_c(n) remains open.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Focus strictly on the unclosed quantitative growth rate of h_c(n) (comparing algebraic cubic-curve constructions against Szemerédi–Trotter / polynomial-partitioning lower bounds).
- **Alert (⚠️):** Cross-tracker alert (verified 2026-12-30): erdosproblems.ai (https://erdosproblems.ai/problems/102) marks 'solved/proved' for h_c(n) -> infinity; Erdos Ledger marks 'partial' because the growth rate of h_c(n) remains open.
- **Links:** [erdosproblems.com/102](https://www.erdosproblems.com/102) · [erdosledger.com/problems/102](https://erdosledger.com/problems/102) · [erdosproblems.ai/problems/102](https://erdosproblems.ai/problems/102) · [erdosproblemaday.com/problem/102](https://erdosproblemaday.com/problem/102) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/102.lean)

### <a id="problem-103"></a>Problem #103

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos103.erdos_103`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `1`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/103.lean` · **OEIS:** None
- **Subtopics:** Geometry, Distances · **Obstruction class:** `Incidence Geometry & Metric Configuration Barrier`
- **Statement:** Asks whether the number of incongruent $n$-point sets in the plane with minimum distance $1$ and the least possible diameter tends to infinity.
- **Why hard:** Counting incongruent minimum-diameter n-point packings with pairwise distance >= 1 depends on delicate circle-packing rigidity and boundary-rattler degrees of freedom in optimal hexagonal clusters, lacking a global characterization of optimal diameters.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Attempt a constructive proof that optimal-diameter packings for large n admit unboundedly many boundary rattlers or reflection-asymmetric defect swaps (giving h(n) -> ∞ without needing exact diameter values).
- **Links:** [erdosproblems.com/103](https://www.erdosproblems.com/103) · [erdosledger.com/problems/103](https://erdosledger.com/problems/103) · [erdosproblems.ai/problems/103](https://erdosproblems.ai/problems/103) · [erdosproblemaday.com/problem/103](https://erdosproblemaday.com/problem/103) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/103.lean)

### <a id="problem-107"></a>Problem #107

- **Tier:** `Tier D (Landmark Wall)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos107.erdos_107`
- **Statuses:** Ledger `open` · `teorth` `falsifiable` · `erdosproblems.ai` `open` · EPAD submissions: `4`
- **Prize:** $500 · **Formalized:** `FormalConjectures/ErdosProblems/107.lean` · **OEIS:** A000051
- **Subtopics:** Geometry, Convexity, convex · **Obstruction class:** `Incidence Geometry & Metric Configuration Barrier`
- **Statement:** Asks whether $2^{n-2}+1$ points in the plane, no three on a line, always contain the vertices of a convex $n$-gon.
- **Why hard:** The Erdős–Szekeres Happy Ending exact conjecture f(n) = 2^{n-2} + 1 (known upper bounds reach 2^{n + O(√(n log n))}) requires eliminating the sub-exponential multiplicative error in cup-cap/order-type decompositions, while exact SAT verification currently stops at n = 6 (17 points).
- **Technical lever:** Landmark barrier; restricted to conditional theorems, finite ranges, or sub-regimes.
- **Strategy forward:** Target exact SAT/order-type verification for n = 7 (33 points) using symmetry-breaking and canonical signotopes, or tighten the O(√(n log n)) exponent via improved Ramsey/positive-fraction theorems.
- **Links:** [erdosproblems.com/107](https://www.erdosproblems.com/107) · [erdosledger.com/problems/107](https://erdosledger.com/problems/107) · [erdosproblems.ai/problems/107](https://erdosproblems.ai/problems/107) · [erdosproblemaday.com/problem/107](https://erdosproblemaday.com/problem/107) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/107.lean)

### <a id="problem-130"></a>Problem #130

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `partial-claim` · **Target clause:** `Clique number of integer-distance plane graphs in general position (unformalized in 130.lean@384a0d0e; infinite chromatic number solved upstream)`
- **Statuses:** Ledger `open` · `teorth` `open (Lean)` · `erdosproblems.ai` `open` · EPAD submissions: `2`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/130.lean` · **OEIS:** None
- **Subtopics:** Graph theory, Chromatic number · **Obstruction class:** `Incidence Geometry & Metric Configuration Barrier`
- **Statement:** Asks how large the chromatic and clique numbers can be for the graph joining points at integer distance in an infinite plane set with no three points on a line and no four on a circle.
- **Why hard:** FormalConjectures/ErdosProblems/130.lean marks Erdos130.erdos_130 (existence of an infinite general-position planar set with infinite integer-distance chromatic number) as research solved (williamjblair/lean-proofs), leaving open the clique-number question: how large a complete integer-distance subgraph can exist with no 3 collinear and no 4 concyclic points, where intersecting integer-difference hyperbolas severely restrict configurations.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Do not re-prove the infinite-chromatic-number declaration Erdos130.erdos_130 (already marked solved upstream); target the remaining open clique-number question (maximum finite clique size or existence of arbitrarily large cliques in general position), checking exact algebraic distances in Lean 4.
- **Alert (⚠️):** Partial-claim alert (verified 2026-12-30): FormalConjectures/ErdosProblems/130.lean (https://github.com/google-deepmind/formal-conjectures/blob/384a0d0e79b08027ae992a3feda8fa75c794806a/FormalConjectures/ErdosProblems/130.lean) marks Erdos130.erdos_130 (infinite chromatic number) research solved with a Lean 4 formal proof (https://github.com/williamjblair/lean-proofs/blob/4f915a323443bfb1709a6805a013812016dca88a/starfleet/erdos-130/Research/Basic.lean); how large the clique number can be remains open.
- **Links:** [erdosproblems.com/130](https://www.erdosproblems.com/130) · [erdosledger.com/problems/130](https://erdosledger.com/problems/130) · [erdosproblems.ai/problems/130](https://erdosproblems.ai/problems/130) · [erdosproblemaday.com/problem/130](https://erdosproblemaday.com/problem/130) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/130.lean)

### <a id="problem-188"></a>Problem #188

- **Tier:** `Tier A (High AI/Hybrid Tractability)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos188.erdos_188`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `2`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/188.lean` · **OEIS:** None
- **Subtopics:** Geometry, Ramsey theory · **Obstruction class:** `Finite Verification & Threshold-Collapse Gap`
- **Statement:** Asks for the least $k$ such that the plane can be colored red and blue with no two red points at unit distance and no blue $k$-term progression with step $1$. If the step is left free, Erdős and Graham's question has no finite answer.
- **Why hard:** 2026 results (tracked at erdosproblems.com/188 and plasma-ai/erdos) narrowed the minimal k for red/blue plane colorings (no unit-distance red pair, no unit-step blue k-AP) from [5, 10^7] down to the explicit finite window 8 <= k <= 42, exposing the remaining gap to MILP and SAT certification.
- **Technical lever:** Explicit finite integer window 8 <= k <= 42; MILP red-packing upper bounds paired with DRAT-certified SAT lower bounds over Q(sqrt(3), sqrt(11)).
- **Strategy forward:** Dual compute-first strike: (1) optimize rotated hexagonal/strip/disk red packings via MILP to push the upper bound well below 42; (2) encode unit-distance + collinear-AP gadgets in Q(√3, √11, ...) into CaDiCaL/Kissat with DRAT proofs to raise the lower bound above 8, closing to exact IsLeast in Lean.
- **Links:** [erdosproblems.com/188](https://www.erdosproblems.com/188) · [erdosledger.com/problems/188](https://erdosledger.com/problems/188) · [erdosproblems.ai/problems/188](https://erdosproblems.ai/problems/188) · [erdosproblemaday.com/problem/188](https://erdosproblemaday.com/problem/188) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/188.lean)

### <a id="problem-217"></a>Problem #217

- **Tier:** `Tier B (Targeted Structural / Computational)` · **Claim state:** `partial-claim` · **Target clause:** `Erdos217.erdos_217`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `4`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/217.lean` · **OEIS:** None
- **Subtopics:** Geometry, Distances · **Obstruction class:** `Incidence Geometry & Metric Configuration Barrier`
- **Statement:** Asks for which $n$ there are $n$ points in the plane, no three on a line and no four on a circle, that determine $n-1$ distinct distances, the $i$th of which occurs $i$ times.
- **Why hard:** Classifying all n admitting planar crescent configurations (no 3 collinear, no 4 concyclic, i-th distance occurs i times; known up to n = 8) just saw finiteness proved in Lean 4 in Dec 2026 (`PALOMAR-2026-12-24-000240`, corollary of #98), leaving only the exact finite list of valid n >= 9.
- **Technical lever:** Bounded computational, algebraic, or structural sub-problem lever (see strategy_forward).
- **Strategy forward:** Verify `PALOMAR-2026-12-24-000240` for finiteness, then make the finiteness bound effective and exhaust remaining small n >= 9 via algebraic/Groebner + SAT distance-multiplicity constraints.
- **Alert (⚠️):** Partial-claim alert (verified 2026-12-30): finiteness of planar crescent sizes (#217 via #98) is registered on Palomar (PALOMAR-2026-12-24-000240, 2026-12-24, https://data.palomar-registry.org/api/v1/results?id=PALOMAR-2026-12-24-000240); exact classification of all valid n remains open.
- **Links:** [erdosproblems.com/217](https://www.erdosproblems.com/217) · [erdosledger.com/problems/217](https://erdosledger.com/problems/217) · [erdosproblems.ai/problems/217](https://erdosproblems.ai/problems/217) · [erdosproblemaday.com/problem/217](https://erdosproblemaday.com/problem/217) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/217.lean)

### <a id="problem-503"></a>Problem #503

- **Tier:** `Tier B (Targeted Structural / Computational)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos503.erdos_503`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `3`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/503.lean` · **OEIS:** A175769
- **Subtopics:** Geometry, Distances · **Obstruction class:** `Incidence Geometry & Metric Configuration Barrier`
- **Statement:** Asks for the largest size of a set $A\subseteq\mathbb{R}^d$ in which every three points form an isosceles triangle.
- **Why hard:** Determining the largest isosceles-only point set A ⊆ R^d (every 3 points form an isosceles triangle; known exact for d <= 8 via Blokhuis/Lisoněk/Weimar, general upper bound (d+1)(d+2)/2 from polynomial method vs Ω(d^2) lower bound from 2-distance spherical sets) sits right at a sharp algebraic-vs-geometric constant gap.
- **Technical lever:** Bounded computational, algebraic, or structural sub-problem lever (see strategy_forward).
- **Strategy forward:** Push exact small-d determinations (d = 9, 10) via spherical two-distance / SDP / SAT constructions with exact algebraic coordinates, and tighten the quadratic coefficient between 1/2 d^2 and d^2.
- **Links:** [erdosproblems.com/503](https://www.erdosproblems.com/503) · [erdosledger.com/problems/503](https://erdosledger.com/problems/503) · [erdosproblems.ai/problems/503](https://erdosproblems.ai/problems/503) · [erdosproblemaday.com/problem/503](https://erdosproblemaday.com/problem/503) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/503.lean)

### <a id="problem-507"></a>Problem #507

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos507.erdos_507.equivalent / lower / upper`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `1`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/507.lean` · **OEIS:** None
- **Subtopics:** Geometry · **Obstruction class:** `Incidence Geometry & Metric Configuration Barrier`
- **Statement:** Asks to estimate the smallest area $\alpha(n)$ such that every set of $n$ points in the unit disk contains three points forming a triangle of area at most $\alpha(n)$.
- **Why hard:** Heilbronn's triangle problem (largest minimal triangle area alpha(n) among n points in the unit disk; the 1982 lower bound gives Omega(log n / n^2), the 2023 arXiv:2305.18253 preprint broke the 8/7 barrier, and the 2024/2025 Inventiones incidence bound improved the upper bound to n^(-7/6 + o(1))) requires sharp incidence and hypergraph-independence bounds in planar geometry. An unrefereed 2026 openai/math preprint also claims a power improvement on the lower bound (variants.lower_power).
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Target Erdos507.erdos_507.upper (beating upperBarrier = n^(-7/6)) or independently check the unrefereed openai/math lower-bound claim for Erdos507.erdos_507.variants.lower_power, or test small-n optimal configurations computationally.
- **Links:** [erdosproblems.com/507](https://www.erdosproblems.com/507) · [erdosledger.com/problems/507](https://erdosledger.com/problems/507) · [erdosproblems.ai/problems/507](https://erdosproblems.ai/problems/507) · [erdosproblemaday.com/problem/507](https://erdosproblemaday.com/problem/507) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/507.lean)

### <a id="problem-508"></a>Problem #508

- **Tier:** `Tier D (Landmark Wall)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos508.HadwigerNelsonProblem`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `0`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/508.lean` · **OEIS:** None
- **Subtopics:** Geometry, Ramsey theory · **Obstruction class:** `Incidence Geometry & Metric Configuration Barrier`
- **Statement:** Asks for the fewest colors needed to color the plane so that no two points at distance $1$ share a color.
- **Why hard:** The Hadwiger–Nelson problem (chromatic number of the unit-distance graph of R^2, bracketed in {5, 6, 7} since de Grey's 2018 5-chromatic graph) sits at a famously hard geometric-coloring wall: proving chi >= 6 needs a huge subtle unit-distance graph, while proving chi <= 6 or 5 needs an ingenious periodic plane tiling.
- **Technical lever:** Landmark barrier; restricted to conditional theorems, finite ranges, or sub-regimes.
- **Strategy forward:** Target bounded compute attacks: (1) SAT/local-search hunting for a 6-chromatic unit-distance subgraph inside dense algebraic point clouds in Q(√3, √5, √11, ...); (2) periodic/aperiodic 6-coloring optimization of the plane.
- **Links:** [erdosproblems.com/508](https://www.erdosproblems.com/508) · [erdosledger.com/problems/508](https://erdosledger.com/problems/508) · [erdosproblems.ai/problems/508](https://erdosproblems.ai/problems/508) · [erdosproblemaday.com/problem/508](https://erdosproblemaday.com/problem/508) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/508.lean)

### <a id="problem-528"></a>Problem #528

- **Tier:** `Tier D (Landmark Wall)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos #528 (unformalized)`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `2`
- **Prize:** — · **Formalized:** Unformalized · **OEIS:** A387897, A156816
- **Subtopics:** Geometry · **Obstruction class:** `Incidence Geometry & Metric Configuration Barrier`
- **Statement:** Asks for the limiting growth rate per step, $C_k=\lim_{n\to\infty}f(n,k)^{1/n}$, of the number $f(n,k)$ of self-avoiding walks of $n$ steps from the origin in $\mathbb{Z}^k$.
- **Why hard:** Determining the connective constant C_k = lim f(n, k)^{1/n} for self-avoiding walks in Z^k (solved in 2012 only for the hexagonal lattice √(2+√2), completely open for Z^2, Z^3, ...) is a famous statistical-physics wall lacking parafermionic observables on hypercubic lattices.
- **Technical lever:** Landmark barrier; restricted to conditional theorems, finite ranges, or sub-regimes.
- **Strategy forward:** Treat exact closed forms for Z^k as a landmark physics/combinatorics wall; restrict work to rigorous bridge-decomposition upper/lower numerical bounds verified in Lean.
- **Links:** [erdosproblems.com/528](https://www.erdosproblems.com/528) · [erdosledger.com/problems/528](https://erdosledger.com/problems/528) · [erdosproblems.ai/problems/528](https://erdosproblems.ai/problems/528) · [erdosproblemaday.com/problem/528](https://erdosproblemaday.com/problem/528)

### <a id="problem-529"></a>Problem #529

- **Tier:** `Tier D (Landmark Wall)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos529.erdos_529.parts.i / Erdos529.erdos_529.parts.ii`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `0`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/529.lean` · **OEIS:** None
- **Subtopics:** Geometry, Probability · **Obstruction class:** `Incidence Geometry & Metric Configuration Barrier`
- **Statement:** Asks whether the expected end-to-end distance $d_k(n)$ of an $n$-step self-avoiding walk in $\mathbb{Z}^k$ satisfies $d_2(n)/n^{1/2}\to\infty$, and $d_k(n)\ll n^{1/2}$ for every $k\ge3$.
- **Why hard:** Proving mean end-to-end distance d_2(n)/n^{1/2} -> ∞ (conjectured ~ n^{3/4}) and d_k(n) << n^{1/2} for k >= 3 (proved for k >= 5 via Hara–Slade lace expansion; k = 2, 3, 4 are wide open) is a premier probability/statistical-mechanics wall.
- **Technical lever:** Landmark barrier; restricted to conditional theorems, finite ranges, or sub-regimes.
- **Strategy forward:** Treat k = 2, 3, 4 as landmark lace-expansion / conformal-invariance walls; do not attempt with short AI proofs.
- **Links:** [erdosproblems.com/529](https://www.erdosproblems.com/529) · [erdosledger.com/problems/529](https://erdosledger.com/problems/529) · [erdosproblems.ai/problems/529](https://erdosproblems.ai/problems/529) · [erdosproblemaday.com/problem/529](https://erdosproblemaday.com/problem/529) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/529.lean)

### <a id="problem-589"></a>Problem #589

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos589.erdos_589`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `4`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/589.lean` · **OEIS:** None
- **Subtopics:** Geometry · **Obstruction class:** `Incidence Geometry & Metric Configuration Barrier`
- **Statement:** Asks to estimate $g(n)$, the size of the largest subset with no three points on a line that can always be found among $n$ points in the plane with no four on a line.
- **Why hard:** Estimating the largest no-3-collinear subset g(n) guaranteed in any n planar points with no 4 collinear (hypergraph-independence bounds give Ω(√(n log n)) from below, vs o(n) from above via orchard-type constructions) leaves a massive gap between √(n log n) and o(n).
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Explore whether hypergraph-container / Rödl-nibble or probabilistic incidence constructions beat the √(n log n) lower bound or produce denser 3-rich point-line configurations with no 4 collinear to sharpen the upper bound.
- **Links:** [erdosproblems.com/589](https://www.erdosproblems.com/589) · [erdosledger.com/problems/589](https://erdosledger.com/problems/589) · [erdosproblems.ai/problems/589](https://erdosproblems.ai/problems/589) · [erdosproblemaday.com/problem/589](https://erdosproblemaday.com/problem/589) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/589.lean)

### <a id="problem-604"></a>Problem #604

- **Tier:** `Tier D (Landmark Wall)` · **Claim state:** `partial-claim` · **Target clause:** `Erdos604.erdos_604.variants.sqrt_log / variants.average`
- **Statuses:** Ledger `open` · `teorth` `open (Lean)` · `erdosproblems.ai` `open` · EPAD submissions: `8`
- **Prize:** $500 · **Formalized:** `FormalConjectures/ErdosProblems/604.lean` · **OEIS:** None
- **Subtopics:** Geometry, Distances · **Obstruction class:** `Incidence Geometry & Metric Configuration Barrier`
- **Statement:** Asks whether any $n$ distinct points in the plane must include a point with $\gg n^{1-o(1)}$ distinct distances to the others.
- **Why hard:** In FormalConjectures/ErdosProblems/604.lean, the weak pinned distinct-distance bound n^(1 - o(1)) (Erdos604.erdos_604) is marked research solved (openai/math preprint formalized in MendozaLab/erdos-experiments), while the sharper n / sqrt(log n) bound (Erdos604.erdos_604.variants.sqrt_log) and average pinned sum (Erdos604.erdos_604.variants.average) remain open landmark barriers beyond total-quadruple Elekes-Sharir methods.
- **Technical lever:** Landmark barrier; restricted to conditional theorems, finite ranges, or sub-regimes.
- **Strategy forward:** Do not target Erdos604.erdos_604 (already marked solved upstream); treat variants.sqrt_log and variants.average as frontier incidence-geometry walls, focusing on logarithmic-factor improvements or conditional pinned-circle partitioning bounds.
- **Alert (⚠️):** Partial-claim alert (verified 2026-12-30): FormalConjectures/ErdosProblems/604.lean (https://github.com/google-deepmind/formal-conjectures/blob/384a0d0e79b08027ae992a3feda8fa75c794806a/FormalConjectures/ErdosProblems/604.lean) marks the weak n^(1-o(1)) declaration Erdos604.erdos_604 research solved (openai/math preprint + Lean formalization in MendozaLab/erdos-experiments); stronger declarations variants.sqrt_log (n/sqrt(log n)) and variants.average remain research open.
- **Links:** [erdosproblems.com/604](https://www.erdosproblems.com/604) · [erdosledger.com/problems/604](https://erdosledger.com/problems/604) · [erdosproblems.ai/problems/604](https://erdosproblems.ai/problems/604) · [erdosproblemaday.com/problem/604](https://erdosproblemaday.com/problem/604) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/604.lean)

### <a id="problem-634"></a>Problem #634

- **Tier:** `Tier B (Targeted Structural / Computational)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos634.erdos_634`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `10`
- **Prize:** $25 · **Formalized:** `FormalConjectures/ErdosProblems/634.lean` · **OEIS:** A005792
- **Subtopics:** Geometry · **Obstruction class:** `Characterization / Answer-Slot Ambiguity`
- **Statement:** Asks for all $n$ such that some triangle can be cut into $n$ congruent triangles.
- **Why hard:** Classifying all n such that some triangle dissects into n congruent triangles (literature constructions establish infinite families including squares, sums of two squares, 2k^2, 3k^2, and angle-equation obstructions rule out n = 7, 11, leaving specific prime and composite classes governed by cyclotomic cosine equations).
- **Technical lever:** Bounded computational, algebraic, or structural sub-problem lever (see strategy_forward).
- **Strategy forward:** Combine algebraic-number-theory angle obstructions with automated tiling/SAT search at the smallest unresolved integers n to either discover a sporadic dissection or extend impossibility proofs in Lean.
- **Links:** [erdosproblems.com/634](https://www.erdosproblems.com/634) · [erdosledger.com/problems/634](https://erdosledger.com/problems/634) · [erdosproblems.ai/problems/634](https://erdosproblems.ai/problems/634) · [erdosproblemaday.com/problem/634](https://erdosproblemaday.com/problem/634) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/634.lean)

### <a id="problem-654"></a>Problem #654

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `main-claimed` · **Target clause:** `Erdos654.erdos_654.variants.general_position_one_sub_eps / Erdos654.erdos_654.variants.erdos_pach`
- **Statuses:** Ledger `partial` · `teorth` `open` · `erdosproblems.ai` `solved` · EPAD submissions: `4`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/654.lean` · **OEIS:** None
- **Subtopics:** Geometry, Distances · **Obstruction class:** `Incidence Geometry & Metric Configuration Barrier`
- **Statement:** Among $n$ planar points with no four on a circle, some point sees more than $(1/3+c)n$ distinct distances for an absolute $c>0$ and all large $n$. For $n=4m$ with $m\ge10$, every point can see fewer than $3m$.
- **Why hard:** For n planar points with no 4 concyclic, the existence of a point with > (1/3 + c)n distinct distances was recently settled (erdosproblems.ai marks solved/answered, and < 3n/4 is known via n = 4m constructions), while determining the true maximal f(n) up to (1 - o(1))n vs c n remains open.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Audit the recent (1/3 + c)n proof and < 3n/4 construction on erdosproblems.ai, then optimize 4-concyclic-free algebraic/lattice configurations to tighten the upper constant below 3/4.
- **Alert (⚠️):** Cross-tracker alert (verified 2026-12-30): erdosproblems.ai (https://erdosproblems.ai/problems/654) marks 'solved/answered' for the > (1/3+c)n clause and refutation of > 3n/4; Erdos Ledger keeps 'partial' because the sharp asymptotic of f(n) remains open.
- **Links:** [erdosproblems.com/654](https://www.erdosproblems.com/654) · [erdosledger.com/problems/654](https://erdosledger.com/problems/654) · [erdosproblems.ai/problems/654](https://erdosproblems.ai/problems/654) · [erdosproblemaday.com/problem/654](https://erdosproblemaday.com/problem/654) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/654.lean)

### <a id="problem-657"></a>Problem #657

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `main-claimed` · **Target clause:** `Erdos657.erdos_657`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `2`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/657.lean` · **OEIS:** None
- **Subtopics:** Geometry, Distances · **Obstruction class:** `Incidence Geometry & Metric Configuration Barrier`
- **Statement:** Asks whether $n$ planar points with no isosceles triangle must determine at least $f(n)n$ distinct distances, for some $f(n)\to\infty$.
- **Why hard:** Showing n planar points with no isosceles triangles determine >= f(n) n distinct distances (f(n) -> infinity) has a standalone Lean 4 proof published on 2026-12-24 (DavidAvezzano/erdos-657-lean, Hexagon 2612.05373v1). Treat as main-claimed pending independent kernel replay and bridge verification.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Audit DavidAvezzano/erdos-657-lean (https://github.com/DavidAvezzano/erdos-657-lean) via fresh kernel replay and FormalConjectures bridge check rather than launching an independent proof attempt.
- **Alert (⚠️):** Main-claim alert (verified 2026-12-30): standalone Lean 4 proof published 2026-12-24 (https://github.com/DavidAvezzano/erdos-657-lean, https://hexagonmath.org/2612.05373v1); verify independently before treating as open.
- **Links:** [erdosproblems.com/657](https://www.erdosproblems.com/657) · [erdosledger.com/problems/657](https://erdosledger.com/problems/657) · [erdosproblems.ai/problems/657](https://erdosproblems.ai/problems/657) · [erdosproblemaday.com/problem/657](https://erdosproblemaday.com/problem/657) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/657.lean)

### <a id="problem-660"></a>Problem #660

- **Tier:** `Tier B (Targeted Structural / Computational)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos660.erdos_660`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `4`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/660.lean` · **OEIS:** None
- **Subtopics:** Geometry, Distances, Convexity, convex · **Obstruction class:** `Incidence Geometry & Metric Configuration Barrier`
- **Statement:** Asks whether the $n$ vertices of a convex polyhedron in $\mathbb{R}^3$ always determine at least $(1-o(1))n/2$ distinct distances.
- **Why hard:** Showing the n vertices of a convex polyhedron in R^3 determine >= (1 - o(1)) n/2 distinct distances (analogous to Altman's floor(n/2) theorem in R^2; known >= Ω(n^{1/3}) or similar in 3D via Steinitz/sphere projections) suffers from non-planar cyclic distance symmetries on polyhedral shells.
- **Technical lever:** Bounded computational, algebraic, or structural sub-problem lever (see strategy_forward).
- **Strategy forward:** Analyze whether projecting onto nearest-neighbor/farthest-neighbor Voronoi faces or using 3D convexity + circular/spherical section bounds (ruling out > 2 equidistant vertices on opposite caps) lifts Altman's planar proof to R^3.
- **Links:** [erdosproblems.com/660](https://www.erdosproblems.com/660) · [erdosledger.com/problems/660](https://erdosledger.com/problems/660) · [erdosproblems.ai/problems/660](https://erdosproblems.ai/problems/660) · [erdosproblemaday.com/problem/660](https://erdosproblemaday.com/problem/660) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/660.lean)

### <a id="problem-661"></a>Problem #661

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos661.erdos_661`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `9`
- **Prize:** $50 · **Formalized:** `FormalConjectures/ErdosProblems/661.lean` · **OEIS:** A186704
- **Subtopics:** Geometry, Distances · **Obstruction class:** `Incidence Geometry & Metric Configuration Barrier`
- **Statement:** Asks whether, for all large $n$, two sets of $n$ planar points can have only $o(n/\sqrt{\log n})$ distinct distances between the two sets.
- **Why hard:** Asking for two n-point sets X, Y ⊂ R^2 with only o(n / √(log n)) bipartite distinct distances (beating the √n × √n integer grid, which gives Θ(n / √(log n)) by Landau's theorem) requires a genuinely non-lattice planar bipartite distance structure avoiding Guth–Katz energy bounds.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Test algebraic bipartite grids on quadrics/hyperbolas or projected higher-dimensional lattices to check if bipartite distances can beat n/√(log n), or adapt Guth–Katz's Elekes–Sharir line-incidence bound directly to bipartite quadruples.
- **Links:** [erdosproblems.com/661](https://www.erdosproblems.com/661) · [erdosledger.com/problems/661](https://erdosledger.com/problems/661) · [erdosproblems.ai/problems/661](https://erdosproblems.ai/problems/661) · [erdosproblemaday.com/problem/661](https://erdosproblemaday.com/problem/661) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/661.lean)

### <a id="problem-668"></a>Problem #668

- **Tier:** `Tier B (Targeted Structural / Computational)` · **Claim state:** `partial-claim` · **Target clause:** `Erdos668.erdos_668.parts.i`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `2`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/668.lean` · **OEIS:** A385657
- **Subtopics:** Geometry, Distances · **Obstruction class:** `Incidence Geometry & Metric Configuration Barrier`
- **Statement:** Asks whether the number of incongruent $n$-point planar sets maximizing the number of unit distances tends to infinity, and whether it exceeds $1$ for every $n>3$.
- **Why hard:** Asks whether the number of incongruent n-point planar sets maximizing unit distances tends to infinity (and exceeds 1 for n > 4; note that at n = 4 the unique 5-unit-edge maximizer is two equilateral triangles sharing an edge, so any claim for n > 3 fails at n = 4). Tracker reports note continuum-many maximizers at specific small n (6, 8, 9, 12, 21) via rigid-hinge/rhombus deformations.
- **Technical lever:** Bounded computational, algebraic, or structural sub-problem lever (see strategy_forward).
- **Strategy forward:** Verify the exact n threshold in FormalConjectures/ErdosProblems/668.lean (n > 4 vs n > 3, noting n = 4 is unique); for n >= 5 and n -> infinity, test hinge-reflection and boundary-vertex-swapping lemmas on optimal unit-distance graphs.
- **Alert (⚠️):** Partial-claim alert (verified 2026-12-30): FormalConjectures/ErdosProblems/668.lean (https://github.com/google-deepmind/formal-conjectures/blob/384a0d0e79b08027ae992a3feda8fa75c794806a/FormalConjectures/ErdosProblems/668.lean) marks Erdos668.erdos_668.parts.ii (strictly > 1 for all n > 3) research solved via variants.four_points (unique 5-unit-edge maximizer at n = 4); Erdos668.erdos_668.parts.i (unboundedness as n -> infinity) remains open.
- **Links:** [erdosproblems.com/668](https://www.erdosproblems.com/668) · [erdosledger.com/problems/668](https://erdosledger.com/problems/668) · [erdosproblems.ai/problems/668](https://erdosproblems.ai/problems/668) · [erdosproblemaday.com/problem/668](https://erdosproblemaday.com/problem/668) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/668.lean)

### <a id="problem-669"></a>Problem #669

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos669.erdos_669.parts.i / Erdos669.erdos_669.parts.ii`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `1`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/669.lean` · **OEIS:** A003035, A006065, A008997
- **Subtopics:** Geometry · **Obstruction class:** `Incidence Geometry & Metric Configuration Barrier`
- **Statement:** Asks for bounds on how many lines can pass through at least $k$, or through exactly $k$, of $n$ points in the plane.
- **Why hard:** Determining the exact asymptotic limits lim F_k(n)/n^2 and lim f_k(n)/n^2 for max k-rich lines (exact or >= k points) generalizes the Orchard Planting Problem (k = 3 settled asymptotically at n^2/6) to all k >= 4, where cubic-curve / elliptic-group constructions fail to be tight.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Focus on k = 4 (where best lower bounds come from Solymosi–Stojaković / projective configurations and upper bounds from Melchior/Szemerédi–Trotter); avoid the full general-k exact limit.
- **Links:** [erdosproblems.com/669](https://www.erdosproblems.com/669) · [erdosledger.com/problems/669](https://erdosledger.com/problems/669) · [erdosproblems.ai/problems/669](https://erdosproblems.ai/problems/669) · [erdosproblemaday.com/problem/669](https://erdosproblemaday.com/problem/669) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/669.lean)

### <a id="problem-704"></a>Problem #704

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `partial-claim` · **Target clause:** `Erdos704.erdos_704.parts.ii`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `2`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/704.lean` · **OEIS:** None
- **Subtopics:** Graph theory, Geometry, Chromatic number · **Obstruction class:** `Incidence Geometry & Metric Configuration Barrier`
- **Statement:** Asks to estimate the chromatic number of the unit distance graph in $\mathbb{R}^n$, whose edges join points at distance exactly $1$.
- **Why hard:** Estimating the chromatic number chi(G_n) of the unit-distance graph in R^n (modular intersection theorems give the Frankl–Wilson exponential lower bound (1.207...)^n; lattice tilings give a 3^n upper bound; existence of lim chi(G_n)^{1/n} is open) lacks submultiplicative/supermultiplicative tiling control.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Explore whether product-graph / sphere-packing lattice colorings improve the upper base below 3 (or push the known 1.239 lower base higher), or test whether a clean Fekete-like subadditivity inequality establishes existence of the limit.
- **Alert (⚠️):** Partial-claim alert (verified 2026-12-30): FormalConjectures/ErdosProblems/704.lean (https://github.com/google-deepmind/formal-conjectures/blob/384a0d0e79b08027ae992a3feda8fa75c794806a/FormalConjectures/ErdosProblems/704.lean) marks erdos_704.parts.i as research solved; upstream formal_proof: https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-13-000008; remaining open upstream declaration(s): erdos_704.parts.ii.
- **Links:** [erdosproblems.com/704](https://www.erdosproblems.com/704) · [erdosledger.com/problems/704](https://erdosledger.com/problems/704) · [erdosproblems.ai/problems/704](https://erdosproblems.ai/problems/704) · [erdosproblemaday.com/problem/704](https://erdosproblemaday.com/problem/704) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/704.lean)

### <a id="problem-706"></a>Problem #706

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `main-claimed` · **Target clause:** `Erdos706.erdos_706`
- **Statuses:** Ledger `partial` · `teorth` `open` · `erdosproblems.ai` `solved` · EPAD submissions: `2`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/706.lean` · **OEIS:** None
- **Subtopics:** Graph theory, Chromatic number · **Obstruction class:** `Incidence Geometry & Metric Configuration Barrier`
- **Statement:** Asks for an estimate of $L(r)$, the largest chromatic number of a graph on finitely many points in $\mathbb{R}^2$ whose edges join pairs at one of $r$ prescribed distances, and whether $L(r)\le r^{O(1)}$.
- **Why hard:** Bounding the max chromatic number L(r) of r-distance planar graphs saw the polynomial conjecture L(r) <= r^{O(1)} disproved (erdosproblems.ai marks solved/disproved via Frankl–Wilson / Raigorodskii-style high-dimensional embeddings into R^2 using algebraic independence of square roots), while sharp growth of L(r) remains open.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Audit the disproof of L(r) <= r^{O(1)} on erdosproblems.ai; focus any new work solely on tightening the superpolynomial exponent of L(r).
- **Alert (⚠️):** Cross-tracker alert (verified 2026-12-30): erdosproblems.ai (https://erdosproblems.ai/problems/706) marks 'solved/disproved' for L(r) <= r^(O(1)); Erdos Ledger keeps 'partial' because the sharp order of L(r) remains open.
- **Links:** [erdosproblems.com/706](https://www.erdosproblems.com/706) · [erdosledger.com/problems/706](https://erdosledger.com/problems/706) · [erdosproblems.ai/problems/706](https://erdosproblems.ai/problems/706) · [erdosproblemaday.com/problem/706](https://erdosproblemaday.com/problem/706) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/706.lean)

### <a id="problem-769"></a>Problem #769

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `main-claimed` · **Target clause:** `Erdos769.erdos_769`
- **Statuses:** Ledger `partial` · `teorth` `open (Lean)` · `erdosproblems.ai` `solved` · EPAD submissions: `4`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/769.lean` · **OEIS:** A014544
- **Subtopics:** Number theory, Geometry · **Obstruction class:** `Incidence Geometry & Metric Configuration Barrier`
- **Statement:** Asks for bounds on the least $c(n)$ such that the $n$-dimensional unit cube splits into $k$ homothetic cubes for every $k\ge c(n)$, and in particular whether $c(n)\gg n^n$.
- **Why hard:** Decomposing the n-dimensional unit cube into k homothetic cubes for all k >= c(n): the lower bound c(n) >> n^n was recently disproved (erdosproblems.ai marks solved/disproved, since exponential/sub-n^n constructions exist via recursive subdivision), leaving sharp asymptotics of c(n) open.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Audit the Lean/disproof linked on teorth/erdosproblems.ai; focus only on tightening the exponential base of c(n) via greedy/Frobenius coin-problem bounds on subdivision sizes {m^n - 1}.
- **Alert (⚠️):** Cross-tracker alert (verified 2026-12-30): erdosproblems.ai (https://erdosproblems.ai/problems/769) marks 'solved/disproved' for c(n) >> n^n and teorth marks 'open (Lean)'; Erdos Ledger keeps 'partial' because sharp growth of c(n) remains open.
- **Links:** [erdosproblems.com/769](https://www.erdosproblems.com/769) · [erdosledger.com/problems/769](https://erdosledger.com/problems/769) · [erdosproblems.ai/problems/769](https://erdosproblems.ai/problems/769) · [erdosproblemaday.com/problem/769](https://erdosproblemaday.com/problem/769) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/769.lean)

### <a id="problem-827"></a>Problem #827

- **Tier:** `Tier B (Targeted Structural / Computational)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos827.erdos_827`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `42`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/827.lean` · **OEIS:** None
- **Subtopics:** Geometry · **Obstruction class:** `Incidence Geometry & Metric Configuration Barrier`
- **Statement:** Asks how many points in general position in the plane force $k$ of them whose triples all determine circles of distinct radii.
- **Why hard:** Determining n_k (least planar general-position points forcing a k-subset whose C(k, 3) triples have all distinct circumradii; 42 EPAD partial submissions) blends geometric incidence constraints (3-point circles of equal radius) with hypergraph independent-set / Turán numbers.
- **Technical lever:** Bounded computational, algebraic, or structural sub-problem lever (see strategy_forward).
- **Strategy forward:** Compute exact n_4, n_5 via SAT/exact-algebraic circle-radius constraints to tighten small-k values, and improve general-k upper/lower bounds via 3-uniform hypergraph independence (bounding how many triples share a fixed circumradius R).
- **Links:** [erdosproblems.com/827](https://www.erdosproblems.com/827) · [erdosledger.com/problems/827](https://erdosledger.com/problems/827) · [erdosproblems.ai/problems/827](https://erdosproblems.ai/problems/827) · [erdosproblemaday.com/problem/827](https://erdosproblemaday.com/problem/827) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/827.lean)

### <a id="problem-831"></a>Problem #831

- **Tier:** `Tier B (Targeted Structural / Computational)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos831.erdos_831`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `7`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/831.lean` · **OEIS:** None
- **Subtopics:** Geometry · **Obstruction class:** `Incidence Geometry & Metric Configuration Barrier`
- **Statement:** Asks to estimate the least number of distinct radii among circles through three of $n$ points in the plane, with no three collinear and no four concyclic.
- **Why hard:** Estimating the minimum number h(n) of distinct circumradii determined by n general-position planar points (no 3 collinear, no 4 concyclic; related to #827) asks how many 3-subsets can share the same circumradius R without creating 4 concyclic points.
- **Technical lever:** Bounded computational, algebraic, or structural sub-problem lever (see strategy_forward).
- **Strategy forward:** Use incidence geometry of unit-circle centers (each triple of circumradius R corresponds to 3 points on a circle of radius R — at most 3 points per circle by no-4-concyclic) plus Szemerédi–Trotter / crossing-number bounds to derive sharper lower bounds on h(n).
- **Links:** [erdosproblems.com/831](https://www.erdosproblems.com/831) · [erdosledger.com/problems/831](https://erdosledger.com/problems/831) · [erdosproblems.ai/problems/831](https://erdosproblems.ai/problems/831) · [erdosproblemaday.com/problem/831](https://erdosproblemaday.com/problem/831) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/831.lean)

### <a id="problem-953"></a>Problem #953

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos #953 (unformalized)`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `0`
- **Prize:** — · **Formalized:** Unformalized · **OEIS:** None
- **Subtopics:** Geometry, Distances · **Obstruction class:** `Incidence Geometry & Metric Configuration Barrier`
- **Statement:** Asks how large the measure of a set in a disc of radius $r$ can be if no two of its points are at an integer distance.
- **Why hard:** Maximizing Lebesgue measure of a measurable subset A of the radius-r disk with no integer pairwise distances (classical annular/Fourier-LP bounds exist in the literature; not yet formalized in FC).
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** First formalize cleanly in Lean, then combine radial-annulus Fourier/Bessel-function linear programming (extending known unit-distance SDP bounds to all integer distances) with explicit multi-ring disk constructions.
- **Links:** [erdosproblems.com/953](https://www.erdosproblems.com/953) · [erdosledger.com/problems/953](https://erdosledger.com/problems/953) · [erdosproblems.ai/problems/953](https://erdosproblems.ai/problems/953) · [erdosproblemaday.com/problem/953](https://erdosproblemaday.com/problem/953)

### <a id="problem-959"></a>Problem #959

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos959.erdos_959`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `3`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/959.lean` · **OEIS:** None
- **Subtopics:** Geometry, Distances · **Obstruction class:** `Incidence Geometry & Metric Configuration Barrier`
- **Statement:** Asks to estimate the largest possible gap between the two highest distance multiplicities determined by a set of $n$ points in the plane.
- **Why hard:** Estimating max(f(d_1) - f(d_2)) (largest gap between the first and second highest distance multiplicities among n planar points; clearly <= u(n) ~ O(n^{4/3}) from Spencer–Szemerédi–Trotter, and >= Ω(n log n) via lattice/unit-distance constructions where d_1 is unit distance and d_2 is bounded) is tightly coupled to Erdős's unit-distance problem (#1085).
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Focus on constructions maximizing f(d_1) - f(d_2) (tilting/perturbing the hypercube-projection unit-distance graph so all non-unit distances split into distinct values, keeping f(d_2) tiny while f(d_1) = Ω(n log n)) to match the known unit-distance lower bound.
- **Links:** [erdosproblems.com/959](https://www.erdosproblems.com/959) · [erdosledger.com/problems/959](https://erdosledger.com/problems/959) · [erdosproblems.ai/problems/959](https://erdosproblems.ai/problems/959) · [erdosproblemaday.com/problem/959](https://erdosproblemaday.com/problem/959) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/959.lean)

### <a id="problem-982"></a>Problem #982

- **Tier:** `Tier B (Targeted Structural / Computational)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos982.erdos_982`
- **Statuses:** Ledger `open` · `teorth` `falsifiable` · `erdosproblems.ai` `open` · EPAD submissions: `12`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/982.lean` · **OEIS:** A004526
- **Subtopics:** Geometry, Convexity, Distances, convex · **Obstruction class:** `Incidence Geometry & Metric Configuration Barrier`
- **Statement:** Asks whether $n$ points in convex position in the plane always include a vertex with at least $\lfloor n/2\rfloor$ distinct distances to the other vertices.
- **Why hard:** The convex-polygon single-vertex distance conjecture (some vertex of a convex n-gon has >= floor(n/2) distinct distances to other vertices; known lower bounds reach 13n/36 and slightly beyond n/3; falsifiable).
- **Technical lever:** Bounded computational, algebraic, or structural sub-problem lever (see strategy_forward).
- **Strategy forward:** Run dual-track: (1) SAT/continuous-to-algebraic optimization hunting for a convex n-gon (n = 10..40) where EVERY vertex sees < floor(n/2) distances (refuting the conjecture); (2) refine the circular-arc/chord-intersection charging argument to push the lower bound above 13n/36 toward n/2.
- **Links:** [erdosproblems.com/982](https://www.erdosproblems.com/982) · [erdosledger.com/problems/982](https://erdosledger.com/problems/982) · [erdosproblems.ai/problems/982](https://erdosproblems.ai/problems/982) · [erdosproblemaday.com/problem/982](https://erdosproblemaday.com/problem/982) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/982.lean)

### <a id="problem-1066"></a>Problem #1066

- **Tier:** `Tier B (Targeted Structural / Computational)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos1066.erdos_1066`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `6`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/1066.lean` · **OEIS:** None
- **Subtopics:** Graph theory, Planar graphs · **Obstruction class:** `Incidence Geometry & Metric Configuration Barrier`
- **Statement:** Asks to estimate $g(n)$, the largest $g$ such that every graph on $n$ points in the plane at pairwise distance at least $1$, with edges joining the pairs at distance exactly $1$, has an independent set of size $g$.
- **Why hard:** Maximizing the guaranteed independent set g(n) in planar penny graphs (n planar points at pairwise distance >= 1, edges at distance 1; known >= (8/31)n ≈ 0.258 n via Swanepoel vs <= (1/3)n or ~0.31 n from triangular-lattice clumps) exploits tight geometric angle constraints on planar degree-<=6 K_4-free graphs.
- **Technical lever:** Bounded computational, algebraic, or structural sub-problem lever (see strategy_forward).
- **Strategy forward:** Audit the exact current lower/upper bracket and apply discharging plus local geometric-angle rules on planar penny graphs to push the lower constant above 8/31 toward 1/3, verified cleanly in Lean.
- **Links:** [erdosproblems.com/1066](https://www.erdosproblems.com/1066) · [erdosledger.com/problems/1066](https://erdosledger.com/problems/1066) · [erdosproblems.ai/problems/1066](https://erdosproblems.ai/problems/1066) · [erdosproblemaday.com/problem/1066](https://erdosproblemaday.com/problem/1066) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1066.lean)

### <a id="problem-1082"></a>Problem #1082

- **Tier:** `Tier B (Targeted Structural / Computational)` · **Claim state:** `partial-claim` · **Target clause:** `Erdos1082.erdos_1082.parts.i`
- **Statuses:** Ledger `open` · `teorth` `falsifiable` · `erdosproblems.ai` `open` · EPAD submissions: `3`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/1082.lean` · **OEIS:** None
- **Subtopics:** Geometry, Distances · **Obstruction class:** `Finite Verification & Threshold-Collapse Gap`
- **Statement:** Asks whether $n$ points in the plane with no three collinear always determine at least $\lfloor n/2\rfloor$ distinct distances, even as seen from a single point.
- **Why hard:** Falsifiable geometry conjecture (3 tracker submissions): every n planar points with no 3 collinear determine >= floor(n/2) distinct distances (parts.i; sibling parts.ii fell to an 8-point counterexample, while parts.i is checked only for n <= 15). While finite point sets are cheap to test, no systematic counterexample family is yet known for parts.i.
- **Technical lever:** Bounded computational, algebraic, or structural sub-problem lever (see strategy_forward).
- **Strategy forward:** Run targeted algebraic/geometric counterexample search for 16 <= n <= 60 (concentric polygons, Q(sqrt(d))/cyclotomic distance lattices, projected root shells via SAT/MILP + exact algebraic snapping), certifying NonTrilinear via exact 3x3 determinants in Lean 4.
- **Alert (⚠️):** Partial-claim alert (verified 2026-12-30): FormalConjectures/ErdosProblems/1082.lean (https://github.com/google-deepmind/formal-conjectures/blob/384a0d0e79b08027ae992a3feda8fa75c794806a/FormalConjectures/ErdosProblems/1082.lean) marks Erdos1082.erdos_1082.parts.ii research solved (8-point counterexample formalized upstream); Erdos1082.erdos_1082.parts.i (>= floor(n/2) distinct distances) remains open.
- **Links:** [erdosproblems.com/1082](https://www.erdosproblems.com/1082) · [erdosledger.com/problems/1082](https://erdosledger.com/problems/1082) · [erdosproblems.ai/problems/1082](https://erdosproblems.ai/problems/1082) · [erdosproblemaday.com/problem/1082](https://erdosproblemaday.com/problem/1082) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1082.lean)

### <a id="problem-1084"></a>Problem #1084

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Exact maximum number f_d(n) of unit distances among n points in R^d with minimum distance 1 for d >= 3 (unformalized in 1084.lean@384a0d0e; upstream file states background bounds only)`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `4`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/1084.lean` · **OEIS:** A045945, A047932
- **Subtopics:** Geometry, Distances · **Obstruction class:** `Incidence Geometry & Metric Configuration Barrier`
- **Statement:** Asks to estimate the largest number of pairs at distance exactly $1$ among $n$ points in $\mathbb{R}^d$ that are pairwise at distance at least $1$.
- **Why hard:** Estimating the max unit-distance pairs f_d(n) among n points in R^d with pairwise distance >= 1 (kissing-number / sphere-packing contact graphs: d = 2 exact floor(3n - √(12n - 3)), d = 3 tightly bounded at ~6n - c n^{2/3}, higher d wide open) (FormalConjectures/ErdosProblems/1084.lean@384a0d0e currently states only background bounds such as Erdos1084.erdos_1084.variants.upper_lower_d3).
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Focus on d = 3 (tightening the exact secondary term c n^{2/3} and small-n contact numbers via FCC/HCP lattice clusters and spherical-code LP bounds) rather than arbitrary d.
- **Links:** [erdosproblems.com/1084](https://www.erdosproblems.com/1084) · [erdosledger.com/problems/1084](https://erdosledger.com/problems/1084) · [erdosproblems.ai/problems/1084](https://erdosproblems.ai/problems/1084) · [erdosproblemaday.com/problem/1084](https://erdosproblemaday.com/problem/1084) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1084.lean)

### <a id="problem-1085"></a>Problem #1085

- **Tier:** `Tier D (Landmark Wall)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos1085.erdos_1085.variants.upper_d3`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `4`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/1085.lean` · **OEIS:** A186705
- **Subtopics:** Geometry, Distances · **Obstruction class:** `Incidence Geometry & Metric Configuration Barrier`
- **Statement:** Asks to estimate the largest number of pairs at distance exactly $1$ among $n$ points in $\mathbb{R}^d$.
- **Why hard:** Erdős's unit-distance problem in R^d (for d = 2: Ω(n^{1 + c/log log n}) vs Spencer–Szemerédi–Trotter O(n^{4/3}); for d = 3: Ω(n^{4/3} log log n) vs Zahl's O(n^{295/197}); for d >= 4 exact quadratic Lenz constructions) is one of the most famous walls in discrete geometry.
- **Technical lever:** Landmark barrier; restricted to conditional theorems, finite ranges, or sub-regimes.
- **Strategy forward:** Treat d = 2 (breaking 4/3) and d = 3 as landmark incidence-geometry walls; focus only on d = 3 polynomial-partitioning exponent tweaks or small-n exact unit-distance records.
- **Links:** [erdosproblems.com/1085](https://www.erdosproblems.com/1085) · [erdosledger.com/problems/1085](https://erdosledger.com/problems/1085) · [erdosproblems.ai/problems/1085](https://erdosproblems.ai/problems/1085) · [erdosproblemaday.com/problem/1085](https://erdosproblemaday.com/problem/1085) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1085.lean)

### <a id="problem-1086"></a>Problem #1086

- **Tier:** `Tier B (Targeted Structural / Computational)` · **Claim state:** `partial-claim` · **Target clause:** `Erdos1086.erdos_1086`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `7`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/1086.lean` · **OEIS:** None
- **Subtopics:** Geometry, Distances · **Obstruction class:** `Finite Verification & Threshold-Collapse Gap`
- **Statement:** Asks to estimate the largest number of triangles of equal area whose vertices come from a set of $n$ points in the plane.
- **Why hard:** Determining g(n) (max equal-area triangles among n planar points; asymptotic lies between Omega(n^2 log log n) and O(n^(20/9)) via Raz-Sharir): the exact value g(12) = 74 received a verified solution on 2026-12-24 (submission 0lw120), while g(13) and the general asymptotic g(n) remain open.
- **Technical lever:** Bounded computational, algebraic, or structural sub-problem lever (see strategy_forward).
- **Strategy forward:** Extend the finite-value ladder to g(13) (combining lower-bound lattice/affinely-transformed configurations with SAT/branch-and-bound upper certificates in Lean 4), OR attack the asymptotic O(n^{20/9}) upper exponent via incidence geometry.
- **Alert (⚠️):** Partial-claim alert (verified 2026-12-30): exact value g(12) = 74 verified 2026-12-24 (submission 0lw120, https://erdosproblemaday.com/submission/0lw120); general asymptotic g(n) and g(13), ... remain open.
- **Links:** [erdosproblems.com/1086](https://www.erdosproblems.com/1086) · [erdosledger.com/problems/1086](https://erdosledger.com/problems/1086) · [erdosproblems.ai/problems/1086](https://erdosproblems.ai/problems/1086) · [erdosproblemaday.com/problem/1086](https://erdosproblemaday.com/problem/1086) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1086.lean)

### <a id="problem-1088"></a>Problem #1088

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `main-claimed` · **Target clause:** `Erdos1088.erdos_1088 (solved upstream; sharper growth rate of f_d(n) open)`
- **Statuses:** Ledger `partial` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `4`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/1088.lean` · **OEIS:** None
- **Subtopics:** Geometry · **Obstruction class:** `Incidence Geometry & Metric Configuration Barrier`
- **Statement:** Asks for estimates of the least $f_d(n)$ such that any $f_d(n)$ points in $\mathbb{R}^d$ contain $n$ points with all pairwise distances distinct, and whether $f_d(n)=2^{o(d)}$ for fixed $n\ge3$.
- **Why hard:** FormalConjectures/ErdosProblems/1088.lean marks both the 2^(o(d)) question Erdos1088.erdos_1088 and the 2^(O_n(sqrt(d))) upper bound variants.sqrt_bound as research solved (Hexagon preprint 2611.00766 and 2026 refinement). Only determining the sharp asymptotic growth rate of f_d(n) for fixed n >= 4 (polynomial vs sub-exponential in d) remains open.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Do not re-prove Erdos1088.erdos_1088 or variants.sqrt_bound (marked solved upstream); focus only on sharpening the open gap between polynomial lower bounds and 2^(O_n(sqrt(d))) upper bounds for n >= 4.
- **Alert (⚠️):** Main-claim alert (verified 2026-12-30): FormalConjectures/ErdosProblems/1088.lean (https://github.com/google-deepmind/formal-conjectures/blob/384a0d0e79b08027ae992a3feda8fa75c794806a/FormalConjectures/ErdosProblems/1088.lean) marks BOTH Erdos1088.erdos_1088 (f_d(n) = 2^(o(d))) and variants.sqrt_bound (f_d(n) <= 2^(O_n(sqrt(d)))) as research solved (citing Hexagon preprint 2611.00766 and a 2026 refinement).
- **Links:** [erdosproblems.com/1088](https://www.erdosproblems.com/1088) · [erdosledger.com/problems/1088](https://erdosledger.com/problems/1088) · [erdosproblems.ai/problems/1088](https://erdosproblems.ai/problems/1088) · [erdosproblemaday.com/problem/1088](https://erdosproblemaday.com/problem/1088) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1088.lean)

### <a id="problem-1207"></a>Problem #1207

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `main-claimed` · **Target clause:** `Erdos1207.erdos_1207`
- **Statuses:** Ledger `partial` · `teorth` `open` · `erdosproblems.ai` `solved` · EPAD submissions: `1`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/1207.lean` · **OEIS:** None
- **Subtopics:** Geometry, Distances · **Obstruction class:** `Incidence Geometry & Metric Configuration Barrier`
- **Statement:** Preprint arXiv:2607.05374 proves $P_2(n)<n^{1-c}$ for some $c>0$ and all large $n$, counting collinear midpoint triples as isosceles. The general estimate for $P_d(n)$ remains open.
- **Why hard:** Proving P_2(n) < n^(1 - c) (max isosceles-free subset guaranteed in any n planar points) was proved in arXiv:2607.05374 (marked solved on erdosproblems.ai and FormalConjectures), leaving only general P_d(n) open in Erdos Ledger's partial listing.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Do NOT re-prove P_2(n) < n^{1-c} (already solved in arXiv:2607.05374); focus solely on extending that Behrend/product-projection construction to sharper bounds for P_d(n) in d >= 3.
- **Alert (⚠️):** Cross-tracker alert (verified 2026-12-30): P_2(n) < n^(1-c) proved in arXiv:2607.05374 (https://arxiv.org/abs/2607.05374; marked solved on erdosproblems.ai and FormalConjectures); only general P_d(n) remains open.
- **Links:** [erdosproblems.com/1207](https://www.erdosproblems.com/1207) · [erdosledger.com/problems/1207](https://erdosledger.com/problems/1207) · [erdosproblems.ai/problems/1207](https://erdosproblems.ai/problems/1207) · [erdosproblemaday.com/problem/1207](https://erdosproblemaday.com/problem/1207) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1207.lean)

### <a id="problem-1208"></a>Problem #1208

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos1208.erdos_1208`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `4`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/1208.lean` · **OEIS:** A193838, A271490
- **Subtopics:** Geometry, Distances · **Obstruction class:** `Incidence Geometry & Metric Configuration Barrier`
- **Statement:** Asks for an estimate of $F_d(n)$, the largest number of points with all distances distinct that every set of $n$ points in $\mathbb{R}^d$ must contain, for fixed $d\ge2$ as $n\to\infty$.
- **Why hard:** Estimating the largest all-distinct-distances subset F_d(n) guaranteed in any n points of R^d (for d = 2: known bounds give Ω(n^{1/3}) vs O(n^{1/2} / (log n)^{1/4}) from the √n × √n grid; general d sits between n^{1/(3d - ...)} and n^{1/d}).
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Focus on d = 2: test whether Guth–Katz distance-energy bounds (bounding total repeated-distance 4-tuples by O(n^3 log n)) combined with hypergraph-container / Rödl-nibble independence push the lower bound strictly above n^{1/3}.
- **Links:** [erdosproblems.com/1208](https://www.erdosproblems.com/1208) · [erdosledger.com/problems/1208](https://erdosledger.com/problems/1208) · [erdosproblems.ai/problems/1208](https://erdosproblems.ai/problems/1208) · [erdosproblemaday.com/problem/1208](https://erdosproblemaday.com/problem/1208) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1208.lean)
