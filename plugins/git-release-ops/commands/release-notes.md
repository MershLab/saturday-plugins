---
description: Draft structured release notes from commits since the last git tag.
---

Generate grounded release notes for `$ARGUMENTS` (default: commits since the latest tag to `HEAD`).

## Procedure
1. Identify the base tag (`git describe --tags --abbrev=0`) and list commits with `git log <tag>..HEAD --no-merges --oneline`.
2. Group into **Breaking Changes**, **Features**, **Bug Fixes**, and **Chores/Docs** with short commit hashes.
3. Flag any version mismatch across `pyproject.toml` / `package.json`.
