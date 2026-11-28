# Thinner thumb walls: inside pockets and partition walls

Handover of the thumb-wall experiment of 2026-11-28 on the rough-sculpt neck body (`P4-bowl` with the neck overrides of doc 11). Everything here is an option of the shell-edit build, off by default. Nothing has been printed.

**State:** the candidate for a print is `P4-bowl-80-sculpt-neck-pw20` (2 mm thumb walls with partition walls), chosen by the owner for its balance of wall thickness and hole size. `P4-bowl-80-sculpt-neck-pw16` (1.6 mm) is the alternative. Both pass every geometry check and have a clean back face (section 5). All four partition bodies (4, 3, 2 and 1.6 mm) are built with the code in this commit and committed with it.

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

## 5. Results

Holes are the print set (k 0.8). The other nine front holes are identical in every row: the deck walls are 3.00–3.02 mm, as on the balanced reference.

| Thumb patch | L / R thumb hole | L pinky | Pocket air | Walls take back | Wall tops L / R (share of section) | Cavity mode |
|---|---|---|---|---|---|---|
| 6 mm (as built, no pockets) | 11.83 / 13.76 (right thumb over the pad limit) | 8.01 | – | – | – | 1.36 × F6 |
| 4.0 mm | 10.79 / 12.75 (right thumb over the 12 mm pad limit) | 8.03 | 1.16 cm³ | 0.78 cm³ | 4.5 / 4.9 mm (11 %) | 1.34 × F6 |
| 3.0 mm | 10.16 / 12.13 (right thumb over the 12 mm pad limit) | 8.06 | 1.79 cm³ | 1.11 cm³ | 5.5 / 5.8 mm (14–15 %) | 1.32 × F6 |
| **2.0 mm** | **9.45 / 11.41** | 8.08 | 2.43 cm³ | 1.52 cm³ | 6.3 / 6.9 mm (18–19 %) | 1.30 × F6 |
| 1.6 mm | 9.12 / 11.08 | 8.08 | 2.70 cm³ | 1.70 cm³ | 6.8 / 7.3 mm (19–20 %) | 1.30 × F6 |

On the 2 mm and 1.6 mm bodies:

- All checks pass, including the cavity mode, the print-size limit (right thumb under 12 mm), topology (genus 13, no self-intersections), the voicing, the inside keep-out (walls 11.8–12.6 mm from the labium) and the capped air. The thinnest plastic is 1.65 mm (2 mm body) and 1.60 mm (1.6 mm body).
- **Back-face audit** (scripts in this session's scratchpad, not in the repository):
  - Rays at 6,287 points of the thumb-face skin all land on the designed skin; one ray grazes the far side wall, where the surface is 0.0 mm off.
  - The round bowl is the as-built body's, except at the thumb holes' edges (the holes are smaller).
  - The back wall is never thinner than the patch wall.
- Two defects were found by that audit and fixed: stair-stepped pocket rims (the loft's 1.4 mm triangles, now refined to about 0.35 mm), and a comb of teeth where the wall tops meet the side wall (a step in the wall's field, now continuous).

Pictures: `addon_renders/P4-bowl-80-sculpt-neck-pw20/` and `-pw16/`. Each has the usual views, the two new cut-aways (`cut_thumb_half.png`, `cut_deck_half.png`: the body sliced through the chamber's middle and seen from inside) and `section_thumbs.png`, which crosses both walls.

## 6. Open points

1. **The kernel cannot see a wall.** The lumped model sizes the holes as if the chamber were one volume. The patent study's voxel model expects a partition to take 10–15 % of the effect of the thumb hole behind it. So D6, E6 and F6 may come out flat until a print says how much. This is also where the patent's claim (steadier high notes) has to be heard.
2. **Cavity mode at the margin.** The closed-hole mode is 1.30 × F6 on both candidates, exactly at the pass line. Taller walls lower it: with the first, larger pockets the walls stood higher and fell to 1.22–1.27, which is "needs FEM". The 1.3 margin itself is a guess; Stage 2 spectra are the real test.
3. **No room for wide flanks on the left.** The left wall has about 9.7 mm between the left thumb hole's rim and the labium's keep-out (25 mm from window to thumb, against about 36 mm on the Spencer instrument). Its flanks are steep right at the hole and the window; the wide sweeps only fit across the rest of the width.
4. **Calibration.** The patch keys are part of the voicing context (`presets.SHELL_KEYS`): the left pocket and wall sit under the round bowl's field, which reads the chamber. No eta_w is known for this body; a print is needed.
5. **The capped-air check's cap box** (`body.cap_boxes`, box k1) counts air under the left thumb hole as window throat. It costs 0.15 cm³ on the as-built body. It made the loft-scale and balance-wall builds fail at 2 and 1.6 mm (built air on V0, STL measure short by exactly the air inside the box). The partition bodies pass, but the box is still too generous and should be fixed before thin patches are used without walls.
6. **A faint rough patch** where the right wall's round top meets the overhanging far side wall: the 0.3 mm grid at a tight inside corner. Not visible outside.
7. **Not run:** the full Blender suite (about six minutes). The four `TestThumbPatch` tests pass. The plain-Python suite has two import errors where `numpy` is missing for that Python; the clean tree has the same two.
8. **Printability inside the chamber** (the wall crests, any overhang of the wall tops) has not been looked at.

## 7. What a print test should measure

- Bodies: `pw20`, with the as-built `P4-bowl-80-sculpt-neck` as the control (same voicing, same outside, 6 mm thumb face, no pockets or walls).
- With the thumb holes opening (D6, E6, F6): pitch against the kernel's prediction, the pressure range over which each note holds, and the spectrum. The model expects these notes a little flat on `pw20` (open point 1).
- The lower notes and the window: unchanged by design; any change there would mean the walls or pockets do more than the model says.
- The thumb pads on the smaller holes (9.45 and 11.41 mm) and on the unchanged outside.
