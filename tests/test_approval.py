import unittest
from pathlib import Path


class ApprovalTests(unittest.TestCase):
    def test_evidence_inside_spec_templates(self):
        skills = Path(__file__).resolve().parents[1] / 'skills'
        full = (skills / 'architect/spec-template.md').read_text()
        assumed = (skills / 'develop/SKILL.md').read_text()
        for spec in (full.split('=== SPEC TEMPLATE START ===')[1].split('=== SPEC TEMPLATE END ===')[0],
                     assumed.split('**Status**: Assumed')[1].split('```')[0]):
            self.assertIn('Human reviewer', spec)
            self.assertLess(spec.index('| Staging |'), spec.index('| Production |'))
            self.assertIn('exact SHA or digest', spec)
            self.assertIn('separate human approval', spec)
