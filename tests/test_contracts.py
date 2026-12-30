"""Public instructions and generated artefacts must agree with their executable contracts."""

import argparse
import contextlib
import hashlib
import importlib
import io
import json
import os
import re
import shlex
import shutil
import subprocess
import sys
import unittest
from collections import Counter
from itertools import pairwise
from pathlib import Path
from unittest.mock import patch
from urllib.parse import unquote, urlsplit

from support import CliCase

from tools import forcing_fetch, prior_work, release_check

ROOT = prior_work.ROOT
TEMPLATES = ROOT / "templates"
DOCS = ROOT / "docs"
CATALOG = DOCS / "open-problems"
FC_PIN = "384a0d0e79b08027ae992a3feda8fa75c794806a"
MARKDOWN = list(ROOT.glob("*.md"))
for directory in ("docs", "templates", "prompts", "skills", "tools"):
    MARKDOWN.extend((ROOT / directory).rglob("*.md"))


def editorial_exclamation(text):
    """Keep punctuation checks separate from LaTeX, inequalities and factorials."""
    prose = re.sub(r"\$[^$\n]+\$|\\!|!=", "", text)
    # Keep an ambiguous sentence-ending bang for review. Explicit math can use $...$.
    prose = re.sub(r"(?:(?<![\w√^])[A-Za-z](?:_\w+)?|\))!(?!$|\s+[A-Z])|\b\d+!(?=\s*[-+*/])", "", prose)
    return "!" in prose


def parse_command(script, argv):
    """Stop the actual entry point at argument parsing, before any I/O."""

    class Captured(Exception):
        pass

    parse = argparse.ArgumentParser.parse_args

    def capture(parser, *args, **kwargs):
        options = parse(parser, *args, **kwargs)
        if script == "lean_gate":
            module.targets(options)
        raise Captured

    module = importlib.import_module("tools." + script)
    with (
        patch.object(argparse.ArgumentParser, "parse_args", capture),
        patch.object(sys, "argv", [script, *argv]),
    ):
        try:
            module.main()
        except Captured:
            return
    raise AssertionError(f"no parser found for {script}")


def commands(markdown):
    joined = re.sub(r"\\[ \t]*\n[ \t]*(?:#\s*)?", " ", markdown)
    for m in re.finditer(r"\bpython3 +tools/(\w+)\.py\b([^\x60\n]*)", joined):
        # Substitute the first choice in templates, preserving quoted shell arguments.
        args = re.sub(r"<([^<>]+)>", lambda match: match[1].split("|")[0] if "|" in match[1] else "7", m[2])
        prefix = joined[joined.rfind("\n", 0, m.start()) + 1 : m.start()].strip()
        inline = prefix not in ("", "#")
        if inline:
            args = re.split(r", | first\.| prints |; |(?<=\w)\.\s", args)[0]
            args = re.sub(r"(?<=\w)[.>]$", "", args)
        args = re.split(r"\s+(?:&&|\|\||[;|>])", args)[0]
        tokens = shlex.split(args, comments=True)
        for i, token in enumerate(tokens):
            if token in ("N", "P", "SECONDS", "$N", "$TARGET", chr(36) + "{N}", chr(36) + "{TARGET}"):
                tokens[i] = "7"
            elif "|" in token and " " not in token:
                tokens[i] = token.split("|")[0]
        # Prose also names subcommands without spelling out an executable invocation.
        if inline and tokens and not any(token.startswith("-") for token in tokens):
            tokens = [tokens[0], "--help"]
        yield m[1], tokens


class Contracts(CliCase):
    def test_lean_templates(self):
        for name in ("dual-stub/DualTarget.lean.tmpl", "result-repo/Challenge.lean.tmpl"):
            self.assertTrue((TEMPLATES / name).is_file(), name)
        for path in TEMPLATES.rglob("*.lean*"):
            if path.name.endswith((".lean", ".lean.tmpl")):
                self.assertEqual(list(release_check.check_file(ROOT, path)), [], path)

    def test_attempt_template(self):
        self.cli("attempts", "check", "--file", TEMPLATES / "blackboard/attempts.tsv")

    @unittest.skipUnless(os.name == "posix", "result verifier requires a POSIX shell")
    def test_result_verifier_pins_and_markers(self):
        repo = shutil.copytree(TEMPLATES / "result-repo", self.root / "result")
        # Run verify.sh and the packet template offline, substituting only Lake.
        tools = self.root / "bin"
        tools.mkdir()
        (tools / "python3").symlink_to(sys.executable)
        lake = tools / "lake"
        lake.write_text("""#!/bin/sh
set -eu
case "$*" in
    build*)
        mkdir -p .lake/build/lib/lean
        shift
        for module do touch ".lake/build/lib/lean/$module.olean"; done ;;
    *--nonce*)
        while [ "$1" != --nonce ]; do shift; done
        echo "AUDIT PASS $2" ;;
    *leanchecker*) echo leanchecker ;;
esac
""")
        lake.chmod(0o755)
        witness = (TEMPLATES / "packet/verify.py").read_text()
        manifest = repo / "lake-manifest.json"
        pins = [
            {"type": "git", "name": "formal_conjectures", "rev": FC_PIN},
            {"type": "git", "name": "mathlib", "rev": "b" * 40},
        ]
        valid = {"packages": pins}

        def verify(data, prefix_marker=None):
            if data is None:
                manifest.unlink(missing_ok=True)
            else:
                manifest.write_text(json.dumps(data))
            script = witness.replace(prefix_marker, "NOT_" + prefix_marker) if prefix_marker else witness
            (repo / "scripts/verify_witness.py").write_text(script)
            return subprocess.run(
                ["sh", "verify.sh"],
                cwd=repo,
                env={"PATH": str(tools) + os.pathsep + os.defpath},
                text=True,
                capture_output=True,
                timeout=15,
            )

        baseline = verify(valid)
        self.assertEqual(baseline.returncode, 0, baseline.stdout + baseline.stderr)
        paths = [{"type": "path", "name": p["name"], "dir": p["name"]} for p in pins]
        cases = {
            "missing manifest": verify(None),
            "missing packages": verify({}),
            "empty packages": verify({"packages": []}),
            "path-only dependencies": verify({"packages": paths}),
            "floating revision": verify({"packages": [pins[0], dict(pins[1], rev="main")]}),
            "prefixed control": verify(valid, prefix_marker="CONTROL_OK"),
            "prefixed fault": verify(valid, prefix_marker="VIOLATION:"),
        }
        self.assertEqual([name for name, run in cases.items() if run.returncode == 0], [])

    @unittest.skipUnless(os.name == "posix", "execution limits require POSIX")
    def test_packet_template(self):
        packet = TEMPLATES / "packet"
        self.assertTrue((packet / "verify.py").is_file())
        shutil.copytree(packet, self.root / "packet")
        self.cli(
            "packet_gate",
            "run",
            "--script",
            "packet/verify.py",
            "--verify-self-tests",
            "--out",
            "packet/gate0_receipt.json",
        )
        self.cli("packet_gate", "check", "--packet-dir", "packet", "--require-doc", "--require-self-tests")

    def test_source_order(self):
        text = (DOCS / "05-sources-and-databases.md").read_text()
        expected = list(prior_work.sources())
        matches = []
        for line in text.splitlines():
            if not line.startswith("|"):
                continue
            for cell in line.split("|"):
                key = cell.strip(" *" + chr(96))
                if key in expected:
                    matches.append(key)
                    break
        self.assertEqual(matches[: len(expected)], expected)

    def test_forcing_pins(self):
        lines = (DOCS / "06-lean-and-forcing-toolkits.md").read_text().splitlines()
        repos = forcing_fetch.repositories()
        self.assertEqual(len(repos), 7)
        for repo in repos:
            self.assertTrue(
                any(repo["url"] in line and repo["commit_sha"][:12] in line for line in lines), repo["id"]
            )

    def test_all_documented_commands(self):
        scripts = set()
        failures = []
        for path in MARKDOWN:
            for script, args in commands(path.read_text()):
                scripts.add(script)
                with (
                    contextlib.redirect_stderr(io.StringIO()) as errors,
                    contextlib.redirect_stdout(io.StringIO()),
                ):
                    try:
                        parse_command(script, args)
                    except ValueError as error:
                        failures.append((str(path.relative_to(ROOT)), script, str(error)))
                    except SystemExit as error:
                        if error.code:
                            failures.append(
                                (str(path.relative_to(ROOT)), script, errors.getvalue().splitlines()[-1])
                            )
        self.assertFalse(failures, failures)
        self.assertEqual(scripts, {p.stem for p in (ROOT / "tools").glob("*.py") if p.stem != "leanlex"})

    def test_links_and_repo_paths(self):
        bad = []
        for path in MARKDOWN:
            text = path.read_text()
            bad.extend((path.name, line) for line, _ in release_check.broken_links(ROOT, path, text))
            for link in re.findall(
                r"(?<![/\w])(?:docs|prompts|templates|tools|skills|tests|data)/[\w./-]+"
                r"\.(?:md|lean(?:\.tmpl)?|py|json|csv|tsv|sh|cff|yaml)\b",
                text,
            ):
                if link == "data/problems.yaml":  # Path in the remote community database.
                    continue
                if not (ROOT / link).is_file():
                    bad.append((str(path.relative_to(ROOT)), link))
        self.assertEqual(bad, [])

    def assert_counts(self, rows, summary):
        status = Counter(row["ledger_status"] for row in rows)
        tiers = Counter(row["tractability_tier"][:6] for row in rows)
        totals = [
            len(rows),
            status["open"],
            status["partial"],
            *(tiers["Tier " + c] for c in "ABCD"),
            sum(bool(row["prize"]) for row in rows),
            sum(row["formalized"] is True for row in rows),
            len(rows),
        ]
        self.assertEqual([int(x) for x in re.findall(r"\d+", summary)], totals)

    def test_catalog_counts_and_profile_links(self):
        data = json.loads((ROOT / "data/open_problems.json").read_text())
        rows = data["problems"]
        overview = (CATALOG / "README.md").read_text()
        total_row = next(line for line in overview.splitlines() if re.match(r"\|\s*\**Total\b", line))
        self.assert_counts(rows, total_row)
        domains = dict(
            re.findall(
                r"^\| \[([^]]+)\]\(by-domain/[^)]+\.md\) \|([^\n]+)",
                overview.split(total_row)[0],
                re.MULTILINE,
            )
        )
        self.assertEqual(set(domains), {row["domain"] for row in rows})
        for domain, summary in domains.items():
            with self.subTest(domain=domain):
                self.assert_counts([row for row in rows if row["domain"] == domain], summary)
        master = (CATALOG / "CATALOGUE.md").read_text()
        links = re.findall(r"\[#(\d+)\]\((by-domain/[^)]+)\)", master)
        self.assertEqual(sorted(int(n) for n, _ in links), sorted(row["id"] for row in rows))
        pages = {p.name: p.read_text() for p in (CATALOG / "by-domain").glob("*.md")}
        for n, link in links:
            parsed = urlsplit(link)
            self.assertEqual(parsed.fragment, f"problem-{n}")
            self.assertIn(f'id="problem-{n}"', pages[Path(unquote(parsed.path)).name])

    def test_catalog_editorial_hygiene(self):
        rows = json.loads((ROOT / "data/open_problems.json").read_text())["problems"]
        malformed = re.compile(
            r"(?<!\.)\.\)|\.{4,}\)|[,-]\s+\)|\{[^{}]*\d\.[A-Za-z]|lcm\(\d+\.(?!\.)"
            r"|\b(?:[nkrq]\s*=\s*|on (?=\d+\.\d+ vertices)|bracketed around )\d+\.\d+\b"
        )
        findings = []
        for row in rows:
            for key, value in row.items():
                if isinstance(value, str) and (match := malformed.search(value)):
                    findings.append((row["id"], key, match[0][-24:]))
        self.assertFalse(findings, findings)

    def test_catalog_tone(self):
        rows = json.loads((ROOT / "data/open_problems.json").read_text())["problems"]
        jargon = re.compile(r"\b(?:DotCSV['’]s|Emeralds?)\b", re.IGNORECASE)
        findings = []
        for row in rows:
            for key in ("why_hard", "strategy_forward"):
                if editorial_exclamation(row[key]) or jargon.search(row[key]):
                    findings.append((row["id"], key))
        self.assertFalse(findings, findings)

    def test_math_punctuation(self):
        for text in ("n! + 1", "x != y", "v_p(a_1!)", "lcm(1!-1,...,n!-1)", r"$4!\,x$"):
            self.assertFalse(editorial_exclamation(text), text)
        for text in ("Solved!", "even n = 4!)", "immediately! Try it.", "see #123!", "for all n!"):
            self.assertTrue(editorial_exclamation(text), text)

    def test_landmark_barrier_direction(self):
        ambiguous = re.compile(
            r"\beither\s+direction\b|\bto\s*(?:/|\bor\b)\s*from\s+a\s+named\s+(?:landmark|open)\b",
            re.IGNORECASE,
        )
        paths = [*DOCS.glob("08-*.md"), *(ROOT / "prompts").rglob("*.md"), *TEMPLATES.rglob("*.md")]
        findings = []
        for path in paths:
            text = path.read_text()
            for match in ambiguous.finditer(text):
                findings.append((str(path.relative_to(ROOT)), text.count("\n", 0, match.start()) + 1))
        self.assertEqual(findings, [])

    def test_claim_state_summary(self):
        data = json.loads((ROOT / "data/open_problems.json").read_text())
        counts = Counter(r["claim_state"] or "unreviewed" for r in data["problems"])
        self.assertEqual(data["claim_state_summary"], dict(counts))

    def test_catalog_upstream_declarations(self):
        path = ROOT / "data/formal_conjectures_declarations.json"
        self.assertTrue(path.is_file(), path.name)
        index = json.loads(path.read_text())
        self.assertEqual(index["commit"], FC_PIN)
        entries = index["problems"]
        rows = json.loads((ROOT / "data/open_problems.json").read_text())["problems"]
        for row in rows:
            key = str(row["id"])
            with self.subTest(problem=key):
                refs = set(re.findall(r"Erdos\d+\.[A-Za-z0-9_.]+", row["target_clause"]))
                if not row["formalized"] and key not in entries:
                    self.assertFalse(refs, refs)
                    continue
                self.assertIn(key, entries)
                entry = entries[key]
                self.assertEqual(refs - set(entry["all_declarations"]), set())
                solved = set(entry["research_solved"])
                if row["claim_state"] == "unclaimed":
                    main = f"Erdos{key}.erdos_{key}"
                    self.assertNotIn(main, solved)
                    self.assertEqual({name for name in solved if name.startswith(main + ".parts.")}, set())
                if row["claim_state"] != "main-claimed":
                    self.assertEqual(refs & solved, set())

    def test_tier_a_excludes_main_claims(self):
        rows = json.loads((ROOT / "data/open_problems.json").read_text())["problems"]
        conflicts = [
            row["id"]
            for row in rows
            if re.match(r"^Tier A\b", row["tractability_tier"]) and row["claim_state"] == "main-claimed"
        ]
        self.assertEqual(conflicts, [])

    def test_banned_names(self):
        # Fingerprints let us test known regressions without embedding the identifiers.
        blocked = {
            "71f513d6e25851e28255d5962dbc4d9280382b0876d433367d5106c4d9a4cdef",
            "5ca6d54a135db4fef3d3c601f11f834ac918c9ab05fd6179c795f21f049f8b23",
            "38226766e757187740d98fcb2623af1d3953dccf5327f556c7a54015b68ecb5a",
        }
        paths = MARKDOWN + [ROOT / "data/open_problems.json", ROOT / "data/open_problems.csv"]
        found = []
        for path in paths:
            words = re.findall(r"[a-z]+", path.read_text().casefold())
            candidates = set(words)
            candidates.update(a + " " + b for a, b in pairwise(words))
            if any(hashlib.sha256(word.encode()).hexdigest() in blocked for word in candidates):
                found.append(str(path.relative_to(ROOT)))
        self.assertEqual(found, [])


if __name__ == "__main__":
    unittest.main()
