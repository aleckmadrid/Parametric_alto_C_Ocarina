# Stage 2 · Round 1 bodies: generation report

Written by `ocarina_addon/headless.py -- stage2` on 2026-12-06. Every measured number comes from the STL file of the body, read back from disk. Run time 260 s for 8 bodies.

Result: **8 of 8 bodies have no unexpected failure**.

- Every body has the full 12 round holes, sized for its own volume and cut at the k_hole = 0.8 (`print`) diameters. P0 bodies carry the taped test layout; P1, P2 and P4 carry the hand layout.
- **Read the warnings before printing.** The hole layout of every shape is frozen once Stage 2 is printed (doc 04 D10), because the fitted position factors belong to one layout.
- The shape bodies are P1, P2 and P4, the seed (docs/08). P3 is stashed: its preset still builds, but it is not in this list.
- Hole names are the kernel's. The subholes are `sub1` and `sub2`: sub1 = sub_L (left subhole, opens B4), sub2 = sub_R (right subhole, opens C5).
- Everything is pre-calibration: η_w prior 0.90, k_hole 0.8 for the first prints, 27 °C internal air. Nothing in this report was measured on a printed body.
- Statuses: `pass` (the docs say ok), `FAIL`, `NEEDS FEM` (cavity-mode desk check between its limits), `WARN` (a soft ergonomic check; never a failure), `info` (a reported number).

## Bodies

| Body | Preset | V0 | Voicing hash | Window | Windway exit | Capped air on the STL | First cavity mode (desk check) | Plastic; solid PLA mass | doc 04 mass | Failures | Warnings |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0-65 | P0 | 65.0 cm³ | `8533277752bf` | Teardrop 9.65 × 6.96 mm, 46.5 mm² | 1.20 × 6.96 mm | 65.006 cm³ (+0.009 %) | 2.24 × F6, pass (c/(2L): 1.69) | 41.0 cm³; 51 g | 77 g | hole_limits[nominal] (expected) | 11 (taped test body) |
| P0-80 | P0 | 80.0 cm³ | `312011ec9f0e` | Teardrop 9.65 × 8.81 mm, 62.8 mm² | 1.20 × 8.81 mm | 80.009 cm³ (+0.011 %) | 2.10 × F6, pass (c/(2L): 1.57) | 46.8 cm³; 58 g | 84 g | hole_limits[print] (expected), hole_limits[nominal] (expected) | 11 (taped test body) |
| P0-95 | P0 | 95.0 cm³ | `237c069dec0d` | Teardrop 9.65 × 11.10 mm, 81.2 mm² | 1.20 × 11.10 mm | 95.015 cm³ (+0.015 %) | 1.98 × F6, pass (c/(2L): 1.49) | 52.8 cm³; 65 g | 91 g | hole_limits[print] (expected), hole_limits[nominal] (expected) | 11 (taped test body) |
| P1-80 | P1 | 80.0 cm³ | `312011ec9f0e` | Teardrop 9.65 × 8.81 mm, 62.8 mm² | 1.20 × 8.81 mm | 80.010 cm³ (+0.013 %) | 1.63 × F6, pass (c/(2L): 1.13) | 51.7 cm³; 64 g | 91 g | hole_limits[print] (expected), hole_limits[nominal] (expected) | 4 |
| P2-80 | P2 | 80.0 cm³ | `312011ec9f0e` | Teardrop 9.65 × 8.81 mm, 62.8 mm² | 1.20 × 8.81 mm | 80.008 cm³ (+0.010 %) | 1.40 × F6, pass (c/(2L): 1.00) | 55.0 cm³; 68 g | 97 g | hole_limits[print] (expected), hole_limits[nominal] (expected) | 5 |
| P4-80 | P4 | 80.0 cm³ | `312011ec9f0e` | Teardrop 9.65 × 8.81 mm, 62.8 mm² | 1.20 × 8.81 mm | 80.011 cm³ (+0.014 %) | 1.36 × F6, pass (c/(2L): 0.94) | 55.8 cm³; 69 g | 99 g | hole_limits[print] (expected), hole_limits[nominal] (expected) | 2 |
| P0-80-b | P0 | 80.0 cm³ | `312011ec9f0e` | Teardrop 9.65 × 8.81 mm, 62.8 mm² | 1.20 × 8.81 mm | 80.009 cm³ (+0.011 %) | 2.10 × F6, pass (c/(2L): 1.57) | 46.8 cm³; 58 g | 84 g | hole_limits[print] (expected), hole_limits[nominal] (expected) | 11 (taped test body) |
| P0-80-c | P0 | 80.0 cm³ | `312011ec9f0e` | Teardrop 9.65 × 8.81 mm, 62.8 mm² | 1.20 × 8.81 mm | 80.009 cm³ (+0.011 %) | 2.10 × F6, pass (c/(2L): 1.57) | 46.8 cm³; 58 g | 84 g | hole_limits[print] (expected), hole_limits[nominal] (expected) | 11 (taped test body) |

*Capped air* is compared with the target of the model: V0 for a round-1 body, the stub volume for a stub, and in Stage 3 V0 divided by the fitted volume factor, with the holes drawn at their CAD diameters. *First cavity mode* is the computed desk check with closed holes, which gives the verdict; the number in brackets is the kernel's c/(2L) estimate from the length of the chamber, the lowest estimate, shown for information (it is 30 to 44 % low for these shapes, docs/06 section 3.10). *Solid PLA mass* is the plastic volume of the STL at 1.24 g/cm³, with no supports, brim or infill saving; the doc 04 figure includes about 12 % for supports and a brim.

Total for the 8 bodies of this stage: 492 g of solid PLA, 551 g with 12 % for supports and a brim. The doc 04 budget for this stage is 707 g. The generated bodies are lighter than the budget; the doc 04 masses were estimates made before any body was built.

Repeatability copies: `P0-80-b` has the same triangles as `P0-80`; `P0-80-c` has the same triangles as `P0-80`. A copy has its own STL file, measurement template and check report, and no pictures.

## Unexpected failures

None.

## Expected failures

Failures that the plan expects (the pad-limit checks: doc 04 prints these holes on purpose, "the real limit is unknown"). They do not stop a stage.

- P0-65 `hole_limits[nominal]` (fail): R_thumb 12.23 mm above the 12 mm pad limit
- P0-80 `hole_limits[print]` (fail): R_thumb 12.72 mm above the 12 mm pad limit
- P0-80 `hole_limits[nominal]` (fail): L_thumb 12.12 mm above the 12 mm pad limit; R_thumb 14.40 mm above the 12 mm pad limit
- P0-95 `hole_limits[print]` (fail): L_thumb 12.25 mm above the 12 mm pad limit; R_thumb 14.51 mm above the 12 mm pad limit
- P0-95 `hole_limits[nominal]` (fail): L_middle 10.67 mm above the 10 mm pad limit; L_thumb 13.88 mm above the 12 mm pad limit; R_thumb 16.52 mm above the 12 mm pad limit; L_pinky 10.81 mm above the 10 mm pad limit
- P1-80 `hole_limits[print]` (fail): R_thumb 12.72 mm above the 12 mm pad limit
- P1-80 `hole_limits[nominal]` (fail): L_thumb 12.12 mm above the 12 mm pad limit; R_thumb 14.40 mm above the 12 mm pad limit
- P2-80 `hole_limits[print]` (fail): R_thumb 12.72 mm above the 12 mm pad limit
- P2-80 `hole_limits[nominal]` (fail): L_thumb 12.12 mm above the 12 mm pad limit; R_thumb 14.40 mm above the 12 mm pad limit
- P4-80 `hole_limits[print]` (fail): R_thumb 12.72 mm above the 12 mm pad limit
- P4-80 `hole_limits[nominal]` (fail): L_thumb 12.12 mm above the 12 mm pad limit; R_thumb 14.40 mm above the 12 mm pad limit
- P0-80-b `hole_limits[print]` (fail): R_thumb 12.72 mm above the 12 mm pad limit
- P0-80-b `hole_limits[nominal]` (fail): L_thumb 12.12 mm above the 12 mm pad limit; R_thumb 14.40 mm above the 12 mm pad limit
- P0-80-c `hole_limits[print]` (fail): R_thumb 12.72 mm above the 12 mm pad limit
- P0-80-c `hole_limits[nominal]` (fail): L_thumb 12.12 mm above the 12 mm pad limit; R_thumb 14.40 mm above the 12 mm pad limit

## Warnings

Soft ergonomic checks outside their range. They are measurements for the owner to judge. A warning is never a failure.

- P0-65: all 11 `ergo_*` checks warn: taped test body, not a hand layout. The measured numbers are in `addon_checks/P0-65.md`.
- P0-80: all 11 `ergo_*` checks warn: taped test body, not a hand layout. The measured numbers are in `addon_checks/P0-80.md`.
- P0-95: all 11 `ergo_*` checks warn: taped test body, not a hand layout. The measured numbers are in `addon_checks/P0-95.md`.
- P1-80 `ergo_hand_span`: hand span out of range: left hand 48.9 mm. Measured: left 48.9 mm, right 50.2 mm (pinky to index, plan view); ok 50 to 60 mm; at the outer skin: left 52.3, right 51.8 mm
- P1-80 `ergo_rest_space`: the bulb end is 5.5 mm too short: 4.5 mm past the L pinky hole edge; the tail end is 5.3 mm too short: 4.7 mm past the R pinky hole edge. Measured: land past the pinky holes, from the hole edge along the hand axis: bulb 4.5 mm (centre 8.8), tail 4.7 mm (centre 6.8); ok at least 10 mm
- P1-80 `ergo_hole_lean_end`: L_pinky leans 38° toward the bulb end; R_pinky leans 30° toward the tail end. Measured: lean along the hand axis toward the nearer end (− = toward the middle): L_pinky +38°, L_ring +15°, L_middle -0°, L_index -14°, R_pinky +30°, R_ring +15°, R_middle +11°, R_index +5°; ok up to 20°
- P1-80 `ergo_hole_lean_side`: R_pinky leans 13° away from the hand that covers it. Measured: lean across the hand axis toward the covering hand (left hand: the far side; right hand: the player; − = away from it): L_pinky -0°, L_ring +0°, L_middle +4°, L_index +17°, R_pinky -13°, R_ring -3°, R_middle +7°, R_index +22°; ok up to 45° toward it and up to 5° away
- P2-80 `ergo_finger_pitch`: finger pitch out of range: L_middle to L_index 16.4 mm. Measured: left 17.1 / 17.6 / 16.4 mm, right 17.1 / 18.0 / 16.8 mm (pinky, ring, middle, index; straight 3D distance); ok 16.5 to 20.5 mm; at the outer skin: left 18.4 / 18.8 / 17.5, right 17.4 / 18.0 / 16.9 mm
- P2-80 `ergo_hand_span`: hand span out of range: left hand 48.9 mm. Measured: left 48.9 mm, right 50.8 mm (pinky to index, plan view); ok 50 to 60 mm; at the outer skin: left 52.2, right 51.0 mm
- P2-80 `ergo_rest_space`: the bulb end is 1.3 mm too short: 8.7 mm past the L pinky hole edge. Measured: land past the pinky holes, from the hole edge along the hand axis: bulb 8.7 mm (centre 12.9), tail 12.3 mm (centre 14.4); ok at least 10 mm
- P2-80 `ergo_hole_lean_end`: L_pinky leans 29° toward the bulb end. Measured: lean along the hand axis toward the nearer end (− = toward the middle): L_pinky +29°, L_ring +11°, L_middle -6°, L_index -19°, R_pinky +12°, R_ring +8°, R_middle +8°, R_index +9°; ok up to 20°
- P2-80 `ergo_hole_lean_side`: R_pinky leans 7° away from the hand that covers it. Measured: lean across the hand axis toward the covering hand (left hand: the far side; right hand: the player; − = away from it): L_pinky +2°, L_ring +1°, L_middle +1°, L_index +12°, R_pinky -7°, R_ring -3°, R_middle +5°, R_index +19°; ok up to 45° toward it and up to 5° away
- P4-80 `ergo_finger_pitch`: finger pitch out of range: L_middle to L_index 16.2 mm. Measured: left 17.1 / 17.7 / 16.2 mm, right 17.1 / 18.0 / 16.8 mm (pinky, ring, middle, index; straight 3D distance); ok 16.5 to 20.5 mm; at the outer skin: left 17.7 / 18.2 / 17.1, right 17.4 / 18.3 / 17.5 mm
- P4-80 `ergo_hole_lean_side`: R_pinky leans 10° away from the hand that covers it. Measured: lean across the hand axis toward the covering hand (left hand: the far side; right hand: the player; − = away from it): L_pinky -5°, L_ring -3°, L_middle +4°, L_index +20°, R_pinky -10°, R_ring -4°, R_middle +7°, R_index +23°; ok up to 45° toward it and up to 5° away
- P0-80-b: all 11 `ergo_*` checks warn: taped test body, not a hand layout. The measured numbers are in `addon_checks/P0-80-b.md`.
- P0-80-c: all 11 `ergo_*` checks warn: taped test body, not a hand layout. The measured numbers are in `addon_checks/P0-80-c.md`.

## Sizes against doc 04

The table "Generated sizes at each step" of [docs/04](../docs/04-testing-phase.md), regenerated by the kernel from the bodies of this stage (P0 ladder; holes at the k_hole = 1.0 nominal on a plain 4 mm wall, as in doc 04). The bodies are **printed at the k_hole = 0.8 diameters**, which the per-body tables give. Doc 04 also has a 110 cm³ row; that body belongs to Stage 3. *P0 length* is the length of the egg that holds V0, as in doc 04; the cavity mesh of a built body holds V0 minus the air in the holes, so its spine is about 1 % shorter (the per-body sections give it).

| V0 | Window | Windway | sub2 (sub_R) | D6 thumb (L_thumb) | E6 thumb (R_thumb) | P0 length | Window area / V0^(2/3) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 65 cm³ | Teardrop 9.65 × 7.0 mm, 46 mm² | 1.2 × 7.0 mm | 2.2 mm | 10.3 mm | 12.2 mm | 74 mm | 0.029 |
| 80 cm³ | Teardrop 9.65 × 8.8 mm, 63 mm² | 1.2 × 8.8 mm | 2.6 mm | 12.1 mm | 14.4 mm | 79 mm | 0.034 |
| 95 cm³ | Teardrop 9.65 × 11.1 mm, 81 mm² | 1.2 × 11.1 mm | 2.8 mm | 13.9 mm | 16.5 mm | 84 mm | 0.039 |

## Per body

### P0-65

- Result: **no unexpected failure**; expected by the notes: hole_limits[nominal] (fail); 11 warnings (soft ergonomic checks, never failures): ergo_finger_pitch, ergo_hand_span, ergo_arch, ergo_hands_parallel, ergo_hand_offset, ergo_index_meet, ergo_subholes, ergo_rest_space, ergo_hole_lean_end, ergo_hole_lean_side, ergo_thumbs.
- Voicing hash `8533277752bf`. Window: Teardrop 9.65 × 6.96 mm, 46.5 mm², wall 4.0 mm. Windway: exit 1.20 × 6.96 mm, inlet height 3.00 mm, length 30 mm; W/h 8.04. Labium 20°, edge 0.4 mm, offset -0.2 mm.
- Build (in the hash): ellipse cut, 3 mm per side, shelf 0°; windway +8° against the body; cone neck, its outer flank along the pipe; pocket blend 12 mm.
- Volume: V0 65.00 cm³ (capped air). Measured on the STL: 65.006 cm³ against the model target 65.000 cm³ (+0.009 %). Cavity mesh 63.57 cm³ (1.43 cm³ of air in the holes, 0.00 cm³ of tube wall). Cavity spine length 73.1 mm. Plastic 41.0 cm³.

| Hole | Opens | Plain wall d, k 1.0 | Tube | Chimney | **Print d, k 0.8 (cut)** | Nominal d, k 1.0 | d on the STL | Chimney on the STL | Pad limit | Flags |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sub1 | B4 | 3.11 | 0.0 | 4.0 | **2.94** | 3.11 | 2.940 | 3.999 | 10 | ok |
| sub2 | C5 | 2.24 | 0.0 | 4.0 | **2.15** | 2.24 | 2.149 | 4.000 | 10 | ok |
| R_pinky | D5 | 3.89 | 0.0 | 4.0 | **3.64** | 3.89 | 3.644 | 4.000 | 10 | ok |
| R_ring | E5 | 4.54 | 0.0 | 4.0 | **4.22** | 4.54 | 4.221 | 4.000 | 10 | ok |
| R_middle | F5 | 3.21 | 0.0 | 4.0 | **3.03** | 3.21 | 3.035 | 4.000 | 10 | ok |
| R_index | G5 | 5.76 | 0.0 | 4.0 | **5.29** | 5.76 | 5.294 | 4.000 | 10 | ok |
| L_ring | A5 | 6.78 | 0.0 | 4.0 | **6.18** | 6.78 | 6.182 | 3.999 | 10 | ok |
| L_middle | B5 | 8.00 | 0.0 | 4.0 | **7.24** | 8.00 | 7.241 | 3.999 | 10 | ok |
| L_index | C6 | 5.47 | 0.0 | 4.0 | **5.05** | 5.47 | 5.051 | 4.000 | 10 | ok |
| L_thumb | D6 | 10.31 | 0.0 | 4.0 | **9.23** | 10.31 | 9.230 | 4.000 | 12 | ok |
| R_thumb | E6 | 12.23 | 0.0 | 4.0 | **10.88** | 12.23 | 10.876 | 4.000 | 12 | k 1.0 above the pad limit |
| L_pinky | F6 | 8.14 | 0.0 | 4.0 | **7.40** | 8.14 | 7.396 | 3.999 | 10 | ok |

All in mm. The plain-wall column is the doc 04 number (no tube). A tube lengthens the chimney, so the tubed hole is larger.

| Check | Result | Message |
| --- | --- | --- |
| `range_ratio` | pass | sum(G_i) / (eta_w G_w) = 8.86; single-chamber ceiling 10.0 |
| `cavity_mode_c2L` | info | kernel estimate from the length of the chamber, reported only: c/(2L) = 1.69 x F6 (rule: at least 1.3) (the kernel's own status: pass). c/(2L) is the lowest estimate; the verdict is `cavity_mode_computed` |
| `wh_ratio` | pass | W/h = 8.04 (band 7..10) |
| `hole_limits[print]` | pass | all holes inside floor and pad limits |
| `hole_limits[nominal]` | FAIL (expected) | R_thumb 12.23 mm above the 12 mm pad limit |
| `cavity_mode_computed` | pass | first cavity mode of the capped air mesh (P0-65_air_capped.stl; holes and window closed): 3135 Hz = 2.24 × F6 on a 1.5 mm grid of 19277 cells (2 mm grid: 3127 Hz). Rule: pass at 1.3 × F6 or more, needs_fem from 1 to 1.3, fail below 1. This is a desk check with closed holes: the 1.3 margin is a guess, and the Stage 2 spectra remain the real test |
| `volume_cavity_mesh` | pass | cavity mesh (loft 63.419 + voicing pocket 0.149) = 63.5678 cm³ against the kernel's 63.5676 cm³: +0.0003 % (limit 0.5 %) |
| `volume_capped_air` | pass | capped air measured on the final mesh 65.0058 cm³ (+0.0089 %), air mesh 65.0043 cm³ (+0.0067 %), against V0 65.0000 cm³ (limit 0.5 %) |
| `booleans` | pass | 17 Booleans, all manifold, each volume change as expected (largest deviation 0.52 % of the expected change) |
| `topology` | pass | manifold True, shells 1, boundary edges 0, non-manifold edges 0, zero-length edges 0, degenerate triangles 0, self-intersections 0, genus 13 (expected 13: 12 holes, the window and the windway) |
| `voicing_hash` | pass | hash 8533277752bf; recomputed from the record: 8533277752bf |
| `voicing_dimensions` | pass | measured on the mesh: window 9.650 × 6.959 mm, 46.46 mm² (record 9.650 × 6.959, 46.47); windway exit 1.200 × 6.959 mm, inlet 3.000 × 6.959 mm; labium 20.00°, edge 0.400 mm, offset -0.200 mm; the window area is the free opening seen along the normal (widest there: 6.959 mm) |
| `voicing_orientation` | pass | windway exit faces the labium: True; broad end at the windway: True (widest point 3.48 mm from the exit, window 9.65 mm long); window opens outward: True |
| `voicing_keepouts` | pass | inside: 0 of 3000 sample points within 10 mm of the labium are plastic; free depth below the window 30.0 mm; no tube inside the keep-out; outside: 0 points of the surface inside the 45° flare from the window rim (the plastic above the outer face stands at most 11° steep seen from the rim, 5.6 mm high; allowed up to 45°) |
| `windway_floor_lip` | pass | plastic under the windway floor at the exit: 3.47 mm (at least 0.8 mm); windway roof 2.99 mm |
| `hole_sizes_phase4_gate` | pass | 12 holes measured on the mesh against the kernel: largest diameter error +0.0000 mm (L_middle), largest chimney error -0.0007 mm (L_pinky); limit 0.05 mm |
| `hole_axes` | pass | largest angle between a hole axis and the cavity mesh normal: 0.89° (sub2); limit 2.0° |
| `hole_spacing` | pass | smallest edge gap 4.44 mm (sub2 to R_middle); at least 3.4 mm |
| `hole_layout` | pass | record of moves: largest move from the layout position 0.00 mm (sub1; up to 2 mm allowed); layout 'relative'; taped test body, not a hand layout |
| `hole_to_voicing` | pass | nearest hole edge to the window: R_thumb, 25.3 mm (at least 10 mm); no hole touches the voicing block or the labium ramp; the most plastic of the neck beside a rim: 0.00 mm (sub1; counted from 0.3 mm) |
| `wall_thickness` | pass | plain wall, cavity to outside along the normal: minimum 4.000 mm, median 4.000 mm (target 4.0 mm, 2321 rays). Thinnest plastic of the finished body away from the voicing and the tubes: 1.27 mm (it must be at least 0.4 mm, one extrusion line) |
| `pocket_blend` | pass | the pocket ceiling falls away behind the labium on a 12 mm radius until it meets the chamber wall: 125 of 125 directions around the labium half of the window meet it; reach 3.4 to 6.7 mm beyond the flat part. Back corners beside the windway exit: 9.0 mm, meets the wall; 9.0 mm, meets the wall |
| `ergo_finger_pitch` | WARN | taped test body, not a hand layout. Measured: left 27.5 / 14.1 / 14.5 mm, right 11.1 / 10.7 / 13.9 mm (pinky, ring, middle, index; straight 3D distance); ok 16.5 to 20.5 mm; at the outer skin: left 30.1 / 16.0 / 15.9, right 12.5 / 11.8 / 15.2 mm |
| `ergo_hand_span` | WARN | taped test body, not a hand layout. Measured: left 15.4 mm, right 25.2 mm (pinky to index, plan view); ok 50 to 60 mm; at the outer skin: left 17.1, right 27.5 mm |
| `ergo_arch` | WARN | taped test body, not a hand layout. Measured: left ring +15.5, left middle +12.6, right ring -4.2, right middle +5.8 mm off the pinky to index line, + toward the fingertips; ok +0.5 to +7 mm |
| `ergo_hands_parallel` | WARN | taped test body, not a hand layout. Measured: angle between the two hand lines -136.0° (+ = they open toward the tail); ok within ±10° |
| `ergo_hand_offset` | WARN | taped test body, not a hand layout. Measured: the right-hand line is -12.1 mm nearer the player than the left-hand line; ok 18 to 28 mm. Tilt against the body axis, reported only: left line -107.5°, right line +28.5° (+ = the tail end of the line is farther from the player) |
| `ergo_index_meet` | WARN | taped test body, not a hand layout. Measured: R index from L index: -7.6 mm across (toward the player), +17.9 mm along the hand axis (− = toward the bulb: the hands overlap); ok 18 to 28 mm across, -22 to +5 mm along |
| `ergo_subholes` | WARN | taped test body, not a hand layout. Measured: sub1 from L_index: 8.7 mm, +30° off the normal of the left-hand line (+7.3 mm forward, +4.3 mm toward the index); at the outer skin 9.3 mm; sub2 from R_middle: 7.0 mm, +38° off the normal of the right-hand line (+5.5 mm forward, +4.3 mm toward the index); at the outer skin 7.5 mm; ok 7 to 11 mm from the nearest finger hole, within 20° of the normal |
| `ergo_rest_space` | WARN | taped test body, not a hand layout. Measured: land past the pinky holes, from the hole edge along the hand axis: bulb 17.0 mm (centre 20.7), tail 11.4 mm (centre 13.2); ok at least 10 mm |
| `ergo_hole_lean_end` | WARN | taped test body, not a hand layout. Measured: lean along the hand axis toward the nearer end (− = toward the middle): L_pinky +16°, L_ring +16°, L_middle +22°, L_index +3°, R_pinky +22°, R_ring +23°, R_middle +8°, R_index +14°; ok up to 20° |
| `ergo_hole_lean_side` | WARN | taped test body, not a hand layout. Measured: lean across the hand axis toward the covering hand (left hand: the far side; right hand: the player; − = away from it): L_pinky +11°, L_ring -29°, L_middle -3°, L_index -10°, R_pinky -27°, R_ring -5°, R_middle -10°, R_index +8°; ok up to 45° toward it and up to 5° away |
| `ergo_thumbs` | WARN | taped test body, not a hand layout. Measured: along the hand axis, + toward the tail: R thumb +0.0 mm from R middle (ok -8 to +3), L thumb -8.2 mm from L pinky (ok +4 to +10) |

Files: stl: `addon_out/stage2/P0-65/P0-65.stl`, air_capped_stl: `addon_out/stage2/P0-65/P0-65_air_capped.stl`, air_fem_stl: `addon_out/stage2/P0-65/P0-65_air_fem.stl`, inspection: `addon_renders/P0-65/P0-65_inspection.html`, inspection_snapshot: `addon_renders/P0-65/P0-65_inspection.json`, renders: `addon_renders/P0-65/`, measurement_template: `addon_out/stage2/P0-65/P0-65_measurement.toml`, check_report: `addon_checks/P0-65.md`.

### P0-80

- Result: **no unexpected failure**; expected by the notes: hole_limits[print] (fail), hole_limits[nominal] (fail); 11 warnings (soft ergonomic checks, never failures): ergo_finger_pitch, ergo_hand_span, ergo_arch, ergo_hands_parallel, ergo_hand_offset, ergo_index_meet, ergo_subholes, ergo_rest_space, ergo_hole_lean_end, ergo_hole_lean_side, ergo_thumbs.
- Voicing hash `312011ec9f0e`. Window: Teardrop 9.65 × 8.81 mm, 62.8 mm², wall 4.0 mm. Windway: exit 1.20 × 8.81 mm, inlet height 3.00 mm, length 30 mm; W/h 8.04. Labium 20°, edge 0.4 mm, offset -0.2 mm.
- Build (in the hash): ellipse cut, 3 mm per side, shelf 0°; windway +8° against the body; cone neck, its outer flank along the pipe; pocket blend 12 mm.
- Volume: V0 80.00 cm³ (capped air). Measured on the STL: 80.009 cm³ against the model target 80.000 cm³ (+0.011 %). Cavity mesh 78.07 cm³ (1.93 cm³ of air in the holes, 0.00 cm³ of tube wall). Cavity spine length 78.3 mm. Plastic 46.8 cm³.

| Hole | Opens | Plain wall d, k 1.0 | Tube | Chimney | **Print d, k 0.8 (cut)** | Nominal d, k 1.0 | d on the STL | Chimney on the STL | Pad limit | Flags |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sub1 | B4 | 3.56 | 0.0 | 4.0 | **3.34** | 3.56 | 3.343 | 3.999 | 10 | ok |
| sub2 | C5 | 2.55 | 0.0 | 4.0 | **2.43** | 2.55 | 2.430 | 4.000 | 10 | ok |
| R_pinky | D5 | 4.47 | 0.0 | 4.0 | **4.16** | 4.47 | 4.162 | 4.000 | 10 | ok |
| R_ring | E5 | 5.24 | 0.0 | 4.0 | **4.84** | 5.24 | 4.836 | 4.000 | 10 | ok |
| R_middle | F5 | 3.68 | 0.0 | 4.0 | **3.45** | 3.68 | 3.453 | 4.000 | 10 | ok |
| R_index | G5 | 6.68 | 0.0 | 4.0 | **6.10** | 6.68 | 6.096 | 4.000 | 10 | ok |
| L_ring | A5 | 7.89 | 0.0 | 4.0 | **7.14** | 7.89 | 7.143 | 3.999 | 10 | ok |
| L_middle | B5 | 9.35 | 0.0 | 4.0 | **8.40** | 9.35 | 8.397 | 3.999 | 10 | ok |
| L_index | C6 | 6.34 | 0.0 | 4.0 | **5.81** | 6.34 | 5.806 | 4.000 | 10 | ok |
| L_thumb | D6 | 12.12 | 0.0 | 4.0 | **10.76** | 12.12 | 10.761 | 4.000 | 12 | k 1.0 above the pad limit |
| R_thumb | E6 | 14.40 | 0.0 | 4.0 | **12.72** | 14.40 | 12.719 | 4.000 | 12 | k 1.0 above the pad limit, k 0.8 above the pad limit |
| L_pinky | F6 | 9.50 | 0.0 | 4.0 | **8.57** | 9.50 | 8.565 | 3.999 | 10 | ok |

All in mm. The plain-wall column is the doc 04 number (no tube). A tube lengthens the chimney, so the tubed hole is larger.

| Check | Result | Message |
| --- | --- | --- |
| `range_ratio` | pass | sum(G_i) / (eta_w G_w) = 8.84; single-chamber ceiling 10.0 |
| `cavity_mode_c2L` | info | kernel estimate from the length of the chamber, reported only: c/(2L) = 1.57 x F6 (rule: at least 1.3) (the kernel's own status: pass). c/(2L) is the lowest estimate; the verdict is `cavity_mode_computed` |
| `wh_ratio` | pass | W/h = 8.04 (band 7..10) |
| `hole_limits[print]` | FAIL (expected) | R_thumb 12.72 mm above the 12 mm pad limit |
| `hole_limits[nominal]` | FAIL (expected) | L_thumb 12.12 mm above the 12 mm pad limit; R_thumb 14.40 mm above the 12 mm pad limit |
| `cavity_mode_computed` | pass | first cavity mode of the capped air mesh (P0-80_air_capped.stl; holes and window closed): 2929 Hz = 2.10 × F6 on a 1.5 mm grid of 23728 cells (2 mm grid: 2919 Hz). Rule: pass at 1.3 × F6 or more, needs_fem from 1 to 1.3, fail below 1. This is a desk check with closed holes: the 1.3 margin is a guess, and the Stage 2 spectra remain the real test |
| `volume_cavity_mesh` | pass | cavity mesh (loft 77.912 + voicing pocket 0.162) = 78.0742 cm³ against the kernel's 78.0741 cm³: +0.0002 % (limit 0.5 %) |
| `volume_capped_air` | pass | capped air measured on the final mesh 80.0088 cm³ (+0.0110 %), air mesh 80.0070 cm³ (+0.0087 %), against V0 80.0000 cm³ (limit 0.5 %) |
| `booleans` | pass | 17 Booleans, all manifold, each volume change as expected (largest deviation 0.64 % of the expected change) |
| `topology` | pass | manifold True, shells 1, boundary edges 0, non-manifold edges 0, zero-length edges 0, degenerate triangles 0, self-intersections 0, genus 13 (expected 13: 12 holes, the window and the windway) |
| `voicing_hash` | pass | hash 312011ec9f0e; recomputed from the record: 312011ec9f0e |
| `voicing_dimensions` | pass | measured on the mesh: window 9.650 × 8.806 mm, 62.83 mm² (record 9.650 × 8.806, 62.84); windway exit 1.200 × 8.806 mm, inlet 3.000 × 8.806 mm; labium 20.00°, edge 0.400 mm, offset -0.200 mm; the window area is the free opening seen along the normal (widest there: 8.806 mm) |
| `voicing_orientation` | pass | windway exit faces the labium: True; broad end at the windway: True (widest point 4.40 mm from the exit, window 9.65 mm long); window opens outward: True |
| `voicing_keepouts` | pass | inside: 0 of 3000 sample points within 10 mm of the labium are plastic; free depth below the window 33.0 mm; no tube inside the keep-out; outside: 0 points of the surface inside the 45° flare from the window rim (the plastic above the outer face stands at most 11° steep seen from the rim, 5.6 mm high; allowed up to 45°) |
| `windway_floor_lip` | pass | plastic under the windway floor at the exit: 3.27 mm (at least 0.8 mm); windway roof 2.99 mm |
| `hole_sizes_phase4_gate` | pass | 12 holes measured on the mesh against the kernel: largest diameter error -0.0000 mm (R_pinky), largest chimney error -0.0007 mm (L_pinky); limit 0.05 mm |
| `hole_axes` | pass | largest angle between a hole axis and the cavity mesh normal: 0.89° (sub2); limit 2.0° |
| `hole_spacing` | pass | smallest edge gap 4.59 mm (sub2 to R_middle); at least 3.4 mm |
| `hole_layout` | pass | record of moves: largest move from the layout position 0.00 mm (sub1; up to 2 mm allowed); layout 'relative'; taped test body, not a hand layout |
| `hole_to_voicing` | pass | nearest hole edge to the window: R_thumb, 26.2 mm (at least 10 mm); no hole touches the voicing block or the labium ramp; the most plastic of the neck beside a rim: 0.00 mm (sub1; counted from 0.3 mm) |
| `wall_thickness` | pass | plain wall, cavity to outside along the normal: minimum 4.000 mm, median 4.000 mm (target 4.0 mm, 2321 rays). Thinnest plastic of the finished body away from the voicing and the tubes: 1.34 mm (it must be at least 0.4 mm, one extrusion line) |
| `pocket_blend` | pass | the pocket ceiling falls away behind the labium on a 12 mm radius until it meets the chamber wall: 125 of 125 directions around the labium half of the window meet it; reach 3.5 to 6.3 mm beyond the flat part. Back corners beside the windway exit: 8.9 mm, meets the wall; 8.9 mm, meets the wall |
| `ergo_finger_pitch` | WARN | taped test body, not a hand layout. Measured: left 29.5 / 15.2 / 15.5 mm, right 11.9 / 11.4 / 14.9 mm (pinky, ring, middle, index; straight 3D distance); ok 16.5 to 20.5 mm; at the outer skin: left 32.1 / 17.0 / 16.9, right 13.3 / 12.5 / 16.2 mm |
| `ergo_hand_span` | WARN | taped test body, not a hand layout. Measured: left 16.5 mm, right 27.0 mm (pinky to index, plan view); ok 50 to 60 mm; at the outer skin: left 18.2, right 29.3 mm |
| `ergo_arch` | WARN | taped test body, not a hand layout. Measured: left ring +16.6, left middle +13.5, right ring -4.5, right middle +6.3 mm off the pinky to index line, + toward the fingertips; ok +0.5 to +7 mm |
| `ergo_hands_parallel` | WARN | taped test body, not a hand layout. Measured: angle between the two hand lines -136.0° (+ = they open toward the tail); ok within ±10° |
| `ergo_hand_offset` | WARN | taped test body, not a hand layout. Measured: the right-hand line is -13.0 mm nearer the player than the left-hand line; ok 18 to 28 mm. Tilt against the body axis, reported only: left line -107.5°, right line +28.5° (+ = the tail end of the line is farther from the player) |
| `ergo_index_meet` | WARN | taped test body, not a hand layout. Measured: R index from L index: -8.1 mm across (toward the player), +19.1 mm along the hand axis (− = toward the bulb: the hands overlap); ok 18 to 28 mm across, -22 to +5 mm along |
| `ergo_subholes` | WARN | taped test body, not a hand layout. Measured: sub1 from L_index: 9.3 mm, +30° off the normal of the left-hand line (+7.8 mm forward, +4.6 mm toward the index); at the outer skin 9.9 mm; sub2 from R_middle: 7.5 mm, +38° off the normal of the right-hand line (+5.9 mm forward, +4.6 mm toward the index); at the outer skin 8.0 mm; ok 7 to 11 mm from the nearest finger hole, within 20° of the normal |
| `ergo_rest_space` | WARN | taped test body, not a hand layout. Measured: land past the pinky holes, from the hole edge along the hand axis: bulb 17.5 mm (centre 21.8), tail 11.7 mm (centre 13.8); ok at least 10 mm |
| `ergo_hole_lean_end` | WARN | taped test body, not a hand layout. Measured: lean along the hand axis toward the nearer end (− = toward the middle): L_pinky +16°, L_ring +16°, L_middle +22°, L_index +3°, R_pinky +22°, R_ring +23°, R_middle +8°, R_index +14°; ok up to 20° |
| `ergo_hole_lean_side` | WARN | taped test body, not a hand layout. Measured: lean across the hand axis toward the covering hand (left hand: the far side; right hand: the player; − = away from it): L_pinky +11°, L_ring -29°, L_middle -3°, L_index -10°, R_pinky -27°, R_ring -5°, R_middle -10°, R_index +8°; ok up to 45° toward it and up to 5° away |
| `ergo_thumbs` | WARN | taped test body, not a hand layout. Measured: along the hand axis, + toward the tail: R thumb +0.0 mm from R middle (ok -8 to +3), L thumb -8.8 mm from L pinky (ok +4 to +10) |

Files: stl: `addon_out/stage2/P0-80/P0-80.stl`, air_capped_stl: `addon_out/stage2/P0-80/P0-80_air_capped.stl`, air_fem_stl: `addon_out/stage2/P0-80/P0-80_air_fem.stl`, inspection: `addon_renders/P0-80/P0-80_inspection.html`, inspection_snapshot: `addon_renders/P0-80/P0-80_inspection.json`, renders: `addon_renders/P0-80/`, measurement_template: `addon_out/stage2/P0-80/P0-80_measurement.toml`, check_report: `addon_checks/P0-80.md`.

### P0-95

- Result: **no unexpected failure**; expected by the notes: hole_limits[print] (fail), hole_limits[nominal] (fail); 11 warnings (soft ergonomic checks, never failures): ergo_finger_pitch, ergo_hand_span, ergo_arch, ergo_hands_parallel, ergo_hand_offset, ergo_index_meet, ergo_subholes, ergo_rest_space, ergo_hole_lean_end, ergo_hole_lean_side, ergo_thumbs.
- Voicing hash `237c069dec0d`. Window: Teardrop 9.65 × 11.10 mm, 81.2 mm², wall 4.0 mm. Windway: exit 1.20 × 11.10 mm, inlet height 3.00 mm, length 30 mm; W/h 8.04. Labium 20°, edge 0.4 mm, offset -0.2 mm.
- Build (in the hash): ellipse cut, 3 mm per side, shelf 0°; windway +8° against the body; cone neck, its outer flank along the pipe; pocket blend 12 mm.
- Volume: V0 95.00 cm³ (capped air). Measured on the STL: 95.015 cm³ against the model target 95.000 cm³ (+0.015 %). Cavity mesh 92.53 cm³ (2.47 cm³ of air in the holes, 0.00 cm³ of tube wall). Cavity spine length 82.9 mm. Plastic 52.8 cm³.

| Hole | Opens | Plain wall d, k 1.0 | Tube | Chimney | **Print d, k 0.8 (cut)** | Nominal d, k 1.0 | d on the STL | Chimney on the STL | Pad limit | Flags |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sub1 | B4 | 3.98 | 0.0 | 4.0 | **3.72** | 3.98 | 3.725 | 3.999 | 10 | ok |
| sub2 | C5 | 2.84 | 0.0 | 4.0 | **2.69** | 2.84 | 2.695 | 4.000 | 10 | ok |
| R_pinky | D5 | 5.03 | 0.0 | 4.0 | **4.66** | 5.03 | 4.655 | 4.000 | 10 | ok |
| R_ring | E5 | 5.91 | 0.0 | 4.0 | **5.42** | 5.91 | 5.424 | 4.000 | 10 | ok |
| R_middle | F5 | 4.12 | 0.0 | 4.0 | **3.85** | 4.12 | 3.849 | 4.000 | 10 | ok |
| R_index | G5 | 7.58 | 0.0 | 4.0 | **6.87** | 7.58 | 6.868 | 4.000 | 10 | ok |
| L_ring | A5 | 8.98 | 0.0 | 4.0 | **8.07** | 8.98 | 8.072 | 3.999 | 10 | ok |
| L_middle | B5 | 10.67 | 0.0 | 4.0 | **9.52** | 10.67 | 9.519 | 3.999 | 10 | k 1.0 above the pad limit |
| L_index | C6 | 7.17 | 0.0 | 4.0 | **6.53** | 7.17 | 6.531 | 4.000 | 10 | ok |
| L_thumb | D6 | 13.88 | 0.0 | 4.0 | **12.25** | 13.88 | 12.251 | 4.000 | 12 | k 1.0 above the pad limit, k 0.8 above the pad limit |
| R_thumb | E6 | 16.52 | 0.0 | 4.0 | **14.51** | 16.52 | 14.514 | 4.000 | 12 | k 1.0 above the pad limit, k 0.8 above the pad limit |
| L_pinky | F6 | 10.81 | 0.0 | 4.0 | **9.70** | 10.81 | 9.695 | 3.999 | 10 | k 1.0 above the pad limit |

All in mm. The plain-wall column is the doc 04 number (no tube). A tube lengthens the chimney, so the tubed hole is larger.

| Check | Result | Message |
| --- | --- | --- |
| `range_ratio` | pass | sum(G_i) / (eta_w G_w) = 8.82; single-chamber ceiling 10.0 |
| `cavity_mode_c2L` | info | kernel estimate from the length of the chamber, reported only: c/(2L) = 1.49 x F6 (rule: at least 1.3) (the kernel's own status: pass). c/(2L) is the lowest estimate; the verdict is `cavity_mode_computed` |
| `wh_ratio` | pass | W/h = 8.04 (band 7..10) |
| `hole_limits[print]` | FAIL (expected) | L_thumb 12.25 mm above the 12 mm pad limit; R_thumb 14.51 mm above the 12 mm pad limit |
| `hole_limits[nominal]` | FAIL (expected) | L_middle 10.67 mm above the 10 mm pad limit; L_thumb 13.88 mm above the 12 mm pad limit; R_thumb 16.52 mm above the 12 mm pad limit; L_pinky 10.81 mm above the 10 mm pad limit |
| `cavity_mode_computed` | pass | first cavity mode of the capped air mesh (P0-95_air_capped.stl; holes and window closed): 2769 Hz = 1.98 × F6 on a 1.5 mm grid of 28158 cells (2 mm grid: 2757 Hz). Rule: pass at 1.3 × F6 or more, needs_fem from 1 to 1.3, fail below 1. This is a desk check with closed holes: the 1.3 margin is a guess, and the Stage 2 spectra remain the real test |
| `volume_cavity_mesh` | pass | cavity mesh (loft 92.342 + voicing pocket 0.185) = 92.5266 cm³ against the kernel's 92.5264 cm³: +0.0002 % (limit 0.5 %) |
| `volume_capped_air` | pass | capped air measured on the final mesh 95.0145 cm³ (+0.0153 %), air mesh 95.0105 cm³ (+0.0111 %), against V0 95.0000 cm³ (limit 0.5 %) |
| `booleans` | pass | 17 Booleans, all manifold, each volume change as expected (largest deviation 0.75 % of the expected change) |
| `topology` | pass | manifold True, shells 1, boundary edges 0, non-manifold edges 0, zero-length edges 0, degenerate triangles 0, self-intersections 0, genus 13 (expected 13: 12 holes, the window and the windway) |
| `voicing_hash` | pass | hash 237c069dec0d; recomputed from the record: 237c069dec0d |
| `voicing_dimensions` | pass | measured on the mesh: window 9.650 × 11.102 mm, 81.14 mm² (record 9.650 × 11.102, 81.15); windway exit 1.200 × 11.102 mm, inlet 3.000 × 11.102 mm; labium 20.00°, edge 0.400 mm, offset -0.200 mm; the window area is the free opening seen along the normal (widest there: 11.102 mm) |
| `voicing_orientation` | pass | windway exit faces the labium: True; broad end at the windway: True (widest point 4.60 mm from the exit, window 9.65 mm long); window opens outward: True |
| `voicing_keepouts` | pass | inside: 0 of 3000 sample points within 10 mm of the labium are plastic; free depth below the window 35.2 mm; no tube inside the keep-out; outside: 0 points of the surface inside the 45° flare from the window rim (the plastic above the outer face stands at most 11° steep seen from the rim, 5.6 mm high; allowed up to 45°) |
| `windway_floor_lip` | pass | plastic under the windway floor at the exit: 3.11 mm (at least 0.8 mm); windway roof 2.99 mm |
| `hole_sizes_phase4_gate` | pass | 12 holes measured on the mesh against the kernel: largest diameter error -0.0000 mm (sub1), largest chimney error -0.0007 mm (L_pinky); limit 0.05 mm |
| `hole_axes` | pass | largest angle between a hole axis and the cavity mesh normal: 0.89° (sub2); limit 2.0° |
| `hole_spacing` | pass | smallest edge gap 4.68 mm (sub1 to L_ring); at least 3.4 mm |
| `hole_layout` | pass | record of moves: largest move from the layout position 0.00 mm (sub1; up to 2 mm allowed); layout 'relative'; taped test body, not a hand layout |
| `hole_to_voicing` | pass | nearest hole edge to the window: R_thumb, 26.3 mm (at least 10 mm); no hole touches the voicing block or the labium ramp; the most plastic of the neck beside a rim: 0.00 mm (sub1; counted from 0.3 mm) |
| `wall_thickness` | pass | plain wall, cavity to outside along the normal: minimum 4.000 mm, median 4.000 mm (target 4.0 mm, 2321 rays). Thinnest plastic of the finished body away from the voicing and the tubes: 1.31 mm (it must be at least 0.4 mm, one extrusion line) |
| `pocket_blend` | pass | the pocket ceiling falls away behind the labium on a 12 mm radius until it meets the chamber wall: 125 of 125 directions around the labium half of the window meet it; reach 3.7 to 6.4 mm beyond the flat part. Back corners beside the windway exit: 8.9 mm, meets the wall; 8.9 mm, meets the wall |
| `ergo_finger_pitch` | WARN | taped test body, not a hand layout. Measured: left 31.2 / 16.0 / 16.5 mm, right 12.6 / 12.1 / 15.8 mm (pinky, ring, middle, index; straight 3D distance); ok 16.5 to 20.5 mm; at the outer skin: left 33.8 / 17.9 / 17.8, right 14.0 / 13.2 / 17.1 mm |
| `ergo_hand_span` | WARN | taped test body, not a hand layout. Measured: left 17.5 mm, right 28.6 mm (pinky to index, plan view); ok 50 to 60 mm; at the outer skin: left 19.2, right 30.9 mm |
| `ergo_arch` | WARN | taped test body, not a hand layout. Measured: left ring +17.6, left middle +14.3, right ring -4.7, right middle +6.6 mm off the pinky to index line, + toward the fingertips; ok +0.5 to +7 mm |
| `ergo_hands_parallel` | WARN | taped test body, not a hand layout. Measured: angle between the two hand lines -136.0° (+ = they open toward the tail); ok within ±10° |
| `ergo_hand_offset` | WARN | taped test body, not a hand layout. Measured: the right-hand line is -13.7 mm nearer the player than the left-hand line; ok 18 to 28 mm. Tilt against the body axis, reported only: left line -107.5°, right line +28.5° (+ = the tail end of the line is farther from the player) |
| `ergo_index_meet` | WARN | taped test body, not a hand layout. Measured: R index from L index: -8.6 mm across (toward the player), +20.2 mm along the hand axis (− = toward the bulb: the hands overlap); ok 18 to 28 mm across, -22 to +5 mm along |
| `ergo_subholes` | WARN | taped test body, not a hand layout. Measured: sub1 from L_index: 9.8 mm, +30° off the normal of the left-hand line (+8.2 mm forward, +4.8 mm toward the index); at the outer skin 10.4 mm; sub2 from R_middle: 8.0 mm, +38° off the normal of the right-hand line (+6.2 mm forward, +4.9 mm toward the index); at the outer skin 8.4 mm; ok 7 to 11 mm from the nearest finger hole, within 20° of the normal |
| `ergo_rest_space` | WARN | taped test body, not a hand layout. Measured: land past the pinky holes, from the hole edge along the hand axis: bulb 18.0 mm (centre 22.8), tail 12.0 mm (centre 14.4); ok at least 10 mm |
| `ergo_hole_lean_end` | WARN | taped test body, not a hand layout. Measured: lean along the hand axis toward the nearer end (− = toward the middle): L_pinky +16°, L_ring +16°, L_middle +22°, L_index +3°, R_pinky +22°, R_ring +23°, R_middle +8°, R_index +14°; ok up to 20° |
| `ergo_hole_lean_side` | WARN | taped test body, not a hand layout. Measured: lean across the hand axis toward the covering hand (left hand: the far side; right hand: the player; − = away from it): L_pinky +11°, L_ring -29°, L_middle -3°, L_index -10°, R_pinky -27°, R_ring -5°, R_middle -10°, R_index +8°; ok up to 45° toward it and up to 5° away |
| `ergo_thumbs` | WARN | taped test body, not a hand layout. Measured: along the hand axis, + toward the tail: R thumb +0.0 mm from R middle (ok -8 to +3), L thumb -9.3 mm from L pinky (ok +4 to +10) |

Files: stl: `addon_out/stage2/P0-95/P0-95.stl`, air_capped_stl: `addon_out/stage2/P0-95/P0-95_air_capped.stl`, air_fem_stl: `addon_out/stage2/P0-95/P0-95_air_fem.stl`, inspection: `addon_renders/P0-95/P0-95_inspection.html`, inspection_snapshot: `addon_renders/P0-95/P0-95_inspection.json`, renders: `addon_renders/P0-95/`, measurement_template: `addon_out/stage2/P0-95/P0-95_measurement.toml`, check_report: `addon_checks/P0-95.md`.

### P1-80

- Result: **no unexpected failure**; expected by the notes: hole_limits[print] (fail), hole_limits[nominal] (fail); 4 warnings (soft ergonomic checks, never failures): ergo_hand_span, ergo_rest_space, ergo_hole_lean_end, ergo_hole_lean_side.
- Voicing hash `312011ec9f0e`. Window: Teardrop 9.65 × 8.81 mm, 62.8 mm², wall 4.0 mm. Windway: exit 1.20 × 8.81 mm, inlet height 3.00 mm, length 30 mm; W/h 8.04. Labium 20°, edge 0.4 mm, offset -0.2 mm.
- Build (in the hash): ellipse cut, 3 mm per side, shelf 0°; windway +8° against the body; cone neck, its outer flank along the pipe; pocket blend 12 mm.
- Volume: V0 80.00 cm³ (capped air). Measured on the STL: 80.010 cm³ against the model target 80.000 cm³ (+0.013 %). Cavity mesh 78.07 cm³ (1.93 cm³ of air in the holes, 0.00 cm³ of tube wall). Cavity spine length 110.0 mm. Plastic 51.7 cm³.

| Hole | Opens | Plain wall d, k 1.0 | Tube | Chimney | **Print d, k 0.8 (cut)** | Nominal d, k 1.0 | d on the STL | Chimney on the STL | Pad limit | Flags |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sub1 | B4 | 3.56 | 0.0 | 4.0 | **3.34** | 3.56 | 3.343 | 4.000 | 10 | ok |
| sub2 | C5 | 2.55 | 0.0 | 4.0 | **2.43** | 2.55 | 2.430 | 3.999 | 10 | ok |
| R_pinky | D5 | 4.47 | 0.0 | 4.0 | **4.16** | 4.47 | 4.162 | 3.999 | 10 | ok |
| R_ring | E5 | 5.24 | 0.0 | 4.0 | **4.84** | 5.24 | 4.836 | 3.999 | 10 | ok |
| R_middle | F5 | 3.68 | 0.0 | 4.0 | **3.45** | 3.68 | 3.453 | 4.000 | 10 | ok |
| R_index | G5 | 6.68 | 0.0 | 4.0 | **6.10** | 6.68 | 6.096 | 3.999 | 10 | ok |
| L_ring | A5 | 7.89 | 0.0 | 4.0 | **7.14** | 7.89 | 7.143 | 4.000 | 10 | ok |
| L_middle | B5 | 9.35 | 0.0 | 4.0 | **8.40** | 9.35 | 8.397 | 4.000 | 10 | ok |
| L_index | C6 | 6.34 | 0.0 | 4.0 | **5.81** | 6.34 | 5.806 | 3.999 | 10 | ok |
| L_thumb | D6 | 12.12 | 0.0 | 4.0 | **10.76** | 12.12 | 10.761 | 4.000 | 12 | k 1.0 above the pad limit |
| R_thumb | E6 | 14.40 | 0.0 | 4.0 | **12.72** | 14.40 | 12.719 | 3.999 | 12 | k 1.0 above the pad limit, k 0.8 above the pad limit |
| L_pinky | F6 | 9.50 | 0.0 | 4.0 | **8.57** | 9.50 | 8.565 | 3.999 | 10 | ok |

All in mm. The plain-wall column is the doc 04 number (no tube). A tube lengthens the chimney, so the tubed hole is larger.

| Check | Result | Message |
| --- | --- | --- |
| `range_ratio` | pass | sum(G_i) / (eta_w G_w) = 8.84; single-chamber ceiling 10.0 |
| `cavity_mode_c2L` | info | kernel estimate from the length of the chamber, reported only: c/(2L) = 1.13 x F6: below 1.3, so a FEM check of the top fingerings is required (the kernel's own status: needs_fem). c/(2L) is the lowest estimate; the verdict is `cavity_mode_computed` |
| `wh_ratio` | pass | W/h = 8.04 (band 7..10) |
| `hole_limits[print]` | FAIL (expected) | R_thumb 12.72 mm above the 12 mm pad limit |
| `hole_limits[nominal]` | FAIL (expected) | L_thumb 12.12 mm above the 12 mm pad limit; R_thumb 14.40 mm above the 12 mm pad limit |
| `cavity_mode_computed` | pass | first cavity mode of the capped air mesh (P1-80_air_capped.stl; holes and window closed): 2282 Hz = 1.63 × F6 on a 1.5 mm grid of 23721 cells (2 mm grid: 2275 Hz). Rule: pass at 1.3 × F6 or more, needs_fem from 1 to 1.3, fail below 1. This is a desk check with closed holes: the 1.3 margin is a guess, and the Stage 2 spectra remain the real test |
| `volume_cavity_mesh` | pass | cavity mesh (loft 77.879 + voicing pocket 0.196) = 78.0743 cm³ against the kernel's 78.0741 cm³: +0.0003 % (limit 0.5 %) |
| `volume_capped_air` | pass | capped air measured on the final mesh 80.0103 cm³ (+0.0129 %), air mesh 80.0091 cm³ (+0.0113 %), against V0 80.0000 cm³ (limit 0.5 %) |
| `booleans` | pass | 17 Booleans, all manifold, each volume change as expected (largest deviation 1.17 % of the expected change) |
| `topology` | pass | manifold True, shells 1, boundary edges 0, non-manifold edges 0, zero-length edges 0, degenerate triangles 0, self-intersections 0, genus 13 (expected 13: 12 holes, the window and the windway) |
| `voicing_hash` | pass | hash 312011ec9f0e; recomputed from the record: 312011ec9f0e |
| `voicing_dimensions` | pass | measured on the mesh: window 9.650 × 8.806 mm, 62.83 mm² (record 9.650 × 8.806, 62.84); windway exit 1.200 × 8.806 mm, inlet 3.000 × 8.806 mm; labium 20.00°, edge 0.400 mm, offset -0.200 mm; the window area is the free opening seen along the normal (widest there: 8.806 mm) |
| `voicing_orientation` | pass | windway exit faces the labium: True; broad end at the windway: True (widest point 4.40 mm from the exit, window 9.65 mm long); window opens outward: True |
| `voicing_keepouts` | pass | inside: 0 of 3000 sample points within 10 mm of the labium are plastic; free depth below the window 31.7 mm; no tube inside the keep-out; outside: 0 points of the surface inside the 45° flare from the window rim (the plastic above the outer face stands at most 11° steep seen from the rim, 5.6 mm high; allowed up to 45°) |
| `windway_floor_lip` | pass | plastic under the windway floor at the exit: 3.58 mm (at least 0.8 mm); windway roof 2.99 mm |
| `hole_sizes_phase4_gate` | pass | 12 holes measured on the mesh against the kernel: largest diameter error +0.0000 mm (R_pinky), largest chimney error -0.0006 mm (R_pinky); limit 0.05 mm |
| `hole_axes` | pass | largest angle between a hole axis and the cavity mesh normal: 0.85° (sub1); limit 2.0° |
| `hole_spacing` | pass | smallest edge gap 4.56 mm (sub2 to R_middle); at least 3.4 mm |
| `hole_layout` | pass | record of moves: largest move from the layout position 0.00 mm (sub1; up to 2 mm allowed); layout 'template'; sub1 slides 10.00 mm from L_ring; sub2 slides 7.50 mm from R_middle; R_index: the sideways offset was limited from -12.1 to -10.2 mm (35 % of the half section there); L_index: the sideways offset was limited from +11.4 to +10.7 mm (35 % of the half section there); the finger pitch is never compressed: a deck that is too short shows in the ergo_* checks |
| `hole_to_voicing` | pass | nearest hole edge to the window: L_thumb, 20.6 mm (at least 10 mm); no hole touches the voicing block or the labium ramp; the most plastic of the neck beside a rim: 0.00 mm (sub1; counted from 0.3 mm) |
| `wall_thickness` | pass | plain wall, cavity to outside along the normal: minimum 4.000 mm, median 4.000 mm (target 4.0 mm, 2323 rays). Thinnest plastic of the finished body away from the voicing and the tubes: 1.29 mm (it must be at least 0.4 mm, one extrusion line) |
| `pocket_blend` | pass | the pocket ceiling falls away behind the labium on a 12 mm radius until it meets the chamber wall: 125 of 125 directions around the labium half of the window meet it; reach 3.8 to 7.0 mm beyond the flat part. Back corners beside the windway exit: 9.6 mm, meets the wall; 9.1 mm, meets the wall |
| `ergo_finger_pitch` | pass | left 17.2 / 17.6 / 16.9 mm, right 17.2 / 18.0 / 17.3 mm (pinky, ring, middle, index; straight 3D distance); ok 16.5 to 20.5 mm; at the outer skin: left 18.7 / 18.7 / 18.0, right 18.0 / 18.3 / 18.0 mm |
| `ergo_hand_span` | WARN | hand span out of range: left hand 48.9 mm. Measured: left 48.9 mm, right 50.2 mm (pinky to index, plan view); ok 50 to 60 mm; at the outer skin: left 52.3, right 51.8 mm |
| `ergo_arch` | pass | left ring +3.2, left middle +4.0, right ring +3.7, right middle +4.3 mm off the pinky to index line, + toward the fingertips; ok +0.5 to +7 mm |
| `ergo_hands_parallel` | pass | angle between the two hand lines +2.1° (+ = they open toward the tail); ok within ±10° |
| `ergo_hand_offset` | pass | the right-hand line is 21.1 mm nearer the player than the left-hand line; ok 18 to 28 mm. Tilt against the body axis, reported only: left line +16.1°, right line +14.0° (+ = the tail end of the line is farther from the player) |
| `ergo_index_meet` | pass | R index from L index: 21.1 mm across (toward the player), -0.3 mm along the hand axis (− = toward the bulb: the hands overlap); ok 18 to 28 mm across, -22 to +5 mm along |
| `ergo_subholes` | pass | sub1 from L_ring: 10.0 mm, +0° off the normal of the left-hand line (+9.9 mm forward, +0.0 mm toward the index); at the outer skin 11.3 mm; sub2 from R_middle: 7.5 mm, +0° off the normal of the right-hand line (+7.5 mm forward, +0.0 mm toward the index); at the outer skin 8.6 mm; ok 7 to 11 mm from the nearest finger hole, within 20° of the normal |
| `ergo_rest_space` | WARN | the bulb end is 5.5 mm too short: 4.5 mm past the L pinky hole edge; the tail end is 5.3 mm too short: 4.7 mm past the R pinky hole edge. Measured: land past the pinky holes, from the hole edge along the hand axis: bulb 4.5 mm (centre 8.8), tail 4.7 mm (centre 6.8); ok at least 10 mm |
| `ergo_hole_lean_end` | WARN | L_pinky leans 38° toward the bulb end; R_pinky leans 30° toward the tail end. Measured: lean along the hand axis toward the nearer end (− = toward the middle): L_pinky +38°, L_ring +15°, L_middle -0°, L_index -14°, R_pinky +30°, R_ring +15°, R_middle +11°, R_index +5°; ok up to 20° |
| `ergo_hole_lean_side` | WARN | R_pinky leans 13° away from the hand that covers it. Measured: lean across the hand axis toward the covering hand (left hand: the far side; right hand: the player; − = away from it): L_pinky -0°, L_ring +0°, L_middle +4°, L_index +17°, R_pinky -13°, R_ring -3°, R_middle +7°, R_index +22°; ok up to 45° toward it and up to 5° away |
| `ergo_thumbs` | pass | along the hand axis, + toward the tail: R thumb -7.2 mm from R middle (ok -8 to +3), L thumb +8.6 mm from L pinky (ok +4 to +10) |

Files: stl: `addon_out/stage2/P1-80/P1-80.stl`, air_capped_stl: `addon_out/stage2/P1-80/P1-80_air_capped.stl`, air_fem_stl: `addon_out/stage2/P1-80/P1-80_air_fem.stl`, inspection: `addon_renders/P1-80/P1-80_inspection.html`, inspection_snapshot: `addon_renders/P1-80/P1-80_inspection.json`, renders: `addon_renders/P1-80/`, measurement_template: `addon_out/stage2/P1-80/P1-80_measurement.toml`, check_report: `addon_checks/P1-80.md`.

### P2-80

- Result: **no unexpected failure**; expected by the notes: hole_limits[print] (fail), hole_limits[nominal] (fail); 5 warnings (soft ergonomic checks, never failures): ergo_finger_pitch, ergo_hand_span, ergo_rest_space, ergo_hole_lean_end, ergo_hole_lean_side.
- Voicing hash `312011ec9f0e`. Window: Teardrop 9.65 × 8.81 mm, 62.8 mm², wall 4.0 mm. Windway: exit 1.20 × 8.81 mm, inlet height 3.00 mm, length 30 mm; W/h 8.04. Labium 20°, edge 0.4 mm, offset -0.2 mm.
- Build (in the hash): ellipse cut, 3 mm per side, shelf 0°; windway +8° against the body; cone neck, its outer flank along the pipe; pocket blend 12 mm.
- Volume: V0 80.00 cm³ (capped air). Measured on the STL: 80.008 cm³ against the model target 80.000 cm³ (+0.010 %). Cavity mesh 78.07 cm³ (1.93 cm³ of air in the holes, 0.00 cm³ of tube wall). Cavity spine length 124.9 mm. Plastic 55.0 cm³.

| Hole | Opens | Plain wall d, k 1.0 | Tube | Chimney | **Print d, k 0.8 (cut)** | Nominal d, k 1.0 | d on the STL | Chimney on the STL | Pad limit | Flags |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sub1 | B4 | 3.56 | 0.0 | 4.0 | **3.34** | 3.56 | 3.343 | 3.999 | 10 | ok |
| sub2 | C5 | 2.55 | 0.0 | 4.0 | **2.43** | 2.55 | 2.430 | 4.000 | 10 | ok |
| R_pinky | D5 | 4.47 | 0.0 | 4.0 | **4.16** | 4.47 | 4.162 | 4.000 | 10 | ok |
| R_ring | E5 | 5.24 | 0.0 | 4.0 | **4.84** | 5.24 | 4.836 | 4.000 | 10 | ok |
| R_middle | F5 | 3.68 | 0.0 | 4.0 | **3.45** | 3.68 | 3.453 | 4.000 | 10 | ok |
| R_index | G5 | 6.68 | 0.0 | 4.0 | **6.10** | 6.68 | 6.096 | 4.000 | 10 | ok |
| L_ring | A5 | 7.89 | 0.0 | 4.0 | **7.14** | 7.89 | 7.143 | 3.999 | 10 | ok |
| L_middle | B5 | 9.35 | 0.0 | 4.0 | **8.40** | 9.35 | 8.397 | 3.999 | 10 | ok |
| L_index | C6 | 6.34 | 0.0 | 4.0 | **5.81** | 6.34 | 5.806 | 4.000 | 10 | ok |
| L_thumb | D6 | 12.12 | 0.0 | 4.0 | **10.76** | 12.12 | 10.761 | 3.999 | 12 | k 1.0 above the pad limit |
| R_thumb | E6 | 14.40 | 0.0 | 4.0 | **12.72** | 14.40 | 12.719 | 4.000 | 12 | k 1.0 above the pad limit, k 0.8 above the pad limit |
| L_pinky | F6 | 9.50 | 0.0 | 4.0 | **8.57** | 9.50 | 8.565 | 4.000 | 10 | ok |

All in mm. The plain-wall column is the doc 04 number (no tube). A tube lengthens the chimney, so the tubed hole is larger.

| Check | Result | Message |
| --- | --- | --- |
| `range_ratio` | pass | sum(G_i) / (eta_w G_w) = 8.84; single-chamber ceiling 10.0 |
| `cavity_mode_c2L` | info | kernel estimate from the length of the chamber, reported only: c/(2L) = 1.00 x F6: the first cavity mode lies below the top note (the kernel's own status: fail). c/(2L) is the lowest estimate; the verdict is `cavity_mode_computed` |
| `wh_ratio` | pass | W/h = 8.04 (band 7..10) |
| `hole_limits[print]` | FAIL (expected) | R_thumb 12.72 mm above the 12 mm pad limit |
| `hole_limits[nominal]` | FAIL (expected) | L_thumb 12.12 mm above the 12 mm pad limit; R_thumb 14.40 mm above the 12 mm pad limit |
| `cavity_mode_computed` | pass | first cavity mode of the capped air mesh (P2-80_air_capped.stl; holes and window closed): 1960 Hz = 1.40 × F6 on a 1.5 mm grid of 23730 cells (2 mm grid: 1950 Hz). Rule: pass at 1.3 × F6 or more, needs_fem from 1 to 1.3, fail below 1. This is a desk check with closed holes: the 1.3 margin is a guess, and the Stage 2 spectra remain the real test |
| `volume_cavity_mesh` | pass | cavity mesh (loft 77.831 + voicing pocket 0.243) = 78.0746 cm³ against the kernel's 78.0741 cm³: +0.0007 % (limit 0.5 %) |
| `volume_capped_air` | pass | capped air measured on the final mesh 80.0079 cm³ (+0.0099 %), air mesh 80.0059 cm³ (+0.0074 %), against V0 80.0000 cm³ (limit 0.5 %) |
| `booleans` | pass | 17 Booleans, all manifold, each volume change as expected (largest deviation 0.45 % of the expected change) |
| `topology` | pass | manifold True, shells 1, boundary edges 0, non-manifold edges 0, zero-length edges 0, degenerate triangles 0, self-intersections 0, genus 13 (expected 13: 12 holes, the window and the windway) |
| `voicing_hash` | pass | hash 312011ec9f0e; recomputed from the record: 312011ec9f0e |
| `voicing_dimensions` | pass | measured on the mesh: window 9.650 × 8.806 mm, 62.83 mm² (record 9.650 × 8.806, 62.84); windway exit 1.200 × 8.806 mm, inlet 3.000 × 8.806 mm; labium 20.00°, edge 0.400 mm, offset -0.200 mm; the window area is the free opening seen along the normal (widest there: 8.806 mm) |
| `voicing_orientation` | pass | windway exit faces the labium: True; broad end at the windway: True (widest point 4.40 mm from the exit, window 9.65 mm long); window opens outward: True |
| `voicing_keepouts` | pass | inside: 0 of 3000 sample points within 10 mm of the labium are plastic; free depth below the window 31.0 mm; no tube inside the keep-out; outside: 0 points of the surface inside the 45° flare from the window rim (the plastic above the outer face stands at most 11° steep seen from the rim, 5.6 mm high; allowed up to 45°) |
| `windway_floor_lip` | pass | plastic under the windway floor at the exit: 3.83 mm (at least 0.8 mm); windway roof 2.99 mm |
| `hole_sizes_phase4_gate` | pass | 12 holes measured on the mesh against the kernel: largest diameter error +0.0000 mm (R_ring), largest chimney error -0.0007 mm (sub1); limit 0.05 mm |
| `hole_axes` | pass | largest angle between a hole axis and the cavity mesh normal: 1.12° (R_index); limit 2.0° |
| `hole_spacing` | pass | smallest edge gap 4.56 mm (sub2 to R_middle); at least 3.4 mm |
| `hole_layout` | pass | record of moves: largest move from the layout position 0.00 mm (sub1; up to 2 mm allowed); layout 'template'; sub1 slides 10.00 mm from L_ring; sub2 slides 7.50 mm from R_middle; R_index: the sideways offset was limited from -12.1 to -8.7 mm (35 % of the half section there); L_index: the sideways offset was limited from +11.4 to +9.5 mm (35 % of the half section there); the finger pitch is never compressed: a deck that is too short shows in the ergo_* checks |
| `hole_to_voicing` | pass | nearest hole edge to the window: L_thumb, 15.7 mm (at least 10 mm); no hole touches the voicing block or the labium ramp; the most plastic of the neck beside a rim: 0.00 mm (sub1; counted from 0.3 mm) |
| `wall_thickness` | pass | plain wall, cavity to outside along the normal: minimum 4.000 mm, median 4.000 mm (target 4.0 mm, 2322 rays). Thinnest plastic of the finished body away from the voicing and the tubes: 1.18 mm (it must be at least 0.4 mm, one extrusion line) |
| `pocket_blend` | pass | the pocket ceiling falls away behind the labium on a 12 mm radius until it meets the chamber wall: 125 of 125 directions around the labium half of the window meet it; reach 3.9 to 8.0 mm beyond the flat part. Back corners beside the windway exit: 10.7 mm, meets the wall; 10.8 mm, meets the wall |
| `ergo_finger_pitch` | WARN | finger pitch out of range: L_middle to L_index 16.4 mm. Measured: left 17.1 / 17.6 / 16.4 mm, right 17.1 / 18.0 / 16.8 mm (pinky, ring, middle, index; straight 3D distance); ok 16.5 to 20.5 mm; at the outer skin: left 18.4 / 18.8 / 17.5, right 17.4 / 18.0 / 16.9 mm |
| `ergo_hand_span` | WARN | hand span out of range: left hand 48.9 mm. Measured: left 48.9 mm, right 50.8 mm (pinky to index, plan view); ok 50 to 60 mm; at the outer skin: left 52.2, right 51.0 mm |
| `ergo_arch` | pass | left ring +2.9, left middle +3.4, right ring +3.3, right middle +3.4 mm off the pinky to index line, + toward the fingertips; ok +0.5 to +7 mm |
| `ergo_hands_parallel` | pass | angle between the two hand lines +2.6° (+ = they open toward the tail); ok within ±10° |
| `ergo_hand_offset` | pass | the right-hand line is 18.7 mm nearer the player than the left-hand line; ok 18 to 28 mm. Tilt against the body axis, reported only: left line +14.8°, right line +12.2° (+ = the tail end of the line is farther from the player) |
| `ergo_index_meet` | pass | R index from L index: 18.7 mm across (toward the player), +0.7 mm along the hand axis (− = toward the bulb: the hands overlap); ok 18 to 28 mm across, -22 to +5 mm along |
| `ergo_subholes` | pass | sub1 from L_ring: 10.0 mm, +0° off the normal of the left-hand line (+9.9 mm forward, +0.0 mm toward the index); at the outer skin 11.0 mm; sub2 from R_middle: 7.5 mm, +0° off the normal of the right-hand line (+7.5 mm forward, +0.0 mm toward the index); at the outer skin 8.5 mm; ok 7 to 11 mm from the nearest finger hole, within 20° of the normal |
| `ergo_rest_space` | WARN | the bulb end is 1.3 mm too short: 8.7 mm past the L pinky hole edge. Measured: land past the pinky holes, from the hole edge along the hand axis: bulb 8.7 mm (centre 12.9), tail 12.3 mm (centre 14.4); ok at least 10 mm |
| `ergo_hole_lean_end` | WARN | L_pinky leans 29° toward the bulb end. Measured: lean along the hand axis toward the nearer end (− = toward the middle): L_pinky +29°, L_ring +11°, L_middle -6°, L_index -19°, R_pinky +12°, R_ring +8°, R_middle +8°, R_index +9°; ok up to 20° |
| `ergo_hole_lean_side` | WARN | R_pinky leans 7° away from the hand that covers it. Measured: lean across the hand axis toward the covering hand (left hand: the far side; right hand: the player; − = away from it): L_pinky +2°, L_ring +1°, L_middle +1°, L_index +12°, R_pinky -7°, R_ring -3°, R_middle +5°, R_index +19°; ok up to 45° toward it and up to 5° away |
| `ergo_thumbs` | pass | along the hand axis, + toward the tail: R thumb -7.4 mm from R middle (ok -8 to +3), L thumb +9.0 mm from L pinky (ok +4 to +10) |

Files: stl: `addon_out/stage2/P2-80/P2-80.stl`, air_capped_stl: `addon_out/stage2/P2-80/P2-80_air_capped.stl`, air_fem_stl: `addon_out/stage2/P2-80/P2-80_air_fem.stl`, inspection: `addon_renders/P2-80/P2-80_inspection.html`, inspection_snapshot: `addon_renders/P2-80/P2-80_inspection.json`, renders: `addon_renders/P2-80/`, measurement_template: `addon_out/stage2/P2-80/P2-80_measurement.toml`, check_report: `addon_checks/P2-80.md`.

### P4-80

- Result: **no unexpected failure**; expected by the notes: hole_limits[print] (fail), hole_limits[nominal] (fail); 2 warnings (soft ergonomic checks, never failures): ergo_finger_pitch, ergo_hole_lean_side.
- Voicing hash `312011ec9f0e`. Window: Teardrop 9.65 × 8.81 mm, 62.8 mm², wall 4.0 mm. Windway: exit 1.20 × 8.81 mm, inlet height 3.00 mm, length 30 mm; W/h 8.04. Labium 20°, edge 0.4 mm, offset -0.2 mm.
- Build (in the hash): ellipse cut, 3 mm per side, shelf 0°; windway +8° against the body; cone neck, its outer flank along the pipe; pocket blend 12 mm.
- Volume: V0 80.00 cm³ (capped air). Measured on the STL: 80.011 cm³ against the model target 80.000 cm³ (+0.014 %). Cavity mesh 78.07 cm³ (1.93 cm³ of air in the holes, 0.00 cm³ of tube wall). Cavity spine length 132.0 mm. Plastic 55.8 cm³.

| Hole | Opens | Plain wall d, k 1.0 | Tube | Chimney | **Print d, k 0.8 (cut)** | Nominal d, k 1.0 | d on the STL | Chimney on the STL | Pad limit | Flags |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sub1 | B4 | 3.56 | 0.0 | 4.0 | **3.34** | 3.56 | 3.343 | 4.000 | 10 | ok |
| sub2 | C5 | 2.55 | 0.0 | 4.0 | **2.43** | 2.55 | 2.430 | 3.999 | 10 | ok |
| R_pinky | D5 | 4.47 | 0.0 | 4.0 | **4.16** | 4.47 | 4.162 | 3.999 | 10 | ok |
| R_ring | E5 | 5.24 | 0.0 | 4.0 | **4.84** | 5.24 | 4.836 | 3.999 | 10 | ok |
| R_middle | F5 | 3.68 | 0.0 | 4.0 | **3.45** | 3.68 | 3.453 | 3.999 | 10 | ok |
| R_index | G5 | 6.68 | 0.0 | 4.0 | **6.10** | 6.68 | 6.096 | 4.000 | 10 | ok |
| L_ring | A5 | 7.89 | 0.0 | 4.0 | **7.14** | 7.89 | 7.143 | 4.000 | 10 | ok |
| L_middle | B5 | 9.35 | 0.0 | 4.0 | **8.40** | 9.35 | 8.397 | 4.000 | 10 | ok |
| L_index | C6 | 6.34 | 0.0 | 4.0 | **5.81** | 6.34 | 5.806 | 4.000 | 10 | ok |
| L_thumb | D6 | 12.12 | 0.0 | 4.0 | **10.76** | 12.12 | 10.761 | 3.999 | 12 | k 1.0 above the pad limit |
| R_thumb | E6 | 14.40 | 0.0 | 4.0 | **12.72** | 14.40 | 12.719 | 3.999 | 12 | k 1.0 above the pad limit, k 0.8 above the pad limit |
| L_pinky | F6 | 9.50 | 0.0 | 4.0 | **8.57** | 9.50 | 8.565 | 3.999 | 10 | ok |

All in mm. The plain-wall column is the doc 04 number (no tube). A tube lengthens the chimney, so the tubed hole is larger.

| Check | Result | Message |
| --- | --- | --- |
| `range_ratio` | pass | sum(G_i) / (eta_w G_w) = 8.84; single-chamber ceiling 10.0 |
| `cavity_mode_c2L` | info | kernel estimate from the length of the chamber, reported only: c/(2L) = 0.94 x F6: the first cavity mode lies below the top note (the kernel's own status: fail). c/(2L) is the lowest estimate; the verdict is `cavity_mode_computed` |
| `wh_ratio` | pass | W/h = 8.04 (band 7..10) |
| `hole_limits[print]` | FAIL (expected) | R_thumb 12.72 mm above the 12 mm pad limit |
| `hole_limits[nominal]` | FAIL (expected) | L_thumb 12.12 mm above the 12 mm pad limit; R_thumb 14.40 mm above the 12 mm pad limit |
| `cavity_mode_computed` | pass | first cavity mode of the capped air mesh (P4-80_air_capped.stl; holes and window closed): 1904 Hz = 1.36 × F6 on a 1.5 mm grid of 23729 cells (2 mm grid: 1895 Hz). Rule: pass at 1.3 × F6 or more, needs_fem from 1 to 1.3, fail below 1. This is a desk check with closed holes: the 1.3 margin is a guess, and the Stage 2 spectra remain the real test |
| `volume_cavity_mesh` | pass | cavity mesh (loft 77.894 + voicing pocket 0.181) = 78.0743 cm³ against the kernel's 78.0741 cm³: +0.0003 % (limit 0.5 %) |
| `volume_capped_air` | pass | capped air measured on the final mesh 80.0114 cm³ (+0.0142 %), air mesh 80.0093 cm³ (+0.0116 %), against V0 80.0000 cm³ (limit 0.5 %) |
| `booleans` | pass | 17 Booleans, all manifold, each volume change as expected (largest deviation 0.86 % of the expected change) |
| `topology` | pass | manifold True, shells 1, boundary edges 0, non-manifold edges 0, zero-length edges 0, degenerate triangles 0, self-intersections 0, genus 13 (expected 13: 12 holes, the window and the windway) |
| `voicing_hash` | pass | hash 312011ec9f0e; recomputed from the record: 312011ec9f0e |
| `voicing_dimensions` | pass | measured on the mesh: window 9.650 × 8.806 mm, 62.83 mm² (record 9.650 × 8.806, 62.84); windway exit 1.200 × 8.806 mm, inlet 3.000 × 8.806 mm; labium 20.00°, edge 0.400 mm, offset -0.200 mm; the window area is the free opening seen along the normal (widest there: 8.806 mm) |
| `voicing_orientation` | pass | windway exit faces the labium: True; broad end at the windway: True (widest point 4.40 mm from the exit, window 9.65 mm long); window opens outward: True |
| `voicing_keepouts` | pass | inside: 0 of 3000 sample points within 10 mm of the labium are plastic; free depth below the window 29.4 mm; no tube inside the keep-out; outside: 0 points of the surface inside the 45° flare from the window rim (the plastic above the outer face stands at most 11° steep seen from the rim, 5.6 mm high; allowed up to 45°) |
| `windway_floor_lip` | pass | plastic under the windway floor at the exit: 4.26 mm (at least 0.8 mm); windway roof 2.99 mm |
| `hole_sizes_phase4_gate` | pass | 12 holes measured on the mesh against the kernel: largest diameter error +0.0000 mm (R_pinky), largest chimney error -0.0009 mm (L_pinky); limit 0.05 mm |
| `hole_axes` | pass | largest angle between a hole axis and the cavity mesh normal: 1.17° (sub1); limit 2.0° |
| `hole_spacing` | pass | smallest edge gap 4.56 mm (sub2 to R_middle); at least 3.4 mm |
| `hole_layout` | pass | record of moves: largest move from the layout position 0.00 mm (sub1; up to 2 mm allowed); layout 'template'; sub1 slides 10.00 mm from L_ring; sub2 slides 7.50 mm from R_middle; R_index: the sideways offset was limited from -12.1 to -8.9 mm (35 % of the half section there); L_index: the sideways offset was limited from +11.4 to +9.3 mm (35 % of the half section there); the finger pitch is never compressed: a deck that is too short shows in the ergo_* checks |
| `hole_to_voicing` | pass | nearest hole edge to the window: L_thumb, 15.9 mm (at least 10 mm); no hole touches the voicing block or the labium ramp; the most plastic of the neck beside a rim: 0.00 mm (sub1; counted from 0.3 mm) |
| `wall_thickness` | pass | plain wall, cavity to outside along the normal: minimum 4.000 mm, median 4.000 mm (target 4.0 mm, 2323 rays). Thinnest plastic of the finished body away from the voicing and the tubes: 1.25 mm (it must be at least 0.4 mm, one extrusion line) |
| `pocket_blend` | pass | the pocket ceiling falls away behind the labium on a 12 mm radius until it meets the chamber wall: 125 of 125 directions around the labium half of the window meet it; reach 2.9 to 5.6 mm beyond the flat part. Back corners beside the windway exit: 8.7 mm, meets the wall; 8.5 mm, meets the wall |
| `ergo_finger_pitch` | WARN | finger pitch out of range: L_middle to L_index 16.2 mm. Measured: left 17.1 / 17.7 / 16.2 mm, right 17.1 / 18.0 / 16.8 mm (pinky, ring, middle, index; straight 3D distance); ok 16.5 to 20.5 mm; at the outer skin: left 17.7 / 18.2 / 17.1, right 17.4 / 18.3 / 17.5 mm |
| `ergo_hand_span` | pass | left 50.1 mm, right 50.3 mm (pinky to index, plan view); ok 50 to 60 mm; at the outer skin: left 51.9, right 51.4 mm |
| `ergo_arch` | pass | left ring +3.0, left middle +3.2, right ring +3.3, right middle +3.5 mm off the pinky to index line, + toward the fingertips; ok +0.5 to +7 mm |
| `ergo_hands_parallel` | pass | angle between the two hand lines +1.6° (+ = they open toward the tail); ok within ±10° |
| `ergo_hand_offset` | pass | the right-hand line is 18.5 mm nearer the player than the left-hand line; ok 18 to 28 mm. Tilt against the body axis, reported only: left line +14.1°, right line +12.5° (+ = the tail end of the line is farther from the player) |
| `ergo_index_meet` | pass | R index from L index: 18.5 mm across (toward the player), +0.9 mm along the hand axis (− = toward the bulb: the hands overlap); ok 18 to 28 mm across, -22 to +5 mm along |
| `ergo_subholes` | pass | sub1 from L_ring: 10.0 mm, -0° off the normal of the left-hand line (+9.7 mm forward, -0.0 mm toward the index); at the outer skin 11.6 mm; sub2 from R_middle: 7.5 mm, +0° off the normal of the right-hand line (+7.5 mm forward, +0.0 mm toward the index); at the outer skin 8.9 mm; ok 7 to 11 mm from the nearest finger hole, within 20° of the normal |
| `ergo_rest_space` | pass | land past the pinky holes, from the hole edge along the hand axis: bulb 14.5 mm (centre 18.7), tail 11.6 mm (centre 13.7); ok at least 10 mm |
| `ergo_hole_lean_end` | pass | lean along the hand axis toward the nearer end (− = toward the middle): L_pinky +13°, L_ring +5°, L_middle -3°, L_index -12°, R_pinky +19°, R_ring +14°, R_middle +9°, R_index +3°; ok up to 20° |
| `ergo_hole_lean_side` | WARN | R_pinky leans 10° away from the hand that covers it. Measured: lean across the hand axis toward the covering hand (left hand: the far side; right hand: the player; − = away from it): L_pinky -5°, L_ring -3°, L_middle +4°, L_index +20°, R_pinky -10°, R_ring -4°, R_middle +7°, R_index +23°; ok up to 45° toward it and up to 5° away |
| `ergo_thumbs` | pass | along the hand axis, + toward the tail: R thumb -7.4 mm from R middle (ok -8 to +3), L thumb +9.8 mm from L pinky (ok +4 to +10) |

Files: stl: `addon_out/stage2/P4-80/P4-80.stl`, air_capped_stl: `addon_out/stage2/P4-80/P4-80_air_capped.stl`, air_fem_stl: `addon_out/stage2/P4-80/P4-80_air_fem.stl`, inspection: `addon_renders/P4-80/P4-80_inspection.html`, inspection_snapshot: `addon_renders/P4-80/P4-80_inspection.json`, renders: `addon_renders/P4-80/`, measurement_template: `addon_out/stage2/P4-80/P4-80_measurement.toml`, check_report: `addon_checks/P4-80.md`.

### P0-80-b

*Repeatability copy of P0-80: the same geometry (doc 02 A7).*

- Result: **no unexpected failure**; expected by the notes: hole_limits[print] (fail), hole_limits[nominal] (fail); 11 warnings (soft ergonomic checks, never failures): ergo_finger_pitch, ergo_hand_span, ergo_arch, ergo_hands_parallel, ergo_hand_offset, ergo_index_meet, ergo_subholes, ergo_rest_space, ergo_hole_lean_end, ergo_hole_lean_side, ergo_thumbs.
- Voicing hash `312011ec9f0e`. Window: Teardrop 9.65 × 8.81 mm, 62.8 mm², wall 4.0 mm. Windway: exit 1.20 × 8.81 mm, inlet height 3.00 mm, length 30 mm; W/h 8.04. Labium 20°, edge 0.4 mm, offset -0.2 mm.
- Build (in the hash): ellipse cut, 3 mm per side, shelf 0°; windway +8° against the body; cone neck, its outer flank along the pipe; pocket blend 12 mm.
- Volume: V0 80.00 cm³ (capped air). Measured on the STL: 80.009 cm³ against the model target 80.000 cm³ (+0.011 %). Cavity mesh 78.07 cm³ (1.93 cm³ of air in the holes, 0.00 cm³ of tube wall). Cavity spine length 78.3 mm. Plastic 46.8 cm³.

| Hole | Opens | Plain wall d, k 1.0 | Tube | Chimney | **Print d, k 0.8 (cut)** | Nominal d, k 1.0 | d on the STL | Chimney on the STL | Pad limit | Flags |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sub1 | B4 | 3.56 | 0.0 | 4.0 | **3.34** | 3.56 | 3.343 | 3.999 | 10 | ok |
| sub2 | C5 | 2.55 | 0.0 | 4.0 | **2.43** | 2.55 | 2.430 | 4.000 | 10 | ok |
| R_pinky | D5 | 4.47 | 0.0 | 4.0 | **4.16** | 4.47 | 4.162 | 4.000 | 10 | ok |
| R_ring | E5 | 5.24 | 0.0 | 4.0 | **4.84** | 5.24 | 4.836 | 4.000 | 10 | ok |
| R_middle | F5 | 3.68 | 0.0 | 4.0 | **3.45** | 3.68 | 3.453 | 4.000 | 10 | ok |
| R_index | G5 | 6.68 | 0.0 | 4.0 | **6.10** | 6.68 | 6.096 | 4.000 | 10 | ok |
| L_ring | A5 | 7.89 | 0.0 | 4.0 | **7.14** | 7.89 | 7.143 | 3.999 | 10 | ok |
| L_middle | B5 | 9.35 | 0.0 | 4.0 | **8.40** | 9.35 | 8.397 | 3.999 | 10 | ok |
| L_index | C6 | 6.34 | 0.0 | 4.0 | **5.81** | 6.34 | 5.806 | 4.000 | 10 | ok |
| L_thumb | D6 | 12.12 | 0.0 | 4.0 | **10.76** | 12.12 | 10.761 | 4.000 | 12 | k 1.0 above the pad limit |
| R_thumb | E6 | 14.40 | 0.0 | 4.0 | **12.72** | 14.40 | 12.719 | 4.000 | 12 | k 1.0 above the pad limit, k 0.8 above the pad limit |
| L_pinky | F6 | 9.50 | 0.0 | 4.0 | **8.57** | 9.50 | 8.565 | 3.999 | 10 | ok |

All in mm. The plain-wall column is the doc 04 number (no tube). A tube lengthens the chimney, so the tubed hole is larger.

| Check | Result | Message |
| --- | --- | --- |
| `range_ratio` | pass | sum(G_i) / (eta_w G_w) = 8.84; single-chamber ceiling 10.0 |
| `cavity_mode_c2L` | info | kernel estimate from the length of the chamber, reported only: c/(2L) = 1.57 x F6 (rule: at least 1.3) (the kernel's own status: pass). c/(2L) is the lowest estimate; the verdict is `cavity_mode_computed` |
| `wh_ratio` | pass | W/h = 8.04 (band 7..10) |
| `hole_limits[print]` | FAIL (expected) | R_thumb 12.72 mm above the 12 mm pad limit |
| `hole_limits[nominal]` | FAIL (expected) | L_thumb 12.12 mm above the 12 mm pad limit; R_thumb 14.40 mm above the 12 mm pad limit |
| `cavity_mode_computed` | pass | first cavity mode of the capped air mesh (P0-80-b_air_capped.stl; holes and window closed): 2929 Hz = 2.10 × F6 on a 1.5 mm grid of 23728 cells (2 mm grid: 2919 Hz). Rule: pass at 1.3 × F6 or more, needs_fem from 1 to 1.3, fail below 1. This is a desk check with closed holes: the 1.3 margin is a guess, and the Stage 2 spectra remain the real test |
| `volume_cavity_mesh` | pass | cavity mesh (loft 77.912 + voicing pocket 0.162) = 78.0742 cm³ against the kernel's 78.0741 cm³: +0.0002 % (limit 0.5 %) |
| `volume_capped_air` | pass | capped air measured on the final mesh 80.0088 cm³ (+0.0110 %), air mesh 80.0070 cm³ (+0.0087 %), against V0 80.0000 cm³ (limit 0.5 %) |
| `booleans` | pass | 17 Booleans, all manifold, each volume change as expected (largest deviation 0.64 % of the expected change) |
| `topology` | pass | manifold True, shells 1, boundary edges 0, non-manifold edges 0, zero-length edges 0, degenerate triangles 0, self-intersections 0, genus 13 (expected 13: 12 holes, the window and the windway) |
| `voicing_hash` | pass | hash 312011ec9f0e; recomputed from the record: 312011ec9f0e |
| `voicing_dimensions` | pass | measured on the mesh: window 9.650 × 8.806 mm, 62.83 mm² (record 9.650 × 8.806, 62.84); windway exit 1.200 × 8.806 mm, inlet 3.000 × 8.806 mm; labium 20.00°, edge 0.400 mm, offset -0.200 mm; the window area is the free opening seen along the normal (widest there: 8.806 mm) |
| `voicing_orientation` | pass | windway exit faces the labium: True; broad end at the windway: True (widest point 4.40 mm from the exit, window 9.65 mm long); window opens outward: True |
| `voicing_keepouts` | pass | inside: 0 of 3000 sample points within 10 mm of the labium are plastic; free depth below the window 33.0 mm; no tube inside the keep-out; outside: 0 points of the surface inside the 45° flare from the window rim (the plastic above the outer face stands at most 11° steep seen from the rim, 5.6 mm high; allowed up to 45°) |
| `windway_floor_lip` | pass | plastic under the windway floor at the exit: 3.27 mm (at least 0.8 mm); windway roof 2.99 mm |
| `hole_sizes_phase4_gate` | pass | 12 holes measured on the mesh against the kernel: largest diameter error -0.0000 mm (R_pinky), largest chimney error -0.0007 mm (L_pinky); limit 0.05 mm |
| `hole_axes` | pass | largest angle between a hole axis and the cavity mesh normal: 0.89° (sub2); limit 2.0° |
| `hole_spacing` | pass | smallest edge gap 4.59 mm (sub2 to R_middle); at least 3.4 mm |
| `hole_layout` | pass | record of moves: largest move from the layout position 0.00 mm (sub1; up to 2 mm allowed); layout 'relative'; taped test body, not a hand layout |
| `hole_to_voicing` | pass | nearest hole edge to the window: R_thumb, 26.2 mm (at least 10 mm); no hole touches the voicing block or the labium ramp; the most plastic of the neck beside a rim: 0.00 mm (sub1; counted from 0.3 mm) |
| `wall_thickness` | pass | plain wall, cavity to outside along the normal: minimum 4.000 mm, median 4.000 mm (target 4.0 mm, 2321 rays). Thinnest plastic of the finished body away from the voicing and the tubes: 1.34 mm (it must be at least 0.4 mm, one extrusion line) |
| `pocket_blend` | pass | the pocket ceiling falls away behind the labium on a 12 mm radius until it meets the chamber wall: 125 of 125 directions around the labium half of the window meet it; reach 3.5 to 6.3 mm beyond the flat part. Back corners beside the windway exit: 8.9 mm, meets the wall; 8.9 mm, meets the wall |
| `ergo_finger_pitch` | WARN | taped test body, not a hand layout. Measured: left 29.5 / 15.2 / 15.5 mm, right 11.9 / 11.4 / 14.9 mm (pinky, ring, middle, index; straight 3D distance); ok 16.5 to 20.5 mm; at the outer skin: left 32.1 / 17.0 / 16.9, right 13.3 / 12.5 / 16.2 mm |
| `ergo_hand_span` | WARN | taped test body, not a hand layout. Measured: left 16.5 mm, right 27.0 mm (pinky to index, plan view); ok 50 to 60 mm; at the outer skin: left 18.2, right 29.3 mm |
| `ergo_arch` | WARN | taped test body, not a hand layout. Measured: left ring +16.6, left middle +13.5, right ring -4.5, right middle +6.3 mm off the pinky to index line, + toward the fingertips; ok +0.5 to +7 mm |
| `ergo_hands_parallel` | WARN | taped test body, not a hand layout. Measured: angle between the two hand lines -136.0° (+ = they open toward the tail); ok within ±10° |
| `ergo_hand_offset` | WARN | taped test body, not a hand layout. Measured: the right-hand line is -13.0 mm nearer the player than the left-hand line; ok 18 to 28 mm. Tilt against the body axis, reported only: left line -107.5°, right line +28.5° (+ = the tail end of the line is farther from the player) |
| `ergo_index_meet` | WARN | taped test body, not a hand layout. Measured: R index from L index: -8.1 mm across (toward the player), +19.1 mm along the hand axis (− = toward the bulb: the hands overlap); ok 18 to 28 mm across, -22 to +5 mm along |
| `ergo_subholes` | WARN | taped test body, not a hand layout. Measured: sub1 from L_index: 9.3 mm, +30° off the normal of the left-hand line (+7.8 mm forward, +4.6 mm toward the index); at the outer skin 9.9 mm; sub2 from R_middle: 7.5 mm, +38° off the normal of the right-hand line (+5.9 mm forward, +4.6 mm toward the index); at the outer skin 8.0 mm; ok 7 to 11 mm from the nearest finger hole, within 20° of the normal |
| `ergo_rest_space` | WARN | taped test body, not a hand layout. Measured: land past the pinky holes, from the hole edge along the hand axis: bulb 17.5 mm (centre 21.8), tail 11.7 mm (centre 13.8); ok at least 10 mm |
| `ergo_hole_lean_end` | WARN | taped test body, not a hand layout. Measured: lean along the hand axis toward the nearer end (− = toward the middle): L_pinky +16°, L_ring +16°, L_middle +22°, L_index +3°, R_pinky +22°, R_ring +23°, R_middle +8°, R_index +14°; ok up to 20° |
| `ergo_hole_lean_side` | WARN | taped test body, not a hand layout. Measured: lean across the hand axis toward the covering hand (left hand: the far side; right hand: the player; − = away from it): L_pinky +11°, L_ring -29°, L_middle -3°, L_index -10°, R_pinky -27°, R_ring -5°, R_middle -10°, R_index +8°; ok up to 45° toward it and up to 5° away |
| `ergo_thumbs` | WARN | taped test body, not a hand layout. Measured: along the hand axis, + toward the tail: R thumb +0.0 mm from R middle (ok -8 to +3), L thumb -8.8 mm from L pinky (ok +4 to +10) |

Files: stl: `addon_out/stage2/P0-80-b/P0-80-b.stl`, air_capped_stl: `addon_out/stage2/P0-80-b/P0-80-b_air_capped.stl`, air_fem_stl: `addon_out/stage2/P0-80-b/P0-80-b_air_fem.stl`, measurement_template: `addon_out/stage2/P0-80-b/P0-80-b_measurement.toml`, check_report: `addon_checks/P0-80-b.md`.

### P0-80-c

*Repeatability copy of P0-80: the same geometry (doc 02 A7).*

- Result: **no unexpected failure**; expected by the notes: hole_limits[print] (fail), hole_limits[nominal] (fail); 11 warnings (soft ergonomic checks, never failures): ergo_finger_pitch, ergo_hand_span, ergo_arch, ergo_hands_parallel, ergo_hand_offset, ergo_index_meet, ergo_subholes, ergo_rest_space, ergo_hole_lean_end, ergo_hole_lean_side, ergo_thumbs.
- Voicing hash `312011ec9f0e`. Window: Teardrop 9.65 × 8.81 mm, 62.8 mm², wall 4.0 mm. Windway: exit 1.20 × 8.81 mm, inlet height 3.00 mm, length 30 mm; W/h 8.04. Labium 20°, edge 0.4 mm, offset -0.2 mm.
- Build (in the hash): ellipse cut, 3 mm per side, shelf 0°; windway +8° against the body; cone neck, its outer flank along the pipe; pocket blend 12 mm.
- Volume: V0 80.00 cm³ (capped air). Measured on the STL: 80.009 cm³ against the model target 80.000 cm³ (+0.011 %). Cavity mesh 78.07 cm³ (1.93 cm³ of air in the holes, 0.00 cm³ of tube wall). Cavity spine length 78.3 mm. Plastic 46.8 cm³.

| Hole | Opens | Plain wall d, k 1.0 | Tube | Chimney | **Print d, k 0.8 (cut)** | Nominal d, k 1.0 | d on the STL | Chimney on the STL | Pad limit | Flags |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sub1 | B4 | 3.56 | 0.0 | 4.0 | **3.34** | 3.56 | 3.343 | 3.999 | 10 | ok |
| sub2 | C5 | 2.55 | 0.0 | 4.0 | **2.43** | 2.55 | 2.430 | 4.000 | 10 | ok |
| R_pinky | D5 | 4.47 | 0.0 | 4.0 | **4.16** | 4.47 | 4.162 | 4.000 | 10 | ok |
| R_ring | E5 | 5.24 | 0.0 | 4.0 | **4.84** | 5.24 | 4.836 | 4.000 | 10 | ok |
| R_middle | F5 | 3.68 | 0.0 | 4.0 | **3.45** | 3.68 | 3.453 | 4.000 | 10 | ok |
| R_index | G5 | 6.68 | 0.0 | 4.0 | **6.10** | 6.68 | 6.096 | 4.000 | 10 | ok |
| L_ring | A5 | 7.89 | 0.0 | 4.0 | **7.14** | 7.89 | 7.143 | 3.999 | 10 | ok |
| L_middle | B5 | 9.35 | 0.0 | 4.0 | **8.40** | 9.35 | 8.397 | 3.999 | 10 | ok |
| L_index | C6 | 6.34 | 0.0 | 4.0 | **5.81** | 6.34 | 5.806 | 4.000 | 10 | ok |
| L_thumb | D6 | 12.12 | 0.0 | 4.0 | **10.76** | 12.12 | 10.761 | 4.000 | 12 | k 1.0 above the pad limit |
| R_thumb | E6 | 14.40 | 0.0 | 4.0 | **12.72** | 14.40 | 12.719 | 4.000 | 12 | k 1.0 above the pad limit, k 0.8 above the pad limit |
| L_pinky | F6 | 9.50 | 0.0 | 4.0 | **8.57** | 9.50 | 8.565 | 3.999 | 10 | ok |

All in mm. The plain-wall column is the doc 04 number (no tube). A tube lengthens the chimney, so the tubed hole is larger.

| Check | Result | Message |
| --- | --- | --- |
| `range_ratio` | pass | sum(G_i) / (eta_w G_w) = 8.84; single-chamber ceiling 10.0 |
| `cavity_mode_c2L` | info | kernel estimate from the length of the chamber, reported only: c/(2L) = 1.57 x F6 (rule: at least 1.3) (the kernel's own status: pass). c/(2L) is the lowest estimate; the verdict is `cavity_mode_computed` |
| `wh_ratio` | pass | W/h = 8.04 (band 7..10) |
| `hole_limits[print]` | FAIL (expected) | R_thumb 12.72 mm above the 12 mm pad limit |
| `hole_limits[nominal]` | FAIL (expected) | L_thumb 12.12 mm above the 12 mm pad limit; R_thumb 14.40 mm above the 12 mm pad limit |
| `cavity_mode_computed` | pass | first cavity mode of the capped air mesh (P0-80-c_air_capped.stl; holes and window closed): 2929 Hz = 2.10 × F6 on a 1.5 mm grid of 23728 cells (2 mm grid: 2919 Hz). Rule: pass at 1.3 × F6 or more, needs_fem from 1 to 1.3, fail below 1. This is a desk check with closed holes: the 1.3 margin is a guess, and the Stage 2 spectra remain the real test |
| `volume_cavity_mesh` | pass | cavity mesh (loft 77.912 + voicing pocket 0.162) = 78.0742 cm³ against the kernel's 78.0741 cm³: +0.0002 % (limit 0.5 %) |
| `volume_capped_air` | pass | capped air measured on the final mesh 80.0088 cm³ (+0.0110 %), air mesh 80.0070 cm³ (+0.0087 %), against V0 80.0000 cm³ (limit 0.5 %) |
| `booleans` | pass | 17 Booleans, all manifold, each volume change as expected (largest deviation 0.64 % of the expected change) |
| `topology` | pass | manifold True, shells 1, boundary edges 0, non-manifold edges 0, zero-length edges 0, degenerate triangles 0, self-intersections 0, genus 13 (expected 13: 12 holes, the window and the windway) |
| `voicing_hash` | pass | hash 312011ec9f0e; recomputed from the record: 312011ec9f0e |
| `voicing_dimensions` | pass | measured on the mesh: window 9.650 × 8.806 mm, 62.83 mm² (record 9.650 × 8.806, 62.84); windway exit 1.200 × 8.806 mm, inlet 3.000 × 8.806 mm; labium 20.00°, edge 0.400 mm, offset -0.200 mm; the window area is the free opening seen along the normal (widest there: 8.806 mm) |
| `voicing_orientation` | pass | windway exit faces the labium: True; broad end at the windway: True (widest point 4.40 mm from the exit, window 9.65 mm long); window opens outward: True |
| `voicing_keepouts` | pass | inside: 0 of 3000 sample points within 10 mm of the labium are plastic; free depth below the window 33.0 mm; no tube inside the keep-out; outside: 0 points of the surface inside the 45° flare from the window rim (the plastic above the outer face stands at most 11° steep seen from the rim, 5.6 mm high; allowed up to 45°) |
| `windway_floor_lip` | pass | plastic under the windway floor at the exit: 3.27 mm (at least 0.8 mm); windway roof 2.99 mm |
| `hole_sizes_phase4_gate` | pass | 12 holes measured on the mesh against the kernel: largest diameter error -0.0000 mm (R_pinky), largest chimney error -0.0007 mm (L_pinky); limit 0.05 mm |
| `hole_axes` | pass | largest angle between a hole axis and the cavity mesh normal: 0.89° (sub2); limit 2.0° |
| `hole_spacing` | pass | smallest edge gap 4.59 mm (sub2 to R_middle); at least 3.4 mm |
| `hole_layout` | pass | record of moves: largest move from the layout position 0.00 mm (sub1; up to 2 mm allowed); layout 'relative'; taped test body, not a hand layout |
| `hole_to_voicing` | pass | nearest hole edge to the window: R_thumb, 26.2 mm (at least 10 mm); no hole touches the voicing block or the labium ramp; the most plastic of the neck beside a rim: 0.00 mm (sub1; counted from 0.3 mm) |
| `wall_thickness` | pass | plain wall, cavity to outside along the normal: minimum 4.000 mm, median 4.000 mm (target 4.0 mm, 2321 rays). Thinnest plastic of the finished body away from the voicing and the tubes: 1.34 mm (it must be at least 0.4 mm, one extrusion line) |
| `pocket_blend` | pass | the pocket ceiling falls away behind the labium on a 12 mm radius until it meets the chamber wall: 125 of 125 directions around the labium half of the window meet it; reach 3.5 to 6.3 mm beyond the flat part. Back corners beside the windway exit: 8.9 mm, meets the wall; 8.9 mm, meets the wall |
| `ergo_finger_pitch` | WARN | taped test body, not a hand layout. Measured: left 29.5 / 15.2 / 15.5 mm, right 11.9 / 11.4 / 14.9 mm (pinky, ring, middle, index; straight 3D distance); ok 16.5 to 20.5 mm; at the outer skin: left 32.1 / 17.0 / 16.9, right 13.3 / 12.5 / 16.2 mm |
| `ergo_hand_span` | WARN | taped test body, not a hand layout. Measured: left 16.5 mm, right 27.0 mm (pinky to index, plan view); ok 50 to 60 mm; at the outer skin: left 18.2, right 29.3 mm |
| `ergo_arch` | WARN | taped test body, not a hand layout. Measured: left ring +16.6, left middle +13.5, right ring -4.5, right middle +6.3 mm off the pinky to index line, + toward the fingertips; ok +0.5 to +7 mm |
| `ergo_hands_parallel` | WARN | taped test body, not a hand layout. Measured: angle between the two hand lines -136.0° (+ = they open toward the tail); ok within ±10° |
| `ergo_hand_offset` | WARN | taped test body, not a hand layout. Measured: the right-hand line is -13.0 mm nearer the player than the left-hand line; ok 18 to 28 mm. Tilt against the body axis, reported only: left line -107.5°, right line +28.5° (+ = the tail end of the line is farther from the player) |
| `ergo_index_meet` | WARN | taped test body, not a hand layout. Measured: R index from L index: -8.1 mm across (toward the player), +19.1 mm along the hand axis (− = toward the bulb: the hands overlap); ok 18 to 28 mm across, -22 to +5 mm along |
| `ergo_subholes` | WARN | taped test body, not a hand layout. Measured: sub1 from L_index: 9.3 mm, +30° off the normal of the left-hand line (+7.8 mm forward, +4.6 mm toward the index); at the outer skin 9.9 mm; sub2 from R_middle: 7.5 mm, +38° off the normal of the right-hand line (+5.9 mm forward, +4.6 mm toward the index); at the outer skin 8.0 mm; ok 7 to 11 mm from the nearest finger hole, within 20° of the normal |
| `ergo_rest_space` | WARN | taped test body, not a hand layout. Measured: land past the pinky holes, from the hole edge along the hand axis: bulb 17.5 mm (centre 21.8), tail 11.7 mm (centre 13.8); ok at least 10 mm |
| `ergo_hole_lean_end` | WARN | taped test body, not a hand layout. Measured: lean along the hand axis toward the nearer end (− = toward the middle): L_pinky +16°, L_ring +16°, L_middle +22°, L_index +3°, R_pinky +22°, R_ring +23°, R_middle +8°, R_index +14°; ok up to 20° |
| `ergo_hole_lean_side` | WARN | taped test body, not a hand layout. Measured: lean across the hand axis toward the covering hand (left hand: the far side; right hand: the player; − = away from it): L_pinky +11°, L_ring -29°, L_middle -3°, L_index -10°, R_pinky -27°, R_ring -5°, R_middle -10°, R_index +8°; ok up to 45° toward it and up to 5° away |
| `ergo_thumbs` | WARN | taped test body, not a hand layout. Measured: along the hand axis, + toward the tail: R thumb +0.0 mm from R middle (ok -8 to +3), L thumb -8.8 mm from L pinky (ok +4 to +10) |

Files: stl: `addon_out/stage2/P0-80-c/P0-80-c.stl`, air_capped_stl: `addon_out/stage2/P0-80-c/P0-80-c_air_capped.stl`, air_fem_stl: `addon_out/stage2/P0-80-c/P0-80-c_air_fem.stl`, measurement_template: `addon_out/stage2/P0-80-c/P0-80-c_measurement.toml`, check_report: `addon_checks/P0-80-c.md`.

