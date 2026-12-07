---
description: Inspect active TallyPrime company, ledgers, and recent vouchers, flagging unbalanced or duplicate entries.
---

Reconcile the active TallyPrime company for `$ARGUMENTS` (optional date range or ledger filter).

## Procedure
1. Query `company.list` and `ledger.list` to confirm the open company and chart of accounts.
2. Fetch recent vouchers via `voucher.list` and check for duplicate voucher numbers, suspense balances, or uncategorized entries.
3. Produce a reconciliation summary table with total debits, total credits, and flagged anomalies.
