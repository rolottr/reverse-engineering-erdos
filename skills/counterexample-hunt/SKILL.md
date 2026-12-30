---
name: counterexample-hunt
description: Design and audit a bounded search for a falsifying witness or a finite exhaustion certificate.
---

# Counterexample hunt

**G3–G4** · Check the separate verifier with `python3 tools/packet_gate.py check --packet-dir research/7/packet --require-doc --require-self-tests`.

Negate the claim explicitly. For a universal assertion a single admissible witness can suffice. For an existential assertion specify the complete domain that a refutation must exhaust.

1. Freeze the generator, domain, seeds, canonical encoding, pruning arguments, resource budget and stop condition. Document every symmetry quotient and prove it preserves the predicate.
2. Compare the search against a slower exhaustive enumeration on tiny inputs. Compare canonical sets and counts, including duplicates. Plant a known violation and restore a passing control before scaling up.
3. Log disjoint shard intervals, input and output digests, tested counts, pruning counts, elapsed time and unfinished intervals. An interrupted or randomized search supports only a statement about visited instances.
4. Reduce any candidate to a small readable witness. Recheck all assumptions and the failure using a separate exact verifier that reads the witness without importing the generator.
5. Deliver the witness and replay command, or the coverage ledger and the precise finite conclusion. Name any shared code or theorem relied on by both implementations.

Follow the [G1–G7 protocol and eight tags](../README.md) for `Erdos<N>.erdos_<N>` in `FormalConjectures.ErdosProblems.«N»`. Append `[TAG-nn | YYYY-MM-DDTHH:MMZ | role]` to `research/<N>/BLACKBOARD.md` using `KNOWN`, `TEMPLATE`, `CLAIM`, `REFUTED`, `SURVIVED`, `GAP`, `CLOSED` or terminal `KILL`. Log with `tools/attempts.py add` in `research/attempts.tsv`.

Limit rounds to 4 h. Before parking Tier A/B, allow 3 rounds or 12 prover-hours, whichever comes first. Closure or fatal obstruction stops work immediately. At 48 h without a frozen Gate-0 or architecture packet, record `KILL`.
