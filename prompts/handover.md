# Hand-over

State on 2026-12-09: read section 2 F first (the fingering correction, the corrective sweep and what is left). Sections 1, 3 and 4 carry the sweep's numbers; the rest is as of 2026-12-08. The prefab and the print plan below are as of 2026-12-06 on branch `prototype/cone-neck-yaw`. The newest work is the night run of 2026-12-08 on branch `night/2026-12-08-internal-geometry` (cut from `prototype/cone-neck-yaw`; pushed, [pull request 7](https://github.com/aleckmadrid/Parametric_alto_C_Ocarina/pull/7) to `main`; section 2 E). This is the file to read first. It holds the current state, the next steps and the one list of open decisions. Update it at the end of every session; do not start another list elsewhere.

- Conventions and project structure: [CLAUDE.md](../CLAUDE.md).
- Internal chamber trials and restart checkpoints: [Internal geometry handover](internal-geometry-handover.md).
- Evidence for every number below: the [project review of 2026-12-06](../docs/generated/project-review-2026-12-06.md). The print plan of section 3 merges the [decision review of 2026-12-06](../docs/generated/handover-decision-review-2026-12-06.md) with trial builds and slicer runs of the same evening.
- History up to 2026-11-26 (checkpoints C0 to C6, the November rules, the kernel and add-on APIs): [addon-v1-notes.md](addon-v1-notes.md). It is frozen; where it and this file differ, this file holds.

**The project prefab has not been printed or measured.** Its absolute acoustic numbers are pre-calibration. On 2026-12-06 the owner reported successfully printing both ECAN3 12-hole references, Ocarina of Time v3 and Eclipse. **Owner, 2026-12-06: the print floor is 2.0 mm** (a 2 mm subhole prints correctly on a 0.4 mm nozzle). Inward tubes are used only when a configuration sizes a bore under that floor, or when a printed bore proves unreliable.

## 1. Where the project stands

**TPU seal sketch (2026-12-09).** The [section drawing](../owner_review/captured-tpu-seal-2026-12-09.png) shows a short red TPU sleeve keyed into the gray PETG socket. The sleeve seats against the blue body's bevel and has a rounded bead that sits in a shallow groove. This is a concept sketch. Fit and sealing have not been tested.

**The body in work** is a prefab made to settle the collar approach. It is not the final design: more necks and bodies will follow, so neck, collar and voicing code must stay general.

| Item | Value |
|---|---|
| Base | preset `P4-bowl-sculpt-grip` at 75 cm³ (thumb pockets, partition walls, proportional scaling) |
| Neck | low-poly cone with subdivision, `ocarina_addon/cone_neck.py`; base ring 41 × 24.9 mm; cone length 50.69 mm |
| Variant "lean" | voicing turned 7°, window moved 4 mm toward the bulb end |
| Collar | a part of its own, slid on and glued; 2.0 mm thick (suggested minimum 1.3 mm, hard floor 0.9 mm); 0.2 mm clearance; rim "above" (0.25 mm over the body, bevel kept); 3.77 cm³ |
| Bowl | the owner's oval, 24 mm long (`bowl_half_width_mm` 15.65, `bowl_half_length_mm` 11.98, `bowl_centre_xw_mm` 10.63) |
| Window | teardrop 8.89 × 8.48 mm, 57.17 mm², W/h 7.41 |
| Voicing hash | `ee4d2058d0a3` (no measured η_w) |
| Holes | subhole gap 2.5 mm in the add-on layout (the test prints may use a wider one, section 3); no tubes: every bore is above the 2.0 mm floor (the least is sub2, 2.09 mm); front passages 3.00–3.14 mm, both thumb passages 2.00 mm on the finished mesh. Left row from the bulb end (Taiwanese, 2026-12-09): C6 5.11, B5 7.47, A5 6.31, F6 7.78 mm |

Build it (about 3 minutes; output in `addon_out/P4-bowl-sculpt-grip-75-cone-neck-lean/`):

```bash
blender -b --factory-startup --python tools/prototype_cone_neck.py -- --variant lean
```

Options: `--ellipse-mm 8.89` or `10.22` (elliptical window; 7.56 fails), `--bowl-half-length <mm>`.

**The build exits clean since step A2 (2026-12-06).** The 2.0 mm floor is in the params, `hole_limits[print]` passes and no hole has a tube; the smallest bores are sub2 2.09, sub1 2.89 and R_middle 2.99 mm. The only failure is the expected one at nominal diameters (below). Trial builds without the tube-free list exit clean at both subhole gaps (section 3).

**Warnings on this body** (soft checks, to judge on a mock-up): hand span 49.3 mm left (rule 50 to 60); sub2 5.6 mm from R_middle (rule 7 to 11; sub1 is 8.2 mm from L_middle since 2026-12-09); thumbs along the hand axis; wall at the holes 1.99 to 3.15 mm against the rule's 4 mm. Expected failure at nominal diameters: R_thumb 12.64 mm over the 12 mm pad limit.

**Thin margins to watch on any change:**

| Check | Value | Limit |
|---|---|---|
| Plastic at the mouth face of the pipe | 1.231 mm | 1.2 mm |
| Plastic around the pipe | 1.298 mm | 1.2 mm |
| First cavity mode | 1.34 × F6 | 1.3 × F6 |
| Left thumb hole edge to the bowl outline | 1.14 mm | none set (seal check passes) |
| Lip at the window edge under the windway floor | 0.16 mm | reported as a ledge; the bowl hand-over asked for 0.18 mm |

**Tests** (full run on 2026-12-09 with the corrective sweep, the cap groove and the fixes of section 2 F item 11; macOS, Blender 5.2, branch `night/2026-12-08-internal-geometry`): kernel 166, plain 163 (none skipped), study 3, Blender 116 (1 skipped, a base class), extension 4; all pass. The 17 tests added on the night of 2026-12-08 cover the trial keys of section 2 E. The generic P4 cone neck and collar have tests. No test builds the 75 cm³ prefab yet (step A4). The [test suite audit](../docs/generated/test_audit.md) lists what was fixed and what is left.

## 2. Next steps in the program

In order. A is what makes everything after it possible.

### A. Turn the prefab into a preset

1. Add a variant in `ocarina_addon/presets/variants.toml` holding what are now constants in `tools/prototype_cone_neck.py`: the yaw, the window shift, the base ring, the bowl, the subhole slides and the 2.5 mm gap. Drop the tube-free list (`no_tube_holes`): with the 2.0 mm floor no hole of this body needs a tube, and a future body that sizes a bore under the floor gets one from the kernel's rule. Add a second variant for the test prints that differs only in the subhole gap (3.4 mm, section 3). Let the script and the panel read them. Compute the chamber length instead of the constant 129.33 mm (a `shortcut:` in the script, wrong at any volume but 75 cm³). Move `BODY_COLOR`, `COLLAR_COLOR` and `base_preset` out of `tools/prototype_neck_collar.py`, then delete that script.
2. *Done 2026-12-06.* `[constraints] hole_min_d_mm = 2.0` in `params/alto_c_12hole.toml`, dated: one floor for every hole (decision 1). The same value drives the tube rule (`kernel/holes.plan_tubes`), so every stage body lost its tube on sub2 (and on sub1 at 65 cm³). The stage reports and the eight Stage 2 body reports were rebuilt: voicing hashes unchanged, holes moved at most 0.012 mm, other diameters at most 0.007 mm. The tube tests pass their own 3.0 mm floor, and a Blender test builds P0 at 65 cm³ with it, so the tube code stays covered. Dated notes in docs 02, 03 and 04 and in `addon_checks/README.md`. **One cost:** with no tube in the synthetic round-1 set, the fitter's profile estimate of k_hole is a little less tight (half-width 9.9 % median with ±5-cent noise, 9.1 % with the tube; still inside the 15 % rule). Reaming one hole on the calibration body (section 3, step 3) gives it the second size it needs.
3. Make the report describe the cone neck. Today the rules' neck is built and thrown away, and the report still lists it (37.2 × 25.4 mm base).
4. Write the body's report to `addon_checks/` and add Blender tests for it (cone neck, collar rim "above", bowl, the 2.0 mm floor with no tube). Write a blank measurement file from each finished build: the generic `measurements/template-blank.toml` is for `P0-80-a` with an old voicing hash, and the prototype script writes none.
5. Panel: the cone dialog's defaults are the first demo (P4 at 80 cm³, lean 9°, base 46 × 25.7, no collar); every build dialog starts at 80 cm³, which the sculpt presets (ceiling 75 cm³) refuse.

### B. Record the design

6. Write `docs/13-cone-neck-and-collar.md`: the decision, the numbers of section 1, the trials of 29 November and 5–6 December (flush neck, collar, neck depth, lean against shift), and why the 7.56 and 10.22 mm ellipses failed. The only record today is the review and script comments.
7. Compare the owner's hand edit (`…-lean-owner-edit-2026-12-06.blend` in `addon_out/`, git-ignored) with a fresh build and list what the code did not take over. Known: the owner's base ring was 38 mm, the code uses 41 mm to keep the roof plate.

### C. More necks and bodies (the owner's direction)

**Shape suggestions (2026-12-09).** Start with the round Songbird/Spencer-style seed and a flared, straight neck. Three other directions are a short-necked rounded triangle after [Dinda](https://dindaocarina.com/product/ocarina-alto-c-12-holes-3/), a swept shell with a broad neck root after [AB Ocarinas](https://abocarinas.com/simple/alto-c-12/), and an extended tail grip after [Vento Kanta](https://ventokanta.com/ocarina-alta/). Use the prefab as the collar control and keep the Taiwanese fingering. These are concepts. Collar fit, hand comfort and tuning still need checking on any built variant.

**Voicing suggestions (2026-12-09).** Use the 8.89 mm teardrop as the control. The equal-area 8.89 mm ellipse is the first alternate. Its saved build passed the voicing checks with the earlier 22.56 mm bowl. The rounded rectangle still has a kernel outline and a Blender fan cut. Its old Stage 1 recipe was retired. The Songbird recess and Spencer scoop are references for the outside cut. The kernel estimates pitch from the opening and chamber, so differences in tone and speaking pressure need a print and a measurement for each voicing hash. [Window families in the kernel](../kernel/voicing.py) · [Cone-neck ellipse trials](../docs/generated/project-review-2026-12-06.md#7-why-the-elliptical-windows-fail-and-remedies)

8. Bring the low-poly cage into the add-on for the shell as well as the neck. The owner's 126-point cage fitted the built shell within 0.46 mm (rms 0.08 mm) in a scratch test. Export at subdivision level 3 or more: prints must be smooth, never faceted.
9. Fingerprint the cage, not the subdivided mesh, for the calibration identity of an edited shell (`shortcut:` in `shell_edit.py`): today a re-meshed copy of the same edit gets another identity.

### D. Housekeeping

10. Tests. *Done 2026-12-07* ([test suite audit](../docs/generated/test_audit.md)): the runner and the packer find Blender on `PATH`; the extension test checks the real profile on macOS; the two cavity-mode tests no longer skip; a stage whose step fails after the build now fails; a crashed Blender test script now fails (`--python-exit-code 1`); the cell-network benchmarks of the chamber studies are the runner's `study` suite. *Left:* tests that build the prefab (step A4); the `W/h` check, which cannot see a slot that widens; the thirteen report-snapshot tests, to move out of the routine run once decision 3 is made; the Blender Stage 3 test compares two empty tube lists since the 2.0 mm floor (the kernel test carries real tubes). The numbers of the chamber studies (doc 14) have no test: their scripts read trial builds that are not in git. Docstrings and the manifest still say Blender 5.1; every run is on 5.2.
11. Scripts that no longer run: `tools/thumb_audit/backface_audit.py` and `backface_locate.py` (read a deleted build), `tools/scoop_scratch/glossy_cut.py` and `glossy_views.py` (import from a removed worktree), `Analizes_ocarinas/Neck_volume/neck_trials.py` and `throwback_trials.py` (set the removed "neck" style). Fix or delete.
12. Documents still outdated: docs 02, 04 (line 92), 09, 10; `Decisions_2026-11-18/decisions.md`; `Neck_volume.md` and `Window_cutout.md` outside their live sections. List in section 10 of the review.
13. Branches: open a pull request from `prototype/cone-neck-yaw` to `main` (2026-12-09: the pull request from `night/2026-12-08-internal-geometry` carries it). `claude/ocarina-low-voicing-dish-009b14` holds the low-voicing records (`Analizes_ocarinas/Low_voicing/`, 15,733 files) that `variants.toml` cites: merge it or keep it as an archive branch.
14. Elliptical windows: 8.89 mm builds clean; 10.22 mm builds on the 24 mm bowl but the collar's lower rim dips over the window; 7.56 mm fails (window wider than long). Proposed, not applied: an 8.40 mm variant; size the mouth face from the pipe corners.

### E. Chamber experiments requested 2026-12-06

The [internal geometry handover](internal-geometry-handover.md) holds checkpoints E1–E5, the broad-blend wall sample, the patent comparison and the bypass bench test. Its two prints are not in the print sequence of section 3 until decisions 17 and 18 are made. It was rewritten in full on 2026-12-07 and lists every trial body, finding, known fault and rebuild command. The run of 2026-12-07 added checkpoint E7 (the floor compared with the real Ocarina of Time under one analysis: not alike) and checkpoint E6: the fixed sheet, a floor after the Ocarina of Time, walls with a printable underside, a print-pose study and holes resized by the cell network (decisions 17, 19, 20 and 21).

**Night run of 2026-12-08** (branch `night/2026-12-08-internal-geometry`; pushed on 2026-12-09 with pull request 7). Doc 15's desk steps and builds were carried out unattended; the record is the [night report](../docs/generated/night-run-2026-12-08.md), with a dated findings section in [doc 15, section 7](../docs/15-internal-geometry-plan.md#7-findings-of-the-night-run-of-2026-12-08). Review blends of every body built are in `owner_review/` (git-ignored, an inbox). In short:

- **20 trials, 19 built**, each with a review blend; 8 pass every check their control passes.
- **The real Ocarina of Time's right thumb is a duct through its floor**, opening on the finger side. Built on our floor body (`oot-floor-rthumb-tube-v638`), a duct takes the right thumb's floor step from +18 to −55 cents by the uncalibrated cell network, counted as the real −71 is counted (−71 at the kernel's hole end correction of 0.8 instead of the real instrument's 0.938); on the thinner body (`oot-floor-thin-rthumb-tube-v638`) to −67 (−84 at 0.8). It asks for a right thumb hole of 14 to 15 mm and hangs 350 to 550 mm² inside the body (decision 24).
- **Tubes (decision 23) were built.** They enlarge the small bores by more than half and fail on hole layout, not on acoustics. One set passes every check: `tubes-mixed` (decisions 23 and 25).
- **The ramped wall at 30%** (`spencer-ramp30`) has its first capped mode on the screen, 1.291 to 1.300 × F6 by grid, not the 1.319 doc 15 quoted. 20% stays the tallest ramped wall with a margin (decision 17 is unchanged by this).
- **Bypass on the right thumb does not work on this body:** three shapes on the network and three built bodies, none raises E6 (decision 26).
- **A thinner body** (`oot-floor-thin-v638`) halves the A4 gap to the real instrument, does nothing for the right thumb, and fails a keep-out beside the window (decisions 27 and 28).
- **New code-only trial keys:** `hole_tubes_mm` (`presets.py`), `chamber_bypass` (`bypass.py`), `sheet_passages` (`passages.py`). No preset, param or limit changed. New desk tools: `tools/ecan_tube_study.py`, `tools/bypass_trunk_network.py`.
- **Left as found:** `tools/print_pose_study.py` takes only bodies with the 75 cm³ prefab's outside; `tools/chamber_sheet_network.py` now reads a hole's tube, so reruns of the 63.8 cm³ results stored on 2026-12-07 differ by up to 0.3 cents at 3 mm cells (the stored files were not rewritten); no trial was deleted (decision 22 is still open).

**Owner's review of 2026-12-08, and the work it asks for.** The plan is [doc 16](../docs/16-inside-printability-plan.md); nothing of it is built. In order: (1) the right thumb duct built as part of the floor, ending in it, a lens inside (ours runs past the floor and hangs); (2) a floor at one distance from the finger holes, as on both ECAN3 instruments; (1b) with it, the Eclipse's ridge between the hands, and the OoT's thick rim on the left thumb to even the two thumb holes; (3) fins under the inward tubes so they print without support, and the print-pose tool made to take 63.8 cm³ bodies. The owner keeps round holes outside for the look and accepts supports outside.

### F. The fingering: Taiwanese, decided 2026-12-09

**Decision (owner, 2026-12-09): the instrument follows the Taiwanese fingering.** Three charts agree hole for hole: the Nintendo Ocarina of Time chart (credits Otsuka), a 12-hole chart in the Aketagawa style, and the STL Ocarina chart. The owner supplied all three as pictures; they are not in the repository.

By position on the finger face, from the bulb end to the centre, the left-hand row opens at **C6, B5, A5, F6**. The left thumb opens D6 and the right thumb E6. Below A5 nothing changes: left subhole B4, right subhole C5, then the right hand from the tail inward, D5 to G5.

**What was wrong.** Our left-hand names are back to front. The real fingers, bulb end to centre, are index, middle, ring, pinky; our files call those places L_pinky, L_ring, L_middle, L_index. The order in `params/alto_c_12hole.toml` is right by finger name (ring A5, middle B5, index C6, thumbs, pinky F6), but each name sits on the wrong hole. Neither add-on layout matches the charts (`ocarina_addon/holes_layout.py`, read on 2026-12-09, not built):

| Place, bulb end to centre | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| The charts | C6 | B5 | A5 | F6 |
| Hand layout (`MIRACLE`) | F6 | A5 | B5 | C6 |
| Tape-test layout (`P0_RELATIVE`) | A5 | B5 | C6 | F6 |

**The reference studies carry the same reversed names**, so three orders have been applied to them, all wrong on the left hand: the study's (L_pinky at A5, thumbs at E6 and F6), the one before 2026-11-18, and the "standard" one of 2026-12-08. Their hole sizes stand; the note given to each left-hand hole does not. Checked on 2026-12-09 with our kernel on the stored ECAN3 hole sizes (a scratch run): in the charts' order the Ocarina of Time fits at 28.6 cents RMS with k_hole 0.95 (k_hole is the hole end correction), against 40.9 in the order of 2026-12-08 and 33.3 in the study's. The Eclipse is not settled by this (52.5 against 56.7 and 44.5).

A sweep of 2026-12-08/09 listed where the wrong orders reach. It was reported in the session, not written to a file. Its main items: the k_hole band quoted in `params` line 44 and the "0.938" of decision 24; the "makers enlarged the top holes" finding (decision 19); the hole-by-hole floor table of doc 15; the L_pinky tube of decision 23; `Miracle_M.md` sections 4.2 and 6.3; the patent partition check; five old reports in `addon_checks/` (P2-80-seed, P2-80-seedflat, P3-80-ov6, P0-110, P0-125). It also found the left thumb of the Ocarina of Time read as an 8.4 mm rim where the closer measurement gives 4.5 mm.

**Owner, 2026-12-09 (later the same day):** every reference follows the Taiwanese fingering except the Miracle M, whose fingering differs and is not yet identified. The left-hand rename was then made (the go-ahead of decision 29 b).

#### State after the correction sweep of 2026-12-09

Done, on branch `night/2026-12-08-internal-geometry`:

- **Add-on.** `ocarina_addon/holes_layout.py`: in both layouts the four left-hand names are swapped, so by place the left row plays C6, B5, A5, F6 from the bulb end. The left subhole's parent is `L_middle` (presets too). `ergonomics.LEFT` runs index to pinky from the bulb end; the hand-line code uses the ends of `LEFT` and `RIGHT`, not the words pinky and index. `params`: the order is unchanged; `l_thumb_from_l_pinky_mm` became `l_thumb_from_l_index_mm`; the η_w and k_hole comments are corrected (η_w is the window efficiency, k_hole the hole end correction).
- **Reference studies** relabelled by place and rerun: ECAN3 (`results.json`, `report.md`, `summary.md`), the kernel challenge, Spencer, Songbird, the patent partition check, the ergonomic reference folder. The Miracle M is relabelled by place and marked "fingering unknown".
- **Records.** Dated notes at the top of docs 01 to 09, 12, 14, 15, 16 and of the reference write-ups. `README.md` subhole line. The fingering chart (`docs/generated/fingering-chart-taiwanese.svg`, `tools/fingering_chart.py`).
- **Stage 2 rebuilt** (eight bodies, exit 0, no new failure). **Stage 3 rebuilt** with the synthetic constants: it failed then (the round-2 left subhole gap); the second pass below fixed it.

New reference numbers (3D files assumed in tune; not recordings):

| Instrument | One-volume k_hole, RMS cents | Cell network k_hole, RMS cents |
|---|---|---|
| Ocarina of Time | 0.95, 27 (was 0.90, 32) | 0.98, 16 (was 0.94, 20) |
| Eclipse | 1.11, 51 (was 1.04, 43) | 1.06, 34 (was 0.99, 35) |
| V0N3, order assumed | 1.07, 24 (was 1.05, 28) | 1.02, 26 (was 1.02, 27) |

Findings that changed: the right thumb's "enlarged hole" ratio is 1.29 on the Ocarina of Time and 0.79 on the Eclipse (was 2.23 and 1.35); the Ocarina of Time passes the on-paper gate with both models; a patent-style thumb wall leaves the left thumb 69 to 79% of its conductance (a loss of 20 to 30%, not 10 to 15%); in the kernel challenge the Spencer fits at 54 cents (rank 33 of 720), the Songbird at 51 (rank 74).

Test state at the commit: kernel 164 pass; study 3 pass; `tests.test_ecan_fingering_kernel` 4 pass; plain 162 of 163 pass, **1 fails** (item 1). Blender suite (finished 2026-12-09 02:03): 111 of 113 pass, 1 skipped (a base class), 1 failed only because it expected the old words "from L pinky" in a report line; the test now expects "from L index" and was not rerun. The extension suite was not run. Not in this commit, because they are another session's unfinished work: `ocarina_addon/cone_neck.py`, `tools/prototype_mouth_cap.py` and `tools/prototype_cone_neck.py` (the last also carries this sweep's three name changes: `L_ring` to `L_middle` in `NO_TUBES`, `L_pinky` to `L_index` in `LOW_HOLES` and in the tube table).

#### The corrective sweep, second pass (2026-12-09, later the same day)

Items 1 to 7 of the list that stood here were worked through on branch `night/2026-12-08-internal-geometry`, committed as `0bb4cab0` and pushed with pull request 7. What was done and found:

1. **Left subhole gap (decision 29 a, closed by the owner).** The left subhole (sub1) slides 11 mm from L_middle on P1 to P4 (10 mm until now; 11 is the top of the 7 to 11 mm rule). The taped P0 body gets its places of 2026-11-18 back: it has no hand, and following the charts' places had put the larger A5 hole beside sub1. Stage 2 and Stage 3 rebuilt: 8 of 8 and 7 of 7 bodies with no unexpected failure; the smallest round-2 edge gap is 3.65 mm (was 2.70). A slide asked at exactly 11 mm warned `ergo_subholes` from float noise (11.0000002 mm); that check now allows 0.001 mm.
2. **Synthetic files regenerated.** They were stale since 2026-12-06 (sub2 still had its tube). The invented position factors follow the left-hand places. A new kernel test compares every example file with what the generator writes. The synthetic fitted k_hole is 1.189 (was 1.172).
3. **Tests.** All five suites pass (counts in section 1). The one Blender failure was a test that still expected the 10 mm slide. `tools/run_tests.py` now prints the names of the failing tests; until now it showed only the last 12 lines, which hid them.
4. **Prefab rebuilt** (`cone-neck-checks.json` and the body report in `addon_out/`). No unexpected failure; the same expected failure (R_thumb 12.64 mm at nominal size) and the same four warnings. The smallest bores do not change (sub2 2.09, sub1 2.89, R_middle 2.99 mm). From the bulb end the left row is now C6 5.11 mm, B5 7.47, A5 6.31, and F6 7.78 mm, the centre hole beside R_index. Because the hole beside sub1 is now the B5 hole, the layout lengthens sub1's slide from 7.57 to 8.16 mm to keep the 2.5 mm gap. The chart is redrawn by name (`docs/generated/fingering-chart-taiwanese.svg`). The walled and the pockets-only test bodies (3.4 mm gap) were rebuilt too; their numbers are in section 3.
   - **A thin spike.** The walled test body failed `wall_thickness`: 0.16 mm of plastic at (−28.1, 11.6, 4.3) mm, beside the left thumb pocket. The prefab had the same spike; the check sampled 6000 of about 387,000 faces at random and missed it there. Explained and fixed later the same day (item 11): it was a pocket point left unpushed, not a folded triangle.
5. **Tracked reports.** Every stale report in `addon_checks/` is cited by a document, so none was deleted; rebuilding them would change the numbers the documents quote. `addon_checks/README.md` now says which reports are current and how to read the old left-hand names in the others.
6. **Night trials and decisions 19, 23, 24.** The real Ocarina of Time was rerun (`tools/chamber_floor_equal_analysis.py oot`): network k_hole 0.972 (was 0.935). In the Taiwanese order its floor steps are −55 cents at E6 (right thumb), −67 at F6 (the centre hole) and +13 at D6 (left thumb). Ten trials were rebuilt: `spencer`, `pockets`, the four floor bodies `oot-floor`, `-rthumb-tube`, `-thin`, `-thin-rthumb-tube` (63.8 cm³), and `tubes6-all`, `tubes8-all`, `tubes8-sub`, `tubes-mixed`. The floor bodies were rerun at k_hole 0.972 (`addon_out/night-2026-12-08/rerun-2026-12-09/`); doc 15 section 3 has the new table in a dated note.
   - **Decision 24.** The duct takes the right thumb's step from +20 to −49 cents (real −55) and the centre hole's from +18 to −49 (real −67). On the thinner body both reach −64. The left thumb now agrees in sign (+19 against +13). The left index and the holes from G5 to B5 move the wrong way with the duct (+19 to +29 against −8 to +1). The duct still asks for a right thumb of 13.92 mm at print size, 14.75 mm nominal.
   - **Decision 23.** `tubes-mixed`, the set that passed every check, now fails `hole_layout`: sub1 is pushed 2.52 mm (limit 2 mm) because its neighbour is the larger B5 hole. The other three tube trials fail as before.
   - **New failure.** `oot-floor-v638` fails `topology` (3 self-intersections), and so does `oot-floor-rthumb-tube-v638` (1 self-intersection, 1 degenerate triangle). These are Boolean accidents of the kind doc 14 already met. The cell network reads the bodies anyway; a print would not. After the cleanup fix of item 11, `oot-floor-v638` has 2.
   - **Tube study.** Steps 1b and 1c rerun. Its gate G1 read the right thumb as the last note (F6), and two sentences of its report were fixed text; both now follow the order and the numbers. G1 is still unsettled, now because moving the opening to the window's side (*cap*) makes the right thumb's step 27 to 28 cents more negative; opening the duct (*open*) moves it 7 to 8 cents. Step 1c (gate G2) keeps its verdict: the same two holes, the Eclipse's right ring and the OoT's left thumb, play more than 10 cents flatter as plain holes (10.3 and 17.9 cents on the note that opens them).
   - **Decision 19.** The "makers enlarged the top holes" comparison rested on the old order. In the Taiwanese order the right thumb's enlarged-hole ratio is 1.29 (Ocarina of Time) and 0.79 (Eclipse), not 2.23 and 1.35. The `-tuned` twins were not rebuilt.
7. **Small leftovers, done.** The ergonomics report labels the finger pitches "from the end hole: left index to pinky, right pinky to index". The Spencer hand overlay was rerun: the fitted hand shift and turn equal the preset's values; only the picture's labels changed. The fitter refuses a measurement file whose hole names and notes differ from the params' fingering (new kernel test). The layout signature, which decides whether fitted position factors apply to a body, now includes the template's hole places: a renamed template is a new layout. The tests that use left-hand names as plain labels still mean what they intend. The shell-edit trial cuts and tests the same hole name, so it needed no change.

#### What is left

8. **The other 25 chamber trials** in `addon_out/` were not rebuilt; their left-hand holes have the old sizes. Decisions 22 and 26 propose retiring most of them. Rebuild the rest only when a decision needs them; the `-tuned` twins also need their note offsets redone.
9. **Matplotlib** for the 12 ECAN3 study pictures (a download, the owner's call), then `analyze_model.py <model>`.
10. **Body-shape scripts** (`Analizes_ocarinas/Windway_and_body_shape/ceramic_volume_check.py`, `measure_body_windway.py`) still pick holes by the old names. Their inputs mix renamed files with reports never rebuilt (P3-80, P2-80-seed, P2-80-seedflat) and a hard-coded V0N3 table. Fix them by place once those inputs are rebuilt.
11. **The thin spike beside the left thumb pocket: done 2026-12-09** (a side session; added to pull request 7). It was not a folded triangle. The ray that sets one loft point's pocket depth ran exactly through a shell vertex and missed, so that point was never pushed out and left a 0.16 mm spike; `body._pocket_depth` now tries the ray again a tenth of a micrometre to one side. `wall_thickness` now probes every candidate face (about 167,000, about 2 s a body) instead of 6000 at random; the prefab and the walled test body both pass at 1.72 mm. The pocket fix made the prefab fail `topology` with one crossing at the neck's mouth end: the cleanup's last repair swings from round to round (1, 3, 0, 3, 0) and stopped at the first round that did not help; it now keeps its best round. Three Blender tests cover the ray, the full probe and the cleanup rule. Every body goes through the cleanup and the probe, so Stage 2 and Stage 3 were rebuilt: the same verdicts (8 of 8 and 7 of 7 with no unexpected failure); the thinnest plastic away from the voicing now reads 1.18 to 1.22 mm instead of 1.27 to 1.36 (every face probed, all pass); no other number moved beyond run times and float noise.
   - **Still open:** the two floor trials fail `topology`: `oot-floor-v638` with 2 crossings (was 3), `oot-floor-rthumb-tube-v638` with 1 crossing and 1 degenerate triangle. On them the repair swings in a fixed two-round cycle and makes two of the crossings itself (about 0.001 mm deep). A rework of `meshutil.repair_collinear_rows` is planned (merge row points closer than the rounding step, check each fan before keeping it; one to two hours plus 40 minutes of builds), not started: the plan, with four saved test meshes and a check script, is [its own hand-over](cleanup-repair-handover.md). The topology tolerance was not loosened: that is the owner's call. Only trial bodies are affected.
12. **Open from the first sweep:** the Songbird chamber volume (76 to 99 cm³ by its own dark-core data, not 101) and the left thumb rim of the Ocarina of Time (8.4 mm in doc 16, 4.5 mm in the night run's closer measurement). The keys `pinky_span` and `index_*` in `ergonomics.py` keep their comment (they mean the end and the centre holes).
13. **Miracle M** (decision 29 b): its fingering chart from the owner, then `Miracle_M.md` sections 4.2 and 6.3, `refit_thick_walls.py` and its rows in the kernel challenge.
14. **To `main`.** *Done 2026-12-09.* The other session's neck work was committed on its own (cap groove `60c2cd01`, pressure cap `f91c93b7`). The five suites then passed with it and the sweep together (section 1). The sweep is one commit. A pull request from this branch to `main` carries `prototype/cone-neck-yaw`, the night run, the cap and the sweep. No convention changed, so `CLAUDE.md` and `AGENTS.md` stay as they are. [Pull request 7](https://github.com/aleckmadrid/Parametric_alto_C_Ocarina/pull/7); the fixes of item 11 were added to it the same day.
15. **The voicing hash misses two inputs** (found by a review of pull request 7, 2026-12-09). (a) `bowl_cut.NORMAL_SMOOTH` went from 6 to 14 passes on 2026-12-06 (dated, to stop a fold beside the 10.22 mm ellipse). It shapes the bowl's round-over at the window edge on every bowl body, and their hashes did not change. (b) `cone_widen_exit_mm` is in `presets.UNHASHED_KEYS` though it widens the exit side of the window cut (its sibling `cut_widen_mm` is hashed); no preset sets it, and it does enter the η_w matching context. Nothing is measured, so no η_w is matched to the wrong body today. Fix before the first calibration print: put the constant, or a rule version, and the key into the hash. Every bowl body then gets a new hash, which costs nothing while nothing is measured (decision 27 is the same question for the window as built).
16. **Gaps in the trial keys and the headless template** (same review; none touches a default body). `thumb_patch_balance` with `chamber_sheet_mm` or `chamber_bypass` always fails with a misleading "the walls did not bring the chamber to its target": refuse the pair, as `thumb_partitions` is refused. With fitted constants, `sheet_passages` ducts are cut but left out of the sizing, without a warning: refuse it, as `hole_tubes_mm` is refused. On edited shells the sheet and the bypass may sit a little off the built holes. **For step A4:** `headless.py` writes the measurement template with the unscaled preset's calibration context, so on the proportional presets (the sculpt and grip family) fitted position factors would never match the body: write `body.info["calibration_context"]` instead.

Risks: the finger naming rests on the three charts and one chart's note that the middle fingers cover the subholes; nothing was printed. The V0N3 order is a guess.

## 3. Next steps in the print testing phase

The plan of 2026-12-06. [Doc 04](../docs/04-testing-phase.md) still gives the measuring method and the fit; its body lists (P0 to P4 at 65, 80 and 95 cm³) are not what will be printed (decision 3). Grams and hours are OrcaSlicer 2.5.0-rc estimates from the command line, made on 2026-12-06 with the owner's Elegoo Centauri Carbon 0.4 mm profile, the stock Elegoo PLA (1.25 g/cm³), tree supports from the bed only and a 5 mm brim. The slicing scripts were scratch work and are not kept.

### Before any print

1. **Kit** (decision 4): a water manometer (the measurement file refuses a note without a pressure); a recorder that saves uncompressed audio, for pitch and spectra, with a tuner for live feedback, both checked against one reference tone; drill-bit shanks as hole gauges and drill bits of 2.1, 2.9 and 3.0 mm to clear the small bores; feeler gauges of 1.0 to 1.2 mm for the windway exit; a scale reading 0.1 g. Rehearse once: one note recorded with its pressure in Pa and its pitch in Hz, written into a measurement file.
2. **A measurement file written from the finished build** (step A4), not the generic blank.
3. **Print settings** (decision 5). Start from the profile that printed the ECAN3 references, if it differs from the proposal below.
   - **Stand the body on its bulb end.** It leaves the least unsupported overhang inside the chamber, where supports cannot be removed. The windway's floor and roof, the 20° ramp and the labium print as vertical walls instead of stair steps. Supports touch only the outside of the neck and the bulb.

     | Orientation | Overhang inside the chamber | Supports | Solid body at 0.12 mm |
     |---|---|---|---|
     | On the bulb end | 548 mm² (about 380 under the partition walls) | 10.1 g | 4.4 h |
     | On the tail end (stands on 4.5 mm²) | 913 mm² | 14.1 g | 4.5 h |
     | Neck up | 1,996 mm² | 9.4 g | 4.6 h |
     | Flat, window up (the walls hang from the roof) | 2,610 mm² | 16.4 g | 5.2 h |
     | Flat, window down (supports on the labium) | 3,046 mm² | 17.5 g | 5.2 h |

   - **0.16 mm layers, solid infill** (on the bulb end: 93.7 g, 3.6 h). Standing, the windway's 1.2 mm height is set by the printed walls, not by the layer count, so 0.12 mm layers buy little. Put the seam away from the window.
   - **The collar** prints mouth end down, with no supports (5.1 g, 17 min). It is not in the air path, so its fit is mechanical only. Glue the contact area with a little adhesive, clear of the window and the windway.
   - **Risks of this orientation:** the undersides of the two partition walls print as unsupported shelves 6 to 7 mm deep; every finger-hole bore prints horizontal and sags at its top, so the bores are cleared with the drill bits.
4. **The pass line** (decision 6), proposed: the first body speaks cleanly on all 13 fingerings; three takes at one pressure agree within 10 cents, otherwise check the seal and record again; it gives a usable A4 and air volume. Walls: D6 to F6 on the walled body no more than 30 cents flatter than on the pockets-only body at a shared pressure, and every note speaks over the other body's pressure range. Repeat a borderline comparison; check the seals and the as-printed sizes before lowering any wall.

### The subhole gap of the test prints

Owner, 2026-12-06: the test prints may use a wider subhole gap; the add-on layout keeps 2.5 mm. Proposed for the test bodies: 3.4 mm, the Miracle's gap and the rule before 2026-12-05.

Rebuilt 2026-12-09 in the Taiwanese order: sub1's neighbour is now L_middle, the B5 hole (7.47 mm), larger than the old neighbour.

| | Add-on layout, 2.5 mm | Test prints, 3.4 mm |
|---|---|---|
| sub1 from L_middle, centre to centre | 8.16 mm (9.4 at the skin) | 9.06 mm (10.4 at the skin) |
| sub2 from R_middle, centre to centre | 5.58 mm (6.5 at the skin) | 6.28 mm (7.4 at the skin) |
| sub1 edge gap at k 0.8 / 1.0 / 1.1 | 2.99 / 2.40 / 2.10 mm | 3.88 / 3.30 / 3.00 mm |
| sub2 edge gap at k 0.8 / 1.0 / 1.1 | 3.04 / 2.87 / 2.79 mm | 3.74 / 3.57 / 3.49 mm |

Both trial builds have the 2.0 mm floor, voicing hash `ee4d2058d0a3` and no tube; `ergo_subholes` still warns on sub2. Both exit clean since the fix of 2026-12-09 (section 2 F, item 11): the walled body's 0.16 mm spike was a pocket point left unpushed, and the wall check now probes every face (1.72 mm on both). **The wider gap no longer holds whatever k the fit gives:** if the fit returns k_hole 1.0 or more, the left pair's edge gap drops under 3.4 mm (3.30 at k 1.0) and round 2 would have to move sub1 or accept less. The wider gap still keeps the finger off the open subhole for B4 to G5, so the calibration is not mixed with shading. What carries over to the 2.5 mm layout: η_w (the voicing hash does not change) and k_hole. The position factors of sub1 and sub2 move a little. Shading in the 2.5 mm layout is not measured by the test bodies: the samples and the draft print judge the feel, and the first playable body in the 2.5 mm layout measures it (B4 to G5 against the prediction from the test bodies).

### The prints, in order

| Step | Print | PLA | Time | Answers |
|---|---|---|---|---|
| 0 | Samples, printed as on the body (bores horizontal): the three small bores in a 3 mm wall (2.09, 2.89, 2.99 mm); L_middle (B5, 7.47 mm) with sub1 and R_middle with sub2 at 2.5 and 3.4 mm gaps; a 13.4 mm thumb hole; the collar on a short neck section, at the final settings | about 10–15 g (not sliced) | about 1 h | whether the bores print (otherwise a tube, owner 2026-12-06); the subhole spacing by feel; whether the plain control's thumb hole seals; the collar's 0.2 mm fit |
| 1 | Draft body in the **add-on layout** (2.5 mm), with its collar: bulb end, 0.28 mm, 2 walls, 10 % infill | 51 g | 1.5 h | the hands (decision 7) and which finger closes sub1; then saw it open: the wall undersides, sagging, loose strands |
| 2 | **Calibration body**, test layout (3.4 mm): 0.16 mm, solid | about 99 g | about 3.9 h | η_w·G_w from A4 and the measured air; the first playing verdict |
| 3 | Ream one large finger hole toward its fitted size and measure again | 0 g | – | a second size of one hole on one body: the fitter's profile estimate of k_hole |
| 4 | **Pockets-only body**, test layout, same process | about 99 g | about 3.9 h | the walls' effect (decision 8) |
| 5 | Plain control, only if decision 8 says so | 97 g | about 3.9 h | the short thumb passages, together with the pockets |
| 6 | Round 2: ream the bodies to the fitted diameters | 0 g | – | the corrected tuning; reprint (about 99 g) only to test the whole chain |

Steps 0 to 4: about 265 g and 10 printer hours; about 365 g with one failed body in reserve; the plain control adds 97 g. The old doc 04 plan was 1.5 to 2.4 kg.

The bodies to compare (trial builds of 2026-12-06 in `addon_out/`, not kept in git; the walled and pockets-only bodies rebuilt 2026-12-09 with the same thumb holes and modes):

| Body | Thumb wall | L_thumb / R_thumb at k 0.8 | First cavity mode | What differs from the walled body |
|---|---|---|---|---|
| Walled prefab | 2 mm | 8.96 / 10.81 mm | 1.34 × F6 | – |
| Pockets-only | 2 mm | 8.96 / 10.81 mm | 1.40 × F6 | the walls only (and the chamber's scale) |
| Plain control | 6.5 mm | 11.53 / **13.36** mm | 1.39 × F6 | walls, pockets, thumb passages and thumb holes |

The plain control's right thumb hole is over the 12 mm pad limit even at the print diameters (14.71 mm at k 1.0). All three hold 83 g of plastic: the outside is the same and the air is held at 75 cm³.

### Measuring (doc 04, "Measurements per body")

5. Air volume: tape every hole at its outer rim, fill with water, weigh; account for water in the window throat and the windway. Note the water and room temperatures.
6. Hole diameters with the gauges; say which bores were cleared or reamed, for the printer's diameter offset.
7. The 13 notes A4 to F6: three takes each after a minute of warm-up, each at its breath-curve pressure on the manometer. Repeat A4 with the normal grip to find leaks.
8. Speaking range per note: onset and break pressure, the break at least for A4.
9. Spectrum per fingering, to see whether a cavity mode reaches the top notes (the margin is 1.34 against 1.3).
10. Hand check untaped: each hole covered with a relaxed hand, wrists straight, balance on the right thumb and the tail; whether the thumbs seal on the 2 mm skin.

### After measuring

11. Fit the physical files apart from the synthetic ones: `python kernel/fit_measurements.py <files> --write-constants <file>`. Keep the walled and the pockets-only body as two shapes: their thumb holes must not share position factors. Review the fit's assumptions before any constant goes into sizing.
12. Act on the result (doc 12, phase 7): η_w for the hash goes into the calibration and the body is sized again; k_hole decides the volume ceiling and the right thumb hole (R_thumb reaches 12 mm at k 0.931 on this body); the walls' effect becomes a position factor or lower walls.
13. Round 2: corrected diameters at the frozen hole positions. A change that moves holes, changes the voicing or the air path gives the specimen a new identity.

## 4. Open decisions (the owner's)

The one list. Older lists in other documents are history; an item not here is closed or moot.

| # | Decision | Blocks |
|---|---|---|
| 1 | *Closed 2026-12-06 (owner):* 2.0 mm print floor; tubes only under it or for a bore that prints unreliably. Applied as one floor for every hole (step A2, done 2026-12-06) | – |
| 2 | First print: the body as calibration print (proposed, section 3), or a stub for this voicing first | any print |
| 3 | Stage 2 and 3 of doc 04 and the doc 10 baseline print (P4-bowl at 80 cm³): retire as the print route and keep their code as fixtures until the new route works end to end (proposed), or keep | print plan |
| 4 | Is a manometer available; which pitch tool | any print |
| 5 | Print settings, orientation, supports for the wall crests; how the collar is printed and glued (proposal in section 3; start from the ECAN3 profile if it differs). Since 2026-12-07 the orientation part is decision 20 | any print |
| 6 | The pass line of the print test (proposal in section 3) | any print |
| 7 | Hand layout: which surface the hand checks measure (cavity or outer skin; on the skin the hand span passes), the sideways limit, the 5° lean tolerance; whether the warnings of section 1 are accepted | print of a playable body |
| 8 | After the calibration body: the pockets-only body alone (proposed: it reads the walls with the same thumb holes), or also the plain control (its R_thumb is 13.36 mm at print size, over the pad limit). New on 2026-12-07: by the cell network the Spencer walls themselves put A4 11 to 13 cents flat and D6 to F6 6 to 9 cents flat against the pockets-only body, which the lumped model does not see. If that is real, a fit on the walled body reads it as wrong constants. Proposed: unchanged, but make the pockets-only body the second print without exception, so the walls' effect is measured ([doc 14](../docs/14-chamber-experiments.md#printable-spencer-walls)) | print plan |
| 9 | Pad limit for the thumbs judged on print or nominal diameters (R_thumb is 12.64 mm at nominal) | after the first fit |
| 10 | Scoop under the oval: Deep V or Deep U (`bowl_under_mm` 3.5 or 4.0); the build uses the "broader shoulder" recipe | none |
| 11 | Lip of 0.16 mm at the window edge: accept as a ledge or thicken to 0.18 mm | none |
| 12 | Elliptical windows: will a window-shape comparison be printed; add the 8.40 mm variant | D14 |
| 13 | Base ring 41 mm (code) or 38 mm (owner's edit). A 38 × 25.7 mm trial build fails the roof over the windway (1.26 mm, limit 1.32) and leaves 1.222 mm around the pipe (limit 1.2) | B7 |
| 14 | Licence file (the manifest says GPL-3.0-or-later; the repository has none, and `tools/pack_extension.py` packs none into the archive); minimum Blender version (5.1 or 5.2) | sharing the add-on |
| 15 | Low-voicing branch: merge into `main` or keep as an archive | D13 |
| 16 | Older calibration questions never closed (addon-v1-notes, "Pending owner decisions" 1 to 11, open problems 5, 7, 10, 28): review once after the first fit | round 2 |
| 17 | Thumb walls: keep the stock Spencer wall, take the broad blend (`thumb_partition_flank_per_height` 0.9), or take the printable wall of 2026-12-07 (`spencer-printable`: the bed side a 45° ramp, 20% of the section blocked). Hanging wall surface, bulb down: stock 276 mm², broad blend 214 mm², printable 139 mm². The printable wall blocks 20% / 20% against the stock wall's 17.8% / 22.1%, keeps the mode margin, uses 0.7 cm³ more plastic, and comes 10.5 mm from the labium (keep-out 10 mm). The broad blend blocks less (15.4% / 19.2%). Proposed: print the printable wall as the cut-up draft instead of the broad blend, then decide. If taken, it replaces the walled prefab in print steps 1, 2 and 4, and needs a preset of its own ([doc 14](../docs/14-chamber-experiments.md#printable-spencer-walls); [internal geometry handover](internal-geometry-handover.md), E2 and E6) | print steps 1 and 2 |
| 18 | Bypass bench test: print the control and 1.0 cm³ trays and sweep them, or leave the bypass as a digital study. It needs a sound source and a microphone that resolve a few hertz near 2 kHz; neither is chosen ([internal geometry handover](internal-geometry-handover.md), E4) | none |
| 19 | Lengthwise walls: the Eclipse-style sheet (`eclipse-sheet`), the floor after the Ocarina of Time (`oot-floor`), or neither. Both print standing with at most 5 mm² hanging, which the crosswise walls cannot. By the cell network the sheet is 16 to 28 cents flat from G5 to D6 and the floor 32 to 43 cents flat from B5 to D6 and 40 cents flat on A4; the lumped model sees nothing. Tuned twins exist (`-tuned`): holes resized by the network, within 5 cents of the control by that model, no hole over a limit. Two things stand against trusting them: the network is not calibrated, and it asks for far smaller hole changes than the ECAN3 makers made (2026-12-09: in the Taiwanese order the makers' right thumb ratio is 1.29 on the Ocarina of Time and 0.79 on the Eclipse, not 2.23 and 1.35, so this second objection is much weaker). **Later on 2026-12-07:** the floor was built at the Ocarina of Time's own 63.8 cm³ (a trial voicing, hash `5d6c7fc27fa2`, never measured) and put through one analysis with the real instrument. It does not behave like it: floor against no floor, A4 is 16 cents flat against the real 50, and the next resonance stays at 1.49 × F6 against 1.06. The volume, the real floor's lean and a smaller open floor (`oot-floor-lean`, `-open`, `-lean-open`) change little; what is left is the seed body, rounder and deeper than the Ocarina of Time's thin crescent ([doc 14](../docs/14-chamber-experiments.md#the-same-analysis-on-the-ecan3-ocarina-of-time-and-on-our-floor)). The "40 cents flat on A4" above is against the plain control. Proposed: stop here until the first calibration print is measured; keep sheet and floor off every calibration print; if one is taken further, the sheet first (smaller effect, A4 only 9 cents off) ([doc 14](../docs/14-chamber-experiments.md#hole-sizes-from-the-network)) | none |
| 20 | Print pose: on the bulb end upright (the proposal of section 3) or leaning 24° until the neck's mouth end touches the bed. Measured on the mesh, not sliced: the lean does not hurt the windway or the labium (voicing surfaces hang 114 mm² against 121), and cuts the room under the neck from 7.2 to 2.0 cm³. Inside the chamber it changes little. In both poses the bulb's rounded foot needs a raft or supports (545 mm² hangs upright, 674 leaning): the neck is not the only place. Proposed: slice both poses of the body chosen for print step 1 and take the lean if the slicer agrees ([doc 14](../docs/14-chamber-experiments.md#print-poses)) | any print |
| 21 | `thumb_patch_bowl_clear` (2026-12-07): make it the rule for every body with thumb pockets and no left wall, or keep it a trial key. Without it such a body has a 0.8 mm pad on the outside between the left thumb hole and the window. With it the pocket has a 60° step, 4 mm high, beside that hole (125 mm² of hanging pocket surface against 88). Proposed: make it the rule when the pockets-only body gets its preset (step A) | print step 3 |
| 22 | Chamber trials (2026-12-07, [doc 15](../docs/15-internal-geometry-plan.md)): the Spencer and patent walls are one device at two heights. Retire `spencer-refined`, `spencer-wide-flanks` and `patent50`, and the settled floor variants `oot-floor-lean-v638`, `-open-v638` and `-lean-open-v638` (outputs deleted, tracked reports kept). The patent's height stays a parameter, tested only if a print of the 20% wall shows a gain. If taken, decision 17 shrinks to stock or printable. Proposed: retire | none |
| 23 | Eclipse-style inward tubes (6 to 8 mm) on the low-note holes sub1, sub2, R_pinky, R_ring, R_middle and L_pinky as a trial (doc 15, step 2a). This reopens decision 1, which allows a tube only under the 2.0 mm print floor. The bores grow and become less sensitive to print error. Proposed: build it as a trial and keep decision 1 for every preset until a print compares a tube with a plain hole. **Built 2026-12-08** (`tubes6-all`, `tubes8-all`, `tubes8-sub`; [night report](../docs/generated/night-run-2026-12-08.md); L_pinky in this row is the centre hole's old name, the place of L_index since 2026-12-09): with 8 mm tubes sub1 grows from 2.97 to 4.84 mm and sub2 from 2.16 to 3.60 mm at print size, and a 0.1 mm bore error moves the note about a third less. Each body fails a layout check its control passes: a tube puts L_pinky over its 10 mm limit, sub2 is pushed 5.5 mm away when it and R_middle both carry tubes, and 8 mm on R_pinky ends 4.6 mm from the far wall. Standing on the bulb the tubes lie level and hang 140 to 500 mm² more inside the body. The sheet and 8 mm tubes do not fit together (`eclipse-sheet-tubes8` does not export). A set that passes every check exists: `tubes-mixed` (6 mm on sub1, sub2 and R_pinky, 8 mm on R_ring, none on L_pinky or R_middle). Proposed now: unchanged for the presets; if a tube is to be printed, compare one tubed subhole with a plain one on the print-step-0 samples before any body, and take `tubes-mixed` as the tube body. **Rebuilt 2026-12-09 in the Taiwanese order:** `tubes-mixed` now fails `hole_layout` too (sub1 pushed 2.52 mm, limit 2), because its neighbour is the larger B5 hole; no tube set passes every check now | none |
| 24 | Right thumb through the floor as a duct (2026-12-08, [doc 15 section 7](../docs/15-internal-geometry-plan.md#7-findings-of-the-night-run-of-2026-12-08)). The real Ocarina of Time has it. On our floor body it is the one change that moves the right thumb toward the real instrument (+18 → −55 cents; on the thinner body −67; real −71; at k_hole 0.8 instead of 0.938: −71 and −84; uncalibrated network, the duct's walls counted as removed with the floor). Its costs: the kernel asks for a right thumb of 14.1 to 14.8 mm on every duct tried (pad limit 12), and a shorter duct barely helps; our duct stands 13 to 19 mm free where the real one stands 9.6; it hangs 350 to 550 mm² inside the body; and the left index and left thumb move the wrong way. Dipping the floor toward the hole weakens it (−26). Taking it further needs new code: an oval or lens hole, and a floor that comes nearer the right thumb. The network's own setting for an open hole moves these figures by up to 25 cents. Proposed: stop on the desk; record the two printed ECAN3 instruments first (doc 15 step 3), then decide on the oval-hole option. **Owner, 2026-12-08:** wants the duct taken further, ending in the floor ([doc 16](../docs/16-inside-printability-plan.md), step 1), and prefers round holes outside; a ducted right thumb cannot be both round and under 12 mm by the current sizing, so that one hole is still to choose. **Rerun 2026-12-09 in the Taiwanese order** (network k_hole 0.972 for both, as the real instrument now fits; doc 15 section 3): the duct takes the right thumb from +20 to −49 cents (real −55) and the centre hole from +18 to −49 (real −67); on the thinner body both reach −64. The left thumb now moves the right way (+19 against the real +13); the left index and G5 to B5 still move the wrong way. The duct asks for a right thumb of 13.92 mm at print size, 14.75 nominal | none |
| 25 | Two rules found wanting by the tube trials (2026-12-08). (a) `holes_layout` keeps 2 mm between a subhole's tube and its parent's tube when the subhole gap equals the general gap (the 3.4 mm test gap), while the `inward_tubes` check excuses that pair and the code comment says the layout should too. (b) The 5 mm tube rule (`TUBE_CLEAR_WALL_MM`) measures along the tube's axis to the outer wall only: it never sees a sheet or floor, nor a wall beside the tube. Three tubes of the real Eclipse end 4.3 to 4.8 mm from its sheet. Proposed: fix (a) as a fault; for (b) add the sheet to the rule with a limit of its own of 4 mm, which passes every Eclipse tube. Neither touches a body without tubes | a tube on a sheet body |
| 26 | Bypass on the right thumb (doc 15 section 4): three shapes on the network and three built bodies (`bypass-pocket2`, `bypass-trunk35`, `bypass-trunk20`), none raises E6, the right thumb stays over 12 mm, and the bypass thins the shell at the finger holes. Proposed: retire the family with decision 22's list (the `chamber_bypass` key, its trials and `tools/bypass_trunk_network.py`; the record stays in doc 15 section 7 and the night report). Decision 18 (the bench coupons) then tests a mechanism with no body waiting for it: proposed to close it as "not printed" | none |
| 27 | The voicing hash and the window as built. `oot-floor-thin-v638` has a window wall 0.09 to 0.18 mm thicker than `oot-floor-v638` (the skin round the window sits higher on the flatter body), and both carry `5d6c7fc27fa2`. The hash is made from the voicing's inputs, so it can name two different built windows. Proposed: before a second body shape is calibrated, put the window's wall as built into the hash, or refuse a build whose built wall differs from the hash's by more than a set amount | the second calibrated body shape |
| 28 | A thinner, longer body under the floor. With the existing depth parameter alone (`oot-floor-thin-v638`) the A4 gap to the real Ocarina of Time halves and the next resonance falls to 1.30 × F6; the body fails `voicing_keepouts` at the windway exit and its first cavity mode is 1.26 × F6. Going further (a crescent section, the bowl refitted to the flatter skin) is a new body. Proposed: not before the first calibration print; if the floor is taken further at all (decision 19), the duct of decision 24 comes first, because the body does not move the right thumb | none |
| 29 | The fingering: decided 2026-12-09, Taiwanese (section 2 F); the left-hand rename is made. (a) *Closed 2026-12-09 (owner):* sub1 slides 11 mm on P1 to P4 and P0 keeps its 2026-11-18 places; Stage 3 passes again (smallest round-2 gap 3.65 mm). Still open: (b) the Miracle M's own fingering chart, wanted from the owner | the Miracle tables |
