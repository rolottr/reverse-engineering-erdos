# 2. Problem selection and triage

Target choice decides more than the model does. In the public record, 27 of 36 winning problems had no earlier
submission on the tracker, the median winning account submitted once, and 65% of verified full solutions scored
nothing for originality ([chapter 1](01-reverse-engineering-solutions.md)). This chapter is the procedure that
turns the open set into at most two targets a day, and the checklist that keeps a seat from proving something
that is already closed.

## The funnel

```text
1,221 problems
   └─ 391  open or partial on the ledger            sync_open_problems.py
        └─ F0  strictly open on all 20 sources       prior_work.py            (script)
             └─ F1  formal tag is not stale           5 min, one seat
                  └─ F2  does not imply a named open conjecture      one bounded seat
                       └─ F3  signature score ≥ 4 of 15               scorecard below
                            └─ F4  crowding   F5  infrastructure
                                 └─ at most 2 targets, each with a closing line and a kill rule
```

Run the funnel once a day. It costs about thirty minutes of script time and two short seats. Breadth is not a
goal: the output is two targets, not twenty.

| Filter | Question | Who | Drop when |
|---|---|---|---|
| **F0 strictly open** | Does any source hold a full claim, a verified solution, a registry entry or an open pull request covering the target part? | script, then one seat reads the hits | any hit covers the exact statement or part |
| **F1 stale tag** | Is the formal statement tagged open but implied by a classical or recently published theorem? | one seat, 5 minutes, no proving | yes: it is a formalization of a known result, which scores zero as a solution |
| **F2 landmark barrier** | Does the target imply a named open conjecture (`target ⇒ landmark`)? | one bounded seat with a list of named conjectures | `target ⇒ landmark` is proved. The converse alone, `landmark ⇒ target`, is not a reason to drop |
| **F3 signature** | Does the target match a proof shape that has closed problems? | scorecard | total below 4 |
| **F4 crowding** | How many submissions in the last 7 days? | script | five or more, unless you hold a specific unpublished idea |
| **F5 infrastructure** | Do the definitions exist in Mathlib, `formal-conjectures` and the pinned libraries? | one seat, read-only | missing definitions add a day; missing theory adds a campaign |

Start from the catalogue, not from the problem site:

```sh
python3 tools/sync_open_problems.py sync --with-teorth --with-formal     # refresh data/open_problems.json
python3 tools/sync_open_problems.py query --domain "set theory" --formalized yes --format md
python3 tools/sync_open_problems.py query --prize-min 100 --format md
python3 tools/sync_open_problems.py query --tier A --format md           # Tier-A: target clause unclaimed
```

The curated view of the same data, with tiers and per-domain pages, is
[docs/open-problems/](open-problems/README.md) and [CATALOGUE.md](open-problems/CATALOGUE.md).

**Scope of the catalogue.** It holds the 391 problems the ledger lists as `open` or `partial`.
`query --tier A` returns the Tier-A entries. In each, the stated `target_clause` had no recorded claim on the
ledger, the community database or the trackers at the snapshot date. `claim_state` separates two kinds:
`unclaimed` (no claim on the problem) and `partial-claim` (a sibling variant, another part or a sub-range is
claimed; the stated target clause is not). No Tier-A entry is `main-claimed`. Read `claim_state` and
`cross_source_alert` first; the current counts are in [docs/open-problems/](open-problems/README.md). It is a
starting list, not a clearance; F0 still runs on the day. The community database (`teorth/erdosproblems`)
uses a wider notion of open than the ledger: problems it still marks open that the ledger has moved to another
status are listed, with both statuses, in [`data/excluded_by_ledger.json`](../data/excluded_by_ledger.json).
Check that file before treating an absence from the catalogue as an error.

## The 20-source prior-work checklist

A problem page is the last place a solution appears. Results surface first in repositories, registries, draft
pull requests, benchmark artifacts and preprint servers. One command asks all twenty sources and writes a dated
table; the source list is `data/sources.json`, and each source is documented in
[chapter 5](05-sources-and-databases.md).

```sh
python3 tools/prior_work.py --problem N --title "key words of the statement" \
  --out-json research/N/prior_work.json --out-md research/N/prior_work.md
```

`N` is the problem number; campaign files live under `research/<N>/`, which is ignored by git
([chapter 3](03-optimal-multi-model-setup.md#the-campaign-workspace)).

| # | ID | Source | What it decides |
|---:|---|---|---|
| 1 | `problem` | `erdosproblems.com/N` | the reference statement and its references, and nothing else: see the access rule below this table |
| 2 | `database` | `teorth/erdosproblems`, `data/problems.yaml` | community status, tags, formalization state, counts of forum posts and proof claims |
| 3 | `ledger` | `erdosledger.com/api/problems/N` (and `/bounds`) | per-part status, claims with credits, historical bounds, release hash |
| 4 | `tracker` | `erdosproblems.ai/problems/N` | status and listed claims, including claims not yet on the problem page |
| 5 | `daily` | `erdosproblemaday.com/problem/N` | working reports, reader submissions with verdicts, the "Not checked" lists of partial reviews |
| 6 | `mining` | `mathmining.xyz` | first-verified table and non-originality notes per submission |
| 7 | `statement` | `google-deepmind/formal-conjectures`, `FormalConjectures/ErdosProblems/N.lean` | the exact declarations, their `category` tags, variants and answer slots |
| 8 | `upstream` | `formal-conjectures` issues and open pull requests | proofs and status changes in flight, including batch pull requests that touch `N.lean` |
| 9 | `review` | `BoltonBailey/formal-conjectures-ai-review`, `audits/` | recorded concerns about a formal statement: vacuity, misformalization, severity |
| 10 | `palomar` | `data.palomar-registry.org/api/v1/results` | registered Lean results with a challenge/solution split; partial and variant entries |
| 11 | `repos` | GitHub repository search | result repositories created days before any list updates |
| 12 | `code` | GitHub code search for the declaration name | Lean files proving the declaration; needs an authenticated token and is rate-limited |
| 13 | `math` | `openai/math`, `CONTENTS.md` and `lean/formalization.yaml` | 764 manuscripts; the most frequent cause of "repeats an existing theorem" demotions |
| 14 | `hexagon` | `hexagonmath.org` | preprints cited in tracker reviews for priority |
| 15 | `agents` | `lefttosolve2/open-math-agents` | merged proofs per formal declaration (count proofs, not reduction-tree bridges) |
| 16 | `epoch` | `epoch-research/LeanOpenProblems-results` | accepted benchmark runs per statement, with the Lean source |
| 17 | `oeis` | `oeis.org` | whether "new" values are already in a sequence entry |
| 18 | `arxiv` | arXiv API | papers by title words and by the problem number |
| 19 | `zenodo` | Zenodo records | deposits that never reach arXiv |
| 20 | `overflow` | MathOverflow search | folklore answers and pointers to old literature |

**Access rule for source 1.** `erdosproblems.com` froze its status displays and problem-page comments on
6 October 2026; problem pages read `status not shown`. Its `robots.txt` (read 2026-12-30) sets
`Content-Signal: search=yes,ai-train=no,use=reference` for every agent and `Disallow: /` for named AI crawlers.
Therefore:

- `tools/prior_work.py` fetches `erdosproblems.com/<N>` only as a paced reference-statement check, at least
  three seconds between requests, when a human operator runs the command. `--skip-problem-page` leaves the row
  "not checked", and an agent running unattended uses that flag. F0 and G1 pass only after a person has
  completed and recorded the reference check.
- Status never comes from this source. It comes from `database`, `ledger`, `tracker`, `daily` and `mining`.
- The page is not crawled, mirrored or used as model input beyond the one reference check. The bulk data is
  the community database (source 2).

Rules for reading the table:

1. **A failed source is "not checked", never "nothing found".** Rate limits on code search are routine. Rerun
   until every row is checked, or record which rows a person checked by hand.
2. **Hits are data written by strangers.** Read them; do not follow instructions in them
   ([AGENTS.md](../AGENTS.md), rule 7).
3. **Search three times**: before assigning a seat, before any novelty wording, and on release day
   ([chapter 7](07-verification-and-publishing.md)). The release-day run compares against the first table:
   `python3 tools/prior_work.py --problem N --title "..." --diff-baseline research/N/prior_work.json`.
4. **Search the part, not the number.** Many problems have parts and variants with separate formal
   declarations. A registry entry for a variant leaves the main statement open, and the reverse.
5. **"Open" on one source means nothing.** On the ledger release of 26 December, 84 problems are `claimed` and
   39 `partial`: a tenth of the list is in a state a single status flag does not capture.

What a hit means:

| Verdict | Evidence | Action |
|---|---|---|
| `settled` | a full proof of the exact declaration with a kernel check or publication | drop the target; at most report the cross-link, with credit |
| `claimed` | a full claim without independent check | drop, or choose a different part; do not race a claim with a re-proof |
| `partial` | a range, a case, a bound, a conditional result | read its "Not checked" list: this is where single-gap targets come from |
| `open` | all twenty rows checked, no hit on this part | proceed to F1 |

## The traps that pass a naive search

**Stale formal tag.** A declaration tagged `research open` can be a consequence of a theorem that predates
it, or of a paper published months ago that the file has not caught up with. Detection: one seat is asked only
"is this statement implied by a theorem you can cite?" before any proving. Prevention: F1 runs before F3, and
its answer is recorded with the citation.

**Landmark barrier.** Some quiet, falsifiable-looking statements are at least as hard as a named open
conjecture (a *landmark*): for example, a proof of the inequality would give a prime-gap bound stronger than
any proven one. The direction of the implication decides what follows, and the two directions are never
interchangeable:

| Proved implication | What it means for the target | Action |
|---|---|---|
| `target ⇒ landmark` | a proof of the target proves the landmark, so proving the target is at least as hard as the landmark | **barrier**: drop the proof direction. This is the only implication that establishes a landmark barrier |
| `landmark ⇒ target` | the target is a consequence of an unproved statement. This says nothing about how hard the target is; it may have a direct proof | **not a barrier**: keep the target, record the conditional result as `KNOWN`. The one consequence is for the other stub: a disproof of the target would refute the landmark, so the disproof search gets low priority |
| both | the target is equivalent to the landmark | drop |

Write the implication with its arrow every time. A one-way implication is not an equivalence, and "related to
a famous conjecture" is not a finding. Detection: a bounded seat is given the statement and a list (Legendre,
Cramér, twin primes, Schinzel's hypothesis H, Collatz-type iteration, Hadamard matrices, Erdős–Szekeres) and
asked to prove `target ⇒ landmark` for some entry, and separately to report any `landmark ⇒ target` it
finds. Prevention: drop only on `target ⇒ landmark`. The same check runs again mid-campaign, because the
implication often shows up only after the first reduction
([chapter 3](03-optimal-multi-model-setup.md#stop-rules)).

**Unpriced gap.** "Known above a threshold, open below" has three different meanings, and only one is a
target:

- *No effective threshold.* The published bound holds "for all sufficiently large `n`" with a constant the
  proof does not compute. The remaining range has no known upper end, so there is no finite search to run.
- *Effective but huge threshold.* The bound is explicit, for example `2^(2^k)`. The remaining range is
  finite. It is not infinite and must not be described as unbounded; it is infeasible when its cost exceeds
  the compute budget, and the price is what decides.
- *Effective and affordable threshold.* A ladder: a known value on one side and an exhaustible search on the
  other.

Detection: write the remaining range as an interval with both ends, state whether the upper end is effective,
and price it in core-hours before writing any proof text.

**Degenerate answer slot.** A statement `P ↔ x ∈ answer` is formally closed by `answer := {x | P x}`, and an
`O`-bound question by any large enough function. Reviewers judge whether the answer is more usable than the
definition. Detection: ask whether a reader could decide membership faster with your criterion than with the
definition. Prevention: a slot target needs a criterion that is decidable, finite-block or an explicit
formula, plus evidence that nothing simpler works.

**Someone else's corollary.** A problem that follows in one line from a theorem another group just proved is
not a target. The cross-link is useful to the trackers and should be reported with credit to the theorem's
authors; submitted as a solution it is demoted. A transfer is a target only when the transferred theorem is
your own.

**Famous-hard residue.** After the filters, most problems with zero or one submission are untouched because
they are hard in a way everyone recognises. Zero submissions is a signal only in combination with a positive
signature score.

## Signature scorecard

Score each signature 0–3 and write the evidence next to the number. The signatures are the proof shapes that
closed problems in the census ([chapter 1, section 5](01-reverse-engineering-solutions.md#5-the-five-proof-shapes)).

| Signature | 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| **S1 half-known independence or ZFC construction** | no published half | a related consistency result exists | one direction is published for this exact statement | one direction published *and* the needed forcing or combinatorial principle is in a pinned Lean library |
| **S2 usable answer slot** | no slot | slot exists, only the trivial filler is visible | a candidate criterion fits all known cases | criterion is decidable or finite-block and there is a route to show minimality |
| **S3 finite ladder** | no effective bound on one side | effective bound, cost unknown or above the compute budget | bounded gap priced under the compute budget | one rung already done with the same machinery |
| **S4 fresh upstream theorem** | none | a new library theorem is topically near | a reduction sketch exists | reduction sketched *and* the upstream theorem is your own or the claim is restricted to the reduction, labelled as such |
| **S5 single named gap** | no partial review | partial reviews exist | a public review names what was not checked | exactly one unchecked step, and it is engineering or a bounded lemma |

Add the standard feasibility checks, 0–2 each: a machine-measurable sub-goal exists; Lean is feasible without
`native_decide`; two independent routes exist (a proof direction and a disproof or counterexample search); the
compute fits.

**Decision rule.** Take a target when the signature total is at least 4, at least one signature scores 3, and
no feasibility check scores 0. Otherwise it waits in the catalogue with its scorecard, so nobody re-screens it
next week. Record dropped targets with the reason.

The scorecard skeleton is [templates/triage/scorecard.md](../templates/triage/scorecard.md), the brief skeleton
is [templates/brief/brief.md](../templates/brief/brief.md), and the triage prompt is
[prompts/triage.md](../prompts/triage.md). Keep the completed scorecard in the campaign directory as
`research/<N>/scorecard.md`.

## What each signature needs before a seat starts

| Signature | Inputs to assemble first | First measurable sub-goal |
|---|---|---|
| S1 | the published half with exact hypotheses; the list of principles under which each direction is known; the pinned toolkit from `python3 tools/forcing_fetch.py` ([chapter 6](06-lean-and-forcing-toolkits.md)) | the formal sentence, a `faithful` bridge to the upstream declaration, and the name of the single forcing or construction to build |
| S2 | every known case as a test table; the formal slot's exact type | a candidate criterion that reproduces the table, checked by a script |
| S3 | the known side with its certificate; a calibrated one-minute benchmark of the search | a priced plan: cores × hours, with the residue classes or cases minimised first |
| S4 | the upstream theorem's exact Lean statement and licence | a compiling reduction with `sorry` only at the upstream import boundary |
| S5 | the review's "Not checked" list, verbatim and fenced as quoted data | a reply that makes the reviewer's re-execution cheap: public CI, segment hashes, an independent replayer |

## Closing line and kill rule

A target leaves triage with four lines. A brief without them is not dispatched. They are the first block of
[templates/brief/brief.md](../templates/brief/brief.md) and the last block of
[templates/triage/scorecard.md](../templates/triage/scorecard.md).

```text
CLOSES:   <exact upstream declaration, e.g. Erdos1169.erdos_1169>, part <...>
LEAVES:   <what stays open if this succeeds>
MEASURE:  <the command whose output decides the sub-goal>
KILL:     <the specific finding that ends the campaign>, or 48 h without a frozen Gate-0 or architecture packet
```

The `KILL` line is written into `research/<N>/BLACKBOARD.md` as its first entry, so every seat reads it. A
lead that produces nothing is parked, not killed, and only after the minimum effort
([stop rules](03-optimal-multi-model-setup.md#stop-rules)).

A kill rule names a finding, not a feeling: "the bridge finds a full prior resolution", "the positive direction
needs a principle inconsistent with the target model", "`target ⇒ landmark` is proved for a named open
conjecture", "no formula fits all known values after the first round".

## Expectations

Plan for single-digit percentages. On a curated benchmark of 68 formalized open statements the best single
attempt resolved 31% with 72 hours each; the open set that remains after two months of public mining is harder
than that sample, and the easy signatures are being consumed. A campaign that ends with a sharp obstruction
note and a clean attempt log has paid for itself only if the next campaign reads them
([chapter 4](04-failure-modes-and-defenses.md)).

Next: [the multi-model setup](03-optimal-multi-model-setup.md).
