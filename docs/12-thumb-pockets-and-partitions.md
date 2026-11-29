# Thinner thumb walls: inside pockets and partition walls

Handover of the thumb-wall experiment of 2026-11-28 on the rough-sculpt neck body (`P4-bowl` with the neck overrides of doc 11). Everything here is an option of the shell-edit build, off by default. Nothing has been printed.

**State (end of 2026-11-28):** the working body is the variant `P4-bowl-sculpt`, largest volume 75 cm³: the sculpt neck, 2 mm thumb pockets with partition walls, holes and neck scaled from the 80 cm³ design, hands placed after the Spencer OoT (sections 9 and 9.1). `P4-bowl-sculpt-75` and `-70` pass every hard check. **Section 10 is the handover: what is pending, in order.** Sections 1 to 8 describe the 80 cm³ experiment it grew from (`P4-bowl-80-sculpt-neck-pw20`), whose numbers still stand for that body. Nothing of today's later work is committed.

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
- Two defects were found by that audit and fixed: stair-stepped pocket rims (the loft's 1.4 mm triangles, now refined to about 0.35 mm), and a comb of teeth where the wall tops meet the side wall (a step in the wall's field, now continuous).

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
| 1. Register the sculpt (fit the thumb and aperture centres to the pocket rims, residual under 1 mm) | **Not done.** The sculpt's centres are still picks, ±2.7 mm. |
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

1. **Capped-air cap box** (open point 5): still counts air under the left thumb hole as window throat. It is the reason the left thumb cannot follow its hand, and it will limit the scoop. Fixing it comes before both.
2. **Right thumb hole at k 1.0:** 12.63 mm at 75 cm³, over the 12 mm pad limit (section 8, decision 1). Still the owner's decision; an oval hole or a measured k decides it.
3. **65 cm³ does not build** (a hole Boolean; section 9, open 3). Not traced, and not tried since the reference moved to 80 cm³ and the hands moved.
4. **The index holes lean 39° and 43°** toward the hand on the flanks (limit 45°). No margin for a further move across.
5. **Left thumb 1.3 mm from the left pinky along the hand** (the check asks 4 to 10). A soft warning that today's two choices (hand toward the tail, thumb held) created.
6. **Cavity mode:** 1.34 × F6 at 75 cm³ on the 1.5 mm grid, 1.33 on the 2 mm grid. A desk check with closed holes; no FEM.
7. **The kernel cannot see the partition walls** (open point 1) nor measure 2 mm chimneys (open point 9). Only a print answers both.
8. **Printability inside the chamber** (open point 8): orientation and supports for the wall crests. Not looked at; it blocks a print.
9. **Not exercised:** the variant in the panel (preview, validate, export), the edited-shell finish with a proportional preset, a calibrated build of it. The stage and headless commands read the preset unscaled (section 9, open 4).
10. **The panel:** its default is still P4-bowl at 80 cm³, and the neck width and depth fields mean "at the reference volume" for this variant without saying so.
11. **Tests:** plain 151, kernel 166 and Blender 92 pass with this code. The installed-extension suite passes too (4 tests).
12. **The back-face audit** of section 5 was made on the 80 cm³ bodies. It has not been repeated on `P4-bowl-sculpt-75`; the scripts are in `tools/thumb_audit/` with the old body's paths in them.
13. **Housekeeping:** nothing of sections 9 to 10 is committed. Untracked in the tree: the abandoned steps' builds (`-bp`, `-bw`, `-ip`, `-tp`), the 70 and 75 cm³ millimetre-template bodies, and the test body `P4-bowl-sculpt-75-spencer-hands`.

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
