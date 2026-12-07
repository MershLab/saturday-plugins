---
description: Audit changed files for injection, path traversal, auth bypass, and secret exposure.
---

Perform a targeted OWASP & trust-boundary security audit on `$ARGUMENTS`.

## Checklist
- Subprocess / shell execution & argument injection
- Path normalization, symlink escape, and Windows drive-relative paths
- Auth / session / CSRF / token handling
- Secret leakage in logs, errors, or committed fixtures
- Deserialization and untrusted XML/JSON/YAML parsing

Report each finding with `Severity | File:Line | Vector | Fix`.
