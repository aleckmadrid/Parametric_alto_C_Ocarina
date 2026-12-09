# Geometry check reports

Written by `tools/geometry_check.py` in Blender 5.1 during checkpoints C3 and C4.

**Stale since 2026-11-17.** These reports predate two changes: the ladder change (P0-88 and P0-95-w3 have no report; P0-110 and P0-125 are kept as range checks) and the labium default of −0.2 mm (the reports show offset 0.000 mm and the old voicing hashes, for example `d1b6418b1844` for the 80 cm³ window, now `617b869f0b10`). Rerun `blender -b --factory-startup --python tools/geometry_check.py -- bodies` and `-- cavities` to refresh them.

**2026-12-06: the print floor went from 3.0 to 2.0 mm** (`params/alto_c_12hole.toml`). Every report written before that day sized its body with the 3.0 mm floor, so sub2 (and sub1 at 65 cm³) carries an inward tube. The stage reports (`stage2.md`, `stage3-synthetic-fitted-constants.md`) and the eight Stage 2 body reports (P0-65, P0-80, P0-95, P1-80, P2-80, P4-80, P0-80-b, P0-80-c) were rebuilt that day with the 2.0 mm floor and have no tube.

**2026-12-09: the left-hand hole names were put right** (Taiwanese fingering, [handover 2 F](../prompts/handover.md)). On the hand layout the bulb-end hole is now `L_index` (it was called `L_pinky`), then `L_middle`, `L_ring`, and `L_pinky` at the centre; the same name now sits on another place, with another note's diameter. The taped P0 body keeps its places of 2026-11-18. Current, rebuilt after the rename:

- `stage2.md`, `stage3-synthetic-fitted-constants.md` and the eight Stage 2 body reports (P0-65, P0-80, P0-95, P1-80, P2-80, P4-80, P0-80-b, P0-80-c), with the 11 mm left-subhole slide of decision 29 a;
- `chamber-experiments-2026-12-06/floor-equal-ecan-oot.json` (the real Ocarina of Time in the Taiwanese order) and `night-2026-12-08/ecan-tube-study/1b.*`, `1c.*`.

Every other report here was built before the rename and is kept as the record the documents cite, not rebuilt: on a hand-layout report its four left-hand names belong to the finger at the other end of the row (read `L_pinky` as the index finger's hole, `L_ring` as the middle finger's, and so on), and the hole sizes at those places are those of the old order. This covers the P4-bowl family, `P3-80`, `P3-80-ov6`, the five reports older than 2026-11-18 (P2-80-seed, P2-80-seedflat, P0-110, P0-125, C3_cavities), `shell-edit-trials.md`, the rest of `chamber-experiments-2026-12-06/` and of `night-2026-12-08/`.

**2026-12-09: every body with the bowl window cut (`window_cut = "bowl"`) got a new voicing hash** ([handover 2 F, item 15](../prompts/handover.md)). The hash gained two inputs: the bowl's edge smoothing (`bowl_normal_smooth`, until then the code constant `bowl_cut.NORMAL_SMOOTH`) and the exit-side widening of the cut (`cut_widen_exit_mm`, hashed only when set). The built voicing did not change. Ellipse and fan bodies keep their hashes, so the P0 to P4 reports and the stage reports are not affected. The reports below were not rebuilt and carry the old hash; read it as the new one. Pairs checked with the kernel (no Blender) on 2026-12-09:

| Old hash | New hash | Body | Reports |
|---|---|---|---|
| `bcdd90905c01` | `05e260a6c884` | `P4-bowl` at 80 cm³ | `P4-bowl-80-L4`, `-yh7`, `-zb4`; `addon_renders/P4-bowl-80/`, `addon_renders/round-voicing-review-2026-11-28/P4-bowl-80_inspection.html` |
| `6d05b21b49e8` | `bdce87fd8921` | `P4-bowl` at 80 cm³ with the 50 mm pipe | `P4-bowl-80-sculpt-neck`, `-sculpt-neck-pw20`, `-off27-hands-follow`, `-off27-hands-stay`, and their `addon_renders/` folders |
| `89da8e7209ce` | `3746946ebbe9` | `P4-bowl-sculpt` and `-grip` at 70 cm³ | `P4-bowl-sculpt-70`, `P4-bowl-sculpt-grip-70`, and their `addon_renders/` folders |
| `2e9692673a50` | `198dd2a77e38` | `P4-bowl-sculpt` and `-grip` at 75 cm³ | `P4-bowl-sculpt-75`, `-75-phase2-*`, `-75-spencer-hands`, `P4-bowl-sculpt-grip-75`, and their `addon_renders/` folders |
| `4f9085a0c5b5` | `bcfc0d6f0564` | the bowl review "shoulder" at 70 cm³ | `P4-bowl-sculpt-grip-70-bowl-review-shoulder` |
| `10c1084d8a9a` | `f75030ac842e` | the bowl review "shoulder" at 75 cm³ | `P4-bowl-sculpt-grip-75-bowl-review-shoulder` |
| `7476d7b30fd1` | `4e22f69b8e40` | the bowl review "soft rim" at 75 cm³ | `P4-bowl-sculpt-grip-75-bowl-review-soft-rim` |
| `ee4d2058d0a3` | `688aa1f37671` | the cone-neck prefab at 75 cm³ and its chamber trials | `chamber-experiments-2026-12-06/` (the six `…-lean-exp-*.md` and `wall-comparison.json`); `night-2026-12-08/` (`2a`, `2c`, `2d`, `2e`, `bypass-network/`, `verify-2a` to `verify-2e`) |
| `5d6c7fc27fa2` | `fc839fb5cb7b` | the prefab's trial voicing at 63.8 cm³ (the floor bodies) | `night-2026-12-08/` (`2b`, `2d`, `2e`, `2f`, `verify-2b`, `verify-2d` to `verify-2f`) |

Two older pictures, `addon_renders/round-voicing-review-2026-11-28/P4-bowl-e889-80_inspection.html` (`e02568f6a99c`) and `P4-bowl-e1022-80_inspection.html` (`05bc7c2af5cd`), were not checked: those presets now stop at 75 cm³. They get a new hash on the next build. A pair here says only that the hash moved: none of these voicings has a measured η_w (the window efficiency).
