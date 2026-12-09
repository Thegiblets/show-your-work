import json
import subprocess
import sys
import unittest
from pathlib import Path


HERE = Path(__file__).parent
TOOLS = HERE.parent


class LedgerSaboteurTests(unittest.TestCase):
    def test_ledger_faults(self):
        process = subprocess.run(
            [sys.executable, str(HERE / "ledger_saboteur.py"),
             "--ledger-script", str(TOOLS / "syw_ledger" / "ledger.py"),
             "--verify-script", str(TOOLS / "syw_verify" / "verify.py")],
            capture_output=True, text=True, encoding="utf-8", check=False)
        report = json.loads(process.stdout)
        verdicts = {t["fault"]: t["verdict"] for t in report["tests"]}
        for fault in ("ledger-tamper", "ledger-delete", "ledger-reorder",
                      "ledger-duplicate", "wrong-signing-key", "placeholder-record",
                      "tail-truncation-with-checkpoint", "signed-row-missing-v1-fields",
                      "record-missing-instruction-hashes", "record-missing-personal-data",
                      "authoriser-not-confirmed", "c2-without-what-was-checked", "agent-without-mandate"):
            self.assertEqual(verdicts[fault], "PASS", (fault, report))
        # Documented checkpoint gap (SYW section 13): must be reported, not hidden.
        self.assertEqual(verdicts["tail-truncation"], "FAIL")
        self.assertEqual(process.returncode, 1)


if __name__ == "__main__":
    unittest.main()
