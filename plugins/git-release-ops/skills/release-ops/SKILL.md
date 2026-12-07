---
name: release-ops
description: Prepare clean releases, verify branch ancestry, enforce clean commit separation, and generate grounded changelogs.
---

# Git Release Operations

## When to Activate
- Preparing a release branch, semantic version bump, annotated tag, or changelog.
- Auditing branch divergence, worktrees, or pre-merge gate readiness.

## Pre-Release Rules
1. **Measure live git state first:** always run `git status`, `git branch -vv`, and `git rev-list --left-right --count` — never rely on prose counts.
2. **Keep diffs auditable:** keep auto-formatting churn and constraint/lockfile baseline bumps in separate commits from behavioral changes.
3. **Verify every local gate before tagging:** full test suite, linter, typecheck/build, and any repo-specific schema/claim checks must be green on a quiet working tree.
4. **Grounded changelogs only:** derive every changelog bullet strictly from `git log <prev-tag>..HEAD --oneline`, grouped into **Breaking Changes**, **Features**, **Fixes**, and **Verification**. Never invent unreleased features.
