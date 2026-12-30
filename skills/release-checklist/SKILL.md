---
name: release-checklist
description: Audit a research release for prior work, claim scope, reproducibility, privacy and outstanding review items.
---

# Release checklist

**G7** · Repeat G1 on release day. Replace 7 and the title with the target. Preserve both reports.

```sh
python3 tools/prior_work.py --problem 7 --title "odd covering systems" --skip-problem-page \
  --diff-baseline research/7/prior_work.json --out-json research/7/prior_work_release.json \
  --out-md research/7/prior_work_release.md
```

Unattended agents must pass `--skip-problem-page`. The skipped source returns exit 1 even if the comparison finds no new hits. Before closing G1 for release, have a human check the statement at `erdosproblems.com/<N>` with at least three seconds between requests. Record the dated check alongside the release report.

Identify one candidate commit and tag. Use a clean export and record toolchain and dependency pins. Check each published claim against evidence for that revision.

- Resolve gaps and changed hits across all twenty sources, update citations and narrow any priority wording.
- Verify statement alignment, supporting witnesses, bounded receipts and independent reviews. Rerun kernel gates for all advertised Lean results. List exclusions, finite coverage and conditional assumptions prominently.
- For an update, compare public theorem signatures and unfolded definitions to the last release. Explain changed or removed claims and repeat reviews affected by the changes.
- Run `make test` and `python3 tools/release_check.py --repo .` from the toolkit root. Inspect the distribution separately for private data, generated artifacts, unlicensed content and credentials. Replay the documented quickstart in a fresh directory.

Return the revision, commands, results, open objections and release recommendation. Keep unresolved checks explicit. Publishing requires its own authorization.

Follow the [G1–G7 protocol and eight tags](../README.md) for `Erdos<N>.erdos_<N>` in `FormalConjectures.ErdosProblems.«N»`. Append `[TAG-nn | YYYY-MM-DDTHH:MMZ | role]` to `research/<N>/BLACKBOARD.md` using `KNOWN`, `TEMPLATE`, `CLAIM`, `REFUTED`, `SURVIVED`, `GAP`, `CLOSED` or terminal `KILL`. Log with `tools/attempts.py add` in `research/attempts.tsv`.

Limit rounds to 4 h. Before parking Tier A/B, allow 3 rounds or 12 prover-hours, whichever comes first. Closure or fatal obstruction stops work immediately. At 48 h without a frozen Gate-0 or architecture packet, record `KILL`.
