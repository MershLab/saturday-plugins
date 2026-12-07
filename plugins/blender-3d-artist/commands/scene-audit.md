---
description: Inspect a Blender Python script for missing cameras, unlinked collections, or excessive sample counts.
---

Audit the Blender Python script at `$ARGUMENTS` without running a heavy render.

Check for: deprecated `bpy` APIs, missing active camera, unlinked objects, unclosed meshes, missing output directory creation, and unbounded sample/frame budgets.
