# Geometry check: P4-bowl-sculpt-75-phase2-31-f75-grip

Written by `tools/geometry_check_variant.py -- P4-bowl-sculpt 75 phase2-31-f75-grip port_u=0.31 layout_centre_from_port_mm=21.32 thumb_offsets_mm={"L_thumb": [-5.5, 5], "R_thumb": [-2.4, -0.45]} side_limit=0.6`: preset P4-bowl-sculpt with port_u=0.31 layout_centre_from_port_mm=21.32 thumb_offsets_mm={"L_thumb": [-5.5, 5], "R_thumb": [-2.4, -0.45]} side_limit=0.6. Every measured number comes from the STL file `addon_out/P4-bowl-sculpt-75-phase2-31-f75-grip/P4-bowl-sculpt-75-phase2-31-f75-grip.stl`, read back from disk (320570 triangles).

Result: **no unexpected failure**; expected by the notes: hole_limits[nominal] (fail); 2 warnings (soft checks, never failures): shell_hole_walls, ergo_hand_span. Build and check time 194 s.

- Preset P4-bowl-sculpt, V0 75.00 cm³, voice rating soft, holes cut at the `print` diameters.
- Voicing hash `2e9692673a50`: teardrop window 8.89 × 8.48 mm, 57.17 mm², windway exit 1.20 × 8.48 mm, W/h 7.41.
- Build (in the hash): ellipse cut, 3 mm per side, opened into a round bowl 29.06 x 24.00 mm (xw -2 to 22), set 2.2 mm deep, shelf 0°; windway +4° against the body; cone neck, its outer flank along the pipe; pocket blend 12 mm. **Prototype settings that are not in the voicing hash:** neck_base_width_mm = 37.1912, neck_base_depth_mm = 25.4466, neck_side_wall_mm = 2.44679, neck_cover_mm = 3.22977, neck_depth_exponent = 1.5, neck_width_exponent = 1.5, neck_floor_mm = 3.22977, neck_tilt_deg = 0, pocket_back_margin_mm = 0.05.
- **Round bowl (an option, not the rule; window_cut `bowl`, in the hash):** measured 1.39 mm deep, 4.26 mm of plastic under it, 2.08 mm over the windway's roof, the window's walls kept exactly to 2.52 mm; the hole at the bowl's floor xw 0.00 to 17.70, y -7.70 to +7.69 mm; cutter 2936.7 mm³.
- **The window's throat with the bowl** (kernel, pre-calibration, η_w prior): effective wall t_eff 2.347 mm to the rule's outer face, 2.360 mm to the bowl's rim (z 4.09 mm); the rule's ellipse cut alone 2.391 mm; the kernel takes the wall, 4 mm. The kernel's V0 for this window with each: 88.52, 88.40, 88.09 and 75.00 cm³.
- **Uneven wall (an option of the shell-edit build):** 3.00 mm on the finger deck to 6.00 mm on the thumb face (wall_front_less_mm 1, wall_back_more_mm 2, refined within 30, 24 mm of the window); shell 129.53 cm³ solid (123.78 cm³ with the rule's wall).
- **Partitions (thumb_partitions, after US 7,799,980 B1 and the Spencer workshop photos):** two walls across the thumb-face half where the pockets meet: a round crest 3 mm thick at the top and 5 mm at the floor, on concave flanks (radius 0.65 x the wall's height, at most 10 mm) sweeping into the floor and up the side walls, a round bowl rising from each thumb hole's rim and one from the labium's keep-out to the crest, blended smoothly; their height solved at 23.6 % of the chamber's height so that they take back 1.457 cm³ (the pockets' air); the share of the section is the wall with its flanks on its centre plane: beside L_thumb at x -13.2 mm, top 5.2 mm (floor -2.1, roof 28.8), flanks 4.7 mm, 15 % of the section, 10.7 mm from the labium; beside R_thumb at x +15.4 mm, top 6.7 mm (floor -0.2, roof 29.2), flanks 4.5 mm, 20 % of the section, 12.2 mm from the labium.
- **Thumb patches inside (an option of the shell-edit build):** the chamber pushed out around each thumb hole so that 2 mm of plastic is left within L_thumb 6.6, R_thumb 7.6 mm of the hole's centre (the hole's radius and 1.5 mm), fading back over 4 mm; the outside is not touched (thumb_patch_wall_mm, thumb_patch_radius_mm). The chamber's change +2.303 cm³, pockets deepest at the holes (L_thumb 3.99 mm, R_thumb 4.00 mm); the partitions took that air back, the loft held at the shell's scale, so the capped air stays V0 (loft scale 1.29330, internal length 129.33 mm).
- **MOVED THUMB HOLE (an ergonomic change):** L_thumb moved -5.38294 mm along the hand axis (+ toward the tail) and +4.89358 mm across it (preset value `thumb_offsets_mm`).
- **MOVED THUMB HOLE (an ergonomic change):** R_thumb moved -2.34892 mm along the hand axis (+ toward the tail) and -0.440423 mm across it (preset value `thumb_offsets_mm`).
- Cavity spine length 129.33 mm (length behind the kernel's c/(2L) estimate: 129.33 mm, caller).
- Hole names are the kernel's. The subholes are `sub1` and `sub2`: sub1 = sub_L (left subhole, opens B4), sub2 = sub_R (right subhole, opens C5).

## Checks

`pass` is what the docs call ok. `WARN` marks a soft ergonomic check outside its range: a warning is never a failure. `info` is a reported number that decides nothing.

| Check | Result | Message |
| --- | --- | --- |
| `range_ratio` | pass | sum(G_i) / (eta_w G_w) = 8.95; single-chamber ceiling 10.0 |
| `cavity_mode_c2L` | info | kernel estimate from the length of the chamber, reported only: c/(2L) = 0.96 x F6: the first cavity mode lies below the top note (the kernel's own status: fail). c/(2L) is the lowest estimate; the verdict is `cavity_mode_computed` |
| `wh_ratio` | pass | W/h = 7.41 (band 7..10) |
| `hole_limits[print]` | pass | all holes inside floor and pad limits |
| `hole_limits[nominal]` | FAIL (expected) | R_thumb 12.63 mm above the 12 mm pad limit |
| `cavity_mode_computed` | pass | first cavity mode of the capped air mesh (P4-bowl-sculpt-75-phase2-31-f75-grip_air_capped.stl; holes and window closed): 1885 Hz = 1.35 × F6 on a 1.5 mm grid of 22228 cells (2 mm grid: 1861 Hz). Rule: pass at 1.3 × F6 or more, needs_fem from 1 to 1.3, fail below 1. This is a desk check with closed holes: the 1.3 margin is a guess, and the Stage 2 spectra remain the real test |
| `volume_cavity_mesh` | pass | cavity mesh (loft 73.236 + voicing pocket 0.900) = 74.1361 cm³ against the kernel's 74.1362 cm³: -0.0000 % (limit 0.5 %) |
| `volume_capped_air` | pass | capped air measured on the final mesh 75.0101 cm³ (+0.0135 %), air mesh 75.0080 cm³ (+0.0106 %), against V0 75.0000 cm³ (limit 0.5 %) |
| `booleans` | pass | 20 Booleans, all manifold, each volume change as expected (largest deviation 10.68 % of the expected change) |
| `topology` | pass | manifold True, shells 1, boundary edges 0, non-manifold edges 0, zero-length edges 0, degenerate triangles 0, self-intersections 0, genus 13 (expected 13: 12 holes, the window and the windway) |
| `voicing_hash` | pass | hash 2e9692673a50; recomputed from the record: 2e9692673a50 |
| `voicing_dimensions` | pass | measured on the mesh: window 8.890 × 8.480 mm, 57.16 mm² (record 8.890 × 8.480, 57.17); windway exit 1.200 × 8.480 mm, inlet 3.000 × 8.480 mm; labium 20.00°, edge 0.400 mm, offset -0.200 mm; the window area is the free opening seen along the normal (widest there: 8.480 mm) |
| `voicing_orientation` | pass | windway exit faces the labium: True; broad end at the windway: True (widest point 4.24 mm from the exit, window 8.89 mm long); window opens outward: True |
| `voicing_keepouts` | pass | inside: 0 of 3000 sample points within 10 mm of the labium are plastic; free depth below the window 29.5 mm; no tube inside the keep-out; outside: 0 points of the surface inside the 45° flare from the window rim (the plastic above the outer face stands at most 9° steep seen from the rim, 4.2 mm high; allowed up to 45°) |
| `windway_floor_lip` | pass | plastic under the windway floor at the exit: 2.48 mm (at least 0.8 mm); windway roof 2.99 mm |
| `windway_mouth_end` | pass | the pipe is open at the mouth end of the neck |
| `hole_sizes_phase4_gate` | pass | 12 holes measured on the mesh against the kernel: largest diameter error +0.0000 mm (R_ring), largest chimney error +0.0057 mm (L_pinky); limit 0.05 mm |
| `shell_hole_walls` | WARN | edited shell: wall at the holes from 1.99 mm (R_thumb) to 3.15 mm (R_index); the rule's wall is 4 mm. Each hole is sized for its own wall; more than 1 mm from the rule's wall, which no test print has measured: L_ring 3.00 mm, L_thumb 1.99 mm, R_thumb 1.99 mm |
| `shell_hole_rims` | pass | edited shell: relief around the rim of a hole, against the plain skin: at most 0.20 mm (R_index); every rim is within 0.5 mm |
| `inward_tubes` | pass | sub1: length 0.500 mm (kernel 0.5), wall 1.198 mm, 30.2 mm to the opposite wall, 25.9 mm to the labium, 37.0 mm to the nearest other tube; sub2: length 4.500 mm (kernel 4.5), wall 1.198 mm, 25.9 mm to the opposite wall, 39.6 mm to the labium, 2.1 mm to the nearest other tube; R_middle: length 0.500 mm (kernel 0.5), wall 1.198 mm, 29.5 mm to the opposite wall, 42.5 mm to the labium, 2.1 mm to the nearest other tube |
| `hole_axes` | pass | largest angle between a hole axis and the cavity mesh normal: 1.13° (L_index); limit 2.0° |
| `hole_spacing` | pass | smallest edge gap 4.13 mm (sub1 to L_ring); at least 3.4 mm |
| `hole_layout` | pass | record of moves: largest move from the layout position 0.52 mm (sub2; up to 2 mm allowed); layout 'template'; sub1 slides 8.81 mm from L_ring; sub2 slides 7.85 mm from R_middle; PROPORTIONAL LAYOUT (an ergonomic change): the hand template and its offsets are 0.9787 x the millimetre template (preset value layout_scale: the body of 80 cm3 scaled to this volume); MOVED HAND (an ergonomic change): the left hand's holes moved +3.23 mm along the body (+ toward the tail) and +2.54 mm across (+ toward the far side), and turned +3.4 deg (preset values hand_shift_mm, hand_turn_deg); MOVED HAND (an ergonomic change): the right hand's holes moved -1.08 mm along the body (+ toward the tail) and -3.62 mm across (+ toward the far side), and turned -0.7 deg (preset values hand_shift_mm, hand_turn_deg); MOVED THUMB HOLE (an ergonomic change): L_thumb moved -5.38294 mm along the hand axis (+ toward the tail) and +4.89358 mm across it (preset value thumb_offsets_mm); MOVED THUMB HOLE (an ergonomic change): R_thumb moved -2.34892 mm along the hand axis (+ toward the tail) and -0.440423 mm across it (preset value thumb_offsets_mm); sub2: the slide from R_middle was lengthened from 7.34038 to 7.85 mm to keep the 3.4 mm edge gap, or 2 mm between two inward tubes (largest slide 11 mm); the hole positions are those of the base; the diameters are sized for the wall measured at each hole of the edited shell; the finger pitch is never compressed: a deck that is too short shows in the ergo_* checks |
| `hole_to_voicing` | pass | nearest hole edge to the window: L_thumb, 18.6 mm (at least 10 mm); no hole touches the voicing block or the labium ramp; the most plastic of the neck beside a rim: 0.00 mm (R_middle; counted from 0.3 mm) |
| `bowl_local_plastic` | pass | no plate thinner than its region allows; narrower than 0.4 mm (ledges, not printed as plates): windway_floor 0.13 mm² down to 0.16 mm, surround 0.45 mm² down to 0.16 mm (least plate / least edge / limit: windway_floor 0.16 / 0.16 / 0.80, windway_roof 1.52 / 1.52 / 1.32, windway_roof_in_window 2.47 / 0.00 / 0.40, labium – / 0.46 / 0.33, surround 0.16 / 0.00 / 0.40 mm along the inward normals, 117322 probes 0.25 mm apart; an edge, its far surface more than 15° from parallel, is reported only); the pocket is joined to the chamber (the capped air is one piece) |
| `hole_seal_surface` | pass | every hole keeps an uncut outside around its rim (least sub1 2.1 mm of 2.1 probed; at least 0.5 mm, a provisional limit: the margin a rim keeps from the voicing) |
| `wall_thickness` | pass | plain wall, cavity to outside along the normal: minimum 1.999 mm, median 4.321 mm (edited shell: at least 1.32 mm, three printed walls; the base has 4.0 mm; 4404 rays). Thinnest plastic of the finished body away from the voicing and the tubes: 1.75 mm (it must be at least 0.4 mm, one extrusion line) |
| `pocket_blend` | pass | the pocket ceiling falls away behind the labium on a 12 mm radius until it meets the chamber wall: 125 of 125 directions around the labium half of the window meet it; reach 3.3 to 5.2 mm beyond the flat part. Back corners beside the windway exit: none: the pocket's back edge follows the window (pocket_back_margin_mm) |
| `ergo_finger_pitch` | pass | left 16.8 / 17.3 / 17.0 mm, right 16.7 / 17.5 / 17.7 mm (pinky, ring, middle, index; straight 3D distance); ok 16.5 to 20.5 mm; at the outer skin: left 17.4 / 17.9 / 18.4, right 17.0 / 17.7 / 18.8 mm |
| `ergo_hand_span` | WARN | hand span out of range: left hand 49.3 mm, right hand 50.0 mm. Measured: left 49.3 mm, right 50.0 mm (pinky to index, plan view); ok 50 to 60 mm; at the outer skin: left 51.5, right 51.0 mm |
| `ergo_arch` | pass | left ring +3.3, left middle +3.9, right ring +3.9, right middle +4.9 mm off the pinky to index line, + toward the fingertips; ok +0.5 to +7 mm |
| `ergo_hands_parallel` | pass | angle between the two hand lines +4.6° (+ = they open toward the tail); ok within ±10° |
| `ergo_hand_offset` | pass | the right-hand line is 27.3 mm nearer the player than the left-hand line; ok 18 to 28 mm. Tilt against the body axis, reported only: left line +18.9°, right line +14.3° (+ = the tail end of the line is farther from the player) |
| `ergo_index_meet` | pass | R index from L index: 27.3 mm across (toward the player), -6.9 mm along the hand axis (− = toward the bulb: the hands overlap); ok 18 to 28 mm across, -22 to +5 mm along |
| `ergo_subholes` | pass | sub1 from L_ring: 8.8 mm, +0° off the normal of the left-hand line (+8.7 mm forward, +0.0 mm toward the index); at the outer skin 10.1 mm; sub2 from R_middle: 7.9 mm, +0° off the normal of the right-hand line (+7.8 mm forward, +0.0 mm toward the index); at the outer skin 9.2 mm; ok 7 to 11 mm from the nearest finger hole, within 20° of the normal |
| `ergo_rest_space` | pass | land past the pinky holes, from the hole edge along the hand axis: bulb 14.0 mm (centre 17.9), tail 19.8 mm (centre 21.6); ok at least 10 mm |
| `ergo_hole_lean_end` | pass | lean along the hand axis toward the nearer end (− = toward the middle): L_pinky +14°, L_ring +4°, L_middle -5°, L_index -20°, R_pinky +12°, R_ring +9°, R_middle +5°, R_index -6°; ok up to 20° |
| `ergo_hole_lean_side` | pass | lean across the hand axis toward the covering hand (left hand: the far side; right hand: the player; − = away from it): L_pinky -1°, L_ring +2°, L_middle +11°, L_index +37°, R_pinky +13°, R_ring +9°, R_middle +16°, R_index +41°; ok up to 45° toward it and up to 5° away |
| `ergo_thumbs` | pass | along the hand axis, + toward the tail: R thumb -7.9 mm from R middle (ok -8 to +3), L thumb +4.4 mm from L pinky (ok +4 to +10) |

## Warnings

Soft checks (the hand layout, and the edited shell) outside their range. They are measurements to judge, not failures.

- `shell_hole_walls`: edited shell: wall at the holes from 1.99 mm (R_thumb) to 3.15 mm (R_index); the rule's wall is 4 mm. Each hole is sized for its own wall; more than 1 mm from the rule's wall, which no test print has measured: L_ring 3.00 mm, L_thumb 1.99 mm, R_thumb 1.99 mm
- `ergo_hand_span`: hand span out of range: left hand 49.3 mm, right hand 50.0 mm. Measured: left 49.3 mm, right 50.0 mm (pinky to index, plan view); ok 50 to 60 mm; at the outer skin: left 51.5, right 51.0 mm

## Hand layout

Measured in the frame of the hands (`ocarina_addon/ergonomics.py`, the metrics of docs/06). The `ergo_*` checks use the hole centres **on the cavity surface**, as docs/06 did for the add-on bodies. The column *at the outer skin* gives the same number 4 mm further out along each hole axis, where the fingers are; the hole axes spread outward, so it is larger. It decides nothing.

| Quantity | On the cavity surface (checked) | At the outer skin |
| --- | --- | --- |
| Left hand, pinky → ring → middle → index, straight 3D distance | 16.8 / 17.3 / 17.0 mm | 17.4 / 17.9 / 18.4 mm |
| Right hand, pinky → ring → middle → index, straight 3D distance | 16.7 / 17.5 / 17.7 mm | 17.0 / 17.7 / 18.8 mm |
| Hand span pinky to index, left / right (plan view) | 49.3 / 50.0 mm | 51.5 / 51.0 mm |
| Pinky to pinky (plan view) | 96.2 mm | 98.2 mm |
| Arch, ring and middle: left / right | 3.3, 3.9 / 3.9, 4.9 mm | 3.9, 4.7 / 4.7, 5.7 mm |
| Angle between the hand lines | 4.6° | 5.2° |
| Right-hand line nearer the player by | 27.3 mm | 31.8 mm |
| R index from L index: across / along the hand axis | 27.3 / -6.9 mm | 31.8 / -9.6 mm |
| sub1: nearest finger hole, distance, off the normal of that hand line | L_ring, 8.81 mm, 0° | L_ring, 10.09 mm, -5° |
| sub2: nearest finger hole, distance, off the normal of that hand line | R_middle, 7.85 mm, 0° | R_middle, 9.22 mm, -4° |
| L thumb from L pinky / R thumb from R middle, along the hand axis | 4.4 / -7.9 mm | 5.0 / -7.4 mm |
| Body end from the pinky hole centre, bulb / tail (plan view, along the hand axis) | 17.9 / 21.6 mm | – |
| The same from the hole edge (the rest space) | 14.0 / 19.8 mm | – |

Lean of each finger hole (angle of the hole axis against the normal of the finger face). *Toward the end*: along the hand axis toward the nearer end of the body. *Toward the hand*: across the hand axis toward the hand that covers the hole (left hand: the far side; right hand: the player).

| Hole | Total lean | Toward the end | Toward the hand | Mostly toward |
| --- | --- | --- | --- | --- |
| L_pinky | 14° | +14° | -1° | bulb |
| L_ring | 4° | +4° | +2° | bulb |
| L_middle | 12° | -5° | +11° | far |
| L_index | 40° | -20° | +37° | far |
| R_pinky | 18° | +12° | +13° | player |
| R_ring | 13° | +9° | +9° | player |
| R_middle | 17° | +5° | +16° | player |
| R_index | 41° | -6° | +41° | player |

Layout record: kind `template`; sub1 slides 8.81 mm from L_ring (preset 8.80845 mm); sub2 slides 7.85 mm from R_middle (preset 7.34038 mm); smallest planned gaps sub1–L_ring 4.13, sub2–R_middle 4.76, L_ring–L_pinky 9.77, L_ring–L_middle 10.40, L_middle–L_index 10.64 mm.
- PROPORTIONAL LAYOUT (an ergonomic change): the hand template and its offsets are 0.9787 x the millimetre template (preset value layout_scale: the body of 80 cm3 scaled to this volume)
- MOVED HAND (an ergonomic change): the left hand's holes moved +3.23 mm along the body (+ toward the tail) and +2.54 mm across (+ toward the far side), and turned +3.4 deg (preset values hand_shift_mm, hand_turn_deg)
- MOVED HAND (an ergonomic change): the right hand's holes moved -1.08 mm along the body (+ toward the tail) and -3.62 mm across (+ toward the far side), and turned -0.7 deg (preset values hand_shift_mm, hand_turn_deg)
- MOVED THUMB HOLE (an ergonomic change): L_thumb moved -5.38294 mm along the hand axis (+ toward the tail) and +4.89358 mm across it (preset value thumb_offsets_mm)
- MOVED THUMB HOLE (an ergonomic change): R_thumb moved -2.34892 mm along the hand axis (+ toward the tail) and -0.440423 mm across it (preset value thumb_offsets_mm)
- sub2: the slide from R_middle was lengthened from 7.34038 to 7.85 mm to keep the 3.4 mm edge gap, or 2 mm between two inward tubes (largest slide 11 mm)
- the hole positions are those of the base; the diameters are sized for the wall measured at each hole of the edited shell

## Volumes

- Cavity mesh: loft 73.2364 cm³ + voicing pocket 0.8997 cm³ = 74.1361 cm³; kernel target 74.1362 cm³.
- Capped air: 75.0101 cm³ measured on the STL by column integration (0.25 mm grid), 75.0080 cm³ as the air mesh; target 75.0000 cm³ (kernel V0 75.0000 cm³, volume factor 1). Kernel bookkeeping: 0.952 cm³ of air in the holes, 0.088 cm³ of tube wall.
- Plastic volume of the body 62.33 cm³. Air with the window throat (FEM export) 75.2366 cm³.
- Exported air files: capped 75.0080 cm³ (manifold True, shells 1); with throat 75.2366 cm³ (manifold True).
- Cavity-mode desk check: first mode 1885 Hz, second 3204 Hz, top note 1396.9 Hz, speed of sound 347.3 m/s; voxel volume 75.02 cm³ on the 1.5 mm grid; numpy 2.5.5, scipy 1.18.1, python 3.12.16.

## Booleans

| Step | Solver | Volume change mm³ | Expected mm³ | Manifold |
| --- | --- | --- | --- | --- |
| shell + neck | MANIFOLD | +9653.98 | between -0 and +24818 | yes |
| cavity + voicing pocket (air) | MANIFOLD | +899.70 | between +0 and +1237 | yes |
| envelope - cavity air | MANIFOLD | -74136.14 | -74136.14 | yes |
| tube sub1 | MANIFOLD | +10.53 | +11.68 | yes |
| tube sub2 | MANIFOLD | +103.08 | +104.19 | yes |
| tube R_middle | MANIFOLD | +10.82 | +12.12 | yes |
| hole sub1 | MANIFOLD | -25.65 | -25.77 | yes |
| hole sub2 | MANIFOLD | -54.11 | -54.22 | yes |
| hole R_pinky | MANIFOLD | -30.98 | -30.87 | yes |
| hole R_ring | MANIFOLD | -42.02 | -41.94 | yes |
| hole R_middle | MANIFOLD | -27.35 | -27.49 | yes |
| hole R_index | MANIFOLD | -73.29 | -73.08 | yes |
| hole L_ring | MANIFOLD | -93.92 | -93.71 | yes |
| hole L_middle | MANIFOLD | -131.64 | -131.24 | yes |
| hole L_index | MANIFOLD | -66.43 | -66.26 | yes |
| hole L_thumb | MANIFOLD | -126.46 | -125.49 | yes |
| hole R_thumb | MANIFOLD | -184.21 | -182.49 | yes |
| hole L_pinky | MANIFOLD | -140.20 | -139.48 | yes |
| window throat + labium ramp | MANIFOLD | -963.17 | -963.07 | yes |
| windway | MANIFOLD | -880.54 | -880.34 | yes |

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
| Windway roof thickness / floor lip at the exit | 2.99 / 2.48 mm | – |
| Free depth below the window (keep-out 10 mm) | 29.5 mm | – |
| Neck: mouth end width × depth; width × depth where it meets the body | 13.4 × 9.5 mm; 37.2 × 25.4 mm (at least 1.2 mm of plastic around the pipe) | – |
| Pocket blend: reach beyond the flat part until it meets the chamber wall | 3.3 to 5.2 mm (125 of 125 directions end on it) | radius 12 mm |
| Plastic above the outer face, seen from the window rim (keep-out flare 45°) | at most 9.1° steep, 4.2 mm high | at most 45° |

## Holes, measured on the mesh

Diameter: from the area of the bore in a slice at mid wall. Chimney: a ray along the hole axis through the wall before the hole is cut (doc 02, Phase 4 step 5). Bore wall: mean length of the cut bore wall in the final mesh (it is a little longer than the axis chimney on a curved wall). Axis: angle between the bore axis and the normal of the cavity mesh.

| Hole | Deck | d kernel | d measured | Error | Chimney kernel | Chimney measured | Error | Bore wall | Tube | Axis ° | Moved | Nearest gap | To window | To ramp |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sub1 | top | 3.058 | 3.058 | -0.0000 | 3.51 | 3.502 | -0.0000 | 3.48 | 0.50 mm, wall 1.20 | 0.12 | 0.00 | 4.13 (L_ring) | 33.1 | 33.1 |
| sub2 | top | 3.034 | 3.034 | +0.0000 | 7.50 | 7.498 | -0.0000 | 7.47 | 4.50 mm, wall 1.20 | 0.82 | 0.52 | 4.76 (R_middle) | 47.2 | 42.1 |
| R_pinky | top | 3.617 | 3.617 | +0.0000 | 3.01 | 3.006 | +0.0015 | 3.02 | – | 0.39 | 0.00 | 12.83 (R_ring) | 71.3 | 64.0 |
| R_ring | top | 4.218 | 4.218 | +0.0000 | 3.00 | 3.002 | +0.0013 | 3.01 | – | 0.87 | 0.00 | 12.83 (R_pinky) | 57.9 | 51.5 |
| R_middle | top | 3.160 | 3.160 | -0.0000 | 3.51 | 3.502 | -0.0000 | 3.47 | 0.50 mm, wall 1.20 | 0.32 | 0.00 | 4.76 (sub2) | 45.9 | 41.4 |
| R_index | top | 5.432 | 5.432 | -0.0000 | 3.15 | 3.147 | +0.0040 | 3.18 | – | 1.06 | 0.00 | 13.37 (R_middle) | 32.3 | 31.4 |
| L_ring | top | 6.308 | 6.308 | -0.0000 | 3.00 | 3.000 | +0.0047 | 3.01 | – | 0.47 | 0.00 | 4.13 (sub1) | 35.3 | 34.8 |
| L_middle | top | 7.463 | 7.463 | +0.0000 | 3.00 | 3.001 | +0.0045 | 3.02 | – | 0.31 | 0.00 | 10.40 (L_ring) | 36.4 | 35.9 |
| L_index | top | 5.179 | 5.179 | -0.0000 | 3.14 | 3.140 | +0.0034 | 3.17 | – | 1.13 | 0.00 | 10.64 (L_middle) | 41.8 | 37.2 |
| L_thumb | bottom | 8.957 | 8.957 | -0.0000 | 1.99 | 2.000 | -0.0000 | 2.01 | – | 0.75 | 0.00 | 22.37 (L_pinky) | 18.6 | 8.7 |
| R_thumb | bottom | 10.805 | 10.805 | -0.0000 | 1.99 | 2.000 | -0.0000 | 2.02 | – | 0.87 | 0.00 | 23.14 (L_index) | 21.6 | 11.8 |
| L_pinky | top | 7.694 | 7.694 | -0.0000 | 3.00 | 3.002 | +0.0057 | 3.03 | – | 0.55 | 0.00 | 9.77 (L_ring) | 37.8 | 34.3 |

All lengths in millimetres.

## Edited shell (shell-edit build, prototype)

The outer shell (89008 triangles, 129.53 cm³ solid) and the neck (4736 triangles) were edited after the add-on made them, and this body was cut out of them. The chamber, the voicing and the hole positions are the add-on's. The wall at each hole was measured on the edited shell and each hole was sized for it, in 2 sizing rounds; the chamber was solved again so that the capped air is still V0 (chamber 74.136 cm³; 73.290 cm³ on the base).

*Wall*: the rule's wall (4 mm) plus the mean of what the edit added over the hole. *On the axis*: the edited shell along the hole axis. *Rim relief*: how much the added plastic varies around the rim.

| Hole | Wall | Added by the edit | On the axis | Rim relief | d on the base | d cut | Change |
| --- | --- | --- | --- | --- | --- | --- | --- |
| sub1 | 3.009 | -0.991 | 3.002 | 0.01 | 3.211 | 3.058 | -0.153 |
| sub2 | 3.001 | -0.999 | 2.998 | 0.00 | 3.034 | 3.034 | +0.000 |
| R_pinky | 3.005 | -0.995 | 3.004 | 0.01 | 3.991 | 3.617 | -0.375 |
| R_ring | 3.001 | -0.999 | 3.000 | 0.01 | 4.633 | 4.218 | -0.415 |
| R_middle | 3.006 | -0.994 | 3.002 | 0.01 | 3.315 | 3.160 | -0.155 |
| R_index | 3.152 | -0.848 | 3.143 | 0.20 | 5.830 | 5.432 | -0.398 |
| L_ring | 2.999 | -1.001 | 2.995 | 0.01 | 6.824 | 6.308 | -0.516 |
| L_middle | 3.000 | -1.000 | 2.996 | 0.01 | 8.014 | 7.463 | -0.550 |
| L_index | 3.144 | -0.856 | 3.136 | 0.18 | 5.557 | 5.179 | -0.377 |
| L_thumb | 1.994 | -2.006 | 2.000 | 0.02 | 10.252 | 8.957 | -1.295 |
| R_thumb | 1.992 | -2.008 | 2.000 | 0.03 | 12.106 | 10.805 | -1.301 |
| L_pinky | 3.001 | -0.999 | 2.996 | 0.02 | 8.178 | 7.694 | -0.484 |

All lengths in millimetres.

## Wall and topology

- Plain wall (cavity to outside along the normal, 4404 rays): minimum 1.999 mm, median 4.321 mm.
- Thinnest plastic of the finished body away from the voicing and the tubes (6000 rays): 1.75 mm at (-5.6, -54.4, 7.7).
- Topology of the STL: 320570 triangles, manifold True, shells 1, boundary edges 0, non-manifold edges 0, zero-length edges 0, degenerate triangles 0, self-intersections 0, genus 13.

