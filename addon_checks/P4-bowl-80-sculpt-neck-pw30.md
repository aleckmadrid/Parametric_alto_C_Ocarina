# Geometry check: P4-bowl-80-sculpt-neck-pw30

Written by `tools/geometry_check_variant.py -- P4-bowl 80 sculpt-neck-pw30 windway_length_mm=50 neck_side_wall_mm=2.5 neck_base_width_mm=38 neck_width_exponent=1.5 neck_cover_mm=3.3 neck_floor_mm=3.3 neck_base_depth_mm=26 neck_depth_exponent=1.5 neck_tilt_deg=0 thumb_patch_wall_mm=3 thumb_partitions=1`: preset P4-bowl with windway_length_mm=50 neck_side_wall_mm=2.5 neck_base_width_mm=38 neck_width_exponent=1.5 neck_cover_mm=3.3 neck_floor_mm=3.3 neck_base_depth_mm=26 neck_depth_exponent=1.5 neck_tilt_deg=0 thumb_patch_wall_mm=3 thumb_partitions=1. Every measured number comes from the STL file `addon_out/P4-bowl-80-sculpt-neck-pw30/P4-bowl-80-sculpt-neck-pw30.stl`, read back from disk (292804 triangles).

Result: **no unexpected failure**; expected by the notes: hole_limits[print] (fail), hole_limits[nominal] (fail); 3 warnings (soft checks, never failures): shell_hole_walls, ergo_finger_pitch, ergo_hole_lean_side. Build and check time 145 s.

- Preset P4-bowl, V0 80.00 cm³, voice rating soft, holes cut at the `print` diameters.
- Voicing hash `6d05b21b49e8`: teardrop window 8.89 × 9.05 mm, 62.84 mm², windway exit 1.20 × 9.05 mm, W/h 7.41.
- Build (in the hash): ellipse cut, 3 mm per side, opened into a round bowl 29.06 x 24.00 mm (xw -2 to 22), set 2.2 mm deep, shelf 0°; windway +4° against the body; cone neck, its outer flank along the pipe; pocket blend 12 mm. **Prototype settings that are not in the voicing hash:** neck_base_width_mm = 38, neck_base_depth_mm = 26, neck_side_wall_mm = 2.5, neck_cover_mm = 3.3, neck_depth_exponent = 1.5, neck_width_exponent = 1.5, neck_floor_mm = 3.3, neck_tilt_deg = 0, pocket_back_margin_mm = 0.05.
- **Round bowl (an option, not the rule; window_cut `bowl`, in the hash):** measured 1.32 mm deep, 4.28 mm of plastic under it, 2.12 mm over the windway's roof, the window's walls kept exactly to 2.52 mm; the hole at the bowl's floor xw 0.00 to 17.79, y -8.11 to +8.24 mm; cutter 2900.5 mm³.
- **The window's throat with the bowl** (kernel, pre-calibration, η_w prior): effective wall t_eff 2.403 mm to the rule's outer face, 2.438 mm to the bowl's rim (z 4.26 mm); the rule's ellipse cut alone 2.440 mm; the kernel takes the wall, 4 mm. The kernel's V0 for this window with each: 93.37, 93.02, 93.01 and 80.00 cm³.
- **Uneven wall (an option of the shell-edit build):** 3.00 mm on the finger deck to 6.00 mm on the thumb face (wall_front_less_mm 1, wall_back_more_mm 2, refined within 30, 24 mm of the window); shell 136.58 cm³ solid (130.63 cm³ with the rule's wall).
- **Partitions (thumb_partitions, after US 7,799,980 B1 and the Spencer workshop photos):** two walls across the thumb-face half where the pockets meet: a round crest 3 mm thick at the top and 5 mm at the floor, on concave flanks (radius 0.65 x the wall's height, at most 10 mm) sweeping into the floor and up the side walls, a round bowl rising from each thumb hole's rim and one from the labium's keep-out to the crest, blended smoothly; their height solved at 19.7 % of the chamber's height so that they take back 1.114 cm³ (the pockets' air); the share of the section is the wall with its flanks on its centre plane: beside L_thumb at x -14.9 mm, top 5.5 mm (floor -0.5, roof 29.8), flanks 3.9 mm, 14 % of the section, 12.0 mm from the labium; beside R_thumb at x +16.5 mm, top 5.8 mm (floor 0.1, roof 29.2), flanks 3.7 mm, 15 % of the section, 13.2 mm from the labium.
- **Thumb patches inside (an option of the shell-edit build):** the chamber pushed out around each thumb hole so that 3 mm of plastic is left within L_thumb 6.9, R_thumb 7.9 mm of the hole's centre (the hole's radius and 1.5 mm), fading back over 4 mm; the outside is not touched (thumb_patch_wall_mm, thumb_patch_radius_mm). The chamber's change +1.787 cm³, pockets deepest at the holes (L_thumb 2.99 mm, R_thumb 2.99 mm); the partitions took that air back, the loft held at the shell's scale, so the capped air stays V0 (loft scale 1.32110, internal length 132.11 mm).
- **MOVED THUMB HOLE (an ergonomic change):** L_thumb moved -4 mm along the hand axis (+ toward the tail) and +0 mm across it (preset value `thumb_offsets_mm`).
- Cavity spine length 132.11 mm (length behind the kernel's c/(2L) estimate: 132.11 mm, caller).
- Hole names are the kernel's. The subholes are `sub1` and `sub2`: sub1 = sub_L (left subhole, opens B4), sub2 = sub_R (right subhole, opens C5).

## Checks

`pass` is what the docs call ok. `WARN` marks a soft ergonomic check outside its range: a warning is never a failure. `info` is a reported number that decides nothing.

| Check | Result | Message |
| --- | --- | --- |
| `range_ratio` | pass | sum(G_i) / (eta_w G_w) = 8.91; single-chamber ceiling 10.0 |
| `cavity_mode_c2L` | info | kernel estimate from the length of the chamber, reported only: c/(2L) = 0.94 x F6: the first cavity mode lies below the top note (the kernel's own status: fail). c/(2L) is the lowest estimate; the verdict is `cavity_mode_computed` |
| `wh_ratio` | pass | W/h = 7.41 (band 7..10) |
| `hole_limits[print]` | FAIL (expected) | R_thumb 12.13 mm above the 12 mm pad limit |
| `hole_limits[nominal]` | FAIL (expected) | R_thumb 13.94 mm above the 12 mm pad limit |
| `cavity_mode_computed` | pass | first cavity mode of the capped air mesh (P4-bowl-80-sculpt-neck-pw30_air_capped.stl; holes and window closed): 1846 Hz = 1.32 × F6 on a 1.5 mm grid of 23690 cells (2 mm grid: 1837 Hz). Rule: pass at 1.3 × F6 or more, needs_fem from 1 to 1.3, fail below 1. This is a desk check with closed holes: the 1.3 margin is a guess, and the Stage 2 spectra remain the real test |
| `volume_cavity_mesh` | pass | cavity mesh (loft 78.062 + voicing pocket 0.724) = 78.7856 cm³ against the kernel's 78.7856 cm³: -0.0000 % (limit 0.5 %) |
| `volume_capped_air` | pass | capped air measured on the final mesh 79.8429 cm³ (-0.1964 %), air mesh 80.0077 cm³ (+0.0097 %), against V0 80.0000 cm³ (limit 0.5 %) |
| `booleans` | pass | 18 Booleans, all manifold, each volume change as expected (largest deviation 1.32 % of the expected change) |
| `topology` | pass | manifold True, shells 1, boundary edges 0, non-manifold edges 0, zero-length edges 0, degenerate triangles 0, self-intersections 0, genus 13 (expected 13: 12 holes, the window and the windway) |
| `voicing_hash` | pass | hash 6d05b21b49e8; recomputed from the record: 6d05b21b49e8 |
| `voicing_dimensions` | pass | measured on the mesh: window 8.890 × 9.048 mm, 62.83 mm² (record 8.890 × 9.048, 62.84); windway exit 1.200 × 9.048 mm, inlet 3.000 × 9.048 mm; labium 20.00°, edge 0.400 mm, offset -0.200 mm; the window area is the free opening seen along the normal (widest there: 9.048 mm) |
| `voicing_orientation` | pass | windway exit faces the labium: True; broad end at the windway: True (widest point 4.42 mm from the exit, window 8.89 mm long); window opens outward: True |
| `voicing_keepouts` | pass | inside: 0 of 3000 sample points within 10 mm of the labium are plastic; free depth below the window 30.2 mm; no tube inside the keep-out; outside: 0 points of the surface inside the 45° flare from the window rim (the plastic above the outer face stands at most 12° steep seen from the rim, 4.2 mm high; allowed up to 45°) |
| `windway_floor_lip` | pass | plastic under the windway floor at the exit: 2.43 mm (at least 0.8 mm); windway roof 2.99 mm |
| `windway_mouth_end` | pass | the pipe is open at the mouth end of the neck |
| `hole_sizes_phase4_gate` | pass | 12 holes measured on the mesh against the kernel: largest diameter error -0.0000 mm (R_pinky), largest chimney error +0.0068 mm (L_pinky); limit 0.05 mm |
| `shell_hole_walls` | WARN | edited shell: wall at the holes from 2.99 mm (R_thumb) to 3.04 mm (sub1); the rule's wall is 4 mm. Each hole is sized for its own wall; more than 1 mm from the rule's wall, which no test print has measured: L_ring 3.00 mm, L_middle 3.00 mm, L_thumb 3.00 mm, R_thumb 2.99 mm |
| `shell_hole_rims` | pass | edited shell: relief around the rim of a hole, against the plain skin: at most 0.04 mm (R_index); every rim is within 0.5 mm |
| `inward_tubes` | pass | sub2: length 4.000 mm (kernel 4.0), wall 1.198 mm, 24.2 mm to the opposite wall, 40.6 mm to the labium |
| `hole_axes` | pass | largest angle between a hole axis and the cavity mesh normal: 1.20° (sub1); limit 2.0° |
| `hole_spacing` | pass | smallest edge gap 4.41 mm (sub2 to R_middle); at least 3.4 mm |
| `hole_layout` | pass | record of moves: largest move from the layout position 0.00 mm (sub1; up to 2 mm allowed); layout 'template'; sub1 slides 10.00 mm from L_ring; sub2 slides 7.50 mm from R_middle; MOVED THUMB HOLE (an ergonomic change): L_thumb moved -4 mm along the hand axis (+ toward the tail) and +0 mm across it (preset value thumb_offsets_mm); R_index: the sideways offset was limited from -12.1 to -8.9 mm (35 % of the half section there); L_index: the sideways offset was limited from +11.4 to +9.3 mm (35 % of the half section there); the hole positions are those of the base; the diameters are sized for the wall measured at each hole of the edited shell; the finger pitch is never compressed: a deck that is too short shows in the ergo_* checks |
| `hole_to_voicing` | pass | nearest hole edge to the window: L_thumb, 18.0 mm (at least 10 mm); no hole touches the voicing block or the labium ramp; the most plastic of the neck beside a rim: 0.00 mm (sub1; counted from 0.3 mm) |
| `bowl_local_plastic` | pass | no plate thinner than its region allows; narrower than 0.4 mm (ledges, not printed as plates): windway_floor 0.13 mm² down to 0.15 mm, surround 0.48 mm² down to 0.00 mm (least plate / least edge / limit: windway_floor 0.15 / 0.15 / 0.80, windway_roof 1.46 / 1.46 / 1.32, windway_roof_in_window 2.52 / 0.00 / 0.40, labium – / 0.44 / 0.33, surround 0.00 / 0.00 / 0.40 mm along the inward normals, 107644 probes 0.25 mm apart; an edge, its far surface more than 15° from parallel, is reported only); the pocket is joined to the chamber (the capped air is one piece) |
| `hole_seal_surface` | pass | every hole keeps an uncut outside around its rim (least sub2 2.2 mm of 2.2 probed; at least 0.5 mm, a provisional limit: the margin a rim keeps from the voicing) |
| `wall_thickness` | pass | plain wall, cavity to outside along the normal: minimum 2.998 mm, median 4.386 mm (edited shell: at least 1.32 mm, three printed walls; the base has 4.0 mm; 4403 rays). Thinnest plastic of the finished body away from the voicing and the tubes: 1.74 mm (it must be at least 0.4 mm, one extrusion line) |
| `pocket_blend` | pass | the pocket ceiling falls away behind the labium on a 12 mm radius until it meets the chamber wall: 125 of 125 directions around the labium half of the window meet it; reach 2.9 to 5.0 mm beyond the flat part. Back corners beside the windway exit: none: the pocket's back edge follows the window (pocket_back_margin_mm) |
| `ergo_finger_pitch` | WARN | finger pitch out of range: L_middle to L_index 16.2 mm. Measured: left 17.1 / 17.7 / 16.2 mm, right 17.1 / 18.0 / 16.8 mm (pinky, ring, middle, index; straight 3D distance); ok 16.5 to 20.5 mm; at the outer skin: left 17.7 / 18.2 / 17.1, right 17.4 / 18.3 / 17.5 mm |
| `ergo_hand_span` | pass | left 50.1 mm, right 50.3 mm (pinky to index, plan view); ok 50 to 60 mm; at the outer skin: left 51.9, right 51.4 mm |
| `ergo_arch` | pass | left ring +3.0, left middle +3.2, right ring +3.3, right middle +3.5 mm off the pinky to index line, + toward the fingertips; ok +0.5 to +7 mm |
| `ergo_hands_parallel` | pass | angle between the two hand lines +1.6° (+ = they open toward the tail); ok within ±10° |
| `ergo_hand_offset` | pass | the right-hand line is 18.6 mm nearer the player than the left-hand line; ok 18 to 28 mm. Tilt against the body axis, reported only: left line +14.1°, right line +12.5° (+ = the tail end of the line is farther from the player) |
| `ergo_index_meet` | pass | R index from L index: 18.6 mm across (toward the player), +0.9 mm along the hand axis (− = toward the bulb: the hands overlap); ok 18 to 28 mm across, -22 to +5 mm along |
| `ergo_subholes` | pass | sub1 from L_ring: 10.0 mm, +0° off the normal of the left-hand line (+9.7 mm forward, +0.0 mm toward the index); at the outer skin 11.6 mm; sub2 from R_middle: 7.5 mm, +0° off the normal of the right-hand line (+7.5 mm forward, +0.0 mm toward the index); at the outer skin 8.9 mm; ok 7 to 11 mm from the nearest finger hole, within 20° of the normal |
| `ergo_rest_space` | pass | land past the pinky holes, from the hole edge along the hand axis: bulb 14.8 mm (centre 18.8), tail 12.3 mm (centre 14.1); ok at least 10 mm |
| `ergo_hole_lean_end` | pass | lean along the hand axis toward the nearer end (− = toward the middle): L_pinky +13°, L_ring +5°, L_middle -3°, L_index -12°, R_pinky +19°, R_ring +14°, R_middle +9°, R_index +3°; ok up to 20° |
| `ergo_hole_lean_side` | WARN | R_pinky leans 10° away from the hand that covers it. Measured: lean across the hand axis toward the covering hand (left hand: the far side; right hand: the player; − = away from it): L_pinky -5°, L_ring -3°, L_middle +4°, L_index +20°, R_pinky -10°, R_ring -4°, R_middle +7°, R_index +23°; ok up to 45° toward it and up to 5° away |
| `ergo_thumbs` | pass | along the hand axis, + toward the tail: R thumb -6.9 mm from R middle (ok -8 to +3), L thumb +5.5 mm from L pinky (ok +4 to +10) |

## Warnings

Soft checks (the hand layout, and the edited shell) outside their range. They are measurements to judge, not failures.

- `shell_hole_walls`: edited shell: wall at the holes from 2.99 mm (R_thumb) to 3.04 mm (sub1); the rule's wall is 4 mm. Each hole is sized for its own wall; more than 1 mm from the rule's wall, which no test print has measured: L_ring 3.00 mm, L_middle 3.00 mm, L_thumb 3.00 mm, R_thumb 2.99 mm
- `ergo_finger_pitch`: finger pitch out of range: L_middle to L_index 16.2 mm. Measured: left 17.1 / 17.7 / 16.2 mm, right 17.1 / 18.0 / 16.8 mm (pinky, ring, middle, index; straight 3D distance); ok 16.5 to 20.5 mm; at the outer skin: left 17.7 / 18.2 / 17.1, right 17.4 / 18.3 / 17.5 mm
- `ergo_hole_lean_side`: R_pinky leans 10° away from the hand that covers it. Measured: lean across the hand axis toward the covering hand (left hand: the far side; right hand: the player; − = away from it): L_pinky -5°, L_ring -3°, L_middle +4°, L_index +20°, R_pinky -10°, R_ring -4°, R_middle +7°, R_index +23°; ok up to 45° toward it and up to 5° away

## Hand layout

Measured in the frame of the hands (`ocarina_addon/ergonomics.py`, the metrics of docs/06). The `ergo_*` checks use the hole centres **on the cavity surface**, as docs/06 did for the add-on bodies. The column *at the outer skin* gives the same number 4 mm further out along each hole axis, where the fingers are; the hole axes spread outward, so it is larger. It decides nothing.

| Quantity | On the cavity surface (checked) | At the outer skin |
| --- | --- | --- |
| Left hand, pinky → ring → middle → index, straight 3D distance | 17.1 / 17.7 / 16.2 mm | 17.7 / 18.2 / 17.1 mm |
| Right hand, pinky → ring → middle → index, straight 3D distance | 17.1 / 18.0 / 16.8 mm | 17.4 / 18.3 / 17.5 mm |
| Hand span pinky to index, left / right (plan view) | 50.1 / 50.3 mm | 51.9 / 51.4 mm |
| Pinky to pinky (plan view) | 103.1 mm | 105.0 mm |
| Arch, ring and middle: left / right | 3.0, 3.2 / 3.3, 3.5 mm | 3.4, 3.7 / 3.6, 3.8 mm |
| Angle between the hand lines | 1.6° | 0.9° |
| Right-hand line nearer the player by | 18.6 mm | 21.5 mm |
| R index from L index: across / along the hand axis | 18.6 / 0.9 mm | 21.5 / -0.5 mm |
| sub1: nearest finger hole, distance, off the normal of that hand line | L_ring, 10.00 mm, 0° | L_ring, 11.55 mm, -4° |
| sub2: nearest finger hole, distance, off the normal of that hand line | R_middle, 7.50 mm, 0° | R_middle, 8.88 mm, -4° |
| L thumb from L pinky / R thumb from R middle, along the hand axis | 5.5 / -6.9 mm | 5.7 / -6.7 mm |
| Body end from the pinky hole centre, bulb / tail (plan view, along the hand axis) | 18.8 / 14.1 mm | – |
| The same from the hole edge (the rest space) | 14.8 / 12.3 mm | – |

Lean of each finger hole (angle of the hole axis against the normal of the finger face). *Toward the end*: along the hand axis toward the nearer end of the body. *Toward the hand*: across the hand axis toward the hand that covers the hole (left hand: the far side; right hand: the player).

| Hole | Total lean | Toward the end | Toward the hand | Mostly toward |
| --- | --- | --- | --- | --- |
| L_pinky | 14° | +13° | -5° | bulb |
| L_ring | 6° | +5° | -3° | bulb |
| L_middle | 5° | -3° | +4° | far |
| L_index | 23° | -12° | +20° | far |
| R_pinky | 21° | +19° | -10° | tail |
| R_ring | 14° | +14° | -4° | tail |
| R_middle | 12° | +9° | +7° | tail |
| R_index | 23° | +3° | +23° | player |

Layout record: kind `template`; sub1 slides 10.00 mm from L_ring (preset 10 mm); sub2 slides 7.50 mm from R_middle (preset 7.5 mm); smallest planned gaps sub2–R_middle 4.41, sub1–L_ring 5.18, L_middle–L_index 9.65, L_ring–L_pinky 9.81, L_ring–L_middle 10.45 mm.
- MOVED THUMB HOLE (an ergonomic change): L_thumb moved -4 mm along the hand axis (+ toward the tail) and +0 mm across it (preset value thumb_offsets_mm)
- R_index: the sideways offset was limited from -12.1 to -8.9 mm (35 % of the half section there)
- L_index: the sideways offset was limited from +11.4 to +9.3 mm (35 % of the half section there)
- the hole positions are those of the base; the diameters are sized for the wall measured at each hole of the edited shell

## Volumes

- Cavity mesh: loft 78.0615 cm³ + voicing pocket 0.7241 cm³ = 78.7856 cm³; kernel target 78.7856 cm³.
- Capped air: 79.8429 cm³ measured on the STL by column integration (0.25 mm grid), 80.0077 cm³ as the air mesh; target 80.0000 cm³ (kernel V0 80.0000 cm³, volume factor 1). Kernel bookkeeping: 1.279 cm³ of air in the holes, 0.064 cm³ of tube wall.
- Plastic volume of the body 64.93 cm³. Air with the window throat (FEM export) 80.2591 cm³.
- Exported air files: capped 80.0077 cm³ (manifold True, shells 1); with throat 80.2591 cm³ (manifold True).
- Cavity-mode desk check: first mode 1846 Hz, second 3146 Hz, top note 1396.9 Hz, speed of sound 347.3 m/s; voxel volume 79.95 cm³ on the 1.5 mm grid; numpy 2.5.5, scipy 1.18.1, python 3.12.16.

## Booleans

| Step | Solver | Volume change mm³ | Expected mm³ | Manifold |
| --- | --- | --- | --- | --- |
| shell + neck | MANIFOLD | +10311.32 | between -0 and +26348 | yes |
| cavity + voicing pocket (air) | MANIFOLD | +724.06 | between +0 and +1263 | yes |
| envelope - cavity air | MANIFOLD | -78785.59 | -78785.59 | yes |
| tube sub2 | MANIFOLD | +92.24 | +93.48 | yes |
| hole sub1 | MANIFOLD | -21.79 | -21.78 | yes |
| hole sub2 | MANIFOLD | -51.39 | -51.51 | yes |
| hole R_pinky | MANIFOLD | -33.97 | -33.77 | yes |
| hole R_ring | MANIFOLD | -45.94 | -45.82 | yes |
| hole R_middle | MANIFOLD | -22.88 | -22.87 | yes |
| hole R_index | MANIFOLD | -75.02 | -74.85 | yes |
| hole L_ring | MANIFOLD | -103.24 | -103.01 | yes |
| hole L_middle | MANIFOLD | -144.91 | -144.45 | yes |
| hole L_index | MANIFOLD | -68.16 | -68.03 | yes |
| hole L_thumb | MANIFOLD | -244.43 | -243.04 | yes |
| hole R_thumb | MANIFOLD | -348.90 | -345.90 | yes |
| hole L_pinky | MANIFOLD | -153.75 | -152.96 | yes |
| window throat + labium ramp | MANIFOLD | -1001.57 | -1002.11 | yes |
| windway | MANIFOLD | -960.15 | -960.36 | yes |

## Voicing, measured on the mesh

| Quantity | Measured | Voicing record |
| --- | --- | --- |
| Window length (windway exit to labium) | 8.890 mm | 8.890 mm |
| Window width (broad end) | 9.048 mm | 9.048 mm |
| Window area | 62.83 mm² | 62.84 mm² |
| Widest point, from the windway exit | 4.419 mm | 4.419 mm |
| Windway exit height × width | 1.200 × 9.048 mm | 1.200 × 9.048 mm |
| Windway inlet height × width | 3.000 × 9.048 mm | 3.000 × 9.048 mm |
| Labium ramp angle | 20.00° | 20.00° |
| Labium edge thickness | 0.400 mm | 0.400 mm |
| Labium edge against the windway centre line | -0.200 mm | -0.200 mm |
| Windway roof thickness / floor lip at the exit | 2.99 / 2.43 mm | – |
| Free depth below the window (keep-out 10 mm) | 30.2 mm | – |
| Neck: mouth end width × depth; width × depth where it meets the body | 14.0 × 9.6 mm; 38.0 × 26.0 mm (at least 1.2 mm of plastic around the pipe) | – |
| Pocket blend: reach beyond the flat part until it meets the chamber wall | 2.9 to 5.0 mm (125 of 125 directions end on it) | radius 12 mm |
| Plastic above the outer face, seen from the window rim (keep-out flare 45°) | at most 12.0° steep, 4.2 mm high | at most 45° |

## Holes, measured on the mesh

Diameter: from the area of the bore in a slice at mid wall. Chimney: a ray along the hole axis through the wall before the hole is cut (doc 02, Phase 4 step 5). Bore wall: mean length of the cut bore wall in the final mesh (it is a little longer than the axis chimney on a curved wall). Axis: angle between the bore axis and the normal of the cavity mesh.

| Hole | Deck | d kernel | d measured | Error | Chimney kernel | Chimney measured | Error | Bore wall | Tube | Axis ° | Moved | Nearest gap | To window | To ramp |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sub1 | top | 3.023 | 3.023 | -0.0000 | 3.04 | 3.034 | +0.0007 | 3.04 | – | 1.20 | 0.00 | 5.18 (L_ring) | 32.9 | 32.9 |
| sub2 | top | 3.059 | 3.059 | -0.0000 | 7.01 | 7.004 | +0.0000 | 6.98 | 4.00 mm, wall 1.20 | 0.49 | 0.00 | 4.41 (R_middle) | 47.7 | 41.8 |
| R_pinky | top | 3.778 | 3.778 | -0.0000 | 3.01 | 3.012 | +0.0013 | 3.05 | – | 0.07 | 0.00 | 13.04 (R_ring) | 72.2 | 64.2 |
| R_ring | top | 4.409 | 4.409 | -0.0000 | 3.00 | 3.002 | +0.0033 | 3.02 | – | 0.02 | 0.00 | 13.04 (R_pinky) | 58.6 | 51.5 |
| R_middle | top | 3.115 | 3.115 | -0.0000 | 3.00 | 3.001 | +0.0039 | 3.01 | – | 0.25 | 0.00 | 4.41 (sub2) | 46.7 | 41.5 |
| R_index | top | 5.617 | 5.617 | -0.0000 | 3.02 | 3.019 | +0.0013 | 3.04 | – | 1.03 | 0.00 | 12.46 (R_middle) | 35.2 | 33.4 |
| L_ring | top | 6.614 | 6.614 | -0.0000 | 3.00 | 3.000 | +0.0024 | 3.01 | – | 0.92 | 0.00 | 5.18 (sub1) | 36.2 | 35.4 |
| L_middle | top | 7.833 | 7.833 | +0.0000 | 3.00 | 3.000 | +0.0035 | 3.01 | – | 0.67 | 0.00 | 9.65 (L_index) | 35.6 | 35.8 |
| L_index | top | 5.356 | 5.356 | -0.0000 | 3.02 | 3.018 | +0.0020 | 3.03 | – | 1.05 | 0.00 | 9.65 (L_middle) | 39.9 | 36.6 |
| L_thumb | bottom | 10.164 | 10.164 | +0.0000 | 3.00 | 3.000 | -0.0000 | 3.03 | – | 0.19 | 0.00 | 21.61 (L_pinky) | 18.0 | 8.6 |
| R_thumb | bottom | 12.129 | 12.129 | -0.0000 | 2.99 | 3.000 | +0.0000 | 3.04 | – | 0.19 | 0.00 | 20.36 (sub2) | 23.0 | 13.2 |
| L_pinky | top | 8.056 | 8.056 | +0.0000 | 3.00 | 3.002 | +0.0068 | 3.03 | – | 0.23 | 0.00 | 9.81 (L_ring) | 41.1 | 37.4 |

All lengths in millimetres.

## Edited shell (shell-edit build, prototype)

The outer shell (83996 triangles, 136.58 cm³ solid) and the neck (4736 triangles) were edited after the add-on made them, and this body was cut out of them. The chamber, the voicing and the hole positions are the add-on's. The wall at each hole was measured on the edited shell and each hole was sized for it, in 2 sizing rounds; the chamber was solved again so that the capped air is still V0 (chamber 78.786 cm³; 78.113 cm³ on the base).

*Wall*: the rule's wall (4 mm) plus the mean of what the edit added over the hole. *On the axis*: the edited shell along the hole axis. *Rim relief*: how much the added plastic varies around the rim.

| Hole | Wall | Added by the edit | On the axis | Rim relief | d on the base | d cut | Change |
| --- | --- | --- | --- | --- | --- | --- | --- |
| sub1 | 3.035 | -0.965 | 3.034 | 0.03 | 3.343 | 3.023 | -0.320 |
| sub2 | 3.008 | -0.992 | 3.004 | 0.01 | 3.057 | 3.059 | +0.002 |
| R_pinky | 3.012 | -0.988 | 3.011 | 0.04 | 4.161 | 3.778 | -0.382 |
| R_ring | 3.002 | -0.998 | 2.999 | 0.01 | 4.835 | 4.409 | -0.426 |
| R_middle | 3.001 | -0.999 | 2.997 | 0.00 | 3.452 | 3.115 | -0.337 |
| R_index | 3.020 | -0.980 | 3.018 | 0.04 | 6.094 | 5.617 | -0.477 |
| L_ring | 2.999 | -1.001 | 2.998 | 0.01 | 7.141 | 6.614 | -0.527 |
| L_middle | 2.998 | -1.002 | 2.996 | 0.01 | 8.395 | 7.833 | -0.562 |
| L_index | 3.019 | -0.981 | 3.016 | 0.04 | 5.805 | 5.356 | -0.448 |
| L_thumb | 2.996 | -1.004 | 3.000 | 0.01 | 10.758 | 10.164 | -0.594 |
| R_thumb | 2.995 | -1.005 | 3.000 | 0.03 | 12.715 | 12.129 | -0.586 |
| L_pinky | 3.001 | -0.999 | 2.995 | 0.02 | 8.563 | 8.056 | -0.506 |

All lengths in millimetres.

## Wall and topology

- Plain wall (cavity to outside along the normal, 4403 rays): minimum 2.998 mm, median 4.386 mm.
- Thinnest plastic of the finished body away from the voicing and the tubes (6000 rays): 1.74 mm at (16.8, 3.0, 5.9).
- Topology of the STL: 292804 triangles, manifold True, shells 1, boundary edges 0, non-manifold edges 0, zero-length edges 0, degenerate triangles 0, self-intersections 0, genus 13.

