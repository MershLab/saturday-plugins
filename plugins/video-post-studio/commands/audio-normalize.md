---
description: Measure integrated loudness and apply two-pass EBU R128 loudness normalization.
---

Normalize audio loudness for `$ARGUMENTS` (default target: `-14 LUFS`, `-1.0 dBTP`, `LRA 11`).

## Procedure
1. Pass 1: run `ffmpeg -i <in> -af loudnorm=I=-14:TP=-1.0:LRA=11:print_format=json -f null -` and capture measured `input_i`, `input_tp`, `input_lra`, `input_thresh`.
2. Pass 2: apply linear two-pass `loudnorm` using the measured values to a new output file (copying video stream `-c:v copy` if present).
3. Re-measure output loudness to confirm target compliance.
