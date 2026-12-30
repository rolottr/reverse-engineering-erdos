# Open Erdős Problems — Number Theory — Primes & Analytic

Part of the [Open Erdős Problems Catalogue](../README.md) · [Master Table](../CATALOGUE.md) · Snapshot: `2026-12-30` (Erdős Ledger `open` + `partial` release `2026-12-26`).

## Domain Summary

- **Total problems in this domain:** 76 (72 strictly open, 4 partial)
- **Tier breakdown:** Tier A: 0 · Tier B: 7 · Tier C: 52 · Tier D: 17
- **Claim state:** unclaimed: 68 · partial-claim: 5 · main-claimed: 3
- **Formalized in `google-deepmind/formal-conjectures`:** 75 / 76
- **Prizes:** 3
- **Historical domain prior:** primes: 1.6% of tagged (1/62; number theory: 2.3% of 576; docs/01 §6)

## Quick Index

| # | Tier | Claim State | Prize | FC | Ledger | EPAD Subs | Obstruction Class | Statement Summary |
|---:|---|---|---:|:---:|---|---:|---|---|
| [#5](#problem-5) | Tier D | `unclaimed` | — | Yes | open | 1 | Analytic Prime-Distribution & Sieve Barrier | Asks whether, for every $C\ge 0$, some sequence of indices $n_i$ has $(p_{n_i+1}-p_{n_i})/\log n_i\to C$, where... |
| [#7](#problem-7) | Tier B | `unclaimed` | USD 25 | Yes | open | 8 | Multiplicative & Covering-System Structure | Asks whether there is a covering system of congruences whose moduli are distinct, all odd, and all strictly... |
| [#9](#problem-9) | Tier C | `unclaimed` | — | Yes | open | 6 | Analytic Prime-Distribution & Sieve Barrier | Asks whether the odd integers not of the form $p+2^k+2^l$, with $p$ prime and $k,l\geq 0$, have positive upper... |
| [#10](#problem-10) | Tier C | `unclaimed` | — | Yes | partial | 7 | Analytic Prime-Distribution & Sieve Barrier | Asks whether some fixed $k$ makes every large integer the sum of a prime and at most $k$ powers of 2. It is open... |
| [#11](#problem-11) | Tier C | `unclaimed` | — | Yes | open | 3 | Multiplicative & Covering-System Structure | Asks whether every large odd integer is the sum of a squarefree number and a power of 2. |
| [#15](#problem-15) | Tier C | `unclaimed` | — | Yes | open | 2 | Analytic Prime-Distribution & Sieve Barrier | Asks whether $\sum_{n\ge 1}(-1)^n n/p_n$ converges, where $p_n$ is the $n$th prime; open. Convergence is proved... |
| [#17](#problem-17) | Tier D | `unclaimed` | — | Yes | open | 1 | Analytic Prime-Distribution & Sieve Barrier | Asks whether infinitely many primes $p$ have every even $n\le p-3$ expressible as $q_1-q_2$ with primes... |
| [#25](#problem-25) | Tier C | `unclaimed` | — | Yes | open | 6 | Multiplicative & Covering-System Structure | Asks whether the integers avoiding a chosen residue class for each modulus in an increasing sequence always have a... |
| [#49](#problem-49) ⚠️ | Tier C | `main-claimed` | — | Yes | partial | 0 | Multiplicative & Covering-System Structure | Asks whether a set $A\subseteq\{1,\ldots,N\}$ on which Euler's totient function $\phi$ is strictly increasing has... |
| [#50](#problem-50) | Tier C | `unclaimed` | USD 250 | Yes | open | 7 | Complex / Real Analytic Extremal Barrier | Asks whether the density $f(c)$ of the integers $n$ with $\phi(n)<cn$, as a function of $c$, ever has a positive... |
| [#51](#problem-51) | Tier C | `unclaimed` | — | Yes | open | 3 | Multiplicative & Covering-System Structure | Asks whether some infinite set $A$ of totient values has $n_a/a\to\infty$, where $n_a$ is the least $n$ with... |
| [#141](#problem-141) | Tier D | `unclaimed` | — | Yes | open | 3 | Analytic Prime-Distribution & Sieve Barrier | Asks whether, for every $k\ge3$, there are $k$ consecutive primes in arithmetic progression. |
| [#200](#problem-200) | Tier D | `unclaimed` | — | Yes | open | 1 | Analytic Prime-Distribution & Sieve Barrier | Asks whether the longest arithmetic progression of primes in $\{1,\ldots,N\}$ has length $o(\log N)$. |
| [#203](#problem-203) | Tier B | `unclaimed` | — | Yes | open | 11 | Multiplicative & Covering-System Structure | Asks whether some integer $m\ge1$ coprime to $6$ makes $2^k3^\ell m+1$ composite for all $k,\ell\ge0$. |
| [#208](#problem-208) ⚠️ | Tier D | `partial-claim` | — | Yes | open | 2 | Analytic Prime-Distribution & Sieve Barrier | Asks whether the gap after the squarefree number $s_n$ is $\ll_\epsilon s_n^{\epsilon}$ for every $\epsilon>0$... |
| [#218](#problem-218) | Tier D | `unclaimed` | — | Yes | open | 3 | Analytic Prime-Distribution & Sieve Barrier | Asks whether the $n$ with $d_{n+1}\ge d_n$ and those with $d_{n+1}\le d_n$ each have density $1/2$, where... |
| [#233](#problem-233) | Tier D | `unclaimed` | — | Yes | open | 3 | Analytic Prime-Distribution & Sieve Barrier | Asks whether $\sum_{n\le N}d_n^2\ll N(\log N)^2$, where $d_n=p_{n+1}-p_n$ is the gap after the $n$th prime. |
| [#234](#problem-234) | Tier D | `unclaimed` | — | Yes | open | 1 | Analytic Prime-Distribution & Sieve Barrier | Asks whether, for every $c\ge0$, the density $f(c)$ of integers $n$ with $p_{n+1}-p_n<c\log n$ exists and is a... |
| [#236](#problem-236) | Tier C | `unclaimed` | — | Yes | open | 6 | Analytic Prime-Distribution & Sieve Barrier | Asks whether the number $f(n)$ of solutions of $n=p+2^k$, with $p$ prime and $k\ge0$, satisfies $f(n)=o(\log n)$. |
| [#238](#problem-238) | Tier D | `unclaimed` | — | Yes | open | 5 | Analytic Prime-Distribution & Sieve Barrier | Asks whether, for any $c_1,c_2>0$ and all large $x$, there are more than $c_1\log x$ consecutive primes $\le x$... |
| [#244](#problem-244) | Tier C | `unclaimed` | — | Yes | open | 1 | Analytic Prime-Distribution & Sieve Barrier | Asks whether, for $C>1$, the integers of the form $p+\lfloor C^k\rfloor$, with $p$ prime and $k\ge0$, have... |
| [#273](#problem-273) | Tier B | `unclaimed` | — | Yes | open | 18 | Multiplicative & Covering-System Structure | Asks whether there is a covering system of congruences whose moduli are all of the form $p-1$ for primes $p\ge5$. |
| [#276](#problem-276) | Tier C | `unclaimed` | — | Yes | open | 2 | Multiplicative & Covering-System Structure | Asks whether some Fibonacci-type sequence has all terms composite while no integer shares a factor with every term. |
| [#334](#problem-334) | Tier C | `unclaimed` | — | No | open | 2 | Analytic Prime-Distribution & Sieve Barrier | Asks for the best $f(n)$ such that every $n$ is a sum of two integers with no prime factor larger than $f(n)$... |
| [#368](#problem-368) | Tier C | `unclaimed` | — | Yes | open | 3 | Analytic Prime-Distribution & Sieve Barrier | Asks how large the largest prime factor of $n(n+1)$ is. |
| [#375](#problem-375) | Tier D | `unclaimed` | — | Yes | open | 3 | Analytic Prime-Distribution & Sieve Barrier | Asks whether any $k$ consecutive composite integers $n+1,\ldots,n+k$ can be assigned distinct primes... |
| [#382](#problem-382) | Tier C | `unclaimed` | — | Yes | open | 4 | Analytic Prime-Distribution & Sieve Barrier | Asks whether an interval $[u,v]$ in which the largest prime dividing the product appears at least twice must have... |
| [#383](#problem-383) | Tier C | `unclaimed` | — | Yes | open | 2 | Analytic Prime-Distribution & Sieve Barrier | Asks whether, for every $k$, infinitely many primes $p$ are the largest prime factor of... |
| [#385](#problem-385) | Tier C | `unclaimed` | — | Yes | open | 4 | Analytic Prime-Distribution & Sieve Barrier | Asks whether the maximum of $m+p(m)$ over composite $m<n$, where $p(m)$ is the least prime factor of $m$, exceeds... |
| [#428](#problem-428) | Tier D | `unclaimed` | — | Yes | open | 1 | Analytic Prime-Distribution & Sieve Barrier | Asks whether there is a set $A\subseteq\mathbb{N}$ with $\liminf\lvert A\cap[1,x]\rvert/\pi(x)>0$ such that, for... |
| [#430](#problem-430) | Tier B | `unclaimed` | — | Yes | open | 3 | Multiplicative & Covering-System Structure | Asks whether, for all large $n$, the decreasing sequence with $a_1=n-1$ and each $a_k$ the greatest integer in... |
| [#445](#problem-445) | Tier C | `unclaimed` | — | Yes | open | 5 | Analytic Prime-Distribution & Sieve Barrier | Asks whether, for every $c>1/2$ and every large enough prime $p$, each interval $(n,n+p^c)$ contains $a,b$ with... |
| [#451](#problem-451) | Tier C | `unclaimed` | — | Yes | open | 3 | Multiplicative & Covering-System Structure | Asks for estimates of $n_k$, the least integer $>2k$ such that $\prod_{1\le i\le k}(n_k-i)$ has no prime factor in... |
| [#454](#problem-454) | Tier C | `unclaimed` | — | Yes | open | 6 | Analytic Prime-Distribution & Sieve Barrier | Asks whether $f(n)=\min_{i<n}(p_{n+i}+p_{n-i})$, the least sum of two primes placed symmetrically around $p_n$... |
| [#458](#problem-458) | Tier C | `unclaimed` | — | Yes | open | 5 | Analytic Prime-Distribution & Sieve Barrier | Asks whether $[1,\ldots,p_{k+1}-1]<p_k[1,\ldots,p_k]$ for all $k\ge1$, where $[1,\ldots,n]$ is the least common... |
| [#461](#problem-461) | Tier C | `unclaimed` | — | Yes | open | 8 | Multiplicative & Covering-System Structure | Asks whether, uniformly for all $t$ and $n$, the $t$-smooth parts of the $t$ integers in $[n+1,n+t]$ take $\gg t$... |
| [#463](#problem-463) | Tier C | `unclaimed` | — | Yes | open | 4 | Analytic Prime-Distribution & Sieve Barrier | Asks whether there is a function $f$ with $f(n)\to\infty$ such that, for all large $n$, some composite $m$... |
| [#467](#problem-467) | Tier C | `unclaimed` | — | Yes | open | 1 | Multiplicative & Covering-System Structure | Asks whether, for all large $x$, one can choose a residue class for each prime $p\le x$ and split these primes... |
| [#472](#problem-472) | Tier C | `unclaimed` | — | Yes | open | 5 | Arithmetic Dynamics & Unbounded Orbit Barrier | Asks whether some finite starting sequence of primes $q_1<\cdots<q_m$ makes infinite the sequence in which each... |
| [#663](#problem-663) | Tier C | `unclaimed` | — | Yes | open | 7 | Analytic Prime-Distribution & Sieve Barrier | Asks whether, for fixed $k$ and large $n$, the least prime not dividing $(n+1)\cdots(n+k)$ is less than... |
| [#679](#problem-679) ⚠️ | Tier C | `partial-claim` | — | Yes | open | 3 | Analytic Prime-Distribution & Sieve Barrier | Asks whether, for fixed $\epsilon>0$, infinitely many $n$ have $\omega(n-k)<(1+\epsilon)\log k/\log\log k$ for all... |
| [#680](#problem-680) | Tier C | `unclaimed` | — | Yes | open | 2 | Analytic Prime-Distribution & Sieve Barrier | Asks whether every sufficiently large $n$ has some $k$ with $p(n+k)>k^2+1$, where $p(m)$ is the least prime factor... |
| [#681](#problem-681) | Tier C | `unclaimed` | — | Yes | open | 2 | Analytic Prime-Distribution & Sieve Barrier | Asks whether every large $n$ has some $k$ such that $n+k$ is composite and $p(n+k)>k^2$, where $p(m)$ is the least... |
| [#687](#problem-687) ⚠️ | Tier C | `partial-claim` | USD 1000 | Yes | open | 7 | Multiplicative & Covering-System Structure | Asks for the order of the longest initial interval that one residue class for each prime $p\le x$ can cover, the... |
| [#688](#problem-688) | Tier C | `unclaimed` | — | Yes | open | 7 | Multiplicative & Covering-System Structure | Asks for the largest $\epsilon_n$ such that one residue class for each prime $p$ with $n^{\epsilon_n}<p\le n$... |
| [#695](#problem-695) | Tier C | `unclaimed` | — | Yes | open | 6 | Analytic Prime-Distribution & Sieve Barrier | Asks whether primes $p_1<p_2<\cdots$ with $p_{i+1}\equiv1\pmod{p_i}$ must have $p_k^{1/k}\to\infty$, and whether... |
| [#726](#problem-726) | Tier C | `unclaimed` | — | Yes | open | 3 | Analytic Prime-Distribution & Sieve Barrier | Asks whether $\sum1/p$ over the primes $p\le n$ for which $n\bmod p$ lies in $(p/2,p)$ is asymptotic to... |
| [#779](#problem-779) | Tier C | `unclaimed` | — | Yes | open | 8 | Analytic Prime-Distribution & Sieve Barrier | Asks whether, for the product $P=p_1\cdots p_n$ of the first $n>1$ primes, there is always a prime $p$ with... |
| [#852](#problem-852) | Tier C | `unclaimed` | — | Yes | open | 3 | Analytic Prime-Distribution & Sieve Barrier | Asks to estimate $h(x)$, the length of the longest run of pairwise distinct consecutive prime gaps... |
| [#853](#problem-853) | Tier D | `unclaimed` | — | Yes | open | 2 | Analytic Prime-Distribution & Sieve Barrier | Asks whether $r(x)$, the least even number that is not a prime gap $p_{n+1}-p_n$ with $n\le x$, tends to infinity... |
| [#854](#problem-854) | Tier C | `unclaimed` | — | Yes | open | 3 | Multiplicative & Covering-System Structure | Asks, for the integers $a_1<a_2<\cdots$ coprime to the $k$th primorial $n_k$ (the product of the first $k$... |
| [#855](#problem-855) | Tier D | `unclaimed` | — | Yes | open | 3 | Analytic Prime-Distribution & Sieve Barrier | Asks whether the prime-counting function satisfies $\pi(x+y)\le\pi(x)+\pi(y)$ for all large $x$ and $y$. |
| [#860](#problem-860) | Tier C | `unclaimed` | — | Yes | open | 6 | Multiplicative & Covering-System Structure | Asks to estimate the least $h(n)$ such that every interval $(m,m+h(n))$ contains distinct integers... |
| [#890](#problem-890) | Tier C | `unclaimed` | — | Yes | open | 2 | Analytic Prime-Distribution & Sieve Barrier | Asks whether $\liminf_n\sum_{0\le i<k}\omega_k(n+i)\le k$ for every $k\ge1$, where $\omega_k$ counts the distinct... |
| [#891](#problem-891) | Tier C | `unclaimed` | — | Yes | open | 3 | Analytic Prime-Distribution & Sieve Barrier | Asks whether, for each $k\ge2$ and every large enough $n$, the interval $[n,n+p_1\cdots p_k)$ contains an integer... |
| [#929](#problem-929) | Tier C | `unclaimed` | — | Yes | open | 1 | Multiplicative & Covering-System Structure | Asks for the least $x$ such that a positive density of $n$ have each of $n+1,\ldots,n+k$ divisible by a prime... |
| [#932](#problem-932) | Tier C | `unclaimed` | — | Yes | open | 6 | Analytic Prime-Distribution & Sieve Barrier | Asks whether infinitely many prime gaps $(p_r,p_{r+1})$ contain at least two integers whose prime factors are all... |
| [#950](#problem-950) | Tier C | `unclaimed` | — | Yes | open | 4 | Analytic Prime-Distribution & Sieve Barrier | Asks whether $f(n)=\sum_{p<n}1/(n-p)$, summed over primes $p<n$, has $\liminf f(n)=1$ and $\limsup f(n)=\infty$... |
| [#961](#problem-961) | Tier C | `unclaimed` | — | Yes | open | 3 | Multiplicative & Covering-System Structure | Asks for an estimate of the least $n$ such that every run of $n$ consecutive integers above $k$ contains one... |
| [#962](#problem-962) | Tier C | `unclaimed` | — | Yes | open | 2 | Multiplicative & Covering-System Structure | Asks for an estimate of the greatest $k$ such that, for some $m\le n$, each of $m+1,\ldots,m+k$ is divisible by a... |
| [#969](#problem-969) | Tier D | `unclaimed` | — | Yes | open | 1 | Analytic Prime-Distribution & Sieve Barrier | Asks for the order of magnitude of the error term $E(x)$ in $Q(x)=\frac{6}{\pi^2}x+E(x)$, where $Q(x)$ counts the... |
| [#970](#problem-970) ⚠️ | Tier C | `main-claimed` | — | Yes | open | 1 | Multiplicative & Covering-System Structure | Asks for the order of magnitude of Jacobsthal's function $h(k)$ over integers with at most $k$ distinct prime... |
| [#972](#problem-972) | Tier D | `unclaimed` | — | Yes | open | 0 | Analytic Prime-Distribution & Sieve Barrier | Asks whether, for irrational $\alpha>1$, infinitely many primes $p$ have $\lfloor p\alpha\rfloor$ prime; open. The... |
| [#979](#problem-979) | Tier C | `unclaimed` | — | Yes | open | 4 | Analytic Prime-Distribution & Sieve Barrier | Asks whether, for each $k\geq 2$, the number of ways to write $n=p_1^k+\cdots+p_k^k$ with all $p_i$ prime is... |
| [#1055](#problem-1055) | Tier C | `unclaimed` | — | Yes | open | 5 | Analytic Prime-Distribution & Sieve Barrier | Primes are sorted into classes by the prime factors of $p+1$, with class $1$ holding the primes $p$ for which... |
| [#1065](#problem-1065) | Tier D | `unclaimed` | — | Yes | open | 4 | Analytic Prime-Distribution & Sieve Barrier | Asks whether infinitely many primes have the form $2^kq+1$ with $q$ prime, or the form $2^k3^lq+1$. |
| [#1113](#problem-1113) | Tier B | `unclaimed` | — | Yes | open | 3 | Multiplicative & Covering-System Structure | Asks whether some Sierpinski number, an odd $m$ with $2^km+1$ never prime, has no finite set of primes containing... |
| [#1137](#problem-1137) | Tier D | `unclaimed` | — | Yes | open | 1 | Analytic Prime-Distribution & Sieve Barrier | Asks whether, with $d_n=p_{n+1}-p_n$, the ratio $\max_{n<x}d_nd_{n-1}/(\max_{n<x}d_n)^2$ tends to $0$ as... |
| [#1142](#problem-1142) | Tier B | `unclaimed` | — | Yes | open | 1 | Analytic Prime-Distribution & Sieve Barrier | Asks whether infinitely many $n$, or any $n>105$, have $n-2^k$ prime for every $k$ with $1<2^k<n$. |
| [#1181](#problem-1181) | Tier C | `unclaimed` | — | Yes | open | 4 | Analytic Prime-Distribution & Sieve Barrier | Asks whether, for some $c>0$ and all large $n$, the least prime not dividing $\prod_{1\le i\le\log n}(n+i)$ is... |
| [#1184](#problem-1184) | Tier C | `unclaimed` | — | Yes | open | 3 | Analytic Prime-Distribution & Sieve Barrier | Asks whether, for $n=k^{\alpha+o(1)}$ with $\alpha>1$, the number of integers among $n+1,\ldots,n+k$ whose largest... |
| [#1189](#problem-1189) ⚠️ | Tier B | `partial-claim` | — | Yes | partial | 3 | Multiplicative & Covering-System Structure | Asks about sets of distinct moduli that cover the integers for some choice of residues while no proper subset can... |
| [#1200](#problem-1200) | Tier C | `unclaimed` | — | Yes | open | 6 | Multiplicative & Covering-System Structure | Asks for a constant $C$ such that, for every large $x$, there are primes $p_1<\cdots<p_k<x$ with $\sum 1/p_i<C$... |
| [#1201](#problem-1201) ⚠️ | Tier C | `main-claimed` | — | Yes | partial | 1 | Analytic Prime-Distribution & Sieve Barrier | Asks whether, for all $\epsilon,\eta>0$, some $k$ makes the largest prime factor of $n(n+1)\cdots(n+k)$ exceed... |
| [#1204](#problem-1204) | Tier C | `unclaimed` | — | Yes | open | 6 | Analytic Prime-Distribution & Sieve Barrier | Asks for estimates of the least possible largest element $A(k)$ and least possible mean $B(k)$ of $k$ integers... |
| [#1209](#problem-1209) ⚠️ | Tier C | `partial-claim` | — | Yes | open | 1 | Analytic Prime-Distribution & Sieve Barrier | Asks whether one $n$ making every $n+a_k$ prime, for a fast-growing integer sequence $a_k$, forces infinitely many... |

## Detailed Problem Profiles

### <a id="problem-5"></a>Problem #5

- **Tier:** `Tier D (Landmark Wall)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos5.erdos_5`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `1`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/5.lean` · **OEIS:** A001223
- **Subtopics:** Number theory, Primes · **Obstruction class:** `Analytic Prime-Distribution & Sieve Barrier`
- **Statement:** Asks whether, for every $C\ge 0$, some sequence of indices $n_i$ has $(p_{n_i+1}-p_{n_i})/\log n_i\to C$, where $p_n$ is the $n$th prime.
- **Why hard:** Showing every C >= 0 is a limit point of normalized prime gaps (p_{n+1}-p_n)/log n requires arbitrary control of both upper and lower prime-gap fluctuations; Maynard–Tao–Banks–Freiberg–Maynard reach positive-proportion limit points, while full [0,∞) coverage hits the prime-tuple / Elliott–Halberstam barrier.
- **Technical lever:** Landmark barrier; restricted to conditional theorems, finite ranges, or sub-regimes.
- **Strategy forward:** Restrict to sharper positive-density or explicit interval coverage of limit points via multidimensional Selberg weights; avoid full-line attacks without new level-of-distribution input.
- **Links:** [erdosproblems.com/5](https://www.erdosproblems.com/5) · [erdosledger.com/problems/5](https://erdosledger.com/problems/5) · [erdosproblems.ai/problems/5](https://erdosproblems.ai/problems/5) · [erdosproblemaday.com/problem/5](https://erdosproblemaday.com/problem/5) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/5.lean)

### <a id="problem-7"></a>Problem #7

- **Tier:** `Tier B (Targeted Structural / Computational)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos7.erdos_7`
- **Statuses:** Ledger `open` · `teorth` `verifiable` · `erdosproblems.ai` `open` · EPAD submissions: `8`
- **Prize:** $25 · **Formalized:** `FormalConjectures/ErdosProblems/7.lean` · **OEIS:** A399152
- **Subtopics:** Number theory, Covering systems · **Obstruction class:** `Multiplicative & Covering-System Structure`
- **Statement:** Asks whether there is a covering system of congruences whose moduli are distinct, all odd, and all strictly greater than $1$.
- **Why hard:** Asks for a covering system with distinct odd moduli all strictly greater than 1 (FormalConjectures/ErdosProblems/7.lean enforces C.moduli i != top to exclude modulus 1). The 2015 Lovasz Local Lemma distortion method rules out minimum modulus > 10^16, and the 2022 nonexistence theorem rules out odd squarefree covering systems, yet odd non-squarefree moduli > 1 retain prime-power flexibility that resists union-bound distortion.
- **Technical lever:** Bounded computational, algebraic, or structural sub-problem lever (see strategy_forward).
- **Strategy forward:** Run a dual-track attack over odd moduli m_i > 1: (1) extend the 2022 distortion/martingale method to handle 3^a 5^b 7^c prime-power overlaps; (2) run targeted SAT/MILP witness search over small odd smooth moduli > 1 to probe structural obstructions.
- **Links:** [erdosproblems.com/7](https://www.erdosproblems.com/7) · [erdosledger.com/problems/7](https://erdosledger.com/problems/7) · [erdosproblems.ai/problems/7](https://erdosproblems.ai/problems/7) · [erdosproblemaday.com/problem/7](https://erdosproblemaday.com/problem/7) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/7.lean)

### <a id="problem-9"></a>Problem #9

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos9.erdos_9`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `6`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/9.lean` · **OEIS:** A006286
- **Subtopics:** Number theory, Additive bases, Primes, additive basis · **Obstruction class:** `Analytic Prime-Distribution & Sieve Barrier`
- **Statement:** Asks whether the odd integers not of the form $p+2^k+2^l$, with $p$ prime and $k,l\geq 0$, have positive upper density.
- **Why hard:** Covering-system constructions (1971, generalized 2011) show infinitely many odd integers avoid p + 2^k + 2^l, but pushing from infinite sparsity (log^2 x) to positive upper density collides with the lack of finite covering systems with large odd-modulus margin and parity barriers on shifted primes.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Test whether weighted covering congruences combined with Romanov-style prime-plus-powers-of-2 variance bounds yield a positive-density uncovered arithmetic progression or sharp conditional reductions.
- **Links:** [erdosproblems.com/9](https://www.erdosproblems.com/9) · [erdosledger.com/problems/9](https://erdosledger.com/problems/9) · [erdosproblems.ai/problems/9](https://erdosproblems.ai/problems/9) · [erdosproblemaday.com/problem/9](https://erdosproblemaday.com/problem/9) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/9.lean)

### <a id="problem-10"></a>Problem #10

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos10.erdos_10`
- **Statuses:** Ledger `partial` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `7`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/10.lean` · **OEIS:** A387053
- **Subtopics:** Number theory, Additive bases, Primes, additive basis · **Obstruction class:** `Analytic Prime-Distribution & Sieve Barrier`
- **Statement:** Asks whether some fixed $k$ makes every large integer the sum of a prime and at most $k$ powers of 2. It is open, but three powers are known not to suffice: infinitely many even integers are not a prime plus at most three powers of 2.
- **Why hard:** Equivalently asks whether Romanov's positive-density theorem upgrades to an asymptotic basis of primes plus O(1) powers of 2; k <= 3 is ruled out by covering-system obstructions, while proving any finite k suffices requires controlling primes in residue classes to smooth moduli beyond Bombieri–Vinogradov.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Target finite-k refutations (k = 4, 5, ...) via covering systems over Fermat/Mersenne prime divisors of 2^m - 1 (computable witness search) rather than an unconditional existence proof.
- **Links:** [erdosproblems.com/10](https://www.erdosproblems.com/10) · [erdosledger.com/problems/10](https://erdosledger.com/problems/10) · [erdosproblems.ai/problems/10](https://erdosproblems.ai/problems/10) · [erdosproblemaday.com/problem/10](https://erdosproblemaday.com/problem/10) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/10.lean)

### <a id="problem-11"></a>Problem #11

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos11.erdos_11`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `3`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/11.lean` · **OEIS:** A001220, A377587
- **Subtopics:** Number theory, Additive bases, additive basis · **Obstruction class:** `Multiplicative & Covering-System Structure`
- **Statement:** Asks whether every large odd integer is the sum of a squarefree number and a power of 2.
- **Why hard:** Granville–Soundararajan linked odd integers avoiding squarefree + 2^k to Wieferich primes (2^{p-1} ≡ 1 mod p^2); proving every large odd n is representable needs non-existence of infinite square-modulus covering systems built from Wieferich primes, which is out of reach of current algebraic number theory.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Prove conditional theorems under standard Wieferich sparsity or abc, or search computationally for deep modular obstructions among odd integers up to large bounds.
- **Links:** [erdosproblems.com/11](https://www.erdosproblems.com/11) · [erdosledger.com/problems/11](https://erdosledger.com/problems/11) · [erdosproblems.ai/problems/11](https://erdosproblems.ai/problems/11) · [erdosproblemaday.com/problem/11](https://erdosproblemaday.com/problem/11) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/11.lean)

### <a id="problem-15"></a>Problem #15

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos15.erdos_15`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `2`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/15.lean` · **OEIS:** None
- **Subtopics:** Number theory, Primes · **Obstruction class:** `Analytic Prime-Distribution & Sieve Barrier`
- **Statement:** Asks whether $\sum_{n\ge 1}(-1)^n n/p_n$ converges, where $p_n$ is the $n$th prime; open. Convergence is proved conditional on a strong Hardy-Littlewood prime tuples conjecture.
- **Why hard:** Convergence of ∑ (-1)^n n / p_n depends on delicate cancellation in (-1)^n (p_{n+1} - p_n) / (log n)^2; convergence is proved conditionally on a strong Hardy–Littlewood prime-tuples conjecture, showing the barrier is parity-sensitive correlation of consecutive prime gaps.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Explore weaker conditional hypotheses (e.g., bounded prime-gap parity bias or Elliott–Halberstam variants) and verify partial-sum oscillation bounds; unconditional closure requires prime-tuple asymptotics.
- **Links:** [erdosproblems.com/15](https://www.erdosproblems.com/15) · [erdosledger.com/problems/15](https://erdosledger.com/problems/15) · [erdosproblems.ai/problems/15](https://erdosproblems.ai/problems/15) · [erdosproblemaday.com/problem/15](https://erdosproblemaday.com/problem/15) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/15.lean)

### <a id="problem-17"></a>Problem #17

- **Tier:** `Tier D (Landmark Wall)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos17.erdos_17`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `1`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/17.lean` · **OEIS:** A038133
- **Subtopics:** Number theory, Primes · **Obstruction class:** `Analytic Prime-Distribution & Sieve Barrier`
- **Statement:** Asks whether infinitely many primes $p$ have every even $n\le p-3$ expressible as $q_1-q_2$ with primes $q_1,q_2\le p$.
- **Why hard:** Asking for infinitely many primes p where every even n <= p - 3 is a prime difference q_1 - q_2 <= p is stronger in uniformity than the twin-prime / Polignac conjecture, colliding directly with the parity barrier of sieve theory.
- **Technical lever:** Landmark barrier; restricted to conditional theorems, finite ranges, or sub-regimes.
- **Strategy forward:** Treat as a Polignac-strength benchmark; restrict AI work to conditional deductions from Hardy–Littlewood or computational searches for extremal primes p.
- **Links:** [erdosproblems.com/17](https://www.erdosproblems.com/17) · [erdosledger.com/problems/17](https://erdosledger.com/problems/17) · [erdosproblems.ai/problems/17](https://erdosproblems.ai/problems/17) · [erdosproblemaday.com/problem/17](https://erdosproblemaday.com/problem/17) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/17.lean)

### <a id="problem-25"></a>Problem #25

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos25.erdos_25`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `6`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/25.lean` · **OEIS:** None
- **Subtopics:** Number theory · **Obstruction class:** `Multiplicative & Covering-System Structure`
- **Statement:** Asks whether the integers avoiding a chosen residue class for each modulus in an increasing sequence always have a logarithmic density.
- **Why hard:** Removing one residue class a_i mod n_i for an arbitrary increasing sequence (n_i) allows adversarial congruence correlations across scales; logarithmic density can be forced to oscillate unless Besicovitch/Davenport–Erdős multiplicative-sieve monotonicity generalizes to arbitrary shifts.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Run dual-direction probe: hunt for an adversarial multi-scale sequence (n_i, a_i) whose partial logarithmic densities oscillate (disproof), while testing whether Davenport–Erdős translates survive arbitrary shifts on smooth moduli.
- **Links:** [erdosproblems.com/25](https://www.erdosproblems.com/25) · [erdosledger.com/problems/25](https://erdosledger.com/problems/25) · [erdosproblems.ai/problems/25](https://erdosproblems.ai/problems/25) · [erdosproblemaday.com/problem/25](https://erdosproblemaday.com/problem/25) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/25.lean)

### <a id="problem-49"></a>Problem #49

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `main-claimed` · **Target clause:** `Erdos49.erdos_49`
- **Statuses:** Ledger `partial` · `teorth` `proved (Lean)` · `erdosproblems.ai` `solved` · EPAD submissions: `0`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/49.lean` · **OEIS:** A365339, A365474
- **Subtopics:** Number theory, Primes · **Obstruction class:** `Multiplicative & Covering-System Structure`
- **Statement:** Asks whether a set $A\subseteq\{1,\ldots,N\}$ on which Euler's totient function $\phi$ is strictly increasing has $\lvert A\rvert<(1+o(1))\pi(N)$, or even $\lvert A\rvert=o(N)$. Erdős's exact conjecture, that the primes are a largest such set, is open.
- **Why hard:** The asymptotic bound |A| <= (1 + o(1)) pi(N) for totient-increasing subsets was proved and formalized in Lean (marked proved on teorth and erdosproblems.ai), while Erdős's exact conjecture that the primes maximize |A| for every N remains delicate due to small composite totient collisions.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Verify the exact finite-N scope remaining open after the Lean asymptotic proof; run exact DP/MILP search for small N to test whether composites ever beat pi(N) or attempt a sharp prime-maximality proof for large N.
- **Alert (⚠️):** Cross-tracker alert (verified 2026-12-30): teorth marks 'proved (Lean)' and erdosproblems.ai (https://erdosproblems.ai/problems/49) marks 'solved/proved' for the asymptotic (1+o(1))pi(N); Erdos Ledger keeps 'partial' because exact maximality of primes remains open.
- **Links:** [erdosproblems.com/49](https://www.erdosproblems.com/49) · [erdosledger.com/problems/49](https://erdosledger.com/problems/49) · [erdosproblems.ai/problems/49](https://erdosproblems.ai/problems/49) · [erdosproblemaday.com/problem/49](https://erdosproblemaday.com/problem/49) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/49.lean)

### <a id="problem-50"></a>Problem #50

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos50.erdos_50`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `7`
- **Prize:** $250 · **Formalized:** `FormalConjectures/ErdosProblems/50.lean` · **OEIS:** None
- **Subtopics:** Number theory · **Obstruction class:** `Complex / Real Analytic Extremal Barrier`
- **Statement:** Asks whether the density $f(c)$ of the integers $n$ with $\phi(n)<cn$, as a function of $c$, ever has a positive derivative.
- **Why hard:** Schoenberg's distribution function f(c) = density{n : phi(n) < c n} is continuous and singular (established as purely singular continuous in 1939), yet ruling out isolated points x where a positive finite derivative f'(x) > 0 exists requires controlling local clustering of Euler products ∏ (1 - 1/p) at all scales.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Analyze the local Hölder/fractal modulus of the infinite Bernoulli-like convolution defining log(phi(n)/n) via Diophantine approximation on log(1 - 1/p) to rule out (or construct) a positive-derivative point.
- **Links:** [erdosproblems.com/50](https://www.erdosproblems.com/50) · [erdosledger.com/problems/50](https://erdosledger.com/problems/50) · [erdosproblems.ai/problems/50](https://erdosproblems.ai/problems/50) · [erdosproblemaday.com/problem/50](https://erdosproblemaday.com/problem/50) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/50.lean)

### <a id="problem-51"></a>Problem #51

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos51.erdos_51`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `3`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/51.lean` · **OEIS:** A002202, A014197
- **Subtopics:** Number theory · **Obstruction class:** `Multiplicative & Covering-System Structure`
- **Statement:** Asks whether some infinite set $A$ of totient values has $n_a/a\to\infty$, where $n_a$ is the least $n$ with $\phi(n)=a$.
- **Why hard:** Asking for infinitely many totient values a whose minimal preimage n_a satisfies n_a / a -> ∞ requires simultaneously forcing a to have only very smooth/highly-composite preimages n while avoiding any prime p = a + 1 or prime-power preimage — colliding with Linnik/Carmichael-totient-type barriers.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Construct candidate sequences a = 2^k M using covering systems that block all small-factor preimages p_1...p_r with ∏ (p_i - 1) = a; test whether finite covering obstructions force n_a / a -> ∞.
- **Links:** [erdosproblems.com/51](https://www.erdosproblems.com/51) · [erdosledger.com/problems/51](https://erdosledger.com/problems/51) · [erdosproblems.ai/problems/51](https://erdosproblems.ai/problems/51) · [erdosproblemaday.com/problem/51](https://erdosproblemaday.com/problem/51) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/51.lean)

### <a id="problem-141"></a>Problem #141

- **Tier:** `Tier D (Landmark Wall)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos141.erdos_141`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `3`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/141.lean` · **OEIS:** A006560
- **Subtopics:** Additive combinatorics, Primes, Arithmetic progressions · **Obstruction class:** `Analytic Prime-Distribution & Sieve Barrier`
- **Statement:** Asks whether, for every $k\ge3$, there are $k$ consecutive primes in arithmetic progression.
- **Why hard:** Finding k consecutive primes in arithmetic progression (known only up to k = 10 computationally; Green–Tao gives non-consecutive primes) requires simultaneous primality AND exact zero-primality in all intervening offsets — full Hardy–Littlewood k-tuple strength with exclusion.
- **Technical lever:** Landmark barrier; restricted to conditional theorems, finite ranges, or sub-regimes.
- **Strategy forward:** Do not attempt an unconditional proof; treat as a Hardy–Littlewood-equivalent landmark wall.
- **Links:** [erdosproblems.com/141](https://www.erdosproblems.com/141) · [erdosledger.com/problems/141](https://erdosledger.com/problems/141) · [erdosproblems.ai/problems/141](https://erdosproblems.ai/problems/141) · [erdosproblemaday.com/problem/141](https://erdosproblemaday.com/problem/141) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/141.lean)

### <a id="problem-200"></a>Problem #200

- **Tier:** `Tier D (Landmark Wall)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos200.erdos_200`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `1`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/200.lean` · **OEIS:** A005115
- **Subtopics:** Primes, Arithmetic progressions · **Obstruction class:** `Analytic Prime-Distribution & Sieve Barrier`
- **Statement:** Asks whether the longest arithmetic progression of primes in $\{1,\ldots,N\}$ has length $o(\log N)$.
- **Why hard:** Whether the longest arithmetic progression of primes in {1..N} has length o(log N) is directly entangled with Cramér's model / Hardy–Littlewood k-tuple predictions (which predict max length ~ log N / log log N, hence o(log N), while proving it needs ruling out dense prime clusters of length c log N).
- **Technical lever:** Landmark barrier; restricted to conditional theorems, finite ranges, or sub-regimes.
- **Strategy forward:** Treat as a prime-tuple-strength barrier; unconditional upper bounds below (1 + o(1)) log N already follow from PNT/Brun–Titchmarsh, so beating c log N needs new prime-sieve ideas.
- **Links:** [erdosproblems.com/200](https://www.erdosproblems.com/200) · [erdosledger.com/problems/200](https://erdosledger.com/problems/200) · [erdosproblems.ai/problems/200](https://erdosproblems.ai/problems/200) · [erdosproblemaday.com/problem/200](https://erdosproblemaday.com/problem/200) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/200.lean)

### <a id="problem-203"></a>Problem #203

- **Tier:** `Tier B (Targeted Structural / Computational)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos203.erdos_203`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `11`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/203.lean` · **OEIS:** None
- **Subtopics:** Primes, Covering systems · **Obstruction class:** `Multiplicative & Covering-System Structure`
- **Statement:** Asks whether some integer $m\ge1$ coprime to $6$ makes $2^k3^\ell m+1$ composite for all $k,\ell\ge0$.
- **Why hard:** Asking for an integer m coprime to 6 such that 2^k 3^l m + 1 is always composite generalizes Sierpiński numbers to 2D exponents (k, l); covering systems over Z^2 using primes dividing 2^a 3^b - 1 require far higher density than 1D Sierpiński coverings.
- **Technical lever:** Bounded computational, algebraic, or structural sub-problem lever (see strategy_forward).
- **Strategy forward:** Run targeted 2D covering-system search via SAT/ILP over small prime divisors of 2^a 3^b - 1 (order pairs (ord_p(2), ord_p(3))) to seek an explicit witness m, or adapt Hough's distortion method to 2D coverings for a disproof.
- **Links:** [erdosproblems.com/203](https://www.erdosproblems.com/203) · [erdosledger.com/problems/203](https://erdosledger.com/problems/203) · [erdosproblems.ai/problems/203](https://erdosproblems.ai/problems/203) · [erdosproblemaday.com/problem/203](https://erdosproblemaday.com/problem/203) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/203.lean)

### <a id="problem-208"></a>Problem #208

- **Tier:** `Tier D (Landmark Wall)` · **Claim state:** `partial-claim` · **Target clause:** `Erdos208.erdos_208.parts.ii`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `2`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/208.lean` · **OEIS:** A005117, A076259
- **Subtopics:** Number theory · **Obstruction class:** `Analytic Prime-Distribution & Sieve Barrier`
- **Statement:** Asks whether the gap after the squarefree number $s_n$ is $\ll_\epsilon s_n^{\epsilon}$ for every $\epsilon>0$, and whether it is at most $(1+o(1))\frac{\pi^2}{6}\frac{\log s_n}{\log\log s_n}$.
- **Why hard:** Upstream FormalConjectures/ErdosProblems/208.lean marks Erdos208.erdos_208.parts.i (s_{n+1} - s_n <<_eps s_n^eps) as research solved (PALOMAR-2026-12-19-000061). The remaining open clause Erdos208.erdos_208.parts.ii — proving the sharp logarithmic gap bound s_{n+1} - s_n <= (1 + o(1)) (pi^2 / 6) log s_n / log log s_n (or variants.log_bound O(log s_n)) — hits a severe prime-square sieve and abc-strength barrier.
- **Technical lever:** Landmark barrier; restricted to conditional theorems, finite ranges, or sub-regimes.
- **Strategy forward:** Do not re-prove Erdos208.erdos_208.parts.i (already registered in PALOMAR-2026-12-19-000061); target only sharper sub-polynomial / logarithmic upper bounds toward Erdos208.erdos_208.parts.ii and variants.log_bound, or conditional reductions under abc.
- **Alert (⚠️):** Partial-claim alert (verified 2026-12-30): FormalConjectures/ErdosProblems/208.lean (https://github.com/google-deepmind/formal-conjectures/blob/384a0d0e79b08027ae992a3feda8fa75c794806a/FormalConjectures/ErdosProblems/208.lean) marks erdos_208.parts.i as research solved; upstream formal_proof: https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-19-000061; remaining open upstream declaration(s): erdos_208.parts.ii.
- **Links:** [erdosproblems.com/208](https://www.erdosproblems.com/208) · [erdosledger.com/problems/208](https://erdosledger.com/problems/208) · [erdosproblems.ai/problems/208](https://erdosproblems.ai/problems/208) · [erdosproblemaday.com/problem/208](https://erdosproblemaday.com/problem/208) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/208.lean)

### <a id="problem-218"></a>Problem #218

- **Tier:** `Tier D (Landmark Wall)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos218.erdos_218.variants.le / Erdos218.erdos_218.variants.ge / Erdos218.erdos_218.variants.infinite_equal_prime_gap`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `3`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/218.lean` · **OEIS:** A333230, A333231, A064113
- **Subtopics:** Number theory, Primes · **Obstruction class:** `Analytic Prime-Distribution & Sieve Barrier`
- **Statement:** Asks whether the $n$ with $d_{n+1}\ge d_n$ and those with $d_{n+1}\le d_n$ each have density $1/2$, where $d_n=p_{n+1}-p_n$, and whether $d_{n+1}=d_n$ for infinitely many $n$.
- **Why hard:** Proving d_{n+1} >= d_n has density 1/2 and d_{n+1} = d_n holds infinitely often requires controlling joint distributions of consecutive prime gaps (p_{n+2} - p_{n+1}, p_{n+1} - p_n), which requires 3-tuple prime asymptotics beyond Maynard–Tao.
- **Technical lever:** Landmark barrier; restricted to conditional theorems, finite ranges, or sub-regimes.
- **Strategy forward:** Treat as a Hardy–Littlewood 3-tuple landmark; restrict work to conditional proofs or improving lower densities of increasing/decreasing gap runs.
- **Links:** [erdosproblems.com/218](https://www.erdosproblems.com/218) · [erdosledger.com/problems/218](https://erdosledger.com/problems/218) · [erdosproblems.ai/problems/218](https://erdosproblems.ai/problems/218) · [erdosproblemaday.com/problem/218](https://erdosproblemaday.com/problem/218) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/218.lean)

### <a id="problem-233"></a>Problem #233

- **Tier:** `Tier D (Landmark Wall)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos233.erdos_233`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `3`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/233.lean` · **OEIS:** A074741
- **Subtopics:** Number theory, Primes · **Obstruction class:** `Analytic Prime-Distribution & Sieve Barrier`
- **Statement:** Asks whether $\sum_{n\le N}d_n^2\ll N(\log N)^2$, where $d_n=p_{n+1}-p_n$ is the gap after the $n$th prime.
- **Why hard:** Proving ∑_{n<=N} (p_{n+1} - p_n)^2 << N (log N)^2 is slightly weaker than Cramér yet still implies prime gaps << x^{1/2} log x — currently known only conditionally on the Riemann Hypothesis (a 1943 conditional result gives N (log N)^3; full N (log N)^2 needs pair correlation).
- **Technical lever:** Landmark barrier; restricted to conditional theorems, finite ranges, or sub-regimes.
- **Strategy forward:** Do not attempt unconditionally; treat as an RH + pair-correlation wall.
- **Links:** [erdosproblems.com/233](https://www.erdosproblems.com/233) · [erdosledger.com/problems/233](https://erdosledger.com/problems/233) · [erdosproblems.ai/problems/233](https://erdosproblems.ai/problems/233) · [erdosproblemaday.com/problem/233](https://erdosproblemaday.com/problem/233) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/233.lean)

### <a id="problem-234"></a>Problem #234

- **Tier:** `Tier D (Landmark Wall)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos234.erdos_234`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `1`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/234.lean` · **OEIS:** None
- **Subtopics:** Number theory, Primes · **Obstruction class:** `Analytic Prime-Distribution & Sieve Barrier`
- **Statement:** Asks whether, for every $c\ge0$, the density $f(c)$ of integers $n$ with $p_{n+1}-p_n<c\log n$ exists and is a continuous function of $c$.
- **Why hard:** Existence and continuity of the limiting distribution function f(c) for normalized prime gaps (p_{n+1}-p_n)/log n < c is equivalent to proving Poissonian spacing of primes (derived conditionally in 1976 from uniform Hardy–Littlewood k-tuples).
- **Technical lever:** Landmark barrier; restricted to conditional theorems, finite ranges, or sub-regimes.
- **Strategy forward:** Treat as a full Hardy–Littlewood landmark wall; work only on conditional or function-field analogues.
- **Links:** [erdosproblems.com/234](https://www.erdosproblems.com/234) · [erdosledger.com/problems/234](https://erdosledger.com/problems/234) · [erdosproblems.ai/problems/234](https://erdosproblems.ai/problems/234) · [erdosproblemaday.com/problem/234](https://erdosproblemaday.com/problem/234) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/234.lean)

### <a id="problem-236"></a>Problem #236

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos236.erdos_236`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `6`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/236.lean` · **OEIS:** A039669, A109925
- **Subtopics:** Number theory, Primes · **Obstruction class:** `Analytic Prime-Distribution & Sieve Barrier`
- **Statement:** Asks whether the number $f(n)$ of solutions of $n=p+2^k$, with $p$ prime and $k\ge0$, satisfies $f(n)=o(\log n)$.
- **Why hard:** Showing the number of representations n = p + 2^k is o(log n) requires ruling out integers n with anomalously many shifted primes n - 2^k, colliding with the parity barrier and Erdős's conjectured prime-tuple upper bounds for exponential shifts.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Attempt conditional upper bounds under Elliott–Halberstam / Hardy–Littlewood, or sharpen the constant C in the trivial Brun–Titchmarsh bound f(n) <= C log n.
- **Links:** [erdosproblems.com/236](https://www.erdosproblems.com/236) · [erdosledger.com/problems/236](https://erdosledger.com/problems/236) · [erdosproblems.ai/problems/236](https://erdosproblems.ai/problems/236) · [erdosproblemaday.com/problem/236](https://erdosproblemaday.com/problem/236) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/236.lean)

### <a id="problem-238"></a>Problem #238

- **Tier:** `Tier D (Landmark Wall)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos238.erdos_238`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `5`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/238.lean` · **OEIS:** None
- **Subtopics:** Number theory, Primes · **Obstruction class:** `Analytic Prime-Distribution & Sieve Barrier`
- **Statement:** Asks whether, for any $c_1,c_2>0$ and all large $x$, there are more than $c_1\log x$ consecutive primes $\le x$ whose pairwise differences all exceed $c_2$.
- **Why hard:** Finding > c_1 log x consecutive primes <= x with all gaps > c_2 requires simultaneously maintaining large gaps across O(log x) adjacent intervals — far beyond Maynard's bounded-gap / Ford–Green–Konyagin–Maynard–Tao single-large-gap methods.
- **Technical lever:** Landmark barrier; restricted to conditional theorems, finite ranges, or sub-regimes.
- **Strategy forward:** Test whether FGLMT covering-sieve methods extend to blocks of m = 2, 3, ... consecutive large gaps (asymptotics in m) rather than c_1 log x.
- **Links:** [erdosproblems.com/238](https://www.erdosproblems.com/238) · [erdosledger.com/problems/238](https://erdosledger.com/problems/238) · [erdosproblems.ai/problems/238](https://erdosproblems.ai/problems/238) · [erdosproblemaday.com/problem/238](https://erdosproblemaday.com/problem/238) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/238.lean)

### <a id="problem-244"></a>Problem #244

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos244.erdos_244`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `1`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/244.lean` · **OEIS:** None
- **Subtopics:** Number theory, Primes · **Obstruction class:** `Analytic Prime-Distribution & Sieve Barrier`
- **Statement:** Asks whether, for $C>1$, the integers of the form $p+\lfloor C^k\rfloor$, with $p$ prime and $k\ge0$, have positive density.
- **Why hard:** Extending Romanov's positive-density theorem from p + 2^k to p + floor(C^k) for arbitrary real C > 1 fails because floor(C^k) loses multiplicative periodicity modulo primes q, breaking the second-moment gcd/divisibility bound on pairs C^k - C^l.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Attack rational/Pisot/algebraic C > 1 first (where linear recurrences restore partial modular periodicity) or test whether Baker's theorem / Mahler measures control the second moment for algebraic C.
- **Links:** [erdosproblems.com/244](https://www.erdosproblems.com/244) · [erdosledger.com/problems/244](https://erdosledger.com/problems/244) · [erdosproblems.ai/problems/244](https://erdosproblems.ai/problems/244) · [erdosproblemaday.com/problem/244](https://erdosproblemaday.com/problem/244) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/244.lean)

### <a id="problem-273"></a>Problem #273

- **Tier:** `Tier B (Targeted Structural / Computational)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos273.erdos_273`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `18`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/273.lean` · **OEIS:** None
- **Subtopics:** Number theory, Covering systems · **Obstruction class:** `Multiplicative & Covering-System Structure`
- **Statement:** Asks whether there is a covering system of congruences whose moduli are all of the form $p-1$ for primes $p\ge5$.
- **Why hard:** Asking for a distinct covering system whose moduli are all of the form p - 1 (p >= 5 prime) imposes a sharp reciprocal-sum and prime-factor restriction; Hough/BBMS-T distortion tools are well-adapted here since p - 1 forces even moduli with thin large-prime support.
- **Technical lever:** Bounded computational, algebraic, or structural sub-problem lever (see strategy_forward).
- **Strategy forward:** Test both directions: (1) apply BBMS-T distortion bounds specifically to the set {p - 1 : p >= 5} to try proving NO such covering exists; (2) run SAT/ILP covering search over {p - 1 : p <= 500} to look for an explicit witness.
- **Links:** [erdosproblems.com/273](https://www.erdosproblems.com/273) · [erdosledger.com/problems/273](https://erdosledger.com/problems/273) · [erdosproblems.ai/problems/273](https://erdosproblems.ai/problems/273) · [erdosproblemaday.com/problem/273](https://erdosproblemaday.com/problem/273) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/273.lean)

### <a id="problem-276"></a>Problem #276

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos276.erdos_276`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `2`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/276.lean` · **OEIS:** None
- **Subtopics:** Number theory, Covering systems · **Obstruction class:** `Multiplicative & Covering-System Structure`
- **Statement:** Asks whether some Fibonacci-type sequence has all terms composite while no integer shares a factor with every term.
- **Why hard:** Constructing a composite-only Lucas/Fibonacci-type sequence (a_{n+2} = a_{n+1} + a_n) with no global common factor requires covering every index by prime divisors of Pisano periods; while 1964 covering-system constructions gave finite-prime witnesses, subtle variants ask for sequences without any finite covering set of primes.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Audit the exact FormalConjectures phrasing against the 1964 and 1990 covering-system constructions before running Pisano-period covering-system search or non-covering obstruction analysis.
- **Links:** [erdosproblems.com/276](https://www.erdosproblems.com/276) · [erdosledger.com/problems/276](https://erdosledger.com/problems/276) · [erdosproblems.ai/problems/276](https://erdosproblems.ai/problems/276) · [erdosproblemaday.com/problem/276](https://erdosproblemaday.com/problem/276) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/276.lean)

### <a id="problem-334"></a>Problem #334

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos #334 (unformalized)`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `2`
- **Prize:** — · **Formalized:** Unformalized · **OEIS:** A062241, A045535
- **Subtopics:** Number theory · **Obstruction class:** `Analytic Prime-Distribution & Sieve Barrier`
- **Statement:** Asks for the best $f(n)$ such that every $n$ is a sum of two integers with no prime factor larger than $f(n)$; open. Erdős asked whether $n^{\epsilon}$ suffices, which is unsettled, and whether $n^{1/3}$ does, which Balog's bound answers yes.
- **Why hard:** Finding the minimal smoothness bound f(n) so every n = a + b with a, b f(n)-smooth (known smooth-sum bounds reach n^{4/9+ε} / ~n^{0.296}, while the conjecture asks for n^ε) collides with the abc conjecture (which bounds smooth-plus-smooth radical size) and exponential sums over smooth numbers.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** First formalize the exact statement in Lean (no FC file yet), then focus on incremental circle-method / smooth-Weyl exponent reductions rather than the n^ε threshold.
- **Links:** [erdosproblems.com/334](https://www.erdosproblems.com/334) · [erdosledger.com/problems/334](https://erdosledger.com/problems/334) · [erdosproblems.ai/problems/334](https://erdosproblems.ai/problems/334) · [erdosproblemaday.com/problem/334](https://erdosproblemaday.com/problem/334)

### <a id="problem-368"></a>Problem #368

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos368.erdos_368.lower_bound / Erdos368.erdos_368.upper_bound`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `3`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/368.lean` · **OEIS:** A074399
- **Subtopics:** Number theory · **Obstruction class:** `Analytic Prime-Distribution & Sieve Barrier`
- **Statement:** Asks how large the largest prime factor of $n(n+1)$ is.
- **Why hard:** Bounding the largest prime factor P(n(n+1)) from below (classical bounds gave log log n, and recent Shimura-curve and abc-type bounds reached (log log n)^2 / log log log n, conjectured >> (log n)^2) is a classic S-unit / Thue–Mahler height bottleneck.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Study refinements of Shimura-curve / Baker linear-forms-in-logarithms bounds or compute extremal smooth consecutive pairs n, n+1 (Størmer's theorem) to sharpen empirical constants.
- **Links:** [erdosproblems.com/368](https://www.erdosproblems.com/368) · [erdosledger.com/problems/368](https://erdosledger.com/problems/368) · [erdosproblems.ai/problems/368](https://erdosproblems.ai/problems/368) · [erdosproblemaday.com/problem/368](https://erdosproblemaday.com/problem/368) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/368.lean)

### <a id="problem-375"></a>Problem #375

- **Tier:** `Tier D (Landmark Wall)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos375.erdos_375`
- **Statuses:** Ledger `open` · `teorth` `falsifiable` · `erdosproblems.ai` `open` · EPAD submissions: `3`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/375.lean` · **OEIS:** None
- **Subtopics:** Number theory, Primes · **Obstruction class:** `Analytic Prime-Distribution & Sieve Barrier`
- **Statement:** Asks whether any $k$ consecutive composite integers $n+1,\ldots,n+k$ can be assigned distinct primes $p_1,\ldots,p_k$ with $p_i\mid n+i$.
- **Why hard:** Grimm's conjecture (any k consecutive composites admit distinct prime divisors p_i | n + i) implies prime gaps p_{m+1} - p_m << p_m^{1/2 - c} (far stronger than Legendre's conjecture) via Hall's marriage theorem and smooth-number bounds.
- **Technical lever:** Landmark barrier; restricted to conditional theorems, finite ranges, or sub-regimes.
- **Strategy forward:** Treat as a Legendre-strength conjecture-equivalent wall; restrict work to small-k regimes (e.g., improving the threshold k_0(n)) or Hall-obstruction computational checks.
- **Links:** [erdosproblems.com/375](https://www.erdosproblems.com/375) · [erdosledger.com/problems/375](https://erdosledger.com/problems/375) · [erdosproblems.ai/problems/375](https://erdosproblems.ai/problems/375) · [erdosproblemaday.com/problem/375](https://erdosproblemaday.com/problem/375) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/375.lean)

### <a id="problem-382"></a>Problem #382

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos382.erdos_382.parts.i / Erdos382.erdos_382.parts.ii`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `4`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/382.lean` · **OEIS:** A388850
- **Subtopics:** Number theory · **Obstruction class:** `Analytic Prime-Distribution & Sieve Barrier`
- **Statement:** Asks whether an interval $[u,v]$ in which the largest prime dividing the product appears at least twice must have $v-u=v^{o(1)}$, and whether $v-u$ can be arbitrarily large.
- **Why hard:** For an interval [u, v] whose product's largest prime factor P appears with exponent >= 2, proving v - u = v^{o(1)} connects directly to smooth-number gaps and prime gaps around P (since [u, v] cannot contain any prime > P, forcing v - u <= max prime gap near v, while v - u >= P).
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Target the second clause ('can v - u be arbitrarily large?') via explicit CRT/prime-gap constructions where two multiples of P sit inside a large prime-free interval, which avoids the prime-gap upper-bound wall.
- **Links:** [erdosproblems.com/382](https://www.erdosproblems.com/382) · [erdosledger.com/problems/382](https://erdosledger.com/problems/382) · [erdosproblems.ai/problems/382](https://erdosproblems.ai/problems/382) · [erdosproblemaday.com/problem/382](https://erdosproblemaday.com/problem/382) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/382.lean)

### <a id="problem-383"></a>Problem #383

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos383.erdos_383`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `2`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/383.lean` · **OEIS:** None
- **Subtopics:** Number theory · **Obstruction class:** `Analytic Prime-Distribution & Sieve Barrier`
- **Statement:** Asks whether, for every $k$, infinitely many primes $p$ are the largest prime factor of $\prod_{0\le i\le k}(p^2+i)$.
- **Why hard:** Asking for infinitely many primes p such that P(∏_{i=0}^k (p^2 + i)) = p requires k+1 shifted quadratic polynomials p^2 + i to be simultaneously p-smooth — far beyond current sieve/smooth-polynomial technology even for k = 2.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Treat as a smooth-polynomial / Schinzel-type analytic frontier; test small k = 1, 2 computationally and check whether algebraic factorizations (e.g., p^2 - 1, p^2 + i) yield conditional reductions.
- **Links:** [erdosproblems.com/383](https://www.erdosproblems.com/383) · [erdosledger.com/problems/383](https://erdosledger.com/problems/383) · [erdosproblems.ai/problems/383](https://erdosproblems.ai/problems/383) · [erdosproblemaday.com/problem/383](https://erdosproblemaday.com/problem/383) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/383.lean)

### <a id="problem-385"></a>Problem #385

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos385.erdos_385.parts.i / Erdos385.erdos_385.parts.ii`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `4`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/385.lean` · **OEIS:** A322292, A322293
- **Subtopics:** Number theory · **Obstruction class:** `Analytic Prime-Distribution & Sieve Barrier`
- **Statement:** Asks whether the maximum of $m+p(m)$ over composite $m<n$, where $p(m)$ is the least prime factor of $m$, exceeds $n$ for all large $n$, and whether the excess grows without bound.
- **Why hard:** Proving max_{m<n composite} (m + p(m)) > n for all large n (and excess -> ∞) requires that every interval [n - k, n) contains a composite m with least prime factor p(m) > n - m, i.e., a rough composite (like a semiprime q_1 q_2) close below n — tied to short-interval prime/semiprime distribution.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Use Selberg/Iwaniec sieve bounds for semiprimes in short intervals [n - n^θ, n) to verify whether existing semiprime existence results (θ < 1/2) already yield progress or hit a sharp boundary near √n.
- **Links:** [erdosproblems.com/385](https://www.erdosproblems.com/385) · [erdosledger.com/problems/385](https://erdosledger.com/problems/385) · [erdosproblems.ai/problems/385](https://erdosproblems.ai/problems/385) · [erdosproblemaday.com/problem/385](https://erdosproblemaday.com/problem/385) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/385.lean)

### <a id="problem-428"></a>Problem #428

- **Tier:** `Tier D (Landmark Wall)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos428.erdos_428`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `1`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/428.lean` · **OEIS:** None
- **Subtopics:** Number theory, Primes · **Obstruction class:** `Analytic Prime-Distribution & Sieve Barrier`
- **Statement:** Asks whether there is a set $A\subseteq\mathbb{N}$ with $\liminf\lvert A\cap[1,x]\rvert/\pi(x)>0$ such that, for infinitely many $n$, $n-a$ is prime for every $a\in A$ with $0<a<n$.
- **Why hard:** Finding a set A of positive relative prime-density (liminf |A ∩ [1,x]| / pi(x) > 0) such that infinitely many n have n - a prime for every a ∈ A ∩ (0, n) is dramatically stronger than Goldbach and Dickson's prime-tuple conjecture, forcing arbitrarily dense prime constellations simultaneously.
- **Technical lever:** Landmark barrier; restricted to conditional theorems, finite ranges, or sub-regimes.
- **Strategy forward:** Test the negative direction via modular-covering and sieve upper bounds (if A hits every nonzero residue class mod p for small primes p, n - a is forced composite), while treating an affirmative proof as a prime-tuple landmark wall.
- **Links:** [erdosproblems.com/428](https://www.erdosproblems.com/428) · [erdosledger.com/problems/428](https://erdosledger.com/problems/428) · [erdosproblems.ai/problems/428](https://erdosproblems.ai/problems/428) · [erdosproblemaday.com/problem/428](https://erdosproblemaday.com/problem/428) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/428.lean)

### <a id="problem-430"></a>Problem #430

- **Tier:** `Tier B (Targeted Structural / Computational)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos430.erdos_430`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `3`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/430.lean` · **OEIS:** A322293
- **Subtopics:** Number theory · **Obstruction class:** `Multiplicative & Covering-System Structure`
- **Statement:** Asks whether, for all large $n$, the decreasing sequence with $a_1=n-1$ and each $a_k$ the greatest integer in $[2,a_{k-1})$ whose prime factors all exceed $n-a_k$ must contain a composite term.
- **Why hard:** The decreasing rough-number sequence a_1 = n - 1, a_k = max{m < a_{k-1} : p(m) > n - m} can consist entirely of primes only if every composite m in [2, n) fails p(m) > n - m (equivalently, no composite m < n has m + p(m) > n — literally the exact complement of Erdős #385).
- **Technical lever:** Bounded computational, algebraic, or structural sub-problem lever (see strategy_forward).
- **Strategy forward:** Check the direct equivalence with #385: proving a composite term appears for all large n is equivalent to showing max_{m<n composite} (m + p(m)) > n; attack via explicit semiprimes q_1 q_2 in (n - q_1, n) using Huxley/Baker–Harman–Pintz prime-gap bounds.
- **Links:** [erdosproblems.com/430](https://www.erdosproblems.com/430) · [erdosledger.com/problems/430](https://erdosledger.com/problems/430) · [erdosproblems.ai/problems/430](https://erdosproblems.ai/problems/430) · [erdosproblemaday.com/problem/430](https://erdosproblemaday.com/problem/430) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/430.lean)

### <a id="problem-445"></a>Problem #445

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos445.erdos_445`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `5`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/445.lean` · **OEIS:** None
- **Subtopics:** Number theory · **Obstruction class:** `Analytic Prime-Distribution & Sieve Barrier`
- **Statement:** Asks whether, for every $c>1/2$ and every large enough prime $p$, each interval $(n,n+p^c)$ contains $a,b$ with $ab\equiv1\pmod p$.
- **Why hard:** Finding modular inverses a, b ∈ (n, n + p^c) with ab ≡ 1 mod p for every c > 1/2 (Heath-Brown / Kloosterman sums give c > 3/4, Bourgain–Garaev push lower, while c > 1/2 hits the square-root cancellation wall for incomplete Kloosterman sums).
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Treat c > 1/2 as a Kloosterman-sum square-root barrier; focus on incremental improvements below current best c using additive-combinatorics / Bourgain–Garaev bilinear bounds.
- **Links:** [erdosproblems.com/445](https://www.erdosproblems.com/445) · [erdosledger.com/problems/445](https://erdosledger.com/problems/445) · [erdosproblems.ai/problems/445](https://erdosproblems.ai/problems/445) · [erdosproblemaday.com/problem/445](https://erdosproblemaday.com/problem/445) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/445.lean)

### <a id="problem-451"></a>Problem #451

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos451.erdos_451.upper_bound`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `3`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/451.lean` · **OEIS:** A386620
- **Subtopics:** Number theory · **Obstruction class:** `Multiplicative & Covering-System Structure`
- **Statement:** Asks for estimates of $n_k$, the least integer $>2k$ such that $\prod_{1\le i\le k}(n_k-i)$ has no prime factor in $(k,2k)$. A 2026 preprint claims that $n_k$ grows faster than any power of $k$, and an elementary bound makes it at most exponential in $k$.
- **Why hard:** Estimating the least n_k > 2k with no prime in (k, 2k) dividing ∏_{i=1}^k (n_k - i) sits between super-polynomial (claimed in a 2026 preprint) and exponential in k, governed by Chinese-Remainder alignment of all primes in (k, 2k) into a narrow window of length k.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Audit the 2026 super-polynomial claim, compute exact values of n_k for small k via CRT/SAT, and investigate whether Jacobsthal/sieve covering bounds tighten the gap between super-polynomial and exponential.
- **Links:** [erdosproblems.com/451](https://www.erdosproblems.com/451) · [erdosledger.com/problems/451](https://erdosledger.com/problems/451) · [erdosproblems.ai/problems/451](https://erdosproblems.ai/problems/451) · [erdosproblemaday.com/problem/451](https://erdosproblemaday.com/problem/451) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/451.lean)

### <a id="problem-454"></a>Problem #454

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos454.erdos_454`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `6`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/454.lean` · **OEIS:** A389676, A389677
- **Subtopics:** Number theory, Primes · **Obstruction class:** `Analytic Prime-Distribution & Sieve Barrier`
- **Statement:** Asks whether $f(n)=\min_{i<n}(p_{n+i}+p_{n-i})$, the least sum of two primes placed symmetrically around $p_n$, satisfies $\limsup_n(f(n)-2p_n)=\infty$.
- **Why hard:** Showing limsup_n (min_{i<n} (p_{n+i} + p_{n-i}) - 2 p_n) = ∞ asks for infinitely many primes p_n that are strongly isolated from symmetric prime pairs (known covering constructions give limsup >= 2; pushing to ∞ requires simultaneously blocking symmetric prime pairs across all offsets i < n).
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Test whether the known covering-system construction (building long prime-free bands symmetric around a prime p_n) can be upgraded from constant excess to arbitrarily large M using Maynard–Tao-style weighted sieves.
- **Links:** [erdosproblems.com/454](https://www.erdosproblems.com/454) · [erdosledger.com/problems/454](https://erdosledger.com/problems/454) · [erdosproblems.ai/problems/454](https://erdosproblems.ai/problems/454) · [erdosproblemaday.com/problem/454](https://erdosproblemaday.com/problem/454) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/454.lean)

### <a id="problem-458"></a>Problem #458

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos458.erdos_458`
- **Statuses:** Ledger `open` · `teorth` `falsifiable` · `erdosproblems.ai` `open` · EPAD submissions: `5`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/458.lean` · **OEIS:** A056604, A400055
- **Subtopics:** Number theory, Primes · **Obstruction class:** `Analytic Prime-Distribution & Sieve Barrier`
- **Statement:** Asks whether $[1,\ldots,p_{k+1}-1]<p_k[1,\ldots,p_k]$ for all $k\ge1$, where $[1,\ldots,n]$ is the least common multiple of $1,\ldots,n$.
- **Why hard:** The falsifiable inequality lcm(1..p_{k+1}-1) < p_k · lcm(1..p_k) fails iff a prime gap (p_k, p_{k+1}) contains two prime powers q^a, r^b with q r >= p_k (e.g., two squares q^2, r^2), which needs prime gaps of size ~2 √p_k — making a proof Legendre-hard and a disproof Cramér-violating.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Recognize the conjecture-equivalence trap (do not burn large proving budgets unconditionally); only study conditional proofs from Cramér/Legendre or exact finite verification.
- **Links:** [erdosproblems.com/458](https://www.erdosproblems.com/458) · [erdosledger.com/problems/458](https://erdosledger.com/problems/458) · [erdosproblems.ai/problems/458](https://erdosproblems.ai/problems/458) · [erdosproblemaday.com/problem/458](https://erdosproblemaday.com/problem/458) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/458.lean)

### <a id="problem-461"></a>Problem #461

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos461.erdos_461`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `8`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/461.lean` · **OEIS:** A401328
- **Subtopics:** Number theory, Primes · **Obstruction class:** `Multiplicative & Covering-System Structure`
- **Statement:** Asks whether, uniformly for all $t$ and $n$, the $t$-smooth parts of the $t$ integers in $[n+1,n+t]$ take $\gg t$ distinct values, where the $t$-smooth part of $m$ is the product of its prime factors below $t$, counted with multiplicity.
- **Why hard:** Proving the t-smooth parts s_t(m) of m ∈ [n+1, n+t] take >> t distinct values uniformly in n and t requires bounding collisions s_t(m_1) = s_t(m_2), which correspond to smooth numbers dividing m_2 - m_1 <= t with large rough cofactors — surprisingly resistant to uniform sieves across all n.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Decompose collisions by the size of the smooth part s_t(m) vs rough cofactor (large smooth parts have few multiples in [n+1, n+t]; small smooth parts mean m is t-rough, counted by Brun–Titchmarsh), and check where the uniform-in-n bottleneck occurs.
- **Links:** [erdosproblems.com/461](https://www.erdosproblems.com/461) · [erdosledger.com/problems/461](https://erdosledger.com/problems/461) · [erdosproblems.ai/problems/461](https://erdosproblems.ai/problems/461) · [erdosproblemaday.com/problem/461](https://erdosproblemaday.com/problem/461) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/461.lean)

### <a id="problem-463"></a>Problem #463

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos463.erdos_463`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `4`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/463.lean` · **OEIS:** A401176
- **Subtopics:** Number theory, Primes · **Obstruction class:** `Analytic Prime-Distribution & Sieve Barrier`
- **Statement:** Asks whether there is a function $f$ with $f(n)\to\infty$ such that, for all large $n$, some composite $m$ satisfies $n+f(n)<m<n+p(m)$, where $p(m)$ is the least prime factor of $m$.
- **Why hard:** Finding composite m with n + f(n) < m < n + p(m) for some f(n) -> ∞ asks for rough composites slightly above n whose least prime factor exceeds their offset m - n (close twin of #385/#430, reversed above n); proving f(n) -> ∞ needs semiprimes/rough composites in short intervals beyond elementary bounds.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Check whether Iwaniec/Baker–Harman–Pintz short-interval almost-prime theorems (P_2 numbers in [n + f(n), n + n^θ]) already give a growing f(n) = n^c, or carefully verify the exact constraint m - n < p(m) for P_2 = q_1 q_2.
- **Links:** [erdosproblems.com/463](https://www.erdosproblems.com/463) · [erdosledger.com/problems/463](https://erdosledger.com/problems/463) · [erdosproblems.ai/problems/463](https://erdosproblems.ai/problems/463) · [erdosproblemaday.com/problem/463](https://erdosproblemaday.com/problem/463) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/463.lean)

### <a id="problem-467"></a>Problem #467

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos467.erdos_467`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `1`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/467.lean` · **OEIS:** None
- **Subtopics:** Number theory · **Obstruction class:** `Multiplicative & Covering-System Structure`
- **Statement:** Asks whether, for all large $x$, one can choose a residue class for each prime $p\le x$ and split these primes into two non-empty sets so that every $n<x$ lies in the chosen class of some prime in each set; open, with one sentence of the 1980 monograph as its only source.
- **Why hard:** Splitting primes p <= x into A ⊔ B and choosing residues a_p mod p so every n < x is hit by BOTH A and B requires two simultaneous covering systems of [0, x) from disjoint prime pools — closely coupled to Jacobsthal's covering function (#687) and Mertens's product.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Test small-to-medium x computationally via greedy/ILP residue covering to check whether random/greedy balanced partitions A, B always succeed for large x, and compare against the Rankin-type lower bound on Jacobsthal coverings.
- **Links:** [erdosproblems.com/467](https://www.erdosproblems.com/467) · [erdosledger.com/problems/467](https://erdosledger.com/problems/467) · [erdosproblems.ai/problems/467](https://erdosproblems.ai/problems/467) · [erdosproblemaday.com/problem/467](https://erdosproblemaday.com/problem/467) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/467.lean)

### <a id="problem-472"></a>Problem #472

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos472.erdos_472`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `5`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/472.lean` · **OEIS:** A389713
- **Subtopics:** Number theory · **Obstruction class:** `Arithmetic Dynamics & Unbounded Orbit Barrier`
- **Statement:** Asks whether some finite starting sequence of primes $q_1<\cdots<q_m$ makes infinite the sequence in which each next term $q_{n+1}$ is the least prime of the form $q_n+q_i-1$.
- **Why hard:** Finding a finite starting seed of primes q_1 < ... < q_m whose greedy recurrence q_{n+1} = least prime of form q_n + q_i - 1 never terminates requires ensuring infinitely many shifted sums hit primes — linked to prime-constellation / Schinzel-type hypotheses unless a clever congruence trap exists.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Run large-scale seed searches to map maximal survival lengths and congruence obstructions (e.g., mod 3, 5, 7 residue locking); proving infinitude unconditionally is likely prime-constellation hard.
- **Links:** [erdosproblems.com/472](https://www.erdosproblems.com/472) · [erdosledger.com/problems/472](https://erdosledger.com/problems/472) · [erdosproblems.ai/problems/472](https://erdosproblems.ai/problems/472) · [erdosproblemaday.com/problem/472](https://erdosproblemaday.com/problem/472) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/472.lean)

### <a id="problem-663"></a>Problem #663

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos663.erdos_663`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `7`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/663.lean` · **OEIS:** A391668
- **Subtopics:** Number theory · **Obstruction class:** `Analytic Prime-Distribution & Sieve Barrier`
- **Statement:** Asks whether, for fixed $k$ and large $n$, the least prime not dividing $(n+1)\cdots(n+k)$ is less than $(1+o(1))\log n$.
- **Why hard:** Proving the least prime q(n, k) not dividing (n+1)...(n+k) satisfies q(n, k) < (1 + o(1)) log n for fixed k and large n improves on the trivial Chebyshev bound (1 + o(1)) k log n by a factor of k — colliding with smooth-number / primorial-multiple spacing in short intervals.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Check k = 2 first (least prime not dividing n(n+1)): note q(n, 2) > y forces primorial P(y) | n(n+1), which splits P(y) into two coprime factors differing by 1 — analyze via Baker/smooth-pair counting to tighten constants below 2 log n.
- **Links:** [erdosproblems.com/663](https://www.erdosproblems.com/663) · [erdosledger.com/problems/663](https://erdosledger.com/problems/663) · [erdosproblems.ai/problems/663](https://erdosproblems.ai/problems/663) · [erdosproblemaday.com/problem/663](https://erdosproblemaday.com/problem/663) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/663.lean)

### <a id="problem-679"></a>Problem #679

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `partial-claim` · **Target clause:** `Erdos679.erdos_679.parts.i`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `3`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/679.lean` · **OEIS:** None
- **Subtopics:** Number theory · **Obstruction class:** `Analytic Prime-Distribution & Sieve Barrier`
- **Statement:** Asks whether, for fixed $\epsilon>0$, infinitely many $n$ have $\omega(n-k)<(1+\epsilon)\log k/\log\log k$ for all large $k<n$, where $\omega$ counts distinct prime factors.
- **Why hard:** Upstream FormalConjectures/ErdosProblems/679.lean marks Erdos679.erdos_679.parts.ii (disproof of the stronger log k / log log k + O(1) bound) as research solved (AItoBit/erdos-679-additive-refutation, PALOMAR-2026-10-18-000003). Only Erdos679.erdos_679.parts.i remains open: showing infinitely many n satisfy omega(n - k) < (1 + eps) log k / log log k for all sufficiently large k < n, requiring integers shielded from highly composite predecessors across every scale simultaneously.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Do not target the + O(1) refutation Erdos679.erdos_679.parts.ii (already proved in Lean in PALOMAR-2026-10-18-000003); focus exclusively on Erdos679.erdos_679.parts.i by combining sieve upper bounds on high-omega(n - k) exceptions across dyadic scales of k < n.
- **Alert (⚠️):** Partial-claim alert (verified 2026-12-30): FormalConjectures/ErdosProblems/679.lean (https://github.com/google-deepmind/formal-conjectures/blob/384a0d0e79b08027ae992a3feda8fa75c794806a/FormalConjectures/ErdosProblems/679.lean) marks erdos_679.parts.ii as research solved; upstream formal_proof: https://github.com/AItoBit/erdos-679-additive-refutation/blob/4a53d358d1b7ade35d6f696f501c99b4d88c9e4c/Solution.lean, https://palomar-registry.org/entry.html?id=PALOMAR-2026-10-18-000003; remaining open upstream declaration(s): erdos_679.parts.i.
- **Links:** [erdosproblems.com/679](https://www.erdosproblems.com/679) · [erdosledger.com/problems/679](https://erdosledger.com/problems/679) · [erdosproblems.ai/problems/679](https://erdosproblems.ai/problems/679) · [erdosproblemaday.com/problem/679](https://erdosproblemaday.com/problem/679) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/679.lean)

### <a id="problem-680"></a>Problem #680

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos680.erdos_680.parts.i / Erdos680.erdos_680.parts.ii`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `2`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/680.lean` · **OEIS:** None
- **Subtopics:** Number theory, Primes · **Obstruction class:** `Analytic Prime-Distribution & Sieve Barrier`
- **Statement:** Asks whether every sufficiently large $n$ has some $k$ with $p(n+k)>k^2+1$, where $p(m)$ is the least prime factor of $m$.
- **Why hard:** Showing every large n has some k with least prime factor p(n + k) > k^2 + 1 permits n + k to be prime (which would follow from primes in (n, n + √n), Legendre strength) or a rough composite (requiring p(n + k) > k^2 with k < n^{1/4}), colliding with short-interval prime and semiprime sieve limits.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Attack the second clause (disproving e^{(1+ε)√k} + C_ε) via Rankin/FGLMT large prime gaps and CRT-forced small prime factors; treat the first clause as a short-interval sieve frontier.
- **Links:** [erdosproblems.com/680](https://www.erdosproblems.com/680) · [erdosledger.com/problems/680](https://erdosledger.com/problems/680) · [erdosproblems.ai/problems/680](https://erdosproblems.ai/problems/680) · [erdosproblemaday.com/problem/680](https://erdosproblemaday.com/problem/680) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/680.lean)

### <a id="problem-681"></a>Problem #681

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos681.erdos_681`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `2`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/681.lean` · **OEIS:** A389680
- **Subtopics:** Number theory, Primes · **Obstruction class:** `Analytic Prime-Distribution & Sieve Barrier`
- **Statement:** Asks whether every large $n$ has some $k$ such that $n+k$ is composite and $p(n+k)>k^2$, where $p(m)$ is the least prime factor of $m$.
- **Why hard:** Forcing a COMPOSITE n + k with least prime factor p(n + k) > k^2 for every large n requires a rough composite (e.g., semiprime q_1 q_2 with q_1 > k^2) inside (n, n + n^{1/4}), directly colliding with short-interval semiprime/almost-prime sieve limits.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Analyze whether Iwaniec/Richert short-interval P_2 sieves (which find numbers with <= 2 prime factors > n^α in [n, n + n^θ]) can achieve θ < α/2 (specifically k < n^{1/4} and p(n+k) > k^2, e.g., α > 2θ).
- **Links:** [erdosproblems.com/681](https://www.erdosproblems.com/681) · [erdosledger.com/problems/681](https://erdosledger.com/problems/681) · [erdosproblems.ai/problems/681](https://erdosproblems.ai/problems/681) · [erdosproblemaday.com/problem/681](https://erdosproblemaday.com/problem/681) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/681.lean)

### <a id="problem-687"></a>Problem #687

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `partial-claim` · **Target clause:** `Erdos687.erdos_687.parts.i / Erdos687.erdos_687.parts.iii`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `7`
- **Prize:** $1000 · **Formalized:** `FormalConjectures/ErdosProblems/687.lean` · **OEIS:** A048670, A058989
- **Subtopics:** Number theory · **Obstruction class:** `Multiplicative & Covering-System Structure`
- **Statement:** Asks for the order of the longest initial interval that one residue class for each prime $p\le x$ can cover, the covering form of Jacobsthal's function. Formalized partial results establish $Y(x)\ll x^2/(\log x)^2$ (so $Y(x)=o(x^2)$, marked solved upstream) and $Y(x)\ll x^2/(\log x)^{2+1/8}$, while the true asymptotic order between $x\log x\log\log\log x/\log\log x$ and that upper bound remains open.
- **Why hard:** Jacobsthal's covering function Y(x) ($1000 prize: longest interval [1, y] covered by one residue class per prime p <= x): upstream FormalConjectures/ErdosProblems/687.lean marks Erdos687.erdos_687.parts.ii (Y(x) = o(x^2)) as research solved via the O(x^2 / (log x)^2) bound from openai/math and 30k30/scholia (with a 2026 refinement to x^2 / (log x)^{2 + 1/8} in PALOMAR-2026-12-04-000091). The open clauses are Erdos687.erdos_687.parts.i (sharp asymptotic order of Y(x)) and parts.iii (Y(x) << x^{1 + o(1)}), sitting far from the x log x log log log x / log log x lower bound.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Do not re-prove Erdos687.erdos_687.parts.ii (Y(x) = o(x^2) is already formalized upstream in 30k30/scholia); target Erdos687.erdos_687.parts.i and parts.iii by pushing sieve upper bounds toward x^{2 - c} or improving lower-bound covering constructions coupled to #929.
- **Alert (⚠️):** Partial-claim alert (verified 2026-12-30): FormalConjectures/ErdosProblems/687.lean (https://github.com/google-deepmind/formal-conjectures/blob/384a0d0e79b08027ae992a3feda8fa75c794806a/FormalConjectures/ErdosProblems/687.lean) marks erdos_687.parts.ii as research solved; upstream formal_proof: https://github.com/30k30/scholia/blob/b072c89c3edac06521868e32cc15b2bc91bd8533/erdos-687/glue/JacobsthalTo687.lean#L325; remaining open upstream declaration(s): erdos_687.parts.i, erdos_687.parts.iii.
- **Links:** [erdosproblems.com/687](https://www.erdosproblems.com/687) · [erdosledger.com/problems/687](https://erdosledger.com/problems/687) · [erdosproblems.ai/problems/687](https://erdosproblems.ai/problems/687) · [erdosproblemaday.com/problem/687](https://erdosproblemaday.com/problem/687) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/687.lean)

### <a id="problem-688"></a>Problem #688

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos688.erdos_688.parts.i / Erdos688.erdos_688.parts.ii`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `7`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/688.lean` · **OEIS:** None
- **Subtopics:** Number theory · **Obstruction class:** `Multiplicative & Covering-System Structure`
- **Statement:** Asks for the largest $\epsilon_n$ such that one residue class for each prime $p$ with $n^{\epsilon_n}<p\le n$ covers every integer in $[1,n]$, and whether $\epsilon_n\to0$. It is open, between Erdős's lower bound and a counting bound of $1/e$.
- **Why hard:** Proving eps_n = o(1) (where one residue class per prime p ∈ (n^{eps_n}, n] covers [1, n]; trivial counting gives eps_n <= 1/e, and known covering bounds give a lower bound >> log log log n / log log n) is the dual scale of Jacobsthal's covering problem (#687).
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Apply Iwaniec's linear/shifted sieve + large-sieve energy bounds on residues mod primes in (n^ε, n] to push the upper bound strictly below 1/e toward 0.
- **Links:** [erdosproblems.com/688](https://www.erdosproblems.com/688) · [erdosledger.com/problems/688](https://erdosledger.com/problems/688) · [erdosproblems.ai/problems/688](https://erdosproblems.ai/problems/688) · [erdosproblemaday.com/problem/688](https://erdosproblemaday.com/problem/688) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/688.lean)

### <a id="problem-695"></a>Problem #695

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos695.erdos_695`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `6`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/695.lean` · **OEIS:** A061092
- **Subtopics:** Number theory · **Obstruction class:** `Analytic Prime-Distribution & Sieve Barrier`
- **Statement:** Asks whether primes $p_1<p_2<\cdots$ with $p_{i+1}\equiv1\pmod{p_i}$ must have $p_k^{1/k}\to\infty$, and whether such a sequence exists with $p_k\le\exp(k(\log k)^{1+o(1)})$.
- **Why hard:** For prime chains p_{i+1} ≡ 1 mod p_i, proving p_k^{1/k} -> ∞ requires ruling out persistent chains of small-multiplier primes (like Cunningham-like chains p_{i+1} = 2 p_i + 1 or a_i p_i + 1 with bounded geometric mean a_i), while constructing p_k <= exp(k (log k)^{1+o(1)}) hits Linnik's theorem for primes in APs.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Attack the upper-construction half p_k <= exp(k (log k)^{1+o(1)}) using Bombieri–Vinogradov / Maynard–Linnik on average (choosing p_{i+1} among a branching tree of primes ≡ 1 mod p_i so almost all steps avoid Linnik's worst-case Siegel zero).
- **Links:** [erdosproblems.com/695](https://www.erdosproblems.com/695) · [erdosledger.com/problems/695](https://erdosledger.com/problems/695) · [erdosproblems.ai/problems/695](https://erdosproblems.ai/problems/695) · [erdosproblemaday.com/problem/695](https://erdosproblemaday.com/problem/695) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/695.lean)

### <a id="problem-726"></a>Problem #726

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos726.erdos_726`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `3`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/726.lean` · **OEIS:** None
- **Subtopics:** Number theory · **Obstruction class:** `Analytic Prime-Distribution & Sieve Barrier`
- **Statement:** Asks whether $\sum1/p$ over the primes $p\le n$ for which $n\bmod p$ lies in $(p/2,p)$ is asymptotic to $\tfrac12\log\log n$.
- **Why hard:** Proving ∑_{p<=n, n mod p ∈ (p/2, p)} 1/p ~ (1/2) log log n asserts equidistribution of n mod p across the upper half (p/2, p) for EVERY large integer n (not just almost all n); adversarial n built via CRT can bias small primes, forcing control over large primes p ~ n^θ where floor(n/p) is small.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Decompose the sum at p = n^{1/K}: for large primes p ∈ (n/(2m), n/(2m-1)), n mod p ∈ (p/2, p) is a deterministic union of harmonic intervals — use PNT/Mertens on intervals (n/(k+1), n/k) to see how much of (1/2) log log n comes for free vs small primes.
- **Links:** [erdosproblems.com/726](https://www.erdosproblems.com/726) · [erdosledger.com/problems/726](https://erdosledger.com/problems/726) · [erdosproblems.ai/problems/726](https://erdosproblems.ai/problems/726) · [erdosproblemaday.com/problem/726](https://erdosproblemaday.com/problem/726) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/726.lean)

### <a id="problem-779"></a>Problem #779

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos779.erdos_779`
- **Statuses:** Ledger `open` · `teorth` `falsifiable` · `erdosproblems.ai` `open` · EPAD submissions: `8`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/779.lean` · **OEIS:** A005235
- **Subtopics:** Number theory, Primes · **Obstruction class:** `Analytic Prime-Distribution & Sieve Barrier`
- **Statement:** Asks whether, for the product $P=p_1\cdots p_n$ of the first $n>1$ primes, there is always a prime $p$ with $p_n<p<P$ such that $P+p$ is prime.
- **Why hard:** Falsifiable primorial-shift conjecture (for P = p_1...p_n, some prime p ∈ (p_n, P) has P + p prime) is a conjecture-equivalence trap: any proof needs primes in dense shifted sets (twin-prime/Goldbach strength), while a counterexample requires ~P/log P independent shifts P + p to all be composite (exponentially improbable).
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Avoid spending proving budget unconditionally (conjecture-equivalent trap); only test conditional reductions from Cramér/Hardy–Littlewood or check small-n bounds.
- **Links:** [erdosproblems.com/779](https://www.erdosproblems.com/779) · [erdosledger.com/problems/779](https://erdosledger.com/problems/779) · [erdosproblems.ai/problems/779](https://erdosproblems.ai/problems/779) · [erdosproblemaday.com/problem/779](https://erdosproblemaday.com/problem/779) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/779.lean)

### <a id="problem-852"></a>Problem #852

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos852.erdos_852.parts.i / Erdos852.erdos_852.parts.ii`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `3`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/852.lean` · **OEIS:** A001223, A053597, A078515
- **Subtopics:** Number theory, Primes · **Obstruction class:** `Analytic Prime-Distribution & Sieve Barrier`
- **Statement:** Asks to estimate $h(x)$, the length of the longest run of pairwise distinct consecutive prime gaps $d_n,d_{n+1},\ldots$ starting at some $n<x$. In particular, it asks whether $h(x)>(\log x)^c$ for some $c>0$ and whether $h(x)=o(\log x)$.
- **Why hard:** Estimating the longest run h(x) of pairwise distinct consecutive prime gaps d_n, ..., d_{n+h-1} starting below x (specifically (log x)^c < h(x) = o(log x)) sits between Brun–Titchmarsh gap-multiplicity bounds and Cramér's birthday-paradox heuristic (~√(log x)).
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Attack the upper bound h(x) = o(log x) first: h distinct even prime gaps sum to at least h(h + 1) >> (log x)^2, so combine prime-gap upper bounds with Selberg/Brun–Titchmarsh counts on dense gap clusters to rule out h(x) >= c log x.
- **Links:** [erdosproblems.com/852](https://www.erdosproblems.com/852) · [erdosledger.com/problems/852](https://erdosledger.com/problems/852) · [erdosproblems.ai/problems/852](https://erdosproblems.ai/problems/852) · [erdosproblemaday.com/problem/852](https://erdosproblemaday.com/problem/852) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/852.lean)

### <a id="problem-853"></a>Problem #853

- **Tier:** `Tier D (Landmark Wall)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos853.erdos_853.parts.i / Erdos853.erdos_853.parts.ii`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `2`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/853.lean` · **OEIS:** A001223, A390769
- **Subtopics:** Number theory, Primes · **Obstruction class:** `Analytic Prime-Distribution & Sieve Barrier`
- **Statement:** Asks whether $r(x)$, the least even number that is not a prime gap $p_{n+1}-p_n$ with $n\le x$, tends to infinity, and whether even $r(x)/\log x\to\infty$.
- **Why hard:** Showing the least even integer r(x) NOT occurring as a prime gap p_{n+1} - p_n for n <= x tends to ∞ (and r(x)/log x -> ∞) implies Polignac's conjecture (every even number is a prime gap infinitely often) — a premier prime-gap landmark wall.
- **Technical lever:** Landmark barrier; restricted to conditional theorems, finite ranges, or sub-regimes.
- **Strategy forward:** Treat as stronger than Polignac's conjecture; do not attempt unconditionally.
- **Links:** [erdosproblems.com/853](https://www.erdosproblems.com/853) · [erdosledger.com/problems/853](https://erdosledger.com/problems/853) · [erdosproblems.ai/problems/853](https://erdosproblems.ai/problems/853) · [erdosproblemaday.com/problem/853](https://erdosproblemaday.com/problem/853) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/853.lean)

### <a id="problem-854"></a>Problem #854

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos854.erdos_854.parts.i / Erdos854.erdos_854.parts.ii`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `3`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/854.lean` · **OEIS:** A389839, A048670
- **Subtopics:** Number theory · **Obstruction class:** `Multiplicative & Covering-System Structure`
- **Statement:** Asks, for the integers $a_1<a_2<\cdots$ coprime to the $k$th primorial $n_k$ (the product of the first $k$ primes), for an estimate of the smallest even number not of the form $a_{i+1}-a_i$, and whether $\gg\max_i(a_{i+1}-a_i)$ even numbers have that form.
- **Why hard:** For integers coprime to the k-th primorial n_k = p_1...p_k, bounding the smallest missing even gap between consecutive totatives and showing >> max gap distinct even gaps occur is a pure sieve/Chinese-Remainder problem (much cleaner than primes since n_k is deterministic).
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Compute exact gap spectra of primorials up to k = 15 to identify structural CRT patterns, and apply inclusion-exclusion / second-moment / Lovász-Local-Lemma bounds over Z/n_k Z to attack the >> max-gap lower bound unconditionally.
- **Links:** [erdosproblems.com/854](https://www.erdosproblems.com/854) · [erdosledger.com/problems/854](https://erdosledger.com/problems/854) · [erdosproblems.ai/problems/854](https://erdosproblems.ai/problems/854) · [erdosproblemaday.com/problem/854](https://erdosproblemaday.com/problem/854) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/854.lean)

### <a id="problem-855"></a>Problem #855

- **Tier:** `Tier D (Landmark Wall)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos855.erdos_855`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `3`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/855.lean` · **OEIS:** A023193
- **Subtopics:** Number theory, Primes · **Obstruction class:** `Analytic Prime-Distribution & Sieve Barrier`
- **Statement:** Asks whether the prime-counting function satisfies $\pi(x+y)\le\pi(x)+\pi(y)$ for all large $x$ and $y$.
- **Why hard:** The Hardy–Littlewood subadditivity conjecture pi(x + y) <= pi(x) + pi(y) for large x, y is famously incompatible with the prime k-tuples conjecture (a 1973 result proves k-tuples implies pi(x + y) > pi(x) + pi(y) infinitely often) — so resolving it either refutes prime k-tuples or proves prime k-tuples in a massive regime.
- **Technical lever:** Landmark barrier; restricted to conditional theorems, finite ranges, or sub-regimes.
- **Strategy forward:** Treat as a famous landmark wall coupled directly to the prime k-tuples conjecture; restrict work to improving admissible-tuple diameters (#1204) to lower the threshold where the 1973 incompatibility triggers.
- **Links:** [erdosproblems.com/855](https://www.erdosproblems.com/855) · [erdosledger.com/problems/855](https://erdosledger.com/problems/855) · [erdosproblems.ai/problems/855](https://erdosproblems.ai/problems/855) · [erdosproblemaday.com/problem/855](https://erdosproblemaday.com/problem/855) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/855.lean)

### <a id="problem-860"></a>Problem #860

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos860.erdos_860`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `6`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/860.lean` · **OEIS:** A048670, A058989
- **Subtopics:** Number theory, Primes · **Obstruction class:** `Multiplicative & Covering-System Structure`
- **Statement:** Asks to estimate the least $h(n)$ such that every interval $(m,m+h(n))$ contains distinct integers $a_1,\ldots,a_{\pi(n)}$, with $a_i$ divisible by the $i$th prime $p_i$.
- **Why hard:** Estimating the least h(n) so every interval (m, m + h(n)) contains distinct multiples a_i of the first pi(n) primes p_i (closely related to Jacobsthal #687 and Erdős–Pomerance #711; known n log n / log log n << h(n) << n^{3/2} / log n via Hall's marriage theorem).
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Apply Hall's marriage theorem + Ford/Jacobsthal lower bounds on the set of primes p <= n covering an interval to sharpen the upper exponent below 3/2 (e.g., testing whether smooth-subset deficiency forces h(n) << n^{1+c}).
- **Links:** [erdosproblems.com/860](https://www.erdosproblems.com/860) · [erdosledger.com/problems/860](https://erdosledger.com/problems/860) · [erdosproblems.ai/problems/860](https://erdosproblems.ai/problems/860) · [erdosproblemaday.com/problem/860](https://erdosproblemaday.com/problem/860) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/860.lean)

### <a id="problem-890"></a>Problem #890

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos890.erdos_890.parts.a / Erdos890.erdos_890.parts.b`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `2`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/890.lean` · **OEIS:** None
- **Subtopics:** Number theory, Primes · **Obstruction class:** `Analytic Prime-Distribution & Sieve Barrier`
- **Statement:** Asks whether $\liminf_n\sum_{0\le i<k}\omega_k(n+i)\le k$ for every $k\ge1$, where $\omega_k$ counts the distinct prime factors above $k$, and whether $\limsup_n\bigl(\sum_{0\le i<k}\omega(n+i)\bigr)\log\log n/\log n=1$, where $\omega$ counts all distinct prime factors.
- **Why hard:** Showing liminf_{n->∞} ∑_{i=0}^{k-1} omega_k(n + i) <= k (at most k total prime factors > k across k consecutive integers, i.e., hitting k consecutive primes or k-smooth-times-prime integers) is stronger than prime k-tuples for k >= 2 (note: k consecutive numbers with omega_k <= 1 each implies k consecutive almost-primes/primes with no two > k factors).
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Attack the SECOND clause (limsup (∑_{i<k} omega(n+i)) log log n / log n = 1) first — it follows from CRT/primorial constructions + Chebyshev prime-factor counting and completely avoids the prime-tuple barrier of the first clause.
- **Links:** [erdosproblems.com/890](https://www.erdosproblems.com/890) · [erdosledger.com/problems/890](https://erdosledger.com/problems/890) · [erdosproblems.ai/problems/890](https://erdosproblems.ai/problems/890) · [erdosproblemaday.com/problem/890](https://erdosproblemaday.com/problem/890) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/890.lean)

### <a id="problem-891"></a>Problem #891

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos891.erdos_891`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `3`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/891.lean` · **OEIS:** None
- **Subtopics:** Number theory · **Obstruction class:** `Analytic Prime-Distribution & Sieve Barrier`
- **Statement:** Asks whether, for each $k\ge2$ and every large enough $n$, the interval $[n,n+p_1\cdots p_k)$ contains an integer with more than $k$ distinct prime factors, where $p_i$ is the $i$th prime.
- **Why hard:** Asking whether every interval [n, n + p_1...p_k) (length equal to the k-th primorial) contains an integer with > k distinct prime factors for all large n (for k = 2, length 6: asks whether every 6 consecutive large integers contain one with >= 3 prime factors) collides with smooth-gap and prime-constellation bounds.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Audit `891.lean` carefully and run a computational probe for k = 2, 3, 4: test whether prime-power/semiprime constellations (like 6 consecutive numbers whose only multiple of 6 is 2^a 3^b and remaining odd terms are primes/prime powers) are ruled out or plausibly recur infinitely often under Dickson's conjecture.
- **Links:** [erdosproblems.com/891](https://www.erdosproblems.com/891) · [erdosledger.com/problems/891](https://erdosledger.com/problems/891) · [erdosproblems.ai/problems/891](https://erdosproblems.ai/problems/891) · [erdosproblemaday.com/problem/891](https://erdosproblemaday.com/problem/891) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/891.lean)

### <a id="problem-929"></a>Problem #929

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos929.erdos_929.parts.i / Erdos929.erdos_929.parts.ii`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `1`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/929.lean` · **OEIS:** A058989, A048670, A049300
- **Subtopics:** Number theory · **Obstruction class:** `Multiplicative & Covering-System Structure`
- **Statement:** Asks for the least $x$ such that a positive density of $n$ have each of $n+1,\ldots,n+k$ divisible by a prime $\le x$, and whether it is at least $k^{1-o(1)}$. It is the inverse of the covering function of Problem 687 and is open, with lower bounds of order $\sqrt{k}$ classical and $\sqrt{k}\log k$ following from the formalized $Y(x)\ll x^2/(\log x)^2$ bound on Problem 687.
- **Why hard:** Inverse of Jacobsthal's covering function (#687): least x = S(k) such that a positive density of n have all of n+1..n+k divisible by primes <= x (equivalent to covering [1, k] by one residue class per prime p <= x; known bounds sit between √k log k (via the formalized Y(x) << x^2/(log x)^2 bound in #687) and k / log k).
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Solve jointly with #687: the formalized Y(x) << x^2/(log x)^{2+1/8} upper bound in #687 already gives S(k) >> √k (log k)^{1+1/16}, and any Y(x) << x^{1+o(1)} immediately proves S(k) >= k^{1-o(1)}.
- **Links:** [erdosproblems.com/929](https://www.erdosproblems.com/929) · [erdosledger.com/problems/929](https://erdosledger.com/problems/929) · [erdosproblems.ai/problems/929](https://erdosproblems.ai/problems/929) · [erdosproblemaday.com/problem/929](https://erdosproblemaday.com/problem/929) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/929.lean)

### <a id="problem-932"></a>Problem #932

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos932.erdos_932`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `6`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/932.lean` · **OEIS:** A387864, A387863
- **Subtopics:** Number theory · **Obstruction class:** `Analytic Prime-Distribution & Sieve Barrier`
- **Statement:** Asks whether infinitely many prime gaps $(p_r,p_{r+1})$ contain at least two integers whose prime factors are all smaller than $p_{r+1}-p_r$.
- **Why hard:** Showing infinitely many prime gaps (p_r, p_{r+1}) contain at least TWO (p_{r+1} - p_r)-smooth integers (such gaps are known to have density 0, while proving infinitude requires simultaneously building a large prime gap AND packing two smooth numbers inside it).
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Adapt the 2016 large-prime-gap covering construction: first place two adjacent smooth numbers m, m+1 (e.g., 2^a, 3^b via CRT or smooth multiples) inside the middle of the covering window, then run the shifted-prime covering sieve around them.
- **Links:** [erdosproblems.com/932](https://www.erdosproblems.com/932) · [erdosledger.com/problems/932](https://erdosledger.com/problems/932) · [erdosproblems.ai/problems/932](https://erdosproblems.ai/problems/932) · [erdosproblemaday.com/problem/932](https://erdosproblemaday.com/problem/932) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/932.lean)

### <a id="problem-950"></a>Problem #950

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos950.erdos_950.parts.i / Erdos950.erdos_950.parts.ii / Erdos950.erdos_950.parts.iii`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `4`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/950.lean` · **OEIS:** None
- **Subtopics:** Number theory, Primes · **Obstruction class:** `Analytic Prime-Distribution & Sieve Barrier`
- **Statement:** Asks whether $f(n)=\sum_{p<n}1/(n-p)$, summed over primes $p<n$, has $\liminf f(n)=1$ and $\limsup f(n)=\infty$, and whether $f(n)=o(\log\log n)$.
- **Why hard:** Behavior of f(n) = ∑_{p<n} 1/(n - p) (conjectured liminf = 1, limsup = ∞, and f(n) = o(log log n) for all n): average value is ~1 by PNT, while extreme upper/lower fluctuations depend on dense prime clusters close below n and long prime-free gaps.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Attack limsup f(n) = ∞ first via Maynard–Tao's arbitrarily large bounded-width prime clusters (placing n just above a dense k-tuple of primes yields f(n) >= c log k), and verify whether existing quantitative Maynard bounds close this clause in Lean.
- **Links:** [erdosproblems.com/950](https://www.erdosproblems.com/950) · [erdosledger.com/problems/950](https://erdosledger.com/problems/950) · [erdosproblems.ai/problems/950](https://erdosproblems.ai/problems/950) · [erdosproblemaday.com/problem/950](https://erdosproblemaday.com/problem/950) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/950.lean)

### <a id="problem-961"></a>Problem #961

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos961.erdos_961`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `3`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/961.lean` · **OEIS:** A213253
- **Subtopics:** Number theory · **Obstruction class:** `Multiplicative & Covering-System Structure`
- **Statement:** Asks for an estimate of the least $n$ such that every run of $n$ consecutive integers above $k$ contains one divisible by a prime greater than $k$; open, between a Rankin-type prime-gap lower bound and $k/\log k$ times iterated logarithms.
- **Why hard:** Sylvester–Schur / Erdős–Woods threshold f(k) (least n so every n consecutive integers > k contain one with a prime factor > k; between Rankin-type prime-gap lower bound and k / log k times iterated logs via Jutila/Ramachandra–Shorey–Tijdeman) is a classic smooth-numbers-in-short-intervals bottleneck.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Test whether modern Baker–Harman–Pintz / Ford–Green–Konyagin–Maynard–Tao prime-gap and linear-forms-in-logarithms bounds sharpen either the upper or lower log-iterated factor of f(k).
- **Links:** [erdosproblems.com/961](https://www.erdosproblems.com/961) · [erdosledger.com/problems/961](https://erdosledger.com/problems/961) · [erdosproblems.ai/problems/961](https://erdosproblems.ai/problems/961) · [erdosproblemaday.com/problem/961](https://erdosproblemaday.com/problem/961) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/961.lean)

### <a id="problem-962"></a>Problem #962

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos962.erdos_962`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `2`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/962.lean` · **OEIS:** A327909
- **Subtopics:** Number theory · **Obstruction class:** `Multiplicative & Covering-System Structure`
- **Statement:** Asks for an estimate of the greatest $k$ such that, for some $m\le n$, each of $m+1,\ldots,m+k$ is divisible by a prime greater than $k$, and whether $\log k(n)\le(\log n)^{1/2+o(1)}$. Both are open. A published upper bound is $k(n)\ll n^{2/5}$; an author-recorded exponent-pair deduction gives $k(n)\ll_\varepsilon n^{38/97+\varepsilon}$.
- **Why hard:** Estimating max k = k(n) such that some m <= n has every m+1, ..., m+k divisible by a prime > k (whether log k(n) <= (log n)^{1/2 + o(1)}; best upper bound n^{38/97 + ε} via exponent pairs) is the dual smooth/rough-block problem to #961.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Attack the upper exponent below 38/97 using improved Bourgain–Watt exponent pairs and divisor-sum cancellation on k-rough numbers in [1, n], while computing exact k(n) for small n to calibrate the (log n)^{1/2} heuristic.
- **Links:** [erdosproblems.com/962](https://www.erdosproblems.com/962) · [erdosledger.com/problems/962](https://erdosledger.com/problems/962) · [erdosproblems.ai/problems/962](https://erdosproblems.ai/problems/962) · [erdosproblemaday.com/problem/962](https://erdosproblemaday.com/problem/962) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/962.lean)

### <a id="problem-969"></a>Problem #969

- **Tier:** `Tier D (Landmark Wall)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos969.erdos_969`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `1`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/969.lean` · **OEIS:** A013928
- **Subtopics:** Number theory · **Obstruction class:** `Analytic Prime-Distribution & Sieve Barrier`
- **Statement:** Asks for the order of magnitude of the error term $E(x)$ in $Q(x)=\frac{6}{\pi^2}x+E(x)$, where $Q(x)$ counts the squarefree integers up to $x$.
- **Why hard:** Determining the true order of the squarefree error term E(x) = Q(x) - (6/pi^2) x (unconditionally O(x^{1/2} exp(-c (log x)^{3/5} ...)); even O(x^{1/2 - ε}) implies a zero-free strip for zeta(s), and O(x^{1/4 + ε}) is equivalent to the Riemann Hypothesis + zero-multiplicity bounds).
- **Technical lever:** Landmark barrier; restricted to conditional theorems, finite ranges, or sub-regimes.
- **Strategy forward:** Do not attempt unconditionally; this problem is directly tied to the Riemann Hypothesis.
- **Links:** [erdosproblems.com/969](https://www.erdosproblems.com/969) · [erdosledger.com/problems/969](https://erdosledger.com/problems/969) · [erdosproblems.ai/problems/969](https://erdosproblems.ai/problems/969) · [erdosproblemaday.com/problem/969](https://erdosproblemaday.com/problem/969) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/969.lean)

### <a id="problem-970"></a>Problem #970

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `main-claimed` · **Target clause:** `Erdos970.erdos_970 (marked solved upstream; exact order of h(k) open)`
- **Statuses:** Ledger `open` · `teorth` `open (Lean)` · `erdosproblems.ai` `open` · EPAD submissions: `1`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/970.lean` · **OEIS:** A048669
- **Subtopics:** Number theory · **Obstruction class:** `Multiplicative & Covering-System Structure`
- **Statement:** Asks for the order of magnitude of Jacobsthal's function $h(k)$ over integers with at most $k$ distinct prime factors, and whether $h(k)\ll k^2$. An accepted partial claim proves the quadratic bound, and the order of magnitude stays open.
- **Why hard:** Determining the exact order of magnitude of Jacobsthal's function h(k) (max gap between integers coprime to n with omega(n) <= k): shifted-sieve bounds give h(k) << (k log k)^2, an upstream Lean 4 proof in openai/math establishes h(k) << k^2 (teorth shows `open (Lean)`), while known lower bounds reach ~ k (log k) (log log log k) / (log log k)^2.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Audit the recent k^2 Lean claim first; focus any new work solely on closing the remaining factor between k log k and k^2 using shifted-sieve / Selberg weights.
- **Alert (⚠️):** Main-claim alert (verified 2026-12-30): FormalConjectures/ErdosProblems/970.lean (https://github.com/google-deepmind/formal-conjectures/blob/384a0d0e79b08027ae992a3feda8fa75c794806a/FormalConjectures/ErdosProblems/970.lean) marks Erdos970.erdos_970 as research solved with a Lean 4 proof in openai/math (https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/lean/OAI/NumberTheory/Jacobsthal/Conclusions/QuadraticBound.lean#L13); the exact order of magnitude of Jacobsthal's function h(k) remains open.
- **Links:** [erdosproblems.com/970](https://www.erdosproblems.com/970) · [erdosledger.com/problems/970](https://erdosledger.com/problems/970) · [erdosproblems.ai/problems/970](https://erdosproblems.ai/problems/970) · [erdosproblemaday.com/problem/970](https://erdosproblemaday.com/problem/970) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/970.lean)

### <a id="problem-972"></a>Problem #972

- **Tier:** `Tier D (Landmark Wall)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos972.erdos_972`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `0`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/972.lean` · **OEIS:** None
- **Subtopics:** Number theory · **Obstruction class:** `Analytic Prime-Distribution & Sieve Barrier`
- **Statement:** Asks whether, for irrational $\alpha>1$, infinitely many primes $p$ have $\lfloor p\alpha\rfloor$ prime; open. The one-prime statement is classical, and the two-prime statement is known only for almost all $\alpha$.
- **Why hard:** Asking for infinitely many primes p with floor(p alpha) prime for EVERY irrational alpha > 1 (known for almost all alpha via metric Diophantine approximation + sieve; open for specific algebraic/irrational alpha like √2) is a Beatty-prime twin-prime-type wall.
- **Technical lever:** Landmark barrier; restricted to conditional theorems, finite ranges, or sub-regimes.
- **Strategy forward:** Treat as a prime-tuple / Beatty-prime landmark wall; work only on almost-all or conditional refinements.
- **Links:** [erdosproblems.com/972](https://www.erdosproblems.com/972) · [erdosledger.com/problems/972](https://erdosledger.com/problems/972) · [erdosproblems.ai/problems/972](https://erdosproblems.ai/problems/972) · [erdosproblemaday.com/problem/972](https://erdosproblemaday.com/problem/972) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/972.lean)

### <a id="problem-979"></a>Problem #979

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos979.erdos_979`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `4`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/979.lean` · **OEIS:** A385316, A401035
- **Subtopics:** Number theory · **Obstruction class:** `Analytic Prime-Distribution & Sieve Barrier`
- **Statement:** Asks whether, for each $k\geq 2$, the number of ways to write $n=p_1^k+\cdots+p_k^k$ with all $p_i$ prime is unbounded.
- **Why hard:** Proving limsup f_k(n) = ∞ for representations n = p_1^k + ... + p_k^k with prime p_i is Waring–Goldbach at the critical exponent: even k = 2 asks for arbitrarily many pairs of primes on circles x^2 + y^2 = n, a Goldbach-strength prime-tuple barrier.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Treat k >= 2 as a prime-tuple / circle-method frontier problem; focus only on conditional derivations under Hardy–Littlewood or lower bounds for sums of k + 1 prime k-th powers.
- **Links:** [erdosproblems.com/979](https://www.erdosproblems.com/979) · [erdosledger.com/problems/979](https://erdosledger.com/problems/979) · [erdosproblems.ai/problems/979](https://erdosproblems.ai/problems/979) · [erdosproblemaday.com/problem/979](https://erdosproblemaday.com/problem/979) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/979.lean)

### <a id="problem-1055"></a>Problem #1055

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos1055.erdos_1055`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `5`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/1055.lean` · **OEIS:** A005113
- **Subtopics:** Number theory, Primes · **Obstruction class:** `Analytic Prime-Distribution & Sieve Barrier`
- **Statement:** Primes are sorted into classes by the prime factors of $p+1$, with class $1$ holding the primes $p$ for which $p+1$ has no prime factor other than $2$ and $3$. The problem asks whether every class is infinite and how $p_r^{1/r}$ behaves, where $p_r$ is the least prime in class $r$.
- **Why hard:** Erdős–Selfridge prime classes (class 1 = primes p with p + 1 3-smooth; class r recursively): proving every class is infinite (even class 1 requires infinitely many primes of the form 2^a 3^b - 1, a Pierpont-prime-like wall) and determining lim p_r^{1/r} hit exponential prime-generation barriers.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Compute minimal primes p_r for higher classes r computationally to estimate p_r^{1/r}, and treat infinitude of class 1 (primes 2^a 3^b - 1) as a Mersenne/Pierpont-tier prime wall.
- **Links:** [erdosproblems.com/1055](https://www.erdosproblems.com/1055) · [erdosledger.com/problems/1055](https://erdosledger.com/problems/1055) · [erdosproblems.ai/problems/1055](https://erdosproblems.ai/problems/1055) · [erdosproblemaday.com/problem/1055](https://erdosproblemaday.com/problem/1055) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1055.lean)

### <a id="problem-1065"></a>Problem #1065

- **Tier:** `Tier D (Landmark Wall)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos1065.erdos_1065.parts.i / Erdos1065.erdos_1065.parts.ii`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `4`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/1065.lean` · **OEIS:** A074781, A339465
- **Subtopics:** Number theory · **Obstruction class:** `Analytic Prime-Distribution & Sieve Barrier`
- **Statement:** Asks whether infinitely many primes have the form $2^kq+1$ with $q$ prime, or the form $2^k3^lq+1$.
- **Why hard:** Asking for infinitely many primes p = 2^k q + 1 (or 2^k 3^l q + 1) with q prime generalizes Sophie Germain primes (k = 1) to arbitrary powers of 2; while much denser than Sophie Germain, proving infinitude still requires prime values of shifted exponential multiples of primes (parity barrier).
- **Technical lever:** Landmark barrier; restricted to conditional theorems, finite ranges, or sub-regimes.
- **Strategy forward:** Treat as a Sophie-Germain / prime-tuple sieve barrier; focus only on lower-bound density heuristics or conditional proofs under Elliott–Halberstam.
- **Links:** [erdosproblems.com/1065](https://www.erdosproblems.com/1065) · [erdosledger.com/problems/1065](https://erdosledger.com/problems/1065) · [erdosproblems.ai/problems/1065](https://erdosproblems.ai/problems/1065) · [erdosproblemaday.com/problem/1065](https://erdosproblemaday.com/problem/1065) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1065.lean)

### <a id="problem-1113"></a>Problem #1113

- **Tier:** `Tier B (Targeted Structural / Computational)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos1113.erdos_1113`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `3`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/1113.lean` · **OEIS:** A076336
- **Subtopics:** Number theory, Covering systems · **Obstruction class:** `Multiplicative & Covering-System Structure`
- **Statement:** Asks whether some Sierpinski number, an odd $m$ with $2^km+1$ never prime, has no finite set of primes containing a divisor of every $2^km+1$.
- **Why hard:** Asking whether there exist Sierpiński numbers (odd m with 2^k m + 1 always composite) that have NO finite covering set of primes (equivalently, composite for non-covering-system / algebraic-factorization or sporadic reasons — directly probes whether ALL Sierpiński numbers come from covering systems).
- **Technical lever:** Bounded computational, algebraic, or structural sub-problem lever (see strategy_forward).
- **Strategy forward:** Test algebraic polynomial-factorization families (e.g., Aurifeuillean / Filaseta-style m = 2^{2r} ... or coupled polynomial identities where 2^k m + 1 splits algebraically for all k with unboundedly growing prime factors) vs covering-system obstructions.
- **Links:** [erdosproblems.com/1113](https://www.erdosproblems.com/1113) · [erdosledger.com/problems/1113](https://erdosledger.com/problems/1113) · [erdosproblems.ai/problems/1113](https://erdosproblems.ai/problems/1113) · [erdosproblemaday.com/problem/1113](https://erdosproblemaday.com/problem/1113) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1113.lean)

### <a id="problem-1137"></a>Problem #1137

- **Tier:** `Tier D (Landmark Wall)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos1137.erdos_1137`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `1`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/1137.lean` · **OEIS:** A083550, A005250
- **Subtopics:** Number theory, Primes · **Obstruction class:** `Analytic Prime-Distribution & Sieve Barrier`
- **Statement:** Asks whether, with $d_n=p_{n+1}-p_n$, the ratio $\max_{n<x}d_nd_{n-1}/(\max_{n<x}d_n)^2$ tends to $0$ as $x\to\infty$.
- **Why hard:** Proving max_{n<x} (d_n d_{n-1}) / (max_{n<x} d_n)^2 -> 0 (consecutive prime gaps cannot both be near-maximal simultaneously) requires both sharp control of maximal prime gaps (Cramér's ~ (log x)^2) AND ruling out adjacent maximal gaps — a prime-gap landmark wall.
- **Technical lever:** Landmark barrier; restricted to conditional theorems, finite ranges, or sub-regimes.
- **Strategy forward:** Treat as a Cramér-strength prime-gap wall; unconditional upper bounds on max d_n are still x^{0.525}, far too weak to compare against lower bounds ~ log x log log x.
- **Links:** [erdosproblems.com/1137](https://www.erdosproblems.com/1137) · [erdosledger.com/problems/1137](https://erdosledger.com/problems/1137) · [erdosproblems.ai/problems/1137](https://erdosproblems.ai/problems/1137) · [erdosproblemaday.com/problem/1137](https://erdosproblemaday.com/problem/1137) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1137.lean)

### <a id="problem-1142"></a>Problem #1142

- **Tier:** `Tier B (Targeted Structural / Computational)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos1142.erdos_1142`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `1`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/1142.lean` · **OEIS:** A039669
- **Subtopics:** Number theory, Primes · **Obstruction class:** `Analytic Prime-Distribution & Sieve Barrier`
- **Statement:** Asks whether infinitely many $n$, or any $n>105$, have $n-2^k$ prime for every $k$ with $1<2^k<n$.
- **Why hard:** Asking whether any n > 105 (or infinitely many n) has n - 2^k prime for ALL 1 < 2^k < n (de Polignac / Erdős; heuristics give probability ~ ∏ (1/log n) ~ (log n)^{-log_2 n}, which converges insanely fast, strongly predicting NO n > 105 exists — yet proving none exists is a classic covering/exponential-shift barrier).
- **Technical lever:** Bounded computational, algebraic, or structural sub-problem lever (see strategy_forward).
- **Strategy forward:** Check covering-system obstructions modulo small primes (note: if n is odd, 2^k cycles mod p, forcing n - 2^k ≡ 0 mod p whenever n lies in the image of 2^k mod p. Test if modular covering bounds + sieve bounds eliminate structured classes of n, while verifying computationally to huge bounds).
- **Links:** [erdosproblems.com/1142](https://www.erdosproblems.com/1142) · [erdosledger.com/problems/1142](https://erdosledger.com/problems/1142) · [erdosproblems.ai/problems/1142](https://erdosproblems.ai/problems/1142) · [erdosproblemaday.com/problem/1142](https://erdosproblemaday.com/problem/1142) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1142.lean)

### <a id="problem-1181"></a>Problem #1181

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos1181.erdos_1181`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `4`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/1181.lean` · **OEIS:** A053669, A053670, A053671, A053672, A053673, A053674
- **Subtopics:** Number theory · **Obstruction class:** `Analytic Prime-Distribution & Sieve Barrier`
- **Statement:** Asks whether, for some $c>0$ and all large $n$, the least prime not dividing $\prod_{1\le i\le\log n}(n+i)$ is below $(1-c)(\log n)^2$. Only the trivial bound $(1+o(1))(\log n)^2$ is known.
- **Why hard:** Beating the trivial Chebyshev bound q(n, log n) < (1 + o(1)) (log n)^2 down to (1 - c)(log n)^2 for the least prime not dividing ∏_{1<=i<=log n} (n + i) is the k = log n regime of #663, where log(primorial) matches log(∏ (n + i)) ~ (log n)^2 right at the critical balance.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Use Chebyshev/Kummer prime-power accounting on (n + 1)...(n + floor(log n)): if every prime up to (1 - c)(log n)^2 divides the block, quantify the excess small-prime powers and smooth-number losses to test whether a constant saving c > 0 follows cleanly.
- **Links:** [erdosproblems.com/1181](https://www.erdosproblems.com/1181) · [erdosledger.com/problems/1181](https://erdosledger.com/problems/1181) · [erdosproblems.ai/problems/1181](https://erdosproblems.ai/problems/1181) · [erdosproblemaday.com/problem/1181](https://erdosproblemaday.com/problem/1181) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1181.lean)

### <a id="problem-1184"></a>Problem #1184

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos1184.erdos_1184`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `3`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/1184.lean` · **OEIS:** A401209
- **Subtopics:** Number theory, Primes · **Obstruction class:** `Analytic Prime-Distribution & Sieve Barrier`
- **Statement:** Asks whether, for $n=k^{\alpha+o(1)}$ with $\alpha>1$, the number of integers among $n+1,\ldots,n+k$ whose largest prime factor exceeds $k$ is $(1-\rho(\alpha)+o(1))k$, with $\rho$ the Dickman function.
- **Why hard:** Showing the count of integers in [n+1, n+k] with largest prime factor > k equals (1 - rho(alpha) + o(1)) k when n = k^{alpha + o(1)} asserts that Dickman's smooth-number density holds uniformly in SHORT intervals of length k = n^{1/alpha} — colliding with short-interval smooth-number distribution (known for large alpha / Soundararajan–Matomäki–Radziwiłł regimes, open for all alpha > 1).
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Map which alpha > 1 ranges already follow from Matomäki–Radziwiłł multiplicative-function bounds in short intervals (especially small alpha near 1 where k ~ n^{1 - ε} is huge, vs large alpha where k = n^ε is tiny), isolating the exact uncovered alpha threshold.
- **Links:** [erdosproblems.com/1184](https://www.erdosproblems.com/1184) · [erdosledger.com/problems/1184](https://erdosledger.com/problems/1184) · [erdosproblems.ai/problems/1184](https://erdosproblems.ai/problems/1184) · [erdosproblemaday.com/problem/1184](https://erdosproblemaday.com/problem/1184) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1184.lean)

### <a id="problem-1189"></a>Problem #1189

- **Tier:** `Tier B (Targeted Structural / Computational)` · **Claim state:** `partial-claim` · **Target clause:** `Erdos1189.erdos_1189.parts.i / Erdos1189.erdos_1189.parts.ii`
- **Statuses:** Ledger `partial` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `3`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/1189.lean` · **OEIS:** None
- **Subtopics:** Number theory, Covering systems · **Obstruction class:** `Multiplicative & Covering-System Structure`
- **Statement:** Asks about sets of distinct moduli that cover the integers for some choice of residues while no proper subset can, including how many have size $k$, the extreme values of their largest modulus, and their largest reciprocal sum.
- **Why hard:** Counting irreducible covering systems of size k and bounding max n_k, max ∑ 1/n_i, and infinitude of n whose divisors > 1 form an irreducible covering set (note: erdosproblems.ai lists recent partial/full claims on several clauses).
- **Technical lever:** Bounded computational, algebraic, or structural sub-problem lever (see strategy_forward).
- **Strategy forward:** Audit the recent claims on erdosproblems.ai/EPAD first; focus on the cleanest remaining subquestion — e.g., explicit infinite families of integers n whose divisors > 1 form an irreducible covering system (via CRT/smooth-divisor constructions verifiable in Lean).
- **Alert (⚠️):** Partial-claim alert (verified 2026-12-30): erdosproblems.ai (https://erdosproblems.ai/problems/1189) lists claimed estimates and Erdos Problem a Day (https://erdosproblemaday.com/problem/1189) lists a SOLVED/PARTIAL row; audit uncovered clauses first.
- **Links:** [erdosproblems.com/1189](https://www.erdosproblems.com/1189) · [erdosledger.com/problems/1189](https://erdosledger.com/problems/1189) · [erdosproblems.ai/problems/1189](https://erdosproblems.ai/problems/1189) · [erdosproblemaday.com/problem/1189](https://erdosproblemaday.com/problem/1189) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1189.lean)

### <a id="problem-1200"></a>Problem #1200

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos1200.erdos_1200`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `6`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/1200.lean` · **OEIS:** None
- **Subtopics:** Number theory, Primes · **Obstruction class:** `Multiplicative & Covering-System Structure`
- **Statement:** Asks for a constant $C$ such that, for every large $x$, there are primes $p_1<\cdots<p_k<x$ with $\sum 1/p_i<C$ and congruences $a_i\pmod{p_i}$ that cover every integer $n<x$.
- **Why hard:** Asking for a constant C so every large x has primes p_1 < ... < p_k < x with ∑ 1/p_i < C and congruences a_i mod p_i covering [0, x) asks for a bounded-reciprocal-sum prime subset covering [0, x), whereas ∑_{p<x} 1/p ~ log log x -> ∞ and independent congruences leave an exp(-2C) uncovered fraction.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Probe the negative direction first using the Hough/BBMS-T distortion method and large-sieve bounds: if ∑ 1/p_i < C, test whether extreme negative correlation of prime congruences can actually be ruled out to disprove existence of C.
- **Links:** [erdosproblems.com/1200](https://www.erdosproblems.com/1200) · [erdosledger.com/problems/1200](https://erdosledger.com/problems/1200) · [erdosproblems.ai/problems/1200](https://erdosproblems.ai/problems/1200) · [erdosproblemaday.com/problem/1200](https://erdosproblemaday.com/problem/1200) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1200.lean)

### <a id="problem-1201"></a>Problem #1201

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `main-claimed` · **Target clause:** `Erdos1201.erdos_1201`
- **Statuses:** Ledger `partial` · `teorth` `open (Lean)` · `erdosproblems.ai` `claimed` · EPAD submissions: `1`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/1201.lean` · **OEIS:** None
- **Subtopics:** Number theory, Primes · **Obstruction class:** `Analytic Prime-Distribution & Sieve Barrier`
- **Statement:** Asks whether, for all $\epsilon,\eta>0$, some $k$ makes the largest prime factor of $n(n+1)\cdots(n+k)$ exceed $n^{1-\epsilon}$ on a set of $n$ of lower density at least $1-\eta$, as the erdosproblems.com curator reads the density.
- **Why hard:** Showing for every eps, eta > 0 there exists k such that P(n(n+1)...(n+k)) > n^{1-eps} on a set of lower density >= 1 - eta: `erdosproblems.ai` marks this `claimed/proved` and `teorth` shows `open (Lean)` (recent Dec 2026 Lean/analytic progress).
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Audit the claimed proof on erdosproblems.ai and teorth first before spending proving time; if any gap remains in the lower-density quantifier, apply Dickman/smooth-number short-interval correlation bounds.
- **Alert (⚠️):** Cross-tracker alert (verified 2026-12-30): erdosproblems.ai (https://erdosproblems.ai/problems/1201) marks 'claimed/proved' and teorth marks 'open (Lean)'; Erdos Ledger keeps 'partial'. Verify the existing claim before duplicating.
- **Links:** [erdosproblems.com/1201](https://www.erdosproblems.com/1201) · [erdosledger.com/problems/1201](https://erdosledger.com/problems/1201) · [erdosproblems.ai/problems/1201](https://erdosproblems.ai/problems/1201) · [erdosproblemaday.com/problem/1201](https://erdosproblemaday.com/problem/1201) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1201.lean)

### <a id="problem-1204"></a>Problem #1204

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos1204.erdos_1204.parts.i / Erdos1204.erdos_1204.parts.ii`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `6`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/1204.lean` · **OEIS:** A008407, A023193, A135311
- **Subtopics:** Number theory · **Obstruction class:** `Analytic Prime-Distribution & Sieve Barrier`
- **Statement:** Asks for estimates of the least possible largest element $A(k)$ and least possible mean $B(k)$ of $k$ integers missing a residue class modulo every prime; open. Asymptotically, $A(k)$ lies between $\tfrac12k\log k$ and $k\log k$, and $B(k)$ between $\tfrac14k\log k$ and $\tfrac12k\log k$.
- **Why hard:** Estimating minimal diameter A(k) and minimal mean B(k) of admissible k-tuples (missing a residue class mod every prime p; known (1/2) k log k <= A(k) <= (1+o(1)) k log k via primes in (k, A(k)] and Montgomery–Vaughan large sieve).
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Focus on beating the large-sieve lower bound (1/2) k log k (note: any improvement to A(k) > (1/2 + c) k log k sharpens Hensley–Richards in #855), or optimize small-k admissible tuples computationally via SAT/greedy sieving.
- **Links:** [erdosproblems.com/1204](https://www.erdosproblems.com/1204) · [erdosledger.com/problems/1204](https://erdosledger.com/problems/1204) · [erdosproblems.ai/problems/1204](https://erdosproblems.ai/problems/1204) · [erdosproblemaday.com/problem/1204](https://erdosproblemaday.com/problem/1204) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1204.lean)

### <a id="problem-1209"></a>Problem #1209

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `partial-claim` · **Target clause:** `Erdos1209.erdos_1209.parts.iii.b / Erdos1209.erdos_1209.parts.iii.c / Erdos1209.erdos_1209.parts.iii.d`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `1`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/1209.lean` · **OEIS:** None
- **Subtopics:** Number theory · **Obstruction class:** `Analytic Prime-Distribution & Sieve Barrier`
- **Statement:** Asks whether one $n$ making every $n+a_k$ prime, for a fast-growing integer sequence $a_k$, forces infinitely many such $n$, with squarefree and $n+2^{2^k}$ variants. Three of the questions are answered no and three remain open.
- **Why hard:** Six subquestions on fast-growing sequences a_k where n + a_k are all prime or all squarefree (including n + 2^{2^k}): three are already answered NO, leaving three open questions entangled with Fermat-number primality/squarefreeness and prime-tuple infinitude.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Audit `1209.lean` to isolate the exact 3 remaining open subclauses (especially the squarefree variant for n + 2^{2^k}, where elementary/sieve progress may avoid the Fermat-prime wall).
- **Alert (⚠️):** Partial-claim alert (verified 2026-12-30): FormalConjectures/ErdosProblems/1209.lean (https://github.com/google-deepmind/formal-conjectures/blob/384a0d0e79b08027ae992a3feda8fa75c794806a/FormalConjectures/ErdosProblems/1209.lean) marks erdos_1209.parts.i, erdos_1209.parts.ii, erdos_1209.parts.iii.a as research solved; upstream formal_proof: https://github.com/ebarschkis/ErdosProblem/blob/main/Problem1209/Formalization.lean; remaining open upstream declaration(s): erdos_1209.parts.iii.b, erdos_1209.parts.iii.c, erdos_1209.parts.iii.d.
- **Links:** [erdosproblems.com/1209](https://www.erdosproblems.com/1209) · [erdosledger.com/problems/1209](https://erdosledger.com/problems/1209) · [erdosproblems.ai/problems/1209](https://erdosproblems.ai/problems/1209) · [erdosproblemaday.com/problem/1209](https://erdosproblemaday.com/problem/1209) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1209.lean)
