# Triage Scorecard — Erdős Problem `#<N>`

Fill this scorecard after Gate G1 (`research/<N>/prior_work.json`) passes and before dispatching any proving seat. See [`docs/02-problem-selection-and-triage.md`](../../docs/02-problem-selection-and-triage.md) and [`prompts/triage.md`](../../prompts/triage.md).

- **Date (UTC):** `<YYYY-MM-DD>`
- **Triage Seat / Family:** `<openai | anthropic | google>`
- **Problem:** Erdős `#<N>` (`https://www.erdosproblems.com/<N>` · `https://erdosledger.com/problems/<N>`)
- **Pinned Upstream Statement:** `FormalConjectures.ErdosProblems.«<N>»` (`Erdos<N>.erdos_<N>`) at commit `<SHA>`
- **Prior-Work Baseline:** `research/<N>/prior_work.md` (`20/20` checked on `<YYYY-MM-DD>`)

---

## 1. Feasibility Filters (F0–F5)

Any hard fail stops triage immediately; record the reason so nobody re-screens the target.

| Filter | Question | Status (`PASS` / `FAIL`) | Evidence / Citation |
|---|---|---:|---|
| **F0** | Strictly open on the exact target clause across all 20 sources checked today? | `<PASS/FAIL>` | `research/<N>/prior_work.md` |
| **F1** | Not already implied by a classical theorem or solved sibling problem? | `<PASS/FAIL>` | `<literature / sibling check>` |
| **F2** | No fatal landmark barrier — no proof of `target ⇒ landmark` for a named open conjecture (Legendre, twin primes, Collatz, RH, $abc$, etc.)? (`landmark ⇒ target` alone is not a barrier; record it as `KNOWN`.) | `<PASS/FAIL>` | `<implication check>` |
| **F3** | **Signature:** Does the target match a proof shape that has closed problems (signature total >= 4 on S1–S5 below)? | `<PASS/FAIL>` | `<signature total & evidence>` |
| **F4** | **Crowding:** How many submissions in the last 7 days? (Drop when 5 or more, unless you hold a specific unpublished idea.) | `<PASS/FAIL>` | `<7-day submission count + unpublished lever>` |
| **F5** | **Infrastructure:** Do the definitions exist in Mathlib, `formal-conjectures`, and pinned libraries (`forcing_fetch.py`)? (Missing definitions add a day; missing theory adds a campaign.) | `<PASS/FAIL>` | `<Mathlib / FC / pinned library check>` |

---

## 2. Signature Scorecard (S1–S5, Score `0–3` Each)

| Signature | Description | Score (`0–3`) | Concrete Evidence |
|---|---|---:|---|
| **S1** | Half-known independence or ZFC construction (3 = one direction published + needed principle in a pinned Lean library) | `<0-3>` | `<known half + pinned repo ID>` |
| **S2** | Usable answer slot (3 = decidable/finite-block criterion + minimality route) | `<0-3>` | `<test table + candidate criterion>` |
| **S3** | Finite ladder (3 = explicit bounded gap priced under compute budget + one rung done) | `<0-3>` | `<known bound + search pricing>` |
| **S4** | Fresh upstream theorem (3 = reduction sketched + upstream theorem is yours or scoped as reduction) | `<0-3>` | `<upstream theorem + reduction>` |
| **S5** | Single named gap (3 = public `PARTIAL` review names one bounded engineering/lemma gap) | `<0-3>` | `<review URL + quoted Not-checked list>` |
| **Total** | **Sum `S1 + S2 + S3 + S4 + S5`** | **`<0-15>`** | **Max single signature:** `<0-3>` |

---

## 3. Standard Feasibility Checks (`0–2` Each)

| Check | Score (`0–2`) | Evidence |
|---|---:|---|
| Machine-measurable sub-goal exists | `<0-2>` | `<command / criterion>` |
| Lean 4 formalization feasible without `native_decide` | `<0-2>` | `<Mathlib / forcing coverage>` |
| Two independent routes exist (proof direction + disproof/counterexample search) | `<0-2>` | `<positive vs negative route>` |
| Compute fits agreed budget | `<0-2>` | `<core-hours / RAM / seat-hours>` |

---

## 4. Decision & Mandatory 4-Line Closing Block

**Decision Rule:** Dispatch **only** when `Signature Total >= 4`, at least one signature scores `3`, **and** no feasibility check scores `0`.

- **Decision:** `<DISPATCH | PARK | CROSS_LINK_ONLY>`
- **Reason (if parked or cross-link only):** `<exact reason>`

```text
CLOSES:   Erdos<N>.erdos_<N>, part <...> (pinned FormalConjectures.ErdosProblems.«<N>» at <SHA>)
LEAVES:   <what stays open if this succeeds>
MEASURE:  <exact command whose output decides the sub-goal>
KILL:     <specific mathematical finding>, or 48 h without a frozen Gate-0 or architecture packet
```
*(Note: after at least 3 rounds or 12 prover-hours, 3 consecutive rounds with no new `SURVIVED` lemma **park** the lead via `[GAP-nn]` + obstruction note; `KILL` fires only on closure, a fatal obstruction `target ⇒ landmark`, the kill finding above, or 48 h without a frozen Gate-0 or architecture packet.)*
