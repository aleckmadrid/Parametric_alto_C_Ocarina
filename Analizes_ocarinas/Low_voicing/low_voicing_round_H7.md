You are continuing an experiment on a parametric 12-hole alto C ocarina (a Blender add-on), and then bringing its result into the add-on itself. Work unattended: nobody is there to ask. This run has two parts.

- **Part 1, the thumb hole round:** in the worktree `D:\Users\alexv\Documents\GitHub\Parametric_alto_C_Ocarina\.claude\worktrees\ocarina-low-voicing-dish-009b14` (branch `claude/ocarina-low-voicing-dish-009b14`), build `s3-yH7` with the left thumb hole moved farther from the dish, in a few steps, from outside the add-on as before. About 10 bodies.
- **Part 2, into the add-on:** on a new branch in its own worktree, put what `s3-yH7` needs into the add-on as options that are off by default, tell the kernel about the rounded window walls, build the chosen body through the add-on, and run the repository's full tests. Rule version 3 stays the default and must come out unchanged.

Part 2 does not wait for the owner's pick from Part 1: the thumb hole's move is a parameter there, and its value is the owner's to set later.

## On another machine

The owner may run this on another machine with a faster processor, from a copy of the whole repository folder. Every branch was committed on 2026-11-25 for that.
- **Paths:** if the repository sits at another path there, read every absolute path in this prompt as the same path relative to the repository's root.
- **Worktree links:** the worktrees live inside the folder (`.claude/worktrees/`), but their links hold absolute paths. Before anything else, run `git worktree list`. If it shows the old paths, run `git worktree repair .claude/worktrees/low-voicing .claude/worktrees/ocarina-low-voicing-dish-009b14` from the main checkout, then `git worktree list` and `git status` in each worktree again.
- **Blender 5.1:** check where it is installed there and use that path in the commands below.
- **A Python with numpy and scipy outside Blender**, for `cavity_mode_computed` and the system-Python scripts: check `OCARINA_PYTHON`, a `.venv`, or `python` on PATH (README, "What you need"). Without it the check fails and says so.
- **Before Part 1,** rebuild `s3-zA1` and compare it with `s3-yH7`'s record. A different machine must give the same numbers. If a volume or gap differs, report it before going on.
- **The third-party photo files** are not in git. They come with a copy of the folder only if the copy includes untracked files. Part 1 does not need them.

## The owner's choices

From the B4 run (45 bodies, `s3-yA1` to `s3-yH10`), the owner wrote on 2026-11-25:

- "s3-yH7 (xw 22)"
- on the flow: "Keep yH7's flow" (not the longer `s3-yH4`)
- on the far rim: "Keep it level" (not the proud `s3-yH5`)
- asked whether to move the right thumb hole nearer: "keep it centered, you can try moving the left thumb hole farther, prepare a plan for an extra round of testing and iteration, in this case full testing to incorporate with the main and keeping to the standards and researched theory"

My reading, to be checked against the owner's words where it matters:

1. **The bowl is `s3-yH7` as built:** far rim at xw 22, no rim line, its own flow, the far rim level. Change none of these.
2. **"Keep it centered":** the bowl stays centred on the window and symmetric across it. The right thumb hole is not moved, and the bowl is not shifted toward it.
3. **"Moving the left thumb hole farther":** farther from the dish, which is toward the bulb along the hand axis. The morning run did this once: `s3-mM1` moved it 3 mm toward the bulb (template `ds` −3), and its distance to the window went from 13.3 to 16.1 mm, with all checks passing. Whether the bowl should then widen with the hole (to stay 1 to 2 mm from it, the owner's earlier note) or stay as `s3-yH7` is not settled: build both (stages B and C).
4. **"Full testing to incorporate with the main":** this round ends with the design in the add-on (`ocarina_addon/`, `kernel/`, `params/`, `tests/`, the docs), tested by the repository's four test suites, ready for the owner to merge. It does not end with more experiment code.
5. **"Keeping to the standards and researched theory":** the repository's own rules (the `[voicing_rules]` table is locked: a change is a new rule version and a new hash; every check is measured on the STL read back from disk; the stage reports' three blocks; the build notes) and its acoustic model (docs 03, 06, 09: the lumped Helmholtz kernel, design rules R1 to R16). Where a change of shape changes the acoustics, the kernel computes it from the geometry; nobody guesses it.

## What `s3-yH7` is

`round_b4_trials.py`: `hb(a=12, xc=10, b=14.53, rays="normal")`, the one cutter `night_dish._bowl_cut`. In full:

| | |
| --- | --- |
| Body | seed P4 at 80 cm³; port 20°; pipe +4° and 57 mm; cone neck 25.4 → 15.2 mm, tilted 6°; wall 3 mm on the deck and 6 mm on the thumb face (`nt.body()`); skin refined within 30 / 24 mm of the window (`night_skin` refine `[30, 24]`) |
| Window | the round window: soft rating, tip radius 1.0, 8.890 × 9.048 mm, 62.83 mm², voicing hash `5f3adc096c76` |
| Outline | xw −2 to 22 along the jet, y ±14.53 across it (29.1 × 24 mm), centred on the window |
| Bowl | `D` 2.2, `p` 2.0, `q` 1.5; 4 mm under the bowl; roof floor 1.6 mm (`roof_mode` soft, `sig` 2.5); grid 0.3, `eps` 0.3, `subdivide` 0.25 |
| Flow | `lip` 2.5 (never below 2.6 mm), `lip_out` 9, cap 55 % of the room; `flow_smooth` 20 within 60° of the jet |
| Rim | `rim_prof` "quintic", `rim_round` 5, `rim_out` 1.5 |
| Upper edge and corners | `top_follow`; `t1_fd` 0.4; rays "normal" (`u_smooth` 6); sampling even, `m_l` 48, `m_b` 30, `m_f` 8 |
| Measured | gaps to the thumb holes 1.46 mm (left) and 10.00 mm (right); 1.32 mm deep; 4.21 mm under the bowl; 2.05 mm over the windway roof; hole at the bowl's floor xw 0 to 17.79, y −8.11 to +8.24; cutter 2903.7 mm³; plastic 68.927 cm³ |
| Checks | no unexpected failure; fails `hole_limits[print]` and `hole_limits[nominal]` (expected); warns `shell_hole_walls`, `ergo_finger_pitch`, `ergo_hole_lean_side`; `volume_capped_air` −0.428 % (limit 0.5 %); cavity mode 1.36 × F6 (ok from 1.3); `ergo_thumbs` L thumb +9.8 mm from L pinky (ok +4 to +10); `hole_to_voicing` L thumb 12.9 mm from the window (at least 10) |
| Still shows | the wedge below the hole (the rule's ramp, kept exactly); the neck's own coarse facets at its foot; a faint shadow at the hole's upper corners |

Its marks: the round window (its own hash), and the walls rounded above 2.52 mm (a window shape the hash does not see). Part 2 removes the second mark by putting the bowl into the hash.

## What the theory and the rules say about moving the left thumb hole

- **Pitch.** In the lumped model a hole's place does not enter the pitch, only its conductance (README, first paragraph; doc 03 §2). The add-on sizes each hole for the wall where it lands. So a move changes the pitch only through the chimney: the thumb face is 6 mm, against the rule's 4 mm (`shell_hole_walls` warns; no print has measured a 6 mm chimney). Report the hole's wall and diameter at every step.
- **The cavity mode** (R9, doc 06 §3.10): the first mode of the capped air must stay at 1.3 × F6 or more. `s3-yH7` is at 1.36. Report it at every step.
- **The hand** (R15, doc 06 §3.8): `ergo_thumbs` wants the left thumb 4 to 10 mm toward the tail from L pinky. It is +9.8 now, so the hole can move at most 5.8 mm toward the bulb before that soft check warns. A warning is not a failure, but report it.
- **The voicing** (`hole_to_voicing`): at least 10 mm from the window. Moving away only adds to it.
- **The pad limit:** the left thumb hole is 13.06 mm nominal, over the 12 mm pad (expected fail). A move does not change that unless the wall changes.
- **It is an ergonomic change.** Mark it on every record, as the morning run did.

## Part 1: the thumb hole round (experiment code, this worktree)

Name the trials `s3-zA1`, `s3-zB1`, ... (the prefix `s3-z` is free). Put them in a new file `round_h7_trials.py` on top of `round_b4_trials.py`. Copy `round_b4_run.sh` and `round_b4_test_cut.py` so they load it. Move the hole with the existing hook: the preset key `night_thumbs = {"L_thumb": (ds, dw)}` (template deck coordinates in mm; `ds` along the hand axis, + toward the tail). It is recorded as `thumbs_moved`.

**A. The reference (1 body).** `s3-zA1` = `s3-yH7` again, unchanged. Its record must repeat: plastic 68.927 cm³, cutter 2903.7 mm³, the hole's extent, gaps 1.46 / 10.00 mm, depth 1.32 mm. **Never build under the name `s3-yH7`** (or `s3-xB4`): that replaces the chosen body's record, STL and pictures.

**R. Bare references for the moved hole (3 bodies).** `round_hole_gap.py` finds the thumb holes on the bare round-window body `s3-oS1` and calls "the dish" every place where a trial's outside differs from it by more than 0.03 mm. With a moved hole both fail: the hole is no longer where `s3-oS1` has it, and the filled old place and the new opening both count as "changed". So build the bare body (`s3-oS1`'s settings, no bowl) with the left hole moved by each step: `s3-zR2`, `s3-zR4`, `s3-zR55` for `ds` −2, −4, −5.5. Measure each moved trial against the bare body with the same move. Give `round_hole_gap.py` an option for the reference and for where it writes. **It rewrites `night_grids/thumb_holes.json`, which `b4_fit_side.py`, `b4_preview_gap.py`, `round_bowl_trials.HOLES` and `round_skin` read as the template's places.** Keep that file as it is. Write the moved places per trial (`thumb_holes_<trial>.json`) and make the fitting scripts read the trial's own file.

**B. The hole moved, the bowl as `s3-yH7` (3 bodies).** `s3-zB2`, `s3-zB4`, `s3-zB55`: `ds` −2, −4 and −5.5 mm, `dw` 0. The bowl is `s3-yH7`'s exactly. The gap to the left hole grows. For each, report:
- the gaps to both holes;
- the hole's place in the voicing frame, its wall, its diameter and its distance to the window;
- `ergo_thumbs`, `volume_capped_air`, the cavity mode and every other check;
- what the pictures show at the left hole (`_thumbclose` and the glossy views).

**C. The hole moved, the bowl widened with it (3 bodies).** `s3-zC2`, `s3-zC4`, `s3-zC55`: the same moves. The half-width `b` is refitted so the rim stays 1.5 mm from the moved left hole. Everything else is `s3-yH7`'s: `a`, `xc`, the far rim at xw 22, the flow, the rim and depth settings. The bowl stays centred and symmetric, so its right side widens by the same amount and comes nearer the right hole. That gap must stay at least 1 mm (the owner: 1 to 2 mm from the thumb holes, no collision); it starts at 10 mm. Fit in two steps:
1. preview: `b4_preview.py` and `b4_preview_gap.py`, which reads 0.03 to 0.15 mm low;
2. build, measure with the stage R reference, correct, and build again if the gap is off by more than 0.2 mm.

A wider bowl gets a longer flow at the sides (the cap is 55 % of the room). Record the flow's length and the rim's roll all round, beside `s3-yH7`'s.

**D. One diagonal move (at most 1 body, marked).** At the step that reads best in B or C: the same distance, but moved along the line from the window's centre through the hole's centre (`ds` and `dw` together). Build it only if B or C shows a problem that a sideways part could fix: the hole near the face's edge (`SIDE_LIMIT` 0.35 of the half section), or the hole's chimney wall. Otherwise skip it and say why.

**Sheets.** One sheet for stages A to C: `s3-zA1` first, then B and C side by side by step, and `s3-yH7`'s numbers in the notes. Add `sheet_s3_round_h7_best.png` with the best two of B and the best two of C. Name your own pick and why, as yours: the owner picks.

## Part 2: into the add-on (new branch, full testing)

### Where

- **Base: `shell-edit-prototype`** (927d33d, the branch the main checkout has out). The owner confirmed this base on 2026-11-25: "yes as the plan says". `main` (0300e40) is behind it: `main` has neither rule version 2 (`a7a0e98`, branch `addon-v1`) nor the shell-edit build (`45b3486`) nor rule version 3 (`927d33d`). This design stands on all three: the uneven wall is built through the shell-edit build. The add-on files in this worktree equal `shell-edit-prototype`'s (checked 2026-11-25: `git diff HEAD shell-edit-prototype -- ocarina_addon kernel params tests tools docs` prints nothing).
- `git fetch` first, read-only. If `main` or `shell-edit-prototype` moved since 2026-11-25, stop Part 2 and report what moved. Do not rebase or merge anything.
- Make a new worktree `.claude/worktrees/round-bowl-addon` on a new branch `claude/round-bowl-addon` from `shell-edit-prototype`. Do all of Part 2 there. Leave the main checkout (`D:\Users\alexv\Documents\GitHub\Parametric_alto_C_Ocarina`, on `shell-edit-prototype`) and every other worktree alone. The owner runs sessions side by side: check `git worktree list` and do not work in another session's tree.
- **Commit on `claude/round-bowl-addon`, one commit per step below**, each with a message that says what it changed and what its tests showed. **Never push, never open a pull request, never merge,** and never commit on any other branch. Bringing it into `main` is the owner's decision. When it happens, it also brings `addon-v1`, the shell-edit build and rule version 3.
- Bring no files of `Analizes_ocarinas/Low_voicing/` into the branch. The add-on code must stand on its own; the build notes point to the experiment's records by path.

### Step 0. The baseline, before any edit

- Run the four suites on the untouched branch (`python tools/run_tests.py`, about 12 minutes on this branch, or each suite as the README lists them). Record the counts as they come out.
- Regenerate Stages 1, 2 and 3 into a scratch folder (`--out`, `--reports`; the commands are in the README) and compare them with the committed `addon_checks/stage1.md`, `stage2.md` and `stage3-*.md`: every voicing hash, volume and check result. Record any difference before you start; it is not yours.
- This is the reference for "nothing else moved". The 80 cm³ hash of rule version 3 is `312011ec9f0e`.

### Step 1. The inventory

List every preset key and parameter override that `s3-yH7`'s record carries (`trials_s3/P4_s3-yH7.json`, `addon_checks/P4-80-s3-yH7.json`), with its value. For each, say whether the add-on already reads it (for example `port_angle_deg`, `voicing_rules.windway_length_mm`, `windway_pitch_deg`, `stub_pitch_deg`, `default_rating`, the `neck_*` keys) or only a hook does. The hooks to account for:
- `uneven_wall.py`: the 3 / 6 mm wall, through the shell-edit build;
- `tandem_neck.py`: the neck's outside tilted 6°;
- `night_dish.py`: `night_skin` (the local refinement), `night_cut` (`extend_window` and `_bowl_cut`) and `night_thumbs`;
- `round_dish._quintic`: used by the quintic rim.

Confirm that the hooks installed but unused by `s3-yH7` are inert for it, from the record and not from memory: `inner_walls`, `blend_fillet`, `voicing_shoulder`, the ray cutter, the crest and the pad. The inventory goes into the build notes. It is the list of what Step 2 ports.

### Step 2. The pieces as options, off by default

Port only what `s3-yH7` uses, as named and documented options whose defaults reproduce rule version 3 exactly:

1. **The uneven wall** (deck and thumb face) as an option of the shell-edit build.
2. **The neck's tilt** as a value of the cone neck.
3. **The bowl window cut:** a new entry in `WINDOW_CUTS` (`kernel/voicing.py`), with the bowl's parameters (the table above) as build fields. Port these:
   - `extend_window`;
   - from `_bowl_cut`, only the options `s3-yH7` uses: `top_follow`, `t1_fd`, rays "normal", the quintic rim with `rim_out`, `flow_smooth`, the flow cap, the floors, the round-over;
   - the local refinement of the skin it needs;
   - `round_dish._quintic`.

   Leave the rest behind (the ray cutter, crest, pad, `keep_ramp`, `lip_z`, `fs_smooth`, `t2_du`, `lip_cap_tip`) and list it in the build notes as not ported.
4. **A thumb hole's offset:** a preset key, for example `thumb_offsets_mm = { L_thumb = [ds, dw] }`, in template coordinates, applied in `holes_layout`. The default is none. When set, the report marks the body as having a moved thumb hole.
5. **The values that exist already** (port 20°, pipe +4° and 57 mm, the soft rating) go into a new preset or variant for this body. The rule's defaults do not change.

How to write it:
- In the add-on's own style: plain modules with docstrings, the preset passed explicitly. **No `sys._getframe`, no monkey-patching, no reading the caller's locals:** the hooks did that from outside, and the add-on must not.
- numpy only: Blender's Python has no scipy. Check that nothing ported needs it.

**The hash trap.** `_canon_build` hashes every field of `PLAIN_BUILD` whenever a build differs from the plain one, and the rule version 3 build does. **Adding a key to `PLAIN_BUILD` therefore changes every rule version 3 hash.** Add the new build fields so that they enter the payload only when they differ from their default, as `HASH_FIELDS_WIDE` does for the wide teardrop. Prove it with the kernel's hash tests: every rule version 3 hash unchanged (80 cm³: `312011ec9f0e`), and the bowl build's hash different for each bowl parameter, stable to 1 µm.

**Proof for this step:**
- the four suites pass, with the baseline's counts plus the new tests;
- Stages 1 to 3 regenerate identical to Step 0: hashes, volumes, check results;
- `s3-yH7`'s settings built through the add-on with every new option off give the plain rule version 3 P4-80 body exactly.

If any number of an existing body moved, an option was not off by default: fix it before going on.

### Step 3. The kernel and the rounded walls

The kernel takes the window's conductance as G_w = A / (t_w + k·d_eq) (`kernel/ocarina_kernel.conductance`, k_window 0.80), with t_w the wall at the window. With the bowl the window's wall is the rule's straight wall up to 2.52 mm and then flares into the bowl, so the throat is shorter than 4 mm in effect. The kernel does not know this yet: it is the open point "tell the kernel about the rounded walls" of the last two runs.

- **The record:** the bowl's build fields are in the voicing record and its hash (Step 2), so the rounded walls are no longer hash-blind.
- **The throat:** for a neck whose section varies, the air's inertance is ρ ∫ dz / A(z). The straight wall with the same inertance has t_eff = A_w ∫ dz / A(z), with A_w the window's area. Compute A(z) from the built cutter, as section areas of the opening at heights z through the wall, and from it t_eff.
  - Where the throat ends is a choice of the model. Give t_eff for two ends: the rule's outer face (z = 4 mm) and the bowl's rim. Keep the end correction k·d_eq as the kernel has it.
  - Do not pick one end silently; report both.
- **What it changes:**
  - With the round window held fixed (the owner's), the kernel's volume for a given window (`kernel/voicing.py`, `_v0_for_area`, which takes the wall at the window as its throat) gives the V0 that puts A4 where the rule wants it.
  - Direction: t_eff below 4 mm makes G_w larger, so a larger V0 for the same η_w.
  - Report the kernel's number, labelled pre-calibration (η_w prior 0.90, R11). Predict nothing beyond what the kernel computes.
- **Build the chosen body both ways:**
  - sized as now (t_w = 4.0 mm, V0 = 80 cm³);
  - sized with t_eff (the kernel's V0);
  - side by side, with every check of each. The cavity mode (1.36 × F6 now, limit 1.3) and the capped air are the ones to watch.
  - Which one becomes the body's sizing is the owner's decision.
- **What it cannot settle:** a new build is a new hash, and by the repository's rule a hash shares an η_w only with a stub of the same build (doc 04, R11: measure before sculpting). Say so in the report. **Propose no print.**
- **Tests:**
  - a straight wall gives t_eff = t_w exactly;
  - a flare gives less;
  - t_eff falls steadily as the flare widens;
  - the existing kernel tests are unchanged.

### Step 4. The chosen body through the add-on

Build `s3-yH7`'s design through the add-on: the new preset or variant, the bowl cut, the uneven wall, the neck's tilt. Then the same with the thumb offset at the step you named best in Part 1, marked as your pick. Compare each with the experiment's record:
- plastic and cutter volume;
- the hole's extent at the bowl's floor;
- depth, plastic under the bowl and over the roof;
- the gaps to the thumb holes (measured, as in Part 1);
- the rule's ramp on the middle line (20° and a 0.4 mm edge);
- the walls kept to 2.52 mm;
- every check, and the voicing hash: it differs by design, so give the mapping.

Investigate any difference over 0.1 % in a volume or 0.05 mm in a measured gap or height before going on. Write the pictures with the add-on's own renders and with the experiment's views (`night_views.py`, `round_views.py` on the STL), and put them side by side.

### Step 5. Tests, to the repository's standard

- **Plain Python (`tests/`):**
  - the bowl field's maths on small grids: the floors hold, the quintic rim ends level with no jump of slope, the cap at 55 %;
  - the thumb offsets in `holes_layout`, including that none is applied by default;
  - the new preset's keys.
- **Blender (`tests/blender/`), one test class for the new body:**
  - no unexpected failure, and the expected ones exactly;
  - its voicing hash;
  - never thinner than 1.32 mm anywhere;
  - at least 4 mm under the bowl;
  - the window's walls kept to 2.52 mm, and the ramp 20° and 0.4 mm on the middle line;
  - both thumb-hole gaps at least 1 mm;
  - a moved thumb hole marked in the report.
- **Extension:** the install test still passes with the larger package.
- Run all four suites at the end (`python tools/run_tests.py`). Regenerate Stages 1 to 3 once more: they must still equal Step 0. Report every count and every failure as it came out. Do not loosen, skip or delete a test or a check to make a suite pass.

### Step 6. The docs

- **README:** a short section "Low voicing with the round bowl (an option, not a rule)": what it is, the preset, how to build it, what is not decided. The rule sections stay as they are.
- **`prompts/addon-v1-notes.md`, a new section:**
  - what was ported and what was not;
  - the inventory;
  - the hash trap;
  - t_eff and the two sizings;
  - the test counts before and after;
  - the stage comparison;
  - the owner's decisions still open, added to the notes' single list.
- **`params/alto_c_12hole.toml`:** comments on the new keys. `rule_version` stays 3.
- **Doc 04:** the stub that the new build would need before its η_w is known. Write it as a fact of the plan, not as a proposal to print.

## How to build and look

Part 1, from the root of this worktree, in Git Bash:

    bash Analizes_ocarinas/Low_voicing/round_h7_run.sh s3-zA1                     # 3 builds at a time, about 90 s each, then the views
    PYTHONIOENCODING=utf-8 "/c/Program Files/Blender Foundation/Blender 5.1/blender.exe" -b --factory-startup --python Analizes_ocarinas/Low_voicing/b4_preview.py -- s3-zC4   # a cutter's finished outside in 7 s
    python Analizes_ocarinas/Low_voicing/b4_preview_gap.py s3-zC4                 # the left gap from the preview (reads 0.03-0.15 mm low)
    PYTHONIOENCODING=utf-8 "/c/Program Files/Blender Foundation/Blender 5.1/blender.exe" -b --factory-startup --python Analizes_ocarinas/Low_voicing/round_wide_grid.py -- s3-zC4
    python Analizes_ocarinas/Low_voicing/round_hole_gap.py s3-zC4                 # needs the reference option of stage R for a moved hole
    python Analizes_ocarinas/Low_voicing/b4_numbers.py s3-zC4
    python Analizes_ocarinas/Low_voicing/sheet_series3.py --b4                    # give it an --h7 mode for this run's sheets

Part 2, from the root of the new worktree (the README has the stage commands):

    python tools/run_tests.py
    "/c/Program Files/Blender Foundation/Blender 5.1/blender.exe" -b --factory-startup --python ocarina_addon/headless.py -- stage2 --out <scratch> --reports <scratch>
    "/c/Program Files/Blender Foundation/Blender 5.1/blender.exe" -b --factory-startup --python tools/geometry_check_variant.py -- P4 80 <name> <key>=<value> ...

- **Open the pictures of every trial**, at full size where a fault is small. The checks do not judge the look.
- **At most three Blender builds at a time.** Two builds that share one work file corrupt it. Three `night_views.py` runs in parallel once corrupted `night_grids/metrics.json`; it is written atomically now.
- The owner may have Blender open on their own sculpt. **Never kill Blender processes by name.**
- Write scripts with the Write tool; a Bash heredoc with triple quotes fails in this shell. Set `PYTHONIOENCODING=utf-8`.
- If a row fails only `cavity_mode_computed` with "no Python with numpy and scipy was found", the run was disturbed: build it again.

## Traps met before

- `ub()` refuses the keys of `DENSE`; `round_b4_trials.b4()` builds the same dict and accepts any key.
- The flow cap needs at least 1.33 mm of room at the window's upper edge; a cap above 0.68 all round is refused.
- The preview shows the lower of skin and cutter, not the Boolean's trim line: judge the rim on built bodies.
- Plastic added in the skin under the one cutter's rim leaves self-intersections.
- The voicing frame's footprint also covers the deck side. Anything that edits the thickness field must stay on the thumb face.
- Quote measured depths, not the setting `D`.

## Hard rules

- **Part 1:** do not edit any add-on file in this worktree (`ocarina_addon/`, `kernel/`, `params/`, `tests/`, `tools/`, `docs/`, `calibration/`, `measurements/`), and **do not commit or push** here. New cutter behaviour, if any, goes into `night_dish.py` only as new options that are off by default; build `s3-zA1` after any edit and compare.
- **Part 2:** edit and commit only on `claude/round-bowl-addon` in its own worktree. **Never push, never open a pull request, never merge,** never commit on another branch, never rebase.
- **Rule version 3 stays the default.** Every existing voicing hash, stage report and test result must come out as in Step 0. Prove it; do not assume it.
- **Seed P4-80 only in Part 1. No prints, and propose none** (the owner allows prints only once the implementation is refined, 2026-11-19).
- **The round window is fixed** (soft rating, tip radius 1.0, 62.83 mm²). The labium is the rule's on the middle line: 20° and a 0.4 mm edge.
- **Never thinner than 1.32 mm anywhere. 4 mm under the bowl.** The bowl is `s3-yH7`'s: change none of its settings except `b` in stage C.
- **Mark every departure on the record:** a moved thumb hole (an ergonomic change); a new voicing hash; a window shape the hash does not see; a failed check.
- **Report every check and every test as it came out.** Do not loosen one, skip one, or call a failing body or suite passing.
- **Do not predict tuning beyond direction.** The kernel's own pre-calibration numbers may be quoted as the kernel's.
- **The photo is a third-party image kept on this disk only.** Do not commit it, copy it elsewhere, or send it or any picture that contains it anywhere. That includes `round_b4_vs_photo.png` and any `--photo` card.
- Keep the earlier trials and their files. Add; do not rewrite.
- Write records in plain, direct English, with the owner's words quoted where you rely on them.

## What to leave behind

- **Part 1:**
  - `Round_h7_log.md`: every trial with its settings, marks, checks, the moved hole's place, wall, diameter and distance to the window, the measured gaps, and what the pictures show against `s3-yH7`;
  - the sheets in `morning_sheets.json` and `sheet_s3_round_h7_best.png`;
  - section 21 of `Low_voicing.md`;
  - a "Round bowl, left thumb hole moved" block in `Handover_round_and_teardrop_voicings.md`.
- **Part 2:**
  - the commits on `claude/round-bowl-addon`;
  - the build notes section;
  - the comparison table, experiment against add-on;
  - the test counts before and after;
  - the stage comparison.
- **A final message:**
  - the best two of B and of C, with what each still shows;
  - the branch and its commits, and the test counts;
  - every check or test that failed;
  - the t_eff numbers;
  - the decisions left to the owner.

## Decisions the run cannot make

Build or compute both sides of each and leave the choice to the owner:

1. **How far the left thumb hole moves** (−2, −4 or −5.5 mm toward the bulb, or not at all).
2. **Whether the bowl widens with it** (stage C) or stays as `s3-yH7` (stage B).
3. **The window's sizing:** the wall at the window as 4.0 mm (as now) or the kernel's t_eff, and which end of the throat.
4. **Option or rule:** keep the low voicing with the round bowl as an option, or make it rule version 4, the default. That would change every hash and regenerate every stage.
5. **Into `main`:** push `claude/round-bowl-addon` and open a pull request to `main`, which also brings `addon-v1`, the shell-edit build and rule version 3. Or first merge those into `main` on their own.
