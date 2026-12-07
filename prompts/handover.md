# Hand-over

State on 2026-12-06, branch `prototype/cone-neck-yaw` (7 commits ahead of `main`, pushed). This is the file to read first. It holds the current state, the next steps and the one list of open decisions. Update it at the end of every session; do not start another list elsewhere.

- Conventions and project structure: [CLAUDE.md](../CLAUDE.md).
- Evidence for every number below: the [project review of 2026-12-06](../docs/generated/project-review-2026-12-06.md).
- History up to 2026-11-26 (checkpoints C0 to C6, the November rules, the kernel and add-on APIs): [addon-v1-notes.md](addon-v1-notes.md). It is frozen; where it and this file differ, this file holds.

**Nothing has been printed or measured.** Every absolute number is pre-calibration. **Owner, 2026-12-06: the print floor is 2.0 mm** (a 2 mm subhole prints correctly on a 0.4 mm nozzle). Inward tubes are used only when a configuration sizes a bore under that floor, or when a printed bore proves unreliable.

## 1. Where the project stands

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
| Holes | subhole gap 2.5 mm; no tubes: every bore is above the 2.0 mm floor (the least is sub2, 2.09 mm) |

Build it (about 3 minutes; output in `addon_out/P4-bowl-sculpt-grip-75-cone-neck-lean/`):

```bash
blender -b --factory-startup --python tools/prototype_cone_neck.py -- --variant lean
```

Options: `--ellipse-mm 8.89` or `10.22` (elliptical window; 7.56 fails), `--bowl-half-length <mm>`.

**The build exits clean since step A2 (2026-12-06).** The 2.0 mm floor is in the params, `hole_limits[print]` passes and no hole has a tube; the smallest bores are sub2 2.09, sub1 2.89 and R_middle 2.99 mm. The only failure is the expected one at nominal diameters (below).

**Warnings on this body** (soft checks, to judge on a mock-up): hand span 49.3 mm left (rule 50 to 60); sub2 5.6 mm from R_middle (rule 7 to 11); thumbs along the hand axis; wall at the holes 1.99 to 3.15 mm against the rule's 4 mm. Expected failure at nominal diameters: R_thumb 12.64 mm over the 12 mm pad limit.

**Thin margins to watch on any change:**

| Check | Value | Limit |
|---|---|---|
| Plastic at the mouth face of the pipe | 1.231 mm | 1.2 mm |
| Plastic around the pipe | 1.298 mm | 1.2 mm |
| First cavity mode | 1.34 × F6 | 1.3 × F6 |
| Left thumb hole edge to the bowl outline | 1.14 mm | none set (seal check passes) |
| Lip at the window edge under the windway floor | 0.16 mm | reported as a ledge; the bowl hand-over asked for 0.18 mm |

**Tests** (2026-12-06, macOS, Blender 5.2.0 LTS): kernel 163, plain 150 (2 skipped), Blender 96 (1 skipped), extension 4; all pass. No test builds the cone-neck body.

## 2. Next steps in the program

In order. A is what makes everything after it possible.

### A. Turn the prefab into a preset

1. Add a variant in `ocarina_addon/presets/variants.toml` holding what are now constants in `tools/prototype_cone_neck.py`: the yaw, the window shift, the base ring, the bowl, the subhole slides and the 2.5 mm gap. Drop the tube-free list (`no_tube_holes`): with the 2.0 mm floor no hole of this body needs a tube, and a future body that sizes a bore under the floor gets one from the kernel's rule. Let the script and the panel read it. Compute the chamber length instead of the constant 129.33 mm (a `shortcut:` in the script, wrong at any volume but 75 cm³). Move `BODY_COLOR`, `COLLAR_COLOR` and `base_preset` out of `tools/prototype_neck_collar.py`, then delete that script.
2. *Done 2026-12-06.* `[constraints] hole_min_d_mm = 2.0` in `params/alto_c_12hole.toml`, dated: one floor for every hole (decision 1). The same value drives the tube rule (`kernel/holes.plan_tubes`), so every stage body lost its tube on sub2 (and on sub1 at 65 cm³). The stage reports and the eight Stage 2 body reports were rebuilt: voicing hashes unchanged, holes moved at most 0.012 mm, other diameters at most 0.007 mm. The tube tests pass their own 3.0 mm floor, and a Blender test builds P0 at 65 cm³ with it, so the tube code stays covered. Dated notes in docs 02, 03 and 04 and in `addon_checks/README.md`. **One cost:** with no tube in the synthetic round-1 set, the fitter's profile estimate of k_hole is a little less tight (half-width 9.9 % median with ±5-cent noise, 9.1 % with the tube; still inside the 15 % rule). One hole of a printed body measured at two sizes (reamed between the takes) gives it the second size it needs.
3. Make the report describe the cone neck. Today the rules' neck is built and thrown away, and the report still lists it (37.2 × 25.4 mm base).
4. Write the body's report to `addon_checks/` and add Blender tests for it (cone neck, collar rim "above", bowl, the 2.0 mm floor with no tube).
5. Panel: the cone dialog's defaults are the first demo (P4 at 80 cm³, lean 9°, base 46 × 25.7, no collar); every build dialog starts at 80 cm³, which the sculpt presets (ceiling 75 cm³) refuse.

### B. Record the design

6. Write `docs/13-cone-neck-and-collar.md`: the decision, the numbers of section 1, the trials of 29 November and 5–6 December (flush neck, collar, neck depth, lean against shift), and why the 7.56 and 10.22 mm ellipses failed. The only record today is the review and script comments.
7. Compare the owner's hand edit (`…-lean-owner-edit-2026-12-06.blend` in `addon_out/`, git-ignored) with a fresh build and list what the code did not take over. Known: the owner's base ring was 38 mm, the code uses 41 mm to keep the roof plate.

### C. More necks and bodies (the owner's direction)

8. Bring the low-poly cage into the add-on for the shell as well as the neck. The owner's 126-point cage fitted the built shell within 0.46 mm (rms 0.08 mm) in a scratch test. Export at subdivision level 3 or more: prints must be smooth, never faceted.
9. Fingerprint the cage, not the subdivided mesh, for the calibration identity of an edited shell (`shortcut:` in `shell_edit.py`): today a re-meshed copy of the same edit gets another identity.

### D. Housekeeping

10. Tests: `tools/run_tests.py` and `tools/pack_extension.py` default to a Windows Blender 5.1 path; the extension test's "own profile unchanged" check looks at a Linux path and checks nothing on macOS; two cavity-mode tests skip unless `OCARINA_PYTHON` is set. Docstrings and the manifest say Blender 5.1; every run is on 5.2.
11. Scripts that no longer run: `tools/thumb_audit/backface_audit.py` and `backface_locate.py` (read a deleted build), `tools/scoop_scratch/glossy_cut.py` and `glossy_views.py` (import from a removed worktree), `Analizes_ocarinas/Neck_volume/neck_trials.py` and `throwback_trials.py` (set the removed "neck" style). Fix or delete.
12. Documents still outdated: docs 02, 04 (line 92), 09, 10; `Decisions_2026-11-18/decisions.md`; `Neck_volume.md` and `Window_cutout.md` outside their live sections. List in section 10 of the review.
13. Branches: open a pull request from `prototype/cone-neck-yaw` to `main`. `claude/ocarina-low-voicing-dish-009b14` holds the low-voicing records (`Analizes_ocarinas/Low_voicing/`, 15,733 files) that `variants.toml` cites: merge it or keep it as an archive branch.
14. Elliptical windows: 8.89 mm builds clean; 10.22 mm builds on the 24 mm bowl but the collar's lower rim dips over the window; 7.56 mm fails (window wider than long). Proposed, not applied: an 8.40 mm variant; size the mouth face from the pipe corners.

## 3. Next steps in the print testing phase

The plan of [doc 04](../docs/04-testing-phase.md) was written for plain test bodies (P0 to P4 at 65, 80 and 95 cm³) and stubs that are now retired. It still gives the measuring method and the fit. What to print has to be decided again.

### Before any print

1. **Decide the first print and what calibrates the voicing** (decision 2). Hash `ee4d2058d0a3` has no η_w and no stub. Two routes: the first body is the calibration print (its all-closed note A4, with the air volume measured, gives η_w·G_w), or a stub is made for this voicing (preset `S0` and `tools/stub_eta_w.py` are kept for that; the stage 1 command is not).
2. **Decide what happens to Stage 2 and Stage 3 of doc 04** (decision 3). They still run and are tested, but describe bodies nobody plans to print.
3. **Kit** (decision 4): a water manometer (the measurement file requires a pressure for every note; without one it cannot be loaded), a pitch recorder or tuner, drill-bit shanks as hole gauges, a scale reading 0.1 g.
4. **Print settings and orientation** (decision 5): doc 04 leaves the settings open; doc 12 §8.4 says the orientation and supports for the partition wall crests block the print. Add: how the collar is printed and glued (0.2 mm clearance, never tested).
5. **Write the pass line down before printing** (decision 6). Proposal from doc 12: D6 to F6 no more than 30 cents flatter on the walled body than on its control; every note holds over the control's pressure range.
6. **Optional cheap print first:** the grip mock-up (`P4-bowl-sculpt-grip`, no voicing needed) answers the hand questions (decision 7) before a playable body is printed.

### The print

7. Print at the k_hole 0.8 diameters (small on purpose; holes are corrected or reamed up afterwards).
8. Bodies: the prefab at 75 cm³; a control without pockets and walls if the walls' effect is to be read; a third body (pockets, no walls) if k_hole is to be measured. The fitter's k_hole estimate needs one hole at two sizes (decision 8).

### Measuring (doc 04, "Measurements per body")

9. Air volume: tape every hole, fill with water, weigh.
10. Hole diameters with the gauges.
11. The 13 notes A4 to F6: three takes each after a minute of warm-up, room temperature noted, each at its breath-curve pressure on the manometer.
12. Speaking range per note; the break pressure at least for A4.
13. Spectrum per fingering, to see whether a cavity mode reaches the top notes (the margin is 1.34 against 1.3).
14. Hand check untaped: each hole covered with a relaxed hand, wrists straight, balance on the right thumb and the tail; whether the thumbs seal on the 2 mm skin.

### After measuring

15. Fill the measurement file (blank: `measurements/template-blank.toml`) and fit: `python kernel/fit_measurements.py <files> --write-constants <file>`.
16. Act on the result (doc 12, phase 7): η_w for the hash goes into the calibration and the body is sized again; k_hole decides the volume ceiling and the right thumb hole; the walls' effect becomes a position factor or lower walls.
17. Round 2: corrected diameters at the frozen hole positions.

## 4. Open decisions (the owner's)

The one list. Older lists in other documents are history; an item not here is closed or moot.

| # | Decision | Blocks |
|---|---|---|
| 1 | *Closed 2026-12-06 (owner):* 2.0 mm print floor; tubes only under it or for a bore that prints unreliably. Applied as one floor for every hole (step A2, done 2026-12-06) | – |
| 2 | First print: the body as calibration print, or a stub for this voicing first | any print |
| 3 | Stage 2 and 3 of doc 04 and the doc 10 baseline print (P4-bowl at 80 cm³): keep as calibration route, or retire | print plan |
| 4 | Is a manometer available; which pitch tool | any print |
| 5 | Print settings, orientation, supports for the wall crests; how the collar is printed and glued | any print |
| 6 | The pass line of the print test | any print |
| 7 | Hand layout: which surface the hand checks measure (cavity or outer skin; on the skin the hand span passes), the sideways limit, the 5° lean tolerance; whether the warnings of section 1 are accepted | print of a playable body |
| 8 | Print a control body and a third body (pockets, no walls), or accept that walls and short chimneys cannot be told apart | print plan |
| 9 | Pad limit for the thumbs judged on print or nominal diameters (R_thumb is 12.64 mm at nominal) | after the first fit |
| 10 | Scoop under the oval: Deep V or Deep U (`bowl_under_mm` 3.5 or 4.0); the build uses the "broader shoulder" recipe | none |
| 11 | Lip of 0.16 mm at the window edge: accept as a ledge or thicken to 0.18 mm | none |
| 12 | Elliptical windows: will a window-shape comparison be printed; add the 8.40 mm variant | D14 |
| 13 | Base ring 41 mm (code) or 38 mm (owner's edit) | B7 |
| 14 | Licence file (the manifest says GPL-3.0-or-later; the repository has none); minimum Blender version (5.1 or 5.2) | sharing the add-on |
| 15 | Low-voicing branch: merge into `main` or keep as an archive | D13 |
| 16 | Older calibration questions never closed (addon-v1-notes, "Pending owner decisions" 1 to 11, open problems 5, 7, 10, 28): review once after the first fit | round 2 |
