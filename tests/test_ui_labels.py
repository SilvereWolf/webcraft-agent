"""Supply rendered UI labels, not HTML or source files."""
from pathlib import Path
import subprocess
import sys
import unittest


ROOT = Path(__file__).resolve().parents[1]
HELPER = ROOT / "skills/skill-router/scripts/review_labels.py"


class UILabelTests(unittest.TestCase):
    def shortlist(self, *labels):
        self.assertTrue(HELPER.is_file(), "The human-copy gate has no rendered-label review helper")
        result = subprocess.run([sys.executable, HELPER], input="\n".join(labels),
                                capture_output=True, text=True, check=True)
        return result.stdout.splitlines()

    def test_shortlists_decorative_separators_in_context(self):
        self.assertEqual(self.shortlist("Exhibitions", "Gallery // Calendar / Events",
                                       "// Archive", "Prices / EUR/USD", "See all events"),
                         ["2: Gallery // Calendar / Events", "3: // Archive", "4: Prices / EUR/USD"])

    def test_leaves_literal_slashes_out_of_the_shortlist(self):
        self.assertEqual(self.shortlist("https://example.org/a/b", "/help/setup",
                                       "Read RFC 9110 §9.3.1", "EUR/USD", "Open 24/7",
                                       "Open /docs",
                                       "Use //server/share", "Photo by AC/DC"), [])

    def test_does_not_judge_meaning_or_rewrite_a_breadcrumb(self):
        self.assertEqual(self.shortlist("Home / Collections / Linen"), ["1: Home / Collections / Linen"])


if __name__ == "__main__":
    unittest.main()
