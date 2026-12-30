# Leaderless Blackboard Workspace Template

Copy the per-problem files into `research/<N>/` when starting a single-agent or multi-model relay run on Erdős problem `#<N>`. Maintain one shared 12-column attempt ledger at `research/attempts.tsv` using `tools/attempts.py`.

## Files Included

| File | Purpose |
|---|---|
| [`BLACKBOARD.md`](BLACKBOARD.md) | Append-only 8-tag coordination log (`KNOWN`, `TEMPLATE`, `CLAIM`, `REFUTED`, `SURVIVED`, `GAP`, `CLOSED`, `KILL`). Governed by [`prompts/blackboard-protocol.md`](../../prompts/blackboard-protocol.md). |
| [`LEMMA_MAP.md`](LEMMA_MAP.md) | Compact dependency table of active lemmas, Lean gate statuses, and falsification outcomes. |
| [`attempts.tsv`](attempts.tsv) | Empty 12-column attempt-log header matching `tools/attempts.py` (`date`, `lane`, `problem`, `hypothesis`, `what_was_run`, `result`, `kept_or_reverted`, `commit`, `stage`, `route`, `outcome`, `duration_sec`). Copy to `research/attempts.tsv` only if initializing from scratch; append rows via `python3 tools/attempts.py add`. |
| [`scoreboard.md`](scoreboard.md) | Multi-target distance-to-goal scoreboard (shrinking only on verified mathematical progress, never hours or commit count). |
| [`handover.md`](handover.md) | One-screen session handover template for asynchronous relay rounds across `codex`, `claude`, and `agy`. |
