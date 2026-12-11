"""Unit tests for Nano Banana zero-key local pipeline adaptations."""

from __future__ import annotations

import json
import subprocess
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
BACKDROP_KEY_MJS = (
    REPO_ROOT / "skills" / "nano-banana-parallax" / "scripts" / "backdrop_key.mjs"
)
LAYER_PIPELINE_MJS = (
    REPO_ROOT / "skills" / "nano-banana-parallax" / "scripts" / "layer_pipeline.mjs"
)
LIVE2D_PIPELINE_MJS = (
    REPO_ROOT / "skills" / "nano-banana-live2d" / "scripts" / "live2d_pipeline.mjs"
)


class TestNanoBananaZeroKeyPipeline(unittest.TestCase):
    def test_mjs_syntax_checks(self) -> None:
        for script in [BACKDROP_KEY_MJS, LAYER_PIPELINE_MJS, LIVE2D_PIPELINE_MJS]:
            proc = subprocess.run(
                ["node", "--check", str(script)],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(proc.returncode, 0, f"Syntax error in {script}: {proc.stderr}")

    def test_backdrop_keying_behavior(self) -> None:
        node_test_script = f"""
import {{ keyFlatBackdropRgba }} from {json.dumps(BACKDROP_KEY_MJS.as_uri())};

// 1. Native transparent RGBA image (>= 1% alpha < 250) stays untouched
const W = 40, H = 40;
const nativeBuf = new Uint8Array(W * H * 4);
for (let i = 0; i < W * H; i++) {{
  nativeBuf[i * 4] = 120;
  nativeBuf[i * 4 + 1] = 80;
  nativeBuf[i * 4 + 2] = 60;
  nativeBuf[i * 4 + 3] = i < 100 ? 0 : 255;
}}
const r1 = keyFlatBackdropRgba(nativeBuf, W, H, {{ keyBg: 'auto' }});

// 2. Opaque RGB image on flat #FF00FF chroma backdrop with central subject + enclosed #FF00FF hole
const chromaBuf = new Uint8Array(W * H * 4);
for (let y = 0; y < H; y++) {{
  for (let x = 0; x < W; x++) {{
    const idx = (y * W + x) * 4;
    const inSubject = x >= 10 && x < 30 && y >= 10 && y < 38;
    const inHole = x >= 15 && x < 23 && y >= 15 && y < 23; // 64 px >= 1.5% of 1600 (24 px)
    if (inSubject && !inHole) {{
      chromaBuf[idx] = 80;
      chromaBuf[idx + 1] = 110;
      chromaBuf[idx + 2] = 90;
      chromaBuf[idx + 3] = 255;
    }} else {{
      chromaBuf[idx] = 255;
      chromaBuf[idx + 1] = 0;
      chromaBuf[idx + 2] = 255;
      chromaBuf[idx + 3] = 255;
    }}
  }}
}}
const r2 = keyFlatBackdropRgba(chromaBuf, W, H, {{ keyBg: 'auto' }});
const cornerAlpha = chromaBuf[3];
const holeAlpha = chromaBuf[(18 * W + 18) * 4 + 3];
const subjectAlpha = chromaBuf[(12 * W + 12) * 4 + 3];

// 3. Explicit keyBg: 'none' leaves opaque buffer untouched
const noneBuf = new Uint8Array(W * H * 4).fill(255);
const r3 = keyFlatBackdropRgba(noneBuf, W, H, {{ keyBg: 'none' }});

console.log(JSON.stringify({{
  nativeKeyed: r1.keyed,
  chromaKeyed: r2.keyed,
  detectedBg: r2.bgColor,
  cornerAlpha,
  holeAlpha,
  subjectAlpha,
  noneKeyed: r3.keyed,
  noneCornerAlpha: noneBuf[3],
}}));
"""
        proc = subprocess.run(
            ["node", "--input-type=module", "-e", node_test_script],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(proc.returncode, 0, proc.stderr)
        res = json.loads(proc.stdout.strip())
        self.assertFalse(res["nativeKeyed"])
        self.assertTrue(res["chromaKeyed"])
        self.assertEqual(res["detectedBg"], [255, 0, 255])
        self.assertEqual(res["cornerAlpha"], 0)
        self.assertEqual(res["holeAlpha"], 0)
        self.assertEqual(res["subjectAlpha"], 255)
        self.assertFalse(res["noneKeyed"])
        self.assertEqual(res["noneCornerAlpha"], 255)


if __name__ == "__main__":
    unittest.main()
