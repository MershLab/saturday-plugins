---
name: pcb-engineering
description: Design, route, and verify manufacturable 2-layer PCBs with locked fabrication rules and zero-violation DRC.
---

# PCB Hardware Engineering

Follow these rules whenever designing, modifying, or verifying a PCB:

1. **Lock the fabrication profile first** (`jlcpcb_4mil`, `jlcpcb_5mil`, or `oshpark_6mil`). Never loosen clearance, track width, or via annular-ring limits to make DRC pass.
2. **Verify every schematic net before layout:** check power rails (`VBUS`, `V3V3`, `GND`), decoupling capacitors close to IC power pins, pull-up resistors on open-drain buses (`SDA`, `SCL`), and series current-limiting resistors on LEDs.
3. **Verify geometry independently:** run native DRC (and `kicad-cli pcb drc --severity-all` when installed) and demand `VIOLATIONS == 0` and `UNCONNECTED == 0`.
4. **Publish live visual previews** on every edit iteration so placement and routing changes are visible before manufacturing export.
5. **Only emit manufacturing outputs** (RS-274X Gerbers, Excellon drill, BOM CSV, JLCPCB CPL CSV, and SHA-256 manifest) after a clean DRC pass.
