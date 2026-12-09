# Geometry check: P4-bowl-sculpt-65

Written by `tools/geometry_check.py -- body P4-bowl-sculpt 65`. Every measured number comes from the STL file `addon_out/P4-bowl-sculpt-65/P4-bowl-sculpt-65.stl`, read back from disk (320540 triangles).

Result: **no unexpected failure**; 4 warnings (soft checks, never failures): shell_hole_walls, ergo_finger_pitch, ergo_hand_span, ergo_thumbs. Build and check time 173 s.

- Preset P4-bowl-sculpt, V0 65.00 cm³, voice rating soft, holes cut at the `print` diameters.
- Voicing hash `975943210972`: teardrop window 8.89 × 7.33 mm, 46.47 mm², windway exit 1.20 × 7.33 mm, W/h 7.41.
- Build (in the hash): ellipse cut, 3 mm per side, opened into a round bowl 29.06 x 24.00 mm (xw -2 to 22), set 2.2 mm deep, shelf 0°; windway +4° against the body; cone neck, its outer flank along the pipe; pocket blend 12 mm. **Prototype settings that are not in the voicing hash:** neck_base_width_mm = 35.4589, neck_base_depth_mm = 24.2613, neck_side_wall_mm = 2.33282, neck_cover_mm = 3.07932, neck_depth_exponent = 1.5, neck_width_exponent = 1.5, neck_floor_mm = 3.07932, neck_tilt_deg = 0, pocket_back_margin_mm = 0.05.
- **Round bowl (an option, not the rule; window_cut `bowl`, in the hash):** measured 1.51 mm deep, 4.22 mm of plastic under it, 2.04 mm over the windway's roof, the window's walls kept exactly to 2.52 mm; the hole at the bowl's floor xw 0.00 to 17.59, y -7.04 to +7.13 mm; cutter 2866.6 mm³.
- **The window's throat with the bowl** (kernel, pre-calibration, η_w prior): effective wall t_eff 2.249 mm to the rule's outer face, 2.248 mm to the bowl's rim (z 3.99 mm); the rule's ellipse cut alone 2.299 mm; the kernel takes the wall, 4 mm. The kernel's V0 for this window with each: 78.54, 78.56, 78.08 and 65.00 cm³.
- **Uneven wall (an option of the shell-edit build):** 3.00 mm on the finger deck to 6.00 mm on the thumb face (wall_front_less_mm 1, wall_back_more_mm 2, refined within 30, 24 mm of the window); shell 115.27 cm³ solid (109.94 cm³ with the rule's wall).
- **Partitions (thumb_partitions, after US 7,799,980 B1 and the Spencer workshop photos):** two walls across the thumb-face half where the pockets meet: a round crest 3 mm thick at the top and 5 mm at the floor, on concave flanks (radius 0.65 x the wall's height, at most 10 mm) sweeping into the floor and up the side walls, a round bowl rising from each thumb hole's rim and one from the labium's keep-out to the crest, blended smoothly; their height solved at 23.4 % of the chamber's height so that they take back 1.313 cm³ (the pockets' air); the share of the section is the wall with its flanks on its centre plane: beside L_thumb at x -14.4 mm, top 5.9 mm (floor -0.9, roof 27.9), flanks 4.4 mm, 18 % of the section, 11.7 mm from the labium; beside R_thumb at x +15.5 mm, top 6.5 mm (floor 0.2, roof 27.2), flanks 4.1 mm, 19 % of the section, 12.2 mm from the labium.
- **Thumb patches inside (an option of the shell-edit build):** the chamber pushed out around each thumb hole so that 2 mm of plastic is left within L_thumb 6.1, R_thumb 6.9 mm of the hole's centre (the hole's radius and 1.5 mm), fading back over 4 mm; the outside is not touched (thumb_patch_wall_mm, thumb_patch_radius_mm). The chamber's change +2.028 cm³, pockets deepest at the holes (L_thumb 3.99 mm, R_thumb 3.99 mm); the partitions took that air back, the loft held at the shell's scale, so the capped air stays V0 (loft scale 1.23383, internal length 123.38 mm).
- **MOVED THUMB HOLE (an ergonomic change):** L_thumb moved -6.81183 mm along the hand axis (+ toward the tail) and +0 mm across it (preset value `thumb_offsets_mm`).
- Cavity spine length 123.38 mm (length behind the kernel's c/(2L) estimate: 123.38 mm, caller).
- Hole names are the kernel's. The subholes are `sub1` and `sub2`: sub1 = sub_L (left subhole, opens B4), sub2 = sub_R (right subhole, opens C5).

## Checks

`pass` is what the docs call ok. `WARN` marks a soft ergonomic check outside its range: a warning is never a failure. `info` is a reported number that decides nothing.

| Check | Result | Message |
| --- | --- | --- |
| `range_ratio` | pass | sum(G_i) / (eta_w G_w) = 8.95; single-chamber ceiling 10.0 |
| `cavity_mode_c2L` | info | kernel estimate from the length of the chamber, reported only: c/(2L) = 1.01 x F6: below 1.3, so a FEM check of the top fingerings is required (the kernel's own status: needs_fem). c/(2L) is the lowest estimate; the verdict is `cavity_mode_computed` |
| `wh_ratio` | pass | W/h = 7.41 (band 7..10) |
| `hole_limits[print]` | pass | all holes inside floor and pad limits |
| `hole_limits[nominal]` | pass | all holes inside floor and pad limits |
| `cavity_mode_computed` | pass | first cavity mode of the capped air mesh (P4-bowl-sculpt-65_air_capped.stl; holes and window closed): 1954 Hz = 1.40 × F6 on a 1.5 mm grid of 19297 cells (2 mm grid: 1942 Hz). Rule: pass at 1.3 × F6 or more, needs_fem from 1 to 1.3, fail below 1. This is a desk check with closed holes: the 1.3 margin is a guess, and the Stage 2 spectra remain the real test |
| `volume_cavity_mesh` | pass | cavity mesh (loft 63.590 + voicing pocket 0.765) = 64.3551 cm³ against the kernel's 64.3551 cm³: -0.0000 % (limit 0.5 %) |
| `volume_capped_air` | pass | capped air measured on the final mesh 65.0082 cm³ (+0.0126 %), air mesh 65.0071 cm³ (+0.0109 %), against V0 65.0000 cm³ (limit 0.5 %) |
| `booleans` | pass | 20 Booleans, all manifold, each volume change as expected (largest deviation 5.58 % of the expected change) |
| `topology` | pass | manifold True, shells 1, boundary edges 0, non-manifold edges 0, zero-length edges 0, degenerate triangles 0, self-intersections 0, genus 13 (expected 13: 12 holes, the window and the windway) |
| `voicing_hash` | pass | hash 975943210972; recomputed from the record: 975943210972 |
| `voicing_dimensions` | pass | measured on the mesh: window 8.890 × 7.333 mm, 46.46 mm² (record 8.890 × 7.333, 46.47); windway exit 1.200 × 7.333 mm, inlet 3.000 × 7.333 mm; labium 20.00°, edge 0.400 mm, offset -0.200 mm; the window area is the free opening seen along the normal (widest there: 7.333 mm) |
| `voicing_orientation` | pass | windway exit faces the labium: True; broad end at the windway: True (widest point 3.67 mm from the exit, window 8.89 mm long); window opens outward: True |
| `voicing_keepouts` | pass | inside: 0 of 3000 sample points within 10 mm of the labium are plastic; free depth below the window 27.7 mm; no tube inside the keep-out; outside: 0 points of the surface inside the 45° flare from the window rim (the plastic above the outer face stands at most 8° steep seen from the rim, 4.1 mm high; allowed up to 45°) |
| `windway_floor_lip` | pass | plastic under the windway floor at the exit: 2.60 mm (at least 0.8 mm); windway roof 2.99 mm |
| `windway_mouth_end` | pass | the pipe is open at the mouth end of the neck |
| `hole_sizes_phase4_gate` | pass | 12 holes measured on the mesh against the kernel: largest diameter error -0.0000 mm (L_index), largest chimney error +0.0061 mm (L_index); limit 0.05 mm |
| `shell_hole_walls` | WARN | edited shell: wall at the holes from 2.00 mm (L_thumb) to 3.18 mm (R_index); the rule's wall is 4 mm. Each hole is sized for its own wall; more than 1 mm from the rule's wall, which no test print has measured: L_ring 3.00 mm, L_thumb 2.00 mm, R_thumb 2.00 mm, L_pinky 3.00 mm |
| `shell_hole_rims` | pass | edited shell: relief around the rim of a hole, against the plain skin: at most 0.22 mm (R_index); every rim is within 0.5 mm |
| `inward_tubes` | pass | sub1: length 1.500 mm (kernel 1.5), wall 1.198 mm, 28.0 mm to the opposite wall, 24.1 mm to the labium, 34.7 mm to the nearest other tube; sub2: length 6.000 mm (kernel 6.0), wall 1.198 mm, 21.9 mm to the opposite wall, 34.9 mm to the labium, 2.0 mm to the nearest other tube; R_middle: length 1.000 mm (kernel 1.0), wall 1.198 mm, 26.4 mm to the opposite wall, 38.6 mm to the labium, 2.0 mm to the nearest other tube |
| `hole_axes` | pass | largest angle between a hole axis and the cavity mesh normal: 0.95° (R_middle); limit 2.0° |
| `hole_spacing` | pass | smallest edge gap 4.01 mm (sub1 to L_ring); at least 3.4 mm |
| `hole_layout` | pass | record of moves: largest move from the layout position 0.98 mm (sub2; up to 2 mm allowed); layout 'template'; sub1 slides 8.40 mm from L_ring; sub2 slides 7.96 mm from R_middle; PROPORTIONAL LAYOUT (an ergonomic change): the hand template and its offsets are 0.9331 x the millimetre template (preset value layout_scale: the body of 80 cm3 scaled to this volume); MOVED HAND (an ergonomic change): the left hand's holes moved +3.08 mm along the body (+ toward the tail) and +2.43 mm across (+ toward the far side), and turned +3.4 deg (preset values hand_shift_mm, hand_turn_deg); MOVED HAND (an ergonomic change): the right hand's holes moved -1.03 mm along the body (+ toward the tail) and -3.45 mm across (+ toward the far side), and turned -0.7 deg (preset values hand_shift_mm, hand_turn_deg); MOVED THUMB HOLE (an ergonomic change): L_thumb moved -6.81183 mm along the hand axis (+ toward the tail) and +0 mm across it (preset value thumb_offsets_mm); sub2: the slide from R_middle was lengthened from 6.99846 to 7.96 mm to keep the 3.4 mm edge gap, or 2 mm between two inward tubes (largest slide 11 mm); the hole positions are those of the base; the diameters are sized for the wall measured at each hole of the edited shell; the finger pitch is never compressed: a deck that is too short shows in the ergo_* checks |
| `hole_to_voicing` | pass | nearest hole edge to the window: L_thumb, 18.7 mm (at least 10 mm); no hole touches the voicing block or the labium ramp; the most plastic of the neck beside a rim: 0.00 mm (R_pinky; counted from 0.3 mm) |
| `bowl_local_plastic` | pass | no plate thinner than its region allows; narrower than 0.4 mm (ledges, not printed as plates): windway_floor 0.10 mm² down to 0.20 mm, surround 0.37 mm² down to 0.20 mm (least plate / least edge / limit: windway_floor 0.20 / 0.20 / 0.80, windway_roof 1.56 / 1.56 / 1.32, windway_roof_in_window 2.41 / 0.00 / 0.40, labium – / 0.46 / 0.33, surround 0.20 / 0.00 / 0.40 mm along the inward normals, 114709 probes 0.25 mm apart; an edge, its far surface more than 15° from parallel, is reported only); the pocket is joined to the chamber (the capped air is one piece) |
| `hole_seal_surface` | pass | every hole keeps an uncut outside around its rim (least sub1 2.0 mm of 2.0 probed; at least 0.5 mm, a provisional limit: the margin a rim keeps from the voicing) |
| `wall_thickness` | pass | plain wall, cavity to outside along the normal: minimum 1.999 mm, median 4.457 mm (edited shell: at least 1.32 mm, three printed walls; the base has 4.0 mm; 4387 rays). Thinnest plastic of the finished body away from the voicing and the tubes: 1.64 mm (it must be at least 0.4 mm, one extrusion line) |
| `pocket_blend` | pass | the pocket ceiling falls away behind the labium on a 12 mm radius until it meets the chamber wall: 125 of 125 directions around the labium half of the window meet it; reach 2.8 to 5.4 mm beyond the flat part. Back corners beside the windway exit: none: the pocket's back edge follows the window (pocket_back_margin_mm) |
| `ergo_finger_pitch` | WARN | finger pitch out of range: L_pinky to L_ring 16.0 mm, L_ring to L_middle 16.5 mm, L_middle to L_index 16.2 mm, R_pinky to R_ring 16.0 mm. Measured: left 16.0 / 16.5 / 16.2 mm, right 16.0 / 16.7 / 16.8 mm (pinky, ring, middle, index; straight 3D distance); ok 16.5 to 20.5 mm; at the outer skin: left 16.4 / 17.1 / 17.8, right 16.2 / 16.9 / 17.9 mm |
| `ergo_hand_span` | WARN | hand span out of range: left hand 47.0 mm, right hand 47.5 mm. Measured: left 47.0 mm, right 47.5 mm (pinky to index, plan view); ok 50 to 60 mm; at the outer skin: left 49.1, right 48.5 mm |
| `ergo_arch` | pass | left ring +3.1, left middle +3.7, right ring +3.7, right middle +4.6 mm off the pinky to index line, + toward the fingertips; ok +0.5 to +7 mm |
| `ergo_hands_parallel` | pass | angle between the two hand lines +4.6° (+ = they open toward the tail); ok within ±10° |
| `ergo_hand_offset` | pass | the right-hand line is 25.9 mm nearer the player than the left-hand line; ok 18 to 28 mm. Tilt against the body axis, reported only: left line +18.8°, right line +14.2° (+ = the tail end of the line is farther from the player) |
| `ergo_index_meet` | pass | R index from L index: 25.9 mm across (toward the player), -6.5 mm along the hand axis (− = toward the bulb: the hands overlap); ok 18 to 28 mm across, -22 to +5 mm along |
| `ergo_subholes` | pass | sub1 from L_ring: 8.4 mm, +0° off the normal of the left-hand line (+8.3 mm forward, +0.0 mm toward the index); at the outer skin 9.7 mm; sub2 from R_middle: 8.0 mm, +0° off the normal of the right-hand line (+7.9 mm forward, +0.0 mm toward the index); at the outer skin 9.5 mm; ok 7 to 11 mm from the nearest finger hole, within 20° of the normal |
| `ergo_rest_space` | pass | land past the pinky holes, from the hole edge along the hand axis: bulb 17.9 mm (centre 21.3), tail 15.8 mm (centre 17.4); ok at least 10 mm |
| `ergo_hole_lean_end` | pass | lean along the hand axis toward the nearer end (− = toward the middle): L_pinky +9°, L_ring +3°, L_middle -6°, L_index -23°, R_pinky +12°, R_ring +10°, R_middle +6°, R_index -4°; ok up to 20° |
| `ergo_hole_lean_side` | pass | lean across the hand axis toward the covering hand (left hand: the far side; right hand: the player; − = away from it): L_pinky -2°, L_ring +1°, L_middle +10°, L_index +38°, R_pinky +15°, R_ring +10°, R_middle +17°, R_index +43°; ok up to 45° toward it and up to 5° away |
| `ergo_thumbs` | WARN | L thumb +1.2 mm from L pinky. Measured: along the hand axis, + toward the tail: R thumb -5.1 mm from R middle (ok -8 to +3), L thumb +1.2 mm from L pinky (ok +4 to +10) |

## Warnings

Soft checks (the hand layout, and the edited shell) outside their range. They are measurements to judge, not failures.

- `shell_hole_walls`: edited shell: wall at the holes from 2.00 mm (L_thumb) to 3.18 mm (R_index); the rule's wall is 4 mm. Each hole is sized for its own wall; more than 1 mm from the rule's wall, which no test print has measured: L_ring 3.00 mm, L_thumb 2.00 mm, R_thumb 2.00 mm, L_pinky 3.00 mm
- `ergo_finger_pitch`: finger pitch out of range: L_pinky to L_ring 16.0 mm, L_ring to L_middle 16.5 mm, L_middle to L_index 16.2 mm, R_pinky to R_ring 16.0 mm. Measured: left 16.0 / 16.5 / 16.2 mm, right 16.0 / 16.7 / 16.8 mm (pinky, ring, middle, index; straight 3D distance); ok 16.5 to 20.5 mm; at the outer skin: left 16.4 / 17.1 / 17.8, right 16.2 / 16.9 / 17.9 mm
- `ergo_hand_span`: hand span out of range: left hand 47.0 mm, right hand 47.5 mm. Measured: left 47.0 mm, right 47.5 mm (pinky to index, plan view); ok 50 to 60 mm; at the outer skin: left 49.1, right 48.5 mm
- `ergo_thumbs`: L thumb +1.2 mm from L pinky. Measured: along the hand axis, + toward the tail: R thumb -5.1 mm from R middle (ok -8 to +3), L thumb +1.2 mm from L pinky (ok +4 to +10)

## Hand layout

Measured in the frame of the hands (`ocarina_addon/ergonomics.py`, the metrics of docs/06). The `ergo_*` checks use the hole centres **on the cavity surface**, as docs/06 did for the add-on bodies. The column *at the outer skin* gives the same number 4 mm further out along each hole axis, where the fingers are; the hole axes spread outward, so it is larger. It decides nothing.

| Quantity | On the cavity surface (checked) | At the outer skin |
| --- | --- | --- |
| Left hand, pinky → ring → middle → index, straight 3D distance | 16.0 / 16.5 / 16.2 mm | 16.4 / 17.1 / 17.8 mm |
| Right hand, pinky → ring → middle → index, straight 3D distance | 16.0 / 16.7 / 16.8 mm | 16.2 / 16.9 / 17.9 mm |
| Hand span pinky to index, left / right (plan view) | 47.0 / 47.5 mm | 49.1 / 48.5 mm |
| Pinky to pinky (plan view) | 91.7 mm | 93.3 mm |
| Arch, ring and middle: left / right | 3.1, 3.7 / 3.7, 4.6 mm | 3.7, 4.5 / 4.6, 5.5 mm |
| Angle between the hand lines | 4.6° | 5.3° |
| Right-hand line nearer the player by | 25.9 mm | 30.6 mm |
| R index from L index: across / along the hand axis | 25.9 / -6.5 mm | 30.6 / -9.3 mm |
| sub1: nearest finger hole, distance, off the normal of that hand line | L_ring, 8.40 mm, 0° | L_ring, 9.67 mm, -5° |
| sub2: nearest finger hole, distance, off the normal of that hand line | R_middle, 7.96 mm, 0° | R_middle, 9.50 mm, -4° |
| L thumb from L pinky / R thumb from R middle, along the hand axis | 1.2 / -5.1 mm | 1.1 / -4.5 mm |
| Body end from the pinky hole centre, bulb / tail (plan view, along the hand axis) | 21.3 / 17.4 mm | – |
| The same from the hole edge (the rest space) | 17.9 / 15.8 mm | – |

Lean of each finger hole (angle of the hole axis against the normal of the finger face). *Toward the end*: along the hand axis toward the nearer end of the body. *Toward the hand*: across the hand axis toward the hand that covers the hole (left hand: the far side; right hand: the player).

| Hole | Total lean | Toward the end | Toward the hand | Mostly toward |
| --- | --- | --- | --- | --- |
| L_pinky | 10° | +9° | -2° | bulb |
| L_ring | 3° | +3° | +1° | bulb |
| L_middle | 12° | -6° | +10° | far |
| L_index | 42° | -23° | +38° | far |
| R_pinky | 19° | +12° | +15° | player |
| R_ring | 14° | +10° | +10° | player |
| R_middle | 18° | +6° | +17° | player |
| R_index | 43° | -4° | +43° | player |

Layout record: kind `template`; sub1 slides 8.40 mm from L_ring (preset 8.39815 mm); sub2 slides 7.96 mm from R_middle (preset 6.99846 mm); smallest planned gaps sub1–L_ring 4.01, sub2–R_middle 4.93, L_ring–L_pinky 9.69, L_ring–L_middle 10.29, L_middle–L_index 10.54 mm.
- PROPORTIONAL LAYOUT (an ergonomic change): the hand template and its offsets are 0.9331 x the millimetre template (preset value layout_scale: the body of 80 cm3 scaled to this volume)
- MOVED HAND (an ergonomic change): the left hand's holes moved +3.08 mm along the body (+ toward the tail) and +2.43 mm across (+ toward the far side), and turned +3.4 deg (preset values hand_shift_mm, hand_turn_deg)
- MOVED HAND (an ergonomic change): the right hand's holes moved -1.03 mm along the body (+ toward the tail) and -3.45 mm across (+ toward the far side), and turned -0.7 deg (preset values hand_shift_mm, hand_turn_deg)
- MOVED THUMB HOLE (an ergonomic change): L_thumb moved -6.81183 mm along the hand axis (+ toward the tail) and +0 mm across it (preset value thumb_offsets_mm)
- sub2: the slide from R_middle was lengthened from 6.99846 to 7.96 mm to keep the 3.4 mm edge gap, or 2 mm between two inward tubes (largest slide 11 mm)
- the hole positions are those of the base; the diameters are sized for the wall measured at each hole of the edited shell

## Volumes

- Cavity mesh: loft 63.5903 cm³ + voicing pocket 0.7648 cm³ = 64.3551 cm³; kernel target 64.3551 cm³.
- Capped air: 65.0082 cm³ measured on the STL by column integration (0.25 mm grid), 65.0071 cm³ as the air mesh; target 65.0000 cm³ (kernel V0 65.0000 cm³, volume factor 1). Kernel bookkeeping: 0.781 cm³ of air in the holes, 0.136 cm³ of tube wall.
- Plastic volume of the body 56.93 cm³. Air with the window throat (FEM export) 65.1929 cm³.
- Exported air files: capped 65.0071 cm³ (manifold True, shells 1); with throat 65.1929 cm³ (manifold True).
- Cavity-mode desk check: first mode 1954 Hz, second 3336 Hz, top note 1396.9 Hz, speed of sound 347.3 m/s; voxel volume 65.13 cm³ on the 1.5 mm grid; numpy 2.5.5, scipy 1.18.1, python 3.12.16.

## Booleans

| Step | Solver | Volume change mm³ | Expected mm³ | Manifold |
| --- | --- | --- | --- | --- |
| shell + neck | MANIFOLD | +8302.19 | between -0 and +21757 | yes |
| cavity + voicing pocket (air) | MANIFOLD | +764.78 | between +0 and +1127 | yes |
| envelope - cavity air | MANIFOLD | -64355.09 | -64355.09 | yes |
| tube sub1 | MANIFOLD | +34.04 | +35.31 | yes |
| tube sub2 | MANIFOLD | +137.29 | +138.48 | yes |
| tube R_middle | MANIFOLD | +21.88 | +23.18 | yes |
| hole sub1 | MANIFOLD | -33.42 | -33.56 | yes |
| hole sub2 | MANIFOLD | -64.59 | -64.70 | yes |
| hole R_pinky | MANIFOLD | -25.71 | -25.60 | yes |
| hole R_ring | MANIFOLD | -34.65 | -34.57 | yes |
| hole R_middle | MANIFOLD | -28.90 | -29.02 | yes |
| hole R_index | MANIFOLD | -60.83 | -60.66 | yes |
| hole L_ring | MANIFOLD | -76.36 | -76.22 | yes |
| hole L_middle | MANIFOLD | -106.45 | -106.15 | yes |
| hole L_index | MANIFOLD | -55.17 | -55.03 | yes |
| hole L_thumb | MANIFOLD | -100.21 | -99.62 | yes |
| hole R_thumb | MANIFOLD | -145.73 | -144.29 | yes |
| hole L_pinky | MANIFOLD | -113.16 | -112.76 | yes |
| window throat + labium ramp | MANIFOLD | -905.68 | -905.94 | yes |
| windway | MANIFOLD | -725.17 | -726.66 | yes |

## Voicing, measured on the mesh

| Quantity | Measured | Voicing record |
| --- | --- | --- |
| Window length (windway exit to labium) | 8.890 mm | 8.890 mm |
| Window width (broad end) | 7.333 mm | 7.333 mm |
| Window area | 46.46 mm² | 46.47 mm² |
| Widest point, from the windway exit | 3.672 mm | 3.666 mm |
| Windway exit height × width | 1.200 × 7.333 mm | 1.200 × 7.333 mm |
| Windway inlet height × width | 3.000 × 7.333 mm | 3.000 × 7.333 mm |
| Labium ramp angle | 20.00° | 20.00° |
| Labium edge thickness | 0.400 mm | 0.400 mm |
| Labium edge against the windway centre line | -0.200 mm | -0.200 mm |
| Windway roof thickness / floor lip at the exit | 2.99 / 2.60 mm | – |
| Free depth below the window (keep-out 10 mm) | 27.7 mm | – |
| Neck: mouth end width × depth; width × depth where it meets the body | 12.0 × 9.2 mm; 35.5 × 24.3 mm (at least 1.2 mm of plastic around the pipe) | – |
| Pocket blend: reach beyond the flat part until it meets the chamber wall | 2.8 to 5.4 mm (125 of 125 directions end on it) | radius 12 mm |
| Plastic above the outer face, seen from the window rim (keep-out flare 45°) | at most 7.7° steep, 4.1 mm high | at most 45° |

## Holes, measured on the mesh

Diameter: from the area of the bore in a slice at mid wall. Chimney: a ray along the hole axis through the wall before the hole is cut (doc 02, Phase 4 step 5). Bore wall: mean length of the cut bore wall in the final mesh (it is a little longer than the axis chimney on a curved wall). Axis: angle between the bore axis and the normal of the cavity mesh.

| Hole | Deck | d kernel | d measured | Error | Chimney kernel | Chimney measured | Error | Bore wall | Tube | Axis ° | Moved | Nearest gap | To window | To ramp |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sub1 | top | 3.079 | 3.079 | -0.0000 | 4.51 | 4.503 | -0.0000 | 4.48 | 1.50 mm, wall 1.20 | 0.50 | 0.00 | 4.01 (L_ring) | 32.3 | 32.3 |
| sub2 | top | 3.025 | 3.025 | -0.0000 | 9.00 | 8.998 | +0.0000 | 8.97 | 6.00 mm, wall 1.20 | 0.43 | 0.98 | 4.93 (R_middle) | 44.1 | 38.6 |
| R_pinky | top | 3.292 | 3.292 | +0.0000 | 3.01 | 3.008 | +0.0006 | 3.03 | – | 0.58 | 0.00 | 12.41 (R_ring) | 66.7 | 59.0 |
| R_ring | top | 3.830 | 3.830 | +0.0000 | 3.00 | 3.002 | +0.0029 | 3.01 | – | 0.19 | 0.00 | 12.41 (R_pinky) | 54.1 | 47.3 |
| R_middle | top | 3.036 | 3.036 | +0.0000 | 4.01 | 4.006 | -0.0000 | 3.98 | 1.00 mm, wall 1.20 | 0.95 | 0.00 | 4.93 (sub2) | 42.5 | 37.7 |
| R_index | top | 4.928 | 4.928 | +0.0000 | 3.18 | 3.174 | +0.0043 | 3.20 | – | 0.81 | 0.00 | 12.77 (R_middle) | 29.7 | 28.5 |
| L_ring | top | 5.689 | 5.689 | +0.0000 | 3.00 | 3.000 | +0.0038 | 3.01 | – | 0.53 | 0.00 | 4.01 (sub1) | 34.9 | 34.4 |
| L_middle | top | 6.712 | 6.712 | -0.0000 | 3.00 | 3.001 | +0.0043 | 3.02 | – | 0.24 | 0.00 | 10.29 (L_ring) | 34.9 | 34.3 |
| L_index | top | 4.702 | 4.702 | -0.0000 | 3.17 | 3.164 | +0.0061 | 3.19 | – | 0.12 | 0.00 | 10.54 (L_middle) | 39.6 | 34.7 |
| L_thumb | bottom | 7.976 | 7.976 | +0.0000 | 1.99 | 2.000 | -0.0000 | 2.01 | – | 0.20 | 0.00 | 22.75 (L_pinky) | 18.7 | 9.2 |
| R_thumb | bottom | 9.598 | 9.598 | -0.0000 | 1.99 | 2.000 | -0.0000 | 2.02 | – | 0.10 | 0.00 | 21.50 (sub2) | 22.8 | 12.9 |
| L_pinky | top | 6.920 | 6.920 | +0.0000 | 3.00 | 3.000 | +0.0019 | 3.02 | – | 0.86 | 0.00 | 9.69 (L_ring) | 38.2 | 34.8 |

All lengths in millimetres.

## Edited shell (shell-edit build, prototype)

The outer shell (93034 triangles, 115.27 cm³ solid) and the neck (4736 triangles) were edited after the add-on made them, and this body was cut out of them. The chamber, the voicing and the hole positions are the add-on's. The wall at each hole was measured on the edited shell and each hole was sized for it, in 2 sizing rounds; the chamber was solved again so that the capped air is still V0 (chamber 64.355 cm³; 63.640 cm³ on the base).

*Wall*: the rule's wall (4 mm) plus the mean of what the edit added over the hole. *On the axis*: the edited shell along the hole axis. *Rim relief*: how much the added plastic varies around the rim.

| Hole | Wall | Added by the edit | On the axis | Rim relief | d on the base | d cut | Change |
| --- | --- | --- | --- | --- | --- | --- | --- |
| sub1 | 3.008 | -0.992 | 3.003 | 0.01 | 3.077 | 3.079 | +0.002 |
| sub2 | 3.002 | -0.998 | 2.998 | 0.00 | 3.025 | 3.025 | +0.000 |
| R_pinky | 3.007 | -0.993 | 3.007 | 0.02 | 3.642 | 3.292 | -0.350 |
| R_ring | 3.002 | -0.998 | 2.999 | 0.01 | 4.219 | 3.830 | -0.390 |
| R_middle | 3.008 | -0.992 | 3.006 | 0.01 | 3.033 | 3.036 | +0.003 |
| R_index | 3.180 | -0.820 | 3.170 | 0.22 | 5.291 | 4.928 | -0.363 |
| L_ring | 2.999 | -1.001 | 2.996 | 0.01 | 6.178 | 5.689 | -0.489 |
| L_middle | 3.000 | -1.000 | 2.997 | 0.01 | 7.237 | 6.712 | -0.525 |
| L_index | 3.168 | -0.832 | 3.158 | 0.20 | 5.048 | 4.702 | -0.346 |
| L_thumb | 1.995 | -2.005 | 2.000 | 0.02 | 9.224 | 7.976 | -1.248 |
| R_thumb | 1.999 | -2.001 | 2.000 | 0.03 | 10.869 | 9.598 | -1.271 |
| L_pinky | 2.999 | -1.001 | 2.998 | 0.01 | 7.391 | 6.920 | -0.471 |

All lengths in millimetres.

## Wall and topology

- Plain wall (cavity to outside along the normal, 4387 rays): minimum 1.999 mm, median 4.457 mm.
- Thinnest plastic of the finished body away from the voicing and the tubes (6000 rays): 1.64 mm at (15.4, 6.0, 6.5).
- Topology of the STL: 320540 triangles, manifold True, shells 1, boundary edges 0, non-manifold edges 0, zero-length edges 0, degenerate triangles 0, self-intersections 0, genus 13.

