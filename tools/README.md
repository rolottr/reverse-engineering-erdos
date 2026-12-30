# Research tools

Run from the repository root with Python 3.10 or later. Offline checks use only the standard library. The separate Lean integration suite needs an installed Lean toolchain, Lake and `leanchecker`.

```sh
make test
make check-hygiene
python3 tools/prior_work.py --problem 7 --offline-fixtures
python3 tools/sync_open_problems.py query --tier A --formalized yes
python3 tools/forcing_fetch.py
```

All commands support `--help`. Exit 0 means the requested check completed, 1 indicates failure or incomplete coverage and 2 indicates incorrect usage. Keep research outputs out of the public distribution. Substitute the chosen number for 7 in examples.

Use [the skill protocol](../skills/README.md) for the gate sequence and blackboard grammar. Each problem has a `research/<N>/` workspace with `prior_work.json`, `prior_work.md`, `BLACKBOARD.md`, `LEMMA_MAP.md`, `positive/`, `negative/` and `reviews/`. All targets share `research/attempts.tsv`.

## G1 and G7 · Check prior work

```sh
python3 tools/prior_work.py --problem 7 --title "odd covering systems" --skip-problem-page \
  --out-json research/7/prior_work.json --out-md research/7/prior_work.md

python3 tools/prior_work.py --problem 7 --title "odd covering systems" --skip-problem-page \
  --diff-baseline research/7/prior_work.json --out-json research/7/prior_work_release.json \
  --out-md research/7/prior_work_release.md
```

The [source manifest](../data/sources.json) defines the 20 checks. Each live run fetches fresh data, records UTC timestamps and keeps partial results if a source fails. `--refresh` explicitly requests live mode. `--save` and `--out` are aliases for `--out-json` and `--out-md`. Supply extra sequence IDs with `--oeis A000001,A000002`.

**Unattended agents must pass `--skip-problem-page`** on initial and release-day searches. The skipped row stays unchecked and yields exit 1 even if all other sources succeed. Before closing G1, a human must check the reference statement at `erdosproblems.com/<N>`, leaving at least three seconds between requests. Keep the URL, UTC date and statement comparison alongside the report. Resolve any other incomplete rows separately.

On 6 October 2026 the problem site [froze problem comments and removed status badges](https://www.erdosproblems.com/forum/thread/blog:9). Its [access rules](https://www.erdosproblems.com/robots.txt) block named AI crawlers and allow paced human reference lookups. Without the flag the tool requests one problem page. “Status not shown” supplies no evidence about openness. Do not infer priority from a missing result.

Set `GH_TOKEN` or `GITHUB_TOKEN` privately for GitHub code search. Without a token the first API call emits a warning. A GitHub CLI login alone does not populate these environment variables. The client sends the token only to the GitHub API. Within one process it spaces requests to each host by at least one second, three seconds for the problem site and arXiv, and 6.1 seconds between GitHub code searches. Serialize separate runs. Use `--timeout` for the per-request timeout. Transient errors including HTTP 429 receive one retry with `Retry-After` or a five-second fallback. Cooldowns over 60 seconds leave the source unchecked for later review.

The two formal-conjecture repositories are checked through paginated open PRs and indexed issues. The AI-review search also reads the default branch audit directory. File inspection targets likely batch changes, up to 60 candidates per repository. Lists stop at 50 pages, indexed GitHub searches at ten. A heuristic can miss an unlabelled change. Read the upstream declaration and adjudicate each possible match yourself. The registry uses one accent-folded query, up to 250 cursor pages and one restart after a stale cursor. Daily reports are probed directly when absent from the problem page.

On release day save a **separate** report. `--diff-baseline` compares hits by source, title and URL, prints `NEW HITS` or `NO NEW HITS` and includes `new_hits` in JSON. Changes to a title count as new evidence. Inspect missing or failed sources separately. A difference alone does not change the process exit code. Baselines must cover the same problem, source IDs and live or fixture mode.

`--offline-fixtures` replays [synthetic responses](../tests/fixtures/prior_work.json) through the same parsers. An optional file replaces the fixture. Keys are source IDs, values are arrays of replies in request order, and `{n}` expands to the chosen number. Use strings for text, objects or arrays for JSON and `null` for an optional missing page. Fixture reports have no live timestamps and cannot support release claims.

## Refresh or filter the catalogue

```sh
python3 tools/sync_open_problems.py sync --dry-run
python3 tools/sync_open_problems.py sync --with-teorth --with-formal --with-tracker
python3 tools/sync_open_problems.py query --domain "set theory" --tier A --format md
python3 tools/sync_open_problems.py query --prize-min 100 --formalized no --search graph --json
```

`sync` refreshes the Ledger open group including partial problems. The optional switches refresh community metadata, formal statement availability and tracker status respectively. The join preserves editorial summaries, difficulty, strategies, alerts and the fields `target_clause`, `claim_state`, `domain_prior` and `problem_lever`. Each refresh rebuilds `scope_note` from the Ledger response and `claim_state_summary` from the retained annotations. New records start unrated and count as `unreviewed` until a claim state is assigned. Submission counts, editorial text and Markdown pages require separate review.

The report separates confirmed closures from unconfirmed departures and flags new tracker claims. `changed_statements` compares normalized Ledger text or its SHA-256 digest. The first refresh of a paraphrased catalogue can lack a raw baseline. If the Ledger revision changed or is unknown, these IDs appear in `unverified_statements`. Future refreshes use the stored `ledger_statement_sha256`. Review `potentially_stale_annotations` before using the refreshed catalogue.

Use `--data` to select the starting JSON file. By default the command updates it and its matching CSV. Use `--out-json` and `--out-csv` for a separate pair. Use `--ledger-file FILE` without enrichment flags for offline replay. A claim alone never removes a problem. Empty, inconsistent or incomplete feeds stop the update.

`query` works offline. Filters combine, tier letters match full labels, domain and search ignore case, and the threshold uses the catalogue’s approximate USD value. Unknown formalization status matches neither yes nor no.

## G2–G5 · Check the statement and verify a Gate-0 packet

At G2 back-translate the pinned statement, check witnesses and separate the two proof directions. At G3 test boundary cases and hunt for counterexamples. Review the verifier before executing it. Put the entry script, inputs and manuscript in a dedicated directory. Keep generated files elsewhere.

```sh
python3 tools/packet_gate.py run --script research/7/packet/verify.py \
  --verify-self-tests --timeout 10 --mem 2G
python3 tools/packet_gate.py check --packet-dir research/7/packet --require-doc --require-self-tests
```

At G4, `--verify-self-tests` first invokes `--self-test-control` expecting exit 0 with a line starting with the word `CONTROL_OK`, then `--self-test-fault` expecting exit 10 with a line beginning `VIOLATION:`. Both runs must leave inputs unchanged. Their transcripts and digests are recorded separately from the real run. `--require-self-tests` rejects missing controls. A script without the two modes can run without these flags for development only.

Pass real verifier arguments after `--`. The runner rejects every argument beginning with `--self-test` and rejects a control marker in normal output. Each run uses a fresh Python process without site packages, fixed hash seed, UTC, the script directory as working directory and a minimal environment. Verification requires exit zero and nonempty UTF-8 output without failure markers.

The default `gate0_receipt.json` binds the script, packet files and combined output transcript by SHA-256. The receipt, Git metadata and Python caches are excluded. Symlinks and changed inputs invalidate the packet. Use `--out` on run and `--receipt` on check for a custom receipt. Each invocation has a ten-second default budget. Use `--max-wall-sec` to adjust the acceptable duration during checking.

Execution requires POSIX. Limits cover wall time, process CPU time, a 1 MiB output file and process address space where supported. macOS records a null memory limit. A receipt can be forged. Replay the verifier independently on the frozen inputs and compare `stdout_sha256`. At G5 freeze the architecture and complete cross-family review before multi-seat Lean.

## G6 · Lean 4 kernel and statement audit

Use a trusted Lake project and toolchain with `leanchecker`. Inspect build scripts, toolchain and dependency revisions before running project code.

```sh
python3 tools/lean_gate.py --root research/7/positive --module Proof.Main --theorem Proof.result \
  --bridge Proof.Bridge:Proof.matches --bridge-target Erdos7.erdos_7
```

The bridge should import the pinned upstream module, here `FormalConjectures.ErdosProblems.«7»`. Check the actual declaration and variant first. Use `--bridge-refutes` for its exact negation. Supply `--src-dir src` for a different local source tree. Repeat `--module` or `--theorem` for multiple targets. Names must be simple qualified identifiers. `--timeout` applies per command.

The gate scans named modules and resolvable local imports for proof holes, native shortcuts and metaprogramming. It builds with Lake and runs `leanchecker` before invoking [GateAudit.lean](GateAudit.lean) in a separate toolchain process with `LEAN_PATH` unset. The auditor imports compiled modules with `loadExts := false`, traverses declaration types and bodies and allows only `propext`, `Classical.choice` and `Quot.sound`. The bridge must transitively use every requested theorem. The kernel compares its type with a theorem outside the scanned modules. Without a bridge, statement fidelity remains unchecked.

For [legacy answer slots](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjecturesUtil/Deprecated/Answer.lean), add `--answer True`, `--answer False` or a named closed monomorphic constant such as `--answer Proof.value`. Use `--answer Proof:Proof.value` to include module `Proof` explicitly in the local scan and build. The auditor replaces one marked placeholder in the upstream type, or a single unmarked placeholder on older pins. Check manually that this slot represents the intended answer. The kernel type-checks the instantiated statement, audits its dependencies and compares it to the bridge. The proof must use the concrete proposition directly and never import the upstream placeholder proof as evidence. Multiple slots, arbitrary source expressions and unresolved placeholders are unsupported.

**Named upstream answer definitions need an explicit bridge.** In #188, #404 (parts i and ii) and #629 the theorem refers to a separate definition such as `Erdos188.erdos_188.answer`. The placeholder is inside that definition's body. [GateAudit.lean](GateAudit.lean#L64-L84) only substitutes a legacy `answer(sorry)` slot or a bare placeholder in the theorem type. Passing a named replacement to `--answer` cannot fill a named upstream definition.

1. Keep the original upstream pin. In a separate, reviewed dependency revision fill only the answer body with the proposed closed value. Record both revisions and the one-definition diff.
2. In the bridge module check definitional equality with a proof such as `example : Erdos188.erdos_188.answer = Proof.value := rfl`. Prove the instantiated upstream type via `type_of%` using the local solution. The equality alone establishes only the answer value.
3. Run the gate with `--bridge` and `--bridge-target` against that reviewed dependency, omitting `--answer`. Change one side of the equality in a disposable copy to confirm the check fails. Report the exact instantiation and preserve the original statement for independent comparison.

Require exit zero, `RESULT: PASS`, a checked bridge and a one-sided mutation control. The lexical scanner and local module list cannot authenticate a dependency. Independently check pinned SHAs, clean checkouts and statement provenance in the result project's `verify.sh` and with the Palomar comparator. Inspect informal meaning separately. Lake builds execute project code, so this gate is unsuitable as a sandbox.

Use `make test-lean` for positive and negative regression tests against an installed Lean 4.34.1 toolchain. A manually dispatched CI run also downloads and checks the pinned Linux distribution before running these tests.

## Attempt log and routes

```sh
python3 tools/attempts.py show --problem 7 --last 10
python3 tools/attempts.py add --problem 7 --family openai --seat prover-a --hypothesis "finite cover" \
  --run "verify.py 9" --result "exhausted through 9" --kept yes --evidence research/7/packet/verify.py \
  --stage search --route R1 --outcome pass --duration-sec 8
python3 tools/attempts.py check
python3 tools/efficiency.py --problem 7 --json
```

The default file is `research/attempts.tsv`. Override with `--file`. The twelve fields, in order, are `date`, `lane`, `problem`, `hypothesis`, `what_was_run`, `result`, `kept_or_reverted`, `commit`, `stage`, `route`, `outcome` and `duration_sec`. Use `--family` and `--seat` together or pass `--lane`. The optional evidence field accepts a path or commit. Tabs and line breaks inside fields are invalid. Writers lock the log on POSIX. Use a single writer elsewhere.

The efficiency report groups by problem and route, adds researcher seconds across attempts and counts retained rows per hour. Zero duration yields a null rate.

## Forcing references and G7 release hygiene

```sh
python3 tools/forcing_fetch.py --list --json
python3 tools/forcing_fetch.py --only YesMetaZFC --clone-dir ../forcing-references
python3 tools/release_check.py --repo .
```

The [forcing manifest](../data/forcing_toolkits.json) records revisions, toolchains and license scope. With Git installed, omit `--only` to fetch all seven. Checkouts use depth one, detached pinned commits, disabled hooks and pushes, and read-only regular files. The largest repository uses sparse paths. The report includes the verified commit, tree and file count. Existing destinations are refused. Review the actual notices before reuse.

The release check reads the working tree including untracked text. It flags private paths, addresses, hostnames, prohibited wording, active Lean proof holes or shortcuts, invalid JSON and missing local Markdown targets. Every `.lean` file is checked. Only `.lean.tmpl` permits the `sorry` placeholder. All other forbidden constructs and privacy checks still apply to templates. The scanner skips common dependency and cache directories, binary payloads, Markdown code examples for link checking, and URL fragments. It never follows external links. Review distribution contents and repository history separately, rerun G1 on release day and leave submission to a person.
