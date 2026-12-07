---
name: plugin-authoring
description: Scaffold and validate new Saturday plugins conforming to the official marketplace.json and trust-review contract.
---

# Authoring Saturday Plugins

1. **Minimal manifest:** place `.claude-plugin/plugin.json` inside `plugins/<slug>/` with `name`, `version`, `description`, `author`, and `license`.
2. **Clear skills & commands:** put domain instructions in `skills/<skill>/SKILL.md` (with `name` and `description` YAML frontmatter) and slash commands in `commands/<cmd>.md`.
3. **Local PNG icons:** add a 64x64 PNG at `assets/<slug>/icon.png` (SVG icons are intentionally disallowed for security).
4. **Validate before PR:** run `python scripts/validate.py` to verify schema, paths, and icons.
