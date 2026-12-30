# <Title: What Is Proved, in Plain Words> (Erdős Problem `#<N>`)

**Version `<X.Y.Z>`. Status:** `<List exact mechanical checks passed (clean build, leanchecker, out-of-band GateAudit.lean, kernel bridge + one-sided mutation control, comparator, second kernel) and independent reviews completed (model families; state "no human review" if none).>`

`<One concise paragraph stating the exact theorem proved in plain mathematical English. Follow with one explicit sentence stating what is NOT proved (for example, "Remaining parts stay open; this repository proves only parts.ii." or "This proves relative consistency from Con(ZFC); unconditional ZFC provability remains open.").>`

## The Problem

`<Restate Erdős Problem #<N> accurately, linking to https://www.erdosproblems.com/<N>, https://erdosledger.com/problems/<N>, and the pinned upstream Formal Conjectures file FormalConjectures/ErdosProblems/<N>.lean at commit <SHA>.>`

## The Theorem

> **Theorem.** `<Mathematical statement in words, matching every quantifier and domain.>`

```lean
theorem erdos_1169 : TargetProp := ...
```

- **Statement fidelity:** `<kernel-checked via UpstreamCheck.lean against Erdos1169.erdos_1169 (FormalConjectures.ErdosProblems.«1169» at <SHA>) with passing one-sided mutation control | text-checked by <family> on <YYYY-MM-DD> | own formulation>`
- **Non-vacuity:** `<Summarize positive and negative small-case witnesses verified in Witnesses.lean.>`

## Evidence Table

| Part / Scope | `checked_by` | `settles` | `novelty` (as of `<YYYY-MM-DD>`) |
|---|---|---|---|
| `<theorem or finite range>` | `<lean \| computer-assisted-independent \| computer-assisted-shared-tcb \| claimed-ai-reviewed \| claimed>` | `<upstream-kernel-checked \| upstream-text-checked \| upstream-range \| named-special-case \| own-formulation>` | `<original-unclaimed \| first-formalization \| independent-confirmation \| known-proof-formalization \| not-new>` |

*(Evidence axes are defined in [`docs/07-verification-and-publishing.md`](../../docs/07-verification-and-publishing.md). For any computer-assisted component, list the exact trusted computing base: generator, compiler, solver, proof checker, and verification receipts.)*

## What Is Not Claimed

- `<Other parts, variants, or unbounded cases that remain open.>`
- `<Any step that is a paper argument only or depends on an external cited result.>`

## Prior Work

Searched fresh on `<YYYY-MM-DD>` across all 20 sources in `data/sources.json` (saved record: `research/<N>/prior_work_release.json`). A finite automated search is never a complete guarantee of mathematical priority.

- `<Citation / Palomar ID / URL>`: `<What it proves in its own words and how this repository differs.>`

## Repository Layout & How to Verify Locally

This template includes pinned skeleton files: [`lean-toolchain`](lean-toolchain), [`lakefile.toml`](lakefile.toml), [`Solution.lean`](Solution.lean), [`Witnesses.lean`](Witnesses.lean), `sorry`-free [`UpstreamCheck.lean`](UpstreamCheck.lean), [`Challenge.lean.tmpl`](Challenge.lean.tmpl) (materialize to `Challenge.lean` when running `leanprover/comparator`), [`verify.sh`](verify.sh), [`scripts/GateAudit.lean`](scripts/GateAudit.lean), [`.github/workflows/ci.yml`](.github/workflows/ci.yml), [`comparator.json`](comparator.json), [`formalization.yaml`](formalization.yaml), [`CITATION.cff`](CITATION.cff), and [`NOTICE`](NOTICE).

```sh
./verify.sh
```

`verify.sh` fetches Mathlib build caches (if present), verifies every required module exists, runs a serialized `LEAN_NUM_THREADS=1 lake build`, runs a code-only source scan (comments/strings blanked, Guillemets stripped) over all local modules including `UpstreamCheck.lean`, replays every built `.olean` through `leanchecker`, and runs `scripts/GateAudit.lean` out-of-band (`importModules ... (loadExts := false)` with `env -u LEAN_PATH`, auditing transitive axioms against `{propext, Classical.choice, Quot.sound}`, verifying `Kernel.isDefEq` on `UpstreamCheck.lean`, and confirming `--uses` reaches `Erdos1169Proof.erdos_1169`). To verify `Challenge.lean` against `Solution.lean` for Palomar Registry, materialize `Challenge.lean.tmpl` to `Challenge.lean` and run `leanprover/comparator` with `comparator.json` (Comparator checks the two modules in separate environments).

Because `verify.sh` lives inside the repository it checks, an independent auditor should run their own copy of `GateAudit.lean` or `leanprover/comparator` on a clean clone.

- **Lean toolchain:** `<leanprover/lean4:v4.36.0>`
- **Mathlib commit:** `<SHA>`
- **Formal Conjectures commit:** `<SHA>`

## AI Involvement

`<State transparently which model families and CLIs (Codex CLI, Claude Code, Antigravity CLI) contributed to proof search, Lean formalization, compute scripts, and blind/hostile refereeing, and what parts (if any) were checked by humans.>`

## Citation & License

- See [`CITATION.cff`](CITATION.cff) for citation metadata.
- See [`formalization.yaml`](formalization.yaml) and [`comparator.json`](comparator.json) for Palomar Registry / Comparator configuration.
- Licensed under `<SPDX license, e.g., Apache-2.0>`; upstream attributions and vendored commit SHAs are documented in [`NOTICE`](NOTICE).
