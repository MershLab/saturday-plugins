---
name: blender-pipeline
description: Author reproducible Blender Python scenes, pre-flight render budgets, and export validated 3D assets.
---

# Blender 3D Pipeline

1. **Pre-flight render settings before launching headless Blender:** confirm output directory, frame range, resolution, sample count, and active camera.
2. **Keep scene scripts idempotent:** clear default objects explicitly and parameterize materials, lighting, and camera framing.
3. **Verify rendered artifacts on disk** (non-empty PNG/MP4/GLB) before marking a render complete.
