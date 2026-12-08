# Geometry check: P4-bowl-sculpt-grip-75-cone-neck-lean-exp-spencer-ramp30

Built with tools/prototype_cone_neck.py. Every measured number comes from the STL file `addon_out/P4-bowl-sculpt-grip-75-cone-neck-lean-exp-spencer-ramp30/P4-bowl-sculpt-grip-75-cone-neck-lean-exp-spencer-ramp30.stl`, read back from disk (475082 triangles).

Result: **no unexpected failure**; expected by the notes: hole_limits[nominal] (fail); needs a closer check: cavity_mode_computed; 4 warnings (soft checks, never failures): shell_hole_walls, ergo_hand_span, ergo_subholes, ergo_thumbs.

- Preset P4-bowl-sculpt-grip, V0 75.00 cm³, voice rating soft, holes cut at the `print` diameters.
- Voicing hash `ee4d2058d0a3`: teardrop window 8.89 × 8.48 mm, 57.17 mm², windway exit 1.20 × 8.48 mm, W/h 7.41.
- Build (in the hash): ellipse cut, 5 mm per side, opened into a round bowl 31.30 x 23.96 mm (xw -1.35 to 22.61), set 3.1 mm deep, shelf 0°; windway +4° against the body; cone neck, its outer flank along the pipe; pocket blend 12 mm. **Prototype settings that are not in the voicing hash:** windway_overshoot_mm = 3, neck_base_width_mm = 24.8594, neck_base_depth_mm = 24.8594, neck_side_wall_mm = 3.12896, neck_width_exponent = 1, neck_floor_mm = 9.78717, neck_tilt_deg = 6, pocket_back_margin_mm = 0.05, cone_widen_exit_mm = 3.5.
- **Round bowl (an option, not the rule; window_cut `bowl`, in the hash):** measured 2.31 mm deep, 4.30 mm of plastic under it, 2.52 mm over the windway's roof, the window's walls kept exactly to 2.52 mm; the hole at the bowl's floor xw 0.00 to 16.63, y -9.87 to +9.52 mm; cutter 3736.4 mm³.
- **The window's throat with the bowl** (kernel, pre-calibration, η_w prior): effective wall t_eff 2.179 mm to the rule's outer face, 2.234 mm to the bowl's rim (z 4.57 mm); the rule's ellipse cut alone 2.260 mm; the kernel takes the wall, 4 mm. The kernel's V0 for this window with each: 90.16, 89.62, 89.36 and 75.00 cm³.
- **Partitions (thumb_partitions, after US 7,799,980 B1 and the Spencer workshop photos):** two walls across the thumb-face half where the pockets meet: a round crest 3 mm thick at the top and 5 mm at the floor, on concave flanks (radius 0.65 × the wall's height, at most 10 mm) sweeping into the floor and up the side walls, a round bowl rising from each thumb hole's rim and one from the labium's keep-out to the crest, blended smoothly. The face toward the bulb is a ramp at 45° from the body's axis (thumb_partition_underside_deg), for printing bulb down. The heights are set to block 30 % of each section. The walls displace 4.502 cm³. The section share includes the wall and its flanks on the centre plane. The wall beside L_thumb at x -13.2 mm blocks 30 % of the section. Its crest is at 9.0 mm (floor -1.9, roof 28.7) with 7.1 mm flanks and 11.0 mm clearance to the labium. The wall beside R_thumb at x +15.1 mm blocks 30 % of the section. Its crest is at 9.1 mm (floor -0.9, roof 29.7) with 6.5 mm flanks and 10.5 mm clearance to the labium.
- **Thumb patches inside (an option of the shell-edit build):** the chamber pushed out around each thumb hole so that 2 mm of plastic is left within L_thumb 6.6, R_thumb 7.6 mm of the hole's centre (the hole's radius and 1.5 mm), fading back over 4 mm; the outside is not touched (thumb_patch_wall_mm, thumb_patch_radius_mm). The chamber's change +2.599 cm³, pockets deepest at the holes (L_thumb 4.45 mm, R_thumb 4.46 mm); the partitions took that air back, the loft held at the shell's scale, so the capped air stays V0 (loft scale 1.30959, internal length 130.96 mm).
- **MOVED THUMB HOLE (an ergonomic change):** L_thumb moved -8.11061 mm along the hand axis (+ toward the tail) and +1.17446 mm across it (preset value `thumb_offsets_mm`).
- **MOVED THUMB HOLE (an ergonomic change):** R_thumb moved -5.51701 mm along the hand axis (+ toward the tail) and -0.440423 mm across it (preset value `thumb_offsets_mm`).
- Cavity spine length 130.96 mm (length behind the kernel's c/(2L) estimate: 130.96 mm, caller).
- Hole names are the kernel's. The subholes are `sub1` and `sub2`: sub1 = sub_L (left subhole, opens B4), sub2 = sub_R (right subhole, opens C5).

## Checks

`pass` is what the docs call ok. `WARN` marks a soft ergonomic check outside its range: a warning is never a failure. `info` is a reported number that decides nothing.

| Check | Result | Message |
| --- | --- | --- |
| `range_ratio` | pass | sum(G_i) / (eta_w G_w) = 8.97; single-chamber ceiling 10.0 |
| `cavity_mode_c2L` | info | kernel estimate from the length of the chamber, reported only: c/(2L) = 0.95 x F6: the first cavity mode lies below the top note (the kernel's own status: fail). c/(2L) is the lowest estimate; the verdict is `cavity_mode_computed` |
| `wh_ratio` | pass | W/h = 7.41 (band 7..10) |
| `hole_limits[print]` | pass | all holes inside floor and pad limits |
| `hole_limits[nominal]` | FAIL (expected) | R_thumb 12.65 mm above the 12 mm pad limit |
| `cavity_mode_computed` | NEEDS FEM | first cavity mode of the capped air mesh (P4-bowl-sculpt-grip-75-cone-neck-lean-exp-spencer-ramp30_air_capped.stl; holes and window closed): 1813 Hz = 1.30 × F6 on a 1.5 mm grid of 22230 cells (2 mm grid: 1803 Hz). Rule: pass at 1.3 × F6 or more, needs_fem from 1 to 1.3, fail below 1. This is a desk check with closed holes: the 1.3 margin is a guess, and the Stage 2 spectra remain the real test |
| `volume_cavity_mesh` | pass | cavity mesh (loft 76.038 + voicing pocket -1.851) = 74.1875 cm³ against the kernel's 74.1880 cm³: -0.0006 % (limit 0.5 %) |
| `volume_capped_air` | pass | capped air measured on the final mesh 75.0049 cm³ (+0.0065 %), air mesh 75.0031 cm³ (+0.0041 %), against V0 75.0000 cm³ (limit 0.5 %) |
| `booleans` | pass | 18 Booleans, all manifold, each volume change as expected (largest deviation 6.64 % of the expected change) |
| `topology` | pass | manifold True, shells 1, boundary edges 0, non-manifold edges 0, zero-length edges 0, degenerate triangles 0, self-intersections 0, genus 13 (expected 13: 12 holes, the window and the windway) |
| `voicing_hash` | pass | hash ee4d2058d0a3; recomputed from the record: ee4d2058d0a3 |
| `voicing_dimensions` | pass | measured on the mesh: window 8.890 × 8.480 mm, 57.16 mm² (record 8.890 × 8.480, 57.17); windway exit 1.200 × 8.480 mm, inlet 3.000 × 8.480 mm; labium 20.00°, edge 0.400 mm, offset -0.200 mm; the window area is the free opening seen along the normal (widest there: 8.480 mm) |
| `voicing_orientation` | pass | windway exit faces the labium: True; broad end at the windway: True (widest point 4.24 mm from the exit, window 8.89 mm long); window opens outward: True |
| `voicing_keepouts` | pass | inside: 0 of 3000 sample points within 10 mm of the labium are plastic; free depth below the window 29.7 mm; no tube inside the keep-out; outside: 0 points of the surface inside the 45° flare from the window rim (the plastic above the outer face stands at most 38° steep seen from the rim, 4.1 mm high; allowed up to 45°) |
| `windway_floor_lip` | pass | plastic under the windway floor at the exit: 2.45 mm (at least 0.8 mm); windway roof 2.99 mm |
| `windway_mouth_end` | pass | the pipe is open at the mouth end of the neck |
| `hole_sizes_phase4_gate` | pass | 12 holes measured on the mesh against the kernel: largest diameter error -0.0000 mm (R_middle), largest chimney error +0.0069 mm (L_index); limit 0.05 mm |
| `shell_hole_walls` | WARN | edited shell: wall at the holes from 1.99 mm (L_thumb) to 2.80 mm (R_index); the rule's wall is 4 mm. Each hole is sized for its own wall; more than 1 mm from the rule's wall, which no test print has measured: sub1 2.66 mm, sub2 2.58 mm, R_pinky 2.53 mm, R_ring 2.57 mm, R_middle 2.60 mm, R_index 2.80 mm, L_ring 2.62 mm, L_middle 2.60 mm, L_index 2.69 mm, L_thumb 1.99 mm, R_thumb 1.99 mm, L_pinky 2.60 mm |
| `shell_hole_rims` | pass | edited shell: relief around the rim of a hole, against the plain skin: at most 0.20 mm (R_index); every rim is within 0.5 mm |
| `inward_tubes` | pass | sub2: length 0.500 mm (kernel 0.5), wall 1.198 mm, 31.1 mm to the opposite wall, 45.4 mm to the labium |
| `hole_axes` | pass | largest angle between a hole axis and the cavity mesh normal: 1.02° (sub1); limit 2.0° |
| `hole_spacing` | pass | smallest edge gap 9.98 mm (L_ring to L_pinky); at least 3.4 mm; sub1 to its parent L_ring 4.03 mm, at least 3.4 mm (preset subhole_gap_mm: closer than any reference instrument); sub2 to its parent R_middle 3.80 mm, at least 3.4 mm (preset subhole_gap_mm: closer than any reference instrument) |
| `hole_layout` | pass | record of moves: largest move from the layout position 1.24 mm (sub1; up to 2 mm allowed); layout 'template'; sub1 slides 8.47 mm from L_ring; sub2 slides 6.28 mm from R_middle; PROPORTIONAL LAYOUT (an ergonomic change): the hand template and its offsets are 0.9787 x the millimetre template (preset value layout_scale: the body of 80 cm3 scaled to this volume); MOVED HAND (an ergonomic change): the left hand's holes moved +3.23 mm along the body (+ toward the tail) and +2.54 mm across (+ toward the far side), and turned +3.4 deg (preset values hand_shift_mm, hand_turn_deg); MOVED HAND (an ergonomic change): the right hand's holes moved -1.08 mm along the body (+ toward the tail) and -3.62 mm across (+ toward the far side), and turned -0.7 deg (preset values hand_shift_mm, hand_turn_deg); MOVED THUMB HOLE (an ergonomic change): L_thumb moved -8.11061 mm along the hand axis (+ toward the tail) and +1.17446 mm across it (preset value thumb_offsets_mm); MOVED THUMB HOLE (an ergonomic change): R_thumb moved -5.51701 mm along the hand axis (+ toward the tail) and -0.440423 mm across it (preset value thumb_offsets_mm); sub1: the slide from L_ring was lengthened from 7.24251 to 8.47 mm to keep the 3.4 mm edge gap, or 2 mm between two inward tubes (largest slide 11 mm); sub2: the slide from R_middle was lengthened from 5.57869 to 6.28 mm to keep the 3.4 mm edge gap, or 2 mm between two inward tubes (largest slide 11 mm); the hole positions are those of the base; the diameters are sized for the wall measured at each hole of the edited shell; the finger pitch is never compressed: a deck that is too short shows in the ergo_* checks |
| `hole_to_voicing` | pass | nearest hole edge to the window: L_thumb, 16.2 mm (at least 10 mm); no hole touches the voicing block or the labium ramp; the most plastic of the neck beside a rim: 0.00 mm (L_middle; counted from 0.3 mm) |
| `bowl_local_plastic` | pass | no plate thinner than its region allows; narrower than 0.4 mm (ledges, not printed as plates): windway_floor 0.09 mm² down to 0.16 mm, windway_roof 0.06 mm² down to 1.32 mm, surround 0.45 mm² down to 0.16 mm (least plate / least edge / limit: windway_floor 0.16 / 0.16 / 0.80, windway_roof 1.32 / 1.32 / 1.32, windway_roof_in_window 2.52 / 0.00 / 0.40, labium – / 0.46 / 0.33, surround 0.16 / 0.00 / 0.40 mm along the inward normals, 133292 probes 0.25 mm apart; an edge, its far surface more than 15° from parallel, is reported only); the pocket is joined to the chamber (the capped air is one piece) |
| `hole_seal_surface` | pass | every hole keeps an uncut outside around its rim (least sub2 1.9 mm of 1.9 probed; at least 0.5 mm, a provisional limit: the margin a rim keeps from the voicing) |
| `wall_thickness` | pass | plain wall, cavity to outside along the normal: minimum 1.997 mm, median 4.201 mm (edited shell: at least 1.32 mm, three printed walls; the base has 4.0 mm; 4535 rays). Thinnest plastic of the finished body away from the voicing and the tubes: 1.83 mm (it must be at least 0.4 mm, one extrusion line) |
| `pocket_blend` | pass | the pocket ceiling falls away behind the labium on a 12 mm radius until it meets the chamber wall: 125 of 125 directions around the labium half of the window meet it; reach 3.2 to 5.8 mm beyond the flat part. Back corners beside the windway exit: none: the pocket's back edge follows the window (pocket_back_margin_mm) |
| `ergo_finger_pitch` | pass | left 16.8 / 17.3 / 16.9 mm, right 16.7 / 17.5 / 17.7 mm (pinky, ring, middle, index; straight 3D distance); ok 16.5 to 20.5 mm; at the outer skin: left 17.5 / 17.9 / 18.3, right 17.0 / 17.7 / 18.9 mm |
| `ergo_hand_span` | WARN | hand span out of range: left hand 49.3 mm. Measured: left 49.3 mm, right 50.0 mm (pinky to index, plan view); ok 50 to 60 mm; at the outer skin: left 51.6, right 51.1 mm |
| `ergo_arch` | pass | left ring +3.3, left middle +4.0, right ring +4.0, right middle +4.9 mm off the pinky to index line, + toward the fingertips; ok +0.5 to +7 mm |
| `ergo_hands_parallel` | pass | angle between the two hand lines +4.6° (+ = they open toward the tail); ok within ±10° |
| `ergo_hand_offset` | pass | the right-hand line is 27.4 mm nearer the player than the left-hand line; ok 18 to 28 mm. Tilt against the body axis, reported only: left line +18.9°, right line +14.3° (+ = the tail end of the line is farther from the player) |
| `ergo_index_meet` | pass | R index from L index: 27.4 mm across (toward the player), -7.0 mm along the hand axis (− = toward the bulb: the hands overlap); ok 18 to 28 mm across, -22 to +5 mm along |
| `ergo_subholes` | WARN | sub2 is 6.3 mm from R_middle. Measured: sub1 from L_ring: 8.5 mm, +0° off the normal of the left-hand line (+8.4 mm forward, +0.0 mm toward the index); at the outer skin 9.7 mm; sub2 from R_middle: 6.3 mm, +0° off the normal of the right-hand line (+6.2 mm forward, +0.0 mm toward the index); at the outer skin 7.3 mm; ok 7 to 11 mm from the nearest finger hole, within 20° of the normal |
| `ergo_rest_space` | pass | land past the pinky holes, from the hole edge along the hand axis: bulb 12.7 mm (centre 16.4), tail 21.1 mm (centre 22.9); ok at least 10 mm |
| `ergo_hole_lean_end` | pass | lean along the hand axis toward the nearer end (− = toward the middle): L_pinky +16°, L_ring +4°, L_middle -5°, L_index -19°, R_pinky +12°, R_ring +9°, R_middle +5°, R_index -6°; ok up to 20° |
| `ergo_hole_lean_side` | pass | lean across the hand axis toward the covering hand (left hand: the far side; right hand: the player; − = away from it): L_pinky -0°, L_ring +2°, L_middle +11°, L_index +36°, R_pinky +12°, R_ring +9°, R_middle +16°, R_index +39°; ok up to 45° toward it and up to 5° away |
| `ergo_thumbs` | WARN | R thumb -11.0 mm from R middle; L thumb +0.2 mm from L pinky. Measured: along the hand axis, + toward the tail: R thumb -11.0 mm from R middle (ok -8 to +3), L thumb +0.2 mm from L pinky (ok +4 to +10) |

## Warnings

Soft checks (the hand layout, and the edited shell) outside their range. They are measurements to judge, not failures.

- `shell_hole_walls`: edited shell: wall at the holes from 1.99 mm (L_thumb) to 2.80 mm (R_index); the rule's wall is 4 mm. Each hole is sized for its own wall; more than 1 mm from the rule's wall, which no test print has measured: sub1 2.66 mm, sub2 2.58 mm, R_pinky 2.53 mm, R_ring 2.57 mm, R_middle 2.60 mm, R_index 2.80 mm, L_ring 2.62 mm, L_middle 2.60 mm, L_index 2.69 mm, L_thumb 1.99 mm, R_thumb 1.99 mm, L_pinky 2.60 mm
- `ergo_hand_span`: hand span out of range: left hand 49.3 mm. Measured: left 49.3 mm, right 50.0 mm (pinky to index, plan view); ok 50 to 60 mm; at the outer skin: left 51.6, right 51.1 mm
- `ergo_subholes`: sub2 is 6.3 mm from R_middle. Measured: sub1 from L_ring: 8.5 mm, +0° off the normal of the left-hand line (+8.4 mm forward, +0.0 mm toward the index); at the outer skin 9.7 mm; sub2 from R_middle: 6.3 mm, +0° off the normal of the right-hand line (+6.2 mm forward, +0.0 mm toward the index); at the outer skin 7.3 mm; ok 7 to 11 mm from the nearest finger hole, within 20° of the normal
- `ergo_thumbs`: R thumb -11.0 mm from R middle; L thumb +0.2 mm from L pinky. Measured: along the hand axis, + toward the tail: R thumb -11.0 mm from R middle (ok -8 to +3), L thumb +0.2 mm from L pinky (ok +4 to +10)

## Hand layout

Measured in the frame of the hands (`ocarina_addon/ergonomics.py`, the metrics of docs/06). The `ergo_*` checks use the hole centres **on the cavity surface**, as docs/06 did for the add-on bodies. The column *at the outer skin* gives the same number 4 mm further out along each hole axis, where the fingers are; the hole axes spread outward, so it is larger. It decides nothing.

| Quantity | On the cavity surface (checked) | At the outer skin |
| --- | --- | --- |
| Left hand, pinky → ring → middle → index, straight 3D distance | 16.8 / 17.3 / 16.9 mm | 17.5 / 17.9 / 18.3 mm |
| Right hand, pinky → ring → middle → index, straight 3D distance | 16.7 / 17.5 / 17.7 mm | 17.0 / 17.7 / 18.9 mm |
| Hand span pinky to index, left / right (plan view) | 49.3 / 50.0 mm | 51.6 / 51.1 mm |
| Pinky to pinky (plan view) | 96.3 mm | 98.3 mm |
| Arch, ring and middle: left / right | 3.3, 4.0 / 4.0, 4.9 mm | 3.9, 4.8 / 4.7, 5.8 mm |
| Angle between the hand lines | 4.6° | 5.1° |
| Right-hand line nearer the player by | 27.4 mm | 31.8 mm |
| R index from L index: across / along the hand axis | 27.4 / -7.0 mm | 31.8 / -9.6 mm |
| sub1: nearest finger hole, distance, off the normal of that hand line | L_ring, 8.47 mm, 0° | L_ring, 9.69 mm, -5° |
| sub2: nearest finger hole, distance, off the normal of that hand line | R_middle, 6.28 mm, 0° | R_middle, 7.34 mm, -4° |
| L thumb from L pinky / R thumb from R middle, along the hand axis | 0.2 / -11.0 mm | 0.3 / -10.5 mm |
| Body end from the pinky hole centre, bulb / tail (plan view, along the hand axis) | 16.4 / 22.9 mm | – |
| The same from the hole edge (the rest space) | 12.7 / 21.1 mm | – |

Lean of each finger hole (angle of the hole axis against the normal of the finger face). *Toward the end*: along the hand axis toward the nearer end of the body. *Toward the hand*: across the hand axis toward the hand that covers the hole (left hand: the far side; right hand: the player).

| Hole | Total lean | Toward the end | Toward the hand | Mostly toward |
| --- | --- | --- | --- | --- |
| L_pinky | 16° | +16° | -0° | bulb |
| L_ring | 5° | +4° | +2° | bulb |
| L_middle | 12° | -5° | +11° | far |
| L_index | 39° | -19° | +36° | far |
| R_pinky | 17° | +12° | +12° | player |
| R_ring | 13° | +9° | +9° | tail |
| R_middle | 17° | +5° | +16° | player |
| R_index | 39° | -6° | +39° | player |

Layout record: kind `template`; sub1 slides 8.47 mm from L_ring (preset 7.24251 mm); sub2 slides 6.28 mm from R_middle (preset 5.57869 mm); smallest planned gaps sub2–R_middle 3.80, sub1–L_ring 4.03, L_ring–L_pinky 9.98, L_ring–L_middle 10.61, L_middle–L_index 10.83 mm.
- PROPORTIONAL LAYOUT (an ergonomic change): the hand template and its offsets are 0.9787 x the millimetre template (preset value layout_scale: the body of 80 cm3 scaled to this volume)
- MOVED HAND (an ergonomic change): the left hand's holes moved +3.23 mm along the body (+ toward the tail) and +2.54 mm across (+ toward the far side), and turned +3.4 deg (preset values hand_shift_mm, hand_turn_deg)
- MOVED HAND (an ergonomic change): the right hand's holes moved -1.08 mm along the body (+ toward the tail) and -3.62 mm across (+ toward the far side), and turned -0.7 deg (preset values hand_shift_mm, hand_turn_deg)
- MOVED THUMB HOLE (an ergonomic change): L_thumb moved -8.11061 mm along the hand axis (+ toward the tail) and +1.17446 mm across it (preset value thumb_offsets_mm)
- MOVED THUMB HOLE (an ergonomic change): R_thumb moved -5.51701 mm along the hand axis (+ toward the tail) and -0.440423 mm across it (preset value thumb_offsets_mm)
- sub1: the slide from L_ring was lengthened from 7.24251 to 8.47 mm to keep the 3.4 mm edge gap, or 2 mm between two inward tubes (largest slide 11 mm)
- sub2: the slide from R_middle was lengthened from 5.57869 to 6.28 mm to keep the 3.4 mm edge gap, or 2 mm between two inward tubes (largest slide 11 mm)
- the hole positions are those of the base; the diameters are sized for the wall measured at each hole of the edited shell

## Volumes

- Cavity mesh: loft 76.0381 cm³ + voicing pocket -1.8506 cm³ = 74.1875 cm³; kernel target 74.1880 cm³.
- Capped air: 75.0049 cm³ measured on the STL by column integration (0.25 mm grid), 75.0031 cm³ as the air mesh; target 75.0000 cm³ (kernel V0 75.0000 cm³, volume factor 1). Kernel bookkeeping: 0.818 cm³ of air in the holes, 0.006 cm³ of tube wall.
- Plastic volume of the body 69.12 cm³. Air with the window throat (FEM export) 75.2317 cm³.
- Exported air files: capped 75.0031 cm³ (manifold True, shells 1); with throat 75.2317 cm³ (manifold True).
- Cavity-mode desk check: first mode 1813 Hz, second 3083 Hz, top note 1396.9 Hz, speed of sound 347.3 m/s; voxel volume 75.03 cm³ on the 1.5 mm grid; numpy 2.5.5, scipy 1.18.1, python 3.12.16.

## Booleans

| Step | Solver | Volume change mm³ | Expected mm³ | Manifold |
| --- | --- | --- | --- | --- |
| shell + neck | MANIFOLD | +14097.29 | between -0 and +20764 | yes |
| cavity + voicing pocket (air) | MANIFOLD | -1850.58 | between +0 and +1224 | yes |
| envelope - cavity air | MANIFOLD | -74187.48 | -74187.48 | yes |
| tube sub2 | MANIFOLD | +7.44 | +7.97 | yes |
| hole sub1 | MANIFOLD | -16.00 | -16.03 | yes |
| hole sub2 | MANIFOLD | -10.72 | -10.78 | yes |
| hole R_pinky | MANIFOLD | -23.39 | -23.39 | yes |
| hole R_ring | MANIFOLD | -32.77 | -32.79 | yes |
| hole R_middle | MANIFOLD | -16.59 | -16.62 | yes |
| hole R_index | MANIFOLD | -61.04 | -60.97 | yes |
| hole L_ring | MANIFOLD | -76.70 | -76.71 | yes |
| hole L_middle | MANIFOLD | -107.04 | -106.95 | yes |
| hole L_index | MANIFOLD | -52.28 | -52.27 | yes |
| hole L_thumb | MANIFOLD | -127.05 | -125.96 | yes |
| hole R_thumb | MANIFOLD | -184.86 | -183.36 | yes |
| hole L_pinky | MANIFOLD | -114.58 | -114.18 | yes |
| window throat + labium ramp | MANIFOLD | -1382.22 | -1382.22 | yes |
| windway | MANIFOLD | -898.52 | -897.68 | yes |

## Voicing, measured on the mesh

| Quantity | Measured | Voicing record |
| --- | --- | --- |
| Window length (windway exit to labium) | 8.890 mm | 8.890 mm |
| Window width (broad end) | 8.480 mm | 8.480 mm |
| Window area | 57.16 mm² | 57.17 mm² |
| Widest point, from the windway exit | 4.240 mm | 4.240 mm |
| Windway exit height × width | 1.200 × 8.480 mm | 1.200 × 8.480 mm |
| Windway inlet height × width | 3.000 × 8.480 mm | 3.000 × 8.480 mm |
| Labium ramp angle | 20.00° | 20.00° |
| Labium edge thickness | 0.400 mm | 0.400 mm |
| Labium edge against the windway centre line | -0.200 mm | -0.200 mm |
| Windway roof thickness / floor lip at the exit | 2.99 / 2.45 mm | – |
| Free depth below the window (keep-out 10 mm) | 29.7 mm | – |
| Neck: mouth end width × depth; width × depth where it meets the body | 14.7 × 15.0 mm; 24.9 × 24.9 mm (at least 1.2 mm of plastic around the pipe) | – |
| Pocket blend: reach beyond the flat part until it meets the chamber wall | 3.2 to 5.8 mm (125 of 125 directions end on it) | radius 12 mm |
| Plastic above the outer face, seen from the window rim (keep-out flare 45°) | at most 38.0° steep, 4.1 mm high | at most 45° |

## Holes, measured on the mesh

Diameter: from the area of the bore in a slice at mid wall. Chimney: a ray along the hole axis through the wall before the hole is cut (doc 02, Phase 4 step 5). Bore wall: mean length of the cut bore wall in the final mesh (it is a little longer than the axis chimney on a curved wall). Axis: angle between the bore axis and the normal of the cavity mesh.

| Hole | Deck | d kernel | d measured | Error | Chimney kernel | Chimney measured | Error | Bore wall | Tube | Axis ° | Moved | Nearest gap | To window | To ramp |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sub1 | top | 2.768 | 2.768 | +0.0000 | 2.66 | 2.657 | +0.0022 | 2.66 | – | 1.02 | 1.24 | 4.03 (L_ring) | 33.3 | 33.3 |
| sub2 | top | 2.109 | 2.109 | +0.0000 | 3.08 | 3.077 | -0.0000 | 3.06 | 0.50 mm, wall 1.20 | 0.96 | 0.70 | 3.80 (R_middle) | 50.2 | 44.8 |
| R_pinky | top | 3.424 | 3.424 | +0.0000 | 2.54 | 2.535 | +0.0013 | 2.55 | – | 0.56 | 0.00 | 13.02 (R_ring) | 74.9 | 67.0 |
| R_ring | top | 4.025 | 4.025 | +0.0000 | 2.58 | 2.571 | +0.0013 | 2.58 | – | 0.83 | 0.00 | 13.02 (R_pinky) | 61.3 | 54.3 |
| R_middle | top | 2.847 | 2.847 | -0.0000 | 2.61 | 2.605 | +0.0046 | 2.61 | – | 0.26 | 0.00 | 3.80 (sub2) | 49.0 | 43.8 |
| R_index | top | 5.259 | 5.259 | +0.0000 | 2.81 | 2.797 | +0.0057 | 2.82 | – | 0.46 | 0.00 | 13.66 (R_middle) | 34.9 | 32.9 |
| L_ring | top | 6.100 | 6.100 | -0.0000 | 2.62 | 2.619 | +0.0046 | 2.63 | – | 0.47 | 0.00 | 4.03 (sub1) | 35.1 | 34.8 |
| L_middle | top | 7.228 | 7.228 | +0.0000 | 2.61 | 2.601 | +0.0046 | 2.62 | – | 0.47 | 0.00 | 10.61 (L_ring) | 37.4 | 36.6 |
| L_index | top | 4.964 | 4.964 | +0.0000 | 2.70 | 2.690 | +0.0069 | 2.71 | – | 0.06 | 0.00 | 10.83 (L_middle) | 43.9 | 39.1 |
| L_thumb | bottom | 8.972 | 8.972 | +0.0000 | 1.99 | 2.000 | +0.0001 | 2.02 | – | 0.43 | 0.00 | 21.63 (L_pinky) | 16.2 | 7.0 |
| R_thumb | bottom | 10.824 | 10.824 | +0.0000 | 1.99 | 2.002 | +0.0019 | 2.02 | – | 0.29 | 0.00 | 24.31 (L_index) | 21.9 | 12.0 |
| L_pinky | top | 7.468 | 7.468 | -0.0000 | 2.61 | 2.606 | +0.0060 | 2.63 | – | 0.54 | 0.00 | 9.98 (L_ring) | 36.0 | 33.3 |

All lengths in millimetres.

## Edited shell (shell-edit build, prototype)

The outer shell (92970 triangles, 132.31 cm³ solid) and the neck (40960 triangles) were edited after the add-on made them, and this body was cut out of them. The chamber, the voicing and the hole positions are the add-on's. The wall at each hole was measured on the edited shell and each hole was sized for it, in 3 sizing rounds; the chamber was solved again so that the capped air is still V0 (chamber 74.187 cm³; 73.245 cm³ on the base).

*Wall*: the rule's wall (4 mm) plus the mean of what the edit added over the hole. *On the axis*: the edited shell along the hole axis. *Rim relief*: how much the added plastic varies around the rim.

| Hole | Wall | Added by the edit | On the axis | Rim relief | d on the base | d cut | Change |
| --- | --- | --- | --- | --- | --- | --- | --- |
| sub1 | 2.657 | -1.343 | 2.655 | 0.02 | 3.211 | 2.768 | -0.443 |
| sub2 | 2.578 | -1.422 | 2.577 | 0.01 | 2.338 | 2.109 | -0.229 |
| R_pinky | 2.534 | -1.466 | 2.533 | 0.03 | 3.992 | 3.424 | -0.569 |
| R_ring | 2.570 | -1.430 | 2.569 | 0.02 | 4.634 | 4.025 | -0.609 |
| R_middle | 2.604 | -1.396 | 2.601 | 0.02 | 3.316 | 2.847 | -0.469 |
| R_index | 2.802 | -1.198 | 2.791 | 0.20 | 5.832 | 5.259 | -0.574 |
| L_ring | 2.619 | -1.381 | 2.615 | 0.02 | 6.827 | 6.100 | -0.727 |
| L_middle | 2.600 | -1.400 | 2.597 | 0.02 | 8.016 | 7.228 | -0.788 |
| L_index | 2.694 | -1.306 | 2.683 | 0.16 | 5.558 | 4.964 | -0.594 |
| L_thumb | 1.992 | -2.008 | 2.000 | 0.02 | 10.256 | 8.972 | -1.284 |
| R_thumb | 1.993 | -2.007 | 2.000 | 0.03 | 12.110 | 10.824 | -1.286 |
| L_pinky | 2.601 | -1.399 | 2.600 | 0.04 | 8.180 | 7.468 | -0.713 |

All lengths in millimetres.

## Wall and topology

- Plain wall (cavity to outside along the normal, 4535 rays): minimum 1.997 mm, median 4.201 mm.
- Thinnest plastic of the finished body away from the voicing and the tubes (6000 rays): 1.83 mm at (-12.1, -56.3, 8.4).
- Topology of the STL: 475082 triangles, manifold True, shells 1, boundary edges 0, non-manifold edges 0, zero-length edges 0, degenerate triangles 0, self-intersections 0, genus 13.

