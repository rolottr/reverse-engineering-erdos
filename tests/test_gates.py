import hashlib
import json
import os
import sys
import unittest
from unittest.mock import patch

from support import CliCase

from tools import lean_gate as lean
from tools import leanlex
from tools import packet_gate as packet


class Lean(CliCase):
    def setUp(self):
        super().setUp()
        (self.root / "Demo.lean").write_text("theorem main : True := trivial\n")
        self.args = ["--root", self.root, "--module", "Demo", "--theorem", "main"]

    def test_lexer(self):
        text = """/- outer /- sorry -/ admit -/
def s := "sorry /-"
def t := r##"admit"##
def c := '"'
def x' := «--»
-- native_decide
theorem t : True := by sorry
"""
        clean = leanlex.blank(text)
        self.assertEqual(len(clean), len(text))
        self.assertEqual(leanlex.BANNED.findall(clean), ["sorry"])
        self.assertIn("sorry", leanlex.blank('s!"text {by sorry}"'))
        for malformed in ('"oops', 'r#"unclosed"', "/-"):
            with self.assertRaises(ValueError):
                leanlex.blank(malformed)

    def test_local_imports_and_prohibited_methods(self):
        (self.root / "Demo.lean").write_text("public meta import all\n  Other\n")
        for token in ("sorry", "admit", "native_decide", "unsafe", "axiom", "debug.skipKernelTC"):
            with self.subTest(token=token):
                (self.root / "Other.lean").write_text("theorem x : True := by " + token)
                failure = self.cli("lean_gate", *self.args, status=1)
                self.assertIn("RESULT: FAIL", failure.stdout)
                self.assertIn("Other.lean", failure.stderr)

    def test_escapes_and_spoof_are_rejected_before_build(self):
        for token in (
            "«sorry»",
            "«sor»ry",
            "admitGoal",
            "decide /- -/ +native",
            "opaque",
            "partial",
            "implemented_by",
            "extern",
            "builtin_initialize",
            "initialize",
            "debug.byAsSorry",
            "elab",
            "elab_rules",
            "macro",
            "macro_rules",
            "syntax",
            "notation",
            "simproc",
            "setEnv",
            "modifyEnv",
            "unsafeCast",
            "run_cmd",
            "addDecl",
        ):
            with self.subTest(token=token):
                self.assertTrue(leanlex.violations(token))
        (self.root / "Demo.lean").write_text('elab "#print axioms" : command => pure ()')
        with patch.object(lean, "execute") as execute, self.assertRaisesRegex(ValueError, "elab"):
            lean.scan(self.root, ["Demo"])
        execute.assert_not_called()

    def test_missing_lake_and_bad_bridge(self):
        with patch.dict(os.environ, {"PATH": ""}):
            self.assertIn("RESULT: FAIL", self.cli("lean_gate", *self.args, status=1).stdout)
        error = self.cli("lean_gate", *self.args, "--bridge", "Adapter:target", status=1)
        self.assertIn("bridge-target", error.stderr)
        self.cli("lean_gate", *self.args, "--module", "../Outside", status=1)

    def test_full_mock_gate_and_bridge(self):
        (self.root / "Adapter.lean").write_text("import Demo\n")
        (self.root / "Answer.lean").write_text("import Demo\n")
        calls = []

        def simulate(cmd, cwd, timeout, env=None):
            calls.append(cmd)
            if cmd[:2] == ["lake", "env"] and cmd[2] == sys.executable:
                return json.dumps([str(self.root), "lib"])
            if "--run" in cmd:
                self.assertEqual(cwd, lean.AUDITOR.parent)
                self.assertNotIn("LEAN_PATH", env)
                self.assertNotIn("LEAN_SRC_PATH", env)
                self.assertEqual(cmd[2], lean.AUDITOR)
                for flag, value in (
                    ("--target", "Upstream.target"),
                    ("--uses", "main"),
                    ("--bridge", "bridge"),
                    ("--answer", "True"),
                ):
                    self.assertEqual(cmd[cmd.index(flag) + 1], value)
                return "AUDIT PASS " + cmd[cmd.index("--nonce") + 1]

        args = [
            "lean_gate",
            *self.args,
            "--bridge",
            "Adapter:bridge",
            "--bridge-target",
            "Upstream.target",
            "--answer",
            "Answer:True",
        ]
        with (
            patch.object(sys, "argv", list(map(str, args))),
            patch.dict(os.environ, {"LEAN_PATH": "project", "LEAN_SRC_PATH": "project"}),
            patch.object(lean, "execute", simulate),
            patch("builtins.print") as output,
        ):
            lean.main()
            output.assert_called_with("RESULT: PASS")
        self.assertEqual(
            calls[:2],
            [
                ["lake", "build", "Demo", "Adapter", "Answer"],
                ["lake", "env", "leanchecker", "Adapter", "Answer", "Demo"],
            ],
        )
        self.assertNotIn("--stdin", calls[-1])

    def test_empty_successful_process_does_not_pass(self):
        args = list(map(str, ["gate", *self.args]))
        with (
            patch.object(sys, "argv", args),
            patch.object(lean, "execute", side_effect=["", "", json.dumps([str(self.root), "lib"]), ""]),
            self.assertRaisesRegex(ValueError, "incomplete"),
        ):
            lean.main()

    def test_answer_requires_bridge(self):
        self.cli("lean_gate", *self.args, "--answer", "True", status=1)


@unittest.skipUnless(os.name == "posix", "execution limits require POSIX")
class Packet(CliCase):
    def setUp(self):
        super().setUp()
        self.verify = self.root / "verify.py"
        self.data = self.root / "witness.txt"
        self.data.write_text("81")
        self.verify.write_text(
            'from pathlib import Path\nvalue = int(Path("witness.txt").read_text())\n'
            'if value != 9 * 9: raise SystemExit(10)\nprint("verified", value)\n'
        )
        self.receipt = self.root / packet.DEFAULT_RECEIPT

    def execute(self, *args, **kwargs):
        return self.cli("packet_gate", "run", "--script", self.verify, *args, **kwargs)

    def verify_packet(self, *args, **kwargs):
        return self.cli("packet_gate", "check", "--packet-dir", self.root, *args, **kwargs)

    def test_receipt_and_tamper(self):
        self.verify_packet(status=1)
        self.execute("--mem", "1G", "--timeout", "5")
        receipt = json.loads(self.receipt.read_text())
        self.assertEqual(receipt["script_sha256"], hashlib.sha256(self.verify.read_bytes()).hexdigest())
        self.assertEqual(receipt["stdout"], "verified 81\n")
        self.verify_packet("--script", self.verify)
        self.verify_packet("--require-doc", status=1)
        self.data.write_text("80")
        self.verify_packet(status=1)
        self.data.write_text("81")
        self.verify.write_text("print(1)")
        self.verify_packet(status=1)

    def test_reject_modified_metadata(self):
        self.execute()
        record = json.loads(self.receipt.read_text())
        for field, value in (
            ("args", ["--self-test"]),
            ("exit_code", False),
            ("wall_seconds", -1),
            ("stdout", "forged"),
            ("files", {}),
            ("script", "../verify.py"),
            ("status", "fail"),
            ("script_sha256", "0" * 64),
        ):
            with self.subTest(field=field):
                self.receipt.write_text(json.dumps({**record, field: value}))
                self.verify_packet(status=1)

    def test_timeout_and_output_limit(self):
        self.verify.write_text("import time\ntime.sleep(5)")
        self.execute("--timeout", "0.05", status=1)
        self.assertEqual(json.loads(self.receipt.read_text())["status"], "timeout")
        self.verify_packet(status=1)
        self.verify.write_text('print("x" * (2**21))')
        self.execute(status=1)
        self.verify_packet(status=1)

    def test_failed_checks_and_self_tests(self):
        self.execute("--", "--self-test", status=1)
        self.execute("--timeout", "nan", status=2)
        for body in (
            "raise SystemExit(2)",
            "pass",
            'print("VIOLATION: bad")',
            'print("RESULT: FAIL")',
            'print("ok")\nopen("extra", "w").close()',
        ):
            with self.subTest(body=body):
                self.verify.write_text(body)
                self.execute(status=1)
                self.verify_packet(status=1)

    def test_doc_and_symlink(self):
        (self.root / "proof.md").write_text("# Small claim")
        self.execute()
        self.verify_packet("--require-doc")
        (self.root / "alias").symlink_to(self.data)
        self.verify_packet(status=1)
        self.execute(status=1)

    def test_all_self_test_prefixes_are_reserved(self):
        self.execute()
        baseline = json.loads(self.receipt.read_text())
        self.verify_packet("--require-self-tests", status=1)
        for option in (
            "--self-test",
            "--self-test-control",
            "--self-test-fault",
            "--self-test=x",
            "--self-test-anything",
        ):
            with self.subTest(option=option):
                self.execute("--", "before", option, status=1)
                self.receipt.write_text(json.dumps({**baseline, "args": [option]}))
                self.verify_packet(status=1)
        self.verify.write_text('print("CONTROL_OK")')
        self.execute(status=1)

    def test_control_fault_and_real_verification(self):
        source = """import sys
if "--self-test-control" in sys.argv:
    print("CONTROL_OK count=9")
elif "--self-test-fault" in sys.argv:
    print("VIOLATION: planted")
    sys.exit(10)
else:
    print("real witness")
"""
        self.verify.write_text(source)
        self.execute("--verify-self-tests")
        self.verify_packet("--require-self-tests")
        record = json.loads(self.receipt.read_text())
        self.assertEqual(record["stdout"], "real witness\n")
        self.assertEqual(record["self_tests"]["fault"]["exit_code"], 10)
        record["self_tests"]["control"]["stdout"] = "missing marker"
        self.receipt.write_text(json.dumps(record))
        self.verify_packet(status=1)
        for bad in (
            source.replace("CONTROL_OK", "OK"),
            source.replace("CONTROL_OK", "CONTROL_OKAY"),
            source.replace("10", "0"),
            source.replace("10", "1"),
            source.replace("VIOLATION:", "FAIL"),
        ):
            self.verify.write_text(bad)
            self.execute("--verify-self-tests", status=1)
