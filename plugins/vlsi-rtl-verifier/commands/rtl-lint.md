---
description: Audit Verilog/SystemVerilog files for latches, width mismatches, and CDC hazards.
---

Lint and audit the RTL files specified in `$ARGUMENTS`.

## Procedure
1. Run `verilator --lint-only -Wall` or `iverilog -g2012 -Wall` if installed; otherwise perform static structural analysis.
2. Inspect every `always_comb`/`always_ff`/`always @*` block for latches, assignment discipline, width mismatches, and CDC crossings.
3. Output a severity-ranked table (`Rule | File:Line | Signal | Fix`) and an overall **PASS / FAIL** verdict.
