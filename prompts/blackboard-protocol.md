# Leaderless Blackboard Coordination Protocol

Empirical topology experiments ([`docs/01`, section 8](../docs/01-reverse-engineering-solutions.md#8-benchmark-calibration)) show that a **leaderless blackboard swarm** — where specialized seats share surviving lemmas, refuted dead ends, literature templates, and referee gaps through one append-only log — outperforms both isolated parallel restarts and hierarchical manager trees at equal budget.

Follow this protocol whenever two or more seats collaborate on Erdős problem `#<N>` under `research/<N>/`.

---

## 1. Shared Artifacts

- **`research/<N>/BLACKBOARD.md`:** Append-only structured event stream. Never edit or delete earlier lines; supersede outdated entries by appending a new line referencing the prior ID.
- **`research/<N>/LEMMA_MAP.md`:** Dependency DAG mapping each active lemma (`L1`, `L2`, ...) to its file path, Lean gate status (`sorry`, `compiled`, `gated`), and falsification status.
- **`research/attempts.tsv`:** Shared 12-column machine-readable attempt log (`date`, `lane`, `problem`, `hypothesis`, `what_was_run`, `result`, `kept_or_reverted`, `commit`, `stage`, `route`, `outcome`, `duration_sec`). Always append via `python3 tools/attempts.py add ...`; never hand-edit raw TSV columns.

## 2. Unified 8-Tag Blackboard Grammar (Mandatory Format)

Every entry appended to `research/<N>/BLACKBOARD.md` uses one of eight structured prefixes with ISO-8601 UTC timestamps (`YYYY-MM-DDTHH:MMZ`):

```markdown
- [KNOWN-01 | YYYY-MM-DDTHH:MMZ | <family>/<role>] Established fact or published half with exact hypotheses and citation.
- [TEMPLATE-01 | YYYY-MM-DDTHH:MMZ | <family>/<role>] Reusable published proof pattern or pinned Lean toolkit module (`data/forcing_toolkits.json` SHA).
- [CLAIM-01 | YYYY-MM-DDTHH:MMZ | <family>/<role>] Exact statement of proposed lemma or construction + file path (`research/<N>/positive/Lemma1.lean`) + implication toward `Erdos<N>.erdos_<N>`.
- [SURVIVED-01 | YYYY-MM-DDTHH:MMZ | <family>/<role>] Ref: `CLAIM-01`. Exact small-case / SAT / Lean range survived + replay command + receipt SHA-256 + tightest near-misses.
- [REFUTED-01 | YYYY-MM-DDTHH:MMZ | <family>/<role>] Ref: `CLAIM-01`. Minimal explicit counterexample or structural proof killing `CLAIM-01` + reproducer + link to `research/<N>/obstructions/`.
- [GAP-01 | YYYY-MM-DDTHH:MMZ | <family>/<role>] Blocking issue from a blind/hostile referee or gate (exact `file:line`, failing input or missing implication, minimal repair, acceptance test).
- [CLOSED-01 | YYYY-MM-DDTHH:MMZ | <family>/<role>] Ref: `GAP-01`. Commit SHA closing the gap + exact rerun verification output.
- [KILL-01 | YYYY-MM-DDTHH:MMZ | <family>/<role>] Sole terminal stop state: exact stop-rule trigger + pointer to final obstruction note / external resolution URL.
```

A `CLAIM` is not a foundation until a different seat appends a `SURVIVED` line for it. A `GAP` is never closed by prose alone; it is closed by a `CLOSED` line backed by a rerun gate or referee check.

## 3. Roles & Turn Cadence

1. **Read first:** Before starting any round (`<= 4 h`), read `research/<N>/BLACKBOARD.md`, `research/<N>/LEMMA_MAP.md`, and `python3 tools/attempts.py show --problem <N> --last 20`.
2. **No duplicated dead ends:** Never retry a mechanism killed by `[REFUTED-nn]` without explicitly stating which hypothesis changed.
3. **Prioritize open `[GAP-nn]` items:** Any unresolved `[GAP-nn]` from a referee or gate becomes the first task of the next round.
4. **Isolate directions:** Keep positive proof code in `research/<N>/positive/` and disproof code in `research/<N>/negative/` (from `templates/dual-stub/DualTarget.lean.tmpl`), never sharing mutable scratch files across concurrent Lean builds.
5. **Architecture freeze before multi-seat Lean:** Require Gate G4 (`tools/packet_gate.py check` on any verifier) and one cross-family blind review (`prompts/blind-referee.md` -> `no-objection`) before launching multi-seat Lean grinding.
6. **Serialize Lean builds:** Never run concurrent `lake build` processes on one host (`flock` + `LEAN_NUM_THREADS=1`).

## 4. Stop & Exit Rules

- **Minimum persistence:** Spend at least **3 rounds or 12 prover-hours** before **parking a Tier A/B lead**. Immediate override applies only on closure (confirmed external full resolution) or a fatal obstruction: a proof of `target ⇒ landmark` for a named open conjecture (`landmark ⇒ target` alone is not a barrier; record it as `KNOWN`).
- **Parking a lead:** After the minimum, three consecutive rounds adding zero new `[SURVIVED-nn]` lemmas **park** the lead — write a `[GAP-nn]` with an obstruction note and hand off to the next round. Parking a lead does not end the target.
- **Campaign kill (`KILL` is the sole terminal stop state):** Append `[KILL-nn]` only on the first of:
  1. Closure — confirmed external full resolution of the exact target part (credit it and stand down the same day);
  2. Fatal obstruction — a proof of `target ⇒ landmark` for a named open conjecture (`landmark ⇒ target` alone is not a barrier; record it as `KNOWN`);
  3. **48 wall-clock hours** without a frozen Gate-0 or architecture packet;
  4. The specific kill finding recorded in `research/<N>/scorecard.md`.
- **Exit to release packaging (`templates/result-repo/`):** Only after Gate G6 (`tools/lean_gate.py` + `GateAudit.lean` + mutation control), one in-loop cross-family `blind-referee` `no-objection` pass followed by one pre-release cross-family `hostile-verifier` audit (`prompts/hostile-verifier.md` -> `VERIFIED`, blind to the in-loop reviews; zero open `[GAP-nn]`), and Gate G7 (`tools/release_check.py --repo .` + release-day `prior_work.py --skip-problem-page --diff-baseline` plus human paced check of `erdosproblems.com/<N>`).

## Before Finishing

Commit `research/<N>/BLACKBOARD.md`, `research/<N>/LEMMA_MAP.md`, artifacts, and `research/attempts.tsv` (updated via `tools/attempts.py add`) on your working branch. Keep personal paths, secrets, and private hostnames out of every committed file.
