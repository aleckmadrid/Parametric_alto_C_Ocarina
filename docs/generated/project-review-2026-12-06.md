# Project review, 2026-12-06

A read-only audit of the repository on branch `prototype/cone-neck-yaw` (HEAD `c0b4266b`, with many uncommitted changes that another session was editing during the audit). Nothing was edited, moved, built or committed; this file is the only thing written.

It answers two questions:

1. What is still waiting for a review or a decision, and is **not** already on the owner's list of 2026-12-06?
2. What is obsolete or abandoned, and should be reworked, archived or deleted?

Words used below: a **preset** is a named set of body settings in `ocarina_addon/presets/`; a **variant** is a preset built on top of another one. The **voicing hash** is a 12-character fingerprint of the window, windway and labium geometry: a new hash means a new voicing that has never been measured. **η_w** (window efficiency) and **k_hole** (hole end correction) are the two constants that only a print can measure. An **untracked** file is one git has never stored: if the disk fails, it is gone.

## Summary

**The design the owner chose on 2026-12-06 lives only in one prototype script, and no document describes it.** The cone neck, its collar, the 7° lean, the owner's oval bowl, the 2.5 mm subhole gap and the holes without tubes are all constants inside `tools/prototype_cone_neck.py`. They are not in any preset. That script and `ocarina_addon/cone_neck.py` are untracked. The panel's cone-neck dialog builds something else: P4 at 80 cm³, a 9° lean, a 46 × 25.7 mm base ring and no collar. The neck trials of 29 November (flush neck, collar, neck depth) and of 5–6 December are written up nowhere in `docs/` or `prompts/`. The only build report of the chosen body is in `addon_out/`, which git ignores. Before any cleanup, the chosen body needs (a) a preset in `variants.toml` and (b) one page that records the decision.

**The "lean" variant also moves the window.** `VARIANTS["lean"]` is `yaw=7.0, shift=4.0`: the voicing turns by 7° **and** the window moves 4 mm toward the bulb end. Whoever deletes the abandoned "shift" variant must keep the shift code, because lean uses it too.

**The hand-over file and the README stop at 26–28 November.** `prompts/addon-v1-notes.md` is the file the README says to read first. It ends on 2026-11-26 and never mentions the sculpt, the 75 cm³ body or the cone neck. The README "Status" is dated 2026-11-18 and still describes the 65 / 80 / 95 cm³ test ladder as the next step. At least six lists of pending decisions exist, in six files, and none of them is the owner's current list.

**Decisions that are open and are not on the owner's list:**

- the thin plastic plate under the windway's exit corners (0.14–0.18 mm on every 75 cm³ body; "decision 18", asked on 2026-11-26 and never answered);
- the bowl/scoop choice of 29 November (Deep V, Deep U or "broader shoulder"), never closed and maybe replaced by the oval;
- the left thumb hole's edge sits 1.14 mm from the bowl's outline on the lean build;
- the plastic around the pipe has only 0.03–0.06 mm of margin over its 1.2 mm limit;
- R_middle, a main finger hole, is also under the 3 mm print floor (2.99 mm), not only the subholes;
- what happens to the doc 04 test campaign (Stage 1 stubs, Stage 2 bodies) and to the doc 10 baseline print, none of which match the chosen body;
- one Blender test failed on 29 November and nobody owns it;
- the owner's hand edit of 2026-12-06 is a `.blend` file whose values may not have been carried back into the code.

**What can go:** about 9.4 GB of three old git worktrees under `.claude/worktrees/`; about 70 untracked scoop, bowl-review and partition-trial build folders; the 400 staged deletions, which should be committed; the "shift" variant; three superseded neck prototypes (but see the dependency below); the rough-sculpt neck keys; and docs 11 and 12 and the two iteration prompts, which should be marked as history.

## 1. Pending: not on the owner's list

Most important first. "Confidence" is how sure I am that the item is really open, not how much it matters.

| # | Where | What it is | Evidence | Recommendation | Confidence |
|---|---|---|---|---|---|
| P1 | `tools/prototype_cone_neck.py` lines 42–63; `ocarina_addon/presets/variants.toml` | The chosen body has no preset. The yaw, the window shift, the base ring, the oval bowl, the subhole slides, `subhole_gap_mm = 2.5` and `no_tube_holes` exist only as script constants. | `variants.toml` ends at `[P4-bowl-sculpt-grip]` with `port_u = 0.31` and no cone keys. `preset_of()` in the script adds `port_yaw_deg`, `SUBHOLE_SLIDES`, `NO_TUBES` and `BOWL`. | **Rework:** add a `[P4-bowl-sculpt-grip-cone]` variant (or similar) holding these values, and let the script and the panel read it. This is the step that makes the design buildable by the headless command, the tests and the panel. | High |
| P2 | `ocarina_addon/operators.py` lines 105–118; `cone_neck.py` line 19 | The panel's "Low-poly cone" defaults are not the chosen design: P4 at 80 cm³, lean 9°, base 46 × 25.7 mm, collar off. The chosen design is P4-bowl-sculpt-grip at 75 cm³, yaw 7°, base 41 × 24.9 mm, window shifted 4 mm, collar fitted with its rim "above". | Comment: "The defaults are the owner's demo of 2026-12-05". `BASE_MM = (46.0, 25.7) # the owner's first demo`. The dialog has no field for the window shift, the bowl or the subholes. | **Update** after P1: read the defaults from the new preset. (The owner's list says the panel lacks some fields. This item is different: the fields that do exist give the wrong values.) | High |
| P3 | `docs/`, `prompts/` (all of them) | The cone neck, the collar, the lean/shift comparison, the flush-neck, collar and neck-depth trials of 29 November and the decision of 2026-12-06 are written up nowhere. | A search for `cone_neck`, `collar`, `2026-12` and `cage` in `docs/` and `prompts/` finds only the rule-v3 "cone" neck style of 19 November. The notes are only in script docstrings and comments. | **Rework:** write one short doc (for example `docs/13-cone-neck-and-collar.md`) with the decision, the chosen numbers, the build command and the open items. Point the README and the hand-over file to it. | High |
| P4 | `addon_out/P4-bowl-sculpt-grip-75-cone-neck-lean/` | The only geometry report of the chosen body sits in an ignored folder. `addon_checks/` has no record of any cone-neck build. | `.gitignore` lists `addon_out/`. `ls addon_checks | grep cone` finds only `P4-80-cone*` (the rule-v3 neck of November). | **Update:** write the report to `addon_checks/` like every other variant, once P1 is done. | High |
| P5 | `addon_out/…-cone-neck-lean/…-lean-owner-edit-2026-12-06.blend` | The owner edited the lean body by hand on 2026-12-06 (00:21). The comment in the script says the owner's neck base was 38 × 25.7 mm and the code uses 41 × 24.9 "to keep the roof plate". It is not recorded whether anything else in that edit (ring positions, collar) was carried back. | File dates. Script comment on line 45. The owner's list has "base ring 41 vs 38 mm" but not a general check of the edit. | **Review:** compare the edited `.blend` with a fresh build. List every difference and say which ones the code keeps. | Medium (I could not open the `.blend`) |
| P6 | `prompts/addon-v1-notes.md` "Pending owner decisions", item 18; `prompts/bowl-handover.md` "Follow-up bowl review" | The plate between the windway floor and the voicing pocket, under the windway's exit corners, is thinner than one printed line. It is 0.18 mm on P4-bowl, 0.14–0.18 mm on every 75 cm³ bowl build, and 0.16 mm on the lean build. The owner was asked "accept, or change the cut" on 2026-11-26. No answer is recorded. | Item 18: "Accept these, or have the cut, the windway or the pocket changed." The lean report classifies it as a "ledge narrower than 0.4 mm", so the check passes; a printer still has to print it. | **Owner decides:** accept it as a ledge, or thicken it. It belongs with the owner's "inside printability" item but is not the same question. | High |
| P7 | `prompts/bowl-handover.md` "Open question for the owner" and "Follow-up bowl review" | The scoop choice (Deep V or Deep U, `bowl_under_mm` 3.5 or 4.0, then "broader shoulder") was never closed. The 5 December oval bowl may have replaced it. | "Asked, not answered: 1. Keep Deep V or Deep U". Then "The broader shoulder is the 75 cm³ choice". The lean build uses `BOWL = …15.65 / 11.28 / 9.93` (the owner's oval) together with `cone_widen_exit_mm = 3.5` from Deep V. | **Owner decides,** then **update** the handover: write that the oval replaced the scoop choice, or which parts of Deep V it keeps. | Medium |
| P8 | Lean build, `cone-neck-checks.json` → `thumbs_from_window.L_thumb.edge_to_bowl_outline_mm` | The left thumb hole's edge is 1.14 mm from the oval bowl's outline. The scoop prompt asked for both thumb rims to stay uncut and clear of the bowl. | `"edge_to_bowl_outline_mm": 1.1406`. `hole_seal_surface` passes (it probes 1.5 mm of rim). | **Review** on the grip mock-up or in the section views: is 1.14 mm enough sealing land for a thumb? | Medium |
| P9 | Lean build, `plastic_around_pipe` | The plastic around the pipe is 1.262 mm (mouth face 1.231 mm) against a 1.2 mm limit. Any lean, ring or collar change can break it. | `"least_mm": 1.2624, "mouth_face_least_mm": 1.2310, "limit_mm": 1.2`. | **Keep** as a watched number: show it in the panel and in the report as a check. Today it is only in the prototype's JSON. | High |
| P10 | Lean report, `hole_limits[print]` | R_middle, a main finger hole, is 2.99 mm, under the 3 mm print floor. The owner's list names only the subholes. | "sub1 2.89 mm … sub2 2.09 mm … R_middle 2.99 mm below the floor". `R_middle` is in `NO_TUBES`. | **Owner decides:** treat it with the subholes. 0.01 mm under is trivial in size, but it is still an unexpected failure. | High |
| P11 | Lean report, `ergo_subholes` (WARN) | With the 2.5 mm gap, the right subhole is 5.6 mm from R_middle (the rule is 7–10 mm). This is a fourth warning, besides hand span and thumbs. The docs still say 3.4 mm everywhere. | "sub2 is 5.6 mm from R_middle". `variants.toml` comment: "8.6 mm is the least that keeps the 3.4 mm edge gap". | **Update** the docs to the 2.5 mm owner decision (2026-12-05), and list `ergo_subholes` with the other accepted warnings. | High |
| P12 | `docs/04-testing-phase.md` (Stages 1–3); `docs/10-visual-voicing-and-addon-plan.md` B2 "Print the baseline" | The whole test campaign is written for bodies nobody builds any more: Stage 1 stubs carry the rule-v3 voicing, Stage 2 is P0–P4 at 65 / 80 / 95 cm³, and the doc 10 baseline is P4-bowl at 80 cm³. The chosen body has its own hash (`844147b1c3df`) that no stub carries. Nobody has said which print comes first or how this voicing gets an η_w. | README "Status": "The next step is the test campaign of doc 04: print Stage 1 …". Doc 10: "The selected P4-bowl geometry remains the baseline: 80 cm³". | **Owner decides:** retire doc 04 Stages 1–3 and doc 10 B2, or keep them as the calibration route, and write down the print order for the chosen body (stub with its voicing? control body?). Related to, but wider than, the owner's "no measured voicing efficiency" item. | High |
| P13 | `prompts/bowl-handover.md`, last part | A Blender test failed on 2026-11-29 and nobody owns it: `TestRoundBowl.test_the_local_plastic_by_region` read 1.460 mm and 1.522 mm at two sample spacings; the 0.062 mm difference is over its 0.05 mm tolerance. | "The full Blender 5.1.2 suite ran 94 tests with one skipped and one failure." | **Update:** fix the tolerance or the test, or record it as an accepted failure. Part of the owner's "suites not re-run", but this one is already known to fail. | High (as of 2026-11-29; not re-run) |
| P14 | `prompts/bowl-handover.md` | A 0.062 mm wall spot near the neck–body junction on the 70 cm³ broader-shoulder build; and "small jagged teeth" at the neck–body junction, never investigated. | "the finished-body wall check reports a 0.062 mm spot near the neck and body junction … needs a wall fix before printing". "Small jagged teeth … not investigated." | **Review** on the cone-neck body, which has a different junction. Close it if it does not reproduce. | Medium (may be moot with the cone neck) |
| P15 | `ocarina_addon/shell_edit.py` line 240 (`shortcut:`) | The calibration identity of an edited shell compares exact meshes: "a re-meshed copy of the same edit gets another fingerprint". The cage-plus-subdivision direction makes this matter: every subdivision level or re-mesh gives a new identity, so a fitted calibration will not match again. | The `shortcut:` text itself. Memory note: the owner wants cage + subdivision for editable shapes. | **Rework** when the cage reaches the pipeline: fingerprint the cage, not the subdivided mesh, or compare within a tolerance. | Medium |
| P16 | `ocarina_addon/body.py` line 787 (`shortcut:`) | The rounded hole rim is tangent to the outside only where the outside is square to the hole. On a sloped outside it meets the surface at an angle. The flank index holes (39°/43° lean) and the thumb holes on the curved thumb face are exactly that case. | The `shortcut:` text: "on a sloped or curved outside the round meets it at an angle of up to that slope". | **Review** in the section views of the flank holes. Upgrade if the edge shows. | Medium |
| P17 | `ocarina_addon/presets.py` line 83 (`shortcut:`); doc 12 §9 open 4 | The stage and headless commands read a proportional preset unscaled, so `headless.py body P4-bowl-sculpt-grip 75` and the panel can give different bodies. | The `shortcut:` text: "upgrade them before a stage uses a proportional preset". | **Keep** while no stage uses it. **Rework** if the chosen body goes into a stage or a headless export. | High |
| P18 | `tools/prototype_cone_neck.py` line 57 (`shortcut:`) | The window shift in mm is turned into `port_u` with a chamber length measured once at 75 cm³ (129.33 mm). At 70 cm³ the lean's 4 mm shift would be wrong. | `CHAMBER_LENGTH_75_MM = 129.33  # shortcut: … compute it if the volume varies`. | **Rework** when the body moves into a preset (P1), or if 70 cm³ is built again. | High |
| P19 | `prompts/addon-v1-notes.md` "Questions for the owner (state after C6)", items 1, 4, 5; doc 10 D3 | Three hand-layout questions open since 2026-11-15: which surface the hand checks measure (cavity or outer skin), the sideways limit, and the 5° lean-away tolerance that was "the session's number". The sideways limit was later raised to 0.6 for the sculpt variants without closing the question. | Doc 10 D3: "Do they apply to the P4-bowl print, or is the layout accepted as built? Not assumed." Hand span is 49.3 mm on the cavity surface and 51.6 mm on the outer skin: answering item 1 would remove the owner's "hand-span warning". | **Owner decides,** most usefully together with the grip mock-up. | High |
| P20 | Doc 10 "Decisions pending" D2, D5, D6, D7, D8, D9 | Six release and print decisions never answered: print with expected failures (D2), is a manometer available (without one the measurement template cannot be loaded, D5), licence file (D6), how the solver Python is shipped (D7), when a pressure fit may enter sizing (D8), minimum Blender version (D9: the manifest says 5.1.0, every run is on 5.2). | Table "Decisions pending", "Default assumed: Not assumed" for D2, D3. No `LICENSE` file in the repository; the manifest says `GPL-3.0-or-later`. | **Owner decides** D5 before any print and D6 before anything is shared. The others can wait. | High |
| P21 | `prompts/addon-v1-notes.md` "Pending owner decisions", items 1–11; open problems 5, 7, 10, 28 | Older calibration questions that were never closed and still apply: keep V0 or retarget in round 2 (1), the position-factor prior (28: three made instruments cut the thumbs 0.77–0.83 of the kernel), one global hole offset (5), diameter error not in the fit weights (7), no flat land around hole exits (10). | Each item is marked open in the notes. None is marked moot. | **Review** once, mark each as decided, moot, or carried into the new pending list. | Medium |
| P22 | `docs/11-rough-sculpt-integration.md` "Open questions" 1–2 | The pipe length (57 mm, or shorter with a new voicing) and whether the scoop sizes against the body section (0.77) were asked and never answered. The cone neck may have settled the pipe length (`length_mm 50.69`). | Doc 11 lines 199–203. | **Close** them in the new cone-neck doc: write what the cone neck decided. | Medium |
| P23 | `docs/12-thumb-pockets-and-partitions.md` §8 decisions 1–3 | Three print-test questions from 2026-11-28: which hole set (print or nominal) the pad limit is judged on, whether to print a third body (pockets without walls) to tell the walls apart from the 2 mm chimneys and to measure k_hole, and what result passes. | "None is made yet; each is the owner's." Phase 6 proposes "D6 to F6 no more than 30 cents flatter". | **Owner decides** before the print. The owner's list covers the right thumb at 12.64 mm, not the third body or the pass line. | High |
| P24 | `tools/run_tests.py` line 25; `tools/pack_extension.py` line 30 | The default Blender path is the Windows 5.1 install. On this Mac every suite run needs `BLENDER=` set, otherwise the Blender suites are skipped or fail. | `r"C:\Program Files\Blender Foundation\Blender 5.1\blender.exe"`. Doc 12 phase 0: "The plain suite needs Blender's Python … no other Python on this machine has numpy." | **Update:** look up the macOS path as well, or say in the README which variables to set on the Mac. | High |

## 2. Obsolete or abandoned

Most important first.

| # | Where | What it is | Evidence | Recommendation | Confidence |
|---|---|---|---|---|---|
| O1 | `README.md` "Start here", "Status (2026-11-18)", "Rules since …", "Add-on (Blender 5.1)" | The front page describes the project as of 18–26 November: the 65 / 80 / 95 ladder as the next step, Blender 5.1, V-a3 "fails its outside keep-out" (V-a3 was dropped on 2026-11-26, which the same README says lower down), installing `parametric_ocarina-0.1.0.zip` (current 0.2.0). "Start here" skips docs 07, 08, 10, 11 and 12. | README lines 85, 92, 175, 231–239. | **Rework:** a short current status (the chosen body, the build command, nothing printed), "Start here" pointing to the new cone-neck doc, and the dated rule history moved to the hand-over file. | High |
| O2 | `prompts/addon-v1-notes.md` (1,331 lines) | The hand-over file stops on 2026-11-26. Its "Status", "Next concrete step (2026-11-17 / 18)" and "Things I did not do … Everything is committed locally on `addon-v1`" are long stale. Its "single list" of pending decisions is no longer single (see O3). | Last section "Phase A … (2026-11-26, later)". Item 12 still talks about pushing `addon-v1`. | **Rework:** freeze this file as history (C0–C6 and the November rules), and start a short new hand-over at the top or in a new file. | High |
| O3 | `prompts/addon-v1-notes.md` (two lists); doc 02 "Open questions"; doc 05 §7; doc 07 §5; doc 08 §7; doc 09 §8; doc 10 "Decisions pending"; doc 11 "Open questions"; doc 12 §6, §8, §10; `prompts/bowl-handover.md` | At least eleven lists of open questions, partly overlapping and partly answered, and none of them is the owner's current list of 2026-12-06. | Doc 02 says "The current list … lives in `prompts/addon-v1-notes.md`", which itself says "The current list is the section 'Questions for the owner'", which is a third list. | **Rework:** one list (the owner's, plus section 1 of this report). Every other list gets a one-line pointer to it, and each item is marked closed, moot or moved. | High |
| O4 | `.claude/worktrees/low-voicing` (2.3 GB, branch `low-voicing-experiment`, 749 changed files); `…/ocarina-low-voicing-dish-009b14` (6.6 GB, 121 changed files); `…/shell-edit-low-voicing-h7-a20bca` (555 MB, branch `claude/round-bowl-addon`, already merged, 24 changed files) | Three old git worktrees inside the repository, about 9.4 GB. Two hold unmerged experiment branches that the README cites (`Analizes_ocarinas/Low_voicing/` is only on the dish branch). | `git worktree list`. `git branch --no-merged HEAD` shows the two low-voicing branches. | **Archive:** commit or export what is worth keeping from the two low-voicing worktrees (the H7/zB4 records the README cites), then remove all three worktrees. The merged round-bowl one can go once its 24 changed files have been looked at. **Look at the changed files before removing anything.** | High |
| O5 | `git status`: 400 staged deletions | Already staged: the outputs of P0-125 ellipse, V-a-minus/plus, V-c, the P1-80/P4-80 neck and throw-back trials, `round-voicing-review-2026-11-28`, and `prompts/fable-5.2-c4b-c6-layout-stages-finish.md`. | The deleted bodies belong to dropped steps (125 cm³ and V-c dropped 2026-11-17; the neck trials replaced by rule v3). One reference is left: `Analizes_ocarinas/Neck_volume/*.json` name the P4-80-nk trials by id (no image links break). | **Keep the deletion and commit it,** with one line in `Neck_volume.md` saying the trial renders were removed. Consider keeping the deleted C4b–C6 prompt next to its siblings as history, since the other three historical prompts are kept. | High |
| O6 | `addon_checks/` + `addon_renders/` + `addon_out/` (4.2 GB, 201 folders) | About 70 untracked build folders of finished experiments: 38 `…-scoop-*`, 7 `…-bowl-review-*`, 19 `P4-bowl-80-sculpt-neck-{bp,bw,ip,tp}*` (balance steps that were "left"), `P4-bowl-{70,75}-sculpt-neck-pw20`, `P4-bowl-sculpt-75-spencer-hands`, and the 5 phase-2 station trials. In `addon_out/` also the 29 November `flush-neck`, `neck-collar`, `simple-neck` and the `cone-neck-shift`. | Doc 12 §8 decision 5 and §10.2 item 13 already ask "delete them or ignore them". `cone-neck-shift`: the "shift" variant is not kept. | **Archive or delete.** Keep in `addon_checks/` the reports that docs link to (the phase-2 table links five; bowl-handover links the shoulder and soft-rim reports). Delete renders and `addon_out` folders of abandoned steps. | High (for the folders named) |
| O7 | `tools/prototype_cone_neck.py` `VARIANTS["shift"]`, `--variant shift`, docstring | The "shift" variant, not kept. | Background decision. But **lean also uses `shift=4.0`** (line 45), and the shift code (`port_u`, thumbs, `CHAMBER_LENGTH_75_MM`) serves both. | **Delete** only the `"shift"` entry, its docstring paragraph and its outputs. Keep the shift mechanism. | High |
| O8 | `tools/prototype_flush_neck.py`, `prototype_neck_collar.py`, `prototype_neck_depth.py` (untracked, 29 Nov) | Three neck experiments that the cone neck replaced. | No doc mentions them. Outputs only in `addon_out/`. **But** `prototype_cone_neck.py` line 39 imports `BODY_COLOR, COLLAR_COLOR, base_preset` from `prototype_neck_collar`. | **Archive** flush and depth (to `tools/archive/` or delete). Move the three names that the cone script uses into `cone_neck.py` or the new preset **before** removing `prototype_neck_collar.py`. | High |
| O9 | `ocarina_addon/presets/variants.toml` `[P4-bowl-sculpt]` neck keys (`windway_length_mm = 50`, `neck_side_wall_mm`, `neck_base_width_mm`, `neck_*_exponent`, `neck_cover_mm`, `neck_floor_mm`, `neck_base_depth_mm`, `neck_tilt_deg`) | The rough-sculpt loft neck, which the cone neck replaced. The lean report still lists them as "Prototype settings that are not in the voicing hash". | Lean report: "neck_base_width_mm = 37.1912, … neck_tilt_deg = 0". | **Update:** in the new cone variant (P1), drop or override them, so the report does not list settings the build ignores. Keep `[P4-bowl-sculpt]` itself until the comparison of doc 12 phase 5 is no longer wanted. | Medium (I did not check which of these the cone build still reads) |
| O10 | `docs/11-rough-sculpt-integration.md` | The plan for the rough-sculpt loft neck on 80 cm³ P4-bowl. The registration (step 1) stays useful; the neck (step 2), the scoop sizing (step 3) and the 1.089 scale are superseded. | Doc 12 §10.1: step 4 "Superseded". Neck replaced by the cone. | **Archive:** add a header "Superseded on 2026-12-06 by the cone neck, see doc 13; the registration section still holds". | High |
| O11 | `docs/12-thumb-pockets-and-partitions.md` §2, §5, §7, §9, §10 | Describes the 80 cm³ `pw20/pw16` bodies and `P4-bowl-sculpt` before the grip changes. §10.1 says the scoop log "is empty" (it now has 22 rows). The phased plan (§11) is still useful. | Its own header: "Sections 9 and 10 describe its parent `P4-bowl-sculpt` before these changes." | **Update:** keep §3, §4, §6 and §11 (still true for the chosen body). Mark §5, §7, §9 and §10 as history. Fix §10.1. | High |
| O12 | `prompts/sculpt-offset-iterations.md` | The neck-station iteration prompt. Its favoured `off26-s75-lt43m6` was overruled by the owner's `port_u = 0.31` in doc 12 phase 2. | Doc 12 phase 2: "The owner selected `port_u = 0.31`". | **Archive:** add a header "Closed 2026-11-28; outcome in doc 12, phase 2". | High |
| O13 | `prompts/sculpt-scoop-iterations.md`, `prompts/bowl-handover.md` | The scoop iteration and its handover for the 75 cm³ bowl, possibly replaced by the owner's oval of 2026-12-05 (P7). | `BOWL` in the cone script: "The owner's oval … only its outline counts". | **Archive** after P7 is answered. Keep the "Limits found (do not retry these)" list: it still applies to any bowl. | Medium |
| O14 | `tools/scoop_scratch/` (untracked) | Helper scripts copied from a session scratchpad. `glossy_views.py` and `glossy_cut.py` import from `.claude/worktrees/ocarina-low-voicing-dish-009b14/…/Low_voicing`, which O4 would remove. | `sys.path.insert(0, … ".claude/worktrees/ocarina-low-voicing-dish-009b14/…")`. The handover says "untested from that location". | **Delete,** or move what is needed into `tools/` with no worktree path. | High |
| O15 | `tools/thumb_audit/*.py` (5 scripts, no docstrings) | The back-face audit of 2026-11-28, wired to `addon_out/P4-bowl-80-sculpt-neck/…` and other 80 cm³ bodies. | `backface_audit.py` line 17. Doc 12 §10.2 item 12: "with the old body's paths in them". | **Rework** if the audit is wanted on the cone body (doc 12 phase 5 step 2: make the body id an argument). Otherwise **archive**. | High |
| O16 | `P4-bowl-e756`, `-e889`, `-e1022` in `variants.toml`; `addon_out/ellipse-step3`; doc 10 step 3 | The elliptical-aperture family. Geometry only, no η_w, and doc 10 itself says the comparison "is too small to measure" at the baseline. Nothing in the 75 cm³ line uses it. | Doc 10 D1 still open: "drop it, or which lengths to compare". | **Owner decides** D1. Without a print plan for it, **archive** the three variants. | Medium |
| O17 | `wall_at_window_mm = 3.0` option (`[voicing_rules] window_wall_options_mm`, `headless.py --window-wall 3`, panel "Wall at the window", `P0-95-w3` in `tools/geometry_check_body.py`); open problem 22 | The 3 mm window wall. The add-on never built it correctly and its only stub (V-a3) was dropped on 2026-11-26. | README line 92: "V-a3 was dropped on 2026-11-26". Open problem 22: "not built by the add-on". | **Delete** the option, or mark it "not built" in the panel and the CLI so nobody picks it. Close open problem 22. | Medium (I did not check every call site) |
| O18 | `stages.py`, `stub.py`, `addon_checks/stage{1,2,3}*.md`, `tests/test_stage_reports.py` | The stage commands of doc 04 and their committed reports (last 2026-11-25). Still a useful regression test, but they no longer describe what will be printed (P12). The kernel (`kernel/holes.py`, `sizing.py`) has uncommitted changes since; whether the stage reports still match was not run. | `git log -1 -- addon_checks/stage2.md` → 2026-11-25. `M kernel/holes.py`, `M kernel/sizing.py`. | **Keep** as regression tests, but say so in their headers. **Re-run** `tests/test_stage_reports.py` before committing the kernel changes. | Medium (not run) |
| O19 | Branches `prototype/neck-collar-seat`, `claude/thumb-pockets-partitions`, `claude/round-bowl-addon`, `ecan3-experimental` | Branches with no commits of their own past HEAD (fully merged). `prototype/neck-collar-seat` points at the same commit as HEAD: the collar-seat work was never committed on it. | `git branch --merged HEAD`. `rev-list` ahead 0. | **Delete** the merged local branches once the owner confirms. Nothing is lost. | High |
| O20 | `addon_out/` side files | macOS `._*` files next to every output (exFAT drive) and a `.blend1` backup in the lean folder. Ignored by git, and harmless. | `ls -la` of the lean folder. | **Ignore;** clean up with the O6 cleanup. | High |
| O21 | Historical prompts `prompts/fable-5.2-addon-implementation.md`, `fable-5.2-c3-c4-geometry.md`, `sonnet-c0-c2-kernel-fitter.md` | Session prompts from 17 November, already marked "Historical prompt … Kept as written for the record". | Their own headers. | **Keep** as they are, or move to `prompts/archive/` together with O12 and O13. | High |
| O22 | `Analizes_ocarinas/Window_cutout/measure_windows.py` line 57 | A dead absolute path: `D:/Users/alexv/Downloads/…/NBN-with-holes.STL`. | Source line. | **Keep:** the analysis is finished and its output is committed. Add one line saying the third-party STL is not in the repository. | High |
| O23 | `ocarina_addon/__init__.py`, `headless.py`, `tests/run_blender_tests.py`, `tools/geometry_check*.py` docstrings | Say "Blender 5.1". Every run since 2026-11-26 is on 5.2.0. | Docstrings. README line 85. | **Update** with D9 (P20). | High |

## 3. What I did not read or could not check

- **Not run:** no test suite, no Blender build, no kernel script (the task forbade builds, and another session was building in `addon_out/`). Every test result quoted above is what a doc or handover says, with its date.
- **Not opened:** the `.blend` files, including the owner's edit of 2026-12-06 (P5). No STL or render was inspected; the numbers come from the Markdown and JSON reports.
- **Read only in part:** the docs 01–09 bodies (I read their outlines, headers and every open-question or "before printing" section, not every paragraph); `prompts/addon-v1-notes.md` lines 49–800 (the C0–C6 evidence, skimmed by heading); `docs/generated/study-output.md` (outline only); the code (module docstrings, `shortcut:` notes, skip markers, the cone-neck path). I did not check each function against the docs.
- **Not read:** the contents of `Analizes_ocarinas/*` beyond the folder names and a search for dead paths; `references/`; `measurements/` and `calibration/` beyond their file lists; the 372 files in `addon_checks/` beyond the ones named above.
- **Working tree moving under me:** another session was editing during this audit (for example, the lean `.blend` and report were rewritten at 10:52 and the collar STL at 11:05). Line numbers and counts are as of about 11:00 on 2026-12-06.
- **Not verified:** whether the uncommitted kernel changes keep the committed stage reports green (O18); which `neck_*` keys the cone build still reads (O9); every call site of the 3 mm window wall (O17); whether the low-voicing worktrees hold work that exists nowhere else (O4). Check that before removing them.

## 4. Second pass, same day: tests run and claims checked

Three more agents worked on this review after section 3 was written: one ran every test suite, one checked each P and O item against the code and the build's own check file, one listed the voicing experiments. Their key numbers were read again by hand in `addon_out/P4-bowl-sculpt-grip-75-cone-neck-lean/*_checks.json` (build of 12:32, collar 2.0 mm) and in the test logs. Since section 1: the 400 staged deletions are commit `fa355313`; the collar default is 2.0 mm; the owner keeps the lean variant and the rim "above"; the owner calls this body a prefab for the collar approach, with more necks and bodies to come.

### 4.1 Test results (macOS, Blender 5.2.0 LTS, uncommitted working tree)

| Suite | Ran | Failed | Skipped | Time |
|---|---|---|---|---|
| kernel | 166 | 0 | 0 | 14 s |
| plain (`-s tests`) | 154 | 0 | 2 | 17 s |
| blender | 97 | 0 | 1 (an abstract base class) | 13 min |
| extension | 4 | 0 | 0 | 2.5 min |

- **P13 is closed.** `TestRoundBowl.test_the_local_plastic_by_region` passes, here and at `fa355313` in a clean checkout. The coarse and fine probes now differ by 0.0145 mm at most (limit 0.05). Which commit fixed it was not searched.
- **Two tests never run on this machine.** `test_cavity_mode.TestRunInASecondProcess` (2 tests) skips whenever the suite is started with `.venv/bin/python`: `cavity_mode._candidates()` drops the interpreter that is running the tests (a rule meant for Blender's own Python), and the only other Python on the path has no numpy. They pass with `OCARINA_PYTHON` set to `.venv/bin/python3`.
- **One test checks nothing here.** `tests/extension/test_install.py` guards `~/.config/blender/5.1`; on this Mac the profile is `~/Library/Application Support/Blender/5.2`.
- **`tools/run_tests.py` needs `BLENDER=/opt/homebrew/bin/blender`** (its default is a Windows 5.1 path; without it the Blender suite cannot start and the extension suite is skipped without a word).
- **Not covered by any test:** the body built today (`P4-bowl-sculpt-grip` with the oval bowl, the 2.5 mm subhole gap and the tube-free holes), `tools/prototype_cone_neck.py`, `bevel_cut_edge`, the collar rims "cut" and "blend", a flat collar rim, the cage factor of `ring_points`, `meshutil.evaluated_arrays(min_subsurf)`, and the cone and collar fields of the panel. The one cone test (`TestShellEditConeNeck`, 3 tests, itself uncommitted) builds preset P4 with a 9° lean and a 2 mm collar.
- **Tests of designs nobody builds now** (they pass; keep or retire with the designs): `TestEllipseVariants` (2 classes), `TestEllipseAperture`, `TestStage1Report`/`TestStage2Report`/`TestStage3Report`, `TestStages`, `TestBodyP0`, `TestBodyP1`, and the rough-sculpt neck assertions in `TestProportionalAndTubes` and `test_specimen_inspection.py:183`.

### 4.2 Corrections to sections 1 and 2

| Item | Verdict | Corrected statement |
|---|---|---|
| P6 | Wrong | Decision 18 was answered on 2026-11-26: "Fix in the variant" (`prompts/addon-v1-notes.md:993`), done with `pocket_back_margin_mm = 0.05`. On the lean build `bowl_local_plastic` passes; what is left is a lip 0.16 mm thick over 0.11 mm² at the window's edge, reported as a ledge. Open: `bowl-handover.md:15` asks for at least 0.18 mm there. |
| P7 | Reworded | The build uses the whole "broader shoulder" recipe (every Deep V key plus rim exponent 1 and rim round 4); only the outline is the owner's oval. Deep V against Deep U is still unanswered. |
| P8 | Overstated | 1.14 mm is a sideways lower bound. `hole_seal_surface` passes with the full 1.5 mm probed around every hole (limit 0.5 mm, marked provisional). |
| P9 | Outdated | Wall around the pipe 1.298 mm (limit 1.2). The thin one is the mouth face: 1.231 mm, fixed by constants, 0.03 mm over its limit. |
| P10 | Sharper | Floor 3.0 mm; sub1 2.89, sub2 2.09, R_middle 2.99. `checks_geo.expected_failure` excuses print failures only from 80 cm³, and knows nothing of tube-free holes, so every build of this body exits with an error. |
| P11 | Detail | The rule is 7 to 11 mm; sub2 is 5.6 mm from R_middle at the cavity, 6.5 mm at the outer skin. |
| P13 | Closed | See 4.1. |
| P14 | Does not apply | The 0.062 mm spot was on the loft-neck 70 cm³ build. Here the thinnest plastic is 1.84 mm and `wall_thickness` passes. |
| P16, P17 | Overstated | No preset sets `hole_rim_round_mm`; `headless body` scales like the panel (only the measurement template and the stages read the unscaled preset). |
| P22 | Wrong in part | The pipe length was settled on 2026-11-28 (48.9 mm at 75 cm³); 50.69 mm is the cone's length. |
| P23 | Incomplete | Doc 12 §8.4, print orientation and supports for the wall crests, "blocks the print". |
| O4 | Overstated | `low-voicing`: nothing unique (line-ending noise only). `shell-edit-low-voicing-h7`: merged; unique only the untracked `P4-bowl-80-ph1..ph6` reports. `ocarina-low-voicing-dish`: **3 commits that exist nowhere else** (the low-voicing records that `variants.toml` cites) and 118 untracked files. Two stashes also exist. |
| O5 | Done | Commit `fa355313`. |
| O6 | Numbers | 61 untracked render folders (573 MB) and 72 untracked reports; `addon_out/` (4.3 GB) is git-ignored. Doc 12 links 9 of the untracked files and `bowl-handover.md` links 5. |
| O16 | Partly | The ellipse presets are tested and two are in the panel; only e756 cannot be built. |
| O18 | Overstated | The kernel change is a pass-through; the stage tests pass (4.1). |
| O19 | Imprecise | The current branch has no remote of its own. Of its commits only `fa355313` is on no remote (the three before it are on `origin/claude/thumb-pockets-partitions`), but all the uncommitted and untracked work is on this drive only. |

### 4.3 Found in the second pass

- **Roof plate over the windway: 1.33 mm against a 1.32 mm limit** (`bowl_local_plastic`, windway_roof). A pass by 0.01 mm. First cavity mode 1.34 × F6 against a pass line of 1.3.
- **The report describes the wrong neck.** With a cone neck the rules' neck block is built and thrown away (`shell_edit.py:131`, `body.py:345`), but the report's neck row and the voicing record still describe it (37.2 × 25.4 mm base; the cone is 41 × 24.9 mm).
- **No η_w for voicing `844147b1c3df`.** No stub carries this voicing (soft, +4°, bowl). Either the first body is the calibration print, or a stub must be made for it.
- **Limits marked provisional and never confirmed:** `SHELL_WALL_WARN_MM`, `SHELL_RIM_WARN_MM`, `SEAL_MIN_MM`, `SAME_OUTSIDE_MM`.
- **Files with no copy outside this drive:** `ocarina_addon/cone_neck.py`, `tools/prototype_*.py`, `tools/register_sculpt.py`, `tools/scoop_ruler.py`, `prompts/bowl-handover.md`. Tracked docs cite three of them.
- **Stale text:** `variants.toml:109-111` and doc 12:133 (3.4 mm subhole gap; the build uses 2.5); `cone_neck.py:19` (46 × 25.7 "at 75 cm3"); doc 10 D10 (asks about a branch merged as PR #6); doc 10 cites `tools/ellipse_table.py` and `tools/tuning_evidence.py`, which never existed; README:235 against README:92 on stub V-a3.
- **Panel:** every build dialog starts at 80 cm³, which the sculpt presets (ceiling 75 cm³) refuse.

### 4.4 Voicing experiments: what stays

**Stay (the current build or any future body needs them):** the voicing record and hash, the voice rating, the teardrop window, the "ellipse" window cut, the bowl cut, the windway pitch and length, the pocket blend and its 0.05 mm margin, the Deep V widening keys, `windway_overshoot_mm`, `port_yaw_deg`, the window shift (`port_u`), the 4 mm wall, the rules' neck builder, the plain "box" build, `tools/stub_eta_w.py` with the kernel's stub fit, `tools/exit_corner_plastic.py`, `tools/cavity_modes_fd.py`, and the analysis folders under `Analizes_ocarinas/` (they are the decision records).

**Dead, can be removed (each with the tests named, in one change):**

| Experiment | Why | Goes with it |
|---|---|---|
| 3 mm wall at the window | Never built correctly; its stub V-a3 was dropped on 2026-11-26 | panel and `headless` option, `window_wall_options_mm`, `WALL3_SET`, kernel `test_window_wall_option_3mm`, doc 04 rows |
| "cone" window cut and `cone_flare_exponent` | Replaced by the ellipse cut (decision 2, 2026-11-18); kept "for comparison" only | `voicing_geo.py:497-528`, `kernel/voicing.py:338, 424`, two kernel tests that use it as a sample value |
| `window_throat_mm` | "Stays unused" (owner, 2026-11-26) | about 12 call sites, 3 tests, two tracked `teff` reports; the kernel's `effective_wall_mm` stays (the bowl uses it) |
| "neck" stub style (rule version 2) | Replaced on 2026-11-19 | 2 kernel tests, 2 analysis scripts |
| Outputs of settled trials | Rule v1/v2 trials, scoop and bowl-review builds, `P0-110`, `P0-125*` | about 2 GB of ignored outputs, 573 MB of untracked renders, tracked reports of the old trials; links in `Neck_volume.md`, `bowl-handover.md`, `sculpt-scoop-iterations.md` and doc 12 first |

**The owner decides:**

1. **Elliptical windows (e756, e889, e1022; doc 10 D1).** Will a window-shape comparison ever be printed? If yes they must be rebased on the 75 cm³ body; if no, 3 variants, 2 panel entries, the kernel's shape code and 4 test classes go.
2. **Stage 1 stubs (V-a, V-af, V-b, V-d, V-a0, V-a35), with the labium coupons and the rounded rectangle.** They carry the old voicing (medium, +8°, no bowl). Retire them, make a stub for the current voicing, or take η_w from the first body's all-closed note.
3. **The "shift" variant.** No record that it was dropped. If dropped: one line of `VARIANTS`, its docstring and one output folder; the shift code stays.
4. **The rough-sculpt `neck_*` keys of `[P4-bowl-sculpt]`.** They still feed the report and the calibration context of a body whose neck is now the cone.

## 5. Done the same day, after the owner's answers

Nothing of this is committed. Tests after the changes: kernel 163, plain 150 (2 skipped, as in 4.1), Blender 96 (1 skipped by design), extension 4, all passing. The lean body was rebuilt and is unchanged (voicing `844147b1c3df`, wall around the pipe 1.298 mm, one accepted failure).

| Item of 4.4 | What was done |
|---|---|
| 3 mm wall at the window | Removed: panel, `headless`, `window_wall_options_mm = [4.0]`, `WALL3_SET`, its kernel test. |
| "cone" window cut | Removed from `voicing_geo.py`, the kernel and the report. `cone_flare_exponent` stays: the ellipse cut uses it (4.4 was wrong to call it dead). |
| `window_throat_mm` | Removed from the presets, `size_body` and the calibration check, with 3 tests and the two `teff` reports. The file-format field `window_throat = "wall"` stays. |
| "neck" stub style | Removed. |
| Stage 1 stubs (decision 2) | Retired: `stub.py`, `run_stage1`, the `stage1` command, `TestStage1Report`, the stage 1 Blender test, `addon_checks/stage1.md`, `V-*` reports and renders. Still there, with nothing that builds a stub: preset `S0`, the `stub` kind in `body.py`, `checks_geo.py` and `report.py`, the rounded rectangle and the labium coupons in the kernel, `tools/stub_eta_w.py`. |
| "shift" variant (decision 3) | Entry and output folder deleted; the shift code stays for the lean. |
| Rough-sculpt `neck_*` keys (decision 4) | Removed from `[P4-bowl-sculpt]`. Built without the cone neck, the sculpt presets now get P4-bowl's neck of the rules. The panel's neck width and flare fields were not touched. |
| Elliptical windows (decision 1) | Kept. The three variants now stand on `P4-bowl-sculpt-grip` (75 cm³); `tools/prototype_cone_neck.py --ellipse-mm <length>` builds them on the cone-neck body. See below. |
| Outputs of settled trials | 2.2 GB of `addon_out/` folders and the untracked scoop and bowl-review renders and reports deleted. Kept: the 141 tracked reports and renders of the rule trials (the records in `Analizes_ocarinas/` cite them) and the four items `prompts/bowl-handover.md` links. |

**Elliptical windows on the lean cone-neck body (owner's oval bowl):**

| Length | Window | Voicing hash | Result |
|---|---|---|---|
| 8.89 mm | 8.89 × 8.19 mm, 57.2 mm² | `344fdf192ede` | Only the accepted `hole_limits[print]` failure. Wall around the pipe 1.318 mm. |
| 7.56 mm | 7.56 × 9.63 mm, 57.1 mm² | `54754c4e25ab` | Fails `wh_ratio` (6.3; band 7 to 10), `voicing_keepouts` and the mouth face (1.155 mm; limit 1.2). |
| 10.22 mm | not built | – | The window reaches the oval's outline (xw 21.11 of 21.21). A longer bowl is tried in section 6. |

**Still open from sections 1 to 4** (not touched today): the design lives in a prototype script and untracked files; `hole_limits[print]` makes every build exit with an error; the report describes the rules' neck, not the cone; no η_w for this voicing; the roof plate at 1.33 mm against 1.32; README and hand-over notes; the old work copies and the unpushed low-voicing branch; the two tests that never run on this machine.

## 6. A longer oval bowl for the 10.22 mm window

Tried with `tools/prototype_cone_neck.py --bowl-half-length … --bowl-centre …`; the lower edge of the oval stays at xw −1.35 and only the upper edge (toward the neck) moves. The owner's oval is 22.56 mm long (xw −1.35 to 21.21).

| Bowl length | Window | Result |
|---|---|---|
| 23.96 mm (+1.4) | teardrop 8.89 mm | Builds; wall numbers as the lean; only `hole_limits[print]`. Hash `ee4d2058d0a3`. |
| 23.96, 24.6, 25.6 mm | ellipse 10.22 mm | Not built: the window and bowl cutter intersects itself. |
| 27.0 mm (+4.44) | ellipse 10.22 × 7.12 mm, 57.2 mm² | Builds; wall around the pipe 1.353 mm, mouth face 1.33 mm; only `hole_limits[print]`. Hash `b572834fe7ab`. The bowl now runs under the collar's lower rim. |

Sheet: `addon_out/bowl-length-compare/bowl-length-compare.png`. Lengths between 25.6 and 27.0 mm were not tried.

## 7. Why the elliptical windows fail, and remedies

The owner keeps the lean body and likes the 24.0 mm bowl; the 27.0 mm bowl is out. Measured with a scratch wrapper around `tools/prototype_cone_neck.py` that reports the hole's edge and the cutter's folded faces (`bowl_cut._bowl`).

**10.22 mm ellipse, two different causes:**

| Bowl | What stops it | Measured |
|---|---|---|
| 22.6 mm (owner's oval) | The labium ramp runs out of the bowl. The ramp is longer with the window (window length + 9.9 mm at the outer face), and a shallow bowl end lets it run further before it meets the bowl. | The hole's edge reaches xw 21.11; the oval ends at 21.21; the cutter needs 1.33 mm between them. |
| 24.0, 24.6, 25.6 mm | Not the far end (3.7 to 6.3 mm of room there). The cutter folds in the rolled rim on one side beside the windway exit: 2 to 18 pairs of faces. | Folds at xw −0.1 to −3.1, y +9.2 to +12.8, in the last rim rings and the cap. The outward directions of neighbouring edge points cross there. The teardrop does not fold with the same bowl. |

**Remedies tried on the 24.0 mm bowl (10.22 mm ellipse):**

| Remedy | Cutter | Full build |
|---|---|---|
| Lower edge of the oval 1 or 2 mm further back | Worse: 449 and 1488 folded pairs | – |
| Rim round 2.5 mm instead of 4 | Still 18 pairs | – |
| Rolled rim runs out 0.8 mm instead of 1.5 (`bowl_rim_out_mm`, in the hash) | Builds | Only `hole_limits[print]`; wall around the pipe 1.353 mm, mouth face 1.33 mm. Hash `ae3b737df942`. A sharper ring shows around the bowl. |
| Edge directions smoothed 14 passes instead of 6 (`bowl_cut.NORMAL_SMOOTH`, a constant shared by every bowl) | Builds (also at 30) | Same numbers. Hash `7ec94000976d`. The bowl's rim looks as on the teardrop. Not applied: it would move every bowl a little, so the lean body and the tests must be run again with it. |

On both builds the collar's lower rim dips over the window, which it does not on the teardrop with the same bowl. Sheet: `addon_out/bowl-length-compare/ellipse-1022-on-24mm-bowl.png`.

**7.56 mm ellipse (9.63 mm wide), three failures, all from the window being wider than long:**

| Check | Cause | Remedy |
|---|---|---|
| `wh_ratio` 6.3 (band 7 to 10) | The rule is window length / exit height: 7.56 / 1.2. Any window shorter than 8.4 mm fails it. | Make the short variant 8.40 mm (−5.5 % instead of −15 %), or drop it. Lowering the exit to 1.08 mm would change the jet of this one variant. |
| Mouth face 1.155 mm (limit 1.2) | The pipe is 9.63 mm wide (8.48 on the teardrop); the mouth face is an ellipse 2.5 mm wider than the pipe, and a wider, flatter pipe brings its corners nearer that ellipse. | Size the mouth face from the pipe's corners instead of a fixed 2.5 mm, or a narrower window. |
| `voicing_keepouts`: 4500 points inside the flare | A strip of surface stands up to 0.09 mm above the outer face just inside the window's outline at the exit (xw +0.06). Cause not traced further. | Likely gone with a narrower window; to be checked on the 8.40 mm variant. |

## 8. Both remedies applied and verified

The owner chose the 24 mm bowl as the default and the edge-smoothing remedy. Both are in commit `43616386`.

- `tools/prototype_cone_neck.py`: `BOWL` is now 15.65 / 11.98 / 10.63 (the oval is 1.4 mm longer toward the neck, to xw 22.61).
- `ocarina_addon/bowl_cut.py`: `NORMAL_SMOOTH` is 14 (was 6).

| Body | Voicing hash | Capped air | Failures |
|---|---|---|---|
| Lean, 24 mm bowl | `ee4d2058d0a3` | 75.005 cm³ | `hole_limits[print]` only (accepted) |
| Lean, 10.22 mm ellipse, 24 mm bowl | `7ec94000976d` | 75.005 cm³ | `hole_limits[print]` only (accepted) |

The lean body's hash equals the 24 mm trial of section 6, so the smoothing change did not alter it. Tests after both changes: kernel, plain (2 skipped), Blender (96 run, 1 skipped) and extension suites all pass, the same counts as before.

Still true: the prototype script exits 1 on every build because of the accepted print-floor failure.

## 9. Worktrees, branches, stashes and untracked files

### Done

- Pushed to origin: `prototype/cone-neck-yaw` (at `43616386`) and `claude/ocarina-low-voicing-dish-009b14` (at `0a95ba0c`, the only copy of the low-voicing records until then).
- Removed all three worktrees under `.claude/worktrees/` (9.5 GB). Lost with them, by the owner's choice: 112 untracked pictures in `images_s3`, the `photo_round` folder and script, and the reports `P4-bowl-80-ph1` to `ph6`.
- Deleted five local branches, each contained in a branch that remains: `low-voicing-experiment`, `claude/round-bowl-addon`, `ecan3-experimental`, `claude/thumb-pockets-partitions`, `prototype/neck-collar-seat`. Their copies on origin, where they exist, were not touched.

Local branches now: `main`, `prototype/cone-neck-yaw`, `claude/ocarina-low-voicing-dish-009b14`.

### Stashes (not touched)

| Stash | Finding | Recommendation |
|---|---|---|
| `stash@{1}`, 2026-11-17, 40 files | Superseded. Its `voicing_geo.py` is byte-for-byte the file of commit `7ee23f2b` of the next day. The lines that `HEAD` lacks are code removed since (the "cone" cut, the "neck" stub). | Drop |
| `stash@{0}`, 2026-11-26 | Holds `prompts/low-voicing-oval-calibration-handover.md` (527 lines), on no branch. Its phases A to C were carried out (`prompts/addon-v1-notes.md` line 1029 cites the file; commits `bd74b279` and `abe0cf10`; `tests/test_calibrated_variant.py` has "the handover reproduction" test). Phases D to F (local geometry checks, shape controls, breath modelling) and section 15 "Remaining playability issue" were not checked against the code. The other file in the stash is an empty text document. | Restore the file into `prompts/` and commit it, because a tracked note cites it; then drop the stash |

### Untracked files in the main folder (not touched)

All of these are older than today. Every group but two is cited by a tracked document or tool, so the citations are dead links for anyone who clones the repository.

| Group | Files | Size | Cited by | Recommendation |
|---|---|---|---|---|
| `*-sculpt-neck-*` reports and renders (rough-sculpt trials) | 499 | 124 MB | docs 11 and 12, `variants.toml`, `prompts/sculpt-offset-iterations.md`, `tools/thumb_audit/` | Owner decides: the rough sculpt is retired, so either delete them and mark the citations as history, or commit them as the record |
| `P4-bowl-sculpt-75-phase2-*` reports | 10 | 5 MB | doc 12 | Commit (small, the thumb-pocket evidence) |
| `P4-bowl-sculpt-75-spencer-hands` | 29 | 7 MB | doc 12 | Commit |
| `P4-bowl-sculpt-grip-70` and `-75` reports and renders | 64 | 17 MB | doc 12, `prompts/bowl-handover.md`, both neck prototype scripts | Commit: this is the base body of the current design |
| `bowl-review` shoulder and soft-rim reports, `addon_renders/bowl-review/` | 8 | 3 MB | `prompts/bowl-handover.md`, `tools/prototype_neck_collar.py` | Commit |
| `glossy_*.png`, `neck_side_start_vs_deep_U.png`, `sections_P_top_T_bottom.png` | 9 | 11 MB | `prompts/bowl-handover.md`, `prompts/sculpt-scoop-iterations.md` | Commit |
| `tools/scoop_ruler.py`, `tools/scoop_scratch/` | 6 | 0.7 MB | `prompts/bowl-handover.md` | Commit |
| `tools/register_sculpt.py` | 1 | — | doc 11 | Goes the way of the sculpt-neck group |
| `tools/prototype_flush_neck.py`, `tools/prototype_neck_depth.py` | 2 | — | nothing | Delete: superseded by the cone neck, and nothing imports them |

### Applied the same day

Both stashes dropped after restoring `prompts/low-voicing-oval-calibration-handover.md`. The rough-sculpt trial files, `tools/register_sculpt.py` and the two superseded neck prototypes were deleted; docs 11 and 12 and `prompts/sculpt-offset-iterations.md` carry a dated note. Every other group in the table above was committed. `tools/thumb_audit/backface_audit.py` and `backface_locate.py` still read `addon_out/P4-bowl-80-sculpt-neck/`, a build that no longer exists.

## 10. Markdown audit

All 205 markdown files were searched by three agents and the main claims checked by hand.

- Removed: 78 build reports in `addon_checks/` with their render folders, that no test or code read. 40 were built with the removed "neck" stub or "cone" cut, 20 were the neck trials of 25 November (`-nk-`, `-tb-`), 13 were P4-bowl 80 cm³ offset, windway and thumb-wall trials, 5 were shell-edit trial reports. 41 reports remain.
- Updated: README (stale commands, stage 1 block, zip version, a status of 2026-12-06, the cone neck route); history notes in `prompts/bowl-handover.md` and `prompts/sculpt-scoop-iterations.md`; the notes in docs 11 and 12 corrected.
- Still outdated, not touched: `prompts/addon-v1-notes.md` (stops at 26 November, describes Stage 1 as live, lists about 20 of the removed reports); docs 02, 04 (line 92, `--wall 3`), 09 and 10 (cites two tools that were never written); `Decisions_2026-11-18/decisions.md` (decisions 2, 3 and 6 reversed by rule version 3); `Neck_volume.md` and `Window_cutout.md` outside their live sections; `neck_trials.py` and `throwback_trials.py`, which set the removed "neck" style.

## 11. Hand-over and conventions

`prompts/handover.md` is the new hand-over: state, next steps for the program and for the print tests, and the one list of open decisions (it replaces the lists named in O3). `prompts/addon-v1-notes.md` is frozen as history. `CLAUDE.md` records the environment, where things go and the conventions. The README points to both.
