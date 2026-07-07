"""Smoke tests for the skills/last30days-entertainment/ thin wrapper script.

Run as subprocesses (not imported) because the wrapper's own filename is
last30days.py -- same as the shared engine's -- so importing it in-process
under the module name "last30days" would collide with the engine module
other tests in this suite already cache in sys.modules.
"""

import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

WRAPPER = (
    Path(__file__).resolve().parents[1]
    / "skills" / "last30days-entertainment" / "scripts" / "last30days.py"
)


class EntertainmentWrapperSmokeTests(unittest.TestCase):
    def test_wrapper_resolves_shared_engine_and_exposes_entertainment_flag(self):
        result = subprocess.run(
            [sys.executable, str(WRAPPER), "--help"],
            capture_output=True, text=True, timeout=30,
        )
        self.assertEqual(0, result.returncode, msg=result.stderr)
        self.assertIn("--entertainment", result.stdout)

    def test_wrapper_errors_clearly_when_sibling_engine_missing(self):
        with tempfile.TemporaryDirectory() as tmp:
            isolated = Path(tmp) / "last30days-entertainment" / "scripts" / "last30days.py"
            isolated.parent.mkdir(parents=True)
            shutil.copy(WRAPPER, isolated)
            result = subprocess.run(
                [sys.executable, str(isolated)],
                capture_output=True, text=True, timeout=30,
            )
            self.assertNotEqual(0, result.returncode)
            self.assertIn("ERROR", result.stderr)
            self.assertIn("shared engine not found", result.stderr)


if __name__ == "__main__":
    unittest.main()
