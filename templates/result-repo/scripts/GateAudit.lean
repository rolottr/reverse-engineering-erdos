/- Standalone reader of compiled modules. Run from a trusted toolchain with LEAN_PATH unset. -/
import Lean
open Lean

namespace GateAudit

def getArg (args : List String) (key : String) : IO String := do
  match args.dropWhile (· != key) with
  | _ :: v :: _ => return v
  | _ => throw <| IO.userError s!"missing {key}"

def names (s : String) : List Name :=
  ((s.splitOn ",").filter (· != "")).map String.toName

def lookup (env : Environment) (n : Name) : IO ConstantInfo := do
  let some ci := env.find? n | throw <| IO.userError s!"missing declaration {n}"
  return ci

def checkTheorem (env : Environment) (locals : List Name) (n : Name) (isLocal : Bool) :
    IO ConstantInfo := do
  let ci ← lookup env n
  unless ci matches .thmInfo _ do throw <| IO.userError s!"expected theorem {n}"
  let some i := env.getModuleIdxFor? n | throw <| IO.userError s!"unknown origin for {n}"
  unless locals.contains env.header.moduleNames[i.toNat]! == isLocal do
    throw <| IO.userError s!"wrong module origin for {n}"
  return ci

/-- Traverse types as well as bodies. Never load a compiler extension from the input. -/
def audit (env : Environment) (roots : Array Name) : IO Unit := do
  let mut seen : NameSet := {}
  let mut todo := roots
  while !todo.isEmpty do
    let n := todo.back!
    todo := todo.pop
    if seen.contains n then continue
    seen := seen.insert n
    let ci ← lookup env n
    todo := todo ++ ci.type.getUsedConstants
    if let some value := ci.value? (allowOpaque := true) then
      todo := todo ++ value.getUsedConstants
    match ci with
    | .axiomInfo _ =>
      unless [`propext, `Classical.choice, `Quot.sound].contains n do
        throw <| IO.userError s!"forbidden axiom {n}"
      IO.println s!"AXIOM {n}"
    | .inductInfo v => todo := todo ++ v.ctors.toArray
    | _ => pure ()

/-- A reference only in a declaration type does not establish a proof dependency. -/
def checkUses (env : Environment) (bridge : ConstantInfo) (required : List Name) : IO Unit := do
  let mut seen : NameSet := {}
  let some proof := bridge.value? (allowOpaque := true) | throw <| IO.userError "missing bridge proof"
  let mut todo := proof.getUsedConstants
  while !todo.isEmpty && !required.all seen.contains do
    let n := todo.back!
    todo := todo.pop
    if seen.contains n then continue
    seen := seen.insert n
    if let some v := (← lookup env n).value? (allowOpaque := true) then
      todo := todo ++ v.getUsedConstants
  for n in required do
    unless seen.contains n do throw <| IO.userError s!"bridge does not use {n}"

/-- Locate a unique legacy answer annotation, or the sole placeholder in an older statement. -/
def slots (marked : Bool) (x : Expr) : List Expr :=
  if !marked && x.isSorry then [x]
  else match x with
  | .mdata md e => if marked && md.contains `answer then [x] else slots marked e
  | .app f a => slots marked f ++ slots marked a
  | .lam _ t b _ | .forallE _ t b _ => slots marked t ++ slots marked b
  | .letE _ t v b _ => slots marked t ++ slots marked v ++ slots marked b
  | .proj _ _ b => slots marked b
  | _ => []

def instantiateAnswer (env : Environment) (ty : Expr) (answer : Name) : IO Expr := do
  let marked := slots true ty
  let [slot] := if marked.isEmpty then slots false ty else marked
    | throw <| IO.userError "expected exactly one answer slot"
  unless slot.consumeMData.isSorry || (!marked.isEmpty && slot.consumeMData.isConstOf `True) do
    throw <| IO.userError "answer is already filled"
  let ci ← lookup env answer
  unless ci.levelParams.isEmpty do throw <| IO.userError "answer must be monomorphic"
  let concrete := ty.replace fun e => if e == slot then some (mkConst answer) else none
  if concrete.hasSorry then throw <| IO.userError "unresolved placeholder"
  let .ok sort := Kernel.check env {} concrete | throw <| IO.userError "ill-typed answer"
  unless sort.isProp do throw <| IO.userError "instantiated statement is not a proposition"
  audit env concrete.getUsedConstants
  return concrete

def run (args : List String) : IO Unit := do
  let builtins ← getBuiltinSearchPath (← findSysroot)
  searchPathRef.set (builtins ++ System.SearchPath.parse (← getArg args "--path"))
  let mods := names (← getArg args "--modules")
  let thms := names (← getArg args "--theorems")
  if mods.isEmpty || thms.isEmpty then throw <| IO.userError "empty audit"
  let env ← importModules (mods.toArray.map fun m => {module := m}) {} (loadExts := false)
  let env := env.setExporting false
  for n in thms do
    let _ ← checkTheorem env mods n true
  audit env thms.toArray
  if args.contains "--bridge" then
    let bridge ← checkTheorem env mods (← getArg args "--bridge").toName true
    let target ← checkTheorem env mods (← getArg args "--target").toName false
    audit env #[bridge.name]
    let required := names (← getArg args "--uses")
    unless required == thms do throw <| IO.userError "incomplete bridge dependencies"
    checkUses env bridge required
    unless bridge.levelParams.length == target.levelParams.length do
      throw <| IO.userError "universe arity mismatch"
    let mut ty := target.instantiateTypeLevelParams (bridge.levelParams.map Level.param)
    if args.contains "--answer" then
      ty ← instantiateAnswer env ty (← getArg args "--answer").toName
    if ty.hasSorry then throw <| IO.userError "unresolved upstream statement, check --answer"
    let want := if args.contains "--refutes" then mkApp (mkConst `Not) ty else ty
    unless (Kernel.isDefEq env {} bridge.type want) matches .ok true do
      throw <| IO.userError "statement mismatch"
  else if ["--uses", "--target", "--answer", "--refutes"].any args.contains then
    throw <| IO.userError "missing bridge"
  IO.println s!"AUDIT PASS {← getArg args "--nonce"}"

end GateAudit

def main (args : List String) : IO Unit := GateAudit.run args
