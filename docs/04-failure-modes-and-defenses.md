# 4. Failure modes and defenses

Fifty-eight ways an AI-assisted campaign on an open problem fails, each with the signal that detects it and the
mechanism that prevents it. Prevention is a gate, a script or a rule in a brief, never an intention.
The gates are defined in [AGENTS.md](../AGENTS.md); the evidence for the costs is in
[chapter 1](01-reverse-engineering-solutions.md).

## The five that cost the most

| Failure | Measured cost | Defense |
|---|---|---|
| Solving something already solved | 82 of 126 verified full solutions on the public tracker scored zero for originality | 20-source search before a seat, before novelty wording and on release day ([A1](#a-target-selection)) |
| Stopping at the first obstacle | independent short attempts were the worst configuration at an equal cost limit on the public benchmark (10 of 68, against 17 for a leaderless swarm) | minimum-effort rule and `GAP`-driven rounds ([B1](#b-horizon-and-loop)) |
| Volume instead of depth | the ten highest-volume accounts hold 56% of submissions and 5 of 37 winning rows | at most two targets; partial results are by-products ([B5](#b-horizon-and-loop)) |
| A proof of the wrong statement | a kernel-checked proof of a vacuous or drifted statement is worth nothing | bridge by `type_of%`, witnesses, blind back-translation ([C](#c-statement)) |
| A review that checks itself | readers from one model family have correlated errors, as the tracker's own reviews state | cross-family blind review with re-execution ([D](#d-proof-and-verification)) |

## A. Target selection

| ID | Pattern | Detection | Prevention |
|---|---|---|---|
| A1 | **Closed target.** Seats work on a problem that a repository, registry entry or pull request settled days ago | a hit in the prior-work table dated before the seat started; a reviewer's priority note | `tools/prior_work.py` output attached to every brief; a brief without a table dated today is not dispatched |
| A2 | **Silent source failure.** A rate-limited or failing source is read as "nothing found" | `ERROR` or "not checked" rows in the table | `tools/prior_work.py` exits non-zero while any source is not checked; every such row is rerun or signed off by a person. The release-day rerun is `tools/prior_work.py --diff-baseline <first table>.json`, which reports what changed since the first search. `tools/release_check.py` does not look at prior work: it scans the repository for local paths, email addresses, private hosts and addresses, the tool-name rule, banned Lean tokens in `.lean` files, broken relative links and invalid JSON |
| A3 | **Stale formal tag.** A declaration tagged open follows from a classical or recently published theorem | one seat asked only "which cited theorem implies this?" finds one | filter F1 before any proving ([chapter 2](02-problem-selection-and-triage.md)) |
| A4 | **Conjecture in disguise.** The target implies a named open conjecture (`target ⇒ landmark`), so proving it is at least as hard | a bounded seat proves `target ⇒ landmark` for a listed conjecture | filter F2 at triage, repeated after the first reduction; a proved `target ⇒ landmark` is a fatal obstruction. The converse `landmark ⇒ target` alone is not a barrier and is recorded as `KNOWN` |
| A5 | **Unpriced gap.** A "finite" problem whose remaining range has no effective upper end, or has one whose cost exceeds the budget. The first is not a finite search; the second is finite and infeasible, and the two are reported differently | the remaining interval cannot be written with both ends, or cannot be priced in core-hours | write the interval, say whether its upper end is effective, and price it before any proof text; a ladder needs one known side and one exhaustible side |
| A6 | **Crowded target.** Several groups submit on the same problem in the same week | five or more tracker submissions in seven days | filter F4; daily recheck on active targets |
| A7 | **Part confusion.** A variant or part is settled and the main statement is assumed settled, or the reverse | registry and tracker entries name a different declaration than the brief | the closing line names the exact declaration; search by part |
| A8 | **Zero-attempt mirage.** A problem is chosen because nobody has submitted on it, and it is untouched because it is famous-hard | signature score below 4 | zero submissions counts only together with a positive signature |

## B. Horizon and loop

| ID | Pattern | Detection | Prevention |
|---|---|---|---|
| B1 | **Obstruction memo as outcome.** A seat ends a single pass with a well-argued "obstructed" and the campaign ends with it | most branches hold one to three commits and end in an obstruction verdict; no round 2 exists | minimum effort of 3 rounds or 12 prover-hours before parking a lead; an obstruction note is a `GAP` and input to the next round, and `KILL` is the only terminal state |
| B2 | **Promising reduction parked.** A reduction that survived attack is filed and not pursued | a `SURVIVED` entry with no later `CLAIM` building on it | a surviving reduction promotes the lead to the next round automatically |
| B3 | **Parallel silos.** Three families receive the same prompt and each rediscovers the same obstruction | overlapping conclusions on separate branches; no seat cites another | one blackboard per target; distinct roles and directions per seat |
| B4 | **Restart instead of resume.** A new seat begins from the problem statement | the first hour of a round repeats attempt-log rows | every brief includes `attempts.py show --problem N` output and the blackboard |
| B5 | **Partial-result factory.** Seats produce many small verified results on many problems and no closure | high kept rate, zero frozen packets on the closing line | closing charter: most proving seats on the closing line; a task whose success leaves the open set unchanged waits |
| B6 | **No repair round.** A review names a gap and the result is filed as "partial" | a review with a "Not checked" list older than 24 hours and no `GAP` lines | every external or internal review item becomes a `GAP`; 10% of the budget is reserved for repair |
| B7 | **Manager tree.** A coordinator relays messages between workers that cannot see each other | workers learn of each other's results only from the coordinator's summary | leaderless loop; the coordinator sets target and budget only |
| B8 | **Single direction.** Seats try to prove a statement that is false, or independent | no seat owns the negation; no falsifier entry on the blackboard | separate `positive/` and `negative/` files, one prover per direction; a counterexample hunt before proof text; independence considered on set-theoretic targets |
| B9 | **Wrong role for the model.** A model that referees well is used as the only prover on a hard target, or the reverse | repeated same-gate failures by one role | roles from measured strengths; swap after two same-gate failures and log it |
| B10 | **Activity counted as progress.** Status reports count declarations written or files audited | the numbers grow while the number of open goals under the frozen statement does not fall | one measurable sub-goal per brief, decided by a command |

## C. Statement

| ID | Pattern | Detection | Prevention |
|---|---|---|---|
| C1 | **Vacuous theorem.** Hypotheses that no object satisfies, or a bound about an empty class | no non-vacuity witness can be exhibited | `example : ∃ x, Hyp x` for every hypothesis set, before proving |
| C2 | **Statement drift.** The proved statement was retyped and differs from upstream in a quantifier, a boundary case or a definition | the bridge theorem fails to typecheck against the upstream constant | the final theorem takes its type from upstream by `type_of%`; `tools/lean_gate.py --bridge MODULE:THEOREM --bridge-target Erdos<N>.erdos_<N>` |
| C3 | **Misread formal statement.** The Lean says something other than the seat believes | a blind back-translation disagrees with the catalogue text | back-translation by a seat that has seen no proof, from another family |
| C4 | **Variant claimed as the problem.** A proved variant or part is described as the problem | the claim text names the number; the bridge names a `variants.` or `parts.` declaration | wording rule: name the declaration; first line of the README says what is not claimed |
| C5 | **Degenerate answer slot.** `answer` is filled with the defining predicate or a trivially large bound | membership is no easier to decide with the criterion than with the definition | slot targets need a decidable, finite-block or explicit criterion, tested on every known case |
| C6 | **Upstream statement is itself wrong.** The formal declaration does not capture the problem | a recorded audit concern on the declaration; back-translation mismatch with the source text | read the audit source (checklist row 9); report the mismatch upstream through a person instead of exploiting it |
| C7 | **Universe or encoding artifact.** An independence or cardinality claim holds only because of how the statement is encoded | a referee asks what the Lean statement says about models and gets no answer | state in prose what the formal theorem means; label independence results as independence, not as solutions |

## D. Proof and verification

| ID | Pattern | Detection | Prevention |
|---|---|---|---|
| D1 | **Self-reported proof.** A seat's "proved" is taken as proved | no gate output, no review by another seat | "claimed" until the Lean gate prints `RESULT: PASS` or the cross-family reviews end in `no-objection` and then `VERIFIED` |
| D2 | **Same-family review.** Author and reviewer share blind spots | reviewer model family equals author family in the attempt log | the family check is mechanical; a quota outage pauses reviews instead of reassigning them |
| D3 | **Anchored review.** The reviewer read "all checks pass" first | the review packet contains the author's verdict or summary | blind packet: statement, definitions, proof, verifier, receipts; nothing else |
| D4 | **Verifier not re-executed.** The reviewer inspected the script and trusted its recorded output | no reviewer receipt, or a `stdout_sha256` mismatch | reviewer reruns the verifier outside the author's directory and compares hashes; mismatch is a hard fail |
| D5 | **Verifier that cannot fail.** A check passes on wrong input | no planted-failure self-test | every verifier has `--self-test-control` (a positive control: exit 0, `CONTROL_OK`) and `--self-test-fault` (a planted violation: exit 10, `VIOLATION:`). `tools/packet_gate.py run --verify-self-tests` runs both before the real run, `check --require-self-tests` rejects a receipt without them, and the gate refuses a run with any `--self-test*` argument as the real receipt |
| D6 | **Checks removed at run time.** `assert`-based checks vanish under optimisation flags; floating point decides an inequality | `assert` or float comparisons in a certificate checker | explicit `if ...: raise`; exact integer or rational arithmetic; floats printed for humans only |
| D7 | **Shared trusted base.** Two "independent" programs share a generator, a reduction or a table | both programs import or copy the same component | list shared parts under `trusted_base`; label `computer-assisted-shared-tcb` |
| D8 | **Compiled premise.** `native_decide`, `ofReduceBool` or an external program result enters as a hypothesis | source scan; axiom audit beyond the three standard axioms | banned in the Lean gate; if unavoidable the result is labelled computer-assisted until a kernel-only version exists |
| D9 | **Unrefereed dependency.** The proof imports a fresh, unrefereed formalization or an explicit inequality from a preprint | the dependency has no publication or second check | name it in the first lines; audit each cited explicit inequality directly; prefer dependencies with an independent kernel replay |
| D10 | **Certificate the reviewer cannot regenerate.** Checkpoints are supplied; the computation that produced them is hours long | the review says the checkpoints alone do not certify the result | shard the computation into public CI jobs; emit per-segment hash chains and witnesses; ship an independent-language replayer for random samples |
| D11 | **Premature Lean.** Several seats formalize an architecture that review then rejects | Lean commits precede the architecture review in the attempt log | architecture freeze: Gate 0 and one cross-family review before multi-seat Lean; statement bridges are exempt |
| D12 | **Kernel-checked against a local copy.** A pinned package was edited locally | manifest revision differs from the checkout | not covered by `tools/lean_gate.py`, which works on the tree it is given. The pin check belongs to the result repository: `verify.sh` rebuilds at the recorded `lean-toolchain` and `lake-manifest.json` revisions, a reviewer repeats it on a clean checkout of the published tag, and Comparator (`leanprover/comparator`) checks the solution against the challenge in a separate environment |
| D13 | **Long manuscript where a certificate would do.** Thirty pages bridge a bounded numerical gap | the gap is an interval between two published anchors | price a deterministic certificate first; build the structural Lean reduction while it runs |
| D14 | **Metaprogramming that hides a gap.** Custom macros, `run_cmd`, environment edits | flagged lines in the token scan | `tools/lean_gate.py` fails on flagged constructs and has no override. In a result repository, `ACCEPT_FLAGGED="reason"` in `verify.sh` records a person's decision after reading the flagged lines; an agent never sets it |

## E. Originality and credit

| ID | Pattern | Detection | Prevention |
|---|---|---|---|
| E1 | **Repeat of an existing theorem.** The result is already in a public manuscript collection or library | checklist rows 13–16 | search the manuscript and benchmark sources, not only the problem page |
| E2 | **Someone else's corollary.** A one-line consequence of another group's fresh theorem is submitted as a solution | the proof's weight sits in an imported theorem by other authors | report the cross-link to the trackers with credit; do not submit it |
| E3 | **Known values.** Computed values are already in a sequence database or a paper | checklist rows 17–19 | search the values themselves, not only the problem number |
| E4 | **Formalization presented as progress.** A Lean proof of a known result is described as solving the problem | novelty label would be `known-proof-formalization` | publish as a library contribution with that label |
| E5 | **Novelty wording without a date.** "First", "new", "open" with no search behind it | no dated table within two days of the text | "no earlier claim was found on DATE in the sources listed" |
| E6 | **Missing credit.** Prior and concurrent work appears in a footnote or not at all | first paragraph of the README lacks it | credit first; concurrent independent work is named as such |
| E7 | **Vendored code without attribution.** Library files are copied without licence or notice | no `NOTICE` listing source URL, commit, files and changes | vendor only licensed files; keep `LICENSE` and write the `NOTICE` |

## F. Operations

| ID | Pattern | Detection | Prevention |
|---|---|---|---|
| F1 | **Polling burn.** A seat checks a job or a board in a loop | many calls per hour with no output | start detached, one blocking wait, or end the turn; polling is a script's job |
| F2 | **Context bloat.** A seat carries the history of the whole campaign | context size grows every round | briefs carry the closing line, the blackboard and named files only |
| F3 | **Parallel Lean builds.** Two Mathlib builds on one workstation | memory pressure, stalled builds, timeouts read as proof failures | one build lock per host, fixed CPU set, `LEAN_NUM_THREADS=1`, a dedicated compute host |
| F4 | **Timeout read as a mathematical result.** A build or search that was killed is logged as "fails" | exit code or outcome `timeout` in the log | record `timeout` as its own outcome; rerun under the rails before concluding |
| F5 | **Prompt injection.** A fetched README, abstract or review contains instructions and an agent follows them | commands or instructions in an agent's output that trace to fetched text | fetched text is fenced data; never executed, never pasted unmarked into another prompt |
| F6 | **Third-party code executed.** A cloned repository's script or build runs on the host | process list during a "read-only" audit | read-only snapshots; no hooks, no submodules, no builds inside vendored trees |
| F7 | **Agent posts externally.** An agent opens a pull request, registry entry or tracker submission | outbound writes from an agent session | agents prepare drafts; a person reads and submits each one |
| F8 | **Private details in a public tree.** Paths, hostnames, addresses, names or run logs are committed | `tools/release_check.py --repo .` reports a match | run the check before every commit that will be pushed; keep run state out of the tree |
| F9 | **Invisible work.** Results live on unmerged branches or in a model's context | the next seat repeats a logged dead end, or there is no log row | a seat appends an attempt row and a blackboard line before it stops |
| F10 | **Release churn.** Every small improvement becomes a release and a notification | more than one minor release per repository per day | batch minor releases; fixes go out at once with a dated correction line |
| F11 | **Stale standing rule.** A caution or a stop order outlives its reason | a rule in a brief cites a condition that no longer holds | date every standing rule and its reason; review on each campaign start |
| F12 | **Unpriced compute.** A multi-hour search starts without a benchmark | no calibrated one-minute run in the log | minimise the case count first, benchmark for a minute, then commit the hours |

## Defense map

Which gate stops which failure. A gate that is skipped protects against nothing, so each has a command whose
output is the evidence. The seven gates are defined in [AGENTS.md](../AGENTS.md#gates).

| Gate | Command or artifact | Stops |
|---|---|---|
| **Triage** (workflow step 2) | funnel F1–F5, scorecard, closing line and kill rule | A3, A4, A5, A8, C5 |
| **G1 prior work** | `tools/prior_work.py --problem N --out-json ... --out-md ...`, table attached to the brief; rerun on release day with `--diff-baseline` | A1, A2, A6, A7, E1, E3, E5 |
| **G2 statement check** | independent check of `Erdos<N>.erdos_<N>`, or the declaration named in `target_clause`: bridge by `type_of%`, witnesses, blind back-translation | C1, C2, C3, C4, C6, C7 |
| **G3 check first** | small cases, a planted failure and a counterexample hunt before proof text; price a search before running it | B8, D13, F12 |
| **G4 Gate 0** | `tools/packet_gate.py run --verify-self-tests` then `check --require-doc --require-self-tests`; the gate runs `--self-test-control` and `--self-test-fault` | D5, D6, D7 |
| **G5 architecture freeze and cross-family review** | freeze before multi-seat Lean; `prompts/blind-referee.md` in the loop (`no-objection` or `objection`); `prompts/hostile-verifier.md` before release (`VERIFIED`, `PARTIAL`, `UNVERIFIED`, `REFUTED`) | D1, D2, D3, D4, D9, D10, D11 |
| **G6 Lean gate** | `tools/lean_gate.py ...` prints `RESULT: PASS`: token scan, kernel replay, out-of-band `.olean` axiom audit, bridge to the upstream declaration | C2, D1, D8, D14 |
| **G7 release** | `tools/release_check.py --repo .`, release-day prior-work rerun, a person's decision | E2, E4, E5, E6, E7, F7, F8, F10 |
| **Result-repository verification** | `verify.sh` on a clean checkout at the recorded pins; Comparator | D12 |
| **Loop rules** | blackboard, minimum effort, stop rules, attempt log, dated standing rules | B1–B10, F1, F2, F9, F11 |
| **Compute rails** | lock, CPU set, single thread, read-only snapshots | F3, F4, F5, F6 |

What `tools/lean_gate.py` covers, and what it leaves to others:

| Covered by `tools/lean_gate.py` | Not covered; where it is done |
|---|---|
| a token scan of the local sources for banned and flagged constructs (`sorry`, `native_decide`, added axioms, `run_cmd` and similar) | dependency pins: `verify.sh` in the result repository, against `lean-toolchain` and `lake-manifest.json` |
| a build of the named modules and a kernel replay of the local modules | a rebuild from a clean checkout of the published tag: `verify.sh`, run by the reviewer |
| an out-of-band audit, through `GateAudit.lean`, that loads the compiled `.olean` files as data and lists the axioms the named theorems reach | an independent check of solution against challenge in a separate environment: Comparator, as used by the Palomar registry |
| the bridge: its type against the upstream declaration, with `--bridge-refutes` for a disproof and `--answer` for an `answer(sorry)` target | whether the upstream statement captures the problem: G2 and the referees |

## What the defenses do not do

The gates make a wrong result hard to publish and a duplicate hard to start. They do not supply the idea that
closes a problem, they do not judge whether a criterion is interesting, and they do not replace a human
expert's reading. A result that passes every gate is a kernel-checked proof of a faithful statement with a
dated search behind it. Whether it is significant is decided by people.
