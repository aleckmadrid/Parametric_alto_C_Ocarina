You are continuing an experiment on a parametric 12-hole alto C ocarina (a Blender add-on). Work in the worktree `D:\Users\alexv\Documents\GitHub\Parametric_alto_C_Ocarina\.claude\worktrees\ocarina-low-voicing-dish-009b14` (branch `claude/ocarina-low-voicing-dish-009b14`). Work unattended: nobody is there to ask. Your job is to refine one body, `s3-xB4`, which the owner picked from the round bowl run, into a clean and repeatable bowl. This run is narrow: change one thing at a time from `s3-xB4`, and keep what the owner chose.

## The owner's choice

After the round bowl run (50 bodies, `s3-xA1` to `s3-xK7`), the owner wrote on 2026-11-25:

- "From the run the one that hold more closely accurate is the P4-s3-xb4 work a plan to refine this approach in a subsequent run"
- and before that, on the pictures: "the outer dish keep it 1mm or 2 mm await from the thumb holes, in the images it doesn't get to close".

Asked what reads right in `s3-xB4`, the owner answered (2026-11-25): "What looks right, the voicing hole does not get some sharp edges to the sides, the  wide flow of the bowl that allows a seamless transition onto the shell, the round shape although it could be more elipsed but only if the height of the blend can be compromise if not a the more round look is acceptable since I also clarified that it should collide with the thumb holes"

My reading of that answer, to be checked against the owner's words where it matters:

1. **Keep: no sharp edges at the hole's sides.** The window's walls round into the bowl. Any trial that brings an edge back at the sides is worse.
2. **Keep: the wide flow, a seamless run from the bowl onto the shell.** No line at the rim.
3. **The outline:** centred and balanced on the voicing, the sides fixed by the thumb holes, slightly shorter along the body than `s3-xB4` (settled by the owner the same day; stage C).
4. **The dish must not collide with the thumb holes** (I read "should collide" as "should not", from the earlier note: 1 to 2 mm away).

**This choice overrides the run's own records.** The log, section 19 of `Low_voicing.md` and the handover grade `s3-xB4` a C, call family B a dead end ("the rule's flare is a funnel") and name `s3-xG8` (a straight window in a ray-cut bowl) as the best. Those are the earlier session's readings. Point 1 of the first prompt ("there is no funnel around it") was that prompt's reading of the photo, not the owner's. So:

- the wide flow from the window's wall into the bowl is **part of what was chosen**, not a fault to remove;
- the families that left the rule's window (C, F, G, I, J, K: straight walls, 2 to 3 mm beside the window) are not the main line any more.

## What `s3-xB4` is

`round_bowl_trials.py`, line 153: `ub(a=13.0, xc=11.0, b=13.0, lip=2.5, lip_out=9.0, rim_round=5.0, q=1.5, D=2.2)`, the one cutter `night_dish._bowl_cut`.

| | |
| --- | --- |
| Outline | round, 26 × 26 mm; from 2 mm above the window's upper edge to xw 24 |
| Flow from the window's wall | starts 2.5 mm down the wall (never below 2.6 mm), runs 9 mm out over the bowl (never more than 55 % of the way to the outline) |
| Rim | rounded over 5 mm, profile exponent q 1.5 |
| Depth | set 2.2 mm; **measured 1.55 mm** at the deepest outside the hole (beside it, at y ±6 mm) |
| Plastic under the bowl | 4.32 mm at the least (rule: 4 mm) |
| Plastic over the windway roof | 2.41 mm at the least (floor: 1.6 mm) |
| The rule's window walls | kept exactly up to 2.52 mm; above that the walls round into the bowl |
| Hole at the bowl's floor | xw 0 to 16.96, y −8.55 to +8.74 mm (the window is 8.89 × 9.05 mm) |
| Voicing hash | `5f3adc096c76`, unchanged |
| Checks | no unexpected failure. Fails `hole_limits[print]` and `hole_limits[nominal]` (thumb holes above the 12 mm pad limit), the failures every body of this series has and the runner lists as expected. Warns `shell_hole_walls`, `ergo_finger_pitch`, `ergo_hole_lean_side`. `volume_capped_air` −0.43 % (limit 0.5 %); `prism_thin` 0 |
| Gap to the thumb holes | **3.4 mm** (left), **11.6 mm** (right); the owner asks 1 to 2 mm |
| Surface | bowl p99 4.5° between faces, 2 % of faces over 3°; rim p99 12.6°, rim worst 52.8° |

Its one mark: walls rounded into the bowl above 2.5 mm (a window shape the hash does not see). It keeps the rule's window, the hash and the 4 mm under the bowl. **That low departure is a constraint of this run**, not an accident.

## What still differs, as I read the pictures

Open `images_s3/P4_s3-xB4_rg_*.png` (glossy), `_rv_*` (matte), `_thumbclose`, `_section`, and the photo `reference_photos/round_bowl_targets/target_3_blue_ceramic_round_bowl_four_views.png`. Check each point yourself. These are my readings, not the owner's.

1. **The rim is stepped near the foot of the neck** (upper left in the glossy face view): the bowl's 0.3 mm grid shows. The rim's worst angle, 52.8°, is probably there. Find it before you fix it.
2. **A bright wedge runs down the far slope** from the lip: the rule's ramp, with a line down each side. In the photo the floor beyond the hole is plain.
3. **A dark notch sits at the hole's upper left** in the three-quarter view from the tail, where the flow meets the windway's corner.
4. **A small raised lip stands at the window's upper edge** (the section picture). `s3-xA1` has the same one, so it comes from the windway roof's floor, not from `s3-xB4`'s settings.
5. **The rim is 3.4 and 11.6 mm from the thumb holes.** The owner asks 1 to 2 mm.
6. **The bowl is 1.55 mm deep** over 26 mm (6 % of its width). The first prompt guessed a tenth for the photo, unsure.
7. **The far rim is a soft band** in the matte views. It may be right as it is. The photo may show a rim that stands a little proud there; unsure.

## Read before you build

In `Analizes_ocarinas/Low_voicing/`:

- `Round_bowl_log.md`: section 3 for `s3-xA1` and `s3-xB1` to `xB4`, and sections 6 and 7 (the thumb holes, the owner's choice).
- `night_dish.py`: `_bowl_cut`, the whole of it, with its options (`lip`, `lip_out`, `lip_floor`, `rim_round`, `q`, `p`, `D`, `under`, `roof_mode`, `sig`, `grid`, `shift`, `rays`, `ray_x`, `keep_ramp`).
- `morning_trials.py`: `ub()` and what it adds (`TF`, `DENSE`, `SOFT`), `SK`, `soft()`.
- `round_bowl_trials.py` (`addr()`, `kcrest()`, `HOLES`) and `round_skin.py` (the crest and pad, the thumb-face mask, the holes' fade).
- `Handover_round_and_teardrop_voicings.md`: "What is known and holds for both options" and both "Traps met" lists.

## Fixed in this run

- Seed P4 at 80 cm³, the settings of `s3-oS3`: port 20°, pipe +4° and 57 mm, cone neck 25.4 → 15.2 mm tilted 6°, wall 3 mm on the deck and 6 mm on the thumb face, mesh refined within 30 / 24 mm of the window (`SK`).
- The round window: the soft length, tip radius 1.0 (`soft()`), 8.890 × 9.048 mm, 62.83 mm², hash `5f3adc096c76`.
- The one cutter (`_bowl_cut`): the rule's window walls kept up to about 2.5 mm, and 4 mm under the bowl.
- The thumb holes on the template. Their place in the voicing frame is in `night_grids/thumb_holes.json`: left xw 12.75, y −21.55, radius 5.47 mm; right xw 17.70, y +30.15, radius 6.34 mm.

## The stages

Name the trials `s3-yA1`, `s3-yB1`, ... (the prefix `s3-y` is free). Put them in a new file `round_b4_trials.py` on top of `round_bowl_trials.py`, and copy `round_run.sh` and `round_test_cut.py` so they load it. New cutter behaviour goes into `night_dish.py` only as **new options that are off by default**; every existing mode and trial must build as it does now. Prove that in stage A.

Change one thing at a time from `s3-xB4` in stages B to G. Combine only in stage H. About 30 bodies in all; fewer is fine if a stage settles early.

**A. The reference (2 bodies).**
- `s3-yA1`: `s3-xB4` again, unchanged. Its record must repeat (plastic volume, hole extent, depth 1.55, under 4.32). It is the first column of every sheet.
- **Never build under the name `s3-xB4`:** that would replace the chosen body's record, STL, grids and pictures. Every rebuild is `s3-yA1`, compared with the saved record `trials_s3/P4_s3-xB4.json` (plastic volume, hole extent, cutter volume 2426.576 mm³).
- After any edit to `night_dish.py`, build `s3-yA1` again and compare. If a number moved, the edit was not off by default.
- What limits the depth, read from `night_grids/cut_s3-xB4.npz` (checked 2026-11-25): beside the hole the depth is the profile's own (1.54 mm of the set 2.2 at y ±6 mm), with 4.46 mm under it, so about 0.45 mm of room. On the middle line beyond the lip the 4 mm rule binds (4.10 mm under the bowl, 1.8 mm deep where the profile asks 2.2). Stage E starts from this.
- Find where the rim's 52.8° sits (`morning_metrics.py` reads it; map it on the grid).

**B. The same shape, cleaner (5 to 6 bodies).** Nothing here should change the form; judge by whether the fault goes and nothing else moves.
- The grid: `grid` 0.2 and 0.15 mm against 0.3 (point 1). Watch the build time.
- The stepped rim at the neck's foot, if the grid does not remove it: the bowl's top 1 mm and 0 mm above the upper edge in place of 2 mm (`a`, `xc`), and the neck's own mesh refined at its foot if a hook allows it from outside.
- The notch at the hole's upper left (point 3): the directions the flow runs along (`rays` "normal" against the stadium, `ray_x`, `u_smooth`), and the sampling of the flow (`m_l`, `m_f`).
- The ramp's wedge (point 2): `keep_ramp`, a longer flow at the tip only, and a wider smoothing where the flow meets the bowl. The rule's ramp must stay the rule's on the middle line: 20° and a 0.4 mm edge, as the add-on's check reads it. If the wedge cannot go without leaving the rule's ramp, say so and leave it.

**C. The rim 1 to 2 mm from the thumb holes (6 to 8 bodies).** The owner's note. Measure every body's gaps; do not trust the outline.
- On `s3-xB4` the outline passes 3.15 mm from the left hole's edge and 11.55 mm from the right one, and the changed surface measures 3.4 and 11.6 mm: on this cutter the dish ends within 0.3 mm of its outline (the ray cutter's rolled rim ended about 1 mm inside). A different `rim_round` or q may move that, so fit each outline in two steps: build, measure, correct, build again.
- For each outline record the flow's length and the rim's roll all round beside `s3-xB4`'s (the flow is capped at 55 % of the way to the outline, so a different outline changes it).
- **The outline, settled by the owner (2026-11-25):** centred on the window and symmetric across it, the sides fixed 1 to 2 mm from the thumb holes, and slightly shorter along the body than `s3-xB4`. The owner: "this can be explored in an iteration".
  - **The sides:** fix the half-width first so the rim sits 1 to 2 mm from the left hole (`b` about 15 mm). The right hole is farther out on the template and then lies about 9 mm from the rim; do not push that side out to reach it.
  - **Along the body:** with the sides fixed, step the far rim in from xw 24 to 22, 20 and 19. The limit to state plainly: the rule's ramp (20° from a 0.4 mm edge) surfaces about 8 mm beyond the lip on `s3-xB4` (the hole ends at xw 16.96), so a far rim nearer than about xw 19 leaves no room for the flow below the lip. Cutting the ramp short is a change of the rule's ramp: one marked trial at most. Record where the flow below the lip starts to read as an edge.
  - A bowl longer along the body, shifted toward the tail (`shift`), or egg-shaped is off the main line: at most one, as a comparison column.
- Check on each that the thumb holes are unchanged: the same wall at each hole as on `s3-xB4`, and nothing of the bowl at their rims.
- **Do not move a thumb hole in the main line.** Moving the right hole 7 mm toward the window would give the photo's layout, but it is an ergonomic change, and 4 mm already failed `volume_capped_air` (`s3-xI5`). At most one marked trial, and only if a stage is short of ideas.

**D. The rim's roll (4 to 5 bodies).** On `s3-xB4`'s outline.
- `rim_round` 3, 4, 6 and 7 mm against 5; q 1.2, 1.8 and 2.0 against 1.5.
- A new option: the quintic shoulder of the ray cutter (`round_dish._quintic`, profile "shoulder") as the bowl's rim profile, ending level with the outside with no jump of slope or curvature. In the last run it gave the rim that read best in the glossy views (`s3-xF2`, `s3-xG3`).

**E. Depth, with the 4 mm kept (4 to 5 bodies).** Use stage A's answer.
- About 0.45 mm is free beside the hole before the 4 mm rule binds; nothing is free on the middle line. So `D` 2.6 and 3.0 with `under` 4.0 can add at most that: build them and say how much depth each really gives.
- A flatter floor (`p` 2.5 and 3 against 2.0) and q 1.2 put more of the set depth beside the hole without a larger `D`.
- More depth than that, inside the rule, can only come from more plastic:
  - a local pad: the thumb face thicker only under the far rim, through the thickness field (`round_skin.rskin`, key `pad`, with the holes' fade from family K). The pad with the one cutter is **untested**: build one first and check the record before planning more. Watch `volume_capped_air` (the body stands at −0.43 % of a 0.5 % limit, so little room is left) and `voicing_keepouts`.
- Separately, and named as a test of the 4 mm rule: `under` 3.4 mm, one body, for the look only.

**F. The flow (3 to 4 bodies).** The owner named the wide flow and the soft sides of the hole as what looks right. Do not shorten it; find out whether longer is better, and whether the sides can be softer still.
- `lip` 2.0, 3.0 and 3.4 (down the wall; it never starts below `lip_floor` 2.6 mm, and lowering that floor is a named change of the window's walls: one marked trial at most);
- `lip_out` 7 and 11 against 9.
- The short flows are already built (`s3-xB1` to `xB3`); put one of them beside these on the sheet and do not build more.

**G. A rim that stands proud on the far side (2 to 3 bodies, optional).** The crest of `s3-xG8` (0.35 mm high, 4.5 mm wide, faded toward the neck and within 1 mm of a thumb hole: `kcrest` in `round_bowl_trials.py`) with the one cutter. Untested pairing, as the pad. Keep it only if it helps in the glossy views.

**H. Together (4 to 6 bodies).** The best of B to G in one body, then two or three neighbours of it. Give the best three with every number that defines them, as section 19.5 does.

## How to build and look

From the root of the worktree, in Git Bash (the commands of the last run; the copies for this run load `round_b4_trials.py`):

    bash Analizes_ocarinas/Low_voicing/round_run.sh s3-yA1                      # builds 3 at a time, about 2 min each, then the raking-light and the glossy and matte views
    PYTHONIOENCODING=utf-8 "/c/Program Files/Blender Foundation/Blender 5.1/blender.exe" -b --factory-startup --python Analizes_ocarinas/Low_voicing/round_test_cut.py -- s3-yA1   # a cutter alone, 3 s; writes night_grids/cut_<trial>.npz
    python Analizes_ocarinas/Low_voicing/morning_plot_cut.py s3-yA1
    python Analizes_ocarinas/Low_voicing/morning_metrics.py s3-yA1             # creases, rim heights
    python Analizes_ocarinas/Low_voicing/prism_thin.py --ref s3-oS1 --cav s3-xC3 s3-yA1   # the plastic around the lip against the bare round window
    PYTHONIOENCODING=utf-8 "/c/Program Files/Blender Foundation/Blender 5.1/blender.exe" -b --factory-startup --python Analizes_ocarinas/Low_voicing/round_wide_grid.py -- s3-yA1
    python Analizes_ocarinas/Low_voicing/round_hole_gap.py s3-yA1              # the gap from each thumb hole's edge to the dish
    python Analizes_ocarinas/Low_voicing/sheet_series3.py --round              # sheets from morning_sheets.json
    python Analizes_ocarinas/Low_voicing/round_card.py OUT.png s3-yA1 --photo  # glossy views beside the photo: keep the file out of git

- The result of a trial is `trials_s3/P4_<trial>.json` and pictures `images_s3/P4_<trial>_*.png`. **Open the pictures of every trial**, at full size where a fault is small, and judge the surface against the photo and against `s3-xB4`. The checks do not judge the look.
- Test a cutter alone before building where you can.
- **At most three Blender builds at a time.** Two builds that share one work file corrupt it.
- The owner has Blender open on `OCA_sculpt_base.blend` (their own sculpt). Leave that process alone: never kill Blender processes by name.
- Write scripts with the Write tool; a Bash heredoc with triple quotes fails in this shell. Set `PYTHONIOENCODING=utf-8`.
- If a row fails only `cavity_mode_computed` with "no Python with numpy and scipy was found", the run was disturbed: build it again.

## Traps met in the last run

- The voicing frame's footprint also covers the deck side of the body. Any edit of the thickness field must be limited to the thumb face (`round_skin.rskin` does this); without it the skin folds or plastic lands on the deck.
- Where a dish ends against its outline depends on the cutter: about 1 mm inside for the ray cutter's rolled rim, within 0.3 mm for `s3-xB4`. Size by the measured gap.
- A crest or pad that reaches a thumb hole lengthens its chimney, which is a tuning change. Keep the holes' fade on.
- Pure cosine spacing along a profile gave zero-length edges and failed topology; mix it with even spacing.
- The first run's records call `s3-xB4` "2.2 mm deep". That is the setting. Quote measured depths.
- `round_bowl_vs_photo.png` and any card made with `--photo` contain the photo.

## Hard rules

- **Do not edit any add-on file:** `ocarina_addon/`, `kernel/`, `params/`, `tests/`, `tools/`, `docs/`, `calibration/`, `measurements/`. Change behaviour only from outside, by hooks and per-trial overrides, as `night_dish.py` does. Reading them is fine.
- **Do not commit and do not push.** Leave everything in the working tree.
- **Seed P4-80 only. No prints, and propose none:** the owner allows prints only once the implementation is refined (2026-11-19).
- **The round window is fixed** (soft length, tip radius 1.0, 62.83 mm²). The labium is the rule's on the middle line: 20° and a 0.4 mm edge, as the add-on's check reads it.
- **Never thinner than 1.32 mm anywhere. Around the lip, never thinner than the bare body's own labium** (`prism_thin.py`). **4 mm under the bowl** unless the trial is named as testing exactly that.
- **Mark every departure on the trial's record:** a new voicing hash; a window shape the hash does not see (walls rounded above 2.5 mm, as every body of this run); a named test of the 4 mm rule; a moved thumb hole; a failed check.
- **Report every check as it came out.** Do not loosen one, do not skip one, do not call a failing body passing.
- **Do not predict tuning beyond direction.**
- **The photo is a third-party image kept on this disk only.** Do not commit it, do not copy it elsewhere, and do not send it or any picture that contains it anywhere.
- Keep the earlier trials and their files. Add; do not rewrite `s3-m*` to `s3-q*` or `s3-x*`.
- Write records in plain, direct English, with the owner's words quoted where you rely on them.

## What to leave behind

- `Round_b4_log.md`: every trial with its settings, marks, checks, measured gaps and depth, and what the pictures show against `s3-xB4` and the photo. One line on why each stage stopped.
- Sheets in `morning_sheets.json` (one per stage, `s3-yA1` as the first column) and `sheet_s3_round_b4_best.png`.
- Section 20 of `Low_voicing.md`, a "Round bowl, B4 refined" block in `Handover_round_and_teardrop_voicings.md`, and the numbers that define the best three.
- A final message: the best three, what each still shows, every check that failed, and the decisions left to the owner.

## Decisions the run cannot make

Build both sides of each and leave the choice to the owner:

1. **How short along the jet:** the centred bowl with its sides fixed by the left thumb hole, and its far rim at each step; the owner picks the step.
2. **The flow:** as long as `s3-xB4`'s or longer (the owner wants it kept wide).
3. **A proud far rim** or a level one.
