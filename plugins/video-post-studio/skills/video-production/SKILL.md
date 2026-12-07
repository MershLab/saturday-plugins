---
name: video-production
description: Inspect media streams with ffprobe and build safe, deterministic FFmpeg mastering pipelines.
---

# Video Post-Production

1. **Probe inputs first (`ffprobe`)** to verify codec, pixel format, frame rate, duration, and audio channels before transcoding.
2. **Never overwrite source footage:** write mastered outputs to a separate delivery path.
3. **Normalize audio loudness** (e.g. `-14 LUFS` web / `-16 LUFS` podcast) and verify output duration and stream integrity with `ffprobe`.
