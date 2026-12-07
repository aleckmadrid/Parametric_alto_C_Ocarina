# Geometry check reports

Written by `tools/geometry_check.py` in Blender 5.1 during checkpoints C3 and C4.

**Stale since 2026-11-17.** These reports predate two changes: the ladder change (P0-88 and P0-95-w3 have no report; P0-110 and P0-125 are kept as range checks) and the labium default of −0.2 mm (the reports show offset 0.000 mm and the old voicing hashes, for example `d1b6418b1844` for the 80 cm³ window, now `617b869f0b10`). Rerun `blender -b --factory-startup --python tools/geometry_check.py -- bodies` and `-- cavities` to refresh them.

**2026-12-06: the print floor went from 3.0 to 2.0 mm** (`params/alto_c_12hole.toml`). Every report written before that day sized its body with the 3.0 mm floor, so sub2 (and sub1 at 65 cm³) carries an inward tube. The stage reports (`stage2.md`, `stage3-synthetic-fitted-constants.md`) and the eight Stage 2 body reports (P0-65, P0-80, P0-95, P1-80, P2-80, P4-80, P0-80-b, P0-80-c) were rebuilt that day with the 2.0 mm floor and have no tube.
