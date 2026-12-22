import json
import re
import runpy
import subprocess
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
ENTRY = ROOT / "adapters/codex/skills/webcraft-agent/SKILL.md"
MANIFEST = json.loads((ROOT / ".codex-plugin/plugin.json").read_text())


class CodexPackageTests(unittest.TestCase):
    def test_marketplace_resolves_the_named_plugin(self):
        catalog = json.loads((ROOT / ".agents/plugins/marketplace.json").read_text())
        plugin = next(item for item in catalog["plugins"] if item["name"] == "webcraft-agent")
        self.assertEqual(catalog["name"], "webcraft-local")
        self.assertEqual(plugin["source"]["source"], "local")
        self.assertEqual(plugin["source"]["path"], "./build/codex/webcraft-agent")
        self.assertEqual(MANIFEST["name"], plugin["name"])
        self.assertEqual(MANIFEST["interface"]["displayName"], plugin["name"])
        self.assertEqual(MANIFEST["version"], json.loads((ROOT / "plugin.json").read_text())["version"])
        self.assertNotIn("hooks", MANIFEST)

    def test_skill_paths_expose_the_adapter_and_bundled_skills(self):
        roots = [(ROOT / path).resolve() for path in MANIFEST["skills"]]
        for root in roots:
            self.assertTrue(root.is_relative_to(ROOT) and root.is_dir(), root)
        advertised = [skill for root in roots for skill in root.glob("*/SKILL.md")]
        self.assertCountEqual(advertised, [ENTRY, *(ROOT / "skills").glob("*/SKILL.md")])
        self.assertRegex(ENTRY.read_text(), r"(?m)^name: webcraft-agent$")

    def test_adapter_links_to_the_canonical_workflows(self):
        links = re.findall(r"\]\(([^)]+)\)", ENTRY.read_text())
        targets = {(ENTRY.parent / link).resolve() for link in links}
        for relative in ("agents/webcraft-agent.md", "skills/skill-router/SKILL.md"):
            canonical = ROOT / relative
            self.assertIn(canonical, targets)
            self.assertTrue(canonical.is_file())

    def test_scope_and_review_entrypoints_route_to_acceptance(self):
        for entry in ("agents/webcraft-agent.md", "rules/AGENTS.md", "adapters/claude-code/webcraft-agent.md"):
            self.assertIn("design-continuity/acceptance.md", (ROOT / entry).read_text())

    def test_build_stages_only_runtime_files_and_removes_stale_outputs(self):
        builder = runpy.run_path(str(ROOT / "scripts/build-codex-plugin.py"))
        build = builder["build"]
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp).resolve()
            subprocess.run(["git", "init", "--quiet"], cwd=root, check=True)
            runtime_files = {
                ".codex-plugin/plugin.json", "adapters/codex/skills/webcraft-agent/SKILL.md",
                "agents/webcraft-agent.md", "skills/example/SKILL.md", "skills/example/scripts/run.py",
                "skills/icm-architect/SKILL.md", "skills/icm-architect/LICENSE", "skills/skill-router/SKILL.md",
                "skills/motion-director/SKILL.md", "skills/higgsfield-video/SKILL.md",
                "skills/video-optimizer/SKILL.md", "skills/motion-qa/SKILL.md",
                "skills/higgsfield-video/scripts/shot.py", "skills/video-optimizer/scripts/encode.py",
                "skills/motion-qa/scripts/verify.py",
                "skills/design-continuity/SKILL.md", "skills/design-continuity/scripts/check_receipt.py",
                "skills/design-continuity/acceptance.md", "skills/design-continuity/scripts/check_slice.py",
                "skills/design-continuity/scripts/check_brand_gate.py", "skills/design-continuity/scripts/check_screen_set.py",
                "skills/example/.env.example", "LICENSE", "THIRD_PARTY_LICENSES.md", "UPSTREAM_LOCK.json",
            }
            for folder, names in builder["ICM_RESOURCES"].items():
                runtime_files.update(f"skills/icm-architect/{folder}/{name}" for name in names)
            extras = {
                "tests/private.txt", "skills/example/local.txt", "skills/example/.env",
                "skills/example/node_modules/library/a.js", "skills/example/scripts/__pycache__/run.pyc",
            }
            for name in runtime_files | extras:
                path = root / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text("fixture")
            (root / ".gitignore").write_text("local.txt\nbuild/\n")
            (root / "UPSTREAM_LOCK.json").write_text(json.dumps({"upstreams": [{"bundledSkills": ["example"]}]}))
            output = build(root)
            staged = {path.relative_to(output).as_posix() for path in output.rglob("*") if path.is_file()}
            self.assertEqual(staged, runtime_files)
            (root / "skills/example/.env.example").unlink()
            self.assertFalse((build(root) / "skills/example/.env.example").exists())
            for name in (
                "adapters/codex/skills/webcraft-agent/SKILL.md", "skills/skill-router/SKILL.md",
                "skills/icm-architect/SKILL.md", "skills/icm-architect/assets/templates/plan.md",
                "skills/icm-architect/references/forms.md", "skills/icm-architect/scripts/links.py",
                "skills/example/SKILL.md", "skills/design-continuity/SKILL.md",
                "skills/design-continuity/scripts/check_receipt.py",
                "skills/design-continuity/acceptance.md", "skills/design-continuity/scripts/check_slice.py",
                "skills/design-continuity/scripts/check_brand_gate.py", "skills/design-continuity/scripts/check_screen_set.py",
            ):
                with self.subTest(missing=name):
                    (root / name).unlink()
                    with self.assertRaisesRegex(ValueError, "Missing package source"):
                        build(root)
                    self.assertEqual((output / name).read_text(), "fixture")
                    (root / name).write_text("fixture")


if __name__ == "__main__":
    unittest.main()
