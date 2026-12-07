---
description: Review the current git diff for correctness bugs, fail-open paths, and missing regression tests.
---

Review the git diff for `$ARGUMENTS` (defaults to `git diff` / `git diff origin/main...HEAD`).

## Procedure
1. Inspect the full diff and read surrounding context for every changed function.
2. Check fail-closed error handling, edge cases, concurrency, and test falsifiability.
3. Emit a structured review: **Summary**, **Blockers**, **Majors**, **Minors**, and **Test Coverage Gaps**.
