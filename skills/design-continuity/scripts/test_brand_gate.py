"""Offline regression tests for the design-continuity brand gate."""
from copy import deepcopy
import unittest

from check_brand_gate import check


class BrandGateTests(unittest.TestCase):
    def setUp(self):
        self.plan = {
            "product": "demo-app", "reference": "project://brand/review-12",
            "approval_record": "design-review-12", "tokens": {"accent": "indigo"},
            "variants": {"compact": {"shell": "shared", "grid": {"left": 16}}},
            "screens": {"studio/loading/compact": "compact",
                        "studio/error/compact": "compact"},
        }
        self.observed = {
            "product": self.plan["product"], "reference": self.plan["reference"],
            "approval_record": self.plan["approval_record"], "kind": "rendered",
            "candidate": "candidate-42",
            "screens": {
                s: {"variant": "compact", "shell": "shared", "grid": {"left": 16},
                    "tokens": {"accent": "indigo"}, "capture": f"capture-{i}.png"}
                for i, s in enumerate(self.plan["screens"])
            },
            "visual_review": {"decision": "pass", "record": "compare-42"},
        }

    def check(self, evidence=True):
        return check("demo-app", self.plan, self.observed if evidence else None,
                     "candidate-42" if evidence else None)

    def test_preflight_valid(self):
        self.assertEqual(self.check(False), [])

    def test_missing_approval(self):
        del self.plan["approval_record"]
        self.assertTrue(self.check(False))

    def test_wrong_project_even_if_receipts_match(self):
        self.plan["product"] = self.observed["product"] = "another-product"
        self.assertTrue(self.check(False))

    def test_bad_preflight_variant(self):
        self.plan["variants"]["compact"]["grid"] = {}
        self.assertTrue(self.check(False))

    def test_rendered_release(self):
        self.assertEqual(self.check(), [])

    def test_release_cannot_omit_evidence_or_candidate(self):
        self.assertTrue(check("demo-app", self.plan, expected_candidate="candidate-42"))
        self.assertTrue(check("demo-app", self.plan, self.observed))

    def test_brand_changes(self):
        good = self.observed
        for key in ("product", "reference", "approval_record", "candidate", "kind"):
            with self.subTest(key=key):
                self.observed = deepcopy(good)
                self.observed[key] = "something-else"
                self.assertTrue(self.check())

    def test_missing_state(self):
        self.observed["screens"].pop("studio/error/compact")
        self.assertTrue(self.check())

    def test_rendering_and_review_required(self):
        self.observed["visual_review"]["decision"] = "blocked"
        for row in self.observed["screens"].values():
            row.pop("capture")
        result = self.check()
        self.assertTrue(any("review" in x for x in result))
        self.assertEqual(sum("capture" in x for x in result), 2)

    def test_token_or_shell_drift(self):
        row = next(iter(self.observed["screens"].values()))
        row["tokens"]["accent"] = "teal"
        row["shell"] = "one-off"
        result = self.check()
        self.assertTrue(any("tokens.accent" in x for x in result))
        self.assertTrue(any("shell" in x for x in result))

    def test_malformed_does_not_pass(self):
        self.plan = []
        self.assertTrue(self.check(False))


if __name__ == "__main__":
    unittest.main()
