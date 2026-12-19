"""End-to-end exit codes on fictional, local receipts. No provider or app runs."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

CHECK = Path(__file__).with_name("check_slice.py")


class SliceGate(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.base = self.root / "artifacts"
        self.base.mkdir()
        (self.base / "test.log").write_text("assert selected state is preserved: OK\n")
        digest = hashlib.sha256((self.base / "test.log").read_bytes()).hexdigest()
        self.spec = {
            "slice": "saved-state", "approval": "owner-review-7",
            "goal": "Restore the last selected item.", "non_goals": ["Sync between devices."],
            "criteria": [{"id":"AC-1", "expect":"After reopening, the same item is selected.", "method":"interaction-test"}],
            "decision": {"costly_to_reverse":False, "surprising":False, "real_tradeoff":False,
                         "reason":"Existing storage model; no architecture choice."},
        }
        self.receipt = {"slice":"saved-state", "revision":"candidate-5", "results":[
            {"id":"AC-1","outcome":"pass","method":"interaction-test","artifact":"test.log","sha256":digest}]}

    def run_gate(self, *, pin=None, update_receipt=True):
        spec = self.root / "spec.json"
        spec.write_text(json.dumps(self.spec))
        digest = hashlib.sha256(spec.read_bytes()).hexdigest()
        if update_receipt:
            self.receipt["spec_sha256"] = digest
        receipt = self.root / "receipt.json"
        receipt.write_text(json.dumps(self.receipt))
        p = subprocess.run([sys.executable,str(CHECK),str(spec),str(receipt),str(self.base),
                            "--approved-spec-sha256",pin or digest,"--revision","candidate-5"],
                           capture_output=True,text=True)
        return p.returncode

    def test_exact_slice(self): self.assertEqual(self.run_gate(), 0)
    def test_unapproved_spec(self): self.assertEqual(self.run_gate(pin="a"*64), 1)
    def test_receipt_from_old_spec(self):
        self.receipt["spec_sha256"] = "a"*64
        self.assertEqual(self.run_gate(update_receipt=False), 1)
    def test_old_build(self):
        self.receipt["revision"]="candidate-4"; self.assertEqual(self.run_gate(), 1)
    def test_mismatched_slice(self):
        self.receipt["slice"]="another"; self.assertEqual(self.run_gate(), 1)
    def test_skipped_criterion(self):
        self.spec["criteria"].append(dict(self.spec["criteria"][0],id="AC-2")); self.assertEqual(self.run_gate(), 1)
    def test_duplicate_criterion(self):
        self.spec["criteria"] *= 2; self.assertEqual(self.run_gate(), 1)
    def test_duplicate_result(self):
        self.receipt["results"] *= 2; self.assertEqual(self.run_gate(), 1)
    def test_unrequested_result(self):
        self.receipt["results"].append(dict(self.receipt["results"][0],id="EXTRA")); self.assertEqual(self.run_gate(), 1)
    def test_failure_cannot_pass(self):
        for state in ("fail","blocked","not-run"):
            self.receipt["results"][0]["outcome"]=state; self.assertEqual(self.run_gate(), 1)
    def test_method_mismatch(self):
        self.receipt["results"][0]["method"]="looks-good"; self.assertEqual(self.run_gate(), 1)
    def test_missing_artifact(self):
        self.receipt["results"][0]["artifact"]="no.log"; self.assertEqual(self.run_gate(), 1)
    def test_changed_artifact(self):
        (self.base/"test.log").write_text("changed"); self.assertEqual(self.run_gate(), 1)
    def test_empty_artifact(self):
        (self.base/"test.log").write_bytes(b""); self.receipt["results"][0]["sha256"]=hashlib.sha256(b"").hexdigest()
        self.assertEqual(self.run_gate(), 1)
    def test_outside_root(self):
        (self.base/"pointer").symlink_to(self.root/"spec.json")
        for path in ("../spec.json","pointer",str(self.root/"spec.json")):
            self.receipt["results"][0]["artifact"]=path; self.assertEqual(self.run_gate(), 1)
    def test_adr_required_for_all_three(self):
        self.spec["decision"].update(costly_to_reverse=True,surprising=True,real_tradeoff=True)
        self.assertEqual(self.run_gate(), 1)
        self.spec["decision"]["adr"]="decisions/0001-choice.md"
        self.assertEqual(self.run_gate(), 1)
        self.spec["decision"]["adr"]="test.log"
        self.assertEqual(self.run_gate(), 1)
        self.spec["decision"]["adr"]="decisions/0001-choice.md"
        (self.base/"decisions").mkdir()
        (self.base/"decisions/0001-choice.md").write_text("# Keep the existing identity\nUse the existing installation rather than forking it.")
        self.assertEqual(self.run_gate(), 1)
        self.spec["decision"]["adr_sha256"]=hashlib.sha256((self.base/"decisions/0001-choice.md").read_bytes()).hexdigest()
        self.assertEqual(self.run_gate(), 0)
        (self.base/"decisions/0001-choice.md").write_text("# Changed after approval")
        self.assertEqual(self.run_gate(), 1)

    def test_existing_optional_adr_must_also_be_pinned(self):
        (self.base/"existing.md").write_text("# Prior choice")
        self.spec["decision"]["adr"]="existing.md"
        self.assertEqual(self.run_gate(), 1)
        self.spec["decision"]["adr_sha256"]=hashlib.sha256(b"# Prior choice").hexdigest()
        self.assertEqual(self.run_gate(), 0)

    def test_stray_adr_digest_without_reference_rejected(self):
        self.spec["decision"]["adr_sha256"]="a"*64
        self.assertEqual(self.run_gate(), 1)

    def test_ordinary_change_needs_no_new_adr(self):
        self.spec["decision"].update(costly_to_reverse=True,real_tradeoff=True)
        self.assertEqual(self.run_gate(), 0)
    def test_invalid_decision(self):
        self.spec["decision"]["costly_to_reverse"]="no"; self.assertEqual(self.run_gate(), 1)


if __name__ == "__main__":
    unittest.main()
