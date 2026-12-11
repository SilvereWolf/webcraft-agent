"""Reproduce the ICM pin from a local upstream without refreshing other skills."""

import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]


class TestIcmSync(unittest.TestCase):
    def test_scoped_refresh_uses_lock_and_preserves_neighbors(self):
        with tempfile.TemporaryDirectory() as temporary:
            fixture = Path(temporary)
            repo = fixture / "webcraft"
            script = repo / "scripts/sync-upstream.sh"
            script.parent.mkdir(parents=True)
            shutil.copy2(ROOT / "scripts/sync-upstream.sh", script)
            target = repo / "skills/icm-architect"
            target.mkdir(parents=True)
            (target / "obsolete").touch()
            neighbor = repo / "skills/neighbor"
            neighbor.mkdir()
            (neighbor / "SKILL.md").write_text("keep")

            upstream = fixture / "upstream"
            shutil.copytree(ROOT / "skills/icm-architect", upstream)
            env = dict(os.environ, GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1",
                       GIT_ALLOW_PROTOCOL="file", GIT_CONFIG_COUNT="1",
                       GIT_CONFIG_KEY_0=f"url.{upstream.as_uri()}.insteadOf",
                       GIT_CONFIG_VALUE_0="https://github.com/RinDig/icm-architect.git")

            def git(*args):
                return subprocess.check_output(
                    ["git", "-c", "user.name=Test", "-c", "user.email=test@example.com", *args],
                    cwd=upstream, env=env, text=True,
                ).strip()

            git("init", "--quiet")
            git("add", ".")
            git("commit", "--quiet", "-m", "Pinned version")
            pinned = git("rev-parse", "HEAD")
            (upstream / "SKILL.md").write_text("unreviewed")
            git("commit", "--quiet", "-am", "Newer version")
            lock_path = repo / "UPSTREAM_LOCK.json"
            lock = json.dumps({"upstreams": [{"id": "icm-architect", "commit": pinned}]})
            lock_path.write_text(lock)
            subprocess.run([script, "icm-architect"], check=True, env=env, cwd=fixture,
                           capture_output=True)

            self.assertEqual(lock, lock_path.read_text())
            self.assertEqual("keep", (neighbor / "SKILL.md").read_text())
            expected = ROOT / "skills/icm-architect"
            for filename in expected.rglob("*"):
                if filename.is_file():
                    self.assertEqual(filename.read_bytes(), (target / filename.relative_to(expected)).read_bytes())
            self.assertFalse((target / "obsolete").exists())
            self.assertFalse((target / ".git").exists())
            self.assertFalse((script.parent / "skills").exists())
