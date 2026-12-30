/-
Kernel-checked statement fidelity bridge to pinned `google-deepmind/formal-conjectures`.
Licensed under Apache-2.0 (keep LICENSE and NOTICE when importing/quoting formal-conjectures).
-/
import FormalConjectures.ErdosProblems.«1169»
import Solution

/-!
# Kernel-Checked Upstream Statement Bridge

`matches_upstream` takes its type directly from the pinned upstream declaration via `type_of%`.
Because `Solution.lean` uses namespace `Erdos1169Proof` while upstream uses `Erdos1169`, both
modules import cleanly without declaration-name collisions.

When audited by `scripts/GateAudit.lean` or `tools/lean_gate.py`:
  1. Every local module (including `UpstreamCheck`) is replayed through `leanchecker`.
  2. Transitive axioms are audited out-of-band (`loadExts := false`, allowing only
     `propext`, `Classical.choice`, `Quot.sound`).
  3. The kernel verifies `Kernel.isDefEq` between `matches_upstream`'s type and the non-local
     upstream theorem `Erdos1169.erdos_1169`.
  4. The `--uses` check confirms `matches_upstream`'s proof transitively reaches
     `Erdos1169Proof.erdos_1169`.

For a **disproof**, replace `matches_upstream` with:
    `theorem refutes_upstream : ¬ type_of% @Erdos1169.erdos_1169`
and pass `--refutes` to `scripts/GateAudit.lean` (or `--bridge-refutes` to `tools/lean_gate.py`).

If your local `TargetProp` differs syntactically from the upstream type, add an explicit
equivalence lemma (`defs_agree : Erdos1169Proof.TargetProp ↔ type_of% @Erdos1169.erdos_1169`)
proved cleanly without placeholders and apply `defs_agree.mp Erdos1169Proof.erdos_1169`.

Always run a disposable **one-sided mutation control** (modifying one bound, quantifier, or sign
on the upstream side only) to confirm the bridge rejects mutated statements at type-check time.
-/
namespace Erdos1169Proof.UpstreamCheck

/-- Positive bridge to the pinned upstream declaration (requires `TargetProp` defeq to upstream). -/
theorem matches_upstream : type_of% @Erdos1169.erdos_1169 :=
  Erdos1169Proof.erdos_1169

end Erdos1169Proof.UpstreamCheck
