---
name: code-review
description: Review diffs for correctness defects, vacuous tests, fail-open security boundaries, and silent regressions.
---

# Defect-First Code & Security Review

## When to Activate
- Reviewing a pull request, git diff, or module before merge or release.
- Auditing authentication, authorization, subprocess execution, file I/O, or deserialization boundaries.

## Review Priority Order
1. **Fail-open security & trust boundaries:** Does a parse error, missing config, or timeout degrade to "allow"? Every decision boundary must fail closed.
2. **Correctness & data loss:** Race conditions, partial writes without atomic rename, silent exception swallowing, off-by-one or encoding bugs (including UTF-8 BOM on Windows).
3. **Vacuous tests:** Check whether tests actually exercise the production wiring and would fail if the fix were reverted. Flag tests that only mock the unit under test or assert on envelope wrappers instead of real effects.
4. **Input & injection surfaces:** Command injection (`shell=True`, unquoted args), path traversal (`..`, drive-relative paths like `C:foo`), SQL/template injection, SSRF, and unbounded memory reads.
5. **Maintainability & API contracts:** Breaking schema changes, missing error context, or dead flags.

## Output Standard
- Cite exact `file:line` for every finding.
- Classify as **Blocker**, **Major**, or **Minor**.
- State the concrete failure scenario and minimal fix for each item. Skip nitpicks when blockers exist.
