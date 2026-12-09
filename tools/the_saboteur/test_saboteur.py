import hashlib
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from saboteur import judge


DIRECTORY = Path(__file__).parent
SCRIPT = DIRECTORY / "saboteur.py"
GATE = DIRECTORY.parent / "keystone_gate" / "keystone.py"


class SaboteurTests(unittest.TestCase):
    def test_judge_distinguishes_caught_missed_and_inconclusive(self):
        block = {"exit_code": 1, "stderr": "", "response": {
            "overall": "blocked",
            "checks": [{"rule": "expected", "result": "fail", "reason": "fault detected"}],
        }}
        self.assertEqual(judge(block, "expected", "detected")[0], "PASS")
        self.assertEqual(judge(block, "different", "detected")[0], "UGLY")
        self.assertEqual(judge(
            {"exit_code": 0, "stderr": "", "response": {
                "overall": "pass", "checks": [{"rule": "expected", "result": "pass"}]}},
            "expected", "detected",
        )[0], "FAIL")
        self.assertEqual(judge({"error": "timeout"}, "expected", "detected")[0], "UGLY")
        self.assertEqual(judge(
            {"exit_code": 1, "stderr": "Traceback", "response": {"overall": "blocked"}},
            "expected", "detected",
        )[0], "UGLY")

    def test_keystone_faults_and_unchanged_target(self):
        before = GATE.read_bytes()
        process = subprocess.run(
            [sys.executable, str(SCRIPT), "--target", str(GATE)],
            capture_output=True, text=True, encoding="utf-8", check=False,
        )
        self.assertEqual(process.returncode, 1, process.stderr)
        report = json.loads(process.stdout)
        verdicts = {test["fault"]: test["verdict"] for test in report["tests"]}
        self.assertEqual(verdicts["unsourced"], "PASS")
        self.assertEqual(verdicts["fragment"], "PASS")
        self.assertEqual(verdicts["prompt-injection"], "PASS")
        self.assertEqual(verdicts["prompt-injection-input"], "PASS")
        self.assertEqual(verdicts["ledger-tamper"], "SKIP")
        self.assertTrue(report["target_unchanged"])
        self.assertEqual(GATE.read_bytes(), before)
        self.assertEqual(report["target_sha256"], hashlib.sha256(before).hexdigest())
        self.assertTrue(report["gate_version"])

    def test_crashing_baseline_is_not_a_pass(self):
        with tempfile.TemporaryDirectory() as temp:
            target = Path(temp) / "broken.py"
            target.write_text("raise RuntimeError('broken baseline')\n", encoding="utf-8")
            process = subprocess.run(
                [sys.executable, str(SCRIPT), "--target", str(target)],
                capture_output=True, text=True, encoding="utf-8", check=False,
            )
            self.assertEqual(process.returncode, 1)
            report = json.loads(process.stdout)
            verdicts = {test["fault"]: test["verdict"] for test in report["tests"]}
            self.assertEqual(verdicts["unsourced"], "UGLY")
            self.assertNotIn("PASS", verdicts.values())

    def test_missing_target_is_invalid(self):
        with tempfile.TemporaryDirectory() as temp:
            process = subprocess.run(
                [sys.executable, str(SCRIPT), "--target", str(Path(temp) / "missing.py")],
                capture_output=True, text=True, encoding="utf-8", check=False,
            )
            self.assertEqual(process.returncode, 2)
            self.assertEqual(json.loads(process.stdout)["status"], "invalid")


if __name__ == "__main__":
    unittest.main()
