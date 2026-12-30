# Quickstart Setups (Codex CLI, Claude Code & Antigravity CLI)

This guide takes you from a clean terminal to a reproducible Erdős-problem proving and verification workflow in under 30 minutes — whether you run one coding agent locally or coordinate a three-family relay across **OpenAI Codex CLI (`codex`)**, **Claude Code (`claude`)**, and **Antigravity CLI (`agy`)**.

---

## 1. Prerequisites & Environment Setup

All toolkit scripts in `tools/` use **Python 3.10+ standard library only** (zero third-party `pip` dependencies). Install the baseline tooling once on your workstation (and optionally on a Linux compute box for heavy Lean builds and SAT runs):

```sh
# 1. Lean 4 version manager (elan)
curl https://elan.lean-lang.org/elan-init.sh -sSf | sh -s -- -y

# 2. Verify Python 3.10+ (stdlib only; no extra pip packages required)
python3 --version

# 3. GitHub CLI (authenticated — export GH_TOKEN so prior_work.py avoids 60 req/hr limits)
gh auth status || gh auth login
export GH_TOKEN="$(gh auth token)"

# 4. Optional exact solvers & CAS for computational / disproof tracks
# macOS (Homebrew):
#   brew install cadical kissat nauty pari
# Ubuntu / Debian (util-linux already includes flock):
#   sudo apt-get install -y cadical kissat nauty pari-gp util-linux
```

Clone this repository and verify the local toolkit and tests pass:

```sh
git clone https://github.com/rolottr/reverse-engineering-erdos.git
cd reverse-engineering-erdos
make test
```

---

## 2. Empirical Model Roles (Why Multi-Family Workflows Win)

Empirical data from [`docs/01`](01-reverse-engineering-solutions.md) — covering 32 classified winning problems through 27 December 2026, 36 wins through 29 December 2026, and Epoch AI's 68-problem FrontierMath-Erdős benchmark — highlights two operational patterns:

1. **Horizon beats one-shot speed:** Short 15–20 minute probes terminate at the first structural obstacle. Winning workflows allocate hours to multi-day iterative loops with automated Lean/compute feedback and review-and-repair rounds.
2. **Cross-family specialization beats single-model silos:** OpenAI models appear in 26 of 32 classified wins (81%) and resolved 21 of 68 single-attempt benchmark targets, while multi-family pipelines account for 11 of 32 classified wins (34%) and 6 of 9 wins dated 21–26 December ([`docs/01`, section 7](01-reverse-engineering-solutions.md#7-model-stacks-and-roles)). Using a different model family for blind/hostile review catches errors correlated within a single family.

| Role | Default CLI & Effort | Primary Responsibilities |
|---|---|---|
| **Long-Horizon Prover / Lean Closer** | **OpenAI Codex CLI (`codex`)** — highest reasoning effort, persistent rounds (`<= 4 h`) | Dual-stub (`target` + `target.disproof`) Lean 4 proving, forcing/algebraic completion, finite-certificate generation, repair against `GAP` entries. |
| **Literature Bridge, Proof Rewriter & Hostile Referee** | **Claude Code (`claude`)** — high effort, isolated blind context | Literature templates, "known half" ledger, clean mathematical exposition, forcing model-finding, and blind/hostile cross-family audits (`prompts/blind-referee.md`, `prompts/hostile-verifier.md`). |
| **Falsifier, Statement Checker & Compute Driver** | **Antigravity CLI (`agy`)** — high/xhigh effort | Catalogue triage, small-case counterexample and SAT/MILP/CAS hunting, statement back-translation, attacking `CLAIM` entries on the blackboard, and second-family blind review. |

*(Roles are defaults, not rigid ranks; "family" refers to the underlying model, not the CLI wrapper.)*

---

## 3. Single-Agent Quickstarts

You can start with any one of the three CLIs using [`prompts/`](../prompts/) and [`templates/`](../templates/).

### Option A — OpenAI Codex CLI (`codex`)
```sh
N=1169
export GH_TOKEN="$(gh auth token)"
mkdir -p "research/$N/positive" "research/$N/negative" "research/$N/reviews"
python3 tools/prior_work.py --problem "$N" --skip-problem-page --title "omega_1 squared partition relation" \
  --out-json "research/$N/prior_work.json" --out-md "research/$N/prior_work.md"
# Note: agents pass --skip-problem-page; a human operator completes the paced erdosproblems.com/$N check to close G1.

# Split the dual template cleanly into one direction per file before writing any Lean code
# (positive/Target.lean keeps only `target`; negative/Disproof.lean keeps only `target.disproof`):
sed '/^\/-- Disproof stub:/,/^  sorry$/d' templates/dual-stub/DualTarget.lean.tmpl \
  > "research/$N/positive/Target.lean"
sed '/^\/-- Positive stub:/,/^  sorry$/d' templates/dual-stub/DualTarget.lean.tmpl \
  > "research/$N/negative/Disproof.lean"

# Launch Codex CLI non-interactively (`codex exec --full-auto` or interactive `codex`)
codex exec --full-auto "Read AGENTS.md, prompts/proving-round.md, templates/dual-stub/README.md, and research/$N/prior_work.md. \
Target Erdos1169.erdos_1169 (see docs/open-problems/by-domain/set-theory-infinitary-ramsey.md#problem-1169). \
Split the pinned FormalConjectures.ErdosProblems.«1169» statement cleanly across research/$N/positive/ and research/$N/negative/, \
log every attempt via python3 tools/attempts.py add, and iterate until either a sorry-free proof/disproof compiles \
or a structural obstruction is recorded via prompts/obstruction-note.md."
```

### Option B — Claude Code (`claude`)
```sh
N=1169
# Blind pre-release hostile referee pass on a frozen candidate (run in a clean checkout)
claude -p "Read prompts/hostile-verifier.md and follow all 5 sections strictly. \
Audit the frozen candidate at <COMMIT_SHA> against pinned FormalConjectures.ErdosProblems.«$N». \
Write a UTC-timestamped provisional verdict first, rebuild cleanly, verify the kernel bridge and one-sided mutation control, \
run out-of-band GateAudit.lean, and write your report to research/$N/reviews/hostile_claude.md."
```

### Option C — Antigravity CLI (`agy`)
```sh
N=188
export GH_TOKEN="$(gh auth token)"
agy "Read prompts/counterexample-hunt.md and docs/open-problems/by-domain/discrete-geometry.md#problem-$N. \
Run the automated prior-work sweep via python3 tools/prior_work.py --problem $N --skip-problem-page first. A human operator completes the paced erdosproblems.com/$N reference check before closing G1. \
Build an exact-arithmetic (zero float) MILP/SAT verifier for Erdos188.erdos_188 (window 8 <= k <= 42) with \
--self-test-control (exit 0 / CONTROL_OK) and --self-test-fault (exit 10 / VIOLATION:), seal a receipt via \
python3 tools/packet_gate.py run --script packet/verify.py --verify-self-tests --out packet/gate0_receipt.json, \
verify with python3 tools/packet_gate.py check --packet-dir packet --require-doc --require-self-tests, and log the run via python3 tools/attempts.py add."
```

---

## 4. Recommended Multi-Model Architecture: Leaderless Blackboard Relay

In Epoch AI's equal-budget topology comparison ([`docs/01`, section 8](01-reverse-engineering-solutions.md#8-benchmark-calibration)), a leaderless 32-agent blackboard swarm resolved 17 of 68 targets vs 11 for a manager tree and 10 for independent restarts.

### Canonical Workspace Layout
Initialize per-problem files in `research/<N>/` and share one repository-wide 12-column attempt log at `research/attempts.tsv`:

```text
research/
├── attempts.tsv                 # Shared 12-column log (managed strictly via tools/attempts.py)
└── <N>/
    ├── prior_work.json          # Dated 20-source baseline (Gate G1)
    ├── prior_work.md            # Human-readable 20-source table
    ├── scorecard.md             # Triage scorecard F0-F5, S1-S5, CLOSES/LEAVES/MEASURE/KILL
    ├── BLACKBOARD.md            # Append-only 8-tag coordination log
    ├── LEMMA_MAP.md             # Dependency DAG of active lemmas and gate statuses
    ├── positive/                # Isolated Lean workspace for P (target_disproof removed)
    ├── negative/                # Isolated Lean workspace for ¬P (target removed)
    └── reviews/                 # Cross-family blind-referee and hostile-verifier reports
```

### Unified 8-Tag Blackboard Grammar
Append one structured line per event to `research/<N>/BLACKBOARD.md` (see [`prompts/blackboard-protocol.md`](../prompts/blackboard-protocol.md)):
- `[KNOWN-nn | YYYY-MM-DDTHH:MMZ | <family>/<role>]`
- `[TEMPLATE-nn | YYYY-MM-DDTHH:MMZ | <family>/<role>]`
- `[CLAIM-nn | YYYY-MM-DDTHH:MMZ | <family>/<role>]`
- `[REFUTED-nn | YYYY-MM-DDTHH:MMZ | <family>/<role>]`
- `[SURVIVED-nn | YYYY-MM-DDTHH:MMZ | <family>/<role>]`
- `[GAP-nn | YYYY-MM-DDTHH:MMZ | <family>/<role>]`
- `[CLOSED-nn | YYYY-MM-DDTHH:MMZ | <family>/<role>]`
- `[KILL-nn | YYYY-MM-DDTHH:MMZ | <family>/<role>]` *(sole terminal stop state)*

### Relay Loop & Unified Stop Rules
1. **Round 0 — Pre-Flight, Triage & Statement Check (`<= 30 min`):** Run `tools/prior_work.py` (Gate G1), complete `templates/triage/scorecard.md` (`prompts/triage.md`), and run `prompts/statement-check.md` (Gate G2) with non-vacuity witnesses and cross-family back-translation. Post `KNOWN` and `TEMPLATE` entries.
2. **Rounds 1..k — Dual Proving & Continuous Falsification (`<= 4 h` per round):** Provers work isolated `positive/` and `negative/` stubs (`prompts/proving-round.md`); falsifier attacks every `CLAIM` (`prompts/counterexample-hunt.md`), posting `REFUTED` or `SURVIVED`. Log every attempt with `python3 tools/attempts.py add`.
3. **Architecture Freeze (Gate G5) before Multi-Seat Lean:** Do not launch multi-seat Lean grinding until Gate G4 (`tools/packet_gate.py check` for any computational verifier) and one cross-family blind architecture review (`prompts/blind-referee.md` -> `no-objection`) clear.
4. **Stop & Persistence Rules:**
   - **Minimum persistence:** Complete at least **3 rounds or 12 prover-hours** on a Tier A/B lead before **parking the lead** (writing a `GAP` + obstruction note; parking a lead does not end the target). The only immediate overrides are closure (confirmed external full resolution) and a fatal obstruction: a proof of `target ⇒ landmark` for a named open conjecture. `landmark ⇒ target` alone is not a barrier; record it as `KNOWN`.
   - **Parking vs. Campaign `KILL`:** Three consecutive rounds adding no new `SURVIVED` lemma **park** the lead (after the 3-round / 12-hour minimum). Post `KILL` only on closure, a fatal obstruction (`target ⇒ landmark`), the specific kill finding in `scorecard.md`, or **48 wall-clock hours without a frozen Gate-0 or architecture packet**.
5. **Pre-Release Gates (`G6` & `G7`):** Run `tools/lean_gate.py` + one in-loop `blind-referee` `no-objection` pass followed by one pre-release cross-family `hostile-verifier` audit (`prompts/hostile-verifier.md` -> `VERIFIED`, blind to the in-loop reviews) -> resolve every `GAP` (`CLOSED`) -> package in `templates/result-repo/` -> run release-day `prior_work.py --skip-problem-page --diff-baseline` (plus human `erdosproblems.com/<N>` check) and `tools/release_check.py --repo .` -> hand off to a human for submission.

---

## 5. First 30 Minutes: Verbatim End-to-End Walkthrough (`#1169`)

Every command below uses real flags from `tools/*.py` and runs verbatim on the strictly unclaimed Tier-A target **`#1169`** (`Erdos1169.erdos_1169`):

```sh
# 0. Authenticate GitHub API access for all 20 prior-work sources
export GH_TOKEN="$(gh auth token)"
TARGET=1169

# 1. Inspect strictly unclaimed Tier A targets in the local catalogue
python3 tools/sync_open_problems.py query --tier A --format md

# 2. Initialize the canonical workspace, splitting the dual template so neither .lean file ever holds both directions
mkdir -p "research/$TARGET/positive" "research/$TARGET/negative" "research/$TARGET/reviews"
cp templates/blackboard/BLACKBOARD.md "research/$TARGET/BLACKBOARD.md"
cp templates/blackboard/LEMMA_MAP.md "research/$TARGET/LEMMA_MAP.md"
cp templates/triage/scorecard.md "research/$TARGET/scorecard.md"
sed '/^\/-- Disproof stub:/,/^  sorry$/d' templates/dual-stub/DualTarget.lean.tmpl \
  > "research/$TARGET/positive/Target.lean"
sed '/^\/-- Positive stub:/,/^  sorry$/d' templates/dual-stub/DualTarget.lean.tmpl \
  > "research/$TARGET/negative/Disproof.lean"

# 3. Gate G1 — Run the automated prior-work search (agents pass --skip-problem-page; a human runs the paced erdosproblems.com/$TARGET check to close G1)
python3 tools/prior_work.py --problem "$TARGET" --skip-problem-page --title "omega_1 squared partition relation" \
  --out-json "research/$TARGET/prior_work.json" \
  --out-md "research/$TARGET/prior_work.md"

# 4. Pin the exact upstream FormalConjectures commit SHA and fetch 1169.lean (fail on HTTP error)
FC_SHA="$(gh api repos/google-deepmind/formal-conjectures/commits/main --jq .sha)"
echo "Pinned formal-conjectures SHA: $FC_SHA"
curl -fsSL "https://raw.githubusercontent.com/google-deepmind/formal-conjectures/${FC_SHA}/FormalConjectures/ErdosProblems/${TARGET}.lean" \
  -o "research/$TARGET/Upstream_${TARGET}.lean"

# 5. List or fetch pinned read-only Lean forcing toolkits for Set Theory targets
python3 tools/forcing_fetch.py --list
python3 tools/forcing_fetch.py --only YesMetaZFC --clone-dir vendor-cache

# 6. Log Round 0 triage & statement check in the shared 12-column attempt log (fill every placeholder with observed values)
python3 tools/attempts.py add \
  --problem "$TARGET" --family google --seat falsifier-a \
  --hypothesis "Verify Erdos1169.erdos_1169 is unclaimed and non-vacuous at FC pin $FC_SHA" \
  --run "prior_work.py --skip-problem-page + statement-check on Upstream_1169.lean" \
  --result "<observed prior-work + non-vacuity check result>" \
  --kept <yes|no> --commit "$(git rev-parse --short HEAD)" \
  --stage statement-check --route R0 --outcome <pass|fail|inconclusive|timeout> --duration-sec <SECONDS>

# 7. Inspect attempt log and efficiency metrics at any time
python3 tools/attempts.py show --problem "$TARGET" --last 20
python3 tools/efficiency.py --problem "$TARGET"

# 8. Once a sorry-free Lean proof + UpstreamCheck.lean exist, run Gate G6:
# python3 tools/lean_gate.py --root "research/$TARGET/positive" \
#   --module Solution --theorem Erdos1169Proof.erdos_1169 \
#   --bridge UpstreamCheck:Erdos1169Proof.UpstreamCheck.matches_upstream \
#   --bridge-target Erdos1169.erdos_1169
```

---

## 6. Hardware, Resource & Budget Rails

1. **Serialize Lean builds:** Never run two `lake build` processes concurrently on one host. Wrap Linux builds with `flock "$LEAN_LOCK" taskset -c "$LEAN_CPUS" env LEAN_NUM_THREADS=1 lake build ...` and cap memory (`systemd-run --user --scope -p MemoryMax=16G`).
2. **Separate text roles from compute roles:** Run literature, triage, and referee agents on a workstation; run heavy `lake build`, SAT/DRAT, and C++ searches on a dedicated Linux compute host (`>= 32 GB` RAM, fast NVMe).
3. **Never poll in tight loops:** Wait for long builds or searches with one blocking wait or end the turn; polling multiplies context cost without advancing proofs.
4. **Enforce written round caps:** Record explicit `seat-hours`, `<= 4 h` round caps, and kill rules in every brief (`templates/brief/brief.md`), and log every attempt — kept or reverted — via `tools/attempts.py add`.
