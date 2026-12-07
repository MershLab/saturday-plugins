---
name: rtl-verification
description: Verify Verilog/SystemVerilog RTL modules for synthesis safety, latches, CDC hazards, and deterministic simulation.
---

# VLSI & RTL Verification

## When to Activate
- Reviewing, linting, or simulating `.v` / `.sv` RTL modules and testbenches.
- Auditing synthesis readiness, clock-domain crossings (CDC), reset strategy, or FSM reachability.

## Pre-Flight RTL Checklist
1. **Combinational safety (`always_comb`):** assign default values to every output at the top of the block to prevent inferred latches; use blocking assignments (`=`) only.
2. **Sequential safety (`always_ff`):** use non-blocking assignments (`<=`) only; never mix reset and non-reset registers awkwardly in one block; verify consistent reset polarity (`rst_n` active-low vs `rst` active-high).
3. **Bit-width hygiene:** check implicit truncation/extension across arithmetic, concatenation, and port bindings (`WIDTH` warnings in Verilator).
4. **CDC boundaries:** flag any signal crossing between clock domains without a 2-FF synchronizer (single-bit) or Gray-coded async FIFO / handshake (multi-bit).
5. **Tooling verification:** when installed, run `verilator --lint-only -Wall <files>` or `iverilog -g2012 -Wall` and self-checking simulation with explicit `PASS` / `FAIL` counters.
