/-
Non-vacuity sanity checks (`Witnesses.lean`).
Prove concrete small positive AND negative instances for every custom predicate or definition
so a referee can verify immediately that no hypothesis collapsed to `False` or `True`.
-/
import Solution

namespace Erdos1169Proof.Witnesses

-- Example pattern (replace with concrete witnesses for your custom predicates):
-- example : MyPredicate 4 := by decide
-- example : ¬ MyPredicate 3 := by decide

example : Erdos1169Proof.TargetProp := Erdos1169Proof.erdos_1169

end Erdos1169Proof.Witnesses
