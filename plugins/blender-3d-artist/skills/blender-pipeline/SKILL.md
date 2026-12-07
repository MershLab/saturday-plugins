---
name: blender-pipeline
description: Author reproducible Blender Python scenes, pre-flight render budgets, and export validated 3D assets.
---

# Blender 3D Pipeline

## When to Activate
- Writing or modifying Blender Python (`bpy`) scene generation, shading, animation, or export scripts.
- Running headless Blender renders (`blender --background --python ...`) or validating `.blend` / `.glb` / `.png` outputs.

## Pre-Flight Render Checklist
1. **Explicit scene reset:** start procedural scripts with a clean factory/object clear so runs are 100% deterministic.
2. **Camera & lighting check:** verify `scene.camera` is assigned and pointed at the subject, and at least one light or world HDRI/shader illuminates the scene.
3. **Budget guardrails:** confirm resolution (`resolution_x`, `resolution_y`), `frame_start`/`frame_end`, engine (`CYCLES` vs `BLENDER_EEVEE_NEXT`), and sample count before rendering so headless runs don't stall for hours.
4. **Output path & verification:** ensure output directory exists, write explicit absolute paths, and verify the rendered PNG/MP4/GLB exists and is non-empty on disk.
