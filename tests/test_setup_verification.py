"""Regression checks for local setup vs. live mission status."""
import itertools
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
TARGETS = ("codex", "claude-code", "antigravity", "mausbot", "hermes")


def run(script, *args):
    return subprocess.run(
        [sys.executable, str(ROOT / "setup" / script), *args],
        cwd=ROOT, capture_output=True, encoding="utf-8", check=False,
        env={**os.environ, "PYTHONIOENCODING": "utf-8"},
    )


class SetupVerificationTests(unittest.TestCase):
    def test_healthy_files_do_not_imply_a_live_mission_passed(self):
        with tempfile.TemporaryDirectory() as tmp:
            for target, lang, roster in itertools.product(TARGETS, ("en", "so"), ("lite", "full")):
                with self.subTest(target=target, lang=lang, roster=roster):
                    team = Path(tmp) / f"{target}-{lang}-{roster}"
                    setup = run(
                        "setup.py", "--target", target, "--lang", lang, "--roster", roster,
                        "--name", "Ayaan", "--purpose", "Demo", "--out", str(team),
                    )
                    self.assertEqual(setup.returncode, 0, setup.stderr)

                    doctor = run("doctor.py", str(team))
                    self.assertEqual(doctor.returncode, 0, doctor.stdout + doctor.stderr)
                    self.assertIn("Setup passed", doctor.stdout)
                    self.assertIn("First mission: not checked", doctor.stdout)
                    self.assertNotIn("your team is ready", doctor.stdout.lower())

                    guide = "FIRST-MISSION.so.md" if lang == "so" else "FIRST-MISSION.md"
                    start = (team / "START-HERE.md").read_text(encoding="utf-8")
                    self.assertIn(f"docs/{guide}", start)
                    self.assertTrue((team / "docs" / guide).is_file())
                    self.assertNotIn("always works", setup.stdout.lower())
                    self.assertNotIn("mar walba way shaqaysaa", setup.stdout.lower())

    def test_missing_team_fails_setup(self):
        with tempfile.TemporaryDirectory() as tmp:
            doctor = run("doctor.py", str(Path(tmp) / "missing"))
            self.assertEqual(doctor.returncode, 1)
            self.assertIn("Setup failed", doctor.stdout)
            self.assertNotIn("Setup passed", doctor.stdout)


if __name__ == "__main__":
    unittest.main()
