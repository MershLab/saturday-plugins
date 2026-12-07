---
name: tally-gst
description: Prepare, pre-flight, and reconcile TallyPrime accounting vouchers with exact Decimal balance and Indian GST compliance.
---

# TallyPrime & Indian GST Accounting

## When to Activate
- Reading companies, ledgers, voucher types, or trial balances from TallyPrime (`http://127.0.0.1:9000` on Windows, or `http://<windows-host>:9000` over LAN/VM from macOS and Linux).
- Drafting, validating, or posting Sales, Purchase, Receipt, Payment, Contra, or Journal vouchers.
- Auditing GSTINs, CGST/SGST vs IGST splits, or reconciling bank statements into Tally vouchers.

## Pre-Flight Checklist (Mandatory Before Any XML Import)
1. **Discover active company first:** call `company.list` and never pass an empty `<SVCURRENTCOMPANY></SVCURRENTCOMPANY>` tag (TallyPrime rejects it with `<LINEERROR>`).
2. **Exact Decimal arithmetic:** use `Decimal` (never `float`). Every voucher must balance to `0.00` (`sum(debits) == sum(credits)`).
3. **Indian GST rules:**
   - Validate 15-character GSTIN format (`^[0-9]{2}[A-Z]{5}[0-9]{4}[A-Z][1-9A-Z]Z[0-9A-Z]$`).
   - First 2 digits = State Code: same state -> **CGST + SGST** (equal halves); different state -> **IGST** only. Never mix IGST with CGST/SGST on the same supply.
4. **Ledger existence check:** resolve every party, expense, bank, and tax ledger against the live company index before posting; suggest fuzzy matches rather than silently creating duplicate ledgers.
5. **Educational Mode awareness:** TallyPrime Educational Mode only accepts dates on the **1st, 2nd, or 31st** of a month. Flag any other date in pre-flight.

## Wire-Format & Verification Gate
- Sanitize illegal XML 1.0 control characters (`&#4;` emitted by TallyPrime exports) before parsing XML.
- Use `<TALLYREQUEST>Import Data</TALLYREQUEST>` for voucher imports and inspect `<RESPONSE><CREATED>`, `<ALTERED>`, `<ERRORS>`, and `<LINEERROR>`.
- Read back posted vouchers via `voucher.list` to confirm persistence. Never report success if `<ERRORS> > 0` or `<LINEERROR>` is present.
