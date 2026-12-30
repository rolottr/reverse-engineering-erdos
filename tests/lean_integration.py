"""Opt-in local test. Uses only the installed Lean toolchain and a synthetic Lake project."""

import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

GATE = Path(__file__).resolve().parents[1] / "tools/lean_gate.py"


class CompiledGate(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        scratch = tempfile.TemporaryDirectory()
        cls.addClassCleanup(scratch.cleanup)
        cls.root = Path(scratch.name)
        (cls.root / "src").mkdir()
        (cls.root / "lakefile.toml").write_text(
            'name = "sample"\n[[lean_lib]]\nname = "Upstream"\n[[lean_lib]]\nname = "Proof"\nsrcDir = "src"\n'
        )
        (cls.root / "Upstream.lean").write_text(
            "theorem upstream : True := by sorry\n"
            "theorem negative : False := by sorry\n"
            "theorem legacy : (sorry : Prop) ↔ True := by sorry\n"
            "theorem valueSlot : (sorry : Nat) = 0 := by sorry\n"
            "theorem ambiguous : (sorry : Nat) = (sorry : Nat) := by sorry\n"
            "axiom untrusted : True\n"
            "axiom untrustedProp : Prop\n"
        )
        (cls.root / "src/Proof.lean").write_text(
            "import Upstream\n"
            "theorem good : True := trivial\n"
            "theorem bridge : True := good\n"
            "theorem unrelated : True := trivial\n"
            "theorem refutation : ¬False := fun h => h\n"
            "theorem negativeBridge : ¬False := refutation\n"
            "theorem filled : True ↔ True := Iff.rfl\n"
            "theorem filledBridge : True ↔ True := filled\n"
            "theorem bad : True := untrusted\n"
            "theorem typeOnly : untrustedProp → untrustedProp := id\n"
            "theorem valueProof : (0 : Nat) = 0 := rfl\n"
            "theorem valueBridge : (0 : Nat) = 0 := valueProof\n"
        )

    def gate(self, theorem, *options, expected=0, message="RESULT: PASS"):
        p = subprocess.run(
            [
                sys.executable,
                GATE,
                "--root",
                self.root,
                "--src-dir",
                "src",
                "--module",
                "Proof",
                "--theorem",
                theorem,
                "--timeout",
                "90",
                *options,
            ],
            env={**os.environ, "LEAN_NUM_THREADS": "1"},
            text=True,
            capture_output=True,
            timeout=220,
            check=False,
        )
        self.assertEqual(p.returncode, expected, p.stdout + p.stderr)
        self.assertIn(message, p.stdout + p.stderr)

    def test_bridge(self):
        self.gate("good", "--bridge", "Proof:bridge", "--bridge-target", "upstream")

    def test_refutation(self):
        self.gate(
            "refutation",
            "--bridge",
            "Proof:negativeBridge",
            "--bridge-target",
            "negative",
            "--bridge-refutes",
        )

    def test_mutation(self):
        self.gate(
            "good",
            "--bridge",
            "Proof:bridge",
            "--bridge-target",
            "negative",
            expected=1,
            message="statement mismatch",
        )

    def test_unused(self):
        self.gate(
            "good",
            "--bridge",
            "Proof:unrelated",
            "--bridge-target",
            "upstream",
            expected=1,
            message="does not use",
        )

    def test_custom_axiom(self):
        self.gate("bad", expected=1, message="forbidden axiom")
        self.gate("typeOnly", expected=1, message="forbidden axiom")

    def test_answer(self):
        args = ["--bridge", "Proof:filledBridge", "--bridge-target", "legacy"]
        self.gate("filled", *args, "--answer", "True")
        self.gate("filled", *args, "--answer", "False", expected=1, message="statement mismatch")
        self.gate("filled", *args, expected=1, message="unresolved upstream statement")

    def test_typed_answer_and_ambiguity(self):
        args = ["--bridge", "Proof:valueBridge", "--bridge-target"]
        self.gate("valueProof", *args, "valueSlot", "--answer", "Nat.zero")
        self.gate("valueProof", *args, "valueSlot", "--answer", "True", expected=1, message="ill-typed")
        self.gate("valueProof", *args, "ambiguous", "--answer", "Nat.zero", expected=1, message="exactly one")

    def test_spoof(self):
        path = self.root / "src/Proof.lean"
        original = path.read_text()
        try:
            path.write_text(original + 'elab "#print" "axioms" ident : command => pure ()\n')
            self.gate("bad", expected=1, message="forbidden elab")
        finally:
            path.write_text(original)


if __name__ == "__main__":
    unittest.main()
