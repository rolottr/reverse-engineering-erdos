import csv
import json
import os
import re
import unittest
from concurrent.futures import ThreadPoolExecutor
from unittest.mock import patch

from support import CliCase

from tools import attempts, forcing_fetch, release_check
from tools import sync_open_problems as sync


class Attempts(CliCase):
    def setUp(self):
        super().setUp()
        self.log = self.root / "log.tsv"
        self.common = [
            "--file",
            self.log,
            "--hypothesis",
            'case "one"',
            "--run",
            "verify",
            "--result",
            "replayed",
            "--stage",
            "proving",
            "--outcome",
            "pass",
            "--family",
            "example",
            "--seat",
            "A",
            "--route",
            "R1",
        ]

    def add(self, seconds="30", problem="7", kept="yes", **kwargs):
        return self.cli(
            "attempts",
            "add",
            *self.common,
            "--duration-sec",
            seconds,
            "--problem",
            problem,
            "--kept",
            kept,
            **kwargs,
        )

    def test_append_and_efficiency(self):
        self.add(seconds="360")
        original = self.log.read_bytes()
        self.add(seconds="540", kept="no")
        self.add(problem="9", seconds="0")
        self.assertTrue(self.log.read_bytes().startswith(original))
        self.assertEqual(len(attempts.FIELDS), 12)
        self.assertEqual(attempts.read(self.log)[0]["lane"], "example/A")
        self.cli("attempts", "check", "--file", self.log)
        out = self.cli("attempts", "show", "--file", self.log, "--problem", "7", "--last", "1")
        self.assertEqual(len(out.stdout.splitlines()), 2)
        report = json.loads(self.cli("efficiency", "--attempts", self.log, "--json").stdout)
        self.assertEqual(report[0]["kept_per_hour"], 4)
        self.assertIsNone(report[1]["kept_per_hour"])
        self.assertEqual(report[0]["outcomes"], {"pass": 2})
        self.assertIn("900", self.cli("efficiency", "--file", self.log, "--problem", "7").stdout)

    def test_bad_rows_do_not_modify_log(self):
        self.add()
        original = self.log.read_bytes()
        for value in ("nan", "-1", "inf", "4\t"):
            self.add(seconds=value, status=1)
        self.add(kept="bad", status=1)
        self.assertEqual(self.log.read_bytes(), original)
        self.log.write_bytes(original.rstrip())
        self.add(status=1)
        self.log.write_bytes(original + b"bad\trow\n")
        self.cli("attempts", "check", "--file", self.log, status=1)
        self.cli("efficiency", "--file", self.log, status=1)

    @unittest.skipUnless(attempts.fcntl, "POSIX file locking")
    def test_concurrent_append(self):
        with ThreadPoolExecutor(max_workers=4) as pool:
            list(pool.map(self.add, map(str, range(8))))
        self.assertEqual(sorted(int(r["duration_sec"]) for r in attempts.read(self.log)), list(range(8)))


class Forcing(CliCase):
    def test_inventory(self):
        entries = json.loads(self.cli("forcing_fetch", "--json").stdout)
        self.assertEqual(len(entries), 7)
        for item in entries:
            self.assertRegex(item["commit_sha"], "^[a-f0-9]{40}$")
            self.assertTrue(item["license_and_notice_files"])
            self.assertTrue(all(v.startswith("leanprover/lean4:v4.") for v in item["toolchains"].values()))
        selected = self.cli("forcing_fetch", "--list", "--only", "YesMetaZFC")
        self.cli("forcing_fetch", "--list", "--clone-dir", ".", status=2)
        self.assertEqual(len(selected.stdout.splitlines()), 1)
        self.cli("forcing_fetch", "--only", "missing", status=2)

    def test_pinned_read_only_and_refuse_overwrite(self):
        repo = forcing_fetch.repositories()[0]
        calls = []

        def fake(root, *args):
            calls.append(args)
            if args[0] == "checkout":
                (root / "Example.lean").write_text("example : True := trivial")
            return repo["commit_sha"] if args[-1] == "FETCH_HEAD" else "0" * 40

        with patch.object(forcing_fetch, "git", fake):
            summary = forcing_fetch.fetch(repo, self.root)
            self.assertEqual(summary["read_only_files"], 1)
            file = self.root / repo["id"] / "Example.lean"
            self.assertEqual(file.stat().st_mode & 0o222, 0)
            self.assertTrue(any("--depth=1" in args for args in calls))
            self.assertTrue(any("--filter=blob:none" in args for args in calls))
            self.assertTrue(any("--no-recurse-submodules" in args for args in calls))
            with self.assertRaises(ValueError):
                forcing_fetch.fetch(repo, self.root)

    def test_failed_pin_is_not_installed(self):
        with patch.object(forcing_fetch, "git", return_value="0" * 40), self.assertRaises(ValueError):
            forcing_fetch.fetch(forcing_fetch.repositories()[1], self.root)
        self.assertFalse(list(self.root.iterdir()))


class Release(CliCase):
    def test_redacted_findings(self):
        values = [
            "/" + "Users" + "/sample",
            "/" + "home" + "/sample",
            "test" + "@example.org",
            "192." + "168.0.2",
            "172." + "31.1.1",
            "10." + "2.3.4",
            "mac-" + "studio",
            "bot" + "farm",
            "Gemini" + " CLI",
        ]
        (self.root / "draft.txt").write_text("\n".join(values))
        report = self.cli("release_check", "--repo", self.root, status=1)
        self.assertEqual(len(report.stderr.splitlines()), len(values))
        for value in values:
            self.assertNotIn(value, report.stderr)

    def test_json_and_lean(self):
        script = self.root / "Demo.lean"
        script.write_text('def text := "sorry"\n/- admit -/\n-- native_decide')
        self.assertFalse(list(release_check.scan(self.root)))
        script.write_text("by sorry\nby admit\nby native_decide")
        for i, contents in enumerate(('{"x":1,"x":2}', "{", "[NaN]")):
            (self.root / f"{i}.json").write_text(contents)
        findings = list(release_check.scan(self.root))
        self.assertEqual(sum("invalid JSON" in x for x in findings), 3)
        self.assertEqual(sum("forbidden Lean" in x for x in findings), 3)

    def test_lean_template_allows_only_the_hole(self):
        path = self.root / "Demo.lean.tmpl"
        path.write_text("example : True := by sorry")
        self.assertFalse(list(release_check.scan(self.root)))
        for text in (
            "axiom x : False",
            "unsafe def x := 1",
            "by native_decide",
            "by admit",
            "by decide +native",
            "by «sorryAx»",
            "-- " + "/" + "home" + "/private",
        ):
            with self.subTest(text=text):
                path.write_text(text)
                self.assertTrue(list(release_check.scan(self.root)))

    @unittest.skipUnless(os.name == "posix", "requires file symlinks")
    def test_lean_symlink_keeps_strict_policy(self):
        stub = self.root / "Demo.lean.tmpl"
        stub.write_text("example : True := by sorry")
        (self.root / "Demo.lean").symlink_to(stub.name)
        self.assertEqual(list(release_check.scan(self.root)), ["Demo.lean:1: forbidden Lean token"])

    def test_relative_links_and_ignored_metadata(self):
        (self.root / "with space.md").write_text("# Page")
        (self.root / ".git").write_text("/" + "home" + "/private")
        doc = self.root / "README.md"
        doc.write_text(
            "[page](with%20space.md#page)\n[web](https://example.org)\n"
            "\x60[code](example.md)\x60\n~~~\n[code](missing)\n~~~\n"
        )
        self.cli("release_check", "--repo", self.root)
        doc.write_text("[ref]: missing.md\n[bad](../outside)\n![image](missing.png)")
        self.assertEqual(len(list(release_check.scan(self.root))), 3)


class Repository(unittest.TestCase):
    def test_hygiene_and_json(self):
        self.assertEqual(list(release_check.scan(sync.ROOT)), [])
        for path in (sync.ROOT / "data").glob("*.json"):
            self.assertIsInstance(json.loads(path.read_text(encoding="utf-8")), (dict, list))

    def test_skill_contracts(self):
        names = {
            "prior-work-search",
            "statement-check",
            "check-first",
            "counterexample-hunt",
            "new-pathways",
            "lemma-map",
            "stop-rule",
            "lean-gate",
            "blind-review",
            "palomar-packaging",
            "release-checklist",
            "swarm-coordinator",
        }
        for name in names:
            text = (sync.ROOT / "skills" / name / "SKILL.md").read_text(encoding="utf-8")
            self.assertRegex(text, rf"^---\nname: {name}\ndescription: [^\n]+\n---\n")
            for tool in re.findall(r"tools/[\w_]+\.py", text):
                self.assertTrue((sync.ROOT / tool).is_file(), tool)
            for term in (
                "research/<N>/BLACKBOARD.md",
                "research/attempts.tsv",
                "Erdos<N>.erdos_<N>",
                "FormalConjectures.ErdosProblems.«N»",
                "G1–G7",
                "4 h",
                "3 rounds",
                "12 prover-hours",
                "48 h",
                "KNOWN",
                "TEMPLATE",
                "CLAIM",
                "REFUTED",
                "SURVIVED",
                "GAP",
                "CLOSED",
                "KILL",
            ):
                self.assertIn(term, text, name)

    def test_catalog_pair(self):
        path = sync.CATALOG
        self.assertTrue(path.is_file() and path.with_suffix(".csv").is_file())
        index, meta, key = sync.catalog(path)
        rows = list(index.values())
        self.assertEqual(key, "problems")
        self.assertEqual(meta["summary"], sync.summary(rows))
        for row in rows:
            self.assertIn(row["ledger_status"], ("open", "partial"))
            self.assertTrue(row["statement_summary"] and row["domain"])
            self.assertIn("strategy_forward", row)
        with path.with_suffix(".csv").open(encoding="utf-8", newline="") as stream:
            reader = csv.DictReader(stream)
            fields = reader.fieldnames
            required = set(sync.CSV_FIELDS) - set(sync.ANNOTATIONS)
            self.assertTrue(required <= set(fields) <= set(sync.CSV_FIELDS))
            self.assertEqual(len(fields), len(set(fields)))
            expected = csv.DictReader(sync.csv_text(rows).splitlines(keepends=True))
            for record, actual in zip(expected, reader, strict=True):
                self.assertEqual(actual, {k: record[k] for k in fields}, record["id"])
