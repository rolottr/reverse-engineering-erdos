#!/usr/bin/env python3
"""Run or check a bounded Gate 0 verifier in a dedicated packet directory."""

import argparse
import hashlib
import json
import math
import os
import re
import signal
import subprocess
import sys
import tempfile
import time
from pathlib import Path

try:
    import resource
except ImportError:
    resource = None

DEFAULT_RECEIPT = "gate0_receipt.json"
MAX_OUTPUT = 2**20
FAILURE = re.compile(r"(?im)^\s*(?:result:\s*)?(?:fail(?:ed|ure)?|error|violation|traceback)\b")


def memory(value):
    match = re.fullmatch(r"([1-9]\d*)([KMGT]?)B?", value.upper())
    if not match:
        raise argparse.ArgumentTypeError("expected bytes or an integer with K/M/G/T suffix")
    return int(match[1]) * 1024 ** " KMGT".find(match[2] or " ")


def digest(data):
    return hashlib.sha256(data).hexdigest()


def snapshot(root, receipt):
    hashes = {}
    for folder, dirs, names in os.walk(root, onerror=raise_error):
        dirs[:] = [d for d in dirs if d not in (".git", "__pycache__")]
        for name in dirs + names:
            path = Path(folder) / name
            if path.is_symlink():
                raise ValueError(f"symlink in packet: {name}")
            if name in dirs or path == receipt:
                continue
            if not path.is_file():
                raise ValueError(f"irregular packet file: {name}")
            h = hashlib.sha256()
            with path.open("rb") as stream:
                for block in iter(lambda: stream.read(65536), b""):
                    h.update(block)
            hashes[path.relative_to(root).as_posix()] = h.hexdigest()
    return hashes


def raise_error(error):
    raise error


def limits(timeout, mem):
    def limit(which, value):
        hard = resource.getrlimit(which)[1]
        bound = value if hard == resource.RLIM_INFINITY else min(value, hard)
        resource.setrlimit(which, (bound, bound))

    limit(resource.RLIMIT_CPU, math.ceil(timeout))
    limit(resource.RLIMIT_FSIZE, MAX_OUTPUT)
    if sys.platform != "darwin":
        limit(resource.RLIMIT_AS, mem)


def invoke(script, argv, args):
    env = {"PATH": os.defpath, "PYTHONHASHSEED": "0", "PYTHONUTF8": "1", "TZ": "UTC", "LC_ALL": "C"}
    started = time.monotonic()
    with tempfile.TemporaryFile() as output:
        child = subprocess.Popen(
            [
                sys.executable,
                "-I",
                "-S",
                str(Path(__file__).resolve()),
                "--bounded-child",
                str(args.timeout),
                str(args.mem),
                str(script),
                *argv,
            ],
            cwd=script.parent,
            env=env,
            stdin=subprocess.DEVNULL,
            stdout=output,
            stderr=subprocess.STDOUT,
            start_new_session=True,
        )
        timed_out = False
        try:
            child.wait(timeout=args.timeout)
        except subprocess.TimeoutExpired:
            timed_out = True
        finally:
            try:
                os.killpg(child.pid, signal.SIGKILL)
            except ProcessLookupError:
                pass
            child.wait()
        elapsed = time.monotonic() - started
        output.seek(0)
        raw = output.read(MAX_OUTPUT)
    text = raw.decode("utf-8", errors="replace")
    status = "pass"
    if timed_out or elapsed > args.timeout:
        status = "timeout"
    elif not text.strip() or len(raw) >= MAX_OUTPUT:
        status = "fail"
    elif raw != text.encode():
        status = "invalid-utf8"
    return {
        "exit_code": child.returncode,
        "wall_seconds": elapsed,
        "status": status,
        "stdout": text,
        "stdout_sha256": digest(raw),
    }


def valid_control(run, mode, timeout):
    code = run["exit_code"]
    text = run["stdout"]
    wall = run["wall_seconds"]
    if (
        run["status"] != "pass"
        or type(code) is not int
        or type(wall) not in (int, float)
        or not 0 < wall <= timeout
        or not isinstance(text, str)
        or len(text.encode()) >= MAX_OUTPUT
        or digest(text.encode()) != run["stdout_sha256"]
    ):
        return False
    if mode == "control":
        return code == 0 and bool(re.search(r"(?m)^CONTROL_OK(?:[ \t]|$)", text)) and not FAILURE.search(text)
    return (
        code == 10
        and any(line.startswith("VIOLATION:") for line in text.splitlines())
        and ("CONTROL_OK" not in text and "Traceback" not in text)
    )


def run(script, receipt, args):
    if resource is None:
        raise ValueError("running with resource limits requires POSIX")
    if script.suffix != ".py" or not script.is_file() or script.is_symlink():
        raise ValueError("expected a regular Python verifier")
    if receipt == script or receipt.suffix != ".json":
        raise ValueError("choose a separate JSON receipt")
    argv = args.argv[1:] if args.argv[:1] == ["--"] else args.argv
    if any(arg.startswith("--self-test") for arg in argv):
        raise ValueError("self-tests cannot certify the real run")
    root = script.parent
    files = snapshot(root, receipt)
    if not script.stat().st_size:
        raise ValueError("empty verifier")
    record = {
        "schema_version": 1,
        "script": script.name,
        "script_sha256": files[script.name],
        "files": files,
        "args": argv,
        "timeout": args.timeout,
        "memory_bytes": args.mem if sys.platform != "darwin" else None,
    }
    if args.verify_self_tests:
        record["self_tests"] = {}
        for mode in ("control", "fault"):
            trial = invoke(script, [f"--self-test-{mode}"], args)
            if not valid_control(trial, mode, args.timeout) or files != snapshot(root, receipt):
                raise ValueError(f"{mode} self-test failed or changed packet")
            record["self_tests"][mode] = trial
    record.update(invoke(script, argv, args))
    if record["status"] == "pass":
        if record["exit_code"] or FAILURE.search(record["stdout"]) or "CONTROL_OK" in record["stdout"]:
            record["status"] = "fail"
        elif files != snapshot(root, receipt):
            record["status"] = "changed"
    receipt.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile("w", dir=receipt.parent, delete=False, encoding="utf-8") as tmp:
        json.dump(record, tmp, indent=2, sort_keys=True)
        tmp.write("\n")
    os.replace(tmp.name, receipt)
    return record


def check(root, receipt, script, max_wall, require_doc, require_self_tests=False):
    record = json.loads(receipt.read_text(encoding="utf-8"))
    if (
        not isinstance(record, dict)
        or type(record.get("schema_version")) is not int
        or record["schema_version"] != 1
    ):
        raise ValueError("invalid receipt schema")
    mem = record["memory_bytes"]
    if mem is not None and (type(mem) is not int or mem <= 0):
        raise ValueError("invalid memory limit")
    name = record["script"]
    if (
        not isinstance(name, str)
        or Path(name).name != name
        or not name.endswith(".py")
        or (script and script != root / name)
    ):
        raise ValueError("invalid or unexpected verifier")
    if record["status"] != "pass" or type(record["exit_code"]) is not int or record["exit_code"] != 0:
        raise ValueError("verifier did not pass")
    argv = record["args"]
    if not isinstance(argv, list) or any(type(a) is not str or a.startswith("--self-test") for a in argv):
        raise ValueError("invalid verifier arguments")
    wall, timeout = record["wall_seconds"], record["timeout"]
    if not all(type(v) in (float, int) and math.isfinite(v) and v > 0 for v in (wall, timeout)) or wall > min(
        timeout, max_wall
    ):
        raise ValueError("invalid or excessive runtime")
    if require_self_tests or "self_tests" in record:
        trials = record.get("self_tests")
        if (
            not isinstance(trials, dict)
            or set(trials) != {"control", "fault"}
            or not all(valid_control(trials[mode], mode, min(timeout, max_wall)) for mode in trials)
        ):
            raise ValueError("missing or invalid self-tests")
    text = record["stdout"]
    if (
        not isinstance(text, str)
        or not text.strip()
        or FAILURE.search(text)
        or "CONTROL_OK" in text
        or len(text.encode()) >= MAX_OUTPUT
        or digest(text.encode()) != record["stdout_sha256"]
    ):
        raise ValueError("invalid transcript or output digest")
    files = snapshot(root, receipt)
    if (
        not files
        or name not in files
        or files[name] != record["script_sha256"]
        or files != record["files"]
        or not (root / name).stat().st_size
    ):
        raise ValueError("missing or changed packet files")
    if require_doc and not any(p.endswith((".md", ".tex")) and (root / p).stat().st_size for p in files):
        raise ValueError("missing packet document")
    return record


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="action", required=True)
    execute = sub.add_parser("run")
    execute.add_argument("--script", type=Path, required=True)
    execute.add_argument("--out", type=Path)
    execute.add_argument("--timeout", type=float, default=10)
    execute.add_argument("--mem", type=memory, default="2G")
    execute.add_argument(
        "--verify-self-tests",
        action="store_true",
        help="require a positive control (0) and a planted fault (10) before verification",
    )
    execute.add_argument("argv", nargs=argparse.REMAINDER)
    verify = sub.add_parser("check")
    verify.add_argument("--packet-dir", type=Path)
    verify.add_argument("--receipt", type=Path)
    verify.add_argument("--script", type=Path)
    verify.add_argument("--require-doc", action="store_true")
    verify.add_argument("--require-self-tests", action="store_true")
    verify.add_argument("--max-wall-sec", type=float, default=10)
    for cmd in (verify, execute):
        cmd.add_argument("--json", action="store_true")
    args = parser.parse_args()
    script = args.script.parent.resolve() / args.script.name if args.script else None
    if args.action == "run":
        receipt = args.out or script.parent / DEFAULT_RECEIPT
        bound = args.timeout
    else:
        root = (
            args.packet_dir
            or (script.parent if script else None)
            or (args.receipt.parent if args.receipt else Path.cwd())
        ).resolve()
        receipt = args.receipt or root / DEFAULT_RECEIPT
        bound = args.max_wall_sec
    if not math.isfinite(bound) or bound <= 0:
        parser.error("time limit must be finite and positive")
    if receipt.is_symlink():
        raise ValueError("receipt cannot be a symlink")
    if args.action == "run":
        record = run(script, receipt.resolve(), args)
    else:
        record = check(root, receipt.resolve(), script, bound, args.require_doc, args.require_self_tests)
    if args.json:
        print(json.dumps(record, indent=2, sort_keys=True))
    else:
        print(f"{record['script']} {record['script_sha256']} ({record['wall_seconds']:.3f}s)")
        print("RESULT:", record["status"].upper())
    return int(record["status"] != "pass")


if __name__ == "__main__":
    try:
        if len(sys.argv) >= 5 and sys.argv[1] == "--bounded-child":
            limits(float(sys.argv[2]), int(sys.argv[3]))
            os.execv(sys.executable, [sys.executable, "-B", "-S", *sys.argv[4:]])
        sys.exit(main())
    except (OSError, KeyError, TypeError, ValueError, OverflowError, subprocess.SubprocessError) as error:
        sys.exit(f"RESULT: FAIL ({error})")
