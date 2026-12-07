---
name: rtl-verification
description: Verify Verilog/SystemVerilog RTL modules for synthesis safety, latches, CDC hazards, and deterministic simulation.
---

# VLSI & RTL Verification

1. **Check synthesis hygiene:** flag inferred latches, blocking assignments inside sequential `always_ff` blocks, and width mismatches.
2. **Audit clock and reset domains:** verify synchronizers on every CDC crossing and consistent active-low/active-high reset polarity.
3. **Run Verilator / Icarus Verilog** when installed, and produce deterministic pass/fail counters from self-checking testbenches.
