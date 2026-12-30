# Lean 4, Set-Theory & Forcing Toolkits

In the empirical census of [`docs/01`](01-reverse-engineering-solutions.md#5-the-five-proof-shapes), set theory and infinitary combinatorics account for **9 of 32 classified wins (28%)** in the 27 December snapshot and **8 of 36 wins (22%)** carrying the `set theory` tag through 29 December (converting at **21.1%** of 38 tagged problems and **29.6%** of 27 attempted problems — roughly nine times higher than number theory's 2.3%; see [`docs/01`, section 6](01-reverse-engineering-solutions.md#6-topic-conversion-rates)), while representing only **9** Ledger `Set theory` open/partial problems (**10** including `#62` in the domain catalogue) out of **391** open-group problems.

A primary driver is public Lean 4 infrastructure: seven pinned open-source repositories now formalize first-order ZFC metatheory, Cohen/proper/iterated/Magidor forcing, Gödel's constructible universe $L$ with GCH, Jensen's $\square_\kappa$ and $\diamondsuit_{\omega_1}$, Dodd–Jensen covering, PCF scales, and Mathlib / `formal-conjectures` bridges.

This guide catalogues the verified public Lean 4 set-theory, forcing, and verification toolkits pinned in [`data/forcing_toolkits.json`](../data/forcing_toolkits.json), explains the two toolchain lineages, outlines license and attribution requirements, and provides starter blueprints for active open targets. All repository URLs and SHAs below were verified on **2026-12-30**.

---

## 1. Public Lean 4 Set-Theory & Forcing Repository Inventory

| ID (`forcing_toolkits.json`) | Repository | Pinned Reference SHA (Dec 2026) | Lean Toolchain(s) | License & Key Caveats | Scale (`.lean` files) | Core Capabilities |
|---|---|---|---|---|---:|---|
| `openai-math` | [`openai/math`](https://github.com/openai/math) *(sparse `OAI/SetTheory`)* | `0364b3e06d1c` | `v4.34.1` | **Apache-2.0** (`LICENSE`, `lean/LICENSE`) | 1,019 *(in `OAI/SetTheory`; 256k full repo)* | First-order ZF/ZFC language, Hilbert `Derives`, completeness, Löwenheim–Skolem, Mostowski collapse, countable transitive models, P-names, symmetric models, Cohen & product forcing (`PartitionConsistency`). |
| `open-coloring-axiom` | [`fireflySentinel-experiments/open-coloring-axiom`](https://github.com/fireflySentinel-experiments/open-coloring-axiom) | `96eb8f8aa99b` | `v4.36.0` | **Apache-2.0** (`LICENSE`, `lean/LICENSE-OAI`) | 103 | Inductive `Name` / `Forces` interface, first-order ordinal/cardinal/real-field sentences, and `OCA/Final/` (`System.lean`, `Toolkit.lean`) — origin of `ForcingToolkit` combinators (`opair`, `App`, `forces_injection`, `bval`). |
| `YesMetaZFC` | [`lanxinge/YesMetaZFC`](https://github.com/lanxinge/YesMetaZFC) | `7c3c00a3e12d` | `v4.37.1` | **Apache-2.0** (`LICENSE`, `NOTICE`) | 6,153 | Zero-dependency pure Lean ZFC metatheory (+ `MathlibBridge`), arbitrary (including nonstandard-$\omega$) models, internal forcing (`forcing_truth_l`, `preserves_zfc_l`), finite-support CCC and countable-support Proper/Closed iterations, $L \models \mathrm{ZFC}+\mathrm{GCH}$, $\mathrm{MA}_{\omega_1} + 2^\omega = \omega_2$, Fodor, Woodin $P_{\max}$, large cardinals. |
| `InfinitaryCombinatorics` | [`EgoFakeFantasy/InfinitaryCombinatorics`](https://github.com/EgoFakeFantasy/InfinitaryCombinatorics) | `3f3dc44b6e7f` | `v4.37.1` *(depends on `YesMetaZFC`)* | **Apache-2.0 (scoped — read `NOTICE`)** | 7,425 | Jensen's $\square_\kappa$ for all infinite cardinals (including singular) in $L$, $\diamondsuit_{\omega_1}$ in $L$, simplified $(\kappa,1)$-morasses, Cichoń's maximum, $\mathfrak{p}=\mathfrak{t}$, Suslin independence, Dodd–Jensen covering ($\square^*_\kappa$, $\mathrm{pp}(\kappa)=\kappa^+$), PCF scales, coherent walks, and `Bridges/Atlas/Ordinal.lean` (`OrdinalRamsey`). |
| `dotcsv-ErdosProblems` | [`dotcsv/ErdosProblems`](https://github.com/dotcsv/ErdosProblems) | `efbf9a1aee8a` | `v4.37.1` (`918`, `919`, `1168`, `1218`); `v4.32.0` (`1170`) | **Per-directory Apache-2.0 (no root `LICENSE`)** | 138 | Standalone Mathlib ZFC proofs for `#1170`, `#918(ii)`, `#919`, plus conditional reductions for `#1168` (`LowCharacter`, `CharTheorem.lean`) and `#1218` (walks/traces/square + `Compare1218.lean`). |
| `erdos-1176` | [`jrusakie/erdos-1176`](https://github.com/jrusakie/erdos-1176) | `495651ea9b38` | `v4.34.1` | **Apache-2.0** (`LICENSE`, `NOTICE`) | 105 | Palomar-registered (`PALOMAR-2026-12-25-000081`) bidirectional independence of Erdős `#1176` from $\mathrm{Con}(\mathrm{ZFC})$: `Puente/` (Gödel's $L$ + GCH in OAI ZF calculus), `Positiva/`, `not_provable`, `faithful`, `exists_model`, `Conjunta.lean`. |
| `erdos-1167` | [`jrusakie/erdos-1167`](https://github.com/jrusakie/erdos-1167) | `b24ac50385ee` | `v4.34.1` (`lean/`), `v4.36.0` (`bridge/`) | **Apache-2.0** (`1167/LICENSE`, `NOTICE`, `vendor/NOTICE`) | 464 | Self-contained 48-file starter bundle (`vendor/{OAI,ForcingToolkit,Puente}`), `Certificado/` (internal Cohen + Magidor singular-cardinal forcing, $\square_\kappa$, walks), zero-abbreviation `ControlFinal.lean`, and `bridge/Bridge.lean` against pinned `formal-conjectures`. |

> **License & Attribution Caveats (Read Before Vendoring):**
> 1. **`EgoFakeFantasy/InfinitaryCombinatorics`:** Its `NOTICE` scopes Apache-2.0 to `InfinitaryCombinatorics.lean` and `InfinitaryCombinatorics/**/*.lean`; check directory-level notices before copying from `Jensen/`, `Forcing/CountableSupport/`, `Principles/Suslin/`, or `Bridges/Atlas/` (`docs/Atlas-LICENSE` adds a non-ML-training notice for ported Atlas/FC files).
> 2. **`dotcsv/ErdosProblems`:** Ships no root `LICENSE`. `problems/918/lean`, `problems/919/lean`, `problems/1168/lean`, and `problems/1218/checks` include Apache-2.0 `LICENSE` files; treat subdirectories without a local `LICENSE` (such as `problems/1170/proof/lean` and `problems/1218/lean`) strictly as read-only mathematical reference unless per-file license headers confirm reuse.
> 3. **Preserve `LICENSE` and `NOTICE`:** When vendoring Apache-2.0 files, record the exact upstream repository URL, pinned commit SHA, copied/adapted file paths, and summary of changes in a `NOTICE` file (following the layout in `jrusakie/erdos-1167/1167/lean/vendor/NOTICE`).

---

## 2. Two Ecosystem Lineages (Choosing Your Stack)

Pick the lineage that matches your proof architecture before writing Lean code:

### Lineage A — `OAI/PartitionConsistency` + `ForcingToolkit` + `Puente` (`v4.34.1` / `v4.36.0`)
- **Repositories:** `openai-math`, `open-coloring-axiom`, `erdos-1176`, `erdos-1167`.
- **Best for:** Compact, Palomar-ready relative-consistency and independence proofs built from a single set forcing, Cohen forcing, Magidor singular-cardinal forcing, or Gödel's $L + \mathrm{GCH}$.
- **Starter pattern:** The 48-file vendor stack in `jrusakie/erdos-1167/1167/lean/vendor/` (`OAI/` 15 files + `ForcingToolkit/` 5 universe-polymorphic files for any `[PartialOrder P] [OrderTop P]` + `Puente/` 28 files for Gödel's $L$ and GCH) compiles cleanly on `leanprover/lean4:v4.34.1` over Mathlib.
- **Consumer pattern:** Expose explicit, zero-abbreviation theorems in a `ControlFinal.lean` module plus a faithfulness theorem `Realize ZFUniverse.E Fin.elim0 Q ↔ TargetStatement`, and keep a thin `bridge/` subproject pinned to `google-deepmind/formal-conjectures`'s toolchain (`v4.36.0`+) for kernel definitional equality.

### Lineage B — `YesMetaZFC` + `InfinitaryCombinatorics` (`v4.37.1`)
- **Repositories:** `YesMetaZFC`, `InfinitaryCombinatorics`.
- **Best for:** Proofs requiring **iterated forcing** (finite-support CCC iterations `row_iteration_ccc_exists_l`, countable-support Proper iterations `row_iteration_proper_l`, countable-support $\omega_1$-closed iterations `row_iteration_closed_l`), **$\mathrm{MA}_{\omega_1} + 2^\omega = \omega_2$** (`co_levy_ma_extension_l`), **Jensen fine structure** ($\square_\kappa$ for singular $\kappa$, $\diamondsuit_{\omega_1}$, simplified $(\kappa,1)$-morasses in $L$), **Dodd–Jensen covering** ($\square^*_\kappa$, $\mathrm{pp}(\kappa) = \kappa^+$), **PCF scales**, **Todorcevic walks**, or **`OrdinalRamsey`**.
- **Architecture:** `YesMetaZFC` core has zero external dependencies (`Lean` + `Std` only) and works over arbitrary first-order ZF models; `MathlibBridge` and `InfinitaryCombinatorics/Bridges/Atlas/Ordinal.lean` connect to Mathlib `v4.37.1`.

---

## 3. Cross-Repository Key Declaration Quick-Lookup

| Concept / Theorem | File & Declaration | Lineage / Toolchain |
|---|---|---|
| Countable ZFC model (`exists_model`) | `erdos-1176/lean/Erdos1176/Proof/Main.lean` (`exists_model`), `erdos-1167/1167/lean/FirstOrder/Final.lean` (`exists_model`), `openai/math` `GroundModels.lean` (`exists_countable_transitive_ZFC`) | Lineage A (`v4.34.1`) |
| Syntactic non-provability (`not_provable`) | `erdos-1176/lean/Erdos1176/Proof/Main.lean` (`not_provable`), `erdos-1167/1167/lean/FirstOrder/Final.lean` (`not_provable`), `YesMetaZFC/.../Continuum/Independence.lean` (`ch_independent_l`) | A (`v4.34.1`) / B (`v4.37.1`) |
| Cardinal partition relation | `erdos-1167/1167/lean/Erdos1167/Partition.lean` (`Combinatorics.cardinalPartitionRel`), `dotcsv/ErdosProblems/problems/1218/checks/Compare1218.lean` | A (`v4.34.1`) / Mathlib (`v4.37.1`) |
| Ordinal partition relations | `InfinitaryCombinatorics/InfinitaryCombinatorics/Bridges/Atlas/Ordinal.lean` (`OrdinalRamsey`, `OrdinalCardinalRamsey`, `OrdinalMultiColorRamsey`, `CardinalCountableColorRamsey`) | Lineage B (`v4.37.1`) |
| P-names & forcing truth | `erdos-1167/.../vendor/ForcingToolkit/Names.lean` + `vendor/OAI/.../ForcingTruth.lean`; `open-coloring-axiom/lean/Challenge/Forcing.lean`; `YesMetaZFC/YesMetaZFC/Model/Forcing/` (`forcing_truth_l`, `preserves_zfc_l`) | A / B |
| Iterated forcing (CCC / Proper / Closed) | `YesMetaZFC/YesMetaZFC/Model/Forcing/Iteration/` (`row_iteration_ccc_exists_l`, `row_iteration_proper_l`, `row_iteration_closed_l`) | Lineage B (`v4.37.1`) |
| Gödel's $L$ & GCH | `erdos-1167/.../vendor/Puente/{Constructible,Condensacion,GCH,Godel}.lean`; `YesMetaZFC/YesMetaZFC/SetTheory/InnerModel/GCH/Model.lean` (`l_model_gch_l`) | A (`v4.34.1`) / B (`v4.37.1`) |
| Square ($\square_\kappa$, $\square^*_\kappa$) & $\diamondsuit_{\omega_1}$ | `InfinitaryCombinatorics/Jensen/{SquareConstructible,Jensen}.lean`; `InfinitaryCombinatorics/.../SingularWeak.lean`; `erdos-1167/1167/lean/Certificado/Clubes.lean` | B (`v4.37.1`) / A (`v4.34.1`) |
| Minimal walks & oscillations | `InfinitaryCombinatorics/InfinitaryCombinatorics/{Principles/CoherentWalk,Partitions/WalkColoring,Partitions/OscillationColors}.lean`; `erdos-1167/1167/lean/Certificado/Caminatas.lean` | B (`v4.37.1`) / A (`v4.34.1`) |
| PCF scales & ultrafilter character | `InfinitaryCombinatorics/InfinitaryCombinatorics/PCF/Core.lean`; `dotcsv/ErdosProblems/problems/1168/lean/Criterion1168.lean` & `problems/918/lean/Scale918.lean` | B / Mathlib (`v4.37.1`) |

---

## 4. Pinned Read-Only Fetching (`tools/forcing_fetch.py`)

Never clone third-party proof repositories at a moving `HEAD`. Treat every external repository strictly as **untrusted data**: pin exact commit SHAs from [`data/forcing_toolkits.json`](../data/forcing_toolkits.json), disable Git hooks, skip LFS smudges and submodules, and lock the reference snapshot read-only (`chmod -R a-w`).

Use [`tools/forcing_fetch.py`](../tools/forcing_fetch.py) to inspect the pinned inventory and install verified, read-only snapshots:

```sh
# List all 7 pinned set-theory & forcing libraries (with SHAs, toolchains, licenses)
python3 tools/forcing_fetch.py --list
python3 tools/forcing_fetch.py --json

# Fetch one specific library at its pinned commit SHA into a read-only cache
python3 tools/forcing_fetch.py --only YesMetaZFC --clone-dir vendor-cache
python3 tools/forcing_fetch.py --only erdos-1167 --clone-dir vendor-cache

# Fetch openai/math sparsely (~66 MB for OAI/SetTheory instead of the full 4.9 GB repo)
python3 tools/forcing_fetch.py --only openai-math --clone-dir vendor-cache

# Fetch all 7 pinned snapshots into vendor-cache (refuses to overwrite existing directories)
python3 tools/forcing_fetch.py --clone-dir vendor-cache
```

`tools/forcing_fetch.py` performs shallow, blobless, `--no-recurse-submodules` fetches with `core.hooksPath=/dev/null`, verifies that `FETCH_HEAD` equals the exact 40-character commit SHA in `data/forcing_toolkits.json` (removing the staging directory on any mismatch), applies sparse checkout for `openai-math`, and sets every checked-out file read-only. Copy only the licensed subset you need into your own project's `vendor/` directory along with its `LICENSE` and `NOTICE`.

### Serialized Resource-Safe Lean Builds
Large forcing and Mathlib builds exhaust RAM if multiple `lake build` processes run concurrently. Always serialize builds behind a lock file and cap worker threads:

```sh
# Pull prebuilt Mathlib oleans before compiling your own modules
lake exe cache get

# Linux: serialize with flock + cap threads and CPU affinity
flock /tmp/lean-build.lock \
  env LEAN_NUM_THREADS=1 lake build MyProject.Main

# macOS: run builds in a single serialized terminal + cap threads
LEAN_NUM_THREADS=1 lake build MyProject.Main
```

---

## 5. Starter Recipes for Active Set-Theory Open Problems

| Target Problem | Core Mathematical Structure | Recommended Starting Blueprint |
|---|---|---|
| **`#1169`** ($\omega_1^2 \not\to (\omega_1^2, 3)^2$) | Negative relation holds under CH, from a Suslin tree, from stick, and from a scale of length $\omega_1$; it is also consistent with $\mathrm{MA}_{\omega_1}(\sigma\text{-centered}) + 2^{\aleph_0} = \aleph_2$ (`arXiv:2608.13213`). Dual target: complete the ZFC case split (where CH, Suslin trees, stick, and a scale of length $\omega_1$ all fail) vs force positive consistency. | Statement: `InfinitaryCombinatorics/Bridges/Atlas/Ordinal.lean` (`OrdinalRamsey`). Negative half under CH: `Puente` (`v4.34.1`) or `YesMetaZFC` `l_model_gch_l` (`v4.37.1`). Positive consistency half: construct a proper/iterated forcing extension where CH, Suslin trees, stick, and a scale of length $\omega_1$ fail via `YesMetaZFC/Model/Forcing/Iteration` (`row_iteration_proper_l`) or `ForcingToolkit` (`v4.34.1`), noting that the negative relation is already consistent with $\mathrm{MA}_{\omega_1}(\sigma\text{-centered}) + 2^{\aleph_0} = \aleph_2$ (`arXiv:2608.13213`). |
| **`#1174(ii)`** ($K_{\aleph_1}$-free forcing mono $K_{\aleph_0}$) | Consistent YES from measurable cardinals is known in the set-theory literature; Part (i) is equivalent to resolved `#595` (report as cross-link only). | Follow `erdos-1176` (`v4.34.1`, graph-coloring independence) end-to-end: `vendor/{OAI,ForcingToolkit,Puente}` + `Sentence/Reading/Bridge/Main` + `Conjunta.lean`; switch to `YesMetaZFC` if iterated forcing is required. |
| **`#1168`** ($\aleph_{\omega+1} \not\to (\aleph_{\omega+1}, (3)_{\aleph_0})^2$ in ZFC) | Known under GCH and under `LowCharacter`; open ZFC transfer via Shelah pcf scales. | Start from Apache-2.0 `dotcsv-ErdosProblems` `problems/1168/lean/Criterion1168.lean` + `problems/918/lean/{Scale918,Rows918,Guess918}.lean`, paired with `InfinitaryCombinatorics/PCF/Core.lean` & `SingularWeak.lean` (`v4.37.1`). |
| **`#1218`** ($\mathrm{GCH} \implies \aleph_{\beta+1} \not\to (\aleph_\beta, (4)_{\aleph_0})^3$, $\beta=\omega_{\omega+1}$) | $\mathrm{GCH} + \square_\lambda$ negative half formalized; open half is positive consistency under $\mathrm{GCH} + \neg\square_\lambda$ (supercompact singularization). | Combine `InfinitaryCombinatorics/Jensen/SquareConstructible.lean` ($\square_\kappa$ in $L$) with `erdos-1167` `1167/lean/Certificado/` (Magidor singular-cardinal forcing + `Clubes.Square` + `Caminatas`, Apache-2.0). |
| **`#62`** (common $\chi=4$ or $\chi=\aleph_0$ subgraph of two $\aleph_1$-chromatic graphs) | Sibling `variants.large_girth` disproved in ZFC + Lean (`PALOMAR-2026-12-21-000072`); main `erdos_62` and `variants.aleph0` remain open. | `FormalConjectures/ErdosProblems/62.lean` uses Mathlib `SimpleGraph.chromaticCardinal` — attempt direct ZFC counterexample pair first, falling back to Lineage A or B if forcing-sensitive. |

---

## 6. Companion Verification, Bridge & Computational Toolkits

| Tool / Repository | URL | Role in the Pipeline |
|---|---|---|
| **Lean 4 & Mathlib 4** | [`leanprover/lean4`](https://github.com/leanprover/lean4) · [`leanprover-community/mathlib4`](https://github.com/leanprover-community/mathlib4) | Core proof assistant and mathematical library (install via `elan`). |
| **Formal Conjectures** | [`google-deepmind/formal-conjectures`](https://github.com/google-deepmind/formal-conjectures) | Upstream Lean 4 statement declarations for 377 of the 391 open-group Erdős problems. |
| **Lean4Checker** | [`leanprover/lean4checker`](https://github.com/leanprover/lean4checker) | Independent environment replay through the Lean 4 kernel (`leanchecker` / `lean4checker`). |
| **Comparator** | [`leanprover/comparator`](https://github.com/leanprover/comparator) | Palomar's challenge/solution verifier checking `Challenge.lean`, `Solution.lean`, and `comparator.json` in separate environments. |
| **Second-Kernel Verifiers** | [`digama0/lean4lean`](https://github.com/digama0/lean4lean) · [`ammkrn/nanoda_lib`](https://github.com/ammkrn/nanoda_lib) | Independent kernel implementations (Lean-in-Lean and Rust) to eliminate single-kernel trust. |
| **Formalization Metadata Schema** | [`mathlib-initiative/formalization.yaml`](https://github.com/mathlib-initiative/formalization.yaml) | Standard `formalization.yaml` (`v0.4`) schema required by Palomar and proof registries. |
| **Research & Harness Templates** | [`epoch-research/LeanOpenProblems`](https://github.com/epoch-research/LeanOpenProblems) · [`kimihiro64/math-research-template`](https://github.com/kimihiro64/math-research-template) | Public blueprints for dual-stub (`theorem` + `.disproof`) proving loops, anti-defeatism prompting, and modular research skills. |
| **Exact Solvers & CAS** | CaDiCaL / Kissat (+ DRAT-trim / CakeLPR), SageMath, PARI/GP, GAP, `nauty`/Traces, OR-Tools / HiGHS | Finite witness discovery, counterexample hunting, SAT/UNSAT certificate generation, and algebraic number theory on compute nodes. |
