---
name: tally-gst
description: Prepare, pre-flight, and reconcile TallyPrime accounting vouchers with strict Decimal balance and Indian GST rules.
---

# TallyPrime & GST Accounting

1. **Discover the active company first** (`company.list`) and build a live ledger + voucher-type index before drafting any voucher.
2. **Enforce exact Decimal balance:** total debits must equal total credits to the paise (`0.00`) — never use binary floats for money.
3. **Validate GST structure:** verify 15-character GSTIN format and state-code match (intra-state uses equal CGST + SGST; inter-state uses IGST).
4. **Check Educational Mode dates** (1st, 2nd, or 31st of the month) when operating against TallyPrime Educational Mode.
5. **Batch clean vouchers** in one XML import envelope and read back created voucher numbers to verify persistence.
