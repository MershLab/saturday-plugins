---
description: Probe source video and produce a web-ready H.264/AAC master with verified stream metadata.
---

Create a delivery-ready video master from `$ARGUMENTS`.

## Procedure
1. Run `ffprobe` on the source file and summarize its streams.
2. Transcode to a new output path with `-c:v libx264 -crf 18 -preset medium -pix_fmt yuv420p -movflags +faststart -c:a aac -b:a 192k` (adjusting per user spec).
3. Re-probe the output and present a before/after metadata comparison table.
