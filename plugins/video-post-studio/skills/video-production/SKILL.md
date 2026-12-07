---
name: video-production
description: Inspect media streams with ffprobe and build safe, deterministic FFmpeg mastering and loudness pipelines.
---

# Video Post-Production & Mastering

## When to Activate
- Inspecting media files, transcoding delivery masters, trimming/concatenating clips, or normalizing audio loudness with `ffmpeg` / `ffprobe`.

## Pre-Flight Media Checklist
1. **Probe first (`ffprobe -v quiet -print_format json -show_format -show_streams`):** inspect video codec, pixel format (`yuv420p` for universal playback), frame rate, resolution, duration, and audio sample rate/channels.
2. **Never overwrite source footage:** always write outputs to a distinct path (never pass input == output to `ffmpeg`).
3. **Web/streaming compatibility:** use `-c:v libx264 -pix_fmt yuv420p -movflags +faststart` and `-c:a aac -b:a 192k` unless a different delivery spec is requested.
4. **Loudness targets (EBU R128):** `-14 LUFS` (YouTube/web), `-16 LUFS` (podcast/stereo), `-23 LUFS` (broadcast), true peak `TP <= -1.0 dBTP`. Prefer two-pass `loudnorm` for clean dynamics.
5. **Post-render verification:** re-probe the mastered file with `ffprobe` and confirm duration matches expectations, both video and audio streams exist, and file size is non-zero.
