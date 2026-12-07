---
description: Check branch status, ahead/behind counts, uncommitted changes, and pre-merge gate readiness.
---

Audit the current branch (or `$ARGUMENTS`) for merge readiness.

## Checks
1. `git status --short` (untracked/modified files)
2. Ahead/behind count against `origin/main`
3. Presence of WIP/fixup commits or mixed formatting+feature commits
4. Summary checklist of which local test/lint/build gates have been run and passed.
