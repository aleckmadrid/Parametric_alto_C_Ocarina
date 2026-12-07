# Internal geometry handover

Checkpoint on 2026-12-06. The broad-blend Spencer wall is ready for a cut-up print sample. The control and 1.0 cm³ bypass trays are ready for a bench comparison. The patent-style 50% wall stays a digital comparison because its first capped mode is below the desk screen. The project prefab and the bypass coupons have yet to be printed or measured. Acoustic results below are synthetic and pre-calibration.

Neither print is in the project print sequence yet. Whether they happen is the owner's call: [decisions 17 and 18](handover.md#4-open-decisions-the-owners) of the main [handover](handover.md), which owns the print sequence and every decision.

This track uses the 75 cm³ `P4-bowl-sculpt-grip` cone-neck prefab with the 3.4 mm test subhole gap, the 2.0 mm print floor and voicing hash `ee4d2058d0a3`. The broad-blend wall is an opt-in trial.

Terms used below:

- **Capped mode**: the first resonance of the chamber air alone, with every hole and the window closed. The desk screen asks for 1.30 × F6 or more. The 1.30 margin is a guess.
- **Section blocked**: the share of the chamber's cross-section that a wall fills at its own position.
- **Loft**: the chamber volume before pockets and walls are cut. A trial that adds or removes air changes the loft to hold the air at 75 cm³.
- **Bypass**: a side pocket of air with a vent at its entrance (the junction vent). Opening the vent is meant to take the pocket out of the sounding volume.

Trial names: `pockets` has no walls, `spencer` is the stock wall, `spencer-refined` is the narrow blend, `spencer-wide-flanks` is the broad blend, `patent50` is the 50% wall, `eclipse-sheet` is the lengthwise sheet on the pockets-only body.

## Checkpoints

| Task | Current state | Resume from |
|---|---|---|
| E1. Reference study | Spencer's workshop walls are shallow partial partitions. The patent describes taller walls in the same positions. Hickman's bypass uses a vent at the entrance to a downstream pocket. | [Spencer study](../Analizes_ocarinas/Spencer_OoT_12h/Spencer_OoT_12h.md), [patent study](../Analizes_ocarinas/Patent_US7799980/US7799980_partitions.md) and [ECAN3 study](../Analizes_ocarinas/ECAN3_experimental/ECAN3_experimental.md). |
| E2. Spencer wall refinement | The broad blend builds with no unexpected failure. It keeps the prefab's expected failure (R_thumb 12.64 mm, over the 12 mm pad limit) and its four soft warnings (three on the hand layout, one on the wall at the holes). Crests are about 1.0 mm lower and estimated bulb-down wall overhang is 252 mm² against 312 mm² for stock. **The cost: the wall is smaller.** It blocks 15.4% / 19.2% of the section (left / right) against 17.8% / 22.1% for stock, so it tests a weaker version of the Spencer wall. Its first capped mode is 1.346 × F6 (stock 1.343). The narrow blend increased overhang to 422 mm². The walls were rebuilt on 2026-12-06 with a smoother field ([doc 12, section 4](../docs/12-thumb-pockets-and-partitions.md#4-how-the-geometry-works)): the teeth where the wall tops meet the side walls are gone, and every trial exports with no mesh crossings. | Start with the [broad-blend STL](../addon_out/P4-bowl-sculpt-grip-75-cone-neck-lean-exp-spencer-wide-flanks/P4-bowl-sculpt-grip-75-cone-neck-lean-exp-spencer-wide-flanks.stl) for the cut-up sample; its [build report](../addon_checks/chamber-experiments-2026-12-06/P4-bowl-sculpt-grip-75-cone-neck-lean-exp-spencer-wide-flanks.md) is tracked. Use `spencer` as the matched stock-wall control and `pockets` as the no-wall control. |
| E3. Tall patent partitions | `patent50` reaches 50.00% of the section on both walls at 75.003 cm³ and builds with no unexpected failure (thinnest finished plastic 0.82 mm, limit 0.40 mm). The first build failed that check at 0.10 mm; the thin spot was one of the teeth of the old wall field. Its first capped mode is 1.177 × F6, below the 1.30 screen, so the check asks for a closer analysis. | The [patent report](../addon_checks/chamber-experiments-2026-12-06/P4-bowl-sculpt-grip-75-cone-neck-lean-exp-patent50.md) is the record of the build. Printing it would first need the capped mode looked at more closely (the 1.30 margin is a guess) or a lower wall. |
| E4. ECAN3 and bypass | Removing free walls raised the next simulated mode in all three ECAN3 references. The Ocarina of Time and Eclipse walls are measured ([doc 14, wall dimensions](../docs/14-chamber-experiments.md#wall-dimensions)): thin lengthwise sheets, 0.8 and 1.6 mm. The add-on now builds the Eclipse-style sheet as the trial `eclipse-sheet` ([doc 14, sheet trial](../docs/14-chamber-experiments.md#sheet-trial-on-the-prefab)): no unexpected failure, 75.003 cm³, first capped mode 1.373 × F6 against 1.401 for the pockets-only control. The cell network on its air ([doc 14, holes open](../docs/14-chamber-experiments.md#the-sheet-with-the-holes-open)) says the sheet body plays 24 to 48 cents flat from G5 to D6 against the control, which the lumped model cannot see; the Eclipse's own walls do the same. So a sheet body needs its upper holes resized with the network before any print ([decision 19](handover.md#4-open-decisions-the-owners)). The Ocarina of Time floor is not built. The study tools now run with `.venv`. Four 75 cm³ bypass coupons passed STL checks. With the junction vent open, the pocket-to-main pressure ratio of the 1.0 cm³ wide-pocket case is 0.33–0.35 in the cell-network model and 0.47 in the simpler pressure model. The two models agree on the ranking of the coupons, not on the absolute pressure. | Start the bench test with the [control tray](../addon_out/chamber-experiments-2026-12-06/bypass-coupons/P4-bypass-75-control-tray.stl), [1.0 cm³ tray](../addon_out/chamber-experiments-2026-12-06/bypass-coupons/P4-bypass-75-small-wide-tray.stl) and [shared lid](../addon_out/chamber-experiments-2026-12-06/bypass-coupons/P4-bypass-75-control-lid.stl) (the four lids are the same file). |
| E5. Evidence and reruns | Digital work recorded. | [Experiment record](../docs/14-chamber-experiments.md) has the method, tables and full rebuild commands. [Wall comparison JSON](../addon_checks/chamber-experiments-2026-12-06/wall-comparison.json) has wall sections, bore changes, overhang and check status. |

## Physical continuation

Both steps wait for decisions 17 and 18.

1. **Cut-up sample.** Print the broad-blend body bulb down. Proposed: as the draft of print step 1 in the main handover (0.28 mm, 2 walls, 10% infill; that draft is 51 g and 1.5 h with the stock wall, and this body is not sliced yet). Cut through both crests and inspect the undersides, loose strands and bore sag.
2. **Playing comparison, only if the sample is clean.** Each body is a solid print of about 99 g and 3.9 h; the comparison needs the broad-blend body and the pockets-only control, and the stock-wall body if the two walls are to be told apart. Record the actual bores and capped air volume, then compare D6–F6 pitch, spectra, onset and break pressure at shared manometer pressure. The pockets-only control is not bore-identical: its finger holes differ from the walled bodies by up to 0.16 mm in diameter and about 0.3 mm in centre, because its loft differs. Give each change to the air path its own specimen identity.
3. **Bypass bench test.** Print the two trays open side up and one lid flat. Seal the lid around the perimeter. Sweep through the 6.8 mm excitation port at the same drive level for both trays, first with the five scale vents closed, then open. With the scale vents open, repeat with the 11.5 mm junction vent sealed and open, and compare the frequency shift in each tray. **What to look for:** the cell model predicts that opening the junction vent raises the resonance by 73–78 Hz in the control and by 101–103 Hz in the 1.0 cm³ tray. The difference between the trays is about 25 Hz near 2 kHz, so the sweep must resolve a few hertz. The source and microphone for the sweep are not chosen (decision 18). Measuring the predicted pocket pressure requires sealed probes. These bench pieces are passive resonators. Tests of tone and overblowing require a body with a window and labium.

## Restart a build

Run from the repository root. Each wall trial can run alone. Replace the final argument of the first command with `pockets`, `spencer`, `spencer-refined`, `patent50` or `eclipse-sheet` to rebuild a comparison. The third command rebuilds the wall comparison JSON from the five trial builds.

```bash
export OCARINA_PYTHON="$PWD/.venv/bin/python"
/opt/homebrew/bin/blender -b --factory-startup --python-exit-code 1 \
  --python tools/prototype_cone_neck.py -- --chamber-trial spencer-wide-flanks
/opt/homebrew/bin/blender -b --factory-startup --python-exit-code 1 \
  --python tools/chamber_bypass_coupon.py -- --meshes
/opt/homebrew/bin/blender -b --factory-startup --python-exit-code 1 \
  --python tools/compare_chamber_trials.py
```

The wall geometry lives in [partitions.py](../ocarina_addon/partitions.py). The broad blend sets `thumb_partition_flank_per_height = 0.9` in [the trial recipes](../tools/prototype_cone_neck.py). The stock radius stays at 0.65 times wall height. Both solve wall height to recover the air added by the thumb pockets. The patent trial fixes section coverage per wall and lets the loft compensate.

Trial meshes and reports live in Git-ignored `addon_out/`; use the rebuild commands if those files are absent. The three cited reports, the wall comparison and the sheet's network results are copied to tracked [addon_checks/chamber-experiments-2026-12-06/](../addon_checks/chamber-experiments-2026-12-06/). Copy them again after a rebuild.
