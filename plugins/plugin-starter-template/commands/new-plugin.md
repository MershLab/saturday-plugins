---
description: Scaffold a new Saturday plugin directory with plugin.json, SKILL.md, command, agent, and icon entry.
---

Scaffold a new launch-quality Saturday plugin for `$ARGUMENTS` (provide `<slug>` and short domain description).

Create:
1. `plugins/<slug>/.claude-plugin/plugin.json`
2. `plugins/<slug>/skills/<skill>/SKILL.md` (with frontmatter, pre-flight checklist, verification gate)
3. `plugins/<slug>/commands/<cmd>.md` (with `$ARGUMENTS` and output template)
4. `plugins/<slug>/agents/<role>.md`
5. `assets/<slug>/icon.png` (64x64 PNG) and matching `marketplace.json` entry, then run `python scripts/validate.py`.
