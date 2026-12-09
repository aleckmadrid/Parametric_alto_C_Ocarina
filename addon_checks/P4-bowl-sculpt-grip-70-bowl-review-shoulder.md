# Geometry check: P4-bowl-sculpt-grip-70-bowl-review-shoulder

Written by `tools/geometry_check_variant.py -- P4-bowl-sculpt-grip 70 bowl-review-shoulder wall_back_more_mm=2.5 bowl_half_width_mm=15 bowl_half_length_mm=12 bowl_centre_xw_mm=10 bowl_depth_mm=3.1 bowl_floor_exponent=2 cone_widen_mm=5 cone_widen_exit_mm=3.5 bowl_rim_exponent=1 bowl_rim_round_mm=4`: preset P4-bowl-sculpt-grip with wall_back_more_mm=2.5 bowl_half_width_mm=15 bowl_half_length_mm=12 bowl_centre_xw_mm=10 bowl_depth_mm=3.1 bowl_floor_exponent=2 cone_widen_mm=5 cone_widen_exit_mm=3.5 bowl_rim_exponent=1 bowl_rim_round_mm=4. Every measured number comes from the STL file `addon_out/P4-bowl-sculpt-grip-70-bowl-review-shoulder/P4-bowl-sculpt-grip-70-bowl-review-shoulder.stl`, read back from disk (350062 triangles).

Result: **UNEXPECTED FAILURES: wall_thickness**; 3 warnings (soft checks, never failures): shell_hole_walls, ergo_finger_pitch, ergo_hand_span. Build and check time 183 s.

- Preset P4-bowl-sculpt-grip, V0 70.00 cm³, voice rating soft, holes cut at the `print` diameters.
- Voicing hash `4f9085a0c5b5`: teardrop window 8.89 × 7.94 mm, 51.71 mm², windway exit 1.20 × 7.94 mm, W/h 7.41.
- Build (in the hash): ellipse cut, 5 mm per side, opened into a round bowl 30.00 x 24.00 mm (xw -2 to 22), set 3.1 mm deep, shelf 0°; windway +4° against the body; cone neck, its outer flank along the pipe; pocket blend 12 mm. **Prototype settings that are not in the voicing hash:** neck_base_width_mm = 36.3457, neck_base_depth_mm = 24.8681, neck_side_wall_mm = 2.39116, neck_cover_mm = 3.15634, neck_depth_exponent = 1.5, neck_width_exponent = 1.5, neck_floor_mm = 3.15634, neck_tilt_deg = 0, pocket_back_margin_mm = 0.05, cone_widen_exit_mm = 3.5.
- **Round bowl (an option, not the rule; window_cut `bowl`, in the hash):** measured 2.20 mm deep, 4.18 mm of plastic under it, 2.30 mm over the windway's roof, the window's walls kept exactly to 2.52 mm; the hole at the bowl's floor xw 0.00 to 16.83, y -9.42 to +9.43 mm; cutter 3546.9 mm³.
- **The window's throat with the bowl** (kernel, pre-calibration, η_w prior): effective wall t_eff 2.162 mm to the rule's outer face, 2.210 mm to the bowl's rim (z 4.53 mm); the rule's ellipse cut alone 2.210 mm; the kernel takes the wall, 4 mm. The kernel's V0 for this window with each: 84.86, 84.40, 84.40 and 70.00 cm³.
- **Uneven wall (an option of the shell-edit build):** 3.00 mm on the finger deck to 6.50 mm on the thumb face (wall_front_less_mm 1, wall_back_more_mm 2.5, refined within 30, 24 mm of the window); shell 125.17 cm³ solid (116.89 cm³ with the rule's wall).
- **Partitions (thumb_partitions, after US 7,799,980 B1 and the Spencer workshop photos):** two walls across the thumb-face half where the pockets meet: a round crest 3 mm thick at the top and 5 mm at the floor, on concave flanks (radius 0.65 x the wall's height, at most 10 mm) sweeping into the floor and up the side walls, a round bowl rising from each thumb hole's rim and one from the labium's keep-out to the crest, blended smoothly; their height solved at 26.1 % of the chamber's height so that they take back 1.684 cm³ (the pockets' air); the share of the section is the wall with its flanks on its centre plane: beside L_thumb at x -13.1 mm, top 5.5 mm (floor -2.6, roof 28.3), flanks 5.3 mm, 17 % of the section, 10.6 mm from the labium; beside R_thumb at x +15.0 mm, top 7.2 mm (floor -0.4, roof 28.7), flanks 4.9 mm, 22 % of the section, 11.9 mm from the labium.
- **Thumb patches inside (an option of the shell-edit build):** the chamber pushed out around each thumb hole so that 2 mm of plastic is left within L_thumb 6.4, R_thumb 7.2 mm of the hole's centre (the hole's radius and 1.5 mm), fading back over 4 mm; the outside is not touched (thumb_patch_wall_mm, thumb_patch_radius_mm). The chamber's change +2.464 cm³, pockets deepest at the holes (L_thumb 4.49 mm, R_thumb 4.50 mm); the partitions took that air back, the loft held at the shell's scale, so the capped air stays V0 (loft scale 1.26428, internal length 126.43 mm).
- **MOVED THUMB HOLE (an ergonomic change):** L_thumb moved -4.01716 mm along the hand axis (+ toward the tail) and +1.14776 mm across it (preset value `thumb_offsets_mm`).
- **MOVED THUMB HOLE (an ergonomic change):** R_thumb moved -1.48252 mm along the hand axis (+ toward the tail) and -0.43041 mm across it (preset value `thumb_offsets_mm`).
- Cavity spine length 126.43 mm (length behind the kernel's c/(2L) estimate: 126.43 mm, caller).
- Hole names are the kernel's. The subholes are `sub1` and `sub2`: sub1 = sub_L (left subhole, opens B4), sub2 = sub_R (right subhole, opens C5).

## Checks

`pass` is what the docs call ok. `WARN` marks a soft ergonomic check outside its range: a warning is never a failure. `info` is a reported number that decides nothing.

| Check | Result | Message |
| --- | --- | --- |
| `range_ratio` | pass | sum(G_i) / (eta_w G_w) = 8.95; single-chamber ceiling 10.0 |
| `cavity_mode_c2L` | info | kernel estimate from the length of the chamber, reported only: c/(2L) = 0.98 x F6: the first cavity mode lies below the top note (the kernel's own status: fail). c/(2L) is the lowest estimate; the verdict is `cavity_mode_computed` |
| `wh_ratio` | pass | W/h = 7.41 (band 7..10) |
| `hole_limits[print]` | pass | all holes inside floor and pad limits |
| `hole_limits[nominal]` | pass | all holes inside floor and pad limits |
| `cavity_mode_computed` | pass | first cavity mode of the capped air mesh (P4-bowl-sculpt-grip-70-bowl-review-shoulder_air_capped.stl; holes and window closed): 1902 Hz = 1.36 × F6 on a 1.5 mm grid of 20729 cells (2 mm grid: 1868 Hz). Rule: pass at 1.3 × F6 or more, needs_fem from 1 to 1.3, fail below 1. This is a desk check with closed holes: the 1.3 margin is a guess, and the Stage 2 spectra remain the real test |
| `volume_cavity_mesh` | pass | cavity mesh (loft 68.416 + voicing pocket 0.833) = 69.2496 cm³ against the kernel's 69.2497 cm³: -0.0001 % (limit 0.5 %) |
| `volume_capped_air` | pass | capped air measured on the final mesh 70.0090 cm³ (+0.0129 %), air mesh 70.0072 cm³ (+0.0102 %), against V0 70.0000 cm³ (limit 0.5 %) |
| `booleans` | pass | 20 Booleans, all manifold, each volume change as expected (largest deviation 10.30 % of the expected change) |
| `topology` | pass | manifold True, shells 1, boundary edges 0, non-manifold edges 0, zero-length edges 0, degenerate triangles 0, self-intersections 0, genus 13 (expected 13: 12 holes, the window and the windway) |
| `voicing_hash` | pass | hash 4f9085a0c5b5; recomputed from the record: 4f9085a0c5b5 |
| `voicing_dimensions` | pass | measured on the mesh: window 8.890 × 7.937 mm, 51.70 mm² (record 8.890 × 7.937, 51.71); windway exit 1.200 × 7.937 mm, inlet 3.000 × 7.937 mm; labium 20.00°, edge 0.400 mm, offset -0.200 mm; the window area is the free opening seen along the normal (widest there: 7.937 mm) |
| `voicing_orientation` | pass | windway exit faces the labium: True; broad end at the windway: True (widest point 3.97 mm from the exit, window 8.89 mm long); window opens outward: True |
| `voicing_keepouts` | pass | inside: 0 of 3000 sample points within 10 mm of the labium are plastic; free depth below the window 28.7 mm; no tube inside the keep-out; outside: 0 points of the surface inside the 45° flare from the window rim (the plastic above the outer face stands at most 9° steep seen from the rim, 4.1 mm high; allowed up to 45°) |
| `windway_floor_lip` | pass | plastic under the windway floor at the exit: 2.53 mm (at least 0.8 mm); windway roof 2.99 mm |
| `windway_mouth_end` | pass | the pipe is open at the mouth end of the neck |
| `hole_sizes_phase4_gate` | pass | 12 holes measured on the mesh against the kernel: largest diameter error -0.0000 mm (sub2), largest chimney error +0.0061 mm (L_pinky); limit 0.05 mm |
| `shell_hole_walls` | WARN | edited shell: wall at the holes from 1.99 mm (R_thumb) to 3.15 mm (R_index); the rule's wall is 4 mm. Each hole is sized for its own wall; more than 1 mm from the rule's wall, which no test print has measured: L_ring 3.00 mm, L_thumb 1.99 mm, R_thumb 1.99 mm |
| `shell_hole_rims` | pass | edited shell: relief around the rim of a hole, against the plain skin: at most 0.19 mm (R_index); every rim is within 0.5 mm |
| `inward_tubes` | pass | sub1: length 1.000 mm (kernel 1.0), wall 1.198 mm, 28.9 mm to the opposite wall, 25.0 mm to the labium, 35.8 mm to the nearest other tube; sub2: length 5.500 mm (kernel 5.5), wall 1.198 mm, 25.2 mm to the opposite wall, 37.0 mm to the labium, 2.1 mm to the nearest other tube; R_middle: length 0.500 mm (kernel 0.5), wall 1.198 mm, 29.8 mm to the opposite wall, 40.7 mm to the labium, 2.1 mm to the nearest other tube |
| `hole_axes` | pass | largest angle between a hole axis and the cavity mesh normal: 1.25° (R_index); limit 2.0° |
| `hole_spacing` | pass | smallest edge gap 4.07 mm (sub1 to L_ring); at least 3.4 mm |
| `hole_layout` | pass | record of moves: largest move from the layout position 0.65 mm (sub2; up to 2 mm allowed); layout 'template'; sub1 slides 8.61 mm from L_ring; sub2 slides 7.81 mm from R_middle; PROPORTIONAL LAYOUT (an ergonomic change): the hand template and its offsets are 0.9565 x the millimetre template (preset value layout_scale: the body of 80 cm3 scaled to this volume); MOVED HAND (an ergonomic change): the left hand's holes moved +3.16 mm along the body (+ toward the tail) and +2.49 mm across (+ toward the far side), and turned +3.4 deg (preset values hand_shift_mm, hand_turn_deg); MOVED HAND (an ergonomic change): the right hand's holes moved -1.05 mm along the body (+ toward the tail) and -3.54 mm across (+ toward the far side), and turned -0.7 deg (preset values hand_shift_mm, hand_turn_deg); MOVED THUMB HOLE (an ergonomic change): L_thumb moved -4.01716 mm along the hand axis (+ toward the tail) and +1.14776 mm across it (preset value thumb_offsets_mm); MOVED THUMB HOLE (an ergonomic change): R_thumb moved -1.48252 mm along the hand axis (+ toward the tail) and -0.43041 mm across it (preset value thumb_offsets_mm); sub2: the slide from R_middle was lengthened from 7.17349 to 7.81 mm to keep the 3.4 mm edge gap, or 2 mm between two inward tubes (largest slide 11 mm); the hole positions are those of the base; the diameters are sized for the wall measured at each hole of the edited shell; the finger pitch is never compressed: a deck that is too short shows in the ergo_* checks |
| `hole_to_voicing` | pass | nearest hole edge to the window: L_thumb, 16.6 mm (at least 10 mm); no hole touches the voicing block or the labium ramp; the most plastic of the neck beside a rim: 0.00 mm (sub1; counted from 0.3 mm) |
| `bowl_local_plastic` | pass | no plate thinner than its region allows; narrower than 0.4 mm (ledges, not printed as plates): windway_floor 0.15 mm² down to 0.18 mm, surround 0.42 mm² down to 0.18 mm (least plate / least edge / limit: windway_floor 0.18 / 0.18 / 0.80, windway_roof 1.52 / 1.52 / 1.32, windway_roof_in_window 2.36 / 0.00 / 0.40, labium – / 0.46 / 0.33, surround 0.18 / 0.00 / 0.40 mm along the inward normals, 136138 probes 0.25 mm apart; an edge, its far surface more than 15° from parallel, is reported only); the pocket is joined to the chamber (the capped air is one piece) |
| `hole_seal_surface` | pass | every hole keeps an uncut outside around its rim (least sub1 2.0 mm of 2.0 probed; at least 0.5 mm, a provisional limit: the margin a rim keeps from the voicing) |
| `wall_thickness` | FAIL | plain wall, cavity to outside along the normal: minimum 1.999 mm, median 4.538 mm (edited shell: at least 1.32 mm, three printed walls; the base has 4.0 mm; 4407 rays). Thinnest plastic of the finished body away from the voicing and the tubes: 0.06 mm (it must be at least 0.4 mm, one extrusion line) |
| `pocket_blend` | pass | the pocket ceiling falls away behind the labium on a 12 mm radius until it meets the chamber wall: 125 of 125 directions around the labium half of the window meet it; reach 3.2 to 5.3 mm beyond the flat part. Back corners beside the windway exit: none: the pocket's back edge follows the window (pocket_back_margin_mm) |
| `ergo_finger_pitch` | WARN | finger pitch out of range: L_pinky to L_ring 16.4 mm, R_pinky to R_ring 16.4 mm. Measured: left 16.4 / 16.9 / 16.6 mm, right 16.4 / 17.1 / 17.3 mm (pinky, ring, middle, index; straight 3D distance); ok 16.5 to 20.5 mm; at the outer skin: left 17.2 / 17.5 / 18.0, right 16.6 / 17.3 / 18.4 mm |
| `ergo_hand_span` | WARN | hand span out of range: left hand 48.2 mm, right hand 48.9 mm. Measured: left 48.2 mm, right 48.9 mm (pinky to index, plan view); ok 50 to 60 mm; at the outer skin: left 50.5, right 50.0 mm |
| `ergo_arch` | pass | left ring +3.2, left middle +3.9, right ring +3.8, right middle +4.8 mm off the pinky to index line, + toward the fingertips; ok +0.5 to +7 mm |
| `ergo_hands_parallel` | pass | angle between the two hand lines +4.6° (+ = they open toward the tail); ok within ±10° |
| `ergo_hand_offset` | pass | the right-hand line is 26.7 mm nearer the player than the left-hand line; ok 18 to 28 mm. Tilt against the body axis, reported only: left line +18.9°, right line +14.3° (+ = the tail end of the line is farther from the player) |
| `ergo_index_meet` | pass | R index from L index: 26.7 mm across (toward the player), -6.8 mm along the hand axis (− = toward the bulb: the hands overlap); ok 18 to 28 mm across, -22 to +5 mm along |
| `ergo_subholes` | pass | sub1 from L_ring: 8.6 mm, +0° off the normal of the left-hand line (+8.5 mm forward, +0.0 mm toward the index); at the outer skin 9.9 mm; sub2 from R_middle: 7.8 mm, +0° off the normal of the right-hand line (+7.8 mm forward, +0.0 mm toward the index); at the outer skin 9.2 mm; ok 7 to 11 mm from the nearest finger hole, within 20° of the normal |
| `ergo_rest_space` | pass | land past the pinky holes, from the hole edge along the hand axis: bulb 12.8 mm (centre 16.4), tail 20.7 mm (centre 22.4); ok at least 10 mm |
| `ergo_hole_lean_end` | pass | lean along the hand axis toward the nearer end (− = toward the middle): L_pinky +16°, L_ring +4°, L_middle -5°, L_index -19°, R_pinky +12°, R_ring +9°, R_middle +5°, R_index -6°; ok up to 20° |
| `ergo_hole_lean_side` | pass | lean across the hand axis toward the covering hand (left hand: the far side; right hand: the player; − = away from it): L_pinky -0°, L_ring +2°, L_middle +11°, L_index +37°, R_pinky +13°, R_ring +9°, R_middle +16°, R_index +40°; ok up to 45° toward it and up to 5° away |
| `ergo_thumbs` | pass | along the hand axis, + toward the tail: R thumb -6.9 mm from R middle (ok -8 to +3), L thumb +4.2 mm from L pinky (ok +4 to +10) |

## Warnings

Soft checks (the hand layout, and the edited shell) outside their range. They are measurements to judge, not failures.

- `shell_hole_walls`: edited shell: wall at the holes from 1.99 mm (R_thumb) to 3.15 mm (R_index); the rule's wall is 4 mm. Each hole is sized for its own wall; more than 1 mm from the rule's wall, which no test print has measured: L_ring 3.00 mm, L_thumb 1.99 mm, R_thumb 1.99 mm
- `ergo_finger_pitch`: finger pitch out of range: L_pinky to L_ring 16.4 mm, R_pinky to R_ring 16.4 mm. Measured: left 16.4 / 16.9 / 16.6 mm, right 16.4 / 17.1 / 17.3 mm (pinky, ring, middle, index; straight 3D distance); ok 16.5 to 20.5 mm; at the outer skin: left 17.2 / 17.5 / 18.0, right 16.6 / 17.3 / 18.4 mm
- `ergo_hand_span`: hand span out of range: left hand 48.2 mm, right hand 48.9 mm. Measured: left 48.2 mm, right 48.9 mm (pinky to index, plan view); ok 50 to 60 mm; at the outer skin: left 50.5, right 50.0 mm

## Hand layout

Measured in the frame of the hands (`ocarina_addon/ergonomics.py`, the metrics of docs/06). The `ergo_*` checks use the hole centres **on the cavity surface**, as docs/06 did for the add-on bodies. The column *at the outer skin* gives the same number 4 mm further out along each hole axis, where the fingers are; the hole axes spread outward, so it is larger. It decides nothing.

| Quantity | On the cavity surface (checked) | At the outer skin |
| --- | --- | --- |
| Left hand, pinky → ring → middle → index, straight 3D distance | 16.4 / 16.9 / 16.6 mm | 17.2 / 17.5 / 18.0 mm |
| Right hand, pinky → ring → middle → index, straight 3D distance | 16.4 / 17.1 / 17.3 mm | 16.6 / 17.3 / 18.4 mm |
| Hand span pinky to index, left / right (plan view) | 48.2 / 48.9 mm | 50.5 / 50.0 mm |
| Pinky to pinky (plan view) | 94.1 mm | 96.1 mm |
| Arch, ring and middle: left / right | 3.2, 3.9 / 3.8, 4.8 mm | 3.8, 4.7 / 4.6, 5.6 mm |
| Angle between the hand lines | 4.6° | 5.2° |
| Right-hand line nearer the player by | 26.7 mm | 31.2 mm |
| R index from L index: across / along the hand axis | 26.7 / -6.8 mm | 31.2 / -9.4 mm |
| sub1: nearest finger hole, distance, off the normal of that hand line | L_ring, 8.61 mm, 0° | L_ring, 9.89 mm, -5° |
| sub2: nearest finger hole, distance, off the normal of that hand line | R_middle, 7.81 mm, 0° | R_middle, 9.19 mm, -4° |
| L thumb from L pinky / R thumb from R middle, along the hand axis | 4.2 / -6.9 mm | 4.5 / -6.4 mm |
| Body end from the pinky hole centre, bulb / tail (plan view, along the hand axis) | 16.4 / 22.4 mm | – |
| The same from the hole edge (the rest space) | 12.8 / 20.7 mm | – |

Lean of each finger hole (angle of the hole axis against the normal of the finger face). *Toward the end*: along the hand axis toward the nearer end of the body. *Toward the hand*: across the hand axis toward the hand that covers the hole (left hand: the far side; right hand: the player).

| Hole | Total lean | Toward the end | Toward the hand | Mostly toward |
| --- | --- | --- | --- | --- |
| L_pinky | 16° | +16° | -0° | bulb |
| L_ring | 5° | +4° | +2° | bulb |
| L_middle | 12° | -5° | +11° | far |
| L_index | 40° | -19° | +37° | far |
| R_pinky | 17° | +12° | +13° | player |
| R_ring | 13° | +9° | +9° | player |
| R_middle | 17° | +5° | +16° | player |
| R_index | 40° | -6° | +40° | player |

Layout record: kind `template`; sub1 slides 8.61 mm from L_ring (preset 8.60819 mm); sub2 slides 7.81 mm from R_middle (preset 7.17349 mm); smallest planned gaps sub1–L_ring 4.07, sub2–R_middle 4.76, L_ring–L_pinky 9.73, L_ring–L_middle 10.34, L_middle–L_index 10.54 mm.
- PROPORTIONAL LAYOUT (an ergonomic change): the hand template and its offsets are 0.9565 x the millimetre template (preset value layout_scale: the body of 80 cm3 scaled to this volume)
- MOVED HAND (an ergonomic change): the left hand's holes moved +3.16 mm along the body (+ toward the tail) and +2.49 mm across (+ toward the far side), and turned +3.4 deg (preset values hand_shift_mm, hand_turn_deg)
- MOVED HAND (an ergonomic change): the right hand's holes moved -1.05 mm along the body (+ toward the tail) and -3.54 mm across (+ toward the far side), and turned -0.7 deg (preset values hand_shift_mm, hand_turn_deg)
- MOVED THUMB HOLE (an ergonomic change): L_thumb moved -4.01716 mm along the hand axis (+ toward the tail) and +1.14776 mm across it (preset value thumb_offsets_mm)
- MOVED THUMB HOLE (an ergonomic change): R_thumb moved -1.48252 mm along the hand axis (+ toward the tail) and -0.43041 mm across it (preset value thumb_offsets_mm)
- sub2: the slide from R_middle was lengthened from 7.17349 to 7.81 mm to keep the 3.4 mm edge gap, or 2 mm between two inward tubes (largest slide 11 mm)
- the hole positions are those of the base; the diameters are sized for the wall measured at each hole of the edited shell

## Volumes

- Cavity mesh: loft 68.4163 cm³ + voicing pocket 0.8334 cm³ = 69.2496 cm³; kernel target 69.2497 cm³.
- Capped air: 70.0090 cm³ measured on the STL by column integration (0.25 mm grid), 70.0072 cm³ as the air mesh; target 70.0000 cm³ (kernel V0 70.0000 cm³, volume factor 1). Kernel bookkeeping: 0.863 cm³ of air in the holes, 0.113 cm³ of tube wall.
- Plastic volume of the body 61.97 cm³. Air with the window throat (FEM export) 70.2140 cm³.
- Exported air files: capped 70.0072 cm³ (manifold True, shells 1); with throat 70.2140 cm³ (manifold True).
- Cavity-mode desk check: first mode 1902 Hz, second 3254 Hz, top note 1396.9 Hz, speed of sound 347.3 m/s; voxel volume 69.96 cm³ on the 1.5 mm grid; numpy 2.5.5, scipy 1.18.1, python 3.12.16.

## Booleans

| Step | Solver | Volume change mm³ | Expected mm³ | Manifold |
| --- | --- | --- | --- | --- |
| shell + neck | MANIFOLD | +8910.29 | between -0 and +23296 | yes |
| cavity + voicing pocket (air) | MANIFOLD | +833.39 | between +0 and +1190 | yes |
| envelope - cavity air | MANIFOLD | -69249.64 | -69249.64 | yes |
| tube sub1 | MANIFOLD | +22.36 | +23.54 | yes |
| tube sub2 | MANIFOLD | +128.22 | +129.39 | yes |
| tube R_middle | MANIFOLD | +10.35 | +11.54 | yes |
| hole sub1 | MANIFOLD | -29.73 | -29.86 | yes |
| hole sub2 | MANIFOLD | -63.10 | -63.22 | yes |
| hole R_pinky | MANIFOLD | -28.25 | -28.17 | yes |
| hole R_ring | MANIFOLD | -38.25 | -38.18 | yes |
| hole R_middle | MANIFOLD | -25.07 | -25.19 | yes |
| hole R_index | MANIFOLD | -66.29 | -66.11 | yes |
| hole L_ring | MANIFOLD | -84.97 | -84.79 | yes |
| hole L_middle | MANIFOLD | -118.76 | -118.42 | yes |
| hole L_index | MANIFOLD | -60.17 | -60.03 | yes |
| hole L_thumb | MANIFOLD | -113.00 | -112.22 | yes |
| hole R_thumb | MANIFOLD | -164.16 | -162.81 | yes |
| hole L_pinky | MANIFOLD | -126.69 | -126.02 | yes |
| window throat + labium ramp | MANIFOLD | -1303.25 | -1303.66 | yes |
| windway | MANIFOLD | -805.05 | -806.50 | yes |

## Voicing, measured on the mesh

| Quantity | Measured | Voicing record |
| --- | --- | --- |
| Window length (windway exit to labium) | 8.890 mm | 8.890 mm |
| Window width (broad end) | 7.937 mm | 7.937 mm |
| Window area | 51.70 mm² | 51.71 mm² |
| Widest point, from the windway exit | 3.969 mm | 3.969 mm |
| Windway exit height × width | 1.200 × 7.937 mm | 1.200 × 7.937 mm |
| Windway inlet height × width | 3.000 × 7.937 mm | 3.000 × 7.937 mm |
| Labium ramp angle | 20.00° | 20.00° |
| Labium edge thickness | 0.400 mm | 0.400 mm |
| Labium edge against the windway centre line | -0.200 mm | -0.200 mm |
| Windway roof thickness / floor lip at the exit | 2.99 / 2.53 mm | – |
| Free depth below the window (keep-out 10 mm) | 28.7 mm | – |
| Neck: mouth end width × depth; width × depth where it meets the body | 12.7 × 9.3 mm; 36.3 × 24.9 mm (at least 1.2 mm of plastic around the pipe) | – |
| Pocket blend: reach beyond the flat part until it meets the chamber wall | 3.2 to 5.3 mm (125 of 125 directions end on it) | radius 12 mm |
| Plastic above the outer face, seen from the window rim (keep-out flare 45°) | at most 9.2° steep, 4.1 mm high | at most 45° |

## Holes, measured on the mesh

Diameter: from the area of the bore in a slice at mid wall. Chimney: a ray along the hole axis through the wall before the hole is cut (doc 02, Phase 4 step 5). Bore wall: mean length of the cut bore wall in the final mesh (it is a little longer than the axis chimney on a curved wall). Axis: angle between the bore axis and the normal of the cavity mesh.

| Hole | Deck | d kernel | d measured | Error | Chimney kernel | Chimney measured | Error | Bore wall | Tube | Axis ° | Moved | Nearest gap | To window | To ramp |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sub1 | top | 3.079 | 3.079 | -0.0000 | 4.01 | 4.003 | -0.0000 | 3.98 | 1.00 mm, wall 1.20 | 0.08 | 0.00 | 4.07 (L_ring) | 32.6 | 32.6 |
| sub2 | top | 3.077 | 3.077 | -0.0000 | 8.50 | 8.501 | -0.0000 | 8.47 | 5.50 mm, wall 1.20 | 1.06 | 0.65 | 4.76 (R_middle) | 45.7 | 40.7 |
| R_pinky | top | 3.455 | 3.455 | +0.0000 | 3.00 | 3.005 | +0.0017 | 3.02 | – | 0.08 | 0.00 | 12.62 (R_ring) | 69.0 | 61.6 |
| R_ring | top | 4.025 | 4.025 | +0.0000 | 3.00 | 3.002 | +0.0005 | 3.01 | – | 1.04 | 0.00 | 12.62 (R_pinky) | 56.0 | 49.6 |
| R_middle | top | 3.025 | 3.025 | +0.0000 | 3.51 | 3.501 | -0.0000 | 3.48 | 0.50 mm, wall 1.20 | 0.10 | 0.00 | 4.76 (sub2) | 44.4 | 40.0 |
| R_index | top | 5.172 | 5.172 | -0.0000 | 3.15 | 3.141 | +0.0026 | 3.17 | – | 1.25 | 0.00 | 13.19 (R_middle) | 31.2 | 30.4 |
| L_ring | top | 6.000 | 6.000 | +0.0000 | 3.00 | 3.000 | +0.0045 | 3.01 | – | 0.46 | 0.00 | 4.07 (sub1) | 35.0 | 34.2 |
| L_middle | top | 7.089 | 7.089 | -0.0000 | 3.00 | 3.001 | +0.0047 | 3.02 | – | 0.32 | 0.00 | 10.34 (L_ring) | 35.8 | 35.5 |
| L_index | top | 4.934 | 4.934 | -0.0000 | 3.14 | 3.134 | +0.0044 | 3.16 | – | 0.74 | 0.00 | 10.54 (L_middle) | 41.0 | 36.5 |
| L_thumb | bottom | 8.468 | 8.468 | -0.0000 | 1.99 | 2.000 | +0.0000 | 2.01 | – | 0.36 | 0.00 | 22.27 (L_pinky) | 16.6 | 6.9 |
| R_thumb | bottom | 10.202 | 10.202 | +0.0000 | 1.99 | 2.000 | -0.0000 | 2.02 | – | 0.87 | 0.00 | 23.75 (L_index) | 21.4 | 11.6 |
| L_pinky | top | 7.311 | 7.311 | +0.0000 | 3.00 | 3.004 | +0.0061 | 3.03 | – | 0.44 | 0.00 | 9.73 (L_ring) | 37.8 | 34.0 |

All lengths in millimetres.

## Edited shell (shell-edit build, prototype)

The outer shell (92244 triangles, 125.17 cm³ solid) and the neck (4736 triangles) were edited after the add-on made them, and this body was cut out of them. The chamber, the voicing and the hole positions are the add-on's. The wall at each hole was measured on the edited shell and each hole was sized for it, in 2 sizing rounds; the chamber was solved again so that the capped air is still V0 (chamber 69.250 cm³; 68.469 cm³ on the base).

*Wall*: the rule's wall (4 mm) plus the mean of what the edit added over the hole. *On the axis*: the edited shell along the hole axis. *Rim relief*: how much the added plastic varies around the rim.

| Hole | Wall | Added by the edit | On the axis | Rim relief | d on the base | d cut | Change |
| --- | --- | --- | --- | --- | --- | --- | --- |
| sub1 | 3.009 | -0.991 | 3.003 | 0.01 | 3.077 | 3.079 | +0.003 |
| sub2 | 3.001 | -0.999 | 3.001 | 0.00 | 3.077 | 3.077 | +0.000 |
| R_pinky | 3.005 | -0.995 | 3.004 | 0.01 | 3.818 | 3.455 | -0.363 |
| R_ring | 3.001 | -0.999 | 3.001 | 0.01 | 4.428 | 4.025 | -0.403 |
| R_middle | 3.005 | -0.995 | 3.001 | 0.01 | 3.176 | 3.025 | -0.151 |
| R_index | 3.146 | -0.854 | 3.139 | 0.19 | 5.563 | 5.172 | -0.391 |
| L_ring | 2.999 | -1.001 | 2.995 | 0.01 | 6.503 | 6.000 | -0.503 |
| L_middle | 3.000 | -1.000 | 2.996 | 0.01 | 7.627 | 7.089 | -0.538 |
| L_index | 3.138 | -0.862 | 3.130 | 0.17 | 5.305 | 4.934 | -0.370 |
| L_thumb | 1.994 | -2.006 | 2.000 | 0.02 | 9.741 | 8.468 | -1.273 |
| R_thumb | 1.993 | -2.007 | 2.000 | 0.03 | 11.491 | 10.202 | -1.288 |
| L_pinky | 3.002 | -0.998 | 2.997 | 0.02 | 7.787 | 7.311 | -0.476 |

All lengths in millimetres.

## Wall and topology

- Plain wall (cavity to outside along the normal, 4407 rays): minimum 1.999 mm, median 4.538 mm.
- Thinnest plastic of the finished body away from the voicing and the tubes (6000 rays): 0.06 mm at (14.9, -10.6, 9.2).
- Topology of the STL: 350062 triangles, manifold True, shells 1, boundary edges 0, non-manifold edges 0, zero-length edges 0, degenerate triangles 0, self-intersections 0, genus 13.

