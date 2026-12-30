#!/usr/bin/env python3
"""Replay local Lake modules and audit their compiled theorem graph out of band."""

import argparse
import json
import os
import re
import secrets
import subprocess
import sys
from pathlib import Path

if __package__:
    from .leanlex import blank, violations
else:
    from leanlex import blank, violations

AUDITOR = Path(__file__).with_name("GateAudit.lean").resolve()
NAME = re.compile(r"[^\W\d][\w']*(?:\.[\w']+)*")
IMPORT = re.compile(r"(?m)^\s*(?:(?:public|private|meta)\s+)*import\s+(?:all\s+)?([\w'.«»]+)")


def scan(root, modules):
    pending, seen = list(modules), set()
    while pending:
        mod = pending.pop()
        if mod in seen:
            continue
        if not NAME.fullmatch(mod):
            raise ValueError(f"invalid import {mod}")
        path = root.joinpath(*mod.split(".")).with_suffix(".lean")
        if not path.is_file() and mod not in modules:
            continue
        source = path.read_text(encoding="utf-8")
        bad = violations(source)
        if bad:
            line, token = bad[0]
            raise ValueError(f"{path.name}:{line} forbidden {token}")
        seen.add(mod)
        pending.extend(i.replace("«", "").replace("»", "") for i in IMPORT.findall(blank(source)))
    return sorted(seen)


def execute(cmd, cwd, timeout, env=None):
    process = subprocess.run(
        cmd,
        cwd=cwd,
        env=env,
        text=True,
        capture_output=True,
        timeout=timeout,
        stdin=subprocess.DEVNULL,
        check=False,
    )
    if process.returncode:
        raise ValueError(f"{cmd[0]} failed\n{(process.stdout + process.stderr)[-2000:]}")
    return process.stdout


def audit(args, local, bridge):
    # Get paths in the project's Lake environment, then leave that process and directory.
    paths = execute(
        [
            "lake",
            "env",
            sys.executable,
            "-I",
            "-S",
            "-c",
            'import os,json; print(json.dumps([os.environ["LEAN_SYSROOT"], os.environ["LEAN_PATH"]]))',
        ],
        args.root,
        args.timeout,
    )
    if not paths.strip():
        raise ValueError("missing Lake search path")
    sysroot, search_path = json.loads(paths.splitlines()[-1])
    paths = os.pathsep.join(str((args.root / p).resolve()) for p in search_path.split(os.pathsep) if p)
    binary = Path(sysroot) / "bin" / "lean"
    if not binary.is_absolute() or not paths:
        raise ValueError("invalid Lean toolchain or module search path")
    env = {k: v for k, v in os.environ.items() if not k.startswith("LEAN_")}
    env["PATH"] = str(binary.parent) + os.pathsep + os.defpath
    env["LEAN_NUM_THREADS"] = "1"
    nonce = secrets.token_hex(16)
    names = ",".join(args.theorem)
    cmd = [
        binary,
        "--run",
        AUDITOR,
        "--path",
        paths,
        "--modules",
        ",".join(local),
        "--theorems",
        names,
        "--nonce",
        nonce,
    ]
    if bridge:
        cmd.extend(["--bridge", bridge, "--target", args.bridge_target, "--uses", names])
        if args.bridge_refutes:
            cmd.append("--refutes")
        if args.answer:
            cmd.extend(["--answer", args.answer])
    report = execute(cmd, AUDITOR.parent, args.timeout, env).splitlines()
    if not report or report[-1] != f"AUDIT PASS {nonce}":
        raise ValueError("incomplete Lean audit")
    print(
        "transitive axioms:", ", ".join(sorted({s[6:] for s in report if s.startswith("AXIOM ")})) or "none"
    )


def targets(args):
    """Validate declaration names and separate local modules from the upstream target."""
    modules = [re.sub(r"«(\d+)»", r"\1", m) for m in args.module]
    names = list(args.theorem)
    bridge = None
    if args.bridge:
        module, _, bridge = args.bridge.partition(":")
        if not bridge or not args.bridge_target or args.bridge_target in names + [bridge] or bridge in names:
            raise ValueError("specify distinct --theorem, --bridge MODULE:THEOREM and --bridge-target NAME")
        modules.append(module)
        names.extend([bridge, args.bridge_target])
        if args.answer is not None:
            if ":" in args.answer:
                answer_module, args.answer = args.answer.split(":", 1)
                modules.append(answer_module)
            names.append(args.answer)
    elif args.bridge_target or args.bridge_refutes or args.answer is not None:
        raise ValueError("missing --bridge")
    if args.timeout <= 0 or any(not NAME.fullmatch(n) for n in modules + names):
        raise ValueError("expected simple qualified Lean names and a positive timeout")
    return list(dict.fromkeys(modules)), bridge


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."))
    parser.add_argument("--src-dir", type=Path, default=Path("."))
    parser.add_argument("--module", action="append", required=True)
    parser.add_argument("--theorem", action="append", required=True)
    parser.add_argument("--bridge", help="MODULE:THEOREM")
    parser.add_argument("--bridge-target", help="qualified upstream theorem name")
    parser.add_argument("--bridge-refutes", action="store_true")
    parser.add_argument(
        "--answer", help="closed Lean constant NAME or MODULE:NAME for one legacy answer slot"
    )
    parser.add_argument("--timeout", type=int, default=600, help="seconds per command")
    args = parser.parse_args()
    modules, bridge = targets(args)
    local = scan(args.root / args.src_dir, modules)
    execute(["lake", "build", *modules], args.root, args.timeout)
    execute(["lake", "env", "leanchecker", *local], args.root, args.timeout)
    audit(args, local, bridge)
    print("statement fidelity:", "kernel-checked" if bridge else "not checked")
    print("RESULT: PASS")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, IndexError, subprocess.SubprocessError) as error:
        print(error, file=sys.stderr)
        print("RESULT: FAIL")
        sys.exit(1)
