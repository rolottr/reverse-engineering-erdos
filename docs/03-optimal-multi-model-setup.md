# 3. The multi-model setup

Three model families, three agent CLIs, one shared blackboard per target, and a loop that does not end on the
first obstacle. Each choice below is tied to a measurement or to a declared winning pipeline in
[chapter 1](01-reverse-engineering-solutions.md). Install and login steps for each CLI are in
[chapter 8](08-quickstart-setups.md).

## The stack

| Family | Agent CLI | Role in the loop | Why this role |
|---|---|---|---|
| OpenAI (GPT-6.3 Astra) | Codex CLI (`codex`) | **Prover and Lean closer.** Long trajectories at the highest effort setting | Declared in 26 of 32 wins. 21 of 68 on the public benchmark as a single attempt, against 8 for the next configuration |
| Anthropic (Claude Opus 5.6, Claude Fable 5.2) | Claude Code (`claude`) | **Architect, literature bridge, rewriter, hostile referee.** Model-finding on set-theoretic targets | The public tracker's referees are Claude seats, so a Claude referee reproduces the check a submission will meet. Declared as discoverer of the forcing model on #1176 and #1167, and as rewriter and referee on #598 and #338 |
| Google (Gemini 4 Neon) | Antigravity CLI (`agy`) | **Falsifier, statement checker, compute driver.** Small-case attacks, counterexample search, blind back-translation | Declared as the reviewer of drafts on #592 and present in all three triad wins. A third family breaks ties between the other two |

Two rules sit above the table:

- **Family is the model's, not the CLI's.** The Antigravity CLI can run models from more than one family. A
  review counts as cross-family only when the reviewing *model* is from a different family than the authoring
  model.
- **Roles are defaults, not ranks.** The benchmark measures proving from a formal stub. It says nothing about
  refereeing or literature work. When a role fails the same gate twice, swap families for that role and log
  the swap.

## Topology: leaderless, with a blackboard

At an equal cost limit of $9,600 per statement on the public benchmark, a leaderless 32-agent swarm resolved
17 of 68 statements, one long trajectory 14, a manager tree 11, and 32 independent restarts 10. The design consequence is direct: agents
share state continuously, nobody relays messages, and nothing is restarted from zero.

```mermaid
flowchart LR
  subgraph T["one target, one blackboard"]
    direction LR
    BB[("research/#lt;N#gt;/BLACKBOARD.md<br/>KNOWN · TEMPLATE · CLAIM · REFUTED · SURVIVED · GAP · CLOSED · KILL")]
    P1["Prover A<br/>Codex · positive/"] <--> BB
    P2["Prover B<br/>Codex · negative/"] <--> BB
    F["Falsifier<br/>agy · small cases, search"] <--> BB
    L["Bridge<br/>Claude · published half, prior work"] <--> BB
    R["Referees<br/>Claude · blind in the loop, hostile before release"] --> BB
  end
  H["Person or coordinator:<br/>target, budget, release"] -. sets .-> T
  T --> G["Gates G1–G7"]
  G --> X["Release, held for a person"]
```

The coordinator sets the target and the budget and takes no part in the inner loop. Agents read the blackboard
before every step and append to it after every step.

### The campaign workspace

One directory per target. Everything in it is private to the campaign.

```text
research/
  attempts.tsv                one row per attempt, kept or reverted (written by tools/attempts.py)
  <N>/
    prior_work.json           the dated 20-source result, and the baseline for the release-day diff
    prior_work.md             the same result as a table to read
    prior_work_verdict.md     the bridge's reading of the G1 table
    prior_work_release.json   the release-day rerun, diffed against the baseline (G7)
    prior_work_release.md     the same rerun as a table to read
    scorecard.md              the triage scorecard with the four closing lines
    statement_check.md        the G2 note: bridge, witnesses, blind back-translation
    BLACKBOARD.md             the event stream described below
    LEMMA_MAP.md              which claim rests on which
    packet/                   a verifier, its inputs and gate0_receipt.json (G4)
    search_<name>.md          one record per counterexample search (G3)
    pathways_<YYYY-MM-DD>.md  new routes mapped after a recorded barrier
    positive/                 the file that owes the statement
    negative/                 the file that owes its negation
    reviews/                  one file per review
    obstructions/             one obstruction note per parked route, linked from its GAP entry
    round_<k>_<family>.md     one round note per seat and round
work/                         scratch
vendor-cache/                 pinned third-party snapshots, read-only
```

`research/`, `work/` and `vendor-cache/` are ignored by git in this repository and stay in a private campaign
branch or directory. They never enter a public result repository: a release is assembled from
[templates/result-repo/](../templates/result-repo/README.md) and contains only the finished direction.
Skeletons for `BLACKBOARD.md`, `LEMMA_MAP.md` and `attempts.tsv` are in
[templates/blackboard/](../templates/blackboard/README.md); for `scorecard.md` in
[templates/triage/](../templates/triage/scorecard.md); for `packet/` in
[templates/packet/](../templates/packet/README.md).

`research/attempts.tsv` has twelve columns, in this order: `date`, `lane`, `problem`, `hypothesis`,
`what_was_run`, `result`, `kept_or_reverted`, `commit`, `stage`, `route`, `outcome`, `duration_sec`.

### Blackboard grammar

One file per target, `research/<N>/BLACKBOARD.md`. Append-only; one entry per event; newest at the bottom.
Every entry starts with a bracketed header: tag and two-digit serial, UTC time, role.

```text
[KNOWN-nn    | YYYY-MM-DDTHH:MMZ | role]  <statement>  SOURCE <citation with exact hypotheses>
[TEMPLATE-nn | YYYY-MM-DDTHH:MMZ | role]  <published proof pattern that might transfer>  SOURCE <citation>
[CLAIM-nn    | YYYY-MM-DDTHH:MMZ | role]  <lemma statement>  EVIDENCE <file or commit>
[REFUTED-nn  | YYYY-MM-DDTHH:MMZ | role]  Ref: CLAIM-nn.  WITNESS <file>              a counterexample or a failed check
[SURVIVED-nn | YYYY-MM-DDTHH:MMZ | role]  Ref: CLAIM-nn.  CHECK <command and receipt>  attacked and still standing
[GAP-nn      | YYYY-MM-DDTHH:MMZ | role]  <what is missing>  FROM <referee or gate>     the next round's first task
[CLOSED-nn   | YYYY-MM-DDTHH:MMZ | role]  Ref: GAP-nn.  BY <the CLAIM-nn that survived>
[KILL-nn     | YYYY-MM-DDTHH:MMZ | role]  <the stop rule that fired, with its evidence>
```

`role` is family and seat, for example `openai/prover-a`. There are exactly these eight tags.

- A `CLAIM` is not a foundation until it has a `SURVIVED` entry from a different seat.
- A `GAP` is not closed by prose. It is closed by a `CLOSED` entry that points to a `CLAIM` that survived.
- `KILL` is the only terminal state. There is no separate "obstructed" state: an obstruction on one route is
  a `GAP` with an obstruction note, and the campaign continues on another route until a stop rule writes
  `KILL`.

The protocol for seats is [prompts/blackboard-protocol.md](../prompts/blackboard-protocol.md).

## The loop

| Round | Length | What happens | Exit |
|---|---|---|---|
| **R0** | ≤ 30 min | G1 prior work. Bridge writes the template memo and the known half. G2 statement check: bridge to the upstream declaration, non-vacuity witnesses, blind back-translation. G3: the falsifier runs a bounded small-case and counterexample hunt before any proof text. Both provers receive their stub, the blackboard and the memo | G1–G3 pass, or the target returns to triage |
| **R1 … Rk** | ≤ 4 h each | One prover works `positive/`, the other `negative/`. Falsifier attacks every new `CLAIM`. The blind referee reviews whatever is frozen and returns `no-objection` or `objection`. Every `GAP` is the first task of the next round for both provers | a frozen packet with no open `GAP` |
| **Freeze** | | G4: Gate 0 on every verifier. G5: architecture freeze and one cross-family blind review of the architecture. Only then multi-seat Lean, ending in G6 | each gate prints `RESULT: PASS`; G5 returns `no-objection` |
| **Pre-release review** | | The hostile verifier, blind to the in-loop reviews, writes the five-section review and one of `VERIFIED`, `PARTIAL`, `UNVERIFIED`, `REFUTED` | `VERIFIED`, with every "Not checked" item accepted or closed |
| **Release** | | G7: release hygiene check and the release-day prior-work rerun against the baseline; then a person decides | [chapter 7](07-verification-and-publishing.md) |
| **Repair** | ≤ 24 h per round, 2 rounds budgeted | After any verdict below `VERIFIED`, internal or external, the reviewer's "Not checked" list is converted line by line into `GAP` entries | reviewer's list is empty |

Three properties make this loop different from a single pass:

1. **A round ends in a `GAP` list, not a verdict.** In the public record at least 9 of 36 winning problems
   show a review follow-up: on 5 the verdict was raised, on 4 the submission was revised or strengthened with
   the verdict unchanged. On one, the repository log shows 38 commits of Lean formalization in the three and
   a half hours after an `UNVERIFIED` verdict, by treating the review as a task list
   ([chapter 1, section 9](01-reverse-engineering-solutions.md#9-what-the-review-checks-and-how-winners-use-it)).
2. **Both directions stay open.** One prover owes the statement, the other its exact negation, in separate
   files. On set-theoretic targets the second direction is often independence: a model where the statement
   fails, paired with a published consistency result.
3. **The referee is in the loop, not after it.** A review is cheap compared with a prover round and finds the
   gap while the prover's context is still warm.

### The two stubs

The stub template is [templates/dual-stub/DualTarget.lean.tmpl](../templates/dual-stub/DualTarget.lean.tmpl).
It is a `.lean.tmpl` placeholder, not a Lean source file: it holds a proof hole for the statement and a proof
hole for its negation, and a Lean file containing both would prove `False`. No file with the suffix `.lean` in
this repository or in a result repository contains a hole.

Materialize the template into two separate files before any proof step, one per direction, and delete the
other direction's stub from each:

```text
research/<N>/positive/Target.lean      owes  P     where P is the type of the upstream declaration
research/<N>/negative/Disproof.lean    owes  ¬ P   exactly the negation, outermost quantifier included
```

Worked example, problem #1169. The upstream file is `FormalConjectures/ErdosProblems/1169.lean`; its namespace
is `Erdos1169` and its declaration is `Erdos1169.erdos_1169`. Both files import the pinned upstream module and
take the statement from the upstream constant, so it cannot be restated by accident:

```lean
-- research/1169/positive/Target.lean
import FormalConjectures.ErdosProblems.«1169»

theorem target : type_of% @Erdos1169.erdos_1169 := by
  -- the positive seat's proof replaces this line
```

```lean
-- research/1169/negative/Disproof.lean
import FormalConjectures.ErdosProblems.«1169»

theorem target_disproof : ¬ (type_of% @Erdos1169.erdos_1169) := by
  -- the negative seat's proof replaces this line
```

Rules for the two files:

- Each file has one owner and one goal. A seat never imports the other direction's file.
- The general pattern is `Erdos<N>.erdos_<N>` with `import FormalConjectures.ErdosProblems.«N»`. Parts and
  variants have their own declarations (`Erdos<N>.erdos_<N>.parts.i`, `Erdos<N>.erdos_<N>.variants.<name>`);
  name the exact one in the closing line.
- When one direction closes, the other directory is deleted before packaging. Only the finished, hole-free
  direction is promoted to [templates/result-repo/](../templates/result-repo/README.md), whose
  `Challenge.lean.tmpl` is materialized the same way and whose `UpstreamCheck.lean` contains no hole at any
  time.
- The Lean gate accepts either direction: `--bridge-target Erdos1169.erdos_1169`, with `--bridge-refutes` for
  the disproof, and `--answer` when the upstream statement has an `answer(sorry)` slot
  ([AGENTS.md](../AGENTS.md#the-workflow), [tools/README.md](../tools/README.md)).

## Roles, tiers and effort

"Tier" in this table is the seat tier (0 to 3, cost and capability of the seat). It is unrelated to the
catalogue's tractability tiers A to D.

| Role | Tier | Family | Effort | Count per target | Context |
|---|:---:|---|---|:---:|---|
| Prover | 3 | OpenAI | highest available | 2 (one per direction) | formal file, blackboard, template memo; no history dumps |
| Bridge | 3, short turns | Anthropic | high | 1 | prior-work table, cited papers, the known-half ledger |
| Falsifier | 2 | Google | high | 1 | one claim at a time, with the definitions it uses |
| Blind referee (in the loop) | 3 | Anthropic, never the author's family | high | 1 per round | statement, definitions, proof, verifier and its receipt; never the author's verdict |
| Hostile verifier (before release) | 3 | never the author's family | high | 1, blind to the in-loop reviews | the frozen packet and the pinned upstream source; no earlier review, no author verdict |
| Statement checker | 2 | not the author's family | medium | 1 | the Lean statement and definitions only |
| Lean grinder | 2 | OpenAI | medium | 1, after the architecture freezes | frozen statement, one lemma at a time |
| Scribe, prior-work reader | 1 | any | low | on demand | the files it is given |
| Polling, builds, gates, diffs | 0 | none: scripts | | | |

When a prover is from the Anthropic family (model-finding on forcing targets), the referee moves to OpenAI or
Google. The constraint is on the pair, not on the family.

**Escalate** when a job fails the same gate twice for the same reason, when it needs a new idea, or when the
claim is about to leave the repository. **De-escalate** when the statement is fixed and the rest is mechanical.

## The brief

A seat knows only what its brief says. Every brief has seven parts, in this order; the skeleton is
[templates/brief/brief.md](../templates/brief/brief.md):

```text
1. CLOSES / LEAVES   the exact upstream declaration and what stays open on success
2. KNOWN             research/<N>/prior_work.md (dated); research/<N>/BLACKBOARD.md; attempt rows for N
3. SUB-GOAL          one measurable goal and the command that decides it
4. DIRECTION         which directory this seat owns (positive/ or negative/), and that the other is live
5. PERSISTENCE       you have hours and a large budget. A missing library theorem is a task, not a wall.
                     Do not conclude infeasibility before the minimum effort below is spent.
6. STOP              the kill rule from triage, verbatim
7. OUTPUT            files to write, blackboard entries to append, the attempt row, the evidence label
```

Part 5 is not decoration. The benchmark harness that produced the best measured results tells the agent that
its sense of infeasibility is miscalibrated and that it has resources for proofs of tens of thousands of lines.
Without that clause, a capable model writes an articulate obstruction memo at the first difficulty. Role
briefs are in [prompts/](../prompts/README.md): [triage](../prompts/triage.md),
[proving round](../prompts/proving-round.md), [counterexample hunt](../prompts/counterexample-hunt.md),
[statement check](../prompts/statement-check.md) and the two referee prompts below.

Briefs never contain: the author's own verdict (for a reviewer), unfenced text fetched from the web, or the
history of other targets.

### Two referees, two contracts

Review happens twice, with different prompts and different outputs. Both reviewers are from a model family
other than the author's, and neither sees the author's verdict.

| | In-loop blind referee | Pre-release hostile verifier |
|---|---|---|
| Prompt | [prompts/blind-referee.md](../prompts/blind-referee.md) | [prompts/hostile-verifier.md](../prompts/hostile-verifier.md) |
| When | every round, on whatever is frozen; and once on the architecture (G5) | once, after G4 and G6 have passed and the blind referee has returned `no-objection`, before release |
| Sees | statement, definitions, proof, verifier, receipts | the frozen packet and the pinned upstream source; not the in-loop reviews |
| Returns | `no-objection` or `objection`, with classified findings and a "what I did not check" list | the five sections *the claim*, *what we checked*, *not checked*, *context*, *verdict*; verdict is one of `VERIFIED`, `PARTIAL`, `UNVERIFIED`, `REFUTED` |
| Recorded | review file in `research/<N>/reviews/`; attempt row with `--stage review --outcome no-objection` or `--outcome objection` | review file in `research/<N>/reviews/`; the verdict word in the attempt row's `--result` |
| Then | each objection and each unchecked item becomes a `GAP` | each "Not checked" item becomes a `GAP`; anything below `VERIFIED` starts a repair round |

```sh
python3 tools/attempts.py add --problem 1169 --seat referee-1 --family anthropic \
  --hypothesis "frozen packet at COMMIT has no gap" --run "prompts/blind-referee.md on COMMIT" \
  --result "two gaps in Lemma 3, listed in research/1169/reviews/r2_anthropic.md" --kept yes --commit COMMIT \
  --stage review --route R1 --outcome objection --duration-sec 3600
```

The campaign exits review on a `no-objection` from the blind referee followed by `VERIFIED` from the hostile
verifier on the same frozen commit. `no-objection` is not a proof and `VERIFIED` is not peer review; both
state their own limits.

## Stop rules

A stop rule protects the budget from a dead target. A minimum-effort rule protects a live target from an early
exit. Both are needed; the second is the one usually missing.

The four rules, in the wording used everywhere in this repository:

1. **Round length.** A round is at most 4 hours.
2. **Minimum effort.** At least 3 rounds or 12 prover-hours before parking a Tier-A or Tier-B lead. The only
   immediate overrides are closure and a fatal obstruction.
3. **Kill.** Kill at 48 hours without a frozen Gate-0 or architecture packet.
4. **Freeze before scale.** An architecture freeze is required before multi-seat Lean.

What the words mean:

- **Parking** sets one lead aside and keeps the target. It is written as a `GAP` with an obstruction note
  (what was tried, why it fails, what would have to be true for the route to work) and is input to the next
  round. After the minimum is spent, a lead is parked when its last three rounds added no `SURVIVED` entry. A
  reduction that survived the falsifier is the opposite of a reason to park: it promotes the lead to the next
  round.
- **Closure** is the target closing publicly, by anyone, or the bridge finding a full prior resolution of the
  exact part. Credit it, report the link, write `KILL`, and stand down the same day.
- **A fatal obstruction** is a finding that makes the closing line unreachable whatever the effort: a proof of
  `target ⇒ landmark` for a named open conjecture
  ([F2](02-problem-selection-and-triage.md#the-traps-that-pass-a-naive-search)), found mid-run, or the kill
  finding written in the brief. A proof of `landmark ⇒ target` is not one. Neither is a missing library
  theorem, a failed tactic or a seat's sense that the target is hard.
- **`KILL`** ends the campaign on the target and is the only terminal blackboard state. It is written for
  closure, for a fatal obstruction, and at 48 hours without a frozen Gate-0 or architecture packet.
- **Seat-level stop.** Inside a round, a seat stops and writes a `GAP` when two consecutive attempts fail for
  the same structural reason, or when its sub-goal turns out to be at least as hard as the target. That ends
  the seat's attempt, not the lead.

## Budget

**Unit.** Seat-hours per tier per day. Providers meter in tokens, requests, rolling windows or dollars; wall
time per seat is the one measure every CLI shares.

**Where it goes.** A seat re-reads its context on every call:

```text
cost per seat-hour ≈ calls per hour × (context tokens × input price + output tokens × output price)
```

- Context multiplies everything. Give each seat the closing line, the blackboard and the files it names.
- Polling is pure overhead. A seat that checks a build every minute makes sixty calls an hour that produce
  nothing. Start long work detached and make one blocking wait, or end the turn. Polling is tier 0.
- Restarts waste the most. Independent restarts were the worst configuration measured at equal budget. Resume
  from the blackboard and the attempt log.

**Shape of a campaign.** For one target over 72 hours, a workable split of tier-3 seat-hours is about 60% to
the two provers, 15% to the referees, 15% to the bridge and falsifier, and 10% held back for repair rounds
after an external verdict. A campaign that has spent its repair reserve before submission has no way to use
the reviewer's list.

**Scale reference.** The public benchmark capped each default attempt at $300 and 72 hours of working time.
Its scaling runs set a cost limit of $9,600 per statement in five of six configurations (32 × $300) and
$16,800 in the sixth (14 × $1,200)
([chapter 1, section 8](01-reverse-engineering-solutions.md#8-benchmark-calibration)). These are limits, not
measured spend. A subscription plan changes the unit, not the arithmetic: convert to a share of the usage
window per seat-hour and cap each tier.

**Admission.** Before starting a seat, check the tier's remaining cap and the provider's current usage. A
warning holds new starts; it does not stop running seats. Log every attempt, kept or reverted:

```sh
python3 tools/attempts.py add --problem N --seat prover-a --family openai \
  --hypothesis "..." --run "..." --result "..." --kept yes --commit SHA \
  --stage proving --route R1 --outcome pass --duration-sec 5400
python3 tools/efficiency.py --problem N
```

`--seat` and `--family` together fill the `lane` column. `tools/attempts.py` writes `research/attempts.tsv`
unless `--file` names another path.

## Compute rails

- **Lean builds are serialized.** One build at a time per host, behind a shared lock file, pinned to a fixed
  CPU set, with `LEAN_NUM_THREADS=1` and a memory cap. Mathlib builds need several GB each; two in parallel on
  a laptop stall both and everything else.
- **Lean builds run on a dedicated Linux compute host**, not on the machine running the agent CLIs. With one
  build lock, run at most two targets at once.
- **Verifiers are small.** Gate 0 verifiers run in at most 10 seconds on one core within 2 GB. Anything larger
  is a compute job with a recorded command line, a budget and an output hash.
- **Third-party code is data.** Pinned library snapshots are read-only. Never run scripts from a fetched
  repository; build only your own project that vendors the files you need, with their licence and `NOTICE`
  ([chapter 6](06-lean-and-forcing-toolkits.md)).

```sh
flock "$LEAN_LOCK" taskset -c "$LEAN_CPUS" env LEAN_NUM_THREADS=1 lake build Target
```

## Smaller and degraded setups

| Setup | What changes | What you lose |
|---|---|---|
| **Triad** (the default above) | | |
| **Dual** (prover family + one other) | the second family is bridge, falsifier and referee in separate contexts, with the second referee blind to the first | the tie-breaking third view; two referees of one family have correlated errors |
| **Single family** | author and checkers are separate instances with separate contexts; add a second kernel and a mutation control to the Lean evidence | cross-family review. Label results `claimed` until another family or a person has read them |
| **A family's quota runs out mid-campaign** | pause the roles that family held; do not reassign its reviews to the author's family | time. The alternative is a review that silently checks itself |

Single-family pipelines did win in the census, and each of them separated the author from the checker by
context. The tracker's own review of one such result states the limit: readers from one model have errors
that may be correlated.

## One page of configuration

```yaml
target: 1169                      # one of at most two active targets
closes: Erdos1169.erdos_1169
import: FormalConjectures.ErdosProblems.«1169»
workspace: research/1169          # layout: "The campaign workspace" above
round_max_hours: 4
minimum_effort: {rounds: 3, prover_hours: 12}        # before parking a lead
kill_after: {hours_without_frozen_packet: 48}
roles:
  prover-a:  {cli: codex,  family: openai,    effort: max,  owns: positive/Target.lean,    tier: 3}
  prover-b:  {cli: codex,  family: openai,    effort: max,  owns: negative/Disproof.lean,  tier: 3}
  bridge:    {cli: claude, family: anthropic, effort: high, tier: 3}
  falsifier: {cli: agy,    family: google,    effort: high, tier: 2}
  referee-1: {cli: claude, family: anthropic, effort: high, tier: 3, prompt: prompts/blind-referee.md}
  referee-2: {cli: claude, family: anthropic, effort: high, tier: 3, prompt: prompts/hostile-verifier.md, blind_to: referee-1}
lean: {lock: $LEAN_LOCK, cpus: $LEAN_CPUS, threads: 1}
caps: {tier3_seat_hours_per_day: 40, repair_reserve: 0.10}
```

This block is a planning sheet for people; no tool in this repository reads it. The numbers are a starting
point. `tools/efficiency.py` reads `research/attempts.tsv` and prints, for each problem and route, the number
of attempts, the number kept, the summed `duration_sec`, kept attempts per hour, and the count of each
outcome; `--stage` restricts it to one stage and `--json` prints the same rows as JSON. It computes nothing
else. Compare routes on those columns and change one parameter at a time.

Next: [what goes wrong](04-failure-modes-and-defenses.md).
