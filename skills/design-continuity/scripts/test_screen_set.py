"""Offline contract tests. Tiny images here are fixtures, not a visual review."""
import base64
from copy import deepcopy
from pathlib import Path
import tempfile
import unittest

from check_screen_set import verify

PIXEL = base64.b64decode("iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8/x8AAwMCAO+jfhsAAAAASUVORK5CYII=")


class ScreenSetTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        rows = [dict(screen="inbox", state="ready", size="wide", role="member"),
                dict(screen="inbox", state="empty", size="compact", role="guest")]
        self.inventory = dict(product="demo", source="flow-v2", approval_record="approval-flow",
                              theme="identity-v2", components="ui-library-v3", rows=rows)
        self.plan = dict(product="demo", reference="brand-v2", approval_record="approval-brand",
                         tokens={"accent": "iron"}, variants={size: dict(shell=shell, grid={"inset": inset})
                         for size, shell, inset in [("wide", "rail", 32), ("compact", "tabs", 12)]},
                         screens={"inbox/ready/wide/member": "wide", "inbox/empty/compact/guest": "compact"})
        self.pre = self.receipt("prewire", "mock-1")
        self.final = self.receipt("final", "build-2")

    def receipt(self, phase, build):
        screens = {}
        for idx, (key, size) in enumerate(self.plan["screens"].items()):
            capture = f"{phase}-{idx}.png"
            (self.root / capture).write_bytes(PIXEL)
            screens[key] = dict(self.plan["variants"][size], variant=size, tokens=self.plan["tokens"],
                                theme="identity-v2", components="ui-library-v3", capture=capture,
                                render_status="pass", reached=True)
        nav = f"{phase}-route.txt"
        (self.root / nav).write_text("fictional navigation trace", encoding="utf-8")
        return dict(product="demo", reference="brand-v2", approval_record="approval-brand",
                    flow_source="flow-v2", flow_approval="approval-flow", kind="rendered",
                    candidate=build, phase=phase, screens=screens, navigation_trace=nav,
                    visual_review={"decision":"pass", "record": f"review-{phase}"})

    def run_gate(self, final=True):
        return verify("demo", self.inventory, self.plan, "mock-1", self.pre, self.root,
                      "build-2" if final else None, self.final if final else None,
                      self.root if final else None)

    def test_pre_and_final_allow_compact_role_shell_variation(self):
        self.assertEqual(self.run_gate(False), [])
        self.assertEqual(self.run_gate(), [])

    def test_omitting_error_or_empty_from_plan_and_receipts_fails(self):
        key = "inbox/empty/compact/guest"
        del self.plan["screens"][key], self.pre["screens"][key], self.final["screens"][key]
        self.assertTrue(self.run_gate())

    def test_inventory_must_be_independent_and_unambiguous(self):
        for edit in ["wrong_product", "no_approval", "duplicate", "no_role", "bad_row", "empty"]:
            with self.subTest(edit=edit):
                old = deepcopy(self.inventory)
                if edit == "wrong_product": self.inventory["product"] = "stranger"
                if edit == "no_approval": self.inventory["approval_record"] = ""
                if edit == "duplicate": self.inventory["rows"] += self.inventory["rows"][:1]
                if edit == "no_role": del self.inventory["rows"][0]["role"]
                if edit == "bad_row": self.inventory["rows"][0] = []
                if edit == "empty": self.inventory["rows"] = []
                self.assertTrue(self.run_gate(False))
                self.inventory = old

    def test_flow_revision_must_match(self):
        self.pre["flow_source"] = "superseded"
        self.assertTrue(self.run_gate())

    def test_wrong_theme_component_or_unreachable_state_fails(self):
        row = next(iter(self.pre["screens"].values()))
        for k, v in [("theme", "other"), ("components", "fork"), ("render_status", "failed"), ("reached", False)]:
            with self.subTest(k=k):
                old, row[k] = row[k], v
                self.assertTrue(self.run_gate(False))
                row[k] = old

    def test_requires_capture_file_and_navigation_evidence(self):
        for k, v in [("capture", ""), ("capture", "missing.png"), ("capture", "../outside.png"),
                     ("capture", "empty.png"), ("capture", "prewire-route.txt")]:
            with self.subTest(v=v):
                (self.root / "empty.png").touch()
                row = next(iter(self.pre["screens"].values()))
                old, row[k] = row[k], v
                self.assertTrue(self.run_gate(False))
                row[k] = old
        self.pre["navigation_trace"] = "absent.txt"
        self.assertTrue(self.run_gate(False))

    def test_candidate_drift_and_denied_review(self):
        self.final["candidate"] = "wrong-build"
        self.assertTrue(self.run_gate())
        self.final["candidate"] = "build-2"
        self.final["visual_review"]["decision"] = "failed"
        self.assertTrue(self.run_gate())

    def test_prewire_cannot_substitute_for_final(self):
        self.final = self.pre
        self.assertTrue(self.run_gate())

    def test_relabeling_old_evidence_is_not_a_new_review(self):
        self.final["visual_review"]["record"] = self.pre["visual_review"]["record"]
        self.assertTrue(self.run_gate())
        self.final["visual_review"]["record"] = "fresh-review"
        self.final["navigation_trace"] = self.pre["navigation_trace"]
        self.assertTrue(self.run_gate())
        self.final["navigation_trace"] = "final-route.txt"
        key = next(iter(self.plan["screens"]))
        self.final["screens"][key]["capture"] = self.pre["screens"][key]["capture"]
        self.assertTrue(self.run_gate())

    def test_one_capture_cannot_cover_two_states(self):
        a,b = self.pre["screens"].values()
        b["capture"] = a["capture"]
        self.assertTrue(self.run_gate(False))
