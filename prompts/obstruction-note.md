# Obstruction Note (Recording Why a Route Fails)

You are stopping a route without closing the target sub-goal. Document **precisely why it failed** so no later seat or human repeats the dead end. A verified obstruction note with a minimal defeating witness is durable input to the next round.

## Write `research/<N>/obstructions/obstruction_<route>.md`

Use this structure:

```markdown
# Obstruction: <short route name> for Erdős #<N> (<sub-goal>)

- **Date (UTC):** <YYYY-MM-DD>
- **Seat / Model Family:** <openai | anthropic | google> / <role>
- **Budget Spent:** <seat-hours / compute summary>
- **Target Declaration:** `Erdos<N>.erdos_<N>` (`FormalConjectures.ErdosProblems.«<N>»` at `<COMMIT_SHA>`)

## 1. The Route Tried
<Summarize the mathematical strategy in 3–4 sentences, stating the exact load-bearing lemma L it needed.>

## 2. Why It Fails (Structural Reason & Minimal Defeating Example)
<Explain the exact mathematical mechanism that breaks L. Give the smallest explicit counterexample, algebraic obstruction, or barrier (with a reproducible command, Python script, or Lean `example` that confirms it).>

## 3. What Would Have to Be True for It to Work
<State the minimal missing theorem or hypothesis precisely. Is it at least as hard as the full open problem, or a named barrier (Sidorenko, parity, prime k-tuples, large-cardinal consistency)? Cite the closest reference if known.>

## 4. Reproducible Evidence
- Scripts / Lean files: `<paths>`
- Exact command & observed output: `<command -> result>`
- Attempt-log command executed: `python3 tools/attempts.py add ...`

## 5. What Is Still Worth Trying
<Zero to three concrete lines identifying genuinely different routes — or "Pivot to opposite polarity / forcing / different mechanism.">
```

## Required Housekeeping

1. **Log the stopped attempt via `tools/attempts.py`** (12-column schema; never hand-edit raw TSV):
   ```sh
   python3 tools/attempts.py add --problem <N> --family <openai|anthropic|google> --seat <seat> \
     --hypothesis "<short hypothesis for this route>" \
     --run "<reproducer command or Lean file>" \
     --result "Route obstructed: see research/<N>/obstructions/obstruction_<route>.md" \
     --kept no --commit "$(git rev-parse --short HEAD)" \
     --stage <proving|search|lean> --route <R1> --outcome <fail|inconclusive> --duration-sec <SECONDS>
   ```
2. **Update `research/<N>/BLACKBOARD.md`:** Append a `[REFUTED-nn | YYYY-MM-DDTHH:MMZ | <family>/<role>]` or `[GAP-nn | ...]` line pointing to this obstruction note (after the 3-round / 12 prover-hour minimum, parking a lead writes a `[GAP-nn]` + obstruction note and does not end the target). Append `[KILL-nn | ...]` (the sole terminal stop state) only on closure, a fatal obstruction (a proof of `target ⇒ landmark` for a named open conjecture; `landmark ⇒ target` alone is not a barrier, record it as `KNOWN`), the scorecard kill finding, or 48 h without a frozen Gate-0 or architecture packet.

## Before Finishing

Commit the obstruction note, minimal reproducer script or Lean example, `research/<N>/BLACKBOARD.md`, and `research/attempts.tsv` on your working branch. Keep personal paths, secrets, and private hostnames out of every committed file.
