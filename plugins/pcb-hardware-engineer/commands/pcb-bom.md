---
description: Generate a grouped BOM CSV and JLCPCB-compatible CPL CSV with footprint and MPN checks.
---

Generate fabrication-ready BOM and Pick-and-Place CPL files for `$ARGUMENTS`.

## Procedure
1. Group components by `(value, footprint, MPN)` and verify every reference designator is unique.
2. Flag any missing MPN, non-standard footprint, or polarized component (`D*`, `U*`, `C*` electrolytic) whose orientation needs pin-1 verification.
3. Write `bom.csv` (`Comment,Designator,Footprint,MPN,Qty`) and `cpl.csv` (`Designator,Mid X,Mid Y,Layer,Rotation`).
