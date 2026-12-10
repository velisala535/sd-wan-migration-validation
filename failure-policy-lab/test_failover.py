import subprocess
import sys
import unittest
from pathlib import Path


LAB_DIR = Path(__file__).resolve().parent


class FailoverTests(unittest.TestCase):
    def check_scenario(self, scenario, exit_code, path_result, recovery_result):
        result = subprocess.run(
            [sys.executable, "validate.py", scenario],
            cwd=LAB_DIR,
            capture_output=True,
            text=True,
        )
        self.assertEqual(
            result.returncode, exit_code, msg=result.stdout + result.stderr
        )
        self.assertEqual(result.stdout.splitlines(), [
            "PASS | voice | Pre-fault path | mpls",
            path_result,
            recovery_result,
        ])

    def test_recovered(self):
        self.check_scenario(
            "recovered", 0,
            "PASS | voice | First post-fault path | internet",
            "PASS | voice | Recovery budget | 4s observed; budget 5s",
        )

    def test_late_recovery(self):
        self.check_scenario(
            "degraded", 1,
            "PASS | voice | First post-fault path | internet",
            "FAIL | voice | Recovery budget | 8s observed; budget 5s",
        )

    def test_wrong_path(self):
        self.check_scenario(
            "wrong-path", 1,
            "FAIL | voice | First post-fault path | mpls",
            "FAIL | voice | Recovery budget | backup unobserved",
        )
