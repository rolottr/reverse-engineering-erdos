# Problem Triage (Feasibility Filters F0–F5 & Signature Scorecard S1–S5)

Run this prompt **after** Gate G1 (`tools/prior_work.py`) passes on a candidate problem and **before** spending proving budget. Its output decides whether the target enters the active queue (maximum two active targets at once) or stays parked with a written scorecard so nobody re-screens it later.

## Inputs

- **Problem:** Erdős `#<N>` (`https://www.erdosproblems.com/<N>` · `https://erdosledger.com/problems/<N>`)
- **Catalogue entry:** `data/open_problems.json` (domain, tier, `target_clause`, `claim_state`, `problem_lever`)
- **Dated 20-source prior-work report (Gate G1):** `research/<N>/prior_work.md` and `research/<N>/prior_work.json` (dated today, zero unresolved `error` rows)
- **Pinned upstream declaration:** `FormalConjectures.ErdosProblems.«<N>»` (`Erdos<N>.erdos_<N>`) at commit `<SHA>`
- **Template to fill:** [`templates/triage/scorecard.md`](../templates/triage/scorecard.md)

## Procedure

1. **Run filters F0–F5 (stop and park immediately on any hard fail):**
   - **F0 Strictly open on the exact target part:** All 20 sources in `research/<N>/prior_work.md` checked today; zero full claims or resolutions on the exact `target_clause`.
   - **F1 Not implied by a known theorem or stale tag:** Ask one bounded pass strictly whether any published theorem or solved sibling Erdős problem implies the target declaration. If yes, record the citation and mark `CROSS_LINK_ONLY`.
   - **F2 No fatal landmark barrier:** Test for a proof of `target ⇒ landmark` for a named open conjecture (Legendre, Cramér, twin primes, Schinzel's Hypothesis H, Collatz, RH, $abc$, Hadamard matrices, or Erdős–Szekeres). `landmark ⇒ target` alone is not a barrier; record it as `KNOWN`.
   - **F3 Signature:** Does the target match a proof shape that has closed problems (S1–S5 scorecard below)? Drop when the signature total is below 4.
   - **F4 Crowding:** How many submissions in the last 7 days? Drop if five or more, unless you hold a specific unpublished idea.
   - **F5 Infrastructure:** Do the definitions exist in Mathlib, `formal-conjectures`, and the pinned libraries (`python3 tools/forcing_fetch.py --list`)? Missing definitions add a day; missing theory adds a campaign.
2. **Score Signatures S1–S5 (0–3 each, writing concrete evidence next to every score):**
   - **S1** Half-known independence or ZFC construction (with pinned Lean forcing/combinatorics library)
   - **S2** Usable answer slot (decidable / finite-block criterion with minimality route)
   - **S3** Finite ladder (explicit bounded gap priced under compute budget, one rung already done)
   - **S4** Fresh upstream theorem (your own reduction or explicitly scoped transfer)
   - **S5** Single named gap (a public `PARTIAL` review's "Not checked" list isolates one concrete unchecked step)
3. **Score the 4 Feasibility Checks (0–2 each):**
   - Machine-measurable sub-goal exists;
   - Lean formalization feasible without `native_decide`;
   - Two independent routes exist (proof direction and disproof/counterexample search);
   - Compute fits agreed budget.
4. **Apply the Decision Rule (see [`docs/02`](../docs/02-problem-selection-and-triage.md#signature-scorecard)):**
   - **DISPATCH** only if `S1 + S2 + S3 + S4 + S5 >= 4`, at least one signature scores `3`, **and** no feasibility check scores `0`.
   - Otherwise **PARK** and save the completed scorecard so no future run repeats the screening.
5. **Write the mandatory 4-line Closing & Kill Block (required before dispatching any seat):**
   ```text
   CLOSES:   Erdos<N>.erdos_<N>, part <...> (pinned at FormalConjectures commit <SHA>)
   LEAVES:   <what stays open if this succeeds>
   MEASURE:  <exact command whose output decides the sub-goal>
   KILL:     <specific mathematical finding>, or 48 h without a frozen Gate-0 or architecture packet
   ```
   *(Note: three consecutive rounds adding no new `SURVIVED` lemma — after the minimum 3 rounds or 12 prover-hours — **park** the lead with a `GAP` + obstruction note; `KILL` fires only on closure, fatal obstruction `target ⇒ landmark`, the kill finding above, or 48 h without a frozen Gate-0 or architecture packet.)*

## Output & Logging

1. Save the completed scorecard to `research/<N>/scorecard.md` (copied from `templates/triage/scorecard.md`).
2. Log the triage run via `tools/attempts.py`:
   ```sh
   python3 tools/attempts.py add --problem <N> --family <openai|anthropic|google> --seat triage \
     --hypothesis "Triage F0-F5 and S1-S5 on Erdos<N>.erdos_<N>" \
     --run "triage scorecard from research/<N>/prior_work.json" \
     --result "<DISPATCH|PARK|CROSS_LINK_ONLY>: S-total=<X>, max-S=<Y>, min-feas=<Z>" \
     --kept <yes|no> --commit "$(git rev-parse --short HEAD)" \
     --stage prior-work --route R0 --outcome <pass|fail> --duration-sec <SECONDS>
   ```

## Before Finishing

Commit `research/<N>/scorecard.md` and `research/attempts.tsv` on your working branch. Keep personal paths, secrets, and private hostnames out of every committed file.
