# Open Erdős Problems Catalogue

This directory tracks every problem in the **Erdős Ledger open-group snapshot** (`https://erdosledger.com/api/open`, `group == "open"`: **391** problems — **352** strictly `open` + **39** `partial`, release `2026-12-26`), cross-referenced on **2026-12-30** against:

- [`teorth/erdosproblems`](https://raw.githubusercontent.com/teorth/erdosproblems/main/data/problems.yaml) (`data/problems.yaml` — prizes, tags, OEIS IDs, formalization flags, community statuses),
- [`google-deepmind/formal-conjectures`](https://github.com/google-deepmind/formal-conjectures) (exact Lean 4 statement paths in `FormalConjectures/ErdosProblems/`),
- [`erdosproblems.ai`](https://erdosproblems.ai/) (live API `/api/v1/problems` — research status, answer polarity, claims),
- [`mathmining.xyz`](https://mathmining.xyz/) (Erdős Problem a Day submission counts and verified verdicts through `2026-12-29`), and
- [`Palomar Registry`](https://palomar-registry.org/) (machine-checked Lean 4 formalizations).

> **Scope & Reconciliation Note:** This catalogue covers all **391** problems classified as `open` or `partial` by Erdős Ledger (`2026-12-26`). An additional **245** problems carry open-type statuses in `teorth/erdosproblems` (`open`, `open (Lean)`, `verifiable`, `falsifiable`, `decidable`, `not provable`, `not disprovable`) while Erdős Ledger classifies them as settled (`82` proved, `47` solved, `35` disproved, `3` independent) or `claimed` (`78`); those **245** problems are enumerated separately in [`data/excluded_by_ledger.json`](../../data/excluded_by_ledger.json) so tracker divergences remain transparent.

**Machine-readable datasets:** [`data/open_problems.json`](../../data/open_problems.json) · [`data/open_problems.csv`](../../data/open_problems.csv) · [`data/excluded_by_ledger.json`](../../data/excluded_by_ledger.json) · [`data/formal_conjectures_declarations.json`](../../data/formal_conjectures_declarations.json)
**Single-page master table (all 391 problems):** [`CATALOGUE.md`](CATALOGUE.md)

---

## 1. Snapshot Overview (as of 2026-12-30)

- **Erdős Ledger open-group total:** **391** (**352** strictly `open` + **39** `partial`, out of 1,221 numbered Erdős problems; 746 settled, 84 claimed)
- **Excluded `teorth` open-type problems:** **245** (see [`data/excluded_by_ledger.json`](../../data/excluded_by_ledger.json))
- **Formalized in `google-deepmind/formal-conjectures`:** **377 / 391** (**96.4%**) · Unformalized: **14**
- **Carrying an Erdős prize:** **36 / 391** (**$23,250** in USD prizes plus **£25** on `#647` and **₹1,000** on `#711`)
- **OEIS-linked problems (verified `A`-numbers):** **211 / 391** (**54.0%**)
- **Claim-state breakdown:** **307** `unclaimed` · **47** `partial-claim` · **37** `main-claimed` (**84** total carry a verified cross-tracker alert `⚠️` with URL and date)

### Counts by Mathematical Domain

| Domain | Open | Strictly Open | Partial | Tier A | Tier B | Tier C | Tier D | Prizes | FC Formalized |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| [Number Theory — Combinatorial & Arithmetic](by-domain/number-theory-combinatorial-arithmetic.md) | **104** | 95 | 9 | 1 | 17 | 80 | 6 | 6 | 100 / 104 |
| [Number Theory — Primes & Analytic](by-domain/number-theory-primes-analytic.md) | **76** | 72 | 4 | 0 | 7 | 52 | 17 | 3 | 75 / 76 |
| [Graph Theory](by-domain/graph-theory.md) | **62** | 60 | 2 | 2 | 27 | 24 | 9 | 10 | 60 / 62 |
| [Additive Combinatorics](by-domain/additive-combinatorics.md) | **51** | 43 | 8 | 1 | 7 | 39 | 4 | 9 | 46 / 51 |
| [Discrete Geometry](by-domain/discrete-geometry.md) | **37** | 31 | 6 | 1 | 11 | 19 | 6 | 4 | 35 / 37 |
| [Number Theory — Unit Fractions & Irrationality](by-domain/number-theory-unit-fractions-irrationality.md) | **26** | 21 | 5 | 2 | 2 | 17 | 5 | 0 | 26 / 26 |
| [Hypergraphs & Set Systems](by-domain/hypergraphs-set-systems.md) | **20** | 18 | 2 | 0 | 8 | 8 | 4 | 3 | 20 / 20 |
| [Set Theory & Infinitary Ramsey](by-domain/set-theory-infinitary-ramsey.md) | **10** | 9 | 1 | 5 | 4 | 1 | 0 | 0 | 10 / 10 |
| [Analysis & Polynomials](by-domain/analysis-polynomials.md) | **5** | 3 | 2 | 0 | 1 | 4 | 0 | 1 | 5 / 5 |
| **Total** | **391** | **352** | **39** | **12** | **84** | **244** | **51** | **36** | **377 / 391** |

*(Domain reconciliation note: [`docs/01`](../01-reverse-engineering-solutions.md#6-topic-conversion-rates) counts **9** open or partial problems carrying Erdős Ledger's `Set theory` tag (`#70`, `#111`, `#596`, `#1168`, `#1169`, `#1172`, `#1174`, `#1175`, `#1218`). This domain table groups **10** problems under `Set Theory & Infinitary Ramsey` by including `#62`, whose Ledger tag is `Graph theory` alone but whose statement concerns $\aleph_1$-chromatic graphs. All original Ledger and `teorth` tags are preserved in `subtopics`.)*

### Counts by Tractability Tier

| Tractability Tier | Count | Share | What It Means |
|---|---:|---:|---|
| **`Tier A (High AI/Hybrid Tractability)`** | **12** | 3.1% | Strictly unclaimed target clauses (`8` fully unclaimed + `4` explicitly scoped to an unclaimed main or subpart clause after a sibling/asymptotic claim) with a concrete problem-specific technical lever: ready-made Lean forcing or reduction libraries, an explicit bounded finite window, a direct modular obstruction, or a single-witness disproof structure. Zero `main-claimed` entries appear in Tier A. |
| **`Tier B (Targeted Structural / Computational)`** | **84** | 21.5% | Concrete computational, algebraic, or structural handles (SAT/ILP/algebraic search, flag-algebra SDP certificates, ineffective-threshold asymptotics needing effective bounds, computable falsifiable/verifiable statements without a known witness family, or open subparts of partially claimed problems). |
| **`Tier C (Frontier / New Theory Needed)`** | **244** | 62.4% | Research-frontier problems where current sieves, Fourier/inverse theorems, regularity, or Diophantine bounds hit a known technical barrier (plus `main-claimed` partial-status entries where only sharper exact constants/growth rates remain open). |
| **`Tier D (Landmark Wall)`** | **51** | 13.0% | Century-scale walls or problems tied to major named conjectures (Collatz `#1135`, Erdős–Turán `#28`, $r_k(N)$ `#142`, diagonal Ramsey `#77`/`#78`, Turán tetrahedron `#500`/`#712`, Hadwiger–Nelson `#508`, Littlewood `#495`, Erdős–Hajnal `#61`, Erdős–Szekeres `#107`, RH-tied `#969`, prime $k$-tuples `#141`/`#855`). |

### Counts by Primary Obstruction Class

| Obstruction / Difficulty Class | Count | Share | Typical Bottleneck |
|---|---:|---:|---|
| `Multiplicative & Covering-System Structure` | 99 | 25.3% | Covering-system distortion, Kummer carries, Jacobsthal/smooth-block divisibility, powerful-number ($abc$-type) constraints |
| `Analytic Prime-Distribution & Sieve Barrier` | 56 | 14.3% | Parity barrier, Hardy–Littlewood $k$-tuples, Cramér prime gaps, Elliott–Halberstam / short-interval sieve limits |
| `Additive Structure & Fourier / Inverse-Theorem Barrier` | 39 | 10.0% | Sidon/$B_h$ error terms, additive-basis representation energy, Gowers norms, Kelley–Meka / Behrend gaps |
| `Delicate Extremal & Algebraic Construction` | 33 | 8.4% | Chromatic/girth/critical constructions, tree/path/clique packing, projective planes, MOLS, balanced colorings |
| `Incidence Geometry & Metric Configuration Barrier` | 33 | 8.4% | Pinned/unit/distinct distances, convexity, planar chromatic number, circumradii, self-avoiding walks |
| `Ramsey & Probabilistic-vs-Constructive Gap` | 32 | 8.2% | Exponential Ramsey limits, explicit Ramsey colorings, size/multicolor/local Ramsey asymptotics |
| `Diophantine Approximation & Irrationality Barrier` | 16 | 4.1% | Irrationality/transcendence of non-telescoping series, Littlewood/Baker/Mahler/Schmidt walls |
| `Extremal Graph & Hypergraph Turán Barrier` | 16 | 4.1% | Hypergraph Turán densities, bipartite/even-cycle/cube Zarankiewicz exponents, flag-algebra / Sidorenko barriers |
| `Arithmetic Dynamics & Unbounded Orbit Barrier` | 14 | 3.6% | Collatz, iterated $\phi$/$\sigma$/$\tau$, Ulam/Hofstadter/greedy recursive sequences lacking invariants |
| `Finite Verification & Threshold-Collapse Gap` | 13 | 3.3% | Asymptotically solved with finite threshold gap, narrow integer windows, or small computable counterexample spaces |
| `Egyptian Fractions & Greedy Denominator Dynamics` | 13 | 3.3% | Erdős–Straus, greedy square/odd unit-fraction termination, signed harmonic sums, reciprocal-sum-free sets |
| `Characterization / Answer-Slot Ambiguity` | 12 | 3.1% | Open-ended "for which $X$" / "necessary and sufficient conditions" statements requiring a non-degenerate criterion |
| `ZFC / Forcing & Large-Cardinal Sensitivity` | 9 | 2.3% | Infinite cardinal/ordinal partition relations and uncountable chromatic numbers sensitive to CH, $\square_\kappa$, $\diamondsuit$, or forcing |
| `Complex / Real Analytic Extremal Barrier` | 6 | 1.5% | Lemniscate paths, Fekete-type products on the unit circle/disk, positive-measure affine avoidance, geometric discrepancy |

### Remaining Prize Problems Breakdown (36 Problems)

| Prize Band | Count | Problems |
|---|---:|---|
| **$10,000** | 1 | `#142` (Tier D) |
| **$1,000** | 4 | `#30` (D), `#64` (B), `#687` ⚠️ (C), `#1191` (C) |
| **$500** | 11 | `#19` (B), `#28` (D), `#39` (C), `#40` (D), `#41` (C), `#107` (D), `#161` ⚠️ (C), `#500` (D), `#604` ⚠️ (D), `#712` (D), `#1135` (D) |
| **$250** | 4 | `#50` (C), `#77` (D), `#128` (B), `#165` (D) |
| **$100** | 8 | `#78` (D), `#86` (C), `#120` (C), `#159` (C), `#241` (C), `#552` (C), `#708` ⚠️ (C), `#1029` (D) |
| **$50** | 2 | `#32` (C), `#661` (C) |
| **$25 / £25 / ₹1,000 / $10** | 6 | `#647` £25 (B), `#7` $25 (B), `#634` $25 (B), `#711` ⚠️ ₹1,000 (C), `#470` $10 (B), `#1052` $10 (B) |

---

## 2. All 12 Tier A Targets by Archetype

Every problem in Tier A targets a **strictly unclaimed clause** (`8` fully unclaimed + `4` explicitly scoped to an unclaimed main or subpart declaration) backed by a concrete problem-specific technical lever and an existing `google-deepmind/formal-conjectures` statement. Always run a fresh 20-source check (`python3 tools/prior_work.py --problem <N> --skip-problem-page` for automated agents, paired with a human operator's paced `erdosproblems.com/<N>` check to close G1) before assigning proving budget.

### Archetype 1 — Set Theory, Infinitary Ramsey & ZFC Independence (5 Targets)
*Historical prior:* `set theory` converts at 21.1% of tagged problems (8/38; 29.6% of 27 attempted; [`docs/01`](../01-reverse-engineering-solutions.md#6-topic-conversion-rates)). Only problems with concrete Lean library or one-sided proof levers are placed in Tier A (`#70`, `#596`, `#1172`, `#1175` sit in Tier B; `#111` sits in Tier C).
- **[`#1169`](by-domain/set-theory-infinitary-ramsey.md#problem-1169)** (`unclaimed`, 0 EPAD subs) — `Erdos1169.erdos_1169`: $\omega_1^2 \not\to (\omega_1^2, 3)^2$. Negative half holds under CH, from a Suslin tree, from stick, and from a scale of length $\omega_1$; it is also consistent with $\mathrm{MA}_{\omega_1}(\sigma\text{-centered}) + 2^{\aleph_0} = \aleph_2$ (`arXiv:2608.13213`). Lean forcing and `OrdinalRamsey` toolkits are ready.
- **[`#1174` Part (ii)](by-domain/set-theory-infinitary-ramsey.md#problem-1174)** (`partial-claim`, 0 EPAD subs) — `Erdos1174.erdos_1174.parts.ii`: $K_{\aleph_1}$-free graph forcing monochromatic $K_{\aleph_0}$ in every $\aleph_0$-edge-coloring (report Part (i) $\Leftrightarrow$ `#595` as a cross-link only; attack Part (ii) using `jrusakie/erdos-1176` as a Lean independence template).
- **[`#1168`](by-domain/set-theory-infinitary-ramsey.md#problem-1168)** (`unclaimed`, 2 EPAD subs) — `Erdos1168.erdos_1168`: $\aleph_{\omega+1} \not\to (\aleph_{\omega+1}, (3)_{\aleph_0})^2$ without GCH. Apache-2.0 `Criterion1168.lean` + `InfinitaryCombinatorics/PCF/Core.lean` already compile on `v4.37.1`.
- **[`#1218`](by-domain/set-theory-infinitary-ramsey.md#problem-1218)** (`unclaimed`, 1 EPAD sub) — `Erdos1218.erdos_1218`: $\mathrm{GCH} \implies \aleph_{\beta+1} \not\to (\aleph_\beta, (4)_{\aleph_0})^3$ for $\beta = \omega_{\omega+1}$. $\mathrm{GCH}+\square_\lambda$ half is formalized; `jrusakie/erdos-1167` provides Magidor singular-cardinal forcing for $\mathrm{GCH}+\neg\square_\lambda$.
- **[`#62`](by-domain/set-theory-infinitary-ramsey.md#problem-62)** (`partial-claim`, 8 EPAD subs) — `Erdos62.erdos_62` / `variants.aleph0`: common 4-chromatic or $\aleph_0$-chromatic subgraph of two $\aleph_1$-chromatic graphs (sibling `variants.large_girth` fell in `PALOMAR-2026-12-21-000072`; main and `aleph0` remain unclaimed).

### Archetype 2 — Explicit Bounded Finite Windows (3 Targets)
*Why this cluster has a concrete lever:* Unlike ineffective-threshold problems (`#475`, `#580` in Tier B), these targets sit inside an explicit finite range or finite signed-real counterexample space amenable to SAT/MILP + Lean certificates.
- **[`#188`](by-domain/discrete-geometry.md#problem-188)** (`unclaimed`, 2 EPAD subs) — `Erdos188.erdos_188`: minimal $k$ for red/blue plane coloring avoiding unit-distance red pairs and unit-step blue $k$-APs, narrowed to the explicit finite window **$8 \le k \le 42$**.
- **[`#629`](by-domain/graph-theory.md#problem-629)** (`unclaimed`, 5 EPAD subs) — `Erdos629.erdos_629` (finite local subgoal $k=4$; upstream `629.lean:64` asks for the whole-function equality `n = erdos_629.answer`): minimal bipartite graph order $n(k)$ with $\chi_L(G) > k$; the local subgoal $n(4)$ lies in **$30 < n(4) \le 39$** with palette reduction $11 \le q \le 22$.
- **[`#963` Part (ii)](by-domain/additive-combinatorics.md#problem-963)** (`partial-claim`, 3 EPAD subs) — `Erdos963.erdos_963.parts.ii`: dissociated subset size $\ge \lfloor \log_2 n \rfloor$; asymptotic $n \ge 2^{2^{163}+3}$ is in `PALOMAR-2026-12-15-000061`, while all-$n$ `parts.ii` (allowing negative reals) is directly testable via exact finite SAT/MILP search.

### Archetype 3 — Single-Witness Disproofs & Universal Quantifier Exposure (2 Targets)
*Why this cluster has a concrete lever:* One verified rational witness or one Turán-exponent plateau closes a universally quantified statement in compact Lean 4.
- **[`#282`](by-domain/number-theory-unit-fractions-irrationality.md#problem-282)** (`partial-claim`, 3 EPAD subs) — `Erdos282.erdos_282`: universal odd-denominator greedy unit-fraction termination (sibling `variants.graham` fell in ~110 lines of Lean in open FC `PR#7716`; a single trapped odd-denominator rational witness refutes `erdos_282`).
- **[`#667`](by-domain/graph-theory.md#problem-667)** (`unclaimed`, 6 EPAD subs) — `Erdos667.erdos_667`: strict monotonicity of the local-density clique exponent $c(p, q)$ for all $p, q$; a single plateau $c(p, q) = c(p, q+1)$ via complement-Turán duality refutes the theorem.

### Archetype 4 — Elementary Modular & $p$-adic Constructions (2 Targets)
*Why this cluster has a concrete lever:* Self-contained modular congruences and $p$-adic lifting trees requiring no heavy analytic machinery.
- **[`#317` (`variants.claim2`)](by-domain/number-theory-unit-fractions-irrationality.md#problem-317)** (`unclaimed`, 4 EPAD subs) — `Erdos317.erdos_317.variants.claim2`: asserts $|\sum_{k=1}^n \delta_k/k| > 1/\operatorname{lcm}(1,\dots,n)$ whenever nonzero for all sufficiently large $n$ (equivalently ruling out $= 1/\operatorname{lcm}(1,\dots,n)$; equality is already ruled out computationally for $5 \le n \le 200{,}000$, with minimum nonzero value $2/60$ at $n = 5$).
- **[`#404`](by-domain/number-theory-combinatorial-arithmetic.md#problem-404)** (`unclaimed`, 3 EPAD subs) — `Erdos404.erdos_404.parts.i` / `parts.iii`: $p$-adic valuation growth of sums of distinct factorials via $p$-adic shell lifting for $p \in \{2, 3, 5, 7\}$.

---

## 3. Methodology & How to Refresh This Catalogue

### Snapshot & Classification Methodology
1. **Universe definition:** All **391** problems returned by [`https://erdosledger.com/api/open`](https://erdosledger.com/api/open) (`group == "open"`, capturing both `status == "open"` and `status == "partial"`). The **245** additional problems with open-type statuses in `teorth/erdosproblems` that Erdős Ledger classifies as settled or claimed are tracked in [`data/excluded_by_ledger.json`](../../data/excluded_by_ledger.json).
2. **Multi-tracker cross-reference:** Joined by problem ID against live `teorth/erdosproblems` (`data/problems.yaml`), `google-deepmind/formal-conjectures` (`main` tree), `erdosproblems.ai` (`/api/v1/problems`), `mathmining.xyz`, and Palomar Registry.
3. **Structured fields per problem:** Every row in [`data/open_problems.json`](../../data/open_problems.json) carries `domain`, `subtopics`, `prize`, `formalized`, `target_clause`, `claim_state` (`unclaimed | partial-claim | main-claimed`), `domain_prior`, `problem_lever`, `difficulty_class`, `why_hard`, `tractability_tier`, `strategy_forward`, and verified `cross_source_alert` (URL + date).
4. **Anti-duplication rule:** Before committing proving budget to any problem — especially one marked `⚠️` — run a live 20-source check (passing `--skip-problem-page` in automated agent runs, followed by a human operator's paced `erdosproblems.com/<N>` reference check to close G1):
   ```sh
   python3 tools/prior_work.py --problem <N> --skip-problem-page --title "<keywords>" \
     --out-json research/<N>/prior_work.json --out-md research/<N>/prior_work.md
   ```

### Refreshing the Snapshot
Use `tools/sync_open_problems.py` with all enrichment flags to pull live state from Erdős Ledger, `teorth/erdosproblems`, `google-deepmind/formal-conjectures`, and `erdosproblems.ai` while preserving bespoke annotations:

```sh
python3 tools/sync_open_problems.py --help
python3 tools/sync_open_problems.py sync --with-teorth --with-formal --with-tracker \
  --out-json data/open_problems.json --out-csv data/open_problems.csv
```

See [`../05-sources-and-databases.md`](../05-sources-and-databases.md) for all 20 public sources, verified API endpoints, and request-pacing etiquette.
