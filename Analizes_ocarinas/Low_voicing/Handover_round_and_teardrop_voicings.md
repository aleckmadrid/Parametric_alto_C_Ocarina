# Handover: two voicing options for the low-voicing window, circular and teardrop (2026-11-25)

This hands over one line of the low-voicing experiment: the window on the thumb face of seed P4-80, and the outside around it. After four batches on 2026-11-25 it stands as **two voicing options, each with two ways to shape the outside**. Read this first; the full records are listed at the end.

## Where the work is

- **Location:** worktree `.claude/worktrees/ocarina-low-voicing-dish-009b14` (branch `claude/ocarina-low-voicing-dish-009b14`, from commit `f7e1553`).
  - It is not in `.claude/worktrees/low-voicing`: that session could not write there (the app refuses writes from one worktree's session into another's).
  - To bring the work across, copy the files listed under "Files", or commit them here and merge.
- **Nothing is committed or pushed.**
- **No add-on file is changed** (`ocarina_addon/`, `kernel/`, `params/`, `tests/`, `tools/`, `docs/`, `calibration/`, `measurements/`). Every change is a hook installed from outside (`night_dish.py`), or a per-trial override of the preset or of a parameter.
- **Working body of every trial:** P4-80, port 20°, pipe +4° and 57 mm, cone neck 25.4 → 15.2 mm tilted 6°, wall 3 mm on the deck and 6 mm on the thumb face, mesh refined within 30 / 24 mm of the window.
- **Nothing is printed, and no print is proposed** until the owner says the implementation is refined (owner, 2026-11-19).

## The owner's words that set the direction

- On the night run: "S3-nE10 still shows a less noticeable crease ... rather than a unified concave elipse cut"; "include rounded top and cut above the edge".
- On batch 2: "A visible edge is not acceptable, so we can cut deeper with a smaller cut ... have the voicing cut as just an extruded shape of the teardrop and the smithing made with a second book like the dish".
- On batch 3, with four photos of teardrop windows in hollows that follow the teardrop down the jet: "there is some inconsistency with our approach since we are looking to match the voicing cavity with a different voicing for tear drop shaped voicings"; "let's keep the simpler cut refined before without a complicated dish cut. Now let's explore a more tailored contour cut for this voicing and at the same time explore the same target shape but with a more round voicing".
- Then the "Window/Mouth shapes" board from Heuer's Video #3 (`references/heuer-frames/v3-window-mouth-shapes.jpg`, `docs/01-source-review.md` §5.2), and: "Prepare a handover for this circular and tear drop 2 voicing option approach".

The inconsistency the owner names: target 1 (the game render) shows a round hole in an oval dish, while our voicing is a teardrop. So the two options are a teardrop window with an outside that suits a teardrop, and a round window with the target-1 oval.

## The two options at a glance

| | Option A: teardrop window | Option B: circular window |
| --- | --- | --- |
| Window | The rule's teardrop: tip radius 1.0 mm, 9.65 × 8.81 mm, 62.83 mm², hash `bc6b77560773` | From the kernel's own teardrop family with a larger tip radius. Built so far: tip radius 3.7 mm, an egg 9.65 × 8.24 mm (hash `06d0e8a38945`), and 2.5 mm, a blunt teardrop 9.65 × 8.67 mm (hash `507db1c43af9`); both 62.83 mm². A true near-circle needs the soft length (see B3). |
| Outside 1: the morning's one cutter, an oval bowl | `s3-mU2`, `s3-mU7`, `s3-mV4` (`s3-mU6`: 38 mm with the left thumb hole moved) | `s3-oB2`, `s3-oB4` (egg); `s3-oB1`, `s3-oB5` (blunt). **The nearest to target 1 so far.** |
| Outside 2: a straight window and a hollow shaped to the teardrop | `s3-qP4`, `s3-qP6` (fuller), `s3-qP5` (long tail): **the look of the owner's photos** | `s3-oP3` (egg), `s3-oP4` (blunt) |
| Sheets | `sheet_s3_morning_best.png`, `sheet_s3_contour_prism.png` | `sheet_s3_round_windows.png`, `sheet_s3_round_prism.png` |
| Open first | `sheet_s3_contour_best.png` (both options side by side) | |

Every trial named in this table passes every check of the add-on.

## Option A: the teardrop window

### A1. One cutter, oval bowl (`night_cut = {bowl: ...}`, `night_dish._bowl_cut`)

The window's wall is the rule's cut up to 2.5 mm. Above that, a long round-over makes it flow into one concave oval bowl, with one clear rim closed all round. The bowl reaches 2 mm above the window's upper edge with a rounded top.

- **Best: `s3-mU2`.** Bowl 25 × 32 mm, 1.8 mm deep, round-over 2 mm down the wall and 7 mm out, sampled in 48 even steps, smooth top over the windway.
- **Variants:**
  - `s3-mU7`: a longer flow, 2.5 / 9 mm.
  - `s3-mV4`: 25 × 35 mm, 2.2 mm deep, the rim rounded 1.0 mm.
- **Measured (`s3-mU2`):**
  - the rule's cut is exact up to 2.52 mm (the outer face is at 4.0), and the ramp exact for 6.8 of its 9.9 mm;
  - the hole's edge is at 3.6–4.4 mm;
  - 4.09 mm of plastic under the bowl and 2.06 mm over the windway;
  - 3.7 % of the bowl's faces bent more than 3° (the night's best were 8–10 %).
- **Marked:** the window's walls above 2.5 mm, and the ramp's last 3 mm, are rounded into the bowl. The hash does not see this, and no print has checked it.
- **A tailored teardrop hollow is not possible on this base.** The rule's flare goes on widening above the outer face (12.8 mm sideways at its top), so it reaches any hollow that is shallow at its sides; the cutter refuses those (`s3-qA*`, batch 4). On this base, the oval is the shape.

### A2. Straight window, teardrop hollow (`night_cut = {prism: {..., contour: ...}}`, `night_dish._prism_bowl_cut`)

The window is a straight prism of the teardrop outline: a plain hole, as in the photos. A second solid shapes the outside, and the two are joined into one cutter. The hollow is the kernel's teardrop construction, scaled up and run on down the jet (`_contour_poly`):
- the hull of an ellipse around the window and a tip circle;
- 2 mm above the upper edge, 5 mm beyond the window sideways, 12 mm beyond the lip, tip circle 4 mm;
- the depth falls to nothing at that outline, steeper at the neck side and the sides (p 2.0), gentler downstream (p 1.3).

Because a prism has no ramp, the second solid carries the labium:
- On the middle line, from the lip to 4.5 mm beyond, it is the rule's own ramp (20°, the 0.4 mm edge). That is where the add-on's labium check reads it, from 0.5 to 4 mm beyond the lip.
- Around that, a bell-shaped correction (3.5 mm) fades over 3 mm upstream and 5 mm downstream.
- The ramp is level across beside the middle line (`v_tip = False`), with a labium floor (`labium_floor`): never thinner than both the rule's own labium and 1.4 mm.

The results:
- **Best: `s3-qP4`**, a shield-shaped hollow 19 × 24 mm, 2.6 mm deep. Variants: `s3-qP6` (6 mm sideways, tip circle 5 mm) and `s3-qP5` (16 mm beyond the lip, like the white ceramic photo).
- **Measured (`s3-qP4`):**
  - labium 20.00°, edge 0.400 mm, window 62.83 mm², all exactly the rule's;
  - window wall 0.47 mm at the lip, 2.92 mm on average, 3.87 mm at the upper edge;
  - plastic 2.42 mm beside the window, 5.62 mm beyond the named zone, 1.62 mm over the windway;
  - nowhere thinner than the rule's own labium (`prism_thin.py`).
- **Marked:**
  - **a new window shape** that the hash does not see (straight walls, 2.5–3.0 mm on average against the rule's outer face at 4.0);
  - **a named test of the 4 mm rule:** 2 mm of plastic beside the window, within 9 mm of its outline;
  - **the labium is level across** beside the middle line, instead of rising 13° each side from the pointed tip;
  - **the tuning is not predicted.** A lower window wall makes the notes sharp: the kernel's G_w at that wall, against a nominal 4 mm, says about +90 cents on a closed note with nothing else changed. That is the direction only; the real amount against the rule's own (flared, eta_w-calibrated) window is unknown.
- **Left to see:** a short faint V just below the tip, where the labium floor brings the rule's V back, and a soft shadow at the lip's height either side of it.
  - Keeping the rule's V (`s3-qP3`) shows a strip below the window.
  - Making it level without the floor (`s3-pA9`, `s3-pB*`) thins the labium past the rule: 3.6–12.9 mm² under 1.32 mm. Not allowed; kept only as records.

## Option B: the circular window

### B0. How the round window is made, and what is left to do

The kernel's teardrop is the hull of two circles: a broad end as wide as the window, and a tip circle at the labium (`kernel/voicing.py`). The tip radius is the parameter `voicing_rules.teardrop_tip_radius_mm`, 1.0 mm by the owner's decision of 2026-11-17. A trial overrides it (`addx(..., par=tipr(r))` in `morning_trials.py`, merged with the 57 mm pipe). The kernel then keeps the area (62.83 mm²) and the length, and solves the width. The windway width follows the window width, and the hash changes.

- **Built: tip radius 2.5 mm** (a blunter teardrop, 9.65 × 8.67 mm, hash `507db1c43af9`).
- **Built: tip radius 3.7 mm** (an egg, 9.65 × 8.24 mm, hash `06d0e8a38945`). At the medium length (9.65 mm) the egg is as round as the area allows: tip radius 3.9 is the kernel's limit, and 4.0 is below its smallest teardrop.
- **The bare builds** (`s3-oR1`, `s3-oR2`) match the kernel's width to 0.002 mm, with the labium at 20.00° and 0.400 mm.
  - They fail `voicing_keepouts`: the thick thumb face stands 0.127 mm above the outer face right at the window's upper edge, the same point and height as the night's bare `s3-nE1` (tip radius 1).
  - So the 6 mm face causes it, not the round window, and every cut below removes it.

**B3, a true near-circle, is not built yet.** At the soft window length (8.89 mm, `voicing_rules.default_rating = "soft"`) with a tip radius of 3.7–4.2 mm, the kernel solves a width of 9.03–9.04 mm: a window 8.89 × 9.03 mm, round in all but name. It is a "wide teardrop" (broad end an ellipse), which the family allows.
- It also shortens the cut-up (windway exit to labium) from 9.65 to 8.89 mm: Heuer's soft band, a different voice.
- **First step:** one bare build to confirm the width, the hash and `voicing_dimensions`, as was done for `s3-oR1` and `s3-oR2`; then the outsides below.

### B1. One cutter, oval bowl on the round window (target 1)

The morning's bowls, unchanged, on the round window.
- **Best: `s3-oB2`** (egg, the bowl of `s3-mU2`) and `s3-oB4` (egg, the longer flow). Also `s3-oB1` and `s3-oB5` (blunt, the bowls of `s3-mU2` and `s3-mV4`).
- **The look:** a near-oval hole in a clean oval dish, the funnel flowing in, one rim closed all round.
- **Measured (`s3-oB2`):** the rule's cut exact up to 2.52 mm, the ramp exact for 6.8 mm, 4.08 mm under the bowl, 2.03 mm over the windway, 3.4 % of faces over 3°. Nowhere thinner than the bare round window's own labium.
- **Marked:** a new voicing hash (against the 2026-11-17 rule), plus the one cutter's walls rounded from 2.5 mm up; unprinted.

### B2. Straight window, teardrop hollow, on the round window

The hollow of A2 on the round windows: `s3-oP3` (egg) and `s3-oP4` (blunt). It is as clean as A2, with a rounder hole.
- **Measured (`s3-oP3`):** labium 20.00° and 0.400 mm; window wall 0.53 / 2.52 / 3.95 mm; 2.37 mm beside the window; 1.62 mm over the windway; nowhere thinner than the bare round window's labium.
- **Marked:** the marks of A2 and B1 together.
- **Keep the level ramp with the floor on a round window.** Keeping the rule's ramp (`s3-oP1`, `s3-oP2`) leaves a U-shaped channel below the window: a round tip turns the V into a U with steep sides.

### B3, built (batch 5, later on 2026-11-25): the round window is the soft length, at any tip radius

A review of B0 corrects it: **roundness comes from the window's length, not from the tip radius.** A circle of the rule's area (62.84 mm² at 80 cm³) is 8.945 mm across. At the medium length a larger tip radius makes the window narrower (the egg is 9.65 × 8.24, width / length 0.85, against 0.91 for the rule's teardrop). At the soft length the window is round whatever the tip radius, so the tip decision of 2026-11-17 can stand.

- **Built:** `s3-oS1` (bare, soft, tip radius 1.0, hash `5f3adc096c76`), `s3-oS2` (bare, soft, tip radius 4.2, hash `8888eff459f5`), `s3-oS3` and `s3-oS4` (the same two with the bowl of `s3-mU2`). Sheet: `sheet_s3_round_soft.png`.
- **Measured (`s3-oS3`):** window 8.890 × 9.048 mm, 62.83 mm², labium 20.00° and 0.400 mm; the rule's cut exact up to 2.52 mm, the ramp exact for 6.6 of 9.9 mm; hole edge 3.5–4.5 mm; 4.19 mm under the bowl, 2.30 mm over the windway; 2.3 % of the bowl's faces over 3°; nowhere thinner than the bare `s3-oS1`. With tip radius 4.2 the width is 9.029 mm and the look is the same.
- **Checks:** the two with the bowl pass every check. The two bare ones fail `voicing_keepouts` as every bare 6 mm body does.
- **It holds near 80 cm³ only.** At the soft length the width / length is 0.82 at 65 cm³ and 1.41 at 95 cm³ (4 mm wall). A window that is round at every volume needs a length that follows the area (2·√(area/π)): 7.69 mm at 65 cm³ (W/h 6.4, under the 7–10 band), 10.16 mm at 95 cm³.
- **Marked:** a new voicing hash and a shorter cut-up (8.89 against 9.65 mm, Heuer's soft band): a different voice, unprinted.

## What is known and holds for both options

1. **Four causes made the night's dishes rough,** and all are removed in the cutters above:
   - the add-on's window walls were faceted at 12 levels (now rebuilt from its formula every 0.1 mm, matching its rings to 1e-5 mm);
   - the lip's flanks were one 4 mm facet (subdivided);
   - the cutter's profile was sampled coarsely (48 even steps);
   - a floor kept above the outer face cannot close on the domed skin (the bowl now follows the outside, with the 4 mm floor over the chamber).
2. **A crisp edge anywhere makes a second ring:** the funnel's top (`s3-mH1`), a lowered pocket (`s3-mJ2`), the ramp's end (`s3-mV3`).
3. **The top above the window's upper edge:** 2 mm is clean. 3.5 mm shows streaks where the cut crosses the neck's coarse facets; 5 mm shows clear ones.
4. **The windway roof** keeps the hole's rim high at the upper edge (3.3–3.9 mm), so depth can only come at the sides and downstream.
5. **The add-on's `wall_thickness` check measures "away from the voicing".** Around the lip, only `prism_thin.py` measures the plastic, against a bare body with the same window.
6. **The 7 mm thumb face fails `volume_capped_air`** (−0.57 %, limit 0.5 %) whatever the dish. 6 mm is the working depth.
7. **Every bowl clears the left thumb hole** without moving it up to 35 mm along the body. 38 mm needs the hole moved 3 mm toward the bulb (`night_thumbs`, an ergonomic change, `s3-mU6`).

## Decisions for the owner

1. **Teardrop or circular window.** The circular one is a new voicing against the rule of 2026-11-17. If circular: the egg at the medium length (tip radius 3.7, built), or the near-circle at the soft length (B3, not built).
2. **Which outside:** the oval bowl on the one cutter (A1 / B1), or the straight window with the teardrop hollow (A2 / B2).
   - A2 / B2 changes the window shape and needs 2 mm beside the window.
   - A1 / B1 keeps the rule's 4 mm, but rounds the window's walls from 2.5 mm up.
3. **For A2 / B2, the labium:** level across with a short V at the tip (`s3-qP4`), or the rule's V with a strip below the window (`s3-qP3`).
4. **Whether to tell the kernel about the chosen window, before any print.** For a straight or rounded-over wall, the kernel's window conductance must be told the new geometry (a new voicing record and hash), so that it sizes the chamber.

## Next steps, in order

**Newest first (2026-11-25):** the B4 run is done (block "Round bowl, B4 refined" at the end of this file). The owner picked `s3-yH7` as built (far rim at xw 22, no rim line, its flow, far rim level), kept the bowl centred and the right thumb hole where it is, and asked for a round that moves the left thumb hole farther and brings the design into the add-on with full testing: `low_voicing_round_H7.md` (not run yet).

1. **Show the owner the two sheets** (`sheet_s3_contour_best.png`, `sheet_s3_round_windows.png`) and get decisions 1 and 2.
2. **If circular at the soft length:** one bare build of B3 (`par = {voicing_rules.default_rating: "soft", voicing_rules.teardrop_tip_radius_mm: 4.0}` with the 57 mm pipe). Then B1 and B2 on it. Check the width (9.03 mm), the hash and `voicing_dimensions` first.
3. **Refine the chosen one on P4:** the lip's soft shadow, the short V, and the neck's facets above the window (refine the neck's own mesh at its foot if the top is to go higher than 2 mm).
4. **Tuning.** For a straight-walled window, work out with the owner how the kernel is to be told (a new window build field and hash). Then a Stage 1 stub of the chosen voicing, when the owner allows prints.
5. **Make the chosen cutter an add-on option** (the owner decides hashed or not), and build it on P0 to P3.

## How to rebuild

From the root of the worktree, in Git Bash:

    bash Analizes_ocarinas/Low_voicing/morning_run.sh s3-mU2 s3-qP4 s3-oB2 s3-oP3   # builds 3 at a time, about 2 min each, then the raking-light views
    python Analizes_ocarinas/Low_voicing/morning_metrics.py s3-mU2 s3-qP4             # creases, rim heights
    python Analizes_ocarinas/Low_voicing/prism_thin.py s3-qP4                          # the plastic around the lip against s3-mH1
    python Analizes_ocarinas/Low_voicing/prism_thin.py --ref s3-oR2 --cav s3-oP3 s3-oP3   # a round window against its own bare body
    python Analizes_ocarinas/Low_voicing/sheet_series3.py --morning                    # all sheets of 2026-11-25 (morning_sheets.json)

Test a cutter alone first, without building the body (3 s each; writes `night_grids/cut_<trial>.npz` and `cut_records.json`):

    PYTHONIOENCODING=utf-8 "/c/Program Files/Blender Foundation/Blender 5.1/blender.exe" -b --factory-startup --python Analizes_ocarinas/Low_voicing/morning_test_cut.py -- s3-qP4
    python Analizes_ocarinas/Low_voicing/morning_plot_cut.py s3-qP4

**Code map (`Analizes_ocarinas/Low_voicing/`):**
- `night_dish.py`, the hooks:
  - `_bowl_cut` (key `bowl`): A1 / B1. Main keys: `a`, `xc`, `b`, `D`, `lip`, `lip_out`, `even`, `m_l`, `roof_mode`, `rim_round`, `contour`.
  - `_prism_bowl_cut` (key `prism`): A2 / B2. Main keys: `D`, `under`, `under_near`, `near_r`, `hole_round`, `s_end`, `s_up`, `s_dn`, `sig_y`, `v_tip`, `labium_floor`, `contour`.
  - `_fine_rings`, `_contour_poly`, `_contour_field`, and the thumb-hole hook (`night_thumbs`).
- `morning_trials.py`: every trial of the day (groups `morning`, `prism`, `contour`, `round`). Helpers: `ub()` (the U bowls), `pbowl()` / `pbn()` (prism), `qp()` (prism with contour), `tipr(r)` (round window), `addx()` (a trial with parameter overrides).
- Tables: `morning_table.py` (bowls), `prism_table.py` (prism bodies). Measures: `morning_metrics.py`, `prism_thin.py`. Probe: `night_probe.py`. Explanation: `floor_vs_scoop.py`.

## Traps met

- **Bash heredocs** with triple quotes or long blocks fail: write scripts with the Write tool, then run them. Set `PYTHONIOENCODING=utf-8` (cp932 console).
- **At most three Blender builds at a time.** Two builds sharing one work file corrupt it.
- **Polygon gaps.** A hull stored as two far-apart points across its straight flank bows outward under angle interpolation; fill such gaps along the line.
- **Height-field grid cells that straddle the window's outline** take values from inside the window. Fill inside from outside, and set the lip's outline points to the rule's edge height; otherwise the lip is cut down (0.272 mm against 0.4).
- **A probe ray on an exact grid vertex can slip through.** Ignore lone points in thickness grids.
- **Bare 6 mm bodies** fail the outside keep-out at the upper edge (0.127 mm). That is not a property of the window shape.
- **The add-on's wall check skips the voicing.** Measure the lip region yourself.

## Files

New, all in `Analizes_ocarinas/Low_voicing/`, none committed:
- **Code:** `morning_trials.py`, `morning_run.sh`, `morning_test_cut.py`, `morning_plot_cut.py`, `morning_table.py`, `morning_metrics.py`, `prism_table.py`, `prism_thin.py`, `night_probe.py`, `floor_vs_scoop.py`.
- **Records:** `morning_grades.json`, `morning_sheets.json`, `Morning_run_log.md`, this file.
- **Plans:** `low_voicing_round_zB4.md` (2026-11-26, the run after H7: the owner's pick `s3-zB4` into the add-on, on branch `claude/round-bowl-addon`).
- **Outputs:** `floor_vs_scoop.png`; `sheet_s3_morning_*`, `sheet_s3_prism_*`, `sheet_s3_contour_*` and `sheet_s3_round_*` PNGs; `images_s3/P4_s3-{m,p,q,o}*`; `trials_s3/P4_s3-{m,p,q,o}*.json`; `night_grids/` (cut_*, probe_*, metrics_inside.json, cut_records.json, thin_vs_rule.json).
- **Stale:** the images and grids of `s3-qA1` to `s3-qA5` and `s3-oC1` are from a faulty-outline build; those trials no longer build.

Edited:
- `night_dish.py`: the bowl and prism cutters, the fine rings, the contour, the thumb hook. The night's modes are unchanged.
- `sheet_series3.py`: the `--morning` mode.
- `Low_voicing.md`: sections 16 to 18.
- `../../Experimental_lower_voicing_handover.md`: blocks for batches 2 to 4.

Full records: `Morning_run_log.md` (every trial, with a grade and the checks), sections 16 to 18 of `Low_voicing.md`, and the night's `Night_run_log.md` and section 15 for what came before.

## Round bowl run (2026-11-25, after B3): the round window in a round soft bowl, against the owner's photo

**Superseded in part (2026-11-25):** the owner picked `s3-xB4` after this run. Where this text calls family B a dead end or `s3-xG8` the best, read the last block of this file, "After the round bowl run" first.

The owner chose the round window ("this is the one that fits the lower voicing") and gave the target: four views of a blue
ceramic ocarina, a round window in a round, soft bowl ("target this voicing bowl shape like in the pictured ones, here is a
multi angle view"; `reference_photos/round_bowl_targets/`, third-party, not for git).

**Result: 43 bodies built, and none reaches the photo in full (no grade A).**
- **The best three are all B+ and all pass every check:**
  - `s3-xG8`: the nearest;
  - `s3-xG5`: the same bowl with a stronger crest;
  - `s3-xG3`: deeper, 2 mm beside the window.
- **What they share:** one round bowl, 23 × 26 mm, cut by the new ray cutter around a straight round hole. The rim rolls over a
  5 mm shoulder and stands a little proud on the far side (a crest of 0.35–0.5 mm in the wall).
- **What remains on the best** (checked at full size, flat-shaded):
  - a short tick (about 2 mm) below the hole, where the labium floor brings the rule's V back beside the level ramp;
  - a far slope steeper than the photo's in the low view;
  - faint concentric facet rings from the ray cutter (about 5°);
  - a short streak beside the hole at its widest point;
  - the crest's outer foot as a faint second contour.
- **Open first:** `round_bowl_vs_photo.png` (the photo above `s3-xG8` and `s3-xG5`, glossy, at matched angles; it contains the
  photo, so keep it out of git). Then `sheet_s3_round_bowl_best.png`.

**Full records:**
- `Round_bowl_log.md` (every trial, its marks, checks and grade);
- section 19 of `Low_voicing.md` (the best ten, the nine points, the dead ends, and the numbers that would define the bowl as a
  rule);
- `night_grids/rule_numbers.json`.

**Marks on all of the best:**
- a new voicing hash (`5f3adc096c76`, the round window at the soft length);
- a **new window shape** (straight walls, which the hash does not see);
- a **named test of the 4 mm rule** (2.0–2.6 mm of plastic beside the window, within 9 mm of it).

The crest is plastic added in the wall's thickness field. Nothing is printed. Tuning is not predicted beyond direction: a lower,
straight window wall makes the notes sharp.

**Dead ends, and why:**
- **B, the one cutter:** the rule's flare is a funnel at any setting.
- **D, one analytic bowl:** through the labium and the windway roof it must be a cup 15–20 mm across and 5.6 mm deep.
- **E, the bowl pressed into the wall:** the voicing's own solid stands inside the 6 mm wall around the window. Pressed below it,
  it leaves a collar and the labium is not cut; carved, it leaves a second ring.
- **The rule's V on the round tip:** a channel.
- **The loft and the smooth-minimum rim:** folds beside the window.

**Decisions for the owner:**
1. The straight-walled window with 2–2.6 mm beside it, or not. The kernel would have to be told about the straight walls (a new
   window record and hash) before any print.
2. The crest (the proud far rim), or a plain rolled rim (`s3-xI1`).
3. The depth: 2.6 mm beside the window (`xG8`, `xG5`, shallower and closer to the photo) or 2.0 mm (`xG3`).
4. The tick below the hole: accept it, or reopen the labium question (the level ramp with its floor, or the rule's V and its
   channel, `s3-xC9`).
5. The thumb holes: they stay where the template puts them. Moving one to the rim, as the photo, fails `volume_capped_air`
   (`s3-xI5`).

**How to rebuild the best one.** From the root of the worktree, in Git Bash:

    bash Analizes_ocarinas/Low_voicing/round_run.sh s3-xG8                     # build, raking light, the photo-matched views
    PYTHONIOENCODING=utf-8 "/c/Program Files/Blender Foundation/Blender 5.1/blender.exe" -b --factory-startup --python Analizes_ocarinas/Low_voicing/round_test_cut.py -- s3-xC3   # writes night_grids/cut_s3-xC3.npz, the chamber grid that prism_thin.py and round_skin.py read
    python Analizes_ocarinas/Low_voicing/prism_thin.py --ref s3-oS1 --cav s3-xC3 s3-xG8   # the plastic around the lip
    python Analizes_ocarinas/Low_voicing/morning_metrics.py s3-xG8             # creases, rim heights
    python Analizes_ocarinas/Low_voicing/round_card.py OUT.png s3-xG8 --photo  # glossy views beside the photo (keep out of git)
    python Analizes_ocarinas/Low_voicing/sheet_series3.py --round              # the round bowl sheets

The settings are in `round_bowl_trials.py`: `rays3(**dict(I1, D=3.2, under_near=2.6))` with
`night_skin=dict(refine=..., crest=dict(CR, h=0.35, w=4.5, neck_fade=1.0))`.

**New files (in `Analizes_ocarinas/Low_voicing/`, none committed):**
- **Code:**
  - `round_dish.py`: the ray cutter, key `rays`, and the skin hook;
  - `round_skin.py`: the bowl, crest and pad in the thickness field;
  - `round_bowl_trials.py`;
  - `round_run.sh`, `round_test_cut.py`, `round_skin_test.py`;
  - `round_views.py` (the matte and glossy views), `round_card.py`;
  - `round_table.py`, `round_family_d.py`, `round_rule_numbers.py`.
- **Records:** `Round_bowl_log.md`, `round_grades.json`; the round bowl entries of `morning_sheets.json`;
  `night_grids/family_d.json`, `night_grids/rule_numbers.json`.
- **Outputs:**
  - `sheet_s3_round_bowl_*.png` and `round_bowl_vs_photo.png` (not for git);
  - `images_s3/P4_s3-x*` (including `_rg_*` glossy and `_rv_*` matte), and `_rg_*` / `_rv_*` for `s3-oS3` and `s3-oP3`;
  - `trials_s3/P4_s3-x*.json`; `night_grids/P4_s3-x*.npz` and `cut_s3-x*.npz`.

**Edited:**
- `sheet_series3.py`: the `--round` mode and a branch for the ray cutter;
- `morning_metrics.py`: reads the ray cutter's outline;
- `Low_voicing.md`: section 19;
- this file.

The modes of `night_dish.py` are unchanged; `round_dish` hooks in on top of it.

**Traps met in this run:**
- **The voicing frame's footprint also covers the deck side of the body.** A thickness-field edit must be limited to the thumb
  face, or it thins or thickens the deck (the first `s3-xE1` failed; `s3-xG1` is faulty).
- **A pure cosine ring spacing at 110 rings** gave zero-length edges (`s3-xF4`, `topology`).
- **The smooth-minimum rim needs its mesh run out past the outline** (`s3-xJ1`).
- **Glossy views are smooth-shaded:** judge creases on the matte views and the crease map too.
- **Keep both photo files out of git:** the photo itself, and `round_bowl_vs_photo.png`, which contains it.

### Round bowl run, family K: the dish 1–2 mm from the thumb holes (the owner's note)

The owner: "the outer dish keep it 1mm or 2 mm away from the thumb holes, in the images it doesn't get to close". Seven more
bodies, `s3-xK1` to `xK7` (50 in the run). All pass every check, and the thumb holes are unchanged.

- **Before:** the best dish came 1.0 mm from the left thumb hole but 9.4 mm from the right one. The template puts the right hole
  about 9 mm further from the window.
- **Both holes at 1.6–1.8 mm** (`s3-xK6`, `xK3`, `xK7`): the bowl becomes a broad oval, 23 × 38–42 mm, set 5 mm toward the tail,
  with the window off-centre across it. The streak beside the hole at its widest points grows; holding the floor beside the window
  at 3.0 mm (`xK6`) softens it.
- **The left hole at 1.6 mm, centred** (`s3-xK5`, 23 × 28.6 mm): keeps the round look of `s3-xG8`, but the right hole stays
  8.2 mm off.
- **The photo's layout, a round bowl with both holes just outside it,** needs the right thumb hole about 7 mm nearer the window.
  That is an ergonomic change, not built: 4 mm already failed `volume_capped_air` (`s3-xI5`).

**Decision for the owner:** the broad oval (`xK6`), the round bowl to the left hole (`xK5`), or moving the right thumb hole.

Open `sheet_s3_round_bowl_K.png`. Gaps are measured with `round_wide_grid.py` and `round_hole_gap.py`; outlines are fitted with
`round_fit_holes.py`. The thumb holes are in `night_grids/thumb_holes.json`.

### After the round bowl run: the owner picks `s3-xB4` (2026-11-25)

The owner: "From the run the one that hold more closely accurate is the P4-s3-xb4 work a plan to refine this approach in a subsequent run".

- **Read this before the blocks above.** They grade `s3-xB4` a C, call family B a dead end and name `s3-xG8` the best. The owner's choice overrides that. The owner gave no reason.
- `s3-xB4` keeps the rule's window, the hash and 4 mm under the bowl. It is 1.55 mm deep and ends 3.4 / 11.6 mm from the thumb holes (asked: 1 to 2 mm).
- **Next step:** run `low_voicing_round_B4.md` (trials `s3-y*`, about 30 bodies). Nothing is built for it yet.
- The question of the right thumb hole (round bowl to the left hole only, a wide bowl to both, or the hole moved) is still open.

## Round bowl, B4 refined (2026-11-25, after the owner picked `s3-xB4`)

**Read this block first for the round window.** Prompt `low_voicing_round_B4.md`; record `Round_b4_log.md`; section 20 of
`Low_voicing.md`. Trials `s3-y*` (group `b4`) in `round_b4_trials.py`. 45 bodies built, 43 pass; nothing committed; no add-on file
changed; nothing printed.

**What the run kept from the owner's choice:** the rule's window (hash `5f3adc096c76`, the round window at the soft length), the
one cutter, 4 mm under the bowl, the soft sides of the hole and the wide flow.

**The best three** (`sheet_s3_round_b4_best.png`; all pass):
- `s3-yH7`: far rim at xw 22 (29.1 × 24 mm), no rim line, 1.46 mm from the left thumb hole, 1.32 mm deep;
- `s3-yH9`: the same with a soft rolled band at the rim (31.2 × 24 mm), 1.45 mm deep;
- `s3-yH10`: far rim at xw 24 (28.8 × 26 mm, the round proportion of `s3-xB4`), no rim line, 1.60 mm from the left hole, 1.56 mm deep.

**What changed against `s3-xB4`** (each a new option of `night_dish._bowl_cut`, off by default; `s3-yA2`, the reference rebuilt
after the edits, has `s3-yA1`'s record exactly):
- `top_follow`: the bowl held just under the outside above the window's upper edge. The raised lip there (the rim's worst crease,
  52.8°) is gone.
- `t1_fd` 0.4 and rays "normal": the notch at the hole's upper corners almost gone (band beside the hole max 47° → 8.5°).
- `rim_prof` "quintic" with `rim_out` 1.5 (or 0 for the rolled band): no rim line and no staircase at the upper corners (rim
  crease 10–11° → 1.4–2.0°). The staircase was the rim's crease crossing the cutter's rays, not the grid or the skin.
- `flow_smooth` 20: the lines that ran on from the ramp a little fainter.
- The outline's half-width refitted for each step (1.5 mm from the left thumb hole); the right hole stays 10 mm off.

**Still showing on all three:** the wedge below the hole (the rule's ramp, kept exactly for 6 mm beyond the lip; it cannot go
without leaving the rule's ramp); the neck's own coarse facets at its foot; a faint shadow at the hole's upper corners.

**Failed or refused:** `s3-yE5` (pad) and `s3-yG2` (crest on the rim) fail `topology`; the cutter refuses a top 1 mm above the upper
edge and a far rim nearer than xw 21. Depth inside the rule tops out at 1.94 mm; the named 3.4 mm test (`s3-yE6`) reaches
2.39 mm but brings the dish 0.40 mm from the left thumb hole.

**Decisions for the owner:**
1. far rim at xw 24 / 22 / 21 (`s3-yH10` / `s3-yH7` / `s3-yH3`);
2. the flow as `s3-xB4`'s or longer (`s3-yH4`);
3. a proud far rim (`s3-yH5`) or level;
4. no rim line or the rolled band (`s3-yH9`).

**The owner's choice (2026-11-25):** `s3-yH7` ("s3-yH7 (xw 22)"), which settles 1 and 4; then "Keep yH7's flow", which
settles 2; then "Keep it level", which settles 3. So `s3-yH7` as built is the owner's shape. Then "keep it centered, you can
try moving the left thumb hole farther, prepare a plan for an extra round of testing and iteration, in this case full testing
to incorporate with the main and keeping to the standards and researched theory". Next run: `low_voicing_round_H7.md`.

**How to rebuild** (from the worktree's root, Git Bash):

    bash Analizes_ocarinas/Low_voicing/round_b4_run.sh s3-yH7 s3-yH9 s3-yH10
    PYTHONIOENCODING=utf-8 "/c/Program Files/Blender Foundation/Blender 5.1/blender.exe" -b --factory-startup --python Analizes_ocarinas/Low_voicing/b4_preview.py -- s3-yH7   # a cutter's finished outside in 7 s
    python Analizes_ocarinas/Low_voicing/b4_preview_gap.py s3-yH7          # the left gap from the preview (reads 0.03-0.15 mm low)
    PYTHONIOENCODING=utf-8 "/c/Program Files/Blender Foundation/Blender 5.1/blender.exe" -b --factory-startup --python Analizes_ocarinas/Low_voicing/round_wide_grid.py -- s3-yH7
    python Analizes_ocarinas/Low_voicing/b4_gaps.py s3-yH7                 # the measured gaps
    python Analizes_ocarinas/Low_voicing/b4_numbers.py s3-yH7              # the numbers that define it
    python Analizes_ocarinas/Low_voicing/sheet_series3.py --b4             # the sheets

**New files** (in `Analizes_ocarinas/Low_voicing/`, none committed): `round_b4_trials.py`, `round_b4_run.sh`, `round_b4_test_cut.py`,
`b4_preview.py`, `b4_preview_plot.py`, `b4_preview_gap.py`, `b4_compare.py`, `b4_rim_map.py`, `b4_fit_side.py`, `b4_gaps.py`,
`b4_numbers.py`, `b4_strip.py`, `Round_b4_log.md`; `night_grids/b4_gaps.json`, `b4_notes.json`, `b4_numbers.json`,
`preview_*.npz`; `sheet_s3_round_b4_*.png`; `round_b4_vs_photo.png` (contains the third-party photo: keep it out of git).
**Edited:** `night_dish.py` (the options above, off by default), `night_views.py` (reads `metrics.json` tolerantly and writes it
atomically: three parallel runs had corrupted it), `sheet_series3.py` (`--b4`), `morning_sheets.json`, `Low_voicing.md`
(section 20), this file.

**Traps met:**
- `ub()` refuses the keys of `DENSE` (`m_l`, `m_b`, `m_f`); `round_b4_trials.b4()` builds the same dict and accepts any key.
- The flow cap needs at least 1.33 mm of room at the upper edge; a cap above 0.68 all round, or a top under 1.33 mm above the
  edge, is refused.
- Plastic added in the skin (pad, crest) under the one cutter's rim leaves self-intersections; a crest outside the rim is fine.
- The preview (`b4_preview.py`) shows the lower of skin and cutter, not the Boolean's trim line: judge rim zigzags on built bodies.
- Three `night_views.py` runs in parallel corrupted `night_grids/metrics.json` (fixed).

## Round bowl, left thumb hole moved (2026-11-25, Part 1 of `low_voicing_round_H7.md`)

**Read this block first for the thumb hole.** Record `Round_h7_log.md`; section 21 of `Low_voicing.md`. Trials `s3-z*` (group `h7`)
in `round_h7_trials.py`. 11 bodies built; nothing committed; no add-on file changed; nothing printed. Run on a Mac; every record is from Blender
5.1.2 (rebuilt 2026-11-26; first built on 5.2.0, the same bodies; see "On this machine" below). Part 2 (the add-on port) is on its own branch, `claude/round-bowl-addon`.

**What it kept:** `s3-yH7`'s bowl, centred and symmetric (the owner: "keep it centered"); the right thumb hole where it is; the round
window (hash `5f3adc096c76`); 4 mm under the bowl. **What it changed:** the left thumb hole, moved toward the bulb with
`night_thumbs = {"L_thumb": (ds, 0)}`, `ds` −2 / −4 / −5.5 mm: an ERGONOMIC CHANGE on every record.

**The reference:** `s3-zA1` = `s3-yH7` built again on the Mac: the record repeats (plastic 68.927 cm³, cutter 2903.7 mm³, gaps 1.46 /
10.00 mm, depth 1.32 mm, checks).

**The hole at each step** (same in B and C): 11.83 mm in a 6.01 mm chimney at every step; 12.9 → 14.8 / 16.7 / 18.2 mm from the
window; `ergo_thumbs` +9.8 → +7.8 / +5.9 / +4.5 mm (ok +4 to +10); capped air −0.43 → −0.30 / −0.17 / −0.09 %; cavity 1.36 × F6.

**Stage B (the bowl as `s3-yH7`):** `s3-zB2`, `s3-zB4`, `s3-zB55`: gaps L / R 3.45, 5.49, 7.05 / 10.00 mm; the bowl's numbers all
`s3-yH7`'s. **Stage C (the bowl widened, the dish about 1.5 mm from the hole):** `s3-zC2` (b 16.59, 1.61 / 8.25 mm), `s3-zC4b` (b 18.96,
1.52 / 6.35; `s3-zC4` at b 18.75 came 1.71 and was refitted), `s3-zC55` (b 20.45, 1.60 / 5.10): wider, flatter across, the flow at
the sides 4.8 to 7.0 mm. **Stage D** (diagonal) not built: nothing for a sideways part to fix.

**The best:** of B `s3-zB4` and `s3-zB2`; of C `s3-zC2` and `s3-zC4b` (`sheet_s3_round_h7_best.png`). **My pick: `s3-zB4`** (stage B,
`ds` −4 mm); against it, the owner's earlier 1 to 2 mm note, which C keeps.

**Failed or flagged:** the bare references `s3-zR2/4/55` fail `voicing_keepouts` (as `s3-oS1`); `ergo_rest_space` warns at 5.5 mm
(`s3-zR55`, `s3-zB55`, `s3-zC55`): the check's section through the L pinky crosses the moved thumb hole; the land is unchanged.
Every body fails the two `hole_limits` (expected).

**Decisions for the owner:** how far the left thumb hole moves (2, 4, 5.5 mm or not at all); whether the bowl widens with it (C) or
stays as `s3-yH7` (B).

**On this machine (Mac, exFAT, Blender 5.1.2 at `~/Applications/Blender-5.1.2.app`, the default in `round_h7_run.sh`):**
- The 5.1.2 rebuild repeats the 5.2 records: every check the same, volumes within 1.5e-6 cm³, gaps and moved holes identical
  (one `s3-zC2` grid within 0.019 mm). Details in `Round_h7_log.md`, "Rebuilt on Blender 5.1.2".
- Blender 5.2 (`/Applications/Blender.app`, not used for the records) refuses `modifier[identifier] = value` in `ocarina_addon/cavity_nodes.set_modifier_inputs`: every add-on build fails.
  The 5.2 form is `modifier.properties.inputs.<identifier>.value`. Part 1 patches it from outside (`machine_compat.py`); the add-on
  itself needs the fix (or Blender 5.1).
- exFAT writes `._<name>` twins; anything that globs `*.json` picks them up (`machine_compat.py` skips them in the record merge).
- System Python: `~/.venvs/ocarina` (numpy 2.5.5, scipy 1.18.1, matplotlib 3.11.2), passed as `OCARINA_PYTHON` by `round_h7_run.sh`.

**How to rebuild** (worktree root):

    bash Analizes_ocarinas/Low_voicing/round_h7_run.sh s3-zA1 s3-zB4
    ~/Applications/Blender-5.1.2.app/Contents/MacOS/Blender -b --factory-startup --python Analizes_ocarinas/Low_voicing/round_wide_grid.py -- s3-zR4 s3-zB4
    ~/.venvs/ocarina/bin/python Analizes_ocarinas/Low_voicing/round_hole_gap.py --ref s3-zR4 s3-zB4     # never without --ref for a moved hole
    ~/.venvs/ocarina/bin/python Analizes_ocarinas/Low_voicing/b4_gaps.py --ref s3-zR4 s3-zB4
    ~/.venvs/ocarina/bin/python Analizes_ocarinas/Low_voicing/sheet_series3.py --h7

**New files** (none committed): `round_h7_trials.py`, `round_h7_run.sh`, `round_h7_test_cut.py`, `machine_compat.py`,
`Round_h7_log.md`, `sheet_s3_round_h7_A_C.png`, `sheet_s3_round_h7_best.png`, `night_grids/h7_notes.json`,
`night_grids/thumb_holes_s3-zR2.json`, `_s3-zR4.json`, `_s3-zR55.json`. **Edited:** `round_hole_gap.py`, `b4_gaps.py`,
`b4_fit_side.py`, `b4_preview_gap.py` (`--ref`), `b4_preview.py` (loads `round_h7_trials`), `sheet_series3.py` (`--h7`),
`morning_sheets.json`, `Low_voicing.md` (section 21), this file.

**Traps met:**
- `round_hole_gap.py` without `--ref` rewrites `night_grids/thumb_holes.json` (the template's places; other scripts read it).
- A moved hole needs a bare reference with the same move, or the old place and the new opening both count as "the dish".
- The cutter preview read 0.13 to 0.20 mm low on the wider C bowls (0.06 on `s3-zA1`); the dish reaches less far past a wider outline.
- The close thumb-face crop (`_thumbclose`) cuts the left hole off; use the full thumb-face view and the bulb-side three-quarter.

## After the H7 round: the owner picks `s3-zB4` (2026-11-26)

The owner's answers to decisions 13 to 17 of the build notes (`prompts/addon-v1-notes.md` on branch `claude/round-bowl-addon`):
- **"s3-zB4"** (13, 14): the left thumb hole moves 4 mm toward the bulb (`ds` -4, `dw` 0); the bowl is `s3-yH7`'s, not widened (stage B).
- **"Keep 4.0 mm wall"** (15): V0 stays 80 cm3 with the wall at the window as the throat; the t_eff sizing stays an unused option.
- **"Keep as option"** (16): the round bowl stays the add-on's variant `P4-bowl`, off by default; rule version 3 stays the default.
- **"Local commits only"** (17): the add-on work stays in local commits on `claude/round-bowl-addon`; nothing pushed, no pull
  request, no merge.

Plan: `low_voicing_round_zB4.md`. What that run did on the add-on branch (4 commits after the H7 run's 6; nothing in this worktree
but this block):
- `[P4-bowl]` carries `thumb_offsets_mm = { L_thumb = [-4.0, 0.0] }`. `P4-bowl-80-zb4`, the variant as it is, is `P4-bowl-80-L4`
  byte for byte (the add-on's `s3-zB4`); with the move off it is `P4-bowl-80-yh7` byte for byte.
- The add-on builds on Blender 5.2 (`cavity_nodes.set_modifier_inputs`, the fix of `machine_compat.py`); the records stay 5.1.2's.
  This worktree's copy of the add-on is older and still needs `machine_compat.py` on 5.2.
- Decision 18, measured with `tools/exit_corner_plastic.py` (nothing changed): on rule version 3 the plastic over the windway's
  roof at the exit corners is 0.44 mm at the least (xw 3.4, a step 0.07 mm wide under the flare; the "0.35 mm" was a stretch along
  z beside the throat wall), and under the windway's floor, over the voicing pocket, a plate 1.09 to 0.66 mm. On `P4-bowl-80-zb4`
  (pipe +4 deg) that plate is 0.42 mm at the exit plane and 0.18 mm at xw 3.5, thinner than one extrusion line. `s3-zB4` and
  `s3-yH7` are built the same way; their own files were not measured. Whether to accept it is the owner's.
- No print proposed. Left to the owner: decision 18, the first print of the bowl's stub when prints are allowed, pushing the branch.
