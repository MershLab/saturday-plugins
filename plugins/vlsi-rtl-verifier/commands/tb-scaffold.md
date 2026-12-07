---
description: Generate a self-checking SystemVerilog testbench for a target RTL module.
---

Scaffold a self-checking SystemVerilog testbench for the module in `$ARGUMENTS`.

## Requirements
- Clock & reset generator with clean synchronous release
- Directed reset, boundary, and corner-case stimulus plus randomized tests
- Explicit `pass_count` / `fail_count` scoreboard and `$fatal(1, ...)` on mismatch
- Optional `$dumpfile` / `$dumpvars` for waveform inspection
