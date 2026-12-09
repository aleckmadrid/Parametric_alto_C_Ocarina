# Internal geometry handover

Written 2026-12-06, extended 2026-12-07, rewritten in full on 2026-12-07 after the floor comparison. It covers every experiment on what goes inside the chamber: crosswise thumb walls, a lengthwise sheet, a floor after the Ocarina of Time, the print pose, and the bypass coupons.

**2026-12-08:** a night run added 19 trial bodies (tubes, right thumb passages, bypass, a thinner body, a 30% ramped wall) and three trial keys (`hole_tubes_mm`, `chamber_bypass`, `sheet_passages`). They are not listed below: see the [night report](../docs/generated/night-run-2026-12-08.md) and [doc 15, section 7](../docs/15-internal-geometry-plan.md#7-findings-of-the-night-run-of-2026-12-08).

**Nothing here has been printed, sliced or measured.** Every acoustic figure is synthetic and pre-calibration. The main [handover](handover.md) owns the print sequence and every open decision ([section 4](handover.md#4-open-decisions-the-owners): decisions 8, 17, 18, 19, 20 and 21 belong to this track). This file does not repeat them.

## 1. Where the track stands

- **Fifteen trial bodies are built**, each with a review blend (section 3). Thirteen pass their checks; two fail the mesh check for a reason outside the chamber (section 6).
- **Crosswise walls (Spencer, patent):** they build and keep the resonance margin up to about 30% of the section blocked. Their undersides hang in both print poses. A wall with a 45° ramp (`spencer-printable`) halves the hanging surface.
- **Lengthwise sheet and floor:** they print standing with almost nothing hanging (at most 5 mm²). By the cell network they flatten the upper notes by 16 to 43 cents, which the kernel's own model cannot see.
- **The floor does not behave like the real Ocarina of Time's.** Under one analysis for both, ours is a much weaker barrier. Volume, the real floor's lean and a smaller floor do not close the gap. What is left is the seed body's shape (section 4.5). This is the newest finding and the one most likely to redirect the track.
- **Review and plan, 2026-12-07 ([doc 15](../docs/15-internal-geometry-plan.md)).** Compared hole by hole, not note by note, our floor agrees with the real one within 10 cents on most holes. The gap sits on the right thumb (−71 against +18 cents), which on the real instrument opens through the floor, and on the low end. The Spencer and patent walls are one device; the printable wall is the one to keep. Next steps and their gates are in doc 15, section 5.
- **Print pose:** leaning 24° until the neck touches the bed spares most of the support under the neck and does not hurt the windway or labium. The bulb's foot needs a raft or supports in both poses.
- **The network that all of this rests on is not calibrated** against any recording (section 6).

## 2. Terms

- **Capped mode**: the first resonance of the chamber air alone, with every hole and the window closed. The desk screen asks for 1.30 × F6 or more. The 1.30 margin is a guess.
- **Section blocked**: the share of the chamber's cross-section that a wall fills at its own position.
- **Loft**: the chamber volume before pockets and walls are cut. A trial that adds or removes air changes the loft to hold the air at 75 cm³.
- **Bypass**: a side pocket of air with a vent at its entrance (the junction vent). Opening the vent is meant to take the pocket out of the sounding volume.

- **Lumped model**: the kernel's sizing model. The chamber is one volume of air and each hole one opening. It cannot see a wall.
- **Cell network**: the ECAN3 study's model. The chamber's air is cut into cells 2 to 4 mm across, so the air has to flow round a wall. It is the only tool here that sees internal geometry with the holes open.
- **Control**: the same body with thumb pockets and no walls (`pockets`), at the same air volume.
- **Floor removed**: the same body with its sheet's or floor's plastic turned into air and the same holes.
- **Hangs**: in the print pose, a face that looks down more than 47° from vertical (the 45° rule plus 2° of tolerance).
- **Voicing hash**: a 12-character fingerprint of the window, windway and labium. A new hash is a voicing that has never been measured.
- **k_hole**: the end correction of a hole (how much longer the air column in a hole acts than the hole is). The kernel sizes print holes at 0.8. Only a print can measure it.
- **Next resonance**: the second resonance of the chamber with its window open, by the cell network. It should stay well above the top note, F6 (1,397 Hz).

## 3. The trial bodies

All share the `P4-bowl-sculpt-grip` cone-neck prefab recipe, the 3.4 mm test subhole gap and the 2.0 mm print floor. The 75 cm³ bodies carry voicing hash `ee4d2058d0a3`. The 63.8 cm³ bodies carry **`5d6c7fc27fa2`, a trial voicing** (window 8.89 × 7.18 mm): the kernel sizes the window from the volume. The owner approved it for these trials on 2026-12-07; it is not a candidate for print. *(2026-12-09: the voicing hash gained two inputs, the bowl's `bowl_normal_smooth` and the cut's `cut_widen_exit_mm`; with the same built voicing the 75 cm³ bodies now read `688aa1f37671` and the 63.8 cm³ bodies `fc839fb5cb7b`; [addon_checks/README.md](../addon_checks/README.md).)*

Each body's folder is `addon_out/P4-bowl-sculpt-grip-75-cone-neck-lean-exp-<name>/`. It holds the STL, the air meshes, the build report (`.md`), `cone-neck-checks.json`, the review blend and its pictures.

| Trial | Volume | Inside | Checks | Review |
|---|---|---|---|---|
| `pockets` | 75 | thumb pockets, no walls (the control) | pass | [blend](../addon_out/P4-bowl-sculpt-grip-75-cone-neck-lean-exp-pockets/P4-bowl-sculpt-grip-75-cone-neck-lean-exp-pockets-review.blend) |
| `spencer` | 75 | stock Spencer walls, 17.8% / 22.1% of the section | pass (build of 2026-12-06, before the outside-pad fix) | [blend](../addon_out/P4-bowl-sculpt-grip-75-cone-neck-lean-exp-spencer/P4-bowl-sculpt-grip-75-cone-neck-lean-exp-spencer-review.blend) |
| `spencer-refined` | 75 | narrow blend | pass (2026-12-06) | [blend](../addon_out/P4-bowl-sculpt-grip-75-cone-neck-lean-exp-spencer-refined/P4-bowl-sculpt-grip-75-cone-neck-lean-exp-spencer-refined-review.blend) |
| `spencer-wide-flanks` | 75 | broad blend, 15.4% / 19.2% | pass | [blend](../addon_out/P4-bowl-sculpt-grip-75-cone-neck-lean-exp-spencer-wide-flanks/P4-bowl-sculpt-grip-75-cone-neck-lean-exp-spencer-wide-flanks-review.blend) |
| `patent50` | 75 | the patent's 50% walls | pass; resonance margin 1.177, under the 1.30 screen (2026-12-06) | [blend](../addon_out/P4-bowl-sculpt-grip-75-cone-neck-lean-exp-patent50/P4-bowl-sculpt-grip-75-cone-neck-lean-exp-patent50-review.blend) |
| `spencer-printable` | 75 | walls with a 45° ramp on the bed side, 20% / 20% | pass | [blend](../addon_out/P4-bowl-sculpt-grip-75-cone-neck-lean-exp-spencer-printable/P4-bowl-sculpt-grip-75-cone-neck-lean-exp-spencer-printable-review.blend) |
| `eclipse-sheet` | 75 | lengthwise sheet, 1.6 mm, 33% of the plan, air 27% / 73% | pass | [blend](../addon_out/P4-bowl-sculpt-grip-75-cone-neck-lean-exp-eclipse-sheet/P4-bowl-sculpt-grip-75-cone-neck-lean-exp-eclipse-sheet-review.blend) |
| `eclipse-sheet-tuned` | 75 | the sheet, holes resized by the network | pass | [blend](../addon_out/P4-bowl-sculpt-grip-75-cone-neck-lean-exp-eclipse-sheet-tuned/P4-bowl-sculpt-grip-75-cone-neck-lean-exp-eclipse-sheet-tuned-review.blend) |
| `oot-floor` | 75 | floor, 0.8 mm, 63% of the plan, air 43% / 57% | pass | [blend](../addon_out/P4-bowl-sculpt-grip-75-cone-neck-lean-exp-oot-floor/P4-bowl-sculpt-grip-75-cone-neck-lean-exp-oot-floor-review.blend) |
| `oot-floor-tuned` | 75 | the floor, holes resized by the network | pass | [blend](../addon_out/P4-bowl-sculpt-grip-75-cone-neck-lean-exp-oot-floor-tuned/P4-bowl-sculpt-grip-75-cone-neck-lean-exp-oot-floor-tuned-review.blend) |
| `pockets-v638` | 63.8 | control for the floors below | **fails `topology`** (section 6) | [blend](../addon_out/P4-bowl-sculpt-grip-75-cone-neck-lean-exp-pockets-v638/P4-bowl-sculpt-grip-75-cone-neck-lean-exp-pockets-v638-review.blend) |
| `oot-floor-v638` | 63.8 | the floor at the Ocarina of Time's volume | pass | [blend](../addon_out/P4-bowl-sculpt-grip-75-cone-neck-lean-exp-oot-floor-v638/P4-bowl-sculpt-grip-75-cone-neck-lean-exp-oot-floor-v638-review.blend) |
| `oot-floor-lean-v638` | 63.8 | the floor leaning like the real one | pass | [blend](../addon_out/P4-bowl-sculpt-grip-75-cone-neck-lean-exp-oot-floor-lean-v638/P4-bowl-sculpt-grip-75-cone-neck-lean-exp-oot-floor-lean-v638-review.blend) |
| `oot-floor-open-v638` | 63.8 | right thumb clear of the floor, edge gap 12 mm, 46% of the plan | **fails `topology`** | [blend](../addon_out/P4-bowl-sculpt-grip-75-cone-neck-lean-exp-oot-floor-open-v638/P4-bowl-sculpt-grip-75-cone-neck-lean-exp-oot-floor-open-v638-review.blend) |
| `oot-floor-lean-open-v638` | 63.8 | both | pass | [blend](../addon_out/P4-bowl-sculpt-grip-75-cone-neck-lean-exp-oot-floor-lean-open-v638/P4-bowl-sculpt-grip-75-cone-neck-lean-exp-oot-floor-lean-open-v638-review.blend) |

"Pass" means no unexpected failure. The 75 cm³ bodies keep the prefab's expected failure at nominal diameters and its soft hand warnings. The 63.8 cm³ bodies are 5% smaller: finger spacing 15.9 to 16.8 mm and hand span about 47 mm, both under the comfort ranges (soft warnings).

A review blend holds the body whole, cut open three ways, its air, and two pieces standing as printed with hanging faces in red. Neck up (+Z), finger holes to the front (−Y). The folders are Git-ignored: if they are missing, rebuild (section 7).

## 4. Findings, with the numbers

Full tables and limits are in [doc 14](../docs/14-chamber-experiments.md). The figures here are the ones a decision needs.

### 4.1 The defect in the first sheet (fixed)

- **Outside:** every body without the left wall had a pad 0.8 mm high between the left thumb hole and the window. The left thumb's pocket ran under the window's scoop. Fix: `thumb_patch_bowl_clear` (the pocket leaves the scoop its plastic). The outside now matches the walled prefab within 0.03 mm. Cost: a step of about 60°, 4 mm high, in the pocket beside that hole.
- **Inside:** the sheet's edge crossed both thumb bores (78% of the right one). Now a thumb bore is wholly behind the sheet or gets a round bay. The build fails if a bore is between 5% and 95% covered.

### 4.2 Print poses

Two poses, both standing on the bulb: upright, and leaning 24.1° until the neck's mouth end touches the bed. Measured on the mesh with `tools/print_pose_study.py`; not sliced.

| Body | Walls, sheet or floor hanging, upright / leaning |
|---|---:|
| Stock Spencer walls | 276 / 287 mm² |
| Printable walls | 139 / 164 mm² |
| Eclipse sheet | 0 / 1 mm² |
| Floor | 5 / 1 mm² |

- The windway and labium hang 121 mm² upright and 114 leaning: the lean does not hurt them.
- The room under the neck that supports would fill falls from 7.2 to 2.0 cm³ with the lean.
- The bulb's rounded foot hangs 545 mm² upright and 674 leaning. It needs a raft or supports in both poses.

### 4.3 Walls

- **Printable wall:** 45° ramp on the bed side, 20% / 20% blocked, crests 8.4 / 7.5 mm, 0.7 cm³ more plastic than stock, resonance margin 1.343 × F6, 10.5 mm from the labium (keep-out 10 mm).
- **Height:** the margin is lost from about 30% blocked. The height sweep behind this came from a scratch script and has no tracked evidence; only the 20% wall was built.
- **Pitch:** by the network the Spencer walls themselves flatten both ends of the scale by 6 to 14 cents. That matters for the calibration print (decision 8).

### 4.4 Sheet and floor against the control (75 cm³)

Cents against the pockets-only control, cell network, coarse / fine grid:

| | Eclipse sheet | Floor |
|---|---:|---:|
| A4 | −9 | −41 / −40 |
| B4 to F5 | −4 to 0 | −16 to −6 |
| G5 to A5 | −16 to −19 | −14 to −19 |
| B5 to D6 | −28 to −21 | −43 to −32 |
| E6, F6 | −12, −13 | −9, −10 |

- **Tuned twins:** holes resized by the network land within 5 cents of the control from B4 up, with no hole over a limit. A4 has no hole and stays flat.
- **Do not trust the tuned holes yet.** The network asks for 0.91 to 1.15 times the lumped model's hole conductance; the ECAN3 makers' top holes have 1.35 to 2.23 times. The network also reads the control itself 16 flat to 23 sharp against the scale.

### 4.5 The floor against the real Ocarina of Time (the newest result)

`tools/chamber_floor_equal_analysis.py` puts the ECAN3 instrument and our bodies through one analysis: cells of 2 mm, the window set so the body with its floor plays A4, every hole at k_hole 0.938 (the study's fit for the real instrument), each note against the same body with its floor removed.

| Body | A4 | B4 | C5 | B5 | C6 | D6 | F6 | Next resonance |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| ECAN3 Ocarina of Time (63.8 cm³) | −50 | −29 | −17 | +3 | −10 | −29 | −71 | 1,487 Hz |
| `oot-floor-v638` | −16 | +6 | +9 | −2 | −6 | +1 | +18 | 2,087 Hz |
| `oot-floor-lean-v638` | −15 | +7 | +10 | −2 | −6 | +1 | +18 | 2,087 Hz |
| `oot-floor-open-v638` | −10 | +6 | +7 | +8 | +8 | +8 | +15 | 2,095 Hz |
| `oot-floor-lean-open-v638` | −11 | +5 | +6 | +8 | +8 | +8 | +15 | 2,095 Hz |
| `oot-floor` (75 cm³) | −20 | +4 | +7 | −6 | −11 | −3 | +16 | 1,980 Hz |

- **They agree only from D5 to C6.** At the low end ours does a third of the real floor's work; at D6 and F6 nothing alike.
- **The real floor pulls the next resonance down to 1.06 × F6.** Ours leaves it at 1.42 to 1.50.
- **Ruled out by a build:** the chamber volume (63.8 against 75), the real floor's lean, a smaller floor with the right thumb clear.
- **Measured on the real mesh:** its floor leans, it is not twisted. It lies at 77% of the depth from the thumb face at its attached edge and 52% at its free edge. Our floor is not larger than it: 2,038 mm² against 1,689 mm², same reach and length.
- **What is left, not tested:** the body. The real chamber is a thin crescent, about 19.5 mm deep at the floor and 4,150 mm² in plan. The seed body is rounder and deeper, 3,258 mm² in plan for the same air. Also untested: the real instrument's right thumb opens through a tube in the floor, and its top note opens that hole.
- **2026-12-07, later:** the table above compares the instruments note by note, but from A5 up the two open their holes in a different order, so its D6 to F6 rows compare different holes. Per hole, the left thumb agrees (+1 / +1) and the right thumb is the outlier. See [doc 15, section 3](../docs/15-internal-geometry-plan.md#3-the-floor-against-the-real-one-hole-by-hole).
- **Two earlier statements are superseded:** "40 cents flat on A4" is against the control and mixes in other differences; and doc 14's "behaves like the real floor at the low end" compared two different analyses. Doc 14 carries a dated note.

### 4.6 Bypass coupons (2026-12-06, unchanged)

Four 75 cm³ bench coupons passed STL checks. The cell model predicts that opening the junction vent raises the resonance by 73 to 78 Hz in the control and 101 to 103 Hz in the 1.0 cm³ tray. See row E4 and the bench steps in section 5.

## 5. Checkpoints

| Task | Current state | Resume from |
|---|---|---|
| E1. Reference study | Spencer's workshop walls are shallow partial partitions. The patent describes taller walls in the same positions. Hickman's bypass uses a vent at the entrance to a downstream pocket. | [Spencer study](../Analizes_ocarinas/Spencer_OoT_12h/Spencer_OoT_12h.md), [patent study](../Analizes_ocarinas/Patent_US7799980/US7799980_partitions.md) and [ECAN3 study](../Analizes_ocarinas/ECAN3_experimental/ECAN3_experimental.md). |
| E2. Spencer wall refinement | The broad blend builds with no unexpected failure. It keeps the prefab's expected failure (R_thumb 12.64 mm, over the 12 mm pad limit) and its four soft warnings (three on the hand layout, one on the wall at the holes). Crests are about 1.0 mm lower and estimated bulb-down wall overhang is 252 mm² against 312 mm² for stock. **The cost: the wall is smaller.** It blocks 15.4% / 19.2% of the section (left / right) against 17.8% / 22.1% for stock, so it tests a weaker version of the Spencer wall. Its first capped mode is 1.346 × F6 (stock 1.343). The narrow blend increased overhang to 422 mm². The walls were rebuilt on 2026-12-06 with a smoother field ([doc 12, section 4](../docs/12-thumb-pockets-and-partitions.md#4-how-the-geometry-works)): the teeth where the wall tops meet the side walls are gone, and every trial exports with no mesh crossings. | Start with the [broad-blend STL](../addon_out/P4-bowl-sculpt-grip-75-cone-neck-lean-exp-spencer-wide-flanks/P4-bowl-sculpt-grip-75-cone-neck-lean-exp-spencer-wide-flanks.stl) for the cut-up sample; its [build report](../addon_checks/chamber-experiments-2026-12-06/P4-bowl-sculpt-grip-75-cone-neck-lean-exp-spencer-wide-flanks.md) is tracked. Use `spencer` as the matched stock-wall control and `pockets` as the no-wall control. |
| E3. Tall patent partitions | `patent50` reaches 50.00% of the section on both walls at 75.003 cm³ and builds with no unexpected failure (thinnest finished plastic 0.82 mm, limit 0.40 mm). The first build failed that check at 0.10 mm; the thin spot was one of the teeth of the old wall field. Its first capped mode is 1.177 × F6, below the 1.30 screen, so the check asks for a closer analysis. | The [patent report](../addon_checks/chamber-experiments-2026-12-06/P4-bowl-sculpt-grip-75-cone-neck-lean-exp-patent50.md) is the record of the build. Printing it would first need the capped mode looked at more closely (the 1.30 margin is a guess) or a lower wall. |
| E4. ECAN3 and bypass | Removing free walls raised the next simulated mode in all three ECAN3 references. The Ocarina of Time and Eclipse walls are measured ([doc 14, wall dimensions](../docs/14-chamber-experiments.md#wall-dimensions)): thin lengthwise sheets, 0.8 and 1.6 mm. The add-on now builds the Eclipse-style sheet as the trial `eclipse-sheet` ([doc 14, sheet trial](../docs/14-chamber-experiments.md#sheet-trial-on-the-prefab)): no unexpected failure, 75.003 cm³, first capped mode 1.373 × F6 against 1.401 for the pockets-only control. The cell network on its air ([doc 14, holes open](../docs/14-chamber-experiments.md#the-sheet-with-the-holes-open)) says the sheet body plays 24 to 48 cents flat from G5 to D6 against the control, which the lumped model cannot see; the Eclipse's own walls do the same. So a sheet body needs its upper holes resized with the network before any print ([decision 19](handover.md#4-open-decisions-the-owners)). The Ocarina of Time floor is not built. The study tools now run with `.venv`. Four 75 cm³ bypass coupons passed STL checks. With the junction vent open, the pocket-to-main pressure ratio of the 1.0 cm³ wide-pocket case is 0.33–0.35 in the cell-network model and 0.47 in the simpler pressure model. The two models agree on the ranking of the coupons, not on the absolute pressure. | Start the bench test with the [control tray](../addon_out/chamber-experiments-2026-12-06/bypass-coupons/P4-bypass-75-control-tray.stl), [1.0 cm³ tray](../addon_out/chamber-experiments-2026-12-06/bypass-coupons/P4-bypass-75-small-wide-tray.stl) and [shared lid](../addon_out/chamber-experiments-2026-12-06/bypass-coupons/P4-bypass-75-control-lid.stl) (the four lids are the same file). |
| E5. Evidence and reruns | Digital work recorded. | [Experiment record](../docs/14-chamber-experiments.md) has the method, tables and full rebuild commands. [Wall comparison JSON](../addon_checks/chamber-experiments-2026-12-06/wall-comparison.json) has wall sections, bore changes, overhang and check status. |
| E6. Run of 2026-12-07 | Sheet fixed, print poses measured, printable wall, floor, tuned twins: sections 4.1 to 4.4. Decisions 17, 19, 20 and 21. | [Doc 14, run of 2026-12-07](../docs/14-chamber-experiments.md#run-of-2026-12-07-sheet-fix-print-poses-printable-walls-floor-hole-sizes). |
| E7. Floor against the real one, 2026-12-07 | Section 4.5: not alike; volume, lean and plan size ruled out; the seed body's shape is left. Committed as `4028c581`. | [Doc 14, the equal analysis](../docs/14-chamber-experiments.md#the-same-analysis-on-the-ecan3-ocarina-of-time-and-on-our-floor); results in [floor-equal-ecan-oot.json](../addon_checks/chamber-experiments-2026-12-06/floor-equal-ecan-oot.json) and [floor-equal-ours.json](../addon_checks/chamber-experiments-2026-12-06/floor-equal-ours.json). |

### Physical continuation

Both steps wait for decisions 17 and 18.

1. **Cut-up sample.** Print the broad-blend body bulb down. Proposed: as the draft of print step 1 in the main handover (0.28 mm, 2 walls, 10% infill; that draft is 51 g and 1.5 h with the stock wall, and this body is not sliced yet). Cut through both crests and inspect the undersides, loose strands and bore sag.
2. **Playing comparison, only if the sample is clean.** Each body is a solid print of about 99 g and 3.9 h; the comparison needs the broad-blend body and the pockets-only control, and the stock-wall body if the two walls are to be told apart. Record the actual bores and capped air volume, then compare D6–F6 pitch, spectra, onset and break pressure at shared manometer pressure. The pockets-only control is not bore-identical: its finger holes differ from the walled bodies by up to 0.16 mm in diameter and about 0.3 mm in centre, because its loft differs. Give each change to the air path its own specimen identity.
3. **Bypass bench test.** Print the two trays open side up and one lid flat. Seal the lid around the perimeter. Sweep through the 6.8 mm excitation port at the same drive level for both trays, first with the five scale vents closed, then open. With the scale vents open, repeat with the 11.5 mm junction vent sealed and open, and compare the frequency shift in each tray. **What to look for:** the cell model predicts that opening the junction vent raises the resonance by 73–78 Hz in the control and by 101–103 Hz in the 1.0 cm³ tray. The difference between the trays is about 25 Hz near 2 kHz, so the sweep must resolve a few hertz. The source and microphone for the sweep are not chosen (decision 18). Measuring the predicted pocket pressure requires sealed probes. These bench pieces are passive resonators. Tests of tone and overblowing require a body with a window and labium.

## 6. Known faults and limits

- **The network is not calibrated.** On the two tuned ECAN3 instruments it misses the scale by 20 cents RMS (worst note 37) and 35 cents RMS (worst 78), with the window and one hole constant fitted per instrument. Every pitch figure in this file is that model's reading.
- **A mesh accident on the neck.** In some builds the step that joins the neck leaves two or three crossing sliver triangles on the neck's outside (about 0.001 mm² each), and the `topology` check refuses the body. It hit `oot-floor` at 75 cm³ (worked round by ending the floor at 48.5 mm instead of 49 or 50) and now `pockets-v638` and `oot-floor-open-v638`. The cause is in the neck's union, not in the chamber. It is not fixed. A small change to any length moves it. The air meshes of the two failing bodies are whole, and only those were used.
- **`edge_gap` in `partitions.cut_sheet`** calls `.max()` on the chamber points of each 1.5 mm column; a chamber mesh with a 3 mm gap in its points would crash there. Not seen on any body.
- **`tools/print_pose_study.py` merges into an existing `print-poses.json`**, so entries of bodies no longer built can survive. Delete the file before a full rerun.
- **The 63.8 cm³ recipe has one shortcut:** the chamber's length is taken to go with the cube root of the volume (`CHAMBER_LENGTH_75_MM` is read off the 75 cm³ build).
- **The body id keeps "75" in its name** at 63.8 cm³ (`…-75-cone-neck-lean-exp-oot-floor-v638`): the `-v638` suffix is the volume.
- **Not checked on the 63.8 cm³ bodies:** no print-pose study, no tuned twin.
- **Three older bodies** (`spencer`, `spencer-refined`, `patent50`) are builds of 2026-12-06. They were not rebuilt on 2026-12-07; their review blends show those builds.

## 7. Restart

Run from the repository root. A build takes about 8 minutes.

```bash
export OCARINA_PYTHON="$PWD/.venv/bin/python"
# one trial body (any name of section 3 without -v638)
/opt/homebrew/bin/blender -b --factory-startup --python-exit-code 1 \
  --python tools/prototype_cone_neck.py -- --chamber-trial oot-floor
# the same at the Ocarina of Time's volume (folder suffix -v638, trial voicing)
/opt/homebrew/bin/blender -b --factory-startup \
  --python tools/prototype_cone_neck.py -- --chamber-trial oot-floor --volume 63.8
# pitch against the control, by the cell network
.venv/bin/python tools/chamber_sheet_network.py --body oot-floor
.venv/bin/python tools/chamber_sheet_network.py --body oot-floor-v638 --control pockets-v638
# one analysis for the real instrument and our floors
.venv/bin/python tools/chamber_floor_equal_analysis.py oot
.venv/bin/python tools/chamber_floor_equal_analysis.py oot-floor-v638,oot-floor 0.938
# print poses, review blend, wall comparison, bypass coupons
/opt/homebrew/bin/blender -b --factory-startup --python-exit-code 1 --python tools/print_pose_study.py -- oot-floor --pictures
/opt/homebrew/bin/blender -b --factory-startup --python-exit-code 1 --python tools/chamber_trial_blend.py -- oot-floor
/opt/homebrew/bin/blender -b --factory-startup --python-exit-code 1 --python tools/compare_chamber_trials.py
/opt/homebrew/bin/blender -b --factory-startup --python-exit-code 1 --python tools/chamber_bypass_coupon.py -- --meshes
```

The complete command lists are in [doc 14, reproduce and resume](../docs/14-chamber-experiments.md#reproduce-and-resume).

**Where the code is**

| What | Where |
|---|---|
| Walls (`cut_to_target`), sheet and floor (`cut_sheet`) | [partitions.py](../ocarina_addon/partitions.py) |
| Pockets and the scoop's plastic (`bowl_plastic`) | [body.py](../ocarina_addon/body.py) |
| Trial recipes (`CHAMBER_TRIALS`, `NOTE_OFFSETS`), `--chamber-trial`, `--volume` | [prototype_cone_neck.py](../tools/prototype_cone_neck.py) |
| Holes aimed off pitch per note (`note_offsets_cents`) | [sizing.py](../kernel/sizing.py) |
| The cell network itself | [cellnet.py](../Analizes_ocarinas/ECAN3_experimental/tools/cellnet.py) (the study folder is finished: read, do not edit) |
| Tests | `tests/blender/test_shell_edit.py` (sheet, floor with its lean, pocket rule, ramped wall), `kernel/test_sizing.py` |

**Trial keys.** All are code-only and opt-in; no preset sets one and the prefab's default build is unchanged. Walls: `thumb_partitions`, `thumb_partition_flank_per_height`, `thumb_partition_blocked_share`, `thumb_partition_underside_deg`. Pockets: `thumb_patch_bowl_clear`. Sheet and floor: `chamber_sheet_mm` (thickness; switches it on), `chamber_sheet_start_mm`, `chamber_sheet_end_mm`, `chamber_sheet_edge_mm`, `chamber_sheet_edge_gap_mm`, `chamber_sheet_follow`, `chamber_sheet_finger_share`, `chamber_sheet_clear`, `chamber_sheet_lean_per_mm`. Holes: `note_offsets_cents`. None of them is in the voicing hash: they do not change the window, windway or labium.

**Evidence.** Trial outputs live in Git-ignored `addon_out/`. What a document cites is copied to tracked [addon_checks/chamber-experiments-2026-12-06/](../addon_checks/chamber-experiments-2026-12-06/): five build reports, the network results of each body, `print-poses.json`, `wall-comparison.json` and the two `floor-equal-*.json`. Copy them again after a rebuild.

**Rules this track has kept.** The prefab's voicing does not change (a step that would change `ee4d2058d0a3` stops and is reported; the 63.8 cm³ trials are the one approved exception). *(2026-12-09: the prefab's hash is `688aa1f37671` since the hash gained two inputs; the built voicing is the same.)* No limit is loosened. ECAN3 meshes are used for measuring and for the network only. About 32 trial builds were made on 2026-12-07.

**Git.** Branch `prototype/cone-neck-yaw`. The work is in local commits `9c24eeb1`, `87854e5d`, `72cd373f` and `4028c581`; nothing is pushed.
