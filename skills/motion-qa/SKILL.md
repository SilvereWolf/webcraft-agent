---
name: motion-qa
description: Verify playback, frame cadence, web encoding, motion accessibility and loop continuity.
---

# motion-qa

Run python3 scripts/verify.py FILE --max-bytes LIMIT using the absolute script path for each web MP4. Use --min-fps as agreed. A nonzero exit is a failure. Return size and codec issues to video-optimizer. Re-run the same limits and record before and after results.

Separately play at least three loops and inspect the cut at full speed and frame by frame. Check for flicker, geometry changes and readability. Return shot problems to motion-director. For web integration exercise desktop and mobile playback, pause, poster fallback, autoplay rejection and reduced motion. Verify reduced motion prevents nonessential autoplay. Measure dropped frames with getVideoPlaybackQuality where supported. Route UI failures to develop. Report untested checks explicitly. Passing file checks alone proves only file properties.
