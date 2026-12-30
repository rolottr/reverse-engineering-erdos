---
name: palomar-packaging
description: Prepare a Lean result for Palomar registry review, including the challenge, solution, comparator and provenance record.
---

# Palomar packaging

**G6–G7** · Use `templates/result-repo/` as a starting point. Keep the challenge out of the solution import graph. Run `python3 tools/release_check.py --repo .` before handing off.

Read the registry’s current submission rules and record their date, accepted toolchain, metadata schema, size limits and required verifier versions. Recheck whether the exact result already has an entry.

1. Freeze an audited proof revision. Pin its Lean toolchain and dependencies. Keep a record of any porting changes, including module visibility and import order.
2. Build the challenge from trusted definitions and the precise statements under review. Keep solution imports out of the challenge. Expose matching names and types from the solution and check for local modules shadowing trusted dependencies.
3. In `comparator.json` identify both modules, the compared declarations and permitted axioms. In `formalization.yaml` record scope, attribution, source versions, license, automation, human review and the relationship to the original result. Distinguish a new proof from a formalization of prior work.
4. In a clean export run the Lean gate on the proof, the required comparator and any required second-kernel replay. Preserve complete diagnostics and digests. Check that the release tree contains only intended files.
5. Deliver a submission draft and evidence bundle. Keep publication and registry submission separate from preparation.

Follow the [G1–G7 protocol and eight tags](../README.md) for `Erdos<N>.erdos_<N>` in `FormalConjectures.ErdosProblems.«N»`. Append `[TAG-nn | YYYY-MM-DDTHH:MMZ | role]` to `research/<N>/BLACKBOARD.md` using `KNOWN`, `TEMPLATE`, `CLAIM`, `REFUTED`, `SURVIVED`, `GAP`, `CLOSED` or terminal `KILL`. Log with `tools/attempts.py add` in `research/attempts.tsv`.

Limit rounds to 4 h. Before parking Tier A/B, allow 3 rounds or 12 prover-hours, whichever comes first. Closure or fatal obstruction stops work immediately. At 48 h without a frozen Gate-0 or architecture packet, record `KILL`.
