# Chamber experiments

Run on 2026-12-06 on the 75 cm³ cone-neck prefab and on matching passive test pieces. Geometry figures come from CAD. All acoustic results in this record are synthetic and pre-calibration.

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
- **The add-on could build neither** when these were measured: `partitions.py` made crosswise walls beside the thumb holes only. Since later on 2026-12-06 it builds an Eclipse-style sheet as a trial (next section). The Ocarina of Time floor is not built.
- **Printing:** with the body on its bulb end a lengthwise sheet prints as a vertical wall, with no overhang of its own. No orientation has been sliced.

### Sheet trial on the prefab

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
- **Checks:** no unexpected failure. The body keeps the prefab's expected failure and its four soft warnings. Voicing hash `ee4d2058d0a3`, unchanged: the sheet is not part of the voicing.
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
