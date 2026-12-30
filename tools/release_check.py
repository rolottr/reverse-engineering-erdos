#!/usr/bin/env python3
"""Audit a public source tree offline. Diagnostics omit sensitive matched values."""

import argparse
import json
import os
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

if __package__:
    from .leanlex import violations
else:
    from leanlex import violations

SKIP = {
    ".git",
    ".lake",
    ".venv",
    "__pycache__",
    "node_modules",
    ".pytest_cache",
    ".ruff_cache",
    ".mypy_cache",
}
RULES = {
    "local path": re.compile(r"/(?:Users|home)/|[A-Za-z]:[\\/]Users[\\/]", re.IGNORECASE),
    "email": re.compile(r"(?<![\w.+%-])[\w.+%-]+@(?:[\w-]+\.)+[a-zA-Z]{2,}\b"),
    "private IP": re.compile(
        r"(?<![\d.])(?:10\.\d{1,3}|172\.(?:1[6-9]|2\d|3[01])|192\.168)\.\d{1,3}\.\d{1,3}(?!\d)"
    ),
    "private host": re.compile(r"\b(?:mac[-]studio|bot[f]arm)\b", re.IGNORECASE),
    "forbidden tool name": re.compile(r"\bGemini\s+CLI\b", re.IGNORECASE),
}
LINK = re.compile(r"""(?:\]\(\s*|^\s{0,3}\[[^\]]+\]:\s*)(?:<([^>]+)>|((?:[^\s()\\]|\\.|\([^()]*\))+))""")
FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})")


def broken_links(root, source, text):
    fence = None
    for line_no, line in enumerate(text.splitlines(), 1):
        if fence:
            if re.fullmatch(r" {0,3}" + fence[0] + "{" + str(len(fence)) + r",}\s*", line):
                fence = None
            continue
        if start := FENCE.match(line):
            fence = start[1]
            continue
        line = re.sub(r"(`+).*?\1", "code", line)
        for link in LINK.finditer(line):
            url = urlsplit(link[1] or link[2])
            if url.scheme or url.netloc or not url.path:
                continue
            path = unquote(url.path).replace(r"\(", "(").replace(r"\)", ")")
            target = ((root if path.startswith("/") else source.parent) / path.lstrip("/")).resolve()
            if not target.is_relative_to(root) or not target.exists():
                yield line_no, "broken relative link"


def unique_pairs(items):
    result = dict(items)
    if len(result) != len(items):
        raise ValueError("duplicate key")
    return result


def invalid_number(_):
    raise ValueError("nonfinite JSON value")


def check_file(root, path):
    raw = path.read_bytes()
    ext = path.suffix.lower()
    template = path.name.lower().endswith(".lean.tmpl")
    if b"\x00" in raw and not template and ext not in (".json", ".lean", ".md"):
        return
    text = raw.decode("utf-8-sig")
    for label, pattern in RULES.items():
        for match in pattern.finditer(text):
            yield text.count("\n", 0, match.start()) + 1, label
    if ext == ".json":
        try:
            json.loads(text, object_pairs_hook=unique_pairs, parse_constant=invalid_number)
        except ValueError as exc:
            yield getattr(exc, "lineno", 1), "invalid JSON"
    elif ext == ".lean" or template:
        for line, _ in violations(text, template):
            yield line, "forbidden Lean token"
    elif ext in (".md", ".markdown", ".mdx"):
        yield from broken_links(root, path, text)


def scan(root):
    root = root.resolve(strict=True)
    if not root.is_dir():
        raise ValueError("expected repository directory")

    def fail(error):
        raise error

    for folder, dirs, names in os.walk(root, onerror=fail):
        dirs[:] = sorted(d for d in dirs if d not in SKIP)
        for name in sorted(names + dirs):
            if name == ".git":
                continue
            path = Path(folder) / name
            relative = path.relative_to(root)
            if path.is_symlink() and (not path.resolve().is_relative_to(root) or not path.exists()):
                yield f"{relative}: unsafe or broken symlink"
                continue
            if name not in dirs:
                if not path.is_file():
                    yield f"{relative}: unsupported file"
                    continue
                try:
                    for line_no, label in check_file(root, path):
                        yield f"{relative}:{line_no}: {label}"
                except (OSError, ValueError, RuntimeError) as exc:
                    yield f"{relative}: unreadable or malformed ({type(exc).__name__})"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, default=Path("."))
    args = parser.parse_args()
    errors = list(scan(args.repo))
    for error in errors:
        print(error, file=sys.stderr)
    print(f"RESULT: FAIL ({len(errors)} findings)" if errors else "RESULT: PASS")
    return int(bool(errors))


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, RuntimeError) as error:
        sys.exit(f"RESULT: FAIL ({error})")
