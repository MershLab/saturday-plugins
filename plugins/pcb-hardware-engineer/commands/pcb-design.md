---
description: Design or update a PCB, run native autorouting and DRC, and publish a live preview artifact.
---

Design or update the PCB described in `$ARGUMENTS`.

## Procedure
1. Define or load the board outline, locked `FabProfile` (`jlcpcb_5mil` unless specified), required components, and required nets.
2. Place components cleanly with decoupling caps near regulators/ICs and zero courtyard overlaps.
3. Run 2-layer autorouting, native geometric/electrical DRC, and (if installed) `kicad-cli` cross-check.
4. Publish a live HTML/SVG preview artifact on each attempt; if DRC fails, diagnose coordinate-pinned violations and repair up to the attempt budget.
5. Only after `VIOLATIONS == 0` and `UNCONNECTED == 0`, export Gerbers, Excellon drill, BOM, CPL, and SHA-256 receipt.

## Output Format
- **Verdict:** PASS / FAIL (`VIOLATIONS`, `UNCONNECTED`, `PARITY`)
- **Board Summary:** dimensions, layer count, fab profile, track/via count
- **Artifact & Manufacturing Files:** preview version and SHA-256-verified outputs
