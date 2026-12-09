# Chamber experiments

> **Note, 2026-12-09: the left-hand hole names in this document are the old ones.** Until 2026-12-09 the four left-hand names were back to front. From the bulb end to the centre the left hand really runs index, middle, ring, pinky (the Taiwanese fingering, [handover section 2 F](../prompts/handover.md)). Read L_pinky here as today's L_index, L_ring as L_middle, L_middle as L_ring and L_index as L_pinky. The places and sizes written here did not change; which note each left-hand place plays did.

> **Correction, 2026-12-09.** The ECAN3 comparisons in this document used a wrong fingering order (L_pinky at A5, thumbs at E6 and F6). Reference numbers refitted on 2026-12-09 in the Taiwanese order (ECAN3 CAD files; k_hole is the hole end correction): Ocarina of Time one-volume k_hole 0.95 at 27 cents RMS, cell network 0.98 at 16; Eclipse 1.11 at 51 and 1.06 at 34; V0N3 (order assumed) 1.07 at 24 and 1.02 at 26. Every use of "k_hole 0.938", the note-by-note real column from A5 to E6, the "1.35 to 2.23 times" hole ratios and "their F6 hole is the right thumb" are superseded: the right thumb opens E6 and its ratio is 1.29 (Ocarina of Time), 0.79 (Eclipse). Unaffected: A4 to G5, the all-holes-open fingering (F6) and the all-closed resonance. The floor-equal runs stored on 2026-12-06 and 2026-12-08 were not rerun.

Run on 2026-12-06 on the 75 cm³ cone-neck prefab and on matching passive test pieces, and continued on 2026-12-07 ([its own section](#run-of-2026-12-07-sheet-fix-print-poses-printable-walls-floor-hole-sizes): the sheet fix, print poses, printable walls, a floor after the Ocarina of Time, hole sizes from the network). Geometry figures come from CAD. All acoustic results in this record are synthetic and pre-calibration.

## Spencer and the patent

Spencer's workshop photos show two shallow ridges formed where three thumb-face pockets meet. The patent describes the same placement and explores taller partial walls. Its dependent claims describe a wall covering at least half the local section. The purpose claimed is a clearer upper register after a thumb hole opens. The cavity-mode calculation can screen the geometry, while pitch at a given pressure and tone need a print. [Spencer workshop study](../Analizes_ocarinas/Spencer_OoT_12h/Spencer_OoT_12h.md) · [US 7,799,980 B1, claims 7–11](https://patents.google.com/patent/US7799980B1/en)

The trials use the same cone-neck shell recipe, 3.4 mm nominal subhole gap and voicing settings. The Spencer cases solve height to give back the air added by the thumb pockets. The narrow-blend case uses a 2.6 mm crest on a 5.0 mm base and a blend radius capped at 3.6 mm. The crest request moves toward the thumb, with the shift limited by rim and labium clearance. A wider 6 mm base failed because the left thumb leaves only 6.3 mm between the bore rim and the labium keep-out. The broad-blend case increases the flank radius from 0.65 to 0.9 times wall height. The patent case sets each wall to 50% of its section and adjusts the loft volume to keep the nominal air volume at 75 cm³. The pockets-only control also adjusts the loft to keep air volume.

| Trial | Section blocked, left / right | Bulb-down wall overhang | First capped mode / F6 | STL screening |
|---|---:|---:|---:|---|
| Pockets only | — | — | 1.401 | Pass |
| Stock Spencer walls | 17.8% / 22.1% | 312 mm² | 1.343 | Pass |
| Narrow blend | 25.6% / 26.4% | 422 mm² | 1.323 | Pass |
| Broad blend | 15.4% / 19.2% | 252 mm² | 1.346 | Pass |
| Patent, 50% | 50.00% / 50.00% | 722 mm² | 1.177 | Pass. Mode needs further analysis. |

> **Note, 2026-12-07.** The overhang column is measured against the pockets-only control of 2026-12-06. That control changed on 2026-12-07 (its left thumb pocket now leaves plastic for the window's bowl), and against the new control the left wall's figure reads about 40 mm² lower. Use the [print-pose table](#print-poses) for overhang; this column is kept as the record of that day.

The table was rebuilt on 2026-12-06 after the wall's field was rewritten ([doc 12, section 4](12-thumb-pockets-and-partitions.md#4-how-the-geometry-works)). The first build of the same day had 0.3 mm teeth where the wall tops meet the side walls. Its figures were within 1 percentage point and 26 mm² of these, except that the patent wall failed the finished-plastic check at 0.10 mm: that thin spot was one of the teeth.

The broad blend is the Spencer refinement to take to a cut-up print. It lowers the crests by about 1.0 mm and reduces estimated wall overhang by 19% against stock. The three Spencer trials have matching bore centres and diameters. The 0.003 difference in the synthetic mode ratio is small enough to treat the two margins as comparable. The overhang calculation counts new interior triangle area steeper than the 45° line with the bulb end down. It uses a 0.35 mm mesh comparison tolerance against the pockets-only control. This is a geometric measure of unsupported surfaces. Print quality depends on layer behaviour. Every trial is cut on the same centred grid and exports with no mesh crossings.

Compare notes with one or both thumb holes open at the same manometer pressure. Record the as-printed bores, pitch, onset and break pressure, and spectra for D6 through F6. Check the wall underside on a cut-up bulb-down print before spending a calibration print on it.

The patent trial reached 50.00% coverage on both walls and 75.003 cm³ of capped air. The walls displaced 6.91 cm³ in the widened loft. The exported body has no unexpected failure: the thinnest finished plastic is 0.82 mm against the 0.40 mm limit. The synthetic capped mode was 1,643 Hz (1.177 × F6), below the 1.30 desk screen and marked `needs_fem`. The geometry is printable by the checks; the mode screen is what keeps it a digital comparison. The patent's claim about tone remains a physical test.

## ECAN3 walls

I reran the cached mesh analysis for the V0N3, Ocarina of Time v3 and Eclipse. The counterfactual converts only free internal walls into air. Tubes, voicing and port conductances are shared within each pair. Each entry below is the next synthetic mode above the lowest passive resonance, in Hz. The window is open in both fingerings.

| Reference | Lowest fingering, walls present → removed | All holes open, walls present → removed |
|---|---:|---:|
| V0N3 | 1,645 → 2,035 | 2,387 → 2,508 |
| Ocarina of Time v3 | 1,507 → 1,807 | 1,978 → 2,274 |
| Eclipse | 1,867 → 1,898 | 2,292 → 2,313 |

Removing the modelled walls raised the next mode in all six comparisons, with the largest changes in V0N3 and Ocarina of Time v3. The result combines air displacement and flow around the walls. The prior pressure analysis found very little bypass in these geometries. The owner's printed Ocarina of Time v3 and Eclipse can be measured for pitch, spectra and pressure range if a reference for the passive predictions is needed. [ECAN3 chamber study](../Analizes_ocarinas/ECAN3_experimental/ECAN3_experimental.md)

### Wall dimensions

Measured on 2026-12-06 on the CAD meshes of the Ocarina of Time v3 and the Eclipse, with `tools/measure_walls.py` in the study folder (results in `output/<model>/free_walls.json`). This is geometry, not acoustics. The thickness was also read directly on the meshes and agrees.

Both main walls are thin sheets that lie roughly parallel to the finger face, like a false floor between the finger face and the thumb face. Each is attached along the side toward the mouthpiece and open along the far side. They divide the chamber by depth. The Spencer walls do the opposite: thick ridges across the body that divide it by length.

| | Ocarina of Time v3 | Eclipse |
|---|---:|---:|
| Chamber air | 63.4 cm³ | 76.8 cm³ |
| Main wall, plastic | 1,714 mm³ | 2,362 mm³ |
| Thickness | 0.80–0.85 mm | 1.60–1.62 mm |
| Length × height | 84 × 29 mm, twisted (12.6 mm out of flat) | 55 × 31 mm, nearly flat (4 mm) |
| Share of the chamber's plan it covers | 41% (1,690 mm²) | 32% (1,480 mm²) |
| Edge attached / free | 89 / 151 mm | 48 / 96 mm |
| Opening beyond the free edge, median (10th–90th percentile) | 7.5 mm (4.6–12.8) | 13.9 mm (6.5–15.8) |
| Air depth, finger side / thumb side of the wall | 8.7 / 11.7 mm | 6.3 / 16.8 mm |
| Air over the wall, finger side / thumb side | 13.7 / 18.5 cm³ | 9.1 / 24.8 cm³ |
| Section it fills, in slices across the body | 2.8% median, 7.4% most | 4.7% median, 6.0% most |
| Holes on the finger side of the wall | eight finger holes (all but R_ring and R_pinky) | L_ring, sub_L, R_index, R_middle, sub_R |
| On the thumb side | the window and L_thumb | the window and L_thumb |

- **Ocarina of Time:** the window and the left thumb hole open behind the sheet and eight finger holes in front of it. Air reaches the front round the free edge. The right thumb's tube passes through a lens-shaped opening in the sheet. The sheet thickens to 2.1–2.5 mm at its tail end.
- **Eclipse:** the sheet stands under five finger holes and leaves a shallow channel in front of them, open on three sides. Four smaller pieces (285 mm³ together, 0.7–1.2 mm thick) stand elsewhere in the chamber.
- **The add-on could build neither** when these were measured: `partitions.py` made crosswise walls beside the thumb holes only. Since later on 2026-12-06 it builds an Eclipse-style sheet as a trial (next section), and since 2026-12-07 a floor after the Ocarina of Time's ([below](#a-floor-after-the-ocarina-of-time)).
- **Printing:** with the body on its bulb end a lengthwise sheet prints as a vertical wall, with no overhang of its own. No orientation has been sliced.

### Sheet trial on the prefab

> **Note, 2026-12-07.** This section and the next describe the first sheet. The owner found a defect behind a thumb hole; the sheet was reshaped and the trial rebuilt. The current figures are in [the run of 2026-12-07](#run-of-2026-12-07-sheet-fix-print-poses-printable-walls-floor-hole-sizes). The method described here still holds. The build report and the network file linked from these two sections are now those of the rebuilt sheet.

Built on 2026-12-06 as the trial `eclipse-sheet`: the pockets-only prefab with one flat sheet, sized after the Eclipse's. It is a trial, opt-in through `chamber_sheet_mm`, and cannot be combined with the Spencer walls yet.

The sheet is 1.6 mm thick and lies parallel to the finger deck. It grows out of the side wall on the neck's side and is free on its other three edges. It runs from 12 mm before the labium (the edge the air jet strikes) to 48 mm past it along the body, and stops 10 mm past the labium's line across the body. Its end toward the bulb leaves the wall at 45°, so it needs no support with the bulb down. Its height is solved so that 27% of the air over it lies on the finger side, the Eclipse's split. The loft gives back the plastic's volume.

| | Eclipse (measured) | Trial on the prefab |
|---|---:|---:|
| Chamber air | 76.8 cm³ | 75.0 cm³ |
| Sheet, plastic | 2,362 mm³ | 2,382 mm³ |
| Plan | 1,480 mm² | 1,487 mm² |
| Air depth, finger side / thumb side (median) | 6.3 / 16.8 mm | 6.8 / 16.8 mm |
| Air over the sheet, finger side / thumb side | 9.1 / 24.8 cm³ | 9.1 / 24.5 cm³ |
| Holes on the finger side | L_ring, sub_L, R_index, R_middle, sub_R | L_ring, sub1, sub2, R_index, R_middle (and 16% of L_middle's bore) |
| On the thumb side | the window and L_thumb | the window, 78% of R_thumb's bore, 16% of L_thumb's |

| Trial | Capped air | First capped mode / F6 | Mode on 1.5 / 1.0 / 0.8 mm grids | STL screening |
|---|---:|---:|---:|---|
| Pockets only | 75.003 cm³ | 1.401 | 1,957 / 1,965 / 1,966 Hz | Pass |
| Eclipse sheet | 75.003 cm³ | 1.373 | 1,918 / 1,917 / 1,929 Hz | Pass |

- **Result:** the sheet lowers the synthetic first capped mode by about 2% (38 to 47 Hz). It stays above the 1.30 screen, and above the stock Spencer wall (1.343). The check's own grid is 1.5 mm, about the sheet's thickness, so I reran it on two finer grids; the drop holds.
- **Checks:** no unexpected failure. The body keeps the prefab's expected failure and its four soft warnings. Voicing hash `ee4d2058d0a3`, unchanged: the sheet is not part of the voicing. *2026-12-09: the voicing hash gained two inputs (the bowl's `bowl_normal_smooth` and the cut's `cut_widen_exit_mm`), so every bowl body has a new hash with the same built voicing: in this document the prefab's `ee4d2058d0a3` reads `688aa1f37671` and the 63.8 cm³ voicing's `5d6c7fc27fa2` reads `fc839fb5cb7b` ([addon_checks/README.md](../addon_checks/README.md)).*
- **Mesh:** one closed chamber, no crossings, under 1% of the sheet's edges folded over 15°. With the bulb down, 1 mm² of the sheet's surface is steeper than the 45° line (the Spencer walls: 252 to 422 mm²). That was measured on the prototype cut of the same chamber, not on the exported body.
- **Clearances:** the sheet's nearest point is 18.6 mm from the labium (keep-out 10 mm). The finger bores over it open 4.3 to 9.3 mm above it; R_index is the closest (5.4 mm bore, 4.3 mm of air).
- **Not the same bores as the control:** the loft is 1.2% longer to give the sheet's volume back, so the finger holes are 0.10 to 0.21 mm smaller and sit 0.35 to 0.46 mm away from the control's. A playing comparison would have to record that.
- **What these numbers do not say:** the lumped pitch model does not see the sheet at all, and the capped mode has every hole closed. The next section looks at the holes open.
- **Thin air:** where the sheet meets the side wall the finger-side channel narrows to about 1 mm (10th percentile of its depth). Loose strands or powder could close it. Only a cut-up print shows that.

[Build report](../addon_checks/chamber-experiments-2026-12-06/P4-bowl-sculpt-grip-75-cone-neck-lean-exp-eclipse-sheet.md)

### The sheet with the holes open

Run on 2026-12-06 with `tools/chamber_sheet_network.py`. It puts the trial's air through the ECAN3 study's cell network: the chamber cut into small cells joined by the air between them, with each open hole and the window as an outlet. Unlike the lumped model, it sees the air having to flow round the sheet. All of it is synthetic.

Three bodies are compared, with one window setting for all (fitted so the control plays A4):

- **Control:** the pockets-only body. Same air volume as the sheet body, its own holes. The lumped model calls the two bodies equally in tune.
- **Sheet:** the trial.
- **Sheet removed:** the trial with the sheet's plastic turned into air and the same holes, the comparison the ECAN3 study made.

Cents are hundredths of a semitone; minus is flat. Each cell gives the two grids (0.8 mm voxels with 3 mm cells / 0.4 mm with 2 mm).

| Note | Hole that opens | Sheet against control | Sheet against sheet removed |
|---|---|---:|---:|
| A4 | none | −11 / −12 | +16 / +13 |
| B4 to F5 | sub1, sub2, R_pinky, R_ring, R_middle | −4 to 0 | +20 to +25 |
| G5 | R_index | −25 / −24 | 0 / −1 |
| A5 | L_ring | −33 / −31 | −7 / −6 |
| B5 | L_middle | −48 / −41 | −19 / −16 |
| C6 | L_index | −47 / −42 | −19 / −17 |
| D6 | L_thumb | −40 / −34 | −11 / −8 |
| E6 | R_thumb | −19 / −15 | +9 / +11 |
| F6 | L_pinky | −22 / −18 | +6 / +9 |

- **Result:** by this model the sheet body plays flat from G5 up, by 24 to 48 cents at G5 to D6, and about 11 cents flat on A4. B4 to F5 stay within 4 cents. The lumped model predicts no difference at all.
- **Why:** the sheet's plastic alone would raise every note by about 25 cents (less air). The air having to flow round the sheet takes that back and more once the larger holes over and beyond it open. The network's own number for the sheet's volume is 2.22 to 2.28 cm³ against 2.38 cm³ built.
- **It matches the Eclipse.** The study found the same pattern for the Eclipse's own walls: +30 cents from the plastic alone, then −8 on the lowest note, and −21 on C6 and D6 ([ECAN3 study, section 5.4](../Analizes_ocarinas/ECAN3_experimental/ECAN3_experimental.md)). That study also found the Eclipse's top holes 1.35 to 2.23 times larger than the lumped model needs, which is how its maker tunes those notes back up.
- **Next mode above the played note:** 2,005 to 2,008 Hz in the control, 1,968 to 1,969 Hz with the sheet and 1,990 to 1,992 Hz with the sheet removed, all holes closed and the window open. With all holes open: 2,419 to 2,426, 2,371 to 2,380 and 2,389 to 2,396 Hz. Removing the sheet raises it by 16 to 22 Hz; the Eclipse's own figures are 31 and 21 Hz.
- **No bypass:** the air takes part evenly in every played note (participation ratio 0.985 or more with the sheet, 0.989 in the control; 1 is perfectly even).
- **What follows:** a body with a sheet cannot take its hole sizes from the lumped model. The holes from R_index up would have to be enlarged with the network, and a calibration print must not carry a sheet: its error would be read as wrong constants (η_w, the window's efficiency, and k_hole, the holes' end correction).
- **Limits:** the network is not calibrated against any recording, here or in the study. Its absolute pitches are off by up to 27 cents on the control itself, so only the differences between bodies are used. The two grids differ by up to 7 cents. The finger-side channel is two to three cells deep. The hole diameters are the kernel's, with k_hole 0.8.

[Network results](../addon_checks/chamber-experiments-2026-12-06/sheet-network.json)

## Run of 2026-12-07: sheet fix, print poses, printable walls, floor, hole sizes

An unattended run on the same prefab (75 cm³, voicing hash `ee4d2058d0a3`, unchanged in every build below). Three independent reviews checked the results (reviewers that got the goal, the pictures, the numbers and the code, not the conclusions); what they found and what was done about it is in each part. All acoustic figures are synthetic. Nothing was sliced or printed.

Terms: a **pocket** is the chamber pushed out round a thumb hole so that only 2.0 mm of plastic is left there. The **bowl** is the scoop cut into the outside round the window. A face **hangs** when, in the print pose, it faces down more than 47° from vertical (the 45° rule plus 2° of tolerance). The **lumped model** is the kernel's sizing model: the chamber as one volume of air and each hole as one opening. The **cell network** is the ECAN3 study's model: the chamber's air cut into cells about 3 mm across, so it sees a wall or a sheet. The **first capped mode** is the chamber's own lowest resonance along its length with every hole closed; the project's screen wants it above 1.30 × F6. The **loft** is the chamber's surface; it is scaled to bring the air back to 75 cm³. **RMS** (root mean square) is the typical size of an error. A **Boolean** is the mesh operation that cuts one solid from another.

### What was wrong with the first sheet, and the fix

The owner saw an artefact behind a thumb hole that reached the outer shell. There were two faults, and the first diagnosis (in the plan of this run) missed the one on the outside.

- **Outside: a raised pad between the left thumb hole and the window.** 0.83 mm high, 21 mm². The bowl keeps 4 mm of plastic over the chamber. On a body without the left wall, the left thumb's pocket runs under the bowl's rim, so the bowl stopped short there and left a pad. The pockets-only control had the same pad, which is why "the outside equals the control's" did not show it. Walled bodies are clean: the wall fills that spot.
- **Fix:** the opt-in key `thumb_patch_bowl_clear`. Under the bowl and its rim the pocket leaves the plastic the bowl needs (6.2 mm), and blends to the 2.0 mm patch wall over 2 mm. The voicing code is not touched. All trials without walls use it. The outside of the control, the sheet body and the floor body is now within 0.03 mm of the walled prefab's, away from the holes. That measure leaves out a 2 mm ring round every hole; measured apart in that ring round both thumb holes, the control and the sheet body are 0.00 mm from the walled prefab (last review, 2026-12-07).
- **Cost of the fix:** the pocket's side toward the window is a step, 4.2 mm high over 2.4 mm (about 60°). The first version was a 75° cliff; the first review found it. The thumb pockets hang 125 mm² on these bodies against 88 mm² on the walled prefab. Only a bowl-shaped rule that knows the bowl's depth at each point would make it gentler; not done.
- **Inside: the sheet's edge crossed two thumb bores.** Looking into R_thumb, 78% of the bore was behind the sheet; 16% of L_thumb. New rule in `partitions.cut_sheet`, judged along each bore's line of sight: a thumb bore is behind the sheet whole, or clear of it. A bore between 5% and 95% covered gets a teardrop bay in the sheet (2 mm clear of the bore, its point toward the tail so it prints without support), or the sheet's bulb end starts later. The build fails if a bore is still partly covered. This changes what the key `chamber_sheet_mm` builds on its own: it is no longer the sheet of 2026-12-06. That is deliberate; no preset and no default build sets the key.
- **On this body:** a bay of 7.4 mm radius round R_thumb, and the bulb end starts 7.6 mm later for L_thumb. Rays straight into both thumb holes reach the chamber roof without touching the sheet (the first review measured this independently).
- **The saw-teeth round the hole rims** in the first blend were shading, not geometry. The review blends now mark sharp edges.
- **Limits of the rule:** it looks along the bore's axis only. From about 30° off that axis the sheet's edge can still be seen deep in the chamber. The 5% and 95% bounds are sampled at 37 points per bore.

| | Eclipse (measured) | First sheet (2026-12-06) | Sheet now |
|---|---:|---:|---:|
| Sheet, plastic | 2,362 mm³ | 2,382 mm³ | 1,913 mm³ |
| Plan | 1,480 mm² (32%) | 1,487 mm² | 1,202 mm² (33%) |
| Air over the sheet, finger side / thumb side | 9.1 / 24.8 cm³ | 9.1 / 24.5 cm³ | 6.9 / 18.6 cm³ (27% / 73%) |
| Holes on the finger side | L_ring, sub_L, R_index, R_middle, sub_R | L_ring, sub1, sub2, R_index, R_middle | sub1, sub2, R_middle, R_index whole; L_ring 73%, L_middle 59% |
| Thumb bores partly behind the sheet | none | R_thumb 78%, L_thumb 16% | none |
| First capped mode / F6 (1.5 / 1.0 / 0.8 mm grids) | – | 1.373 (1,918 / 1,917 / 1,929 Hz) | 1.377 (1,923 / 1,860 / 1,933 Hz) |

- **Checks:** no unexpected failure, 75.003 cm³, thinnest plastic 1.52 mm, 18.6 mm from the labium, no mesh crossings.
- **The 1.0 mm grid figure (1,860 Hz) is a grid effect:** the 1.6 mm sheet is one or two cells thick there. All three stay above the 1.30 screen.
- **Thin air is still there:** where the sheet meets the side wall the finger-side channel is 0.6 mm deep (10th percentile). Strands could close it.

The network on the rebuilt sheet (method as [above](#the-sheet-with-the-holes-open); cents, two grids):

| Note | Hole that opens | Sheet against control | Sheet against sheet removed |
|---|---|---:|---:|
| A4 | none | −9 / −9 | +14 / +12 |
| B4 to F5 | sub1 to R_middle | −4 to 0 | +17 to +20 |
| G5 | R_index | −16 / −16 | +5 / +4 |
| A5 | L_ring | −19 / −19 | +2 / +2 |
| B5 | L_middle | −28 / −26 | −5 / −4 |
| C6 | L_index | −27 / −26 | −4 / −3 |
| D6 | L_thumb | −24 / −21 | 0 / +1 |
| E6 | R_thumb | −12 / −12 | +11 / +12 |
| F6 | L_pinky | −13 / −13 | +9 / +11 |

The smaller sheet does less than the first one (which was 24 to 48 cents flat from G5 to D6), in the same pattern.

### Print poses

`tools/print_pose_study.py` measures, for a built body and a pose, the surface that hangs, split by feature, and how far a hanging face is from a supported edge. Two poses, both standing on the bulb end:

- **Upright:** the body's long axis vertical. This is the pose of the [hand-over](../prompts/handover.md).
- **Leaning:** tipped toward the neck until the neck's mouth end touches the bed. That is 24.1° on every body here (they share one outside). The second review confirmed that the mouth end and the bulb both touch the bed at that angle. More lean is not possible.

Hanging surface in mm², upright / leaning. "Level" is the part within 20° of horizontal, the hardest to print.

| Body | Inside, all | Walls, sheet or floor (level part) | Farthest from support | Thumb pockets | Bores |
|---|---:|---:|---:|---:|---:|
| Pockets only | 396 / 386 | – | – | 125 / 125 | 150 / 145 |
| Stock Spencer walls | 625 / 641 | 276 / 287 (98 / 44) | 5.1 / 6.3 mm | 88 / 102 | 138 / 134 |
| Broad blend | 566 / 579 | 214 / 227 (41 / 30) | 4.3 / 5.2 mm | 90 / 100 | 138 / 134 |
| Patent, 50% | 971 / 1,023 | 647 / 693 (225 / 175) | 7.8 / 7.7 mm | 95 / 98 | 107 / 103 |
| Printable walls (below) | 464 / 492 | 139 / 164 (31 / 37) | 4.4 / 4.5 mm | 65 / 78 | 134 / 130 |
| Eclipse sheet | 381 / 370 | 0 / 1 | 0.2 mm | 123 / 122 | 137 / 133 |
| Floor after the Ocarina of Time | 385 / 370 | 5 / 1 | 0.6 mm | 123 / 123 | 136 / 132 |

The same on every body, with one exception: with the printable walls the voicing surfaces read 127 / 120 mm², because 6 mm² of the ramp's foot hangs inside the zone round the labium.

| | Upright | Leaning |
|---|---:|---:|
| Voicing surfaces, all | 121 | 114 |
| Windway roof and floor | 0 | 0 |
| One side wall of the windway | 105, all of it level | 105, none of it level |
| Window and ramp | 15 | 9 |
| Outside of the neck | 368 | 269 |
| Room under the neck that supports would fill | 7.2 cm³ | 2.0 cm³ |
| Outside of the bulb's foot and the body | 545 | 674 |

- **The lean does not hurt the voicing surfaces.** They hang slightly less (114 against 121 mm²). The windway's roof and floor do not hang in either pose. One side wall of the windway is a bridge 1.2 to 3 mm wide: upright it prints level, leaning it prints at 24°.
- **The lean cuts the neck's support,** from 7.2 to 2.0 cm³ of room under it.
- **The neck is not the only thing that needs support.** The bulb's rounded foot hangs 545 mm² upright and 674 mm² leaning (141 and 159 mm² of it level): the body stands on a point in both poses. It needs a raft or supports under the foot.
- **Crosswise walls hang in both poses; a lengthwise sheet or floor does not.** That is the main difference between the two kinds of wall for printing.
- **Inside, the lean changes little:** a few percent either way.
- **The tuned twins read as their plain bodies** (inside 381 / 370 and 384 / 370). On the tuned floor body the study files 24 mm² of thumb-pocket surface under "walls, sheet or floor" (29 / 16 mm² there, pockets 95 / 106), because its thumb holes are smaller than the control's and the study tells added plastic by its distance from the control's air. The sums are the same; the floor itself does not hang more.
- **Not checked:** nothing was sliced. Layers, bridging and support settings are not in this measure. "Farthest from support" can read too short for a hanging patch that has no supported edge of its own. About 26 mm² of the body's flank is counted with the neck.

[Print-pose results](../addon_checks/chamber-experiments-2026-12-06/print-poses.json)

### Printable Spencer walls

The new option `thumb_partition_underside_deg` makes the wall face toward the bulb (the bed side) a ramp at that angle from the body's axis, instead of the round blend. 45° is the print rule. It accepts 20° up to under 90°, and walls up to 20 mm tall.

Heights from low to the patent's 50%, cut on the saved chamber of the stock trial. These are prototypes of the wall cut alone, not finished bodies, and their air volume is not rebalanced.

| Section blocked | Crest above the labium's level (z), left / right | Plastic, plain / ramp | Walls hanging upright, plain / ramp | Leaning, plain / ramp | First capped mode / F6 (1.0 mm grid), plain / ramp |
|---:|---:|---:|---:|---:|---:|
| 10% | 3.7 / 3.8 mm | 0.77 / 1.01 cm³ | 166 / 85 mm² | 170 / 103 mm² | 1.381 / 1.375 |
| 20% | 6.5 / 6.6 mm | 1.82 / 2.47 cm³ | 296 / 147 mm² | 307 / 173 mm² | 1.350 / 1.349 |
| 30% | 8.9 / 9.0 mm | 3.10 / 4.33 cm³ | 428 / 209 mm² | 450 / 238 mm² | 1.312 / 1.319 |
| 40% | 11.1 / 11.3 mm | 4.60 / 6.57 cm³ | 556 / 272 mm² | 584 / 308 mm² | 1.268 / 1.280 |
| 50% | 13.2 / 13.5 mm | 6.34 cm³ / – | 672 mm² / – | 713 mm² / – | 1.207 / – |

- **The second column is the crest's level, not the wall's height.** The chamber's floor lies 0.9 to 1.9 mm below the labium's level under these walls, so the walls are that much taller: 8.4 / 7.5 mm at 20% (the table below).
- **This table has no tracked evidence.** It was made with a scratch script on the saved chamber and its files were not kept. Only the 20% row with the ramp was built as a body (`spencer-printable`).
- **The ramp halves the hanging surface at every height.** It costs about 35% more plastic for the same blocking.
- **Height costs the mode margin either way:** from 30% blocked the first capped mode is near or under the 1.30 screen.
- **Faults in the prototypes:** the 40% ramped cut has 247 crossing triangles. The 50% ramped wall was refused: the wall solver probed a wall taller than the ramp's room. The solver no longer probes past that room (fixed after the second review); the 50% ramped wall was not run again.
- **What still hangs** is where the ramp is cut short: by the left thumb's bore on the left wall, and by the labium's keep-out on the right wall. Both sit on the bed side of their wall.

The trial `spencer-printable` is the 45° ramp on walls that block 20% of the section each (the stock walls block 17.8% and 22.1%). A first build kept the stock walls' volume instead; the ramp's extra plastic then made the walls 1.1 mm lower and they blocked 22% less section. The second review pointed out that blocking the section is the wall's job, so the trial fixes the blocking and lets the chamber's loft give the volume back.

| | Stock walls | Printable walls |
|---|---:|---:|
| Height, left / right | 7.8 / 7.7 mm | 8.4 / 7.5 mm |
| Section blocked, left / right | 17.8% / 22.1% | 20.0% / 20.0% |
| Plastic | 1.82 cm³ | 2.50 cm³ |
| Walls hanging, upright / leaning | 276 / 287 mm² | 139 / 164 mm² |
| Level part | 98 / 44 mm² | 31 / 37 mm² |
| Farthest from support | 5.1 / 6.3 mm | 4.4 / 4.5 mm |
| First capped mode / F6 (1.5 / 1.0 / 0.8 mm grids) | 1.343 | 1.343 (1,877 / 1,870 / 1,889 Hz) |
| Right wall to the labium (keep-out 10 mm) | 11.9 mm | 10.5 mm |
| Checks | no unexpected failure | no unexpected failure, thinnest plastic 1.83 mm |

The network, each walled body against the pockets-only control (cents, two grids):

| Note | Stock walls | Printable walls |
|---|---:|---:|
| A4 | −13 / −11 | −14 / −14 |
| B4, C5 | −13 to −10 | −14 to −11 |
| D5 to C6 | −5 to +1 | −6 to −1 |
| D6 | −9 / −8 | −12 / −11 |
| E6, F6 | −7 to −6 | −11 to −7 |

- **The Spencer walls themselves flatten both ends of the scale by this model,** by 6 to 13 cents (stock) and 7 to 14 cents (printable) against the same body without walls. The lumped model sees none of it. This matters for the calibration print, which is the walled prefab ([hand-over](../prompts/handover.md), decision 8).
- **The printable walls are 0 to 4 cents further off than the stock walls,** because they are bulkier.
- **Not checked:** the ramp's 5 mm² of foot within the labium's zone is outside the keep-out (10.5 mm), but only a print shows whether it disturbs the jet. The remaining 139 mm² of hanging wall has not been sliced.

[Build report](../addon_checks/chamber-experiments-2026-12-06/P4-bowl-sculpt-grip-75-cone-neck-lean-exp-spencer-printable.md) · [Network, stock walls](../addon_checks/chamber-experiments-2026-12-06/spencer-network.json) · [Network, printable walls](../addon_checks/chamber-experiments-2026-12-06/spencer-printable-network.json)

### A floor after the Ocarina of Time

`partitions.cut_sheet` has three new options, opt-in through code-only keys: `chamber_sheet_follow` (the sheet lies at one share of the chamber's depth everywhere, so it curves with the chamber), `chamber_sheet_edge_gap_mm` (the free edge follows the far wall at this distance) and `chamber_sheet_clear` (thumb holes that get an opening even where the sheet would cover them whole). The trial `oot-floor` is the pockets-only prefab with such a floor.

| | Ocarina of Time v3 (measured) | Trial `oot-floor` |
|---|---:|---:|
| Chamber air | 63.4 cm³ | 75.0 cm³ |
| Thickness | 0.80–0.85 mm | 0.80 mm |
| Length | 84 mm | 78.5 mm (30 mm before the labium to 48.5 mm past it) |
| Out of flat | 12.6 mm (twisted) | 2.1 mm (it follows the chamber's depth, smoothed) |
| Share of the chamber's plan | 41% (1,690 mm²) | 63% (2,295 mm²) |
| Plastic | 1,714 mm³ | 1,986 mm³ |
| Opening beyond the free edge | 7.5 mm (4.6–12.8) | 7.4 mm (7.2–7.5, measured at the floor's height on the build before the last one; the edge's plan has not changed since) |
| Air over the floor, finger side / thumb side | 13.7 / 18.5 cm³ (43% / 57%) | 23.6 / 31.3 cm³ (43% / 57%) |
| Air depth, finger side / thumb side (median) | 8.7 / 11.7 mm | 10.9 / 14.5 mm |
| Holes in front of the floor | eight (all but R_ring and R_pinky) | the same eight, each whole |
| Behind the floor | the window and L_thumb | the window, L_thumb and R_thumb |
| Right thumb | a tube through a lens-shaped opening | opens behind the floor, no tube |
| Tail end | thickens to 2.1–2.5 mm | not built |

- **Checks:** no unexpected failure, 75.002 cm³, one closed chamber, no mesh crossings. First capped mode 1.381 × F6 (1,929 / 1,937 / 1,938 Hz on the three grids). 15.8 mm from the labium.
- **Thinnest plastic 0.74 mm,** at the floor's rounded free edge (the check's limit is 0.40 mm, one extrusion line). A 0.8 mm floor is two lines of a 0.4 mm nozzle; its edge is one. The 1.2 mm fallback was not built because no check failed.
- **Printing:** 5 mm² of the floor hangs upright and 1 mm² leaning. It prints as a standing wall.
- **Surface:** the floor is built from the chamber's depth in columns 1.5 mm apart, averaged over about 5 mm. A first version averaged over half that and showed the thumb pockets as stepped dimples in the floor; the review picture of the present one is smooth. 1.3% of its edge length folds more than 5°, nearly all at the rounded free edge.
- **Where it is not the measured floor:** it covers 63% of the plan, not 41%. This chamber's plan is smaller (3,620 against 4,150 mm²) and its holes sit further apart along the body, so a floor under the same eight holes is a larger share. It is nearly flat where the real one is twisted. The right thumb has no tube.

**The first attempt had an opening round the right thumb, and was replaced.** It was 14.8 mm wide (about 200 mm²), through the middle of the floor. Both index holes looked through it (R_index 38% over the floor, L_index 24%), so only six holes were in front. The second review pointed out that the real instrument's floor is nearly closed there, because the thumb's tube fills the lens. By the network that floor did little: A4 12 cents flat against the same body without it, and no flattening at the top. It also made the body's surface one handle more complex (a handle is a hole through the solid, like a cup's); the topology check now expects one more handle per opening the sheet's plan counts, and `cut_sheet` refuses a sheet whose mesh has a different number of openings than its plan. The trial now covers the right thumb whole.

**Two builds failed for an unrelated reason.** The closed floor ending 50 mm past the labium left three crossing sliver triangles on the outside at the neck's root, and the topology check refused it. Ending at 49 mm built clean, until the smoother floor: then two slivers (0.001 mm² each) crossed on the neck, 40 to 56 mm from the chamber, while the tuned twin with the same floor built clean. Ending at 48.5 mm builds clean for both. It is an accident of the Boolean that joins the neck, not of the floor: a change of a few hundredths of a millimetre anywhere moves it. It can happen to any body, the check catches it, and it is not fixed.

The network (cents, two grids). The last column is the study's figure for the real Ocarina of Time, floor present against floor removed.

| Note | Hole that opens | Floor against control | Floor against floor removed | Real instrument, present against removed |
|---|---|---:|---:|---:|
| A4 | none | −41 / −40 | −18 / −18 | −46 |
| B4 to F5 | sub1 to R_middle | −16 to −6 | +7 to +15 | −25 to +14 (low and middle notes) |
| G5 | R_index | −14 / −15 | +8 / +7 | |
| A5 | L_ring | −17 / −19 | +4 / +3 | |
| B5 | L_middle | −37 / −37 | −14 / −14 | |
| C6 | L_index | −43 / −42 | −20 / −19 | |
| D6 | L_thumb | −35 / −32 | −10 / −8 | −20 |
| E6 | R_thumb | −9 / −9 | +15 / +16 | |
| F6 | L_pinky | −10 / −9 | +14 / +15 | −63 (their F6 hole is the right thumb, through the tube) |

- **Result:** by this model the floor makes A4 about 40 cents flat and B5 to D6 32 to 43 cents flat against the control. That is about twice the Eclipse sheet's effect.
- *(2026-12-07, later: superseded. Under one analysis for both, it does not; see [the equal analysis](#the-same-analysis-on-the-ecan3-ocarina-of-time-and-on-our-floor).)* **It behaves like the real floor at the low end and in the upper middle,** less strongly: A4 −18 against −46, D6 −9 against −20. The plastic alone would raise every note by 23 cents; the air having to pass round the floor takes back more than that.
- **It does not at the top.** Their top note opens the right thumb through a tube in the floor. Ours opens the left pinky, in front of the floor.
- **A4 cannot be put right by the holes.** It has none: only a smaller chamber or a larger window raises it. The window is voicing and was not touched. About 3.5 cm³ less air would raise it by 40 cents (pitch goes with the square root of the volume); not built.
- **Limits:** as for the sheet. On the 0.8 mm grid the floor is one cell thick; the two grids agree within 3 cents, so it does not leak there.

[Floor network results](../addon_checks/chamber-experiments-2026-12-06/oot-floor-network.json) · [Build report](../addon_checks/chamber-experiments-2026-12-06/P4-bowl-sculpt-grip-75-cone-neck-lean-exp-oot-floor.md)

### The floor at the Ocarina of Time's own volume (63.8 cm³), 2026-12-07

The 75 cm³ floor sits in a chamber 18% larger than the ECAN3 Ocarina of Time's (63.8 cm³). The owner asked for the like-for-like trial. `--volume 63.8` builds the same recipe at that volume, the floor's ends scaled with the body's length, with its own plain control.

- **A new voicing, never reviewed or measured.** The kernel sizes the window from the volume: 8.89 × 7.18 mm, hash `5d6c7fc27fa2` (the prefab: `ee4d2058d0a3`). The owner approved this for the trial on 2026-12-07.
- **Result: the floor does the same at this size.** Against its own control (0.8 / 0.4 mm grid): A4 −39 / −38 cents, B4 to A5 −6 to −18, B5 −33 / −30, C6 −38 / −36, D6 −29 / −27, E6 and F6 −7 to −9. At 75 cm³ these were −41 / −40, −6 to −19, −37, −43 / −42, −35 / −32, −9 to −10.
- **So the smaller chamber does not cure the flat A4.** The window shrinks with the volume and the plain body is back on pitch; the floor then takes the same 40 cents. A floor body needs a window or volume sized with the floor in place, which the lumped model cannot do.
- **Geometry:** floor 2,038 mm² in plan (63%), 1.76 cm³, air 43% / 57%, 15.0 mm from the labium, no opening through it. Air 63.802 cm³. First capped mode 2,026 Hz, 1.450 × F6 (control 2,063 Hz, 1.477).
- **Hands:** every length is 0.927 of the 80 cm³ template (0.979 at 75 cm³). Finger pitch falls to 15.9 to 16.8 mm (range 16.5 to 20.5) and hand span to 46.7 / 47.4 mm (range 50 to 60): two soft warnings, one of them new. Hole limits pass.
- **Not clean:** the control fails `topology` with 2 crossing triangles, the neck's Boolean accident again. Its air mesh is whole and is all the network reads; it was not rebuilt. The floor body has no unexpected failure.
- **Not done:** no tuned twin, no print-pose study, no review blend. Shortcut in the recipe: the chamber's length is taken to go with the cube root of the volume.

[Network results at 63.8 cm³](../addon_checks/chamber-experiments-2026-12-06/oot-floor-v638-network.json)

#### The same analysis on the ECAN3 Ocarina of Time and on our floor

The owner's question was whether our floor behaves like the Ocarina of Time's. `tools/chamber_floor_equal_analysis.py` puts both through one analysis: the cell network with cells of 2 mm, the window set so that the body with its floor plays A4, every hole at the same k_hole (0.938, the value the study fitted for the Ocarina of Time), and each note compared with the same body with its floor turned into air. Cents, floor present minus floor removed:

| Note | ECAN3 Ocarina of Time (63.8 cm³) | Our floor at 63.8 cm³ | Our floor at 75 cm³ |
|---|---:|---:|---:|
| A4 | −50 | −16 | −20 |
| B4 | −29 | +6 | +4 |
| C5 | −17 | +9 | +7 |
| D5 | +5 | +13 | +11 |
| E5 | +12 | +14 | +13 |
| F5 | +11 | +15 | +13 |
| G5 | 0 | +10 | +9 |
| A5 | +10 | +10 | +8 |
| B5 | +3 | −2 | −6 |
| C6 | −10 | −6 | −11 |
| D6 | −29 | +1 | −3 |
| E6 | +1 | +18 | +18 |
| F6 | −71 | +18 | +16 |
| Next resonance, all holes closed | 1,487 Hz (1.06 × F6) | 2,087 Hz (1.49 × F6) | 1,980 Hz (1.42 × F6) |
| Window conductance the network needs for A4 | 11.8 mm | 4.3 mm | 5.1 mm |

- **It does not behave the same.** Our floor is a much weaker barrier. It matches the Ocarina of Time only from D5 to C6. At the low end it does a third of the real floor's work (A4 −16 against −50) and it does not flatten B4 and C5 at all. At D6 and F6 it does nothing like it.
- **The clearest sign is the next resonance.** The real floor pulls it down to 1,487 Hz, just above the top note. Ours leaves it at 2,087 Hz. The real floor makes the air travel a long folded path; ours does not.
- **Volume is not the reason.** Our floor reads nearly the same at 63.8 and at 75 cm³.
- **The floor's own shape is not the reason (three more trials at 63.8 cm³, same analysis).** The real floor leans: it lies at 77% of the depth from the thumb face at its attached edge and at 52% at its free edge (measured on the mesh; it is not twisted along its length). Ours is 2,038 mm² in plan against the real 1,689 mm², with the same reach and length; it covers 63% instead of 41% because the seed body has less plan for the same air.

| Trial (cents, floor present minus removed) | A4 | B4 | C5 | B5 | C6 | D6 | F6 | Next resonance |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| ECAN3 Ocarina of Time | −50 | −29 | −17 | +3 | −10 | −29 | −71 | 1,487 Hz |
| `oot-floor` | −16 | +6 | +9 | −2 | −6 | +1 | +18 | 2,087 Hz |
| `oot-floor-lean` (the real lean, −0.0078 of the depth per mm across) | −15 | +7 | +10 | −2 | −6 | +1 | +18 | 2,087 Hz |
| `oot-floor-open` (right thumb clear of the floor, edge gap 12 mm: 1,508 mm², 46%) | −10 | +6 | +7 | +8 | +8 | +8 | +15 | 2,095 Hz |
| `oot-floor-lean-open` (both) | −11 | +5 | +6 | +8 | +8 | +8 | +15 | 2,095 Hz |

- **Reading:** the lean changes nothing (1 cent). The smaller, open floor is a weaker barrier still, further from the real one. What is left is the body: the Ocarina of Time's chamber is a thin crescent (19.5 mm deep at the floor, 4,150 mm² in plan), so its air lies far from the window along shallow channels. The seed body is rounder and deeper (3,258 mm² in plan), and its air stays near the window whatever the floor. Not tested: a thinner, longer body.
- **State of the three builds:** `oot-floor-lean` and `oot-floor-lean-open` have no unexpected failure; `oot-floor-open` fails `topology` (the neck's Boolean accident), its air mesh is whole. New option `chamber_sheet_lean_per_mm` (code-only, with `chamber_sheet_follow`).
- **Other differences, not tested:** their top note opens the right thumb through a tube in the floor; ours opens the left pinky in front of it.
- *(2026-12-07, later.)* The two tables above compare notes, and from A5 up the two instruments open different holes on the same note. Compared hole by hole, the floors agree within 10 cents on most holes; the right thumb (−71 against +18) and the low end carry the gap. See [doc 15, section 3](15-internal-geometry-plan.md#3-the-floor-against-the-real-one-hole-by-hole).
- **Against pitch the comparison says little.** The real, tuned instrument reads up to 36 cents off by this network (its known miss). Ours reads within 25 cents at the k_hole its holes were sized for (0.8), and 7 to 86 cents flat at 0.938, as any body sized at 0.8 would.
- **Limits:** the Ocarina of Time's cells come from 0.3 mm voxels and ours from 0.4 mm; cells of 3 mm give the same within 2 cents on both. At k_hole 0.8 our columns change by at most 7 cents. In the study "floor removed" turns all 1.72 cm³ of free wall into air, of which the floor is 1.71. The network is not calibrated against any recording.

[Ocarina of Time results](../addon_checks/chamber-experiments-2026-12-06/floor-equal-ecan-oot.json) · [our floors](../addon_checks/chamber-experiments-2026-12-06/floor-equal-ours.json)

### Hole sizes from the network

The lumped model that sizes the holes does not see a sheet or a floor. This step resizes the holes with the cell network, as extra trials `eclipse-sheet-tuned` and `oot-floor-tuned`.

- **How:** a code-only key `note_offsets_cents` (note → cents) reaches the kernel's sizing as `[hole_rules].note_offsets_cents`. Each hole is then sized for its note's pitch plus the offset. The offset is what the network says the body is flat by, against the pockets-only control. Build, run the network, add what is left to the offsets, build again. No rule file sets the key, and the kernel's default is unchanged.
- **How good the network is:** the study ran it on the two ECAN3 instruments, which are tuned. With the window and one hole constant fitted per instrument it misses their scales by 20 cents RMS (Ocarina of Time, worst note 37) and 35 cents RMS (Eclipse, worst note 78). These are read from the study's stored results; the network was not run on them again. Here only differences between two bodies of one voicing are used, which should be better than that, but nothing proves it.
- **The tuned twins are aimed at the control, not at pitch.** By the network the control itself reads 16 cents flat to 23 cents sharp against the scale (with its window set so that A4 is exact). The lumped model that sized it says it is in tune. The two models disagree by that much on a plain chamber, and only a print can say which is right.

| | Eclipse sheet, tuned | Ocarina of Time floor, tuned |
|---|---:|---:|
| Rounds | 1 | 2 |
| Notes B4 to F6 against the control, 0.8 mm / 0.4 mm grid | within 3.9 / 2.2 cents | within 4.4 / 0.8 cents |
| A4 (no hole to resize) | −9 cents | −41 / −40 cents |
| Largest offsets asked | B5 +26, C6 +26, D6 +21 | C6 +48, B5 +42, D6 +34 |
| Holes that grow most (print diameter) | R_index 5.42 → 5.71, L_middle 7.45 → 7.78 mm | L_middle 7.44 → 8.25, L_index 5.16 → 5.56 mm |
| R_thumb (print diameter) | 10.81 → 10.53 mm | 10.81 → 10.01 mm |
| Hole limits | print pass; nominal R_thumb 12.30 mm over the 12 mm pad limit (the prefab's expected failure, 12.64 mm before) | print and nominal both pass |
| Checks | no unexpected failure | no unexpected failure |

- **Result:** by the model, both bodies can be brought back within 5 cents of the control on every note that has a hole, with changes of at most 0.8 mm in diameter. No hole passes a limit; the right thumb gets smaller.
- **A4 stays flat,** by 9 cents with the sheet and 40 cents with the floor. A tuned floor body at 75 cm³ matches the control from B4 up and is 40 cents flat on its lowest note. It needs a smaller chamber first (about 3.5 cm³ less), and then its holes sized again. That was outside this run: the trials are fixed at 75 cm³.
- **The check against the ECAN3 makers does not confirm the model.** Their top holes have 1.35 to 2.23 times the conductance (how easily air passes) the lumped model needs. The network asks for 0.91 to 1.15 times on our two bodies. Three readings are possible. The makers enlarged their holes for reasons this model does not hold (the network is also 78 cents off on one Eclipse note). Or part of their ratio is the hole constant: it is worked out with k_hole 0.8, and the same study fits 0.90 to 1.05 on those instruments, so their holes look too large at 0.8 with or without a sheet. Or the network underestimates what a sheet does; then the tuned holes here are still too small and the bodies will play flat at the top. The comparison cannot tell these apart.
- **What follows:** the tuned twins are the model's best guess, not tuned instruments. Each report says in its options that the holes are aimed off pitch. Neither is a body for a calibration print.

[Tuned sheet network](../addon_checks/chamber-experiments-2026-12-06/eclipse-sheet-tuned-network.json) · [Tuned floor network](../addon_checks/chamber-experiments-2026-12-06/oot-floor-tuned-network.json)

### Review blends

Each trial folder in `addon_out/` has `<body id>-review.blend`: five pieces in the owner's frame (the whole body, the finger deck lifted off, a cut across, a cut along, the chamber air), and two pieces standing as on the printer, upright and leaning, with the hanging faces in red. Pictures of the same are beside it (`-review-*.png`, `-pose-*.png`). Written by `tools/chamber_trial_blend.py`.


## Volume bypass

Hickman's design places a vent at the entrance to a downstream chamber. I built four 75 cm³ bench coupons with the same outer footprint, port pattern and main feed. The control puts the pocket's air into the main chamber. The other trays vary pocket volume or the passage into it. Each tray and lid passed a check after export as one closed STL solid. The capped air meshes are within 0.001 cm³ of 75 cm³. The small port excites the chamber for a sweep. The five scale vents raise the test frequency toward F6 and the separate junction vent switches the pocket condition. [Pure Ocarinas bypass proposal](https://pureocarinas.com/ocarina-chamber-shape-range-chamber-volume-bypassing)

| Coupon | Pocket air including half the passage | Pocket passage | Pocket pressure / main, all vents open | First capped mode, 1.0 / 0.9 mm grids |
|---|---:|---:|---:|---:|
| Control | 0 cm³ | — | — | 2,633 / 2,636 Hz |
| Wide | 1.5 cm³ | 11 × 9 mm | 0.52 | 1,945 / 1,921 Hz |
| Restricted | 1.5 cm³ | 4.5 × 4 mm | 0.84 | 1,589 / 1,641 Hz |
| Small wide | 1.0 cm³ | 11 × 9 mm | 0.47 | 2,090 / 2,123 Hz |

At the highest vent setting, the synthetic model predicts the clearest pressure drop in the 1.0 cm³ pocket. The restricted passage puts the predicted pocket resonance closer to the upper notes, where pressure rises on the pocket side. The wide and small-wide meshes also clear the project's capped-mode screen of 1.30 × F6 on both grids. An earlier 6 × 5 mm main feed put both pocketed cases below that margin. The revised coupons use an 8 × 7 mm feed and an 11.5 mm junction vent.

The ECAN3 cell network on the exported air geometry gives the same ordering on both voxel grids. With the junction vent open, the pocket-to-main pressure ratio is 0.33–0.35 for small-wide, 0.36–0.37 for wide and 0.51–0.56 for restricted. With that vent closed, the same ratios rise above one at the high setting. The models agree on the ranking and give different absolute pressures.

Print the **control** and **small-wide** trays open side up and one lid flat. Seal the lid to the tray all the way around. Sweep through the 6.8 mm port at the same drive level with the five scale vents closed, then open. At the open-scale setting repeat with the 11.5 mm junction vent sealed and open. Compare the junction vent's change in resonance between trays. The cell model predicts +73–78 Hz in the control and +101–103 Hz in small-wide. A direct test of pocket pressure needs sealed probes through a second lid over the main chamber and pocket. Keep the plain lid for the first sweep. These coupons characterize passive acoustics. Tone and overblowing need tests on a body with a jet and labium.

## Reproduce and resume

[The internal geometry handover](../prompts/internal-geometry-handover.md) tracks each task. Run these from the repository root with the 2.0 mm print floor in `params/alto_c_12hole.toml`. The default outputs stay under `addon_out/`.

```bash
export OCARINA_PYTHON="$PWD/.venv/bin/python"
for case_id in pockets spencer spencer-refined spencer-wide-flanks patent50; do
  blender -b --factory-startup --python-exit-code 1 \
    --python tools/prototype_cone_neck.py -- --chamber-trial "$case_id"
done
blender -b --factory-startup --python-exit-code 1 --python tools/compare_chamber_trials.py
blender -b --factory-startup --python-exit-code 1 \
  --python tools/prototype_cone_neck.py -- --chamber-trial eclipse-sheet
```

The sheet trial is not in the wall comparison; its numbers are in its own build report and `cone-neck-checks.json`. The cell network on the sheet trial needs the `pockets` and `eclipse-sheet` builds and writes `addon_out/chamber-experiments-2026-12-06/sheet-network.json`:

```bash
.venv/bin/python tools/chamber_sheet_network.py
```

The run of 2026-12-07: the trials, then the network, the print poses and the review blends for each. The network writes `<name>-network.json` and needs the `pockets` build; the pose study also needs the `spencer` build (its outside is the reference).

```bash
for case_id in pockets eclipse-sheet oot-floor spencer-printable eclipse-sheet-tuned oot-floor-tuned; do
  blender -b --factory-startup --python-exit-code 1 \
    --python tools/prototype_cone_neck.py -- --chamber-trial "$case_id"
done
for case_id in eclipse-sheet oot-floor spencer spencer-printable eclipse-sheet-tuned oot-floor-tuned; do
  .venv/bin/python tools/chamber_sheet_network.py --body "$case_id"
done
blender -b --factory-startup --python-exit-code 1 --python tools/print_pose_study.py -- \
  pockets spencer spencer-wide-flanks patent50 spencer-printable eclipse-sheet oot-floor \
  eclipse-sheet-tuned oot-floor-tuned --pictures
blender -b --factory-startup --python-exit-code 1 --python tools/chamber_trial_blend.py -- \
  pockets eclipse-sheet oot-floor spencer-printable eclipse-sheet-tuned oot-floor-tuned
# the floor at 63.8 cm3 against the ECAN3 Ocarina of Time (a trial voicing)
for case_id in pockets oot-floor oot-floor-lean oot-floor-open oot-floor-lean-open; do
  blender -b --factory-startup --python tools/prototype_cone_neck.py -- --chamber-trial "$case_id" --volume 63.8
done
.venv/bin/python tools/chamber_sheet_network.py --body oot-floor-v638 --control pockets-v638
.venv/bin/python tools/chamber_floor_equal_analysis.py oot
.venv/bin/python tools/chamber_floor_equal_analysis.py \
  oot-floor-v638,oot-floor-lean-v638,oot-floor-open-v638,oot-floor-lean-open-v638,oot-floor 0.938
```

The merged wall comparison is in `addon_out/chamber-experiments-2026-12-06/wall-comparison.json`.

```bash
.venv/bin/python tools/chamber_bypass_coupon.py
blender -b --factory-startup --python-exit-code 1 --python tools/chamber_bypass_coupon.py -- --meshes
coupon_out=addon_out/chamber-experiments-2026-12-06/bypass-coupons
for case_id in control wide restricted small-wide; do
  .venv/bin/python ocarina_addon/cavity_mode_solver.py \
    "$coupon_out/P4-bypass-75-$case_id-air-capped.stl" --grid 1.0 0.9 \
    --json "$coupon_out/$case_id-voxel-modes.json"
done
```

These need trimesh and scikit-image (in `.venv` since 2026-12-06) and the cached Stage 1 meshes. Output goes to a separate trial folder. The last command measures the walls as sheets.

```bash
python tools/chamber_bypass_coupon.py --network-grid 1.0 0.9
for model in v0n3 oot eclipse; do
  python Analizes_ocarinas/ECAN3_experimental/tools/analyze_model.py "$model" \
    --mode-comparison "addon_out/chamber-experiments-2026-12-06/ecan3-$model-modes.json"
done
python Analizes_ocarinas/ECAN3_experimental/tools/measure_walls.py oot eclipse
```
