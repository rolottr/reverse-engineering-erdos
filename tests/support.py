import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from tools import prior_work as prior


class CliCase(unittest.TestCase):
    def setUp(self):
        work = tempfile.TemporaryDirectory()
        self.addCleanup(work.cleanup)
        self.root = Path(work.name)

    def cli(self, name, *args, status=0):
        proc = subprocess.run(
            [sys.executable, prior.ROOT / "tools" / (name + ".py"), *args],
            check=False,
            text=True,
            capture_output=True,
            timeout=20,
            cwd=self.root,
            env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"},
        )
        self.assertEqual(proc.returncode, status, proc.stdout + proc.stderr)
        self.assertNotIn("Traceback", proc.stderr)
        return proc
