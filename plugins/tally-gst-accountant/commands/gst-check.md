---
description: Validate GSTINs, intra-state CGST/SGST splits, and inter-state IGST entries on pending vouchers.
---

Run an Indian GST pre-flight audit on `$ARGUMENTS`.

## Checks
1. 15-character GSTIN regex and state-code extraction for supplier and counterparty.
2. Intra-state (CGST == SGST, IGST == 0) vs inter-state (IGST > 0, CGST == SGST == 0).
3. Exact `Decimal` rounding check on taxable value + tax == invoice total.

## Output Format
Return a table of `Voucher | Party | GSTIN | Supply Type | Status | Issue`.
