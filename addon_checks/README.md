# Geometry check reports

Written by `tools/geometry_check.py` in Blender 5.1 during checkpoints C3 and C4.

**Stale since 2026-11-17.** These reports predate two changes: the ladder change (P0-88 and P0-95-w3 have no report; P0-110 and P0-125 are kept as range checks) and the labium default of −0.2 mm (the reports show offset 0.000 mm and the old voicing hashes, for example `d1b6418b1844` for the 80 cm³ window, now `617b869f0b10`). Rerun `blender -b --factory-startup --python tools/geometry_check.py -- bodies` and `-- cavities` to refresh them.

**2026-12-06: the print floor went from 3.0 to 2.0 mm** (`params/alto_c_12hole.toml`). Every report written before that day sized its body with the 3.0 mm floor, so sub2 (and sub1 at 65 cm³) carries an inward tube. The stage reports (`stage2.md`, `stage3-synthetic-fitted-constants.md`) and the eight Stage 2 body reports (P0-65, P0-80, P0-95, P1-80, P2-80, P4-80, P0-80-b, P0-80-c) were rebuilt that day with the 2.0 mm floor and have no tube.

**2026-12-09: the left-hand hole names were put right** (Taiwanese fingering, [handover 2 F](../prompts/handover.md)). On the hand layout the bulb-end hole is now `L_index` (it was called `L_pinky`), then `L_middle`, `L_ring`, and `L_pinky` at the centre; the same name now sits on another place, with another note's diameter. The taped P0 body keeps its places of 2026-11-18. Current, rebuilt after the rename:

- `stage2.md`, `stage3-synthetic-fitted-constants.md` and the eight Stage 2 body reports (P0-65, P0-80, P0-95, P1-80, P2-80, P4-80, P0-80-b, P0-80-c), with the 11 mm left-subhole slide of decision 29 a;
- `chamber-experiments-2026-12-06/floor-equal-ecan-oot.json` (the real Ocarina of Time in the Taiwanese order) and `night-2026-12-08/ecan-tube-study/1b.*`, `1c.*`.

Every other report here was built before the rename and is kept as the record the documents cite, not rebuilt: on a hand-layout report its four left-hand names belong to the finger at the other end of the row (read `L_pinky` as the index finger's hole, `L_ring` as the middle finger's, and so on), and the hole sizes at those places are those of the old order. This covers the P4-bowl family, `P3-80`, `P3-80-ov6`, the five reports older than 2026-11-18 (P2-80-seed, P2-80-seedflat, P0-110, P0-125, C3_cavities), `shell-edit-trials.md`, the rest of `chamber-experiments-2026-12-06/` and of `night-2026-12-08/`.
