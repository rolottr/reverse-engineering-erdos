# Open Erdős Problems — Hypergraphs & Set Systems

Part of the [Open Erdős Problems Catalogue](../README.md) · [Master Table](../CATALOGUE.md) · Snapshot: `2026-12-30` (Erdős Ledger `open` + `partial` release `2026-12-26`).

## Domain Summary

- **Total problems in this domain:** 20 (18 strictly open, 2 partial)
- **Tier breakdown:** Tier A: 0 · Tier B: 8 · Tier C: 8 · Tier D: 4
- **Claim state:** unclaimed: 13 · partial-claim: 3 · main-claimed: 4
- **Formalized in `google-deepmind/formal-conjectures`:** 20 / 20
- **Prizes:** 3
- **Historical domain prior:** combinatorics/ramsey: 4.1-4.3% of tagged (5/122 ramsey, 2/47 combinatorics; docs/01 §6)

## Quick Index

| # | Tier | Claim State | Prize | FC | Ledger | EPAD Subs | Obstruction Class | Statement Summary |
|---:|---|---|---:|:---:|---|---:|---|---|
| [#161](#problem-161) ⚠️ | Tier C | `main-claimed` | USD 500 | Yes | open | 10 | Ramsey & Probabilistic-vs-Constructive Gap | Asks whether the least $m$ such that some 2-coloring of the complete $t$-uniform hypergraph on $n$ vertices gives... |
| [#500](#problem-500) | Tier D | `unclaimed` | USD 500 | Yes | open | 3 | Extremal Graph & Hypergraph Turán Barrier | Asks for $\mathrm{ex}_3(n,K_4^3)$, the largest number of triples on $n$ vertices with no four vertices carrying... |
| [#616](#problem-616) | Tier B | `unclaimed` | — | Yes | open | 10 | Finite Verification & Threshold-Collapse Gap | Asks for the best bound $t$ on the covering number of an $r$-uniform hypergraph, $r\ge3$, in which every... |
| [#644](#problem-644) | Tier B | `unclaimed` | — | Yes | open | 30 | Delicate Extremal & Algebraic Construction | Bounds the size of a set needed to meet every member of a family of $k$-element sets in which any $r$ members are... |
| [#665](#problem-665) | Tier B | `unclaimed` | — | Yes | open | 4 | Delicate Extremal & Algebraic Construction | Asks whether, for some constant $C$ and all large $n$, there is a pairwise balanced design on $\{1,\ldots,n\}$ (a... |
| [#712](#problem-712) | Tier D | `unclaimed` | USD 500 | Yes | open | 11 | Extremal Graph & Hypergraph Turán Barrier | Asks for the Turán density of the complete $r$-uniform hypergraph on $k$ vertices, for any $k>r>2$. Turán's 1941... |
| [#719](#problem-719) | Tier B | `unclaimed` | — | Yes | open | 47 | Delicate Extremal & Algebraic Construction | Asks whether every $r$-uniform hypergraph on $n$ vertices is a union of at most $\mathrm{ex}_r(n;K_{r+1}^r)$ edges... |
| [#723](#problem-723) | Tier D | `unclaimed` | — | Yes | open | 1 | Delicate Extremal & Algebraic Construction | Asks whether the order of every finite projective plane must be a prime power. |
| [#724](#problem-724) | Tier D | `unclaimed` | — | Yes | open | 1 | Delicate Extremal & Algebraic Construction | Asks whether the largest number of mutually orthogonal Latin squares of order $n$ is $\gg n^{1/2}$. |
| [#732](#problem-732) ⚠️ | Tier C | `main-claimed` | — | Yes | partial | 0 | Delicate Extremal & Algebraic Construction | Asks whether, for some $c>0$, at least $\exp(cn^{1/2}\log n)$ non-decreasing sequences of block sizes arise from... |
| [#734](#problem-734) | Tier B | `unclaimed` | — | Yes | open | 15 | Delicate Extremal & Algebraic Construction | Asks, for all large $n$, for a non-trivial pairwise balanced design on $n$ points in which each block size is used... |
| [#835](#problem-835) ⚠️ | Tier B | `partial-claim` | — | Yes | open | 31 | Finite Verification & Threshold-Collapse Gap | Asks whether, for some $k>2$, the $k$-element subsets of $\{1,\ldots,2k\}$ can be colored with $k+1$ colors so... |
| [#837](#problem-837) | Tier C | `unclaimed` | — | Yes | open | 2 | Characterization / Answer-Slot Ambiguity | Asks for the set $A_3$ of $\alpha$ such that $3$-uniform hypergraphs of limiting density above $\alpha$ must... |
| [#857](#problem-857) ⚠️ | Tier C | `main-claimed` | — | Yes | open | 3 | Delicate Extremal & Algebraic Construction | Asks for an estimate of the least $m$ such that any $m$ subsets of $\{1,\ldots,n\}$ contain a sunflower of size... |
| [#901](#problem-901) | Tier B | `unclaimed` | — | Yes | open | 2 | Delicate Extremal & Algebraic Construction | Asks for an estimate of the least number of edges in an $n$-uniform hypergraph that cannot be colored with two... |
| [#1157](#problem-1157) ⚠️ | Tier C | `partial-claim` | — | Yes | open | 11 | Extremal Graph & Hypergraph Turán Barrier | Asks for the most edges an $r$-graph on $n$ vertices can have with no $k$ vertices spanning $s$ edges, the... |
| [#1158](#problem-1158) ⚠️ | Tier C | `partial-claim` | — | Yes | open | 9 | Extremal Graph & Hypergraph Turán Barrier | Asks whether Erdős's 1964 upper exponent for the Turán number of $K_t(r)$, the complete $t$-partite $t$-uniform... |
| [#1159](#problem-1159) | Tier B | `unclaimed` | — | Yes | open | 5 | Delicate Extremal & Algebraic Construction | Asks whether there is a constant $C>1$ such that every finite projective plane has a set of points meeting each... |
| [#1178](#problem-1178) | Tier C | `unclaimed` | — | Yes | open | 12 | Extremal Graph & Hypergraph Turán Barrier | Asks to prove that $d_r(e)=(r-2)e+3$ for all $r,e\ge3$, where $d_r(e)$ is the least $d$ such that forbidding all... |
| [#1183](#problem-1183) ⚠️ | Tier C | `main-claimed` | — | Yes | partial | 4 | Ramsey & Probabilistic-vs-Constructive Gap | Asks how large a monochromatic sublattice or union-closed family each two-coloring of the Boolean lattice must... |

## Detailed Problem Profiles

### <a id="problem-161"></a>Problem #161

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `main-claimed` · **Target clause:** `Erdos161.erdos_161.parts.i`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `10`
- **Prize:** $500 · **Formalized:** `FormalConjectures/ErdosProblems/161.lean` · **OEIS:** None
- **Subtopics:** Combinatorics, Hypergraphs, Ramsey theory, Discrepancy · **Obstruction class:** `Ramsey & Probabilistic-vs-Constructive Gap`
- **Statement:** Asks whether the least $m$ such that some 2-coloring of the complete $t$-uniform hypergraph on $n$ vertices gives every set of $m$ or more vertices at least an $\alpha$ fraction of edges in each color varies continuously as $\alpha$ goes from 0 to 1/2, or jumps.
- **Why hard:** Known results settle hypergraph discrepancy/balance jump behavior for most parameters, leaving a sharp single-jump vs continuity question as alpha crosses 0 -> 1/2; note a Dec 2026 Palomar claim (`PALOMAR-2026-12-21-000075`) targets full resolution.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Audit `PALOMAR-2026-12-21-000075` first to verify whether it fully resolves the formal-conjectures statement and all (t, alpha) regimes; if gaps remain, isolate the exact unresolved (t, alpha) transition.
- **Alert (⚠️):** Main-claim alert (verified 2026-12-30): PALOMAR-2026-12-21-000075 (2026-12-21, https://data.palomar-registry.org/api/v1/results?id=PALOMAR-2026-12-21-000075) registers an unconditional Lean resolution of Erdos #161; verify scope and bridge before spending proving budget.
- **Links:** [erdosproblems.com/161](https://www.erdosproblems.com/161) · [erdosledger.com/problems/161](https://erdosledger.com/problems/161) · [erdosproblems.ai/problems/161](https://erdosproblems.ai/problems/161) · [erdosproblemaday.com/problem/161](https://erdosproblemaday.com/problem/161) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/161.lean)

### <a id="problem-500"></a>Problem #500

- **Tier:** `Tier D (Landmark Wall)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos500.erdos_500`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `3`
- **Prize:** $500 · **Formalized:** `FormalConjectures/ErdosProblems/500.lean` · **OEIS:** A140462
- **Subtopics:** Graph theory, Hypergraphs, Turán numbers, turan number · **Obstruction class:** `Extremal Graph & Hypergraph Turán Barrier`
- **Statement:** Asks for $\mathrm{ex}_3(n,K_4^3)$, the largest number of triples on $n$ vertices with no four vertices carrying all four of their triples (Turán's tetrahedron problem). The density lies between Turán's $5/9$ and a flag-algebra bound of $0.5615$.
- **Why hard:** Turán's tetrahedron problem ex_3(n, K_4^3) ($500 prize; conjectured density 5/9 ≈ 0.5556, flag-algebra upper bound 0.5615 via Razborov/Baber–Talbot) is the oldest unsolved wall in extremal hypergraph theory, blocked by exponentially many non-isomorphic near-extremal constructions.
- **Technical lever:** Landmark barrier; restricted to conditional theorems, finite ranges, or sub-regimes.
- **Strategy forward:** Work strictly on incremental flag-algebra SDP improvements below 0.5615 (rationalized in Lean) or stability/structural results under extra local-link hypotheses.
- **Links:** [erdosproblems.com/500](https://www.erdosproblems.com/500) · [erdosledger.com/problems/500](https://erdosledger.com/problems/500) · [erdosproblems.ai/problems/500](https://erdosproblems.ai/problems/500) · [erdosproblemaday.com/problem/500](https://erdosproblemaday.com/problem/500) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/500.lean)

### <a id="problem-616"></a>Problem #616

- **Tier:** `Tier B (Targeted Structural / Computational)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos616.erdos_616`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `10`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/616.lean` · **OEIS:** None
- **Subtopics:** Graph theory · **Obstruction class:** `Finite Verification & Threshold-Collapse Gap`
- **Statement:** Asks for the best bound $t$ on the covering number of an $r$-uniform hypergraph, $r\ge3$, in which every subhypergraph on at most $3r-3$ vertices has covering number at most $1$.
- **Why hard:** Determining the exact optimal global transversal bound tau(G) <= t(r) for r-uniform hypergraphs where every (3r-3)-vertex subhypergraph has tau <= 1 (a 1991 study gave exact values for r = 3..7 and 38 values/bounds; 8 recent EPAD partial attempts exist).
- **Technical lever:** Bounded computational, algebraic, or structural sub-problem lever (see strategy_forward).
- **Strategy forward:** Test whether a single closed-form structural formula matches every known exact value r = 3..7 and the verified ranks (21, 26, 41); verify r = 8..12 via SAT/ILP and formalize the general-r upper and lower constructions in Lean 4.
- **Links:** [erdosproblems.com/616](https://www.erdosproblems.com/616) · [erdosledger.com/problems/616](https://erdosledger.com/problems/616) · [erdosproblems.ai/problems/616](https://erdosproblems.ai/problems/616) · [erdosproblemaday.com/problem/616](https://erdosproblemaday.com/problem/616) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/616.lean)

### <a id="problem-644"></a>Problem #644

- **Tier:** `Tier B (Targeted Structural / Computational)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos644.erdos_644.parts.i / Erdos644.erdos_644.parts.ii`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `30`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/644.lean` · **OEIS:** None
- **Subtopics:** Combinatorics · **Obstruction class:** `Delicate Extremal & Algebraic Construction`
- **Statement:** Bounds the size of a set needed to meet every member of a family of $k$-element sets in which any $r$ members are all met by one pair. The question is whether this size is asymptotically a constant times $k$.
- **Why hard:** Bounding the global transversal size f(k, r) of k-uniform families where every r sets share a hitting pair {x, y} (Tuza/Erdős–Fon-Der-Flaass–Kostochka–Tuza; f(k, 3) = 2k, f(k, 4) ≈ 3/2 k, etc., with f(k, 7) conjectured (3/4 + o(1))k) reduces to fractional-vs-integral Helly/Gallai-type hypergraph LP duals.
- **Technical lever:** Bounded computational, algebraic, or structural sub-problem lever (see strategy_forward).
- **Strategy forward:** Solve the finite-k LP/ILP extremal hypergraphs for r = 5, 6, 7 and small k to extract the exact blowup construction (giving c_r = 3/4 for r = 7), then prove matching upper bounds via fractional transversals + probabilistic rounding in Lean.
- **Links:** [erdosproblems.com/644](https://www.erdosproblems.com/644) · [erdosledger.com/problems/644](https://erdosledger.com/problems/644) · [erdosproblems.ai/problems/644](https://erdosproblems.ai/problems/644) · [erdosproblemaday.com/problem/644](https://erdosproblemaday.com/problem/644) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/644.lean)

### <a id="problem-665"></a>Problem #665

- **Tier:** `Tier B (Targeted Structural / Computational)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos665.erdos_665`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `4`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/665.lean` · **OEIS:** None
- **Subtopics:** Combinatorics · **Obstruction class:** `Delicate Extremal & Algebraic Construction`
- **Statement:** Asks whether, for some constant $C$ and all large $n$, there is a pairwise balanced design on $\{1,\ldots,n\}$ (a family of sets in which every pair of distinct elements lies in exactly one set) whose sets all have more than $n^{1/2}-C$ elements.
- **Why hard:** Constructing for all large n a pairwise balanced design on {1..n} whose every block has size > n^{1/2} - C (Erdős–Larson; Shrikhande–Singhi linked this to projective-plane existence and prime-power gaps between consecutive primes q_i^2 + q_i + 1) hits the prime-gap wall unless non-projective constructions exist.
- **Technical lever:** Bounded computational, algebraic, or structural sub-problem lever (see strategy_forward).
- **Strategy forward:** Test whether deleting subsets of lines/points from affine/projective planes PG(2, q) plus Wilson's design completion handles gaps between consecutive prime powers using modern prime-gap bounds (Baker–Harman–Pintz q_{i+1} - q_i << q_i^{0.525}).
- **Links:** [erdosproblems.com/665](https://www.erdosproblems.com/665) · [erdosledger.com/problems/665](https://erdosledger.com/problems/665) · [erdosproblems.ai/problems/665](https://erdosproblems.ai/problems/665) · [erdosproblemaday.com/problem/665](https://erdosproblemaday.com/problem/665) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/665.lean)

### <a id="problem-712"></a>Problem #712

- **Tier:** `Tier D (Landmark Wall)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos712.erdos_712`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `11`
- **Prize:** $500 · **Formalized:** `FormalConjectures/ErdosProblems/712.lean` · **OEIS:** A403844
- **Subtopics:** Graph theory, Turán numbers, Hypergraphs, turan number · **Obstruction class:** `Extremal Graph & Hypergraph Turán Barrier`
- **Statement:** Asks for the Turán density of the complete $r$-uniform hypergraph on $k$ vertices, for any $k>r>2$. Turán's 1941 theorem settles $r=2$, no pair with $r>2$ is known, and Erdős's two prize offers stand.
- **Why hard:** Determining the hypergraph Turán density pi(K_k^r) for ANY k > r > 2 ($500 prize; includes Turán's tetrahedron #500 at r = 3, k = 4) is one of the grandest walls in combinatorics — not a single value is known for any k > r > 2.
- **Technical lever:** Landmark barrier; restricted to conditional theorems, finite ranges, or sub-regimes.
- **Strategy forward:** Treat as a landmark wall; restrict work to flag-algebra SDP upper-bound improvements or algebraic/blowup lower-bound records.
- **Links:** [erdosproblems.com/712](https://www.erdosproblems.com/712) · [erdosledger.com/problems/712](https://erdosledger.com/problems/712) · [erdosproblems.ai/problems/712](https://erdosproblems.ai/problems/712) · [erdosproblemaday.com/problem/712](https://erdosproblemaday.com/problem/712) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/712.lean)

### <a id="problem-719"></a>Problem #719

- **Tier:** `Tier B (Targeted Structural / Computational)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos719.erdos_719`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `47`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/719.lean` · **OEIS:** None
- **Subtopics:** Graph theory, Hypergraphs · **Obstruction class:** `Delicate Extremal & Algebraic Construction`
- **Statement:** Asks whether every $r$-uniform hypergraph on $n$ vertices is a union of at most $\mathrm{ex}_r(n;K_{r+1}^r)$ edges and $(r+1)$-cliques, no two sharing an edge. It is the Erdős–Sauer conjecture, known for $r=2$.
- **Why hard:** The Erdős–Sauer conjecture (every r-uniform hypergraph decomposes into <= ex_r(n, K_{r+1}^r) edge-disjoint edges and (r+1)-cliques; proved for r = 2 via the Erdős–Goodman–Pósa theorem) is open for ALL r >= 3, with even r = 3 resisting greedy clique-packing and Turán-stability reductions.
- **Technical lever:** Bounded computational, algebraic, or structural sub-problem lever (see strategy_forward).
- **Strategy forward:** Focus on r = 3: run SAT/ILP counterexample hunts on small 3-graphs (n = 7..14) comparing min decomposition number against exact ex_3(n, K_4^3), and test inductive vertex-peeling on dense 3-graphs.
- **Links:** [erdosproblems.com/719](https://www.erdosproblems.com/719) · [erdosledger.com/problems/719](https://erdosledger.com/problems/719) · [erdosproblems.ai/problems/719](https://erdosproblems.ai/problems/719) · [erdosproblemaday.com/problem/719](https://erdosproblemaday.com/problem/719) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/719.lean)

### <a id="problem-723"></a>Problem #723

- **Tier:** `Tier D (Landmark Wall)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos723.erdos_723`
- **Statuses:** Ledger `open` · `teorth` `falsifiable` · `erdosproblems.ai` `open` · EPAD submissions: `1`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/723.lean` · **OEIS:** None
- **Subtopics:** Combinatorics · **Obstruction class:** `Delicate Extremal & Algebraic Construction`
- **Statement:** Asks whether the order of every finite projective plane must be a prime power.
- **Why hard:** The Prime Power Conjecture for finite projective planes (every finite projective plane has prime-power order n; ruled out for n = 6 via the 36-officers impossibility and for n = 10 by massive computation, open for n = 12) is a century-old landmark wall of design theory and finite geometry.
- **Technical lever:** Landmark barrier; restricted to conditional theorems, finite ranges, or sub-regimes.
- **Strategy forward:** Do not attempt the general conjecture; only n = 12 computational symmetry-breaking / coding-theory pruning is actionable, and even n = 12 is notoriously hard.
- **Links:** [erdosproblems.com/723](https://www.erdosproblems.com/723) · [erdosledger.com/problems/723](https://erdosledger.com/problems/723) · [erdosproblems.ai/problems/723](https://erdosproblems.ai/problems/723) · [erdosproblemaday.com/problem/723](https://erdosproblemaday.com/problem/723) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/723.lean)

### <a id="problem-724"></a>Problem #724

- **Tier:** `Tier D (Landmark Wall)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos724.erdos_724`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `1`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/724.lean` · **OEIS:** A001438
- **Subtopics:** Combinatorics · **Obstruction class:** `Delicate Extremal & Algebraic Construction`
- **Statement:** Asks whether the largest number of mutually orthogonal Latin squares of order $n$ is $\gg n^{1/2}$.
- **Why hard:** Proving N(n) >> n^{1/2} for mutually orthogonal Latin squares of order n (currently Ω(n^{1/14.8}) via Beth / Chowla–Erdős–Straus using MacNeish + transversal designs + prime gaps) hits a multiplicative sieve-and-design barrier; even N(10) >= 3 is open.
- **Technical lever:** Landmark barrier; restricted to conditional theorems, finite ranges, or sub-regimes.
- **Strategy forward:** Treat n^{1/2} as a landmark design-theory wall; incremental improvements to the exponent 1/14.8 come from sharper PBD/Wilson-theorem constructions and prime-gap bounds.
- **Links:** [erdosproblems.com/724](https://www.erdosproblems.com/724) · [erdosledger.com/problems/724](https://erdosledger.com/problems/724) · [erdosproblems.ai/problems/724](https://erdosproblems.ai/problems/724) · [erdosproblemaday.com/problem/724](https://erdosproblemaday.com/problem/724) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/724.lean)

### <a id="problem-732"></a>Problem #732

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `main-claimed` · **Target clause:** `Erdos732.erdos_732.parts.i`
- **Statuses:** Ledger `partial` · `teorth` `proved` · `erdosproblems.ai` `solved` · EPAD submissions: `0`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/732.lean` · **OEIS:** None
- **Subtopics:** Combinatorics · **Obstruction class:** `Delicate Extremal & Algebraic Construction`
- **Statement:** Asks whether, for some $c>0$, at least $\exp(cn^{1/2}\log n)$ non-decreasing sequences of block sizes arise from designs on $n$ points in which every pair of points lies in exactly one block.
- **Why hard:** The exponential lower bound >= exp(c n^{1/2} log n) on block-compatible size sequences for pairwise balanced designs on {1..n} is marked proved on teorth/erdosproblems.ai, leaving the 'necessary and sufficient conditions for block-compatibility' characterization open.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Audit the proved lower bound on teorth/erdosproblems.ai; focus only on whether clean necessary/sufficient arithmetic conditions exist beyond the trivial degree/pair-count divisibility conditions.
- **Alert (⚠️):** Cross-tracker alert (verified 2026-12-30): teorth marks 'proved' and erdosproblems.ai (https://erdosproblems.ai/problems/732) marks 'solved/proved' for the >= exp(c n^(1/2) log n) count; Erdos Ledger keeps 'partial' because exact iff characterization remains open.
- **Links:** [erdosproblems.com/732](https://www.erdosproblems.com/732) · [erdosledger.com/problems/732](https://erdosledger.com/problems/732) · [erdosproblems.ai/problems/732](https://erdosproblems.ai/problems/732) · [erdosproblemaday.com/problem/732](https://erdosproblemaday.com/problem/732) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/732.lean)

### <a id="problem-734"></a>Problem #734

- **Tier:** `Tier B (Targeted Structural / Computational)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos734.erdos_734`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `15`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/734.lean` · **OEIS:** None
- **Subtopics:** Combinatorics · **Obstruction class:** `Delicate Extremal & Algebraic Construction`
- **Statement:** Asks, for all large $n$, for a non-trivial pairwise balanced design on $n$ points in which each block size is used only $O(n^{1/2})$ times.
- **Why hard:** Constructing for all large n a non-trivial pairwise balanced design on {1..n} where EVERY block size t occurs at most O(n^{1/2}) times requires breaking the uniform-block-size symmetry of projective planes (which put all ~n blocks at one size √n).
- **Technical lever:** Bounded computational, algebraic, or structural sub-problem lever (see strategy_forward).
- **Strategy forward:** Try perturbing projective/affine planes PG(2, q) by recursively decomposing subsets of lines into sub-designs of staggered sizes (spreading block sizes across [2, √n] with multiplicity O(√n) per size), verifiable constructively in Lean.
- **Links:** [erdosproblems.com/734](https://www.erdosproblems.com/734) · [erdosledger.com/problems/734](https://erdosledger.com/problems/734) · [erdosproblems.ai/problems/734](https://erdosproblems.ai/problems/734) · [erdosproblemaday.com/problem/734](https://erdosproblemaday.com/problem/734) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/734.lean)

### <a id="problem-835"></a>Problem #835

- **Tier:** `Tier B (Targeted Structural / Computational)` · **Claim state:** `partial-claim` · **Target clause:** `Erdos835.erdos_835`
- **Statuses:** Ledger `open` · `teorth` `verifiable` · `erdosproblems.ai` `open` · EPAD submissions: `31`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/835.lean` · **OEIS:** None
- **Subtopics:** Graph theory, Hypergraphs · **Obstruction class:** `Finite Verification & Threshold-Collapse Gap`
- **Statement:** Asks whether, for some $k>2$, the $k$-element subsets of $\{1,\ldots,2k\}$ can be colored with $k+1$ colors so that the $k$-subsets of every $(k+1)$-set show all $k+1$ colors.
- **Why hard:** Verifiable existential hypergraph-coloring problem (31 tracker submissions): asks whether some k > 2 admits a (k+1)-coloring of C([2k], k) such that every (k+1)-subset's k-subsets display all k + 1 colors (equivalently chi(J(2k, k)) <= k + 1). Upstream 835.lean@384a0d0e and PALOMAR-2026-11-01-000008 exclude 3 <= k <= 8 and every k > 2 with k + 1 composite, and k = 10 and k = 12 are claimed (Zenodo 21431725, erdosproblems.ai/wiki/problems/set_systems/E0835); remaining open candidates are k = p - 1 for primes p >= 17, making k = 16 the smallest unclaimed candidate.
- **Technical lever:** Bounded computational, algebraic, or structural sub-problem lever (see strategy_forward).
- **Strategy forward:** Audit PALOMAR-2026-11-01-000008 and Zenodo 21431725 first so 3 <= k <= 12 and composite k + 1 are not repeated; restrict new attacks to k = p - 1 for primes p >= 17 (smallest unclaimed candidate k = 16) via Johnson-graph chromatic lower bounds or design-theoretic S(k-1, k, 2k) obstructions in Lean 4.
- **Alert (⚠️):** Partial-claim alert (verified 2026-12-30): FormalConjectures/ErdosProblems/835.lean (https://github.com/google-deepmind/formal-conjectures/blob/384a0d0e79b08027ae992a3feda8fa75c794806a/FormalConjectures/ErdosProblems/835.lean) and PALOMAR-2026-11-01-000008 (https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-01-000008) rule out 3 <= k <= 8 and every k > 2 with k + 1 composite; k = 10 and k = 12 are claimed in Zenodo 21431725 (https://erdosproblems.ai/wiki/problems/set_systems/E0835). Remaining open candidates are k = p - 1 for primes p >= 17, with smallest unclaimed candidate k = 16.
- **Links:** [erdosproblems.com/835](https://www.erdosproblems.com/835) · [erdosledger.com/problems/835](https://erdosledger.com/problems/835) · [erdosproblems.ai/problems/835](https://erdosproblems.ai/problems/835) · [erdosproblemaday.com/problem/835](https://erdosproblemaday.com/problem/835) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/835.lean)

### <a id="problem-837"></a>Problem #837

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos837.erdos_837`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `2`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/837.lean` · **OEIS:** None
- **Subtopics:** Graph theory, Hypergraphs · **Obstruction class:** `Characterization / Answer-Slot Ambiguity`
- **Statement:** Asks for the set $A_3$ of $\alpha$ such that $3$-uniform hypergraphs of limiting density above $\alpha$ must contain growing subgraphs of density above some fixed $\beta>\alpha$, while limiting density at least $\alpha$ need not.
- **Why hard:** Determining the jump-density set A_3 ⊆ [0, 1] for 3-uniform hypergraphs (known results establish [0, 2/9) ⊆ A_3 while disproving the full jumping conjecture at 5/9 - ε; only 2 tracker partial submissions exist) is a clean structural-hypergraph characterization target.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Map the boundary just above 2/9 (testing whether 2/9 itself is a jump via flag-algebra / Lagrangian blowup limits and Turán-density stability of 3-graphs) to identify new intervals of jumps or non-jumps in A_3.
- **Links:** [erdosproblems.com/837](https://www.erdosproblems.com/837) · [erdosledger.com/problems/837](https://erdosledger.com/problems/837) · [erdosproblems.ai/problems/837](https://erdosproblems.ai/problems/837) · [erdosproblemaday.com/problem/837](https://erdosproblemaday.com/problem/837) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/837.lean)

### <a id="problem-857"></a>Problem #857

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `main-claimed` · **Target clause:** `Erdos857.erdos_857`
- **Statuses:** Ledger `open` · `teorth` `proved` · `erdosproblems.ai` `open` · EPAD submissions: `3`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/857.lean` · **OEIS:** None
- **Subtopics:** Combinatorics · **Obstruction class:** `Delicate Extremal & Algebraic Construction`
- **Statement:** Asks for an estimate of the least $m$ such that any $m$ subsets of $\{1,\ldots,n\}$ contain a sunflower of size $k$, meaning $k$ of the sets with equal pairwise intersections.
- **Why hard:** The Erdős–Rado sunflower problem on arbitrary subsets of {1..n} asks for the sharp asymptotic base m(n, k) ~ c_k^n (studied via Naslund–Sawin's slice-rank polynomial method, giving ~1.551^n .. 1.889^n for k = 3; teorth marks a variant proved while Erdős Ledger keeps the exact asymptotic formula open).
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Audit the exact 'proved' reference in teorth/erdosproblems (and OpenAI's sunflower Lean theorem) to confirm which asymptotic base bounds remain open, then target tighter slice-rank / tensor-rank inequalities.
- **Alert (⚠️):** Cross-tracker alert (verified 2026-12-30): teorth (https://raw.githubusercontent.com/teorth/erdosproblems/main/data/problems.yaml) marks 'proved' while Erdos Ledger and erdosproblems.ai keep 'open' for the exact asymptotic formula of m(n, k).
- **Links:** [erdosproblems.com/857](https://www.erdosproblems.com/857) · [erdosledger.com/problems/857](https://erdosledger.com/problems/857) · [erdosproblems.ai/problems/857](https://erdosproblems.ai/problems/857) · [erdosproblemaday.com/problem/857](https://erdosproblemaday.com/problem/857) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/857.lean)

### <a id="problem-901"></a>Problem #901

- **Tier:** `Tier B (Targeted Structural / Computational)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos901.erdos_901`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `2`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/901.lean` · **OEIS:** A392185
- **Subtopics:** Combinatorics, Hypergraphs · **Obstruction class:** `Delicate Extremal & Algebraic Construction`
- **Statement:** Asks for an estimate of the least number of edges in an $n$-uniform hypergraph that cannot be colored with two colors but can with three.
- **Why hard:** Estimating the minimum edge count m(n) of a non-2-colorable n-uniform hypergraph (Property B; random-recoloring lower bounds reach Ω(√(n / log n) 2^n) vs the probabilistic upper bound O(n^2 2^n); exact values known only up to n = 4: m(2)=3, m(3)=7, m(4)=23).
- **Technical lever:** Bounded computational, algebraic, or structural sub-problem lever (see strategy_forward).
- **Strategy forward:** Dual-track: (1) attack exact m(5) (currently bracketed around 40..51) via SAT/symmetry-broken hypergraph constructions; (2) refine random-greedy recoloring / local-lemma analysis to raise the √(n / log n) factor toward n 2^n.
- **Links:** [erdosproblems.com/901](https://www.erdosproblems.com/901) · [erdosledger.com/problems/901](https://erdosledger.com/problems/901) · [erdosproblems.ai/problems/901](https://erdosproblems.ai/problems/901) · [erdosproblemaday.com/problem/901](https://erdosproblemaday.com/problem/901) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/901.lean)

### <a id="problem-1157"></a>Problem #1157

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `partial-claim` · **Target clause:** `Erdos1157.erdos_1157`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `11`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/1157.lean` · **OEIS:** None
- **Subtopics:** Hypergraphs, Turán numbers, turan number · **Obstruction class:** `Extremal Graph & Hypergraph Turán Barrier`
- **Statement:** Asks for the most edges an $r$-graph on $n$ vertices can have with no $k$ vertices spanning $s$ edges, the Brown–Erdős–Sós problem. The associated conjecture is proved for $s=3$ and, in its linear form, for large uniformity, but open for $3$-graphs with $k=s+3$ and $s\ge4$. A 2026 preprint claims the asymptotics whenever $(rs-k)/(s-1)$ is an integer $t$ with $2\le t<r$, except for $3$-graphs with even $s$.
- **Why hard:** The general Brown–Erdős–Sós problem ex_r(n, F(k, s)) (forbidding k vertices spanning s edges in an r-graph; proved for s = 3 and linear large-r regimes; a 2026 preprint claims asymptotics whenever (rs - k)/(s - 1) is an integer 2 <= t < r except 3-graphs with even s).
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Audit the 2026 preprint first, then focus on the classic open core: 3-uniform hypergraphs with k = s + 3 and s = 4 (ex_3(n, F(7, 4)) = o(n^2)?), attacking via hypergraph-removal / Ruzsa–Szemerédi-type additive constructions.
- **Alert (⚠️):** Partial-claim alert (verified 2026-12-30): 2026 preprint noted on erdosproblems.ai (https://erdosproblems.ai/problems/1157) claims asymptotics for integer (rs - k)/(s - 1) in [2, r) (except 3-graphs, even s); k = s + 3, s >= 4 for 3-graphs remains open.
- **Links:** [erdosproblems.com/1157](https://www.erdosproblems.com/1157) · [erdosledger.com/problems/1157](https://erdosledger.com/problems/1157) · [erdosproblems.ai/problems/1157](https://erdosproblems.ai/problems/1157) · [erdosproblemaday.com/problem/1157](https://erdosproblemaday.com/problem/1157) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1157.lean)

### <a id="problem-1158"></a>Problem #1158

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `partial-claim` · **Target clause:** `Erdos1158.erdos_1158`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `9`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/1158.lean` · **OEIS:** None
- **Subtopics:** Hypergraphs, Turán numbers, turan number · **Obstruction class:** `Extremal Graph & Hypergraph Turán Barrier`
- **Statement:** Asks whether Erdős's 1964 upper exponent for the Turán number of $K_t(r)$, the complete $t$-partite $t$-uniform hypergraph with $r$ vertices per class, is attained up to $o(1)$. It is known for $t=2$ and $r\le3$, and a 2026 preprint claims the case $t=3$, $r=2$.
- **Why hard:** Erdős's 1964 lower-bound conjecture ex_t(n, K_t(r)) >= n^{t - r^{1-t} - o(1)} for complete t-partite t-graphs (matching Erdős's upper bound; known for t = 2, r <= 3 and a 2026 preprint claims t = 3, r = 2; open for all larger (t, r), generalizing Zarankiewicz #714).
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Audit the 2026 claim for (t, r) = (3, 2); then target the next minimal open case (t, r) = (3, 3) or (4, 2) via Bukh–Conlon random-algebraic hypergraph varieties over F_q.
- **Alert (⚠️):** Partial-claim alert (verified 2026-12-30): 2026 preprint noted on erdosproblems.ai (https://erdosproblems.ai/problems/1158) claims the case t = 3, r = 2; general (t, r) remains open.
- **Links:** [erdosproblems.com/1158](https://www.erdosproblems.com/1158) · [erdosledger.com/problems/1158](https://erdosledger.com/problems/1158) · [erdosproblems.ai/problems/1158](https://erdosproblems.ai/problems/1158) · [erdosproblemaday.com/problem/1158](https://erdosproblemaday.com/problem/1158) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1158.lean)

### <a id="problem-1159"></a>Problem #1159

- **Tier:** `Tier B (Targeted Structural / Computational)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos1159.erdos_1159`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `5`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/1159.lean` · **OEIS:** None
- **Subtopics:** Combinatorics · **Obstruction class:** `Delicate Extremal & Algebraic Construction`
- **Statement:** Asks whether there is a constant $C>1$ such that every finite projective plane has a set of points meeting each line in at least $1$ and at most $C$ points.
- **Why hard:** Asking whether there is a universal constant C > 1 such that every finite projective plane P admits a blocking set S meeting every line in [1, C] points (probabilistic blocking sets in PG(2, q) give O(log q); beating O(log q) down to O(1) requires an algebraic blocking set with uniformly bounded line intersections).
- **Technical lever:** Bounded computational, algebraic, or structural sub-problem lever (see strategy_forward).
- **Strategy forward:** Test both directions on PG(2, q): (1) investigate algebraic unions of Baer subplanes, Hermitian unitals, and bounded-degree curves covering all tangent/external lines; (2) run SAT/ILP on small planes PG(2, q) (q = 4..11) to measure minimal C(q) and test whether C(q) grows with q.
- **Links:** [erdosproblems.com/1159](https://www.erdosproblems.com/1159) · [erdosledger.com/problems/1159](https://erdosledger.com/problems/1159) · [erdosproblems.ai/problems/1159](https://erdosproblems.ai/problems/1159) · [erdosproblemaday.com/problem/1159](https://erdosproblemaday.com/problem/1159) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1159.lean)

### <a id="problem-1178"></a>Problem #1178

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos1178.erdos_1178`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `12`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/1178.lean` · **OEIS:** None
- **Subtopics:** Graph theory, Hypergraphs · **Obstruction class:** `Extremal Graph & Hypergraph Turán Barrier`
- **Statement:** Asks to prove that $d_r(e)=(r-2)e+3$ for all $r,e\ge3$, where $d_r(e)$ is the least $d$ such that forbidding all $r$-uniform hypergraphs with $d$ vertices and $e$ edges forces $o(n^2)$ edges.
- **Why hard:** The Brown–Erdős–Sós conjecture d_r(e) = (r - 2)e + 3 for all r, e >= 3 (equivalent to forbidding all r-graphs on (r - 2)e + 3 vertices with e edges forcing o(n^2) edges; settled for e = 3 via the triangle/simplex removal lemma, open for e >= 4 even at r = 3: the famous (7, 4)-problem).
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Attack the minimal open case (r, e) = (3, 4) (forbidding 7-vertex 4-edge 3-graphs forces o(n^2) edges) via hypergraph regularity / linear-3-graph Behrend-type constructions (closely coupled to #1157).
- **Links:** [erdosproblems.com/1178](https://www.erdosproblems.com/1178) · [erdosledger.com/problems/1178](https://erdosledger.com/problems/1178) · [erdosproblems.ai/problems/1178](https://erdosproblems.ai/problems/1178) · [erdosproblemaday.com/problem/1178](https://erdosproblemaday.com/problem/1178) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1178.lean)

### <a id="problem-1183"></a>Problem #1183

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `main-claimed` · **Target clause:** `Erdos1183.erdos_1183.parts.i / Erdos1183.erdos_1183.parts.ii`
- **Statuses:** Ledger `partial` · `teorth` `open` · `erdosproblems.ai` `solved` · EPAD submissions: `4`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/1183.lean` · **OEIS:** None
- **Subtopics:** Combinatorics, Ramsey theory · **Obstruction class:** `Ramsey & Probabilistic-vs-Constructive Gap`
- **Statement:** Asks how large a monochromatic sublattice or union-closed family each two-coloring of the Boolean lattice must contain. A recent result proves superpolynomial and subexponential growth in the union-closed case. The exact orders remain open.
- **Why hard:** Estimating max monochromatic sublattice f(n) and union-closed family F(n) in 2-colorings of P({1..n}): the superpolynomial/subexponential F(n) clause is proved in the literature (marked solved/proved on erdosproblems.ai), while Erdos Ledger keeps 'partial' for the exact orders of f(n) and F(n).
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Audit the F(n) proof cited on erdosproblems.ai first; target the remaining sharp order of f(n) (closed under BOTH union and intersection) via Hales–Jewett / Boolean-lattice Ramsey constructions.
- **Alert (⚠️):** Cross-tracker alert (verified 2026-12-30): erdosproblems.ai (https://erdosproblems.ai/problems/1183) marks 'solved/proved' for the superpolynomial/subexponential F(n) clause; Erdos Ledger keeps 'partial' for exact orders of f(n) and F(n).
- **Links:** [erdosproblems.com/1183](https://www.erdosproblems.com/1183) · [erdosledger.com/problems/1183](https://erdosledger.com/problems/1183) · [erdosproblems.ai/problems/1183](https://erdosproblems.ai/problems/1183) · [erdosproblemaday.com/problem/1183](https://erdosproblemaday.com/problem/1183) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1183.lean)
