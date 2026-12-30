#!/bin/sh
# One-command local verification script for a Lean 4 result repository.
# Exits 0 ONLY if every mechanical check passes. Requires `elan` (`lean-toolchain`) and Python 3.10+.
#
# Checks run:
#   1. Verify pinned 40-hex Git revisions in lake-manifest.json (must exist, be non-empty,
#      contain pinned `mathlib` and `formal_conjectures`, and have zero path-only/floating deps)
#      & fetch Mathlib cache (if applicable)
#   2. Clean serialized Lake build over every local module + bridge module (runs `lake clean` by
#      default via CLEAN_BUILD=1; re-checks lake-manifest.json pins after build/resolution)
#   3. Code-only Lean source scan (comments & strings blanked; Guillemets stripped) over all local
#      modules INCLUDING the bridge module, plus lakefile.*
#   4. Fresh standalone kernel replay (`leanchecker`) over every local module + bridge module
#   5. Out-of-band transitive axiom audit + kernel bridge check via `scripts/GateAudit.lean`
#      (loading compiled `.olean` files strictly as data with `loadExts := false`)
#   6. Optional computational witness verifier (`scripts/verify_witness.py` requiring anchored
#      `^CONTROL_OK([[:space:]]|$)` exit 0 on `--self-test-control` and exact exit 10 +
#      anchored `^VIOLATION:` on `--self-test-fault`, matching `tools/packet_gate.py`)
#
# Note on Challenge.lean: `Challenge.lean` and `Solution.lean` define the same theorem name for
# `leanprover/comparator` (`comparator.json`), so they must be verified in SEPARATE environments
# via Comparator — never imported together here.
#
# Because this script lives inside the repository it checks, an independent referee should run
# their own copy of `GateAudit.lean` or `leanprover/comparator` on a clean checkout.
set -eu
cd "$(dirname "$0")"

ROOTS="Solution Witnesses"                                      # local modules (never include Challenge here)
THEOREMS="Erdos1169Proof.erdos_1169"                            # theorems whose axioms are audited
BRIDGE_MODULE="UpstreamCheck"                                   # bridge module name (scanned & replayed)
BRIDGE_THEOREM="Erdos1169Proof.UpstreamCheck.matches_upstream"  # bridge theorem name
BRIDGE_TARGET="Erdos1169.erdos_1169"                            # pinned upstream theorem (never local)
# BRIDGE_ANSWER="Erdos1169Proof.answer_val"                     # uncomment for an answer(sorry) upstream slot
# BRIDGE_REFUTES="--refutes"                                    # uncomment for a disproof bridge
# ACCEPT_FLAGGED="reason"                                       # set only after human audit of flagged lines

fail() { echo "FAIL: $*"; exit 1; }

check_manifest_pins() {
  [ -f lake-manifest.json ] || fail "missing lake-manifest.json (dependencies must be pinned to 40-hex Git SHAs)"
  python3 - <<'PY'
import json, re, sys
from pathlib import Path

manifest = json.loads(Path("lake-manifest.json").read_text(encoding="utf-8"))
pkgs = manifest.get("packages")
if not isinstance(pkgs, list) or not pkgs:
    sys.exit("FAIL: lake-manifest.json has an empty or missing packages list")

names = set()
bad = []
for pkg in pkgs:
    name = str(pkg.get("name") or "")
    names.add(name)
    if pkg.get("type") != "git":
        bad.append(f"{name or '<unnamed>'}: non-git dependency type={pkg.get('type')!r}")
        continue
    rev = str(pkg.get("rev") or "")
    if not re.fullmatch(r"[0-9a-f]{40}", rev):
        bad.append(f"{name}: unpinned rev={rev!r}")

required = {"mathlib", "formal_conjectures"}
missing = sorted(required - names)
if missing:
    bad.append("missing required pinned packages: " + ", ".join(missing))

if bad:
    sys.exit("FAIL: lake-manifest.json pin check failed: " + "; ".join(bad))
PY
}

echo "== 1. Verify pinned 40-hex Git revisions in lake-manifest.json & fetch Mathlib cache"
check_manifest_pins
if grep -qs mathlib lake-manifest.json; then
  lake exe cache get || echo "(no cache available; building from source)"
fi

echo "== 2. Verify required sources exist & run clean serialized build (CLEAN_BUILD=${CLEAN_BUILD:-1}, LEAN_NUM_THREADS=1)"
all_roots="$ROOTS $BRIDGE_MODULE"
for r in $all_roots; do
  if [ ! -f "$r.lean" ] && [ ! -d "$r" ]; then
    fail "required module source missing: $r.lean or $r/"
  fi
done
if [ "${CLEAN_BUILD:-1}" != "0" ]; then
  lake clean
fi
LEAN_NUM_THREADS=1 lake build $all_roots
check_manifest_pins

files=$(for r in $all_roots; do
  [ -f "$r.lean" ] && echo "$r.lean"
  [ -d "$r" ] && find "$r" -name '*.lean'
done | sort -u)
[ -n "$files" ] || fail "no Lean files found under: $all_roots"
local_mods=$(printf '%s\n' "$files" | sed 's/\.lean$//; s|/|.|g' | tr '\n' ',' | sed 's/,$//')

echo "== 3. Code-only Lean source scan (comments/strings stripped; includes $BRIDGE_MODULE)"
python3 - "$files" "${ACCEPT_FLAGGED:-}" <<'PY'
import re, sys
from pathlib import Path

files = [f for f in sys.argv[1].splitlines() if f.strip()]
accept_flagged = sys.argv[2]

def blank_lean(text):
    """Replace Lean comments and string literals with spaces while preserving line numbers."""
    out = []
    i, n = 0, len(text)
    while i < n:
        ch = text[i]
        nxt = text[i:i+2]
        if nxt == "--":
            while i < n and text[i] != "\n":
                out.append(" ")
                i += 1
        elif nxt == "/-":
            depth = 1
            out.extend("  ")
            i += 2
            while i < n and depth > 0:
                if text[i:i+2] == "/-":
                    depth += 1
                    out.extend("  ")
                    i += 2
                elif text[i:i+2] == "-/":
                    depth -= 1
                    out.extend("  ")
                    i += 2
                else:
                    out.append("\n" if text[i] == "\n" else " ")
                    i += 1
            if depth != 0:
                raise ValueError("unclosed block comment")
        elif ch == '"':
            out.append(" ")
            i += 1
            while i < n:
                c = text[i]
                if c == "\\" and i + 1 < n:
                    out.extend("  ")
                    i += 2
                elif c == '"':
                    out.append(" ")
                    i += 1
                    break
                else:
                    out.append("\n" if c == "\n" else " ")
                    i += 1
        else:
            out.append(ch)
            i += 1
    return "".join(out)

banned_re = re.compile(
    r"(?:^|[^A-Za-z0-9_])(sorry|sorryAx|admit|native_decide|ofReduceBool|unsafe|implemented_by|trustCompiler)(?:[^A-Za-z0-9_]|$)"
    r"|(?:^|[^A-Za-z0-9_.'])(axiom|opaque|extern|initialize|builtin_initialize)(?:[^A-Za-z0-9_.']|$)"
    r"|debug\.(skipKernelTC|byAsSorry)|decide\s*\+\s*native"
)
flagged_re = re.compile(
    r"(?:^|[^A-Za-z0-9_.])(elab|elab_rules|macro|macro_rules|syntax|declare_syntax_cat|run_cmd|run_elab|run_meta|simproc|dsimproc|addDecl|addDeclCore|addAndCompile|setEnv|modifyEnv|admitGoal|mkSorry|unsafeCast|evalConst|ofReduceNat)(?:[^A-Za-z0-9_]|$)"
    r"|#eval|#exit"
)

found = 0
flag = 0
for fp in files:
    raw = Path(fp).read_text(encoding="utf-8")
    code = blank_lean(raw)
    for variant in (code.replace("«", "").replace("»", ""), code.replace("«", " ").replace("»", " ")):
        for lineno, line in enumerate(variant.splitlines(), 1):
            m = banned_re.search(line)
            if m:
                print(f"{fp}:{lineno}: banned construct: {line.strip()}")
                found = 1
    for lineno, line in enumerate(code.splitlines(), 1):
        m = flagged_re.search(line)
        if m:
            print(f"{fp}:{lineno}: flagged: {line.strip()}")
            flag = 1

for lf in ("lakefile.lean", "lakefile.toml"):
    p = Path(lf)
    if not p.is_file():
        continue
    for lineno, line in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
        if re.search(r"skipKernelTC|byAsSorry|trustCompiler", line, re.I):
            print(f"{lf}:{lineno}: banned lakefile option: {line.strip()}")
            found = 1
        if re.search(r"leanOptions|moreLeanArgs|weakLeanArgs|moreServerArgs", line, re.I):
            print(f"{lf}:{lineno}: flagged lakefile option: {line.strip()}")
            flag = 1

if found:
    sys.exit("FAIL: forbidden construct found")
if flag and not accept_flagged:
    sys.exit("FAIL: flagged lines require human inspection; rerun with ACCEPT_FLAGGED='reason' after review")
if flag:
    print(f"flagged lines accepted after human review: {accept_flagged}")
PY

echo "== 4. Fresh kernel replay (leanchecker, including $BRIDGE_MODULE)"
checker=$(lake env sh -c 'command -v leanchecker || { [ -x "$LEAN_SYSROOT/bin/leanchecker" ] && echo "$LEAN_SYSROOT/bin/leanchecker"; }' || true)
[ -n "$checker" ] || fail "toolchain has no leanchecker; kernel replay cannot run"
for m in $(printf '%s' "$local_mods" | tr ',' ' '); do
  olean=".lake/build/lib/lean/$(printf '%s' "$m" | tr . /).olean"
  [ -f "$olean" ] || fail "missing compiled artifact: $olean"
  lake env "$checker" "$m" || fail "kernel replay failed for $m"
done

echo "== 5. Out-of-band transitive axiom audit & kernel bridge (scripts/GateAudit.lean)"
[ -f scripts/GateAudit.lean ] || fail "missing scripts/GateAudit.lean"
nonce=$(od -An -N8 -tx1 /dev/urandom | tr -d ' \n')
thms_csv=$(printf '%s\n' $THEOREMS | tr '\n' ',' | sed 's/,$//')
set -- --nonce "$nonce" --modules "$local_mods" --theorems "$thms_csv" \
  --bridge "$BRIDGE_THEOREM" --target "$BRIDGE_TARGET" --uses "$thms_csv"
if [ -n "${BRIDGE_ANSWER:-}" ]; then set -- "$@" --answer "$BRIDGE_ANSWER"; fi
if [ -n "${BRIDGE_REFUTES:-}" ]; then set -- "$@" "$BRIDGE_REFUTES"; fi
out=$(lake env sh -c 'p=$LEAN_PATH; env -u LEAN_PATH -u LEAN_SRC_PATH "$LEAN_SYSROOT/bin/lean" --run scripts/GateAudit.lean --path "$p" "$@"' \
      sh "$@" 2>&1) \
  || { echo "$out"; fail "GateAudit.lean exited nonzero"; }
printf '%s\n' "$out" | grep -qx "AUDIT PASS $nonce" || { echo "$out"; fail "incomplete GateAudit.lean output"; }
axioms=$(printf '%s\n' "$out" | sed -n 's/^AXIOM //p' | sort -u | tr '\n' ' ' | sed 's/ $//')
echo "audited theorems [$thms_csv] + bridge [$BRIDGE_THEOREM -> $BRIDGE_TARGET]; axioms: [${axioms:-none}]"

echo "== 6. Witness verification script (if present)"
if [ -f scripts/verify_witness.py ]; then
  ctrl_out=$(python3 scripts/verify_witness.py --self-test-control 2>&1) \
    || { echo "$ctrl_out"; fail "scripts/verify_witness.py --self-test-control exited nonzero"; }
  printf '%s\n' "$ctrl_out" | grep -Eq '^CONTROL_OK([[:space:]]|$)' \
    || { echo "$ctrl_out"; fail "scripts/verify_witness.py --self-test-control missing anchored CONTROL_OK line"; }
  if printf '%s\n' "$ctrl_out" | grep -Eq '^(VIOLATION:|FAIL|ERROR|Traceback)'; then
    echo "$ctrl_out"; fail "scripts/verify_witness.py --self-test-control printed failure marker"
  fi

  fault_rc=0
  fault_out=$(python3 scripts/verify_witness.py --self-test-fault 2>&1) || fault_rc=$?
  [ "$fault_rc" -eq 10 ] \
    || { echo "$fault_out"; fail "scripts/verify_witness.py --self-test-fault exited $fault_rc (expected 10)"; }
  printf '%s\n' "$fault_out" | grep -Eq '^VIOLATION:' \
    || { echo "$fault_out"; fail "scripts/verify_witness.py --self-test-fault missing anchored VIOLATION: line"; }
  if printf '%s\n' "$fault_out" | grep -Eq '(^CONTROL_OK([[:space:]]|$)|Traceback)'; then
    echo "$fault_out"; fail "scripts/verify_witness.py --self-test-fault printed CONTROL_OK or Traceback"
  fi

  python3 scripts/verify_witness.py
fi

echo "PASS"
