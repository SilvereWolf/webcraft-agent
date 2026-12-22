import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


SHOT = Path(__file__).resolve().parents[1] / "skills/higgsfield-video/scripts/shot.py"


class MotionTests(unittest.TestCase):
    def test_credit_and_retry_guards(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            cli = root / "higgsfield"
            cli.write_text("""#!/bin/sh
echo "$2" >> calls
case "$2" in
cost) echo '{"credits":22.5}' ;;
create) exit "$RESULT" ;;
*) exit 1 ;;
esac
""")
            cli.chmod(0o755)

            def submit(*options, result=0):
                return subprocess.run(
                    [sys.executable, str(SHOT), "submit", "--prompt", "test", *options],
                    cwd=root, capture_output=True,
                    env=dict(os.environ, PATH=directory, RESULT=str(result)),
                ).returncode

            flags = ["--approved", "--receipt", "shot", "--budget"]
            self.assertNotEqual(submit(), 0)
            self.assertNotEqual(submit(*flags, "nan"), 0)
            self.assertFalse((root / "calls").exists())
            self.assertNotEqual(submit(*flags, "20"), 0)
            self.assertEqual(submit(*flags, "22.5"), 0)
            self.assertNotEqual(submit(*flags, "23"), 0)
            flags[2] = "interrupted"
            self.assertNotEqual(submit(*flags, "23", result=1), 0)
            self.assertNotEqual(submit(*flags, "23"), 0)
            self.assertEqual((root / "calls").read_text().splitlines(),
                             ["cost", "cost", "create", "cost", "create"])
