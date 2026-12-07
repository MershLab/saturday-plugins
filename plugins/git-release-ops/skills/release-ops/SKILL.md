---
name: release-ops
description: Prepare clean releases, verify branch ancestry, and generate grounded changelogs from git commits.
---

# Git Release Operations

1. **Measure actual branch state** with `git status` and `git log --oneline` — never guess ahead/behind counts.
2. **Keep formatting and baseline updates separate** from behavioral commits so reviewers can audit diffs cleanly.
3. **Generate changelogs strictly from commits** since the previous annotated tag, grouped by Features, Fixes, and Verification.
4. **Verify all local gates** (tests, linter, build, constraint checks) before tagging or opening a release PR.
