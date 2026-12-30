# Open Erdős Problems — Graph Theory

Part of the [Open Erdős Problems Catalogue](../README.md) · [Master Table](../CATALOGUE.md) · Snapshot: `2026-12-30` (Erdős Ledger `open` + `partial` release `2026-12-26`).

## Domain Summary

- **Total problems in this domain:** 62 (60 strictly open, 2 partial)
- **Tier breakdown:** Tier A: 2 · Tier B: 27 · Tier C: 24 · Tier D: 9
- **Claim state:** unclaimed: 54 · partial-claim: 7 · main-claimed: 1
- **Formalized in `google-deepmind/formal-conjectures`:** 60 / 62
- **Prizes:** 10
- **Historical domain prior:** graph theory: 3.2% of tagged (9/277; chromatic number: 6.6% of 61; docs/01 §6)

## Quick Index

| # | Tier | Claim State | Prize | FC | Ledger | EPAD Subs | Obstruction Class | Statement Summary |
|---:|---|---|---:|:---:|---|---:|---|---|
| [#19](#problem-19) | Tier B | `unclaimed` | USD 500 | Yes | open | 9 | Delicate Extremal & Algebraic Construction | Asks whether every edge-disjoint union of $n$ copies of $K_n$ has chromatic number exactly $n$. |
| [#23](#problem-23) | Tier B | `unclaimed` | — | Yes | open | 5 | Delicate Extremal & Algebraic Construction | Asks whether every triangle-free graph on $5n$ vertices can be made bipartite by deleting at most $n^2$ edges. |
| [#61](#problem-61) | Tier D | `unclaimed` | — | Yes | open | 3 | Ramsey & Probabilistic-vs-Constructive Gap | Asks whether, for each graph $H$, there is $c=c(H)>0$ such that every graph on $n$ vertices with no induced copy... |
| [#64](#problem-64) | Tier B | `unclaimed` | USD 1000 | Yes | open | 52 | Delicate Extremal & Algebraic Construction | Asks whether every finite graph with minimum degree at least $3$ contains a cycle of length $2^k$ for some $k\ge2$. |
| [#65](#problem-65) ⚠️ | Tier C | `partial-claim` | — | Yes | partial | 7 | Delicate Extremal & Algebraic Construction | Asks whether the reciprocals of the distinct cycle lengths of a graph with $n$ vertices and $kn$ edges sum to... |
| [#77](#problem-77) | Tier D | `unclaimed` | USD 250 | Yes | open | 4 | Ramsey & Probabilistic-vs-Constructive Gap | Asks for the value of $\lim_{k\to\infty}R(k)^{1/k}$, where $R(k)$ is the Ramsey number of $K_k$; the limit is not... |
| [#78](#problem-78) | Tier D | `unclaimed` | USD 100 | Yes | open | 3 | Ramsey & Probabilistic-vs-Constructive Gap | Asks for a constructive proof that $R(k)>C^k$ for some constant $C>1$, or equivalently for an explicit graph on... |
| [#80](#problem-80) ⚠️ | Tier C | `partial-claim` | — | Yes | partial | 5 | Extremal Graph & Hypergraph Turán Barrier | Asks to estimate $f_c(n)$, the largest book (an edge in many triangles) forced in an $n$-vertex graph with at... |
| [#84](#problem-84) | Tier B | `unclaimed` | — | No | open | 11 | Delicate Extremal & Algebraic Construction | Asks whether the number $f(n)$ of cycle sets of graphs on $n$ vertices is $o(2^n)$, and whether... |
| [#85](#problem-85) | Tier B | `unclaimed` | — | Yes | open | 4 | Extremal Graph & Hypergraph Turán Barrier | Asks whether the least minimum degree $f(n)$ forcing a $C_4$ in an $n$-vertex graph satisfies $f(n+1)\ge f(n)$ for... |
| [#86](#problem-86) | Tier C | `unclaimed` | USD 100 | Yes | open | 8 | Extremal Graph & Hypergraph Turán Barrier | Asks whether every subgraph of the $n$-dimensional hypercube with at least $(1/2+o(1))n2^{n-1}$ edges, slightly... |
| [#87](#problem-87) | Tier C | `unclaimed` | — | Yes | open | 5 | Ramsey & Probabilistic-vs-Constructive Gap | Asks whether, for each $0<\epsilon<1$ and all large $k$, every graph $G$ with $\chi(G)=k$ has... |
| [#112](#problem-112) | Tier C | `unclaimed` | — | Yes | open | 14 | Ramsey & Probabilistic-vs-Constructive Gap | Asks to determine $k(n,m)$, the fewest vertices forcing every directed graph to contain an independent set of size... |
| [#128](#problem-128) | Tier B | `unclaimed` | USD 250 | Yes | open | 17 | Delicate Extremal & Algebraic Construction | Asks whether a graph on $n$ vertices must contain a triangle if every induced subgraph on at least... |
| [#149](#problem-149) | Tier B | `unclaimed` | — | Yes | open | 5 | Delicate Extremal & Algebraic Construction | Asks whether the strong chromatic index of every graph, the least number of induced matchings that partition its... |
| [#151](#problem-151) | Tier B | `unclaimed` | — | Yes | open | 8 | Delicate Extremal & Algebraic Construction | Asks whether every graph on $n$ vertices has a clique transversal of at most $n-H(n)$ vertices (Erdős–Gallai)... |
| [#159](#problem-159) | Tier C | `unclaimed` | USD 100 | Yes | open | 9 | Ramsey & Probabilistic-vs-Constructive Gap | Asks whether $R(C_4,K_n)\ll n^{2-c}$ for some constant $c>0$. |
| [#162](#problem-162) | Tier B | `unclaimed` | — | Yes | open | 1 | Ramsey & Probabilistic-vs-Constructive Gap | Asks whether the size threshold beyond which some 2-coloring of $K_n$ balances every large induced subgraph grows... |
| [#165](#problem-165) | Tier D | `unclaimed` | USD 250 | Yes | open | 3 | Ramsey & Probabilistic-vs-Constructive Gap | Asks for an asymptotic formula for $R(3,k)$. The order $k^2/\log k$ is known, and the constant lies between $1/2$... |
| [#167](#problem-167) | Tier B | `unclaimed` | — | Yes | open | 19 | Delicate Extremal & Algebraic Construction | Asks whether a graph with at most $k$ edge-disjoint triangles can be made triangle-free by deleting at most $2k$... |
| [#544](#problem-544) | Tier C | `unclaimed` | — | Yes | open | 4 | Ramsey & Probabilistic-vs-Constructive Gap | Asks whether the gap $R(3,k+1)-R(3,k)$ between consecutive Ramsey numbers of a triangle against a complete graph... |
| [#545](#problem-545) | Tier B | `unclaimed` | — | Yes | open | 5 | Ramsey & Probabilistic-vs-Constructive Gap | Asks whether, for all large $m$, the graph with $m$ edges that is as complete as possible has the largest Ramsey... |
| [#552](#problem-552) | Tier C | `unclaimed` | USD 100 | Yes | open | 8 | Ramsey & Probabilistic-vs-Constructive Gap | Asks for the Ramsey number $R(C_4,S_n)$ of a four-cycle against the star with $n$ edges, and whether, for every... |
| [#554](#problem-554) | Tier C | `unclaimed` | — | Yes | open | 3 | Ramsey & Probabilistic-vs-Constructive Gap | Asks for a proof that $R_k(C_{2n+1})/R_k(K_3)\to0$ as $k\to\infty$ for every $n\ge2$, where $R_k$ is the $k$-color... |
| [#555](#problem-555) | Tier C | `unclaimed` | — | Yes | open | 4 | Ramsey & Probabilistic-vs-Constructive Gap | Asks for the $k$-color Ramsey number $R_k(C_{2n})$ of the even cycle on $2n$ vertices. |
| [#558](#problem-558) | Tier C | `unclaimed` | — | Yes | open | 5 | Ramsey & Probabilistic-vs-Constructive Gap | Asks for the $k$-color Ramsey number $R_k(K_{s,t})$ of the complete bipartite graph with $s$ vertices in one class... |
| [#560](#problem-560) | Tier C | `unclaimed` | — | Yes | open | 3 | Ramsey & Probabilistic-vs-Constructive Gap | Asks for the size Ramsey number of $K_{n,n}$, the complete bipartite graph with $n$ vertices on each side; its... |
| [#563](#problem-563) | Tier B | `unclaimed` | — | Yes | open | 11 | Ramsey & Probabilistic-vs-Constructive Gap | Asks for a proof that $F(n,\alpha)\sim c_\alpha\log n$ for each $0\le\alpha<1/2$, where $F(n,\alpha)$ is the least... |
| [#567](#problem-567) ⚠️ | Tier B | `partial-claim` | — | Yes | open | 3 | Ramsey & Probabilistic-vs-Constructive Gap | Asks whether each of the cube $Q_3$, the graph $K_{3,3}$ and the graph $H_5$ ($K_4$ with one edge subdivided) is... |
| [#568](#problem-568) | Tier C | `unclaimed` | — | Yes | open | 4 | Ramsey & Probabilistic-vs-Constructive Gap | Asks whether every graph $G$ with $R(G,T_n)\ll n$ for all trees $T_n$ on $n$ vertices and $R(G,K_n)\ll n^2$... |
| [#572](#problem-572) | Tier D | `unclaimed` | — | Yes | open | 2 | Extremal Graph & Hypergraph Turán Barrier | Asks whether $\mathrm{ex}(n;C_{2k})\gg n^{1+1/k}$ for every $k\ge3$, that is, whether some $C_{2k}$-free graph on... |
| [#576](#problem-576) | Tier C | `unclaimed` | — | Yes | open | 5 | Extremal Graph & Hypergraph Turán Barrier | Asks for the behaviour of $\mathrm{ex}(n;Q_k)$, the most edges of a graph on $n$ vertices with no $k$-dimensional... |
| [#580](#problem-580) | Tier B | `unclaimed` | — | Yes | open | 7 | Finite Verification & Threshold-Collapse Gap | Asks whether every graph on $n$ vertices in which at least $n/2$ vertices have degree at least $n/2$ contains... |
| [#583](#problem-583) | Tier B | `unclaimed` | — | Yes | open | 12 | Delicate Extremal & Algebraic Construction | Asks whether every connected graph on $n$ vertices can be partitioned into at most $\lceil n/2\rceil$... |
| [#584](#problem-584) | Tier B | `unclaimed` | — | No | open | 2 | Delicate Extremal & Algebraic Construction | Asks whether every graph on $n$ vertices with $\delta n^2$ edges, where $\delta$ may shrink as a power of $n$... |
| [#585](#problem-585) | Tier C | `unclaimed` | — | Yes | open | 5 | Delicate Extremal & Algebraic Construction | Asks for the maximum number of edges in a graph on $n$ vertices with no two edge-disjoint cycles on the same... |
| [#600](#problem-600) | Tier C | `unclaimed` | — | Yes | open | 9 | Extremal Graph & Hypergraph Turán Barrier | Let $e(n,r)$ be the least number of edges that forces an edge in at least $r$ triangles in an $n$-vertex graph... |
| [#609](#problem-609) | Tier B | `unclaimed` | — | Yes | open | 1 | Ramsey & Probabilistic-vs-Constructive Gap | Asks for estimates of the least $m$ such that every $n$-coloring of the edges of $K_{2^n+1}$ has a monochromatic... |
| [#614](#problem-614) | Tier B | `unclaimed` | — | Yes | open | 7 | Delicate Extremal & Algebraic Construction | Asks for the fewest edges in a graph on $n$ vertices in which every set of $k+2$ vertices induces a subgraph of... |
| [#626](#problem-626) | Tier C | `unclaimed` | — | Yes | open | 2 | Delicate Extremal & Algebraic Construction | Asks whether, for $k\ge 4$, the largest girth of an $n$-vertex graph with chromatic number $k$, divided by... |
| [#627](#problem-627) | Tier C | `unclaimed` | — | Yes | open | 1 | Ramsey & Probabilistic-vs-Constructive Gap | Asks whether $f(n)/(n/(\log_2 n)^2)$ tends to a limit, where $f(n)$ is the largest ratio $\chi(G)/\omega(G)$ of... |
| [#628](#problem-628) | Tier B | `unclaimed` | — | Yes | open | 9 | Delicate Extremal & Algebraic Construction | Asks whether a graph with chromatic number $k$ and no $K_k$ must have two disjoint subgraphs of chromatic numbers... |
| [#629](#problem-629) | Tier A | `unclaimed` | — | Yes | open | 5 | Finite Verification & Threshold-Collapse Gap | Asks for the least number of vertices $n(k)$ of a bipartite graph whose list chromatic number exceeds $k$; open... |
| [#667](#problem-667) | Tier A | `unclaimed` | — | Yes | open | 6 | Extremal Graph & Hypergraph Turán Barrier | Asks whether $c(p,q)$, the growth exponent of the largest clique forced when every $p$ vertices span at least $q$... |
| [#714](#problem-714) | Tier D | `unclaimed` | — | Yes | open | 13 | Extremal Graph & Hypergraph Turán Barrier | Asks whether the maximum number of edges in a $K_{r,r}$-free graph on $n$ vertices is $\gg n^{2-1/r}$. |
| [#743](#problem-743) | Tier B | `unclaimed` | — | Yes | open | 4 | Delicate Extremal & Algebraic Construction | Asks whether $K_n$ can always be written as the edge-disjoint union of given trees $T_2,\ldots,T_n$, where $T_k$... |
| [#761](#problem-761) | Tier C | `unclaimed` | — | Yes | open | 7 | Delicate Extremal & Algebraic Construction | Asks whether large chromatic number forces large dichromatic number, and whether large cochromatic number forces a... |
| [#766](#problem-766) | Tier C | `unclaimed` | — | Yes | open | 9 | Extremal Graph & Hypergraph Turán Barrier | Asks for estimates of $f(n;k,l)$, the least Turán number over graphs with $k$ vertices and $l$ edges, for... |
| [#778](#problem-778) | Tier B | `unclaimed` | — | Yes | open | 38 | Delicate Extremal & Algebraic Construction | Two players alternately color the edges of a complete graph, and the first wins if her largest monochromatic... |
| [#805](#problem-805) ⚠️ | Tier B | `partial-claim` | — | Yes | open | 1 | Ramsey & Probabilistic-vs-Constructive Gap | Asks for which functions $g(n)$ there is a graph on $n$ vertices in which every induced subgraph on $g(n)$... |
| [#810](#problem-810) | Tier B | `unclaimed` | — | Yes | open | 7 | Delicate Extremal & Algebraic Construction | Asks whether there is an $\epsilon>0$ such that, for all large $n$, some graph on $n$ vertices with at least... |
| [#811](#problem-811) ⚠️ | Tier B | `partial-claim` | — | Yes | open | 9 | Characterization / Answer-Slot Ambiguity | Asks for which graphs $G$ every balanced coloring of a large $K_n$ with $e(G)$ colors, in which each vertex sees... |
| [#812](#problem-812) | Tier D | `unclaimed` | — | Yes | open | 2 | Ramsey & Probabilistic-vs-Constructive Gap | Asks whether consecutive diagonal Ramsey numbers satisfy $R(n+1)/R(n)\ge1+c$ for a constant $c>0$, and whether... |
| [#813](#problem-813) ⚠️ | Tier C | `main-claimed` | — | Yes | open | 4 | Extremal Graph & Hypergraph Turán Barrier | Estimates the largest clique forced in an $n$-vertex graph in which every seven vertices span a triangle. The... |
| [#902](#problem-902) ⚠️ | Tier B | `partial-claim` | — | Yes | open | 12 | Delicate Extremal & Algebraic Construction | Estimates the least order of a tournament in which every $n$ vertices have a common dominator. Open: Erdős's 1963... |
| [#917](#problem-917) ⚠️ | Tier C | `partial-claim` | — | Yes | open | 10 | Delicate Extremal & Algebraic Construction | Asks whether the largest number $f_k(n)$ of edges in a $k$-critical graph on $n$ vertices satisfies... |
| [#934](#problem-934) | Tier B | `unclaimed` | — | Yes | open | 8 | Delicate Extremal & Algebraic Construction | Estimates $h_t(d)$, the least number of edges forcing a graph of maximum degree at most $d$ to have two edges at... |
| [#1011](#problem-1011) | Tier B | `unclaimed` | — | Yes | open | 5 | Extremal Graph & Hypergraph Turán Barrier | Asks for $f_r(n)$, the least number of edges that forces a triangle in a graph on $n$ vertices with chromatic... |
| [#1013](#problem-1013) | Tier C | `unclaimed` | — | Yes | open | 1 | Ramsey & Probabilistic-vs-Constructive Gap | Asks for an asymptotic formula for $h_3(k)$, the fewest vertices of a triangle-free graph with chromatic number... |
| [#1029](#problem-1029) | Tier D | `unclaimed` | USD 100 | Yes | open | 5 | Ramsey & Probabilistic-vs-Constructive Gap | Asks whether $R(k)/(k2^{k/2})\to\infty$, where $R(k)$ is the Ramsey number of the complete graph $K_k$. |
| [#1030](#problem-1030) | Tier D | `unclaimed` | — | Yes | open | 1 | Ramsey & Probabilistic-vs-Constructive Gap | Asks whether the off-diagonal Ramsey number $R(k+1,k)$ exceeds the diagonal number $R(k,k)$ by a constant factor... |
| [#1104](#problem-1104) | Tier C | `unclaimed` | — | Yes | open | 5 | Ramsey & Probabilistic-vs-Constructive Gap | Asks for an estimate of the largest chromatic number of a triangle-free graph on $n$ vertices. |

## Detailed Problem Profiles

### <a id="problem-19"></a>Problem #19

- **Tier:** `Tier B (Targeted Structural / Computational)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos19.erdos_19`
- **Statuses:** Ledger `open` · `teorth` `decidable` · `erdosproblems.ai` `open` · EPAD submissions: `9`
- **Prize:** $500 · **Formalized:** `FormalConjectures/ErdosProblems/19.lean` · **OEIS:** None
- **Subtopics:** Graph theory, Chromatic number · **Obstruction class:** `Delicate Extremal & Algebraic Construction`
- **Statement:** Asks whether every edge-disjoint union of $n$ copies of $K_n$ has chromatic number exactly $n$.
- **Why hard:** The Erdős–Faber–Lovász conjecture was proved for all sufficiently large n in 2021 using absorption and nibble methods, leaving a massive but strictly finite threshold gap where small-n extremal hypergraph configurations remain unexhausted.
- **Technical lever:** Bounded computational, algebraic, or structural sub-problem lever (see strategy_forward).
- **Strategy forward:** Focus on tightening the effective absorption threshold N_0 and pushing exact SAT/ILP verification on linear hypergraphs of small order n (currently checked only for tiny n) to collapse the finite gap.
- **Links:** [erdosproblems.com/19](https://www.erdosproblems.com/19) · [erdosledger.com/problems/19](https://erdosledger.com/problems/19) · [erdosproblems.ai/problems/19](https://erdosproblems.ai/problems/19) · [erdosproblemaday.com/problem/19](https://erdosproblemaday.com/problem/19) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/19.lean)

### <a id="problem-23"></a>Problem #23

- **Tier:** `Tier B (Targeted Structural / Computational)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos23.erdos_23`
- **Statuses:** Ledger `open` · `teorth` `falsifiable` · `erdosproblems.ai` `open` · EPAD submissions: `5`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/23.lean` · **OEIS:** A389646, A387954
- **Subtopics:** Graph theory · **Obstruction class:** `Delicate Extremal & Algebraic Construction`
- **Statement:** Asks whether every triangle-free graph on $5n$ vertices can be made bipartite by deleting at most $n^2$ edges.
- **Why hard:** Erdős's conjecture that every triangle-free 5n-vertex graph can be made bipartite by deleting <= n^2 edges (tight for blowups of C_5) sits at the exact boundary of flag-algebra / Razborov SDP sensitivity (currently ~1.064 n^2 via Balogh–Clemen–Lidický).
- **Technical lever:** Bounded computational, algebraic, or structural sub-problem lever (see strategy_forward).
- **Strategy forward:** Combine higher-order flag-algebra SDP certificates (rationalized in Lean 4) with structural stability around the C_5 blowup, plus SAT counterexample search on small dense triangle-free graphs with high odd-cycle density.
- **Links:** [erdosproblems.com/23](https://www.erdosproblems.com/23) · [erdosledger.com/problems/23](https://erdosledger.com/problems/23) · [erdosproblems.ai/problems/23](https://erdosproblems.ai/problems/23) · [erdosproblemaday.com/problem/23](https://erdosproblemaday.com/problem/23) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/23.lean)

### <a id="problem-61"></a>Problem #61

- **Tier:** `Tier D (Landmark Wall)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos61.erdos_61`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `3`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/61.lean` · **OEIS:** None
- **Subtopics:** Graph theory · **Obstruction class:** `Ramsey & Probabilistic-vs-Constructive Gap`
- **Statement:** Asks whether, for each graph $H$, there is $c=c(H)>0$ such that every graph on $n$ vertices with no induced copy of $H$ has a clique or an independent set of size at least $n^c$.
- **Why hard:** The Erdős–Hajnal conjecture (every H-free graph has clique or independent set >= n^{c(H)}) is a central landmark of structural graph theory; even after recent progress (Bucić–Nguyen–Scott–Seymour for P_5 and VC-dimension bounds), general H lacks a structural decomposition theorem.
- **Technical lever:** Landmark barrier; restricted to conditional theorems, finite ranges, or sub-regimes.
- **Strategy forward:** Target specific minimal unresolved graphs H (such as C_5-extensions or small 6-vertex graphs) via iterative regularity/VC-dimension/entropy-increment techniques rather than general H.
- **Links:** [erdosproblems.com/61](https://www.erdosproblems.com/61) · [erdosledger.com/problems/61](https://erdosledger.com/problems/61) · [erdosproblems.ai/problems/61](https://erdosproblems.ai/problems/61) · [erdosproblemaday.com/problem/61](https://erdosproblemaday.com/problem/61) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/61.lean)

### <a id="problem-64"></a>Problem #64

- **Tier:** `Tier B (Targeted Structural / Computational)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos64.erdos_64`
- **Statuses:** Ledger `open` · `teorth` `falsifiable` · `erdosproblems.ai` `open` · EPAD submissions: `52`
- **Prize:** $1000 · **Formalized:** `FormalConjectures/ErdosProblems/64.lean` · **OEIS:** None
- **Subtopics:** Graph theory, Cycles · **Obstruction class:** `Delicate Extremal & Algebraic Construction`
- **Statement:** Asks whether every finite graph with minimum degree at least $3$ contains a cycle of length $2^k$ for some $k\ge2$.
- **Why hard:** Erdős–Gyárfás asks whether every graph with minimum degree >= 3 has a cycle of length 2^k (k >= 2); proved for planar claw-free, 3-connected cubic planar up to large orders, and checked for all small orders, yet general sparse expanders of minimum degree 3 lack a structural induction controlling power-of-2 cycle lengths.
- **Technical lever:** Bounded computational, algebraic, or structural sub-problem lever (see strategy_forward).
- **Strategy forward:** Combine targeted SAT/local-search counterexample hunts on high-girth 3-regular Cayley/voltage graphs with structural degree-reduction/DFS-tree parity arguments for restricted sparse graph families.
- **Links:** [erdosproblems.com/64](https://www.erdosproblems.com/64) · [erdosledger.com/problems/64](https://erdosledger.com/problems/64) · [erdosproblems.ai/problems/64](https://erdosproblems.ai/problems/64) · [erdosproblemaday.com/problem/64](https://erdosproblemaday.com/problem/64) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/64.lean)

### <a id="problem-65"></a>Problem #65

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `partial-claim` · **Target clause:** `Erdos65.erdos_65.parts.ii`
- **Statuses:** Ledger `partial` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `7`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/65.lean` · **OEIS:** None
- **Subtopics:** Graph theory, Cycles · **Obstruction class:** `Delicate Extremal & Algebraic Construction`
- **Statement:** Asks whether the reciprocals of the distinct cycle lengths of a graph with $n$ vertices and $kn$ edges sum to $\gg\log k$, and whether a complete bipartite graph minimizes that sum.
- **Why hard:** A 2020 theorem resolved the asymptotic lower bound ∑ 1/a_i >= (1/2 - o(1)) log k (leaving Erdős's exact constant and whether complete bipartite graphs K_{a,b} minimize ∑ 1/a_i open); exact minimization requires razor-sharp control over every short even and odd cycle length simultaneously.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Test small-k / small-n graphs via exact SAT/branch-and-bound to look for a non-bipartite or unbalanced counterexample beating K_{a,b} on ∑ 1/a_i (disproving the minimization clause).
- **Alert (⚠️):** Partial-claim alert (verified 2026-12-30): FormalConjectures/ErdosProblems/65.lean (https://github.com/google-deepmind/formal-conjectures/blob/384a0d0e79b08027ae992a3feda8fa75c794806a/FormalConjectures/ErdosProblems/65.lean) marks erdos_65.parts.i as research solved; upstream formal_proof: https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-11-000048&version=1; remaining open upstream declaration(s): erdos_65.parts.ii.
- **Links:** [erdosproblems.com/65](https://www.erdosproblems.com/65) · [erdosledger.com/problems/65](https://erdosledger.com/problems/65) · [erdosproblems.ai/problems/65](https://erdosproblems.ai/problems/65) · [erdosproblemaday.com/problem/65](https://erdosproblemaday.com/problem/65) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/65.lean)

### <a id="problem-77"></a>Problem #77

- **Tier:** `Tier D (Landmark Wall)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos77.erdos_77`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `4`
- **Prize:** $250 · **Formalized:** `FormalConjectures/ErdosProblems/77.lean` · **OEIS:** A059442
- **Subtopics:** Graph theory, Ramsey theory · **Obstruction class:** `Ramsey & Probabilistic-vs-Constructive Gap`
- **Statement:** Asks for the value of $\lim_{k\to\infty}R(k)^{1/k}$, where $R(k)$ is the Ramsey number of $K_k$; the limit is not known to exist.
- **Why hard:** Determining lim_{k->∞} R(k)^{1/k} (even proving the limit exists) is one of the premier unsolved walls in combinatorics; despite a 2023 breakthrough lowering the 4^k upper barrier to (4 - ε)^k, the gap between √2 ≈ 1.414 and ~3.99 remains enormous.
- **Technical lever:** Landmark barrier; restricted to conditional theorems, finite ranges, or sub-regimes.
- **Strategy forward:** Do not attempt the limit directly; restrict to sharpening the upper-bound exponential base via book-algorithm refinements or formalizing existing Ramsey bounds in Lean.
- **Links:** [erdosproblems.com/77](https://www.erdosproblems.com/77) · [erdosledger.com/problems/77](https://erdosledger.com/problems/77) · [erdosproblems.ai/problems/77](https://erdosproblems.ai/problems/77) · [erdosproblemaday.com/problem/77](https://erdosproblemaday.com/problem/77) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/77.lean)

### <a id="problem-78"></a>Problem #78

- **Tier:** `Tier D (Landmark Wall)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos78.erdos_78`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `3`
- **Prize:** $100 · **Formalized:** `FormalConjectures/ErdosProblems/78.lean` · **OEIS:** A059442
- **Subtopics:** Graph theory, Ramsey theory · **Obstruction class:** `Ramsey & Probabilistic-vs-Constructive Gap`
- **Statement:** Asks for a constructive proof that $R(k)>C^k$ for some constant $C>1$, or equivalently for an explicit graph on $n$ vertices with clique and independence numbers $O(\log n)$.
- **Why hard:** Constructing an explicit graph on n vertices with clique and independence numbers O(log n) (constructive R(k) > C^k) is equivalent to explicit two-source extractors with logarithmic min-entropy; Chattopadhyay–Zuckerman / Li reach 2^{(log log n)^c}, still super-logarithmic.
- **Technical lever:** Landmark barrier; restricted to conditional theorems, finite ranges, or sub-regimes.
- **Strategy forward:** Focus on incremental improvements to explicit two-source/affine extractors or algebraic Ramsey constructions rather than closing the full O(log n) wall.
- **Links:** [erdosproblems.com/78](https://www.erdosproblems.com/78) · [erdosledger.com/problems/78](https://erdosledger.com/problems/78) · [erdosproblems.ai/problems/78](https://erdosproblems.ai/problems/78) · [erdosproblemaday.com/problem/78](https://erdosproblemaday.com/problem/78) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/78.lean)

### <a id="problem-80"></a>Problem #80

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `partial-claim` · **Target clause:** `Erdos80.erdos_80.parts.ii`
- **Statuses:** Ledger `partial` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `5`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/80.lean` · **OEIS:** None
- **Subtopics:** Graph theory, Ramsey theory · **Obstruction class:** `Extremal Graph & Hypergraph Turán Barrier`
- **Statement:** Asks to estimate $f_c(n)$, the largest book (an edge in many triangles) forced in an $n$-vertex graph with at least $cn^2$ edges, each in a triangle. It is open: the question whether $f_c(n)>n^{\epsilon}$ for some $\epsilon>0$ was answered no, and the question whether $f_c(n)\gg\log n$ is open.
- **Why hard:** The polynomial-book question f_c(n) > n^ε was already disproved via Ruzsa–Szemerédi graphs, leaving whether f_c(n) >> log n (equivalent to tight quantitative bounds on the Triangle Removal Lemma and Behrend-type 3-AP-free constructions).
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Investigate whether Kelley–Meka-style 3-AP upper bounds translate via Ruzsa–Szemerédi reductions into improved book lower bounds, or construct denser Ruzsa–Szemerédi graphs with smaller book size to beat log n.
- **Alert (⚠️):** Partial-claim alert (verified 2026-12-30): FormalConjectures/ErdosProblems/80.lean (https://github.com/google-deepmind/formal-conjectures/blob/384a0d0e79b08027ae992a3feda8fa75c794806a/FormalConjectures/ErdosProblems/80.lean) marks erdos_80.parts.i as research solved; upstream formal_proof: https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-16-000003&version=1; remaining open upstream declaration(s): erdos_80.parts.ii.
- **Links:** [erdosproblems.com/80](https://www.erdosproblems.com/80) · [erdosledger.com/problems/80](https://erdosledger.com/problems/80) · [erdosproblems.ai/problems/80](https://erdosproblems.ai/problems/80) · [erdosproblemaday.com/problem/80](https://erdosproblemaday.com/problem/80) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/80.lean)

### <a id="problem-84"></a>Problem #84

- **Tier:** `Tier B (Targeted Structural / Computational)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos #84 (unformalized)`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `11`
- **Prize:** — · **Formalized:** Unformalized · **OEIS:** A399654
- **Subtopics:** Graph theory, Cycles · **Obstruction class:** `Delicate Extremal & Algebraic Construction`
- **Statement:** Asks whether the number $f(n)$ of cycle sets of graphs on $n$ vertices is $o(2^n)$, and whether $f(n)/2^{n/2}\to\infty$.
- **Why hard:** Known upper bounds give f(n) = O(2^{n - n^{1/10}}) (settling f(n) = o(2^n)), while proving f(n)/2^{n/2} -> ∞ requires constructing super-2^{n/2} graphs realizing distinct cycle-length subsets without triggering short-cycle cascades.
- **Technical lever:** Bounded computational, algebraic, or structural sub-problem lever (see strategy_forward).
- **Strategy forward:** Formalize the statement in Lean (not yet in FormalConjectures) and attack the lower bound f(n)/2^{n/2} -> ∞ via explicit parameterized graph families (chorded paths, glued blocks, generalized theta graphs) whose cycle sets vary independently.
- **Links:** [erdosproblems.com/84](https://www.erdosproblems.com/84) · [erdosledger.com/problems/84](https://erdosledger.com/problems/84) · [erdosproblems.ai/problems/84](https://erdosproblems.ai/problems/84) · [erdosproblemaday.com/problem/84](https://erdosproblemaday.com/problem/84)

### <a id="problem-85"></a>Problem #85

- **Tier:** `Tier B (Targeted Structural / Computational)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos85.erdos_85`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `4`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/85.lean` · **OEIS:** A006672
- **Subtopics:** Graph theory, Ramsey theory · **Obstruction class:** `Extremal Graph & Hypergraph Turán Barrier`
- **Statement:** Asks whether the least minimum degree $f(n)$ forcing a $C_4$ in an $n$-vertex graph satisfies $f(n+1)\ge f(n)$ for all large $n$. It is open, and the equivalent star Ramsey numbers $R(C_4,K_{1,n})$ are known exactly only for small $n$ and near prime-power squares.
- **Why hard:** Monotonicity of the C_4-forcing minimum degree f(n) (equivalently star-vs-C_4 Ramsey numbers R(C_4, K_{1,n})) is delicate because polarity/projective-plane constructions create sharp jumps near n = q^2 + q + 1 whenever q is a prime power and irregular dips between prime powers.
- **Technical lever:** Bounded computational, algebraic, or structural sub-problem lever (see strategy_forward).
- **Strategy forward:** Run targeted SAT/algebraic constructions around prime-power boundaries q^2 + q + 1 to search for a non-monotonicity dip f(n+1) < f(n) at moderate n, or relate jumps directly to prime-power gaps.
- **Links:** [erdosproblems.com/85](https://www.erdosproblems.com/85) · [erdosledger.com/problems/85](https://erdosledger.com/problems/85) · [erdosproblems.ai/problems/85](https://erdosproblems.ai/problems/85) · [erdosproblemaday.com/problem/85](https://erdosproblemaday.com/problem/85) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/85.lean)

### <a id="problem-86"></a>Problem #86

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos86.erdos_86`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `8`
- **Prize:** $100 · **Formalized:** `FormalConjectures/ErdosProblems/86.lean` · **OEIS:** A245762
- **Subtopics:** Graph theory · **Obstruction class:** `Extremal Graph & Hypergraph Turán Barrier`
- **Statement:** Asks whether every subgraph of the $n$-dimensional hypercube with at least $(1/2+o(1))n2^{n-1}$ edges, slightly more than half of all its edges, must contain a $C_4$.
- **Why hard:** Erdős's conjecture that ex(Q_n, C_4) = (1/2 + o(1)) e(Q_n) resists standard double-counting (which stalls at ~0.603 e(Q_n) via Balogh–Hu–Lidický–Liu flag algebras / Chung) because hypercube C_4s are rigid 2-faces with high local overlap.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Push flag-algebra / linear-programming bounds on layered subcubes Q_d (d = 5, 6, 7) or test probabilistic/algebraic C_4-free subgraphs of Q_n exceeding 1/2 density to probe the barrier.
- **Links:** [erdosproblems.com/86](https://www.erdosproblems.com/86) · [erdosledger.com/problems/86](https://erdosledger.com/problems/86) · [erdosproblems.ai/problems/86](https://erdosproblems.ai/problems/86) · [erdosproblemaday.com/problem/86](https://erdosproblemaday.com/problem/86) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/86.lean)

### <a id="problem-87"></a>Problem #87

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos87.erdos_87.parts.i / Erdos87.erdos_87.parts.ii`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `5`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/87.lean` · **OEIS:** A059442
- **Subtopics:** Graph theory, Ramsey theory · **Obstruction class:** `Ramsey & Probabilistic-vs-Constructive Gap`
- **Statement:** Asks whether, for each $0<\epsilon<1$ and all large $k$, every graph $G$ with $\chi(G)=k$ has $R(G)>(1-\epsilon)^kR(k)$, or even $R(G)>cR(k)$ for a fixed $c>0$. Erdős's original conjecture, $R(G)\ge R(k)$, fails at $k=4$.
- **Why hard:** Comparing R(G) for arbitrary k-chromatic G against R(K_k) (after R(G) >= R(k) failed at k = 4) requires understanding whether high-girth or sparse k-chromatic graphs can have exponentially smaller Ramsey numbers than K_k — blocked by lack of tight Ramsey asymptotics even for K_k.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Attack the strong clause R(G) > c R(k) via probabilistic/random-graph k-chromatic G (testing whether sparse random k-chromatic graphs violate the constant c) or derive conditional bounds.
- **Links:** [erdosproblems.com/87](https://www.erdosproblems.com/87) · [erdosledger.com/problems/87](https://erdosledger.com/problems/87) · [erdosproblems.ai/problems/87](https://erdosproblems.ai/problems/87) · [erdosproblemaday.com/problem/87](https://erdosproblemaday.com/problem/87) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/87.lean)

### <a id="problem-112"></a>Problem #112

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos112.erdos_112`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `14`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/112.lean` · **OEIS:** A403296, A122026
- **Subtopics:** Graph theory, Ramsey theory · **Obstruction class:** `Ramsey & Probabilistic-vs-Constructive Gap`
- **Statement:** Asks to determine $k(n,m)$, the fewest vertices forcing every directed graph to contain an independent set of size $n$ or a transitive tournament of size $m$. It is open, with exact values known when $n=1$ or $m\le2$, when $n=2$ and $m\le6$, and when $m=3$ and $n\le5$.
- **Why hard:** Determining the directed Ramsey number k(n, m) (independent set of size n vs transitive tournament of size m) generalizes classical off-diagonal Ramsey numbers (classical literature bounds are exponential in m), inheriting full Ramsey-type complexity.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Compute exact new small values (e.g. k(3, 4), k(2, 7), k(4, 3)) via SAT/nauty with Lean-verified certificates, and tighten off-diagonal asymptotic exponents.
- **Links:** [erdosproblems.com/112](https://www.erdosproblems.com/112) · [erdosledger.com/problems/112](https://erdosledger.com/problems/112) · [erdosproblems.ai/problems/112](https://erdosproblems.ai/problems/112) · [erdosproblemaday.com/problem/112](https://erdosproblemaday.com/problem/112) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/112.lean)

### <a id="problem-128"></a>Problem #128

- **Tier:** `Tier B (Targeted Structural / Computational)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos128.erdos_128`
- **Statuses:** Ledger `open` · `teorth` `falsifiable` · `erdosproblems.ai` `open` · EPAD submissions: `17`
- **Prize:** $250 · **Formalized:** `FormalConjectures/ErdosProblems/128.lean` · **OEIS:** None
- **Subtopics:** Graph theory · **Obstruction class:** `Delicate Extremal & Algebraic Construction`
- **Statement:** Asks whether a graph on $n$ vertices must contain a triangle if every induced subgraph on at least $\lfloor n/2\rfloor$ vertices has more than $n^2/50$ edges.
- **Why hard:** Erdős's 1/50-density triangle conjecture (every induced >= floor(n/2) subgraph has > n^2/50 edges forces a triangle) sits right above the C_5-blowup / Petersen-like extremal threshold; Razborov flag algebras push close to 1/50 but exact tightness resists finite-order SDP rounding.
- **Technical lever:** Bounded computational, algebraic, or structural sub-problem lever (see strategy_forward).
- **Strategy forward:** Run high-order flag-algebra SDP + rational Lean certificate verification, paired with SAT/local-search counterexample hunts on triangle-free graphs of size n = 20..80 with balanced edge distribution.
- **Links:** [erdosproblems.com/128](https://www.erdosproblems.com/128) · [erdosledger.com/problems/128](https://erdosledger.com/problems/128) · [erdosproblems.ai/problems/128](https://erdosproblems.ai/problems/128) · [erdosproblemaday.com/problem/128](https://erdosproblemaday.com/problem/128) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/128.lean)

### <a id="problem-149"></a>Problem #149

- **Tier:** `Tier B (Targeted Structural / Computational)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos149.erdos_149`
- **Statuses:** Ledger `open` · `teorth` `falsifiable` · `erdosproblems.ai` `open` · EPAD submissions: `5`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/149.lean` · **OEIS:** None
- **Subtopics:** Graph theory · **Obstruction class:** `Delicate Extremal & Algebraic Construction`
- **Statement:** Asks whether the strong chromatic index of every graph, the least number of induced matchings that partition its edges, is at most $\frac54\Delta^2$, where $\Delta$ is the maximum degree. It is open, and the best refereed bound is $1.772\Delta^2$ for large $\Delta$.
- **Why hard:** Erdős–Nešetřil's strong chromatic index conjecture sq(G) <= (5/4) Delta^2 (tight for blowups of C_5) stands at 1.772 Delta^2 (Hurley–de Joannis de Verclos–Kang) via local-lemma/probabilistic coloring; reaching 5/4 needs global structural control of 2-distance cliques in line graphs.
- **Technical lever:** Bounded computational, algebraic, or structural sub-problem lever (see strategy_forward).
- **Strategy forward:** Attack small-Delta cases (Delta = 5, 6 via discharging + SAT) or sharpen the asymptotic constant below 1.772 using iterative nibble / local-density triangle bounds in L(G)^2.
- **Links:** [erdosproblems.com/149](https://www.erdosproblems.com/149) · [erdosledger.com/problems/149](https://erdosledger.com/problems/149) · [erdosproblems.ai/problems/149](https://erdosproblems.ai/problems/149) · [erdosproblemaday.com/problem/149](https://erdosproblemaday.com/problem/149) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/149.lean)

### <a id="problem-151"></a>Problem #151

- **Tier:** `Tier B (Targeted Structural / Computational)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos151.erdos_151`
- **Statuses:** Ledger `open` · `teorth` `falsifiable` · `erdosproblems.ai` `open` · EPAD submissions: `8`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/151.lean` · **OEIS:** A403257
- **Subtopics:** Graph theory · **Obstruction class:** `Delicate Extremal & Algebraic Construction`
- **Statement:** Asks whether every graph on $n$ vertices has a clique transversal of at most $n-H(n)$ vertices (Erdős–Gallai), where $H(n)$ is the independence bound for triangle-free graphs. It is open; the best proved bound is $n-\sqrt{2n}+\sqrt2$, and the bound $n-c\sqrt{n\log n}$ claimed for Problem 610 has the conjecture's order.
- **Why hard:** Erdős–Gallai's clique transversal conjecture tau(G) <= n - H(n) connects maximum-clique hitting sets to the triangle-free independence function H(n) ≈ √(n log n); recent bounds approach n - c√(n log n), but exact inequality for all n requires ruling out subtle small-clique overlaps.
- **Technical lever:** Bounded computational, algebraic, or structural sub-problem lever (see strategy_forward).
- **Strategy forward:** Run SAT/ILP counterexample hunt for small n <= 35 (comparing exact tau(G) against exact H(n) = R(3, k)-inverse), and test whether Ajtai–Komlós–Szemerédi / Shearer entropy adapts directly to maximal cliques.
- **Links:** [erdosproblems.com/151](https://www.erdosproblems.com/151) · [erdosledger.com/problems/151](https://erdosledger.com/problems/151) · [erdosproblems.ai/problems/151](https://erdosproblems.ai/problems/151) · [erdosproblemaday.com/problem/151](https://erdosproblemaday.com/problem/151) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/151.lean)

### <a id="problem-159"></a>Problem #159

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos159.erdos_159`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `9`
- **Prize:** $100 · **Formalized:** `FormalConjectures/ErdosProblems/159.lean` · **OEIS:** A403258
- **Subtopics:** Graph theory, Ramsey theory · **Obstruction class:** `Ramsey & Probabilistic-vs-Constructive Gap`
- **Statement:** Asks whether $R(C_4,K_n)\ll n^{2-c}$ for some constant $c>0$.
- **Why hard:** Proving R(C_4, K_n) << n^{2 - c} for some c > 0 (currently O(n^2 / (log n)^2) via Szemerédi; lower bound Ω(n^{3/2}/(log n)^{3/2})) is a famous bottleneck because C_4-free graphs of density n^{-1/2} (polarity graphs) have independence number ~n^{3/4} yet random-like perturbations are hard to rule out.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Explore spectral/entropic or hypergraph-container methods on C_4-free graphs with bounded independence number, or search for denser C_4-free graphs with smaller alpha to probe the lower bound.
- **Links:** [erdosproblems.com/159](https://www.erdosproblems.com/159) · [erdosledger.com/problems/159](https://erdosledger.com/problems/159) · [erdosproblems.ai/problems/159](https://erdosproblems.ai/problems/159) · [erdosproblemaday.com/problem/159](https://erdosproblemaday.com/problem/159) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/159.lean)

### <a id="problem-162"></a>Problem #162

- **Tier:** `Tier B (Targeted Structural / Computational)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos162.erdos_162`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `1`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/162.lean` · **OEIS:** None
- **Subtopics:** Combinatorics, Ramsey theory, Discrepancy · **Obstruction class:** `Ramsey & Probabilistic-vs-Constructive Gap`
- **Statement:** Asks whether the size threshold beyond which some 2-coloring of $K_n$ balances every large induced subgraph grows like $c_\alpha\log n$. With the threshold corrected to the smallest such size, this is the question of Problem 563, which is open.
- **Why hard:** Proving the sharp asymptotic F(n, alpha) ~ c_alpha log n for 2-colorings of K_n balanced on all induced subgraphs of size >= k (also #563) requires determining the exact leading constant c_alpha of the first-moment/alteration threshold — matching random-graph large-deviation rates.
- **Technical lever:** Bounded computational, algebraic, or structural sub-problem lever (see strategy_forward).
- **Strategy forward:** Apply second-moment / Lovász Local Lemma / martingale concentration around the random-coloring threshold p = 1/2 to pin down c_alpha via the exact binary entropy rate I(alpha), paired with Lean verification.
- **Links:** [erdosproblems.com/162](https://www.erdosproblems.com/162) · [erdosledger.com/problems/162](https://erdosledger.com/problems/162) · [erdosproblems.ai/problems/162](https://erdosproblems.ai/problems/162) · [erdosproblemaday.com/problem/162](https://erdosproblemaday.com/problem/162) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/162.lean)

### <a id="problem-165"></a>Problem #165

- **Tier:** `Tier D (Landmark Wall)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos165.erdos_165`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `3`
- **Prize:** $250 · **Formalized:** `FormalConjectures/ErdosProblems/165.lean` · **OEIS:** A000791
- **Subtopics:** Graph theory, Ramsey theory · **Obstruction class:** `Ramsey & Probabilistic-vs-Constructive Gap`
- **Statement:** Asks for an asymptotic formula for $R(3,k)$. The order $k^2/\log k$ is known, and the constant lies between $1/2$ and $1$.
- **Why hard:** Determining the exact leading constant c in R(3, k) ~ c k^2 / log k (known to lie in [1/2, 1], raised from 1/4 to 1/2 in 2025) requires closing the gap between triangle-free random-process analysis and the known upper bound.
- **Technical lever:** Landmark barrier; restricted to conditional theorems, finite ranges, or sub-regimes.
- **Strategy forward:** Target incremental constant refinements via triangle-free nibble / differential-equation method or nibble-with-reservoir analysis; full exact constant is a landmark wall.
- **Links:** [erdosproblems.com/165](https://www.erdosproblems.com/165) · [erdosledger.com/problems/165](https://erdosledger.com/problems/165) · [erdosproblems.ai/problems/165](https://erdosproblems.ai/problems/165) · [erdosproblemaday.com/problem/165](https://erdosproblemaday.com/problem/165) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/165.lean)

### <a id="problem-167"></a>Problem #167

- **Tier:** `Tier B (Targeted Structural / Computational)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos167.erdos_167`
- **Statuses:** Ledger `open` · `teorth` `falsifiable` · `erdosproblems.ai` `open` · EPAD submissions: `19`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/167.lean` · **OEIS:** None
- **Subtopics:** Graph theory · **Obstruction class:** `Delicate Extremal & Algebraic Construction`
- **Statement:** Asks whether a graph with at most $k$ edge-disjoint triangles can be made triangle-free by deleting at most $2k$ edges (Tuza's conjecture). It is open, the erdosproblems.com label was falsifiable, and Haxell's $66/23$ is the best refereed constant.
- **Why hard:** Tuza's conjecture (tau_3(G) <= 2 nu_3(G) for triangle-hitting vs triangle-packing; tight for K_4 and K_5) stands at 66/23 ≈ 2.87 (Haxell) via fractional-packing/LP duality, because fractional tau_3* <= 2 nu_3* holds while integrality gaps resist local rounding.
- **Technical lever:** Bounded computational, algebraic, or structural sub-problem lever (see strategy_forward).
- **Strategy forward:** Run dual-track: (1) targeted SAT/ILP counterexample hunt on K_4-free / dense-triangle-overlap graphs near the integrality-gap boundary; (2) improve Haxell's 66/23 via strengthened fractional-to-integral rounding on K_4-free graphs.
- **Links:** [erdosproblems.com/167](https://www.erdosproblems.com/167) · [erdosledger.com/problems/167](https://erdosledger.com/problems/167) · [erdosproblems.ai/problems/167](https://erdosproblems.ai/problems/167) · [erdosproblemaday.com/problem/167](https://erdosproblemaday.com/problem/167) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/167.lean)

### <a id="problem-544"></a>Problem #544

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos544.erdos_544.parts.i / Erdos544.erdos_544.parts.ii`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `4`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/544.lean` · **OEIS:** A000791
- **Subtopics:** Graph theory, Ramsey theory · **Obstruction class:** `Ramsey & Probabilistic-vs-Constructive Gap`
- **Statement:** Asks whether the gap $R(3,k+1)-R(3,k)$ between consecutive Ramsey numbers of a triangle against a complete graph tends to infinity, and whether it is $o(k)$. Both are open, and the gap is known only to lie between $3$ and $k+1$.
- **Why hard:** Proving R(3, k+1) - R(3, k) -> ∞ and testing whether R(3, k+1) - R(3, k) = o(k) requires fine discrete regularity of off-diagonal Ramsey numbers (known only 3 <= Δ <= k + 1), because small perturbations of extremal triangle-free graphs are not understood.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Attempt to push the lower bound above 3 (e.g., proving Δ >= 4 or Ω(log k)) by analyzing vertex-deletion/duplication stability in maximal triangle-free graphs on R(3, k) - 1 vertices.
- **Links:** [erdosproblems.com/544](https://www.erdosproblems.com/544) · [erdosledger.com/problems/544](https://erdosledger.com/problems/544) · [erdosproblems.ai/problems/544](https://erdosproblems.ai/problems/544) · [erdosproblemaday.com/problem/544](https://erdosproblemaday.com/problem/544) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/544.lean)

### <a id="problem-545"></a>Problem #545

- **Tier:** `Tier B (Targeted Structural / Computational)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos545.erdos_545`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `5`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/545.lean` · **OEIS:** A059442
- **Subtopics:** Graph theory, Ramsey theory · **Obstruction class:** `Ramsey & Probabilistic-vs-Constructive Gap`
- **Statement:** Asks whether, for all large $m$, the graph with $m$ edges that is as complete as possible has the largest Ramsey number among graphs with $m$ edges and no isolated vertices; open. The erdosproblems.com wording, for every $m$, fails at two edges.
- **Why hard:** Whether the 'as complete as possible' graph H on m edges maximizes R(G) among all m-edge graphs without isolated vertices (for large m; small-m edge case fails at m = 2) pits dense-clique Ramsey blowup against sparse high-girth/multi-component structures.
- **Technical lever:** Bounded computational, algebraic, or structural sub-problem lever (see strategy_forward).
- **Strategy forward:** Verify the exact FormalConjectures quantifier (all m vs large m), run exact SAT/Ramsey computations for m <= 15 to hunt for non-trivial small-m counterexamples, and test whether known R(K_n, K_n) stability bounds force near-complete maximizers.
- **Links:** [erdosproblems.com/545](https://www.erdosproblems.com/545) · [erdosledger.com/problems/545](https://erdosledger.com/problems/545) · [erdosproblems.ai/problems/545](https://erdosproblems.ai/problems/545) · [erdosproblemaday.com/problem/545](https://erdosproblemaday.com/problem/545) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/545.lean)

### <a id="problem-552"></a>Problem #552

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos552.erdos_552.parts.i / Erdos552.erdos_552.parts.ii`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `8`
- **Prize:** $100 · **Formalized:** `FormalConjectures/ErdosProblems/552.lean` · **OEIS:** A006672
- **Subtopics:** Graph theory, Ramsey theory · **Obstruction class:** `Ramsey & Probabilistic-vs-Constructive Gap`
- **Statement:** Asks for the Ramsey number $R(C_4,S_n)$ of a four-cycle against the star with $n$ edges, and whether, for every $c>0$, infinitely many $n$ have $R(C_4,S_n)\le n+\sqrt{n}-c$.
- **Why hard:** Determining R(C_4, S_n) (star Ramsey number, equivalent to C_4-free max-edge/min-degree #85; known n + √n - c fails/holds depending on prime-power proximity, with lower bound n + √n - 6 n^{11/40}) asks whether R(C_4, S_n) <= n + √n - c infinitely often for EVERY c > 0.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Look for a clean explicit infinite sequence of n (lying strictly in the gap between consecutive prime-power squares q^2 + q + 1) where C_4-free extremal graphs lose >= c edges per vertex, using polarity-graph defect analysis.
- **Links:** [erdosproblems.com/552](https://www.erdosproblems.com/552) · [erdosledger.com/problems/552](https://erdosledger.com/problems/552) · [erdosproblems.ai/problems/552](https://erdosproblems.ai/problems/552) · [erdosproblemaday.com/problem/552](https://erdosproblemaday.com/problem/552) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/552.lean)

### <a id="problem-554"></a>Problem #554

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos554.erdos_554`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `3`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/554.lean` · **OEIS:** A003323
- **Subtopics:** Graph theory, Ramsey theory · **Obstruction class:** `Ramsey & Probabilistic-vs-Constructive Gap`
- **Statement:** Asks for a proof that $R_k(C_{2n+1})/R_k(K_3)\to0$ as $k\to\infty$ for every $n\ge2$, where $R_k$ is the $k$-color Ramsey number.
- **Why hard:** Proving lim_{k->∞} R_k(C_{2n+1}) / R_k(K_3) = 0 for fixed n >= 2 requires showing multicolor odd-cycle Ramsey numbers grow strictly slower than multicolor triangle Ramsey numbers (even the exponential base of R_k(K_3) is unknown, between 3.199^k and e k!).
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Attack via relative/coupling arguments: show any k-coloring of K_m avoiding C_{2n+1} can be compressed or recolored into a (k - δk)-coloring avoiding K_3 (so the ratio vanishes without knowing R_k(K_3)).
- **Links:** [erdosproblems.com/554](https://www.erdosproblems.com/554) · [erdosledger.com/problems/554](https://erdosledger.com/problems/554) · [erdosproblems.ai/problems/554](https://erdosproblems.ai/problems/554) · [erdosproblemaday.com/problem/554](https://erdosproblemaday.com/problem/554) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/554.lean)

### <a id="problem-555"></a>Problem #555

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos555.erdos_555`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `4`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/555.lean` · **OEIS:** A389313
- **Subtopics:** Graph theory, Ramsey theory · **Obstruction class:** `Ramsey & Probabilistic-vs-Constructive Gap`
- **Statement:** Asks for the $k$-color Ramsey number $R_k(C_{2n})$ of the even cycle on $2n$ vertices.
- **Why hard:** Determining multicolor even-cycle Ramsey numbers R_k(C_{2n}) (known for n = 2: ~ k^2; for general n, known k^{n/(n-1)} upper vs lower bounds are tied to even-cycle Turán exponents ex(N, C_{2n}) in #572) inherits the exact even-cycle Turán wall.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Focus on small n = 2 (tightening R_k(C_4) = k^2 + k + 1 vs k^2 + 2 around non-prime-power k) or n = 3 (R_k(C_6), where Wenger/generalized-hexagon constructions exist) via algebraic colorings.
- **Links:** [erdosproblems.com/555](https://www.erdosproblems.com/555) · [erdosledger.com/problems/555](https://erdosledger.com/problems/555) · [erdosproblems.ai/problems/555](https://erdosproblems.ai/problems/555) · [erdosproblemaday.com/problem/555](https://erdosproblemaday.com/problem/555) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/555.lean)

### <a id="problem-558"></a>Problem #558

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos558.erdos_558`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `5`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/558.lean` · **OEIS:** None
- **Subtopics:** Graph theory, Ramsey theory · **Obstruction class:** `Ramsey & Probabilistic-vs-Constructive Gap`
- **Statement:** Asks for the $k$-color Ramsey number $R_k(K_{s,t})$ of the complete bipartite graph with $s$ vertices in one class and $t$ in the other.
- **Why hard:** Determining multicolor bipartite Ramsey numbers R_k(K_{s,t}) (projective/norm-graph results give R_k(K_{s,t}) ~ (t-1) k^s for t large vs s, while general small (s, t) like K_{3,3} or K_{4,4} hit the Zarankiewicz Turán barrier #714).
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Target the exact missing small pairs (e.g., K_{2,3}, K_{3,3}) using algebraic finite-field colorings (norm graphs / affine-plane decompositions) to pin down exact leading powers of k.
- **Links:** [erdosproblems.com/558](https://www.erdosproblems.com/558) · [erdosledger.com/problems/558](https://erdosledger.com/problems/558) · [erdosproblems.ai/problems/558](https://erdosproblems.ai/problems/558) · [erdosproblemaday.com/problem/558](https://erdosproblemaday.com/problem/558) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/558.lean)

### <a id="problem-560"></a>Problem #560

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos560.erdos_560`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `3`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/560.lean` · **OEIS:** None
- **Subtopics:** Graph theory, Ramsey theory · **Obstruction class:** `Ramsey & Probabilistic-vs-Constructive Gap`
- **Statement:** Asks for the size Ramsey number of $K_{n,n}$, the complete bipartite graph with $n$ vertices on each side; its order is known to lie between $n^22^n$ and $n^32^n$.
- **Why hard:** Determining the size Ramsey number R_hat(K_{n,n}) is tightly pinched between c_1 n^2 2^n (Conlon–Fox–Wigderson / Erdős–Rousseau) and c_2 n^3 2^n (Erdős–Faudree–Rousseau–Schelp) — just a single factor of n separates upper and lower bounds.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Attack the single factor-of-n gap via random-graph / container counting of K_{n,n}-free 2-colorings of sparse host graphs H (n^{2+ε} 2^n edges) to test whether the true order is n^2 2^n or n^3 2^n.
- **Links:** [erdosproblems.com/560](https://www.erdosproblems.com/560) · [erdosledger.com/problems/560](https://erdosledger.com/problems/560) · [erdosproblems.ai/problems/560](https://erdosproblems.ai/problems/560) · [erdosproblemaday.com/problem/560](https://erdosproblemaday.com/problem/560) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/560.lean)

### <a id="problem-563"></a>Problem #563

- **Tier:** `Tier B (Targeted Structural / Computational)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos563.erdos_563`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `11`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/563.lean` · **OEIS:** None
- **Subtopics:** Graph theory, Ramsey theory, Hypergraphs · **Obstruction class:** `Ramsey & Probabilistic-vs-Constructive Gap`
- **Statement:** Asks for a proof that $F(n,\alpha)\sim c_\alpha\log n$ for each $0\le\alpha<1/2$, where $F(n,\alpha)$ is the least $m$ such that some two-coloring of $K_n$ gives every set $X$ of at least $m$ vertices more than $\alpha\binom{|X|}{2}$ edges of each color.
- **Why hard:** Proving F(n, alpha) ~ c_alpha log n for 2-colorings of K_n where every >= m-vertex set has > alpha fraction of both colors (the corrected twin of #162) needs matching the exact random-coloring entropy constant c_alpha via upper and lower large-deviation bounds.
- **Technical lever:** Bounded computational, algebraic, or structural sub-problem lever (see strategy_forward).
- **Strategy forward:** Solve jointly with #162: pair the random-coloring LLL/first-moment upper bound with a sharpened density-increment/entropy lower bound pinning down the exact constant c_alpha, then bridge to both FC files.
- **Links:** [erdosproblems.com/563](https://www.erdosproblems.com/563) · [erdosledger.com/problems/563](https://erdosledger.com/problems/563) · [erdosproblems.ai/problems/563](https://erdosproblems.ai/problems/563) · [erdosproblemaday.com/problem/563](https://erdosproblemaday.com/problem/563) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/563.lean)

### <a id="problem-567"></a>Problem #567

- **Tier:** `Tier B (Targeted Structural / Computational)` · **Claim state:** `partial-claim` · **Target clause:** `Erdos567.erdos_567.parts.i / Erdos567.erdos_567.parts.ii / Erdos567.erdos_567.parts.iii`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `3`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/567.lean` · **OEIS:** None
- **Subtopics:** Graph theory, Ramsey theory · **Obstruction class:** `Ramsey & Probabilistic-vs-Constructive Gap`
- **Statement:** Asks whether each of the cube $Q_3$, the graph $K_{3,3}$ and the graph $H_5$ ($K_4$ with one edge subdivided) is Ramsey size linear; open, with partial results.
- **Why hard:** Ramsey size-linearity of Q_3, K_{3,3}, and H_5: Part (iii) (H_5) was disproved unconditionally in Lean 4 in Dec 2026 (spiderduckpig/erdos-567); Parts (i) (Q_3) and (ii) (K_{3,3}) remain open in extremal Ramsey theory.
- **Technical lever:** Bounded computational, algebraic, or structural sub-problem lever (see strategy_forward).
- **Strategy forward:** Do NOT re-prove H_5 (already Lean-disproved publicly); attack K_{3,3} (parts.ii) and Q_3 (parts.i) by combining Brown's K_{3,3}-free norm graphs / probabilistic deletions with sparse expander targets H (testing whether R(K_{3,3}, K_s) or R(Q_3, H) beats linear in e(H)).
- **Alert (⚠️):** Partial-claim alert (verified 2026-12-30): Part (iii) (H_5) was disproved in Lean 4 (https://github.com/spiderduckpig/erdos-567, 2026-12-26); Parts (i) (Q_3) and (ii) (K_{3,3}) remain open.
- **Links:** [erdosproblems.com/567](https://www.erdosproblems.com/567) · [erdosledger.com/problems/567](https://erdosledger.com/problems/567) · [erdosproblems.ai/problems/567](https://erdosproblems.ai/problems/567) · [erdosproblemaday.com/problem/567](https://erdosproblemaday.com/problem/567) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/567.lean)

### <a id="problem-568"></a>Problem #568

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos568.erdos_568`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `4`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/568.lean` · **OEIS:** None
- **Subtopics:** Graph theory, Ramsey theory · **Obstruction class:** `Ramsey & Probabilistic-vs-Constructive Gap`
- **Statement:** Asks whether every graph $G$ with $R(G,T_n)\ll n$ for all trees $T_n$ on $n$ vertices and $R(G,K_n)\ll n^2$ satisfies $R(G,H)\ll m$ for every graph $H$ with $m$ edges and no isolated vertices.
- **Why hard:** Asking whether R(G, T_n) << n and R(G, K_n) << n^2 together imply Ramsey size-linearity R(G, H) << m for all m-edge H requires ruling out graphs G that behave linearly against trees and quadratically against cliques yet grow super-linearly against sparse expanders H.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Investigate whether graphs near the H_5 boundary (note #567(iii)'s H_5 fails R(H_5, K_s) << s^2 as well) can satisfy R(G, K_n) << n^2 while blowing up against sparse 3-regular expanders H via multi-level algebraic constructions.
- **Links:** [erdosproblems.com/568](https://www.erdosproblems.com/568) · [erdosledger.com/problems/568](https://erdosledger.com/problems/568) · [erdosproblems.ai/problems/568](https://erdosproblems.ai/problems/568) · [erdosproblemaday.com/problem/568](https://erdosproblemaday.com/problem/568) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/568.lean)

### <a id="problem-572"></a>Problem #572

- **Tier:** `Tier D (Landmark Wall)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos572.erdos_572`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `2`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/572.lean` · **OEIS:** A402872
- **Subtopics:** Graph theory, Turán numbers, Cycles, turan number · **Obstruction class:** `Extremal Graph & Hypergraph Turán Barrier`
- **Statement:** Asks whether $\mathrm{ex}(n;C_{2k})\gg n^{1+1/k}$ for every $k\ge3$, that is, whether some $C_{2k}$-free graph on $n$ vertices has that many edges. It is known for $k=3$ and $k=5$ and open for every other $k$.
- **Why hard:** Showing ex(n, C_{2k}) >> n^{1 + 1/k} for all k >= 3 (known only for k = 2, 3, 5 via generalized polygons; algebraic-graph constructions give n^{1 + 2/(3k - 3 + ε)}) is a classic wall in extremal graph theory, blocked by the Feit–Higman theorem ruling out generalized n-gons for other k.
- **Technical lever:** Landmark barrier; restricted to conditional theorems, finite ranges, or sub-regimes.
- **Strategy forward:** Focus on k = 4 (C_8, where the target is n^{5/4} and current algebraic constructions reach n^{6/5}) using random algebraic polynomials and Bukh–Conlon methods.
- **Links:** [erdosproblems.com/572](https://www.erdosproblems.com/572) · [erdosledger.com/problems/572](https://erdosledger.com/problems/572) · [erdosproblems.ai/problems/572](https://erdosproblems.ai/problems/572) · [erdosproblemaday.com/problem/572](https://erdosproblemaday.com/problem/572) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/572.lean)

### <a id="problem-576"></a>Problem #576

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos576.erdos_576`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `5`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/576.lean` · **OEIS:** A402951
- **Subtopics:** Graph theory, Turán numbers, turan number · **Obstruction class:** `Extremal Graph & Hypergraph Turán Barrier`
- **Statement:** Asks for the behaviour of $\mathrm{ex}(n;Q_k)$, the most edges of a graph on $n$ vertices with no $k$-dimensional hypercube $Q_k$. For the cube the order lies between $n^{3/2}$ and $n^{8/5}$, which refutes Erdős's first guess.
- **Why hard:** Determining ex(n, Q_k) for the k-dimensional hypercube (even for Q_3: Erdős–Simonovits upper bound O(n^{8/5}) vs lower bound Ω(n^{3/2}); Janzer–Sudakov improved the upper bound slightly below 8/5) lacks an algebraic Q_3-free graph matching the Pinchasi–Sharir / homomorphism-density upper exponent.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Attack Q_3 specifically: test Bukh–Conlon random-polynomial constructions over F_q and incidence-geometry constructions to beat Ω(n^{3/2}), or sharpen homomorphism-inequality / Sidorenko-type upper bounds.
- **Links:** [erdosproblems.com/576](https://www.erdosproblems.com/576) · [erdosledger.com/problems/576](https://erdosledger.com/problems/576) · [erdosproblems.ai/problems/576](https://erdosproblems.ai/problems/576) · [erdosproblemaday.com/problem/576](https://erdosproblemaday.com/problem/576) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/576.lean)

### <a id="problem-580"></a>Problem #580

- **Tier:** `Tier B (Targeted Structural / Computational)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos580.erdos_580`
- **Statuses:** Ledger `open` · `teorth` `decidable` · `erdosproblems.ai` `open` · EPAD submissions: `7`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/580.lean` · **OEIS:** None
- **Subtopics:** Graph theory · **Obstruction class:** `Finite Verification & Threshold-Collapse Gap`
- **Statement:** Asks whether every graph on $n$ vertices in which at least $n/2$ vertices have degree at least $n/2$ contains every tree on at most $n/2$ vertices. Proved for all sufficiently large $n$ in 2011, leaving finitely many small orders unchecked.
- **Why hard:** The Loebl-Komlos-Sos conjecture (at least n/2 vertices of degree >= n/2 forces every tree on <= n/2 vertices) was proved for all sufficiently large n in 2011 via the regularity lemma (with a subsequent asymptotic generalization to arbitrary k), leaving a finite set of small orders whose effective regularity threshold N_0 is far beyond direct enumeration.
- **Technical lever:** Bounded computational, algebraic, or structural sub-problem lever (see strategy_forward).
- **Strategy forward:** Before attempting finite SAT/ILP verification, replace the regularity step with an effective regularity-free stability bound to bring N_0 into a computable range.
- **Links:** [erdosproblems.com/580](https://www.erdosproblems.com/580) · [erdosledger.com/problems/580](https://erdosledger.com/problems/580) · [erdosproblems.ai/problems/580](https://erdosproblems.ai/problems/580) · [erdosproblemaday.com/problem/580](https://erdosproblemaday.com/problem/580) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/580.lean)

### <a id="problem-583"></a>Problem #583

- **Tier:** `Tier B (Targeted Structural / Computational)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos583.erdos_583`
- **Statuses:** Ledger `open` · `teorth` `falsifiable` · `erdosproblems.ai` `open` · EPAD submissions: `12`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/583.lean` · **OEIS:** None
- **Subtopics:** Graph theory · **Obstruction class:** `Delicate Extremal & Algebraic Construction`
- **Statement:** Asks whether every connected graph on $n$ vertices can be partitioned into at most $\lceil n/2\rceil$ edge-disjoint paths (Gallai's path decomposition conjecture). It is proved for several classes and open in general.
- **Why hard:** Gallai's path-decomposition conjecture (every connected n-vertex graph partitions into <= ceil(n/2) edge-disjoint paths; proved for even-degree graphs, planar graphs, and many sparse classes) fails standard Eulerian-trail splitting whenever odd-degree vertices cluster in dense odd-component cores.
- **Technical lever:** Bounded computational, algebraic, or structural sub-problem lever (see strategy_forward).
- **Strategy forward:** Run targeted SAT/branch-and-bound counterexample hunts on small non-planar graphs with all-odd degrees and high treewidth (n = 12..30), paired with discharging/Eulerian-matching reductions on dense subfamilies.
- **Links:** [erdosproblems.com/583](https://www.erdosproblems.com/583) · [erdosledger.com/problems/583](https://erdosledger.com/problems/583) · [erdosproblems.ai/problems/583](https://erdosproblems.ai/problems/583) · [erdosproblemaday.com/problem/583](https://erdosproblemaday.com/problem/583) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/583.lean)

### <a id="problem-584"></a>Problem #584

- **Tier:** `Tier B (Targeted Structural / Computational)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos #584 (unformalized)`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `2`
- **Prize:** — · **Formalized:** Unformalized · **OEIS:** None
- **Subtopics:** Graph theory, Cycles · **Obstruction class:** `Delicate Extremal & Algebraic Construction`
- **Statement:** Asks whether every graph on $n$ vertices with $\delta n^2$ edges, where $\delta$ may shrink as a power of $n$, contains dense subgraphs in which any two edges lie together on a short cycle.
- **Why hard:** Finding dense subgraphs H_1 (>> δ^3 n^2 edges, every pair of edges on a C_{<=6} and incident pairs on a C_4) and H_2 (>> δ^2 n^2 edges, every pair on a C_{<=8}) in any graph with δ n^2 edges requires a clean iterative cleaning/dependent-random-choice lemma that survives shrinking δ = n^{-c}.
- **Technical lever:** Bounded computational, algebraic, or structural sub-problem lever (see strategy_forward).
- **Strategy forward:** First formalize cleanly in Lean (no FC file yet), then run dual-direction probe: test sparse algebraic/random-blowup counterexamples for shrinking δ = n^{-c} vs a 2-step dependent-random-choice / high-codegree core cleaning proof.
- **Links:** [erdosproblems.com/584](https://www.erdosproblems.com/584) · [erdosledger.com/problems/584](https://erdosledger.com/problems/584) · [erdosproblems.ai/problems/584](https://erdosproblems.ai/problems/584) · [erdosproblemaday.com/problem/584](https://erdosproblemaday.com/problem/584)

### <a id="problem-585"></a>Problem #585

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos585.erdos_585`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `5`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/585.lean` · **OEIS:** A402994
- **Subtopics:** Graph theory, Cycles · **Obstruction class:** `Delicate Extremal & Algebraic Construction`
- **Statement:** Asks for the maximum number of edges in a graph on $n$ vertices with no two edge-disjoint cycles on the same vertex set. The maximum is known to be $\Omega(n\log\log n)$ and $O(n(\log n)^t)$ for some constant $t$.
- **Why hard:** Determining the maximum number of edges in an n-vertex graph with no two edge-disjoint cycles on the same vertex set (2024 sublinear-expander bounds pushed the upper bound down to O(n (log n)^t) vs lower bound Ω(n log log n)) still leaves a polylog-vs-log-log gap.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Analyze whether the 2024 sublinear-expander decomposition can drop (log n)^t to O(n log n) or O(n log log n), or construct denser graphs avoiding edge-disjoint same-vertex-set cycles via high-girth Cayley lifts.
- **Links:** [erdosproblems.com/585](https://www.erdosproblems.com/585) · [erdosledger.com/problems/585](https://erdosledger.com/problems/585) · [erdosproblems.ai/problems/585](https://erdosproblems.ai/problems/585) · [erdosproblemaday.com/problem/585](https://erdosproblemaday.com/problem/585) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/585.lean)

### <a id="problem-600"></a>Problem #600

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos600.erdos_600.parts.i / Erdos600.erdos_600.parts.ii`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `9`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/600.lean` · **OEIS:** A400028
- **Subtopics:** Graph theory · **Obstruction class:** `Extremal Graph & Hypergraph Turán Barrier`
- **Statement:** Let $e(n,r)$ be the least number of edges that forces an edge in at least $r$ triangles in an $n$-vertex graph where every edge lies in a triangle. Asks whether $e(n,r+1)-e(n,r)\to\infty$ and $e(n,r+1)/e(n,r)\to1$.
- **Why hard:** For e(n, r) (min edges in an n-vertex graph where every edge lies in a triangle forcing an edge in >= r triangles), proving e(n, r+1) - e(n, r) -> ∞ and e(n, r+1)/e(n, r) -> 1 connects directly to Ruzsa–Szemerédi (6, 3)-graphs and Behrend-type density jumps.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Attack the ratio e(n, r+1)/e(n, r) -> 1 first via blowup/edge-duplication stability of extremal (r-1)-book-free triangle-covered graphs, while testing exact small-n jumps computationally.
- **Links:** [erdosproblems.com/600](https://www.erdosproblems.com/600) · [erdosledger.com/problems/600](https://erdosledger.com/problems/600) · [erdosproblems.ai/problems/600](https://erdosproblems.ai/problems/600) · [erdosproblemaday.com/problem/600](https://erdosproblemaday.com/problem/600) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/600.lean)

### <a id="problem-609"></a>Problem #609

- **Tier:** `Tier B (Targeted Structural / Computational)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos609.erdos_609`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `1`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/609.lean` · **OEIS:** None
- **Subtopics:** Graph theory, Ramsey theory · **Obstruction class:** `Ramsey & Probabilistic-vs-Constructive Gap`
- **Statement:** Asks for estimates of the least $m$ such that every $n$-coloring of the edges of $K_{2^n+1}$ has a monochromatic odd cycle of length at most $m$.
- **Why hard:** Bounding the minimal forced odd-cycle length f(n) in n-colorings of K_{2^n + 1} has a huge open gap 2^{Ω(√(log n))} <= f(n) <= O(n^{3/2} 2^{n/2}) (Day–Johnson vs Janzer–Yip), with exact values known only up to f(3)=5, f(4)=7.
- **Technical lever:** Bounded computational, algebraic, or structural sub-problem lever (see strategy_forward).
- **Strategy forward:** Run dual-track: (1) compute exact f(5) (K_{33}, 5 colors) via SAT/symmetry-breaking to spot the extremal Cayley/group-coloring pattern; (2) construct explicit Cayley/Hamming-cube n-colorings of K_{2^n+1} to raise the lower bound toward c^n or tighten Janzer–Yip's upper recurrence.
- **Links:** [erdosproblems.com/609](https://www.erdosproblems.com/609) · [erdosledger.com/problems/609](https://erdosledger.com/problems/609) · [erdosproblems.ai/problems/609](https://erdosproblems.ai/problems/609) · [erdosproblemaday.com/problem/609](https://erdosproblemaday.com/problem/609) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/609.lean)

### <a id="problem-614"></a>Problem #614

- **Tier:** `Tier B (Targeted Structural / Computational)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos614.erdos_614`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `7`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/614.lean` · **OEIS:** A400809, A400627, A400628
- **Subtopics:** Graph theory · **Obstruction class:** `Delicate Extremal & Algebraic Construction`
- **Statement:** Asks for the fewest edges in a graph on $n$ vertices in which every set of $k+2$ vertices induces a subgraph of maximum degree at least $k$.
- **Why hard:** Determining f(n, k) (fewest edges in an n-vertex graph where every (k+2)-set induces max degree >= k) is a local-density Turán-complement problem with clean small-parameter structure (equivalent to every induced (k+2)-subgraph having an almost-universal vertex).
- **Technical lever:** Bounded computational, algebraic, or structural sub-problem lever (see strategy_forward).
- **Strategy forward:** Compute exact f(n, k) for small k = 2, 3, 4 via SAT/ILP to identify the exact extremal graph family (disjoint cliques / Turán complements with small vertex modifications), then prove general-n formulas in Lean.
- **Links:** [erdosproblems.com/614](https://www.erdosproblems.com/614) · [erdosledger.com/problems/614](https://erdosledger.com/problems/614) · [erdosproblems.ai/problems/614](https://erdosproblems.ai/problems/614) · [erdosproblemaday.com/problem/614](https://erdosproblemaday.com/problem/614) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/614.lean)

### <a id="problem-626"></a>Problem #626

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos626.erdos_626.parts.i / Erdos626.erdos_626.parts.ii`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `2`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/626.lean` · **OEIS:** None
- **Subtopics:** Graph theory, Chromatic number, Cycles · **Obstruction class:** `Delicate Extremal & Algebraic Construction`
- **Statement:** Asks whether, for $k\ge 4$, the largest girth of an $n$-vertex graph with chromatic number $k$, divided by $\log n$, tends to a limit.
- **Why hard:** Existence of lim g_k(n)/log n (max girth of an n-vertex k-chromatic graph, k >= 4) and lim log h^{(m)}(n)/log n (max chromatic number at girth > m) is blocked by the gap between Erdős's probabilistic alteration bound and Ramanujan/Lubotzky–Phillips–Sarnak algebraic high-girth graphs.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Focus on improving the explicit lower/upper constant gap for k = 4 (g_4(n)/log n) or small girth m = 4, 5 (h^{(4)}(n) vs triangle-free n/log n) via random-graph nibble / alteration refinements.
- **Links:** [erdosproblems.com/626](https://www.erdosproblems.com/626) · [erdosledger.com/problems/626](https://erdosledger.com/problems/626) · [erdosproblems.ai/problems/626](https://erdosproblems.ai/problems/626) · [erdosproblemaday.com/problem/626](https://erdosproblemaday.com/problem/626) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/626.lean)

### <a id="problem-627"></a>Problem #627

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos627.erdos_627`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `1`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/627.lean` · **OEIS:** None
- **Subtopics:** Graph theory, Chromatic number · **Obstruction class:** `Ramsey & Probabilistic-vs-Constructive Gap`
- **Statement:** Asks whether $f(n)/(n/(\log_2 n)^2)$ tends to a limit, where $f(n)$ is the largest ratio $\chi(G)/\omega(G)$ of chromatic number to clique number over graphs $G$ on $n$ vertices.
- **Why hard:** Existence of lim f(n) / (n / (log_2 n)^2) for max chi(G)/omega(G) over n-vertex graphs is tightly coupled to the exact leading constant of diagonal Ramsey numbers (#77) and the random graph G(n, 1/2) chromatic/clique ratio.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Treat existence of the exact limit as Ramsey-coupled; restrict work to tightening the constant interval between the random-graph lower bound (1/4) and upper bounds.
- **Links:** [erdosproblems.com/627](https://www.erdosproblems.com/627) · [erdosledger.com/problems/627](https://erdosledger.com/problems/627) · [erdosproblems.ai/problems/627](https://erdosproblems.ai/problems/627) · [erdosproblemaday.com/problem/627](https://erdosproblemaday.com/problem/627) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/627.lean)

### <a id="problem-628"></a>Problem #628

- **Tier:** `Tier B (Targeted Structural / Computational)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos628.erdos_628`
- **Statuses:** Ledger `open` · `teorth` `falsifiable` · `erdosproblems.ai` `open` · EPAD submissions: `9`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/628.lean` · **OEIS:** None
- **Subtopics:** Graph theory, Chromatic number · **Obstruction class:** `Delicate Extremal & Algebraic Construction`
- **Statement:** Asks whether a graph with chromatic number $k$ and no $K_k$ must have two disjoint subgraphs of chromatic numbers $\ge a$ and $\ge b$ whenever $a,b\ge 2$ and $a+b=k+1$.
- **Why hard:** The Erdős–Lovász Tihany conjecture (every K_k-free graph with chi(G) = k splits into vertex-disjoint subgraphs of chromatic numbers >= a, >= b for a + b = k + 1) is proved for a <= 3, for quasi-line graphs, and for k <= 5, leaving a = 4, b = 4 (k = 7) as the smallest open case.
- **Technical lever:** Bounded computational, algebraic, or structural sub-problem lever (see strategy_forward).
- **Strategy forward:** Focus directly on the minimal open case (a, b) = (4, 4), k = 7 (or small counterexample hunts via SAT on 7-critical K_7-free graphs), and check whether Stiebitz's Kempe-chain / critical-graph decomposition lifts from a = 3 to a = 4.
- **Links:** [erdosproblems.com/628](https://www.erdosproblems.com/628) · [erdosledger.com/problems/628](https://erdosledger.com/problems/628) · [erdosproblems.ai/problems/628](https://erdosproblems.ai/problems/628) · [erdosproblemaday.com/problem/628](https://erdosproblemaday.com/problem/628) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/628.lean)

### <a id="problem-629"></a>Problem #629

- **Tier:** `Tier A (High AI/Hybrid Tractability)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos629.erdos_629 (whole-function equality n = erdos_629.answer; finite subgoal k = 4 narrows one value only)`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `5`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/629.lean` · **OEIS:** None
- **Subtopics:** Graph theory, Chromatic number · **Obstruction class:** `Finite Verification & Threshold-Collapse Gap`
- **Statement:** Asks for the least number of vertices $n(k)$ of a bipartite graph whose list chromatic number exceeds $k$; open, with $n(2)=6$ and $n(3)=14$ known.
- **Why hard:** Determining the minimal vertex count n(k) of a non-k-choosable bipartite graph (n(2) = 6, n(3) = 14) has been pinched for k = 4 into the finite window 30 < n(4) <= 39 (plasma-ai/erdos proved n(4) > 30; EPAD reports reduced <= 39 to palette sizes 11 <= q <= 22).
- **Technical lever:** Finite local subgoal k = 4 sits in 30 < n(4) <= 39 (palette sizes 11 <= q <= 22) and is testable via symmetry-broken SAT + DRAT; note upstream Erdos629.erdos_629 (629.lean:64) asks for the whole-function equality n = erdos_629.answer.
- **Strategy forward:** Use k = 4 (30 < n(4) <= 39, equivalent to smallest non-2-colorable 4-uniform-like list system on 31..39 vertices) as a concrete finite local subgoal via symmetry-broken SAT + DRAT certificate in Lean 4, while explicitly scoping it as one value rather than closing the full function equality Erdos629.erdos_629 (n = erdos_629.answer).
- **Links:** [erdosproblems.com/629](https://www.erdosproblems.com/629) · [erdosledger.com/problems/629](https://erdosledger.com/problems/629) · [erdosproblems.ai/problems/629](https://erdosproblems.ai/problems/629) · [erdosproblemaday.com/problem/629](https://erdosproblemaday.com/problem/629) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/629.lean)

### <a id="problem-667"></a>Problem #667

- **Tier:** `Tier A (High AI/Hybrid Tractability)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos667.erdos_667`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `6`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/667.lean` · **OEIS:** None
- **Subtopics:** Graph theory, Ramsey theory · **Obstruction class:** `Extremal Graph & Hypergraph Turán Barrier`
- **Statement:** Asks whether $c(p,q)$, the growth exponent of the largest clique forced when every $p$ vertices span at least $q$ edges, is strictly increasing in $q$. Open; the 1997 source gives bounds at the endpoints and a disputed upper bound near the top.
- **Why hard:** Strict monotonicity of the local-density clique exponent c(p, q) for ALL p >= 3 and ALL 1 <= q <= C(p-1, 2) + 1 is universally quantified over (p, q); finding a SINGLE plateau c(p, q) = c(p, q+1) refutes `erdos_667` completely (and `667.lean` already notes an error in EFRS94 at (6, 10)).
- **Technical lever:** Universally quantified strict monotonicity over all (p, q); a single complement-Turan plateau c(p, q) = c(p, q+1) refutes the full statement in Lean.
- **Strategy forward:** Scan small pairs (p, q) (5 <= p <= 12, near q = C(p, 2) - k) using complement-Turán duality to locate two adjacent values q, q+1 whose forbidden complement families share the exact same Turán/Zarankiewicz exponent (e.g., via Brown / Kollár–Rónyai–Szabó algebraic graphs + Caro–Wei), then formalize the 1-pair disproof in Lean 4.
- **Links:** [erdosproblems.com/667](https://www.erdosproblems.com/667) · [erdosledger.com/problems/667](https://erdosledger.com/problems/667) · [erdosproblems.ai/problems/667](https://erdosproblems.ai/problems/667) · [erdosproblemaday.com/problem/667](https://erdosproblemaday.com/problem/667) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/667.lean)

### <a id="problem-714"></a>Problem #714

- **Tier:** `Tier D (Landmark Wall)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos714.erdos_714`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `13`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/714.lean` · **OEIS:** A400308
- **Subtopics:** Graph theory, Turán numbers, turan number · **Obstruction class:** `Extremal Graph & Hypergraph Turán Barrier`
- **Statement:** Asks whether the maximum number of edges in a $K_{r,r}$-free graph on $n$ vertices is $\gg n^{2-1/r}$.
- **Why hard:** Showing ex(n, K_{r,r}) >> n^{2 - 1/r} (matching the Kővári–Sós–Turán upper bound; known only for r = 2 via projective planes and r = 3 via Brown's norm graph; open for all r >= 4) is a famous algebraic-combinatorics wall because Kollár–Rónyai–Szabó projective norm graphs only forbid K_{r, r! + 1}.
- **Technical lever:** Landmark barrier; restricted to conditional theorems, finite ranges, or sub-regimes.
- **Strategy forward:** Target r = 4 (ex(n, K_{4,4}) >> n^{7/4}, currently ~n^{5/3} via Bukh–Conlon / norm graphs) using random algebraic varieties over finite fields or incidence geometries of quadrics.
- **Links:** [erdosproblems.com/714](https://www.erdosproblems.com/714) · [erdosledger.com/problems/714](https://erdosledger.com/problems/714) · [erdosproblems.ai/problems/714](https://erdosproblems.ai/problems/714) · [erdosproblemaday.com/problem/714](https://erdosproblemaday.com/problem/714) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/714.lean)

### <a id="problem-743"></a>Problem #743

- **Tier:** `Tier B (Targeted Structural / Computational)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos743.erdos_743`
- **Statuses:** Ledger `open` · `teorth` `falsifiable` · `erdosproblems.ai` `open` · EPAD submissions: `4`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/743.lean` · **OEIS:** None
- **Subtopics:** Graph theory · **Obstruction class:** `Delicate Extremal & Algebraic Construction`
- **Statement:** Asks whether $K_n$ can always be written as the edge-disjoint union of given trees $T_2,\ldots,T_n$, where $T_k$ has $k$ vertices. This tree packing conjecture of Gyárfás is open, and one arXiv proof claim was withdrawn.
- **Why hard:** Gyárfás's tree packing conjecture (any trees T_2, ..., T_n pack edge-disjointly into K_n; proved for bounded-degree trees and for n <= 10 computationally) fails standard absorption when arbitrary mixes of stars, brooms, and high-diameter trees interact.
- **Technical lever:** Bounded computational, algebraic, or structural sub-problem lever (see strategy_forward).
- **Strategy forward:** Combine SAT/backtracking verification for n = 11, 12 with structural decomposition lemmas handling mixed star-plus-bounded-degree tree families (bridging Fishburn/Bollobás star-packing to JKKO absorption).
- **Links:** [erdosproblems.com/743](https://www.erdosproblems.com/743) · [erdosledger.com/problems/743](https://erdosledger.com/problems/743) · [erdosproblems.ai/problems/743](https://erdosproblems.ai/problems/743) · [erdosproblemaday.com/problem/743](https://erdosproblemaday.com/problem/743) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/743.lean)

### <a id="problem-761"></a>Problem #761

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos761.erdos_761.parts.i / Erdos761.erdos_761.parts.ii`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `7`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/761.lean` · **OEIS:** None
- **Subtopics:** Graph theory, Chromatic number · **Obstruction class:** `Delicate Extremal & Algebraic Construction`
- **Statement:** Asks whether large chromatic number forces large dichromatic number, and whether large cochromatic number forces a subgraph of large dichromatic number. Cochromatic classes induce complete or empty graphs, and dichromatic colorings avoid monochromatic oriented cycles.
- **Why hard:** The Erdős–Neumann-Lara conjecture (large chromatic number forces large dichromatic number; plus cochromatic analogue) is equivalent to ruling out graphs of arbitrarily large chi that admit an acyclic 2-coloring of every orientation — deeply tied to the Erdős–Hajnal conjecture (#61) and oriented Ramsey theory.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Target minimal open small values (e.g., finding the smallest chi forcing dichromatic number >= 3 or >= 4 via SAT on triangle-free / Kneser / Mycielski graphs) rather than the full unbounded conjecture.
- **Links:** [erdosproblems.com/761](https://www.erdosproblems.com/761) · [erdosledger.com/problems/761](https://erdosledger.com/problems/761) · [erdosproblems.ai/problems/761](https://erdosproblems.ai/problems/761) · [erdosproblemaday.com/problem/761](https://erdosproblemaday.com/problem/761) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/761.lean)

### <a id="problem-766"></a>Problem #766

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos766.erdos_766.parts.i / Erdos766.erdos_766.parts.ii`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `9`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/766.lean` · **OEIS:** None
- **Subtopics:** Graph theory, Turán numbers, turan number · **Obstruction class:** `Extremal Graph & Hypergraph Turán Barrier`
- **Statement:** Asks for estimates of $f(n;k,l)$, the least Turán number over graphs with $k$ vertices and $l$ edges, for $k<l\le k^2/4$, and whether it is strictly monotone in $l$. Open; asymptotics are known only at the pairs $(5,6)$ and $(6,9)$.
- **Why hard:** Determining f(n; k, l) = min_{v(G)=k, e(G)=l} ex(n, G) (known asymptotically only at (5, 6) and (6, 9)) and testing strict monotonicity in l requires simultaneously knowing the minimal Turán exponent over EVERY k-vertex l-edge graph (including bipartite graphs whose Turán exponents are open).
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Attack strict monotonicity for fixed small k = 5, 6, 7 (checking whether two adjacent l, l+1 share the same minimal bipartite Turán exponent, e.g., C_4-subgraphs vs K_{2,3}) to hunt for a disproof of strict monotonicity.
- **Links:** [erdosproblems.com/766](https://www.erdosproblems.com/766) · [erdosledger.com/problems/766](https://erdosledger.com/problems/766) · [erdosproblems.ai/problems/766](https://erdosproblems.ai/problems/766) · [erdosproblemaday.com/problem/766](https://erdosproblemaday.com/problem/766) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/766.lean)

### <a id="problem-778"></a>Problem #778

- **Tier:** `Tier B (Targeted Structural / Computational)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos778.erdos_778.parts.i / Erdos778.erdos_778.parts.ii / Erdos778.erdos_778.parts.iii`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `38`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/778.lean` · **OEIS:** None
- **Subtopics:** Graph theory · **Obstruction class:** `Delicate Extremal & Algebraic Construction`
- **Statement:** Two players alternately color the edges of a complete graph, and the first wins if her largest monochromatic clique beats her opponent's. Asks whether the first player can win.
- **Why hard:** Maker-Breaker / symmetric clique-size and max-degree games on K_n (38 EPAD submissions): Bob's symmetric-pairing strategy fails on odd n or under Alice's first-move tempo advantage, while exact game-tree minimax explodes past n = 8.
- **Technical lever:** Bounded computational, algebraic, or structural sub-problem lever (see strategy_forward).
- **Strategy forward:** Attack the third clause (maximum-degree game) first via clean pairing/potential-function strategies (much simpler than clique-number), and run alpha-beta/retrograde game solvers on n <= 10 for the clique game to extract an invariant strategy.
- **Links:** [erdosproblems.com/778](https://www.erdosproblems.com/778) · [erdosledger.com/problems/778](https://erdosledger.com/problems/778) · [erdosproblems.ai/problems/778](https://erdosproblems.ai/problems/778) · [erdosproblemaday.com/problem/778](https://erdosproblemaday.com/problem/778) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/778.lean)

### <a id="problem-805"></a>Problem #805

- **Tier:** `Tier B (Targeted Structural / Computational)` · **Claim state:** `partial-claim` · **Target clause:** `Erdos805.erdos_805.parts.i / Erdos805.erdos_805.parts.ii`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `1`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/805.lean` · **OEIS:** None
- **Subtopics:** Graph theory · **Obstruction class:** `Ramsey & Probabilistic-vs-Constructive Gap`
- **Statement:** Asks for which functions $g(n)$ there is a graph on $n$ vertices in which every induced subgraph on $g(n)$ vertices has a clique and an independent set of size $\log n$.
- **Why hard:** Erdős–Hajnal's local Ramsey function g(n) (n-vertex graph where every g(n)-set has clique and independent set >= log n): Part (ii) (g(n) = (log n)^3) was disproved in Lean (`PALOMAR-2026-11-26-000030`, Balogh–Bucić–Luo–Methuku), leaving the exact threshold g(n) between (log n)^3 and n^{o(1)} open.
- **Technical lever:** Bounded computational, algebraic, or structural sub-problem lever (see strategy_forward).
- **Strategy forward:** Verify `PALOMAR-2026-11-26-000030` (do not re-disprove (log n)^3); push the Balogh–Bucić–Luo–Methuku blowup/alteration construction to narrow the exact critical growth of g(n).
- **Alert (⚠️):** Partial-claim alert (verified 2026-12-30): Part (ii) (g(n) = (log n)^3) is disproved and registered on Palomar (PALOMAR-2026-11-26-000030, updated 2026-12-18, https://data.palomar-registry.org/api/v1/results?id=PALOMAR-2026-11-26-000030); the general threshold g(n) remains open.
- **Links:** [erdosproblems.com/805](https://www.erdosproblems.com/805) · [erdosledger.com/problems/805](https://erdosledger.com/problems/805) · [erdosproblems.ai/problems/805](https://erdosproblems.ai/problems/805) · [erdosproblemaday.com/problem/805](https://erdosproblemaday.com/problem/805) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/805.lean)

### <a id="problem-810"></a>Problem #810

- **Tier:** `Tier B (Targeted Structural / Computational)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos810.erdos_810`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `7`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/810.lean` · **OEIS:** None
- **Subtopics:** Graph theory, Ramsey theory · **Obstruction class:** `Delicate Extremal & Algebraic Construction`
- **Statement:** Asks whether there is an $\epsilon>0$ such that, for all large $n$, some graph on $n$ vertices with at least $\epsilon n^2$ edges can be edge-colored with $n$ colors so that every $C_4$ gets four distinct colors.
- **Why hard:** Asking for an n-vertex graph with >= ε n^2 edges edge-colored with n colors so every C_4 is rainbow (4 distinct colors) sits right at the quadratic-edge threshold: any proper n-edge-coloring forbids adjacent color repeats, leaving only opposite-edge color pairs in C_4s (closely linked to Sidon/B_2-like edge colorings).
- **Technical lever:** Bounded computational, algebraic, or structural sub-problem lever (see strategy_forward).
- **Strategy forward:** Test algebraic constructions on Cayley/bipartite graphs over F_p (e.g., edge (x, y) colored by x + y or a bilinear form, then deleting a few C_4-violating edges via Ruzsa–Szemerédi/alteration) vs double-counting upper bounds on 2-colored C_4s.
- **Links:** [erdosproblems.com/810](https://www.erdosproblems.com/810) · [erdosledger.com/problems/810](https://erdosledger.com/problems/810) · [erdosproblems.ai/problems/810](https://erdosproblems.ai/problems/810) · [erdosproblemaday.com/problem/810](https://erdosproblemaday.com/problem/810) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/810.lean)

### <a id="problem-811"></a>Problem #811

- **Tier:** `Tier B (Targeted Structural / Computational)` · **Claim state:** `partial-claim` · **Target clause:** `Erdos811.erdos_811.variants.cliques_conjecture`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `9`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/811.lean` · **OEIS:** None
- **Subtopics:** Graph theory, Ramsey theory · **Obstruction class:** `Characterization / Answer-Slot Ambiguity`
- **Statement:** Asks for which graphs $G$ every balanced coloring of a large $K_n$ with $e(G)$ colors, in which each vertex sees equally many edges of every color, contains a rainbow copy of $G$.
- **Why hard:** Characterizing graphs G forced to appear rainbow in every balanced e(G)-coloring of large K_n (Erdos811.erdos_811.variants.cliques_conjecture: no K_q for q >= 4): q = 4 is registered in Lean (PALOMAR-2026-12-19-000293) and q >= 10 with q == 2, 3 (mod 4) are covered in open FormalConjectures PRs (#12443, #12627), leaving only q in {5..9} and q == 0, 1 (mod 4).
- **Technical lever:** K_4 registered (PALOMAR-2026-12-19-000293) and q >= 10, q == 2, 3 (mod 4) in open FC PRs (#12443, #12627); finite-field/Cayley and SAT search restricted to q in {5..9} and q == 0, 1 (mod 4).
- **Strategy forward:** Target Erdos811.erdos_811.variants.cliques_conjecture on the remaining open cases: (1) extend Cayley/coset blowup constructions uniformly to q == 0, 1 (mod 4) (even m = C(q, 2)); (2) run SAT/ILP search for small balanced base colorings of K_{dm+1} forbidding rainbow K_q for q in {5..9}, verified in Lean 4.
- **Alert (⚠️):** Partial-claim alert (verified 2026-12-30): K_4 settled (PALOMAR-2026-12-19-000293, 2026-12-19, https://data.palomar-registry.org/api/v1/results?id=PALOMAR-2026-12-19-000293) and q >= 10, q == 2, 3 (mod 4) covered in open FormalConjectures PRs (#12443, #12627, https://github.com/google-deepmind/formal-conjectures/pull/12443); Erdos811.erdos_811.variants.cliques_conjecture (on q in {5..9} and q == 0, 1 mod 4) and main Erdos811.erdos_811 remain open.
- **Links:** [erdosproblems.com/811](https://www.erdosproblems.com/811) · [erdosledger.com/problems/811](https://erdosledger.com/problems/811) · [erdosproblems.ai/problems/811](https://erdosproblems.ai/problems/811) · [erdosproblemaday.com/problem/811](https://erdosproblemaday.com/problem/811) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/811.lean)

### <a id="problem-812"></a>Problem #812

- **Tier:** `Tier D (Landmark Wall)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos812.erdos_812.parts.i / Erdos812.erdos_812.parts.ii`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `2`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/812.lean` · **OEIS:** A059442
- **Subtopics:** Graph theory, Ramsey theory · **Obstruction class:** `Ramsey & Probabilistic-vs-Constructive Gap`
- **Statement:** Asks whether consecutive diagonal Ramsey numbers satisfy $R(n+1)/R(n)\ge1+c$ for a constant $c>0$, and whether $R(n+1)-R(n)\gg n^2$.
- **Why hard:** Proving R(n+1)/R(n) >= 1 + c or even R(n+1) - R(n) >> n^2 for diagonal Ramsey numbers hits the classical Ramsey rigidity wall: the best general lower bound remains R(n+1) - R(n) >= 4n - 8, because almost nothing is known about structural differences between extremal graphs at n and n + 1.
- **Technical lever:** Landmark barrier; restricted to conditional theorems, finite ranges, or sub-regimes.
- **Strategy forward:** Focus strictly on the weaker quadratic-gap clause R(n+1) - R(n) >> n^2 (trying to improve the linear 4n - 8 bound via vertex-gluing/blowup constructions on extremal Ramsey graphs) rather than the multiplicative 1 + c factor.
- **Links:** [erdosproblems.com/812](https://www.erdosproblems.com/812) · [erdosledger.com/problems/812](https://erdosledger.com/problems/812) · [erdosproblems.ai/problems/812](https://erdosproblems.ai/problems/812) · [erdosproblemaday.com/problem/812](https://erdosproblemaday.com/problem/812) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/812.lean)

### <a id="problem-813"></a>Problem #813

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `main-claimed` · **Target clause:** `Erdos813.erdos_813`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `4`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/813.lean` · **OEIS:** A404139
- **Subtopics:** Graph theory · **Obstruction class:** `Extremal Graph & Hypergraph Turán Barrier`
- **Statement:** Estimates the largest clique forced in an $n$-vertex graph in which every seven vertices span a triangle. The exponent lies between $5/12$ (Bucić and Sudakov) and $1/2$ (Erdős and Hajnal), and whether either bound can be improved is open.
- **Why hard:** Forcing a clique of size h(n) in n-vertex graphs where every 7 vertices span a triangle (known bounds sit between n^(5/12) and n^(1/2)): a verified Lean 4 solution was accepted on 2026-12-17 (submission 228abt), while Erdos Ledger's 2026-12-26 snapshot still lists open for the exact exponent between 5/12 and 1/2.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Audit EPAD submission `228abt` (Dec 2026) to see exactly which clause of `813.lean` (`n^{1/3+c_1}` vs `n^{1/2-c_2}`) was closed, and target only the still-open upper/lower exponent gap.
- **Alert (⚠️):** Main-claim alert (verified 2026-12-30): verified Lean 4 solution accepted 2026-12-17 (submission 228abt, https://erdosproblemaday.com/submission/228abt); Erdos Ledger (2026-12-26) still lists open for the sharp exponent between 5/12 and 1/2.
- **Links:** [erdosproblems.com/813](https://www.erdosproblems.com/813) · [erdosledger.com/problems/813](https://erdosledger.com/problems/813) · [erdosproblems.ai/problems/813](https://erdosproblems.ai/problems/813) · [erdosproblemaday.com/problem/813](https://erdosproblemaday.com/problem/813) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/813.lean)

### <a id="problem-902"></a>Problem #902

- **Tier:** `Tier B (Targeted Structural / Computational)` · **Claim state:** `partial-claim` · **Target clause:** `Erdos902.erdos_902`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `12`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/902.lean` · **OEIS:** A362137
- **Subtopics:** Graph theory · **Obstruction class:** `Delicate Extremal & Algebraic Construction`
- **Statement:** Estimates the least order of a tournament in which every $n$ vertices have a common dominator. Open: Erdős's 1963 upper bound and the 1965 lower bound of Szekeres and Szekeres differ by a factor of order $n$, and exact values are known only up to $n=3$.
- **Why hard:** Estimating the minimum order f(n) of an n-paradoxical tournament (every n vertices have a common dominator; known bounds sit between Ω(n 2^n) and O(n^2 2^n); exact values known only up to n = 3: f(1)=3, f(2)=7, f(3)=19; note Dec 2026 Palomar entry `PALOMAR-2026-12-25-000197` on #902).
- **Technical lever:** Bounded computational, algebraic, or structural sub-problem lever (see strategy_forward).
- **Strategy forward:** Audit `PALOMAR-2026-12-25-000197` first to see what exact bound or small-n value was proved; then target exact f(4) via Paley/quadratic-residue tournament constructions + SAT, or narrow the factor-of-n asymptotic gap.
- **Alert (⚠️):** Partial-claim alert (verified 2026-12-30): PALOMAR-2026-12-25-000197 (2026-12-25, https://data.palomar-registry.org/api/v1/results?id=PALOMAR-2026-12-25-000197) registers Schuette's tournaments lower bound and f(2) = 7; general f(n) remains open.
- **Links:** [erdosproblems.com/902](https://www.erdosproblems.com/902) · [erdosledger.com/problems/902](https://erdosledger.com/problems/902) · [erdosproblems.ai/problems/902](https://erdosproblems.ai/problems/902) · [erdosproblemaday.com/problem/902](https://erdosproblemaday.com/problem/902) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/902.lean)

### <a id="problem-917"></a>Problem #917

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `partial-claim` · **Target clause:** `Erdos917.erdos_917.parts.ii`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `10`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/917.lean` · **OEIS:** None
- **Subtopics:** Graph theory, Chromatic number · **Obstruction class:** `Delicate Extremal & Algebraic Construction`
- **Statement:** Asks whether the largest number $f_k(n)$ of edges in a $k$-critical graph on $n$ vertices satisfies $f_k(n)\gg_k n^2$, whether $f_6(n)\sim n^2/4$, and whether a proposed asymptotic holds for $k\geq6$. The first is proved, the second is open, and the third fails when $k$ is not a multiple of $3$.
- **Why hard:** Max edges f_k(n) in a k-critical graph on n vertices: f_k(n) >>_k n^2 is proved in the literature, the general formula fails for 3 ∤ k, leaving f_6(n) ~ n^2/4 (joined odd-cycle/clique constructions reach (1/4 - o(1)) n^2; the matching upper bound <= (1/4 + o(1)) n^2 is open).
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Focus squarely on the upper bound f_6(n) <= (1/4 + o(1)) n^2 using Szemerédi regularity / stability of 6-critical graphs (or flag-algebra / independent-set bounds showing > (1/4 + ε) n^2 edges in a 6-chromatic graph always contain a redundant edge).
- **Alert (⚠️):** Partial-claim alert (verified 2026-12-30): FormalConjectures/ErdosProblems/917.lean (https://github.com/google-deepmind/formal-conjectures/blob/384a0d0e79b08027ae992a3feda8fa75c794806a/FormalConjectures/ErdosProblems/917.lean) marks erdos_917.parts.i, erdos_917.parts.iii as research solved; upstream formal_proof: https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-13-000001; remaining open upstream declaration(s): erdos_917.parts.ii.
- **Links:** [erdosproblems.com/917](https://www.erdosproblems.com/917) · [erdosledger.com/problems/917](https://erdosledger.com/problems/917) · [erdosproblems.ai/problems/917](https://erdosproblems.ai/problems/917) · [erdosproblemaday.com/problem/917](https://erdosproblemaday.com/problem/917) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/917.lean)

### <a id="problem-934"></a>Problem #934

- **Tier:** `Tier B (Targeted Structural / Computational)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos934.erdos_934`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `8`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/934.lean` · **OEIS:** None
- **Subtopics:** Graph theory · **Obstruction class:** `Delicate Extremal & Algebraic Construction`
- **Statement:** Estimates $h_t(d)$, the least number of edges forcing a graph of maximum degree at most $d$ to have two edges at distance at least $t$. Open: it is known exactly for $t=1$ and $t=2$ and at $h_3(3)=23$, lies between $0.629^td^t$ and $\frac32d^t+1$ in general, and 2026 preprints treat $t=3$.
- **Why hard:** Estimating h_t(d) (least edges forcing two edges at distance >= t in a graph of max degree <= d; known exact for t = 1, 2 and h_3(3) = 23, lying in [0.629^t d^t, (3/2) d^t + 1]; 2026 preprints address t = 3).
- **Technical lever:** Bounded computational, algebraic, or structural sub-problem lever (see strategy_forward).
- **Strategy forward:** Audit the 2026 t = 3 preprints, compute exact small values h_3(4), h_4(3) via SAT/Moore-graph-like constructions, and refine Moore-bound double-counting on line graphs of degree <= d.
- **Links:** [erdosproblems.com/934](https://www.erdosproblems.com/934) · [erdosledger.com/problems/934](https://erdosledger.com/problems/934) · [erdosproblems.ai/problems/934](https://erdosproblems.ai/problems/934) · [erdosproblemaday.com/problem/934](https://erdosproblemaday.com/problem/934) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/934.lean)

### <a id="problem-1011"></a>Problem #1011

- **Tier:** `Tier B (Targeted Structural / Computational)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos1011.erdos_1011`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `5`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/1011.lean` · **OEIS:** None
- **Subtopics:** Graph theory · **Obstruction class:** `Extremal Graph & Hypergraph Turán Barrier`
- **Statement:** Asks for $f_r(n)$, the least number of edges that forces a triangle in a graph on $n$ vertices with chromatic number at least $r$. It is known exactly for $r\le3$ and for $r=4$ with $n$ large, and open in general.
- **Why hard:** Determining the exact minimum edge count f_r(n) forcing a triangle in an n-vertex graph of chromatic number >= r (known exact for r <= 3 and r = 4 for large n via Andrásfai–Erdős–Sós / Erdős–Simonovits, open for r >= 5).
- **Technical lever:** Bounded computational, algebraic, or structural sub-problem lever (see strategy_forward).
- **Strategy forward:** Attack r = 5 (for large n) by combining Grötzsch/Andrásfai-style extremal triangle-free 4-chromatic blowups with Turán stability (identifying the exact extremal triangle-free 5-chromatic graph maximizing edges via SAT on small n + blowup lifting in Lean).
- **Links:** [erdosproblems.com/1011](https://www.erdosproblems.com/1011) · [erdosledger.com/problems/1011](https://erdosledger.com/problems/1011) · [erdosproblems.ai/problems/1011](https://erdosproblems.ai/problems/1011) · [erdosproblemaday.com/problem/1011](https://erdosproblemaday.com/problem/1011) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1011.lean)

### <a id="problem-1013"></a>Problem #1013

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos1013.erdos_1013.parts.i / Erdos1013.erdos_1013.parts.ii`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `1`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/1013.lean` · **OEIS:** A292528
- **Subtopics:** Graph theory, Chromatic number · **Obstruction class:** `Ramsey & Probabilistic-vs-Constructive Gap`
- **Statement:** Asks for an asymptotic formula for $h_3(k)$, the fewest vertices of a triangle-free graph with chromatic number $k$, and for a proof that $h_3(k+1)/h_3(k)\to1$.
- **Why hard:** Finding the exact asymptotic for h_3(k) (minimum vertices of a k-chromatic triangle-free graph; Davies–Illingworth / Jensen–Toft / Kim's R(3, k) gives h_3(k) = Θ(k^2 log k)) and proving h_3(k+1)/h_3(k) -> 1 is coupled directly to the exact constant of R(3, k) (#165)
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Focus strictly on the ratio clause h_3(k+1)/h_3(k) -> 1: test whether adding a small triangle-free Mycielski/blowup gadget or vertex-splitting proves h_3(k+1) <= h_3(k) + o(h_3(k)) without needing the exact constant of h_3(k).
- **Links:** [erdosproblems.com/1013](https://www.erdosproblems.com/1013) · [erdosledger.com/problems/1013](https://erdosledger.com/problems/1013) · [erdosproblems.ai/problems/1013](https://erdosproblems.ai/problems/1013) · [erdosproblemaday.com/problem/1013](https://erdosproblemaday.com/problem/1013) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1013.lean)

### <a id="problem-1029"></a>Problem #1029

- **Tier:** `Tier D (Landmark Wall)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos1029.erdos_1029`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `5`
- **Prize:** $100 · **Formalized:** `FormalConjectures/ErdosProblems/1029.lean` · **OEIS:** A059442
- **Subtopics:** Graph theory, Ramsey theory · **Obstruction class:** `Ramsey & Probabilistic-vs-Constructive Gap`
- **Statement:** Asks whether $R(k)/(k2^{k/2})\to\infty$, where $R(k)$ is the Ramsey number of the complete graph $K_k$.
- **Why hard:** Proving R(k) / (k 2^{k/2}) -> ∞ ($100 prize; Spencer's Lovász Local Lemma gives R(k) >= (√2/e + o(1)) k 2^{k/2}, still stuck at linear-in-k times 2^{k/2} after 50 years) is a classic probabilistic-method lower-bound wall.
- **Technical lever:** Landmark barrier; restricted to conditional theorems, finite ranges, or sub-regimes.
- **Strategy forward:** Treat as a premier Ramsey lower-bound wall; beating k 2^{k/2} by any growing factor ω(1) requires moving beyond the uniform random graph G(n, 1/2) + LLL.
- **Links:** [erdosproblems.com/1029](https://www.erdosproblems.com/1029) · [erdosledger.com/problems/1029](https://erdosledger.com/problems/1029) · [erdosproblems.ai/problems/1029](https://erdosproblems.ai/problems/1029) · [erdosproblemaday.com/problem/1029](https://erdosproblemaday.com/problem/1029) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1029.lean)

### <a id="problem-1030"></a>Problem #1030

- **Tier:** `Tier D (Landmark Wall)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos1030.erdos_1030`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `1`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/1030.lean` · **OEIS:** A000791, A059442
- **Subtopics:** Graph theory, Ramsey theory · **Obstruction class:** `Ramsey & Probabilistic-vs-Constructive Gap`
- **Statement:** Asks whether the off-diagonal Ramsey number $R(k+1,k)$ exceeds the diagonal number $R(k,k)$ by a constant factor in the limit.
- **Why hard:** Proving lim_{k->∞} R(k+1, k) / R(k, k) > 1 + c (equivalently diagonal Ramsey jumps by a constant factor; closely tied to #812 and #77) is blocked by total lack of structural control over extremal Ramsey graphs at K_k vs K_{k+1}.
- **Technical lever:** Landmark barrier; restricted to conditional theorems, finite ranges, or sub-regimes.
- **Strategy forward:** Treat as a diagonal-Ramsey landmark wall alongside #77 and #812.
- **Links:** [erdosproblems.com/1030](https://www.erdosproblems.com/1030) · [erdosledger.com/problems/1030](https://erdosledger.com/problems/1030) · [erdosproblems.ai/problems/1030](https://erdosproblems.ai/problems/1030) · [erdosproblemaday.com/problem/1030](https://erdosproblemaday.com/problem/1030) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1030.lean)

### <a id="problem-1104"></a>Problem #1104

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Exact asymptotic maximum chromatic number f(n) of an n-vertex triangle-free graph (unformalized in 1104.lean@384a0d0e; upstream file states background bounds only)`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `5`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/1104.lean` · **OEIS:** A292528
- **Subtopics:** Graph theory, Chromatic number · **Obstruction class:** `Ramsey & Probabilistic-vs-Constructive Gap`
- **Statement:** Asks for an estimate of the largest chromatic number of a triangle-free graph on $n$ vertices.
- **Why hard:** Estimating the maximum chromatic number f(n) of a triangle-free graph on n vertices (known bounds give f(n) = Θ(√(n / log n)), with leading constant tightly coupled to R(3, k) in #165 and h_3(k) in #1013) (FormalConjectures/ErdosProblems/1104.lean@384a0d0e currently states only background bounds Erdos1104.erdos_1104.variants.lower and Erdos1104.erdos_1104.variants.upper).
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Treat the exact leading constant as coupled to #165 and #1013; focus on incremental constant improvements via local-coloring / entropy methods on triangle-free graphs.
- **Links:** [erdosproblems.com/1104](https://www.erdosproblems.com/1104) · [erdosledger.com/problems/1104](https://erdosledger.com/problems/1104) · [erdosproblems.ai/problems/1104](https://erdosproblems.ai/problems/1104) · [erdosproblemaday.com/problem/1104](https://erdosproblemaday.com/problem/1104) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1104.lean)
