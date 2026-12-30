# Open Erdős Problems — Number Theory — Combinatorial & Arithmetic

Part of the [Open Erdős Problems Catalogue](../README.md) · [Master Table](../CATALOGUE.md) · Snapshot: `2026-12-30` (Erdős Ledger `open` + `partial` release `2026-12-26`).

## Domain Summary

- **Total problems in this domain:** 104 (95 strictly open, 9 partial)
- **Tier breakdown:** Tier A: 1 · Tier B: 17 · Tier C: 80 · Tier D: 6
- **Claim state:** unclaimed: 81 · partial-claim: 14 · main-claimed: 9
- **Formalized in `google-deepmind/formal-conjectures`:** 100 / 104
- **Prizes:** 6
- **Historical domain prior:** number theory: 2.3% of tagged (13/576; divisors: 6.1% of 33; docs/01 §6)

## Quick Index

| # | Tier | Claim State | Prize | FC | Ledger | EPAD Subs | Obstruction Class | Statement Summary |
|---:|---|---|---:|:---:|---|---:|---|---|
| [#122](#problem-122) | Tier C | `unclaimed` | — | No | open | 1 | Characterization / Answer-Slot Ambiguity | Asks for which number theoretic functions $f$ the shifted values $n+f(n)$ cluster unboundedly in short intervals... |
| [#131](#problem-131) ⚠️ | Tier C | `main-claimed` | — | Yes | partial | 1 | Multiplicative & Covering-System Structure | Asks for an estimate of the largest subset of $\{1,\ldots,N\}$ in which no element divides the sum of any distinct... |
| [#222](#problem-222) | Tier C | `unclaimed` | — | Yes | open | 6 | Multiplicative & Covering-System Structure | Asks for good upper and lower bounds on the gaps between consecutive integers that are sums of two squares. |
| [#261](#problem-261) ⚠️ | Tier C | `partial-claim` | — | Yes | open | 5 | Multiplicative & Covering-System Structure | Asks for which $n$ the number $n/2^n$ is a sum of distinct terms $k/2^k$, and whether some rational has... |
| [#322](#problem-322) | Tier C | `unclaimed` | — | Yes | partial | 5 | Additive Structure & Fourier / Inverse-Theorem Barrier | Asks for the order of growth of the number of ways to write $n$ as a sum of $k$ many $k$th powers, and whether it... |
| [#325](#problem-325) | Tier C | `unclaimed` | — | Yes | open | 2 | Additive Structure & Fourier / Inverse-Theorem Barrier | Asks whether, for $k\ge3$, the number of integers up to $x$ that are sums of three nonnegative $k$th powers is at... |
| [#342](#problem-342) | Tier C | `unclaimed` | — | Yes | open | 2 | Arithmetic Dynamics & Unbounded Orbit Barrier | Asks what can be said about the sequence starting $1,2$ in which each later term is the least larger integer that... |
| [#359](#problem-359) | Tier C | `unclaimed` | — | Yes | open | 3 | Arithmetic Dynamics & Unbounded Orbit Barrier | Asks what can be said about the density of the sequence starting at $n$ in which each later term is the least... |
| [#365](#problem-365) ⚠️ | Tier D | `partial-claim` | — | Yes | open | 3 | Multiplicative & Covering-System Structure | Asks whether one of $n$ and $n+1$ must be a square when both are powerful, and whether the number of such $n\le x$... |
| [#366](#problem-366) | Tier B | `unclaimed` | — | Yes | open | 4 | Multiplicative & Covering-System Structure | Asks whether some integer divisible by the square of each of its prime factors is followed by one divisible by the... |
| [#376](#problem-376) | Tier C | `unclaimed` | — | Yes | open | 4 | Multiplicative & Covering-System Structure | Asks whether there are infinitely many $n$ such that $\binom{2n}{n}$ is coprime to $105$. |
| [#377](#problem-377) | Tier C | `unclaimed` | — | Yes | open | 3 | Multiplicative & Covering-System Structure | Asks whether the sum of $1/p$ over the primes $p\le n$ that do not divide $\binom{2n}{n}$ is bounded by an... |
| [#386](#problem-386) | Tier C | `unclaimed` | — | Yes | open | 4 | Multiplicative & Covering-System Structure | Asks whether $\binom{n}{k}$ with $2\le k\le n-2$ can be a product of consecutive primes infinitely often, as... |
| [#388](#problem-388) | Tier C | `unclaimed` | — | Yes | open | 4 | Multiplicative & Covering-System Structure | Asks whether two disjoint blocks of more than three consecutive integers can have equal products only finitely... |
| [#400](#problem-400) | Tier C | `unclaimed` | — | Yes | open | 8 | Multiplicative & Covering-System Structure | Asks, for each $k\ge2$, whether $\sum_{n\le x}g_k(n)\sim c_kx\log x$ and whether $g_k(n)=c_k\log x+o(\log x)$ for... |
| [#404](#problem-404) | Tier A | `unclaimed` | — | Yes | open | 3 | Characterization / Answer-Slot Ambiguity | Asks for which $a\ge1$ and primes $p$ the exponents $k$ with $p^k\mid a_1!+\cdots+a_n!$ for some... |
| [#406](#problem-406) | Tier D | `unclaimed` | — | Yes | open | 17 | Diophantine Approximation & Irrationality Barrier | Asks whether only finitely many powers of $2$ use only the digits $0$ and $1$ in base $3$. |
| [#408](#problem-408) ⚠️ | Tier C | `main-claimed` | — | Yes | partial | 2 | Arithmetic Dynamics & Unbounded Orbit Barrier | Asks whether the number of iterations of Euler's totient needed to reach 1, divided by $\log n$, has a... |
| [#409](#problem-409) | Tier C | `unclaimed` | — | Yes | open | 4 | Arithmetic Dynamics & Unbounded Orbit Barrier | Asks how many iterations of $n\mapsto\phi(n)+1$ are needed to reach a prime, and how often a given prime is... |
| [#410](#problem-410) | Tier C | `unclaimed` | — | Yes | open | 2 | Arithmetic Dynamics & Unbounded Orbit Barrier | Asks whether $\sigma_k(n)^{1/k}\to\infty$ as $k\to\infty$ for every $n\ge2$, where $\sigma_k$ is the $k$-th... |
| [#411](#problem-411) | Tier B | `unclaimed` | — | Yes | open | 4 | Characterization / Answer-Slot Ambiguity | Asks for which $n$ and $r$ the iterates $g_k$ of $g(n)=n+\phi(n)$ satisfy $g_{k+r}(n)=2g_k(n)$ for all large $k$. |
| [#412](#problem-412) | Tier D | `unclaimed` | — | Yes | open | 3 | Arithmetic Dynamics & Unbounded Orbit Barrier | Asks whether, for all $m,n\ge2$, the iterated sum-of-divisors sequences starting at $m$ and at $n$ eventually... |
| [#413](#problem-413) ⚠️ | Tier C | `partial-claim` | — | Yes | open | 6 | Multiplicative & Covering-System Structure | Asks whether infinitely many $n$ satisfy $m+\omega(m)\le n$ for every $m<n$, where $\omega(m)$ is the number of... |
| [#414](#problem-414) | Tier D | `unclaimed` | — | Yes | open | 1 | Arithmetic Dynamics & Unbounded Orbit Barrier | Asks whether, under the map $n\mapsto n+\tau(n)$ with $\tau(n)$ the number of divisors, the iterates of any two... |
| [#417](#problem-417) | Tier C | `unclaimed` | — | Yes | open | 7 | Multiplicative & Covering-System Structure | Asks whether the ratio of the number of totient values up to $x$ to the number of distinct values $\phi(m)$ with... |
| [#420](#problem-420) | Tier C | `unclaimed` | — | Yes | open | 4 | Multiplicative & Covering-System Structure | Asks whether $\tau((n+\lfloor(\log n)^C\rfloor)!)/\tau(n!)$ tends to infinity for large $C$, where $\tau$ counts... |
| [#422](#problem-422) | Tier C | `unclaimed` | — | Yes | open | 2 | Arithmetic Dynamics & Unbounded Orbit Barrier | Asks how the sequence given by $f(1)=f(2)=1$ and $f(n)=f(n-f(n-1))+f(n-f(n-2))$ behaves, and whether it misses... |
| [#423](#problem-423) | Tier C | `unclaimed` | — | Yes | open | 3 | Arithmetic Dynamics & Unbounded Orbit Barrier | Asks for the asymptotic behaviour of the sequence with $a_1=1$, $a_2=2$ in which each later term is the least... |
| [#425](#problem-425) | Tier C | `unclaimed` | — | Yes | open | 10 | Additive Structure & Fourier / Inverse-Theorem Barrier | Asks for an estimate of the largest subset of $\{1,\ldots,n\}$ with distinct pairwise products, and a bound for... |
| [#432](#problem-432) | Tier C | `unclaimed` | — | Yes | open | 5 | Multiplicative & Covering-System Structure | Asks how dense $A+B$ can be for infinite sets $A,B\subseteq\mathbb{N}$ when the elements of $A+B$ are pairwise... |
| [#436](#problem-436) ⚠️ | Tier C | `partial-claim` | — | Yes | open | 5 | Multiplicative & Covering-System Structure | Asks whether $\Lambda(k,2)$ is finite for all $k$ and $\Lambda(k,3)$ for all odd $k$, and how large they are... |
| [#452](#problem-452) | Tier C | `unclaimed` | — | Yes | open | 7 | Multiplicative & Covering-System Structure | Asks for the size of the largest interval $I\subseteq[x,2x]$ on which every $n$ has more than $\log\log n$... |
| [#460](#problem-460) | Tier C | `unclaimed` | — | Yes | open | 5 | Multiplicative & Covering-System Structure | Asks whether $\sum_{0<a_i<n}1/a_i\to\infty$ for the greedy sequence with $a_0=0$, $a_1=1$ and each $a_k$ the least... |
| [#468](#problem-468) | Tier C | `unclaimed` | — | Yes | partial | 5 | Multiplicative & Covering-System Structure | Concerns the set $D_n$ of partial sums $d_1,d_1+d_2,\ldots$ of the divisors $1<d_1<d_2<\cdots$ of $n$. It asks how... |
| [#470](#problem-470) | Tier B | `unclaimed` | USD 10 | Yes | open | 8 | Multiplicative & Covering-System Structure | Asks whether there are odd weird numbers and infinitely many primitive ones, where $n$ is weird if... |
| [#478](#problem-478) | Tier C | `unclaimed` | — | Yes | open | 3 | Multiplicative & Covering-System Structure | Asks whether, for a prime $p$, the set $A_p$ of residues $k!\bmod p$ with $1\le k<p$ has $\|A_p\|\sim(1-1/e)p$. |
| [#479](#problem-479) | Tier C | `unclaimed` | — | Yes | open | 3 | Multiplicative & Covering-System Structure | Asks whether, for every $k\neq1$, there are infinitely many $n$ with $2^n\equiv k\pmod n$. |
| [#536](#problem-536) ⚠️ | Tier C | `main-claimed` | — | Yes | partial | 2 | Multiplicative & Covering-System Structure | Asks for estimates of $f(N)$, the size of the largest $A\subseteq\{1,\ldots,N\}$ with no distinct $a,b,c$ such... |
| [#539](#problem-539) | Tier C | `unclaimed` | — | Yes | open | 8 | Multiplicative & Covering-System Structure | Asks for estimates of $h(n)$, the least size of $\{a/\gcd(a,b):a,b\in A\}$ over all sets $A\subseteq\mathbb{N}$ of... |
| [#635](#problem-635) ⚠️ | Tier B | `partial-claim` | — | Yes | open | 10 | Multiplicative & Covering-System Structure | Asks how large a set $A\subseteq\{1,\ldots,N\}$ can be if $b-a\nmid b$ for all $a,b\in A$ with $b-a\ge t$. |
| [#647](#problem-647) | Tier B | `unclaimed` | £25 | Yes | open | 9 | Finite Verification & Threshold-Collapse Gap | Asks whether some $n>24$ satisfies $m+\tau(m)\le n+2$ for every $m<n$, where $\tau(m)$ is the number of divisors... |
| [#675](#problem-675) ⚠️ | Tier C | `partial-claim` | — | Yes | open | 6 | Multiplicative & Covering-System Structure | Asks which sets of integers, such as the sums of two squares, have the translation property: for every $n$, some... |
| [#677](#problem-677) | Tier B | `unclaimed` | — | Yes | open | 36 | Multiplicative & Covering-System Structure | Asks whether two disjoint blocks of $k$ consecutive integers can have the same least common multiple. Erdős's 1979... |
| [#683](#problem-683) | Tier C | `unclaimed` | — | Yes | open | 3 | Multiplicative & Covering-System Structure | Asks whether, for some constant $c>0$, the largest prime divisor of $\binom{n}{k}$ is at least... |
| [#684](#problem-684) | Tier C | `unclaimed` | — | Yes | open | 4 | Multiplicative & Covering-System Structure | Writes $\binom{n}{k}=uv$, where the prime factors of $u$ are at most $k$ and those of $v$ lie in $(k,n]$, and asks... |
| [#685](#problem-685) | Tier C | `unclaimed` | — | Yes | open | 1 | Analytic Prime-Distribution & Sieve Barrier | Asks whether, for $n^\epsilon<k\le n^{1-\epsilon}$, the number of distinct prime divisors of $\binom{n}{k}$ is... |
| [#691](#problem-691) ⚠️ | Tier C | `main-claimed` | — | Yes | open | 3 | Characterization / Answer-Slot Ambiguity | Asks for a necessary and sufficient condition on a set of positive integers for its set of multiples to have... |
| [#692](#problem-692) ⚠️ | Tier C | `main-claimed` | — | Yes | partial | 0 | Multiplicative & Covering-System Structure | Asks whether the density $\delta_1(n,m)$ of integers with exactly one divisor in $(n,m)$ is unimodal in $m$ for... |
| [#693](#problem-693) | Tier B | `unclaimed` | — | Yes | open | 8 | Multiplicative & Covering-System Structure | Asks for an estimate of the largest gap between consecutive integers in $[n,n^k]$, for fixed $k\ge2$, that have a... |
| [#699](#problem-699) | Tier B | `unclaimed` | — | Yes | open | 8 | Finite Verification & Threshold-Collapse Gap | Asks whether, for every $1\le i<j\le n/2$, some prime $p\ge i$ divides both $\binom{n}{i}$ and $\binom{n}{j}$. |
| [#700](#problem-700) ⚠️ | Tier B | `partial-claim` | — | Yes | open | 5 | Characterization / Answer-Slot Ambiguity | Asks, for composite $n$ and $f(n)=\min_{1<k\le n/2}\gcd(n,\binom{n}{k})$, which $n$ have $f(n)=n/P(n)$, where... |
| [#708](#problem-708) ⚠️ | Tier C | `main-claimed` | USD 100 | No | partial | 4 | Multiplicative & Covering-System Structure | For any set $A$ of $n\ge1$ integers at least two, one can select at most $2n$ elements from any run of $\max A$... |
| [#709](#problem-709) | Tier C | `unclaimed` | — | Yes | open | 3 | Multiplicative & Covering-System Structure | Asks for good bounds on, or an asymptotic formula for, the least $f(n)$ such that any $f(n)\max(A)$ consecutive... |
| [#711](#problem-711) ⚠️ | Tier C | `partial-claim` | ₹1000 | Yes | open | 10 | Multiplicative & Covering-System Structure | Asks to prove $\max_mf(n,m)\le n^{1+o(1)}$ and $\max_m(f(n,m)-f(n,n))\to\infty$, where $(m,m+f(n,m))$ is the... |
| [#731](#problem-731) | Tier C | `unclaimed` | — | Yes | open | 5 | Multiplicative & Covering-System Structure | Asks for a reasonable $f(n)$ such that, for almost all $n$, the least $m$ with $m\nmid\binom{2n}{n}$ satisfies... |
| [#770](#problem-770) | Tier C | `unclaimed` | — | Yes | open | 3 | Multiplicative & Covering-System Structure | Asks about the densities and growth of $h(n)$, the least $h$ with $\gcd(2^n-1,3^n-1,\ldots,h^n-1)=1$. |
| [#820](#problem-820) | Tier C | `unclaimed` | — | Yes | open | 6 | Multiplicative & Covering-System Structure | Asks whether $\gcd(2^n-1,3^n-1)=1$ for infinitely many $n$, and how fast the least bases $k<l$ with... |
| [#826](#problem-826) | Tier C | `unclaimed` | — | Yes | open | 8 | Multiplicative & Covering-System Structure | Asks whether infinitely many $n$ have $\tau(n+k)\ll k$ for every $k\ge1$, where $\tau$ is the number of divisors. |
| [#828](#problem-828) | Tier C | `unclaimed` | — | Yes | open | 5 | Multiplicative & Covering-System Structure | Asks whether, for every integer $a$, there are infinitely many $n$ with $\phi(n)\mid n+a$. |
| [#829](#problem-829) | Tier C | `unclaimed` | — | Yes | open | 2 | Diophantine Approximation & Irrationality Barrier | Asks whether the number of ways to write $n$ as a sum of two cubes is at most $(\log n)^{O(1)}$. |
| [#830](#problem-830) | Tier D | `unclaimed` | — | Yes | open | 0 | Multiplicative & Covering-System Structure | Asks whether there are infinitely many amicable pairs, and whether the number $A(x)$ of them up to $x$ satisfies... |
| [#849](#problem-849) | Tier C | `unclaimed` | — | Yes | open | 2 | Multiplicative & Covering-System Structure | Asks whether, for every $t\ge1$, some integer $a$ has exactly $t$ solutions of $\binom{n}{k}=a$ with... |
| [#850](#problem-850) | Tier B | `unclaimed` | — | Yes | open | 46 | Multiplicative & Covering-System Structure | Asks whether there are distinct integers $x$ and $y$ such that $x$ and $y$, $x+1$ and $y+1$, and $x+2$ and $y+2$... |
| [#872](#problem-872) ⚠️ | Tier C | `main-claimed` | — | Yes | open | 1 | Delicate Extremal & Algebraic Construction | Asks how long a game can be guaranteed to last in which two players alternately add integers from $\{2,\ldots,n\}$... |
| [#878](#problem-878) ⚠️ | Tier C | `partial-claim` | — | Yes | open | 2 | Multiplicative & Covering-System Structure | Compares $f(n)$, the sum over the primes $p\mid n$ of the largest power of $p$ not exceeding $n$, with $F(n)$, the... |
| [#879](#problem-879) | Tier C | `unclaimed` | — | No | open | 6 | Multiplicative & Covering-System Structure | Asks for an estimate of the largest sum of a set of pairwise coprime integers up to $n$, and whether, for each... |
| [#889](#problem-889) | Tier C | `unclaimed` | — | Yes | open | 3 | Multiplicative & Covering-System Structure | Asks whether $\max_{k\ge0}v(n,k)\to\infty$, where $v(n,k)$ counts the prime factors of $n+k$ that exceed $k$, that... |
| [#892](#problem-892) | Tier C | `unclaimed` | — | No | open | 2 | Characterization / Answer-Slot Ambiguity | Asks for a necessary and sufficient condition on an increasing sequence $(b_n)$ of integers for there to be a... |
| [#893](#problem-893) | Tier C | `unclaimed` | — | Yes | open | 3 | Multiplicative & Covering-System Structure | Asks whether $f(2n)/f(n)$ tends to a limit, where $f(n)=\sum_{k\le n}\tau(2^k-1)$ sums the divisor counts of... |
| [#912](#problem-912) | Tier C | `unclaimed` | — | Yes | open | 2 | Analytic Prime-Distribution & Sieve Barrier | Asks for a proof that the number $h(n)$ of distinct exponents in the prime factorization of $n!$ satisfies... |
| [#913](#problem-913) | Tier C | `unclaimed` | — | Yes | open | 5 | Multiplicative & Covering-System Structure | Asks whether there are infinitely many $n$ such that the prime factorization of $n(n+1)$ has all exponents... |
| [#930](#problem-930) | Tier C | `unclaimed` | — | Yes | open | 3 | Multiplicative & Covering-System Structure | Asks whether, for every $r$, there is a $k$ such that the product of all integers in any $r$ disjoint intervals of... |
| [#933](#problem-933) | Tier C | `unclaimed` | — | Yes | open | 4 | Diophantine Approximation & Irrationality Barrier | Asks whether the largest divisor of $n(n+1)$ built only from the primes 2 and 3 exceeds every fixed multiple of... |
| [#938](#problem-938) | Tier C | `unclaimed` | — | Yes | open | 4 | Multiplicative & Covering-System Structure | Asks whether only finitely many runs of three consecutive powerful numbers (integers divisible by the square of... |
| [#939](#problem-939) ⚠️ | Tier C | `partial-claim` | — | Yes | open | 4 | Multiplicative & Covering-System Structure | Asks whether, for $r\geq 4$, a sum of $r-2$ coprime $r$-powerful numbers can be $r$-powerful and if so only... |
| [#940](#problem-940) | Tier C | `unclaimed` | — | Yes | open | 4 | Multiplicative & Covering-System Structure | Asks, for $r\geq 3$, whether infinitely many integers are not a sum of at most $r$ numbers divisible by the $r$th... |
| [#942](#problem-942) | Tier C | `unclaimed` | — | Yes | open | 5 | Multiplicative & Covering-System Structure | Asks for estimates of the number $h(n)$ of powerful integers in $[n^2,(n+1)^2)$, in particular whether some $c>0$... |
| [#945](#problem-945) | Tier C | `unclaimed` | — | Yes | open | 4 | Multiplicative & Covering-System Structure | Asks for an estimate of the longest run of consecutive integers up to $x$ with all divisor counts distinct, and... |
| [#951](#problem-951) | Tier C | `unclaimed` | — | Yes | open | 3 | Diophantine Approximation & Irrationality Barrier | Asks whether every real sequence $1<a_1<a_2<\cdots$ whose products $\prod_i a_i^{k_i}$ for different exponent... |
| [#955](#problem-955) | Tier C | `unclaimed` | — | Yes | open | 2 | Multiplicative & Covering-System Structure | Asks whether every set $A$ of density zero has a preimage $s^{-1}(A)$ of density zero, where $s(n)=\sigma(n)-n$ is... |
| [#975](#problem-975) | Tier C | `unclaimed` | — | Yes | open | 3 | Analytic Prime-Distribution & Sieve Barrier | Asks whether, for an irreducible nonconstant $f\in\mathbb{Z}[x]$ with $f(n)\ge 1$ for large $n$, there is a... |
| [#976](#problem-976) | Tier C | `unclaimed` | — | Yes | open | 4 | Analytic Prime-Distribution & Sieve Barrier | Asks for estimates of the greatest prime factor $F_f(n)$ of $\prod_{m\le n}f(m)$ for an irreducible polynomial... |
| [#983](#problem-983) ⚠️ | Tier C | `main-claimed` | — | Yes | partial | 2 | Multiplicative & Covering-System Structure | Asks for estimates of the least $r=f(k,n)$ such that every $k$-element subset of $\{1,\ldots,n\}$ has more than... |
| [#1003](#problem-1003) | Tier C | `unclaimed` | — | Yes | open | 3 | Multiplicative & Covering-System Structure | Asks whether $\phi(n)=\phi(n+1)$ for infinitely many $n$, where $\phi$ is Euler's totient function. |
| [#1004](#problem-1004) | Tier C | `unclaimed` | — | Yes | open | 5 | Multiplicative & Covering-System Structure | Asks whether, for every fixed $c>0$ and all large $x$, some $n\le x$ has the values $\phi(n+k)$ distinct for... |
| [#1052](#problem-1052) | Tier B | `unclaimed` | USD 10 | Yes | open | 4 | Multiplicative & Covering-System Structure | Asks whether there are only finitely many unitary perfect numbers, the integers $n$ equal to the sum of their... |
| [#1053](#problem-1053) | Tier C | `unclaimed` | — | Yes | open | 1 | Multiplicative & Covering-System Structure | Asks whether every $k$ with $\sigma(n)=kn$ must satisfy $k=o(\log\log n)$. |
| [#1056](#problem-1056) | Tier B | `unclaimed` | — | Yes | open | 2 | Multiplicative & Covering-System Structure | Asks whether, for every $k\geq 2$, there are a prime $p$ and $k$ consecutive intervals of integers whose products... |
| [#1060](#problem-1060) ⚠️ | Tier C | `partial-claim` | — | Yes | open | 8 | Multiplicative & Covering-System Structure | Asks whether the number $f(n)$ of solutions $k$ of $k\sigma(k)=n$ satisfies $f(n)\le n^{o(1/\log\log n)}$, or... |
| [#1061](#problem-1061) ⚠️ | Tier C | `main-claimed` | — | Yes | partial | 2 | Multiplicative & Covering-System Structure | A disproof listed on erdosproblems.ai shows that the number of solutions of $\sigma(a)+\sigma(b)=\sigma(a+b)$ with... |
| [#1063](#problem-1063) ⚠️ | Tier B | `partial-claim` | — | Yes | open | 4 | Multiplicative & Covering-System Structure | Asks for an estimate of the least $n\ge2k$ such that $n-i$ divides $\binom{n}{k}$ for all but one $0\le i<k$. |
| [#1072](#problem-1072) | Tier C | `unclaimed` | — | Yes | open | 4 | Multiplicative & Covering-System Structure | Asks, for $f(p)$ the least $n$ with $p\mid n!+1$, whether $f(p)=p-1$ for infinitely many primes $p$ and whether... |
| [#1073](#problem-1073) | Tier C | `unclaimed` | — | Yes | open | 4 | Multiplicative & Covering-System Structure | Asks whether the number $A(x)$ of composite $u<x$ dividing $n!+1$ for some $n$ satisfies $A(x)\le x^{o(1)}$. |
| [#1074](#problem-1074) | Tier C | `unclaimed` | — | Yes | open | 5 | Multiplicative & Covering-System Structure | Asks whether the set of $m$ such that $m!+1$ has a prime factor $p\not\equiv1\pmod m$, and the set of primes... |
| [#1093](#problem-1093) | Tier B | `unclaimed` | — | Yes | open | 4 | Multiplicative & Covering-System Structure | Asks whether infinitely many $\binom{n}{k}$ with $n\ge 2k$ have deficiency $1$, and whether only finitely many... |
| [#1094](#problem-1094) | Tier B | `unclaimed` | — | Yes | open | 5 | Multiplicative & Covering-System Structure | Asks whether, for all $n\ge 2k$ with only finitely many exceptions, the least prime factor of $\binom{n}{k}$ is at... |
| [#1095](#problem-1095) | Tier C | `unclaimed` | — | Yes | open | 2 | Multiplicative & Covering-System Structure | Asks for an estimate of $g(k)$, the smallest $n>k+1$ for which every prime factor of $\binom{n}{k}$ exceeds $k$. |
| [#1100](#problem-1100) ⚠️ | Tier B | `partial-claim` | — | Yes | open | 7 | Multiplicative & Covering-System Structure | Asks whether the number $\tau_\perp(n)$ of coprime consecutive divisor pairs of $n$ satisfies... |
| [#1106](#problem-1106) ⚠️ | Tier C | `partial-claim` | — | Yes | open | 2 | Multiplicative & Covering-System Structure | Asks whether the number $F(n)$ of distinct prime factors of $p(1)p(2)\cdots p(n)$, with $p$ the partition... |
| [#1107](#problem-1107) | Tier C | `unclaimed` | — | Yes | open | 4 | Multiplicative & Covering-System Structure | Asks whether, for $r\geq 2$, every large integer is the sum of at most $r+1$ numbers divisible by the $r$th power... |
| [#1108](#problem-1108) | Tier C | `unclaimed` | — | Yes | open | 3 | Diophantine Approximation & Irrationality Barrier | Asks whether the set of sums of distinct factorials contains only finitely many $k$th powers for each $k\ge 2$... |
| [#1135](#problem-1135) | Tier D | `unclaimed` | USD 500 | Yes | open | 4 | Arithmetic Dynamics & Unbounded Orbit Barrier | Asks whether every orbit of the shortcut Collatz map reaches $1$; open, with verification below $2^{71}$, no... |
| [#1203](#problem-1203) | Tier C | `unclaimed` | — | Yes | open | 4 | Multiplicative & Covering-System Structure | Asks whether $F(n)=\max_k\omega(n+k)\log\log k/\log k$ tends to infinity as $n\to\infty$, where $\omega$ counts... |
| [#1210](#problem-1210) | Tier B | `unclaimed` | — | Yes | open | 6 | Multiplicative & Covering-System Structure | Asks whether every set $A$ of pairwise coprime integers in $[1,n)$ satisfies... |

## Detailed Problem Profiles

### <a id="problem-122"></a>Problem #122

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos #122 (unformalized)`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `1`
- **Prize:** — · **Formalized:** Unformalized · **OEIS:** None
- **Subtopics:** Number theory · **Obstruction class:** `Characterization / Answer-Slot Ambiguity`
- **Statement:** Asks for which number theoretic functions $f$ the shifted values $n+f(n)$ cluster unboundedly in short intervals infinitely often.
- **Why hard:** Characterizing which arithmetic functions f(n) cause n + f(n) to cluster unboundedly in short intervals (x, x + F(x)) whenever F(x)/f(x) -> 0 is loosely posed ('number theoretic functions') and intertwines smoothness of f with multiplicative-function value distributions (like phi, sigma, tau).
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** First formalize precise natural classes (multiplicative functions, divisor-sum functions) since no FC file exists yet; test whether classical Erdős–Pomerance normal-order bounds resolve f = phi, sigma, d.
- **Links:** [erdosproblems.com/122](https://www.erdosproblems.com/122) · [erdosledger.com/problems/122](https://erdosledger.com/problems/122) · [erdosproblems.ai/problems/122](https://erdosproblems.ai/problems/122) · [erdosproblemaday.com/problem/122](https://erdosproblemaday.com/problem/122)

### <a id="problem-131"></a>Problem #131

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `main-claimed` · **Target clause:** `Erdos131.erdos_131`
- **Statuses:** Ledger `partial` · `teorth` `disproved` · `erdosproblems.ai` `solved` · EPAD submissions: `1`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/131.lean` · **OEIS:** A068063
- **Subtopics:** Number theory · **Obstruction class:** `Multiplicative & Covering-System Structure`
- **Statement:** Asks for an estimate of the largest subset of $\{1,\ldots,N\}$ in which no element divides the sum of any distinct others. The question whether it exceeds $N^{1/2-o(1)}$ is answered no, and one unreviewed claim asserts the order $N^{1/5+o(1)}$.
- **Why hard:** The > N^{1/2 - o(1)} lower bound on subsets A ⊂ {1..N} with no element dividing a sum of distinct others was disproved (teorth/epai mark disproved), while pinpointing the exact growth exponent (conjectured around N^{1/5+o(1)} vs N^{1/3}) remains open.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Audit the existing disproof and recent N^{1/5+o(1)} claim; target sharper upper bounds using additive-combinatorics / Freiman-type structure on subset sums of dense subsets.
- **Alert (⚠️):** Cross-tracker alert (verified 2026-12-30): teorth marks 'disproved' and erdosproblems.ai (https://erdosproblems.ai/problems/131) marks 'solved/disproved' for F(N) > N^(1/2-o(1)); Erdos Ledger keeps 'partial' because the sharp order of F(N) remains open.
- **Links:** [erdosproblems.com/131](https://www.erdosproblems.com/131) · [erdosledger.com/problems/131](https://erdosledger.com/problems/131) · [erdosproblems.ai/problems/131](https://erdosproblems.ai/problems/131) · [erdosproblemaday.com/problem/131](https://erdosproblemaday.com/problem/131) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/131.lean)

### <a id="problem-222"></a>Problem #222

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Asymptotic growth of gaps between consecutive sums of two squares (unformalized in 222.lean@384a0d0e; upstream file states background bounds only)`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `6`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/222.lean` · **OEIS:** A001481, A256435
- **Subtopics:** Number theory, Squares · **Obstruction class:** `Multiplicative & Covering-System Structure`
- **Statement:** Asks for good upper and lower bounds on the gaps between consecutive integers that are sums of two squares.
- **Why hard:** Tight bounds on gaps between consecutive sums of two squares (known O(n^{1/4}) via Bambah–Chowla, conjectured O_ε(n^ε); lower bound Ω(log n / √(log log n))) hit the same short-interval exponential-sum / circle-method barrier as squarefree gaps (#208) (FormalConjectures/ErdosProblems/222.lean@384a0d0e currently states only background bounds such as Erdos222.richards_lower_bound and Erdos222.sumTwoSq_gap_isBigO).
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Investigate improvements to the lower-bound constant via CRT/covering-system constructions of consecutive non-sums-of-two-squares (primes p ≡ 3 mod 4 with odd exponent), which is far more tractable than the upper exponent 1/4.
- **Links:** [erdosproblems.com/222](https://www.erdosproblems.com/222) · [erdosledger.com/problems/222](https://erdosledger.com/problems/222) · [erdosproblems.ai/problems/222](https://erdosproblems.ai/problems/222) · [erdosproblemaday.com/problem/222](https://erdosproblemaday.com/problem/222) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/222.lean)

### <a id="problem-261"></a>Problem #261

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `partial-claim` · **Target clause:** `Erdos261.erdos_261.parts.ii / Erdos261.erdos_261.parts.iii`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `5`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/261.lean` · **OEIS:** None
- **Subtopics:** Number theory · **Obstruction class:** `Multiplicative & Covering-System Structure`
- **Statement:** Asks for which $n$ the number $n/2^n$ is a sum of distinct terms $k/2^k$, and whether some rational has uncountably many such sums.
- **Why hard:** Upstream FormalConjectures/ErdosProblems/261.lean marks Erdos261.erdos_261.parts.i (infinitely many n admitting n/2^n = sum a_k/2^{a_k}) and variants.le_10000 (all 1 <= n <= 10000) as research solved (PALOMAR-2026-10-11-000016), and variants.two_representations (g8r-b8/erdos261-lean). The open clauses are parts.ii (all n > 0) and parts.iii (a rational with 2^{aleph_0} infinite representations), where binary carry arithmetic and linear weights a_k resist uniform induction.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Do not re-prove parts.i or n <= 10000 (already solved upstream); target Erdos261.erdos_261.parts.ii (universal n > 0 via inductive residue-class families or counterexample search above 10000) and Erdos261.erdos_261.parts.iii (a Cantor-tree branching construction giving 2^{aleph_0} representations).
- **Alert (⚠️):** Partial-claim alert (verified 2026-12-30): FormalConjectures/ErdosProblems/261.lean (https://github.com/google-deepmind/formal-conjectures/blob/384a0d0e79b08027ae992a3feda8fa75c794806a/FormalConjectures/ErdosProblems/261.lean) marks erdos_261.parts.i as research solved; upstream formal_proof: https://github.com/anatoliiohorodnyk/lean-fc-proofs/blob/5da9642575b26c2c816a49bcb56b33fed5456619/Proofs/T_Erdos261_erdos_261_parts_i.lean#L102, https://palomar-registry.org/entry.html?id=PALOMAR-2026-10-11-000016; remaining open upstream declaration(s): erdos_261.parts.ii, erdos_261.parts.iii.
- **Links:** [erdosproblems.com/261](https://www.erdosproblems.com/261) · [erdosledger.com/problems/261](https://erdosledger.com/problems/261) · [erdosproblems.ai/problems/261](https://erdosproblems.ai/problems/261) · [erdosproblemaday.com/problem/261](https://erdosproblemaday.com/problem/261) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/261.lean)

### <a id="problem-322"></a>Problem #322

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos322.erdos_322`
- **Statuses:** Ledger `partial` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `5`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/322.lean` · **OEIS:** A025456, A025418
- **Subtopics:** Number theory, Powers · **Obstruction class:** `Additive Structure & Fourier / Inverse-Theorem Barrier`
- **Statement:** Asks for the order of growth of the number of ways to write $n$ as a sum of $k$ many $k$th powers, and whether it exceeds $n^c$ for some fixed $c>0$ and infinitely many $n$.
- **Why hard:** Bounding the number of representations of n as a sum of k k-th powers (and whether it exceeds n^c infinitely often for k >= 3) is Waring's problem at the critical exponent (k variables of degree k), where Hardy–Littlewood circle-method major arcs balance minor arcs right at the Hua/Wooley decoupling boundary.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Focus on explicit algebraic/parametric identity families (generalizing Mahler's k=3 cubic identity) that produce infinitely many n with super-logarithmic or power-type representation counts for k = 3, 4.
- **Links:** [erdosproblems.com/322](https://www.erdosproblems.com/322) · [erdosledger.com/problems/322](https://erdosledger.com/problems/322) · [erdosproblems.ai/problems/322](https://erdosproblems.ai/problems/322) · [erdosproblemaday.com/problem/322](https://erdosproblemaday.com/problem/322) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/322.lean)

### <a id="problem-325"></a>Problem #325

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos325.erdos_325`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `2`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/325.lean` · **OEIS:** A004825, A004832, A004843, A004854, A004865
- **Subtopics:** Number theory, Powers · **Obstruction class:** `Additive Structure & Fourier / Inverse-Theorem Barrier`
- **Statement:** Asks whether, for $k\ge3$, the number of integers up to $x$ that are sums of three nonnegative $k$th powers is at least a constant times $x^{3/k}$.
- **Why hard:** Showing sums of three k-th powers up to x have count >> x^{3/k} (for k >= 3) requires ruling out excessive collisions a_1^k + a_2^k + a_3^k = b_1^k + b_2^k + b_3^k (Hypothesis K* / 6-variable mean value), where current Wooley/Vaughan bounds fall strictly short of x^{3/k} for k >= 4.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** For k = 3 (where x^{11/12} / Wooley bounds are closest to x), probe refined smooth-number / efficient-congruencing reductions; for general k >= 4, treat as a circle-method frontier problem.
- **Links:** [erdosproblems.com/325](https://www.erdosproblems.com/325) · [erdosledger.com/problems/325](https://erdosledger.com/problems/325) · [erdosproblems.ai/problems/325](https://erdosproblems.ai/problems/325) · [erdosproblemaday.com/problem/325](https://erdosproblemaday.com/problem/325) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/325.lean)

### <a id="problem-342"></a>Problem #342

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos342.erdos_342.parts.i / Erdos342.erdos_342.parts.ii / Erdos342.erdos_342.parts.iii`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `2`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/342.lean` · **OEIS:** A002858, A400867
- **Subtopics:** Number theory · **Obstruction class:** `Arithmetic Dynamics & Unbounded Orbit Barrier`
- **Statement:** Asks what can be said about the sequence starting $1,2$ in which each later term is the least larger integer that is uniquely a sum of two earlier terms, in particular about its density and its gaps.
- **Why hard:** Ulam's sequence (1, 2, next unique sum of two earlier terms) displays mysterious quasi-periodic hidden-signal behavior (Steinerberger's α ≈ 2.44344...) with zero known proof of its density, infinitude of twin pairs (a, a+2), or eventual periodicity of differences.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Test structural rigidity around the Steinerberger Fourier phase (cos(α a_n) < 0) to see if small-periodicity hypotheses can be refuted or conditional density results established.
- **Links:** [erdosproblems.com/342](https://www.erdosproblems.com/342) · [erdosledger.com/problems/342](https://erdosledger.com/problems/342) · [erdosproblems.ai/problems/342](https://erdosproblems.ai/problems/342) · [erdosproblemaday.com/problem/342](https://erdosproblemaday.com/problem/342) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/342.lean)

### <a id="problem-359"></a>Problem #359

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos359.erdos_359.parts.i / Erdos359.erdos_359.parts.ii`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `3`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/359.lean` · **OEIS:** A002048
- **Subtopics:** Number theory · **Obstruction class:** `Arithmetic Dynamics & Unbounded Orbit Barrier`
- **Statement:** Asks what can be said about the density of the sequence starting at $n$ in which each later term is the least integer that is not a sum of consecutive earlier terms.
- **Why hard:** MacMahon's/Erdős's greedy sequence avoiding consecutive earlier sums (a_1 = 1: 1, 2, 4, 5, 8, 10, ...) has empirically superlinear growth a_k ~ k log k / log log k (Andrews conjecture), yet its greedy definition destroys any algebraic or modular recurrence.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Run asymptotic/empirical diagnostics on the gap distribution and check whether upper-density-zero (a_k/k -> ∞) can be proved via elementary counting of forbidden interval sums in dyadic shells.
- **Links:** [erdosproblems.com/359](https://www.erdosproblems.com/359) · [erdosledger.com/problems/359](https://erdosledger.com/problems/359) · [erdosproblems.ai/problems/359](https://erdosproblems.ai/problems/359) · [erdosproblemaday.com/problem/359](https://erdosproblemaday.com/problem/359) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/359.lean)

### <a id="problem-365"></a>Problem #365

- **Tier:** `Tier D (Landmark Wall)` · **Claim state:** `partial-claim` · **Target clause:** `Erdos365.erdos_365.parts.ii`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `3`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/365.lean` · **OEIS:** A060355, A060859, A175155
- **Subtopics:** Number theory, Powerful numbers, powerful · **Obstruction class:** `Multiplicative & Covering-System Structure`
- **Statement:** Asks whether one of $n$ and $n+1$ must be a square when both are powerful, and whether the number of such $n\le x$ is at most $(\log x)^{O(1)}$.
- **Why hard:** Asking whether every consecutive powerful pair (n, n+1) has one square (Pell solutions) and whether their count up to x is (log x)^{O(1)} hits abc-tier Diophantine walls (note 12167 = 23^3 and 12168 = 2^3·3^2·13^2 is already a non-square consecutive powerful pair, so the open core is finiteness of non-Pell pairs and the polylog counting bound).
- **Technical lever:** Landmark barrier; restricted to conditional theorems, finite ranges, or sub-regimes.
- **Strategy forward:** Verify the exact FormalConjectures clauses (finiteness of non-square pairs vs the (log x)^{O(1)} counting bound), prove conditional reductions under abc in Lean, and avoid unconditional attacks on the full counting bound.
- **Alert (⚠️):** Partial-claim alert (verified 2026-12-30): FormalConjectures/ErdosProblems/365.lean (https://github.com/google-deepmind/formal-conjectures/blob/384a0d0e79b08027ae992a3feda8fa75c794806a/FormalConjectures/ErdosProblems/365.lean) marks erdos_365.parts.i as research solved; remaining open upstream declaration(s): erdos_365.parts.ii.
- **Links:** [erdosproblems.com/365](https://www.erdosproblems.com/365) · [erdosledger.com/problems/365](https://erdosledger.com/problems/365) · [erdosproblems.ai/problems/365](https://erdosproblems.ai/problems/365) · [erdosproblemaday.com/problem/365](https://erdosproblemaday.com/problem/365) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/365.lean)

### <a id="problem-366"></a>Problem #366

- **Tier:** `Tier B (Targeted Structural / Computational)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos366.erdos_366`
- **Statuses:** Ledger `open` · `teorth` `verifiable` · `erdosproblems.ai` `open` · EPAD submissions: `4`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/366.lean` · **OEIS:** A060355
- **Subtopics:** Number theory, Powerful numbers, powerful · **Obstruction class:** `Multiplicative & Covering-System Structure`
- **Statement:** Asks whether some integer divisible by the square of each of its prime factors is followed by one divisible by the cube of each of its prime factors. Erdős and Graham's companion question, with the cube first, is answered by 12167, 12168.
- **Why hard:** Verifiable Diophantine search asking for a 2-full n with n + 1 3-full (the reverse order 3-full then 2-full is solved by 12167, 12168); Pell-equation parameterizations of x^2 y^3 + 1 = z^3 w^4... produce sparse elliptic/hyperelliptic curves with huge minimal solutions.
- **Technical lever:** Bounded computational, algebraic, or structural sub-problem lever (see strategy_forward).
- **Strategy forward:** Search systematically via parametrized Thue/Pell curves a^2 b^3 + 1 = c^3 d^4 (fixing small b, d, e and computing integral points on elliptic curves E: Y^2 = X^3 - D via Sage/PARI/MAGMA on compute nodes) for an explicit verifiable witness.
- **Links:** [erdosproblems.com/366](https://www.erdosproblems.com/366) · [erdosledger.com/problems/366](https://erdosledger.com/problems/366) · [erdosproblems.ai/problems/366](https://erdosproblems.ai/problems/366) · [erdosproblemaday.com/problem/366](https://erdosproblemaday.com/problem/366) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/366.lean)

### <a id="problem-376"></a>Problem #376

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos376.erdos_376`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `4`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/376.lean` · **OEIS:** A030979
- **Subtopics:** Number theory, Binomial coefficients, Base representations · **Obstruction class:** `Multiplicative & Covering-System Structure`
- **Statement:** Asks whether there are infinitely many $n$ such that $\binom{2n}{n}$ is coprime to $105$.
- **Why hard:** Asking for infinitely many n with gcd(C(2n, n), 105) = 1 is equivalent via Kummer's theorem to infinitely many n having all digits in {0, 1} in base 3, {0, 1, 2} in base 5, and {0, 1, 2, 3} in base 7 simultaneously — a Furstenberg-style multi-base digit independence problem.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Explore whether automatic-sequence / Mahler / exponential-sum bounds in bases 3, 5, 7 can control simultaneous digit restrictions, or compute deep empirical counts (OEIS A030979) to test heuristic density.
- **Links:** [erdosproblems.com/376](https://www.erdosproblems.com/376) · [erdosledger.com/problems/376](https://erdosledger.com/problems/376) · [erdosproblems.ai/problems/376](https://erdosproblems.ai/problems/376) · [erdosproblemaday.com/problem/376](https://erdosproblemaday.com/problem/376) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/376.lean)

### <a id="problem-377"></a>Problem #377

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos377.erdos_377`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `3`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/377.lean` · **OEIS:** None
- **Subtopics:** Number theory, Binomial coefficients · **Obstruction class:** `Multiplicative & Covering-System Structure`
- **Statement:** Asks whether the sum of $1/p$ over the primes $p\le n$ that do not divide $\binom{2n}{n}$ is bounded by an absolute constant.
- **Why hard:** Proving ∑_{p<=n, p ∤ C(2n,n)} 1/p <= C uniformly in n requires showing that for every n, primes p <= n for which doubling n in base p has no carries cannot accumulate unbounded reciprocal weight (average is known <= γ_0 ≈ 0.7..., worst-case n is open).
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Use Kummer's carry criterion to test adversarial n constructed by CRT over small primes (maximizing carry-free base-p digits) to check whether worst-case sums stay bounded or can be driven slowly to ∞ (disproof).
- **Links:** [erdosproblems.com/377](https://www.erdosproblems.com/377) · [erdosledger.com/problems/377](https://erdosledger.com/problems/377) · [erdosproblems.ai/problems/377](https://erdosproblems.ai/problems/377) · [erdosproblemaday.com/problem/377](https://erdosproblemaday.com/problem/377) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/377.lean)

### <a id="problem-386"></a>Problem #386

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos386.erdos_386`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `4`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/386.lean` · **OEIS:** A280992
- **Subtopics:** Number theory, Binomial coefficients · **Obstruction class:** `Multiplicative & Covering-System Structure`
- **Statement:** Asks whether $\binom{n}{k}$ with $2\le k\le n-2$ can be a product of consecutive primes infinitely often, as $\binom{21}{2}=2\cdot3\cdot5\cdot7$ is.
- **Why hard:** Deciding whether C(n, k) (2 <= k <= n - 2) can equal a product of consecutive primes infinitely often requires controlling squarefree consecutive-prime factorizations of binomial coefficients (for k = 2 this is n(n-1)/2 = p_a...p_b, already linked to smooth consecutive integers and prime gaps).
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Focus on k = 2, 3, 4 separately: search computationally for large solutions and check whether Sylvester–Schur / Baker linear forms bound k >= 3 while k = 2 reduces to a Pell/primorial Diophantine equation.
- **Links:** [erdosproblems.com/386](https://www.erdosproblems.com/386) · [erdosledger.com/problems/386](https://erdosledger.com/problems/386) · [erdosproblems.ai/problems/386](https://erdosproblems.ai/problems/386) · [erdosproblemaday.com/problem/386](https://erdosproblemaday.com/problem/386) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/386.lean)

### <a id="problem-388"></a>Problem #388

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos388.erdos_388`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `4`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/388.lean` · **OEIS:** None
- **Subtopics:** Number theory · **Obstruction class:** `Multiplicative & Covering-System Structure`
- **Statement:** Asks whether two disjoint blocks of more than three consecutive integers can have equal products only finitely often, and whether all such cases can be classified.
- **Why hard:** Classifying equal products of two disjoint blocks of >= 4 consecutive integers (generalizing the Erdős–Selfridge theorem) is a high-degree superelliptic/Thue Diophantine problem; finiteness is proved for fixed (k_1, k_2) in many cases, but uniform finiteness across all k_1, k_2 > 3 remains open.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Attack fixed small pairs (k_1, k_2) (like (4, 5), (4, 6), (5, 6)) via Baker's method + Runge's method + prime-divisor gaps in Lean/Sage, and scan for any sporadic large solutions.
- **Links:** [erdosproblems.com/388](https://www.erdosproblems.com/388) · [erdosledger.com/problems/388](https://erdosledger.com/problems/388) · [erdosproblems.ai/problems/388](https://erdosproblems.ai/problems/388) · [erdosproblemaday.com/problem/388](https://erdosproblemaday.com/problem/388) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/388.lean)

### <a id="problem-400"></a>Problem #400

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos400.erdos_400.parts.i / Erdos400.erdos_400.parts.ii`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `8`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/400.lean` · **OEIS:** A400979, A400980, A400981, A400982
- **Subtopics:** Number theory, Factorials · **Obstruction class:** `Multiplicative & Covering-System Structure`
- **Statement:** Asks, for each $k\ge2$, whether $\sum_{n\le x}g_k(n)\sim c_kx\log x$ and whether $g_k(n)=c_k\log x+o(\log x)$ for almost all $n<x$, where $g_k(n)$ is the largest value of $a_1+\cdots+a_k-n$ with $a_1!\cdots a_k!\mid n!$.
- **Why hard:** Determining the asymptotic mean and normal order of g_k(n) = max(a_1+...+a_k - n : a_1!...a_k! | n!) requires sharp control over the minimal prime-power loss in Legendre's formula v_p(n!) across all primes p <= n simultaneously, where smooth-vs-rough fluctuations of n interfere.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Compute exact g_k(n) for small k = 2, 3 up to large n to estimate c_k, and test whether Erdős–Graham's lower/upper bounds on Legendre carry defects can be sharpened via Turán–Kubilius variance bounds.
- **Links:** [erdosproblems.com/400](https://www.erdosproblems.com/400) · [erdosledger.com/problems/400](https://erdosledger.com/problems/400) · [erdosproblems.ai/problems/400](https://erdosproblems.ai/problems/400) · [erdosproblemaday.com/problem/400](https://erdosproblemaday.com/problem/400) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/400.lean)

### <a id="problem-404"></a>Problem #404

- **Tier:** `Tier A (High AI/Hybrid Tractability)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos404.erdos_404.parts.i / parts.iii`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `3`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/404.lean` · **OEIS:** None
- **Subtopics:** Number theory, Factorials · **Obstruction class:** `Characterization / Answer-Slot Ambiguity`
- **Statement:** Asks for which $a\ge1$ and primes $p$ the exponents $k$ with $p^k\mid a_1!+\cdots+a_n!$ for some $a=a_1<\cdots<a_n$ are bounded, and how the largest such $k$ behaves.
- **Why hard:** Part (iii) asks for a single prime p and strictly increasing sequence u with v_p(sum_{i<=n} u_i!) -> infinity (convergence to 0 in Z_p), while Part (i) characterizes (a, p) with bounded p-adic valuation of finite factorial sums; only 3 tracker submissions exist and both directions are concrete.
- **Technical lever:** p-adic valuation lifting tree over factorial shells {(pm)!, ..., (pm+p-1)!} for small primes p = 2, 3, 5, 7 with low crowding (3 tracker submissions).
- **Strategy forward:** Run a p-adic backtracking/lifting tree search for p = 2, 3, 5, 7: test whether choosing subsets from each valuation shell {(pm)!, ..., (pm+p-1)!} survives valuation jumps at m = p^r to build an explicit recursive witness for Part (iii) (or proves a carry-jump termination invariant for Part (i)).
- **Links:** [erdosproblems.com/404](https://www.erdosproblems.com/404) · [erdosledger.com/problems/404](https://erdosledger.com/problems/404) · [erdosproblems.ai/problems/404](https://erdosproblems.ai/problems/404) · [erdosproblemaday.com/problem/404](https://erdosproblemaday.com/problem/404) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/404.lean)

### <a id="problem-406"></a>Problem #406

- **Tier:** `Tier D (Landmark Wall)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos406.erdos_406`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `17`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/406.lean` · **OEIS:** None
- **Subtopics:** Number theory, Base representations · **Obstruction class:** `Diophantine Approximation & Irrationality Barrier`
- **Statement:** Asks whether only finitely many powers of $2$ use only the digits $0$ and $1$ in base $3$.
- **Why hard:** Erdős's base-3 digits of 2^n conjecture (only finitely many 2^n have ternary digits in {0, 1}, conjectured only n = 0, 2, 8) is a famous Diophantine/ergodic wall closely related to Furstenberg's ×2, ×3 conjecture; Lagarias/Dimitrov/Baker methods cannot rule out sporadic large n.
- **Technical lever:** Landmark barrier; restricted to conditional theorems, finite ranges, or sub-regimes.
- **Strategy forward:** Treat as a ×2, ×3-tier landmark; restrict work to improving upper bounds on the counting function #{n <= X : 2^n ternary in {0,1}} or verifying deeper finite prefixes.
- **Links:** [erdosproblems.com/406](https://www.erdosproblems.com/406) · [erdosledger.com/problems/406](https://erdosledger.com/problems/406) · [erdosproblems.ai/problems/406](https://erdosproblems.ai/problems/406) · [erdosproblemaday.com/problem/406](https://erdosproblemaday.com/problem/406) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/406.lean)

### <a id="problem-408"></a>Problem #408

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `main-claimed` · **Target clause:** `Erdos408.erdos_408.parts.i / Erdos408.erdos_408.parts.ii (both marked solved upstream)`
- **Statuses:** Ledger `partial` · `teorth` `open (Lean)` · `erdosproblems.ai` `solved` · EPAD submissions: `2`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/408.lean` · **OEIS:** A049108
- **Subtopics:** Number theory, Iterated functions · **Obstruction class:** `Arithmetic Dynamics & Unbounded Orbit Barrier`
- **Statement:** Asks whether the number of iterations of Euler's totient needed to reach 1, divided by $\log n$, has a distribution function or is almost always constant.
- **Why hard:** Determining whether the totient-iteration depth f(n)/log n has a distribution function or is almost always constant saw major Dec 2026 Lean progress (plasma-ai/erdos, marked solved on erdosproblems.ai), while the sharpest prime-factor behavior of phi_k(n) at k = log log n remains subtle.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Audit the plasma-ai/erdos Lean solution on erdosproblems.ai/Palomar to isolate what remains unproved in `408.lean` (distribution function vs largest prime factor at k = log log n) before starting any work.
- **Alert (⚠️):** Cross-tracker alert (verified 2026-12-30): erdosproblems.ai (https://erdosproblems.ai/problems/408) marks 'solved/proved' and teorth marks 'open (Lean)'; Erdos Ledger keeps 'partial' for remaining subquestions.
- **Links:** [erdosproblems.com/408](https://www.erdosproblems.com/408) · [erdosledger.com/problems/408](https://erdosledger.com/problems/408) · [erdosproblems.ai/problems/408](https://erdosproblems.ai/problems/408) · [erdosproblemaday.com/problem/408](https://erdosproblemaday.com/problem/408) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/408.lean)

### <a id="problem-409"></a>Problem #409

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos409.erdos_409.parts.i / Erdos409.erdos_409.parts.i.isTheta / Erdos409.erdos_409.parts.i.isBigO (+3 more open declarations)`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `4`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/409.lean` · **OEIS:** A039651, A229487
- **Subtopics:** Number theory, Iterated functions · **Obstruction class:** `Arithmetic Dynamics & Unbounded Orbit Barrier`
- **Statement:** Asks how many iterations of $n\mapsto\phi(n)+1$ are needed to reach a prime, and how often a given prime is reached.
- **Why hard:** Iterating n -> phi(n) + 1 until hitting a prime blends multiplicative structure of phi(n) with additive shift +1, erasing factorization memory at every step; even proving infinitely many n reach the same prime p (e.g., p = 7 or 13) requires inverting phi(n) + 1 iteratively.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Test whether backward trees of n -> phi(n) + 1 from specific primes p = 2, 3, 5, 7, ... admit an explicit infinite branch (e.g., via primes of the form 2^a 3^b + 1 or smooth totient preimages) to settle the 'infinitely many n reach one prime' clause.
- **Links:** [erdosproblems.com/409](https://www.erdosproblems.com/409) · [erdosledger.com/problems/409](https://erdosledger.com/problems/409) · [erdosproblems.ai/problems/409](https://erdosproblems.ai/problems/409) · [erdosproblemaday.com/problem/409](https://erdosproblemaday.com/problem/409) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/409.lean)

### <a id="problem-410"></a>Problem #410

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos410.erdos_410`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `2`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/410.lean` · **OEIS:** A007497
- **Subtopics:** Number theory, Iterated functions · **Obstruction class:** `Arithmetic Dynamics & Unbounded Orbit Barrier`
- **Statement:** Asks whether $\sigma_k(n)^{1/k}\to\infty$ as $k\to\infty$ for every $n\ge2$, where $\sigma_k$ is the $k$-th iterate of the sum-of-divisors function.
- **Why hard:** Proving sigma_k(n)^{1/k} -> ∞ for iterated divisor sums requires ruling out orbits that repeatedly land on primes or numbers with very small sigma(m)/m = 1 + 1/m + ...; even showing sigma_k(n) grows super-exponentially hits the multiplicative-to-additive feedback wall.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Explore whether low-divisor-sum bottlenecks (sigma(m)/m < C) force arithmetic constraints on m and sigma(m) that cannot persist for many steps (e.g., 2-adic valuation growth of sigma(m) for odd vs even m).
- **Links:** [erdosproblems.com/410](https://www.erdosproblems.com/410) · [erdosledger.com/problems/410](https://erdosledger.com/problems/410) · [erdosproblems.ai/problems/410](https://erdosproblems.ai/problems/410) · [erdosproblemaday.com/problem/410](https://erdosproblemaday.com/problem/410) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/410.lean)

### <a id="problem-411"></a>Problem #411

- **Tier:** `Tier B (Targeted Structural / Computational)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos411.erdos_411`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `4`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/411.lean` · **OEIS:** A383044
- **Subtopics:** Number theory, Iterated functions · **Obstruction class:** `Characterization / Answer-Slot Ambiguity`
- **Statement:** Asks for which $n$ and $r$ the iterates $g_k$ of $g(n)=n+\phi(n)$ satisfy $g_{k+r}(n)=2g_k(n)$ for all large $k$.
- **Why hard:** Classifying all (n, r) such that iterates of g(n) = n + phi(n) satisfy g_{k+r}(n) = 2 g_k(n) for all large k is a clean arithmetic-dynamics characterization problem; known solutions arise from smooth 2^a 3^b orbit attractors (e.g., powers of 2 with r = 2).
- **Technical lever:** Bounded computational, algebraic, or structural sub-problem lever (see strategy_forward).
- **Strategy forward:** Compute orbits of g(n) = n + phi(n) for n <= 10^6 to catalog all periodic-doubling attractors, analyze the 2-adic and 3-adic valuation dynamics of n + phi(n), and test whether a finite algebraic characterization closes the FormalConjectures answer slot in Lean.
- **Links:** [erdosproblems.com/411](https://www.erdosproblems.com/411) · [erdosledger.com/problems/411](https://erdosledger.com/problems/411) · [erdosproblems.ai/problems/411](https://erdosproblems.ai/problems/411) · [erdosproblemaday.com/problem/411](https://erdosproblemaday.com/problem/411) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/411.lean)

### <a id="problem-412"></a>Problem #412

- **Tier:** `Tier D (Landmark Wall)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos412.erdos_412`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `3`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/412.lean` · **OEIS:** A007497, A051572
- **Subtopics:** Number theory, Iterated functions · **Obstruction class:** `Arithmetic Dynamics & Unbounded Orbit Barrier`
- **Statement:** Asks whether, for all $m,n\ge2$, the iterated sum-of-divisors sequences starting at $m$ and at $n$ eventually share a value.
- **Why hard:** Whether any two orbits of iterated sum-of-divisors sigma_k(m) and sigma_j(n) eventually coalesce is an unbounded arithmetic-dynamics convergence conjecture (like Collatz/aliquot sequences), with no known invariant forcing orbit intersections.
- **Technical lever:** Landmark barrier; restricted to conditional theorems, finite ranges, or sub-regimes.
- **Strategy forward:** Treat as an aliquot/Collatz-class dynamics wall; limit work to computational coalescence verification or ruling out disjoint periodic/invariant residue classes.
- **Links:** [erdosproblems.com/412](https://www.erdosproblems.com/412) · [erdosledger.com/problems/412](https://erdosledger.com/problems/412) · [erdosproblems.ai/problems/412](https://erdosproblems.ai/problems/412) · [erdosproblemaday.com/problem/412](https://erdosproblemaday.com/problem/412) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/412.lean)

### <a id="problem-413"></a>Problem #413

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `partial-claim` · **Target clause:** `Erdos413.erdos_413.parts.i`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `6`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/413.lean` · **OEIS:** A005236, A400430
- **Subtopics:** Number theory, Iterated functions · **Obstruction class:** `Multiplicative & Covering-System Structure`
- **Statement:** Asks whether infinitely many $n$ satisfy $m+\omega(m)\le n$ for every $m<n$, where $\omega(m)$ is the number of distinct prime factors of $m$.
- **Why hard:** Upstream FormalConjectures/ErdosProblems/413.lean marks Erdos413.erdos_413.parts.ii (existence of some epsilon > 0 with infinitely many epsilon-barriers for omega) as research solved. The open clauses are Erdos413.erdos_413.parts.i (infinitely many full barriers m + omega(m) <= n for all m < n) and variants.bigOmega (barriers for Omega), which require controlling local spikes of omega(n - k) at every distance k < n simultaneously without an epsilon slack factor.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Do not target Erdos413.erdos_413.parts.ii (already marked solved upstream); focus on closing the epsilon-to-1 barrier gap for Erdos413.erdos_413.parts.i (full omega-barriers) or Erdos413.erdos_413.variants.bigOmega via sieve bounds on consecutive smooth-factor clusters.
- **Alert (⚠️):** Partial-claim alert (verified 2026-12-30): FormalConjectures/ErdosProblems/413.lean (https://github.com/google-deepmind/formal-conjectures/blob/384a0d0e79b08027ae992a3feda8fa75c794806a/FormalConjectures/ErdosProblems/413.lean) marks erdos_413.parts.ii as research solved; remaining open upstream declaration(s): erdos_413.parts.i.
- **Links:** [erdosproblems.com/413](https://www.erdosproblems.com/413) · [erdosledger.com/problems/413](https://erdosledger.com/problems/413) · [erdosproblems.ai/problems/413](https://erdosproblems.ai/problems/413) · [erdosproblemaday.com/problem/413](https://erdosproblemaday.com/problem/413) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/413.lean)

### <a id="problem-414"></a>Problem #414

- **Tier:** `Tier D (Landmark Wall)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos414.erdos_414`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `1`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/414.lean` · **OEIS:** A064491, A401545
- **Subtopics:** Number theory, Iterated functions · **Obstruction class:** `Arithmetic Dynamics & Unbounded Orbit Barrier`
- **Statement:** Asks whether, under the map $n\mapsto n+\tau(n)$ with $\tau(n)$ the number of divisors, the iterates of any two starting integers eventually reach a common value.
- **Why hard:** Coalescence of orbits under h(n) = n + tau(n) (tau = divisor count) has heuristic coalescence probability 1 because tau(n) grows slowly like log n (giving random-walk drift collisions), yet proving two specific orbits intersect lacks any algebraic monotonicity or contraction.
- **Technical lever:** Landmark barrier; restricted to conditional theorems, finite ranges, or sub-regimes.
- **Strategy forward:** Treat as a Collatz-tier arithmetic-dynamics wall; restrict work to probabilistic heuristics or computational coalescence records.
- **Links:** [erdosproblems.com/414](https://www.erdosproblems.com/414) · [erdosledger.com/problems/414](https://erdosledger.com/problems/414) · [erdosproblems.ai/problems/414](https://erdosproblems.ai/problems/414) · [erdosproblemaday.com/problem/414](https://erdosproblemaday.com/problem/414) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/414.lean)

### <a id="problem-417"></a>Problem #417

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos417.erdos_417.parts.i / Erdos417.erdos_417.parts.ii`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `7`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/417.lean` · **OEIS:** A264810, A061070
- **Subtopics:** Number theory · **Obstruction class:** `Multiplicative & Covering-System Structure`
- **Statement:** Asks whether the ratio of the number of totient values up to $x$ to the number of distinct values $\phi(m)$ with $m\le x$ has a limit, and whether that limit exceeds 1; phase reductions conditional on an unrefereed manuscript leave convergence open, and an unrefereed non-arXiv note claims a conditional upper bound.
- **Why hard:** Comparing V(x) = #{totients <= x} to V'(x) = #{phi(m) : m <= x} (ratio lim V(x)/V'(x) > 1? A 1998 result pinned down the order of V(x) up to constants, yet the exact ratio requires controlling the distribution of phi(m)/m near small values uniformly).
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Analyze the 1998 distribution of totient multiplicities to prove liminf V(x)/V'(x) > 1 unconditionally (likely much easier than proving the exact limit exists).
- **Links:** [erdosproblems.com/417](https://www.erdosproblems.com/417) · [erdosledger.com/problems/417](https://erdosledger.com/problems/417) · [erdosproblems.ai/problems/417](https://erdosproblems.ai/problems/417) · [erdosproblemaday.com/problem/417](https://erdosproblemaday.com/problem/417) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/417.lean)

### <a id="problem-420"></a>Problem #420

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos420.erdos_420.parts.i / Erdos420.erdos_420.parts.ii / Erdos420.erdos_420.parts.iii`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `4`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/420.lean` · **OEIS:** None
- **Subtopics:** Number theory · **Obstruction class:** `Multiplicative & Covering-System Structure`
- **Statement:** Asks whether $\tau((n+\lfloor(\log n)^C\rfloor)!)/\tau(n!)$ tends to infinity for large $C$, where $\tau$ counts divisors.
- **Why hard:** Behavior of F(f, n) = tau((n + floor(f(n)))) / tau(n!) depends on the distribution of smooth numbers and prime powers in short intervals (n, n + f(n)]; for f(n) = (log n)^C, forcing F -> ∞ requires ruling out ultra-smooth/prime-sparse intervals of length (log n)^C.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Use Legendre's formula to rewrite log F(f, n) as a sum over primes p <= n + f(n) of log(1 + Δ_p / (1 + v_p(n!))), then apply Chebyshev/prime-number bounds in short intervals to attack the large-C clause first.
- **Links:** [erdosproblems.com/420](https://www.erdosproblems.com/420) · [erdosledger.com/problems/420](https://erdosledger.com/problems/420) · [erdosproblems.ai/problems/420](https://erdosproblems.ai/problems/420) · [erdosproblemaday.com/problem/420](https://erdosproblemaday.com/problem/420) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/420.lean)

### <a id="problem-422"></a>Problem #422

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos422.erdos_422`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `2`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/422.lean` · **OEIS:** A005185
- **Subtopics:** Number theory · **Obstruction class:** `Arithmetic Dynamics & Unbounded Orbit Barrier`
- **Statement:** Asks how the sequence given by $f(1)=f(2)=1$ and $f(n)=f(n-f(n-1))+f(n-f(n-2))$ behaves, and whether it misses infinitely many integers.
- **Why hard:** Hofstadter's Q-sequence f(n) = f(n - f(n-1)) + f(n - f(n-2)) is famously chaotic — it is not even proved to be well-defined for all n (i.e., that f(n-1) < n never fails), let alone whether it misses infinitely many integers.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Avoid the full Hofstadter Q-sequence (not even known to be total); guard against degenerate FC answer-slot O-bound fillers (`2^n`) which EPAD explicitly rejects.
- **Links:** [erdosproblems.com/422](https://www.erdosproblems.com/422) · [erdosledger.com/problems/422](https://erdosledger.com/problems/422) · [erdosproblems.ai/problems/422](https://erdosproblems.ai/problems/422) · [erdosproblemaday.com/problem/422](https://erdosproblemaday.com/problem/422) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/422.lean)

### <a id="problem-423"></a>Problem #423

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos423.erdos_423`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `3`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/423.lean` · **OEIS:** A005243
- **Subtopics:** Number theory · **Obstruction class:** `Arithmetic Dynamics & Unbounded Orbit Barrier`
- **Statement:** Asks for the asymptotic behaviour of the sequence with $a_1=1$, $a_2=2$ in which each later term is the least integer above the previous one that is a sum of at least two consecutive earlier terms.
- **Why hard:** The greedy sequence starting 1, 2 where each next term is the least larger sum of >= 2 consecutive earlier terms (OEIS A005243) behaves empirically like a_k ~ k log k / (something) yet lacks a structural recurrence to bound the density of representable block sums.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Compute deep prefixes to pin down the empirical asymptotic constant, and test whether elementary counting of distinct interval sums ∑_{i=u}^v a_i yields improved upper/lower growth exponents.
- **Links:** [erdosproblems.com/423](https://www.erdosproblems.com/423) · [erdosledger.com/problems/423](https://erdosledger.com/problems/423) · [erdosproblems.ai/problems/423](https://erdosproblems.ai/problems/423) · [erdosproblemaday.com/problem/423](https://erdosproblemaday.com/problem/423) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/423.lean)

### <a id="problem-425"></a>Problem #425

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos425.erdos_425.parts.i / Erdos425.erdos_425.parts.ii`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `10`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/425.lean` · **OEIS:** A400464
- **Subtopics:** Number theory, Sidon sets · **Obstruction class:** `Additive Structure & Fourier / Inverse-Theorem Barrier`
- **Statement:** Asks for an estimate of the largest subset of $\{1,\ldots,n\}$ with distinct pairwise products, and a bound for sets whose products of $r$ increasing members are distinct.
- **Why hard:** Multiplicative Sidon sets A ⊆ {1..N} (distinct pairwise products ab; known bounds give pi(N) + c_1 N^{3/4}/(log N)^{3/2} <= F(N) <= pi(N) + c_2 N^{3/4}/(log N)^{3/2}) reduce via smooth-number bipartite graphs to C_4-free Zarankiewicz extremal counts, where the exact constant c depends on delicate weightings of primes.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Attack the r-fold product bound |A| <= pi(n) + O(n^{(r+1)/(2r)}) or sharpen the upper/lower constants c_1, c_2 for r = 2 using refined C_4-free bipartite Turán bounds on prime-factorization graphs.
- **Links:** [erdosproblems.com/425](https://www.erdosproblems.com/425) · [erdosledger.com/problems/425](https://erdosledger.com/problems/425) · [erdosproblems.ai/problems/425](https://erdosproblems.ai/problems/425) · [erdosproblemaday.com/problem/425](https://erdosproblemaday.com/problem/425) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/425.lean)

### <a id="problem-432"></a>Problem #432

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos432.erdos_432`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `5`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/432.lean` · **OEIS:** None
- **Subtopics:** Number theory · **Obstruction class:** `Multiplicative & Covering-System Structure`
- **Statement:** Asks how dense $A+B$ can be for infinite sets $A,B\subseteq\mathbb{N}$ when the elements of $A+B$ are pairwise coprime.
- **Why hard:** Determining the maximal density of a pairwise-coprime sumset A + B for infinite A, B ⊆ N pits additive expansion directly against multiplicative exclusion: pairwise coprimality allows at most one multiple of each prime in A + B, restricting |A + B ∩ [1, x]| tightly relative to pi(x).
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Apply the large sieve and modular exclusion (since A + B hits 0 mod p at most once per prime p, forcing complementary residue omissions in A and B) to derive sharper upper bounds on |(A + B) ∩ [1, x]|.
- **Links:** [erdosproblems.com/432](https://www.erdosproblems.com/432) · [erdosledger.com/problems/432](https://erdosledger.com/problems/432) · [erdosproblems.ai/problems/432](https://erdosproblems.ai/problems/432) · [erdosproblemaday.com/problem/432](https://erdosproblemaday.com/problem/432) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/432.lean)

### <a id="problem-436"></a>Problem #436

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `partial-claim` · **Target clause:** `Erdos436.erdos_436.parts.iii`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `5`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/436.lean` · **OEIS:** A000445
- **Subtopics:** Number theory · **Obstruction class:** `Multiplicative & Covering-System Structure`
- **Statement:** Asks whether $\Lambda(k,2)$ is finite for all $k$ and $\Lambda(k,3)$ for all odd $k$, and how large they are, where $\Lambda(k,m)$ is the limsup over primes $p$ of the least start of $m$ consecutive $k$th power residues modulo $p$.
- **Why hard:** Upstream FormalConjectures/ErdosProblems/436.lean marks both finiteness clauses as research solved — parts.i (Lambda(k, 2) < infinity for all k >= 2, PALOMAR-2026-12-15-000015) and parts.ii (Lambda(k, 3) < infinity for all odd k >= 3, PALOMAR-2026-12-21-000112) — along with exact values through Lambda(7, 2) = 1649375 and Lambda(3, 3) = 23532, plus Lambda(k, 3) = infinity for even k and Lambda(k, l) = infinity for l >= 4. Only Erdos436.erdos_436.parts.iii — determining the asymptotic growth rate of Lambda(k, 2) and odd-k Lambda(k, 3) as functions of k — remains open.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Do not re-prove finiteness (parts.i, parts.ii) or exact Lambda(3, 3) = 23532 (all solved upstream); target Erdos436.erdos_436.parts.iii by tightening quantitative upper and lower growth bounds on Lambda(k, 2) and odd-k Lambda(k, 3) as functions of k using explicit character-sum / Weil estimates.
- **Alert (⚠️):** Partial-claim alert (verified 2026-12-30): FormalConjectures/ErdosProblems/436.lean (https://github.com/google-deepmind/formal-conjectures/blob/384a0d0e79b08027ae992a3feda8fa75c794806a/FormalConjectures/ErdosProblems/436.lean) marks erdos_436.parts.i, erdos_436.parts.ii as research solved; upstream formal_proof: https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-15-000015, https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-21-000112; remaining open upstream declaration(s): erdos_436.parts.iii.
- **Links:** [erdosproblems.com/436](https://www.erdosproblems.com/436) · [erdosledger.com/problems/436](https://erdosledger.com/problems/436) · [erdosproblems.ai/problems/436](https://erdosproblems.ai/problems/436) · [erdosproblemaday.com/problem/436](https://erdosproblemaday.com/problem/436) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/436.lean)

### <a id="problem-452"></a>Problem #452

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos452.erdos_452`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `7`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/452.lean` · **OEIS:** A400378
- **Subtopics:** Number theory · **Obstruction class:** `Multiplicative & Covering-System Structure`
- **Statement:** Asks for the size of the largest interval $I\subseteq[x,2x]$ on which every $n$ has more than $\log\log n$ distinct prime factors.
- **Why hard:** Finding the longest interval I ⊆ [x, 2x] where every integer has omega(n) > log log n (CRT constructions yield length >= (log x)^c) pits simultaneous prime-factor loading against the normal-order mean log log n (where 50% of integers fall below the mean).
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Combine CRT prime-loading blocks with Erdős–Kac / Selberg–Delange large-deviation upper bounds on consecutive integers having excess prime factors to narrow the exponent of log x.
- **Links:** [erdosproblems.com/452](https://www.erdosproblems.com/452) · [erdosledger.com/problems/452](https://erdosledger.com/problems/452) · [erdosproblems.ai/problems/452](https://erdosproblems.ai/problems/452) · [erdosproblemaday.com/problem/452](https://erdosproblemaday.com/problem/452) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/452.lean)

### <a id="problem-460"></a>Problem #460

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos460.erdos_460.parts.i / Erdos460.erdos_460.parts.ii / Erdos460.erdos_460.parts.iii`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `5`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/460.lean` · **OEIS:** None
- **Subtopics:** Number theory · **Obstruction class:** `Multiplicative & Covering-System Structure`
- **Statement:** Asks whether $\sum_{0<a_i<n}1/a_i\to\infty$ for the greedy sequence with $a_0=0$, $a_1=1$ and each $a_k$ the least integer above $a_{k-1}$ with $n-a_k$ coprime to every earlier $n-a_i$, and the same for two complementary parts of the sum.
- **Why hard:** For the greedy coprime-shift sequence a_0=0, a_1=1, gcd(n - a_k, n - a_i) = 1, proving ∑_{0<a_i<n} 1/a_i -> ∞ (and analyzing the smooth-vs-rough split) is difficult because the greedy selection depends globally on the factorization of n and all preceding shifts n - a_i.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Run empirical/structural analysis across smooth, primorial, and prime values of n to identify which n minimize ∑ 1/a_i, and test whether elementary prime-covering lower bounds force divergence as n -> ∞.
- **Links:** [erdosproblems.com/460](https://www.erdosproblems.com/460) · [erdosledger.com/problems/460](https://erdosledger.com/problems/460) · [erdosproblems.ai/problems/460](https://erdosproblems.ai/problems/460) · [erdosproblemaday.com/problem/460](https://erdosproblemaday.com/problem/460) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/460.lean)

### <a id="problem-468"></a>Problem #468

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos468.erdos_468.parts.i / Erdos468.erdos_468.parts.ii / Erdos468.erdos_468.parts.iii`
- **Statuses:** Ledger `partial` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `5`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/468.lean` · **OEIS:** A167485, A387502, A387503
- **Subtopics:** Number theory, Divisors · **Obstruction class:** `Multiplicative & Covering-System Structure`
- **Statement:** Concerns the set $D_n$ of partial sums $d_1,d_1+d_2,\ldots$ of the divisors $1<d_1<d_2<\cdots$ of $n$. It asks how many elements of $D_n$ lie in no earlier $D_m$, and whether the least $n$ with $N\in D_n$ is $o(N)$.
- **Why hard:** Analyzing partial divisor sums D_n = {d_1, d_1+d_2, ...} (where 1 < d_1 < ... are divisors of n) and whether the minimal n with N ∈ D_n satisfies f(N) = o(N) mixes additive subset sums with multiplicative divisor spacings.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Attack the 'almost all N' clause first by showing multiples of small smooth cores generate a dense set of partial divisor sums via elementary parity/congruence constructions, verified computationally for small N.
- **Links:** [erdosproblems.com/468](https://www.erdosproblems.com/468) · [erdosledger.com/problems/468](https://erdosledger.com/problems/468) · [erdosproblems.ai/problems/468](https://erdosproblems.ai/problems/468) · [erdosproblemaday.com/problem/468](https://erdosproblemaday.com/problem/468) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/468.lean)

### <a id="problem-470"></a>Problem #470

- **Tier:** `Tier B (Targeted Structural / Computational)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos470.erdos_470.parts.i / Erdos470.erdos_470.parts.ii`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `8`
- **Prize:** $10 · **Formalized:** `FormalConjectures/ErdosProblems/470.lean` · **OEIS:** A006037, A002975
- **Subtopics:** Number theory, Divisors · **Obstruction class:** `Multiplicative & Covering-System Structure`
- **Statement:** Asks whether there are odd weird numbers and infinitely many primitive ones, where $n$ is weird if $\sigma(n)\ge2n$ but $n$ is not a sum of distinct proper divisors of $n$, and primitive if no proper divisor of $n$ is weird.
- **Why hard:** Odd weird numbers (odd n with sigma(n) >= 2n and not a sum of proper divisors) and infinitude of primitive weird numbers remain open; a 2015 result proves infinitely many primitive weird numbers conditionally on prime-gap bounds, while odd weird numbers are ruled out below 10^{21} (and for <= 5 prime factors).
- **Technical lever:** Bounded computational, algebraic, or structural sub-problem lever (see strategy_forward).
- **Strategy forward:** Dual-track: (1) construct an unconditional infinite family of primitive weird numbers by replacing the 2015 prime-in-interval assumption with explicit rough/semiprime multipliers; (2) extend modular/abundance-ratio pruning for odd weird numbers.
- **Links:** [erdosproblems.com/470](https://www.erdosproblems.com/470) · [erdosledger.com/problems/470](https://erdosledger.com/problems/470) · [erdosproblems.ai/problems/470](https://erdosproblems.ai/problems/470) · [erdosproblemaday.com/problem/470](https://erdosproblemaday.com/problem/470) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/470.lean)

### <a id="problem-478"></a>Problem #478

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos478.erdos_478`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `3`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/478.lean` · **OEIS:** A210184
- **Subtopics:** Number theory, Factorials · **Obstruction class:** `Multiplicative & Covering-System Structure`
- **Statement:** Asks whether, for a prime $p$, the set $A_p$ of residues $k!\bmod p$ with $1\le k<p$ has $|A_p|\sim(1-1/e)p$.
- **Why hard:** Proving |{k! mod p : 1 <= k < p}| ~ (1 - 1/e) p asserts that factorials modulo p behave like independent uniform random residues; current exponential-sum and multiplicative-energy bounds only reach |A_p| >> p^{1/2} (and barely above √p), far from linear density.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Treat the full (1 - 1/e)p asymptotic as a pseudorandomness frontier; focus on pushing the lower exponent above 1/2 (currently ~0.5+ε via multiplicative-energy bounds on factorials).
- **Links:** [erdosproblems.com/478](https://www.erdosproblems.com/478) · [erdosledger.com/problems/478](https://erdosledger.com/problems/478) · [erdosproblems.ai/problems/478](https://erdosproblems.ai/problems/478) · [erdosproblemaday.com/problem/478](https://erdosproblemaday.com/problem/478) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/478.lean)

### <a id="problem-479"></a>Problem #479

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos479.erdos_479`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `3`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/479.lean` · **OEIS:** A036236, A015919, A050259, A015921, A006521, A006517, A015940
- **Subtopics:** Number theory · **Obstruction class:** `Multiplicative & Covering-System Structure`
- **Statement:** Asks whether, for every $k\neq1$, there are infinitely many $n$ with $2^n\equiv k\pmod n$.
- **Why hard:** Showing 2^n ≡ k mod n has infinitely many solutions for every k != 1 (known for k = 0, 2, ... and various residue classes; Graham's problem) requires constructing composite n = p_1...p_r with coordinated multiplicative orders ord_{p_i}(2) | (n - c) simultaneously.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Extend Pomerance/Müller's prime-chain constructions (building n = p q or n = m p where p | 2^m - k) to cover broader infinite families of k, and test stubborn small k (like k = 3, 5, 7) computationally.
- **Links:** [erdosproblems.com/479](https://www.erdosproblems.com/479) · [erdosledger.com/problems/479](https://erdosledger.com/problems/479) · [erdosproblems.ai/problems/479](https://erdosproblems.ai/problems/479) · [erdosproblemaday.com/problem/479](https://erdosproblemaday.com/problem/479) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/479.lean)

### <a id="problem-536"></a>Problem #536

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `main-claimed` · **Target clause:** `Erdos536.erdos_536`
- **Statuses:** Ledger `partial` · `teorth` `open` · `erdosproblems.ai` `solved` · EPAD submissions: `2`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/536.lean` · **OEIS:** A401118
- **Subtopics:** Number theory · **Obstruction class:** `Multiplicative & Covering-System Structure`
- **Statement:** Asks for estimates of $f(N)$, the size of the largest $A\subseteq\{1,\ldots,N\}$ with no distinct $a,b,c$ such that $\mathrm{lcm}(a,b)=\mathrm{lcm}(b,c)=\mathrm{lcm}(a,c)$, and in particular whether $f(N)=o(N)$.
- **Why hard:** Proving f(N) = o(N) for subsets A ⊆ {1..N} avoiding distinct a, b, c with lcm(a, b) = lcm(b, c) = lcm(a, c) was settled (erdosproblems.ai marks solved/proved via Ruzsa–Szemerédi / multiplicative-triangle removal), while the sharp asymptotic order of f(N) remains open.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Audit the solved f(N) = o(N) proof first; focus any new work solely on tightening the quantitative upper/lower bounds on f(N)/N (comparing Behrend-type constructions against Kelley–Meka-style removal bounds).
- **Alert (⚠️):** Cross-tracker alert (verified 2026-12-30): erdosproblems.ai (https://erdosproblems.ai/problems/536) marks 'solved/proved' for f(N) = o(N); Erdos Ledger keeps 'partial' because the sharp order of f(N) remains open.
- **Links:** [erdosproblems.com/536](https://www.erdosproblems.com/536) · [erdosledger.com/problems/536](https://erdosledger.com/problems/536) · [erdosproblems.ai/problems/536](https://erdosproblems.ai/problems/536) · [erdosproblemaday.com/problem/536](https://erdosproblemaday.com/problem/536) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/536.lean)

### <a id="problem-539"></a>Problem #539

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos539.erdos_539`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `8`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/539.lean` · **OEIS:** None
- **Subtopics:** Additive combinatorics, Number theory · **Obstruction class:** `Multiplicative & Covering-System Structure`
- **Statement:** Asks for estimates of $h(n)$, the least size of $\{a/\gcd(a,b):a,b\in A\}$ over all sets $A\subseteq\mathbb{N}$ of size $n$.
- **Why hard:** Estimating the minimum size h(n) of {a / gcd(a, b) : a, b ∈ A} over n-element sets A ⊆ N (known literature bounds give n^{1/2} << h(n) << n^{1 - c} with subsequent exponent refinements) ties directly into multiplicative-energy / divisor-graph structure.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Use prime-exponent vector embeddings (a/gcd(a,b) corresponds to positive coordinate differences (v_a - v_b)_+ in Z_{>=0}^d) to run SAT/LP optimization on small-dimension exponent sets and tighten the exponent between 1/2 and 1.
- **Links:** [erdosproblems.com/539](https://www.erdosproblems.com/539) · [erdosledger.com/problems/539](https://erdosledger.com/problems/539) · [erdosproblems.ai/problems/539](https://erdosproblems.ai/problems/539) · [erdosproblemaday.com/problem/539](https://erdosproblemaday.com/problem/539) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/539.lean)

### <a id="problem-635"></a>Problem #635

- **Tier:** `Tier B (Targeted Structural / Computational)` · **Claim state:** `partial-claim` · **Target clause:** `Erdos635.erdos_635.parts.i`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `10`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/635.lean` · **OEIS:** A403639
- **Subtopics:** Number theory · **Obstruction class:** `Multiplicative & Covering-System Structure`
- **Statement:** Asks how large a set $A\subseteq\{1,\ldots,N\}$ can be if $b-a\nmid b$ for all $a,b\in A$ with $b-a\ge t$.
- **Why hard:** Upstream FormalConjectures/ErdosProblems/635.lean marks Erdos635.erdos_635.parts.ii (|A| <= (1/2 + o_t(1))N for every fixed t >= 1) as research solved (PALOMAR-2026-12-21-000081), along with t = 1 (floor((N+1)/2)) and the t = 2 lower bound N/2 + c log N. Only Erdos635.erdos_635.parts.i — determining the exact extremal function maxCard t N for t >= 2 — remains open, pitting fine residue-class packing against forbidden divisor differences b - a >= t.
- **Technical lever:** Bounded computational, algebraic, or structural sub-problem lever (see strategy_forward).
- **Strategy forward:** Do not re-prove the asymptotic upper bound parts.ii (already registered in PALOMAR-2026-12-21-000081); target Erdos635.erdos_635.parts.i by computing exact maxCard t N via ILP/SAT for t = 2, 3, 4 and N <= 200 to determine whether a matching logarithmic upper bound holds and sharpen the second-order term beyond the known t = 2 lower bound N/2 + c log N.
- **Alert (⚠️):** Partial-claim alert (verified 2026-12-30): FormalConjectures/ErdosProblems/635.lean (https://github.com/google-deepmind/formal-conjectures/blob/384a0d0e79b08027ae992a3feda8fa75c794806a/FormalConjectures/ErdosProblems/635.lean) marks erdos_635.parts.ii as research solved; upstream formal_proof: https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-21-000081&version=1; remaining open upstream declaration(s): erdos_635.parts.i.
- **Links:** [erdosproblems.com/635](https://www.erdosproblems.com/635) · [erdosledger.com/problems/635](https://erdosledger.com/problems/635) · [erdosproblems.ai/problems/635](https://erdosproblems.ai/problems/635) · [erdosproblemaday.com/problem/635](https://erdosproblemaday.com/problem/635) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/635.lean)

### <a id="problem-647"></a>Problem #647

- **Tier:** `Tier B (Targeted Structural / Computational)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos647.erdos_647`
- **Statuses:** Ledger `open` · `teorth` `verifiable` · `erdosproblems.ai` `open` · EPAD submissions: `9`
- **Prize:** £25 · **Formalized:** `FormalConjectures/ErdosProblems/647.lean` · **OEIS:** A062249, A087280, A400986
- **Subtopics:** Number theory · **Obstruction class:** `Finite Verification & Threshold-Collapse Gap`
- **Statement:** Asks whether some $n>24$ satisfies $m+\tau(m)\le n+2$ for every $m<n$, where $\tau(m)$ is the number of divisors of $m$.
- **Why hard:** Verifiable existential problem (25 GBP prize) asking whether any n > 24 satisfies max_{m<n} (m + tau(m)) <= n + 2. Although cheap to test for individual n, the conjecture predicts no witness n > 24 exists, and proving non-existence requires ruling out arbitrarily large divisor-poor gaps below n.
- **Technical lever:** Bounded computational, algebraic, or structural sub-problem lever (see strategy_forward).
- **Strategy forward:** Dual-track: (1) extend fast segmented-sieve verification far past known bounds to hunt for a witness (any hit settles the problem in 10 lines of Lean); (2) test whether elementary multiples-of-12 / smooth-number spacing guarantees an m in [n - k, n) with tau(m) > k + 2 for all n > 24.
- **Links:** [erdosproblems.com/647](https://www.erdosproblems.com/647) · [erdosledger.com/problems/647](https://erdosledger.com/problems/647) · [erdosproblems.ai/problems/647](https://erdosproblems.ai/problems/647) · [erdosproblemaday.com/problem/647](https://erdosproblemaday.com/problem/647) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/647.lean)

### <a id="problem-675"></a>Problem #675

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `partial-claim` · **Target clause:** `Erdos675.erdos_675.parts.i / Erdos675.erdos_675.parts.ii`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `6`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/675.lean` · **OEIS:** A401757
- **Subtopics:** Number theory · **Obstruction class:** `Multiplicative & Covering-System Structure`
- **Statement:** Asks which sets of integers, such as the sums of two squares, have the translation property: for every $n$, some shift $t_n\ge1$ leaves membership of each $a\le n$ unchanged.
- **Why hard:** Upstream FormalConjectures/ErdosProblems/675.lean marks Erdos675.erdos_675.parts.iii (squarefree minimal shift growth t_n > exp(n^c), proved for all 0 < c < 25/72 in 2026) as research solved. The remaining open clauses are Erdos675.erdos_675.parts.i (whether sums of two squares have the translation property) and Erdos675.erdos_675.parts.ii (whether some prime partition P union Q with >> x/log x primes in each gives a P-smooth set with the translation property), both coupled to Bateman-Horn / prime-tuple constellations.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Do not target Erdos675.erdos_675.parts.iii (already marked solved upstream); attack Erdos675.erdos_675.parts.ii (constructing or obstructing a positive-density prime partition P/Q whose P-smooth numbers have the translation property) or Erdos675.erdos_675.parts.i via CRT/sieve constraints on primes p == 3 (mod 4) dividing every n-shift.
- **Alert (⚠️):** Partial-claim alert (verified 2026-12-30): FormalConjectures/ErdosProblems/675.lean (https://github.com/google-deepmind/formal-conjectures/blob/384a0d0e79b08027ae992a3feda8fa75c794806a/FormalConjectures/ErdosProblems/675.lean) marks erdos_675.parts.iii as research solved; remaining open upstream declaration(s): erdos_675.parts.i, erdos_675.parts.ii.
- **Links:** [erdosproblems.com/675](https://www.erdosproblems.com/675) · [erdosledger.com/problems/675](https://erdosledger.com/problems/675) · [erdosproblems.ai/problems/675](https://erdosproblems.ai/problems/675) · [erdosproblemaday.com/problem/675](https://erdosproblemaday.com/problem/675) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/675.lean)

### <a id="problem-677"></a>Problem #677

- **Tier:** `Tier B (Targeted Structural / Computational)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos677.erdos_677`
- **Statuses:** Ledger `open` · `teorth` `falsifiable` · `erdosproblems.ai` `open` · EPAD submissions: `36`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/677.lean` · **OEIS:** A399050
- **Subtopics:** Number theory · **Obstruction class:** `Multiplicative & Covering-System Structure`
- **Statement:** Asks whether two disjoint blocks of $k$ consecutive integers can have the same least common multiple. Erdős's 1979 conjecture that they cannot is open, and the few known solutions all use blocks of different lengths.
- **Why hard:** Falsifiable conjecture that no two disjoint k-element consecutive blocks satisfy lcm(n+1..n+k) = lcm(m+1..m+k) (known equalities only use different block lengths); proving impossibility requires bounding prime-power jumps in short intervals (related to Sylvester–Schur and #388).
- **Technical lever:** Bounded computational, algebraic, or structural sub-problem lever (see strategy_forward).
- **Strategy forward:** Dual-track: (1) run targeted modular/smooth-block search for small k (k = 3..20) looking for a counterexample pair (n, m) sharing all large prime powers; (2) prove small fixed-k cases (k = 3, 4, 5, 6) cleanly in Lean via Thue/Pell and prime-gap bounds.
- **Links:** [erdosproblems.com/677](https://www.erdosproblems.com/677) · [erdosledger.com/problems/677](https://erdosledger.com/problems/677) · [erdosproblems.ai/problems/677](https://erdosproblems.ai/problems/677) · [erdosproblemaday.com/problem/677](https://erdosproblemaday.com/problem/677) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/677.lean)

### <a id="problem-683"></a>Problem #683

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos683.erdos_683`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `3`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/683.lean` · **OEIS:** A006530, A074399, A121359
- **Subtopics:** Number theory, Primes, Binomial coefficients · **Obstruction class:** `Multiplicative & Covering-System Structure`
- **Statement:** Asks whether, for some constant $c>0$, the largest prime divisor of $\binom{n}{k}$ is at least $\min(n-k+1,k^{1+c})$ for all $1\le k\le n$.
- **Why hard:** Proving P(C(n, k)) >= min(n - k + 1, k^{1 + c}) for some c > 0 improves Sylvester–Schur (P(C(n, k)) > k) to a power saving k^{1+c}; for k ~ n^θ this relies on Baker's linear forms in logarithms / Mahler/sieve bounds on smooth consecutive integers.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Check which (n, k) regimes already follow from Sylvester–Schur + Sylvester/Erdős–Selfridge + Pintz/Tijdeman bounds, isolating the narrow critical range k ≈ (log n)^A where smooth consecutive integers resist current bounds.
- **Links:** [erdosproblems.com/683](https://www.erdosproblems.com/683) · [erdosledger.com/problems/683](https://erdosledger.com/problems/683) · [erdosproblems.ai/problems/683](https://erdosproblems.ai/problems/683) · [erdosproblemaday.com/problem/683](https://erdosproblemaday.com/problem/683) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/683.lean)

### <a id="problem-684"></a>Problem #684

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Smallest k = f(n) with k-smooth part of C(n, k) exceeding n^2 (unformalized in 684.lean@384a0d0e; upstream file states background bounds only)`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `4`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/684.lean` · **OEIS:** A392019
- **Subtopics:** Number theory, Primes, Binomial coefficients · **Obstruction class:** `Multiplicative & Covering-System Structure`
- **Statement:** Writes $\binom{n}{k}=uv$, where the prime factors of $u$ are at most $k$ and those of $v$ lie in $(k,n]$, and asks for bounds on the least $k$ with $u>n^2$.
- **Why hard:** Writing C(n, k) = u v (u k-smooth, v k-rough) and bounding the least k = f(n) with u > n^2 depends on Kummer's base-p carry accumulation across all primes p <= k simultaneously, which varies wildly with the binary/p-adic expansions of n (FormalConjectures/ErdosProblems/684.lean@384a0d0e currently states only background bounds Erdos684.erdos_684.upper_bound and Erdos684.erdos_684.lower_bound).
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Compute exact f(n) across large n via Kummer's formula to map the extremal smooth/carry-rich n, and use Chebyshev/Legendre inequalities to sharpen explicit lower and upper bounds on f(n) in Lean.
- **Links:** [erdosproblems.com/684](https://www.erdosproblems.com/684) · [erdosledger.com/problems/684](https://erdosledger.com/problems/684) · [erdosproblems.ai/problems/684](https://erdosproblems.ai/problems/684) · [erdosproblemaday.com/problem/684](https://erdosproblemaday.com/problem/684) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/684.lean)

### <a id="problem-685"></a>Problem #685

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos685.erdos_685.parts.i / Erdos685.erdos_685.parts.ii`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `1`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/685.lean` · **OEIS:** None
- **Subtopics:** Number theory, Primes, Binomial coefficients · **Obstruction class:** `Analytic Prime-Distribution & Sieve Barrier`
- **Statement:** Asks whether, for $n^\epsilon<k\le n^{1-\epsilon}$, the number of distinct prime divisors of $\binom{n}{k}$ is $(1+o(1))k\sum_{k<p<n}1/p$.
- **Why hard:** Proving omega(C(n, k)) = (1 + o(1)) k ∑_{k<p<n} 1/p for n^ε < k <= n^{1-ε} reduces via the fact that each prime p > k divides at most one term of (n - k, n] to ruling out unusually smooth intervals (n - k, n] whose prime-factor count deviates sharply from its average.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Decompose omega(C(n, k)) into primes p <= k plus ∑_{i=0}^{k-1} #{p > k : p | n - i}, then apply short-interval smooth-number upper bounds and Brun–Titchmarsh estimates to isolate where the deviation barrier sits.
- **Links:** [erdosproblems.com/685](https://www.erdosproblems.com/685) · [erdosledger.com/problems/685](https://erdosledger.com/problems/685) · [erdosproblems.ai/problems/685](https://erdosproblems.ai/problems/685) · [erdosproblemaday.com/problem/685](https://erdosproblemaday.com/problem/685) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/685.lean)

### <a id="problem-691"></a>Problem #691

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `main-claimed` · **Target clause:** `Erdos691.erdos_691`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `3`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/691.lean` · **OEIS:** None
- **Subtopics:** Number theory · **Obstruction class:** `Characterization / Answer-Slot Ambiguity`
- **Statement:** Asks for a necessary and sufficient condition on a set of positive integers for its set of multiples to have density $1$; open, with one family of block sequences settled in the literature.
- **Why hard:** Necessary and sufficient condition for a set of multiples M_A to have density 1 (Behrend/Besicovitch/Davenport-Erdos/Tenenbaum): a verified Lean 4 fixed-threshold block criterion was accepted on 2026-12-21 (submission p4cp87, jsanchezs/erdos-691), though Erdos Ledger's 2026-12-26 snapshot still lists the problem open.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Audit jsanchezs/erdos-691 (https://github.com/jsanchezs/erdos-691, submission p4cp87) before starting; the FormalConjectures characterization slot is already claimed.
- **Alert (⚠️):** Main-claim alert (verified 2026-12-30): verified Lean 4 solution accepted 2026-12-21 (submission p4cp87, https://erdosproblemaday.com/submission/p4cp87, https://github.com/jsanchezs/erdos-691); still listed open on Erdos Ledger's 2026-12-26 snapshot.
- **Links:** [erdosproblems.com/691](https://www.erdosproblems.com/691) · [erdosledger.com/problems/691](https://erdosledger.com/problems/691) · [erdosproblems.ai/problems/691](https://erdosproblems.ai/problems/691) · [erdosproblemaday.com/problem/691](https://erdosproblemaday.com/problem/691) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/691.lean)

### <a id="problem-692"></a>Problem #692

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `main-claimed` · **Target clause:** `Erdos692.erdos_692.parts.ii`
- **Statuses:** Ledger `partial` · `teorth` `disproved (Lean)` · `erdosproblems.ai` `solved` · EPAD submissions: `0`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/692.lean` · **OEIS:** None
- **Subtopics:** Number theory, Divisors · **Obstruction class:** `Multiplicative & Covering-System Structure`
- **Statement:** Asks whether the density $\delta_1(n,m)$ of integers with exactly one divisor in $(n,m)$ is unimodal in $m$ for $m>n+1$; disproved (with many local maxima shown).
- **Why hard:** Unimodality of the density delta_1(n, m) of integers with exactly one divisor in (n, m) was disproved (marked disproved in Lean on teorth/epai), while pinpointing where delta_1(n, m) achieves its global maximum for fixed n remains open.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Audit the Lean disproof linked on teorth/erdosproblems; focus only on asymptotic localization of the global maximizer m*(n) via Ford's H(x, y, z) divisor-distribution estimates.
- **Alert (⚠️):** Cross-tracker alert (verified 2026-12-30): teorth marks 'disproved (Lean)' and erdosproblems.ai (https://erdosproblems.ai/problems/692) marks 'solved/disproved' for unimodality; Erdos Ledger keeps 'partial' because locating the maximum remains open.
- **Links:** [erdosproblems.com/692](https://www.erdosproblems.com/692) · [erdosledger.com/problems/692](https://erdosledger.com/problems/692) · [erdosproblems.ai/problems/692](https://erdosproblems.ai/problems/692) · [erdosproblemaday.com/problem/692](https://erdosproblemaday.com/problem/692) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/692.lean)

### <a id="problem-693"></a>Problem #693

- **Tier:** `Tier B (Targeted Structural / Computational)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos693.erdos_693`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `8`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/693.lean` · **OEIS:** A391118
- **Subtopics:** Number theory, Divisors · **Obstruction class:** `Multiplicative & Covering-System Structure`
- **Statement:** Asks for an estimate of the largest gap between consecutive integers in $[n,n^k]$, for fixed $k\ge2$, that have a divisor in $(n,2n)$, and whether it is at most $(\log n)^{O(1)}$.
- **Why hard:** Estimating max gap between consecutive integers in [n, n^k] having a divisor in (n, 2n) (whether <= (log n)^{O(1)}) sits at the interface of Ford's divisor-in-interval density H(x, n, 2n) ≈ (log n)^{-δ} and short-interval sieve covering.
- **Technical lever:** Bounded computational, algebraic, or structural sub-problem lever (see strategy_forward).
- **Strategy forward:** Run dual-track: (1) CRT/smooth-covering lower bounds constructing long intervals in [n, n^k] free of multiples of (n, 2n) to test whether gaps beat (log n)^C; (2) check whether elementary divisor-sieve bounds give polynomial-in-log upper bounds for k = 2.
- **Links:** [erdosproblems.com/693](https://www.erdosproblems.com/693) · [erdosledger.com/problems/693](https://erdosledger.com/problems/693) · [erdosproblems.ai/problems/693](https://erdosproblems.ai/problems/693) · [erdosproblemaday.com/problem/693](https://erdosproblemaday.com/problem/693) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/693.lean)

### <a id="problem-699"></a>Problem #699

- **Tier:** `Tier B (Targeted Structural / Computational)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos699.erdos_699`
- **Statuses:** Ledger `open` · `teorth` `falsifiable` · `erdosproblems.ai` `open` · EPAD submissions: `8`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/699.lean` · **OEIS:** A399402
- **Subtopics:** Number theory, Binomial coefficients · **Obstruction class:** `Finite Verification & Threshold-Collapse Gap`
- **Statement:** Asks whether, for every $1\le i<j\le n/2$, some prime $p\ge i$ divides both $\binom{n}{i}$ and $\binom{n}{j}$.
- **Why hard:** Falsifiable binomial-gcd conjecture: for every 1 <= i < j <= n/2, some prime p >= i divides gcd(C(n, i), C(n, j)). While individual triples (n, i, j) are cheap to test, Erdos-Szekeres already guarantees gcd > 1 and no structural counterexample family is known; proving the bound hits Kummer-carry interactions across base-p expansions.
- **Technical lever:** Bounded computational, algebraic, or structural sub-problem lever (see strategy_forward).
- **Strategy forward:** Run fast segmented prime-factor/Kummer-carry search over (n, i, j) for a single counterexample (instant Lean `decide` disproof), while checking whether Sylvester–Schur on C(n, i) + divisibility of C(n, j)/C(n, i) forces a large shared prime factor.
- **Links:** [erdosproblems.com/699](https://www.erdosproblems.com/699) · [erdosledger.com/problems/699](https://erdosledger.com/problems/699) · [erdosproblems.ai/problems/699](https://erdosproblems.ai/problems/699) · [erdosproblemaday.com/problem/699](https://erdosproblemaday.com/problem/699) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/699.lean)

### <a id="problem-700"></a>Problem #700

- **Tier:** `Tier B (Targeted Structural / Computational)` · **Claim state:** `partial-claim` · **Target clause:** `Erdos700.erdos_700.parts.i / parts.iii`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `5`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/700.lean` · **OEIS:** A091963, A402267, A402268
- **Subtopics:** Number theory, Binomial coefficients · **Obstruction class:** `Characterization / Answer-Slot Ambiguity`
- **Statement:** Asks, for composite $n$ and $f(n)=\min_{1<k\le n/2}\gcd(n,\binom{n}{k})$, which $n$ have $f(n)=n/P(n)$, where $P(n)$ is the largest prime factor of $n$, whether $f(n)>n^{1/2}$ infinitely often, and whether $f(n)\ll_A n/(\log n)^A$ for every $A>0$.
- **Why hard:** Part (i) (characterizing composite n with f(n) = min_{1<k<=n/2} gcd(n, C(n, k)) = n/P(n)) is claimed in a Dec 2026 Lean repo (Dragons382/erdos700-digital-classification-lean), and FormalConjectures/ErdosProblems/700.lean also notes an elementary proof claim for Part (ii) (f(n) > n^(1/2) infinitely often, submission yzwb6a). Note that semiprimes n = pq with primes p > q never achieve f(n) > sqrt(n): taking k = p gives C(pq, p) == q (mod p) by Lucas's theorem, so p does not divide C(pq, p) and f(pq) <= q < sqrt(n).
- **Technical lever:** Bounded computational, algebraic, or structural sub-problem lever (see strategy_forward).
- **Strategy forward:** Audit Dragons382/erdos700-digital-classification-lean (Part i) and submission yzwb6a (Part ii) first; target Part (iii) (f(n) <<_A n / (log n)^A for composite n) via Kummer's carry theorem and prime-power/smooth-factor decompositions rather than semiprimes n = pq.
- **Alert (⚠️):** Partial-claim alert (verified 2026-12-30): FormalConjectures/ErdosProblems/700.lean (https://github.com/google-deepmind/formal-conjectures/blob/384a0d0e79b08027ae992a3feda8fa75c794806a/FormalConjectures/ErdosProblems/700.lean) marks Erdos700.erdos_700.parts.ii research solved (PALOMAR-2026-12-04-000028, https://data.palomar-registry.org/api/v1/results?id=PALOMAR-2026-12-04-000028), and Part (i) is claimed in https://github.com/Dragons382/erdos700-digital-classification-lean (2026-12-26); Erdos700.erdos_700.parts.iii remains open.
- **Links:** [erdosproblems.com/700](https://www.erdosproblems.com/700) · [erdosledger.com/problems/700](https://erdosledger.com/problems/700) · [erdosproblems.ai/problems/700](https://erdosproblems.ai/problems/700) · [erdosproblemaday.com/problem/700](https://erdosproblemaday.com/problem/700) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/700.lean)

### <a id="problem-708"></a>Problem #708

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `main-claimed` · **Target clause:** `Erdos #708 (unformalized)`
- **Statuses:** Ledger `partial` · `teorth` `open (Lean)` · `erdosproblems.ai` `solved` · EPAD submissions: `4`
- **Prize:** $100 · **Formalized:** Unformalized · **OEIS:** None
- **Subtopics:** Number theory · **Obstruction class:** `Multiplicative & Covering-System Structure`
- **Statement:** For any set $A$ of $n\ge1$ integers at least two, one can select at most $2n$ elements from any run of $\max A$ consecutive integers so that their product is divisible by $\prod_{a\in A}a$. For large $n$ no single exact size works in all cases.
- **Why hard:** Erdos's $100 prize problem g(n) <= 2n (selecting <= 2n elements from any max(A) consecutive integers whose product is divisible by prod A) received a verified Lean 4 proof on 2026-12-12 (submission yydptb, mfflanag1/erdos-708; marked solved/proved on erdosproblems.ai). Erdos Ledger retains 'partial' only for minor secondary clauses.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Audit mfflanag1/erdos-708 (https://github.com/mfflanag1/erdos-708, submission yydptb) -- the prize-bearing main inequality g(n) <= 2n is already settled.
- **Alert (⚠️):** Main-claim alert (verified 2026-12-30): verified Lean 4 proof of g(n) <= 2n ($100 prize, submission yydptb, 2026-12-12, https://erdosproblemaday.com/submission/yydptb, https://github.com/mfflanag1/erdos-708); marked solved/proved on erdosproblems.ai.
- **Links:** [erdosproblems.com/708](https://www.erdosproblems.com/708) · [erdosledger.com/problems/708](https://erdosledger.com/problems/708) · [erdosproblems.ai/problems/708](https://erdosproblems.ai/problems/708) · [erdosproblemaday.com/problem/708](https://erdosproblemaday.com/problem/708)

### <a id="problem-709"></a>Problem #709

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos709.erdos_709`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `3`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/709.lean` · **OEIS:** None
- **Subtopics:** Number theory · **Obstruction class:** `Multiplicative & Covering-System Structure`
- **Statement:** Asks for good bounds on, or an asymptotic formula for, the least $f(n)$ such that any $f(n)\max(A)$ consecutive integers hold distinct multiples of the $n$ elements of $A$, for every $n$-element set $A$. Known bounds are $\log n/\log\log n\ll f(n)\ll\sqrt n$.
- **Why hard:** Finding optimal f(n) so every interval of f(n) max(A) consecutive integers contains distinct multiples x_i of a_i ∈ A (|A| = n; known log n / log log n << f(n) << √n via Hall's marriage theorem and divisor-graph matching) has a huge log-vs-√n gap.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Analyze Hall's deficiency in the bipartite divisibility graph between A and an interval I of length L·max(A) using smooth-number / harmonic-weight bounds to push the upper bound below √n (e.g., n^{1/2 - c} or polylog n).
- **Links:** [erdosproblems.com/709](https://www.erdosproblems.com/709) · [erdosledger.com/problems/709](https://erdosledger.com/problems/709) · [erdosproblems.ai/problems/709](https://erdosproblems.ai/problems/709) · [erdosproblemaday.com/problem/709](https://erdosproblemaday.com/problem/709) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/709.lean)

### <a id="problem-711"></a>Problem #711

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `partial-claim` · **Target clause:** `Erdos711.erdos_711.parts.i`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `10`
- **Prize:** ₹1000 · **Formalized:** `FormalConjectures/ErdosProblems/711.lean` · **OEIS:** A390246
- **Subtopics:** Number theory · **Obstruction class:** `Multiplicative & Covering-System Structure`
- **Statement:** Asks to prove $\max_mf(n,m)\le n^{1+o(1)}$ and $\max_m(f(n,m)-f(n,n))\to\infty$, where $(m,m+f(n,m))$ is the shortest interval holding distinct $a_1,\ldots,a_n$ with $k\mid a_k$. The second was proved in arXiv:2601.16972 (2026); the first is open, with an upper bound of order $n^{3/2}$ proved.
- **Why hard:** For minimal interval (m, m + f(n, m)) containing distinct multiples a_k of k (1 <= k <= n), the second clause Erdos711.erdos_711.parts.ii (max_m (f(n, m) - f(n, n)) -> ∞) was proved in arXiv:2601.16972 (2026), leaving Erdos711.erdos_711.parts.i (max_m f(n, m) <= n^{1+o(1)}, currently O(n^{3/2})).
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Focus exclusively on beating O(n^{3/2}) for max_m f(n, m) via Hall's theorem + short-interval smooth-divisor counting (controlling subsets S ⊆ {1..n} whose multiples cluster poorly in (m, m + L)).
- **Alert (⚠️):** Partial-claim alert (verified 2026-12-30): FormalConjectures/ErdosProblems/711.lean (https://github.com/google-deepmind/formal-conjectures/blob/384a0d0e79b08027ae992a3feda8fa75c794806a/FormalConjectures/ErdosProblems/711.lean) marks erdos_711.parts.ii as research solved; remaining open upstream declaration(s): erdos_711.parts.i.
- **Links:** [erdosproblems.com/711](https://www.erdosproblems.com/711) · [erdosledger.com/problems/711](https://erdosledger.com/problems/711) · [erdosproblems.ai/problems/711](https://erdosproblems.ai/problems/711) · [erdosproblemaday.com/problem/711](https://erdosproblemaday.com/problem/711) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/711.lean)

### <a id="problem-731"></a>Problem #731

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos731.erdos_731`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `5`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/731.lean` · **OEIS:** A006197
- **Subtopics:** Number theory, Binomial coefficients · **Obstruction class:** `Multiplicative & Covering-System Structure`
- **Statement:** Asks for a reasonable $f(n)$ such that, for almost all $n$, the least $m$ with $m\nmid\binom{2n}{n}$ satisfies $m\sim f(n)$.
- **Why hard:** Finding an explicit normal-order function f(n) for the least m not dividing C(2n, n) requires pinning down the sharp threshold at which Kummer base-p carry avoidance first occurs across prime powers p^a <= m for almost all n.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Compute the exact independent-carry heuristic threshold across primes p <= y (probability p^a ∤ C(2n, n) = ((p+1)/(2p))^{log_p n}) and attempt a second-moment concentration proof in Lean.
- **Links:** [erdosproblems.com/731](https://www.erdosproblems.com/731) · [erdosledger.com/problems/731](https://erdosledger.com/problems/731) · [erdosproblems.ai/problems/731](https://erdosproblems.ai/problems/731) · [erdosproblemaday.com/problem/731](https://erdosproblemaday.com/problem/731) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/731.lean)

### <a id="problem-770"></a>Problem #770

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos770.erdos_770.parts.i / Erdos770.erdos_770.parts.ii / Erdos770.erdos_770.parts.iii`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `3`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/770.lean` · **OEIS:** A263647
- **Subtopics:** Number theory · **Obstruction class:** `Multiplicative & Covering-System Structure`
- **Statement:** Asks about the densities and growth of $h(n)$, the least $h$ with $\gcd(2^n-1,3^n-1,\ldots,h^n-1)=1$.
- **Why hard:** For h(n) = min{h : gcd(2^n-1, ..., h^n-1) = 1}, Fermat's Little Theorem forces h(n) >= p whenever p - 1 | n; proving densities delta_p exist, liminf h(n) = ∞, and the p > n^ε threshold requires controlling common prime factors q > p dividing all of 2^n - 1, ..., p^n - 1 simultaneously.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Target the third clause by analyzing when an auxiliary prime q > p can divide k^n - 1 for every 2 <= k <= p (forcing the subgroup of n-th powers mod q to contain {2, ..., p}, bounded by Burgess character-sum estimates).
- **Links:** [erdosproblems.com/770](https://www.erdosproblems.com/770) · [erdosledger.com/problems/770](https://erdosledger.com/problems/770) · [erdosproblems.ai/problems/770](https://erdosproblems.ai/problems/770) · [erdosproblemaday.com/problem/770](https://erdosproblemaday.com/problem/770) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/770.lean)

### <a id="problem-820"></a>Problem #820

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos820.erdos_820`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `6`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/820.lean` · **OEIS:** A263647
- **Subtopics:** Number theory · **Obstruction class:** `Multiplicative & Covering-System Structure`
- **Statement:** Asks whether $\gcd(2^n-1,3^n-1)=1$ for infinitely many $n$, and how fast the least bases $k<l$ with $\gcd(k^n-1,l^n-1)=1$ grow.
- **Why hard:** Asking whether gcd(2^n - 1, 3^n - 1) = 1 infinitely often (Schmidt's Subspace Theorem gives upper bounds on the gcd, while ruling out ALL shared prime factors p | (2^n-1, 3^n-1) simultaneously hits an Artin/Wieferich-like barrier).
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Work on the weaker upper/lower growth bounds for H(n) (using elementary order-of-2/order-of-3 sieve bounds over smooth divisors of n), treating gcd(2^n-1, 3^n-1) = 1 i.o. as a deep Diophantine wall.
- **Links:** [erdosproblems.com/820](https://www.erdosproblems.com/820) · [erdosledger.com/problems/820](https://erdosledger.com/problems/820) · [erdosproblems.ai/problems/820](https://erdosproblems.ai/problems/820) · [erdosproblemaday.com/problem/820](https://erdosproblemaday.com/problem/820) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/820.lean)

### <a id="problem-826"></a>Problem #826

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos826.erdos_826`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `8`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/826.lean` · **OEIS:** None
- **Subtopics:** Number theory · **Obstruction class:** `Multiplicative & Covering-System Structure`
- **Statement:** Asks whether infinitely many $n$ have $\tau(n+k)\ll k$ for every $k\ge1$, where $\tau$ is the number of divisors.
- **Why hard:** Asking for infinitely many n with tau(n + k) << k for ALL k >= 1 requires n to sit simultaneously at a divisor-count trough relative to every forward shift k (even k = 1, 2, ... up to huge k, where rare highly-composite numbers have tau(m) ~ exp(c log m / log log m), forcing k >> tau(m)).
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Check the exact Erdős–Tenenbaum / sieve probability heuristic (since ∑_{k>=1} P(tau(n+k) > C k) converges for large C), and test whether Brun–Titchmarsh / Halberstam–Richert divisor bounds at small k plus global divisor-sum bounds at large k yield an unconditional proof.
- **Links:** [erdosproblems.com/826](https://www.erdosproblems.com/826) · [erdosledger.com/problems/826](https://erdosledger.com/problems/826) · [erdosproblems.ai/problems/826](https://erdosproblems.ai/problems/826) · [erdosproblemaday.com/problem/826](https://erdosproblemaday.com/problem/826) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/826.lean)

### <a id="problem-828"></a>Problem #828

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos828.erdos_828`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `5`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/828.lean` · **OEIS:** None
- **Subtopics:** Number theory · **Obstruction class:** `Multiplicative & Covering-System Structure`
- **Statement:** Asks whether, for every integer $a$, there are infinitely many $n$ with $\phi(n)\mid n+a$.
- **Why hard:** Asking whether phi(n) | n + a has infinitely many solutions for every integer a (trivial for a = 0 via 2^k 3^l and for a = -1 via all primes p, while general a != 0, -1 requires composite solutions with finely coordinated prime factors p_i - 1 dividing ∏ p_i + a).
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Test parametric prime-pair and three-prime families n = p_1 p_2 ... p_r via Schinzel/linear-form substitutions to identify which residue classes of a admit unconditional elementary infinite families.
- **Links:** [erdosproblems.com/828](https://www.erdosproblems.com/828) · [erdosledger.com/problems/828](https://erdosledger.com/problems/828) · [erdosproblems.ai/problems/828](https://erdosproblems.ai/problems/828) · [erdosproblemaday.com/problem/828](https://erdosproblemaday.com/problem/828) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/828.lean)

### <a id="problem-829"></a>Problem #829

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos829.erdos_829`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `2`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/829.lean` · **OEIS:** A025455, A025468
- **Subtopics:** Number theory · **Obstruction class:** `Diophantine Approximation & Irrationality Barrier`
- **Statement:** Asks whether the number of ways to write $n$ as a sum of two cubes is at most $(\log n)^{O(1)}$.
- **Why hard:** Bounding the number of representations n = x^3 + y^3 (x, y >= 0) by (log n)^{O(1)} is equivalent to bounding the rank/integral points of the elliptic-curve family X^3 + Y^3 = n (Mordell–Weil rank is conjectured unbounded, while uniform integral-point bounds by (log n)^{O(1)} sit at the Szpiro/abc/rank wall).
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Treat as an elliptic-curve integral-point / rank frontier; focus on conditional upper bounds under abc / uniform boundedness or constructing high-multiplicity taxicab records computationally.
- **Links:** [erdosproblems.com/829](https://www.erdosproblems.com/829) · [erdosledger.com/problems/829](https://erdosledger.com/problems/829) · [erdosproblems.ai/problems/829](https://erdosproblems.ai/problems/829) · [erdosproblemaday.com/problem/829](https://erdosproblemaday.com/problem/829) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/829.lean)

### <a id="problem-830"></a>Problem #830

- **Tier:** `Tier D (Landmark Wall)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos830.erdos_830.parts.i / Erdos830.erdos_830.parts.ii`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `0`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/830.lean` · **OEIS:** A259180
- **Subtopics:** Number theory · **Obstruction class:** `Multiplicative & Covering-System Structure`
- **Statement:** Asks whether there are infinitely many amicable pairs, and whether the number $A(x)$ of them up to $x$ satisfies $A(x)>x^{1-o(1)}$.
- **Why hard:** Proving there are infinitely many amicable pairs (sigma(a) = sigma(b) = a + b) and counting bound A(x) > x^{1 - o(1)} (against the known upper bound A(x) <= x / exp(√(log x))) hits the classic prime-constellation / Thābit-rule primality barrier (requiring simultaneous primality of correlated linear/bilinear forms).
- **Technical lever:** Landmark barrier; restricted to conditional theorems, finite ranges, or sub-regimes.
- **Strategy forward:** Treat infinitude as a Schinzel/prime-constellation landmark wall; focus only on tightening the x / exp(√(log x)) upper bound on A(x) or conditional lower bounds under Elliott–Halberstam.
- **Links:** [erdosproblems.com/830](https://www.erdosproblems.com/830) · [erdosledger.com/problems/830](https://erdosledger.com/problems/830) · [erdosproblems.ai/problems/830](https://erdosproblems.ai/problems/830) · [erdosproblemaday.com/problem/830](https://erdosproblemaday.com/problem/830) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/830.lean)

### <a id="problem-849"></a>Problem #849

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos849.erdos_849`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `2`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/849.lean` · **OEIS:** A003016, A003015, A059233, A098565, A090162, A180058, A182237
- **Subtopics:** Number theory, Binomial coefficients · **Obstruction class:** `Multiplicative & Covering-System Structure`
- **Statement:** Asks whether, for every $t\ge1$, some integer $a$ has exactly $t$ solutions of $\binom{n}{k}=a$ with $1\le k\le n/2$.
- **Why hard:** Singmaster's multiplicity realization question: for every t >= 1, does some integer a appear EXACTLY t times as C(n, k) (1 <= k <= n/2)? Known for t = 1, 2, 3, 4, 6 (with 3003 appearing 8 times in full Pascal's triangle, i.e., 4 times with k <= n/2), while hitting arbitrary exact t requires controlling high-degree Pell/Diophantine intersections.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Test small missing multiplicities (e.g., t = 5) via parametrized families like Lind/Singmaster Fibonacci identities C(F_{2i+2} F_{2i+3} - 1, F_{2i} F_{2i+3}) to see if accidental extra collisions can be found or excluded.
- **Links:** [erdosproblems.com/849](https://www.erdosproblems.com/849) · [erdosledger.com/problems/849](https://erdosledger.com/problems/849) · [erdosproblems.ai/problems/849](https://erdosproblems.ai/problems/849) · [erdosproblemaday.com/problem/849](https://erdosproblemaday.com/problem/849) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/849.lean)

### <a id="problem-850"></a>Problem #850

- **Tier:** `Tier B (Targeted Structural / Computational)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos850.erdos_850`
- **Statuses:** Ledger `open` · `teorth` `verifiable` · `erdosproblems.ai` `open` · EPAD submissions: `46`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/850.lean` · **OEIS:** A343101
- **Subtopics:** Number theory, Primes · **Obstruction class:** `Multiplicative & Covering-System Structure`
- **Statement:** Asks whether there are distinct integers $x$ and $y$ such that $x$ and $y$, $x+1$ and $y+1$, and $x+2$ and $y+2$ each have the same prime factors.
- **Why hard:** Verifiable Woods/Erdős radical-triple conjecture (46 EPAD submissions): do distinct x != y exist with rad(x) = rad(y), rad(x+1) = rad(y+1), and rad(x+2) = rad(y+2)? Known for pairs (x, x+1), e.g., x = 2, y = 8 and x = 75, y = 1215, while triples collide sharply with the abc conjecture.
- **Technical lever:** Bounded computational, algebraic, or structural sub-problem lever (see strategy_forward).
- **Strategy forward:** Dual-track: (1) check whether abc implies finiteness/non-existence of large triples and test targeted Pell/S-unit parametric search for small smooth triples; (2) check if modular/elliptic-curve families yield a small verifiable witness.
- **Links:** [erdosproblems.com/850](https://www.erdosproblems.com/850) · [erdosledger.com/problems/850](https://erdosledger.com/problems/850) · [erdosproblems.ai/problems/850](https://erdosproblems.ai/problems/850) · [erdosproblemaday.com/problem/850](https://erdosproblemaday.com/problem/850) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/850.lean)

### <a id="problem-872"></a>Problem #872

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `main-claimed` · **Target clause:** `Erdos872.erdos_872.parts.i / parts.ii (both marked solved upstream)`
- **Statuses:** Ledger `open` · `teorth` `open (Lean)` · `erdosproblems.ai` `open` · EPAD submissions: `1`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/872.lean` · **OEIS:** None
- **Subtopics:** Number theory, Primitive sets · **Obstruction class:** `Delicate Extremal & Algebraic Construction`
- **Statement:** Asks how long a game can be guaranteed to last in which two players alternately add integers from $\{2,\ldots,n\}$ to a shared set with no member dividing another, and whether it lasts at least $\epsilon n$ or $(1-\epsilon)n/2$ moves.
- **Why hard:** Two-player primitive-set game on {2..n}: FormalConjectures/ErdosProblems/872.lean (commit 384a0d0e) marks BOTH Erdos872.erdos_872.parts.i (weak linear bound, PALOMAR-2026-12-19-000072) and Erdos872.erdos_872.parts.ii (strong (1 - eps)n/2 bound, formalized in ilpauzner/formal-conjectures) as research solved. Only tighter asymptotic constants or auxiliary game variants remain open.
- **Technical lever:** Both parts marked research solved upstream (872.lean@384a0d0e); audit prior Lean proofs before any follow-up.
- **Strategy forward:** Do not treat Erdos872.erdos_872.parts.i or parts.ii as open targets; audit PALOMAR-2026-12-19-000072 and FormalConjectures/ErdosProblems/872.lean first, and focus only on sharper exact game-length constants if any subquestion remains genuinely unclaimed.
- **Alert (⚠️):** Main-claim alert (verified 2026-12-30): FormalConjectures/ErdosProblems/872.lean (https://github.com/google-deepmind/formal-conjectures/blob/384a0d0e79b08027ae992a3feda8fa75c794806a/FormalConjectures/ErdosProblems/872.lean) marks BOTH Erdos872.erdos_872.parts.i (PALOMAR-2026-12-19-000072, https://data.palomar-registry.org/api/v1/results?id=PALOMAR-2026-12-19-000072, Zenodo 21545919) and Erdos872.erdos_872.parts.ii (ilpauzner/formal-conjectures commit d9299da16287d2347e375d9eec253eec455bae75) as research solved; Erdos Ledger still lists 'open' in its 2026-12-26 snapshot.
- **Links:** [erdosproblems.com/872](https://www.erdosproblems.com/872) · [erdosledger.com/problems/872](https://erdosledger.com/problems/872) · [erdosproblems.ai/problems/872](https://erdosproblems.ai/problems/872) · [erdosproblemaday.com/problem/872](https://erdosproblemaday.com/problem/872) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/872.lean)

### <a id="problem-878"></a>Problem #878

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `partial-claim` · **Target clause:** `Erdos878.erdos_878.parts.vi`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `2`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/878.lean` · **OEIS:** A339378
- **Subtopics:** Number theory · **Obstruction class:** `Multiplicative & Covering-System Structure`
- **Statement:** Compares $f(n)$, the sum over the primes $p\mid n$ of the largest power of $p$ not exceeding $n$, with $F(n)$, the largest sum of distinct pairwise coprime integers from $2$ to $n$ built from those primes.
- **Why hard:** Comparing f(n) = sum_{p|n} p^{l_p} against F(n): upstream FormalConjectures/ErdosProblems/878.lean marks parts.i through parts.v (normal order, max order, equality frequency, and asymptotic formula for H(x) = sum_{n<x} f(n)/n) as research solved (parts.i and parts.ii in KitaKen1/erdos-878-lean; parts.iii_all in PALOMAR-2026-12-04-000050; parts.iii_eventually in ilpauzner/formal-conjectures; parts.iv in PALOMAR-2026-11-19-000035; parts.v in PALOMAR-2026-11-19-000034). Only Erdos878.erdos_878.parts.vi — whether H(x) << x log log log log x (between the known x log log log log x lower bound infinitely often and x log log log x upper bound) — remains open.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Do not target parts.i through parts.v (all marked research solved upstream: parts.i and parts.ii in KitaKen1/erdos-878-lean; parts.iii_all in PALOMAR-2026-12-04-000050; parts.iii_eventually in ilpauzner/formal-conjectures; parts.iv in PALOMAR-2026-11-19-000035; parts.v in PALOMAR-2026-11-19-000034); focus exclusively on Erdos878.erdos_878.parts.vi by bounding the truncated prime-remainder sum from parts.v to decide whether H(x) << x log log log log x or whether rare prime-alignment peaks exceed it.
- **Alert (⚠️):** Partial-claim alert (verified 2026-12-30): FormalConjectures/ErdosProblems/878.lean (https://github.com/google-deepmind/formal-conjectures/blob/384a0d0e79b08027ae992a3feda8fa75c794806a/FormalConjectures/ErdosProblems/878.lean) marks erdos_878.parts.i, erdos_878.parts.ii, erdos_878.parts.iii_all, erdos_878.parts.iii_eventually, erdos_878.parts.iv, erdos_878.parts.v as research solved; upstream formal_proof: https://github.com/KitaKen1/erdos-878-lean/blob/d4a8eecf0606b3eee7342c2040a31c8c30eb5d76/lean/Erdos878/FixedLoss.lean#L120, https://github.com/KitaKen1/erdos-878-lean/blob/d4a8eecf0606b3eee7342c2040a31c8c30eb5d76/lean/Erdos878/TrackBEndpointParameters.lean#L630; remaining open upstream declaration(s): erdos_878.parts.vi.
- **Links:** [erdosproblems.com/878](https://www.erdosproblems.com/878) · [erdosledger.com/problems/878](https://erdosledger.com/problems/878) · [erdosproblems.ai/problems/878](https://erdosproblems.ai/problems/878) · [erdosproblemaday.com/problem/878](https://erdosproblemaday.com/problem/878) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/878.lean)

### <a id="problem-879"></a>Problem #879

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos #879 (unformalized)`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `6`
- **Prize:** — · **Formalized:** Unformalized · **OEIS:** A186736
- **Subtopics:** Number theory · **Obstruction class:** `Multiplicative & Covering-System Structure`
- **Statement:** Asks for an estimate of the largest sum of a set of pairwise coprime integers up to $n$, and whether, for each $k\ge2$ and large $n$, the best such set contains a number with at least $k$ prime factors.
- **Why hard:** Maximizing the sum G(n) of pairwise coprime integers in {1..n} vs H(n) = ∑_{p<n} p + n pi(√n) (no FC file yet): proving G(n) > H(n) - n^{1+o(1)} and forcing a k-prime-factor element in the maximizer requires optimizing weight-vs-prime-consumption tradeoffs in the coprime hypergraph.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** First formalize in Lean, compute exact optimal coprime sets for small n via weighted independent-set ILP to observe when k-prime-factor integers enter the maximizer, and attack the G(n) > H(n) - n^{1+o(1)} lower bound via explicit prime-pair greedy matching.
- **Links:** [erdosproblems.com/879](https://www.erdosproblems.com/879) · [erdosledger.com/problems/879](https://erdosledger.com/problems/879) · [erdosproblems.ai/problems/879](https://erdosproblems.ai/problems/879) · [erdosproblemaday.com/problem/879](https://erdosproblemaday.com/problem/879)

### <a id="problem-889"></a>Problem #889

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos889.erdos_889`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `3`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/889.lean` · **OEIS:** A401013, A401014
- **Subtopics:** Number theory · **Obstruction class:** `Multiplicative & Covering-System Structure`
- **Statement:** Asks whether $\max_{k\ge0}v(n,k)\to\infty$, where $v(n,k)$ counts the prime factors of $n+k$ that exceed $k$, that is, those dividing none of $n,n+1,\ldots,n+k-1$.
- **Why hard:** Showing max_{k>=0} v(n, k) -> ∞ as n -> ∞ (where v(n, k) counts prime factors of n + k exceeding k) asks whether every large n has some forward shift n + k with arbitrarily many prime factors > k — surprisingly hard because large k raises the threshold > k faster than normal omega(n + k) ~ log log n.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Notice we need k < p_1 < ... < p_M with p_1...p_M | n + k: for fixed M, if n + k is chosen via CRT/primorial-shifted multiples in [n, n + K], analyze how small k can be kept relative to the smallest prime factor of (n + k) using smooth/rough-number sieves.
- **Links:** [erdosproblems.com/889](https://www.erdosproblems.com/889) · [erdosledger.com/problems/889](https://erdosledger.com/problems/889) · [erdosproblems.ai/problems/889](https://erdosproblems.ai/problems/889) · [erdosproblemaday.com/problem/889](https://erdosproblemaday.com/problem/889) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/889.lean)

### <a id="problem-892"></a>Problem #892

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos #892 (unformalized)`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `2`
- **Prize:** — · **Formalized:** Unformalized · **OEIS:** None
- **Subtopics:** Number theory, Primitive sets · **Obstruction class:** `Characterization / Answer-Slot Ambiguity`
- **Statement:** Asks for a necessary and sufficient condition on an increasing sequence $(b_n)$ of integers for there to be a primitive sequence $(a_n)$, in which no term divides another, with $a_n\ll b_n$.
- **Why hard:** Finding necessary and sufficient conditions on an increasing sequence (b_n) so there exists a primitive sequence (a_n) with a_n << b_n (not yet in FC.; partial sufficient/necessary conditions such as ∑ 1/(b_n log b_n) < ∞ are known, while an exact iff characterization remains open).
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Formalize the statement in Lean first; attack the specific subquestion 'is this always possible if there are no non-trivial solutions to gcd(b_i, b_j) = b_k?' by testing for an explicit dense counterexample sequence (b_n) avoiding gcd(b_i, b_j) = b_k yet violating the Erdős primitive-set reciprocal bound ∑ 1/(a_n log a_n) <= C
- **Links:** [erdosproblems.com/892](https://www.erdosproblems.com/892) · [erdosledger.com/problems/892](https://erdosledger.com/problems/892) · [erdosproblems.ai/problems/892](https://erdosproblems.ai/problems/892) · [erdosproblemaday.com/problem/892](https://erdosproblemaday.com/problem/892)

### <a id="problem-893"></a>Problem #893

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos893.erdos_893`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `3`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/893.lean` · **OEIS:** A046801, A401468
- **Subtopics:** Number theory, Divisors · **Obstruction class:** `Multiplicative & Covering-System Structure`
- **Statement:** Asks whether $f(2n)/f(n)$ tends to a limit, where $f(n)=\sum_{k\le n}\tau(2^k-1)$ sums the divisor counts of $2^k-1$.
- **Why hard:** Deciding whether f(2n)/f(n) tends to a limit for f(n) = ∑_{k<=n} tau(2^k - 1) (divisor counts of Mersenne numbers; classical estimates show f(n) grows roughly like 2^{c n / log n} or irregularly depending on highly-composite k where 2^k - 1 collects huge products of cyclotomic factors Phi_d(2)).
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Check whether huge spikes at k = highly composite numbers (where tau(2^k - 1) >= 2^{tau(k) - 1}) actually make f(2n)/f(n) OSCILLATE wildly without converging — a prime candidate for a clean elementary disproof using Bang/Zsigmondy's theorem.
- **Links:** [erdosproblems.com/893](https://www.erdosproblems.com/893) · [erdosledger.com/problems/893](https://erdosledger.com/problems/893) · [erdosproblems.ai/problems/893](https://erdosproblems.ai/problems/893) · [erdosproblemaday.com/problem/893](https://erdosproblemaday.com/problem/893) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/893.lean)

### <a id="problem-912"></a>Problem #912

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos912.erdos_912`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `2`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/912.lean` · **OEIS:** A071626
- **Subtopics:** Number theory, Factorials · **Obstruction class:** `Analytic Prime-Distribution & Sieve Barrier`
- **Statement:** Asks for a proof that the number $h(n)$ of distinct exponents in the prime factorization of $n!$ satisfies $h(n)\sim c(n/\log n)^{1/2}$ for some $c>0$.
- **Why hard:** Proving the number h(n) of distinct prime exponents in n! satisfies h(n) ~ c (n / log n)^{1/2} (the exact order Θ((n / log n)^{1/2}) is established via Legendre's formula and PNT) requires resolving the exact constant contributed by both small primes p < √n and medium-prime gap multiplicities.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Decompose h(n) at threshold p = √n: primes p ∈ (√n, n] yield exponents floor(n/p) while p <= √n contribute at most pi(√n) ~ 2√n / log n; check whether sharp PNT with explicit error terms pins down the exact constant c in Lean.
- **Links:** [erdosproblems.com/912](https://www.erdosproblems.com/912) · [erdosledger.com/problems/912](https://erdosledger.com/problems/912) · [erdosproblems.ai/problems/912](https://erdosproblems.ai/problems/912) · [erdosproblemaday.com/problem/912](https://erdosproblemaday.com/problem/912) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/912.lean)

### <a id="problem-913"></a>Problem #913

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos913.erdos_913`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `5`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/913.lean` · **OEIS:** A359747
- **Subtopics:** Number theory · **Obstruction class:** `Multiplicative & Covering-System Structure`
- **Statement:** Asks whether there are infinitely many $n$ such that the prime factorization of $n(n+1)$ has all exponents distinct.
- **Why hard:** Asking for infinitely many n such that all prime exponents in n(n+1) = ∏ p_i^{k_i} are distinct (note: every prime exponent >= 1, so only at most one prime can divide n(n+1) to power 1, meaning n(n+1) = p · (powerful-like with distinct exponents >= 2)).
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Notice this forces BOTH n and n + 1 (except at most one prime factor of exponent 1) to be powerful numbers with pairwise distinct exponents — directly linking to Pell-equation solutions x^2 - d y^2 = ±1 (e.g., n = 2^a y^3, n + 1 = p z^2). Attack via Pell families + squarefree/prime-factor sieving.
- **Links:** [erdosproblems.com/913](https://www.erdosproblems.com/913) · [erdosledger.com/problems/913](https://erdosledger.com/problems/913) · [erdosproblems.ai/problems/913](https://erdosproblems.ai/problems/913) · [erdosproblemaday.com/problem/913](https://erdosproblemaday.com/problem/913) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/913.lean)

### <a id="problem-930"></a>Problem #930

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos930.erdos_930`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `3`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/930.lean` · **OEIS:** None
- **Subtopics:** Number theory · **Obstruction class:** `Multiplicative & Covering-System Structure`
- **Statement:** Asks whether, for every $r$, there is a $k$ such that the product of all integers in any $r$ disjoint intervals of consecutive integers, each of length at least $k$, is never a perfect power.
- **Why hard:** Generalizing Erdős–Selfridge (one interval of length >= 2 is never a perfect power) to r disjoint intervals of length >= k: Erdős–Graham conjectured no perfect power occurs for k >= k_0(r), blocked because cancelling odd-exponent primes across r separate intervals breaks the unique-large-prime Sylvester–Schur argument.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Attack r = 2 (two disjoint intervals of length >= k) via Baker/Thue/hyperelliptic bounds and Sylvester–Schur prime-excess counting (showing two intervals of length k contain > 2k/(something) primes > k that cannot all pair up with matching exponents mod l).
- **Links:** [erdosproblems.com/930](https://www.erdosproblems.com/930) · [erdosledger.com/problems/930](https://erdosledger.com/problems/930) · [erdosproblems.ai/problems/930](https://erdosproblems.ai/problems/930) · [erdosproblemaday.com/problem/930](https://erdosproblemaday.com/problem/930) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/930.lean)

### <a id="problem-933"></a>Problem #933

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos933.erdos_933`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `4`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/933.lean` · **OEIS:** A401022
- **Subtopics:** Number theory · **Obstruction class:** `Diophantine Approximation & Irrationality Barrier`
- **Statement:** Asks whether the largest divisor of $n(n+1)$ built only from the primes 2 and 3 exceeds every fixed multiple of $n\log n$ for suitable $n$.
- **Why hard:** Proving limsup_{n->∞} (2^k 3^l) / (n log n) = ∞ where 2^k 3^l is the {2, 3}-smooth part of n(n + 1): setting n = 2^{2·3^m} - 1 achieves Θ(n log n) via Lifting the Exponent, while beating n log n by an unbounded factor requires solutions n = x·2^k = y·3^l - 1 with x y = o(n / log n), i.e., sharp Diophantine approximations to log 3 / log 2.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Analyze continued-fraction convergents of log 3 / log 2 (plus 2-adic/3-adic lifting on a·2^k - b·3^l = ±1 with small a, b) to test whether Mahler/Baker bounds permit or force infinitely many ratios exceeding ω(1) · n log n.
- **Links:** [erdosproblems.com/933](https://www.erdosproblems.com/933) · [erdosledger.com/problems/933](https://erdosledger.com/problems/933) · [erdosproblems.ai/problems/933](https://erdosproblems.ai/problems/933) · [erdosproblemaday.com/problem/933](https://erdosproblemaday.com/problem/933) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/933.lean)

### <a id="problem-938"></a>Problem #938

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos938.erdos_938`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `4`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/938.lean` · **OEIS:** A001694, A076446
- **Subtopics:** Number theory, Powerful numbers, powerful · **Obstruction class:** `Multiplicative & Covering-System Structure`
- **Statement:** Asks whether only finitely many runs of three consecutive powerful numbers (integers divisible by the square of each of their prime factors) are equally spaced.
- **Why hard:** Asking whether only finitely many 3-term arithmetic progressions of CONSECUTIVE powerful numbers exist (even ruling out arbitrary 3-term APs of powerful numbers hits abc / Fermat-type genus-high curves, while consecutive terms add a short-interval constraint).
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Connect to consecutive-powerful density (#365, #942) and abc: prove finiteness conditionally on abc (clean Lean reduction), and search computationally for all small consecutive powerful 3-APs (checking whether any exist at all beyond trivial small examples).
- **Links:** [erdosproblems.com/938](https://www.erdosproblems.com/938) · [erdosledger.com/problems/938](https://erdosledger.com/problems/938) · [erdosproblems.ai/problems/938](https://erdosproblems.ai/problems/938) · [erdosproblemaday.com/problem/938](https://erdosproblemaday.com/problem/938) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/938.lean)

### <a id="problem-939"></a>Problem #939

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `partial-claim` · **Target clause:** `Erdos939.erdos_939`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `4`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/939.lean` · **OEIS:** A297867, A036966
- **Subtopics:** Number theory, Powerful numbers, powerful · **Obstruction class:** `Multiplicative & Covering-System Structure`
- **Statement:** Asks whether, for $r\geq 4$, a sum of $r-2$ coprime $r$-powerful numbers can be $r$-powerful and if so only finitely often, and whether $a+b=c$ has infinitely many coprime 3-powerful solutions. The $r=3$ question is answered, open PR#11480 claims no solution at $r=4$, and an erdosproblems.ai entry claims existence for $r\ge5$, leaving finiteness at $r\ge5$ open.
- **Why hard:** Coprime sums of r - 2 r-powerful numbers equaling an r-powerful number: r = 3 is settled in the literature, open FormalConjectures `PR#11480` (Dec 2026) claims impossibility at r = 4, and erdosproblems.ai records an existence claim for r >= 5 — leaving finiteness at r >= 5 open.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Audit the Dec 2026 `r = 4` claim (`PR#11480`) and the `r >= 5` existence claim on erdosproblems.ai before starting; focus any new work solely on the remaining open finiteness question for r = 5 (or formalizing/checking existing claims).
- **Alert (⚠️):** Partial-claim alert (verified 2026-12-30): open FormalConjectures PR#11480 (https://github.com/google-deepmind/formal-conjectures/pull/11480) claims full r = 4 exclusion, and erdosproblems.ai (https://erdosproblems.ai/problems/939) notes an r >= 5 existence claim; finiteness for r >= 5 remains open.
- **Links:** [erdosproblems.com/939](https://www.erdosproblems.com/939) · [erdosledger.com/problems/939](https://erdosledger.com/problems/939) · [erdosproblems.ai/problems/939](https://erdosproblems.ai/problems/939) · [erdosproblemaday.com/problem/939](https://erdosproblemaday.com/problem/939) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/939.lean)

### <a id="problem-940"></a>Problem #940

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos940.erdos_940`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `4`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/940.lean` · **OEIS:** None
- **Subtopics:** Number theory, Powerful numbers, powerful · **Obstruction class:** `Multiplicative & Covering-System Structure`
- **Statement:** Asks, for $r\geq 3$, whether infinitely many integers are not a sum of at most $r$ numbers divisible by the $r$th power of each of their prime factors, and whether the integers that are such sums have density $0$.
- **Why hard:** Showing sums of <= r r-powerful numbers (for r >= 3) have density 0 and miss infinitely many integers is blocked because r-powerful numbers up to x have count ~ c_r x^{1/r}, making r-fold sums sit right at the critical counting threshold x^{r · (1/r)} = x (analogous to Waring at the critical exponent #322).
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Check whether Heath-Brown's counting of r-powerful numbers with small squarefree-core factors (note: every r-powerful number is a^r b^{r+1}...) allows a circle-method / large-sieve density-zero proof for r = 3 first, or search for modular obstructions.
- **Links:** [erdosproblems.com/940](https://www.erdosproblems.com/940) · [erdosledger.com/problems/940](https://erdosledger.com/problems/940) · [erdosproblems.ai/problems/940](https://erdosproblems.ai/problems/940) · [erdosproblemaday.com/problem/940](https://erdosproblemaday.com/problem/940) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/940.lean)

### <a id="problem-942"></a>Problem #942

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos942.erdos_942`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `5`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/942.lean` · **OEIS:** A119241, A119242
- **Subtopics:** Number theory, Powerful numbers, powerful · **Obstruction class:** `Multiplicative & Covering-System Structure`
- **Statement:** Asks for estimates of the number $h(n)$ of powerful integers in $[n^2,(n+1)^2)$, in particular whether some $c>0$ gives $h(n)<(\log n)^{c+o(1)}$ for all $n$ and $h(n)>(\log n)^{c-o(1)}$ for infinitely many $n$.
- **Why hard:** Estimating the count h(n) of powerful integers in [n^2, (n+1)^2) (conjectured max ~ (log n)^{c + o(1)}) asks how many solutions a^2 b^3 ∈ [n^2, (n+1)^2) can cluster inside a single square-gap interval — tied directly to smooth/Pell approximations to √b.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Use Baker's linear forms / Thue-inequality bounds on |a^2 b^3 - n^2| < 2n + 1 to tighten upper bounds on h(n), and construct CRT/Pell-stacked intervals [n^2, (n+1)^2) with many small-b powerful multiples to sharpen the lower exponent c.
- **Links:** [erdosproblems.com/942](https://www.erdosproblems.com/942) · [erdosledger.com/problems/942](https://erdosledger.com/problems/942) · [erdosproblems.ai/problems/942](https://erdosproblems.ai/problems/942) · [erdosproblemaday.com/problem/942](https://erdosproblemaday.com/problem/942) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/942.lean)

### <a id="problem-945"></a>Problem #945

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos945.erdos_945`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `4`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/945.lean` · **OEIS:** A048892
- **Subtopics:** Number theory, Divisors · **Obstruction class:** `Multiplicative & Covering-System Structure`
- **Statement:** Asks for an estimate of the longest run of consecutive integers up to $x$ with all divisor counts distinct, and whether, for some constant $C>0$, every interval $[x,x+(\log x)^C]$ with $x$ large repeats a divisor count.
- **Why hard:** Bounding the longest run F(x) of consecutive integers <= x with pairwise distinct divisor counts tau(n+1), ..., tau(n+k) (conjectured F(x) <= (log x)^{O(1)}) pits normal-order concentration of tau(m) around (log x)^{log 2} against rare abnormally large divisor counts that can pad out distinct runs.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Bound the number of abnormal integers with tau(m) > (log x)^C inside any short interval [x, x + L] via smooth-divisor / Halberstam–Richert estimates, then apply pigeonhole over the normal-order values to attempt a polylog upper bound on F(x).
- **Links:** [erdosproblems.com/945](https://www.erdosproblems.com/945) · [erdosledger.com/problems/945](https://erdosledger.com/problems/945) · [erdosproblems.ai/problems/945](https://erdosproblems.ai/problems/945) · [erdosproblemaday.com/problem/945](https://erdosproblemaday.com/problem/945) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/945.lean)

### <a id="problem-951"></a>Problem #951

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos951.erdos_951`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `3`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/951.lean` · **OEIS:** None
- **Subtopics:** Number theory · **Obstruction class:** `Diophantine Approximation & Irrationality Barrier`
- **Statement:** Asks whether every real sequence $1<a_1<a_2<\cdots$ whose products $\prod_i a_i^{k_i}$ for different exponent tuples differ by at least $1$ satisfies $\#\{a_i\le x\}\le\pi(x)$. The quantifier over $x$ is implicit, and the readings for every $x$ and for all large $x$ are separate parts.
- **Why hard:** Beurling generalized primes with >= 1 separation between all distinct power-products (|∏ a_i^{k_i} - ∏ a_j^{l_j}| >= 1): proving #{a_i <= x} <= pi(x) tests whether the actual primes maximize counting density among 1-separated multiplicative semigroups — delicate because real a_i can pack tighter than integers at small x
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Check BOTH quantifiers carefully (`for all x` vs `for all large x`): test small-x real optimization (can 4 real numbers <= 7 have all products >= 1 apart? e.g., a_1 = 2, a_2 = 3, a_3 = 5, a_4 = 7 vs shifted reals like 1.5, 2.5, ...) to try refuting the `for all x` reading in Lean.
- **Links:** [erdosproblems.com/951](https://www.erdosproblems.com/951) · [erdosledger.com/problems/951](https://erdosledger.com/problems/951) · [erdosproblems.ai/problems/951](https://erdosproblems.ai/problems/951) · [erdosproblemaday.com/problem/951](https://erdosproblemaday.com/problem/951) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/951.lean)

### <a id="problem-955"></a>Problem #955

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos955.erdos_955`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `2`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/955.lean` · **OEIS:** None
- **Subtopics:** Number theory · **Obstruction class:** `Multiplicative & Covering-System Structure`
- **Statement:** Asks whether every set $A$ of density zero has a preimage $s^{-1}(A)$ of density zero, where $s(n)=\sigma(n)-n$ is the sum of proper divisors. Known results cover the primes, sums of two squares, integers with unusually many prime factors, palindromes, and sparse and missing-digit sets.
- **Why hard:** Showing preimages s^{-1}(A) of every density-0 set A under aliquot sum s(n) = sigma(n) - n also have density 0 (established in the literature for primes, sums of two squares, and smooth/rough/missing-digit sets) requires ruling out pathological density-0 sets A that concentrate on the exact high-multiplicity peaks of s(n).
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Extend known distribution estimates for s(n) on rough/prime-times-smooth integers to broaden the class of zero-density sets A with d(s^{-1}(A)) = 0, or search for a counterexample density-0 set A built from high-multiplicity values of s(2pq).
- **Links:** [erdosproblems.com/955](https://www.erdosproblems.com/955) · [erdosledger.com/problems/955](https://erdosledger.com/problems/955) · [erdosproblems.ai/problems/955](https://erdosproblems.ai/problems/955) · [erdosproblemaday.com/problem/955](https://erdosproblemaday.com/problem/955) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/955.lean)

### <a id="problem-975"></a>Problem #975

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos975.erdos_975`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `3`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/975.lean` · **OEIS:** A147807
- **Subtopics:** Number theory, Divisors, Polynomials · **Obstruction class:** `Analytic Prime-Distribution & Sieve Barrier`
- **Statement:** Asks whether, for an irreducible nonconstant $f\in\mathbb{Z}[x]$ with $f(n)\ge 1$ for large $n$, there is a constant $c=c(f)>0$ with $\sum_{n\le X}\tau(f(n))\sim cX\log X$.
- **Why hard:** Proving ∑_{n<=X} tau(f(n)) ~ c(f) X log X for every irreducible polynomial f ∈ Z[x] (established asymptotically for deg f <= 2, while the exact order Θ(X log X) holds for all degrees) stalls at degree >= 3 because divisors d ~ X^{d/2} exceed the level of distribution of polynomial congruences f(n) ≡ 0 mod d.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Focus strictly on deg f = 3 (cubic polynomials, e.g., n^3 + 2, where divisors up to X^{3/2} sit just beyond the linear range X) using Hooley's determinant / Bombieri–Pila / exponential-sum techniques.
- **Links:** [erdosproblems.com/975](https://www.erdosproblems.com/975) · [erdosledger.com/problems/975](https://erdosledger.com/problems/975) · [erdosproblems.ai/problems/975](https://erdosproblems.ai/problems/975) · [erdosproblemaday.com/problem/975](https://erdosproblemaday.com/problem/975) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/975.lean)

### <a id="problem-976"></a>Problem #976

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos976.erdos_976`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `4`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/976.lean` · **OEIS:** None
- **Subtopics:** Number theory · **Obstruction class:** `Analytic Prime-Distribution & Sieve Barrier`
- **Statement:** Asks for estimates of the greatest prime factor $F_f(n)$ of $\prod_{m\le n}f(m)$ for an irreducible polynomial $f$, in particular whether $F_f(n)\gg n^{1+c}$ for some $c>0$.
- **Why hard:** Bounding the greatest prime factor F_f(n) of ∏_{m<=n} f(m) for irreducible deg-d polynomial f (sieve bounds reach n^{1 + c} for quadratics, up to n^{1.279} for n^2 + 1, while general deg d >= 3 stalls at n exp((log n)^c) or n (log n)^c).
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Treat deg d >= 3 as a level-of-distribution sieve frontier; focus on incremental exponent improvements for deg 2 (beyond n^{1.279}) or proving n^{1+c} for specific solvable cubics.
- **Links:** [erdosproblems.com/976](https://www.erdosproblems.com/976) · [erdosledger.com/problems/976](https://erdosledger.com/problems/976) · [erdosproblems.ai/problems/976](https://erdosproblems.ai/problems/976) · [erdosproblemaday.com/problem/976](https://erdosproblemaday.com/problem/976) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/976.lean)

### <a id="problem-983"></a>Problem #983

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `main-claimed` · **Target clause:** `Erdos983.erdos_983.parts.ii`
- **Statuses:** Ledger `partial` · `teorth` `open` · `erdosproblems.ai` `solved` · EPAD submissions: `2`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/983.lean` · **OEIS:** A400042
- **Subtopics:** Number theory · **Obstruction class:** `Multiplicative & Covering-System Structure`
- **Statement:** Asks for estimates of the least $r=f(k,n)$ such that every $k$-element subset of $\{1,\ldots,n\}$ has more than $r$ members divisible only by primes from some set of $r$ primes, and whether $2\pi(n^{1/2})-f(\pi(n)+1,n)\to\infty$.
- **Why hard:** For least r = f(k, n) forcing > r members of any k-subset of {1..n} to be smooth over r primes, the clause 2 pi(√n) - f(pi(n)+1, n) -> ∞ was disproved (erdosproblems.ai marks solved/disproved), leaving general estimates of f(k, n) for pi(n) + 1 < k = o(n) open.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Audit the disproof on erdosproblems.ai first; focus any new work solely on estimating f(k, n) in the sparse intermediate regime pi(n) + 1 < k = o(n) via bipartite prime-support graph matching.
- **Alert (⚠️):** Cross-tracker alert (verified 2026-12-30): erdosproblems.ai (https://erdosproblems.ai/problems/983) marks 'solved/disproved' for 2 pi(sqrt(n)) - f(pi(n)+1, n) -> infinity; Erdos Ledger keeps 'partial' because general estimates of f(k, n) remain open.
- **Links:** [erdosproblems.com/983](https://www.erdosproblems.com/983) · [erdosledger.com/problems/983](https://erdosledger.com/problems/983) · [erdosproblems.ai/problems/983](https://erdosproblems.ai/problems/983) · [erdosproblemaday.com/problem/983](https://erdosproblemaday.com/problem/983) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/983.lean)

### <a id="problem-1003"></a>Problem #1003

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos1003.erdos_1003`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `3`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/1003.lean` · **OEIS:** A001274
- **Subtopics:** Number theory · **Obstruction class:** `Multiplicative & Covering-System Structure`
- **Statement:** Asks whether $\phi(n)=\phi(n+1)$ for infinitely many $n$, where $\phi$ is Euler's totient function.
- **Why hard:** Asking for infinitely many solutions to phi(n) = phi(n + 1) (known results prove infinitely many n with phi(n) = phi(n + k) for SOME fixed shift k, and massive computational searches find millions of solutions up to 10^{12}, yet fixing k = 1 requires simultaneous prime-factor cancellations across n and n + 1).
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Check whether Schinzel-conditional parametric families (e.g., n = 2·3·p, n+1 = q·r with aligned totients) yield clean conditional proofs, or explore Maynard-style bounded-gap lifts to small fixed shifts k.
- **Links:** [erdosproblems.com/1003](https://www.erdosproblems.com/1003) · [erdosledger.com/problems/1003](https://erdosledger.com/problems/1003) · [erdosproblems.ai/problems/1003](https://erdosproblems.ai/problems/1003) · [erdosproblemaday.com/problem/1003](https://erdosproblemaday.com/problem/1003) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1003.lean)

### <a id="problem-1004"></a>Problem #1004

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos1004.erdos_1004`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `5`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/1004.lean` · **OEIS:** A079008
- **Subtopics:** Number theory · **Obstruction class:** `Multiplicative & Covering-System Structure`
- **Statement:** Asks whether, for every fixed $c>0$ and all large $x$, some $n\le x$ has the values $\phi(n+k)$ distinct for $1\le k\le(\log x)^c$.
- **Why hard:** Finding n <= x with phi(n + 1), ..., phi(n + L) all distinct for L = (log x)^c is the totient analogue of #945, requiring upper bounds on shifted totient collisions phi(n + i) = phi(n + j) summed across all 1 <= i < j <= L.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Apply Ford's upper bounds on shifted totient collision counts #{n <= x : phi(n + i) = phi(n + j)} with a first-moment alteration over n <= x to determine how large an explicit exponent c in (log x)^c can be proved unconditionally.
- **Links:** [erdosproblems.com/1004](https://www.erdosproblems.com/1004) · [erdosledger.com/problems/1004](https://erdosledger.com/problems/1004) · [erdosproblems.ai/problems/1004](https://erdosproblems.ai/problems/1004) · [erdosproblemaday.com/problem/1004](https://erdosproblemaday.com/problem/1004) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1004.lean)

### <a id="problem-1052"></a>Problem #1052

- **Tier:** `Tier B (Targeted Structural / Computational)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos1052.erdos_1052`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `4`
- **Prize:** $10 · **Formalized:** `FormalConjectures/ErdosProblems/1052.lean` · **OEIS:** A002827
- **Subtopics:** Number theory · **Obstruction class:** `Multiplicative & Covering-System Structure`
- **Statement:** Asks whether there are only finitely many unitary perfect numbers, the integers $n$ equal to the sum of their proper divisors $d$ with $(d,n/d)=1$.
- **Why hard:** Finitude of unitary perfect numbers (only 5 known: 6, 60, 90, 87360, and a 24-digit number; classical parity and 2-adic/3-adic constraints prove all unitary perfect numbers are even): proving finiteness requires ruling out gigantic cascades of Fermat/Mersenne-like prime divisors p^a + 1 = 2^b m.
- **Technical lever:** Bounded computational, algebraic, or structural sub-problem lever (see strategy_forward).
- **Strategy forward:** Run targeted branching search over unitary divisor trees (exploiting the rigid parity constraint on ∑_{p^a || n} (1 + p^{-a}) = 2) to either discover a 6th unitary perfect number or prove structural upper bounds on prime-factor counts under extra hypotheses.
- **Links:** [erdosproblems.com/1052](https://www.erdosproblems.com/1052) · [erdosledger.com/problems/1052](https://erdosledger.com/problems/1052) · [erdosproblems.ai/problems/1052](https://erdosproblems.ai/problems/1052) · [erdosproblemaday.com/problem/1052](https://erdosproblemaday.com/problem/1052) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1052.lean)

### <a id="problem-1053"></a>Problem #1053

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos1053.erdos_1053`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `1`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/1053.lean` · **OEIS:** A007539
- **Subtopics:** Number theory · **Obstruction class:** `Multiplicative & Covering-System Structure`
- **Statement:** Asks whether every $k$ with $\sigma(n)=kn$ must satisfy $k=o(\log\log n)$.
- **Why hard:** Showing k = sigma(n)/n = o(log log n) for k-perfect (multiperfect) numbers n (note: Grönwall's theorem gives sigma(n)/n <= (e^γ + o(1)) log log n for ALL n, so this asks whether EXACT integrality sigma(n) = k n prevents approaching the Grönwall primorial ceiling).
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Analyze the exact prime-factor divisibility constraints forced by k | sigma(n) when sigma(n)/n >= c log log n (which requires n to be divisible by almost all primes up to (log n)^c, forcing huge 2-adic/small-prime powers in sigma(n) = k n).
- **Links:** [erdosproblems.com/1053](https://www.erdosproblems.com/1053) · [erdosledger.com/problems/1053](https://erdosledger.com/problems/1053) · [erdosproblems.ai/problems/1053](https://erdosproblems.ai/problems/1053) · [erdosproblemaday.com/problem/1053](https://erdosproblemaday.com/problem/1053) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1053.lean)

### <a id="problem-1056"></a>Problem #1056

- **Tier:** `Tier B (Targeted Structural / Computational)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos1056.erdos_1056`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `2`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/1056.lean` · **OEIS:** A060427
- **Subtopics:** Number theory · **Obstruction class:** `Multiplicative & Covering-System Structure`
- **Statement:** Asks whether, for every $k\geq 2$, there are a prime $p$ and $k$ consecutive intervals of integers whose products are each congruent to 1 modulo $p$.
- **Why hard:** Finding for every k >= 2 a prime p and k consecutive integer intervals I_1, ..., I_k each having product ≡ 1 mod p (known computationally up to k = 14 via Andersen; only 2 EPAD submissions and clean modular-factorial structure).
- **Technical lever:** Bounded computational, algebraic, or structural sub-problem lever (see strategy_forward).
- **Strategy forward:** Test structural algebraic/polynomial lifts (choosing p dividing a cyclotomic/polynomial factor of factorial ratios, or searching for small-length equal-product consecutive blocks over F_p via C++/CRT) to construct parametric infinite families covering arbitrary k.
- **Links:** [erdosproblems.com/1056](https://www.erdosproblems.com/1056) · [erdosledger.com/problems/1056](https://erdosledger.com/problems/1056) · [erdosproblems.ai/problems/1056](https://erdosproblems.ai/problems/1056) · [erdosproblemaday.com/problem/1056](https://erdosproblemaday.com/problem/1056) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1056.lean)

### <a id="problem-1060"></a>Problem #1060

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `partial-claim` · **Target clause:** `Erdos1060.erdos_1060.parts.i / Erdos1060.erdos_1060.parts.ii`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `8`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/1060.lean` · **OEIS:** A327153
- **Subtopics:** Number theory · **Obstruction class:** `Multiplicative & Covering-System Structure`
- **Statement:** Asks whether the number $f(n)$ of solutions $k$ of $k\sigma(k)=n$ satisfies $f(n)\le n^{o(1/\log\log n)}$, or perhaps even $f(n)\le(\log n)^{O(1)}$.
- **Why hard:** Bounding the number f(n) of solutions to k sigma(k) = n by n^(o(1 / log log n)) or (log n)^(O(1)): a conditional Lean 4 result (Dec 2026, spiderduckpig/erdos-1060-lean) settles a bound conditionally on a Bateman-Horn instance, while unconditional bounds remain open.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Audit `spiderduckpig/erdos-1060-lean` first; attack the weaker n^{o(1/log log n)} bound unconditionally by bounding how many distinct k can share the same smooth-vs-rough factor split of k sigma(k) = n.
- **Alert (⚠️):** Partial-claim alert (verified 2026-12-30): conditional Lean 4 result published Dec 2026 (https://github.com/spiderduckpig/erdos-1060-lean, conditional on Bateman-Horn); unconditional bounds remain open.
- **Links:** [erdosproblems.com/1060](https://www.erdosproblems.com/1060) · [erdosledger.com/problems/1060](https://erdosledger.com/problems/1060) · [erdosproblems.ai/problems/1060](https://erdosproblems.ai/problems/1060) · [erdosproblemaday.com/problem/1060](https://erdosproblemaday.com/problem/1060) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1060.lean)

### <a id="problem-1061"></a>Problem #1061

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `main-claimed` · **Target clause:** `Erdos1061.erdos_1061`
- **Statuses:** Ledger `partial` · `teorth` `open` · `erdosproblems.ai` `solved` · EPAD submissions: `2`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/1061.lean` · **OEIS:** A110177
- **Subtopics:** Number theory · **Obstruction class:** `Multiplicative & Covering-System Structure`
- **Statement:** A disproof listed on erdosproblems.ai shows that the number of solutions of $\sigma(a)+\sigma(b)=\sigma(a+b)$ with $a+b\le x$ grows faster than $x(\log x)^R$ for every fixed $R>0$. This rules out a linear asymptotic.
- **Why hard:** Counting solutions to sigma(a) + sigma(b) = sigma(a + b) with a + b <= x: the linear conjecture ~ c x was disproved (proving > x (log x)^R; marked solved/disproved on erdosproblems.ai), while Erdos Ledger keeps 'partial' for the sharp asymptotic order.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Audit the > x (log x)^R disproof on erdosproblems.ai first; focus any new work solely on tightening upper/lower exponents between x (log x)^R and x^{1+c} via multiplicative-additive divisor-sum energy.
- **Alert (⚠️):** Cross-tracker alert (verified 2026-12-30): erdosproblems.ai (https://erdosproblems.ai/problems/1061) marks 'solved/disproved' for ~ c x (proving > x (log x)^R); Erdos Ledger keeps 'partial' because the sharp asymptotic count remains open.
- **Links:** [erdosproblems.com/1061](https://www.erdosproblems.com/1061) · [erdosledger.com/problems/1061](https://erdosledger.com/problems/1061) · [erdosproblems.ai/problems/1061](https://erdosproblems.ai/problems/1061) · [erdosproblemaday.com/problem/1061](https://erdosproblemaday.com/problem/1061) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1061.lean)

### <a id="problem-1063"></a>Problem #1063

- **Tier:** `Tier B (Targeted Structural / Computational)` · **Claim state:** `partial-claim` · **Target clause:** `Exact values of n_k for k >= 6 and sharp growth of n_k (unformalized in 1063.lean@384a0d0e; upper-bound clause solved upstream)`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `4`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/1063.lean` · **OEIS:** A389360
- **Subtopics:** Number theory · **Obstruction class:** `Multiplicative & Covering-System Structure`
- **Statement:** Asks for an estimate of the least $n\ge2k$ such that $n-i$ divides $\binom{n}{k}$ for all but one $0\le i<k$.
- **Why hard:** Estimating the least n_k >= 2k such that (n - i) | C(n, k) for all but one 0 <= i < k (existence of n_k is established along with n_2 = 4, n_3 = 6, n_4 = 9, n_5 = 12, ..., and PALOMAR-2026-12-10-000006 formalizes erdos_1063.better_upper; closely tied to smooth-factor distribution of k! and Kummer carries).
- **Technical lever:** Bounded computational, algebraic, or structural sub-problem lever (see strategy_forward).
- **Strategy forward:** Compute exact n_k for larger k via fast prime-power divisibility search to pin down the empirical growth rate (exponential vs sub-exponential in k), and tighten upper/lower bounds via Chebyshev/LCM bounds on lcm(1..k).
- **Alert (⚠️):** Partial-claim alert (verified 2026-12-30): FormalConjectures/ErdosProblems/1063.lean (https://github.com/google-deepmind/formal-conjectures/blob/384a0d0e79b08027ae992a3feda8fa75c794806a/FormalConjectures/ErdosProblems/1063.lean) marks erdos_1063.better_upper as research solved (PALOMAR-2026-12-10-000006, https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-10-000006&version=1); exact small values n(k) for k >= 6 remain open.
- **Links:** [erdosproblems.com/1063](https://www.erdosproblems.com/1063) · [erdosledger.com/problems/1063](https://erdosledger.com/problems/1063) · [erdosproblems.ai/problems/1063](https://erdosproblems.ai/problems/1063) · [erdosproblemaday.com/problem/1063](https://erdosproblemaday.com/problem/1063) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1063.lean)

### <a id="problem-1072"></a>Problem #1072

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos1072.erdos_1072.parts.i / Erdos1072.erdos_1072.parts.ii`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `4`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/1072.lean` · **OEIS:** A073944, A072937, A154554
- **Subtopics:** Number theory · **Obstruction class:** `Multiplicative & Covering-System Structure`
- **Statement:** Asks, for $f(p)$ the least $n$ with $p\mid n!+1$, whether $f(p)=p-1$ for infinitely many primes $p$ and whether $f(p)/p\to 0$ for almost all $p$.
- **Why hard:** For least n = f(p) with p | n! + 1 (Wilson's theorem gives f(p) <= p - 1), proving f(p) = p - 1 infinitely often (primes where no smaller factorial hits -1 mod p) and f(p)/p -> 0 for almost all p requires pseudorandomness of factorials mod p (directly coupled to #478).
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Notice f(p)/p -> 0 for almost all p is much more accessible than f(p) = p - 1 i.o.: sum over n <= ε p the number of prime divisors p > n/ε of n! + 1 (using average-order prime-factor bounds on n! + 1) to see if almost-all coverage can be pushed.
- **Links:** [erdosproblems.com/1072](https://www.erdosproblems.com/1072) · [erdosledger.com/problems/1072](https://erdosledger.com/problems/1072) · [erdosproblems.ai/problems/1072](https://erdosproblems.ai/problems/1072) · [erdosproblemaday.com/problem/1072](https://erdosproblemaday.com/problem/1072) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1072.lean)

### <a id="problem-1073"></a>Problem #1073

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos1073.erdos_1073`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `4`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/1073.lean` · **OEIS:** A256519
- **Subtopics:** Number theory · **Obstruction class:** `Multiplicative & Covering-System Structure`
- **Statement:** Asks whether the number $A(x)$ of composite $u<x$ dividing $n!+1$ for some $n$ satisfies $A(x)\le x^{o(1)}$.
- **Why hard:** Showing the count A(x) of composite u < x dividing n! + 1 for some n satisfies A(x) <= x^{o(1)} (Hardy–Subbarao / Erdős) requires ruling out abundant composite factors u = p q dividing the SAME n! + 1 (which forces f(p) = f(q) or higher factorial collisions).
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Attack via counting pairs (u, n) with u | n! + 1, u < x (note n < u, and every prime factor p | u satisfies p > n, so u has all prime factors > n); bound small-n vs large-n regimes using smooth/rough divisor counts.
- **Links:** [erdosproblems.com/1073](https://www.erdosproblems.com/1073) · [erdosledger.com/problems/1073](https://erdosledger.com/problems/1073) · [erdosproblems.ai/problems/1073](https://erdosproblems.ai/problems/1073) · [erdosproblemaday.com/problem/1073](https://erdosproblemaday.com/problem/1073) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1073.lean)

### <a id="problem-1074"></a>Problem #1074

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos1074.erdos_1074.parts.i / Erdos1074.erdos_1074.parts.ii / Erdos1074.erdos_1074.parts.iii / Erdos1074.erdos_1074.parts.iv`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `5`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/1074.lean` · **OEIS:** A063980, A064164
- **Subtopics:** Number theory · **Obstruction class:** `Multiplicative & Covering-System Structure`
- **Statement:** Asks whether the set of $m$ such that $m!+1$ has a prime factor $p\not\equiv1\pmod m$, and the set of primes arising this way (Pillai primes, as a proportion of all primes), have densities, and what they are.
- **Why hard:** Existence and exact value of the density of m with a prime p ≢ 1 mod m dividing m! + 1 (and density of Pillai primes p | m! + 1 with p ≢ 1 mod m) depends on uniform equidistribution of factorial residues mod p (coupled to #478 and #1072).
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Compute high-precision empirical densities of both sets up to large bounds to test the 1 - 1/e random-model heuristic, and study conditional density proofs under factorial-equidistribution hypotheses.
- **Links:** [erdosproblems.com/1074](https://www.erdosproblems.com/1074) · [erdosledger.com/problems/1074](https://erdosledger.com/problems/1074) · [erdosproblems.ai/problems/1074](https://erdosproblems.ai/problems/1074) · [erdosproblemaday.com/problem/1074](https://erdosproblemaday.com/problem/1074) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1074.lean)

### <a id="problem-1093"></a>Problem #1093

- **Tier:** `Tier B (Targeted Structural / Computational)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos1093.erdos_1093.parts.i / Erdos1093.erdos_1093.parts.ii`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `4`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/1093.lean` · **OEIS:** None
- **Subtopics:** Number theory, Binomial coefficients · **Obstruction class:** `Multiplicative & Covering-System Structure`
- **Statement:** Asks whether infinitely many $\binom{n}{k}$ with $n\ge 2k$ have deficiency $1$, and whether only finitely many have deficiency $>1$. The deficiency, defined when no prime $p\le k$ divides $\binom{n}{k}$, counts those of $n,\ldots,n-k+1$ whose prime factors are all at most $k$.
- **Why hard:** Deficiency of C(n, k) (n >= 2k, no prime p <= k divides C(n, k); counts k-smooth terms among n, ..., n - k + 1): asks for infinitely many with deficiency 1 and only finitely many with deficiency > 1, where deficiency > 1 examples are extraordinarily rare.
- **Technical lever:** Bounded computational, algebraic, or structural sub-problem lever (see strategy_forward).
- **Strategy forward:** Run fast Kummer-carry and k-smooth searches to catalog deficiency-1 and deficiency->1 binomial coefficients, and test whether Pell/smooth-power identities generate an unconditional infinite family of deficiency-1 examples.
- **Links:** [erdosproblems.com/1093](https://www.erdosproblems.com/1093) · [erdosledger.com/problems/1093](https://erdosledger.com/problems/1093) · [erdosproblems.ai/problems/1093](https://erdosproblems.ai/problems/1093) · [erdosproblemaday.com/problem/1093](https://erdosproblemaday.com/problem/1093) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1093.lean)

### <a id="problem-1094"></a>Problem #1094

- **Tier:** `Tier B (Targeted Structural / Computational)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos1094.erdos_1094`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `5`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/1094.lean` · **OEIS:** None
- **Subtopics:** Number theory, Binomial coefficients · **Obstruction class:** `Multiplicative & Covering-System Structure`
- **Statement:** Asks whether, for all $n\ge 2k$ with only finitely many exceptions, the least prime factor of $\binom{n}{k}$ is at most $\max(n/k,k)$.
- **Why hard:** Falsifiable-style finite-exception conjecture: for all n >= 2k with finitely many exceptions, the least prime factor of C(n, k) is <= max(n/k, k) (Erdős–Lacampagne–Selfridge; verified across huge ranges with only ~12 known sporadic exceptions like C(62, 6), C(959, 56), ...).
- **Technical lever:** Bounded computational, algebraic, or structural sub-problem lever (see strategy_forward).
- **Strategy forward:** Dual-track: (1) extend high-speed Kummer-carry search to hunt for large exceptions (testing whether an infinite parametric family of exceptions exists); (2) combine Ecklund–Erdős–Selfridge / Granville–Ramare smooth-binomial bounds to tighten proved regimes.
- **Links:** [erdosproblems.com/1094](https://www.erdosproblems.com/1094) · [erdosledger.com/problems/1094](https://erdosledger.com/problems/1094) · [erdosproblems.ai/problems/1094](https://erdosproblems.ai/problems/1094) · [erdosproblemaday.com/problem/1094](https://erdosproblemaday.com/problem/1094) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1094.lean)

### <a id="problem-1095"></a>Problem #1095

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos1095.erdos_1095`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `2`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/1095.lean` · **OEIS:** A003458
- **Subtopics:** Number theory, Binomial coefficients · **Obstruction class:** `Multiplicative & Covering-System Structure`
- **Statement:** Asks for an estimate of $g(k)$, the smallest $n>k+1$ for which every prime factor of $\binom{n}{k}$ exceeds $k$.
- **Why hard:** Estimating the least n = g(k) > k + 1 with all prime factors of C(n, k) exceeding k (Ecklund–Erdős–Selfridge / Granville–Ramare; conjectured log g(k) ~ c k / log k, while current upper/lower bounds sit exponentially apart due to simultaneous base-p carry avoidance across ALL primes p <= k).
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Compute exact new values of g(k) via CRT/Kummer-carry backtracking (OEIS A003458) and test whether refined prime-power carry bounds narrow the exponential gap in log g(k).
- **Links:** [erdosproblems.com/1095](https://www.erdosproblems.com/1095) · [erdosledger.com/problems/1095](https://erdosledger.com/problems/1095) · [erdosproblems.ai/problems/1095](https://erdosproblems.ai/problems/1095) · [erdosproblemaday.com/problem/1095](https://erdosproblemaday.com/problem/1095) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1095.lean)

### <a id="problem-1100"></a>Problem #1100

- **Tier:** `Tier B (Targeted Structural / Computational)` · **Claim state:** `partial-claim` · **Target clause:** `Erdos1100.erdos_1100.parts.iii`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `7`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/1100.lean` · **OEIS:** A325864
- **Subtopics:** Number theory, Divisors · **Obstruction class:** `Multiplicative & Covering-System Structure`
- **Statement:** Asks whether the number $\tau_\perp(n)$ of coprime consecutive divisor pairs of $n$ satisfies $\tau_\perp(n)/\omega(n)\to\infty$ for almost all $n$ and $\tau_\perp(n)<\exp((\log n)^{o(1)})$ for all $n$, and how its maximum over squarefree $n$ with $\omega(n)=k$ grows.
- **Why hard:** Coprime consecutive divisor pairs tau_perp(n) (7 tracker submissions; divisors tag converts at 6.1% of tagged problems [2/33] and 7.7% of attempted [2/26], docs/01 §6): FormalConjectures/ErdosProblems/1100.lean marks BOTH parts.i (tau_perp(n)/omega(n) -> infinity almost everywhere) and parts.ii (tau_perp(n) < exp((log n)^(o(1))), answered no in 1989) as research solved; only parts.iii — determining the growth of g(k) = max_{omega(n)=k} tau_perp(n) — remains research open.
- **Technical lever:** Bounded computational, algebraic, or structural sub-problem lever (see strategy_forward).
- **Strategy forward:** Do not target parts.i or parts.ii (both marked research solved upstream); attack ONLY Erdos1100.erdos_1100.parts.iii (growth rate of g(k) over squarefree n with k primes) via explicit smooth/primorial-skewed prime sets whose subset-product ordering interleaves disjoint subsets maximally, paired with elementary upper bounds in Lean 4.
- **Alert (⚠️):** Partial-claim alert (verified 2026-12-30): FormalConjectures/ErdosProblems/1100.lean (https://github.com/google-deepmind/formal-conjectures/blob/384a0d0e79b08027ae992a3feda8fa75c794806a/FormalConjectures/ErdosProblems/1100.lean) marks BOTH Erdos1100.erdos_1100.parts.i and Erdos1100.erdos_1100.parts.ii (answered negatively in 1989) as research solved (with PALOMAR-2026-12-14-000011 formalizing key bounds); only Erdos1100.erdos_1100.parts.iii (growth of g(k)) remains research open.
- **Links:** [erdosproblems.com/1100](https://www.erdosproblems.com/1100) · [erdosledger.com/problems/1100](https://erdosledger.com/problems/1100) · [erdosproblems.ai/problems/1100](https://erdosproblems.ai/problems/1100) · [erdosproblemaday.com/problem/1100](https://erdosproblemaday.com/problem/1100) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1100.lean)

### <a id="problem-1106"></a>Problem #1106

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `partial-claim` · **Target clause:** `Erdos1106.erdos_1106.parts.ii`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `2`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/1106.lean` · **OEIS:** A194259, A194260
- **Subtopics:** Number theory · **Obstruction class:** `Multiplicative & Covering-System Structure`
- **Statement:** Asks whether the number $F(n)$ of distinct prime factors of $p(1)p(2)\cdots p(n)$, with $p$ the partition function, tends to infinity, and whether $F(n)>n$ for all large $n$.
- **Why hard:** Counting distinct prime factors F(n) of prod_{k=1}^n p(k) (the partition function): upstream FormalConjectures/ErdosProblems/1106.lean marks Erdos1106.erdos_1106.parts.i (F(n) -> infinity, proved in 1987 with F(n) >> log n) as research solved. Only Erdos1106.erdos_1106.parts.ii — whether F(n) > n for all sufficiently large n — remains open, requiring linear-in-n growth of new prime divisors of partition values far beyond the logarithmic lower bound.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Do not target Erdos1106.erdos_1106.parts.i (F(n) -> infinity is already proved with F(n) >> log n and marked solved upstream); attack Erdos1106.erdos_1106.parts.ii (eventual F(n) > n) via effective prime-divisibility lower bounds for p(k) or computational search for large-n ratio drops F(n)/n.
- **Alert (⚠️):** Partial-claim alert (verified 2026-12-30): FormalConjectures/ErdosProblems/1106.lean (https://github.com/google-deepmind/formal-conjectures/blob/384a0d0e79b08027ae992a3feda8fa75c794806a/FormalConjectures/ErdosProblems/1106.lean) marks erdos_1106.parts.i as research solved; remaining open upstream declaration(s): erdos_1106.parts.ii.
- **Links:** [erdosproblems.com/1106](https://www.erdosproblems.com/1106) · [erdosledger.com/problems/1106](https://erdosledger.com/problems/1106) · [erdosproblems.ai/problems/1106](https://erdosproblems.ai/problems/1106) · [erdosproblemaday.com/problem/1106](https://erdosproblemaday.com/problem/1106) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1106.lean)

### <a id="problem-1107"></a>Problem #1107

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos1107.erdos_1107`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `4`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/1107.lean` · **OEIS:** A056828, A392342, A392343, A401477, A401478
- **Subtopics:** Number theory, Powerful numbers, powerful · **Obstruction class:** `Multiplicative & Covering-System Structure`
- **Statement:** Asks whether, for $r\geq 2$, every large integer is the sum of at most $r+1$ numbers divisible by the $r$th power of each of their prime factors.
- **Why hard:** Asking whether every large integer is the sum of <= r + 1 r-powerful numbers: the r = 2 case (3 powerful numbers) was proved in 1988 via Kloosterman refinements, whereas for r >= 3 the count of r-powerful numbers (~x^{1/r}) makes (r + 1)-fold sums sit right above the circle-method minor-arc threshold.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Focus on r = 3 (sums of <= 4 cubefull/3-powerful numbers): adapt the 1988 Kloosterman-refinement method from r = 2 to quaternary diagonal forms a^3 b^4 + c^3 d^4 + ...
- **Links:** [erdosproblems.com/1107](https://www.erdosproblems.com/1107) · [erdosledger.com/problems/1107](https://erdosledger.com/problems/1107) · [erdosproblems.ai/problems/1107](https://erdosproblems.ai/problems/1107) · [erdosproblemaday.com/problem/1107](https://erdosproblemaday.com/problem/1107) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1107.lean)

### <a id="problem-1108"></a>Problem #1108

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos1108.erdos_1108.parts.i / Erdos1108.erdos_1108.parts.ii`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `3`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/1108.lean` · **OEIS:** A051761, A115645, A025494
- **Subtopics:** Number theory, Factorials · **Obstruction class:** `Diophantine Approximation & Irrationality Barrier`
- **Statement:** Asks whether the set of sums of distinct factorials contains only finitely many $k$th powers for each $k\ge 2$, and only finitely many powerful numbers.
- **Why hard:** Showing finite sums of distinct factorials contain only finitely many k-th powers (k >= 2) and finitely many powerful numbers (generalizing Brocard–Ramanujan n! + 1 = m^2; note #398 was recently solved conditionally/from OpenAI's Beal preprint, while arbitrary subset sums of factorials have exponentially many combinations).
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Check modular / p-adic valuation constraints on sums of distinct factorials (for large terms, v_p(n!) grows linearly, forcing the smallest term a_1! to control v_p(sum) = v_p(a_1!) whenever a_2 > a_1 + p — apply this to prove small-k / bounded-term cases or conditional abc reductions).
- **Links:** [erdosproblems.com/1108](https://www.erdosproblems.com/1108) · [erdosledger.com/problems/1108](https://erdosledger.com/problems/1108) · [erdosproblems.ai/problems/1108](https://erdosproblems.ai/problems/1108) · [erdosproblemaday.com/problem/1108](https://erdosproblemaday.com/problem/1108) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1108.lean)

### <a id="problem-1135"></a>Problem #1135

- **Tier:** `Tier D (Landmark Wall)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos1135.erdos_1135`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `4`
- **Prize:** $500 · **Formalized:** `FormalConjectures/ErdosProblems/1135.lean` · **OEIS:** A006370, A008908
- **Subtopics:** Number theory, Iterated functions · **Obstruction class:** `Arithmetic Dynamics & Unbounded Orbit Barrier`
- **Statement:** Asks whether every orbit of the shortcut Collatz map reaches $1$; open, with verification below $2^{71}$, no nontrivial cycle with at most $91$ local minima, and Tao's almost-all theorem. erdosproblems.com adds a caveat on the reported Erdős prize figure.
- **Why hard:** The Collatz 3n + 1 conjecture ($500 prize; verified below 2^{71}, with a 2019 result establishing that almost all orbits achieve almost bounded values): the canonical landmark wall of arithmetic dynamics, resisting every known ergodic, analytic, and Diophantine tool.
- **Technical lever:** Landmark barrier; restricted to conditional theorems, finite ranges, or sub-regimes.
- **Strategy forward:** Do not attempt unconditionally; treat strictly as a benchmark landmark wall (only formalizing known partial bounds or tiny cycle-exclusion refinements is sensible).
- **Links:** [erdosproblems.com/1135](https://www.erdosproblems.com/1135) · [erdosledger.com/problems/1135](https://erdosledger.com/problems/1135) · [erdosproblems.ai/problems/1135](https://erdosproblems.ai/problems/1135) · [erdosproblemaday.com/problem/1135](https://erdosproblemaday.com/problem/1135) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1135.lean)

### <a id="problem-1203"></a>Problem #1203

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos1203.erdos_1203`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `4`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/1203.lean` · **OEIS:** None
- **Subtopics:** Number theory · **Obstruction class:** `Multiplicative & Covering-System Structure`
- **Statement:** Asks whether $F(n)=\max_k\omega(n+k)\log\log k/\log k$ tends to infinity as $n\to\infty$, where $\omega$ counts distinct prime factors.
- **Why hard:** Proving F(n) = max_k omega(n + k) · (log log k) / (log k) -> ∞ as n -> ∞ requires finding, for every large n, a small shift k << n where n + k has far more distinct prime factors than k's normal primorial capacity (choosing k via primorial remainder alone reaches only F(n) >= 1 - o(1)).
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Analyze simultaneous CRT closeness of -n to primorials P_r (finding r where -n mod P_r is atypically small relative to P_r, giving k << P_r with omega(n + k) >= r) using Dirichlet/Minkowski approximation over products of primes.
- **Links:** [erdosproblems.com/1203](https://www.erdosproblems.com/1203) · [erdosledger.com/problems/1203](https://erdosledger.com/problems/1203) · [erdosproblems.ai/problems/1203](https://erdosproblems.ai/problems/1203) · [erdosproblemaday.com/problem/1203](https://erdosproblemaday.com/problem/1203) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1203.lean)

### <a id="problem-1210"></a>Problem #1210

- **Tier:** `Tier B (Targeted Structural / Computational)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos1210.erdos_1210`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `6`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/1210.lean` · **OEIS:** None
- **Subtopics:** Number theory · **Obstruction class:** `Multiplicative & Covering-System Structure`
- **Statement:** Asks whether every set $A$ of pairwise coprime integers in $[1,n)$ satisfies $\sum_{a\in A}\frac{1}{n-a}\le\sum_{p<n}\frac{1}{p}+O(1)$.
- **Why hard:** Erdős's coprime-shift harmonic inequality asks whether every pairwise coprime subset A ⊆ [1, n) satisfies ∑_{a in A} 1/(n - a) <= ∑_{p<n} 1/p + O(1), matching the ~log log n growth achieved by shifts near n - p without requiring n - p themselves to be coprime.
- **Technical lever:** Bounded computational, algebraic, or structural sub-problem lever (see strategy_forward).
- **Strategy forward:** Assign each a ∈ A its smallest prime factor p(a) (all distinct across A by pairwise coprimality) and split by shift size n - a <= y vs > y to test whether an elementary Turán/sieve double-counting bound closes the inequality in Lean 4.
- **Links:** [erdosproblems.com/1210](https://www.erdosproblems.com/1210) · [erdosledger.com/problems/1210](https://erdosledger.com/problems/1210) · [erdosproblems.ai/problems/1210](https://erdosproblems.ai/problems/1210) · [erdosproblemaday.com/problem/1210](https://erdosproblemaday.com/problem/1210) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1210.lean)
