---
name: pcb-engineering
description: Design, route, and verify manufacturable 2-layer PCBs with locked fabrication rules, live previews, and zero-violation DRC.
---

# PCB Hardware Engineering

## When to Activate
- Designing a new PCB from requirements or modifying an existing `board.json` / `.kicad_pcb` / schematic.
- Running DRC, ERC, netlist continuity, or DFM readiness checks.
- Exporting fabrication packages (RS-274X Gerbers, Excellon drill, BOM CSV, JLCPCB CPL CSV, STEP).

## Pre-Flight Checklist (Lock Before Routing)
1. **Lock the fabrication profile** (`jlcpcb_4mil` = 0.10mm trace/space, 0.30/0.20mm via; `jlcpcb_5mil` = 0.127mm trace/space, 0.45/0.25mm via; `oshpark_6mil` = 0.152mm trace/space). Never weaken fab rules to clear DRC.
2. **Power & decoupling hygiene:** place 100nF–10uF decoupling capacitors within 3mm of every IC/LDO power pin; route `VBUS`, `V3V3`, and `GND` at >= 0.40mm width.
3. **Interface completeness:** verify pull-up resistors (2.2k–4.7k) on open-drain buses (`SDA`/`SCL`), series current-limiting resistors on LEDs, and CC1/CC2 5.1k pull-downs on USB-C sinks.
4. **Mechanical clearance:** keep copper >= 0.30mm from `Edge.Cuts` and >= 0.25mm from mounting-hole drills; ensure zero same-side courtyard overlaps.

## Execution & Verification Gate
1. Synthesize or update the board placement and run 2-layer routing (`F.Cu` + `B.Cu`).
2. Publish a live visual preview artifact on every iteration so placement and DRC violation markers are inspectable.
3. Run independent geometric + electrical DRC (and `kicad-cli pcb drc --severity-all --exit-code-violations` when KiCad is installed).
4. **Fail closed:** emit Gerbers, drill, BOM, CPL, and SHA-256 manifest ONLY when `VIOLATIONS == 0`, `UNCONNECTED == 0`, and `PARITY == 0`.

## Common Traps
- Relying on autorouter completion alone without independent geometric clearance and Union-Find connectivity verification.
- Ignoring KiCad CCW vs screen CW footprint rotation conventions when exporting `.kicad_pcb`.
- Shipping Gerbers with un-verified drill coordinates or missing `Edge.Cuts` outline.
