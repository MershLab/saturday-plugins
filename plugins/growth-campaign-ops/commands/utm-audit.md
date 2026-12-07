---
description: Audit a list of campaign URLs for broken or inconsistent UTM parameters.
---

Audit the campaign URLs in `$ARGUMENTS`.

Check for: missing required UTMs (`utm_source`, `utm_medium`, `utm_campaign`), mixed casing, whitespace/encoding errors, duplicate query params, and inconsistent channel naming. Output a table of `URL | Status | Issues | Normalized URL`.
