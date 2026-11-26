You are continuing an experiment on a parametric 12-hole alto C ocarina (a Blender add-on). Work in the worktree `D:\Users\alexv\Documents\GitHub\Parametric_alto_C_Ocarina\.claude\worktrees\ocarina-low-voicing-dish-009b14` (branch `claude/ocarina-low-voicing-dish-009b14`). Work unattended: nobody is there to ask. Your job is to produce a wide range of built, checked and pictured experiments on one narrow problem, the round voicing bowl of the owner's photo, so that the owner can pick a direction. Breadth and honest records matter more than one polished result.

## The problem

The voicing (the window and labium) sits on the thumb face of the body, in a wall that is 6 mm thick there. The owner has chosen the **round** window for this low voicing ("this is the one that fits the lower voicing", 2026-11-25) and now gives the target for the outside around it:

- `Analizes_ocarinas/Low_voicing/reference_photos/round_bowl_targets/target_3_blue_ceramic_round_bowl_four_views.png`: **the target.** Four views of one blue glazed ceramic ocarina: a round window in a round, soft bowl. The owner: "target this voicing bowl shape like in the pictured ones, here is a multi angle view".

Look at this picture first, all four views, before you read any code. It is a third-party image kept on this disk only: do not commit it (it is not covered by `.gitignore`), and do not copy it elsewhere. It shows another maker's instrument, so take **proportions** from it, never millimetres.

What I read in it. Check each point against the picture yourself; the ones marked "unsure" are for you to settle by trying both readings.

1. **The window is a plain round hole.** Slightly irregular (cut by hand), with a crisp edge and at most a narrow bevel. There is no funnel around it and no separate ramp wedge: the bowl's floor runs straight up to the hole's edge.
2. **The bowl is close to round,** at most a little longer along the body than across it. It is about 2.5 to 3 window diameters wide.
3. **The window sits in the upper half of the bowl,** toward the neck. The bowl's top runs up to the foot of the neck (the metal band).
4. **The floor is one concave surface,** like a thumb pressed into clay. It is deepest near the window. In the low view (bottom right) the hole lies in the lowest part of the bowl.
5. **The rim is a soft rolled shoulder, not a line.** It shows as a broad band of highlight a few millimetres wide. This is the largest difference from our bowls, whose rim is a crisp line.
6. **Unsure: the rim may stand a little proud of the body** on the side away from the neck (the bright crescent in the two top views, with a second highlight below it). It may also be only the glaze. Try both.
7. **The labium ramp is the bowl's floor.** Beyond the far edge of the hole the floor rises gently to the rim. Nothing marks where a ramp ends.
8. **The two thumb holes sit just outside the rim,** one on each side, each about as large as the window. The right one touches the rim's shoulder.
9. **The bowl is shallow against its width** (my guess: depth about one tenth of the width). Unsure; measure it from the low view.

Where our best body stands. `s3-oS3` (sheet `sheet_s3_round_soft.png`, open it) is the round window with the morning's bowl. Against the photo it differs in five ways:

- its rim is a crisp line (point 5);
- a funnel shows around the hole, because the window's wall is rounded over 2 mm down and 7 mm out (point 1);
- the ramp reads as a wedge inside the bowl (point 7);
- the bowl is 25 × 32 mm, long along the body, with the window near its middle (points 2, 3);
- it is 1.4 mm deep, which reads flatter than the photo (point 9).

The bar is the look, read by eye from the pictures against the photo: one soft round bowl, a plain round hole in it, no second ring, no crisp line. A body that passes every check but shows facets, a funnel, a seam or a hard rim has not reached the target.

## Read before you build

In `Analizes_ocarinas/Low_voicing/`:

- `Handover_round_and_teardrop_voicings.md`: the whole of it. The block "B3, built" is the round window; "What is known and holds for both options" and "Traps met" save you hours.
- `Low_voicing.md`, sections 15 to 18, and `Morning_run_log.md` for single trials.
- `night_dish.py`: the cutters. `_bowl_cut` (one cutter: the rule's window, a round-over, the bowl) and `_prism_bowl_cut` (a straight window and a second solid that carries the bowl and the labium ramp). Also `_fine_rings`, `_contour_poly`, `_contour_field`, `night_skin` and the thumb-hole hook.
- `morning_trials.py`: every trial of 2026-11-25, with the helpers `ub()`, `pbowl()`, `pbn()`, `qp()`, `soft()`, `tipr()`, `addx()`.
- `blend_fillet.py` (a rolling-ball smoothing on a voxel field) and `uneven_wall.py` (the thick thumb face).
- `ocarina_addon/voicing_geo.py` and `kernel/voicing.py`, read only.

## The working body and the window (fixed)

Seed P4 at 80 cm³ only. Settings as in `s3-oS3`:

- port 20°, pipe +4° into the chamber and 57 mm long;
- cone neck 25.4 → 15.2 mm, tilted 6°;
- wall 3 mm on the deck, 6 mm on the thumb face, mesh refined within 30 / 24 mm of the window (`SK`);
- **the round window: the soft length, the rule's tip radius 1.0** (`soft()` in `morning_trials.py`): 8.890 × 9.048 mm, 62.83 mm², voicing hash `5f3adc096c76`. Roundness comes from the length, not from the tip radius, so do not vary the tip radius.

The bare body with this window is `s3-oS1`. It fails `voicing_keepouts` as every bare 6 mm body does; any cut around the window removes that.

## The approaches

Give every family a letter and number its trials `s3-xA1`, `s3-xA2`, ... (group `bowl`; the prefix `s3-x` is free). Put them in a new file `round_bowl_trials.py` on top of `morning_trials.py`, the way `morning_trials.py` sits on `night_trials.py`. New cutter code goes into `night_dish.py` as new modes, or into a new module that hooks in the same way; the modes that exist must keep building as they do.

Start with family A (the measure), then B and C in parallel, since they are the two bases everything else varies.

**A. Measure the photo, and make our pictures comparable (do this first).**
- Take fractions from the four views: bowl width / window diameter, bowl length / width, where the window's centre sits along the bowl (0 at the neck end, 1 at the far end), rim band width / bowl width, and depth / width from the low view. Write them in the log with how sure each one is. Turn them into millimetres only through our own window (8.89 mm).
- Add four camera views that match the photo's four angles (straight at the thumb face and close; three-quarter from the tail side; three-quarter from the bulb side; low and grazing along the body). `pictures()` in the runner shows how views are added.
- Add a glossy render of those four views (a dark blue glossy material and one soft light). The photo shows the form through its highlights, and a matte grey render hides exactly what the owner will judge. Keep the matte views as well.
- Build `s3-oS3` again with the new views as the reference column of every sheet.

**B. The one cutter, retuned to the photo (the rule's window kept up to 2.5 mm).** Base: `_bowl_cut` as in `s3-oS3`. It keeps the rule's cut and its 4 mm under the bowl, so it is the lowest risk. Vary:
- the outline: round and near-round (try 24 × 24, 26 × 26, 24 × 27, 26 × 30 mm), placed so the window lies in the upper half (`xc`);
- the round-over at the hole, made short so that no funnel reads (`lip` 0.4 to 1.2, `lip_out` 1 to 4), against the long flow of `s3-oS3`;
- the rim as a rolled shoulder: `rim_round` from 2 to 5 mm (the code was written for about 1 mm; extend it if it breaks), and a softer profile exponent `q` > 1;
- the depth and the floor's shape (`D`, `p`), with the 4 mm under the bowl kept.
- Its limit, to state plainly if you meet it: the rule's flare widens to about 13 mm at the outer face, so the hole at the bowl's floor is wider than the window and the ramp shows. If no setting hides the funnel, say so and stop varying this family.

**C. A plain hole in the bowl: the straight window with a second solid (a new window shape).** Base: `_prism_bowl_cut` as in `s3-oP3`, on the soft round window, with a round outline in place of the teardrop contour. This is the photo's construction: a straight hole, and the bowl's floor is the ramp.
- Keep the level ramp with the labium floor (`v_tip = False`, `labium_floor = True`); on a round tip the rule's V becomes a channel (`s3-oP1`).
- Vary the outline (round, as in B), the depth, the hole's edge (`hole_round` 0 to 1 mm), how far the rule's ramp is held on the middle line (`s_end`), and the fades (`s_up`, `s_dn`, `sig_y`).
- Every trial of this family is **a new window shape that the hash does not see** and **a named test of the 4 mm rule** (about 2 mm of plastic beside the window). Mark both on every record. Measure the labium with `prism_thin.py` against the bare `s3-oS1`: nowhere thinner than both the bare body's own labium and 1.32 mm.

**D. One analytic bowl through the labium.** A single smooth surface z = B(x, y) in the voicing frame, with no patches: a tilted spherical cap, a paraboloid, or a radial profile about a centre set downstream of the window. Choose it so that:
- at the labium edge it passes through the top of the edge (0.4 mm) with the rule's ramp angle (20°) along the jet;
- at the window's upper edge it leaves the plastic the windway roof needs (1.6 mm over the roof);
- it meets the outside at the rim.
The window is then the straight prism cut through it, as in C. Solve the radius and the tilt from these three conditions, and report what bowl width and depth they force: that says whether the photo's proportions and the rule's labium can both hold on a 6 mm face. Same marks as C.

**E. The bowl pressed into the wall, not cut.** Draw the bowl in the wall-thickness field (`night_skin`: `dish`, `smooth`), so the outside is one smoothed surface, and cut only the straight window through it. The night run found that a smoothed thickness field gives the softest surface of all, "an organic, thumb-pressed look", but too soft to read as a dish and with the window's ring inside (`s3-nD1`, `s3-nD5`). A straight window has no ring, so the fault may be gone. Vary the dish's size, its rim width and the smoothing (iterations, radius). The labium ramp still has to be made: by the second solid of C limited to the ramp, or by shaping the thickness field to 0.4 mm at the lip.

**F. The rolled rim.** On the best of B to E, make the rim a convex shoulder of 2 to 5 mm radius:
- in the cutter's profile (a Hermite or quintic run from the floor's slope to the outside's slope, with no jump of curvature at either end);
- or as a last pass: a rolling-ball fillet (`blend_fillet.py`) limited to a ring around the rim, so that the window, the labium and the holes are not touched.
Compare both with the crisp rim in the glossy views.

**G. A rim that stands proud (point 6).** Add plastic in a ring around the bowl through the thickness field: a low crest 0.3 to 0.8 mm high and 3 to 5 mm wide, strongest on the side away from the neck, fading to nothing toward the neck. Watch three things and record them:
- `voicing_keepouts` (nothing may stand inside the 45° flare from the window's rim);
- the thumb holes: a crest that reaches a hole lengthens its chimney, which is a tuning change; keep the crest clear of the holes or mark the trial;
- `volume_capped_air` and the plastic volume.

**H. Depth.** The photo's bowl may be deeper than 1.4 mm. Ways to gain depth, each a named test where it leaves a rule:
- less plastic under the bowl (3.4 and 3.0 mm, as `s3-mW1` to `s3-mW3`);
- a local pad: the thumb face thicker only under the bowl's rim (7 mm there, 6 mm elsewhere), which may avoid the `volume_capped_air` failure of a whole 7 mm face (−0.57 %, limit 0.5 %) and is also G's crest;
- the whole 7 mm face, for the look only, with its failure named.

**I. Size, place and the thumb holes.** With the best construction: the bowl's diameter (22 to 30 mm), the window's place in it, and the top against the foot of the neck (2 mm above the upper edge is clean; 3.5 mm and more shows streaks from the neck's coarse facets unless the neck's own mesh is refined at its foot). The photo has the thumb holes at the rim; ours clear a bowl up to 35 mm along the body. Moving a hole (`night_thumbs`) is an ergonomic change: only as a marked trial.

**J. Your own.** Any other way you think of to reach the photo. Two I did not work out: a lofted cutter from the window's circle straight to the rim's circle with one profile curve per ray (no height field at all), and a signed-distance build (the union of a bowl and a cylinder, smoothed with one blend radius), which gives the rolled rim and the hole's bevel from one number.

Work in rounds. In each round: decide 3 to 6 trials, test the cutters alone first where you can (3 s each, see below), build, open the pictures, write down what you see, and let that choose the next round. When a family clearly cannot reach the photo, say why in the log and move on; when one looks promising, vary it further. Aim for 40 or more built trials. Do not stop after a few trials, and do not stop because one looks good. If something blocks a family (an error you cannot fix in 15 minutes), record it and go on with another.

## How to build and look

From the root of the worktree, in Git Bash:

    bash Analizes_ocarinas/Low_voicing/morning_run.sh s3-oS3 s3-oP3          # builds 3 at a time, about 2 min each, then the raking-light views
    python Analizes_ocarinas/Low_voicing/morning_metrics.py s3-oS3           # creases, rim heights
    python Analizes_ocarinas/Low_voicing/prism_thin.py --ref s3-oS1 --cav <trial> <trial>   # the plastic around the lip against the bare round window
    python Analizes_ocarinas/Low_voicing/sheet_series3.py --morning <sheet.png>              # sheets from morning_sheets.json

A cutter alone, without the body (writes `night_grids/cut_<trial>.npz`, which `prism_thin.py` needs):

    PYTHONIOENCODING=utf-8 "/c/Program Files/Blender Foundation/Blender 5.1/blender.exe" -b --factory-startup --python Analizes_ocarinas/Low_voicing/morning_test_cut.py -- <trial>
    python Analizes_ocarinas/Low_voicing/morning_plot_cut.py <trial>

- `morning_run.sh` and `morning_test_cut.py` load `morning_trials.py`. Copy or extend them so they load `round_bowl_trials.py`.
- The result of a trial is `trials_s3/P4_<trial>.json` (checks, voicing hash, measures) and pictures `images_s3/P4_<trial>_*.png`. **Open the pictures of every trial** and judge the surface yourself against the photo. The checks do not judge the look.
- **At most three Blender builds at a time.** Two builds that share one work file corrupt it.
- The owner has Blender open on `OCA_sculpt_base.blend` (their own sculpt). Leave that process alone: never kill Blender processes by name.
- Write scripts with the Write tool; a Bash heredoc with triple quotes fails in this shell. Set `PYTHONIOENCODING=utf-8`.
- If a row fails only `cavity_mode_computed` with "no Python with numpy and scipy was found", the run was disturbed: build it again.

## Hard rules

- **Do not edit any add-on file:** `ocarina_addon/`, `kernel/`, `params/`, `tests/`, `tools/`, `docs/`, `calibration/`, `measurements/`. Change behaviour only from outside, by hooks and per-trial overrides, as `night_dish.py` does. Reading them is fine.
- **Do not commit and do not push.** Leave everything in the working tree.
- **Seed P4-80 only. No prints, and propose none:** the owner allows prints only once the implementation is refined (2026-11-19).
- **The round window is fixed** (soft length, tip radius 1.0, 62.83 mm²). The labium is the rule's on the middle line: 20° and a 0.4 mm edge, as the add-on's check reads it.
- **Never thinner than 1.32 mm anywhere. Around the lip, never thinner than the bare body's own labium** (`prism_thin.py`). **4 mm under the bowl** unless the trial is named as testing exactly that.
- **Mark every departure on the trial's record:** a new voicing hash; a window shape the hash does not see (straight walls, walls rounded above 2.5 mm); a named test of the 4 mm rule; a moved thumb hole; a failed check.
- **Report every check as it came out.** Do not loosen one, do not skip one, do not call a failing body passing. A good-looking body that fails a check is still worth recording, with the failure named.
- **Do not predict tuning beyond direction.** A lower or straight window wall makes the notes sharp (the kernel's window conductance says about +80 cents at a 3 mm wall against 4 mm, with nothing else changed). Say that and no more.
- Keep the earlier trials and their files. Add; do not rewrite `s3-m*`, `s3-n*`, `s3-o*`, `s3-p*`, `s3-q*`.
- Write records in plain, direct English, with the owner's words quoted where you rely on them.

## What to leave behind

1. **`Analizes_ocarinas/Low_voicing/Round_bowl_log.md`**, written as you go (append after every round, so a crash loses nothing). First the fractions measured from the photo. Then for each trial: its name, family, what it changed in one line, its marks, the checks that failed, and two or three sentences on how the surface looks against the photo. Grade each: A (reads as the photo), B (one difference left; name it), C (rough or a different form).
2. **Sheets** (`morning_sheets.json`, 5 to 7 trials each): one per family, and `sheet_s3_round_bowl_best.png` with the best six beside `s3-oS3`. Put the glossy views on the best sheet.
3. **One picture for the owner:** the photo's four views above the same four views of the best two trials, glossy, at matched angles (`round_bowl_vs_photo.png`). Keep it out of git, since it contains the photo.
4. **Section 19 of `Low_voicing.md`:** what was tried by family; a table of the best ten (settings, marks, checks, grade); which of the nine points of the photo each reaches; which families are dead ends and why; what settled the two unsure points (the proud rim, the depth).
5. **For the best three, the numbers that would define the bowl as a rule:** which lengths, radii and angles fix it in the voicing frame (the part within reach of the hole, which the tuning depends on), and which part has to follow the body's outside. The owner intends to move the chosen bowl into the kernel's voicing record and the add-on's window cut; this list is the input for that. Do not write that code.
6. **A block "Round bowl run" in `Handover_round_and_teardrop_voicings.md`:** the count of trials, the best three by name, the decisions the owner has to take, and how to rebuild the best one.
7. **Your final message:** the same in a few lines. Lead with whether any trial reaches the photo and which picture to open first.

Start now: look at the photo, read the handover, open `sheet_s3_round_soft.png`, then begin family A.
