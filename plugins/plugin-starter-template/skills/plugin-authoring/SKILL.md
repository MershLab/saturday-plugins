---
name: plugin-authoring
description: Scaffold and validate new Saturday plugins conforming to the official marketplace.json, icon, and trust-review contract.
---

# Authoring Launch-Quality Saturday Plugins

## When to Activate
- Creating a new plugin for `MershLab/saturday-plugins` or a private Saturday marketplace.
- Validating plugin manifests, skills, commands, agents, or icons before opening a PR.

## Required Plugin Layout
```
plugins/<slug>/
  .claude-plugin/plugin.json   # name, version, description, author, license, keywords
  skills/<skill>/SKILL.md      # YAML frontmatter (name, description) + actionable workflow
  commands/<cmd>.md            # YAML frontmatter (description) + $ARGUMENTS procedure
  agents/<role>.md             # Optional specialist subagent (name, description)
assets/<slug>/icon.png         # 64x64 RGBA PNG icon (SVG icons are disallowed)
```

## Quality & Trust Checklist
1. **Zero hidden instructions:** write direct, transparent instructions that pass Saturday's trust-review scanner with zero warnings.
2. **Real operational depth:** every `SKILL.md` should include activation criteria, a pre-flight checklist, verification gates, and common traps.
3. **Structured commands:** every command should specify `$ARGUMENTS`, step-by-step actions, and an explicit output format.
4. **Validate before PR:** run `python scripts/validate.py` and test `saturday plugin install <slug>` + `review` + `trust`.
