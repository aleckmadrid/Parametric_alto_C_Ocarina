# Thinner thumb walls: inside pockets and partition walls

> **Note, 2026-12-09: the left-hand hole names in this document are the old ones.** Until 2026-12-09 the four left-hand names were back to front. From the bulb end to the centre the left hand really runs index, middle, ring, pinky (the Taiwanese fingering, [handover section 2 F](../prompts/handover.md)). Read L_pinky here as today's L_index, L_ring as L_middle, L_middle as L_ring and L_index as L_pinky. The places and sizes written here did not change; which note each left-hand place plays did.

> Note, 2026-12-07: two options were added to what this page describes, both off by default. `thumb_patch_bowl_clear`: a pocket leaves the plastic the window's bowl needs (without it a body with pockets and no left wall has a 0.8 mm pad on the outside between the left thumb hole and the window). `thumb_partition_underside_deg`: the walls' face toward the bulb is a ramp, for printing bulb down. Both are recorded in [doc 14](14-chamber-experiments.md#run-of-2026-12-07-sheet-fix-print-poses-printable-walls-floor-hole-sizes).
>
> Note, 2026-12-06: the rough-sculpt neck is retired. Of the files this page cites, `tools/register_sculpt.py` and every `*-sculpt-neck-*` trial report and render were deleted, except `P4-bowl-80-sculpt-neck` and `P4-bowl-80-sculpt-neck-pw20`, which remain. Read the other references as history.

Handover of the thumb-wall experiment of 2026-11-28 on the rough-sculpt neck body (`P4-bowl` with the neck overrides of doc 11). Everything here is an option of the shell-edit build, off by default. Nothing has been printed.

**Current handover.** Phases 1 and 2 are complete. The 75 cm³ grip mock-up uses `P4-bowl-sculpt-grip`, also verified at 70 cm³. [Phase 2](#phase-2-the-necks-station-and-the-hands-on-it) records the station trials, the owner’s choice, the thumb offsets and the remaining warnings. Sections 9 and 10 describe its parent `P4-bowl-sculpt` before these changes. The next physical check is [Phase 3](#phase-3-grip-mock-up).

## 1. What the owner asked for

1. Thinner wall on the thumb face so the thumb holes come out smaller: the as-built body has 6 mm there and thumb holes of 11.83 and 13.76 mm, the right one above the 12 mm pad limit.
2. The thinning made on the **inside**, with the outside left smooth.
3. The extra air of the pockets balanced inside the chamber, not by shrinking the whole chamber.
4. That balance made with the **partial partitions of US 7,799,980 B1** and the internal walls of the Spencer clay halves ([patent study](../Analizes_ocarinas/Patent_US7799980/US7799980_partitions.md), [Spencer report section 7](../Analizes_ocarinas/Spencer_OoT_12h/Spencer_OoT_12h.md)). The walls should be smooth and merge with the chamber the way the clay does, where two pockets meet at a rounded ridge.
5. The pockets only as large as each hole needs, and the wall bases a little thicker.

## 2. What was tried, and why it was left

| Step | What it did | Result | Why it was left |
|---|---|---|---|
| Whole thumb face thinner | the back wall at 4, 3, 2, 1.6 mm everywhere | holes as the table asked | the round bowl around the window flattens from 4 mm down; at 2 and 1.6 mm the thin skin cuts the labium ramp (17.6° and 12.5° instead of 20°) |
| Thin patches on the outside | a dish round each thumb hole | voicing intact | the owner wanted the thinning on the inside |
| Inside pockets, loft scale balances | the chamber pushed out round each thumb hole; the loft's scale gives the air back | outside smooth, V0 kept | the whole loft shrinks: deck walls 3.0 to 3.7 mm, front holes up to 0.3 mm larger, internal length 2.2 mm shorter |
| Inside pockets, even balance walls | the loft held at the shell's scale; the air taken back by thickening the inside wall evenly away from every hole and the window | front holes identical at every patch wall | a lumpy inside (each hole in a clear zone); the owner pointed to the patent's walls instead |
| **Inside pockets, partition walls** | two walls between the thumb pockets and the window pocket take the air back | front holes identical, voicing identical, cavity mode passes | **current** |

The first four are kept as options (`thumb_patch_balance`, and plain `thumb_patch_wall_mm` for the loft scale) but their builds are not committed: they were made with earlier pocket sizes or with code that is gone, so their reports would not reproduce.

## 3. The options and how to build

Preset keys (see [variants.toml](../ocarina_addon/presets/variants.toml)); all need the shell-edit build (the uneven wall turns it on):

| Key | Meaning |
|---|---|
| `thumb_patch_wall_mm` | the wall left over each thumb hole by the inside pocket (at least 1.32 mm) |
| `thumb_patch_radius_mm` | the pocket's flat radius from the hole's centre; default: the hole's radius + 1.5 mm, then a 4 mm fade |
| `thumb_partitions = 1` | partition walls take the pockets' air back (the loft keeps the shell's scale) |
| `thumb_partition_mm`, `thumb_partition_base_mm`, `thumb_partition_fillet_mm` | crest at the top (3 mm), crest at the floor (5 mm), largest flank radius (10 mm) |
| `thumb_patch_balance = 1` | even balance walls instead (ignored with partitions) |

The two candidates:

```bash
blender -b --factory-startup --python tools/geometry_check_variant.py -- P4-bowl 80 sculpt-neck-pw20 windway_length_mm=50 neck_side_wall_mm=2.5 neck_base_width_mm=38 neck_width_exponent=1.5 neck_cover_mm=3.3 neck_floor_mm=3.3 neck_base_depth_mm=26 neck_depth_exponent=1.5 neck_tilt_deg=0 thumb_patch_wall_mm=2 thumb_partitions=1 --renders
```

The 1.6 mm body is the same line with `sculpt-neck-pw16` and `thumb_patch_wall_mm=1.6`. A build takes about three minutes.

## 4. How the geometry works

- **Pockets** ([body.py](../ocarina_addon/body.py) `refine_near_thumbs`, `thumb_pockets`): the loft's triangles round each thumb hole are split in four twice, then the loft is pushed out along its normals until the patch wall is left to the outside skin, fading back to the loft over 4 mm. Each thumb hole's centre is moved onto the pocket floor, so the hole is sized for the patch wall and cut from there. The outside skin is not touched.
- **Walls** ([partitions.py](../ocarina_addon/partitions.py)): one wall per thumb hole, its crest midway between the hole's rim and the labium's 10 mm keep-out. The chamber is sliced across the wall's band. Each wall is a field built from the signed distance to the section outline:
  - a round crest, 3 mm at the top and 5 mm at the floor;
  - concave flanks, radius 0.65 × the wall's height, into the floor and up the side walls;
  - the top edge rising into the side walls on the same radius;
  - two bowls blended into the crest: one rising from the thumb hole's rim, one from the edge of the keep-out.

  The surface is drawn with marching tetrahedra on a 0.3 mm grid and cut from the chamber air. A note on the first attempts: column heightfields left slivers at the side walls, and surface nets left non-manifold edges.

  Note, 2026-12-06: the wall's field was rewritten as a distance in millimetres: a tapered slab with a round top, joined to the chamber by a quarter-round of the flank radius. The first field measured along the body only, so it still drew 0.3 mm teeth where the wall tops rise into the side walls: on the cone-neck prefab 3 to 4 % of the walls' edges folded by more than 15°, against 0.15 % now. The flanks now land on the chamber at about 10° instead of 21°. The special grid alignment the stock wall needed is gone. A Blender test guards the smoothness (`sharp_share` in `tests/blender/test_shell_edit.py`). Still there: about 6 % of the walls' triangles are slivers (the mesher's, not visible), and a faint line where each thumb bowl meets the crest's face.

  Note, 2026-12-06: `partitions.py` also cuts a lengthwise sheet (`cut_sheet`, preset key `chamber_sheet_mm`), a trial after the ECAN3 Eclipse. It is a different wall with its own record: [doc 14, sheet trial](14-chamber-experiments.md#sheet-trial-on-the-prefab).
- **Volume** ([body.py](../ocarina_addon/body.py) `solve_cavity`):
  - The loft is held at the base's scale, the loft the shell was made on, so every deck wall stays the designed 3 mm.
  - The kernel's chamber target rises because the thin thumb bores hold less air.
  - The pockets add air; the walls' height (one share of the chamber's height for both) is solved so the chamber holds the target. The capped air stays V0.
  - The walls take back less than the pockets add (section 5). The difference, 0.91 cm³ on the 2 mm body, is the air the smaller thumb bores no longer hold.

## 5. Results

Holes are the print set (k 0.8); the nominal set (k 1.0) is larger and does not meet the pad limit (section 8, decision 1). The other nine front holes are identical in every row: the deck walls are 3.00–3.02 mm, as on the balanced reference. The left pinky hole grows by up to 0.07 mm; the reason has not been traced.

| Thumb patch | L / R thumb hole | L pinky | Pocket air | Walls take back | Wall tops L / R (share of section) | Cavity mode |
|---|---|---|---|---|---|---|
| 6 mm (as built, no pockets) | 11.83 / 13.76 (right thumb over the pad limit) | 8.01 | – | – | – | 1.36 × F6 |
| 4.0 mm | 10.79 / 12.75 (right thumb over the 12 mm pad limit) | 8.03 | 1.16 cm³ | 0.78 cm³ | 4.5 / 4.9 mm (11 %) | 1.34 × F6 |
| 3.0 mm | 10.16 / 12.13 (right thumb over the 12 mm pad limit) | 8.06 | 1.79 cm³ | 1.11 cm³ | 5.5 / 5.8 mm (14–15 %) | 1.32 × F6 |
| **2.0 mm** | **9.45 / 11.41** | 8.08 | 2.43 cm³ | 1.52 cm³ | 6.4 / 6.9 mm (18–19 %) | 1.30 × F6 |
| 1.6 mm | 9.12 / 11.08 | 8.08 | 2.70 cm³ | 1.70 cm³ | 6.8 / 7.3 mm (19–20 %) | 1.30 × F6 |

Two checks pass with little room. Both get worse as the patch wall gets thinner:

| Check | 6 mm (as built) | 2.0 mm | 1.6 mm | Limit |
|---|---|---|---|---|
| Cavity mode, 1.5 mm grid (the check's grid) | 1.36 × F6 | 1.305 | 1.300 | pass at 1.30 or more |
| Cavity mode, 2 mm grid | 1.356 | 1.300 | 1.283 | the same |
| Capped air measured on the STL, against V0 | −0.17 % | −0.29 % | −0.33 % | ±0.5 % |

The cavity-mode pass depends on the grid: the 1.6 mm body falls to "needs FEM" on the 2 mm grid. The capped-air shortfall is the cap box of open point 5, which already uses more than half the tolerance on both candidates.

On the 2 mm and 1.6 mm bodies:

- All checks pass, including the cavity mode, the print-size limit (right thumb under 12 mm), topology (genus 13, no self-intersections), the voicing, the inside keep-out (walls 11.8–12.6 mm from the labium) and the capped air. The thinnest plastic is 1.65 mm (2 mm body) and 1.60 mm (1.6 mm body). The as-built body already has 1.67 mm, so on the 2 mm body that spot is not the thumb patch; where it is has not been located.
- **Back-face audit** (scripts in that session's scratchpad, not in the repository, so it cannot be rerun as it stands; section 8, decision 5):
  - Rays at 6,287 points of the thumb-face skin all land on the designed skin; one ray grazes the far side wall, where the surface is 0.0 mm off.
  - The round bowl is the as-built body's, except at the thumb holes' edges (the holes are smaller).
  - The back wall is never thinner than the patch wall.
- Two defects were found by that audit and fixed: stair-stepped pocket rims (the loft's 1.4 mm triangles, now refined to about 0.35 mm), and a comb of teeth where the wall tops meet the side wall (a step in the wall's field, now continuous). Note, 2026-12-06: the teeth were smaller, not gone; section 4 has the fix.

Pictures: `addon_renders/P4-bowl-80-sculpt-neck-pw20/` and `-pw16/`. Each has the usual views, the two new cut-aways (`cut_thumb_half.png`, `cut_deck_half.png`: the body sliced through the chamber's middle and seen from inside) and `section_thumbs.png`, which crosses both walls.

## 6. Open points

1. **The kernel cannot see a wall.** The lumped model sizes the holes as if the chamber were one volume. The patent study's voxel model expects a partition to take 10–15 % of the effect of the thumb hole behind it. So D6, E6 and F6 may come out flat until a print says how much. This is also where the patent's claim (steadier high notes) has to be heard.
2. **Cavity mode at the margin.** The closed-hole mode is 1.30 × F6 on both candidates, exactly at the pass line. Taller walls lower it: with the first, larger pockets the walls stood higher and fell to 1.22–1.27, which is "needs FEM". The 1.3 margin itself is a guess; Stage 2 spectra are the real test.
3. **No room for wide flanks on the left.** The left wall has about 9.7 mm between the left thumb hole's rim and the labium's keep-out (25 mm from window to thumb, against about 36 mm on the Spencer instrument). Its flanks are steep right at the hole and the window; the wide sweeps only fit across the rest of the width.
4. **Calibration.** The patch keys are part of the voicing context (`presets.SHELL_KEYS`): the left pocket and wall sit under the round bowl's field, which reads the chamber. The partition keys are not in that list; by the code they fall into the layout part of the identity (every key not excluded), which no test covers. No eta_w is known for this body; a print is needed.
5. **The capped-air check's cap box** (`body.cap_boxes`, box k1) counts air under the left thumb hole as window throat. It costs 0.15 cm³ on the as-built body. It made the loft-scale and balance-wall builds fail at 2 and 1.6 mm (built air on V0, STL measure short by exactly the air inside the box). The partition bodies pass, but the box is still too generous and should be fixed before thin patches are used without walls.
6. **A faint rough patch** where the right wall's round top meets the overhanging far side wall: the 0.3 mm grid at a tight inside corner. Not visible outside.
7. **Not run:** the full Blender suite (about six minutes). The four `TestThumbPatch` tests pass. The plain-Python suite has two import errors where `numpy` is missing for that Python; the clean tree has the same two.
8. **Printability inside the chamber** (the wall crests, any overhang of the wall tops) has not been looked at. This blocks the print (section 8, decision 4).
9. **Short chimneys.** The thumb holes are 9.45 and 11.41 mm wide through 2 mm of wall. The `shell_hole_walls` check warns that no print has measured a wall more than 1 mm from the 4 mm rule, so the kernel's hole sizes there are untested, apart from the walls of point 1.

## 7. What a print test should measure

- Bodies: `pw20`, with the as-built `P4-bowl-80-sculpt-neck` as the control (same voicing, same outside, 6 mm thumb face, no pockets or walls).
- With the thumb holes opening (D6, E6, F6): pitch against the kernel's prediction, the pressure range over which each note holds, and the spectrum. The model expects these notes a little flat on `pw20` (open point 1).
- The lower notes and the window: unchanged by design; any change there would mean the walls or pockets do more than the model says.
- The thumb pads on the smaller holes (9.45 and 11.41 mm) and on the unchanged outside.

## 8. Decisions still open

Found by a review of this document against the committed reports (2026-11-28). None is made yet; each is the owner's.

1. **Which hole set the pad limit is judged on.** The right thumb hole is under 12 mm only at the print diameters (k 0.8). At the nominal diameters (k 1.0) it is 13.36 mm on `pw20` and 13.09 mm on `pw16` (`hole_limits[nominal]`, an expected failure in both reports). The print set is the deliberately small first-print size, made to be reamed up; the kernel's own prior for k_hole is 1.0 (doc 04, decision D8: ECAN3 fit 0.90–1.05). So nominal is the size the model expects after tuning, and by that expectation the first request of section 1 is not met by either candidate. No patch wall reaches it: the thinnest allowed (1.32 mm) is still near 13 mm at nominal. To decide: whether the print set is the goal, and what follows if the print shows k above 0.8 (a thinner patch, a moved hole, or a larger pad limit).
2. **Whether to print a third body.** `pw20` differs from the control in three ways at once: pockets, partition walls and 2 mm chimneys. If D6, E6 and F6 come out flat, the print cannot say whether the walls (open point 1) or the short chimneys (open point 9) did it. A body with pockets and no walls would separate them, but at 2 mm it fails the capped-air check until the cap box is fixed (open point 5). The other choice is to accept the confound and say so in the test report.
3. **What result passes.** Section 7 says what to measure, not how flat is too flat, nor what follows: a correction in the kernel, lower walls, or `pw16`.
4. **Print orientation and supports** for the wall crests inside the chamber (open point 8). To settle before the print, not after.
5. **The audit scripts and the left-over builds.** The back-face audit's scripts are in a session scratchpad that may be gone: move them to `tools/`, or mark the audit as done once. The builds of the abandoned steps (`-bp`, `-bw`, `-ip`, `-tp` under `addon_checks/` and `addon_renders/`) are untracked in the working tree: delete them or ignore them.

## 9. The proportional variant `P4-bowl-sculpt` (2026-11-28)

The owner asked for relative proportions instead of hard spacing, a neck that keeps its proportions, the 80 cm³ body as the starting point ("the more extensively tested visually"), a largest volume of 75 cm³ for now, and the subholes nearer their parents. This is an option; no other preset changed.

- **The variant** ([variants.toml](../ocarina_addon/presets/variants.toml)): P4-bowl with the sculpt neck, the 2 mm thumb pockets and the partition walls, until now built from command-line overrides. It is in the panel's preset list. Build: `blender -b --factory-startup --python tools/geometry_check.py -- body P4-bowl-sculpt 75 --renders`.
- **`proportional_ref_cm3 = 80`** (`presets.at_volume`): the variant's lengths are those of the 80 cm³ body. At another volume the hand template, the thumb offset, the layout centre, the subhole slides and the neck (pipe length, base width and depth, walls) are multiplied by (V0 / 80)^(1/3), the chamber's own scale: 0.979 at 75 cm³, 0.957 at 70 cm³.
- **`v0_max_cm3 = 75`**: a larger volume is refused with a message. The 80 cm³ reference itself is therefore not built from this variant.
- **What stays in millimetres:** the shell's walls, the thumb patch wall, the window, the pipe's section and the round bowl (the kernel's), the hole diameters, the 3.4 mm edge gap.
- **Subholes:** the left one is 9.0 mm from L_ring at the reference (P4: 10), 8.8 mm at 75 cm³; 8.6 mm is the least that keeps the 3.4 mm edge gap at the k 1.0 diameters there. The right one cannot come nearer: see the next point.
- **Inward tubes:** at 75 cm³ and below the right middle hole needs an inward tube on the 3 mm deck, next to the right subhole's. The layout now keeps 2 mm between two tubes by lengthening the subhole's slide (to 7.9 mm), as it already did for the edge gap. This applies to every preset; no body that passed `inward_tubes` moves.

Built with this code:

| | 80 cm³ (`P4-bowl-80-sculpt-neck-pw20`, the reference) | `P4-bowl-sculpt-75` | `P4-bowl-sculpt-70` |
|---|---|---|---|
| Hard checks | all pass | all pass | all pass |
| Chamber length | 132.1 mm | 129.3 mm | 126.4 mm |
| Pipe length | 50.0 mm | 48.9 mm | 47.8 mm |
| Finger pitch, left hand | 17.1 / 17.7 / 16.2 mm | 16.8 / 17.3 / 15.9 mm | 16.4 / 16.9 / 15.5 mm |
| Finger pitch, right hand | 17.1 / 18.0 / 16.8 mm | 16.8 / 17.6 / 16.5 mm | 16.4 / 17.2 / 16.1 mm |
| Hand span L / R (at least 50) | 50.1 / 50.3 mm | 49.1 / 49.3 mm | 47.9 / 48.2 mm |
| Rest space, bulb / tail | 14.7 / 12.3 mm | 14.6 / 12.2 mm | 14.5 / 12.1 mm |
| Left / right subhole from its parent | 10.0 / 7.5 mm | 8.8 / 7.9 mm | 8.6 / 7.8 mm |
| Thumb holes at k 1.0, L / R | 10.99 / 13.36 mm | 10.40 / 12.63 mm | 9.80 / 11.89 mm |
| Cavity mode | 1.30 × F6 | 1.33 | 1.37 |
| Soft warnings | 3 | 4 | 6 |

Open:

1. **The hand spacing is proportional, not fixed.** The hands keep their place on the body at every volume (the rest space holds), but the spacing itself is smaller than the 16.5 mm pitch and 50 mm span limits on every body the variant builds. This goes against the decision of 2026-11-15 (docs/05, docs/06 section 3.5: a short deck overlaps the hands and keeps the finger pitch). The measured references keep the spacing nearly constant in millimetres on longer bodies (spans 51–57 mm on bodies of 139–170 mm), and ours was already the smallest of them at 80 cm³.
2. **The right thumb hole at 75 cm³ is 12.63 mm at k 1.0**, over the 12 mm pad limit (section 8, decision 1). It needs k of about 0.93 or lower.
3. **65 cm³ did not build** with the first version of this variant or with the millimetre template: a hole Boolean fails (right thumb, right pinky). Not traced, and not tried again with the 80 cm³ reference.
4. **The stage and headless commands** read a preset's rule values and calibration context unscaled (`presets.at_volume`'s note). No stage uses the variant.
5. **The Blender suite** (92 tests) passed before the reference moved from 75 to 80 cm³ and the subhole moved; only the variant's values changed after it.

### 9.1 Hands placed after the Spencer OoT (2026-11-28, later the same day)

The table of section 9 is from before this change. The owner asked for the Spencer's hand placement and rotation as the reference, first as a test, then in the variant.

- **The overlay:** [14_hand_overlay.svg](../Analizes_ocarinas/Spencer_OoT_12h/images/14_hand_overlay.svg), made by `hand_overlay.py` beside it. The Spencer's holes (photo 03) are scaled to our body length (x 0.834) and both are measured from the longest chord of the plan outline. Its rows sit about 10 mm either side of that axis (ours: about 3 mm), its left hand line is tilted 20.8° (ours 15.5°) and its left hand is about 3.5 mm nearer the middle. Its distances across the body are apparent: the body is rolled in the photo.
- **New layout options** (off by default): `hand_shift_mm`, `hand_turn_deg` (a hand moved or turned as a whole; its thumb hole follows along the body only) and `side_limit` (the sideways limit, 0.35 elsewhere).
- **In the variant:** `hand_turn_deg = { L = 3.4, R = -0.7 }`, `hand_shift_mm = { L = [3.3, 2.6], R = [-1.1, -3.7] }`, `side_limit = 0.6`. Both hands reach that limit, so the rows are as far apart as the deck allows; every hole is within 1.3 to 4.8 mm of the scaled Spencer position.
- **The left thumb hole stays where it was** (`thumb_offsets_mm` -7.3 = the owner's -4 less the hand's 3.3). Following the hand put it 15.6 mm from the window and the capped-air check failed at -0.53 % (the cap box of open point 5). Held back it is 18.6 mm away and the check passes at -0.34 %.
- **`ergo_rest_space` measure fixed** (`checks_geo._reach`): with the thumb hole right under the left pinky hole the section passed through both and the land read as zero.

| | `P4-bowl-sculpt-75` | `P4-bowl-sculpt-70` |
|---|---|---|
| Hard checks | all pass | all pass |
| Finger pitch, left | 16.8 / 17.3 / 17.0 mm | 16.4 / 16.9 / 16.7 mm |
| Finger pitch, right | 16.7 / 17.5 / 17.6 mm | 16.4 / 17.1 / 17.2 mm |
| Hand span L / R (at least 50) | 49.3 / 49.8 mm | 48.2 / 48.7 mm |
| Rows apart across (18 to 28) | 27.1 mm | 26.5 mm |
| Rest space, bulb / tail | 18.3 / 16.2 mm | 18.1 / 16.0 mm |
| L thumb from L pinky (+4 to +10) | +1.3 mm | +1.2 mm |
| Capped air | -0.34 % | -0.36 % |
| Soft warnings | 3 | 4 |

Open: the left thumb is now 1.3 mm from the left pinky along the hand (the check asks for 4 to 10); the index holes lean 39° and 43° toward the hand (limit 45°); the Blender and plain suites pass with this code.

## 10. Handover: what is pending

### 10.1 The sculpt steps of doc 11, and where each stands

| Step of [doc 11](11-rough-sculpt-integration.md) | State |
|---|---|
| 1. Register the sculpt (fit the thumb and aperture centres to the pocket rims, residual under 1 mm) | **Complete.** Fitted rim centres and baseline coordinates are recorded in doc 11. |
| 2. Shape the neck | **Done** at 80 cm³; now scaled with the volume (section 9). Not rechecked: see 10.3. |
| Neck station and thumbs ([prompts/sculpt-offset-iterations.md](../prompts/sculpt-offset-iterations.md)) | **Two rounds logged, no decision.** The log's reading favours `off26-s75-lt43m6` (`port_u` 0.26, layout centre 22.97, L thumb [-4.3, -6]). The variant still has `port_u` 0.35. |
| Neck lean along the body | **No control exists.** +4° against the sculpt's +8.6°. Needs the pipe turned: a new control and a new voicing. |
| 3. **The scoop around the window: the voicing step** ([prompts/sculpt-scoop-iterations.md](../prompts/sculpt-scoop-iterations.md)) | **Not started; its log is empty.** It waits for the neck station. Every `bowl_*` value is in the voicing hash, so it makes a new voicing with no η_w. |
| 4. Move the thumb holes | Superseded by the offset prompt above. |
| 5. Integrate and verify (four comparable builds, the panel's preview / validate / export / edited-shell finish, a fresh specimen folder, all four test suites) | **Not done.** |

**The voicing step, as it has to be run now.** The scoop prompt was written for the 80 cm³ body with the template's hands. Three things changed under it today, so before running it:

1. **Decide the neck station first** (the 75 % or the 50 % share of the offset log, or keep 0.35). Today's hand placement after the Spencer moved the left hand 3.3 mm toward the tail and held the left thumb back; the offset log's builds do not have that. The station decision has to be rebuilt on `P4-bowl-sculpt`, not read from the log.
2. **Its start build is `P4-bowl-sculpt` at 75 cm³**, not the 80 cm³ command the prompt expects. Its rule "the window must read back 8.89 × 9.05 mm" becomes 8.89 × 8.48 mm, the 75 cm³ window. Its trial numbers (`bowl_half_length_mm` 8.1, `bowl_centre_xw_mm` 7.1, `bowl_half_width_mm` 12.8, depth 2.3 mm) were sized against the 80 cm³ section and need the same 0.979.
3. **The bowl is not proportional.** `bowl_*` are not in `presets.PROPORTIONAL_KEYS`: the scoop keeps its millimetres while the neck and hands shrink. Decide whether it should scale; if so, add the keys before the scoop is tuned, because that changes the hash at every volume but the reference.

The prompt's own limits still hold: the plate under the windway's exit corners no thinner than the start build's, `bowl_local_plastic` with no wide thin-plate probe, both thumb rims uncut and 10 mm from the window. The left thumb is the one at risk: it is 18.6 mm from the window now, and capped air has 0.16 % to spare.

### 10.2 Technical checks pending

1. **Capped-air cap box** (open point 5): **fixed in phase 0** (section 11). The STL measure is +0.012 % on `P4-bowl-sculpt-75`.
2. **Right thumb hole at k 1.0:** 12.63 mm at 75 cm³, over the 12 mm pad limit (section 8, decision 1). Still the owner's decision; an oval hole or a measured k decides it.
3. **65 cm³ builds** since phase 0: a fold of the plain skin had sized the right thumb hole for 2.89 mm of wall instead of 2.0 (section 11, phase 0 result).
4. **The index holes lean 39° and 43°** toward the hand on the flanks (limit 45°). No margin for a further move across.
5. **Left thumb 1.3 mm from the left pinky along the hand** (the check asks 4 to 10). A soft warning that today's two choices (hand toward the tail, thumb held) created.
6. **Cavity mode:** 1.34 × F6 at 75 cm³ on the 1.5 mm grid, 1.33 on the 2 mm grid. A desk check with closed holes; no FEM.
7. **The kernel cannot see the partition walls** (open point 1) nor measure 2 mm chimneys (open point 9). Only a print answers both.
8. **Printability inside the chamber** (open point 8): orientation and supports for the wall crests. Not looked at; it blocks a print.
9. **Not exercised:** the variant in the panel (preview, validate, export), the edited-shell finish with a proportional preset, a calibrated build of it. The stage and headless commands read the preset unscaled (section 9, open 4).
10. **The panel:** its default is still P4-bowl at 80 cm³, and the neck width and depth fields mean "at the reference volume" for this variant without saying so.
11. **Tests:** plain 151, kernel 166 and Blender 92 pass with this code. The installed-extension suite passes too (4 tests).
12. **The back-face audit** of section 5 was made on the 80 cm³ bodies. It has not been repeated on `P4-bowl-sculpt-75`; the scripts are in `tools/thumb_audit/` with the old body's paths in them.
13. **Housekeeping:** section 9 is committed (56eda4c9); sections 10 and 11 and the phase 0 work are not. Untracked in the tree: the abandoned steps' builds (`-bp`, `-bw`, `-ip`, `-tp`), the 70 and 75 cm³ millimetre-template bodies, and the test body `P4-bowl-sculpt-75-spencer-hands`.

### 10.3 Visual checks pending

Looked at on `P4-bowl-sculpt-75` (2026-11-28): the outside views and the sheet of sections. Nothing looked wrong, with one thing to look at closer: **the right index hole sits at the edge of the deck beside the neck's root.**

Not looked at, on either body:

1. **The neck against the sculpt, end on** (`tools/neck_view_metrics.py` and the comparison picture of doc 11). The neck is now 0.979 of the kept build and the body 2 % smaller; the shares should hold, but nobody has measured them.
2. **The thumb face against the sculpt's grid** (`addon_renders/rough-sculpt-reference/`): the scoop prompt's step 1, "look first".
3. **Inside:** `cut_thumb_half.png`, `cut_deck_half.png` and `section_thumbs.png` with the new hands. The partition walls sit between each thumb hole and the labium's keep-out; the right thumb followed its hand 1.1 mm.
4. **The window and the pipe:** `voicing.png`, `section_window_across.png`, `section_window_plan.png`, `section_windway.png`. The window is narrower at 75 cm³ (8.48 mm) inside the same bowl.
5. **The flank holes:** `section_row_left.png`, `section_row_right.png` and the hole sections, for the index holes' lean and the two neighbouring inward tubes on the right hand.
6. **The 70 cm³ body:** only its outside views were sent, not looked at.
7. **The faint rough patch** at the right wall's top (open point 6), on the new bodies.
8. **A grip mock-up.** Every hand number here is a desk number; the hand span is under its limit on both bodies.

## 11. Phased plan

Built from the findings of sections 5 to 10. Each phase names what it rests on, what it does, when it is done, and what the owner has to decide. A phase does not start before the one it depends on is closed, because each later phase moves the thing the earlier one measures. The order is a recommendation; the decisions are the owner's.

| Phase | What | Depends on | Ends with |
|---|---|---|---|
| 0 | Make the measurements trustworthy | – | a capped-air check that does not charge the left thumb hole |
| 1 | Register the sculpt | – | fitted centres, residual under 1 mm |
| 2 | Decide the neck's station and the hands on it | 0, 1 | one layout, built at 75 and 70 cm³ |
| 3 | Grip mock-up | 2 | the layout frozen, or sent back to phase 2 |
| 4 | The scoop around the window (the voicing step) | 2, better 3 | a new voicing hash, recorded |
| 5 | Integrate and verify | 4 | a reviewed variant, ready to slice |
| 6 | Print test | 5 | measured k, pitch, pressure range |
| 7 | Act on the measurements | 6 | the kernel corrected, the thumb hole and the volume decided |

Phases 0 and 1 do not depend on each other and can run side by side.

### Phase 0: make the measurements trustworthy

**Why first.** Three findings of today were caused by a check, not by the body: the capped-air cap box (open point 5), the rest space reading zero (fixed), and the two tubes the layout did not see (fixed). The cap box is the one left, and phases 2 and 4 both push the left thumb hole and the scoop toward it.

1. Fix `body.cap_boxes` (box k1) so that air under the left thumb hole is not counted as window throat. Evidence: `tools/thumb_audit/capbox_probe.py`; the shortfall is 0.15 cm³ on the as-built body and grows as the thumb nears the window (−0.15 % at 27 mm from the aperture, −0.34 % at 24, −0.55 % at 20).
2. Rebuild `P4-bowl-sculpt-75` and read `volume_capped_air` again. Expect the STL measure to come up toward the air mesh's +0.01 %.
3. Trace the 65 cm³ failure (a hole Boolean, section 9 open 3), or record 70 cm³ as the smallest volume of the variant with a `v0_min_cm3` that refuses below it.
4. Say "at the reference volume" on the panel's neck width and depth fields.

**Done when:** capped air on `P4-bowl-sculpt-75` is within 0.2 % with the thumb where it is, the Blender suite passes, and 65 cm³ either builds or is refused with a message.

**Owner decides:** nothing.

**Result (2026-11-28, closed):**

1. **Cap box** (`body.measure_capped_air_cm3`): k1 stays a box, but the air inside it that the voicing did not cut (the window and the windway) is counted again. Inside k1 the measure is now "envelope minus plastic, window, windway and k2", which is what the air mesh holds there. The STL measure and the air mesh now agree to 0.002 %:

   | | STL measure before | after | air mesh |
   |---|---|---|---|
   | `P4-bowl-sculpt-75` | 74.744 cm³ (−0.34 %) | 75.009 cm³ (+0.012 %) | 75.008 cm³ (+0.010 %) |
   | `P4-bowl-sculpt-70` | 69.748 cm³ (−0.36 %) | 70.009 cm³ (+0.013 %) | 70.007 cm³ (+0.011 %) |
   | `P4-bowl-sculpt-65` | did not build | 65.008 cm³ (+0.013 %) | 65.007 cm³ (+0.011 %) |

   The left thumb is no longer charged, so phase 2 can let it follow its hand. The bodies of the abandoned steps that failed capped air (`-bp`, `-ip`, `-off26-*`, down to −0.81 %) were reported with the old measure.
2. **65 cm³ builds.** The cause was not the hole Boolean. The plain skin (the chamber moved out 4 mm along its vertex normals, the surface an edited shell is measured against) folds over the right thumb pocket at 65 cm³: 2,592 self-intersections, and on one side of the hole the rays met the fold's two sheets 0.3 to 2.3 mm from the pocket floor before the skin at about 3.8 mm. `shell_over_holes` took the first hit, read the wall as 2.89 mm instead of 2.0, and **sized the hole for that wall**. The Boolean check caught it because the cut removed only the plastic that was there (166 mm³ against 238). It now takes the last skin crossing up to `wall` beyond the edited shell. A ray with no fold has one crossing there, so the 75 and 70 cm³ hole numbers are unchanged to the last digit. `P4-bowl-sculpt-65` passes every hard check, with 4 soft warnings: finger pitch, hand span (47.0 / 47.5 mm), `ergo_thumbs`, `shell_hole_walls`. The right pinky's rim touches the neck (`hole_to_voicing`: 0.00 mm of neck plastic beside it; it passes). No `v0_min_cm3` is set.
3. **Panel:** under the neck fields, a proportional preset shows "Neck width and depth: at the reference volume, 80 cm³"; the fields' tooltips say the same.
4. **Tests:** two added to the Blender suite. `TestShellOverHolesFold` builds a groove whose skin folds and checks the wall reads 4.0 mm (the old rule reads 5.99). `TestShellEditSculpt` now asks the STL measure and the air mesh to agree within 0.05 % (the committed plain P4 body at 80 cm³ shows −0.13 %; whether the sculpted test bodies failed this before the fix was not run). Plain 151, kernel 166 and extension 4 pass. The plain suite needs Blender's Python (`/Applications/Blender.app/Contents/Resources/5.2/python/bin/python3.13`): no other Python on this machine has numpy.

### Phase 1: register the sculpt

**Why.** Every sculpt number used so far for the thumbs and the aperture is a pick by eye, ±2.7 mm after scaling (doc 11, step 1). Phase 2 compares built thumb centres with them to within 1.5 mm.

1. Record the sculpt STL's path and checksum beside the reference TOML.
2. Fit each thumb centre and the aperture centre to its pocket rim; replace the picks; record the residuals.
3. Read the baseline's centres from the build record, not from a render.
4. Regenerate the table "Measured differences" of doc 11.

**Done when:** residuals are under 1 mm and the table is regenerated from the TOML.

**Owner decides:** nothing.

**Result.** The SHA-256, 180-ray circle fits, projection and baseline coordinates are in [geometry-reference.toml](../addon_renders/rough-sculpt-reference/geometry-reference.toml). The aperture, left thumb and right thumb have RMS residuals of 0.116, 0.177 and 0.192 mm. The largest residual after scaling is 0.44 mm. [Doc 11](11-rough-sculpt-integration.md#measured-differences) gives the regenerated comparison and reproduction command.

### Phase 2: the neck's station and the hands on it

**Why now.** The scoop (phase 4) is sized against the body's section at the neck and has to clear both thumb holes, so the neck and the hands must stand still first. The offset log (`prompts/sculpt-offset-iterations.md`) favoured `port_u` 0.26 with the hands following 75 %, but it was made on the 80 cm³ body with the template's hands, before the Spencer placement.

1. Build `P4-bowl-sculpt` at 75 cm³ with `port_u` 0.35 (now), 0.31 and 0.26, the hands following 100 % and 75 %. Keep the Spencer shift and turn; they are relative to the layout centre and move with it.
2. On each: the land past both pinky holes, the left pinky's lean, the hand span, `ergo_thumbs`, the left thumb's distance to the window and its uncut rim, capped air.
3. Place the left thumb again. Today it was held back (−7.3) only because of the cap box; with phase 0 done, let it follow its hand until `ergo_thumbs` passes (4 to 10 mm from the left pinky) and it keeps 10 mm to the window.
4. Recheck the neck with `tools/neck_view_metrics.py` against the sculpt's shares (offset +4 %, width 0.40 / 0.52 / 0.64, depth 0.28 / 0.36 / 0.43). The neck is scaled now and has not been measured since.
5. Look at the right index hole beside the neck's root, and at the index holes' lean (39° and 43° of 45°). If a station move pushes either over, lower `side_limit` from 0.6 before anything else.
6. Rebuild the chosen layout at 70 cm³.

**Done when:** one layout has no unexpected failure at 75 and 70 cm³, with its soft warnings listed and compared with today's three. `hole_limits[nominal]` stays an expected failure at 75 cm³ (the right thumb hole at k 1.0) through the grip mock-up; phase 7 settles it (section 8, decision 1).

**Owner decides:**

- the station: 0.35, or toward the bulb as on the sculpt (0.26 costs land at the bulb end);
- the lean of the neck along the body: leave it at about +4°, or ask for a new control (it turns the pipe, so it is a new voicing and belongs before phase 4);
- whether the proportional layout stays below 75 cm³, against the decision of 2026-11-15 to keep the finger pitch (section 9, open 1).

**Station trials at 75 cm³.** The owner selected `port_u = 0.31` and prioritized grip and window clearance over the left thumb's sculpt coordinate. The Spencer hand shifts, turns and proportional spacing carry through. At 0.35 the two follow percentages coincide because the neck has not moved. At 0.31 and 0.26 the 75 % cases use template centres of 21.32 and 22.97 mm at the 80 cm³ reference, respectively, versus 20 mm for full follow.

| Port / hand follow | Pinky land, bulb / tail (mm) | Left pinky lean (°) | Span L / R (mm) | Thumb along hand L / R (mm) | Left rim to window / intact sealing land (mm) | Index lean L / R (°) | Capped air vs target |
|---|---:|---:|---:|---:|---:|---:|---:|
| [0.35 / both](../addon_checks/P4-bowl-sculpt-75-phase2-35-f100.md) | 18.3 / 16.2 | 9.3 | 49.3 / 49.8 | +4.41 / −5.41 | 15.56 / 3.0 | 38.5 / 42.7 | +0.013 % |
| [0.31 / 100 %](../addon_checks/P4-bowl-sculpt-75-phase2-31-f100.md) | 12.8 / 20.7 | 15.8 | 49.3 / 50.0 | +4.15 / −5.51 | 15.54 / 3.0 | 36.9 / 40.0 | +0.013 % |
| [0.31 / 75 %](../addon_checks/P4-bowl-sculpt-75-phase2-31-f75-grip.md) | 14.0 / 19.8 | 13.9 | 49.3 / 50.0 | +4.40 / −7.91 | 18.57 / 3.0 | 37.2 / 40.5 | +0.013 % |
| [0.26 / 100 %](../addon_checks/P4-bowl-sculpt-75-phase2-26-f100.md) | 7.7 / 24.4 | 27.5 | 49.0 / 50.2 | +3.47 / −5.64 | 15.89 / 3.0 | 36.0 / 38.2 | +0.015 % |
| [0.26 / 75 %](../addon_checks/P4-bowl-sculpt-75-phase2-26-f75-grip.md) | 10.3 / 22.6 | 20.8 | 49.2 / 50.1 | +4.50 / −7.61 | 25.17 / 3.0 | 36.4 / 39.0 | +0.016 % |

All full-follow trials used the left thumb offset `[-4, 0]` and the inherited right position. At 75 % follow the same offsets left only 4.9 mm (0.31) and 3.3 mm (0.26) for a 6 mm partition base and its margins. Those attempts stopped before STL export. The table gives the completed retries with adjusted thumbs. The partial-follow left thumb missed the fitted target by 12.5 mm and 20.6 mm respectively. At 0.31, full follow supplied 2.8 mm of pinky land above the minimum and kept the left thumb closer to the sculpt. Every completed trial kept both index leans under 45° with `side_limit = 0.6`.

**Selected preset and verification.** `P4-bowl-sculpt-grip` inherits the sculpt neck, proportional spacing, Spencer hand placement, partitions and 2 mm thumb pockets. Both hands follow the station move in full. At the reference volume its left thumb offset is `[-4.2, +1.2]` mm and its right offset is `[-1.55, −0.45]` mm. The left adjustment provides partition clearance at 70 cm³ while satisfying the grip rule at both sizes. The right adjustment follows the fitted reference. The parent preset remains available for the Phase 5 comparison.

| Final-mesh measurement | [75 cm³](../addon_checks/P4-bowl-sculpt-grip-75.md) | [70 cm³](../addon_checks/P4-bowl-sculpt-grip-70.md) |
|---|---:|---:|
| Pinky land, bulb / tail | 12.8 / 20.7 mm | 12.7 / 20.4 mm |
| Left pinky lean toward bulb | 15.8° | 15.7° |
| Hand span L / R | 49.3 / 50.0 mm | 48.2 / 48.9 mm |
| Left thumb along hand from left pinky (4–10 mm) | +4.35 mm | +4.24 mm |
| Right thumb along hand from right middle (−8 to +3 mm) | −7.13 mm | −6.96 mm |
| Left rim to window / intact sealing land | 16.31 / 3.00 mm | 16.46 / 3.00 mm |
| Index lean toward hand L / R (limit 45°) | 36.9° / 40.0° | 36.9° / 40.0° |
| Capped air from STL / built air mesh | 75.0094 / 75.0079 cm³ | 70.0089 / 70.0071 cm³ |
| Closed-hole cavity mode at 1.5 mm grid | 1.35 × F6 | 1.38 × F6 |

**Thumb comparison.** In the Phase 1 aperture frame, multiply the mesh coordinates by 1.089 and then by `(V0/80)^(1/3)` for the chosen proportional body. At 75 cm³ the built left centre is (−8.54, −22.46) mm against (−2.09, −28.17) mm on the reference. The difference is **8.62 mm**, and at 70 cm³ it is **8.47 mm**. The owner accepted this departure from the 1.5 mm sculpt target to prioritize grip and clearance. The right thumb is within 0.01 mm of the fitted projection at 75 cm³ and 0.11 mm at 70 cm³. These are comparisons of model coordinates; the reference fit residuals are larger than the smaller differences.

**Neck and index review.** `tools/neck_view_metrics.py` measures a station of 0.30 on both STLs for the preset setting 0.31. At 75 / 70 cm³ the measured lean is +1.7° / +1.9°, offset +1 % at both, and mouth distance 1.58 / 1.57 body sections. Width shares at the three sampling stations are 0.37 / 0.44 / 0.53 (75) and 0.36 / 0.43 / 0.52 (70), against 0.40 / 0.52 / 0.64 on the sculpt. Depth shares are 0.26 / 0.30 / 0.36 on both, against 0.28 / 0.36 / 0.43. The neck remains slimmer toward its root. The selected layout retains the existing neck shape and lean control settings. In the [75 cm³ top view](../addon_renders/P4-bowl-sculpt-grip-75/top.png) and [70 cm³ top view](../addon_renders/P4-bowl-sculpt-grip-70/top.png) the right index opening sits on the flank beside the neck root. The whole 3 mm sealing band passed at both sizes and the measured neck intrusion there was below 0.001 mm.

**Outcome.** Both sizes have zero unexpected failures. At 75 cm³ the warnings fall from three to two: hand span and uncalibrated chimney lengths remain. The nominal right thumb is 12.63 mm against the 12 mm limit, the accepted exception through the grip mock-up. At 70 cm³ the warnings fall from four to three: finger pitch, hand span and chimney lengths. The thumb placement check passes on both. Build either body with `blender -b --factory-startup --python tools/geometry_check.py -- body P4-bowl-sculpt-grip 75 --renders`, substituting 70 for the smaller body.

### Phase 3: grip mock-up

**Why here.** Doc 04 (D10) freezes the hole positions after the first print, and every hand number so far is a desk number. The hand span is under its limit on both bodies, the rows are 27 mm apart after a reference photographed rolled, and the index holes sit on the flanks. A mock-up is cheap and needs no acoustics.

1. Print the phase 2 body at 75 cm³ as it is (any orientation, draft quality; the voicing does not have to work).
2. Hold it: reach of both hands, the thumbs on their holes, the pinkies' rest, the index fingers on the flank holes, the subholes under the same fingers.
3. Note what is uncomfortable, in millimetres and direction.

**Done when:** the owner accepts the layout, or names the moves. Moves go back to phase 2, step 1.

**Owner decides:** the layout is frozen.

### Phase 4: the scoop around the window (the voicing step)

**Why after the hands.** Every `bowl_*` value is in the voicing hash. A scoop tuned before the neck and thumbs stand still is tuned twice, and each time is a new voicing with no η_w.

1. **Decide how the scoop follows the volume.** Today it keeps its millimetres (29.06 × 24.00 mm, 2.2 mm deep) while the window narrows from 9.05 mm at 80 cm³ to 8.48 at 75 and 7.94 at 70. Three choices: keep the millimetres; scale with the body (× 0.979 at 75 cm³, × 0.956 at 70); or follow the window (× 0.937 and × 0.877), which needs a new rule, because `presets.at_volume` knows only the body's scale. To scale with the body:
   - `at_volume` scales only the values a preset carries, and the bowl's are the kernel's defaults (`voicing.BOWL_BUILD`). Naming them in `presets.PROPORTIONAL_KEYS` alone changes nothing, and nothing says so. Write the 80 cm³ values into `P4-bowl-sculpt` first, then add the keys.
   - The keys: the outline and the depth (`bowl_half_length_mm`, `bowl_centre_xw_mm`, `bowl_half_width_mm`, `bowl_depth_mm`) and, to keep the look of the section, the rim and the run-out (`bowl_rim_round_mm`, `bowl_rim_out_mm`, `bowl_flow_out_mm`). The rest stay: the least plastic (`bowl_under_mm`, `bowl_roof_mm`) and the heights on the window's wall (`bowl_flow_mm`, `bowl_flow_floor_mm`) are millimetres, as the walls are; the exponents, the cap, the smoothing and the grid are not lengths of the scoop.
   - Read the scoop's size and the hash back at 75 and 70 cm³. The hash changes at every volume but the reference.
2. **The work order is up to date** (`prompts/sculpt-scoop-iterations.md`, revised 2026-11-28): the start build is `P4-bowl-sculpt-grip` at 75 cm³, the window reads back 8.89 × 8.48 mm, and the targets are the shares times 0.979 (25.0 mm across, 2.25 mm deep, 15.9 mm along). Its review of the same day measured both meshes crest to crest and read the cutter's limits: the earlier trial outline (half length 7.9, centre 7.0) is refused by `bowl_cut.py`, the length along the jet is set by the window and its ramp (about 19.5 mm at the least), and depth past the present plastic needs `bowl_under_mm` lowered, which is the owner's call. It also names the normalisation to settle at step 0, against the × 1.089 scoop rows of doc 11. After the first builds the owner asked for the scoop wide toward the sides, as on the blue ceramic and the sculpt, and smooth in section: the width is now read against the thumb spacing (30.6 mm by 20.4 mm on this body), and the candidates are builds J and M of that log.
3. **Look first** (its step 1): the start build's thumb face beside `addon_renders/rough-sculpt-reference/sculpt-thumb-face-grid.png`. If it already reads like the sculpt's, stop: no new voicing is needed.
4. **Iterate** as the work order says, one change per build, at most eight builds a round: width, then the depth the present plastic allows, then the far end; depth under thinner plastic only after the owner names it; the rim only if a section still looks wrong.
5. **Hold its limits:** `bowl_local_plastic` with no wide thin-plate probe; the plate under the windway's exit corners no thinner than the start build's (the baseline leaves 0.18 to 0.42 mm); `windway_floor_lip`, `voicing_keepouts` and `pocket_blend` pass; both thumb rims uncut and 10 mm from the window. If the scoop reaches a thumb, shrink the scoop on that side before moving the thumb.
6. Rebuild at 70 cm³.

**Done when:** rim-to-rim length, width and measured depth are within 1 mm, 1 mm and 0.3 mm of the targets, or the owner accepts the look short of them; no unexpected failure; the new hash is recorded and calibration matching reports no constants for it.

**Owner decides:** whether the scoop scales (step 1); the look, at the end of each round.

### Phase 5: integrate and verify

1. **Comparable builds** at 75 cm³, saved with reports and matched views: the variant before phase 2, after phase 2, after phase 4. The control for the print is the same body without pockets and walls (6 mm thumb face).
2. **Back-face audit** on the final body (`tools/thumb_audit/`, with the body's id and paths updated): the skin, the bowl, the wall never thinner than the patch.
3. **Inside:** the cut-aways and `section_thumbs.png`; the partition walls' distance to the labium (keep-out 10 mm); the faint rough patch of open point 6.
4. **Printability** (open point 8, section 8 decision 4): print orientation, the overhang of the wall crests and tops, supports inside the chamber. This blocks the print and has not been looked at.
5. **The remaining visual list of section 10.3**, on both volumes.
6. **The add-on:** preview, validate and export from the panel; the edited-shell finish; a fresh specimen folder. Make `P4-bowl-sculpt` at 75 cm³ the panel's default if it is the working body.
7. **Stage and headless commands:** apply `presets.at_volume` there, or keep the variant out of them (section 9, open 4).
8. **All four suites**, and the cavity mode on both grids (1.34 and 1.33 × F6 today, pass at 1.30).

**Done when:** no unexpected failure on either volume, every item of 10.2 and 10.3 is closed or written down as accepted, and the owner has seen the matched views.

**Owner decides:** the print orientation; whether a third body is printed (section 8, decision 2). It is also the print's only measure of k_hole that leans neither on the walls nor on a convention (phase 6, step 1).

### Phase 6: print test

**What it has to answer,** from the findings:

| Question | Why it is open | Read from |
|---|---|---|
| What is k_hole? | prior 1.0 (ECAN3 fit 0.90 to 1.05), theory 0.785 to 0.85. The right thumb hole is under 12 mm at 75 cm³ only if k is about 0.93 or lower. | pitch of every note against the kernel |
| What do the partition walls do? | the kernel cannot see them; the patent study expects 10 to 15 % of the thumb holes' effect, so D6, E6 and F6 flat | D6, E6, F6 against the control |
| Do 2 mm chimneys behave as modelled? | no print has measured a wall more than 1 mm from the 4 mm rule | the thumb notes, on the body without walls if it is printed |
| What is η_w for this voicing? | none is known for any of these hashes | A4 against the kernel |
| Do the thumbs seal? | 2 mm skin, smaller holes, pockets behind them | pressure range of D6 to F6 |

1. Bodies: the phase 5 body at 75 cm³ and its control. A third, pockets without walls, separates the walls from the short chimneys; it needs phase 0 to pass capped air. **The third body is also what measures k_hole.** The fitter's profile estimate needs one hole at two sizes (`kernel/fitter.py`, `_profile_k`). The walled body and its control differ at the two thumb holes only (on the 80 cm³ pair: thumbs 6.0 against 2.0 mm of chimney, the ten finger holes within 0.07 mm), and those are the holes the walls act on. With two bodies the walls' effect is read as k_hole, or the fit falls back on the convention estimate (the position factors average 1), which cannot tell k_hole from a common shift of the holes.
2. Print at the k 0.8 diameters, as every first print (doc 04).
3. Measure as section 7 says: pitch against prediction, the pressure range each note holds, the spectrum, the thumb pads.
4. Write the pass line down **before** printing (section 8, decision 3). A proposal: D6 to F6 no more than 30 cents flatter on the walled body than on the control; every note holds over the control's pressure range.

**Done when:** the measurement files are filled and the fitter has run on them.

**Owner decides:** the pass line; the third body.

### Phase 7: act on the measurements

1. **k_hole measured.** First read which estimate the fit report gives (`k_hole_source`) and its interval. The 0.93 line below is acted on only when the estimate is the profile one and 0.93 lies outside its interval. A convention estimate, or an interval that holds 0.93, leaves the ceiling and the thumb hole's shape open: print the third body of phase 6, and try the oval while tuning in the meantime. At or below about 0.93 the right thumb hole stays under 12 mm at 75 cm³ and the ceiling can be looked at again (0.86 to 0.89 would have allowed 80 cm³). Above it: file the hole lengthwise into an oval 12 mm wide while tuning, which tests the oval before any code is written for it; if the oval does not seal, the ceiling goes to about 70 cm³ (11.89 mm at k 1.0).
2. **The walls' effect measured.** Put it into the kernel as a position factor for the thumb holes, or lower the walls (they also set the cavity-mode margin).
3. **η_w** for the voicing hash goes into the calibration; the body is sized again from it.
4. **Round 2.** Corrected diameters at the frozen positions (D10).

**Owner decides:** the volume ceiling, the thumb hole's shape, the pad limit for thumbs.

### What can go wrong, and where it shows first

| Risk | Shows in | What then |
|---|---|---|
| The cap box cannot be fixed cleanly | phase 0 | keep the left thumb held back and accept the `ergo_thumbs` warning; the scoop's width toward the bulb is then limited |
| The station move costs too much land at the bulb | phase 2 | stay at 0.35; the neck then sits further from the bulb than on the sculpt, as today |
| The hands do not fit real hands | phase 3 | back to the millimetre template at 75 cm³ (spans 50.1 / 50.3 mm) with the Spencer turn only |
| The scoop thins the plate at the exit corners | phase 4 | reduce the depth before the outline (doc 11, step 3) |
| The thumb notes are far flat | phase 6 | lower walls or none, with the even balance walls or the loft scale giving the air back (section 2), after phase 0 |
| k_hole is near 1.0 | phase 6 | oval right thumb hole, or 70 cm³ |
| The fit cannot tell k_hole from the walls (two bodies, or an interval that holds 0.93) | phase 6 | the ceiling stays at 75 cm³ and the hole's shape open until the third body is printed |
