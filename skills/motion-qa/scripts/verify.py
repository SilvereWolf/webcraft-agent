"""Enforce measurable file properties separately from browser and creative review."""
import argparse
from fractions import Fraction
import json
from pathlib import Path
import subprocess

parser = argparse.ArgumentParser()
parser.add_argument("file",type=Path)
parser.add_argument("--max-bytes",type=int,required=True)
parser.add_argument("--min-fps",type=Fraction,default=24)
args = parser.parse_args()
probe = subprocess.check_output(["ffprobe","-v","error","-show_streams","-show_format",
                                 "-of","json",str(args.file)])
info = json.loads(probe)
stream = next((s for s in info["streams"] if s["codec_type"]=="video"),None)
if not stream or stream["avg_frame_rate"]=="0/0":
    raise SystemExit("Missing video or frame rate")
fps = Fraction(stream["avg_frame_rate"])
size = args.file.stat().st_size
checks = {"byte budget":size<=args.max_bytes, "average fps":fps>=args.min_fps,
          "H.264":stream["codec_name"]=="h264","4:2:0":stream.get("pix_fmt")=="yuv420p",
          "MP4":"mp4" in info["format"]["format_name"].split(","),
          "duration":float(info["format"].get("duration",0))>0}
print(json.dumps({"bytes":size,"fps":float(fps),"checks":checks}))
if not all(checks.values()):
    raise SystemExit("Failed: "+", ".join(key for key,ok in checks.items() if not ok))
subprocess.run(["ffmpeg","-nostdin","-v","error","-xerror","-i",str(args.file),
                "-map","0:v:0","-f","null","-"],check=True)
