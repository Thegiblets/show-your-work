import copy
import hashlib
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from hal import InvalidInput, evidence, make_demo_seal, verify_demo_seal


SCRIPT = Path(__file__).with_name("hal.py")


class HalTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.write("source.txt", b"Approved statement.\n")
        self.write("output.txt", b"Approved statement.\n")
        self.write("prompt.txt", b"Quote the source.\n")
        self.write("gate.py", b"fixture code")
        sources = {"source": self.pin("source.txt")}
        policy = {"scope": "verbatim-source-excerpts-v1", "sources": sources}
        self.write_json("policy.json", policy)
        manifest = {
            "use_id": "test", "operator": "test operator", "purpose": "test",
            "consequence_class": "C1", "inputs": [self.pin("prompt.txt")],
            "output": self.pin("output.txt"),
        }
        self.write_json("manifest.json", manifest)
        gate = {
            **manifest, "overall": "pass", "sources": sources,
            "rule_scope": policy["scope"], "policy_sha256": self.hash("policy.json"),
            "manifest_sha256": self.hash("manifest.json"), "gate_sha256": self.hash("gate.py"),
        }
        self.write_json("result.json", gate)
        self.report = {
            "target_sha256": self.hash("gate.py"), "target_unchanged": True,
            "tests": [{"verdict": "PASS"}, {"verdict": "FAIL"}, {"verdict": "SKIP"}],
            "summary": {"PASS": 1, "FAIL": 1, "UGLY": 0, "SKIP": 1},
        }
        self.write_json("report.json", self.report)

    def write(self, name, data):
        (self.root / name).write_bytes(data)

    def write_json(self, name, obj):
        self.write(name, json.dumps(obj).encode("utf-8"))

    def hash(self, name):
        return hashlib.sha256((self.root / name).read_bytes()).hexdigest()

    def pin(self, name):
        return {"path": name, "sha256": self.hash(name)}

    def review(self):
        return evidence(*(self.root / name for name in (
            "result.json", "report.json", "output.txt", "policy.json", "gate.py", "manifest.json"
        )))

    def test_return_and_refusal_are_signed_non_authorising(self):
        review = self.review()
        for decision in ("return", "refuse"):
            with self.subTest(decision=decision):
                seal = make_demo_seal(review, decision, "publish", "Faults require review")
                verified = verify_demo_seal(seal, seal["public_key_hex"], review)
                self.assertTrue(verified["valid"])
                self.assertFalse(verified["authorisation_granted"])
                self.assertEqual(verified["decision"], decision)
                self.assertEqual(seal["payload"]["separation"], "none")
        with self.assertRaisesRegex(InvalidInput, "approval is unavailable"):
            make_demo_seal(review, "approve", "publish", "Not allowed")

    def test_wrong_key_and_changed_decision_or_evidence_fail(self):
        review = self.review()
        seal = make_demo_seal(review, "return", "publish", "Faults require review")
        with self.assertRaisesRegex(InvalidInput, "explicitly trusted"):
            verify_demo_seal(seal, "00" * 32, review)
        altered = copy.deepcopy(seal)
        altered["payload"]["rationale"] = "Changed"
        with self.assertRaisesRegex(InvalidInput, "signature"):
            verify_demo_seal(altered, seal["public_key_hex"], review)
        changed_review = copy.deepcopy(review)
        changed_review["digests"]["output_sha256"] = "00" * 32
        with self.assertRaisesRegex(InvalidInput, "Evidence differs"):
            verify_demo_seal(seal, seal["public_key_hex"], changed_review)

    def test_changed_files_and_unmatched_report_block(self):
        for name in ("source.txt", "prompt.txt", "output.txt", "policy.json",
                     "manifest.json", "gate.py"):
            with self.subTest(name=name):
                original = (self.root / name).read_bytes()
                self.write(name, original + b"changed")
                with self.assertRaises(InvalidInput):
                    self.review()
                self.write(name, original)
        self.report["target_unchanged"] = False
        self.write_json("report.json", self.report)
        with self.assertRaisesRegex(InvalidInput, "unchanged gate"):
            self.review()

    def test_malformed_summary_is_not_accepted(self):
        self.report["summary"]["FAIL"] = 0
        self.write_json("report.json", self.report)
        with self.assertRaisesRegex(InvalidInput, "summary"):
            self.review()
        self.report["tests"][0]["verdict"] = []
        self.write_json("report.json", self.report)
        with self.assertRaisesRegex(InvalidInput, "invalid test verdict"):
            self.review()

    def test_changed_report_invalidates_existing_seal(self):
        review = self.review()
        seal = make_demo_seal(review, "return", "publish", "A test failed")
        self.report["note"] = "Report changed"
        self.write_json("report.json", self.report)
        with self.assertRaisesRegex(InvalidInput, "Evidence differs"):
            verify_demo_seal(seal, seal["public_key_hex"], self.review())

    def test_other_consequence_classes_block(self):
        gate = json.loads((self.root / "result.json").read_text(encoding="utf-8"))
        for consequence_class in ("C0", "C2", "C3"):
            with self.subTest(consequence_class=consequence_class):
                gate["consequence_class"] = consequence_class
                self.write_json("result.json", gate)
                with self.assertRaisesRegex(InvalidInput, "Only C1"):
                    self.review()

    def test_cli_seal_and_verify(self):
        args = [
            "--gate-result", str(self.root / "result.json"),
            "--saboteur-report", str(self.root / "report.json"),
            "--output-file", str(self.root / "output.txt"),
            "--policy", str(self.root / "policy.json"),
            "--gate-code", str(self.root / "gate.py"),
            "--manifest", str(self.root / "manifest.json"),
        ]
        created = subprocess.run(
            [sys.executable, str(SCRIPT), "demo-seal", *args, "--decision", "return",
             "--action", "publish", "--rationale", "A test failed"],
            capture_output=True, text=True, encoding="utf-8", check=False,
        )
        self.assertEqual(created.returncode, 0, created.stderr)
        seal = json.loads(created.stdout)
        self.write_json("seal.json", seal)
        checked = subprocess.run(
            [sys.executable, str(SCRIPT), "verify", *args, "--seal", str(self.root / "seal.json"),
             "--trusted-key-hex", seal["public_key_hex"]],
            capture_output=True, text=True, encoding="utf-8", check=False,
        )
        self.assertEqual(checked.returncode, 0, checked.stdout)
        self.assertFalse(json.loads(checked.stdout)["authorisation_granted"])
        self.write("output.txt", b"changed")
        changed = subprocess.run(
            [sys.executable, str(SCRIPT), "verify", *args, "--seal", str(self.root / "seal.json"),
             "--trusted-key-hex", seal["public_key_hex"]],
            capture_output=True, text=True, encoding="utf-8", check=False,
        )
        self.assertEqual(changed.returncode, 1)
        self.assertFalse(json.loads(changed.stdout)["valid"])


if __name__ == "__main__":
    unittest.main()
