---
description: Validate claim records for NPI, coding pointers, modifiers, and common payer rejections.
---

Scrub the claim file or batch at `$ARGUMENTS` before payer submission.

## Procedure
1. Validate NPI (10-digit Luhn), ICD-10/CPT syntax, diagnosis pointers, date consistency, and Decimal charge totals.
2. Output a **Clean vs Hold** summary count and a masked table of every held claim (`Claim ID | Field | Failure | Corrective Action`).
