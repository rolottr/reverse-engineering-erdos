# Open Erdős Problems — Additive Combinatorics

Part of the [Open Erdős Problems Catalogue](../README.md) · [Master Table](../CATALOGUE.md) · Snapshot: `2026-12-30` (Erdős Ledger `open` + `partial` release `2026-12-26`).

## Domain Summary

- **Total problems in this domain:** 51 (43 strictly open, 8 partial)
- **Tier breakdown:** Tier A: 1 · Tier B: 7 · Tier C: 39 · Tier D: 4
- **Claim state:** unclaimed: 42 · partial-claim: 4 · main-claimed: 5
- **Formalized in `google-deepmind/formal-conjectures`:** 46 / 51
- **Prizes:** 9
- **Historical domain prior:** number theory/combinatorics: 2.3-4.3% of tagged (docs/01 §6)

## Quick Index

| # | Tier | Claim State | Prize | FC | Ledger | EPAD Subs | Obstruction Class | Statement Summary |
|---:|---|---|---:|:---:|---|---:|---|---|
| [#28](#problem-28) | Tier D | `unclaimed` | USD 500 | Yes | open | 9 | Additive Structure & Fourier / Inverse-Theorem Barrier | Asks whether, when $A+A$ contains all but finitely many integers, some integers must have arbitrarily many... |
| [#30](#problem-30) | Tier D | `unclaimed` | USD 1000 | Yes | open | 3 | Additive Structure & Fourier / Inverse-Theorem Barrier | Asks whether the largest Sidon set in $\{1,\ldots,N\}$ has size $N^{1/2}+O_\epsilon(N^\epsilon)$ for every... |
| [#32](#problem-32) | Tier C | `unclaimed` | USD 50 | Yes | partial | 9 | Analytic Prime-Distribution & Sieve Barrier | Asks how sparse a set $A$ can be if every large integer is a prime plus an element of $A$, measured against... |
| [#33](#problem-33) | Tier C | `unclaimed` | — | Yes | open | 6 | Additive Structure & Fourier / Inverse-Theorem Barrier | Asks how sparse a set $A$ can be if every large integer is a square plus an element of $A$, measured against... |
| [#39](#problem-39) | Tier C | `unclaimed` | USD 500 | Yes | open | 4 | Additive Structure & Fourier / Inverse-Theorem Barrier | Asks whether some infinite Sidon set has $\gg_\epsilon N^{1/2-\epsilon}$ elements up to $N$ for every $\epsilon>0$. |
| [#40](#problem-40) | Tier D | `unclaimed` | USD 500 | Yes | open | 8 | Additive Structure & Fourier / Inverse-Theorem Barrier | Asks for which functions $g(N)\to\infty$ a set with $\gg N^{1/2}/g(N)$ elements up to $N$ must have integers with... |
| [#41](#problem-41) | Tier C | `unclaimed` | USD 500 | Yes | open | 8 | Additive Structure & Fourier / Inverse-Theorem Barrier | Asks whether an infinite set $A$ whose triple sums $a+b+c$ are all distinct must have... |
| [#44](#problem-44) | Tier C | `unclaimed` | — | Yes | open | 1 | Additive Structure & Fourier / Inverse-Theorem Barrier | Asks whether, for any $\epsilon>0$, every Sidon set $A\subset\{1,\ldots,N\}$ extends by elements above $N$ to a... |
| [#142](#problem-142) | Tier D | `unclaimed` | USD 10000 | Yes | open | 36 | Additive Structure & Fourier / Inverse-Theorem Barrier | Asks for an asymptotic formula for $r_k(N)$, the size of the largest subset of $\{1,\ldots,N\}$ with no... |
| [#153](#problem-153) | Tier C | `unclaimed` | — | Yes | open | 5 | Additive Structure & Fourier / Inverse-Theorem Barrier | Asks whether, for a finite Sidon set $A$, the mean squared gap between consecutive elements of $A+A$ tends to... |
| [#155](#problem-155) | Tier C | `unclaimed` | — | Yes | open | 6 | Additive Structure & Fourier / Inverse-Theorem Barrier | Asks whether the largest size $F(N)$ of a Sidon subset of $\{1,\ldots,N\}$ satisfies $F(N+k)\leq F(N)+1$ for every... |
| [#158](#problem-158) | Tier C | `unclaimed` | — | Yes | open | 8 | Additive Structure & Fourier / Inverse-Theorem Barrier | Asks whether every infinite $A\subset\mathbb{N}$ in which each $n$ has at most two representations $a+b=n$ with... |
| [#160](#problem-160) | Tier C | `unclaimed` | — | Yes | open | 5 | Ramsey & Probabilistic-vs-Constructive Gap | Asks for estimates of $h(N)$, the least number of colors for $\{1,\ldots,N\}$ such that every four-term arithmetic... |
| [#168](#problem-168) | Tier C | `unclaimed` | — | Yes | partial | 10 | Additive Structure & Fourier / Inverse-Theorem Barrier | Asks for $\lim_{N\to\infty}F(N)/N$, where $F(N)$ is the size of the largest subset of $\{1,\ldots,N\}$ containing... |
| [#169](#problem-169) | Tier C | `unclaimed` | — | Yes | open | 2 | Additive Structure & Fourier / Inverse-Theorem Barrier | Asks for estimates of $f(k)$, the supremum of $\sum_{n\in A}1/n$ over sets $A$ of positive integers with no... |
| [#170](#problem-170) | Tier C | `unclaimed` | — | Yes | open | 6 | Additive Structure & Fourier / Inverse-Theorem Barrier | Asks for the value of $\lim_{N\to\infty}F(N)/N^{1/2}$, where $F(N)$ is the smallest size of a set... |
| [#177](#problem-177) | Tier C | `unclaimed` | — | No | open | 4 | Additive Structure & Fourier / Inverse-Theorem Barrier | Asks for the smallest $h(d)$ such that one function $f:\mathbb{N}\to\{-1,1\}$ has... |
| [#187](#problem-187) | Tier C | `unclaimed` | — | Yes | open | 3 | Ramsey & Probabilistic-vs-Constructive Gap | Asks for the best $f(d)$ such that every $2$-coloring of the integers has, for infinitely many $d$, a... |
| [#195](#problem-195) | Tier B | `unclaimed` | — | Yes | open | 18 | Finite Verification & Threshold-Collapse Gap | Asks for the largest $k$ such that every permutation of the integers contains a monotone $k$-term arithmetic... |
| [#201](#problem-201) | Tier C | `unclaimed` | — | Yes | open | 9 | Additive Structure & Fourier / Inverse-Theorem Barrier | Asks how large a subset free of $k$-term arithmetic progressions can be guaranteed in any set of $N$ integers, and... |
| [#241](#problem-241) | Tier C | `unclaimed` | USD 100 | Yes | open | 12 | Additive Structure & Fourier / Inverse-Theorem Barrier | Asks whether the largest subset of $\{1,\ldots,N\}$ whose triple sums $a+b+c$ are all distinct has size asymptotic... |
| [#271](#problem-271) | Tier C | `unclaimed` | — | No | open | 4 | Arithmetic Dynamics & Unbounded Orbit Barrier | Asks for an explicit description and the growth rate of the greedy sequence that starts with $0$ and $n$ and... |
| [#329](#problem-329) | Tier C | `unclaimed` | — | Yes | open | 2 | Additive Structure & Fourier / Inverse-Theorem Barrier | Asks how large $\limsup_{N\to\infty}\|A\cap\{1,\ldots,N\}\|/N^{1/2}$ can be for an infinite Sidon set... |
| [#332](#problem-332) | Tier B | `unclaimed` | — | Yes | open | 6 | Characterization / Answer-Slot Ambiguity | Asks which conditions on a set of integers ensure that the differences occurring infinitely often in it have... |
| [#338](#problem-338) ⚠️ | Tier B | `partial-claim` | — | Yes | open | 3 | Characterization / Answer-Slot Ambiguity | Asks when a basis has a restricted order, defined with distinct summands only, and whether that order is bounded... |
| [#340](#problem-340) | Tier C | `unclaimed` | — | Yes | open | 2 | Arithmetic Dynamics & Unbounded Orbit Barrier | Asks for the growth rate of the greedy Sidon sequence, and whether its counting function is $\gg N^{1/2-\epsilon}$... |
| [#357](#problem-357) | Tier C | `unclaimed` | — | Yes | open | 5 | Additive Structure & Fourier / Inverse-Theorem Barrier | Asks how fast the largest number $f(n)$ of integers up to $n$ with all sums of consecutive terms distinct grows... |
| [#475](#problem-475) | Tier B | `unclaimed` | — | Yes | open | 30 | Finite Verification & Threshold-Collapse Gap | Asks whether every finite set of nonzero residues modulo a prime can be ordered with all partial sums distinct... |
| [#483](#problem-483) | Tier C | `unclaimed` | — | Yes | open | 1 | Ramsey & Probabilistic-vs-Constructive Gap | Asks for an estimate of the least $N=f(k)$ such that every $k$-coloring of $\{1,\ldots,N\}$ has a monochromatic... |
| [#531](#problem-531) | Tier C | `unclaimed` | — | Yes | open | 5 | Ramsey & Probabilistic-vs-Constructive Gap | Asks for an estimate of the least $N=F(k)$ such that every two-coloring of $\{1,\ldots,N\}$ has a $k$-element set... |
| [#749](#problem-749) | Tier C | `unclaimed` | — | Yes | open | 3 | Additive Structure & Fourier / Inverse-Theorem Barrier | Asks whether, for each $\epsilon>0$, some $A\subseteq\mathbb{N}$ has $A+A$ of lower density at least $1-\epsilon$... |
| [#773](#problem-773) ⚠️ | Tier C | `main-claimed` | — | Yes | partial | 4 | Additive Structure & Fourier / Inverse-Theorem Barrier | Asks for the size of the largest Sidon subset of the squares $\{1,2^2,\ldots,N^2\}$, and whether it is... |
| [#787](#problem-787) | Tier C | `unclaimed` | — | Yes | open | 2 | Additive Structure & Fourier / Inverse-Theorem Barrier | Asks how large a subset of any $n$ real numbers can be chosen with no two distinct elements summing to one of the... |
| [#789](#problem-789) ⚠️ | Tier C | `main-claimed` | — | Yes | partial | 1 | Additive Structure & Fourier / Inverse-Theorem Barrier | The largest admissible subset guaranteed in every set of $n$ integers has size $h(n)=n^{1/2+o(1)}$. Korsky's lower... |
| [#791](#problem-791) ⚠️ | Tier C | `main-claimed` | — | No | partial | 2 | Additive Structure & Fourier / Inverse-Theorem Barrier | Estimates $g(n)$, the fewest elements of $\{0,\ldots,n\}$ whose pairwise sums cover $\{0,\ldots,n\}$ (the smallest... |
| [#792](#problem-792) | Tier C | `unclaimed` | — | Yes | open | 1 | Additive Structure & Fourier / Inverse-Theorem Barrier | Estimates $f(n)$, the size of the largest sum-free subset (no solution to $a+b=c$) guaranteed inside any set of... |
| [#817](#problem-817) ⚠️ | Tier C | `main-claimed` | — | Yes | partial | 2 | Additive Structure & Fourier / Inverse-Theorem Barrier | Estimates $g_k(n)$, the least $N$ for which some $n$-element subset of $\{1,\ldots,N\}$ has a set of subset sums... |
| [#839](#problem-839) | Tier C | `unclaimed` | — | Yes | open | 15 | Additive Structure & Fourier / Inverse-Theorem Barrier | Asks whether an increasing sequence of positive integers in which no term is a sum of consecutive earlier terms... |
| [#864](#problem-864) | Tier B | `unclaimed` | — | Yes | open | 15 | Additive Structure & Fourier / Inverse-Theorem Barrier | Asks for an estimate of the largest set $A\subseteq\{1,\ldots,N\}$ in which at most one number has more than one... |
| [#866](#problem-866) ⚠️ | Tier B | `partial-claim` | — | No | open | 2 | Additive Structure & Fourier / Inverse-Theorem Barrier | Estimates, for $k\ge3$, how far above $N$ the size of a subset of $\{1,\ldots,2N\}$ must be to force $k$ integers... |
| [#954](#problem-954) | Tier C | `unclaimed` | — | Yes | open | 2 | Arithmetic Dynamics & Unbounded Orbit Barrier | For the sequence with $a_0=0$, $a_1=1$ and each next term the least $n$ for which $a_i+a_j\le n$ has fewer than... |
| [#963](#problem-963) ⚠️ | Tier A | `partial-claim` | — | Yes | partial | 3 | Finite Verification & Threshold-Collapse Gap | Asks to estimate $f(n)$, the size of the largest dissociated subset guaranteed in any set of $n$ reals, and in... |
| [#1097](#problem-1097) ⚠️ | Tier C | `main-claimed` | — | Yes | partial | 3 | Additive Structure & Fourier / Inverse-Theorem Barrier | Asks how many distinct values can occur as the common difference of a three-term arithmetic progression inside a... |
| [#1103](#problem-1103) | Tier C | `unclaimed` | — | No | open | 1 | Multiplicative & Covering-System Structure | Asks how fast an infinite set of integers must grow if every sum of two of its members is squarefree. |
| [#1109](#problem-1109) | Tier C | `unclaimed` | — | Yes | open | 10 | Multiplicative & Covering-System Structure | Asks for an estimate of the size $f(N)$ of the largest subset of $\{1,\ldots,N\}$ whose pairwise sums are all... |
| [#1146](#problem-1146) | Tier C | `unclaimed` | — | Yes | open | 10 | Additive Structure & Fourier / Inverse-Theorem Barrier | Asks whether $\{2^m3^n : m,n\ge0\}$ is an essential component, that is, a set $A$ with $d_s(A+B)>d_s(B)$ whenever... |
| [#1186](#problem-1186) ⚠️ | Tier B | `partial-claim` | — | Yes | open | 17 | Additive Structure & Fourier / Inverse-Theorem Barrier | Estimates $\delta_k$, where every $2$-coloring of $\{1,\ldots,n\}$ has at least $(\delta_k+o(1))n^2$ monochromatic... |
| [#1191](#problem-1191) | Tier C | `unclaimed` | USD 1000 | Yes | open | 11 | Additive Structure & Fourier / Inverse-Theorem Barrier | Asks whether every infinite Sidon set $A$ has $\lvert A\cap[1,x]\rvert=o\bigl((x/\log x)^{1/2}\bigr)$ along a... |
| [#1192](#problem-1192) | Tier C | `unclaimed` | — | Yes | open | 9 | Additive Structure & Fourier / Inverse-Theorem Barrier | Asks whether, for every $r\ge2$, some basis $A$ of order $r$ has $\sum_{n\le x}f_r(n)^2\ll x$, where $f_r(n)$... |
| [#1194](#problem-1194) | Tier C | `unclaimed` | — | Yes | open | 7 | Additive Structure & Fourier / Inverse-Theorem Barrier | Asks how fast $a_n/n$ must grow when $A\subset\mathbb{N}$ is a set in which every integer $n\ge1$ is uniquely a... |
| [#1206](#problem-1206) | Tier C | `unclaimed` | — | Yes | open | 7 | Additive Structure & Fourier / Inverse-Theorem Barrier | Asks whether $\{1,2^3,\ldots,N^3\}$ contains a Sidon set of size $\gg N$, and whether the cubes of some set of... |

## Detailed Problem Profiles

### <a id="problem-28"></a>Problem #28

- **Tier:** `Tier D (Landmark Wall)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos28.erdos_28`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `9`
- **Prize:** $500 · **Formalized:** `FormalConjectures/ErdosProblems/28.lean` · **OEIS:** None
- **Subtopics:** Number theory, Additive bases, additive basis · **Obstruction class:** `Additive Structure & Fourier / Inverse-Theorem Barrier`
- **Statement:** Asks whether, when $A+A$ contains all but finitely many integers, some integers must have arbitrarily many representations as a sum of two elements of $A$.
- **Why hard:** The Erdős–Turán conjecture on additive bases is a classic landmark wall: the generating function f(z) = ∑ z^a satisfies |f(z)|^2 growth constraints on the unit circle, yet no known Fourier, probabilistic, or combinatoric technique rules out bounded representation counts 1_A * 1_A(n) = O(1).
- **Technical lever:** Landmark barrier; restricted to conditional theorems, finite ranges, or sub-regimes.
- **Strategy forward:** Avoid direct attacks on the full conjecture; work only on structured subclasses (e.g., restricted growth, Sidon perturbations, or finite-group analogues) where Fourier lower bounds apply.
- **Links:** [erdosproblems.com/28](https://www.erdosproblems.com/28) · [erdosledger.com/problems/28](https://erdosledger.com/problems/28) · [erdosproblems.ai/problems/28](https://erdosproblems.ai/problems/28) · [erdosproblemaday.com/problem/28](https://erdosproblemaday.com/problem/28) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/28.lean)

### <a id="problem-30"></a>Problem #30

- **Tier:** `Tier D (Landmark Wall)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos30.erdos_30`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `3`
- **Prize:** $1000 · **Formalized:** `FormalConjectures/ErdosProblems/30.lean` · **OEIS:** A143824, A227590, A003022
- **Subtopics:** Number theory, Sidon sets, Additive combinatorics · **Obstruction class:** `Additive Structure & Fourier / Inverse-Theorem Barrier`
- **Statement:** Asks whether the largest Sidon set in $\{1,\ldots,N\}$ has size $N^{1/2}+O_\epsilon(N^\epsilon)$ for every $\epsilon>0$.
- **Why hard:** Sharpening the error term in max Sidon set size h(N) = N^{1/2} + O(N^{1/4}) down to O_ε(N^ε) requires breaking the 80-year-old Erdős–Turán / Lindström N^{1/4} ceiling, which mirrors the projective-plane difference-set gap (prime-power spacing).
- **Technical lever:** Landmark barrier; restricted to conditional theorems, finite ranges, or sub-regimes.
- **Strategy forward:** Focus on tightening the constant in N^{1/4} (currently 0.998 N^{1/4}) or explicit finite-N exact Sidon bounds via SAT/symmetry-breaking.
- **Links:** [erdosproblems.com/30](https://www.erdosproblems.com/30) · [erdosledger.com/problems/30](https://erdosledger.com/problems/30) · [erdosproblems.ai/problems/30](https://erdosproblems.ai/problems/30) · [erdosproblemaday.com/problem/30](https://erdosproblemaday.com/problem/30) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/30.lean)

### <a id="problem-32"></a>Problem #32

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos32.erdos_32`
- **Statuses:** Ledger `partial` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `9`
- **Prize:** $50 · **Formalized:** `FormalConjectures/ErdosProblems/32.lean` · **OEIS:** None
- **Subtopics:** Number theory, Additive bases, additive basis · **Obstruction class:** `Analytic Prime-Distribution & Sieve Barrier`
- **Statement:** Asks how sparse a set $A$ can be if every large integer is a prime plus an element of $A$, measured against $(\log N)^2$.
- **Why hard:** A probabilistic-method construction establishes a prime-complement basis A of size O((log N)^2), but beating (log N)^2 to o((log N)^2) or O(log N) requires ruling out long prime-free intervals correlated with A — intimately tied to Cramér's prime-gap conjecture.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Target the lower-bound subquestion liminf |A ∩ [1,N]|/log N > 1 via Selberg sieve / prime-gap large-deviation bounds, where unconditional progress does not need Cramér.
- **Links:** [erdosproblems.com/32](https://www.erdosproblems.com/32) · [erdosledger.com/problems/32](https://erdosledger.com/problems/32) · [erdosproblems.ai/problems/32](https://erdosproblems.ai/problems/32) · [erdosproblemaday.com/problem/32](https://erdosproblemaday.com/problem/32) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/32.lean)

### <a id="problem-33"></a>Problem #33

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos33.erdos_33`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `6`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/33.lean` · **OEIS:** None
- **Subtopics:** Number theory, Additive bases, additive basis · **Obstruction class:** `Additive Structure & Fourier / Inverse-Theorem Barrier`
- **Statement:** Asks how sparse a set $A$ can be if every large integer is a square plus an element of $A$, measured against $N^{1/2}$.
- **Why hard:** Determining the minimal asymptotic density c = limsup |A ∩ [1,N]| / N^{1/2} for additive complements of the squares (and whether liminf > 1) requires controlling covering efficiency of shifted quadratic residues without losing the Poisson/probabilistic overlap factor.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Run computational optimization for finite cyclic/interval square-complement bases to sharpen upper bounds on c, and explore Fourier/second-moment lower bounds to push liminf above 1.
- **Links:** [erdosproblems.com/33](https://www.erdosproblems.com/33) · [erdosledger.com/problems/33](https://erdosledger.com/problems/33) · [erdosproblems.ai/problems/33](https://erdosproblems.ai/problems/33) · [erdosproblemaday.com/problem/33](https://erdosproblemaday.com/problem/33) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/33.lean)

### <a id="problem-39"></a>Problem #39

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos39.erdos_39`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `4`
- **Prize:** $500 · **Formalized:** `FormalConjectures/ErdosProblems/39.lean` · **OEIS:** None
- **Subtopics:** Number theory, Sidon sets, Additive combinatorics · **Obstruction class:** `Additive Structure & Fourier / Inverse-Theorem Barrier`
- **Statement:** Asks whether some infinite Sidon set has $\gg_\epsilon N^{1/2-\epsilon}$ elements up to $N$ for every $\epsilon>0$.
- **Why hard:** Known constructions give an infinite Sidon set with counting function N^{√2 - 1 + o(1)} ≈ N^{0.414}, while the N^{1/2 - ε} target requires an online/infinite algebraic construction whose local densities do not degrade across dyadic scales.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Explore generalized Ruzsa/logarithmic-prime or polynomial-ring Sidon constructions in higher-rank lattices to push the exponent above √2 - 1, verified cleanly by elementary Lean counting bounds.
- **Links:** [erdosproblems.com/39](https://www.erdosproblems.com/39) · [erdosledger.com/problems/39](https://erdosledger.com/problems/39) · [erdosproblems.ai/problems/39](https://erdosproblems.ai/problems/39) · [erdosproblemaday.com/problem/39](https://erdosproblemaday.com/problem/39) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/39.lean)

### <a id="problem-40"></a>Problem #40

- **Tier:** `Tier D (Landmark Wall)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos40.erdos_40`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `8`
- **Prize:** $500 · **Formalized:** `FormalConjectures/ErdosProblems/40.lean` · **OEIS:** None
- **Subtopics:** Number theory, Additive bases, additive basis · **Obstruction class:** `Additive Structure & Fourier / Inverse-Theorem Barrier`
- **Statement:** Asks for which functions $g(N)\to\infty$ a set with $\gg N^{1/2}/g(N)$ elements up to $N$ must have integers with arbitrarily many representations as a sum of two elements.
- **Why hard:** Strengthening Erdős–Turán (#28) to sets of size >> N^{1/2}/g(N) for every g(N) -> ∞ asks for an exact threshold separating bounded vs unbounded additive representations, blocked by the same Fourier/generating-function wall as #28.
- **Technical lever:** Landmark barrier; restricted to conditional theorems, finite ranges, or sub-regimes.
- **Strategy forward:** Treat as coupled to #28; only study explicit counterexample constructions for fast-growing g(N) (e.g., testing how slow g(N) can be while keeping 1_A * 1_A bounded).
- **Links:** [erdosproblems.com/40](https://www.erdosproblems.com/40) · [erdosledger.com/problems/40](https://erdosledger.com/problems/40) · [erdosproblems.ai/problems/40](https://erdosproblems.ai/problems/40) · [erdosproblemaday.com/problem/40](https://erdosproblemaday.com/problem/40) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/40.lean)

### <a id="problem-41"></a>Problem #41

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos41.erdos_41`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `8`
- **Prize:** $500 · **Formalized:** `FormalConjectures/ErdosProblems/41.lean` · **OEIS:** None
- **Subtopics:** Number theory, Sidon sets, Additive combinatorics · **Obstruction class:** `Additive Structure & Fourier / Inverse-Theorem Barrier`
- **Statement:** Asks whether an infinite set $A$ whose triple sums $a+b+c$ are all distinct must have $\liminf \lvert A\cap\{1,\ldots,N\}\rvert/N^{1/3}=0$.
- **Why hard:** For the B_2 (Sidon) analogue, a clean second-moment bound on differences establishes liminf |A ∩ [1,N]| / N^{1/2} = 0, but for B_3 sets (distinct triple sums) the corresponding difference-energy argument loses a log factor and fails to force liminf / N^{1/3} = 0.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Adapt classical second-moment variance arguments to higher-order additive energy E_3(A) or restricted triple differences a + b - c to test whether a log-factor saving closes the B_3 case.
- **Links:** [erdosproblems.com/41](https://www.erdosproblems.com/41) · [erdosledger.com/problems/41](https://erdosledger.com/problems/41) · [erdosproblems.ai/problems/41](https://erdosproblems.ai/problems/41) · [erdosproblemaday.com/problem/41](https://erdosproblemaday.com/problem/41) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/41.lean)

### <a id="problem-44"></a>Problem #44

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos44.erdos_44`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `1`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/44.lean` · **OEIS:** None
- **Subtopics:** Number theory, Sidon sets, Additive combinatorics · **Obstruction class:** `Additive Structure & Fourier / Inverse-Theorem Barrier`
- **Statement:** Asks whether, for any $\epsilon>0$, every Sidon set $A\subset\{1,\ldots,N\}$ extends by elements above $N$ to a Sidon set of size at least $(1-\epsilon)M^{1/2}$ in some $\{1,\ldots,M\}$.
- **Why hard:** Extending an arbitrary finite Sidon set A ⊂ {1..N} to a near-optimal Sidon set of size (1-ε)M^{1/2} inside some {1..M} requires embedding A into a Singer/Bose–Chowla modular difference set without creating cross-collisions a + b = c + d.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Test algebraic embeddings of finite Sidon sets into affine/projective difference sets modulo large primes p (via CRT/polynomial lifts) to see if an explicit embedding succeeds for all finite A.
- **Links:** [erdosproblems.com/44](https://www.erdosproblems.com/44) · [erdosledger.com/problems/44](https://erdosledger.com/problems/44) · [erdosproblems.ai/problems/44](https://erdosproblems.ai/problems/44) · [erdosproblemaday.com/problem/44](https://erdosproblemaday.com/problem/44) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/44.lean)

### <a id="problem-142"></a>Problem #142

- **Tier:** `Tier D (Landmark Wall)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos142.erdos_142`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `36`
- **Prize:** $10000 · **Formalized:** `FormalConjectures/ErdosProblems/142.lean` · **OEIS:** A003002, A003003, A003004, A003005
- **Subtopics:** Additive combinatorics, Arithmetic progressions · **Obstruction class:** `Additive Structure & Fourier / Inverse-Theorem Barrier`
- **Statement:** Asks for an asymptotic formula for $r_k(N)$, the size of the largest subset of $\{1,\ldots,N\}$ with no non-trivial $k$-term arithmetic progression.
- **Why hard:** Giving an asymptotic formula for r_k(N) (max k-AP-free subset of {1..N}) for all k >= 3 is one of the deepest walls in additive combinatorics ($10,000 prize); even for k = 3, Kelley–Meka's exp(-c (log N)^{1/12}) still sits exponentially far from Behrend's exp(-c √(log N)).
- **Technical lever:** Landmark barrier; restricted to conditional theorems, finite ranges, or sub-regimes.
- **Strategy forward:** Work strictly on incremental quantitative bounds (e.g., improving Kelley–Meka constants or small-N exact values of r_k(N) via SAT), never the full asymptotic.
- **Links:** [erdosproblems.com/142](https://www.erdosproblems.com/142) · [erdosledger.com/problems/142](https://erdosledger.com/problems/142) · [erdosproblems.ai/problems/142](https://erdosproblems.ai/problems/142) · [erdosproblemaday.com/problem/142](https://erdosproblemaday.com/problem/142) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/142.lean)

### <a id="problem-153"></a>Problem #153

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos153.erdos_153`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `5`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/153.lean` · **OEIS:** None
- **Subtopics:** Sidon sets · **Obstruction class:** `Additive Structure & Fourier / Inverse-Theorem Barrier`
- **Statement:** Asks whether, for a finite Sidon set $A$, the mean squared gap between consecutive elements of $A+A$ tends to infinity as $\lvert A\rvert\to\infty$.
- **Why hard:** Showing the mean squared gap of A + A tends to infinity for every finite Sidon set A resists energy/Cauchy–Schwarz arguments because Sidon sets of size N^{1/2} have average gap ~2 in A + A, requiring proof that gaps cannot stay uniformly near 2 across the entire sumset.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Use Fourier analysis / discrete uncertainty on 1_{A+A} (since ∑ e(α s) = (∑ e(α a))^2 cannot match a near-periodic step-2 indicator without violating L^4 Sidon energy bounds) to attempt a direct proof.
- **Links:** [erdosproblems.com/153](https://www.erdosproblems.com/153) · [erdosledger.com/problems/153](https://erdosledger.com/problems/153) · [erdosproblems.ai/problems/153](https://erdosproblems.ai/problems/153) · [erdosproblemaday.com/problem/153](https://erdosproblemaday.com/problem/153) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/153.lean)

### <a id="problem-155"></a>Problem #155

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos155.erdos_155`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `6`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/155.lean` · **OEIS:** A143824, A227590, A003022
- **Subtopics:** Additive combinatorics, Sidon sets · **Obstruction class:** `Additive Structure & Fourier / Inverse-Theorem Barrier`
- **Statement:** Asks whether the largest size $F(N)$ of a Sidon subset of $\{1,\ldots,N\}$ satisfies $F(N+k)\leq F(N)+1$ for every fixed $k\geq 1$ and all large $N$.
- **Why hard:** Proving F(N + k) <= F(N) + 1 for max Sidon set size F(N) and fixed k >= 1 requires ruling out sudden jump-ups of >= 2 in Sidon capacity over a tiny window, which would imply subtle smoothness of h(N) far stronger than the N^{1/4} error bound in #30.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Analyze whether F(N+k) >= F(N)+2 forces an extreme local concentration near the endpoints of {1..N+k}, and run exact SAT Sidon-size computations for moderate N to test jump patterns.
- **Links:** [erdosproblems.com/155](https://www.erdosproblems.com/155) · [erdosledger.com/problems/155](https://erdosledger.com/problems/155) · [erdosproblems.ai/problems/155](https://erdosproblems.ai/problems/155) · [erdosproblemaday.com/problem/155](https://erdosproblemaday.com/problem/155) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/155.lean)

### <a id="problem-158"></a>Problem #158

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos158.erdos_158`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `8`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/158.lean` · **OEIS:** None
- **Subtopics:** Sidon sets · **Obstruction class:** `Additive Structure & Fourier / Inverse-Theorem Barrier`
- **Statement:** Asks whether every infinite $A\subset\mathbb{N}$ in which each $n$ has at most two representations $a+b=n$ with $a\leq b$ must have $\liminf \lvert A\cap\{1,\ldots,N\}\rvert/N^{1/2}=0$.
- **Why hard:** For infinite B_2[2] sets (<= 2 representations a + b = n), Erdős's proof for Sidon sets (B_2[1]) uses strict distinctness of differences, which breaks down when 2 representations allow limited difference collisions across dyadic blocks.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Adapt Erdős's interval-counting / difference-multiplicity variance argument by tracking multiplicity-2 difference collisions separately; test small-block constructions to check whether liminf > 0 is actually possible (disproof).
- **Links:** [erdosproblems.com/158](https://www.erdosproblems.com/158) · [erdosledger.com/problems/158](https://erdosledger.com/problems/158) · [erdosproblems.ai/problems/158](https://erdosproblems.ai/problems/158) · [erdosproblemaday.com/problem/158](https://erdosproblemaday.com/problem/158) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/158.lean)

### <a id="problem-160"></a>Problem #160

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos160.erdos_160.better_upper / Erdos160.erdos_160.better_lower`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `5`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/160.lean` · **OEIS:** A402186
- **Subtopics:** Additive combinatorics, Arithmetic progressions · **Obstruction class:** `Ramsey & Probabilistic-vs-Constructive Gap`
- **Statement:** Asks for estimates of $h(N)$, the least number of colors for $\{1,\ldots,N\}$ such that every four-term arithmetic progression gets at least three distinct colors.
- **Why hard:** Estimating the minimum colors h(N) so every 4-AP in {1..N} sees >= 3 colors sits tightly between Behrend-like exp(c √(log N)) and N^{c} (with Hunter / Pohoata–Zakharov type polynomial-vs-subpolynomial gaps), tied to generalized 4-AP-free set constructions.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Compute exact h(N) for small N via SAT to discover structural colorings (product/base-b encodings), and test whether Kelley–Meka / Behrend-type constructions close the upper-vs-lower exponent gap.
- **Links:** [erdosproblems.com/160](https://www.erdosproblems.com/160) · [erdosledger.com/problems/160](https://erdosledger.com/problems/160) · [erdosproblems.ai/problems/160](https://erdosproblems.ai/problems/160) · [erdosproblemaday.com/problem/160](https://erdosproblemaday.com/problem/160) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/160.lean)

### <a id="problem-168"></a>Problem #168

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos168.erdos_168.parts.i / Erdos168.erdos_168.parts.ii`
- **Statuses:** Ledger `partial` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `10`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/168.lean` · **OEIS:** A004059, A057561, A094708, A386439
- **Subtopics:** Additive combinatorics · **Obstruction class:** `Additive Structure & Fourier / Inverse-Theorem Barrier`
- **Statement:** Asks for $\lim_{N\to\infty}F(N)/N$, where $F(N)$ is the size of the largest subset of $\{1,\ldots,N\}$ containing no set $\{n,2n,3n\}$, and whether this limit is irrational.
- **Why hard:** Computing lim F(N)/N for {n, 2n, 3n}-free subsets of {1..N} reduces to an infinite 2D lattice independent-set density on {2^a 3^b} weighted by 2^{-a} 3^{-b}, where boundary interactions make exact evaluation and irrationality notoriously slippery.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Use transfer-matrix / DP bounds on the 2^a 3^b grid to tighten rigorous rational lower/upper brackets in Lean, and test whether periodic/quasi-periodic maximizers decide rationality.
- **Links:** [erdosproblems.com/168](https://www.erdosproblems.com/168) · [erdosledger.com/problems/168](https://erdosledger.com/problems/168) · [erdosproblems.ai/problems/168](https://erdosproblems.ai/problems/168) · [erdosproblemaday.com/problem/168](https://erdosproblemaday.com/problem/168) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/168.lean)

### <a id="problem-169"></a>Problem #169

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos169.erdos_169`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `2`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/169.lean` · **OEIS:** A005346
- **Subtopics:** Additive combinatorics, Arithmetic progressions · **Obstruction class:** `Additive Structure & Fourier / Inverse-Theorem Barrier`
- **Statement:** Asks for estimates of $f(k)$, the supremum of $\sum_{n\in A}1/n$ over sets $A$ of positive integers with no $k$-term arithmetic progression, and whether $f(k)/\log W(k)\to\infty$, where $W(k)$ is the van der Waerden number.
- **Why hard:** Comparing f(k) = sup ∑_{n in A} 1/n over k-AP-free sets A against log W(k) requires sharp knowledge of both Behrend-type density decays and van der Waerden lower/upper bounds — which currently sit towers apart (Gowers vs Berlekamp).
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Focus on exact small-k estimates (k = 3, 4, tightening f(3) bounds via explicit 3-AP-free sets and integer linear programming) rather than the k -> ∞ ratio.
- **Links:** [erdosproblems.com/169](https://www.erdosproblems.com/169) · [erdosledger.com/problems/169](https://erdosledger.com/problems/169) · [erdosproblems.ai/problems/169](https://erdosproblems.ai/problems/169) · [erdosproblemaday.com/problem/169](https://erdosproblemaday.com/problem/169) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/169.lean)

### <a id="problem-170"></a>Problem #170

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos170.erdos170`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `6`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/170.lean` · **OEIS:** A046693
- **Subtopics:** Additive combinatorics · **Obstruction class:** `Additive Structure & Fourier / Inverse-Theorem Barrier`
- **Statement:** Asks for the value of $\lim_{N\to\infty}F(N)/N^{1/2}$, where $F(N)$ is the smallest size of a set $A\subseteq\{0,1,\ldots,N\}$ with $\{0,1,\ldots,N\}\subseteq A-A$.
- **Why hard:** Determining c = lim F(N)/N^{1/2} for minimal difference bases {0..N} ⊆ A - A (known to lie in [1.560, 1.633] via Leech/Golay/Ruzsa constructions and Fourier/autocorrelation LPs) is an infinite-dimensional non-convex autocorrelation optimization problem.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Attack both ends with high-precision continuous/discrete autocorrelation LPs (for lower bounds) and modular cyclic-difference-base templates lifted via Golay/Singer constructions (for upper bounds), certified in Lean.
- **Links:** [erdosproblems.com/170](https://www.erdosproblems.com/170) · [erdosledger.com/problems/170](https://erdosledger.com/problems/170) · [erdosproblems.ai/problems/170](https://erdosproblems.ai/problems/170) · [erdosproblemaday.com/problem/170](https://erdosproblemaday.com/problem/170) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/170.lean)

### <a id="problem-177"></a>Problem #177

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos #177 (unformalized)`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `4`
- **Prize:** — · **Formalized:** Unformalized · **OEIS:** None
- **Subtopics:** Discrepancy, Arithmetic progressions · **Obstruction class:** `Additive Structure & Fourier / Inverse-Theorem Barrier`
- **Statement:** Asks for the smallest $h(d)$ such that one function $f:\mathbb{N}\to\{-1,1\}$ has $\lvert\sum_{n\in P}f(n)\rvert\le h(d)$ for every $d\ge1$ and every finite arithmetic progression $P$ with common difference $d$.
- **Why hard:** Bounding uniform arithmetic-progression discrepancy h(d) across all common differences d simultaneously (classical discrepancy theorems establish h(d) -> ∞ and polynomial-vs-logarithmic brackets in d) requires balancing signed sums across coupled progressions of arbitrarily large step d.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Formalize the statement in Lean (not yet in FormalConjectures), then test Fourier and probabilistic coloring constructions (multiplicative signs vs random shifts) to narrow the growth exponent of h(d).
- **Links:** [erdosproblems.com/177](https://www.erdosproblems.com/177) · [erdosledger.com/problems/177](https://erdosledger.com/problems/177) · [erdosproblems.ai/problems/177](https://erdosproblems.ai/problems/177) · [erdosproblemaday.com/problem/177](https://erdosproblemaday.com/problem/177)

### <a id="problem-187"></a>Problem #187

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos187.erdos_187`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `3`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/187.lean` · **OEIS:** None
- **Subtopics:** Additive combinatorics, Ramsey theory, Arithmetic progressions · **Obstruction class:** `Ramsey & Probabilistic-vs-Constructive Gap`
- **Statement:** Asks for the best $f(d)$ such that every $2$-coloring of the integers has, for infinitely many $d$, a monochromatic arithmetic progression of difference $d$ and length $f(d)$. A 1980 bound gives $f(d)\le(1+o(1))\log_2 d$, and no usable lower bound is known.
- **Why hard:** Finding the optimal f(d) such that every 2-coloring of Z has a monochromatic AP of difference d and length f(d) for infinitely many d sits between Beck's upper bound (1+o(1)) log_2 d and trivial constant lower bounds, because a 2-coloring can shift phases adversarially across differences d.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Use Fourier/van-der-Waerden density-increment arguments averaged over d to establish the first growing lower bound f(d) -> ∞ (e.g., ω(1) or log* d), or test SAT colorings on small periodic blocks to sharpen upper constants.
- **Links:** [erdosproblems.com/187](https://www.erdosproblems.com/187) · [erdosledger.com/problems/187](https://erdosledger.com/problems/187) · [erdosproblems.ai/problems/187](https://erdosproblems.ai/problems/187) · [erdosproblemaday.com/problem/187](https://erdosproblemaday.com/problem/187) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/187.lean)

### <a id="problem-195"></a>Problem #195

- **Tier:** `Tier B (Targeted Structural / Computational)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos195.erdos_195`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `18`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/195.lean` · **OEIS:** None
- **Subtopics:** Arithmetic progressions · **Obstruction class:** `Finite Verification & Threshold-Collapse Gap`
- **Statement:** Asks for the largest $k$ such that every permutation of the integers contains a monotone $k$-term arithmetic progression.
- **Why hard:** Determining the largest k such that every permutation of Z contains a monotone k-term arithmetic progression is narrowly bracketed: every permutation of Z contains a monotone 3-AP while explicit interleavings avoid monotone 5-APs, leaving k = 4 as the decisive boundary case.
- **Technical lever:** Bounded computational, algebraic, or structural sub-problem lever (see strategy_forward).
- **Strategy forward:** Verify the exact FormalConjectures quantifier on Z, then run SAT/SMT permutation builders on finite windows and self-similar recursive interleavings (binary bit-reversal constructions) to settle the k = 4 boundary.
- **Links:** [erdosproblems.com/195](https://www.erdosproblems.com/195) · [erdosledger.com/problems/195](https://erdosledger.com/problems/195) · [erdosproblems.ai/problems/195](https://erdosproblems.ai/problems/195) · [erdosproblemaday.com/problem/195](https://erdosproblemaday.com/problem/195) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/195.lean)

### <a id="problem-201"></a>Problem #201

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos201.erdos_201.parts.i / Erdos201.erdos_201.parts.ii`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `9`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/201.lean` · **OEIS:** A003002, A003003, A003004, A003005
- **Subtopics:** Additive combinatorics, Arithmetic progressions · **Obstruction class:** `Additive Structure & Fourier / Inverse-Theorem Barrier`
- **Statement:** Asks how large a subset free of $k$-term arithmetic progressions can be guaranteed in any set of $N$ integers, and how that size compares with the case of $\{1,\ldots,N\}$.
- **Why hard:** Comparing the worst-case k-AP-free subset guarantee G_k(N) over arbitrary N-element integer sets against R_k(N) on {1..N} (specifically R_3(N)/G_3(N) -> 1) requires controlling additive energy of arbitrary sets without Freiman-dimension loss.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Explore whether Komlós–Sulyok–Szemerédi linear-projection methods or recent Kelley–Meka techniques bound R_3(N)/G_3(N), and run small-N exact SAT comparisons of G_3(N) vs R_3(N) to test for tight ratios.
- **Links:** [erdosproblems.com/201](https://www.erdosproblems.com/201) · [erdosledger.com/problems/201](https://erdosledger.com/problems/201) · [erdosproblems.ai/problems/201](https://erdosproblems.ai/problems/201) · [erdosproblemaday.com/problem/201](https://erdosproblemaday.com/problem/201) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/201.lean)

### <a id="problem-241"></a>Problem #241

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos241.erdos_241`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `12`
- **Prize:** $100 · **Formalized:** `FormalConjectures/ErdosProblems/241.lean` · **OEIS:** A387704
- **Subtopics:** Additive combinatorics, Sidon sets · **Obstruction class:** `Additive Structure & Fourier / Inverse-Theorem Barrier`
- **Statement:** Asks whether the largest subset of $\{1,\ldots,N\}$ whose triple sums $a+b+c$ are all distinct has size asymptotic to $N^{1/3}$.
- **Why hard:** Proving max B_3 set size in {1..N} satisfies f(N) ~ N^{1/3} is blocked by a stubborn constant gap: Bose–Chowla gives (1-o(1)) N^{1/3} from below, while the best Fourier/energy upper bounds sit near (3.something)^{1/3} N^{1/3} because triple-sum collisions lack a sharp L^2 Plancherel identity.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Focus on tightening the upper constant via refined Green/Cilleruelo/Bajnok Fourier-analytic inequalities and exact small-N SAT/Hamming bounds (verified in Lean).
- **Links:** [erdosproblems.com/241](https://www.erdosproblems.com/241) · [erdosledger.com/problems/241](https://erdosledger.com/problems/241) · [erdosproblems.ai/problems/241](https://erdosproblems.ai/problems/241) · [erdosproblemaday.com/problem/241](https://erdosproblemaday.com/problem/241) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/241.lean)

### <a id="problem-271"></a>Problem #271

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos #271 (unformalized)`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `4`
- **Prize:** — · **Formalized:** Unformalized · **OEIS:** A005487
- **Subtopics:** Additive combinatorics, Arithmetic progressions · **Obstruction class:** `Arithmetic Dynamics & Unbounded Orbit Barrier`
- **Statement:** Asks for an explicit description and the growth rate of the greedy sequence that starts with $0$ and $n$ and avoids three-term arithmetic progressions.
- **Why hard:** The Stanley sequences A(n) (greedy 3-AP-free starting 0, n) exhibit clean Cantor/base-3 structure for n = 1, 3^k (Type I), yet for general n (even n = 4) their asymptotic growth oscillates chaotically between N^{log 2 / log 3} and N^{1/2} without any known closed form.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** First formalize the definition cleanly in Lean (no FC file yet), then combine large-scale structural computation on A(4), A(5), ... with Odlyzko–Stanley / Moy–Rolnick modular-block conjectures.
- **Links:** [erdosproblems.com/271](https://www.erdosproblems.com/271) · [erdosledger.com/problems/271](https://erdosledger.com/problems/271) · [erdosproblems.ai/problems/271](https://erdosproblems.ai/problems/271) · [erdosproblemaday.com/problem/271](https://erdosproblemaday.com/problem/271)

### <a id="problem-329"></a>Problem #329

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos329.erdos_329`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `2`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/329.lean` · **OEIS:** None
- **Subtopics:** Number theory, Sidon sets · **Obstruction class:** `Additive Structure & Fourier / Inverse-Theorem Barrier`
- **Statement:** Asks how large $\limsup_{N\to\infty}|A\cap\{1,\ldots,N\}|/N^{1/2}$ can be for an infinite Sidon set $A\subseteq\mathbb{N}$.
- **Why hard:** Determining the maximum possible limsup |A ∩ {1..N}| / N^{1/2} for an infinite Sidon set A sits between 1/√2 ≈ 0.707 (Krückeberg) and 1 (trivial); closing the gap requires knowing how densely finite Singer/Bose–Chowla Sidon blocks can be stacked at sparse scales without cross-scale sum collisions.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Optimize multi-scale disjoint-block constructions (combining Singer sets modulo primes with carefully shifted guard intervals) to push the lower bound above 1/√2, or prove a sharper Fourier upper bound below 1.
- **Links:** [erdosproblems.com/329](https://www.erdosproblems.com/329) · [erdosledger.com/problems/329](https://erdosledger.com/problems/329) · [erdosproblems.ai/problems/329](https://erdosproblems.ai/problems/329) · [erdosproblemaday.com/problem/329](https://erdosproblemaday.com/problem/329) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/329.lean)

### <a id="problem-332"></a>Problem #332

- **Tier:** `Tier B (Targeted Structural / Computational)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos332.erdos_332`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `6`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/332.lean` · **OEIS:** None
- **Subtopics:** Number theory · **Obstruction class:** `Characterization / Answer-Slot Ambiguity`
- **Statement:** Asks which conditions on a set of integers ensure that the differences occurring infinitely often in it have bounded gaps.
- **Why hard:** Characterizing sufficient conditions on A ⊆ N ensuring its infinite-multiplicity difference set D(A) is syndetic (bounded gaps) is an answer-slot / characterization question; positive upper Banach density suffices (via Bogolyubov/Khintchine), while zero-density boundary conditions are subtle.
- **Technical lever:** Bounded computational, algebraic, or structural sub-problem lever (see strategy_forward).
- **Strategy forward:** Target a clean non-degenerate characterization or sharp zero-density sufficient condition (e.g., via piecewise syndeticity, upper Følner density along shifts, or Banach-density thresholds) matched verbatim to the FC slot.
- **Links:** [erdosproblems.com/332](https://www.erdosproblems.com/332) · [erdosledger.com/problems/332](https://erdosledger.com/problems/332) · [erdosproblems.ai/problems/332](https://erdosproblems.ai/problems/332) · [erdosproblemaday.com/problem/332](https://erdosproblemaday.com/problem/332) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/332.lean)

### <a id="problem-338"></a>Problem #338

- **Tier:** `Tier B (Targeted Structural / Computational)` · **Claim state:** `partial-claim` · **Target clause:** `Erdos338.erdos_338`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `3`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/338.lean` · **OEIS:** None
- **Subtopics:** Number theory, Additive bases, additive basis · **Obstruction class:** `Characterization / Answer-Slot Ambiguity`
- **Statement:** Asks when a basis has a restricted order, defined with distinct summands only, and whether that order is bounded in terms of the ordinary order.
- **Why hard:** Part (iii) (necessary and sufficient condition for restricted order to equal ordinary order of an additive basis) received a verified Lean solution in Dec 2026 (submission uwj4d7, 2026-12-26, Javilop/erdos-338-restricted-order via FormalConjectures variants.eq_order). Parts (i) and (ii) (whether restricted order is bounded as a function f(h) of ordinary order h) remain open.
- **Technical lever:** Bounded computational, algebraic, or structural sub-problem lever (see strategy_forward).
- **Strategy forward:** Check `Javilop/erdos-338-restricted-order` to avoid duplicating Part (iii), then attack Part (ii) (does restricted order admit a function bound f(h) in terms of order h?) via explicit counterexample bases with arbitrarily large restricted order vs fixed order h = 2, 3.
- **Alert (⚠️):** Partial-claim alert (verified 2026-12-30): Part (iii) (variants.eq_order) has a verified Lean solution (submission uwj4d7, 2026-12-26, https://erdosproblemaday.com/submission/uwj4d7, https://github.com/Javilop/erdos-338-restricted-order); Parts (i) and (ii) remain open.
- **Links:** [erdosproblems.com/338](https://www.erdosproblems.com/338) · [erdosledger.com/problems/338](https://erdosledger.com/problems/338) · [erdosproblems.ai/problems/338](https://erdosproblems.ai/problems/338) · [erdosproblemaday.com/problem/338](https://erdosproblemaday.com/problem/338) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/338.lean)

### <a id="problem-340"></a>Problem #340

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos340.erdos_340`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `2`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/340.lean` · **OEIS:** A080200, A005282, A394212
- **Subtopics:** Number theory, Additive combinatorics, Sidon sets · **Obstruction class:** `Arithmetic Dynamics & Unbounded Orbit Barrier`
- **Statement:** Asks for the growth rate of the greedy Sidon sequence, and whether its counting function is $\gg N^{1/2-\epsilon}$ for every $\epsilon>0$.
- **Why hard:** The Mian–Chowla greedy Sidon sequence {1, 2, 4, 8, 13, 21, ...} trivially satisfies |A ∩ [1,N]| >> N^{1/3}, yet proving N^{1/2 - ε} (or even N^{1/3 + c}) is blocked by complete lack of analytic control over greedy online exclusion of triple differences a + b - c.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Attack the concrete finite-exclusion subquestions (e.g., whether 33 ∈ A - A, or tightening small-exponent density via local forbidden-pattern densities) rather than the full N^{1/2-ε} asymptotic.
- **Links:** [erdosproblems.com/340](https://www.erdosproblems.com/340) · [erdosledger.com/problems/340](https://erdosledger.com/problems/340) · [erdosproblems.ai/problems/340](https://erdosproblems.ai/problems/340) · [erdosproblemaday.com/problem/340](https://erdosproblemaday.com/problem/340) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/340.lean)

### <a id="problem-357"></a>Problem #357

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos357.erdos_357.parts.i / Erdos357.erdos_357.parts.ii.bigO_version / Erdos357.erdos_357.parts.ii.bigO_version_symm (+3 more open declarations)`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `5`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/357.lean` · **OEIS:** A364132, A364153
- **Subtopics:** Number theory · **Obstruction class:** `Additive Structure & Fourier / Inverse-Theorem Barrier`
- **Statement:** Asks how fast the largest number $f(n)$ of integers up to $n$ with all sums of consecutive terms distinct grows, and whether $f(n)=o(n)$.
- **Why hard:** Maximizing k = f(n) for 1 <= a_1 < ... < a_k <= n with all consecutive block sums ∑_{u<=i<=v} a_i distinct (Erdős–Harzheim) reformulates via prefix sums s_0 < s_1 < ... < s_k <= k n as a monotone Sidon set with step size <= n, yet proving even f(n) = o(n) resists standard additive-energy bounds.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Exploit the prefix-sum Sidon reformulation (all pairwise differences s_v - s_u distinct with bounded steps s_i - s_{i-1} <= n) alongside SAT extremal constructions for small n to test whether f(n) = o(n) holds or fails.
- **Links:** [erdosproblems.com/357](https://www.erdosproblems.com/357) · [erdosledger.com/problems/357](https://erdosledger.com/problems/357) · [erdosproblems.ai/problems/357](https://erdosproblems.ai/problems/357) · [erdosproblemaday.com/problem/357](https://erdosproblemaday.com/problem/357) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/357.lean)

### <a id="problem-475"></a>Problem #475

- **Tier:** `Tier B (Targeted Structural / Computational)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos475.erdos_475`
- **Statuses:** Ledger `open` · `teorth` `decidable` · `erdosproblems.ai` `open` · EPAD submissions: `30`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/475.lean` · **OEIS:** None
- **Subtopics:** Number theory, Additive combinatorics · **Obstruction class:** `Finite Verification & Threshold-Collapse Gap`
- **Statement:** Asks whether every finite set of nonzero residues modulo a prime can be ordered with all partial sums distinct (Graham's rearrangement conjecture); four range results prove it for all large primes with no explicit threshold.
- **Why hard:** Graham's rearrangement conjecture (every A subset F_p\{0} admits an ordering with distinct partial sums) was proved for all sufficiently large primes p in 2024–2025 and for |A| <= 12, but the asymptotic proofs give no explicit small threshold p_0, so the remaining finite range is not yet bounded to a directly exhaustible window.
- **Technical lever:** Bounded computational, algebraic, or structural sub-problem lever (see strategy_forward).
- **Strategy forward:** First extract an explicit effective prime threshold p_0 from the large-p rectification/Freiman proof and price the gap in core-hours before attempting finite SAT/backtracking exhaustion.
- **Links:** [erdosproblems.com/475](https://www.erdosproblems.com/475) · [erdosledger.com/problems/475](https://erdosledger.com/problems/475) · [erdosproblems.ai/problems/475](https://erdosproblems.ai/problems/475) · [erdosproblemaday.com/problem/475](https://erdosproblemaday.com/problem/475) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/475.lean)

### <a id="problem-483"></a>Problem #483

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos483.erdos_483`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `1`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/483.lean` · **OEIS:** A030126
- **Subtopics:** Number theory, Additive combinatorics, Ramsey theory · **Obstruction class:** `Ramsey & Probabilistic-vs-Constructive Gap`
- **Statement:** Asks for an estimate of the least $N=f(k)$ such that every $k$-coloring of $\{1,\ldots,N\}$ has a monochromatic solution of $a+b=c$, and whether $f(k)$ is at most exponential in $k$. It is open, with $f(k)$ between a constant times $3.28^k$ and $(e-\frac16)k!$.
- **Why hard:** Bounding Schur numbers f(k) (least N forcing monochromatic a + b = c in k-colorings; known 3.28^k << f(k) <= (e - 1/6) k!) by c^k asks whether the factorial upper bound from Ramsey's theorem can be beaten exponentially — one of the flagship open problems in arithmetic Ramsey theory.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Focus on tightening the lower-bound exponential base above 3.28 via SAT-discovered finite template colorings lifted by product blowups (verified in Lean), or proving sub-factorial upper bounds.
- **Links:** [erdosproblems.com/483](https://www.erdosproblems.com/483) · [erdosledger.com/problems/483](https://erdosledger.com/problems/483) · [erdosproblems.ai/problems/483](https://erdosproblems.ai/problems/483) · [erdosproblemaday.com/problem/483](https://erdosproblemaday.com/problem/483) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/483.lean)

### <a id="problem-531"></a>Problem #531

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos531.erdos_531`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `5`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/531.lean` · **OEIS:** None
- **Subtopics:** Number theory, Ramsey theory · **Obstruction class:** `Ramsey & Probabilistic-vs-Constructive Gap`
- **Statement:** Asks for an estimate of the least $N=F(k)$ such that every two-coloring of $\{1,\ldots,N\}$ has a $k$-element set whose non-empty subset sums all have the same color.
- **Why hard:** Estimating Folkman's number F(k) (least N where every 2-coloring of {1..N} has a k-set with monochromatic non-empty subset sums; known bounds sit at 2^{2^{k-1}/k} from below vs tower-type upper bounds from quantitative Folkman–Hindman arguments) has a doubly-exponential-to-tower gap.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Focus on exact small values (k = 3, 4) via SAT with DRAT/Lean certificates, or on replacing tower-type upper bounds with explicit multi-exponential bounds via quantitative Hindman-style induction.
- **Links:** [erdosproblems.com/531](https://www.erdosproblems.com/531) · [erdosledger.com/problems/531](https://erdosledger.com/problems/531) · [erdosproblems.ai/problems/531](https://erdosproblems.ai/problems/531) · [erdosproblemaday.com/problem/531](https://erdosproblemaday.com/problem/531) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/531.lean)

### <a id="problem-749"></a>Problem #749

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos749.erdos_749`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `3`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/749.lean` · **OEIS:** None
- **Subtopics:** Additive combinatorics · **Obstruction class:** `Additive Structure & Fourier / Inverse-Theorem Barrier`
- **Statement:** Asks whether, for each $\epsilon>0$, some $A\subseteq\mathbb{N}$ has $A+A$ of lower density at least $1-\epsilon$ while every integer has $O_\epsilon(1)$ representations as a sum of two elements of $A$.
- **Why hard:** Constructing A ⊆ N whose sumset A + A has lower density >= 1 - ε while representation counts stay uniformly bounded 1_A * 1_A(n) <= C(ε) (a strong density-1-minus-ε relaxation of Erdős–Turán #28) sits delicately between Erdős's probabilistic log-bounded bases and exact O(1) uniformity.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Test sparse-block / Sidon-union constructions (taking unions of finite cyclic B_2[g] sets on disjoint dyadic intervals with controlled cross-sums) to see if lower density approaches 1 while max representation stays O_ε(1).
- **Links:** [erdosproblems.com/749](https://www.erdosproblems.com/749) · [erdosledger.com/problems/749](https://erdosledger.com/problems/749) · [erdosproblems.ai/problems/749](https://erdosproblems.ai/problems/749) · [erdosproblemaday.com/problem/749](https://erdosproblemaday.com/problem/749) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/749.lean)

### <a id="problem-773"></a>Problem #773

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `main-claimed` · **Target clause:** `Erdos773.erdos_773`
- **Statuses:** Ledger `partial` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `4`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/773.lean` · **OEIS:** A390813
- **Subtopics:** Number theory, Sidon sets, Squares · **Obstruction class:** `Additive Structure & Fourier / Inverse-Theorem Barrier`
- **Statement:** Asks for the size of the largest Sidon subset of the squares $\{1,2^2,\ldots,N^2\}$, and whether it is $N^{1-o(1)}$.
- **Why hard:** A verified Lean 4 disproof accepted on 2026-12-21 (submission hezj6x, GitDrippin/Erdos773, PALOMAR-2026-12-15-000029, 'A fixed power saving for Sidon subsets of the squares') proves that for all sufficiently large N, every Sidon subset of {1^2, ..., N^2} has size < N^(1 - 10^(-120)), refuting the N^(1 - o(1)) conjecture (FormalConjectures erdos_773 is false). Erdos Ledger keeps 'partial' only for determining the exact optimal exponent below 1 - 10^(-120).
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Audit GitDrippin/Erdos773 (https://github.com/GitDrippin/Erdos773, PALOMAR-2026-12-15-000029, submission hezj6x): the N^(1 - o(1)) clause is already disproved in Lean. Work only on sharpening the upper/lower exponent bounds between N^(2/3) and N^(1 - 10^(-120)).
- **Alert (⚠️):** Main-claim alert (verified 2026-12-30): verified Lean 4 disproof (submission hezj6x, 2026-12-21, https://erdosproblemaday.com/submission/hezj6x, PALOMAR-2026-12-15-000029, https://github.com/GitDrippin/Erdos773) proves max Sidon subset of {1^2..N^2} has size < N^(1 - 10^(-120)), refuting N^(1 - o(1)); Erdos Ledger marks 'partial' for exact exponent.
- **Links:** [erdosproblems.com/773](https://www.erdosproblems.com/773) · [erdosledger.com/problems/773](https://erdosledger.com/problems/773) · [erdosproblems.ai/problems/773](https://erdosproblems.ai/problems/773) · [erdosproblemaday.com/problem/773](https://erdosproblemaday.com/problem/773) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/773.lean)

### <a id="problem-787"></a>Problem #787

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos787.erdos_787`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `2`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/787.lean` · **OEIS:** A403678
- **Subtopics:** Additive combinatorics · **Obstruction class:** `Additive Structure & Fourier / Inverse-Theorem Barrier`
- **Statement:** Asks how large a subset of any $n$ real numbers can be chosen with no two distinct elements summing to one of the $n$ numbers (the Erdős–Moser function $g(n)$). Known bounds are $(\log n)^{1+c}\ll g(n)\ll\exp(O(\sqrt{\log n}))$ for some $c>0$.
- **Why hard:** Estimating the Erdős–Moser sum-avoiding subset function g(n) inside arbitrary n-element real sets A (known bounds sit at (log n)^{1+c} << g(n) << exp(O(√(log n)))) sits right at the Freiman/Ruzsa–Szemerédi/Kelley–Meka inverse-theory frontier.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Explore whether Kelley–Meka's sifting/density-increment machinery raises the lower bound from (log n)^{1+c} toward exp((log n)^α), or construct sharper Behrend-layered real sets A to lower the upper bound.
- **Links:** [erdosproblems.com/787](https://www.erdosproblems.com/787) · [erdosledger.com/problems/787](https://erdosledger.com/problems/787) · [erdosproblems.ai/problems/787](https://erdosproblems.ai/problems/787) · [erdosproblemaday.com/problem/787](https://erdosproblemaday.com/problem/787) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/787.lean)

### <a id="problem-789"></a>Problem #789

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `main-claimed` · **Target clause:** `Erdos789.erdos_789`
- **Statuses:** Ledger `partial` · `teorth` `open` · `erdosproblems.ai` `claimed` · EPAD submissions: `1`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/789.lean` · **OEIS:** A404152
- **Subtopics:** Additive combinatorics · **Obstruction class:** `Additive Structure & Fourier / Inverse-Theorem Barrier`
- **Statement:** The largest admissible subset guaranteed in every set of $n$ integers has size $h(n)=n^{1/2+o(1)}$. Korsky's lower bound and Straus's upper bound differ by a factor of order $\sqrt{\log n/\log\log n}$.
- **Why hard:** Estimating the max sum-length-distinct subset h(n) guaranteed in any n integers (a_1+...+a_r = b_1+...+b_s => r = s) is pinched to n^{1/2 + o(1)} (Korsky vs Straus, within a √(log n / log log n) factor; erdosproblems.ai marks claimed/answered for the n^{1/2+o(1)} order).
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Audit Korsky's / erdosproblems.ai's recent n^{1/2+o(1)} claim; focus only on closing the remaining √(log n / log log n) gap between upper and lower bounds.
- **Alert (⚠️):** Cross-tracker alert (verified 2026-12-30): erdosproblems.ai (https://erdosproblems.ai/problems/789) marks 'claimed/answered' for h(n) = n^(1/2+o(1)); Erdos Ledger keeps 'partial' for the remaining sqrt(log n / log log n) factor.
- **Links:** [erdosproblems.com/789](https://www.erdosproblems.com/789) · [erdosledger.com/problems/789](https://erdosledger.com/problems/789) · [erdosproblems.ai/problems/789](https://erdosproblems.ai/problems/789) · [erdosproblemaday.com/problem/789](https://erdosproblemaday.com/problem/789) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/789.lean)

### <a id="problem-791"></a>Problem #791

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `main-claimed` · **Target clause:** `Erdos #791 (unformalized)`
- **Statuses:** Ledger `partial` · `teorth` `open` · `erdosproblems.ai` `solved` · EPAD submissions: `2`
- **Prize:** — · **Formalized:** Unformalized · **OEIS:** A066063
- **Subtopics:** Additive combinatorics · **Obstruction class:** `Additive Structure & Fourier / Inverse-Theorem Barrier`
- **Statement:** Estimates $g(n)$, the fewest elements of $\{0,\ldots,n\}$ whose pairwise sums cover $\{0,\ldots,n\}$ (the smallest finite additive $2$-basis). Its square lies between $2.181n$ and $3.458n$, and the guess $g(n)\sim2\sqrt n$ is refuted in the literature.
- **Why hard:** For minimal finite additive 2-bases of {0..n} (g(n)^2/n in [2.181, 3.458]), the guess g(n) ~ 2 √n was refuted long ago (marked disproved on erdosproblems.ai), leaving the exact limiting constant c = lim g(n)^2/n open (not yet formalized in FC).
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Tighten the constant interval [2.181, 3.458] via modular cyclic-basis optimization (lifting finite cyclic-basis templates) and Fourier/autocorrelation lower-bound LPs, and add the missing FC formalization.
- **Alert (⚠️):** Cross-tracker alert (verified 2026-12-30): erdosproblems.ai (https://erdosproblems.ai/problems/791) marks 'solved/disproved' for g(n) ~ 2 sqrt(n); Erdos Ledger keeps 'partial' because the sharp constant remains open.
- **Links:** [erdosproblems.com/791](https://www.erdosproblems.com/791) · [erdosledger.com/problems/791](https://erdosledger.com/problems/791) · [erdosproblems.ai/problems/791](https://erdosproblems.ai/problems/791) · [erdosproblemaday.com/problem/791](https://erdosproblemaday.com/problem/791)

### <a id="problem-792"></a>Problem #792

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos792.erdos_792`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `1`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/792.lean` · **OEIS:** A403580
- **Subtopics:** Additive combinatorics · **Obstruction class:** `Additive Structure & Fourier / Inverse-Theorem Barrier`
- **Statement:** Estimates $f(n)$, the size of the largest sum-free subset (no solution to $a+b=c$) guaranteed inside any set of $n$ integers. The main term $n/3$ is settled, with recent literature claims on both lower and upper bounds for the second-order term.
- **Why hard:** For guaranteed sum-free subsets of arbitrary n-element integer sets A, the main term n/3 (with (n+2)/3 from below and a sharp (1/3 + o(1))n upper bound) is settled, leaving the exact second-order term f(n) - n/3 (where recent preprints claim competing lower and upper bounds).
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Audit the recent second-order lower and upper bound preprints first; explore whether refined Fourier L^1-norm inequalities (improving Littlewood/McGehee–Pigno–Smith constants) tighten the exact second-order growth.
- **Links:** [erdosproblems.com/792](https://www.erdosproblems.com/792) · [erdosledger.com/problems/792](https://erdosledger.com/problems/792) · [erdosproblems.ai/problems/792](https://erdosproblems.ai/problems/792) · [erdosproblemaday.com/problem/792](https://erdosproblemaday.com/problem/792) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/792.lean)

### <a id="problem-817"></a>Problem #817

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `main-claimed` · **Target clause:** `Erdos817.erdos_817`
- **Statuses:** Ledger `partial` · `teorth` `open (Lean)` · `erdosproblems.ai` `solved` · EPAD submissions: `2`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/817.lean` · **OEIS:** A399720
- **Subtopics:** Additive combinatorics · **Obstruction class:** `Additive Structure & Fourier / Inverse-Theorem Barrier`
- **Statement:** Estimates $g_k(n)$, the least $N$ for which some $n$-element subset of $\{1,\ldots,N\}$ has a set of subset sums with no $k$-term progression, and asks whether $g_3(n)\gg3^n$. A Lean-formalized disproof refutes this lower bound. The estimate remains open.
- **Why hard:** For minimal N = g_k(n) admitting an n-element A ⊆ {1..N} whose subset sums <A> avoid k-APs, the lower bound g_3(n) >> 3^n was disproved in Lean (marked solved/disproved on erdosproblems.ai and 'open (Lean)' on teorth), leaving the true exponential base of g_k(n) open.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Audit the Lean-formalized disproof of g_3(n) >> 3^n listed on erdosproblems.ai; use SAT/LP constructions of small-diameter 3-AP-free subset-sum sets A to lower the exponential base of g_3(n) further.
- **Alert (⚠️):** Cross-tracker alert (verified 2026-12-30): erdosproblems.ai (https://erdosproblems.ai/problems/817) marks 'solved/disproved' for g_3(n) >> 3^n and teorth marks 'open (Lean)'; Erdos Ledger keeps 'partial' for sharp growth of g_k(n).
- **Links:** [erdosproblems.com/817](https://www.erdosproblems.com/817) · [erdosledger.com/problems/817](https://erdosledger.com/problems/817) · [erdosproblems.ai/problems/817](https://erdosproblems.ai/problems/817) · [erdosproblemaday.com/problem/817](https://erdosproblemaday.com/problem/817) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/817.lean)

### <a id="problem-839"></a>Problem #839

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos839.erdos_839.parts.i / Erdos839.erdos_839.parts.ii`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `15`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/839.lean` · **OEIS:** None
- **Subtopics:** Number theory · **Obstruction class:** `Additive Structure & Fourier / Inverse-Theorem Barrier`
- **Statement:** Asks whether an increasing sequence of positive integers in which no term is a sum of consecutive earlier terms must satisfy $\limsup a_n/n=\infty$.
- **Why hard:** For increasing sequences (a_n) where no term is a sum of consecutive earlier terms (lower density 0 is known; whether upper density is 0 or limsup a_n/n = ∞ — equivalently ∑ 1/a_n = o(log x) — remains open), adversarial sparse-block constructions defeat elementary density-increment bounds.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Explore whether Freiman/double-counting on the prefix-sum set S = {a_1+...+a_m} (note a_k = s_k - s_{k-1} avoids all earlier differences s_v - s_u) forces zero upper density or admits a clever positive-upper-density counterexample.
- **Links:** [erdosproblems.com/839](https://www.erdosproblems.com/839) · [erdosledger.com/problems/839](https://erdosledger.com/problems/839) · [erdosproblems.ai/problems/839](https://erdosproblems.ai/problems/839) · [erdosproblemaday.com/problem/839](https://erdosproblemaday.com/problem/839) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/839.lean)

### <a id="problem-864"></a>Problem #864

- **Tier:** `Tier B (Targeted Structural / Computational)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos864.erdos_864`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `15`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/864.lean` · **OEIS:** A389182
- **Subtopics:** Number theory, Sidon sets, Additive combinatorics · **Obstruction class:** `Additive Structure & Fourier / Inverse-Theorem Barrier`
- **Statement:** Asks for an estimate of the largest set $A\subseteq\{1,\ldots,N\}$ in which at most one number has more than one representation as a sum of two members.
- **Why hard:** Maximizing |A| ⊆ {1..N} where at most ONE integer n has >= 2 representations a + b = n (quasi-Sidon sets; conjectured (2/√3 + o(1)) N^{1/2} ≈ 1.1547 N^{1/2}, achieved by taking two shifted Sidon sets around N/2 that only collide at N).
- **Technical lever:** Bounded computational, algebraic, or structural sub-problem lever (see strategy_forward).
- **Strategy forward:** Attack the upper bound (2/√3 + o(1)) N^{1/2} directly via a refined Erdős–Turán / Cilleruelo interval-window variance bound (splitting {1..N} into intervals around the single colliding sum s_0 and bounding distinct sums on each side) and formalize in Lean 4.
- **Links:** [erdosproblems.com/864](https://www.erdosproblems.com/864) · [erdosledger.com/problems/864](https://erdosledger.com/problems/864) · [erdosproblems.ai/problems/864](https://erdosproblems.ai/problems/864) · [erdosproblemaday.com/problem/864](https://erdosproblemaday.com/problem/864) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/864.lean)

### <a id="problem-866"></a>Problem #866

- **Tier:** `Tier B (Targeted Structural / Computational)` · **Claim state:** `partial-claim` · **Target clause:** `Erdos #866 (unformalized)`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `2`
- **Prize:** — · **Formalized:** Unformalized · **OEIS:** None
- **Subtopics:** Number theory, Additive combinatorics · **Obstruction class:** `Additive Structure & Fourier / Inverse-Theorem Barrier`
- **Statement:** Estimates, for $k\ge3$, how far above $N$ the size of a subset of $\{1,\ldots,2N\}$ must be to force $k$ integers whose pairwise sums all lie in the set. An unrefereed 2026 preprint claims that the threshold is $1$ for $k=3$, $3$ for $k=4$, and bounded for $k=5$.
- **Why hard:** Determining minimal g_k(N) so any A ⊆ {1..2N} of size N + g_k(N) contains all C(k, 2) pairwise sums of some k integers b_1, ..., b_k (not yet in FC.; an unrefereed 2026 preprint claims g_3 = 1, g_4 = 3, and g_5 = O(1)).
- **Technical lever:** Bounded computational, algebraic, or structural sub-problem lever (see strategy_forward).
- **Strategy forward:** First formalize the exact statement in Lean and audit the 2026 preprint for k = 3, 4, 5; then test k >= 6 via extremal modular/interval constructions (odd numbers plus small perturbations) and additive-graph Turán bounds.
- **Alert (⚠️):** Partial-claim alert (verified 2026-12-30): unrefereed 2026 preprint listed on erdosproblems.ai (https://erdosproblems.ai/problems/866) claims g_3(N) = 1, g_4(N) = 3, g_5(N) = O(1); general k >= 6 and exact asymptotics remain open.
- **Links:** [erdosproblems.com/866](https://www.erdosproblems.com/866) · [erdosledger.com/problems/866](https://erdosledger.com/problems/866) · [erdosproblems.ai/problems/866](https://erdosproblems.ai/problems/866) · [erdosproblemaday.com/problem/866](https://erdosproblemaday.com/problem/866)

### <a id="problem-954"></a>Problem #954

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos954.erdos_954`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `2`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/954.lean` · **OEIS:** A390642
- **Subtopics:** Number theory · **Obstruction class:** `Arithmetic Dynamics & Unbounded Orbit Barrier`
- **Statement:** For the sequence with $a_0=0$, $a_1=1$ and each next term the least $n$ for which $a_i+a_j\le n$ has fewer than $n$ solutions, asks whether the number of solutions of $a_i+a_j\le x$ is $x+O(x^{1/4+o(1)})$.
- **Why hard:** For Rosen's/Erdős's greedy sum-counting sequence (a_0=0, a_1=1, next a_{k+1} = least n with #{a_i+a_j <= n} < n), proving #{a_i+a_j <= x} = x + O(x^{1/4+o(1)}) asks for square-root-level discrepancy of a deterministic greedy nonlinear recurrence with zero known analytic structure.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Run large-scale numerical simulation to check whether the error term actually obeys x^{1/4+o(1)} or violates it (empirical counterexample guidance), and look for a discrete renewal/energy invariant bounding positive overshoots.
- **Links:** [erdosproblems.com/954](https://www.erdosproblems.com/954) · [erdosledger.com/problems/954](https://erdosledger.com/problems/954) · [erdosproblems.ai/problems/954](https://erdosproblems.ai/problems/954) · [erdosproblemaday.com/problem/954](https://erdosproblemaday.com/problem/954) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/954.lean)

### <a id="problem-963"></a>Problem #963

- **Tier:** `Tier A (High AI/Hybrid Tractability)` · **Claim state:** `partial-claim` · **Target clause:** `Erdos963.erdos_963.parts.ii`
- **Statuses:** Ledger `partial` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `3`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/963.lean` · **OEIS:** A401005
- **Subtopics:** Number theory · **Obstruction class:** `Finite Verification & Threshold-Collapse Gap`
- **Statement:** Asks to estimate $f(n)$, the size of the largest dissociated subset guaranteed in any set of $n$ reals, and in particular whether $f(n)\ge\lfloor\log_2 n\rfloor$.
- **Why hard:** `PALOMAR-2026-12-15-000061` already proved f(n) ~ log_2 n, f(n) >= floor(log_2 n) - 3 for all n >= 1, and f(n) >= floor(log_2 n) for all n >= 2^{2^{163}+3} — leaving a finite threshold gap (though huge) AND an acute disproof vulnerability in `parts.ii` (which allows negative reals + 0, forcing a dissociated subset of size floor(log_2 m) + 1 in every positive m-set).
- **Technical lever:** Asymptotic large-n regime n >= 2^(2^163 + 3) registered (PALOMAR-2026-12-15-000061); all-n signed-real clause parts.ii is directly exposed to exact finite MILP/SAT counterexample search.
- **Strategy forward:** Run fast-fail SAT/MILP/lattice search for a positive integer set S of size m = 2^k (m = 8, 16, 32, 64) whose max dissociated subset has size <= k: then A = S ∪ (-S) IMMEDIATELY disproves `parts.ii` in ~30 lines of Lean 4. In parallel, tighten the Dubroff–Fox–Xu variance transfer to attack `variants.positive`.
- **Alert (⚠️):** Partial-claim alert (verified 2026-12-30): PALOMAR-2026-12-15-000061 (2026-12-15, https://data.palomar-registry.org/api/v1/results?id=PALOMAR-2026-12-15-000061) proves the asymptotic bound for n >= 2^(2^163 + 3); all-n parts.ii and variants.positive remain unclaimed.
- **Links:** [erdosproblems.com/963](https://www.erdosproblems.com/963) · [erdosledger.com/problems/963](https://erdosledger.com/problems/963) · [erdosproblems.ai/problems/963](https://erdosproblems.ai/problems/963) · [erdosproblemaday.com/problem/963](https://erdosproblemaday.com/problem/963) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/963.lean)

### <a id="problem-1097"></a>Problem #1097

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `main-claimed` · **Target clause:** `Erdos1097.erdos_1097 (disproved upstream; optimal exponent open)`
- **Statuses:** Ledger `partial` · `teorth` `open (Lean)` · `erdosproblems.ai` `open` · EPAD submissions: `3`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/1097.lean` · **OEIS:** None
- **Subtopics:** Number theory, Additive combinatorics · **Obstruction class:** `Additive Structure & Fourier / Inverse-Theorem Barrier`
- **Statement:** Asks how many distinct values can occur as the common difference of a three-term arithmetic progression inside a set of $n$ integers.
- **Why hard:** FormalConjectures/ErdosProblems/1097.lean marks Erdos1097.erdos_1097 (whether an n-element set has O(n^(3/2)) distinct 3-AP common differences) as research solved negatively via the equivalence to graph-difference/sum bounds giving >> n^1.77898 (arXiv:2511.02864). Determining the exact optimal growth exponent between 1.77898 and 2 remains open.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Do not target Erdos1097.erdos_1097 (already disproved and marked solved upstream); focus only on narrowing the open exponent between the arXiv:2511.02864 lower bound (1.77898) and upper bounds below n^2.
- **Alert (⚠️):** Main-claim alert (verified 2026-12-30): FormalConjectures/ErdosProblems/1097.lean (https://github.com/google-deepmind/formal-conjectures/blob/384a0d0e79b08027ae992a3feda8fa75c794806a/FormalConjectures/ErdosProblems/1097.lean) marks Erdos1097.erdos_1097 (the O(n^(3/2)) bound) research solved (disproved via lower bound >> n^1.77898, arXiv:2511.02864); only the exact optimal growth exponent remains open.
- **Links:** [erdosproblems.com/1097](https://www.erdosproblems.com/1097) · [erdosledger.com/problems/1097](https://erdosledger.com/problems/1097) · [erdosproblems.ai/problems/1097](https://erdosproblems.ai/problems/1097) · [erdosproblemaday.com/problem/1097](https://erdosproblemaday.com/problem/1097) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1097.lean)

### <a id="problem-1103"></a>Problem #1103

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos #1103 (unformalized)`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `1`
- **Prize:** — · **Formalized:** Unformalized · **OEIS:** A392164, A392165
- **Subtopics:** Number theory · **Obstruction class:** `Multiplicative & Covering-System Structure`
- **Statement:** Asks how fast an infinite set of integers must grow if every sum of two of its members is squarefree.
- **Why hard:** Determining minimal growth of an infinite sequence A with A + A entirely squarefree (not yet formalized in FormalConjectures; coupled directly to #1109) requires combining large-sieve residue avoidance modulo p^2 across all primes p simultaneously.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Solve jointly with #1109: formalize cleanly in Lean, and combine large-sieve / Gallagher-sieve residue avoidance modulo p^2 with greedy constructions to narrow the growth rate of A.
- **Links:** [erdosproblems.com/1103](https://www.erdosproblems.com/1103) · [erdosledger.com/problems/1103](https://erdosledger.com/problems/1103) · [erdosproblems.ai/problems/1103](https://erdosproblems.ai/problems/1103) · [erdosproblemaday.com/problem/1103](https://erdosproblemaday.com/problem/1103)

### <a id="problem-1109"></a>Problem #1109

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos1109.erdos_1109`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `10`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/1109.lean` · **OEIS:** A392164, A392165
- **Subtopics:** Number theory · **Obstruction class:** `Multiplicative & Covering-System Structure`
- **Statement:** Asks for an estimate of the size $f(N)$ of the largest subset of $\{1,\ldots,N\}$ whose pairwise sums are all squarefree, and whether $f(N)\le N^{o(1)}$.
- **Why hard:** Maximizing |A| = f(N) inside {1..N} with A + A entirely squarefree (large-sieve bounds give f(N) << N^{11/15 + ε} or better, while lower bounds are only polylogarithmic; conjectured N^{o(1)} or (log N)^{O(1)}).
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Combine modern large-sieve / Bourgain–Demeter / multiplicative-additive energy bounds (exploiting that A + A misses 0 mod p^2 for EVERY prime p <= √(2N)) with SAT/greedy constructions on small N to push the upper exponent down toward 1/2 and below.
- **Links:** [erdosproblems.com/1109](https://www.erdosproblems.com/1109) · [erdosledger.com/problems/1109](https://erdosledger.com/problems/1109) · [erdosproblems.ai/problems/1109](https://erdosproblems.ai/problems/1109) · [erdosproblemaday.com/problem/1109](https://erdosproblemaday.com/problem/1109) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1109.lean)

### <a id="problem-1146"></a>Problem #1146

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos1146.erdos_1146`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `10`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/1146.lean` · **OEIS:** A003586
- **Subtopics:** Number theory · **Obstruction class:** `Additive Structure & Fourier / Inverse-Theorem Barrier`
- **Statement:** Asks whether $\{2^m3^n : m,n\ge0\}$ is an essential component, that is, a set $A$ with $d_s(A+B)>d_s(B)$ whenever the Schnirelmann density $d_s(B)$ lies strictly between $0$ and $1$.
- **Why hard:** Deciding whether the 3-smooth set B = {2^m 3^n : m, n >= 0} is an essential component (strictly increases Schnirelmann density d_s(A + B) > d_s(A) for all 0 < d_s(A) < 1; every essential component must satisfy |B ∩ [1,x]| >= (log x)^{1+c}, and |{2^m 3^n <= x}| ~ (log x)^2 / (2 log 2 log 3) clears that threshold).
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Dual-track: (1) attempt a Plünnecke–Ruzsa / Fourier/small-doubling proof showing any A with d_s(A + B) = d_s(A) must be periodic (hence d_s = 0 or 1); (2) attempt a Linnik/Ruzsa-style Bohr-set counterexample A (using Furstenberg ×2, ×3-like alignment) whose Schnirelmann density refuses to grow.
- **Links:** [erdosproblems.com/1146](https://www.erdosproblems.com/1146) · [erdosledger.com/problems/1146](https://erdosledger.com/problems/1146) · [erdosproblems.ai/problems/1146](https://erdosproblems.ai/problems/1146) · [erdosproblemaday.com/problem/1146](https://erdosproblemaday.com/problem/1146) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1146.lean)

### <a id="problem-1186"></a>Problem #1186

- **Tier:** `Tier B (Targeted Structural / Computational)` · **Claim state:** `partial-claim` · **Target clause:** `Erdos1186.erdos_1186`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `17`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/1186.lean` · **OEIS:** A121385
- **Subtopics:** Additive combinatorics, Arithmetic progressions · **Obstruction class:** `Additive Structure & Fourier / Inverse-Theorem Barrier`
- **Statement:** Estimates $\delta_k$, where every $2$-coloring of $\{1,\ldots,n\}$ has at least $(\delta_k+o(1))n^2$ monochromatic $k$-term arithmetic progressions.
- **Why hard:** Estimating the minimum density delta_k of monochromatic k-APs in 2-colorings of {1..n} (exact delta_3 = 1/8; prior literature bounded delta_4): erdosproblems.ai records a claimed computer-assisted determination of prs_conjecture (delta_3/delta_4).
- **Technical lever:** Bounded computational, algebraic, or structural sub-problem lever (see strategy_forward).
- **Strategy forward:** Audit the claimed determination linked on erdosproblems.ai (https://erdosproblems.ai/problems/1186) before starting; for general k >= 5, combine flag-algebra / Fourier SDP bounds with cyclic-group coloring search.
- **Alert (⚠️):** Partial-claim alert (verified 2026-12-30): erdosproblems.ai (https://erdosproblems.ai/problems/1186) records a claimed computer-assisted determination of prs_conjecture (delta_3/delta_4); verify scope before pursuing.
- **Links:** [erdosproblems.com/1186](https://www.erdosproblems.com/1186) · [erdosledger.com/problems/1186](https://erdosledger.com/problems/1186) · [erdosproblems.ai/problems/1186](https://erdosproblems.ai/problems/1186) · [erdosproblemaday.com/problem/1186](https://erdosproblemaday.com/problem/1186) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1186.lean)

### <a id="problem-1191"></a>Problem #1191

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos1191.erdos_1191.parts.i / Erdos1191.erdos_1191.parts.ii`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `11`
- **Prize:** $1000 · **Formalized:** `FormalConjectures/ErdosProblems/1191.lean` · **OEIS:** None
- **Subtopics:** Additive combinatorics, Sidon sets · **Obstruction class:** `Additive Structure & Fourier / Inverse-Theorem Barrier`
- **Statement:** Asks whether every infinite Sidon set $A$ has $\lvert A\cap[1,x]\rvert=o\bigl((x/\log x)^{1/2}\bigr)$ along a subsequence, and whether some infinite Sidon set has $\lvert A\cap[1,x]\rvert\gg x^{1/2}/(\log x)^c$ for some $c>0$.
- **Why hard:** Erdős's $1000 prize problem on infinite Sidon sets: does every infinite Sidon set satisfy liminf |A ∩ [1,x]| / (x / log x)^{1/2} = 0 (improving Erdős's O((x / log x)^{1/2}) bound by o(1)), and does some infinite Sidon set achieve liminf >> x^{1/2} / (log x)^c?
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Target the SECOND clause (constructing a dense infinite Sidon set beating Ruzsa's x^{√2 - 1} up toward x^{1/2} / (log x)^c, linked to #39) OR try tightening Erdős's interval-variance proof of liminf <= C (x / log x)^{1/2} by analyzing multi-scale correlations.
- **Links:** [erdosproblems.com/1191](https://www.erdosproblems.com/1191) · [erdosledger.com/problems/1191](https://erdosledger.com/problems/1191) · [erdosproblems.ai/problems/1191](https://erdosproblems.ai/problems/1191) · [erdosproblemaday.com/problem/1191](https://erdosproblemaday.com/problem/1191) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1191.lean)

### <a id="problem-1192"></a>Problem #1192

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos1192.erdos_1192`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `9`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/1192.lean` · **OEIS:** None
- **Subtopics:** Additive combinatorics, Additive bases, additive basis · **Obstruction class:** `Additive Structure & Fourier / Inverse-Theorem Barrier`
- **Statement:** Asks whether, for every $r\ge2$, some basis $A$ of order $r$ has $\sum_{n\le x}f_r(n)^2\ll x$, where $f_r(n)$ counts the representations of $n$ as a sum of $r$ elements of $A$.
- **Why hard:** Constructing for every r >= 2 an additive basis A of order r with bounded second moment ∑_{n<=x} f_r(n)^2 << x (the L^2-averaged relaxation of Erdős–Turán #28) requires constant-on-average representation variance, whereas random bases give f_r(n) ~ log n and ∑ f_r^2 ~ x (log x)^2.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Focus on r = 2 first (a thin basis of order 2 with |A ∩ [1, x]| ~ c √x and bounded additive energy E(A ∩ [1, x]) << x), testing whether deterministic Cassels/Hofmeister-style thin bases can be perturbed to eliminate L^2 energy spikes.
- **Links:** [erdosproblems.com/1192](https://www.erdosproblems.com/1192) · [erdosledger.com/problems/1192](https://erdosledger.com/problems/1192) · [erdosproblems.ai/problems/1192](https://erdosproblems.ai/problems/1192) · [erdosproblemaday.com/problem/1192](https://erdosproblemaday.com/problem/1192) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1192.lean)

### <a id="problem-1194"></a>Problem #1194

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos1194.erdos_1194`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `7`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/1194.lean` · **OEIS:** None
- **Subtopics:** Additive combinatorics, Additive bases, Sidon sets, additive basis · **Obstruction class:** `Additive Structure & Fourier / Inverse-Theorem Barrier`
- **Statement:** Asks how fast $a_n/n$ must grow when $A\subset\mathbb{N}$ is a set in which every integer $n\ge1$ is uniquely a difference $a_n-b_n$ of two elements of $A$.
- **Why hard:** Determining the minimal growth of a_n / n for a unique-difference set A ⊂ N (every integer n >= 1 is uniquely a_n - b_n with a_n, b_n ∈ A) connects directly to dense infinite Sidon sets (#39), because covering all differences {1..N} uniquely imposes rigid spacing constraints on A.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Verify the exact indexing convention in `1194.lean`, compare greedy unique-difference constructions against known Sidon lower bounds, and test whether second-moment difference counting tightens lower bounds on a_n / n.
- **Links:** [erdosproblems.com/1194](https://www.erdosproblems.com/1194) · [erdosledger.com/problems/1194](https://erdosledger.com/problems/1194) · [erdosproblems.ai/problems/1194](https://erdosproblems.ai/problems/1194) · [erdosproblemaday.com/problem/1194](https://erdosproblemaday.com/problem/1194) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1194.lean)

### <a id="problem-1206"></a>Problem #1206

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos1206.erdos_1206.parts.i / Erdos1206.erdos_1206.parts.ii`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `7`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/1206.lean` · **OEIS:** A401479
- **Subtopics:** Number theory, Sidon sets · **Obstruction class:** `Additive Structure & Fourier / Inverse-Theorem Barrier`
- **Statement:** Asks whether $\{1,2^3,\ldots,N^3\}$ contains a Sidon set of size $\gg N$, and whether the cubes of some set of positive density form a Sidon set. A Sidon set has all pairwise sums distinct.
- **Why hard:** Asking whether {1^3, ..., N^3} contains a Sidon set of size >> N (or cubes of a positive-density set form a Sidon set): non-trivial solutions to a^3 + b^3 = c^3 + d^3 <= N^3 are only bounded by O(N^{4/3+ε}) (Heath-Brown/Browning), so probabilistic deletion stalls at N^{2/3 - ε} instead of Ω(N).
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Either sharpen the count of non-trivial cubic quadruples a^3 + b^3 = c^3 + d^3 below O(N^{4/3}) or seek an algebraic subset of integers A of positive density whose cubes avoid 4-term sum collisions via modular/cubic-reciprocity constraints.
- **Links:** [erdosproblems.com/1206](https://www.erdosproblems.com/1206) · [erdosledger.com/problems/1206](https://erdosledger.com/problems/1206) · [erdosproblems.ai/problems/1206](https://erdosproblems.ai/problems/1206) · [erdosproblemaday.com/problem/1206](https://erdosproblemaday.com/problem/1206) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1206.lean)
