"""Publish a complete set of silent web renditions atomically."""
import argparse
from pathlib import Path
import subprocess
import tempfile

parser = argparse.ArgumentParser()
parser.add_argument("source", type=Path)
parser.add_argument("output", type=Path)
parser.add_argument("--width", type=int, default=1280)
parser.add_argument("--crf", type=int, choices=range(18, 36), default=24)
args = parser.parse_args()
if args.output.exists() or args.width < 2:
    parser.error("Use a new output directory and width >= 2")
args.output.parent.mkdir(exist_ok=True, parents=True)
with tempfile.TemporaryDirectory(dir=args.output.parent) as tmp:
    stage = Path(tmp) / "ready"
    stage.mkdir()
    for name, width in [("desktop",args.width), ("mobile",min(640,args.width))]:
        scale = f"scale=trunc(min(iw\\,{width})/2)*2:-2"
        subprocess.run(["ffmpeg","-v","error","-nostdin","-i",str(args.source),
                        "-map","0:v:0","-an","-vf",scale,"-c:v","libx264",
                        "-pix_fmt","yuv420p","-crf",str(args.crf),"-movflags","+faststart",
                        str(stage / (name+".mp4"))],check=True)
    subprocess.run(["ffmpeg","-v","error","-nostdin","-i",str(stage/"desktop.mp4"),
                    "-frames:v","1",str(stage/"poster.jpg")],check=True)
    stage.rename(args.output)
