# Verification, Adversarial Auditing & Publishing Guide

A Lean file that compiles without errors — or a Python script that prints `PASS` — is not a publishable mathematical result. Public proof registries and community referees routinely reject submissions for four avoidable failures: **statement drift** (proving a subtly weaker or vacuous proposition), **axiom or metaprogramming shortcuts** (`native_decide`, custom axioms, compiler flags), **unreproducible computational gaps** (checkpoints without regenerating certificates), and **missed prior work** (duplicating an existing `openai/math`, Palomar, or arXiv theorem).

This guide defines the **seven-gate verification ladder (`G1`–`G7`)** and release checklist required before claiming or submitting any result.

---

## 1. Three Independent Evidence Axes

Never collapse verification into a single label like "solved" or "verified." Record every claim along **three separate axes**:

| Axis | Allowed Values | What It Measures |
|---|---|---|
| **`checked_by`** | `lean`, `computer-assisted-independent`, `computer-assisted-shared-tcb`, `claimed-ai-reviewed`, `claimed` | How the derivation itself was mechanically or critically verified. |
| **`settles`** | `upstream-kernel-checked`, `upstream-text-checked`, `upstream-range`, `named-special-case`, `own-formulation` | How tightly the proved proposition matches the canonical open problem (and its pinned `FormalConjectures` declaration). |
| **`novelty`** | `original-unclaimed`, `first-formalization`, `independent-confirmation`, `known-proof-formalization`, `not-new` | Relationship to prior literature and public claims as of a dated 20-source prior-work search (never an absolute priority guarantee). |

State explicitly what is **not** claimed alongside what is proved (for example, *"Settles `Erdos1174.erdos_1174.parts.ii` only; `parts.i` is a cross-link to `#595`"* or *"Proves relative consistency from $\mathrm{Con}(\mathrm{ZFC})$; unconditional ZFC provability remains open"*).

---

## 2. Gate Summary (`G1`–`G7`)

| Gate | Name | Command / Artifact | Pass Condition |
|---|---|---|---|
| **G1** | 20-source prior work | `tools/prior_work.py --problem N --skip-problem-page --out-json research/N/prior_work.json --out-md research/N/prior_work.md` (plus human paced check of `erdosproblems.com/N`) | All 20 sources checked today (`status: ok`); no full claim on the exact target part. |
| **G2** | Statement check | `prompts/statement-check.md`, `Witnesses.lean`, dual-stub copy | Independent back-translation agrees with canonical problem; positive and negative non-vacuity witnesses compile; zero trivial exploits. |
| **G3** | Check-first & falsification | `prompts/counterexample-hunt.md` | Small cases, boundary inputs, and counterexample searches run with exact arithmetic before generalizing. |
| **G4** | Gate-0 deterministic verifier packet | `tools/packet_gate.py run --verify-self-tests` + `check --require-doc --require-self-tests` | `RESULT: PASS`; `--self-test-fault` exits `10` (`VIOLATION:`) and `--self-test-control` exits `0` (`CONTROL_OK`); `packet_gate.py` refuses any `--self-test*` argument as a real receipt. |
| **G5** | Architecture freeze & cross-family review | `prompts/blind-referee.md` (in-loop) · `prompts/hostile-verifier.md` (pre-release) | Cross-family architecture review clears before multi-seat Lean; release requires one in-loop `blind-referee` `no-objection` pass plus one pre-release `hostile-verifier` `VERIFIED` pass (two independent clean cross-family reviews on the same frozen commit) with matching `stdout_sha256` receipts. |
| **G6** | Lean 4 kernel & out-of-band `.olean` audit | `tools/lean_gate.py` + `scripts/GateAudit.lean` + `verify.sh` | `RESULT: PASS`; `leanchecker` passes; out-of-band `.olean` audit (`loadExts := false`) allows only `{propext, Classical.choice, Quot.sound}`; kernel bridge (`--bridge-target`, `--bridge-refutes`, or `--answer`) + one-sided mutation control pass. |
| **G7** | Release hygiene & release-day recheck | `tools/release_check.py --repo .` + `tools/prior_work.py ... --diff-baseline ...` | `RESULT: PASS` (zero private leaks, zero `sorry` in any `.lean` file); fresh release-day 20-source recheck shows zero unresolved conflicts; a human reviews and submits. |

---

## 3. Gate G4 — Deterministic Computational & Witness Verification (Gate 0)

Whenever any part of a proof or counterexample relies on finite computation (SAT/UNSAT certificates, exhaustive searches, algebraic witness checks, or checkpoint ladders):

1. **Exact arithmetic only:** Use arbitrary-precision integers, exact rationals (`fractions.Fraction`, GMP/FLINT), or exact algebraic fields ($\mathbb{Q}(\sqrt{d})$, cyclotomic rings). Never certify an inequality, collinearity, or distance claim with IEEE-754 floats unless wrapped in rigorous outward-rounded interval arithmetic.
2. **Never use Python `assert` for checks:** `python3 -O` strips `assert` silently. Use explicit `if not cond:` checks that print `VIOLATION: <reason>` and exit with a dedicated nonzero status (for example `sys.exit(10)`).
3. **Explicit self-test controls (`--self-test-control` and `--self-test-fault`):** Every verifier script must expose both modes:
   - `--self-test-control`: validates a known passing control and exits `0` printing `CONTROL_OK`;
   - `--self-test-fault`: mutates one witness/step deliberately and exits `10` printing `VIOLATION: <reason>`.
   `tools/packet_gate.py` explicitly refuses to issue a real receipt if any `--self-test*` argument is passed to `packet_gate.py run`. Run both self-tests separately, then seal the real verification run:
   ```sh
   python3 packet/verify.py --self-test-control
   python3 packet/verify.py --self-test-fault   # must exit 10 and print VIOLATION:
   python3 tools/packet_gate.py run --script packet/verify.py --verify-self-tests --out packet/gate0_receipt.json --timeout 10 --mem 2G
   python3 tools/packet_gate.py check --packet-dir packet --require-doc --require-self-tests
   ```
4. **Independent-language replayer:** For non-trivial finite claims, check the output certificate with a second, independently written program in another language (for example, C++/Rust generator checked by pure Python or Lean `decide`; SAT solver checked by `drat-trim` or `cake_lpr`).
5. **Reproducible receipts & sharded ladders:** Record exact commands, parameters, SHA-256 digests (`stdout_sha256`), and compute budgets. For multi-hour computations, publish sharded CI regeneration workflows with per-segment SHA-256 chains so a referee can replay the full ladder or spot-check any segment in seconds.

---

## 4. Gate G6 — Lean 4 Kernel Gate, Out-of-Band Audit & Multi-Kernel Replay

Every Lean 4 proof must pass **all five** mechanical checks before pre-release review:

### Step 4.1 Clean Build at Pinned Toolchain & Dependencies
Commit `lean-toolchain` and `lake-manifest.json` (with exact Git SHAs for Mathlib and any upstream statement dependency) and build cleanly with serialized thread limits:
```sh
lake exe cache get
LEAN_NUM_THREADS=1 lake build Solution Witnesses UpstreamCheck
```

### Step 4.2 Code-Only Source Scan (Banned & Flagged Constructs)
Scan all local Lean code (including `UpstreamCheck.lean` and `lakefile.toml` / `lakefile.lean`, stripping Lean comments and strings so prose comments do not false-positive, while stripping Guillemet quotes `«...»` on identifiers so obfuscated names cannot evade the scan):
- **Strictly banned (automatic fail):** `sorry`, `sorryAx`, `admit`, `native_decide`, `decide +native`, `ofReduceBool`, `unsafe`, `implemented_by`, `trustCompiler`, `axiom`, `opaque`, `extern`, `initialize`, `builtin_initialize`, `debug.skipKernelTC`, `debug.byAsSorry`.
- **Flagged for mandatory human inspection:** custom `elab`, `macro`, `syntax`, `run_cmd`, `run_meta`, `simproc`, `addDecl`, `setEnv`, `unsafeCast`, `#eval`, `#exit`, or suspicious `leanOptions`/`moreLeanArgs` in `lakefile.*`.

### Step 4.3 Fresh Kernel Replay (`leanchecker` / `lean4checker`)
Replay every built local `.olean` module — including `Solution`, `Witnesses`, and `UpstreamCheck` — through Lean's standalone kernel checker (keep `Challenge` separate when it shares declaration names with `Solution`, verifying the `Challenge`/`Solution` pair through `leanprover/comparator`):
```sh
lake env leanchecker Solution Witnesses UpstreamCheck
```

### Step 4.4 Out-of-Band Transitive Axiom & Bridge Audit
Never trust `#print axioms` inside an author-controlled environment where custom macros, elaborators, or `initialize` blocks execute. Load the compiled `.olean` modules **strictly as data** (`importModules ... (loadExts := false)`) from a clean toolchain process with `env -u LEAN_PATH` (implemented in [`templates/result-repo/scripts/GateAudit.lean`](../templates/result-repo/scripts/GateAudit.lean) and invoked by `tools/lean_gate.py`):
- Walks the full transitive constant graph of every target theorem's **type and proof term**.
- **Permitted axioms ONLY:** `propext`, `Classical.choice`, `Quot.sound`.
- Exits nonzero on any disallowed axiom, missing theorem, failed `Kernel.isDefEq` bridge, local target impersonation, or missing `--uses` dependency.

```sh
# Standard positive proof bridge (using FormalConjectures.ErdosProblems.«1169»)
python3 tools/lean_gate.py --root . --module Solution --theorem Erdos1169Proof.erdos_1169 \
  --bridge UpstreamCheck:Erdos1169Proof.UpstreamCheck.matches_upstream \
  --bridge-target Erdos1169.erdos_1169

# Disproof bridge: add --bridge-refutes
# Legacy bare `answer(sorry)` upstream slots: add --answer <ANSWER_CONST>
```

> **Named `def ...answer` declarations vs bare `answer(sorry)` slots:** `GateAudit.lean` (`--answer`) substitutes a single bare `answer(sorry)` / `sorry` placeholder inside the upstream theorem's type. Upstream files that instead expose a separate named `def erdos_<N>.answer : ... := sorry` (for example `#188`, `#404`, and `#629`) are **not** handled by `--answer`; verify those via an explicit upstream bridge proving definitional equality (`rfl` or an explicit equivalence lemma) against the instantiated proposition, plus a one-sided mutation control.

> **Scope distinction:** `tools/lean_gate.py` audits compiled modules and bridge fidelity in a working tree. Before public release or Palomar submission, run full clean-checkout verification (`templates/result-repo/verify.sh` on a fresh clone with pinned `lake-manifest.json` + `leanprover/comparator` on `Challenge.lean` vs `Solution.lean`).

### Step 4.5 Second-Kernel Verification (Recommended for Major Claims)
Replay the exported environment through a second kernel written in a different codebase:
- [`digama0/lean4lean`](https://github.com/digama0/lean4lean) (Lean-in-Lean verified kernel)
- [`ammkrn/nanoda_lib`](https://github.com/ammkrn/nanoda_lib) (independent Rust typechecker for Lean 4)

---

## 5. Statement Fidelity & Mandatory One-Sided Mutation Control

The most frequent failure in AI-assisted formalization is proving a different theorem from the open problem — swapped quantifiers, off-by-one endpoints, vacuous hypotheses, or silently weakened definitions.

### Kernel-Checked Upstream Bridge (`UpstreamCheck.lean`)
Do not verify statement fidelity by eyeballing two snippets of Lean text. Write a dedicated `sorry`-free bridge module (`UpstreamCheck.lean`, see [`templates/result-repo/UpstreamCheck.lean`](../templates/result-repo/UpstreamCheck.lean)) importing both the pinned `FormalConjectures.ErdosProblems.«1169»` (replacing `1169` with your target) and `Solution`:

```lean
import FormalConjectures.ErdosProblems.«1169»
import Solution

-- Positive proof:
theorem matches_upstream : type_of% @Erdos1169.erdos_1169 :=
  Erdos1169Proof.erdos_1169

-- Disproof:
theorem refutes_upstream : ¬ type_of% @Erdos1169.erdos_1169 :=
  Erdos1169Proof.erdos_1169_disproof
```

When audited out-of-band by `GateAudit.lean` / `tools/lean_gate.py`:
1. The kernel checks definitional equality (`Kernel.isDefEq`) between the bridge theorem's type and the upstream theorem's type (its negation for `--bridge-refutes`, or the instantiated proposition for `--answer` targets).
2. The target declaration must be a non-local upstream `theorem` (never a `def`, never declared in your own local modules).
3. The `--uses` check verifies that the bridge proof transitively reaches your claimed main theorem.

### One-Sided Mutation Control (Mandatory)
A passing bridge can still be vacuous if a helper collapses to `True`. Always run a disposable mutation control:
1. Copy the bridge directory to a temporary location.
2. Mutate **one** meaningful bound, quantifier, sign, or endpoint on the **upstream/FC side only** (confirming it parses cleanly — a syntax error tests nothing).
3. Run the bridge check: original passes -> mutant fails at the intended type check -> restored original passes.
4. Record the mutation diff and compiler diagnostic in the referee report.

### Mathematical Statement Check (Gate G2)
A kernel bridge guarantees your Lean theorem equals the `FormalConjectures` declaration — not that `FormalConjectures` faithfully translated Erdős's original question. Always inspect [`BoltonBailey/formal-conjectures-ai-review`](https://github.com/BoltonBailey/formal-conjectures-ai-review), the canonical wording on `erdosproblems.com/<N>`, and positive/negative small-case witnesses in `Witnesses.lean`.

---

## 6. Gate G5 — Cross-Family Blind & Hostile Refereeing

Two distinct review prompts serve two stages of the loop:
- **In-loop blind review ([`prompts/blind-referee.md`](../prompts/blind-referee.md)):** Run by a different model family on frozen intermediate packets or proof architecture before multi-seat Lean starts. Returns `no-objection` or `objection` (logged directly to `research/attempts.tsv`).
- **Pre-release hostile audit ([`prompts/hostile-verifier.md`](../prompts/hostile-verifier.md)):** Run once after Gates G4 and G6 pass and the in-loop `blind-referee` returns `no-objection`, by an independent seat from a different model family than the author (blind to the in-loop reviews) — giving two independent clean cross-family reviews on the same frozen commit. Returns one of `VERIFIED`, `PARTIAL`, `UNVERIFIED`, or `REFUTED` in a mandatory 5-section format:
  1. **The claim** (quantifiers, scope, part/variant, polarity, relative vs unconditional distinction)
  2. **What we checked** (pivotal step, clean rebuild, `rfl` / `type_of%` bridge, mutation control, out-of-band axioms, compute re-execution + `stdout_sha256` match)
  3. **Not checked** (unread dependencies, untested ranges, numbered blocking `GAP 1`, `GAP 2`, ... with minimal repairs)
  4. **Context & originality** (consulted only after Sections 1–3; all 20 sources, `NOORIG` checks)
  5. **Verdict:** `VERIFIED` | `PARTIAL` | `UNVERIFIED` | `REFUTED`

Never pass author verdicts, chat logs, or prior review verdicts into a blind referee context. If an external tracker later returns `PARTIAL` or `UNVERIFIED`, convert its "Not checked" list line-by-line into `GAP` entries on `research/<N>/BLACKBOARD.md` and run a focused repair round within 24 hours.

---

## 7. Gate G7 — Release-Day Recheck, Hygiene & Packaging

### Release-Day Prior-Work Recheck
On the exact day of release, run a fresh 20-source search and diff against the baseline (agents pass `--skip-problem-page`, and a human operator completes the paced `erdosproblems.com/<N>` reference check before closing G7):
```sh
python3 tools/prior_work.py --problem <N> --skip-problem-page --title "<keywords>" \
  --out-json research/<N>/prior_work_release.json \
  --out-md research/<N>/prior_work_release.md \
  --diff-baseline research/<N>/prior_work.json
```
Resolve every newly surfaced hit or `error` row before making any priority wording. Also run `python3 tools/release_check.py --repo .` and confirm `RESULT: PASS` (zero private paths, emails, hostnames, or `sorry` in any `.lean` file).

### Clean Result Repository Structure (`templates/result-repo/`)
Package the frozen proof from [`templates/result-repo/`](../templates/result-repo/):
- `README.md` — exact scope, evidence table (`checked_by` / `settles` / `novelty`), what is *not* claimed, AI involvement, verification command.
- `lean-toolchain` and `lakefile.toml` — pinned Lean 4 version and dependencies (with `lake-manifest.json` generated at build time).
- `Challenge.lean.tmpl` (materialized to `Challenge.lean` for Comparator), `Solution.lean`, `Witnesses.lean`, and `sorry`-free `UpstreamCheck.lean`.
- `verify.sh` and `scripts/GateAudit.lean` — single-command clean build, code-only source scan, `leanchecker` replay, and out-of-band `.olean` axiom + bridge audit.
- `.github/workflows/ci.yml` — public GitHub Actions workflow running `./verify.sh` on every push.
- `formalization.yaml` (`v0.4`), `comparator.json`, `CITATION.cff`, `LICENSE`, and `NOTICE` (upstream URLs, pinned commit SHAs, licenses, and modifications).

### Human-Gated Publishing Checklist
Agents prepare drafts, bundles, and verification receipts; **a human reviews and submits** to external venues:
1. Push the clean result repository and confirm public GitHub Actions CI passes green on the tagged release commit.
2. Submit the pinned GitHub commit SHA (with `Challenge.lean`, `Solution.lean`, `comparator.json`, and `formalization.yaml`) to **[Palomar Registry](https://palomar-registry.org/)** (per [`palomar-registry.org/llms.txt`](https://palomar-registry.org/llms.txt)).
3. Open a pull request adding the `formal_proof` reference to [`google-deepmind/formal-conjectures`](https://github.com/google-deepmind/formal-conjectures) if the proof settles a tracked declaration.
4. Submit to community trackers such as [`erdosproblemaday.com`](https://erdosproblemaday.com/guide) or [`erdosproblems.ai`](https://erdosproblems.ai/) with transparent AI-involvement disclosure and exact scope boundaries. Do **not** attempt to post claims on `erdosproblems.com/<N>` problem pages (frozen since 6 Oct 2026).
