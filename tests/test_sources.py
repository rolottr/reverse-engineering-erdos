import csv
import json
import os
import sys
from unittest.mock import patch

from support import CliCase

from tools import prior_work as prior
from tools import sync_open_problems as sync


class PriorWork(CliCase):
    def test_manifest(self):
        sources = prior.sources()
        self.assertEqual(len(sources), 20)
        for key, source in sources.items():
            self.assertRegex(key, "^[a-z]+$")
            self.assertTrue(source["name"])
            self.assertTrue(source["url"].startswith("https://"))
        self.assertIn("/contents/audits/", sources["review"]["audits_url"])
        self.assertNotIn("ref=", sources["review"]["audits_url"])

    def test_replay_deterministic_without_network(self):
        fixtures = json.loads(prior.FIXTURES.read_text().replace("{n}", "15"))
        with patch.object(prior, "download", side_effect=AssertionError):
            checker = prior.Search(15, fixtures=fixtures)
            for spec in prior.sources().values():
                with self.subTest(source=spec["id"]):
                    record = checker.check(spec)
                    self.assertEqual(record["status"], "ok", record)
                    self.assertTrue(record["hits"])
                    self.assertIsNone(record["checked_at"])
        results = []
        for _ in range(2):
            self.cli(
                "prior_work",
                "--problem",
                "15",
                "--offline-fixtures",
                "--out-json",
                "sub/record.json",
                "--out-md",
                "report.md",
            )
            results.append((self.root / "sub/record.json").read_bytes())
        self.assertEqual(*results)
        data = json.loads(results[0])
        self.assertTrue(data["offline"])
        self.assertEqual(len(data["sources"]), 20)
        self.assertIn("OFFLINE FIXTURES", (self.root / "report.md").read_text())

    def test_missing_and_malformed_sources_fail_closed(self):
        (self.root / "test.json").write_text('{"ledger": [{"id": 8, "status": "open"}]}')
        proc = self.cli(
            "prior_work",
            "--problem",
            "7",
            "--offline-fixtures",
            "test.json",
            "--out-json",
            "report.json",
            status=1,
        )
        self.assertIn("Not checked", proc.stdout)
        rows = json.loads((self.root / "report.json").read_text())["sources"]
        self.assertTrue(all(r["status"] == "error" for r in rows))

    def test_sidebar_and_partial_results_are_not_problem_status(self):
        fixtures = {
            "problem": ["#7 A special case was proved in the literature."],
            "tracker": ["Press enter to open. Problem 7 Status Claimed", {"claims": []}],
        }
        search = prior.Search(7, fixtures=fixtures)
        self.assertEqual(search.check(prior.sources()["problem"])["hits"][0]["title"], "status not shown")
        self.assertEqual(search.check(prior.sources()["tracker"])["hits"][0]["title"], "Claimed")

    def test_bulk_range_exact_number_and_file_paths(self):
        search = prior.Search(7)
        for text in ("ErdosProblems/7.lean", "Erdős #7", "audits 3–10", "erdos_7"):
            self.assertTrue(search.mentions(text))
        for text in ("ErdosProblems/70.lean", "Erdős #77", "7 comments", "audits 8-30"):
            self.assertFalse(search.mentions(text))

    def test_review_open_pr_pagination_and_paths(self):
        def pr(num, title):
            return {"number": num, "html_url": f"https://example.org/{num}", "title": title}

        data = {
            "review": [
                None,
                [pr(1, "batch"), pr(2, "Erdős 7")],
                [pr(3, "other")],
                [{"filename": "other"}, {"filename": "more"}],
                [{"filename": "audits/FormalConjectures/ErdosProblems/7/v.md"}],
                {"total_count": 0, "items": [], "incomplete_results": False},
            ]
        }
        with patch.object(prior, "PAGE_SIZE", 2):
            row = prior.Search(7, fixtures=data).check(prior.sources()["review"])
        self.assertEqual(row["status"], "ok", row)
        self.assertEqual([r["url"][-1] for r in row["hits"]], ["2", "1"])

    def test_caps_and_partial_results(self):
        data = {"palomar": [{"entries": [{"title": "Erdős 7", "path": "entry"}], "next": "x"}]}
        with patch.object(prior, "MAX_REGISTRY_PAGES", 1):
            row = prior.Search(7, fixtures=data).check(prior.sources()["palomar"])
        self.assertEqual(row["status"], "error")
        self.assertEqual(len(row["hits"]), 1)
        data = {"code": [{"incomplete_results": True, "total_count": 0, "items": []}]}
        self.assertEqual(prior.Search(7, fixtures=data).check(prior.sources()["code"])["status"], "error")

    def test_untrusted_markup(self):
        record = {
            "offline": True,
            "problem": 5,
            "sources": [
                {
                    "name": "Demo",
                    "url": "https://example.org",
                    "status": "ok",
                    "hits": [{"title": "<script>\n|[x]", "url": "https://example.org/)"}],
                }
            ],
        }
        text = prior.markdown(record)
        self.assertNotIn("<script>", text)
        self.assertIn(r"\|", text)
        self.assertIn("%29", text)

    def test_github_token_scoped_to_api(self):
        from io import BytesIO

        calls = []

        def capture(req, **kwargs):
            calls.append(req)
            stream = BytesIO(b"ok")
            stream.headers = {}
            return stream

        with (
            patch.dict(os.environ, {"GH_TOKEN": "sample"}),
            patch.object(prior.urllib.request, "urlopen", capture),
        ):
            prior.download(prior.GITHUB + "search/code")
            prior.download("https://example.org")
        self.assertEqual(calls[0].get_header("Authorization"), "Bearer sample")
        self.assertIsNone(calls[1].get_header("Authorization"))
        self.assertNotIn("Authorization", calls[0].headers)


class Catalog(CliCase):
    def setUp(self):
        super().setUp()
        self.data = self.root / "open.json"
        self.live = self.root / "ledger.json"
        self.old = [
            {
                "id": 7,
                "tier": "B",
                "strategy": "parity | density",
                "formalized": True,
                "domain": "Number theory",
                "statement": "old",
                "prize": "$1,000",
            },
            {"id": 3, "tier": "A", "statement": "finite", "formalized": False, "prize": 5},
        ]
        self.new = [
            {"id": 7, "statement": "new", "topics": ["Primes"], "status": "partial"},
            {"id": 15, "statement": "newer", "topics": ["Geometry"]},
        ]
        self.data.write_text(json.dumps(self.old))
        self.live.write_text(json.dumps({"total": 2, "items": self.new}))

    def run_sync(self, *args, **kwargs):
        return self.cli(
            "sync_open_problems", "sync", "--data", self.data, "--ledger-file", self.live, *args, **kwargs
        )

    def test_filters_and_markdown(self):
        text = self.cli(
            "sync_open_problems",
            "query",
            "--data",
            self.data,
            "--domain",
            "number",
            "--prize-min",
            "1000",
            "--formalized",
            "--tier",
            "b",
            "--search",
            "Parity",
            "--json",
        ).stdout
        self.assertEqual(json.loads(text), self.old[:1])
        table = self.cli("sync_open_problems", "query", "--data", self.data, "--formalized", "false").stdout
        self.assertIn("finite", table)
        self.assertNotIn("old", table)

    def test_curated_shape_and_unknown_status(self):
        row = sync.curated_row(7, {}, self.new[0], {"prize": "£25", "status": "open"}, {7})
        row.update(
            domain="Set Theory",
            tractability_tier="Tier A (High)",
            strategy_forward="preserve this",
            prize_usd_approx=32,
            subtopics=["Extra"],
        )
        self.data.write_text(json.dumps({"schema_version": "1.0.0", "summary": {}, "problems": [row]}))
        self.run_sync()
        data = json.loads(self.data.read_text())
        self.assertEqual(data["summary"]["total_open_problems"], 2)
        self.assertEqual(data["summary"]["by_tractability_tier"], {"Tier A (High)": 1, "Unrated": 1})
        self.assertIsNone(data["problems"][1]["formalized"])
        self.assertEqual(data["problems"][0]["subtopics"], ["Primes", "Extra"])
        self.assertEqual(data["problems"][0]["strategy_forward"], "preserve this")
        self.assertEqual(data["sources"]["erdosledger_open"]["partial_count"], 1)
        result = self.cli(
            "sync_open_problems",
            "query",
            "--data",
            self.data,
            "--tier",
            "A",
            "--prize-min",
            "30",
            "--domain",
            "set theory",
            "--format",
            "json",
        )
        self.assertEqual([r["id"] for r in json.loads(result.stdout)], [7])
        with self.data.with_suffix(".csv").open(newline="", encoding="utf-8") as stream:
            reader = csv.DictReader(stream)
            self.assertEqual(reader.fieldnames, sync.CSV_FIELDS)
            self.assertEqual(next(reader)["formalized"], "yes")

    def test_sync_rebuilds_claim_summary_and_scope(self):
        kept = sync.curated_row(7, {}, self.new[0], None, None)
        kept["claim_state"] = "partial-claim"
        removed = {**kept, "id": 3, "claim_state": "main-claimed"}
        original = {
            "problems": [kept, removed],
            "summary": {},
            "claim_state_summary": {"main-claimed": 1, "partial-claim": 1},
            "scope_note": "Previous release with 245 exclusions",
        }
        self.data.write_text(json.dumps(original))
        self.live.write_text(json.dumps({"asOf": "2026-12-26", "items": self.new}))
        self.run_sync("--out-json", self.root / "updated.json")
        self.assertEqual(json.loads(self.data.read_text()), original)
        updated = json.loads((self.root / "updated.json").read_text())
        self.assertEqual(updated["claim_state_summary"], {"partial-claim": 1, "unreviewed": 1})
        self.assertIsNone(updated["problems"][1]["claim_state"])
        self.assertIn("2 problems", updated["scope_note"])
        self.assertIn("1 strictly open + 1 partial as of 2026-12-26", updated["scope_note"])
        self.assertNotIn("245", updated["scope_note"])

        self.live.write_text(json.dumps([{**self.new[0], "status": "open"}]))
        self.run_sync()
        refreshed = json.loads(self.data.read_text())
        self.assertEqual(refreshed["claim_state_summary"], {"partial-claim": 1})
        self.assertIn("1 strictly open + 0 partial", refreshed["scope_note"])
        self.assertNotIn("as of", refreshed["scope_note"])

    def test_tracker_pagination(self):
        pages = [
            {"page": i, "total": 2, "problems": [{"id": i, "research": {"status": "claimed"}}]}
            for i in (1, 2)
        ]
        with patch.object(sync, "download", side_effect=map(json.dumps, pages)):
            self.assertEqual(sync.tracker_index("url"), {1: "claimed", 2: "claimed"})
        pages[1]["problems"][0]["id"] = 1
        with (
            patch.object(sync, "download", side_effect=map(json.dumps, pages)),
            self.assertRaises(ValueError),
        ):
            sync.tracker_index("url")

    def test_round_trip_annotations_and_csv(self):
        report = json.loads(self.run_sync().stdout)
        self.assertEqual(report["added"], [15])
        self.assertEqual(report["removed_unconfirmed"], [3])
        self.assertEqual(report["solved"], [])
        rows = json.loads(self.data.read_text())
        self.assertEqual(rows[0]["strategy"], self.old[0]["strategy"])
        self.assertEqual(rows[0]["status"], "partial")
        self.assertEqual(rows[0]["tier"], "B")
        self.assertEqual(rows[0]["statement"], "new")
        with self.data.with_suffix(".csv").open(newline="") as stream:
            csv_rows = list(csv.DictReader(stream))
        self.assertEqual([int(row["id"]) for row in csv_rows], [7, 15])
        self.assertEqual(csv_rows[0]["strategy"], rows[0]["strategy"])
        self.assertFalse(json.loads(self.run_sync().stdout)["added"])

    def test_envelope_and_dry_run(self):
        text = json.dumps({"problems": self.old, "count": 2, "extra": 1})
        self.data.write_text(text)
        self.run_sync("--dry-run")
        self.assertEqual(self.data.read_text(), text)
        self.assertFalse(self.data.with_suffix(".csv").exists())
        self.run_sync()
        updated = json.loads(self.data.read_text())
        self.assertEqual(updated["extra"], 1)
        self.assertEqual(sync.number(updated["problems"][0]), 7)

    def test_reject_bad_response_without_overwrite(self):
        initial = self.data.read_bytes()
        for bad in (
            [],
            {"items": self.new, "total": 10},
            [self.new[0]] * 2,
            [{"id": 7}],
            [{"id": True, "statement": "x"}],
            [{"id": 1, "statement": "x", "status": "solved"}],
        ):
            with self.subTest(bad=bad):
                self.live.write_text(json.dumps(bad))
                self.run_sync(status=1)
                self.assertEqual(self.data.read_bytes(), initial)
                self.assertFalse(self.data.with_suffix(".csv").exists())

    def test_live_pages_and_solved_confirmation(self):
        url = prior.sources()["ledger"]["open_url"]
        first = {"items": self.new[:1], "total": 2, "next": "?offset=1", "sha": "abc"}
        last = {"items": self.new[1:], "total": 2, "sha": "abc", "offset": 1}
        with patch.object(
            sync, "download", side_effect=map(json.dumps, [first, last, {"id": 3, "status": "proved"}])
        ) as fetch:
            with (
                patch.object(sys, "argv", ["sync", "sync", "--data", str(self.data)]),
                patch("builtins.print") as out,
            ):
                sync.main()
            self.assertEqual(fetch.call_args_list[1].args[0], url + "?offset=1")
            self.assertEqual(json.loads(out.call_args.args[0])["solved"], [3])
        bad = json.dumps({**first, "next": "https://example.org/"})
        with patch.object(sync, "download", return_value=bad), self.assertRaises(ValueError):
            sync.ledger(url)

    def test_enrichment(self):
        yaml = '- number: "7"\n  prize: "$1,500"\n  formalized:\n    state: "yes"\n'
        row = sync.merge({}, {7: self.new[0]}, prior.yaml_records(yaml))[0]
        self.assertEqual(row["prize"], 1500)
        self.assertTrue(row["formalized"])
        tree = {"tree": [{"path": "FormalConjectures/ErdosProblems/15.lean"}], "truncated": False}
        with patch.object(sync, "download", return_value=json.dumps(tree)):
            self.assertEqual(sync.formal_index("url"), {15})
        incomplete = json.dumps({**tree, "truncated": True})
        with patch.object(sync, "download", return_value=incomplete), self.assertRaises(ValueError):
            sync.formal_index("url")

    def test_curated_drift_and_new_annotations(self):
        row = sync.curated_row(7, {}, {**self.new[0], "statement": "before"}, None, None)
        annotations = {k: "annotation " + k for k in sync.ANNOTATIONS}
        row.update(annotations, statement_summary="editorial paraphrase")
        self.data.write_text(json.dumps({"summary": {}, "problems": [row]}))
        report = json.loads(self.run_sync().stdout)
        self.assertEqual(report["changed_statements"], [7])
        self.assertEqual(report["potentially_stale_annotations"], [7])
        output = json.loads(self.data.read_text())["problems"][0]
        self.assertEqual(output["statement_summary"], "editorial paraphrase")
        with self.data.with_suffix(".csv").open(newline="") as stream:
            exported = next(csv.DictReader(stream))
        for k, v in annotations.items():
            self.assertEqual(output[k], v)
            self.assertEqual(exported[k], v)
        self.assertFalse(json.loads(self.run_sync().stdout)["changed_statements"])

    def test_no_invented_edits_from_catalogue_paraphrases(self):
        row = sync.curated_row(7, {}, self.new[0], None, None)
        row.pop("ledger_statement_sha256")
        row["statement_summary"] = "paraphrase"
        for before in ("old", "new"):
            diff = sync.changes({7: row}, [row], {7: self.new[0]}, before, "new")
            self.assertEqual(diff["changed_statements"], [])
            self.assertEqual(diff["unverified_statements"], [] if before == "new" else [7])

    def test_markdown_preserves_math(self):
        tex = r"$\aleph_1 \not\to (x_1, 3)^2$"
        self.old[0]["statement"] = "<b>A & B</b>\n" + "long " * 22 + tex + " | check"
        self.data.write_text(json.dumps(self.old))
        text = self.cli("sync_open_problems", "query", "--data", self.data, "--format", "md").stdout
        self.assertIn(tex, text)
        self.assertIn(r"\| check", text)
        self.assertIn("A & B", text)
        self.assertNotIn("<b>", text)
        self.assertNotIn("&amp;", text)


class LiveRegressions(CliCase):
    def check(self, key, replies):
        return prior.Search(7, fixtures={key: replies}).check(prior.sources()[key])

    def test_pr_filter_and_long_open_page(self):
        for key in ("upstream", "review"):
            prs = [{"number": i, "title": f"update another theorem {i}"} for i in range(1, 100)]
            prs.append({"number": 100, "title": "Erdős Problem 732"})
            second = [
                {
                    "number": 101,
                    "title": "general changes",
                    "labels": [{"name": "batch"}],
                    "html_url": "https://example.org/101",
                },
                {
                    "number": 102,
                    "title": "edits",
                    "body": "multiple Erdős problems",
                    "html_url": "https://example.org/102",
                },
                {"number": 103, "title": "Erdős 7", "html_url": "https://example.org/103"},
            ]
            replies = ([None] if key == "review" else []) + [
                prs,
                second,
                [{"filename": "ErdosProblems/7.lean"}],
                [{"filename": "other"}],
                {"total_count": 0, "items": [], "incomplete_results": False},
            ]
            result = self.check(key, replies)
            self.assertEqual(result["status"], "ok", result)
            self.assertEqual(len(result["hits"]), 2)

    def test_long_registry_and_cursor_reset(self):
        replies = [{"entries": [], "next": str(i)} for i in range(12)]
        replies.append({"entries": [{"title": "Erdős problem 7", "path": "/entry"}]})
        actual = self.check("palomar", replies)
        self.assertEqual(actual["status"], "ok", actual)
        self.assertEqual(len(actual["hits"]), 1)
        conflict = prior.urllib.error.HTTPError("url", 409, "stale", {}, None)
        with patch.object(prior.Search, "json", side_effect=[replies[0], conflict, replies[-1]]) as fetch:
            result = prior.Search(7).check(prior.sources()["palomar"])
        self.assertEqual(result["status"], "ok", result)
        self.assertEqual(fetch.call_args_list[0], fetch.call_args_list[2])
        self.assertIn("cursor=", fetch.call_args_list[1].args[0])
        repeated = self.check("palomar", [replies[0], replies[0]])
        self.assertIn("repeated", repeated["error"])

    def test_exact_titles(self):
        html = (
            '<span class="result-count">2</span><h3><a href="/abc">Erdős problem 732</a></h3>'
            '<h3><a href="/xyz"><b>Erdős #7</b></a></h3>'
        )
        row = self.check("hexagon", [html] * 4)
        self.assertEqual(row["status"], "ok")
        self.assertEqual([r["title"] for r in row["hits"]], ["Erdős #7"])
        items = [
            {"link": "https://example.org", "title": title}
            for title in ("Erdos 732", "Erdos problem 7", "other")
        ]
        with patch.object(prior.Search, "json", return_value={"items": items, "has_more": False}) as fetch:
            result = prior.Search(7).check(prior.sources()["overflow"])
        self.assertEqual([h["title"] for h in result["hits"]], ["Erdos problem 7"])
        terms = [prior.urllib.parse.parse_qs(c.args[0].split("?")[1])["q"][0] for c in fetch.call_args_list]
        self.assertEqual(terms, ['"Erdos 7"', '"Erdos #7"', '"Erdos problem 7"'])

    def test_repository_spellings(self):
        items = [
            {"full_name": "example/" + label, "html_url": "https://example.org/" + label}
            for label in ("erdos-7", "Erdos7-lean", "erdos_7", "erdos700", "erdos-70")
        ]
        with patch.object(prior.Search, "github_search", return_value=items) as fetch:
            row = prior.Search(7).check(prior.sources()["repos"])
        self.assertEqual(
            [c.args[1].split()[0] for c in fetch.call_args_list], ["erdos-7", "erdos7", "erdos_7"]
        )
        self.assertEqual(len(row["hits"]), 3)

    def test_daily_report_fallback(self):
        for replies in (
            ["Problem 7", "Report #7"],
            [None, "Report #7"],
            ['Problem 7 <a href="/report/7">Report</a>'],
        ):
            result = self.check("daily", replies)
            self.assertEqual(result["status"], "ok", result)
            self.assertTrue(result["hits"][-1]["url"].endswith("/report/7"))
        self.assertEqual(self.check("daily", ["Problem 7", None])["status"], "ok")
        self.assertEqual(self.check("daily", [None, None])["status"], "error")

    def test_skip_and_baseline_diff(self):
        with patch.object(prior, "download", side_effect=AssertionError):
            result = prior.Search(7, skip_problem_page=True).check(prior.sources()["problem"])
        self.assertEqual(result["status"], "skipped")
        self.assertIsNone(result["checked_at"])
        self.assertFalse(result["hits"])
        args = ["7", "--offline-fixtures", "--skip-problem-page"]
        self.cli("prior_work", *args, "--out-json", "baseline.json", status=1)
        args += ["--diff-baseline", "baseline.json", "--out-json", "release.json"]
        self.assertIn("NO NEW HITS", self.cli("prior_work", *args, status=1).stdout)
        path = self.root / "baseline.json"
        report = json.loads(path.read_text())
        self.assertEqual([r["id"] for r in report["sources"] if r["status"] != "ok"], ["problem"])
        report["sources"][-1]["hits"] = []
        path.write_text(json.dumps(report))
        self.assertIn("NEW HITS (1)", self.cli("prior_work", *args, status=1).stdout)
        self.assertEqual(
            json.loads((self.root / "release.json").read_text())["new_hits"][0]["source"], "overflow"
        )
        path.write_text(json.dumps({**report, "problem": 8}))
        self.assertIn("same schema", self.cli("prior_work", *args, status=1).stderr)
        self.cli("prior_work", *args, "--out-md", "baseline.json", status=2)

    def test_host_intervals_retry_after_and_warning(self):
        import io

        now = [0.0]
        calls = []

        def fetch(req, timeout):
            calls.append(now[0])
            if len(calls) == 7:
                raise prior.urllib.error.HTTPError(req.full_url, 429, "slow", {"Retry-After": "9"}, None)
            reply = io.BytesIO(b"ok")
            reply.headers = {}
            return reply

        def wait(seconds):
            now[0] += seconds

        with (
            patch.object(prior, "_next_request", {}),
            patch.object(prior, "_warned", False),
            patch.object(prior.time, "monotonic", lambda: now[0]),
            patch.object(prior.time, "sleep", wait),
            patch.object(prior.urllib.request, "urlopen", fetch),
            patch.dict(os.environ, {"GH_TOKEN": "", "GITHUB_TOKEN": ""}),
            patch("sys.stderr", new_callable=io.StringIO) as errors,
        ):
            for url in (
                "https://example.org/",
                "https://www.erdosproblems.com/7",
                prior.GITHUB + "search/code",
            ):
                prior.download(url)
                prior.download(url)
            prior.download("https://example.org/retry")
        self.assertEqual(errors.getvalue().count("GH_TOKEN"), 1)
        for actual, expected in zip(calls, (0, 1, 1, 4, 4, 10.1, 10.1, 19.1)):
            self.assertAlmostEqual(actual, expected)
        self.assertEqual(len(calls), 8)
        with patch.object(prior.time, "time", return_value=0):
            self.assertEqual(prior.retry_delay("Thu, 01 Jan 1970 00:00:10 GMT"), 10)
