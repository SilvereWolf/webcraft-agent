---
name: video-optimizer
description: Encode web video, responsive MP4 variants and poster images with FFmpeg.
---

# video-optimizer

Run python3 scripts/encode.py INPUT OUTPUT_DIRECTORY using the absolute script path. Requires ffmpeg and ffprobe. Outputs silent H.264 desktop and mobile MP4 files and a poster. Use only for decorative footage. For meaningful audio preserve the original track, captions and a transcript in the delivery workflow.

Select --crf between 18 and 35 and --width for the desktop ceiling. Preserve the master. Use a fresh destination for retries. Pass the outputs to motion-qa with the agreed byte budget, and repeat the same check after changing compression. Use a responsive source and poster in develop.
