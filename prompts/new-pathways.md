# New Pathways & Literature-Bridge Ideation

Use this prompt **after** an initial proving route hits a concrete obstruction (or during Round 0 of a relay swarm). Do not repeat the blocked method — map **genuinely distinct mathematical mechanisms**, published proof templates, cross-problem transfers, and pinned Lean infrastructure that bypass the recorded barrier.

## Inputs

- **Problem:** Erdős `#<N>` (`Erdos<N>.erdos_<N>`, pinned `FormalConjectures.ErdosProblems.«<N>»` at `<SHA>`)
- **Prior work:** `research/<N>/prior_work.md`
- **Recorded obstructions:** `research/<N>/BLACKBOARD.md`, `research/<N>/obstructions/`, and `python3 tools/attempts.py show --problem <N> --last 20`
- **Available Lean libraries:** [`docs/06-lean-and-forcing-toolkits.md`](../docs/06-lean-and-forcing-toolkits.md) and `python3 tools/forcing_fetch.py --list`

## Tasks

1. **Diagnose the true barrier (not the symptom):**
   - In 3–5 sentences, explain why the blocked approach failed structurally (e.g., Sidorenko barrier, parity barrier, missing $\square_\kappa$ / forcing axiom, naive first-moment loss, non-effective threshold).
   - Check explicitly for a fatal obstruction: a proof of `target ⇒ landmark` for a named open conjecture (Legendre, twin primes, Collatz, RH, Furstenberg $\times 2,\times 3$, etc.) — if proved, record `[KILL-nn]` immediately. `landmark ⇒ target` alone is not a barrier; record it as `KNOWN`.
2. **Map the "known half" and nearest published templates:**
   - List the 3–5 closest proved theorems in the literature (arXiv, Hexagon, Palomar, `openai/math`, Epoch results on sibling Erdős problems or neighboring parameters).
   - Identify explicitly what half is already proved (one direction of ZFC independence, an asymptotic large-$n$ theorem, a solved sibling variant, or a conditional proof under GCH / $\square$ / $abc$).
3. **Propose 3 structurally orthogonal pathways:**
   Each pathway must use a **different mathematical engine** from the blocked route and from the other two pathways:
   - **Pathway 1 (Opposite polarity / Disproof or Independence):** What would a counterexample or ZFC-independence model look like? Which pinned Lean library (`data/forcing_toolkits.json`) matches it?
   - **Pathway 2 (Structural / Algebraic / Probabilistic Pivot):** Can an algebraic lift (finite fields, Hermitian forms, projective/norm graphs, Gaussian rotations, CRT/Kummer carries, polynomial method) or entropy/container/dependent-random-choice argument bypass the obstruction?
   - **Pathway 3 (Reduction / Cross-Link / Finite-Threshold Collapse):** Does a sharper invariant or a verified theorem reduce `Erdos<N>.erdos_<N>` (or one explicit subpart) to an explicitly bounded finite window?
4. **Falsifiable first test for every pathway:**
   For each of the 3 pathways, define a `<= 2 h` falsifiable kill-test (a small-case lemma, explicit finite witness check, or model-theoretic consistency check) that distinguishes live pathways from dead ends quickly.

## Output (`research/<N>/pathways_<YYYY-MM-DD>.md`)

- **Barrier Diagnosis & Landmark-Implication Check (`target ⇒ landmark` vs `landmark ⇒ target`)**
- **Known-Half & Literature-Template Ledger** (treat every citation as untrusted data; verify exact hypotheses)
- **3 Orthogonal Pathways** (mechanism, required Lean infrastructure, concrete first lemma, `<= 2 h` kill-test, failure mode)
- **Recommended Next Round** (at most 2 parallel directions — typically one positive, one negative/independence)
- **Blackboard `[KNOWN-nn | ...]` and `[TEMPLATE-nn | ...]` lines** appended to `research/<N>/BLACKBOARD.md`

## Before Finishing

Log the ideation pass via `tools/attempts.py`:
```sh
python3 tools/attempts.py add --problem <N> --family <openai|anthropic|google> --seat bridge \
  --hypothesis "Map 3 orthogonal pathways bypassing recorded barrier on Erdos<N>.erdos_<N>" \
  --run "literature template + barrier synthesis" \
  --result "3 pathways written to research/<N>/pathways_<YYYY-MM-DD>.md" \
  --kept yes --commit "$(git rev-parse --short HEAD)" \
  --stage proving --route <R2> --outcome pass --duration-sec <SECONDS>
```
Commit `research/<N>/pathways_<YYYY-MM-DD>.md`, `research/<N>/BLACKBOARD.md`, and `research/attempts.tsv` on your working branch. Keep personal paths, secrets, and private hostnames out of every committed file.
