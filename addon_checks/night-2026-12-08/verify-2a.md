# Verification of night task 2a (inward tubes), 2026-12-08

Independent check of commit `8c3f28bc` and its outputs. Nothing printed or measured; every pitch figure is a model's.
Scratch scripts and outputs are beside this file (`checks_compare.py`, `holes_table.py`, `cents_check.py`,
`tube_mesh_check.py`, `tube_nearest.py`, `sheet_overlap.py`, `blend_inspect.py`, the network reruns `*.json` / `*.log`).

**Result first.** The writer's numbers hold. Two small statements are off (the "two thirds" ratio and "under 3 cents
on every note"). The cause it gives for the failed fourth build is supported, and so is its reading of the layout code.
I found three risks it does not mention: sub2's and R_middle's 8 mm tubes end about 0.5 to 0.8 mm apart; R_pinky's tube
rim sits close to the tail wall; and the cell network cannot test the tubes' acoustics, only the chamber's shape.

## Claims checked

| # | Claim (2a-tubes.md / .json) | Verdict | Evidence |
|---|---|---|---|
| 1 | 3 of 4 built and exported; `eclipse-sheet-tubes8` did not | reproduced | Three folders hold STL, air meshes, report, checks and blends; the fourth holds only `_collar.stl` |
| 2 | Each built trial fails a check the control passes: tubes6-all `hole_limits[print]`, `hole_layout`; tubes8-all those plus `inward_tubes`; tubes8-sub `hole_layout` | reproduced | Check by check against `pockets`. Expected failures are the same as the control's (`hole_limits[nominal]` only). Warnings are the same 4. `inward_tubes` is new (the control has no tubes) |
| 3 | Tubes measured 6.00 / 8.00 mm long, wall 1.20 mm | reproduced | Checks JSON. Independently, rays on the exported body STL: the tube ends at s = -6.00 / -8.00 mm from the hole centre, on exactly the named holes; the other holes have no tube |
| 4 | Voicing hash `ee4d2058d0a3` | reproduced | Record hash and built hash, all 3; also in the failed build's log |
| 5 | Capped air 75.053 / 75.062 / 75.008 cm³ (within 0.09 %) | reproduced | trimesh volume of `_air_capped.stl` is the same; largest is +0.083 % |
| 6 | Bores before and after (print and nominal, every row) | reproduced | Build `.json` `d_kernel_mm`; e.g. sub1 2.97 → 4.47 (6 mm) / 4.84 (8 mm), sub2 2.16 → 3.32 / 3.61 (3.60 on tubes8-sub) |
| 7 | Cents per 0.1 mm of bore (all 7 rows × 4 bodies) | reproduced to 0.01 | Kernel `holes.predict_scale`, k 0.8, X_w from A4 at V0 = 75 cm³. The built holes play their targets to 0.00 cents, so the inputs are right. sub1 9.51 → 6.92 / 6.48; sub2 7.30 → 5.11 / 4.75; L_pinky 1.64 → 1.49 / 1.47. Same method as the writer's script (I wrote mine first) |
| 8 | "6 mm tubes give about two thirds of that growth" | **differs** | 0.80 to 0.83 of the 8 mm growth on all six holes (about four fifths) |
| 9 | "Print error matters about a third less" | reproduced for sub1/sub2 | sub1 -32 %, sub2 -35 %. Less on the others: R_ring -26 %, R_middle -30 %, L_pinky -10 % |
| 10 | Network tables, 3 trials, both grids, next resonance | reproduced | Transcription matches the stored JSONs. Rerun of `--body tubes8-sub --control pockets` agrees with the stored JSON to 2e-12 cents |
| 11 | "Under 3 cents on every note, on both grids" | **differs (slightly)** | tubes8-all F5, voxel 0.8 / cell 3: +3.06 cents. Their own table prints +3.1 |
| 12 | Network change: tube bore not counted twice, hole opens at the tube's inner end, neck = wall + tube | confirmed by code | `bore` now spans s > -tube; `G` and the closed-hole volume use `chimney_kernel_mm` (wall + tube); attachment is cut to `s < -tube + h/2` |
| 13 | Before the change the network would count the bore twice (about 1 cm³ on tubes6-all) and stop on its 1 % check | reproduced | The old script (from `8a334471`) on tubes6-all stops: 76.150 against 75.053 cm³ (+1.46 %) |
| 14 | A body without tubes gives the same network numbers as before | reproduced | Old and new script, eclipse-sheet vs pockets, grid 0.8:3: largest mode difference 4e-12 cents |
| 15 | Tube clearance (opposite wall, other tube, labium); R_pinky 8 mm is 4.6 mm from the opposite wall, 6 mm leaves 6.5 | reproduced | JSON; and along the axis on the finished body STL: the same to 0.01 mm (4.57 and 6.49) |
| 16 | L_pinky above the 10 mm pad limit: 10.13 / 10.58 (control 7.84) | reproduced | |
| 17 | Subhole moves: sub1 1.24 → 1.93 / 2.10 / 2.12; sub2 0.70 → 5.50 / 5.50 / 1.39 | reproduced | `moved_mm`. No other hole moves |
| 18 | Layout cause of the 5.5 mm sub2 move: the 2 mm tube gap is skipped only when the subhole gap differs from the general gap | **confirmed by code** | `tools/prototype_cone_neck.py:221` (as committed in `8c3f28bc`) sets `subhole_gap_mm=3.4` = `MIN_GAP_MM`. `holes_layout.py:386` asks `TUBE_GAP_MM` of the pair when `least_gap(a, b) == min_gap_mm`. `checks_geo.py:474` excuses the pair whenever `subhole_gap_mm` is set. The comment at `holes_layout.py:49-51` says the pair is not asked the tube gap. The code contradicts its own comment: a bug |
| 19 | `eclipse-sheet-tubes8`: the R_middle tube runs into the sheet; +276.73 mm³ where 332.15 ± 28.57 were expected; a retry gives the same | supported | Both logs are byte-identical: GeometryError in the union "tube R_middle". In `body.py` the sheet is cut from the air (l. 282-300) before the tube unions (l. 410-420), so the sheet is solid when the tubes join. My voxel estimate (0.2 mm), with the tubes8-all tubes against the eclipse-sheet sheet: R_middle 18.4 % (62 mm³, close to the 55 mm³ deficit), sub1 2.4 %, sub2 1.4 %, others 0 (writer: 20 / 2 / 1 / 0) |
| 20 | R_thumb nominal 12.51 / 12.45 / 12.58 (control 12.62), print 10.72 / 10.67 / 10.77 (10.81) | reproduced | Still over 12 mm at nominal, the control's expected failure |
| 21 | Review blends in `addon_out/` with identical copies in `owner_review/` | reproduced | `cmp` identical, all 3. Read-only Blender on tubes8-all: neck up (+Z, top of the body at z 57.9, top 3 mm only 16 × 10 mm); finger deck at the front (piece 8 spans y -32.9 to -10.2); pieces 8 and 9 hold the tubes; the pictures show them. Piece 9 cuts only L_pinky, R_pinky and R_ring through the bore; piece 8 shows all six |
| 22 | New test passes | reproduced | `tests.test_hole_tubes`: 4 tests OK, 0.02 s |
| 23 | No forbidden file changed; no expected failure added | reproduced | The commit touches no preset TOML, nothing in `params/`, `kernel/`, `checks_geo.py` or `holes_layout.py`. Expected flags are the same as the control's |
| 24 | With the key absent, sizing is unchanged | confirmed by code and test | `presets.size_body` returns the same kernel call when the key is absent (`body.py`, `shell_edit.py`); the blend tool adds pieces only when a hole has a tube |
| 25 | Key not in the voicing hash | right | The tubes change the holes only; the hash covers window, windway and labium |
| 26 | `inward_tubes` measures on the loft; "a thumb pocket under a tube would leave more room, never less" | could not verify in general | The general statement was not tested. It does not matter here: on all 11 tubes the finished-body STL gives the same distance to 0.01 mm |

## Wrong or risky things in the work and the code

1. **sub2's and R_middle's 8 mm tubes end almost touching (tubes8-all).** The layout's own message says
   "the inward tubes of sub2 and R_middle are 0.52 mm apart". My cylinder estimate is 0.82 mm, at the tube ends.
   For tubes6-all it is 1.73 mm (mine 2.04 mm), and 0.57 mm in the failed sheet build. `inward_tubes` excuses the pair
   (`is_subhole_pair`), so no check fails. A slit under 1 mm between two tubes is hard to print, and the two necks may
   couple, which the kernel does not model. The writer does not give this final gap. A related risk: if the layout bug
   (row 18) is fixed as suggested, sub2 goes back to about a 6.3 mm slide and the two 8 mm tubes would overlap. The
   kernel sizes them as two separate necks; merged tubes are not modelled.
2. **The 5 mm rule is measured along the tube axis only.** R_pinky sits in the narrowing tail. Its tube's end rim is
   about 1.5 mm (8 mm tube) or 2.9 mm (6 mm tube) from the tail wall just past its end plane (surface sampling,
   ±0.3 mm). The along-axis figures are 4.57 and 6.49 mm. The writer's untested recipe keeps a 6 mm tube on R_pinky. For
   comparison: sub1 9.5, R_ring 7.1, L_pinky 7.8 mm (6 mm tubes).
3. **The cell network cannot test the tubes' acoustics.** It uses the kernel's own neck conductance A/(t + k d), with
   t = wall + tube and k = 0.8, the flush-hole value. The opening attaches within a 7 mm geodesic radius
   (`ATTACH_MM`), about the tube's length, so the "opening at the inner end" spreads back along the tube's outside.
   `deembed` models a hole in a wall (half-space spreading), not a tube end standing in the air. So "under 3 cents"
   shows only that the chamber shape barely changes the scale. It does not show that the tubes play as sized. Only a
   print can measure k_hole (the hole end correction) for a tube end that stands into the chamber.
4. **Tests are thin around the new behaviour.** `test_without_the_key_the_sizing_is_the_kernels` is close to
   tautological. No unit test covers the network's tube handling; the in-script 1 % volume assertion and
   `assert at.any()` are the only guards. No test covers `body.build_body` refusing a `sizing_fn` together with the key.
5. Informational, not a risk: the tube adds one more print variable, its length. It moves pitch about 1 cent per
   0.1 mm (tubes8-all: sub1 -1.14, sub2 -0.64 cents per +0.1 mm of chimney). That is less than the wall sensitivity on
   the control (sub1 -3.12).

## Not checked

- Whether the measurement template or the fitter keeps tubed and plain holes apart for a k_hole fit. Both share one
  voicing hash. The build JSON does record `tube_kernel_mm` per hole.
- The writer's claim that the sheet sits 6 to 8 mm under the finger holes on the sheet body.
- The pose pictures of the tube trials: the controls have them, the tube trials do not. Not required by the task.
- Blender was opened read-only for the tubes8-all blend only. The other two were checked by `cmp` and their pictures.
