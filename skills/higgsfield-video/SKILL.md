---
name: higgsfield-video
description: Connect to the Higgsfield CLI for cinematic shots, video estimates, approved generation and job recovery.
---

# higgsfield-video

Run python3 scripts/shot.py probe relative to this skill. A missing executable, login or workspace blocks remote work. Use higgsfield auth login and higgsfield workspace list, then select the intended workspace with workspace set. Keep account information and signed URLs out of public traces.

Use python3 scripts/shot.py estimate --prompt "shot description" --model seedance_2_0 in the project using the absolute script path. Confirm the quoted credit cost, reference upload permission, maximum attempts and remaining project budget with the user. For a specific model inspect higgsfield model get MODEL --json first. Use an approved uploaded reference ID only.

After explicit spend approval run the same arguments with submit and --approved --budget REMAINING_CREDITS plus --receipt PATH, one receipt per approved shot attempt. Preserve the receipt. On timeout or ambiguity reconcile via higgsfield generate list and generate get ID before any new charge. Retrieve the verified output through the provider URL to a local project file and check with ffprobe. Reuse accepted footage. If blocked, record why and route authorized existing footage to video-optimizer. No silent substitutions.
