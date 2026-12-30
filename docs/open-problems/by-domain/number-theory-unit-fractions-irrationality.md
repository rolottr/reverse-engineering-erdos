# Open Erdős Problems — Number Theory — Unit Fractions & Irrationality

Part of the [Open Erdős Problems Catalogue](../README.md) · [Master Table](../CATALOGUE.md) · Snapshot: `2026-12-30` (Erdős Ledger `open` + `partial` release `2026-12-26`).

## Domain Summary

- **Total problems in this domain:** 26 (21 strictly open, 5 partial)
- **Tier breakdown:** Tier A: 2 · Tier B: 2 · Tier C: 17 · Tier D: 5
- **Claim state:** unclaimed: 18 · partial-claim: 4 · main-claimed: 4
- **Formalized in `google-deepmind/formal-conjectures`:** 26 / 26
- **Prizes:** 0
- **Historical domain prior:** number theory: 2.3% of tagged (13/576; 3.0% of 429 attempted; docs/01 §6)

## Quick Index

| # | Tier | Claim State | Prize | FC | Ledger | EPAD Subs | Obstruction Class | Statement Summary |
|---:|---|---|---:|:---:|---|---:|---|---|
| [#68](#problem-68) | Tier D | `unclaimed` | — | Yes | open | 1 | Diophantine Approximation & Irrationality Barrier | Asks whether $\sum_{n\ge2}\frac{1}{n!-1}$ is irrational. |
| [#242](#problem-242) | Tier D | `unclaimed` | — | Yes | open | 2 | Egyptian Fractions & Greedy Denominator Dynamics | Asks whether $4/n=1/x+1/y+1/z$ has a solution in distinct positive integers $x<y<z$ for every $n>2$. |
| [#243](#problem-243) | Tier C | `unclaimed` | — | Yes | open | 4 | Diophantine Approximation & Irrationality Barrier | Asks whether every increasing integer sequence with $a_n/a_{n-1}^2\to1$ and $\sum 1/a_n$ rational must satisfy... |
| [#247](#problem-247) | Tier C | `unclaimed` | — | Yes | open | 1 | Diophantine Approximation & Irrationality Barrier | Asks whether $\sum_n 2^{-a_n}$ is transcendental for every increasing integer sequence $a_n$ with... |
| [#249](#problem-249) | Tier D | `unclaimed` | — | Yes | open | 3 | Diophantine Approximation & Irrationality Barrier | Asks whether $\sum_n \phi(n)/2^n$ is irrational, where $\phi$ is Euler's totient function. |
| [#251](#problem-251) | Tier D | `unclaimed` | — | Yes | open | 3 | Diophantine Approximation & Irrationality Barrier | Asks whether $\sum_n p_n/2^n$ is irrational, where $p_n$ is the $n$th prime. |
| [#257](#problem-257) | Tier C | `unclaimed` | — | Yes | open | 1 | Diophantine Approximation & Irrationality Barrier | Asks whether $\sum_{n\in A}\frac{1}{2^n-1}$ is irrational for every infinite set $A\subseteq\mathbb{N}$. |
| [#263](#problem-263) ⚠️ | Tier C | `partial-claim` | — | Yes | open | 1 | Diophantine Approximation & Irrationality Barrier | Asks whether $a_n=2^{2^n}$ makes $\sum 1/b_n$ irrational for every sequence of positive integers $b_n$ with... |
| [#264](#problem-264) ⚠️ | Tier C | `partial-claim` | — | Yes | open | 1 | Diophantine Approximation & Irrationality Barrier | Asks whether $a_n=2^n$ or $a_n=n!$ makes $\sum 1/(a_n+b_n)$ irrational for every bounded sequence of nonzero... |
| [#265](#problem-265) | Tier C | `unclaimed` | — | Yes | open | 2 | Diophantine Approximation & Irrationality Barrier | Asks how fast an increasing integer sequence $a_n$ can grow if $\sum 1/a_n$ and $\sum 1/(a_n-1)$ are both rational. |
| [#282](#problem-282) ⚠️ | Tier A | `partial-claim` | — | Yes | open | 3 | Egyptian Fractions & Greedy Denominator Dynamics | Asks whether the greedy algorithm for unit fractions, which always takes the least allowed denominator, terminates... |
| [#287](#problem-287) | Tier B | `unclaimed` | — | Yes | open | 7 | Egyptian Fractions & Greedy Denominator Dynamics | Asks whether every representation $1=1/n_1+\cdots+1/n_k$ with $1<n_1<\cdots<n_k$ has two consecutive denominators... |
| [#288](#problem-288) | Tier C | `unclaimed` | — | Yes | open | 4 | Egyptian Fractions & Greedy Denominator Dynamics | Asks whether only finitely many pairs of integer intervals $I_1,I_2$ satisfy... |
| [#291](#problem-291) ⚠️ | Tier C | `partial-claim` | — | Yes | partial | 6 | Multiplicative & Covering-System Structure | Asks whether $(a_n,L_n)=1$ and $(a_n,L_n)>1$ each hold for infinitely many $n$, where... |
| [#295](#problem-295) | Tier C | `unclaimed` | — | Yes | open | 13 | Egyptian Fractions & Greedy Denominator Dynamics | Asks whether $k(N)-(e-1)N\to\infty$, where $k(N)$ is the least number of distinct unit fractions, all with... |
| [#301](#problem-301) ⚠️ | Tier C | `main-claimed` | — | Yes | partial | 7 | Egyptian Fractions & Greedy Denominator Dynamics | A lower-bound construction proves $f(N)\ge(1/2+\varepsilon)N$ for a fixed $\varepsilon>0$ and every sufficiently... |
| [#302](#problem-302) ⚠️ | Tier C | `main-claimed` | — | Yes | partial | 39 | Egyptian Fractions & Greedy Denominator Dynamics | Asks for estimates of $f(N)$, the size of the largest $A\subseteq\{1,\ldots,N\}$ with no distinct $a,b,c\in A$... |
| [#307](#problem-307) | Tier B | `unclaimed` | — | Yes | open | 14 | Egyptian Fractions & Greedy Denominator Dynamics | Asks whether there are two finite sets of primes whose sums of reciprocals have product $1$. |
| [#308](#problem-308) ⚠️ | Tier C | `main-claimed` | — | Yes | partial | 0 | Egyptian Fractions & Greedy Denominator Dynamics | Asks for the least integer that is not a sum of distinct unit fractions with denominators at most $N$, and whether... |
| [#312](#problem-312) | Tier C | `unclaimed` | — | Yes | open | 3 | Egyptian Fractions & Greedy Denominator Dynamics | Asks whether, for some $c>0$, every large enough finite multiset of positive integers with reciprocal sum above... |
| [#313](#problem-313) | Tier C | `unclaimed` | — | Yes | open | 1 | Egyptian Fractions & Greedy Denominator Dynamics | Asks whether infinitely many sums of reciprocals of distinct primes equal $1-1/m$ for an integer $m\ge2$. |
| [#314](#problem-314) ⚠️ | Tier C | `main-claimed` | — | Yes | partial | 1 | Egyptian Fractions & Greedy Denominator Dynamics | Asks how small the excess $\epsilon(n)$ over $1$ can be when $1/n+1/(n+1)+\cdots$ is summed until it reaches $1$... |
| [#317](#problem-317) | Tier A | `unclaimed` | — | Yes | open | 4 | Finite Verification & Threshold-Collapse Gap | Asks whether, for some $c>0$ and every $n$, signs $\delta_k\in\{-1,0,1\}$ can be chosen with... |
| [#319](#problem-319) | Tier C | `unclaimed` | — | Yes | open | 4 | Egyptian Fractions & Greedy Denominator Dynamics | Asks for the size of the largest $A\subseteq\{1,\ldots,N\}$ with signs $\delta_n=\pm1$ such that... |
| [#495](#problem-495) | Tier D | `unclaimed` | — | Yes | open | 3 | Diophantine Approximation & Irrationality Barrier | Asks whether $\liminf_{n\to\infty} n\\|n\alpha\\|\\|n\beta\\|=0$ for all real $\alpha,\beta$, where $\\|x\\|$ is... |
| [#1049](#problem-1049) | Tier C | `unclaimed` | — | Yes | open | 1 | Diophantine Approximation & Irrationality Barrier | Asks whether $\sum_{n\ge1}1/(t^n-1)$ is irrational for every rational $t>1$. |

## Detailed Problem Profiles

### <a id="problem-68"></a>Problem #68

- **Tier:** `Tier D (Landmark Wall)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos68.erdos_68`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `1`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/68.lean` · **OEIS:** A331373
- **Subtopics:** Number theory, Irrationality · **Obstruction class:** `Diophantine Approximation & Irrationality Barrier`
- **Statement:** Asks whether $\sum_{n\ge2}\frac{1}{n!-1}$ is irrational.
- **Why hard:** Irrationality of ∑_{n>=2} 1/(n! - 1) resists Fourier/factorial-series irrationality proofs because the denominators n! - 1 do not divide each other and lack a clean p-adic valuation hierarchy; standard linear forms / Padé approximations do not yield rapid enough rational-approximation contradictions.
- **Technical lever:** Landmark barrier; restricted to conditional theorems, finite ranges, or sub-regimes.
- **Strategy forward:** Explore whether hypergeometric / Padé-type linear combinations or q-series analogues give an irrationality measure; avoid naive tail-bound attempts (the remainder decays like 1/n!, which is swallowed by lcm(1!-1,...,n!-1)).
- **Links:** [erdosproblems.com/68](https://www.erdosproblems.com/68) · [erdosledger.com/problems/68](https://erdosledger.com/problems/68) · [erdosproblems.ai/problems/68](https://erdosproblems.ai/problems/68) · [erdosproblemaday.com/problem/68](https://erdosproblemaday.com/problem/68) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/68.lean)

### <a id="problem-242"></a>Problem #242

- **Tier:** `Tier D (Landmark Wall)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos242.erdos_242`
- **Statuses:** Ledger `open` · `teorth` `falsifiable` · `erdosproblems.ai` `open` · EPAD submissions: `2`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/242.lean` · **OEIS:** A073101, A075245, A075246, A075247, A075248, A287116
- **Subtopics:** Number theory, Unit fractions · **Obstruction class:** `Egyptian Fractions & Greedy Denominator Dynamics`
- **Statement:** Asks whether $4/n=1/x+1/y+1/z$ has a solution in distinct positive integers $x<y<z$ for every $n>2$.
- **Why hard:** The Erdős–Straus conjecture (4/n = 1/x + 1/y + 1/z for all n > 2) reduces by Mordell's identities to primes p ≡ 1, 121, 169, 289, 361, 529 mod 840; analytic counting bounds show almost all primes have solutions, but ruling out every single residue-class escape hits deep class-number / quadratic-reciprocity barriers.
- **Technical lever:** Landmark barrier; restricted to conditional theorems, finite ranges, or sub-regimes.
- **Strategy forward:** Avoid blind computational sweeps (verified past 10^{17}); focus on covering new parametric quadratic families of primes or improving density bounds on exceptional primes.
- **Links:** [erdosproblems.com/242](https://www.erdosproblems.com/242) · [erdosledger.com/problems/242](https://erdosledger.com/problems/242) · [erdosproblems.ai/problems/242](https://erdosproblems.ai/problems/242) · [erdosproblemaday.com/problem/242](https://erdosproblemaday.com/problem/242) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/242.lean)

### <a id="problem-243"></a>Problem #243

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos243.erdos_243`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `4`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/243.lean` · **OEIS:** A000058
- **Subtopics:** Number theory, Irrationality · **Obstruction class:** `Diophantine Approximation & Irrationality Barrier`
- **Statement:** Asks whether every increasing integer sequence with $a_n/a_{n-1}^2\to1$ and $\sum 1/a_n$ rational must satisfy $a_n=a_{n-1}^2-a_{n-1}+1$ for all large $n$.
- **Why hard:** Proving Sylvester's recurrence a_n = a_{n-1}^2 - a_{n-1} + 1 is eventually forced whenever a_n / a_{n-1}^2 -> 1 and ∑ 1/a_n ∈ Q requires controlling tiny Diophantine remainders at the exact quadratic-growth critical threshold (slightly faster growth rates are settled in the literature).
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Search for a delicate counterexample sequence with a_n = a_{n-1}^2 - a_{n-1} + 1 + δ_n (small oscillating perturbations δ_n = o(a_{n-1}^2)) whose reciprocal sum still hits a rational, or sharpen remainder inequalities using 2-step greedy bounds.
- **Links:** [erdosproblems.com/243](https://www.erdosproblems.com/243) · [erdosledger.com/problems/243](https://erdosledger.com/problems/243) · [erdosproblems.ai/problems/243](https://erdosproblems.ai/problems/243) · [erdosproblemaday.com/problem/243](https://erdosproblemaday.com/problem/243) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/243.lean)

### <a id="problem-247"></a>Problem #247

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos247.erdos_247`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `1`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/247.lean` · **OEIS:** None
- **Subtopics:** Number theory, Irrationality · **Obstruction class:** `Diophantine Approximation & Irrationality Barrier`
- **Statement:** Asks whether $\sum_n 2^{-a_n}$ is transcendental for every increasing integer sequence $a_n$ with $\limsup a_n/n=\infty$.
- **Why hard:** Transcendence of ∑ 2^{-a_n} whenever limsup a_n/n = ∞ requires ruling out all algebraic numbers (even quadratic irrationals) having unbounded zero-runs of superlinear density in base 2 — a major wall in Mahler/Schmidt subspace theory (irrationality is easy, transcendence is hard).
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Explore whether Adamczewski–Bugeaud / Schmidt Subspace Theorem criteria apply under slightly stronger gap ratios, or test explicit algebraic numbers' binary expansion gap statistics.
- **Links:** [erdosproblems.com/247](https://www.erdosproblems.com/247) · [erdosledger.com/problems/247](https://erdosledger.com/problems/247) · [erdosproblems.ai/problems/247](https://erdosproblems.ai/problems/247) · [erdosproblemaday.com/problem/247](https://erdosproblemaday.com/problem/247) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/247.lean)

### <a id="problem-249"></a>Problem #249

- **Tier:** `Tier D (Landmark Wall)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos249.erdos_249`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `3`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/249.lean` · **OEIS:** A256936
- **Subtopics:** Number theory, Irrationality · **Obstruction class:** `Diophantine Approximation & Irrationality Barrier`
- **Statement:** Asks whether $\sum_n \phi(n)/2^n$ is irrational, where $\phi$ is Euler's totient function.
- **Why hard:** Irrationality of ∑ phi(n)/2^n lacks any known functional equation, modular form, or rapid-convergence Padé scheme; the totient values phi(n) fluctuate multiplicatively in ways that defeat base-2 periodicity arguments.
- **Technical lever:** Landmark barrier; restricted to conditional theorems, finite ranges, or sub-regimes.
- **Strategy forward:** Treat as a Diophantine irrationality wall; focus only on finite-precision rational-approximation experiments or related series with faster-growing denominators (like 2^{n^2}).
- **Links:** [erdosproblems.com/249](https://www.erdosproblems.com/249) · [erdosledger.com/problems/249](https://erdosledger.com/problems/249) · [erdosproblems.ai/problems/249](https://erdosproblems.ai/problems/249) · [erdosproblemaday.com/problem/249](https://erdosproblemaday.com/problem/249) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/249.lean)

### <a id="problem-251"></a>Problem #251

- **Tier:** `Tier D (Landmark Wall)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos251.erdos_251`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `3`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/251.lean` · **OEIS:** A098990
- **Subtopics:** Number theory, Irrationality · **Obstruction class:** `Diophantine Approximation & Irrationality Barrier`
- **Statement:** Asks whether $\sum_n p_n/2^n$ is irrational, where $p_n$ is the $n$th prime.
- **Why hard:** Irrationality of ∑ p_n / 2^n would follow from mild prime-gap irregularity if p_n grew faster, but linear-times-log growth p_n ~ n log n allows arbitrary base-2 carries to mask prime irregularity against periodic rational expansions.
- **Technical lever:** Landmark barrier; restricted to conditional theorems, finite ranges, or sub-regimes.
- **Strategy forward:** Treat as a Diophantine irrationality wall; note that even proving non-periodicity of the binary digits requires controlling large blocks of primes with carry propagation.
- **Links:** [erdosproblems.com/251](https://www.erdosproblems.com/251) · [erdosledger.com/problems/251](https://erdosledger.com/problems/251) · [erdosproblems.ai/problems/251](https://erdosproblems.ai/problems/251) · [erdosproblemaday.com/problem/251](https://erdosproblemaday.com/problem/251) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/251.lean)

### <a id="problem-257"></a>Problem #257

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos257.erdos_257`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `1`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/257.lean` · **OEIS:** None
- **Subtopics:** Irrationality · **Obstruction class:** `Diophantine Approximation & Irrationality Barrier`
- **Statement:** Asks whether $\sum_{n\in A}\frac{1}{2^n-1}$ is irrational for every infinite set $A\subseteq\mathbb{N}$.
- **Why hard:** Irrationality of the full series ∑_{n>=1} 1/(2^n - 1) (the Lambert series for tau(n)) and of various structured subsets is proved in the literature, yet an arbitrary infinite subset A ⊆ N can avoid every clean divisibility pattern of Mersenne numbers 2^n - 1.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Dual-track: try constructing a sparse recursive subset A whose Mersenne reciprocal sum telescopes to a rational (disproof via greedy binary cancellation), or extend the classical prime-divisor/Zsigmondy irrationality argument to dense/structured A.
- **Links:** [erdosproblems.com/257](https://www.erdosproblems.com/257) · [erdosledger.com/problems/257](https://erdosledger.com/problems/257) · [erdosproblems.ai/problems/257](https://erdosproblems.ai/problems/257) · [erdosproblemaday.com/problem/257](https://erdosproblemaday.com/problem/257) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/257.lean)

### <a id="problem-263"></a>Problem #263

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `partial-claim` · **Target clause:** `Erdos263.erdos_263.parts.i`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `1`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/263.lean` · **OEIS:** None
- **Subtopics:** Irrationality · **Obstruction class:** `Diophantine Approximation & Irrationality Barrier`
- **Statement:** Asks whether $a_n=2^{2^n}$ makes $\sum 1/b_n$ irrational for every sequence of positive integers $b_n$ with $b_n/a_n\to1$, and whether every $a_n$ with this property must satisfy $a_n^{1/n}\to\infty$.
- **Why hard:** Upstream FormalConjectures/ErdosProblems/263.lean marks Erdos263.erdos_263.parts.ii (whether every strictly increasing irrationality sequence satisfies a_n^{1/n} -> infinity) as research solved negatively (PALOMAR-2026-12-15-000015). Only Erdos263.erdos_263.parts.i — deciding whether a_n = 2^{2^n} is an irrationality sequence — remains open, sitting right on the critical doubly-exponential threshold between sub-doubly-exponential failure (arXiv:2406.17593) and super-doubly-exponential success.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Do not target Erdos263.erdos_263.parts.ii (already disproved in PALOMAR-2026-12-15-000015); focus exclusively on Erdos263.erdos_263.parts.i by testing explicit perturbations b_n = 2^{2^n} + c_n (c_n = o(2^{2^n})) via greedy rational-target chasing or sharpening doubly-exponential irrationality criteria.
- **Alert (⚠️):** Partial-claim alert (verified 2026-12-30): FormalConjectures/ErdosProblems/263.lean (https://github.com/google-deepmind/formal-conjectures/blob/384a0d0e79b08027ae992a3feda8fa75c794806a/FormalConjectures/ErdosProblems/263.lean) marks erdos_263.parts.ii as research solved; upstream formal_proof: https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-15-000015; remaining open upstream declaration(s): erdos_263.parts.i.
- **Links:** [erdosproblems.com/263](https://www.erdosproblems.com/263) · [erdosledger.com/problems/263](https://erdosledger.com/problems/263) · [erdosproblems.ai/problems/263](https://erdosproblems.ai/problems/263) · [erdosproblemaday.com/problem/263](https://erdosproblemaday.com/problem/263) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/263.lean)

### <a id="problem-264"></a>Problem #264

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `partial-claim` · **Target clause:** `Erdos264.erdos_264.parts.ii`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `1`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/264.lean` · **OEIS:** None
- **Subtopics:** Irrationality · **Obstruction class:** `Diophantine Approximation & Irrationality Barrier`
- **Statement:** Asks whether $a_n=2^n$ or $a_n=n!$ makes $\sum 1/(a_n+b_n)$ irrational for every bounded sequence of nonzero integers $b_n$ with $a_n+b_n\ne0$. The case $a_n=2^n$ is answered no.
- **Why hard:** With a_n = 2^n already answered negatively (2024 counterexample), the remaining case a_n = n! asks whether every bounded nonzero perturbation ∑ 1/(n! + b_n) is irrational — blocked by the inability to control lcm(n! + b_n) when b_n varies adversarially.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Adapt the 2024 rational-perturbation construction for 2^n to n! (testing if bounded b_n can cancel rational remainders iteratively), or establish a Padé/prime-factor obstruction for bounded shifts of n!.
- **Alert (⚠️):** Partial-claim alert (verified 2026-12-30): FormalConjectures/ErdosProblems/264.lean (https://github.com/google-deepmind/formal-conjectures/blob/384a0d0e79b08027ae992a3feda8fa75c794806a/FormalConjectures/ErdosProblems/264.lean) marks erdos_264.parts.i as research solved; upstream formal_proof: https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-04-000002; remaining open upstream declaration(s): erdos_264.parts.ii.
- **Links:** [erdosproblems.com/264](https://www.erdosproblems.com/264) · [erdosledger.com/problems/264](https://erdosledger.com/problems/264) · [erdosproblems.ai/problems/264](https://erdosproblems.ai/problems/264) · [erdosproblemaday.com/problem/264](https://erdosproblemaday.com/problem/264) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/264.lean)

### <a id="problem-265"></a>Problem #265

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos265.erdos_265`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `2`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/265.lean` · **OEIS:** None
- **Subtopics:** Irrationality · **Obstruction class:** `Diophantine Approximation & Irrationality Barrier`
- **Statement:** Asks how fast an increasing integer sequence $a_n$ can grow if $\sum 1/a_n$ and $\sum 1/(a_n-1)$ are both rational.
- **Why hard:** Determining the maximum growth rate of a_n such that both ∑ 1/a_n and ∑ 1/(a_n - 1) are rational sits near doubly-exponential growth (a_n^{1/2^n} -> c > 1 vs slower), because simultaneous Egyptian-fraction cancellation for shifted denominators resists standard Sylvester perturbation.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Construct explicit fast-growing integer sequences via coupled rational-approximation recurrences (e.g., parametric Pell/quadratic identities where both 1/a_n and 1/(a_n-1) telescope) to push the known growth lower bound.
- **Links:** [erdosproblems.com/265](https://www.erdosproblems.com/265) · [erdosledger.com/problems/265](https://erdosledger.com/problems/265) · [erdosproblems.ai/problems/265](https://erdosproblems.ai/problems/265) · [erdosproblemaday.com/problem/265](https://erdosproblemaday.com/problem/265) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/265.lean)

### <a id="problem-282"></a>Problem #282

- **Tier:** `Tier A (High AI/Hybrid Tractability)` · **Claim state:** `partial-claim` · **Target clause:** `Erdos282.erdos_282`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `3`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/282.lean` · **OEIS:** None
- **Subtopics:** Number theory, Unit fractions · **Obstruction class:** `Egyptian Fractions & Greedy Denominator Dynamics`
- **Statement:** Asks whether the greedy algorithm for unit fractions, which always takes the least allowed denominator, terminates for every rational in $(0,1)$ with odd denominator when only odd denominators are allowed.
- **Why hard:** The main conjecture Erdos282.erdos_282 asks whether greedy unit-fraction expansion with odd denominators terminates for every rational x in (0, 1) with odd denominator; a single trapped rational witness refutes it. Separately, Erdos-Graham conjectured that square-denominator greedy expansion (variants.sq) fails to terminate for almost all x (a single non-terminating witness supports rather than refutes an almost-always non-termination claim). Sibling variants.graham was disproved in open FormalConjectures PR#7716 (~110 lines of Lean).
- **Technical lever:** Universal odd-denominator greedy termination; a single rational witness with a provable non-termination invariant closes the disproof (~110-line Lean precedent in FormalConjectures PR#7716 for variants.graham).
- **Strategy forward:** Target the universally quantified odd-denominator statement Erdos282.erdos_282: run an exact-rational dynamics sweep over odd-denominator rationals x = p/q to search for a single witness trapped in a provable numerator or p-adic non-termination invariant, then formalize the disproof in Lean 4.
- **Alert (⚠️):** Partial-claim alert (verified 2026-12-30): sibling variant variants.graham is disproved in open FormalConjectures PR#7716 (https://github.com/google-deepmind/formal-conjectures/pull/7716); main odd-denominator erdos_282 and variants.sq remain open.
- **Links:** [erdosproblems.com/282](https://www.erdosproblems.com/282) · [erdosledger.com/problems/282](https://erdosledger.com/problems/282) · [erdosproblems.ai/problems/282](https://erdosproblems.ai/problems/282) · [erdosproblemaday.com/problem/282](https://erdosproblemaday.com/problem/282) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/282.lean)

### <a id="problem-287"></a>Problem #287

- **Tier:** `Tier B (Targeted Structural / Computational)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos287.erdos_287`
- **Statuses:** Ledger `open` · `teorth` `falsifiable` · `erdosproblems.ai` `open` · EPAD submissions: `7`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/287.lean` · **OEIS:** None
- **Subtopics:** Number theory, Unit fractions · **Obstruction class:** `Egyptian Fractions & Greedy Denominator Dynamics`
- **Statement:** Asks whether every representation $1=1/n_1+\cdots+1/n_k$ with $1<n_1<\cdots<n_k$ has two consecutive denominators differing by at least $3$.
- **Why hard:** Falsifiable Egyptian-fraction conjecture claiming every 1 = ∑ 1/n_i (1 < n_1 < ... < n_k) has max gap n_{i+1} - n_i >= 3; a single valid representation using only gaps in {1, 2} disproves it, while proving it requires controlling harmonic-tail sums of dense gap-<=2 integer sets.
- **Technical lever:** Bounded computational, algebraic, or structural sub-problem lever (see strategy_forward).
- **Strategy forward:** Run high-speed subset-sum / meet-in-the-middle / ILP witness search over small-gap denominator chains (gaps in {1, 2}, starting from n_1 = 2, 3, ..., 100) for a disproof, paired with 2-adic/p-adic valuation obstructions.
- **Links:** [erdosproblems.com/287](https://www.erdosproblems.com/287) · [erdosledger.com/problems/287](https://erdosledger.com/problems/287) · [erdosproblems.ai/problems/287](https://erdosproblems.ai/problems/287) · [erdosproblemaday.com/problem/287](https://erdosproblemaday.com/problem/287) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/287.lean)

### <a id="problem-288"></a>Problem #288

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos288.erdos_288`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `4`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/288.lean` · **OEIS:** None
- **Subtopics:** Number theory, Unit fractions · **Obstruction class:** `Egyptian Fractions & Greedy Denominator Dynamics`
- **Statement:** Asks whether only finitely many pairs of integer intervals $I_1,I_2$ satisfy $\sum_{n\in I_1}\frac{1}{n}+\sum_{n\in I_2}\frac{1}{n}\in\mathbb{N}$.
- **Why hard:** Showing only finitely many pairs of integer intervals I_1, I_2 satisfy ∑_{I_1} 1/n + ∑_{I_2} 1/n ∈ N generalizes Kürschák's theorem (one interval is never an integer for |I| > 1) to two intervals, where the unique-highest-power-of-2 argument breaks down via 2-adic cancellation between I_1 and I_2.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Analyze simultaneous p-adic valuations (p = 2, 3, 5) of endpoints of I_1, I_2 to bound interval lengths and ratios; run systematic computational search for all nontrivial solutions beyond known small pairs.
- **Links:** [erdosproblems.com/288](https://www.erdosproblems.com/288) · [erdosledger.com/problems/288](https://erdosledger.com/problems/288) · [erdosproblems.ai/problems/288](https://erdosproblems.ai/problems/288) · [erdosproblemaday.com/problem/288](https://erdosproblemaday.com/problem/288) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/288.lean)

### <a id="problem-291"></a>Problem #291

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `partial-claim` · **Target clause:** `Erdos291.erdos_291.parts.i`
- **Statuses:** Ledger `partial` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `6`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/291.lean` · **OEIS:** A110566
- **Subtopics:** Number theory, Unit fractions · **Obstruction class:** `Multiplicative & Covering-System Structure`
- **Statement:** Asks whether $(a_n,L_n)=1$ and $(a_n,L_n)>1$ each hold for infinitely many $n$, where $L_n=\mathrm{lcm}(1,\ldots,n)$ and $\sum_{k\le n}1/k=a_n/L_n$.
- **Why hard:** For harmonic sums H_n = a_n / L_n (L_n = lcm(1..n)), showing gcd(a_n, L_n) > 1 infinitely often is known (via Wolstenholme/p-adic congruences), while showing gcd(a_n, L_n) = 1 infinitely often requires avoiding simultaneous divisibility of harmonic numerators by every prime p <= n (tied to Artin/Wolstenholme randomness).
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Focus exclusively on the open half gcd(a_n, L_n) = 1 infinitely often; check whether p-adic / sieve heuristics give conditional results, and record exact computational milestones.
- **Alert (⚠️):** Partial-claim alert (verified 2026-12-30): FormalConjectures/ErdosProblems/291.lean (https://github.com/google-deepmind/formal-conjectures/blob/384a0d0e79b08027ae992a3feda8fa75c794806a/FormalConjectures/ErdosProblems/291.lean) marks erdos_291.parts.ii as research solved; remaining open upstream declaration(s): erdos_291.parts.i.
- **Links:** [erdosproblems.com/291](https://www.erdosproblems.com/291) · [erdosledger.com/problems/291](https://erdosledger.com/problems/291) · [erdosproblems.ai/problems/291](https://erdosproblems.ai/problems/291) · [erdosproblemaday.com/problem/291](https://erdosproblemaday.com/problem/291) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/291.lean)

### <a id="problem-295"></a>Problem #295

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos295.erdos_295`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `13`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/295.lean` · **OEIS:** A192881
- **Subtopics:** Number theory, Unit fractions · **Obstruction class:** `Egyptian Fractions & Greedy Denominator Dynamics`
- **Statement:** Asks whether $k(N)-(e-1)N\to\infty$, where $k(N)$ is the least number of distinct unit fractions, all with denominators at least $N$, that sum to $1$.
- **Why hard:** Proving k(N) - (e - 1)N -> ∞ for the shortest Egyptian representation of 1 with denominators >= N requires improving the sharp harmonic-series remainder approximation ∑_{N}^{N+k} 1/n = 1 beyond O(1/N) to capture arithmetic integrality losses of the last few fractions.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Combine sharp Euler–Maclaurin estimates on ∑_{N}^{M} 1/n with prime-power / lcm divisibility constraints on the omitted denominators in [N, M] to force an unbounded surplus above (e - 1)N.
- **Links:** [erdosproblems.com/295](https://www.erdosproblems.com/295) · [erdosledger.com/problems/295](https://erdosledger.com/problems/295) · [erdosproblems.ai/problems/295](https://erdosproblems.ai/problems/295) · [erdosproblemaday.com/problem/295](https://erdosproblemaday.com/problem/295) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/295.lean)

### <a id="problem-301"></a>Problem #301

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `main-claimed` · **Target clause:** `Erdos301.erdos_301.parts.i.liminf / Erdos301.erdos_301.parts.i.limsup / Erdos301.erdos_301.parts.ii`
- **Statuses:** Ledger `partial` · `teorth` `open` · `erdosproblems.ai` `solved` · EPAD submissions: `7`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/301.lean` · **OEIS:** A390394
- **Subtopics:** Number theory, Unit fractions · **Obstruction class:** `Egyptian Fractions & Greedy Denominator Dynamics`
- **Statement:** A lower-bound construction proves $f(N)\ge(1/2+\varepsilon)N$ for a fixed $\varepsilon>0$ and every sufficiently large $N$. The sets exclude reciprocal relations of all lengths among distinct members. The sharp asymptotic remains open.
- **Why hard:** For sets A ⊂ {1..N} avoiding 1/a = 1/b_1 + ... + 1/b_k, the conjectured upper bound (1/2 + o(1))N was disproved (via a >= (1/2 + ε)N lower-bound construction, marked solved/disproved on erdosproblems.ai), leaving the sharp asymptotic constant c = lim f(N)/N open.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Audit the > 1/2 lower-bound construction cited on erdosproblems.ai and optimize smooth-denominator / interval-packing templates via LP/ILP to tighten both lower and upper bounds on lim f(N)/N.
- **Alert (⚠️):** Cross-tracker alert (verified 2026-12-30): erdosproblems.ai (https://erdosproblems.ai/problems/301) marks 'solved/disproved' for f(N) = (1/2+o(1))N; Erdos Ledger marks 'partial' because the sharp asymptotic order of f(N) remains open.
- **Links:** [erdosproblems.com/301](https://www.erdosproblems.com/301) · [erdosledger.com/problems/301](https://erdosledger.com/problems/301) · [erdosproblems.ai/problems/301](https://erdosproblems.ai/problems/301) · [erdosproblemaday.com/problem/301](https://erdosproblemaday.com/problem/301) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/301.lean)

### <a id="problem-302"></a>Problem #302

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `main-claimed` · **Target clause:** `Erdos302.erdos_302.parts.i`
- **Statuses:** Ledger `partial` · `teorth` `open` · `erdosproblems.ai` `solved` · EPAD submissions: `39`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/302.lean` · **OEIS:** A390395
- **Subtopics:** Number theory, Unit fractions · **Obstruction class:** `Egyptian Fractions & Greedy Denominator Dynamics`
- **Statement:** Asks for estimates of $f(N)$, the size of the largest $A\subseteq\{1,\ldots,N\}$ with no distinct $a,b,c\in A$ satisfying $1/a=1/b+1/c$, and whether $f(N)=(\frac{1}{2}+o(1))N$.
- **Why hard:** For sets A ⊂ {1..N} avoiding 3-term unit-fraction equations 1/a = 1/b + 1/c, the (1/2 + o(1))N guess was also refuted (marked solved/disproved on erdosproblems.ai), leaving the true maximal density c in (1/2, 1) open.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Optimize multiplicative-pattern avoiding sets (parameterizing a = dxy, b = dx(x+y), c = dy(x+y)) via weighted independent-set / LP relaxations to narrow the optimal density constant.
- **Alert (⚠️):** Cross-tracker alert (verified 2026-12-30): erdosproblems.ai (https://erdosproblems.ai/problems/302) marks 'solved/disproved' for f(N) = (1/2+o(1))N; Erdos Ledger marks 'partial' because the sharp density remains open.
- **Links:** [erdosproblems.com/302](https://www.erdosproblems.com/302) · [erdosledger.com/problems/302](https://erdosledger.com/problems/302) · [erdosproblems.ai/problems/302](https://erdosproblems.ai/problems/302) · [erdosproblemaday.com/problem/302](https://erdosproblemaday.com/problem/302) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/302.lean)

### <a id="problem-307"></a>Problem #307

- **Tier:** `Tier B (Targeted Structural / Computational)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos307.erdos_307`
- **Statuses:** Ledger `open` · `teorth` `verifiable` · `erdosproblems.ai` `open` · EPAD submissions: `14`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/307.lean` · **OEIS:** None
- **Subtopics:** Number theory, Unit fractions · **Obstruction class:** `Egyptian Fractions & Greedy Denominator Dynamics`
- **Statement:** Asks whether there are two finite sets of primes whose sums of reciprocals have product $1$.
- **Why hard:** Verifiable existential problem asking for two finite prime sets P, Q with (∑_{p in P} 1/p)(∑_{q in Q} 1/q) = 1; clearing denominators gives a symmetric multilinear divisibility constraint ∏ P · ∏ Q | (∑ ∏ P\{p})(∑ ∏ Q\{q}) that resists naive search due to rapid growth of primorial products.
- **Technical lever:** Bounded computational, algebraic, or structural sub-problem lever (see strategy_forward).
- **Strategy forward:** Run dual-track: (1) targeted meet-in-the-middle / lattice-reduction search over subsets of small primes where ∑ 1/p and ∑ 1/q have matching small reduced denominators; (2) check local p-adic valuation obstructions (especially p = 2, 3, 5) on shared vs disjoint P, Q.
- **Links:** [erdosproblems.com/307](https://www.erdosproblems.com/307) · [erdosledger.com/problems/307](https://erdosledger.com/problems/307) · [erdosproblems.ai/problems/307](https://erdosproblems.ai/problems/307) · [erdosproblemaday.com/problem/307](https://erdosproblemaday.com/problem/307) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/307.lean)

### <a id="problem-308"></a>Problem #308

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `main-claimed` · **Target clause:** `Erdos308.erdos_308.variants.all_N`
- **Statuses:** Ledger `partial` · `teorth` `proved (Lean)` · `erdosproblems.ai` `solved` · EPAD submissions: `0`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/308.lean` · **OEIS:** A101877
- **Subtopics:** Number theory, Unit fractions · **Obstruction class:** `Egyptian Fractions & Greedy Denominator Dynamics`
- **Statement:** Asks for the least integer that is not a sum of distinct unit fractions with denominators at most $N$, and whether the representable integers form an initial segment. A corrected version asks for large $N$ whether that integer is $\lfloor\sum_{n\le N}1/n\rfloor$ or one more.
- **Why hard:** Determining the exact least integer unrepresentable as a sum of distinct unit fractions with denominators <= N (and whether representable integers form {1..m}) has recent Lean-verified progress on teorth/epai, while the sharp corrected threshold (floor(H_N) vs floor(H_N)+1 for all large N) remains delicate.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Audit the Lean proof linked in teorth/erdosproblems to isolate which exact clause (initial-segment vs exact value floor(H_N)) remains open, then attack the remaining boundary case with harmonic-sum and Egyptian-fraction decompositions.
- **Alert (⚠️):** Cross-tracker alert (verified 2026-12-30): teorth marks 'proved (Lean)' and erdosproblems.ai (https://erdosproblems.ai/problems/308) marks 'solved/proved'; Erdos Ledger keeps 'partial' for the exact threshold floor(H_N) vs floor(H_N)+1.
- **Links:** [erdosproblems.com/308](https://www.erdosproblems.com/308) · [erdosledger.com/problems/308](https://erdosledger.com/problems/308) · [erdosproblems.ai/problems/308](https://erdosproblems.ai/problems/308) · [erdosproblemaday.com/problem/308](https://erdosproblemaday.com/problem/308) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/308.lean)

### <a id="problem-312"></a>Problem #312

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos312.erdos_312`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `3`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/312.lean` · **OEIS:** None
- **Subtopics:** Number theory, Unit fractions · **Obstruction class:** `Egyptian Fractions & Greedy Denominator Dynamics`
- **Statement:** Asks whether, for some $c>0$, every large enough finite multiset of positive integers with reciprocal sum above $K$ has a subset whose reciprocal sum lies in $(1-e^{-cK},1]$.
- **Why hard:** Showing any finite multiset A with ∑ 1/n > K has a subset with reciprocal sum in (1 - e^{-cK}, 1] strengthens Erdős–Graham's 1 - c/K^2 bound to exponential precision; greedy packing fails near 1 when A mixes large and tiny denominators unevenly.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Explore subset-sum Fourier/Littlewood–Offord or probabilistic splitting of A into dyadic denominator shells to upgrade the algebraic K^{-2} gap toward stretched-exponential or exponential decay.
- **Links:** [erdosproblems.com/312](https://www.erdosproblems.com/312) · [erdosledger.com/problems/312](https://erdosledger.com/problems/312) · [erdosproblems.ai/problems/312](https://erdosproblems.ai/problems/312) · [erdosproblemaday.com/problem/312](https://erdosproblemaday.com/problem/312) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/312.lean)

### <a id="problem-313"></a>Problem #313

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos313.erdos_313`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `1`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/313.lean` · **OEIS:** A054377
- **Subtopics:** Number theory, Unit fractions · **Obstruction class:** `Egyptian Fractions & Greedy Denominator Dynamics`
- **Statement:** Asks whether infinitely many sums of reciprocals of distinct primes equal $1-1/m$ for an integer $m\ge2$.
- **Why hard:** Asking for infinitely many primary pseudoperfect numbers (1/p_1 + ... + 1/p_k = 1 - 1/m with distinct primes p_i, so m | ∏ p_i and p_i | m + ∏ p_j) reduces to finding infinitely many prime-factorizable solutions of a Znám-like congruence system, where known solutions (only 8 known) explode doubly-exponentially.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Search computationally for new primary pseudoperfect solutions via modular branching on prime divisors of k·∏ p_i + 1, and study whether structural congruences bound or generate infinite families.
- **Links:** [erdosproblems.com/313](https://www.erdosproblems.com/313) · [erdosledger.com/problems/313](https://erdosledger.com/problems/313) · [erdosproblems.ai/problems/313](https://erdosproblems.ai/problems/313) · [erdosproblemaday.com/problem/313](https://erdosproblemaday.com/problem/313) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/313.lean)

### <a id="problem-314"></a>Problem #314

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `main-claimed` · **Target clause:** `Erdos314.erdos_314`
- **Statuses:** Ledger `partial` · `teorth` `proved (Lean)` · `erdosproblems.ai` `solved` · EPAD submissions: `1`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/314.lean` · **OEIS:** None
- **Subtopics:** Number theory, Unit fractions · **Obstruction class:** `Egyptian Fractions & Greedy Denominator Dynamics`
- **Statement:** Asks how small the excess $\epsilon(n)$ over $1$ can be when $1/n+1/(n+1)+\cdots$ is summed until it reaches $1$, and whether $\liminf n^2\epsilon(n)=0$.
- **Why hard:** Determining how small the harmonic-block excess eps(n) = ∑_{n<=k<=m} 1/k - 1 can get saw liminf n^2 eps(n) = 0 proved in Lean (teorth/epai), while finding the true minimal order of eps(n) (e.g., whether eps(n) < n^{-2-c} or how close (m+1/2)/(n-1/2) approximates e) ties into irrationality measures of e.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Verify exact scope of the Lean proof on teorth/erdosproblems; focus any new work solely on the sharper lower/upper order of eps(n) via continued-fraction convergents to e.
- **Alert (⚠️):** Cross-tracker alert (verified 2026-12-30): teorth marks 'proved (Lean)' and erdosproblems.ai (https://erdosproblems.ai/problems/314) marks 'solved/proved' for liminf n^2 eps(n) = 0; Erdos Ledger keeps 'partial' for exact minimal growth of eps(n).
- **Links:** [erdosproblems.com/314](https://www.erdosproblems.com/314) · [erdosledger.com/problems/314](https://erdosledger.com/problems/314) · [erdosproblems.ai/problems/314](https://erdosproblems.ai/problems/314) · [erdosproblemaday.com/problem/314](https://erdosproblemaday.com/problem/314) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/314.lean)

### <a id="problem-317"></a>Problem #317

- **Tier:** `Tier A (High AI/Hybrid Tractability)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos317.erdos_317.variants.claim2`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `4`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/317.lean` · **OEIS:** None
- **Subtopics:** Number theory, Unit fractions · **Obstruction class:** `Finite Verification & Threshold-Collapse Gap`
- **Statement:** Asks whether, for some $c>0$ and every $n$, signs $\delta_k\in\{-1,0,1\}$ can be chosen with $0<|\sum_{k\le n}\delta_k/k|<c/2^n$.
- **Why hard:** The second clause (Erdos317.erdos_317.variants.claim2) asks whether |sum_{k=1}^n delta_k / k| > 1 / lcm(1..n) whenever nonzero for all sufficiently large n (equivalently, ruling out exact equality = 1 / lcm(1..n)). Equality has been ruled out computationally for every 5 <= n <= 200,000 (at n = 5, the minimum nonzero value is 2/60 > 1/60), pointing toward an elementary prime-power congruence proof of variants.claim2 for all n >= 5; the first clause (< c / 2^n) is harder.
- **Technical lever:** Equality |sum delta_k/k| = 1/lcm(1..n) is ruled out computationally for 5 <= n <= 200,000 (minimum nonzero value at n = 5 is 2/60); prime-power congruence obstruction over primes p in (n/2, n].
- **Strategy forward:** Target variants.claim2 directly: analyze the forced residues delta_p == +-(L_n / p)^(-1) mod p for primes p in (n/2, n] and prime powers to prove |sum delta_k / k| != 1 / lcm(1..n) for all n >= N_0, then close 5 <= n < N_0 by exact finite verification in Lean.
- **Links:** [erdosproblems.com/317](https://www.erdosproblems.com/317) · [erdosledger.com/problems/317](https://erdosledger.com/problems/317) · [erdosproblems.ai/problems/317](https://erdosproblems.ai/problems/317) · [erdosproblemaday.com/problem/317](https://erdosproblemaday.com/problem/317) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/317.lean)

### <a id="problem-319"></a>Problem #319

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos319.erdos_319`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `4`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/319.lean` · **OEIS:** A402839
- **Subtopics:** Number theory, Unit fractions · **Obstruction class:** `Egyptian Fractions & Greedy Denominator Dynamics`
- **Statement:** Asks for the size of the largest $A\subseteq\{1,\ldots,N\}$ with signs $\delta_n=\pm1$ such that $\sum_{n\in A}\delta_n/n=0$ but no proper non-empty subset of $A$ gives zero.
- **Why hard:** Finding the maximum size of a minimal zero-sum signed unit-fraction set A ⊆ {1..N} (∑ δ_n/n = 0 with no proper nonempty zero subsum) requires balancing large prime denominators that must cancel in pairs against arbitrary subset-sum avoidance across {1..N}.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Use integer linear programming and SAT on small N to identify optimal sign patterns and forbidden-prime structures, then lift periodic smooth-multiple constructions to sharpen asymptotic lower bounds.
- **Links:** [erdosproblems.com/319](https://www.erdosproblems.com/319) · [erdosledger.com/problems/319](https://erdosledger.com/problems/319) · [erdosproblems.ai/problems/319](https://erdosproblems.ai/problems/319) · [erdosproblemaday.com/problem/319](https://erdosproblemaday.com/problem/319) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/319.lean)

### <a id="problem-495"></a>Problem #495

- **Tier:** `Tier D (Landmark Wall)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos495.erdos_495`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `3`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/495.lean` · **OEIS:** None
- **Subtopics:** Diophantine approximation, Number theory · **Obstruction class:** `Diophantine Approximation & Irrationality Barrier`
- **Statement:** Asks whether $\liminf_{n\to\infty} n\|n\alpha\|\|n\beta\|=0$ for all real $\alpha,\beta$, where $\|x\|$ is the distance from $x$ to the nearest integer.
- **Why hard:** Littlewood's conjecture (liminf n ||n alpha|| ||n beta|| = 0 for all real alpha, beta) is a celebrated landmark wall in Diophantine approximation and homogeneous dynamics; measure-rigidity results prove the exception set has Hausdorff dimension 0, yet ruling out every single exception remains open.
- **Technical lever:** Landmark barrier; restricted to conditional theorems, finite ranges, or sub-regimes.
- **Strategy forward:** Do not attempt unconditionally; treat as a homogeneous-dynamics / measure-rigidity landmark wall.
- **Links:** [erdosproblems.com/495](https://www.erdosproblems.com/495) · [erdosledger.com/problems/495](https://erdosledger.com/problems/495) · [erdosproblems.ai/problems/495](https://erdosproblems.ai/problems/495) · [erdosproblemaday.com/problem/495](https://erdosproblemaday.com/problem/495) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/495.lean)

### <a id="problem-1049"></a>Problem #1049

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos1049.erdos_1049`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `1`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/1049.lean` · **OEIS:** None
- **Subtopics:** Irrationality · **Obstruction class:** `Diophantine Approximation & Irrationality Barrier`
- **Statement:** Asks whether $\sum_{n\ge1}1/(t^n-1)$ is irrational for every rational $t>1$.
- **Why hard:** Irrationality of the Lambert series ∑_{n>=1} 1/(t^n - 1) for every rational t > 1 (proved in 1948 for all integers t >= 2; non-integer rationals t = p/q > 1 fail that divisibility argument because denominators p^n - q^n grow as p^n rather than (p/q)^n).
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Explore whether Padé approximation / q-hypergeometric linear forms (which work when q is very small relative to p, e.g., p > q^C) can be extended to tighter rational ranges p/q > 1 and formalized in Lean.
- **Links:** [erdosproblems.com/1049](https://www.erdosproblems.com/1049) · [erdosledger.com/problems/1049](https://erdosledger.com/problems/1049) · [erdosproblems.ai/problems/1049](https://erdosproblems.ai/problems/1049) · [erdosproblemaday.com/problem/1049](https://erdosproblemaday.com/problem/1049) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1049.lean)
