---
description: Pre-flight and run a reproducible headless Blender render with output verification.
---

Pre-flight and render the Blender scene or script at `$ARGUMENTS`.

## Procedure
1. Check resolution, frame range, sample count, active camera, and output path.
2. Execute `blender --background --python <script>` (or `-b <file.blend> -f 1`).
3. Verify the output image/video exists, report file size and render time, and flag any Cycles/Python warnings.
