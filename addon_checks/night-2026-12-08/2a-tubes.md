# 2a · Eclipse-style inward tubes: four trial bodies (night of 2026-12-08)

Nothing here has been printed or measured. Diameters and the cents per 0.1 mm come from the kernel's lumped model (one volume of air, each hole one opening). Every network figure is the **uncalibrated** ECAN3 cell network's (the air cut into cells 2 to 3 mm across); it misses real instruments by 20 to 35 cents RMS, and only differences between two bodies are used here.

## The result first

- **Three of the four trials built and exported; the fourth (`eclipse-sheet-tubes8`) did not.** Each of the three that built fails at least one check that its control (`pockets`) passes. The tubes themselves come out right: measured 6.00 and 8.00 mm long, wall 1.20 mm. The voicing hash stays `ee4d2058d0a3` and the air stays at 75 cm³ (within 0.09 %).
- **The bores grow, as decision 23 hoped.** With 8 mm tubes, sub1 goes from 2.97 to 4.84 mm and sub2 from 2.16 to 3.60 mm (print size). 6 mm tubes give about 0.8 of that growth (corrected 2026-12-08 after the verifier; the first text said two thirds).
- **Print error matters about a third less.** By the lumped model, a bore 0.1 mm off moves the note that hole opens by:
  - sub1 (B4): 9.5 cents on the control, 6.5 with an 8 mm tube;
  - sub2 (C5): 7.3 against 4.8 cents;
  - L_pinky (F6): little gain, 1.64 against 1.47.
- **Pitch cost by the cell network: under 4 cents on every note** (at most 2.5 cents on `tubes6-all` and `tubes8-sub`, 3.9 on `tubes8-all`) against the control, on both grids. That is inside the network's own spread between the two grids. Doc 15, step 1c, predicted "a few cents only", and this agrees. The network is not calibrated.
- **What fails, and why.** None of it is the tubes' acoustics.
  1. **A tube on L_pinky pushes it over the 10 mm pad limit** (`hole_limits[print]`): 10.10 mm with a 6 mm tube, 10.55 mm with 8 mm (control 7.84). L_pinky opens F6, the top note, so it is already a large hole. **Do not put a tube on L_pinky.**
  2. **sub2 moves 5.5 mm** (`hole_layout`, limit 2 mm) when sub2 and its parent R_middle both have tubes. The layout keeps 2 mm of air between the two tubes, so it runs the slide out to its 11 mm maximum. The check `inward_tubes` lets a subhole's tube merge with its parent's, but the layout does not. The likely cause: the layout skips the 2 mm rule only when the subhole gap differs from the general edge gap. The test gap (3.4 mm) equals the general gap, so the skip never happens (`holes_layout.make_layout`, `short_of`: `least_gap(a, b) == min_gap_mm`). This looks like a layout bug, not a limit. **It was not changed tonight.**
  3. **sub1 moves 2.10 to 2.12 mm with an 8 mm tube** (`hole_layout`, limit 2 mm). The wider bore needs a longer slide from L_ring to keep the 3.4 mm edge gap; the control moves sub1 1.24 mm. This alone fails `tubes8-sub`, by 0.12 mm. With a 6 mm tube sub1 moves 1.93 mm and passes.
  4. **R_pinky's 8 mm tube ends 4.6 mm from the opposite wall** (`inward_tubes`, limit 5 mm). The 6 mm tube leaves 6.5 mm.
  5. **`eclipse-sheet-tubes8` stops before export, twice** (one retry, same result). The R_middle tube runs into the sheet: the union added 277 mm³ of plastic where 332 ± 29 were expected. On this body the sheet sits about 6 to 8 mm under the finger holes, so 8 mm tubes reach it. A desk estimate (the `tubes8-all` tubes against the `eclipse-sheet` sheet) puts about 20 % of R_middle's tube inside the sheet, with sub1 and sub2 touching its edge. No review blend and no network for this trial. To combine the sheet and tubes, the sheet must sit lower or the tubes over it must be shorter. Doc 15 step 1a raised the same question for the real Eclipse.
- **The right thumb stays over the 12 mm pad limit at nominal size**: 12.46 to 12.58 mm, against 12.62 on the control (print size 10.68 to 10.77). The air in the open tubes shrinks it slightly, not enough.
- **Not built, a guess from these numbers:** 6 mm tubes on sub1, sub2 and R_pinky, 8 mm on R_ring, none on L_pinky, and a tube on only one of sub2 and R_middle. That would probably pass every check. Untested.

- **Rebuilt at 00:53 to 00:59 on 2026-12-08.** The first builds of the three tube trials had an outer shell about 0.12 mm larger than the control's. The base shell had been sized with the tubes' plastic, which grew the base chamber and the shell around it. The print-pose tool caught it (outside 0.12 mm from the prefab, limit 0.1). Fix: `shell_edit.base_parts` sizes the base without the trial's tubes; the build still sizes them. All three trials were rebuilt with their blends, copies and networks. Their shells now match (132.31 cm³ each). The figures above are from the rebuilds and differ from the first builds by at most 0.04 mm and 1.4 cents. `eclipse-sheet-tubes8` was not rebuilt: its tube runs into the sheet either way.

## The four trials

| Trial | Built | Unexpected failures | Same check on the control | R_thumb nominal / print (pad limit 12 mm) | Voicing hash | Air cm³ | Review blend in `owner_review/` |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `tubes6-all` | yes | hole_limits[print], hole_layout | hole_limits[print]: passes, hole_layout: passes | 12.51 / 10.72 | `ee4d2058d0a3` | 75.053 | P4-bowl-sculpt-grip-75-cone-neck-lean-exp-tubes6-all-review.blend |
| `tubes8-all` | yes | hole_limits[print], inward_tubes, hole_layout | hole_limits[print]: passes, inward_tubes: passes, hole_layout: passes | 12.46 / 10.68 | `ee4d2058d0a3` | 75.061 | P4-bowl-sculpt-grip-75-cone-neck-lean-exp-tubes8-all-review.blend |
| `tubes8-sub` | yes | hole_layout | hole_layout: passes | 12.58 / 10.77 | `ee4d2058d0a3` | 75.008 | P4-bowl-sculpt-grip-75-cone-neck-lean-exp-tubes8-sub-review.blend |
| `eclipse-sheet-tubes8` | no | the build stopped before export, twice (one retry): GeometryError, Boolean 'tube R_middle': the solid volume changed by +276.73 mm³; expected +332.15 ± 28.57 mm³ (the tube runs into the sheet) | | | | | |

Known on the controls and not counted above: the expected failure `hole_limits[nominal]` (R_thumb over the 12 mm pad limit at nominal diameters) and the soft warnings (`shell_hole_walls`, `ergo_hand_span`, `ergo_subholes`, `ergo_thumbs`; the sheet body has the same).

## `eclipse-sheet-tubes8`: not built

Error: the build stopped before export, twice (one retry): GeometryError, Boolean 'tube R_middle': the solid volume changed by +276.73 mm³; expected +332.15 ± 28.57 mm³ (the tube runs into the sheet).

Desk estimate of where the tubes meet the sheet: the tubes of `tubes8-all` (same lengths, holes on the `pockets` layout) against the sheet of `eclipse-sheet`, on 0.2 mm voxels. The sheet body's own holes sit a little differently, so this is a guide, not a measurement.

| Tube | Share of the tube's solid inside the sheet | End to sheet along the axis | Least, tube rim at its end to sheet |
| --- | ---: | ---: | ---: |
| sub1 | 2 % | 0.3 mm | 0.0 mm |
| sub2 | 1 % | misses | 0.0 mm |
| R_pinky | 0 % | misses | 20.2 mm |
| R_ring | 0 % | misses | 3.8 mm |
| R_middle | 20 % | 0.0 mm | 0.0 mm |
| L_pinky | 0 % | misses | 1.9 mm |

## `tubes6-all`

Control `pockets`. Voicing hash `ee4d2058d0a3`, capped air 75.0526 cm³, review blend `owner_review/P4-bowl-sculpt-grip-75-cone-neck-lean-exp-tubes6-all-review.blend`.

**Bores and their sensitivity** (print diameter, k_hole 0.8, the one that is cut; nominal, k_hole 1.0; cents: the pitch change of the note that opens the hole when its bore is 0.1 mm larger, by the lumped model):

| Hole | Opens | Tube mm | Print d: pockets → trial | Nominal d: pockets → trial | Cents per 0.1 mm: pockets → trial |
| --- | --- | ---: | ---: | ---: | ---: |
| sub1 | B4 | 6 | 2.97 → **4.45** | 3.17 → 4.63 | 9.51 → **6.95** |
| sub2 | C5 | 6 | 2.16 → **3.30** | 2.27 → 3.41 | 7.30 → **5.13** |
| R_pinky | D5 | 6 | 3.74 → **5.44** | 4.04 → 5.70 | 7.30 → **5.55** |
| R_ring | E5 | 6 | 4.34 → **6.22** | 4.72 → 6.55 | 6.12 → **4.78** |
| R_middle | F5 | 6 | 3.08 → **4.55** | 3.29 → 4.73 | 4.84 → **3.60** |
| L_pinky | F6 | 6 | 7.84 → **10.10** | 8.78 → 10.76 | 1.64 → **1.49** |
| R_thumb | E6 | 0 | 10.81 → **10.72** | 12.62 → 12.51 | 1.98 → **2.00** |

Subhole moves from the layout position (hole_layout allows 2 mm): sub1 1.24 → **1.93** mm, sub2 0.70 → **5.50** mm.

**Tube clearance** (the check `inward_tubes`: at least 5 mm to the opposite wall, measured on the chamber's loft; 2 mm to another tube; clear of the 10 mm labium keep-out):

| Tube | Length (measured) | To the opposite wall | To the nearest other tube | To the labium |
| --- | ---: | ---: | ---: | ---: |
| sub1 | 6 (6.00) | 24.4 | 9.2 | 19.0 |
| sub2 | 6 (6.00) | 25.6 | 13.2 | 40.5 |
| R_pinky | 6 (6.00) | 6.5 | 8.1 | 69.6 |
| R_ring | 6 (6.00) | 13.8 | 8.1 | 54.6 |
| R_middle | 6 (6.00) | 24.2 | 9.4 | 40.7 |
| L_pinky | 6 (6.00) | 21.7 | 9.2 | 24.0 |

Check `inward_tubes`: **pass**.

**Checks.** Unexpected failures:
- `hole_limits[print]` (pockets: passes): L_pinky 10.10 mm above the 10 mm pad limit
- `hole_layout` (pockets: passes): record of moves: largest move from the layout position 5.50 mm (sub2; up to 2 mm allowed); layout 'template'; sub1 slides 9.15 mm from L_ring; sub2 slides 11.00 mm from R_middle; PROPORTIONAL LAYOUT (an ergonomic change): the hand template and its offsets are …
Expected: hole_limits[nominal]. Warnings: shell_hole_walls, ergo_hand_span, ergo_subholes, ergo_thumbs.

**Cell network against `pockets`** (uncalibrated, synthetic; `addon_out/night-2026-12-08/tubes6-all-network-vs-pockets.json`). Cents, trial minus control; next resonance, window open:

| Note | voxel 0.8 / cell 3 mm | voxel 0.4 / cell 2 mm | Next resonance, control / trial (finer grid) |
| --- | ---: | ---: | ---: |
| A4 | -1.0 | +0.1 | 2007 / 1987 Hz |
| B4 | -1.6 | -0.5 | 2016 / 1996 Hz |
| C5 | -1.7 | -1.2 | 2022 / 2002 Hz |
| D5 | +0.8 | +0.3 | 2100 / 2093 Hz |
| E5 | +0.7 | -0.2 | 2160 / 2165 Hz |
| F5 | +2.1 | +2.1 | 2176 / 2182 Hz |
| G5 | +1.8 | +1.9 | 2184 / 2189 Hz |
| A5 | +2.3 | +1.6 | 2212 / 2215 Hz |
| B5 | +0.6 | +0.9 | 2215 / 2218 Hz |
| C6 | +0.5 | -0.2 | 2220 / 2223 Hz |
| D6 | -0.4 | +1.3 | 2335 / 2338 Hz |
| E6 | -0.7 | +0.6 | 2348 / 2354 Hz |
| F6 | -0.6 | +2.5 | 2427 / 2439 Hz |

## `tubes8-all`

Control `pockets`. Voicing hash `ee4d2058d0a3`, capped air 75.0613 cm³, review blend `owner_review/P4-bowl-sculpt-grip-75-cone-neck-lean-exp-tubes8-all-review.blend`.

**Bores and their sensitivity** (print diameter, k_hole 0.8, the one that is cut; nominal, k_hole 1.0; cents: the pitch change of the note that opens the hole when its bore is 0.1 mm larger, by the lumped model):

| Hole | Opens | Tube mm | Print d: pockets → trial | Nominal d: pockets → trial | Cents per 0.1 mm: pockets → trial |
| --- | --- | ---: | ---: | ---: | ---: |
| sub1 | B4 | 8 | 2.97 → **4.82** | 3.17 → 5.00 | 9.51 → **6.51** |
| sub2 | C5 | 8 | 2.16 → **3.58** | 2.27 → 3.68 | 7.30 → **4.78** |
| R_pinky | D5 | 8 | 3.74 → **5.86** | 4.04 → 6.11 | 7.30 → **5.24** |
| R_ring | E5 | 8 | 4.34 → **6.68** | 4.72 → 6.99 | 6.12 → **4.54** |
| R_middle | F5 | 8 | 3.08 → **4.90** | 3.29 → 5.08 | 4.84 → **3.39** |
| L_pinky | F6 | 8 | 7.84 → **10.55** | 8.78 → 11.14 | 1.64 → **1.47** |
| R_thumb | E6 | 0 | 10.81 → **10.68** | 12.62 → 12.46 | 1.98 → **2.01** |

Subhole moves from the layout position (hole_layout allows 2 mm): sub1 1.24 → **2.10** mm, sub2 0.70 → **5.50** mm.

**Tube clearance** (the check `inward_tubes`: at least 5 mm to the opposite wall, measured on the chamber's loft; 2 mm to another tube; clear of the 10 mm labium keep-out):

| Tube | Length (measured) | To the opposite wall | To the nearest other tube | To the labium |
| --- | ---: | ---: | ---: | ---: |
| sub1 | 8 (8.00) | 22.5 | 8.4 | 17.0 |
| sub2 | 8 (8.00) | 23.6 | 12.6 | 39.1 |
| R_pinky | 8 (8.00) | 4.6 **(under 5)** | 7.6 | 68.6 |
| R_ring | 8 (8.00) | 11.8 | 7.6 | 53.5 |
| R_middle | 8 (8.00) | 22.2 | 8.9 | 39.5 |
| L_pinky | 8 (8.00) | 19.8 | 8.4 | 22.1 |

Check `inward_tubes`: **fail** (R_pinky ends 4.6 mm from the opposite wall).

**Checks.** Unexpected failures:
- `hole_limits[print]` (pockets: passes): L_pinky 10.55 mm above the 10 mm pad limit
- `inward_tubes` (pockets: passes): R_pinky ends 4.6 mm from the opposite wall
- `hole_layout` (pockets: passes): record of moves: largest move from the layout position 5.50 mm (sub2; up to 2 mm allowed); layout 'template'; sub1 slides 9.31 mm from L_ring; sub2 slides 11.00 mm from R_middle; PROPORTIONAL LAYOUT (an ergonomic change): the hand template and its offsets are …
Expected: hole_limits[nominal]. Warnings: shell_hole_walls, ergo_hand_span, ergo_subholes, ergo_thumbs.

**Cell network against `pockets`** (uncalibrated, synthetic; `addon_out/night-2026-12-08/tubes8-all-network-vs-pockets.json`). Cents, trial minus control; next resonance, window open:

| Note | voxel 0.8 / cell 3 mm | voxel 0.4 / cell 2 mm | Next resonance, control / trial (finer grid) |
| --- | ---: | ---: | ---: |
| A4 | -1.3 | -0.4 | 2007 / 1977 Hz |
| B4 | -2.1 | -0.8 | 2016 / 1986 Hz |
| C5 | -2.2 | -1.4 | 2022 / 1992 Hz |
| D5 | +1.1 | +1.5 | 2100 / 2089 Hz |
| E5 | +1.7 | +2.1 | 2160 / 2162 Hz |
| F5 | +3.2 | +3.9 | 2176 / 2181 Hz |
| G5 | +3.0 | +3.4 | 2184 / 2188 Hz |
| A5 | +2.7 | +3.1 | 2212 / 2213 Hz |
| B5 | +1.0 | +1.8 | 2215 / 2216 Hz |
| C6 | -0.3 | +0.7 | 2220 / 2222 Hz |
| D6 | +1.0 | +2.5 | 2335 / 2336 Hz |
| E6 | -0.9 | +0.8 | 2348 / 2351 Hz |
| F6 | +0.4 | +2.7 | 2427 / 2438 Hz |

## `tubes8-sub`

Control `pockets`. Voicing hash `ee4d2058d0a3`, capped air 75.0081 cm³, review blend `owner_review/P4-bowl-sculpt-grip-75-cone-neck-lean-exp-tubes8-sub-review.blend`.

**Bores and their sensitivity** (print diameter, k_hole 0.8, the one that is cut; nominal, k_hole 1.0; cents: the pitch change of the note that opens the hole when its bore is 0.1 mm larger, by the lumped model):

| Hole | Opens | Tube mm | Print d: pockets → trial | Nominal d: pockets → trial | Cents per 0.1 mm: pockets → trial |
| --- | --- | ---: | ---: | ---: | ---: |
| sub1 | B4 | 8 | 2.97 → **4.84** | 3.17 → 5.01 | 9.51 → **6.49** |
| sub2 | C5 | 8 | 2.16 → **3.60** | 2.27 → 3.70 | 7.30 → **4.76** |
| R_pinky | D5 | 0 | 3.74 → **3.71** | 4.04 → 4.00 | 7.30 → **7.35** |
| R_ring | E5 | 0 | 4.34 → **4.31** | 4.72 → 4.69 | 6.12 → **6.16** |
| R_middle | F5 | 0 | 3.08 → **3.06** | 3.29 → 3.27 | 4.84 → **4.87** |
| L_pinky | F6 | 0 | 7.84 → **7.80** | 8.78 → 8.73 | 1.64 → **1.64** |
| R_thumb | E6 | 0 | 10.81 → **10.77** | 12.62 → 12.58 | 1.98 → **1.99** |

Subhole moves from the layout position (hole_layout allows 2 mm): sub1 1.24 → **2.12** mm, sub2 0.70 → **1.39** mm.

**Tube clearance** (the check `inward_tubes`: at least 5 mm to the opposite wall, measured on the chamber's loft; 2 mm to another tube; clear of the 10 mm labium keep-out):

| Tube | Length (measured) | To the opposite wall | To the nearest other tube | To the labium |
| --- | ---: | ---: | ---: | ---: |
| sub1 | 8 (8.00) | 22.4 | 33.9 | 16.9 |
| sub2 | 8 (8.00) | 23.0 | 33.9 | 39.4 |

Check `inward_tubes`: **pass**.

**Checks.** Unexpected failures:
- `hole_layout` (pockets: passes): record of moves: largest move from the layout position 2.12 mm (sub1; up to 2 mm allowed); layout 'template'; sub1 slides 9.34 mm from L_ring; sub2 slides 6.95 mm from R_middle; PROPORTIONAL LAYOUT (an ergonomic change): the hand template and its offsets are …
Expected: hole_limits[nominal]. Warnings: shell_hole_walls, ergo_hand_span, ergo_subholes, ergo_thumbs.

**Cell network against `pockets`** (uncalibrated, synthetic; `addon_out/night-2026-12-08/tubes8-sub-network-vs-pockets.json`). Cents, trial minus control; next resonance, window open:

| Note | voxel 0.8 / cell 3 mm | voxel 0.4 / cell 2 mm | Next resonance, control / trial (finer grid) |
| --- | ---: | ---: | ---: |
| A4 | -0.6 | -0.3 | 2007 / 1993 Hz |
| B4 | -1.6 | -1.2 | 2016 / 2003 Hz |
| C5 | -1.4 | -1.2 | 2022 / 2009 Hz |
| D5 | -0.9 | -0.2 | 2100 / 2087 Hz |
| E5 | -0.2 | -0.4 | 2160 / 2149 Hz |
| F5 | +0.2 | +0.2 | 2176 / 2165 Hz |
| G5 | +0.2 | +0.1 | 2184 / 2173 Hz |
| A5 | +2.0 | +2.5 | 2212 / 2201 Hz |
| B5 | +1.2 | +1.5 | 2215 / 2205 Hz |
| C6 | +1.2 | +1.5 | 2220 / 2209 Hz |
| D6 | +0.2 | +0.5 | 2335 / 2325 Hz |
| E6 | +0.0 | +0.3 | 2348 / 2337 Hz |
| F6 | -0.7 | -0.5 | 2427 / 2417 Hz |

## What was not checked

- Nothing was printed, sliced or measured. The tube's real end correction and whether an 8 mm tube prints round are unknown.
- The cents per 0.1 mm are the lumped model's, for the one note that opens the hole; later notes move too, less.
- The opposite-wall distance of `inward_tubes` is measured on the chamber's loft, not on the finished air: a thumb pocket under a tube would leave more room than it reports, never less.
- The network reads a tube as a longer hole neck that opens at the tube's inner end (tools/chamber_sheet_network.py, extended tonight). Before the change it would have counted the tube's bore (about 1 cm³ on `tubes6-all`) twice and stopped on its own 1 % volume check. A tube end nearer than one cell (2 to 3 mm) to a wall is smeared.
- No print-pose study of the tubes (their ends hang when printed bulb down).
- `eclipse-sheet-tubes8`: no body, so no blend, no checks and no network; only the desk estimate above.

