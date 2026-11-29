# Geometry check: P4-bowl-sculpt-70

Written by `tools/geometry_check.py -- body P4-bowl-sculpt 70`. Every measured number comes from the STL file `addon_out/P4-bowl-sculpt-70/P4-bowl-sculpt-70.stl`, read back from disk (319374 triangles).

Result: **no unexpected failure**; 4 warnings (soft checks, never failures): shell_hole_walls, ergo_finger_pitch, ergo_hand_span, ergo_thumbs. Build and check time 168 s.

- Preset P4-bowl-sculpt, V0 70.00 cm³, voice rating soft, holes cut at the `print` diameters.
- Voicing hash `89da8e7209ce`: teardrop window 8.89 × 7.94 mm, 51.71 mm², windway exit 1.20 × 7.94 mm, W/h 7.41.
- Build (in the hash): ellipse cut, 3 mm per side, opened into a round bowl 29.06 x 24.00 mm (xw -2 to 22), set 2.2 mm deep, shelf 0°; windway +4° against the body; cone neck, its outer flank along the pipe; pocket blend 12 mm. **Prototype settings that are not in the voicing hash:** neck_base_width_mm = 36.3457, neck_base_depth_mm = 24.8681, neck_side_wall_mm = 2.39116, neck_cover_mm = 3.15634, neck_depth_exponent = 1.5, neck_width_exponent = 1.5, neck_floor_mm = 3.15634, neck_tilt_deg = 0, pocket_back_margin_mm = 0.05.
- **Round bowl (an option, not the rule; window_cut `bowl`, in the hash):** measured 1.45 mm deep, 4.24 mm of plastic under it, 2.07 mm over the windway's roof, the window's walls kept exactly to 2.52 mm; the hole at the bowl's floor xw 0.00 to 17.66, y -7.41 to +7.52 mm; cutter 2877.5 mm³.
- **The window's throat with the bowl** (kernel, pre-calibration, η_w prior): effective wall t_eff 2.298 mm to the rule's outer face, 2.305 mm to the bowl's rim (z 4.06 mm); the rule's ellipse cut alone 2.342 mm; the kernel takes the wall, 4 mm. The kernel's V0 for this window with each: 83.56, 83.48, 83.14 and 70.00 cm³.
- **Uneven wall (an option of the shell-edit build):** 3.00 mm on the finger deck to 6.00 mm on the thumb face (wall_front_less_mm 1, wall_back_more_mm 2, refined within 30, 24 mm of the window); shell 122.44 cm³ solid (116.90 cm³ with the rule's wall).
- **Partitions (thumb_partitions, after US 7,799,980 B1 and the Spencer workshop photos):** two walls across the thumb-face half where the pockets meet: a round crest 3 mm thick at the top and 5 mm at the floor, on concave flanks (radius 0.65 x the wall's height, at most 10 mm) sweeping into the floor and up the side walls, a round bowl rising from each thumb hole's rim and one from the labium's keep-out to the crest, blended smoothly; their height solved at 23.3 % of the chamber's height so that they take back 1.383 cm³ (the pockets' air); the share of the section is the wall with its flanks on its centre plane: beside L_thumb at x -14.6 mm, top 6.0 mm (floor -0.9, roof 28.5), flanks 4.4 mm, 17 % of the section, 11.9 mm from the labium; beside R_thumb at x +15.7 mm, top 6.7 mm (floor 0.2, roof 28.1), flanks 4.2 mm, 19 % of the section, 12.3 mm from the labium.
- **Thumb patches inside (an option of the shell-edit build):** the chamber pushed out around each thumb hole so that 2 mm of plastic is left within L_thumb 6.4, R_thumb 7.2 mm of the hole's centre (the hole's radius and 1.5 mm), fading back over 4 mm; the outside is not touched (thumb_patch_wall_mm, thumb_patch_radius_mm). The chamber's change +2.162 cm³, pockets deepest at the holes (L_thumb 3.99 mm, R_thumb 3.99 mm); the partitions took that air back, the loft held at the shell's scale, so the capped air stays V0 (loft scale 1.26430, internal length 126.43 mm).
- **MOVED THUMB HOLE (an ergonomic change):** L_thumb moved -6.9822 mm along the hand axis (+ toward the tail) and +0 mm across it (preset value `thumb_offsets_mm`).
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
| `cavity_mode_computed` | pass | first cavity mode of the capped air mesh (P4-bowl-sculpt-70_air_capped.stl; holes and window closed): 1910 Hz = 1.37 × F6 on a 1.5 mm grid of 20736 cells (2 mm grid: 1898 Hz). Rule: pass at 1.3 × F6 or more, needs_fem from 1 to 1.3, fail below 1. This is a desk check with closed holes: the 1.3 margin is a guess, and the Stage 2 spectra remain the real test |
| `volume_cavity_mesh` | pass | cavity mesh (loft 68.420 + voicing pocket 0.828) = 69.2479 cm³ against the kernel's 69.2480 cm³: -0.0002 % (limit 0.5 %) |
| `volume_capped_air` | pass | capped air measured on the final mesh 70.0089 cm³ (+0.0127 %), air mesh 70.0074 cm³ (+0.0106 %), against V0 70.0000 cm³ (limit 0.5 %) |
| `booleans` | pass | 20 Booleans, all manifold, each volume change as expected (largest deviation 10.88 % of the expected change) |
| `topology` | pass | manifold True, shells 1, boundary edges 0, non-manifold edges 0, zero-length edges 0, degenerate triangles 0, self-intersections 0, genus 13 (expected 13: 12 holes, the window and the windway) |
| `voicing_hash` | pass | hash 89da8e7209ce; recomputed from the record: 89da8e7209ce |
| `voicing_dimensions` | pass | measured on the mesh: window 8.890 × 7.937 mm, 51.70 mm² (record 8.890 × 7.937, 51.71); windway exit 1.200 × 7.937 mm, inlet 3.000 × 7.937 mm; labium 20.00°, edge 0.400 mm, offset -0.200 mm; the window area is the free opening seen along the normal (widest there: 7.937 mm) |
| `voicing_orientation` | pass | windway exit faces the labium: True; broad end at the windway: True (widest point 3.97 mm from the exit, window 8.89 mm long); window opens outward: True |
| `voicing_keepouts` | pass | inside: 0 of 3000 sample points within 10 mm of the labium are plastic; free depth below the window 28.6 mm; no tube inside the keep-out; outside: 0 points of the surface inside the 45° flare from the window rim (the plastic above the outer face stands at most 9° steep seen from the rim, 4.1 mm high; allowed up to 45°) |
| `windway_floor_lip` | pass | plastic under the windway floor at the exit: 2.54 mm (at least 0.8 mm); windway roof 2.99 mm |
| `windway_mouth_end` | pass | the pipe is open at the mouth end of the neck |
| `hole_sizes_phase4_gate` | pass | 12 holes measured on the mesh against the kernel: largest diameter error +0.0000 mm (R_thumb), largest chimney error +0.0062 mm (L_index); limit 0.05 mm |
| `shell_hole_walls` | WARN | edited shell: wall at the holes from 1.99 mm (R_thumb) to 3.18 mm (R_index); the rule's wall is 4 mm. Each hole is sized for its own wall; more than 1 mm from the rule's wall, which no test print has measured: L_ring 3.00 mm, L_thumb 1.99 mm, R_thumb 1.99 mm, L_pinky 3.00 mm |
| `shell_hole_rims` | pass | edited shell: relief around the rim of a hole, against the plain skin: at most 0.23 mm (R_index); every rim is within 0.5 mm |
| `inward_tubes` | pass | sub1: length 1.000 mm (kernel 1.0), wall 1.198 mm, 29.3 mm to the opposite wall, 25.2 mm to the labium, 35.9 mm to the nearest other tube; sub2: length 5.500 mm (kernel 5.5), wall 1.198 mm, 23.0 mm to the opposite wall, 36.3 mm to the labium, 2.1 mm to the nearest other tube; R_middle: length 0.500 mm (kernel 0.5), wall 1.198 mm, 27.5 mm to the opposite wall, 40.0 mm to the labium, 2.1 mm to the nearest other tube |
| `hole_axes` | pass | largest angle between a hole axis and the cavity mesh normal: 0.94° (R_middle); limit 2.0° |
| `hole_spacing` | pass | smallest edge gap 4.07 mm (sub1 to L_ring); at least 3.4 mm |
| `hole_layout` | pass | record of moves: largest move from the layout position 0.67 mm (sub2; up to 2 mm allowed); layout 'template'; sub1 slides 8.61 mm from L_ring; sub2 slides 7.84 mm from R_middle; PROPORTIONAL LAYOUT (an ergonomic change): the hand template and its offsets are 0.9565 x the millimetre template (preset value layout_scale: the body of 80 cm3 scaled to this volume); MOVED HAND (an ergonomic change): the left hand's holes moved +3.16 mm along the body (+ toward the tail) and +2.49 mm across (+ toward the far side), and turned +3.4 deg (preset values hand_shift_mm, hand_turn_deg); MOVED HAND (an ergonomic change): the right hand's holes moved -1.05 mm along the body (+ toward the tail) and -3.54 mm across (+ toward the far side), and turned -0.7 deg (preset values hand_shift_mm, hand_turn_deg); MOVED THUMB HOLE (an ergonomic change): L_thumb moved -6.9822 mm along the hand axis (+ toward the tail) and +0 mm across it (preset value thumb_offsets_mm); sub2: the slide from R_middle was lengthened from 7.17349 to 7.84 mm to keep the 3.4 mm edge gap, or 2 mm between two inward tubes (largest slide 11 mm); the hole positions are those of the base; the diameters are sized for the wall measured at each hole of the edited shell; the finger pitch is never compressed: a deck that is too short shows in the ergo_* checks |
| `hole_to_voicing` | pass | nearest hole edge to the window: L_thumb, 18.7 mm (at least 10 mm); no hole touches the voicing block or the labium ramp; the most plastic of the neck beside a rim: 0.00 mm (R_index; counted from 0.3 mm) |
| `bowl_local_plastic` | pass | no plate thinner than its region allows; narrower than 0.4 mm (ledges, not printed as plates): windway_floor 0.15 mm² down to 0.18 mm, surround 0.41 mm² down to 0.18 mm (least plate / least edge / limit: windway_floor 0.18 / 0.18 / 0.80, windway_roof 1.54 / 1.54 / 1.32, windway_roof_in_window 2.50 / 0.00 / 0.40, labium – / 0.46 / 0.33, surround 0.18 / 0.00 / 0.40 mm along the inward normals, 111742 probes 0.25 mm apart; an edge, its far surface more than 15° from parallel, is reported only); the pocket is joined to the chamber (the capped air is one piece) |
| `hole_seal_surface` | pass | every hole keeps an uncut outside around its rim (least sub1 2.0 mm of 2.0 probed; at least 0.5 mm, a provisional limit: the margin a rim keeps from the voicing) |
| `wall_thickness` | pass | plain wall, cavity to outside along the normal: minimum 1.999 mm, median 4.340 mm (edited shell: at least 1.32 mm, three printed walls; the base has 4.0 mm; 4383 rays). Thinnest plastic of the finished body away from the voicing and the tubes: 1.77 mm (it must be at least 0.4 mm, one extrusion line) |
| `pocket_blend` | pass | the pocket ceiling falls away behind the labium on a 12 mm radius until it meets the chamber wall: 125 of 125 directions around the labium half of the window meet it; reach 2.8 to 5.2 mm beyond the flat part. Back corners beside the windway exit: none: the pocket's back edge follows the window (pocket_back_margin_mm) |
| `ergo_finger_pitch` | WARN | finger pitch out of range: L_pinky to L_ring 16.4 mm, R_pinky to R_ring 16.4 mm. Measured: left 16.4 / 16.9 / 16.7 mm, right 16.4 / 17.1 / 17.2 mm (pinky, ring, middle, index; straight 3D distance); ok 16.5 to 20.5 mm; at the outer skin: left 16.8 / 17.5 / 18.2, right 16.6 / 17.3 / 18.3 mm |
| `ergo_hand_span` | WARN | hand span out of range: left hand 48.2 mm, right hand 48.7 mm. Measured: left 48.2 mm, right 48.7 mm (pinky to index, plan view); ok 50 to 60 mm; at the outer skin: left 50.3, right 49.7 mm |
| `ergo_arch` | pass | left ring +3.2, left middle +3.8, right ring +3.8, right middle +4.7 mm off the pinky to index line, + toward the fingertips; ok +0.5 to +7 mm |
| `ergo_hands_parallel` | pass | angle between the two hand lines +4.6° (+ = they open toward the tail); ok within ±10° |
| `ergo_hand_offset` | pass | the right-hand line is 26.5 mm nearer the player than the left-hand line; ok 18 to 28 mm. Tilt against the body axis, reported only: left line +18.8°, right line +14.2° (+ = the tail end of the line is farther from the player) |
| `ergo_index_meet` | pass | R index from L index: 26.5 mm across (toward the player), -6.7 mm along the hand axis (− = toward the bulb: the hands overlap); ok 18 to 28 mm across, -22 to +5 mm along |
| `ergo_subholes` | pass | sub1 from L_ring: 8.6 mm, +0° off the normal of the left-hand line (+8.5 mm forward, +0.0 mm toward the index); at the outer skin 9.9 mm; sub2 from R_middle: 7.8 mm, +0° off the normal of the right-hand line (+7.8 mm forward, +0.0 mm toward the index); at the outer skin 9.3 mm; ok 7 to 11 mm from the nearest finger hole, within 20° of the normal |
| `ergo_rest_space` | pass | land past the pinky holes, from the hole edge along the hand axis: bulb 18.1 mm (centre 21.8), tail 16.0 mm (centre 17.7); ok at least 10 mm |
| `ergo_hole_lean_end` | pass | lean along the hand axis toward the nearer end (− = toward the middle): L_pinky +9°, L_ring +3°, L_middle -6°, L_index -23°, R_pinky +12°, R_ring +10°, R_middle +6°, R_index -4°; ok up to 20° |
| `ergo_hole_lean_side` | pass | lean across the hand axis toward the covering hand (left hand: the far side; right hand: the player; − = away from it): L_pinky -2°, L_ring +1°, L_middle +10°, L_index +39°, R_pinky +15°, R_ring +10°, R_middle +17°, R_index +43°; ok up to 45° toward it and up to 5° away |
| `ergo_thumbs` | WARN | L thumb +1.2 mm from L pinky. Measured: along the hand axis, + toward the tail: R thumb -5.3 mm from R middle (ok -8 to +3), L thumb +1.2 mm from L pinky (ok +4 to +10) |

## Warnings

Soft checks (the hand layout, and the edited shell) outside their range. They are measurements to judge, not failures.

- `shell_hole_walls`: edited shell: wall at the holes from 1.99 mm (R_thumb) to 3.18 mm (R_index); the rule's wall is 4 mm. Each hole is sized for its own wall; more than 1 mm from the rule's wall, which no test print has measured: L_ring 3.00 mm, L_thumb 1.99 mm, R_thumb 1.99 mm, L_pinky 3.00 mm
- `ergo_finger_pitch`: finger pitch out of range: L_pinky to L_ring 16.4 mm, R_pinky to R_ring 16.4 mm. Measured: left 16.4 / 16.9 / 16.7 mm, right 16.4 / 17.1 / 17.2 mm (pinky, ring, middle, index; straight 3D distance); ok 16.5 to 20.5 mm; at the outer skin: left 16.8 / 17.5 / 18.2, right 16.6 / 17.3 / 18.3 mm
- `ergo_hand_span`: hand span out of range: left hand 48.2 mm, right hand 48.7 mm. Measured: left 48.2 mm, right 48.7 mm (pinky to index, plan view); ok 50 to 60 mm; at the outer skin: left 50.3, right 49.7 mm
- `ergo_thumbs`: L thumb +1.2 mm from L pinky. Measured: along the hand axis, + toward the tail: R thumb -5.3 mm from R middle (ok -8 to +3), L thumb +1.2 mm from L pinky (ok +4 to +10)

## Hand layout

Measured in the frame of the hands (`ocarina_addon/ergonomics.py`, the metrics of docs/06). The `ergo_*` checks use the hole centres **on the cavity surface**, as docs/06 did for the add-on bodies. The column *at the outer skin* gives the same number 4 mm further out along each hole axis, where the fingers are; the hole axes spread outward, so it is larger. It decides nothing.

| Quantity | On the cavity surface (checked) | At the outer skin |
| --- | --- | --- |
| Left hand, pinky → ring → middle → index, straight 3D distance | 16.4 / 16.9 / 16.7 mm | 16.8 / 17.5 / 18.2 mm |
| Right hand, pinky → ring → middle → index, straight 3D distance | 16.4 / 17.1 / 17.2 mm | 16.6 / 17.3 / 18.3 mm |
| Hand span pinky to index, left / right (plan view) | 48.2 / 48.7 mm | 50.3 / 49.7 mm |
| Pinky to pinky (plan view) | 94.0 mm | 95.6 mm |
| Arch, ring and middle: left / right | 3.2, 3.8 / 3.8, 4.7 mm | 3.8, 4.6 / 4.7, 5.6 mm |
| Angle between the hand lines | 4.6° | 5.3° |
| Right-hand line nearer the player by | 26.5 mm | 31.2 mm |
| R index from L index: across / along the hand axis | 26.5 / -6.7 mm | 31.2 / -9.4 mm |
| sub1: nearest finger hole, distance, off the normal of that hand line | L_ring, 8.61 mm, 0° | L_ring, 9.88 mm, -5° |
| sub2: nearest finger hole, distance, off the normal of that hand line | R_middle, 7.84 mm, 0° | R_middle, 9.31 mm, -4° |
| L thumb from L pinky / R thumb from R middle, along the hand axis | 1.2 / -5.3 mm | 1.1 / -4.6 mm |
| Body end from the pinky hole centre, bulb / tail (plan view, along the hand axis) | 21.8 / 17.7 mm | – |
| The same from the hole edge (the rest space) | 18.1 / 16.0 mm | – |

Lean of each finger hole (angle of the hole axis against the normal of the finger face). *Toward the end*: along the hand axis toward the nearer end of the body. *Toward the hand*: across the hand axis toward the hand that covers the hole (left hand: the far side; right hand: the player).

| Hole | Total lean | Toward the end | Toward the hand | Mostly toward |
| --- | --- | --- | --- | --- |
| L_pinky | 10° | +9° | -2° | bulb |
| L_ring | 3° | +3° | +1° | bulb |
| L_middle | 12° | -6° | +10° | far |
| L_index | 42° | -23° | +39° | far |
| R_pinky | 19° | +12° | +15° | player |
| R_ring | 14° | +10° | +10° | player |
| R_middle | 18° | +6° | +17° | player |
| R_index | 43° | -4° | +43° | player |

Layout record: kind `template`; sub1 slides 8.61 mm from L_ring (preset 8.60819 mm); sub2 slides 7.84 mm from R_middle (preset 7.17349 mm); smallest planned gaps sub1–L_ring 4.07, sub2–R_middle 4.78, L_ring–L_pinky 9.74, L_ring–L_middle 10.36, L_middle–L_index 10.64 mm.
- PROPORTIONAL LAYOUT (an ergonomic change): the hand template and its offsets are 0.9565 x the millimetre template (preset value layout_scale: the body of 80 cm3 scaled to this volume)
- MOVED HAND (an ergonomic change): the left hand's holes moved +3.16 mm along the body (+ toward the tail) and +2.49 mm across (+ toward the far side), and turned +3.4 deg (preset values hand_shift_mm, hand_turn_deg)
- MOVED HAND (an ergonomic change): the right hand's holes moved -1.05 mm along the body (+ toward the tail) and -3.54 mm across (+ toward the far side), and turned -0.7 deg (preset values hand_shift_mm, hand_turn_deg)
- MOVED THUMB HOLE (an ergonomic change): L_thumb moved -6.9822 mm along the hand axis (+ toward the tail) and +0 mm across it (preset value thumb_offsets_mm)
- sub2: the slide from R_middle was lengthened from 7.17349 to 7.84 mm to keep the 3.4 mm edge gap, or 2 mm between two inward tubes (largest slide 11 mm)
- the hole positions are those of the base; the diameters are sized for the wall measured at each hole of the edited shell

## Volumes

- Cavity mesh: loft 68.4199 cm³ + voicing pocket 0.8280 cm³ = 69.2479 cm³; kernel target 69.2480 cm³.
- Capped air: 70.0089 cm³ measured on the STL by column integration (0.25 mm grid), 70.0074 cm³ as the air mesh; target 70.0000 cm³ (kernel V0 70.0000 cm³, volume factor 1). Kernel bookkeeping: 0.865 cm³ of air in the holes, 0.113 cm³ of tube wall.
- Plastic volume of the body 59.66 cm³. Air with the window throat (FEM export) 70.2142 cm³.
- Exported air files: capped 70.0074 cm³ (manifold True, shells 1); with throat 70.2142 cm³ (manifold True).
- Cavity-mode desk check: first mode 1910 Hz, second 3264 Hz, top note 1396.9 Hz, speed of sound 347.3 m/s; voxel volume 69.98 cm³ on the 1.5 mm grid; numpy 2.5.5, scipy 1.18.1, python 3.12.16.

## Booleans

| Step | Solver | Volume change mm³ | Expected mm³ | Manifold |
| --- | --- | --- | --- | --- |
| shell + neck | MANIFOLD | +8972.75 | between -0 and +23296 | yes |
| cavity + voicing pocket (air) | MANIFOLD | +827.99 | between +0 and +1151 | yes |
| envelope - cavity air | MANIFOLD | -69247.88 | -69247.88 | yes |
| tube sub1 | MANIFOLD | +22.30 | +23.54 | yes |
| tube sub2 | MANIFOLD | +128.18 | +129.39 | yes |
| tube R_middle | MANIFOLD | +10.28 | +11.54 | yes |
| hole sub1 | MANIFOLD | -29.70 | -29.84 | yes |
| hole sub2 | MANIFOLD | -63.11 | -63.23 | yes |
| hole R_pinky | MANIFOLD | -28.34 | -28.21 | yes |
| hole R_ring | MANIFOLD | -38.29 | -38.19 | yes |
| hole R_middle | MANIFOLD | -25.10 | -25.21 | yes |
| hole R_index | MANIFOLD | -67.47 | -67.26 | yes |
| hole L_ring | MANIFOLD | -84.96 | -84.79 | yes |
| hole L_middle | MANIFOLD | -118.78 | -118.42 | yes |
| hole L_index | MANIFOLD | -61.12 | -60.95 | yes |
| hole L_thumb | MANIFOLD | -112.99 | -112.26 | yes |
| hole R_thumb | MANIFOLD | -164.21 | -162.59 | yes |
| hole L_pinky | MANIFOLD | -126.24 | -125.76 | yes |
| window throat + labium ramp | MANIFOLD | -938.38 | -938.78 | yes |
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
| Windway roof thickness / floor lip at the exit | 2.99 / 2.54 mm | – |
| Free depth below the window (keep-out 10 mm) | 28.6 mm | – |
| Neck: mouth end width × depth; width × depth where it meets the body | 12.7 × 9.3 mm; 36.3 × 24.9 mm (at least 1.2 mm of plastic around the pipe) | – |
| Pocket blend: reach beyond the flat part until it meets the chamber wall | 2.8 to 5.2 mm (125 of 125 directions end on it) | radius 12 mm |
| Plastic above the outer face, seen from the window rim (keep-out flare 45°) | at most 9.1° steep, 4.1 mm high | at most 45° |

## Holes, measured on the mesh

Diameter: from the area of the bore in a slice at mid wall. Chimney: a ray along the hole axis through the wall before the hole is cut (doc 02, Phase 4 step 5). Bore wall: mean length of the cut bore wall in the final mesh (it is a little longer than the axis chimney on a curved wall). Axis: angle between the bore axis and the normal of the cavity mesh.

| Hole | Deck | d kernel | d measured | Error | Chimney kernel | Chimney measured | Error | Bore wall | Tube | Axis ° | Moved | Nearest gap | To window | To ramp |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sub1 | top | 3.079 | 3.079 | -0.0000 | 4.01 | 4.003 | -0.0000 | 3.98 | 1.00 mm, wall 1.20 | 0.49 | 0.00 | 4.07 (L_ring) | 33.0 | 33.0 |
| sub2 | top | 3.077 | 3.077 | +0.0000 | 8.50 | 8.498 | -0.0000 | 8.47 | 5.50 mm, wall 1.20 | 0.49 | 0.67 | 4.78 (R_middle) | 44.8 | 39.4 |
| R_pinky | top | 3.456 | 3.456 | -0.0000 | 3.01 | 3.008 | +0.0006 | 3.03 | – | 0.57 | 0.00 | 12.63 (R_ring) | 68.0 | 60.4 |
| R_ring | top | 4.025 | 4.025 | +0.0000 | 3.00 | 3.002 | +0.0030 | 3.01 | – | 0.18 | 0.00 | 12.63 (R_pinky) | 55.1 | 48.3 |
| R_middle | top | 3.025 | 3.025 | -0.0000 | 3.51 | 3.506 | +0.0000 | 3.48 | 0.50 mm, wall 1.20 | 0.94 | 0.00 | 4.78 (sub2) | 43.3 | 38.6 |
| R_index | top | 5.189 | 5.189 | +0.0000 | 3.18 | 3.175 | +0.0043 | 3.21 | – | 0.83 | 0.00 | 13.07 (R_middle) | 30.2 | 29.1 |
| L_ring | top | 6.000 | 6.000 | -0.0000 | 3.00 | 3.000 | +0.0040 | 3.01 | – | 0.52 | 0.00 | 4.07 (sub1) | 35.4 | 35.0 |
| L_middle | top | 7.089 | 7.089 | -0.0000 | 3.00 | 3.001 | +0.0045 | 3.02 | – | 0.23 | 0.00 | 10.36 (L_ring) | 35.4 | 34.9 |
| L_index | top | 4.948 | 4.948 | +0.0000 | 3.17 | 3.164 | +0.0062 | 3.19 | – | 0.12 | 0.00 | 10.64 (L_middle) | 40.2 | 35.3 |
| L_thumb | bottom | 8.468 | 8.468 | +0.0000 | 1.99 | 2.000 | -0.0000 | 2.01 | – | 0.20 | 0.00 | 22.95 (L_pinky) | 18.7 | 9.2 |
| R_thumb | bottom | 10.200 | 10.200 | +0.0000 | 1.99 | 2.000 | -0.0000 | 2.02 | – | 0.07 | 0.00 | 21.80 (sub2) | 22.7 | 12.9 |
| L_pinky | top | 7.308 | 7.308 | -0.0000 | 3.00 | 3.000 | +0.0019 | 3.02 | – | 0.86 | 0.00 | 9.74 (L_ring) | 38.8 | 35.5 |

All lengths in millimetres.

## Edited shell (shell-edit build, prototype)

The outer shell (89704 triangles, 122.44 cm³ solid) and the neck (4736 triangles) were edited after the add-on made them, and this body was cut out of them. The chamber, the voicing and the hole positions are the add-on's. The wall at each hole was measured on the edited shell and each hole was sized for it, in 2 sizing rounds; the chamber was solved again so that the capped air is still V0 (chamber 69.248 cm³; 68.469 cm³ on the base).

*Wall*: the rule's wall (4 mm) plus the mean of what the edit added over the hole. *On the axis*: the edited shell along the hole axis. *Rim relief*: how much the added plastic varies around the rim.

| Hole | Wall | Added by the edit | On the axis | Rim relief | d on the base | d cut | Change |
| --- | --- | --- | --- | --- | --- | --- | --- |
| sub1 | 3.008 | -0.992 | 3.003 | 0.01 | 3.077 | 3.079 | +0.002 |
| sub2 | 3.001 | -0.999 | 2.998 | 0.00 | 3.077 | 3.077 | +0.000 |
| R_pinky | 3.007 | -0.993 | 3.008 | 0.02 | 3.818 | 3.456 | -0.362 |
| R_ring | 3.002 | -0.998 | 2.999 | 0.01 | 4.428 | 4.025 | -0.403 |
| R_middle | 3.008 | -0.992 | 3.006 | 0.01 | 3.176 | 3.025 | -0.150 |
| R_index | 3.180 | -0.820 | 3.170 | 0.23 | 5.563 | 5.189 | -0.374 |
| L_ring | 2.999 | -1.001 | 2.996 | 0.01 | 6.503 | 6.000 | -0.503 |
| L_middle | 3.000 | -1.000 | 2.997 | 0.01 | 7.627 | 7.089 | -0.538 |
| L_index | 3.169 | -0.831 | 3.158 | 0.20 | 5.305 | 4.948 | -0.356 |
| L_thumb | 1.995 | -2.005 | 2.000 | 0.02 | 9.741 | 8.468 | -1.273 |
| R_thumb | 1.992 | -2.008 | 2.000 | 0.04 | 11.491 | 10.200 | -1.290 |
| L_pinky | 2.999 | -1.001 | 2.998 | 0.01 | 7.787 | 7.308 | -0.479 |

All lengths in millimetres.

## Wall and topology

- Plain wall (cavity to outside along the normal, 4383 rays): minimum 1.999 mm, median 4.340 mm.
- Thinnest plastic of the finished body away from the voicing and the tubes (6000 rays): 1.77 mm at (-4.9, -49.9, 6.6).
- Topology of the STL: 319374 triangles, manifold True, shells 1, boundary edges 0, non-manifold edges 0, zero-length edges 0, degenerate triangles 0, self-intersections 0, genus 13.

