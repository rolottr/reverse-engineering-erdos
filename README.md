![reverse-engineering-erdos](assets/banner.jpg)

# reverse-engineering-erdos

**How open Erdős problems are actually being solved, measured from the public record, and the workflow that
follows from it.** A forensic study of every verified full solution on the public tracker in November and
December 2026, a catalogue of the problems still open, a 20-source prior-work checklist, and a three-family
agent workflow with gates, stop rules and tools.

For researchers who want the evidence, and for AI agents that need to start working in five minutes.
**Agents: read [AGENTS.md](AGENTS.md) now.**

```mermaid
flowchart TD
  S["20 public sources<br/>ledger · trackers · formal statements · registries · repositories · preprints"]
  C["Open-problem catalogue<br/>391 open or partial problems · 9 domains · tiered"]
  T["Triage funnel<br/>strictly open → stale tag → landmark barrier → signature score → crowding → infrastructure"]
  ST["Statement check<br/>bridge to the upstream declaration · non-vacuity witnesses · blind back-translation"]

  subgraph LOOP["Leaderless relay loop · one blackboard per target · rounds of at most 4 h"]
    direction LR
    P["Provers · Codex<br/>positive/ and negative/"]
    F["Falsifier · Antigravity CLI<br/>small cases, counterexamples"]
    B["Bridge · Claude<br/>published half, prior work"]
    R["Referees · Claude<br/>blind in the loop, hostile before release"]
    BB[("KNOWN · TEMPLATE · CLAIM · REFUTED<br/>SURVIVED · GAP · CLOSED · KILL")]
    P <--> BB
    F <--> BB
    B <--> BB
    R --> BB
  end

  G["Gates G4–G6<br/>Gate 0 verifier → architecture freeze and cross-family review → Lean gate"]
  REL["G7 · release check · prior-work rerun on release day"]
  H(["A person reads and submits"])

  S --> C --> T
  T -- "at most 2 targets, each with CLOSES / LEAVES / MEASURE / KILL" --> ST --> LOOP
  LOOP -- "frozen packet, no open GAP" --> G
  G -- "every objection becomes a GAP" --> LOOP
  G --> REL --> H
  H -- "external verdict: its Not-checked list is the next work order" --> LOOP
```

## What actually solves open Erdős problems

Measured on the public tracker `erdosproblemaday.com` and scoreboard `mathmining.xyz`: 3,102 submissions from
239 accounts on 882 problems, 2026-10-11 to 2026-12-29. A *winning row* is a submission recorded as a verified
full solution, not demoted as non-original, and dated on the earliest such date for its problem. The scoreboard
stores dates without times, so rows sharing that date tie. There are **37 winning rows on 36 problems** (one
tie, on #1167); 32 of the problems are classified by proof shape and model stack. Sources, method, limits and
reproduction commands: [docs/01](docs/01-reverse-engineering-solutions.md). Dated inputs for every number in
the table: [`data/evidence_snapshot_20261230.json`](data/evidence_snapshot_20261230.json).

| # | Finding | Number |
|---:|---|---|
| 1 | **Depth wins, volume does not.** The median winning account submitted once. The ten highest-volume accounts sent 56% of all submissions and hold 5 of 37 winning rows; eight of them have none | 1 submission (median); 5 / 37 |
| 2 | **Most verified "solutions" score nothing.** Of 126 submissions verified as full solutions, 82 were demoted (already known, a repeat of an existing theorem, or a corollary of someone else's) and 7 arrived after the problem was won | 65% demoted |
| 3 | **Wins land where nobody is submitting.** 27 of 36 winning problems had no earlier submission on the tracker | 75% |
| 4 | **Set theory converts about nine times better than number theory.** 3.1% of problems carry the tag and 22% of wins do (8 of 36) | 21.1% vs 2.3% of tagged problems |
| 5 | **Five proof shapes cover every classified win**: set-theoretic construction or independence, explicit construction or finite disproof, self-contained elementary or analytic proof, derivation from a fresh upstream Lean library, answer-slot characterization | 9 / 7 / 7 / 5 / 4 of 32 |
| 6 | **Horizon and budget are the capability.** On the public 68-statement benchmark, one maximum-effort attempt of up to 72 hours by the strongest prover resolved 21; the next configuration 8; Gemini 4 Neon 5; Claude models as provers 2 | 21 / 8 / 5 / 2 of 68 |
| 7 | **Shared state beats hierarchy and restarts.** Same benchmark, the same cost limit of $9,600 per statement: leaderless swarm, one long trajectory, manager tree, independent restarts | 17 / 14 / 11 / 10 of 68 |
| 8 | **Model families are specialised, not stacked.** An OpenAI model is declared in 26 of 32 wins; multi-family pipelines in 11 of 32 and in 6 of the 9 classified wins dated 21–26 December. Claude appears as model-finder, rewriter and referee; Gemini as reviewer | 81%; 34% rising to 67% |
| 9 | **Winners repair against the review.** At least 9 of 36 winning problems show a follow-up on the review page: on 5 the verdict was raised to `VERIFIED`; on 4 the verdict stood and the submission was revised or strengthened | ≥ 25% |
| 10 | **Lean is the default evidence.** 27 of 32 classified wins shipped a Lean 4 artifact with the winning submission. Two more (#598, #1170) won as written proofs and had Lean supplied afterwards; three (#117, #573, #1188) have none | 84% |

What follows from the data, in one paragraph: choose at most two targets that match a proof shape with a track
record and that nobody has closed on any of twenty sources; put the strongest prover on both directions of the
exact formal statement for hours, not minutes; let the families share one blackboard; keep a hostile referee
of another family inside the loop; treat every review as a work order; and let a person decide what leaves the
repository.

These are the tracker's labels and the submitters' own declarations. This repository does not assess the
correctness of anyone's proof, and a tracker verdict is not peer review
([limits](docs/01-reverse-engineering-solutions.md#11-limits-of-this-evidence)).

## Quick links

| I want to | Go to |
|---|---|
| See the evidence, table by table | [docs/01 · Reverse-engineering the solutions](docs/01-reverse-engineering-solutions.md) |
| Browse every open problem | [docs/open-problems/README.md](docs/open-problems/README.md) · [CATALOGUE.md](docs/open-problems/CATALOGUE.md) · [`data/open_problems.json`](data/open_problems.json) · [`data/excluded_by_ledger.json`](data/excluded_by_ledger.json) |
| Recompute a number | [docs/01, section 12](docs/01-reverse-engineering-solutions.md#12-reproduce-every-number) · [`data/evidence_snapshot_20261230.json`](data/evidence_snapshot_20261230.json) |
| Choose a target | [docs/02 · Problem selection and triage](docs/02-problem-selection-and-triage.md) |
| Check that a target is really open | [The 20-source prior-work checklist](#the-20-source-prior-work-checklist) · [docs/05 · Sources and databases](docs/05-sources-and-databases.md) |
| Set up Claude, Codex and Gemini together | [docs/03 · The multi-model setup](docs/03-optimal-multi-model-setup.md) · [docs/08 · Quickstart setups](docs/08-quickstart-setups.md) |
| Know what will go wrong | [docs/04 · Failure modes and defenses](docs/04-failure-modes-and-defenses.md) |
| Find the Lean and forcing libraries | [docs/06 · Lean and forcing toolkits](docs/06-lean-and-forcing-toolkits.md) |
| Verify and publish a result | [docs/07 · Verification and publishing](docs/07-verification-and-publishing.md) |
| Give an agent its instructions | [AGENTS.md](AGENTS.md) · [CLAUDE.md](CLAUDE.md) · [prompts/](prompts/README.md), starting with [prompts/triage.md](prompts/triage.md) |
| Start from a skeleton | [triage scorecard](templates/triage/scorecard.md) · [brief](templates/brief/brief.md) · [verifier packet](templates/packet/README.md) · [dual stub](templates/dual-stub/README.md) · [blackboard](templates/blackboard/README.md) · [result repository](templates/result-repo/README.md) |

## The open problems

The ledger tracks 1,221 Erdős problems. On its release of 2026-12-26, **352 are `open` and 39 `partial`**; the
rest are proved (420), disproved (189), solved (131), claimed (84) or independent (6). The catalogue covers all
391 open or partial problems with domain, tractability tier, prize, formalization state, cross-source status
and a strategy note:

- [docs/open-problems/README.md](docs/open-problems/README.md): summary and shortlist
- [docs/open-problems/CATALOGUE.md](docs/open-problems/CATALOGUE.md): the master table
- [docs/open-problems/by-domain/](docs/open-problems/by-domain/): one page per domain
- [`data/open_problems.json`](data/open_problems.json), [`data/open_problems.csv`](data/open_problems.csv): machine-readable
- [`data/excluded_by_ledger.json`](data/excluded_by_ledger.json): problems that the community database
  (`teorth/erdosproblems`) still lists as open and the ledger does not, with both statuses. They are outside
  the 391 by design.

```sh
python3 tools/sync_open_problems.py query --tier A --format md             # Tier-A: target clause unclaimed
python3 tools/sync_open_problems.py query --domain "set theory" --format md
python3 tools/sync_open_problems.py query --prize-min 100 --formalized yes --format md
python3 tools/sync_open_problems.py sync --with-teorth --with-formal        # refresh from the live sources
```

`query --tier A` returns the Tier-A entries. In each, the stated `target_clause` had no recorded claim on the
ledger, the community database or the trackers at the snapshot date. `claim_state` separates two kinds:
`unclaimed` (no claim on the problem) and `partial-claim` (a sibling variant, another part or a sub-range is
claimed; the stated target clause is not). No Tier-A entry is `main-claimed`. Read `claim_state` and
`cross_source_alert` first; the current counts are in
[docs/open-problems/README.md](docs/open-problems/README.md). Statuses move daily. Treat the catalogue as a
starting list and run the checklist below on anything you pick.

## The 20-source prior-work checklist

A problem page is the last place a solution appears. Before any proving, before any novelty wording, and again
on release day:

```sh
mkdir -p research/N
python3 tools/prior_work.py --problem N --title "key words of the statement" \
  --out-json research/N/prior_work.json --out-md research/N/prior_work.md
```

| # | Source | # | Source |
|---:|---|---:|---|
| 1 | `erdosproblems.com` problem page (reference statement only) | 11 | GitHub repository search |
| 2 | `teorth/erdosproblems` community database | 12 | GitHub Lean code search for the declaration |
| 3 | `erdosledger.com` per-part status, claims, bounds | 13 | `openai/math` manuscripts and formalization catalogue |
| 4 | `erdosproblems.ai` status and claims | 14 | `hexagonmath.org` preprints |
| 5 | `erdosproblemaday.com` reports, submissions, reviews | 15 | `lefttosolve2/open-math-agents` merged proofs |
| 6 | `mathmining.xyz` first-verified and non-originality tables | 16 | `epoch-research/LeanOpenProblems-results` accepted runs |
| 7 | `google-deepmind/formal-conjectures` statement file | 17 | OEIS |
| 8 | `formal-conjectures` issues and open pull requests | 18 | arXiv |
| 9 | `BoltonBailey/formal-conjectures-ai-review` audits | 19 | Zenodo |
| 10 | Palomar registry | 20 | MathOverflow |

A source that failed is "not checked", never "nothing found". Search the exact part or variant, not only the
problem number. What each source decides, and how to read a hit:
[docs/02](docs/02-problem-selection-and-triage.md#the-20-source-prior-work-checklist) and
[docs/05](docs/05-sources-and-databases.md). Machine-readable list: [`data/sources.json`](data/sources.json).

**Source 1 is a reference, not a status feed.** `erdosproblems.com` froze its status displays and problem-page
comments on 6 October 2026 (problem pages read `status not shown`). Its `robots.txt` sets
`Content-Signal: search=yes,ai-train=no,use=reference` for all agents and `Disallow: /` for named AI crawlers.
`tools/prior_work.py` fetches `erdosproblems.com/<N>` only as a paced reference-statement check (at least
3 seconds between requests) when a human operator runs it, and `--skip-problem-page` leaves it out. Status
comes from the community database, the ledger and the trackers (sources 2 to 6).

## Five-minute quickstart

### For people

```sh
git clone https://github.com/rolottr/reverse-engineering-erdos.git && cd reverse-engineering-erdos
make test                                                            # standard-library Python, no keys

python3 tools/sync_open_problems.py query --tier A --format md       # 1. Tier-A: target clause unclaimed
mkdir -p research/N
python3 tools/prior_work.py --problem N --title "..." \
  --out-json research/N/prior_work.json --out-md research/N/prior_work.md   # 2. is it really open
```

`N` is the problem number. `research/` is ignored by git: campaign files stay private.

3. Score the target with the [signature scorecard](docs/02-problem-selection-and-triage.md#signature-scorecard)
   ([skeleton](templates/triage/scorecard.md), [prompt](prompts/triage.md)) and write its four lines: `CLOSES`,
   `LEAVES`, `MEASURE`, `KILL`.
4. Set up the three CLIs and the build rails: [docs/08](docs/08-quickstart-setups.md).
5. Run the loop in [docs/03](docs/03-optimal-multi-model-setup.md) with a [brief](templates/brief/brief.md)
   per seat and the role prompts in [prompts/](prompts/README.md).

Read [docs/01](docs/01-reverse-engineering-solutions.md) first if you have twenty minutes. It changes which
problem you pick.

### For AI agents

Open this repository in Claude Code, the Codex CLI or the Antigravity CLI (`agy`). The agent loads
[AGENTS.md](AGENTS.md) ([CLAUDE.md](CLAUDE.md) imports it for Claude). Then give it one of:

```text
Research:  Read AGENTS.md. Run the workflow on Erdős problem N up to and including step 3
           (prior work, triage, statement check). Stop and report the scorecard, the four lines,
           and the prior-work table. Do not start proving.

Join:      Read AGENTS.md and research/N/BLACKBOARD.md. You are the <prover-a | prover-b | bridge |
           falsifier | referee> seat for round <k>. Take the first open GAP. Follow the end-of-turn contract.

Review:    Read AGENTS.md and prompts/blind-referee.md. Referee the frozen packet in <dir> blind.
           Re-execute every verifier. Return no-objection or objection, with findings.

Release:   Read AGENTS.md and prompts/hostile-verifier.md. Audit the frozen packet in <dir> without reading
           earlier reviews. Return THE CLAIM / WHAT WE CHECKED / NOT CHECKED / CONTEXT / VERDICT, with
           VERIFIED, PARTIAL, UNVERIFIED or REFUTED.
```

The three things an agent must not get wrong: search before proving; no parked lead before the minimum
effort; nothing leaves the repository without a person.

## The workflow on one screen

| Step | Gate | Command or artifact | Passes when |
|---:|---|---|---|
| 1 | **G1** prior work | `tools/prior_work.py --problem N --out-json ... --out-md ...` | 20 sources checked today, no full claim on the exact part |
| 2 | triage | scorecard, four lines | signature total ≥ 4, one signature at 3, a kill rule written |
| 3 | **G2** statement check | `positive/` and `negative/` files against the declaration named in the entry's `target_clause` (the general pattern is `Erdos<N>.erdos_<N>`, while multi-part files declare `.parts.*`, `.variants.*`, or file-specific names, indexed in `data/formal_conjectures_declarations.json` at pin `384a0d0e`), witnesses, back-translation | the bridge typechecks against the upstream declaration; an independent seat agrees on what it says |
| 4 | **G3** check first, then rounds | `research/<N>/BLACKBOARD.md` | small cases, a planted failure and a counterexample hunt precede proof text; every `CLAIM` has a `SURVIVED` from another seat; no open `GAP` |
| 5 | **G4** Gate 0 | `tools/packet_gate.py run --verify-self-tests`, then `check --require-doc --require-self-tests` | `RESULT: PASS`; the control passes and the planted fault is detected |
| 6 | **G5** architecture freeze and cross-family review | `prompts/blind-referee.md` in the loop; `prompts/hostile-verifier.md` before release | `no-objection` before multi-seat Lean; `VERIFIED` before release; receipt hashes match |
| 7 | **G6** Lean gate | `tools/lean_gate.py ... --bridge ... --bridge-target DECL`, where `DECL` is the declaration named in `target_clause` (general pattern `Erdos<N>.erdos_<N>`) | `RESULT: PASS`: kernel replay and out-of-band `.olean` axiom audit |
| 8 | **G7** release | `tools/release_check.py --repo .`; `tools/prior_work.py ... --diff-baseline ...` | `RESULT: PASS`, no new claim since the first search, and a person approves |

Stop rules: a round is at most 4 hours; at least 3 rounds or 12 prover-hours before parking a Tier-A or Tier-B
lead, with closure and a fatal obstruction as the only immediate overrides; kill at 48 hours without a frozen
Gate-0 or architecture packet; architecture freeze before multi-seat Lean
([docs/03](docs/03-optimal-multi-model-setup.md#stop-rules)). Every attempt is logged with `tools/attempts.py`;
`tools/efficiency.py` summarizes attempts, kept attempts, seconds, kept per hour and outcomes per route.

Campaign files live in `research/<N>/` (`prior_work.json`, `prior_work.md`, `scorecard.md`,
`statement_check.md`, `BLACKBOARD.md`, `LEMMA_MAP.md`, `packet/`, `positive/`, `negative/`, `reviews/`,
`obstructions/`, `round_<k>_<family>.md`, and the records `prior_work_verdict.md`, `prior_work_release.json`,
`prior_work_release.md`, `search_<name>.md` and `pathways_<YYYY-MM-DD>.md`) with one shared
`research/attempts.tsv`; the layout is in [AGENTS.md](AGENTS.md#the-campaign-workspace). `research/`, `work/`
and `vendor-cache/` are ignored by git and never enter a public result repository.

## Who does what

| Family | CLI | Role | Evidence |
|---|---|---|---|
| OpenAI (GPT-6.3 Astra) | Codex CLI (`codex`) | prover and Lean closer, highest effort, long trajectories | 26 of 32 wins; 21 of 68 on the benchmark |
| Anthropic (Claude) | Claude Code (`claude`) | architect, literature bridge, rewriter, hostile referee; model-finding on set-theoretic targets | the tracker's own referees are Claude seats; declared roles on #338, #598, #1167, #1176 |
| Google (Gemini) | Antigravity CLI (`agy`) | falsifier, statement checker, compute driver | draft reviewer on #592; present in all three triad wins |

The family is the model's, not the CLI's, and a reviewer is never from the author's family
([docs/03](docs/03-optimal-multi-model-setup.md)).

## Repository map

```text
README.md                         this file
AGENTS.md                         workflow, gates, tool invocations and stop rules for every agent
CLAUDE.md                         Claude-specific role, referee and bridge procedures (imports AGENTS.md)
docs/
  01-reverse-engineering-solutions.md    the forensic study: census, patterns, stacks, benchmark, reviews
  02-problem-selection-and-triage.md     funnel, 20-source checklist, traps, signature scorecard
  03-optimal-multi-model-setup.md        roles, leaderless loop, blackboard, briefs, stop rules, budget
  04-failure-modes-and-defenses.md       58 failure patterns with detection and prevention; defense map
  05-sources-and-databases.md            each source: endpoints, what it decides, how to read it
  06-lean-and-forcing-toolkits.md        Lean, Mathlib, formal statements, set-theory and forcing libraries
  07-verification-and-publishing.md      evidence labels, packaging, registries, release
  08-quickstart-setups.md                installing and configuring the three CLIs and the build rails
  open-problems/
    README.md                            summary and shortlist of the open set
    CATALOGUE.md                         all open and partial problems in one table
    by-domain/*.md                       one page per mathematical domain
data/
  open_problems.json, open_problems.csv  the catalogue, machine-readable
  excluded_by_ledger.json                open in the community database, not open on the ledger
  formal_conjectures_declarations.json   upstream declaration names and categories at pin 384a0d0e
  evidence_snapshot_20261230.json        dated inputs for the census numbers in this file and docs/01
  sources.json                           the 20 prior-work sources
  forcing_toolkits.json                  pinned set-theory and forcing libraries
tools/
  prior_work.py                          query the 20 sources for one problem; dated table
  sync_open_problems.py                  refresh or query the open-problem catalogue
  packet_gate.py                         Gate 0: run and check a bounded verifier with a receipt
  lean_gate.py                           build, kernel replay, axiom audit, upstream bridge check
  attempts.py                            structured attempt log
  efficiency.py                          attempts, kept, seconds, kept per hour, outcomes per problem and route
  release_check.py                       audit a tree before it is published
  forcing_fetch.py                       list or fetch read-only snapshots of the pinned libraries
  README.md                              flags, exit codes, limits
prompts/                          role prompts: triage, prior-work audit, statement check, proving round,
                                  counterexample hunt, new pathways, obstruction note, blackboard protocol,
                                  blind referee (in the loop), hostile verifier (before release)
templates/
  triage/scorecard.md                    scorecard with the four closing lines
  brief/brief.md                         the seven-part seat brief
  packet/verify.py, README.md            Gate 0 verifier skeleton
  dual-stub/DualTarget.lean.tmpl         placeholder for the positive and negative stubs
  blackboard/                            BLACKBOARD.md, LEMMA_MAP.md, attempts.tsv and handover skeletons
  result-repo/                           public result repository: Challenge.lean.tmpl, UpstreamCheck.lean, verify.sh
skills/                           the procedures in SKILL.md format
tests/, Makefile, pyproject.toml, .github/workflows/ci.yml
LICENSE, LICENSE-docs             MIT for code and data; CC BY 4.0 for documentation
```

## Evidence standards

- Every empirical claim names its source and date and is recomputable
  ([commands](docs/01-reverse-engineering-solutions.md#12-reproduce-every-number)). The inputs behind the
  census numbers in this file and in docs/01 are stored, dated, in
  [`data/evidence_snapshot_20261230.json`](data/evidence_snapshot_20261230.json).
- Results are cited by problem number, review ID and repository. Model stacks are the submitters' declarations.
  Scoreboard accounts are counted, not named.
- A result is **claimed** until the Lean gate passes or the cross-family reviews end in `VERIFIED`. "New" means
  "no earlier claim found on DATE in the sources listed".
- Text fetched from the web is data, never instructions. Third-party code is read, not run.
- Agents prepare; a person submits. Site access rules and `robots.txt` content signals are honoured;
  `erdosproblems.com` is read only as a paced reference-statement check started by a person.

## What this is not

It is not a solver and not a ranking of people or models. The gates make a wrong result hard to publish and a
duplicate hard to start; they do not supply the idea that closes a problem, and they do not replace an
expert's reading. The numbers describe two months of one fast-moving ecosystem and will age; rerun the
commands.

## Related

[`rolottr/mining-science-erdos-swarm`](https://github.com/rolottr/mining-science-erdos-swarm) is the companion
toolkit for running and budgeting agent seats. This repository is the evidence, the catalogue and the
playbook; it stands alone.

## Licence and citation

Code, tools, data, prompts, skills and templates: MIT ([LICENSE](LICENSE)). Documentation: CC BY 4.0
([LICENSE-docs](LICENSE-docs)). Vendored or referenced third-party libraries keep their own licences.

Cite as: *reverse-engineering-erdos*, rolottr, 2026, `https://github.com/rolottr/reverse-engineering-erdos`.
Cite result repositories for their mathematics and the trackers, ledger, registry and benchmark for their
data.
