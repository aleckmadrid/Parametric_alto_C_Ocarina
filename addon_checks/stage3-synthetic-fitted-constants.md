# Stage 3 · Round 2 corrected bodies: generation report

> **SYNTHETIC CONSTANTS.** This stage was sized from a fitted-constants file that is marked synthetic: invented truth values, not measurements of printed bodies. The report shows that the Stage 3 generator works. Do not print these bodies.

Written by `ocarina_addon/headless.py -- stage3 --calibration calibration/synthetic-fitted-constants.toml` on 2026-12-09. Every measured number comes from the STL file of the body, read back from disk. Run time 157 s for 7 bodies.

Result: **7 of 7 bodies have no unexpected failure**.

- Sized from the fitted-constants file `calibration/synthetic-fitted-constants.toml`: k_hole 1.1891 (profile estimate), hole offset -0.118 mm (printed minus designed), volume factor 0.9854 (printed / designed), η_w fallback 0.8601; η_w measured for the voicing hashes `8533277752bf` 0.8585, `312011ec9f0e` 0.8615, `237c069dec0d` 0.8604.
- Bodies that were printed in round 1 keep their window, their volume, their inward tubes and their hole positions (doc 04 D10). Only the hole diameters change. The printed volume is kept (the default), so A4 errs by the amount the measured η_w says; the table gives it.
- Each hole is drawn at its CAD diameter (design diameter minus the hole offset), and the model holds V0 divided by the volume factor, so that the print holds V0.
- P0 at 88 cm³ was never printed: its window, tubes and holes come from the fitted model alone (the prediction test of Gate 3).
- The per-body check reports of this stage are written beside the STL files (not in git), and no pictures are made unless `--renders` is given: the result depends on the constants file.
- Hole names are the kernel's. The subholes are `sub1` and `sub2`: sub1 = sub_L (left subhole, opens B4), sub2 = sub_R (right subhole, opens C5).
- The constants of this stage are those of the fitted-constants file named above, not the pre-calibration priors. This command measured nothing on a printed body: every measured number here comes from an STL file.
- Statuses: `pass` (the docs say ok), `FAIL`, `NEEDS FEM` (cavity-mode desk check between its limits), `WARN` (a soft ergonomic check; never a failure), `info` (a reported number).

## Bodies

| Body | Preset | V0 | Voicing hash | Window | Windway exit | Capped air on the STL | First cavity mode (desk check) | Plastic; solid PLA mass | doc 04 mass | Failures | Warnings |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0-65-r2 | P0 | 65.0 cm³ | `8533277752bf` | Teardrop 9.65 × 6.96 mm, 46.5 mm² | 1.20 × 6.96 mm | 66.005 cm³ (+0.014 %) | 2.23 × F6, pass (c/(2L): 1.69) | 40.8 cm³; 51 g | 77 g | none | 11 (taped test body) |
| P0-80-r2 | P0 | 80.0 cm³ | `312011ec9f0e` | Teardrop 9.65 × 8.81 mm, 62.8 mm² | 1.20 × 8.81 mm | 81.233 cm³ (+0.018 %) | 2.08 × F6, pass (c/(2L): 1.57) | 46.4 cm³; 58 g | 84 g | hole_limits[fitted] (expected) | 11 (taped test body) |
| P0-95-r2 | P0 | 95.0 cm³ | `237c069dec0d` | Teardrop 9.65 × 11.10 mm, 81.2 mm² | 1.20 × 11.10 mm | 96.462 cm³ (+0.024 %) | 1.97 × F6, pass (c/(2L): 1.49) | 52.1 cm³; 65 g | 91 g | hole_limits[fitted] (expected) | 11 (taped test body) |
| P1-80-r2 | P1 | 80.0 cm³ | `312011ec9f0e` | Teardrop 9.65 × 8.81 mm, 62.8 mm² | 1.20 × 8.81 mm | 81.237 cm³ (+0.023 %) | 1.63 × F6, pass (c/(2L): 1.13) | 51.3 cm³; 64 g | 91 g | hole_limits[fitted] (expected) | 4 |
| P2-80-r2 | P2 | 80.0 cm³ | `312011ec9f0e` | Teardrop 9.65 × 8.81 mm, 62.8 mm² | 1.20 × 8.81 mm | 81.232 cm³ (+0.018 %) | 1.40 × F6, pass (c/(2L): 0.99) | 54.4 cm³; 67 g | 97 g | hole_limits[fitted] (expected) | 5 |
| P4-80-r2 | P4 | 80.0 cm³ | `312011ec9f0e` | Teardrop 9.65 × 8.81 mm, 62.8 mm² | 1.20 × 8.81 mm | 81.241 cm³ (+0.031 %) | 1.36 × F6, pass (c/(2L): 0.94) | 54.8 cm³; 68 g | 99 g | hole_limits[fitted] (expected) | 2 |
| P0-88-r2 | P0 | 88.0 cm³ | `57851a63a956` | Teardrop 9.65 × 10.44 mm, 77.4 mm² | 1.20 × 10.44 mm | 89.355 cm³ (+0.022 %) | 2.02 × F6, pass (c/(2L): 1.52) | 49.8 cm³; 62 g | 88 g | hole_limits[fitted] (expected) | 11 (taped test body) |

*Capped air* is compared with the target of the model: V0 for a round-1 body, the stub volume for a stub, and in Stage 3 V0 divided by the fitted volume factor, with the holes drawn at their CAD diameters. *First cavity mode* is the computed desk check with closed holes, which gives the verdict; the number in brackets is the kernel's c/(2L) estimate from the length of the chamber, the lowest estimate, shown for information (it is 30 to 44 % low for these shapes, docs/06 section 3.10). *Solid PLA mass* is the plastic volume of the STL at 1.24 g/cm³, with no supports, brim or infill saving; the doc 04 figure includes about 12 % for supports and a brim.

Total for the 7 bodies of this stage: 434 g of solid PLA, 486 g with 12 % for supports and a brim. The doc 04 budget for this stage is 627 g. The generated bodies are lighter than the budget; the doc 04 masses were estimates made before any body was built.

## Unexpected failures

None.

## Expected failures

Failures that the plan expects (the pad-limit checks: doc 04 prints these holes on purpose, "the real limit is unknown"). They do not stop a stage.

- P0-80-r2 `hole_limits[fitted]` (fail): L_thumb 13.01 mm above the 12 mm pad limit; R_thumb 14.15 mm above the 12 mm pad limit
- P0-95-r2 `hole_limits[fitted]` (fail): L_middle 10.67 mm above the 10 mm pad limit; L_thumb 14.96 mm above the 12 mm pad limit; R_thumb 16.28 mm above the 12 mm pad limit; L_pinky 10.58 mm above the 10 mm pad limit
- P1-80-r2 `hole_limits[fitted]` (fail): L_thumb 12.95 mm above the 12 mm pad limit; R_thumb 14.21 mm above the 12 mm pad limit
- P2-80-r2 `hole_limits[fitted]` (fail): L_thumb 13.39 mm above the 12 mm pad limit; R_thumb 14.75 mm above the 12 mm pad limit
- P4-80-r2 `hole_limits[fitted]` (fail): L_middle 10.28 mm above the 10 mm pad limit; L_thumb 13.42 mm above the 12 mm pad limit; R_thumb 16.00 mm above the 12 mm pad limit; L_pinky 10.38 mm above the 10 mm pad limit
- P0-88-r2 `hole_limits[fitted]` (fail): L_middle 10.04 mm above the 10 mm pad limit; L_thumb 14.06 mm above the 12 mm pad limit; R_thumb 15.29 mm above the 12 mm pad limit

### Round-hole verdict (doc 04, Gate 2)

The rule of Gate 2, applied to the holes of this stage: a ladder step fails this verdict if a fitted hole needs more than 10 mm (finger) or 12 mm (thumb).

- P0-80-r2: L_thumb needs 13.01 mm (limit 12 mm)
- P0-80-r2: R_thumb needs 14.15 mm (limit 12 mm)
- P0-95-r2: L_middle needs 10.67 mm (limit 10 mm)
- P0-95-r2: L_thumb needs 14.96 mm (limit 12 mm)
- P0-95-r2: R_thumb needs 16.28 mm (limit 12 mm)
- P0-95-r2: L_pinky needs 10.58 mm (limit 10 mm)
- P1-80-r2: L_thumb needs 12.95 mm (limit 12 mm)
- P1-80-r2: R_thumb needs 14.21 mm (limit 12 mm)
- P2-80-r2: L_thumb needs 13.39 mm (limit 12 mm)
- P2-80-r2: R_thumb needs 14.75 mm (limit 12 mm)
- P4-80-r2: L_middle needs 10.28 mm (limit 10 mm)
- P4-80-r2: L_thumb needs 13.42 mm (limit 12 mm)
- P4-80-r2: R_thumb needs 16.00 mm (limit 12 mm)
- P4-80-r2: L_pinky needs 10.38 mm (limit 10 mm)
- P0-88-r2: L_middle needs 10.04 mm (limit 10 mm)
- P0-88-r2: L_thumb needs 14.06 mm (limit 12 mm)
- P0-88-r2: R_thumb needs 15.29 mm (limit 12 mm)

## Warnings

Soft ergonomic checks outside their range. They are measurements for the owner to judge. A warning is never a failure.

- P0-65-r2: all 11 `ergo_*` checks warn: taped test body, not a hand layout. The measured numbers are in `addon_out/stage3-synthetic-fitted-constants/P0-65-r2/P0-65-r2.md`.
- P0-80-r2: all 11 `ergo_*` checks warn: taped test body, not a hand layout. The measured numbers are in `addon_out/stage3-synthetic-fitted-constants/P0-80-r2/P0-80-r2.md`.
- P0-95-r2: all 11 `ergo_*` checks warn: taped test body, not a hand layout. The measured numbers are in `addon_out/stage3-synthetic-fitted-constants/P0-95-r2/P0-95-r2.md`.
- P1-80-r2 `ergo_hand_span`: hand span out of range: left hand 48.9 mm. Measured: left 48.9 mm, right 50.2 mm (pinky to index, plan view); ok 50 to 60 mm; at the outer skin: left 52.3, right 51.9 mm
- P1-80-r2 `ergo_rest_space`: the bulb end is 4.2 mm too short: 5.8 mm past the L index hole edge; the tail end is 5.7 mm too short: 4.3 mm past the R pinky hole edge. Measured: land past the pinky holes, from the hole edge along the hand axis: bulb 5.8 mm (centre 8.8), tail 4.3 mm (centre 7.0); ok at least 10 mm
- P1-80-r2 `ergo_hole_lean_end`: L_index leans 37° toward the bulb end; R_pinky leans 29° toward the tail end. Measured: lean along the hand axis toward the nearer end (− = toward the middle): L_index +37°, L_middle +15°, L_ring -0°, L_pinky -14°, R_pinky +29°, R_ring +15°, R_middle +11°, R_index +5°; ok up to 20°
- P1-80-r2 `ergo_hole_lean_side`: R_pinky leans 12° away from the hand that covers it. Measured: lean across the hand axis toward the covering hand (left hand: the far side; right hand: the player; − = away from it): L_index -0°, L_middle +0°, L_ring +4°, L_pinky +17°, R_pinky -12°, R_ring -3°, R_middle +7°, R_index +22°; ok up to 45° toward it and up to 5° away
- P2-80-r2 `ergo_finger_pitch`: finger pitch out of range: L_ring to L_pinky 16.5 mm. Measured: left 17.1 / 17.6 / 16.5 mm, right 17.1 / 18.0 / 16.8 mm (from the end hole: left index to pinky, right pinky to index; straight 3D distance); ok 16.5 to 20.5 mm; at the outer skin: left 18.4 / 18.8 / 17.5, right 17.3 / 18.0 / 16.9 mm
- P2-80-r2 `ergo_hand_span`: hand span out of range: left hand 48.9 mm. Measured: left 48.9 mm, right 50.8 mm (pinky to index, plan view); ok 50 to 60 mm; at the outer skin: left 52.2, right 51.0 mm
- P2-80-r2 `ergo_rest_space`: the bulb end is 0.2 mm too short: 9.8 mm past the L index hole edge. Measured: land past the pinky holes, from the hole edge along the hand axis: bulb 9.8 mm (centre 13.0), tail 11.7 mm (centre 14.5); ok at least 10 mm
- P2-80-r2 `ergo_hole_lean_end`: L_index leans 29° toward the bulb end. Measured: lean along the hand axis toward the nearer end (− = toward the middle): L_index +29°, L_middle +11°, L_ring -6°, L_pinky -19°, R_pinky +12°, R_ring +8°, R_middle +8°, R_index +9°; ok up to 20°
- P2-80-r2 `ergo_hole_lean_side`: R_pinky leans 7° away from the hand that covers it. Measured: lean across the hand axis toward the covering hand (left hand: the far side; right hand: the player; − = away from it): L_index +2°, L_middle +1°, L_ring +1°, L_pinky +12°, R_pinky -7°, R_ring -3°, R_middle +5°, R_index +19°; ok up to 45° toward it and up to 5° away
- P4-80-r2 `ergo_finger_pitch`: finger pitch out of range: L_ring to L_pinky 16.2 mm. Measured: left 17.1 / 17.7 / 16.2 mm, right 17.1 / 18.0 / 16.8 mm (from the end hole: left index to pinky, right pinky to index; straight 3D distance); ok 16.5 to 20.5 mm; at the outer skin: left 17.7 / 18.2 / 17.1, right 17.4 / 18.3 / 17.5 mm
- P4-80-r2 `ergo_hole_lean_side`: R_pinky leans 10° away from the hand that covers it. Measured: lean across the hand axis toward the covering hand (left hand: the far side; right hand: the player; − = away from it): L_index -5°, L_middle -3°, L_ring +4°, L_pinky +20°, R_pinky -10°, R_ring -4°, R_middle +7°, R_index +23°; ok up to 45° toward it and up to 5° away
- P0-88-r2: all 11 `ergo_*` checks warn: taped test body, not a hand layout. The measured numbers are in `addon_out/stage3-synthetic-fitted-constants/P0-88-r2/P0-88-r2.md`.

## Per body

### P0-65-r2

*Round 2 of a printed body.*

- Result: **no unexpected failure**; 11 warnings (soft ergonomic checks, never failures): ergo_finger_pitch, ergo_hand_span, ergo_arch, ergo_hands_parallel, ergo_hand_offset, ergo_index_meet, ergo_subholes, ergo_rest_space, ergo_hole_lean_end, ergo_hole_lean_side, ergo_thumbs.
- Voicing hash `8533277752bf`. Window: Teardrop 9.65 × 6.96 mm, 46.5 mm², wall 4.0 mm. Windway: exit 1.20 × 6.96 mm, inlet height 3.00 mm, length 30 mm; W/h 8.04. Labium 20°, edge 0.4 mm, offset -0.2 mm.
- Build (in the hash): ellipse cut, 3 mm per side, shelf 0°; windway +8° against the body; cone neck, its outer flank along the pipe; pocket blend 12 mm.
- Volume: V0 65.00 cm³ (capped air). Measured on the STL: 66.005 cm³ against the model target 65.996 cm³ (+0.014 %). Cavity mesh 64.14 cm³ (1.80 cm³ of air in the holes, 0.00 cm³ of tube wall). Cavity spine length 73.3 mm. Plastic 40.8 cm³.
- Fitted constants: η_w 0.8585 (measured, match legacy), k_hole 1.1891, position factors of shape `P0` (match legacy). A4 error with the kept volume: -40.9 cents.

| Hole | Opens | Position factor ψ | Tube | Chimney | Fitted d (needed in the print) | **CAD d (cut)** | Round 1 print d | Change | d on the STL | Pad limit | Flags |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sub1 | B4 | 1.107 | 0.0 (kept) | 4.0 | 3.41 | **3.53** | 2.94 | +0.47 | 3.532 | 10 | ok |
| sub2 | C5 | 1.036 | 0.0 (kept) | 4.0 | 2.29 | **2.41** | 2.15 | +0.14 | 2.406 | 10 | ok |
| R_pinky | D5 | 0.878 | 0.0 (kept) | 4.0 | 4.53 | **4.64** | 3.64 | +0.88 | 4.644 | 10 | ok |
| R_ring | E5 | 0.941 | 0.0 (kept) | 4.0 | 5.07 | **5.18** | 4.22 | +0.84 | 5.184 | 10 | ok |
| R_middle | F5 | 0.980 | 0.0 (kept) | 4.0 | 3.43 | **3.55** | 3.03 | +0.40 | 3.552 | 10 | ok |
| R_index | G5 | 1.100 | 0.0 (kept) | 4.0 | 5.80 | **5.92** | 5.29 | +0.51 | 5.919 | 10 | ok |
| L_ring | A5 | 1.090 | 0.0 (kept) | 4.0 | 6.91 | **7.03** | 6.18 | +0.73 | 7.026 | 10 | ok |
| L_middle | B5 | 1.136 | 0.0 (kept) | 4.0 | 7.94 | **8.06** | 7.24 | +0.70 | 8.060 | 10 | ok |
| L_index | C6 | 1.209 | 0.0 (kept) | 4.0 | 5.15 | **5.27** | 5.05 | +0.10 | 5.265 | 10 | ok |
| L_thumb | D6 | 1.042 | 0.0 (kept) | 4.0 | 11.02 | **11.14** | 9.23 | +1.79 | 11.139 | 12 | ok |
| R_thumb | E6 | 1.171 | 0.0 (kept) | 4.0 | 11.98 | **12.10** | 10.88 | +1.11 | 12.101 | 12 | ok |
| L_pinky | F6 | 1.167 | 0.0 (kept) | 4.0 | 7.93 | **8.05** | 7.40 | +0.53 | 8.045 | 10 | ok |

All in mm. *Round 1 print d* is the k_hole 0.8 diameter of the first print at the same volume (– for a body that was never printed). *Change* is fitted minus round 1. *CAD d* is what the STL has: the fitted diameter minus the hole offset.

| Check | Result | Message |
| --- | --- | --- |
| `range_ratio` | pass | sum(G_i) / (eta_w G_w) = 9.27; single-chamber ceiling 10.0 |
| `cavity_mode_c2L` | info | kernel estimate from the length of the chamber, reported only: c/(2L) = 1.69 x F6 (rule: at least 1.3) (the kernel's own status: pass). c/(2L) is the lowest estimate; the verdict is `cavity_mode_computed` |
| `wh_ratio` | pass | W/h = 8.04 (band 7..10) |
| `hole_limits[fitted]` | pass | all holes inside floor and pad limits |
| `cavity_mode_computed` | pass | first cavity mode of the capped air mesh (P0-65-r2_air_capped.stl; holes and window closed): 3114 Hz = 2.23 × F6 on a 1.5 mm grid of 19557 cells (2 mm grid: 3100 Hz). Rule: pass at 1.3 × F6 or more, needs_fem from 1 to 1.3, fail below 1. This is a desk check with closed holes: the 1.3 margin is a guess, and the Stage 2 spectra remain the real test |
| `volume_cavity_mesh` | pass | cavity mesh (loft 63.989 + voicing pocket 0.149) = 64.1371 cm³ against the kernel's 64.1369 cm³: +0.0003 % (limit 0.5 %) |
| `volume_capped_air` | pass | capped air measured on the final mesh 66.0048 cm³ (+0.0138 %), air mesh 66.0030 cm³ (+0.0111 %), against the model target 65.9957 cm³ (V0 65.0000 cm³ in the print, volume factor 0.9854, holes drawn with the hole offset) (limit 0.5 %) |
| `booleans` | pass | 17 Booleans, all manifold, each volume change as expected (largest deviation 0.65 % of the expected change) |
| `topology` | pass | manifold True, shells 1, boundary edges 0, non-manifold edges 0, zero-length edges 0, degenerate triangles 0, self-intersections 0, genus 13 (expected 13: 12 holes, the window and the windway) |
| `voicing_hash` | pass | hash 8533277752bf; recomputed from the record: 8533277752bf |
| `voicing_dimensions` | pass | measured on the mesh: window 9.650 × 6.959 mm, 46.46 mm² (record 9.650 × 6.959, 46.47); windway exit 1.200 × 6.959 mm, inlet 3.000 × 6.959 mm; labium 20.00°, edge 0.400 mm, offset -0.200 mm; the window area is the free opening seen along the normal (widest there: 6.959 mm) |
| `voicing_orientation` | pass | windway exit faces the labium: True; broad end at the windway: True (widest point 3.48 mm from the exit, window 9.65 mm long); window opens outward: True |
| `voicing_keepouts` | pass | inside: 0 of 3000 sample points within 10 mm of the labium are plastic; free depth below the window 30.1 mm; no tube inside the keep-out; outside: 0 points of the surface inside the 45° flare from the window rim (the plastic above the outer face stands at most 11° steep seen from the rim, 5.6 mm high; allowed up to 45°) |
| `windway_floor_lip` | pass | plastic under the windway floor at the exit: 3.46 mm (at least 0.8 mm); windway roof 2.99 mm |
| `hole_sizes_phase4_gate` | pass | 12 holes measured on the mesh against the kernel: largest diameter error +0.0000 mm (R_thumb), largest chimney error -0.0007 mm (L_pinky); limit 0.05 mm |
| `hole_axes` | pass | largest angle between a hole axis and the cavity mesh normal: 0.89° (sub2); limit 2.0° |
| `hole_spacing` | pass | smallest edge gap 4.08 mm (sub2 to R_middle); at least 3.4 mm |
| `hole_layout` | pass | record of moves: largest move from the layout position 0.00 mm (sub1; up to 2 mm allowed); layout 'relative'; the hole positions are those of the round-1 layout; only the diameters changed (doc 04 D10); taped test body, not a hand layout |
| `hole_to_voicing` | pass | nearest hole edge to the window: R_thumb, 24.8 mm (at least 10 mm); no hole touches the voicing block or the labium ramp; the most plastic of the neck beside a rim: 0.00 mm (sub1; counted from 0.3 mm) |
| `wall_thickness` | pass | plain wall, cavity to outside along the normal: minimum 4.000 mm, median 4.000 mm (target 4.0 mm, 2322 rays). Thinnest plastic of the finished body away from the voicing and the tubes: 1.19 mm (it must be at least 0.4 mm, one extrusion line) |
| `pocket_blend` | pass | the pocket ceiling falls away behind the labium on a 12 mm radius until it meets the chamber wall: 125 of 125 directions around the labium half of the window meet it; reach 3.4 to 6.7 mm beyond the flat part. Back corners beside the windway exit: 9.0 mm, meets the wall; 9.0 mm, meets the wall |
| `ergo_finger_pitch` | WARN | taped test body, not a hand layout. Measured: left 14.6 / 14.2 / 27.6 mm, right 11.1 / 10.7 / 13.9 mm (from the end hole: left index to pinky, right pinky to index; straight 3D distance); ok 16.5 to 20.5 mm; at the outer skin: left 15.9 / 16.0 / 30.2, right 12.5 / 11.8 / 15.2 mm |
| `ergo_hand_span` | WARN | taped test body, not a hand layout. Measured: left 15.5 mm, right 25.3 mm (pinky to index, plan view); ok 50 to 60 mm; at the outer skin: left 17.2, right 27.6 mm |
| `ergo_arch` | WARN | taped test body, not a hand layout. Measured: left ring -12.6, left middle -15.6, right ring -4.2, right middle +5.9 mm off the pinky to index line, + toward the fingertips; ok +0.5 to +7 mm |
| `ergo_hands_parallel` | WARN | taped test body, not a hand layout. Measured: angle between the two hand lines +44.0° (+ = they open toward the tail); ok within ±10° |
| `ergo_hand_offset` | WARN | taped test body, not a hand layout. Measured: the right-hand line is 25.6 mm nearer the player than the left-hand line; ok 18 to 28 mm. Tilt against the body axis, reported only: left line +72.5°, right line +28.5° (+ = the tail end of the line is farther from the player) |
| `ergo_index_meet` | WARN | taped test body, not a hand layout. Measured: R index from L index: 23.7 mm across (toward the player), -6.8 mm along the hand axis (− = toward the bulb: the hands overlap); ok 18 to 28 mm across, -22 to +5 mm along |
| `ergo_subholes` | WARN | taped test body, not a hand layout. Measured: sub1 from L_index: 8.7 mm, -150° off the normal of the left-hand line (-7.3 mm forward, -4.3 mm toward the index); at the outer skin 9.3 mm; sub2 from R_middle: 7.1 mm, +38° off the normal of the right-hand line (+5.5 mm forward, +4.3 mm toward the index); at the outer skin 7.5 mm; ok 7 to 11 mm from the nearest finger hole, within 20° of the normal |
| `ergo_rest_space` | WARN | taped test body, not a hand layout. Measured: land past the pinky holes, from the hole edge along the hand axis: bulb 21.2 mm (centre 23.9), tail 9.4 mm (centre 11.7); ok at least 10 mm |
| `ergo_hole_lean_end` | WARN | taped test body, not a hand layout. Measured: lean along the hand axis toward the nearer end (− = toward the middle): L_index +10°, L_middle +3°, L_ring +29°, L_pinky -11°, R_pinky +27°, R_ring +5°, R_middle +10°, R_index -8°; ok up to 20° |
| `ergo_hole_lean_side` | WARN | taped test body, not a hand layout. Measured: lean across the hand axis toward the covering hand (left hand: the far side; right hand: the player; − = away from it): L_index +3°, L_middle +22°, L_ring +16°, L_pinky +16°, R_pinky +22°, R_ring +23°, R_middle +8°, R_index +14°; ok up to 45° toward it and up to 5° away |
| `ergo_thumbs` | WARN | taped test body, not a hand layout. Measured: along the hand axis, + toward the tail: R thumb +7.0 mm from R middle (ok -8 to +3), L thumb +2.7 mm from L index (ok +4 to +10) |

Files: stl: `addon_out/stage3-synthetic-fitted-constants/P0-65-r2/P0-65-r2.stl`, air_capped_stl: `addon_out/stage3-synthetic-fitted-constants/P0-65-r2/P0-65-r2_air_capped.stl`, air_fem_stl: `addon_out/stage3-synthetic-fitted-constants/P0-65-r2/P0-65-r2_air_fem.stl`, measurement_template: `addon_out/stage3-synthetic-fitted-constants/P0-65-r2/P0-65-r2_measurement.toml`, check_report: `addon_out/stage3-synthetic-fitted-constants/P0-65-r2/P0-65-r2.md`.

### P0-80-r2

*Round 2 of a printed body.*

- Result: **no unexpected failure**; expected by the notes: hole_limits[fitted] (fail); 11 warnings (soft ergonomic checks, never failures): ergo_finger_pitch, ergo_hand_span, ergo_arch, ergo_hands_parallel, ergo_hand_offset, ergo_index_meet, ergo_subholes, ergo_rest_space, ergo_hole_lean_end, ergo_hole_lean_side, ergo_thumbs.
- Voicing hash `312011ec9f0e`. Window: Teardrop 9.65 × 8.81 mm, 62.8 mm², wall 4.0 mm. Windway: exit 1.20 × 8.81 mm, inlet height 3.00 mm, length 30 mm; W/h 8.04. Labium 20°, edge 0.4 mm, offset -0.2 mm.
- Build (in the hash): ellipse cut, 3 mm per side, shelf 0°; windway +8° against the body; cone neck, its outer flank along the pipe; pocket blend 12 mm.
- Volume: V0 80.00 cm³ (capped air). Measured on the STL: 81.233 cm³ against the model target 81.218 cm³ (+0.018 %). Cavity mesh 78.67 cm³ (2.48 cm³ of air in the holes, 0.00 cm³ of tube wall). Cavity spine length 78.5 mm. Plastic 46.4 cm³.
- Fitted constants: η_w 0.8615 (measured, match legacy), k_hole 1.1891, position factors of shape `P0` (match legacy). A4 error with the kept volume: -37.8 cents.

| Hole | Opens | Position factor ψ | Tube | Chimney | Fitted d (needed in the print) | **CAD d (cut)** | Round 1 print d | Change | d on the STL | Pad limit | Flags |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sub1 | B4 | 1.107 | 0.0 (kept) | 4.0 | 3.90 | **4.02** | 3.34 | +0.56 | 4.017 | 10 | ok |
| sub2 | C5 | 1.036 | 0.0 (kept) | 4.0 | 2.61 | **2.73** | 2.43 | +0.18 | 2.727 | 10 | ok |
| R_pinky | D5 | 0.878 | 0.0 (kept) | 4.0 | 5.24 | **5.36** | 4.16 | +1.08 | 5.361 | 10 | ok |
| R_ring | E5 | 0.941 | 0.0 (kept) | 4.0 | 5.88 | **6.00** | 4.84 | +1.05 | 6.002 | 10 | ok |
| R_middle | F5 | 0.980 | 0.0 (kept) | 4.0 | 3.95 | **4.07** | 3.45 | +0.50 | 4.069 | 10 | ok |
| R_index | G5 | 1.100 | 0.0 (kept) | 4.0 | 6.76 | **6.88** | 6.10 | +0.66 | 6.878 | 10 | ok |
| L_ring | A5 | 1.090 | 0.0 (kept) | 4.0 | 8.08 | **8.20** | 7.14 | +0.94 | 8.200 | 10 | ok |
| L_middle | B5 | 1.136 | 0.0 (kept) | 4.0 | 9.32 | **9.44** | 8.40 | +0.92 | 9.439 | 10 | ok |
| L_index | C6 | 1.209 | 0.0 (kept) | 4.0 | 5.97 | **6.09** | 5.81 | +0.17 | 6.093 | 10 | ok |
| L_thumb | D6 | 1.042 | 0.0 (kept) | 4.0 | 13.01 | **13.13** | 10.76 | +2.25 | 13.129 | 12 | above the pad limit |
| R_thumb | E6 | 1.171 | 0.0 (kept) | 4.0 | 14.15 | **14.27** | 12.72 | +1.44 | 14.273 | 12 | above the pad limit |
| L_pinky | F6 | 1.167 | 0.0 (kept) | 4.0 | 9.27 | **9.39** | 8.57 | +0.71 | 9.393 | 10 | ok |

All in mm. *Round 1 print d* is the k_hole 0.8 diameter of the first print at the same volume (– for a body that was never printed). *Change* is fitted minus round 1. *CAD d* is what the STL has: the fitted diameter minus the hole offset.

| Check | Result | Message |
| --- | --- | --- |
| `range_ratio` | pass | sum(G_i) / (eta_w G_w) = 9.20; single-chamber ceiling 10.0 |
| `cavity_mode_c2L` | info | kernel estimate from the length of the chamber, reported only: c/(2L) = 1.57 x F6 (rule: at least 1.3) (the kernel's own status: pass). c/(2L) is the lowest estimate; the verdict is `cavity_mode_computed` |
| `wh_ratio` | pass | W/h = 8.04 (band 7..10) |
| `hole_limits[fitted]` | FAIL (expected) | L_thumb 13.01 mm above the 12 mm pad limit; R_thumb 14.15 mm above the 12 mm pad limit |
| `cavity_mode_computed` | pass | first cavity mode of the capped air mesh (P0-80-r2_air_capped.stl; holes and window closed): 2907 Hz = 2.08 × F6 on a 1.5 mm grid of 24088 cells (2 mm grid: 2905 Hz). Rule: pass at 1.3 × F6 or more, needs_fem from 1 to 1.3, fail below 1. This is a desk check with closed holes: the 1.3 margin is a guess, and the Stage 2 spectra remain the real test |
| `volume_cavity_mesh` | pass | cavity mesh (loft 78.512 + voicing pocket 0.161) = 78.6734 cm³ against the kernel's 78.6733 cm³: +0.0002 % (limit 0.5 %) |
| `volume_capped_air` | pass | capped air measured on the final mesh 81.2329 cm³ (+0.0183 %), air mesh 81.2303 cm³ (+0.0152 %), against the model target 81.2180 cm³ (V0 80.0000 cm³ in the print, volume factor 0.9854, holes drawn with the hole offset) (limit 0.5 %) |
| `booleans` | pass | 17 Booleans, all manifold, each volume change as expected (largest deviation 0.81 % of the expected change) |
| `topology` | pass | manifold True, shells 1, boundary edges 0, non-manifold edges 0, zero-length edges 0, degenerate triangles 0, self-intersections 0, genus 13 (expected 13: 12 holes, the window and the windway) |
| `voicing_hash` | pass | hash 312011ec9f0e; recomputed from the record: 312011ec9f0e |
| `voicing_dimensions` | pass | measured on the mesh: window 9.650 × 8.806 mm, 62.83 mm² (record 9.650 × 8.806, 62.84); windway exit 1.200 × 8.806 mm, inlet 3.000 × 8.806 mm; labium 20.00°, edge 0.400 mm, offset -0.200 mm; the window area is the free opening seen along the normal (widest there: 8.806 mm) |
| `voicing_orientation` | pass | windway exit faces the labium: True; broad end at the windway: True (widest point 4.40 mm from the exit, window 9.65 mm long); window opens outward: True |
| `voicing_keepouts` | pass | inside: 0 of 3000 sample points within 10 mm of the labium are plastic; free depth below the window 33.1 mm; no tube inside the keep-out; outside: 0 points of the surface inside the 45° flare from the window rim (the plastic above the outer face stands at most 11° steep seen from the rim, 5.6 mm high; allowed up to 45°) |
| `windway_floor_lip` | pass | plastic under the windway floor at the exit: 3.26 mm (at least 0.8 mm); windway roof 2.99 mm |
| `hole_sizes_phase4_gate` | pass | 12 holes measured on the mesh against the kernel: largest diameter error +0.0000 mm (R_pinky), largest chimney error -0.0007 mm (L_pinky); limit 0.05 mm |
| `hole_axes` | pass | largest angle between a hole axis and the cavity mesh normal: 0.89° (sub2); limit 2.0° |
| `hole_spacing` | pass | smallest edge gap 3.91 mm (sub1 to L_ring); at least 3.4 mm |
| `hole_layout` | pass | record of moves: largest move from the layout position 0.00 mm (sub1; up to 2 mm allowed); layout 'relative'; the hole positions are those of the round-1 layout; only the diameters changed (doc 04 D10); taped test body, not a hand layout |
| `hole_to_voicing` | pass | nearest hole edge to the window: R_thumb, 25.5 mm (at least 10 mm); no hole touches the voicing block or the labium ramp; the most plastic of the neck beside a rim: 0.00 mm (sub1; counted from 0.3 mm) |
| `wall_thickness` | pass | plain wall, cavity to outside along the normal: minimum 4.000 mm, median 4.000 mm (target 4.0 mm, 2323 rays). Thinnest plastic of the finished body away from the voicing and the tubes: 1.18 mm (it must be at least 0.4 mm, one extrusion line) |
| `pocket_blend` | pass | the pocket ceiling falls away behind the labium on a 12 mm radius until it meets the chamber wall: 125 of 125 directions around the labium half of the window meet it; reach 3.5 to 6.3 mm beyond the flat part. Back corners beside the windway exit: 8.8 mm, meets the wall; 8.8 mm, meets the wall |
| `ergo_finger_pitch` | WARN | taped test body, not a hand layout. Measured: left 15.6 / 15.2 / 29.6 mm, right 11.9 / 11.5 / 14.9 mm (from the end hole: left index to pinky, right pinky to index; straight 3D distance); ok 16.5 to 20.5 mm; at the outer skin: left 17.0 / 17.0 / 32.2, right 13.3 / 12.6 / 16.2 mm |
| `ergo_hand_span` | WARN | taped test body, not a hand layout. Measured: left 16.6 mm, right 27.1 mm (pinky to index, plan view); ok 50 to 60 mm; at the outer skin: left 18.3, right 29.3 mm |
| `ergo_arch` | WARN | taped test body, not a hand layout. Measured: left ring -13.5, left middle -16.6, right ring -4.5, right middle +6.3 mm off the pinky to index line, + toward the fingertips; ok +0.5 to +7 mm |
| `ergo_hands_parallel` | WARN | taped test body, not a hand layout. Measured: angle between the two hand lines +44.0° (+ = they open toward the tail); ok within ±10° |
| `ergo_hand_offset` | WARN | taped test body, not a hand layout. Measured: the right-hand line is 27.4 mm nearer the player than the left-hand line; ok 18 to 28 mm. Tilt against the body axis, reported only: left line +72.5°, right line +28.5° (+ = the tail end of the line is farther from the player) |
| `ergo_index_meet` | WARN | taped test body, not a hand layout. Measured: R index from L index: 25.4 mm across (toward the player), -7.2 mm along the hand axis (− = toward the bulb: the hands overlap); ok 18 to 28 mm across, -22 to +5 mm along |
| `ergo_subholes` | WARN | taped test body, not a hand layout. Measured: sub1 from L_index: 9.3 mm, -150° off the normal of the left-hand line (-7.8 mm forward, -4.6 mm toward the index); at the outer skin 9.9 mm; sub2 from R_middle: 7.6 mm, +38° off the normal of the right-hand line (+5.9 mm forward, +4.6 mm toward the index); at the outer skin 8.0 mm; ok 7 to 11 mm from the nearest finger hole, within 20° of the normal |
| `ergo_rest_space` | WARN | taped test body, not a hand layout. Measured: land past the pinky holes, from the hole edge along the hand axis: bulb 22.2 mm (centre 25.3), tail 9.6 mm (centre 12.3); ok at least 10 mm |
| `ergo_hole_lean_end` | WARN | taped test body, not a hand layout. Measured: lean along the hand axis toward the nearer end (− = toward the middle): L_index +10°, L_middle +3°, L_ring +29°, L_pinky -11°, R_pinky +27°, R_ring +5°, R_middle +10°, R_index -8°; ok up to 20° |
| `ergo_hole_lean_side` | WARN | taped test body, not a hand layout. Measured: lean across the hand axis toward the covering hand (left hand: the far side; right hand: the player; − = away from it): L_index +3°, L_middle +22°, L_ring +16°, L_pinky +16°, R_pinky +22°, R_ring +23°, R_middle +8°, R_index +14°; ok up to 45° toward it and up to 5° away |
| `ergo_thumbs` | WARN | taped test body, not a hand layout. Measured: along the hand axis, + toward the tail: R thumb +7.5 mm from R middle (ok -8 to +3), L thumb +2.9 mm from L index (ok +4 to +10) |

Files: stl: `addon_out/stage3-synthetic-fitted-constants/P0-80-r2/P0-80-r2.stl`, air_capped_stl: `addon_out/stage3-synthetic-fitted-constants/P0-80-r2/P0-80-r2_air_capped.stl`, air_fem_stl: `addon_out/stage3-synthetic-fitted-constants/P0-80-r2/P0-80-r2_air_fem.stl`, measurement_template: `addon_out/stage3-synthetic-fitted-constants/P0-80-r2/P0-80-r2_measurement.toml`, check_report: `addon_out/stage3-synthetic-fitted-constants/P0-80-r2/P0-80-r2.md`.

### P0-95-r2

*Round 2 of a printed body.*

- Result: **no unexpected failure**; expected by the notes: hole_limits[fitted] (fail); 11 warnings (soft ergonomic checks, never failures): ergo_finger_pitch, ergo_hand_span, ergo_arch, ergo_hands_parallel, ergo_hand_offset, ergo_index_meet, ergo_subholes, ergo_rest_space, ergo_hole_lean_end, ergo_hole_lean_side, ergo_thumbs.
- Voicing hash `237c069dec0d`. Window: Teardrop 9.65 × 11.10 mm, 81.2 mm², wall 4.0 mm. Windway: exit 1.20 × 11.10 mm, inlet height 3.00 mm, length 30 mm; W/h 8.04. Labium 20°, edge 0.4 mm, offset -0.2 mm.
- Build (in the hash): ellipse cut, 3 mm per side, shelf 0°; windway +8° against the body; cone neck, its outer flank along the pipe; pocket blend 12 mm.
- Volume: V0 95.00 cm³ (capped air). Measured on the STL: 96.462 cm³ against the model target 96.439 cm³ (+0.024 %). Cavity mesh 93.12 cm³ (3.24 cm³ of air in the holes, 0.00 cm³ of tube wall). Cavity spine length 83.1 mm. Plastic 52.1 cm³.
- Fitted constants: η_w 0.8604 (measured, match legacy), k_hole 1.1891, position factors of shape `P0` (match legacy). A4 error with the kept volume: -39.0 cents.

| Hole | Opens | Position factor ψ | Tube | Chimney | Fitted d (needed in the print) | **CAD d (cut)** | Round 1 print d | Change | d on the STL | Pad limit | Flags |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sub1 | B4 | 1.107 | 0.0 (kept) | 4.0 | 4.40 | **4.52** | 3.72 | +0.68 | 4.520 | 10 | ok |
| sub2 | C5 | 1.036 | 0.0 (kept) | 4.0 | 2.91 | **3.03** | 2.69 | +0.22 | 3.033 | 10 | ok |
| R_pinky | D5 | 0.878 | 0.0 (kept) | 4.0 | 5.94 | **6.06** | 4.66 | +1.28 | 6.057 | 10 | ok |
| R_ring | E5 | 0.941 | 0.0 (kept) | 4.0 | 6.68 | **6.80** | 5.42 | +1.26 | 6.798 | 10 | ok |
| R_middle | F5 | 0.980 | 0.0 (kept) | 4.0 | 4.45 | **4.57** | 3.85 | +0.60 | 4.566 | 10 | ok |
| R_index | G5 | 1.100 | 0.0 (kept) | 4.0 | 7.69 | **7.81** | 6.87 | +0.83 | 7.813 | 10 | ok |
| L_ring | A5 | 1.090 | 0.0 (kept) | 4.0 | 9.23 | **9.35** | 8.07 | +1.16 | 9.349 | 10 | ok |
| L_middle | B5 | 1.136 | 0.0 (kept) | 4.0 | 10.67 | **10.79** | 9.52 | +1.15 | 10.789 | 10 | above the pad limit |
| L_index | C6 | 1.209 | 0.0 (kept) | 4.0 | 6.78 | **6.90** | 6.53 | +0.25 | 6.895 | 10 | ok |
| L_thumb | D6 | 1.042 | 0.0 (kept) | 4.0 | 14.96 | **15.08** | 12.25 | +2.71 | 15.079 | 12 | above the pad limit |
| R_thumb | E6 | 1.171 | 0.0 (kept) | 4.0 | 16.28 | **16.40** | 14.51 | +1.76 | 16.397 | 12 | above the pad limit |
| L_pinky | F6 | 1.167 | 0.0 (kept) | 4.0 | 10.58 | **10.70** | 9.70 | +0.89 | 10.703 | 10 | above the pad limit |

All in mm. *Round 1 print d* is the k_hole 0.8 diameter of the first print at the same volume (– for a body that was never printed). *Change* is fitted minus round 1. *CAD d* is what the STL has: the fitted diameter minus the hole offset.

| Check | Result | Message |
| --- | --- | --- |
| `range_ratio` | pass | sum(G_i) / (eta_w G_w) = 9.18; single-chamber ceiling 10.0 |
| `cavity_mode_c2L` | info | kernel estimate from the length of the chamber, reported only: c/(2L) = 1.49 x F6 (rule: at least 1.3) (the kernel's own status: pass). c/(2L) is the lowest estimate; the verdict is `cavity_mode_computed` |
| `wh_ratio` | pass | W/h = 8.04 (band 7..10) |
| `hole_limits[fitted]` | FAIL (expected) | L_middle 10.67 mm above the 10 mm pad limit; L_thumb 14.96 mm above the 12 mm pad limit; R_thumb 16.28 mm above the 12 mm pad limit; L_pinky 10.58 mm above the 10 mm pad limit |
| `cavity_mode_computed` | pass | first cavity mode of the capped air mesh (P0-95-r2_air_capped.stl; holes and window closed): 2745 Hz = 1.97 × F6 on a 1.5 mm grid of 28553 cells (2 mm grid: 2744 Hz). Rule: pass at 1.3 × F6 or more, needs_fem from 1 to 1.3, fail below 1. This is a desk check with closed holes: the 1.3 margin is a guess, and the Stage 2 spectra remain the real test |
| `volume_cavity_mesh` | pass | cavity mesh (loft 92.935 + voicing pocket 0.184) = 93.1197 cm³ against the kernel's 93.1195 cm³: +0.0002 % (limit 0.5 %) |
| `volume_capped_air` | pass | capped air measured on the final mesh 96.4620 cm³ (+0.0241 %), air mesh 96.4581 cm³ (+0.0200 %), against the model target 96.4388 cm³ (V0 95.0000 cm³ in the print, volume factor 0.9854, holes drawn with the hole offset) (limit 0.5 %) |
| `booleans` | pass | 17 Booleans, all manifold, each volume change as expected (largest deviation 0.98 % of the expected change) |
| `topology` | pass | manifold True, shells 1, boundary edges 0, non-manifold edges 0, zero-length edges 0, degenerate triangles 0, self-intersections 0, genus 13 (expected 13: 12 holes, the window and the windway) |
| `voicing_hash` | pass | hash 237c069dec0d; recomputed from the record: 237c069dec0d |
| `voicing_dimensions` | pass | measured on the mesh: window 9.650 × 11.102 mm, 81.14 mm² (record 9.650 × 11.102, 81.15); windway exit 1.200 × 11.102 mm, inlet 3.000 × 11.102 mm; labium 20.00°, edge 0.400 mm, offset -0.200 mm; the window area is the free opening seen along the normal (widest there: 11.102 mm) |
| `voicing_orientation` | pass | windway exit faces the labium: True; broad end at the windway: True (widest point 4.60 mm from the exit, window 9.65 mm long); window opens outward: True |
| `voicing_keepouts` | pass | inside: 0 of 3000 sample points within 10 mm of the labium are plastic; free depth below the window 35.3 mm; no tube inside the keep-out; outside: 0 points of the surface inside the 45° flare from the window rim (the plastic above the outer face stands at most 11° steep seen from the rim, 5.6 mm high; allowed up to 45°) |
| `windway_floor_lip` | pass | plastic under the windway floor at the exit: 3.11 mm (at least 0.8 mm); windway roof 2.99 mm |
| `hole_sizes_phase4_gate` | pass | 12 holes measured on the mesh against the kernel: largest diameter error +0.0000 mm (R_index), largest chimney error -0.0007 mm (L_pinky); limit 0.05 mm |
| `hole_axes` | pass | largest angle between a hole axis and the cavity mesh normal: 0.89° (sub2); limit 2.0° |
| `hole_spacing` | pass | smallest edge gap 3.66 mm (sub1 to L_ring); at least 3.4 mm |
| `hole_layout` | pass | record of moves: largest move from the layout position 0.00 mm (sub1; up to 2 mm allowed); layout 'relative'; the hole positions are those of the round-1 layout; only the diameters changed (doc 04 D10); taped test body, not a hand layout |
| `hole_to_voicing` | pass | nearest hole edge to the window: R_thumb, 25.4 mm (at least 10 mm); no hole touches the voicing block or the labium ramp; the most plastic of the neck beside a rim: 0.00 mm (sub1; counted from 0.3 mm) |
| `wall_thickness` | pass | plain wall, cavity to outside along the normal: minimum 4.000 mm, median 4.000 mm (target 4.0 mm, 2323 rays). Thinnest plastic of the finished body away from the voicing and the tubes: 1.22 mm (it must be at least 0.4 mm, one extrusion line) |
| `pocket_blend` | pass | the pocket ceiling falls away behind the labium on a 12 mm radius until it meets the chamber wall: 125 of 125 directions around the labium half of the window meet it; reach 3.7 to 6.4 mm beyond the flat part. Back corners beside the windway exit: 8.9 mm, meets the wall; 8.9 mm, meets the wall |
| `ergo_finger_pitch` | WARN | taped test body, not a hand layout. Measured: left 16.5 / 16.1 / 31.3 mm, right 12.6 / 12.1 / 15.8 mm (from the end hole: left index to pinky, right pinky to index; straight 3D distance); ok 16.5 to 20.5 mm; at the outer skin: left 17.9 / 17.9 / 33.9, right 14.0 / 13.2 / 17.1 mm |
| `ergo_hand_span` | WARN | taped test body, not a hand layout. Measured: left 17.5 mm, right 28.7 mm (pinky to index, plan view); ok 50 to 60 mm; at the outer skin: left 19.2, right 30.9 mm |
| `ergo_arch` | WARN | taped test body, not a hand layout. Measured: left ring -14.3, left middle -17.6, right ring -4.7, right middle +6.6 mm off the pinky to index line, + toward the fingertips; ok +0.5 to +7 mm |
| `ergo_hands_parallel` | WARN | taped test body, not a hand layout. Measured: angle between the two hand lines +44.0° (+ = they open toward the tail); ok within ±10° |
| `ergo_hand_offset` | WARN | taped test body, not a hand layout. Measured: the right-hand line is 29.0 mm nearer the player than the left-hand line; ok 18 to 28 mm. Tilt against the body axis, reported only: left line +72.5°, right line +28.5° (+ = the tail end of the line is farther from the player) |
| `ergo_index_meet` | WARN | taped test body, not a hand layout. Measured: R index from L index: 26.9 mm across (toward the player), -7.7 mm along the hand axis (− = toward the bulb: the hands overlap); ok 18 to 28 mm across, -22 to +5 mm along |
| `ergo_subholes` | WARN | taped test body, not a hand layout. Measured: sub1 from L_index: 9.9 mm, -150° off the normal of the left-hand line (-8.3 mm forward, -4.8 mm toward the index); at the outer skin 10.5 mm; sub2 from R_middle: 8.0 mm, +38° off the normal of the right-hand line (+6.2 mm forward, +4.9 mm toward the index); at the outer skin 8.4 mm; ok 7 to 11 mm from the nearest finger hole, within 20° of the normal |
| `ergo_rest_space` | WARN | taped test body, not a hand layout. Measured: land past the pinky holes, from the hole edge along the hand axis: bulb 23.0 mm (centre 26.5), tail 9.7 mm (centre 12.7); ok at least 10 mm |
| `ergo_hole_lean_end` | WARN | taped test body, not a hand layout. Measured: lean along the hand axis toward the nearer end (− = toward the middle): L_index +10°, L_middle +3°, L_ring +29°, L_pinky -11°, R_pinky +27°, R_ring +5°, R_middle +10°, R_index -8°; ok up to 20° |
| `ergo_hole_lean_side` | WARN | taped test body, not a hand layout. Measured: lean across the hand axis toward the covering hand (left hand: the far side; right hand: the player; − = away from it): L_index +3°, L_middle +22°, L_ring +16°, L_pinky +16°, R_pinky +22°, R_ring +23°, R_middle +8°, R_index +14°; ok up to 45° toward it and up to 5° away |
| `ergo_thumbs` | WARN | taped test body, not a hand layout. Measured: along the hand axis, + toward the tail: R thumb +7.9 mm from R middle (ok -8 to +3), L thumb +3.1 mm from L index (ok +4 to +10) |

Files: stl: `addon_out/stage3-synthetic-fitted-constants/P0-95-r2/P0-95-r2.stl`, air_capped_stl: `addon_out/stage3-synthetic-fitted-constants/P0-95-r2/P0-95-r2_air_capped.stl`, air_fem_stl: `addon_out/stage3-synthetic-fitted-constants/P0-95-r2/P0-95-r2_air_fem.stl`, measurement_template: `addon_out/stage3-synthetic-fitted-constants/P0-95-r2/P0-95-r2_measurement.toml`, check_report: `addon_out/stage3-synthetic-fitted-constants/P0-95-r2/P0-95-r2.md`.

### P1-80-r2

*Round 2 of a printed body.*

- Result: **no unexpected failure**; expected by the notes: hole_limits[fitted] (fail); 4 warnings (soft ergonomic checks, never failures): ergo_hand_span, ergo_rest_space, ergo_hole_lean_end, ergo_hole_lean_side.
- Voicing hash `312011ec9f0e`. Window: Teardrop 9.65 × 8.81 mm, 62.8 mm², wall 4.0 mm. Windway: exit 1.20 × 8.81 mm, inlet height 3.00 mm, length 30 mm; W/h 8.04. Labium 20°, edge 0.4 mm, offset -0.2 mm.
- Build (in the hash): ellipse cut, 3 mm per side, shelf 0°; windway +8° against the body; cone neck, its outer flank along the pipe; pocket blend 12 mm.
- Volume: V0 80.00 cm³ (capped air). Measured on the STL: 81.237 cm³ against the model target 81.218 cm³ (+0.023 %). Cavity mesh 78.68 cm³ (2.47 cm³ of air in the holes, 0.00 cm³ of tube wall). Cavity spine length 110.3 mm. Plastic 51.3 cm³.
- Fitted constants: η_w 0.8615 (measured, match legacy), k_hole 1.1891, position factors of shape `P1` (match legacy). A4 error with the kept volume: -37.8 cents.

| Hole | Opens | Position factor ψ | Tube | Chimney | Fitted d (needed in the print) | **CAD d (cut)** | Round 1 print d | Change | d on the STL | Pad limit | Flags |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sub1 | B4 | 1.116 | 0.0 (kept) | 4.0 | 3.88 | **4.00** | 3.34 | +0.54 | 3.997 | 10 | ok |
| sub2 | C5 | 1.031 | 0.0 (kept) | 4.0 | 2.62 | **2.74** | 2.43 | +0.19 | 2.736 | 10 | ok |
| R_pinky | D5 | 0.876 | 0.0 (kept) | 4.0 | 5.25 | **5.37** | 4.16 | +1.09 | 5.371 | 10 | ok |
| R_ring | E5 | 0.946 | 0.0 (kept) | 4.0 | 5.86 | **5.98** | 4.84 | +1.03 | 5.981 | 10 | ok |
| R_middle | F5 | 0.984 | 0.0 (kept) | 4.0 | 3.94 | **4.06** | 3.45 | +0.49 | 4.057 | 10 | ok |
| R_index | G5 | 1.087 | 0.0 (kept) | 4.0 | 6.82 | **6.94** | 6.10 | +0.72 | 6.937 | 10 | ok |
| L_ring | A5 | 1.090 | 0.0 (kept) | 4.0 | 8.08 | **8.20** | 7.14 | +0.94 | 8.199 | 10 | ok |
| L_middle | B5 | 1.138 | 0.0 (kept) | 4.0 | 9.31 | **9.43** | 8.40 | +0.91 | 9.426 | 10 | ok |
| L_index | C6 | 1.197 | 0.0 (kept) | 4.0 | 6.02 | **6.13** | 5.81 | +0.21 | 6.135 | 10 | ok |
| L_thumb | D6 | 1.049 | 0.0 (kept) | 4.0 | 12.95 | **13.06** | 10.76 | +2.19 | 13.065 | 12 | above the pad limit |
| R_thumb | E6 | 1.165 | 0.0 (kept) | 4.0 | 14.21 | **14.33** | 12.72 | +1.49 | 14.331 | 12 | above the pad limit |
| L_pinky | F6 | 1.193 | 0.0 (kept) | 4.0 | 9.12 | **9.24** | 8.57 | +0.56 | 9.241 | 10 | ok |

All in mm. *Round 1 print d* is the k_hole 0.8 diameter of the first print at the same volume (– for a body that was never printed). *Change* is fitted minus round 1. *CAD d* is what the STL has: the fitted diameter minus the hole offset.

| Check | Result | Message |
| --- | --- | --- |
| `range_ratio` | pass | sum(G_i) / (eta_w G_w) = 9.20; single-chamber ceiling 10.0 |
| `cavity_mode_c2L` | info | kernel estimate from the length of the chamber, reported only: c/(2L) = 1.13 x F6: below 1.3, so a FEM check of the top fingerings is required (the kernel's own status: needs_fem). c/(2L) is the lowest estimate; the verdict is `cavity_mode_computed` |
| `wh_ratio` | pass | W/h = 8.04 (band 7..10) |
| `hole_limits[fitted]` | FAIL (expected) | L_thumb 12.95 mm above the 12 mm pad limit; R_thumb 14.21 mm above the 12 mm pad limit |
| `cavity_mode_computed` | pass | first cavity mode of the capped air mesh (P1-80-r2_air_capped.stl; holes and window closed): 2272 Hz = 1.63 × F6 on a 1.5 mm grid of 24080 cells (2 mm grid: 2260 Hz). Rule: pass at 1.3 × F6 or more, needs_fem from 1 to 1.3, fail below 1. This is a desk check with closed holes: the 1.3 margin is a guess, and the Stage 2 spectra remain the real test |
| `volume_cavity_mesh` | pass | cavity mesh (loft 78.485 + voicing pocket 0.195) = 78.6804 cm³ against the kernel's 78.6801 cm³: +0.0003 % (limit 0.5 %) |
| `volume_capped_air` | pass | capped air measured on the final mesh 81.2368 cm³ (+0.0231 %), air mesh 81.2352 cm³ (+0.0211 %), against the model target 81.2180 cm³ (V0 80.0000 cm³ in the print, volume factor 0.9854, holes drawn with the hole offset) (limit 0.5 %) |
| `booleans` | pass | 17 Booleans, all manifold, each volume change as expected (largest deviation 4.86 % of the expected change) |
| `topology` | pass | manifold True, shells 1, boundary edges 0, non-manifold edges 0, zero-length edges 0, degenerate triangles 0, self-intersections 0, genus 13 (expected 13: 12 holes, the window and the windway) |
| `voicing_hash` | pass | hash 312011ec9f0e; recomputed from the record: 312011ec9f0e |
| `voicing_dimensions` | pass | measured on the mesh: window 9.650 × 8.806 mm, 62.83 mm² (record 9.650 × 8.806, 62.84); windway exit 1.200 × 8.806 mm, inlet 3.000 × 8.806 mm; labium 20.00°, edge 0.400 mm, offset -0.200 mm; the window area is the free opening seen along the normal (widest there: 8.806 mm) |
| `voicing_orientation` | pass | windway exit faces the labium: True; broad end at the windway: True (widest point 4.40 mm from the exit, window 9.65 mm long); window opens outward: True |
| `voicing_keepouts` | pass | inside: 0 of 3000 sample points within 10 mm of the labium are plastic; free depth below the window 31.8 mm; no tube inside the keep-out; outside: 0 points of the surface inside the 45° flare from the window rim (the plastic above the outer face stands at most 11° steep seen from the rim, 5.6 mm high; allowed up to 45°) |
| `windway_floor_lip` | pass | plastic under the windway floor at the exit: 3.57 mm (at least 0.8 mm); windway roof 2.99 mm |
| `hole_sizes_phase4_gate` | pass | 12 holes measured on the mesh against the kernel: largest diameter error -0.0000 mm (R_index), largest chimney error -0.0007 mm (R_pinky); limit 0.05 mm |
| `hole_axes` | pass | largest angle between a hole axis and the cavity mesh normal: 1.07° (sub1); limit 2.0° |
| `hole_spacing` | pass | smallest edge gap 4.10 mm (sub2 to R_middle); at least 3.4 mm |
| `hole_layout` | pass | record of moves: largest move from the layout position 0.00 mm (sub1; up to 2 mm allowed); layout 'template'; sub1 slides 11.00 mm from L_middle; sub2 slides 7.50 mm from R_middle; R_index: the sideways offset was limited from -12.1 to -10.2 mm (35 % of the half section there); L_pinky: the sideways offset was limited from +11.4 to +10.7 mm (35 % of the half section there); the hole positions are those of the round-1 layout; only the diameters changed (doc 04 D10); the finger pitch is never compressed: a deck that is too short shows in the ergo_* checks |
| `hole_to_voicing` | pass | nearest hole edge to the window: L_thumb, 19.4 mm (at least 10 mm); no hole touches the voicing block or the labium ramp; the most plastic of the neck beside a rim: 0.00 mm (sub1; counted from 0.3 mm) |
| `wall_thickness` | pass | plain wall, cavity to outside along the normal: minimum 4.000 mm, median 4.000 mm (target 4.0 mm, 2322 rays). Thinnest plastic of the finished body away from the voicing and the tubes: 1.18 mm (it must be at least 0.4 mm, one extrusion line) |
| `pocket_blend` | pass | the pocket ceiling falls away behind the labium on a 12 mm radius until it meets the chamber wall: 125 of 125 directions around the labium half of the window meet it; reach 3.8 to 7.0 mm beyond the flat part. Back corners beside the windway exit: 9.6 mm, meets the wall; 9.1 mm, meets the wall |
| `ergo_finger_pitch` | pass | left 17.2 / 17.6 / 16.9 mm, right 17.2 / 18.0 / 17.3 mm (from the end hole: left index to pinky, right pinky to index; straight 3D distance); ok 16.5 to 20.5 mm; at the outer skin: left 18.7 / 18.7 / 18.0, right 18.0 / 18.3 / 18.0 mm |
| `ergo_hand_span` | WARN | hand span out of range: left hand 48.9 mm. Measured: left 48.9 mm, right 50.2 mm (pinky to index, plan view); ok 50 to 60 mm; at the outer skin: left 52.3, right 51.9 mm |
| `ergo_arch` | pass | left ring +3.2, left middle +4.0, right ring +3.7, right middle +4.3 mm off the pinky to index line, + toward the fingertips; ok +0.5 to +7 mm |
| `ergo_hands_parallel` | pass | angle between the two hand lines +2.1° (+ = they open toward the tail); ok within ±10° |
| `ergo_hand_offset` | pass | the right-hand line is 21.2 mm nearer the player than the left-hand line; ok 18 to 28 mm. Tilt against the body axis, reported only: left line +16.1°, right line +14.0° (+ = the tail end of the line is farther from the player) |
| `ergo_index_meet` | pass | R index from L index: 21.2 mm across (toward the player), -0.4 mm along the hand axis (− = toward the bulb: the hands overlap); ok 18 to 28 mm across, -22 to +5 mm along |
| `ergo_subholes` | pass | sub1 from L_middle: 11.0 mm, +0° off the normal of the left-hand line (+10.8 mm forward, +0.0 mm toward the index); at the outer skin 12.4 mm; sub2 from R_middle: 7.5 mm, +0° off the normal of the right-hand line (+7.5 mm forward, +0.0 mm toward the index); at the outer skin 8.6 mm; ok 7 to 11 mm from the nearest finger hole, within 20° of the normal |
| `ergo_rest_space` | WARN | the bulb end is 4.2 mm too short: 5.8 mm past the L index hole edge; the tail end is 5.7 mm too short: 4.3 mm past the R pinky hole edge. Measured: land past the pinky holes, from the hole edge along the hand axis: bulb 5.8 mm (centre 8.8), tail 4.3 mm (centre 7.0); ok at least 10 mm |
| `ergo_hole_lean_end` | WARN | L_index leans 37° toward the bulb end; R_pinky leans 29° toward the tail end. Measured: lean along the hand axis toward the nearer end (− = toward the middle): L_index +37°, L_middle +15°, L_ring -0°, L_pinky -14°, R_pinky +29°, R_ring +15°, R_middle +11°, R_index +5°; ok up to 20° |
| `ergo_hole_lean_side` | WARN | R_pinky leans 12° away from the hand that covers it. Measured: lean across the hand axis toward the covering hand (left hand: the far side; right hand: the player; − = away from it): L_index -0°, L_middle +0°, L_ring +4°, L_pinky +17°, R_pinky -12°, R_ring -3°, R_middle +7°, R_index +22°; ok up to 45° toward it and up to 5° away |
| `ergo_thumbs` | pass | along the hand axis, + toward the tail: R thumb -7.2 mm from R middle (ok -8 to +3), L thumb +8.6 mm from L index (ok +4 to +10) |

Files: stl: `addon_out/stage3-synthetic-fitted-constants/P1-80-r2/P1-80-r2.stl`, air_capped_stl: `addon_out/stage3-synthetic-fitted-constants/P1-80-r2/P1-80-r2_air_capped.stl`, air_fem_stl: `addon_out/stage3-synthetic-fitted-constants/P1-80-r2/P1-80-r2_air_fem.stl`, measurement_template: `addon_out/stage3-synthetic-fitted-constants/P1-80-r2/P1-80-r2_measurement.toml`, check_report: `addon_out/stage3-synthetic-fitted-constants/P1-80-r2/P1-80-r2.md`.

### P2-80-r2

*Round 2 of a printed body.*

- Result: **no unexpected failure**; expected by the notes: hole_limits[fitted] (fail); 5 warnings (soft ergonomic checks, never failures): ergo_finger_pitch, ergo_hand_span, ergo_rest_space, ergo_hole_lean_end, ergo_hole_lean_side.
- Voicing hash `312011ec9f0e`. Window: Teardrop 9.65 × 8.81 mm, 62.8 mm², wall 4.0 mm. Windway: exit 1.20 × 8.81 mm, inlet height 3.00 mm, length 30 mm; W/h 8.04. Labium 20°, edge 0.4 mm, offset -0.2 mm.
- Build (in the hash): ellipse cut, 3 mm per side, shelf 0°; windway +8° against the body; cone neck, its outer flank along the pipe; pocket blend 12 mm.
- Volume: V0 80.00 cm³ (capped air). Measured on the STL: 81.232 cm³ against the model target 81.218 cm³ (+0.018 %). Cavity mesh 78.48 cm³ (2.67 cm³ of air in the holes, 0.00 cm³ of tube wall). Cavity spine length 125.1 mm. Plastic 54.4 cm³.
- Fitted constants: η_w 0.8615 (measured, match legacy), k_hole 1.1891, position factors of shape `P2` (match legacy). A4 error with the kept volume: -37.8 cents.

| Hole | Opens | Position factor ψ | Tube | Chimney | Fitted d (needed in the print) | **CAD d (cut)** | Round 1 print d | Change | d on the STL | Pad limit | Flags |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sub1 | B4 | 1.046 | 0.0 (kept) | 4.0 | 4.05 | **4.17** | 3.34 | +0.71 | 4.171 | 10 | ok |
| sub2 | C5 | 0.982 | 0.0 (kept) | 4.0 | 2.70 | **2.82** | 2.43 | +0.27 | 2.817 | 10 | ok |
| R_pinky | D5 | 0.828 | 0.0 (kept) | 4.0 | 5.47 | **5.59** | 4.16 | +1.31 | 5.587 | 10 | ok |
| R_ring | E5 | 0.910 | 0.0 (kept) | 4.0 | 6.03 | **6.15** | 4.84 | +1.20 | 6.150 | 10 | ok |
| R_middle | F5 | 0.921 | 0.0 (kept) | 4.0 | 4.12 | **4.24** | 3.45 | +0.67 | 4.241 | 10 | ok |
| R_index | G5 | 1.033 | 0.0 (kept) | 4.0 | 7.08 | **7.20** | 6.10 | +0.98 | 7.198 | 10 | ok |
| L_ring | A5 | 1.047 | 0.0 (kept) | 4.0 | 8.33 | **8.45** | 7.14 | +1.19 | 8.447 | 10 | ok |
| L_middle | B5 | 1.082 | 0.0 (kept) | 4.0 | 9.68 | **9.80** | 8.40 | +1.28 | 9.796 | 10 | ok |
| L_index | C6 | 1.108 | 0.0 (kept) | 4.0 | 6.36 | **6.48** | 5.81 | +0.55 | 6.477 | 10 | ok |
| L_thumb | D6 | 1.004 | 0.0 (kept) | 4.0 | 13.39 | **13.51** | 10.76 | +2.63 | 13.509 | 12 | above the pad limit |
| R_thumb | E6 | 1.109 | 0.0 (kept) | 4.0 | 14.75 | **14.87** | 12.72 | +2.04 | 14.873 | 12 | above the pad limit |
| L_pinky | F6 | 1.111 | 0.0 (kept) | 4.0 | 9.61 | **9.73** | 8.57 | +1.05 | 9.729 | 10 | ok |

All in mm. *Round 1 print d* is the k_hole 0.8 diameter of the first print at the same volume (– for a body that was never printed). *Change* is fitted minus round 1. *CAD d* is what the STL has: the fitted diameter minus the hole offset.

| Check | Result | Message |
| --- | --- | --- |
| `range_ratio` | pass | sum(G_i) / (eta_w G_w) = 9.18; single-chamber ceiling 10.0 |
| `cavity_mode_c2L` | info | kernel estimate from the length of the chamber, reported only: c/(2L) = 0.99 x F6: the first cavity mode lies below the top note (the kernel's own status: fail). c/(2L) is the lowest estimate; the verdict is `cavity_mode_computed` |
| `wh_ratio` | pass | W/h = 8.04 (band 7..10) |
| `hole_limits[fitted]` | FAIL (expected) | L_thumb 13.39 mm above the 12 mm pad limit; R_thumb 14.75 mm above the 12 mm pad limit |
| `cavity_mode_computed` | pass | first cavity mode of the capped air mesh (P2-80-r2_air_capped.stl; holes and window closed): 1956 Hz = 1.40 × F6 on a 1.5 mm grid of 24104 cells (2 mm grid: 1947 Hz). Rule: pass at 1.3 × F6 or more, needs_fem from 1 to 1.3, fail below 1. This is a desk check with closed holes: the 1.3 margin is a guess, and the Stage 2 spectra remain the real test |
| `volume_cavity_mesh` | pass | cavity mesh (loft 78.237 + voicing pocket 0.242) = 78.4795 cm³ against the kernel's 78.4790 cm³: +0.0006 % (limit 0.5 %) |
| `volume_capped_air` | pass | capped air measured on the final mesh 81.2321 cm³ (+0.0177 %), air mesh 81.2296 cm³ (+0.0146 %), against the model target 81.2177 cm³ (V0 80.0000 cm³ in the print, volume factor 0.9854, holes drawn with the hole offset) (limit 0.5 %) |
| `booleans` | pass | 17 Booleans, all manifold, each volume change as expected (largest deviation 0.65 % of the expected change) |
| `topology` | pass | manifold True, shells 1, boundary edges 0, non-manifold edges 0, zero-length edges 0, degenerate triangles 0, self-intersections 0, genus 13 (expected 13: 12 holes, the window and the windway) |
| `voicing_hash` | pass | hash 312011ec9f0e; recomputed from the record: 312011ec9f0e |
| `voicing_dimensions` | pass | measured on the mesh: window 9.650 × 8.806 mm, 62.83 mm² (record 9.650 × 8.806, 62.84); windway exit 1.200 × 8.806 mm, inlet 3.000 × 8.806 mm; labium 20.00°, edge 0.400 mm, offset -0.200 mm; the window area is the free opening seen along the normal (widest there: 8.806 mm) |
| `voicing_orientation` | pass | windway exit faces the labium: True; broad end at the windway: True (widest point 4.40 mm from the exit, window 9.65 mm long); window opens outward: True |
| `voicing_keepouts` | pass | inside: 0 of 3000 sample points within 10 mm of the labium are plastic; free depth below the window 31.0 mm; no tube inside the keep-out; outside: 0 points of the surface inside the 45° flare from the window rim (the plastic above the outer face stands at most 11° steep seen from the rim, 5.6 mm high; allowed up to 45°) |
| `windway_floor_lip` | pass | plastic under the windway floor at the exit: 3.83 mm (at least 0.8 mm); windway roof 2.99 mm |
| `hole_sizes_phase4_gate` | pass | 12 holes measured on the mesh against the kernel: largest diameter error +0.0000 mm (sub2), largest chimney error -0.0007 mm (L_ring); limit 0.05 mm |
| `hole_axes` | pass | largest angle between a hole axis and the cavity mesh normal: 1.10° (R_index); limit 2.0° |
| `hole_spacing` | pass | smallest edge gap 3.97 mm (sub2 to R_middle); at least 3.4 mm |
| `hole_layout` | pass | record of moves: largest move from the layout position 0.00 mm (sub1; up to 2 mm allowed); layout 'template'; sub1 slides 11.00 mm from L_middle; sub2 slides 7.50 mm from R_middle; R_index: the sideways offset was limited from -12.1 to -8.7 mm (35 % of the half section there); L_pinky: the sideways offset was limited from +11.4 to +9.5 mm (35 % of the half section there); the hole positions are those of the round-1 layout; only the diameters changed (doc 04 D10); the finger pitch is never compressed: a deck that is too short shows in the ergo_* checks |
| `hole_to_voicing` | pass | nearest hole edge to the window: L_thumb, 14.4 mm (at least 10 mm); no hole touches the voicing block or the labium ramp; the most plastic of the neck beside a rim: 0.00 mm (L_pinky; counted from 0.3 mm) |
| `wall_thickness` | pass | plain wall, cavity to outside along the normal: minimum 4.000 mm, median 4.000 mm (target 4.0 mm, 2323 rays). Thinnest plastic of the finished body away from the voicing and the tubes: 1.18 mm (it must be at least 0.4 mm, one extrusion line) |
| `pocket_blend` | pass | the pocket ceiling falls away behind the labium on a 12 mm radius until it meets the chamber wall: 125 of 125 directions around the labium half of the window meet it; reach 3.9 to 8.0 mm beyond the flat part. Back corners beside the windway exit: 10.7 mm, meets the wall; 10.8 mm, meets the wall |
| `ergo_finger_pitch` | WARN | finger pitch out of range: L_ring to L_pinky 16.5 mm. Measured: left 17.1 / 17.6 / 16.5 mm, right 17.1 / 18.0 / 16.8 mm (from the end hole: left index to pinky, right pinky to index; straight 3D distance); ok 16.5 to 20.5 mm; at the outer skin: left 18.4 / 18.8 / 17.5, right 17.3 / 18.0 / 16.9 mm |
| `ergo_hand_span` | WARN | hand span out of range: left hand 48.9 mm. Measured: left 48.9 mm, right 50.8 mm (pinky to index, plan view); ok 50 to 60 mm; at the outer skin: left 52.2, right 51.0 mm |
| `ergo_arch` | pass | left ring +2.9, left middle +3.4, right ring +3.3, right middle +3.4 mm off the pinky to index line, + toward the fingertips; ok +0.5 to +7 mm |
| `ergo_hands_parallel` | pass | angle between the two hand lines +2.6° (+ = they open toward the tail); ok within ±10° |
| `ergo_hand_offset` | pass | the right-hand line is 18.7 mm nearer the player than the left-hand line; ok 18 to 28 mm. Tilt against the body axis, reported only: left line +14.9°, right line +12.3° (+ = the tail end of the line is farther from the player) |
| `ergo_index_meet` | pass | R index from L index: 18.7 mm across (toward the player), +0.7 mm along the hand axis (− = toward the bulb: the hands overlap); ok 18 to 28 mm across, -22 to +5 mm along |
| `ergo_subholes` | pass | sub1 from L_middle: 11.0 mm, +0° off the normal of the left-hand line (+10.9 mm forward, +0.0 mm toward the index); at the outer skin 12.1 mm; sub2 from R_middle: 7.5 mm, +0° off the normal of the right-hand line (+7.5 mm forward, +0.0 mm toward the index); at the outer skin 8.5 mm; ok 7 to 11 mm from the nearest finger hole, within 20° of the normal |
| `ergo_rest_space` | WARN | the bulb end is 0.2 mm too short: 9.8 mm past the L index hole edge. Measured: land past the pinky holes, from the hole edge along the hand axis: bulb 9.8 mm (centre 13.0), tail 11.7 mm (centre 14.5); ok at least 10 mm |
| `ergo_hole_lean_end` | WARN | L_index leans 29° toward the bulb end. Measured: lean along the hand axis toward the nearer end (− = toward the middle): L_index +29°, L_middle +11°, L_ring -6°, L_pinky -19°, R_pinky +12°, R_ring +8°, R_middle +8°, R_index +9°; ok up to 20° |
| `ergo_hole_lean_side` | WARN | R_pinky leans 7° away from the hand that covers it. Measured: lean across the hand axis toward the covering hand (left hand: the far side; right hand: the player; − = away from it): L_index +2°, L_middle +1°, L_ring +1°, L_pinky +12°, R_pinky -7°, R_ring -3°, R_middle +5°, R_index +19°; ok up to 45° toward it and up to 5° away |
| `ergo_thumbs` | pass | along the hand axis, + toward the tail: R thumb -7.4 mm from R middle (ok -8 to +3), L thumb +9.0 mm from L index (ok +4 to +10) |

Files: stl: `addon_out/stage3-synthetic-fitted-constants/P2-80-r2/P2-80-r2.stl`, air_capped_stl: `addon_out/stage3-synthetic-fitted-constants/P2-80-r2/P2-80-r2_air_capped.stl`, air_fem_stl: `addon_out/stage3-synthetic-fitted-constants/P2-80-r2/P2-80-r2_air_fem.stl`, measurement_template: `addon_out/stage3-synthetic-fitted-constants/P2-80-r2/P2-80-r2_measurement.toml`, check_report: `addon_out/stage3-synthetic-fitted-constants/P2-80-r2/P2-80-r2.md`.

### P4-80-r2

*Round 2 of a printed body.*

- Result: **no unexpected failure**; expected by the notes: hole_limits[fitted] (fail); 2 warnings (soft ergonomic checks, never failures): ergo_finger_pitch, ergo_hole_lean_side.
- Voicing hash `312011ec9f0e`. Window: Teardrop 9.65 × 8.81 mm, 62.8 mm², wall 4.0 mm. Windway: exit 1.20 × 8.81 mm, inlet height 3.00 mm, length 30 mm; W/h 8.04. Labium 20°, edge 0.4 mm, offset -0.2 mm.
- Build (in the hash): ellipse cut, 3 mm per side, shelf 0°; windway +8° against the body; cone neck, its outer flank along the pipe; pocket blend 12 mm.
- Volume: V0 80.00 cm³ (capped air). Measured on the STL: 81.241 cm³ against the model target 81.216 cm³ (+0.031 %). Cavity mesh 78.26 cm³ (2.88 cm³ of air in the holes, 0.00 cm³ of tube wall). Cavity spine length 132.1 mm. Plastic 54.8 cm³.
- Fitted constants: η_w 0.8615 (measured, match legacy), k_hole 1.1891, position factors of shape `P4` (match unfitted) (not used: every factor is 1). A4 error with the kept volume: -37.8 cents. **Note:** shape 'P4' has no fitted position factors: psi = 1 for every hole.

| Hole | Opens | Position factor ψ | Tube | Chimney | Fitted d (needed in the print) | **CAD d (cut)** | Round 1 print d | Change | d on the STL | Pad limit | Flags |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sub1 | B4 | 1.000 | 0.0 (kept) | 4.0 | 4.18 | **4.30** | 3.34 | +0.84 | 4.299 | 10 | ok |
| sub2 | C5 | 1.000 | 0.0 (kept) | 4.0 | 2.67 | **2.79** | 2.43 | +0.24 | 2.787 | 10 | ok |
| R_pinky | D5 | 1.000 | 0.0 (kept) | 4.0 | 4.78 | **4.90** | 4.16 | +0.62 | 4.899 | 10 | ok |
| R_ring | E5 | 1.000 | 0.0 (kept) | 4.0 | 5.63 | **5.75** | 4.84 | +0.80 | 5.751 | 10 | ok |
| R_middle | F5 | 1.000 | 0.0 (kept) | 4.0 | 3.90 | **4.02** | 3.45 | +0.44 | 4.016 | 10 | ok |
| R_index | G5 | 1.000 | 0.0 (kept) | 4.0 | 7.26 | **7.37** | 6.10 | +1.16 | 7.375 | 10 | ok |
| L_ring | A5 | 1.000 | 0.0 (kept) | 4.0 | 8.63 | **8.75** | 7.14 | +1.48 | 8.746 | 10 | ok |
| L_middle | B5 | 1.000 | 0.0 (kept) | 4.0 | 10.28 | **10.40** | 8.40 | +1.89 | 10.403 | 10 | above the pad limit |
| L_index | C6 | 1.000 | 0.0 (kept) | 4.0 | 6.85 | **6.97** | 5.81 | +1.05 | 6.971 | 10 | ok |
| L_thumb | D6 | 1.000 | 0.0 (kept) | 4.0 | 13.42 | **13.54** | 10.76 | +2.66 | 13.541 | 12 | above the pad limit |
| R_thumb | E6 | 1.000 | 0.0 (kept) | 4.0 | 16.00 | **16.11** | 12.72 | +3.28 | 16.114 | 12 | above the pad limit |
| L_pinky | F6 | 1.000 | 0.0 (kept) | 4.0 | 10.38 | **10.50** | 8.57 | +1.82 | 10.503 | 10 | above the pad limit |

All in mm. *Round 1 print d* is the k_hole 0.8 diameter of the first print at the same volume (– for a body that was never printed). *Change* is fitted minus round 1. *CAD d* is what the STL has: the fitted diameter minus the hole offset.

| Check | Result | Message |
| --- | --- | --- |
| `range_ratio` | pass | sum(G_i) / (eta_w G_w) = 9.15; single-chamber ceiling 10.0 |
| `cavity_mode_c2L` | info | kernel estimate from the length of the chamber, reported only: c/(2L) = 0.94 x F6: the first cavity mode lies below the top note (the kernel's own status: fail). c/(2L) is the lowest estimate; the verdict is `cavity_mode_computed` |
| `wh_ratio` | pass | W/h = 8.04 (band 7..10) |
| `hole_limits[fitted]` | FAIL (expected) | L_middle 10.28 mm above the 10 mm pad limit; L_thumb 13.42 mm above the 12 mm pad limit; R_thumb 16.00 mm above the 12 mm pad limit; L_pinky 10.38 mm above the 10 mm pad limit |
| `cavity_mode_computed` | pass | first cavity mode of the capped air mesh (P4-80-r2_air_capped.stl; holes and window closed): 1898 Hz = 1.36 × F6 on a 1.5 mm grid of 24091 cells (2 mm grid: 1890 Hz). Rule: pass at 1.3 × F6 or more, needs_fem from 1 to 1.3, fail below 1. This is a desk check with closed holes: the 1.3 margin is a guess, and the Stage 2 spectra remain the real test |
| `volume_cavity_mesh` | pass | cavity mesh (loft 78.081 + voicing pocket 0.181) = 78.2620 cm³ against the kernel's 78.2617 cm³: +0.0003 % (limit 0.5 %) |
| `volume_capped_air` | pass | capped air measured on the final mesh 81.2413 cm³ (+0.0308 %), air mesh 81.2393 cm³ (+0.0283 %), against the model target 81.2163 cm³ (V0 80.0000 cm³ in the print, volume factor 0.9854, holes drawn with the hole offset) (limit 0.5 %) |
| `booleans` | pass | 17 Booleans, all manifold, each volume change as expected (largest deviation 1.43 % of the expected change) |
| `topology` | pass | manifold True, shells 1, boundary edges 0, non-manifold edges 0, zero-length edges 0, degenerate triangles 0, self-intersections 0, genus 13 (expected 13: 12 holes, the window and the windway) |
| `voicing_hash` | pass | hash 312011ec9f0e; recomputed from the record: 312011ec9f0e |
| `voicing_dimensions` | pass | measured on the mesh: window 9.650 × 8.806 mm, 62.83 mm² (record 9.650 × 8.806, 62.84); windway exit 1.200 × 8.806 mm, inlet 3.000 × 8.806 mm; labium 20.00°, edge 0.400 mm, offset -0.200 mm; the window area is the free opening seen along the normal (widest there: 8.806 mm) |
| `voicing_orientation` | pass | windway exit faces the labium: True; broad end at the windway: True (widest point 4.40 mm from the exit, window 9.65 mm long); window opens outward: True |
| `voicing_keepouts` | pass | inside: 0 of 3000 sample points within 10 mm of the labium are plastic; free depth below the window 29.5 mm; no tube inside the keep-out; outside: 0 points of the surface inside the 45° flare from the window rim (the plastic above the outer face stands at most 11° steep seen from the rim, 5.6 mm high; allowed up to 45°) |
| `windway_floor_lip` | pass | plastic under the windway floor at the exit: 4.25 mm (at least 0.8 mm); windway roof 2.99 mm |
| `hole_sizes_phase4_gate` | pass | 12 holes measured on the mesh against the kernel: largest diameter error +0.0000 mm (L_middle), largest chimney error -0.0009 mm (L_index); limit 0.05 mm |
| `hole_axes` | pass | largest angle between a hole axis and the cavity mesh normal: 1.05° (L_pinky); limit 2.0° |
| `hole_spacing` | pass | smallest edge gap 3.65 mm (sub1 to L_middle); at least 3.4 mm |
| `hole_layout` | pass | record of moves: largest move from the layout position 0.00 mm (sub1; up to 2 mm allowed); layout 'template'; sub1 slides 11.00 mm from L_middle; sub2 slides 7.50 mm from R_middle; R_index: the sideways offset was limited from -12.1 to -9.0 mm (35 % of the half section there); L_pinky: the sideways offset was limited from +11.4 to +9.3 mm (35 % of the half section there); the hole positions are those of the round-1 layout; only the diameters changed (doc 04 D10); the finger pitch is never compressed: a deck that is too short shows in the ergo_* checks |
| `hole_to_voicing` | pass | nearest hole edge to the window: L_thumb, 14.5 mm (at least 10 mm); no hole touches the voicing block or the labium ramp; the most plastic of the neck beside a rim: 0.00 mm (sub1; counted from 0.3 mm) |
| `wall_thickness` | pass | plain wall, cavity to outside along the normal: minimum 4.000 mm, median 4.000 mm (target 4.0 mm, 2323 rays). Thinnest plastic of the finished body away from the voicing and the tubes: 1.18 mm (it must be at least 0.4 mm, one extrusion line) |
| `pocket_blend` | pass | the pocket ceiling falls away behind the labium on a 12 mm radius until it meets the chamber wall: 125 of 125 directions around the labium half of the window meet it; reach 2.9 to 5.6 mm beyond the flat part. Back corners beside the windway exit: 8.7 mm, meets the wall; 8.5 mm, meets the wall |
| `ergo_finger_pitch` | WARN | finger pitch out of range: L_ring to L_pinky 16.2 mm. Measured: left 17.1 / 17.7 / 16.2 mm, right 17.1 / 18.0 / 16.8 mm (from the end hole: left index to pinky, right pinky to index; straight 3D distance); ok 16.5 to 20.5 mm; at the outer skin: left 17.7 / 18.2 / 17.1, right 17.4 / 18.3 / 17.5 mm |
| `ergo_hand_span` | pass | left 50.1 mm, right 50.3 mm (pinky to index, plan view); ok 50 to 60 mm; at the outer skin: left 51.9, right 51.4 mm |
| `ergo_arch` | pass | left ring +3.0, left middle +3.2, right ring +3.3, right middle +3.5 mm off the pinky to index line, + toward the fingertips; ok +0.5 to +7 mm |
| `ergo_hands_parallel` | pass | angle between the two hand lines +1.6° (+ = they open toward the tail); ok within ±10° |
| `ergo_hand_offset` | pass | the right-hand line is 18.6 mm nearer the player than the left-hand line; ok 18 to 28 mm. Tilt against the body axis, reported only: left line +14.1°, right line +12.5° (+ = the tail end of the line is farther from the player) |
| `ergo_index_meet` | pass | R index from L index: 18.6 mm across (toward the player), +0.9 mm along the hand axis (− = toward the bulb: the hands overlap); ok 18 to 28 mm across, -22 to +5 mm along |
| `ergo_subholes` | pass | sub1 from L_middle: 11.0 mm, +0° off the normal of the left-hand line (+10.6 mm forward, +0.0 mm toward the index); at the outer skin 12.7 mm; sub2 from R_middle: 7.5 mm, +0° off the normal of the right-hand line (+7.5 mm forward, +0.0 mm toward the index); at the outer skin 8.9 mm; ok 7 to 11 mm from the nearest finger hole, within 20° of the normal |
| `ergo_rest_space` | pass | land past the pinky holes, from the hole edge along the hand axis: bulb 15.3 mm (centre 18.8), tail 11.3 mm (centre 13.7); ok at least 10 mm |
| `ergo_hole_lean_end` | pass | lean along the hand axis toward the nearer end (− = toward the middle): L_index +13°, L_middle +5°, L_ring -3°, L_pinky -12°, R_pinky +19°, R_ring +14°, R_middle +9°, R_index +3°; ok up to 20° |
| `ergo_hole_lean_side` | WARN | R_pinky leans 10° away from the hand that covers it. Measured: lean across the hand axis toward the covering hand (left hand: the far side; right hand: the player; − = away from it): L_index -5°, L_middle -3°, L_ring +4°, L_pinky +20°, R_pinky -10°, R_ring -4°, R_middle +7°, R_index +23°; ok up to 45° toward it and up to 5° away |
| `ergo_thumbs` | pass | along the hand axis, + toward the tail: R thumb -7.4 mm from R middle (ok -8 to +3), L thumb +9.8 mm from L index (ok +4 to +10) |

Files: stl: `addon_out/stage3-synthetic-fitted-constants/P4-80-r2/P4-80-r2.stl`, air_capped_stl: `addon_out/stage3-synthetic-fitted-constants/P4-80-r2/P4-80-r2_air_capped.stl`, air_fem_stl: `addon_out/stage3-synthetic-fitted-constants/P4-80-r2/P4-80-r2_air_fem.stl`, measurement_template: `addon_out/stage3-synthetic-fitted-constants/P4-80-r2/P4-80-r2_measurement.toml`, check_report: `addon_out/stage3-synthetic-fitted-constants/P4-80-r2/P4-80-r2.md`.

### P0-88-r2

*Never printed: sized from the fitted model only.*

- Result: **no unexpected failure**; expected by the notes: hole_limits[fitted] (fail); 11 warnings (soft ergonomic checks, never failures): ergo_finger_pitch, ergo_hand_span, ergo_arch, ergo_hands_parallel, ergo_hand_offset, ergo_index_meet, ergo_subholes, ergo_rest_space, ergo_hole_lean_end, ergo_hole_lean_side, ergo_thumbs.
- Voicing hash `57851a63a956`. Window: Teardrop 9.65 × 10.44 mm, 77.4 mm², wall 4.0 mm. Windway: exit 1.20 × 10.44 mm, inlet height 3.00 mm, length 30 mm; W/h 8.04. Labium 20°, edge 0.4 mm, offset -0.2 mm.
- Build (in the hash): ellipse cut, 3 mm per side, shelf 0°; windway +8° against the body; cone neck, its outer flank along the pipe; pocket blend 12 mm.
- Volume: V0 88.00 cm³ (capped air). Measured on the STL: 89.355 cm³ against the model target 89.336 cm³ (+0.022 %). Cavity mesh 86.40 cm³ (2.87 cm³ of air in the holes, 0.00 cm³ of tube wall). Cavity spine length 81.0 mm. Plastic 49.8 cm³.
- Fitted constants: η_w 0.8601 (fallback, match fallback), k_hole 1.1891, position factors of shape `P0` (match legacy). A4 error with the kept volume: +0.0 cents. **Note:** voicing hash was never measured: eta_w_fallback used.

| Hole | Opens | Position factor ψ | Tube | Chimney | Fitted d (needed in the print) | **CAD d (cut)** | Round 1 print d | Change | d on the STL | Pad limit | Flags |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| sub1 | B4 | 1.107 | 0.0 | 4.0 | 3.75 | **3.87** | – | – | 3.869 | 10 | ok |
| sub2 | C5 | 1.036 | 0.0 | 4.0 | 2.77 | **2.89** | – | – | 2.892 | 10 | ok |
| R_pinky | D5 | 0.878 | 0.0 | 4.0 | 5.62 | **5.74** | – | – | 5.735 | 10 | ok |
| R_ring | E5 | 0.941 | 0.0 | 4.0 | 6.31 | **6.43** | – | – | 6.430 | 10 | ok |
| R_middle | F5 | 0.980 | 0.0 | 4.0 | 4.22 | **4.34** | – | – | 4.336 | 10 | ok |
| R_index | G5 | 1.100 | 0.0 | 4.0 | 7.26 | **7.38** | – | – | 7.380 | 10 | ok |
| L_ring | A5 | 1.090 | 0.0 | 4.0 | 8.70 | **8.82** | – | – | 8.817 | 10 | ok |
| L_middle | B5 | 1.136 | 0.0 | 4.0 | 10.04 | **10.16** | – | – | 10.163 | 10 | above the pad limit |
| L_index | C6 | 1.209 | 0.0 | 4.0 | 6.41 | **6.52** | – | – | 6.524 | 10 | ok |
| L_thumb | D6 | 1.042 | 0.0 | 4.0 | 14.06 | **14.17** | – | – | 14.175 | 12 | above the pad limit |
| R_thumb | E6 | 1.171 | 0.0 | 4.0 | 15.29 | **15.41** | – | – | 15.413 | 12 | above the pad limit |
| L_pinky | F6 | 1.167 | 0.0 | 4.0 | 9.98 | **10.10** | – | – | 10.097 | 10 | ok |

All in mm. *Round 1 print d* is the k_hole 0.8 diameter of the first print at the same volume (– for a body that was never printed). *Change* is fitted minus round 1. *CAD d* is what the STL has: the fitted diameter minus the hole offset.

| Check | Result | Message |
| --- | --- | --- |
| `range_ratio` | pass | sum(G_i) / (eta_w G_w) = 8.75; single-chamber ceiling 10.0 |
| `cavity_mode_c2L` | info | kernel estimate from the length of the chamber, reported only: c/(2L) = 1.52 x F6 (rule: at least 1.3) (the kernel's own status: pass). c/(2L) is the lowest estimate; the verdict is `cavity_mode_computed` |
| `wh_ratio` | pass | W/h = 8.04 (band 7..10) |
| `hole_limits[fitted]` | FAIL (expected) | L_middle 10.04 mm above the 10 mm pad limit; L_thumb 14.06 mm above the 12 mm pad limit; R_thumb 15.29 mm above the 12 mm pad limit |
| `cavity_mode_computed` | pass | first cavity mode of the capped air mesh (P0-88-r2_air_capped.stl; holes and window closed): 2817 Hz = 2.02 × F6 on a 1.5 mm grid of 26495 cells (2 mm grid: 2810 Hz). Rule: pass at 1.3 × F6 or more, needs_fem from 1 to 1.3, fail below 1. This is a desk check with closed holes: the 1.3 margin is a guess, and the Stage 2 spectra remain the real test |
| `volume_cavity_mesh` | pass | cavity mesh (loft 86.218 + voicing pocket 0.181) = 86.3991 cm³ against the kernel's 86.3989 cm³: +0.0002 % (limit 0.5 %) |
| `volume_capped_air` | pass | capped air measured on the final mesh 89.3551 cm³ (+0.0216 %), air mesh 89.3516 cm³ (+0.0177 %), against the model target 89.3358 cm³ (V0 88.0000 cm³ in the print, volume factor 0.9854, holes drawn with the hole offset) (limit 0.5 %) |
| `booleans` | pass | 17 Booleans, all manifold, each volume change as expected (largest deviation 0.90 % of the expected change) |
| `topology` | pass | manifold True, shells 1, boundary edges 0, non-manifold edges 0, zero-length edges 0, degenerate triangles 0, self-intersections 0, genus 13 (expected 13: 12 holes, the window and the windway) |
| `voicing_hash` | pass | hash 57851a63a956; recomputed from the record: 57851a63a956 |
| `voicing_dimensions` | pass | measured on the mesh: window 9.650 × 10.440 mm, 77.42 mm² (record 9.650 × 10.440, 77.44); windway exit 1.200 × 10.440 mm, inlet 3.000 × 10.440 mm; labium 20.00°, edge 0.400 mm, offset -0.200 mm; the window area is the free opening seen along the normal (widest there: 10.440 mm) |
| `voicing_orientation` | pass | windway exit faces the labium: True; broad end at the windway: True (widest point 4.70 mm from the exit, window 9.65 mm long); window opens outward: True |
| `voicing_keepouts` | pass | inside: 0 of 3000 sample points within 10 mm of the labium are plastic; free depth below the window 34.4 mm; no tube inside the keep-out; outside: 0 points of the surface inside the 45° flare from the window rim (the plastic above the outer face stands at most 11° steep seen from the rim, 5.6 mm high; allowed up to 45°) |
| `windway_floor_lip` | pass | plastic under the windway floor at the exit: 3.17 mm (at least 0.8 mm); windway roof 2.99 mm |
| `hole_sizes_phase4_gate` | pass | 12 holes measured on the mesh against the kernel: largest diameter error -0.0000 mm (R_middle), largest chimney error -0.0007 mm (L_pinky); limit 0.05 mm |
| `hole_axes` | pass | largest angle between a hole axis and the cavity mesh normal: 0.89° (sub2); limit 2.0° |
| `hole_spacing` | pass | smallest edge gap 3.99 mm (sub1 to L_ring); at least 3.4 mm |
| `hole_layout` | pass | record of moves: largest move from the layout position 0.00 mm (sub1; up to 2 mm allowed); layout 'relative'; taped test body, not a hand layout |
| `hole_to_voicing` | pass | nearest hole edge to the window: R_thumb, 25.2 mm (at least 10 mm); no hole touches the voicing block or the labium ramp; the most plastic of the neck beside a rim: 0.00 mm (sub1; counted from 0.3 mm) |
| `wall_thickness` | pass | plain wall, cavity to outside along the normal: minimum 4.000 mm, median 4.000 mm (target 4.0 mm, 2322 rays). Thinnest plastic of the finished body away from the voicing and the tubes: 1.21 mm (it must be at least 0.4 mm, one extrusion line) |
| `pocket_blend` | pass | the pocket ceiling falls away behind the labium on a 12 mm radius until it meets the chamber wall: 125 of 125 directions around the labium half of the window meet it; reach 3.8 to 6.4 mm beyond the flat part. Back corners beside the windway exit: 8.9 mm, meets the wall; 8.9 mm, meets the wall |
| `ergo_finger_pitch` | WARN | taped test body, not a hand layout. Measured: left 16.1 / 15.7 / 30.5 mm, right 12.3 / 11.8 / 15.4 mm (from the end hole: left index to pinky, right pinky to index; straight 3D distance); ok 16.5 to 20.5 mm; at the outer skin: left 17.5 / 17.5 / 33.1, right 13.7 / 12.9 / 16.7 mm |
| `ergo_hand_span` | WARN | taped test body, not a hand layout. Measured: left 17.1 mm, right 28.0 mm (pinky to index, plan view); ok 50 to 60 mm; at the outer skin: left 18.8, right 30.2 mm |
| `ergo_arch` | WARN | taped test body, not a hand layout. Measured: left ring -13.9, left middle -17.2, right ring -4.6, right middle +6.5 mm off the pinky to index line, + toward the fingertips; ok +0.5 to +7 mm |
| `ergo_hands_parallel` | WARN | taped test body, not a hand layout. Measured: angle between the two hand lines +44.0° (+ = they open toward the tail); ok within ±10° |
| `ergo_hand_offset` | WARN | taped test body, not a hand layout. Measured: the right-hand line is 28.2 mm nearer the player than the left-hand line; ok 18 to 28 mm. Tilt against the body axis, reported only: left line +72.5°, right line +28.5° (+ = the tail end of the line is farther from the player) |
| `ergo_index_meet` | WARN | taped test body, not a hand layout. Measured: R index from L index: 26.2 mm across (toward the player), -7.5 mm along the hand axis (− = toward the bulb: the hands overlap); ok 18 to 28 mm across, -22 to +5 mm along |
| `ergo_subholes` | WARN | taped test body, not a hand layout. Measured: sub1 from L_index: 9.6 mm, -150° off the normal of the left-hand line (-8.1 mm forward, -4.7 mm toward the index); at the outer skin 10.2 mm; sub2 from R_middle: 7.8 mm, +38° off the normal of the right-hand line (+6.1 mm forward, +4.8 mm toward the index); at the outer skin 8.3 mm; ok 7 to 11 mm from the nearest finger hole, within 20° of the normal |
| `ergo_rest_space` | WARN | taped test body, not a hand layout. Measured: land past the pinky holes, from the hole edge along the hand axis: bulb 22.7 mm (centre 25.9), tail 9.6 mm (centre 12.5); ok at least 10 mm |
| `ergo_hole_lean_end` | WARN | taped test body, not a hand layout. Measured: lean along the hand axis toward the nearer end (− = toward the middle): L_index +10°, L_middle +3°, L_ring +29°, L_pinky -11°, R_pinky +27°, R_ring +5°, R_middle +10°, R_index -8°; ok up to 20° |
| `ergo_hole_lean_side` | WARN | taped test body, not a hand layout. Measured: lean across the hand axis toward the covering hand (left hand: the far side; right hand: the player; − = away from it): L_index +3°, L_middle +22°, L_ring +16°, L_pinky +16°, R_pinky +22°, R_ring +23°, R_middle +8°, R_index +14°; ok up to 45° toward it and up to 5° away |
| `ergo_thumbs` | WARN | taped test body, not a hand layout. Measured: along the hand axis, + toward the tail: R thumb +7.7 mm from R middle (ok -8 to +3), L thumb +3.0 mm from L index (ok +4 to +10) |

Files: stl: `addon_out/stage3-synthetic-fitted-constants/P0-88-r2/P0-88-r2.stl`, air_capped_stl: `addon_out/stage3-synthetic-fitted-constants/P0-88-r2/P0-88-r2_air_capped.stl`, air_fem_stl: `addon_out/stage3-synthetic-fitted-constants/P0-88-r2/P0-88-r2_air_fem.stl`, measurement_template: `addon_out/stage3-synthetic-fitted-constants/P0-88-r2/P0-88-r2_measurement.toml`, check_report: `addon_out/stage3-synthetic-fitted-constants/P0-88-r2/P0-88-r2.md`.

