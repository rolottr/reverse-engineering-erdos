# Open Erdős Problems — Set Theory & Infinitary Ramsey

Part of the [Open Erdős Problems Catalogue](../README.md) · [Master Table](../CATALOGUE.md) · Snapshot: `2026-12-30` (Erdős Ledger `open` + `partial` release `2026-12-26`).

## Domain Summary

- **Total problems in this domain:** 10 (9 strictly open, 1 partial)
- **Tier breakdown:** Tier A: 5 · Tier B: 4 · Tier C: 1 · Tier D: 0
- **Claim state:** unclaimed: 6 · partial-claim: 3 · main-claimed: 1
- **Formalized in `google-deepmind/formal-conjectures`:** 10 / 10
- **Prizes:** 0
- **Historical domain prior:** set theory: 21.1% of tagged (8/38; 29.6% of 27 attempted; docs/01 §6)

## Quick Index

| # | Tier | Claim State | Prize | FC | Ledger | EPAD Subs | Obstruction Class | Statement Summary |
|---:|---|---|---:|:---:|---|---:|---|---|
| [#62](#problem-62) ⚠️ | Tier A | `partial-claim` | — | Yes | open | 8 | ZFC / Forcing & Large-Cardinal Sensitivity | Asks whether any two graphs of chromatic number $\aleph_1$ must share a common subgraph of chromatic number $4$... |
| [#70](#problem-70) | Tier B | `unclaimed` | — | Yes | open | 3 | ZFC / Forcing & Large-Cardinal Sensitivity | Asks whether the order type $\mathfrak{c}$ of the real line satisfies $\mathfrak{c}\to(\beta,n)_2^3$ for every... |
| [#111](#problem-111) ⚠️ | Tier C | `main-claimed` | — | Yes | partial | 2 | ZFC / Forcing & Large-Cardinal Sensitivity | Asks how many edge deletions make every $n$-vertex subgraph of a graph $G$ bipartite, and whether this number... |
| [#596](#problem-596) | Tier B | `unclaimed` | — | Yes | open | 8 | Characterization / Answer-Slot Ambiguity | Asks for which graphs $G_1,G_2$ every finite number of colors forces a monochromatic $G_2$ in some $G_1$-free... |
| [#1168](#problem-1168) | Tier A | `unclaimed` | — | Yes | open | 2 | ZFC / Forcing & Large-Cardinal Sensitivity | Asks for a proof of $\aleph_{\omega+1}\not\to(\aleph_{\omega+1},3,\ldots,3)_{\aleph_0}^2$ without the generalized... |
| [#1169](#problem-1169) | Tier A | `unclaimed` | — | Yes | open | 0 | ZFC / Forcing & Large-Cardinal Sensitivity | Asks whether the negative partition relation $\omega_1^2\not\to(\omega_1^2,3)^2$ holds. |
| [#1172](#problem-1172) ⚠️ | Tier B | `partial-claim` | — | Yes | open | 1 | ZFC / Forcing & Large-Cardinal Sensitivity | Asks whether several partition relations for pairs on the ordinals $\omega_2$ and $\omega_3$ hold under the... |
| [#1174](#problem-1174) ⚠️ | Tier A | `partial-claim` | — | Yes | open | 0 | ZFC / Forcing & Large-Cardinal Sensitivity | Asks whether some $K_4$-free graph forces a monochromatic triangle, and whether some $K_{\aleph_1}$-free graph... |
| [#1175](#problem-1175) | Tier B | `unclaimed` | — | Yes | open | 2 | ZFC / Forcing & Large-Cardinal Sensitivity | Asks whether, for each uncountable cardinal $\kappa$, there is a cardinal $\lambda$ such that every graph of... |
| [#1218](#problem-1218) | Tier A | `unclaimed` | — | Yes | open | 1 | ZFC / Forcing & Large-Cardinal Sensitivity | Asks whether, under GCH, the partition relation for triples $\aleph_{\beta+1}\to(\aleph_\beta,4,\ldots,4)^3$ fails... |

## Detailed Problem Profiles

### <a id="problem-62"></a>Problem #62

- **Tier:** `Tier A (High AI/Hybrid Tractability)` · **Claim state:** `partial-claim` · **Target clause:** `Erdos62.erdos_62 / variants.aleph0`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `8`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/62.lean` · **OEIS:** None
- **Subtopics:** Graph theory · **Obstruction class:** `ZFC / Forcing & Large-Cardinal Sensitivity`
- **Statement:** Asks whether any two graphs of chromatic number $\aleph_1$ must share a common subgraph of chromatic number $4$, or even $\aleph_0$.
- **Why hard:** Whether any two aleph_1-chromatic graphs share a common 4-chromatic (or aleph_0-chromatic) subgraph sits squarely in infinitary combinatorics; the sibling large-girth variant was disproved in ZFC+Lean in Dec 2026 (`PALOMAR-2026-12-21-000072`), showing ZFC constructions and forcing models are both live.
- **Technical lever:** Mathlib SimpleGraph.chromaticCardinal formulation with sibling variants.large_girth resolved (PALOMAR-2026-12-21-000072); direct ZFC pair construction vs forcing independence via pinned toolkits.
- **Strategy forward:** Run dual-direction ZFC + forcing attack: (1) pair a tagged-arc/shift aleph_1-chromatic graph with an Erdős–Hajnal high-girth aleph_1-chromatic graph to test for a ZFC disproof of the aleph_0/4-chromatic clause; (2) test relative independence via Lean forcing toolkits (YesMetaZFC / openai/math).
- **Alert (⚠️):** Partial-claim alert (verified 2026-12-30): sibling variant variants.large_girth disproved in Lean (PALOMAR-2026-12-21-000072, 2026-12-21, https://data.palomar-registry.org/api/v1/results?id=PALOMAR-2026-12-21-000072); main erdos_62 and variants.aleph0 remain unclaimed.
- **Links:** [erdosproblems.com/62](https://www.erdosproblems.com/62) · [erdosledger.com/problems/62](https://erdosledger.com/problems/62) · [erdosproblems.ai/problems/62](https://erdosproblems.ai/problems/62) · [erdosproblemaday.com/problem/62](https://erdosproblemaday.com/problem/62) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/62.lean)

### <a id="problem-70"></a>Problem #70

- **Tier:** `Tier B (Targeted Structural / Computational)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos70.erdos_70`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `3`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/70.lean` · **OEIS:** None
- **Subtopics:** Graph theory, Ramsey theory, Set theory · **Obstruction class:** `ZFC / Forcing & Large-Cardinal Sensitivity`
- **Statement:** Asks whether the order type $\mathfrak{c}$ of the real line satisfies $\mathfrak{c}\to(\beta,n)_2^3$ for every countable ordinal $\beta$ and every finite $n\ge2$.
- **Why hard:** Erdős–Rado's triple partition relation c -> (beta, n)^3_2 for countable ordinals beta is equivalent over ZFC to deep infinitary combinatorics at omega_1 (embedding the classical open Erdős–Hajnal relation omega_1 -> (alpha, 4)^3) and is highly sensitive to CH / forcing axioms.
- **Technical lever:** Bounded computational, algebraic, or structural sub-problem lever (see strategy_forward).
- **Strategy forward:** Pursue relative consistency / independence in Lean 4 using YesMetaZFC (countable-support proper forcing / MA_{omega_1}) vs L/square models; verify carefully which finite n and countable beta cases separate CH from ¬CH.
- **Links:** [erdosproblems.com/70](https://www.erdosproblems.com/70) · [erdosledger.com/problems/70](https://erdosledger.com/problems/70) · [erdosproblems.ai/problems/70](https://erdosproblems.ai/problems/70) · [erdosproblemaday.com/problem/70](https://erdosproblemaday.com/problem/70) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/70.lean)

### <a id="problem-111"></a>Problem #111

- **Tier:** `Tier C (Frontier / New Theory Needed)` · **Claim state:** `main-claimed` · **Target clause:** `Erdos111.erdos_111`
- **Statuses:** Ledger `partial` · `teorth` `open (Lean)` · `erdosproblems.ai` `solved` · EPAD submissions: `2`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/111.lean` · **OEIS:** None
- **Subtopics:** Graph theory, Chromatic number, Set theory · **Obstruction class:** `ZFC / Forcing & Large-Cardinal Sensitivity`
- **Statement:** Asks how many edge deletions make every $n$-vertex subgraph of a graph $G$ bipartite, and whether this number grows faster than $n$ when $G$ has chromatic number $\aleph_1$.
- **Why hard:** Erdos-Hajnal-Szemeredi bipartization growth h_G(n)/n -> infinity for aleph_1-chromatic graphs had its FormalConjectures variant settled in Lean in Nov 2026 (submission 34kejm, 2026-11-27; marked solved/proved on erdosproblems.ai). Only the sharp growth rate of h_G(n) remains open under Erdos Ledger's partial status.
- **Technical lever:** Frontier technical barrier; targeted sub-regimes or constant refinements only.
- **Strategy forward:** Audit submission 34kejm (https://erdosproblemaday.com/submission/34kejm) against the FormalConjectures statement first; target only sharp upper and lower growth bounds on h_G(n) for uncountable chromatic graphs.
- **Alert (⚠️):** Cross-tracker alert (verified 2026-12-30): verified Lean submission 34kejm (2026-11-27, https://erdosproblemaday.com/submission/34kejm) and erdosproblems.ai (https://erdosproblems.ai/problems/111) mark the h_G(n)/n -> infinity claim solved/proved; Erdos Ledger keeps 'partial' for the sharp growth rate of h_G(n).
- **Links:** [erdosproblems.com/111](https://www.erdosproblems.com/111) · [erdosledger.com/problems/111](https://erdosledger.com/problems/111) · [erdosproblems.ai/problems/111](https://erdosproblems.ai/problems/111) · [erdosproblemaday.com/problem/111](https://erdosproblemaday.com/problem/111) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/111.lean)

### <a id="problem-596"></a>Problem #596

- **Tier:** `Tier B (Targeted Structural / Computational)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos596.erdos_596`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `8`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/596.lean` · **OEIS:** None
- **Subtopics:** Graph theory, Ramsey theory, Set theory · **Obstruction class:** `Characterization / Answer-Slot Ambiguity`
- **Statement:** Asks for which graphs $G_1,G_2$ every finite number of colors forces a monochromatic $G_2$ in some $G_1$-free graph, while countably many colors never do. Erdős and Hajnal first guessed that no pair exists, which $C_4$ and $C_6$ refute.
- **Why hard:** Characterizing graph pairs (G_1, G_2) where finite colorings force monochromatic G_2 in some G_1-free graph yet aleph_0 colors never do (Erdős–Hajnal; C_4, C_6 is a known pair and the entire G_1 = C_4 row is classified) is a concrete structural-combinatorics + infinitary-graph target.
- **Technical lever:** Bounded computational, algebraic, or structural sub-problem lever (see strategy_forward).
- **Strategy forward:** Build on finite-pair structural reductions (classifying all G_1 = C_4 and small bipartite G_1 rows via finite-girth vs uncountable-chromatic dichotomies) and formalize the exact iff classification in Lean 4.
- **Links:** [erdosproblems.com/596](https://www.erdosproblems.com/596) · [erdosledger.com/problems/596](https://erdosledger.com/problems/596) · [erdosproblems.ai/problems/596](https://erdosproblems.ai/problems/596) · [erdosproblemaday.com/problem/596](https://erdosproblemaday.com/problem/596) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/596.lean)

### <a id="problem-1168"></a>Problem #1168

- **Tier:** `Tier A (High AI/Hybrid Tractability)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos1168.erdos_1168`
- **Statuses:** Ledger `open` · `teorth` `not disprovable` · `erdosproblems.ai` `open` · EPAD submissions: `2`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/1168.lean` · **OEIS:** None
- **Subtopics:** Set theory, Ramsey theory · **Obstruction class:** `ZFC / Forcing & Large-Cardinal Sensitivity`
- **Statement:** Asks for a proof of $\aleph_{\omega+1}\not\to(\aleph_{\omega+1},3,\ldots,3)_{\aleph_0}^2$ without the generalized continuum hypothesis.
- **Why hard:** Proving aleph_{omega+1} ↛ (aleph_{omega+1}, (3)_{aleph_0})^2 in ZFC WITHOUT GCH (known under GCH by EHR65, under aleph_{omega+1} <= 2^{aleph_0}, and under stick-family hypotheses; the Apache-2.0 `dotcsv/ErdosProblems` (`problems/1168`) Lean module already proves the reduction from `LowCharacter`).
- **Technical lever:** Apache-2.0 Lean conditional reduction (dotcsv/ErdosProblems problems/1168/lean/Criterion1168.lean) plus InfinitaryCombinatorics/PCF/Core.lean on v4.37.1.
- **Strategy forward:** Start from the Apache-2.0 Lean reduction in dotcsv/ErdosProblems (problems/1168/lean/Criterion1168.lean) and InfinitaryCombinatorics/PCF/Core.lean: replace GCH with a ZFC pcf scale of length aleph_{omega+1} in prod aleph_n plus walks along a scale-derived C-sequence.
- **Links:** [erdosproblems.com/1168](https://www.erdosproblems.com/1168) · [erdosledger.com/problems/1168](https://erdosledger.com/problems/1168) · [erdosproblems.ai/problems/1168](https://erdosproblems.ai/problems/1168) · [erdosproblemaday.com/problem/1168](https://erdosproblemaday.com/problem/1168) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1168.lean)

### <a id="problem-1169"></a>Problem #1169

- **Tier:** `Tier A (High AI/Hybrid Tractability)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos1169.erdos_1169`
- **Statuses:** Ledger `open` · `teorth` `not disprovable` · `erdosproblems.ai` `open` · EPAD submissions: `0`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/1169.lean` · **OEIS:** None
- **Subtopics:** Set theory, Ramsey theory · **Obstruction class:** `ZFC / Forcing & Large-Cardinal Sensitivity`
- **Statement:** Asks whether the negative partition relation $\omega_1^2\not\to(\omega_1^2,3)^2$ holds.
- **Why hard:** Direct set-theoretic sibling of resolved #592 and #1170 with 0 tracker submissions and 0 Palomar entries. The negative partition relation omega_1^2 -/-> (omega_1^2, 3)^2 holds under CH, from a Suslin tree, from stick, and from a scale of length omega_1; it is also consistent with MA_{omega_1}(sigma-centered) + 2^{aleph_0} = aleph_2 (arXiv:2608.13213), leaving a dual target between a ZFC proof and relative consistency of the positive relation via proper/iterated forcing.
- **Technical lever:** 0 tracker submissions; negative half holds under CH, from a Suslin tree, from stick, and from a scale of length omega_1 (and is consistent with MA_{omega_1}(sigma-centered) + 2^{aleph_0} = aleph_2, arXiv:2608.13213), with pinned Lean forcing and ordinal-Ramsey toolkits ready.
- **Strategy forward:** Run a dual-direction ZFC and forcing relay: (1) attack the remaining ZFC case split (models where CH, Suslin trees, stick, and a scale of length omega_1 all fail); (2) test consistency of omega_1^2 -> (omega_1^2, 3)^2 via proper/iterated forcing in YesMetaZFC + InfinitaryCombinatorics (Bridges/Atlas/Ordinal.lean, OrdinalRamsey), noting that the negative relation is already known consistent with MA_{omega_1}(sigma-centered) + 2^{aleph_0} = aleph_2 (arXiv:2608.13213).
- **Links:** [erdosproblems.com/1169](https://www.erdosproblems.com/1169) · [erdosledger.com/problems/1169](https://erdosledger.com/problems/1169) · [erdosproblems.ai/problems/1169](https://erdosproblems.ai/problems/1169) · [erdosproblemaday.com/problem/1169](https://erdosproblemaday.com/problem/1169) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1169.lean)

### <a id="problem-1172"></a>Problem #1172

- **Tier:** `Tier B (Targeted Structural / Computational)` · **Claim state:** `partial-claim` · **Target clause:** `Erdos1172.erdos_1172.part1 (binary); literature countable-color Part (i) & simultaneous Part (iv)`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `1`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/1172.lean` · **OEIS:** None
- **Subtopics:** Set theory, Ramsey theory · **Obstruction class:** `ZFC / Forcing & Large-Cardinal Sensitivity`
- **Statement:** Asks whether several partition relations for pairs on the ordinals $\omega_2$ and $\omega_3$ hold under the generalized continuum hypothesis, or are consistent with it.
- **Why hard:** FormalConjectures/ErdosProblems/1172.lean (commit 384a0d0e) formalizes three 2-color GCH declarations: erdos_1172.part1 (omega_3 -> (omega_2, omega_1 + 2)^2), erdos_1172.part2 (omega_3 -> (omega_2 + omega_1, omega_2 + omega)^2), and erdos_1172.part3 (omega_2 -> (omega_1^(omega+2) + 2, omega_1 + 2)^2), and omits Part (iv). PALOMAR-2026-11-22-000002 (2026-11-22) already proves part2 and part3 in ZFC + GCH and formalizes the known 1982/2003 huge-cardinal relative consistency of Part (iv) (ZFC + GCH + omega_2 -> (omega_1 + omega, omega_1 + omega)^2). As that registry abstract notes, erdos_1172.part1 is a cropped-scan 2-color binary statement distinct from the original un-cropped 1993 countable-color Part (i) question omega_3 -> (omega_2 + 2)^2_omega under GCH; both that countable-color question (and the binary erdos_1172.part1 declaration) and the simultaneous all-target Part (iv) question forall xi < omega_2, omega_2 -> (xi)^2_2 under GCH remain open.
- **Technical lever:** Bounded computational, algebraic, or structural sub-problem lever (see strategy_forward).
- **Strategy forward:** Audit PALOMAR-2026-11-22-000002 (https://data.palomar-registry.org/api/v1/results?id=PALOMAR-2026-11-22-000002) so part2, part3, and fixed-target Part (iv) are not duplicated; state explicitly whether you target FormalConjectures' binary Erdos1172.erdos_1172.part1 (omega_3 -> (omega_2, omega_1 + 2)^2), the un-cropped 1993 countable-color question omega_3 -> (omega_2 + 2)^2_omega under GCH, or the simultaneous forall xi < omega_2 clause.
- **Alert (⚠️):** Partial-claim alert (verified 2026-12-30): PALOMAR-2026-11-22-000002 (2026-11-22, https://data.palomar-registry.org/api/v1/results?id=PALOMAR-2026-11-22-000002) formalizes Erdos1172.erdos_1172.part2, part3, and huge-cardinal consistency of Part (iv) omega_2 -> (omega_1 + omega)^2_2 under GCH; binary Erdos1172.erdos_1172.part1, the distinct un-cropped countable-color question omega_3 -> (omega_2 + 2)^2_omega, and simultaneous forall xi < omega_2 remain open.
- **Links:** [erdosproblems.com/1172](https://www.erdosproblems.com/1172) · [erdosledger.com/problems/1172](https://erdosledger.com/problems/1172) · [erdosproblems.ai/problems/1172](https://erdosproblems.ai/problems/1172) · [erdosproblemaday.com/problem/1172](https://erdosproblemaday.com/problem/1172) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1172.lean)

### <a id="problem-1174"></a>Problem #1174

- **Tier:** `Tier A (High AI/Hybrid Tractability)` · **Claim state:** `partial-claim` · **Target clause:** `Erdos1174.erdos_1174.parts.ii`
- **Statuses:** Ledger `open` · `teorth` `not disprovable` · `erdosproblems.ai` `open` · EPAD submissions: `0`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/1174.lean` · **OEIS:** None
- **Subtopics:** Set theory, Ramsey theory · **Obstruction class:** `ZFC / Forcing & Large-Cardinal Sensitivity`
- **Statement:** Asks whether some $K_4$-free graph forces a monochromatic triangle, and whether some $K_{\aleph_1}$-free graph forces a monochromatic $K_{\aleph_0}$, in every edge coloring with countably many colors.
- **Why hard:** 0 tracker submissions and 0 Palomar entries. Part (i) (K_4-free graph forcing monochromatic K_3 in every aleph_0-edge-coloring) is directly equivalent to resolved Erdos #595 (proved in ZFC + Lean 4 in epoch-research/LeanOpenProblems-results and Toktatop/erdos-595, review 2y42b7). Part (ii) (K_{aleph_1}-free graph forcing monochromatic K_{aleph_0}) has a known consistent-YES half from measurable cardinals in the literature and remains open.
- **Technical lever:** 0 tracker submissions on Part (ii); positive consistency half known from measurable cardinals with jrusakie/erdos-1176 graph-coloring independence blueprint in Lean.
- **Strategy forward:** Report the #1174(i) <=> #595 cross-link to trackers with credit to the #595 authors (do not claim Part (i) as an original solution); attack Part (ii) via a dual-direction Lean relay modeled on jrusakie/erdos-1176 (graph-coloring independence) and YesMetaZFC.
- **Alert (⚠️):** Partial-claim alert (verified 2026-12-30): Part (i) is equivalent to resolved Erdos #595 (https://erdosledger.com/problems/595); Part (ii) remains unclaimed with 0 tracker submissions.
- **Links:** [erdosproblems.com/1174](https://www.erdosproblems.com/1174) · [erdosledger.com/problems/1174](https://erdosledger.com/problems/1174) · [erdosproblems.ai/problems/1174](https://erdosproblems.ai/problems/1174) · [erdosproblemaday.com/problem/1174](https://erdosproblemaday.com/problem/1174) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1174.lean)

### <a id="problem-1175"></a>Problem #1175

- **Tier:** `Tier B (Targeted Structural / Computational)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos1175.erdos_1175`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `2`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/1175.lean` · **OEIS:** None
- **Subtopics:** Set theory, Chromatic number · **Obstruction class:** `ZFC / Forcing & Large-Cardinal Sensitivity`
- **Statement:** Asks whether, for each uncountable cardinal $\kappa$, there is a cardinal $\lambda$ such that every graph of chromatic number $\lambda$ contains a triangle-free subgraph of chromatic number $\kappa$.
- **Why hard:** Direct sibling of the dotcsv/ErdosProblems (`problems/918`, `problems/919`) verified full solutions: for uncountable kappa, does large enough chromatic number lambda force a triangle-free subgraph of chromatic number kappa? EPAD partial review noted the one-stage forcing engine checks while iterating across all uncountable kappa remained open.
- **Technical lever:** Bounded computational, algebraic, or structural sub-problem lever (see strategy_forward).
- **Strategy forward:** Dual-direction Set Theory relay: (1) hunt for a ZFC Erdős–Hajnal–Shelah / shift-graph counterexample (large chi with bounded triangle-free subgraph chi); (2) complete the iterated forcing / relative-independence construction across all uncountable kappa in `YesMetaZFC` or `openai/math`.
- **Links:** [erdosproblems.com/1175](https://www.erdosproblems.com/1175) · [erdosledger.com/problems/1175](https://erdosledger.com/problems/1175) · [erdosproblems.ai/problems/1175](https://erdosproblems.ai/problems/1175) · [erdosproblemaday.com/problem/1175](https://erdosproblemaday.com/problem/1175) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1175.lean)

### <a id="problem-1218"></a>Problem #1218

- **Tier:** `Tier A (High AI/Hybrid Tractability)` · **Claim state:** `unclaimed` · **Target clause:** `Erdos1218.erdos_1218`
- **Statuses:** Ledger `open` · `teorth` `open` · `erdosproblems.ai` `open` · EPAD submissions: `1`
- **Prize:** — · **Formalized:** `FormalConjectures/ErdosProblems/1218.lean` · **OEIS:** None
- **Subtopics:** Set theory, Ramsey theory · **Obstruction class:** `ZFC / Forcing & Large-Cardinal Sensitivity`
- **Statement:** Asks whether, under GCH, the partition relation for triples $\aleph_{\beta+1}\to(\aleph_\beta,4,\ldots,4)^3$ fails for $\beta=\omega_{\omega+1}$, with countably infinitely many targets equal to $4$.
- **Why hard:** Under GCH with beta = omega_{omega+1}, does aleph_{beta+1} ↛ (aleph_beta, (4)_{aleph_0})^3 hold? the `dotcsv/ErdosProblems` (`problems/1218`) Lean module already proved GCH + □_lambda => negative arrow (verified EPAD PARTIAL), leaving the exact open half: can GCH + ¬□_lambda (supercompact singularization / Magidor forcing) make the positive arrow consistent?
- **Technical lever:** GCH + square negative half formalized; Magidor singular-cardinal forcing stack (jrusakie/erdos-1167 Certificado/) and Jensen square (InfinitaryCombinatorics) match the positive independence half.
- **Strategy forward:** Build on jrusakie/erdos-1167 (Certificado/ Magidor singular-cardinal forcing, Apache-2.0) and InfinitaryCombinatorics/Jensen/SquareConstructible.lean (v4.37.1) to pair the formalized GCH + square negative half with a GCH + not-square positive consistency model.
- **Links:** [erdosproblems.com/1218](https://www.erdosproblems.com/1218) · [erdosledger.com/problems/1218](https://erdosledger.com/problems/1218) · [erdosproblems.ai/problems/1218](https://erdosproblems.ai/problems/1218) · [erdosproblemaday.com/problem/1218](https://erdosproblemaday.com/problem/1218) · [FormalConjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1218.lean)
