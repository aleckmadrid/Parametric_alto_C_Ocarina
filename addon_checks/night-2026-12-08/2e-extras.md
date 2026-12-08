# 2e · The "if time remains" list (night of 2026-12-08)

Nothing here has been printed or measured. Every network figure is the **uncalibrated** cell network's (differences only). The 63.8 cm³ bodies carry the trial voicing `5d6c7fc27fa2`, which has never been measured; the 75 cm³ bodies carry `ee4d2058d0a3`.

## Result first

- **Every 2e item ran, including both E6 trials (reached at 03:32, before 05:45). Nine bodies were built tonight under 2e, and all nine exported with their review blends in `owner_review/`.** Stopped at about 03:45 on 2026-12-08.
- **E1, tuned twins.** All three come within 5 cents of their control on every note from B4 up (finer grid): `bypass-pocket2-tuned` 2.4 c, the duct twin 2.3 c (two rounds), the collar twin 3.2 c (one round). A4 has no hole, so it keeps its offset. On the 63.8 bodies that is −75.5 c (duct) and −59.0 c (collar) against `pockets-v638`, because the floor lowers the all-closed note.
  - **R_thumb against the 12 mm pad:**
    - the bypass twin is 12.13 nominal / 10.40 print. Its print size is under 12, but the nominal is over by 0.13 mm, the prefab's usual expected failure (the base itself is 12.63);
    - **the duct twin is 14.50 / 13.70: over the limit at both sizes**;
    - the collar twin is 11.21 / 9.64: under.
  - No other hole is over a limit.
  - `tubes8-sub` got no twin: it is already within 2.5 c of `pockets`.
- **E2, the duct plus 8 mm tubes (63.8).** Try 1 stopped on `topology`: sub2's tube ran into the duct's outlet, not into the floor. The retry, with sub2 6.2 mm and R_middle 5.8 mm, built.
  - It fails `inward_tubes` (R_pinky) and `hole_layout` (sub2), as `tubes8-all` does on `pockets`. It also fails the expected `hole_limits` (R_thumb 14.63 / 13.82).
  - Against the plain duct body the tubes move every note by 5.4 c or less.
- **E3, `bypass-trunk20`: no unexpected failure.** The built body agrees with the desk study: E6 −35.9 c, F6 −37.7 c (desk −33.0 / −34.9).
  - Like trunk35, it lowers E6 instead of raising it: a trim, not the 15-cent rise the gate asked for.
  - Capped mode 1.36 × F6. Hanging surface inside 528 / 516 mm², of which the trunk itself is 143 / 142.
- **E4, `spencer-ramp30`: no unexpected failure, but the capped mode reads 1813 Hz = 1.298 × F6, just under the 1.30 screen.** `cavity_mode_computed` says NEEDS FEM, not pass. Doc 15's 1.319 (from a scratch table) is not reproduced; the 20 % wall built 1.34.
  - Crests are 9.0 / 9.1 mm (6.5 / 6.6 at 20 %).
  - Clearance to the labium is 11.0 / 10.5 mm against the 10 mm keep-out.
  - The walls' hanging surface is 205 upright / 233 leaning against `spencer-printable`'s 139 / 164 mm².
  - Against `pockets` the network shift is about twice the 20 % wall's: A4 −25.8, D6 −20.1 c.
  - Its build report is copied to `addon_checks/chamber-experiments-2026-12-06/`.
- **E6, `tubes-mixed` (6 mm on sub1, sub2, R_pinky; 8 mm on R_ring): it passes every check `pockets` passes.** It is within 2.5 c of `pockets` on every note.
- **E6, `eclipse-sheet-tubes-clear`: the tubes now fit beside the sheet (the Boolean that stopped `eclipse-sheet-tubes8` passed), but three checks fail that `eclipse-sheet` passes:**
  - L_pinky 10.52 mm, over its 10 mm pad;
  - sub2 moved 4.81 mm;
  - one self-intersection at the neck, far from any tube.
  - Lengths: sub1 6.3, sub2 5.7, R_pinky 8, R_ring 8, R_middle 4.3, L_pinky 8 mm.
  - It is within 5.4 c of `eclipse-sheet`.
- **E5, print poses.**
  - `print_pose_study.py` was run on every 75 cm³ body built tonight that had none: `bypass-pocket2-tuned`, `bypass-trunk20`, `spencer-ramp30`, `tubes-mixed`, `eclipse-sheet-tubes-clear`.
  - The 63.8 bodies got the rough mesh figure (`rthumb_2b_hang.py`), including the four 2d bodies.
- **Nothing here has been printed or measured.** Every network figure is the uncalibrated cell network's, used only as a difference. The 63.8 cm³ trial voicing `5d6c7fc27fa2` has never been measured.

## E5 · Hanging surface

The 75 cm³ bodies come from `tools/print_pose_study.py`. The figures are mm² inside that hang (faces past 47° from vertical), upright / leaning 24°; in brackets is the part on added walls, sheet or tubes.

| Body | Upright | Leaning |
|---|---:|---:|
| `pockets` (control) | 396 (0) | 386 (0) |
| `bypass-pocket2-tuned` | 751 (355) | 726 (348) |
| `bypass-trunk20` | 528 (143) | 516 (142) |
| `spencer-printable` (control of E4) | 464 (139) | 492 (164) |
| `spencer-ramp30` | 518 (205) | 548 (233) |
| `tubes-mixed` | 642 (236) | 637 (240) |
| `eclipse-sheet` (control) | 381 (0) | 370 (1) |
| `eclipse-sheet-tubes-clear` | 803 (356) | 798 (361) |

The 63.8 cm³ bodies use the rough mesh figure from `rthumb_2b_hang.py`. The study tool refuses these bodies because its outside check is made against the 75 cm³ prefab. These are inside hanging mm², upright / leaning. They are not comparable with the table above: it is a different method, and `pockets-v638` reads 256 here.

| Body | Upright | Leaning |
|---|---:|---:|
| `pockets-v638` | 256 | 250 |
| `oot-floor-v638` | 245 | 236 |
| `oot-floor-rthumb-tube-tuned-v638` | 789 | 775 |
| `oot-floor-rthumb-collar-tuned-v638` | 249 | 240 |
| `oot-floor-rthumb-tube-tubes8-v638` | 1209 | 1197 |
| `oot-floor-thin-v638` (2d) | 243 | 223 |
| `oot-floor-lean-v638` (2d) | 246 | 236 |
| `oot-floor-open-v638` (2d) | 248 | 240 |
| `oot-floor-lean-open-v638` (2d) | 247 | 240 |

## Choices I made (the safer reading, written down)

- **E2's retry shortened two tubes to clear the duct, not the floor.** The brief foresaw a tube running into the floor. Instead, sub2's tube ran into the duct's outlet. I used the one retry the same way: I shortened the two tubes that met the duct (sub2 6.2 mm, R_middle 5.8 mm) so that each ends 1 mm clear of it. The other four stay at 8 mm.
- **E6 sheet clearance.** I measured the tube lengths on the built `eclipse-sheet` with the bore an 8 mm tube gets, the largest it can get. A shorter tube gets a smaller bore, so the real clearance is a little larger. sub1 still came out at 0.94 mm on the built body, because the build re-solves the chamber and the sheet moves slightly.
- **E3 has no tuned twin.** The brief asked for the same reports as the 2c trunk, and those had none. The desk study's twin would need R_thumb 15.97 mm nominal.
- **No failing check was retried or loosened.** E4's NEEDS FEM and E6's three failures are recorded as built.

## Notes per trial

- `tubes8-sub`: no tuned twin built: by the network it is already within 2.5 cents of pockets on every note (0.4:2 grid; tubes8-sub-network-vs-pockets.json)
- `bypass-pocket2-tuned`: one round; finer grid within 2.4 cents, the 0.8:3 grid reads D6 -5.9
- `oot-floor-rthumb-tube-tuned-v638`: two rounds: round 1 (offsets from the plain duct's network) left F6 -8.4 and E5/F5 +4.8/+4.9 (files in tuned-round1/; R_thumb 14.38 / 13.59 mm); round 2 within 2.3 cents
- `oot-floor-rthumb-collar-tuned-v638`: one round; within 3.2 cents
- `oot-floor-rthumb-tube-tubes8-v638`: try 1 (8 mm on all six) exported but failed topology (genus 15 against 14, 3 self-intersections), inward_tubes (sub2's bore 8.6 mm; R_pinky 4.4 mm from the opposite wall) and hole_layout (sub2 moved 5.8 mm), besides the expected hole_limits: sub2's tube ran into the duct's outlet (its end 0.8 mm past the outlet's plane, 8.7 mm from the duct's axis against the duct's 10.66 mm outer radius) and R_middle's grazed it. The floor was clear (10.5 / 9.9 mm of air over it). The R_pinky and hole_layout failures also fail on tubes8-all (pockets). Retried with sub2 6.2 mm and R_middle 5.8 mm (1 mm clear of the outlet), the others 8 mm. Try 1's files: e2-try1/. Against the plain duct body (oot-floor-rthumb-tube-v638) the tubes move every note by 5.4 cents or less (D6 +5.4, finer grid; ...-network-vs-oot-floor-rthumb-tube-v638.json).
- `bypass-trunk20`: built as the desk study's third shape (20 mm trunk, roof over the hole). The built body agrees with the desk study: E6 -35.9 / F6 -37.7 cents on the finer grid (desk -33.0 / -34.9); the notes below E6 move 6 cents or less. Like trunk35 (E6 -26.5 built) it lowers E6, it does not raise it: a trim, not the 15-cent rise the gate asked for. The kernel was not asked for a tuned twin; the desk study's twin needs R_thumb 15.97 (13.54) mm, over the 12 mm pad. Hanging surface inside 528 / 516 mm² upright / leaning (pockets 396 / 386, trunk35 525 / 513); of it, the trunk's own walls 143 / 142 mm², reaching 6.5 mm from support.
- `spencer-ramp30`: built; no unexpected failure (hole_limits[nominal] R_thumb 12.65 mm, expected, as on spencer-printable). **The built first capped mode is 1813 Hz = 1.298 × F6 (2 mm grid 1803 Hz = 1.291): just under the 1.30 screen, so cavity_mode_computed reads NEEDS FEM, not pass.** Doc 15's 1.319 (a scratch table with no evidence) is not reproduced by the build; spencer-printable (20 %) built 1.34. Crests: wall beside L_thumb 9.0 mm (floor -1.9, roof 28.7; flanks 7.1 mm), beside R_thumb 9.1 mm (floor -0.9, roof 29.7; flanks 6.5 mm); spencer-printable 6.5 / 6.6. The walls displace 4.502 cm³ (2.498 at 20 %). Clearance to the labium 11.0 / 10.5 mm against the 10 mm keep-out (unchanged from 20 %; voicing_keepouts passes, 0 of 3000 points plastic). Hanging surface of the walls (print_pose_study, 'walls or sheet'): 205 mm² upright, 233 leaning, against spencer-printable's 139 / 164 (+66 / +69); whole inside 518 / 548 against 464 / 492. Network against pockets (finer grid): about twice spencer-printable's shift: A4 -25.8 (printable -13.5), C5 -20.8 (-10.8), D6 -20.1 (-11.0), F6 -19.0 (-10.9); next mode, holes closed, 1.34 × F6 (printable 1.39, pockets 1.44). Build report copied to addon_checks/chamber-experiments-2026-12-06/.
- `tubes-mixed`: built; **it passes every check pockets passes** (only the expected hole_limits[nominal], R_thumb, and the four soft warnings, as on pockets). Tubes measured 6.0 / 6.0 / 6.0 / 8.0 mm long on sub1 / sub2 / R_pinky / R_ring, wall 1.2 mm; bores (print) 4.45 / 3.31 / 5.45 / 6.70 mm. R_pinky's tube ends 6.5 mm from the opposite wall (limit 5; tubes8-all's 8 mm tube failed inward_tubes there, 4.6 mm). sub2 has no tube on its parent R_middle here, so it does not slide (hole_layout passes; tubes6-all and tubes8-all moved it 5.5 mm). Least tube to tube 7.9 mm. Capped air 75.025 cm³. Network against pockets within 2.5 cents on every note (finer grid), like tubes6-all. Hanging surface inside 642 / 637 mm² (pockets 396 / 386, tubes6-all 754 / 741).
- `eclipse-sheet-tubes-clear`: built and exported (exit 1); review blend made. Tube lengths, each the longest (0.1 mm steps, at most 8) keeping 1 mm of air to the built eclipse-sheet's sheet with the 8 mm bore's outer radius (e6_tube_lengths.py, e6-tube-lengths.json): sub1 6.3, sub2 5.7, R_pinky 8.0, R_ring 8.0, R_middle 4.3, L_pinky 8.0 mm; all measured as asked, wall 1.2 mm. On the built body the least gap from a tube's end rim to the sheet is sub1 0.94, sub2 1.13, R_middle 1.26, L_pinky 1.98, R_ring 3.72 mm (sub1 a little under the 1 mm aimed for: the build re-solves the chamber and the sheet moves slightly). No tube runs into the sheet; the Boolean that stopped eclipse-sheet-tubes8 passed. Three checks fail that eclipse-sheet passes: hole_limits[print] (L_pinky 10.52 mm over its 10 mm pad limit, as 2a found for any 8 mm tube on L_pinky: 10.55 there); hole_layout (sub2 moved 4.81 mm, limit 2: sub2 and its parent R_middle both have tubes, as in 2a); topology (1 self-intersection, genus right at 13). The self-intersection is at the neck (y about -48 to -56 mm, 50 mm or more from any hole; where_self_intersections.py), the same kind as pockets-v638's and the narrow tube's neck slivers; the control has none there. Bores (print) eclipse-sheet → this: sub1 2.88 → 4.45, sub2 2.08 → 3.20, R_pinky 3.60 → 5.80, R_ring 4.20 → 6.62, R_middle 2.98 → 4.12, L_pinky 7.68 → 10.52 mm. R_pinky's tube ends 5.0 mm from the opposite wall (at the 5 mm limit; passes). Network against eclipse-sheet within 5.4 cents on every note (F5 +5.4, finer grid); next mode, holes closed, 1.40 × F6 (eclipse-sheet 1.41); capped mode 1.36. Hanging surface inside 803 / 798 mm² against eclipse-sheet's 381 / 370: the tubes add about 420 mm².

## One row per trial

| Item | Trial | Built | Unexpected failures (fails on its control too?) | R_thumb nominal / print vs 12 mm | Hash | Capped air cm³ | Capped mode ×F6 | Blend |
|---|---|---|---|---|---|---:|---:|---|
| E1 | `bypass-pocket2-tuned` (vs `pockets`) | yes | none | 12.13 / 10.40, over | ee4d2058d0a3 | 75.003 | 1.35 | P4-bowl-sculpt-grip-75-cone-neck-lean-exp-bypass-pocket2-tuned-review.blend |
| E1 | `oot-floor-rthumb-tube-tuned-v638` (vs `pockets-v638`) | yes | hole_limits[print] (no), hole_limits[nominal] (no) | 14.50 / 13.70, over | 5d6c7fc27fa2 | 63.805 | 1.38 | P4-bowl-sculpt-grip-75-cone-neck-lean-exp-oot-floor-rthumb-tube-tuned-v638-review.blend |
| E1 | `oot-floor-rthumb-collar-tuned-v638` (vs `pockets-v638`) | yes | none | 11.21 / 9.64, under | 5d6c7fc27fa2 | 63.802 | 1.43 | P4-bowl-sculpt-grip-75-cone-neck-lean-exp-oot-floor-rthumb-collar-tuned-v638-review.blend |
| E2 | `oot-floor-rthumb-tube-tubes8-v638` (vs `oot-floor-rthumb-tube-v638`) | yes | hole_limits[print] (yes), hole_limits[nominal] (yes), inward_tubes (no), hole_layout (no) | 14.63 / 13.82, over | 5d6c7fc27fa2 | 63.848 | 1.36 | P4-bowl-sculpt-grip-75-cone-neck-lean-exp-oot-floor-rthumb-tube-tubes8-v638-review.blend |
| E3 | `bypass-trunk20` (vs `pockets`) | yes | none | 12.63 / 10.81, over | ee4d2058d0a3 | 75.003 | 1.36 | P4-bowl-sculpt-grip-75-cone-neck-lean-exp-bypass-trunk20-review.blend |
| E4 | `spencer-ramp30` (vs `spencer-printable`) | yes | none | 12.65 / 10.82, over | ee4d2058d0a3 | 75.003 | 1.30 | P4-bowl-sculpt-grip-75-cone-neck-lean-exp-spencer-ramp30-review.blend |
| E6 | `tubes-mixed` (vs `pockets`) | yes | none | 12.52 / 10.72, over | ee4d2058d0a3 | 75.023 | 1.39 | P4-bowl-sculpt-grip-75-cone-neck-lean-exp-tubes-mixed-review.blend |
| E6 | `eclipse-sheet-tubes-clear` (vs `eclipse-sheet`) | yes | hole_limits[print] (no), topology (no), hole_layout (no) | 12.51 / 10.72, over | ee4d2058d0a3 | 75.057 | 1.36 | P4-bowl-sculpt-grip-75-cone-neck-lean-exp-eclipse-sheet-tubes-clear-review.blend |

`oot-floor-rthumb-tube-tuned-v638`:
- `hole_limits[print]`: R_thumb 13.70 mm above the 12 mm pad limit
- `hole_limits[nominal]`: R_thumb 14.50 mm above the 12 mm pad limit

`oot-floor-rthumb-tube-tubes8-v638`:
- `hole_limits[print]`: R_thumb 13.82 mm above the 12 mm pad limit
- `hole_limits[nominal]`: R_thumb 14.63 mm above the 12 mm pad limit
- `inward_tubes`: R_pinky ends 4.4 mm from the opposite wall
- `hole_layout`: record of moves: largest move from the layout position 5.80 mm (sub2; up to 2 mm allowed); layout 'template'; sub1 slides 8.74 mm from L_ring; sub2 slides 11.00 mm from R_middle; PROPORTIONAL LAYOUT (an ergonomic change): the hand template and its offsets are 0.9273 x the millimetre template (preset value layout_scale: the body of 80 cm3 scaled to this volume); MOVED HAND (an ergonomic change): …

`eclipse-sheet-tubes-clear`:
- `hole_limits[print]`: L_pinky 10.52 mm above the 10 mm pad limit
- `topology`: manifold True, shells 1, boundary edges 0, non-manifold edges 0, zero-length edges 0, degenerate triangles 0, self-intersections 1, genus 13 (expected 13: 12 holes, the window and the windway)
- `hole_layout`: record of moves: largest move from the layout position 4.81 mm (sub2; up to 2 mm allowed); layout 'template'; sub1 slides 9.17 mm from L_ring; sub2 slides 10.32 mm from R_middle; PROPORTIONAL LAYOUT (an ergonomic change): the hand template and its offsets are 0.9787 x the millimetre template (preset value layout_scale: the body of 80 cm3 scaled to this volume); MOVED HAND (an ergonomic change): …

## E1 · Tuned twins

### `bypass-pocket2-tuned` against `pockets`

| | A4 | B4 | C5 | D5 | E5 | F5 | G5 | A5 | B5 | C6 | D6 | E6 | F6 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| offset used, cents | – | +1.1 | +1.5 | +3.2 | +11.2 | +12.6 | +12.8 | +11.7 | +12.2 | +14.2 | +17.7 | +6.1 | +7.2 |
| residual 0.8:3, cents | -2.5 | -2.1 | -1.5 | -2.6 | -3.2 | -4.1 | -3.4 | -2.5 | -3.5 | -3.5 | -5.9 | -1.7 | -4.5 |
| residual 0.4:2, cents | -0.6 | +0.1 | +0.2 | +0.2 | -1.1 | -2.4 | -2.3 | -1.3 | -1.5 | -1.5 | -1.8 | +0.8 | -0.4 |

Worst note from B4 up, finer grid: 2.4 cents (within 5).

| Hole | print before → after mm | nominal before → after mm |
|---|---|---|
| sub1 | 2.92 → 2.93 | 3.12 → 3.14 |
| sub2 | 2.11 → 2.12 | 2.23 → 2.24 |
| R_pinky | 3.66 → 3.69 | 3.96 → 3.99 |
| R_ring | 4.27 → 4.40 | 4.65 → 4.81 |
| R_middle | 3.02 → 3.08 | 3.24 → 3.30 |
| R_index | 5.47 → 5.53 | 6.03 → 6.10 |
| L_ring | 6.36 → 6.40 | 7.09 → 7.13 |
| L_middle | 7.52 → 7.61 | 8.46 → 8.56 |
| L_index | 5.23 → 5.35 | 5.74 → 5.89 |
| L_thumb | 8.96 → 9.22 | 10.40 → 10.72 |
| R_thumb | 10.81 → 10.40 | 12.63 → 12.13 (over 12) |
| L_pinky | 7.75 → 7.86 | 8.70 → 8.82 |

### `oot-floor-rthumb-tube-tuned-v638` against `pockets-v638`

| | A4 | B4 | C5 | D5 | E5 | F5 | G5 | A5 | B5 | C6 | D6 | E6 | F6 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| offset used, cents | – | +45.9 | +36.5 | +20.7 | +14.5 | +11.4 | +9.6 | +11.0 | +18.1 | +20.4 | +21.6 | +13.1 | +23.1 |
| residual 0.8:3, cents | -77.2 | -1.7 | -0.7 | -1.4 | -0.7 | -1.2 | +0.1 | +0.5 | -1.0 | -1.6 | -1.4 | +0.2 | -1.3 |
| residual 0.4:2, cents | -75.5 | +0.6 | +0.7 | +0.7 | +1.2 | +1.0 | +1.2 | +1.1 | -0.3 | -0.8 | +0.3 | -1.3 | -2.3 |

Worst note from B4 up, finer grid: 2.3 cents (within 5).

| Hole | print before → after mm | nominal before → after mm |
|---|---|---|
| sub1 | 2.58 → 3.00 | 2.76 → 3.22 |
| sub2 | 2.11 → 2.04 | 2.20 → 2.13 |
| R_pinky | 3.21 → 3.11 | 3.47 → 3.35 |
| R_ring | 3.75 → 3.71 | 4.07 → 4.04 |
| R_middle | 2.67 → 2.64 | 2.85 → 2.82 |
| R_index | 4.82 → 4.83 | 5.29 → 5.30 |
| L_ring | 5.58 → 5.65 | 6.19 → 6.28 |
| L_middle | 6.58 → 6.83 | 7.37 → 7.66 |
| L_index | 4.59 → 4.73 | 5.02 → 5.19 |
| L_thumb | 7.87 → 8.06 | 9.08 → 9.31 |
| R_thumb | 13.92 → 13.70 | 14.75 → 14.50 (over 12) |
| L_pinky | 6.64 → 7.24 | 7.40 → 8.10 |

### `oot-floor-rthumb-collar-tuned-v638` against `pockets-v638`

| | A4 | B4 | C5 | D5 | E5 | F5 | G5 | A5 | B5 | C6 | D6 | E6 | F6 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| offset used, cents | – | +32.1 | +25.4 | +16.0 | +9.5 | +6.0 | +3.5 | +3.9 | +11.6 | +16.0 | +10.0 | +12.0 | +10.7 |
| residual 0.8:3, cents | -59.8 | +1.3 | +0.7 | +0.8 | -0.2 | +0.6 | +0.1 | -1.6 | -2.8 | -4.0 | -3.4 | -1.8 | -1.2 |
| residual 0.4:2, cents | -59.0 | +2.2 | +1.1 | +1.9 | +3.2 | +3.0 | +2.3 | -0.0 | -1.6 | -2.2 | -0.8 | +0.1 | +0.0 |

Worst note from B4 up, finer grid: 3.2 cents (within 5).

| Hole | print before → after mm | nominal before → after mm |
|---|---|---|
| sub1 | 2.59 → 2.88 | 2.76 → 3.09 |
| sub2 | 2.11 → 2.06 | 2.20 → 2.16 |
| R_pinky | 3.22 → 3.17 | 3.47 → 3.42 |
| R_ring | 3.75 → 3.71 | 4.08 → 4.03 |
| R_middle | 2.68 → 2.63 | 2.86 → 2.81 |
| R_index | 4.82 → 4.80 | 5.30 → 5.27 |
| L_ring | 5.58 → 5.61 | 6.20 → 6.23 |
| L_middle | 6.59 → 6.82 | 7.38 → 7.65 |
| L_index | 4.60 → 4.79 | 5.03 → 5.25 |
| L_thumb | 7.87 → 7.77 | 9.07 → 8.95 |
| R_thumb | 9.46 → 9.64 | 11.00 → 11.21 |
| L_pinky | 6.80 → 6.79 | 7.60 → 7.60 |

## The cell network, every note (trial minus control, cents)

`oot-floor-rthumb-tube-tubes8-v638` against `pockets-v638`:

| grid | A4 | B4 | C5 | D5 | E5 | F5 | G5 | A5 | B5 | C6 | D6 | E6 | F6 | next mode closed ×F6 trial / control |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 0.8:3 | -77.7 | -49.7 | -38.4 | -20.9 | -16.6 | -12.8 | -9.2 | -7.5 | -15.9 | -20.2 | -16.3 | -12.0 | -18.3 | 1.28 / 1.51 |
| 0.4:2 | -75.2 | -47.0 | -36.4 | -20.1 | -16.3 | -12.6 | -9.3 | -7.8 | -15.3 | -19.3 | -14.3 | -11.3 | -15.7 | 1.29 / 1.51 |

`bypass-trunk20` against `pockets`:

| grid | A4 | B4 | C5 | D5 | E5 | F5 | G5 | A5 | B5 | C6 | D6 | E6 | F6 | next mode closed ×F6 trial / control |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 0.8:3 | -0.3 | -0.5 | +0.3 | -0.6 | -3.0 | -4.4 | -4.6 | -2.2 | -1.7 | -3.0 | -0.6 | -31.8 | -32.8 | 1.38 / 1.44 |
| 0.4:2 | +0.1 | +0.0 | +0.4 | +0.7 | -2.7 | -4.6 | -5.8 | -3.1 | -1.9 | -2.9 | -0.1 | -35.9 | -37.7 | 1.37 / 1.44 |

`spencer-ramp30` against `pockets`:

| grid | A4 | B4 | C5 | D5 | E5 | F5 | G5 | A5 | B5 | C6 | D6 | E6 | F6 | next mode closed ×F6 trial / control |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 0.8:3 | -26.6 | -26.0 | -21.6 | -11.4 | -5.2 | -2.6 | -1.1 | -1.5 | -5.4 | -3.6 | -22.8 | -13.4 | -18.1 | 1.35 / 1.44 |
| 0.4:2 | -25.8 | -24.5 | -20.8 | -11.1 | -4.2 | -1.6 | -1.5 | -2.6 | -5.0 | -4.6 | -20.1 | -16.3 | -19.0 | 1.34 / 1.44 |

`tubes-mixed` against `pockets`:

| grid | A4 | B4 | C5 | D5 | E5 | F5 | G5 | A5 | B5 | C6 | D6 | E6 | F6 | next mode closed ×F6 trial / control |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 0.8:3 | -0.5 | -1.3 | -1.3 | +0.3 | +0.4 | +1.1 | +0.6 | +2.4 | +1.6 | +1.5 | +2.1 | +1.3 | +2.4 | 1.43 / 1.44 |
| 0.4:2 | +0.8 | +0.6 | +0.2 | -0.0 | +0.2 | +0.8 | -0.1 | +2.5 | +2.5 | +1.8 | +2.1 | +1.6 | +2.5 | 1.43 / 1.44 |

`eclipse-sheet-tubes-clear` against `eclipse-sheet`:

| grid | A4 | B4 | C5 | D5 | E5 | F5 | G5 | A5 | B5 | C6 | D6 | E6 | F6 | next mode closed ×F6 trial / control |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 0.8:3 | -1.6 | -0.1 | -0.3 | +1.8 | +1.9 | +5.2 | +4.6 | +3.8 | +3.2 | +1.7 | +3.1 | +2.0 | +3.5 | 1.40 / 1.41 |
| 0.4:2 | -0.7 | -0.3 | -0.5 | +2.0 | +2.8 | +5.4 | +4.7 | +2.1 | -0.6 | -1.7 | +1.5 | -0.4 | +1.8 | 1.40 / 1.41 |

## Hanging surface

- `bypass-pocket2-tuned` (print_pose_study): inside hanging upright 751 mm², leaning 726 mm²; of it the added walls or sheet 355 / 348 mm²
- `oot-floor-rthumb-tube-tuned-v638` (rough mesh figure, rthumb_2b_hang.py): inside hanging upright 789 mm², leaning 775 mm²
- `oot-floor-rthumb-collar-tuned-v638` (rough mesh figure, rthumb_2b_hang.py): inside hanging upright 249 mm², leaning 240 mm²
- `oot-floor-rthumb-tube-tubes8-v638` (rough mesh figure, rthumb_2b_hang.py): inside hanging upright 1209 mm², leaning 1197 mm²
- `bypass-trunk20` (print_pose_study): inside hanging upright 528 mm², leaning 516 mm²; of it the added walls or sheet 143 / 142 mm²
- `spencer-ramp30` (print_pose_study): inside hanging upright 518 mm², leaning 548 mm²; of it the added walls or sheet 205 / 233 mm²
- `tubes-mixed` (print_pose_study): inside hanging upright 642 mm², leaning 637 mm²; of it the added walls or sheet 236 / 240 mm²
- `eclipse-sheet-tubes-clear` (print_pose_study): inside hanging upright 803 mm², leaning 798 mm²; of it the added walls or sheet 356 / 361 mm²
