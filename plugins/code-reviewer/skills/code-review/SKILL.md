---
name: code-review
description: Review diffs for correctness defects, vacuous tests, fail-open security boundaries, and silent regressions.
---

# Defect-First Code Review

1. **Check the real failure mode first:** verify that error paths fail closed rather than degrading to permissive defaults.
2. **Audit tests for vacuity:** confirm every new test actually exercises the production wiring and would fail if the guard or fix were removed.
3. **Check input boundaries:** path traversal, shell quoting, command injection, unbounded reads, and encoding edge cases (including UTF-8 BOM on Windows).
4. **Report findings with exact `file:line` citations** ordered by severity (blocker, major, minor).
