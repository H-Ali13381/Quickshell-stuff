from __future__ import annotations

import shutil
import subprocess
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


@unittest.skipIf(shutil.which("make") is None, "make is not installed")
class MakefileTest(unittest.TestCase):
    def test_help_lists_launch_and_validation_targets(self) -> None:
        result = subprocess.run(
            ["make", "help"],
            cwd=ROOT,
            text=True,
            capture_output=True,
            check=False,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("make render", result.stdout)
        self.assertIn("make validate", result.stdout)
        self.assertIn("make launch-sample", result.stdout)
        self.assertIn("make launch-popup-menu", result.stdout)

    def test_launch_targets_are_foreground_and_config_safe(self) -> None:
        makefile = (ROOT / "Makefile").read_text(encoding="utf-8")
        self.assertIn("$(QUICKSHELL) --path", makefile)
        self.assertIn("Press Ctrl-C to stop", makefile)
        self.assertNotIn("~/.config/quickshell/shell.qml", makefile)
        self.assertNotIn("pkill", makefile)
        self.assertNotIn("killall", makefile)

    def test_dry_run_launch_sample_does_not_require_quickshell(self) -> None:
        result = subprocess.run(
            ["make", "-n", "launch-sample"],
            cwd=ROOT,
            text=True,
            capture_output=True,
            check=False,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("scripts/render_sample.py", result.stdout)
        self.assertIn("quickshell --path", result.stdout)


if __name__ == "__main__":
    unittest.main()
