---
description: Run full geometric and electrical DRC/ERC checks against the locked fab profile.
---

Run a strict DRC/ERC audit on the PCB at `$ARGUMENTS` (or the current workspace's board).

## Procedure
1. Identify the locked `FabProfile` and load the board design / `.kicad_pcb`.
2. Run native DRC and, if `kicad-cli` is available, `kicad-cli pcb drc --format json --severity-all`.
3. Group findings by severity: `short_circuit` / `clearance` -> `unconnected` -> `edge_clearance` / `courtyard_overlap` -> `via`/`track_width`.

## Output Format
Provide a markdown table of `Code | Layer | Coords (mm) | Nets | Fix` followed by a clear **PASS** or **FAIL** verdict.
