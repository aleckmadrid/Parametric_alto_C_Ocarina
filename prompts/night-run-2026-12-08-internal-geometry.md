# Night run of 2026-12-08: internal geometry (doc 15), unattended

**History (2026-12-08): this run was carried out on 2026-12-08, 00:15 to 04:35.** Its result is the [morning report](../docs/generated/night-run-2026-12-08.md); the state after it is in [handover.md](handover.md). Do not run this file again.

Written 2026-12-07, extended 2026-12-08. The owner approved this plan on both days. Paste this file's path into one Fable session at effort **high** and let it run. Nobody answers questions during the night: never stop to ask. When something is unclear, take the safer reading, write down what you chose, and go on.

Read first: [CLAUDE.md](../CLAUDE.md), [handover.md](handover.md), [doc 15](../docs/15-internal-geometry-plan.md), [internal geometry handover](internal-geometry-handover.md) sections 3, 6 and 7 (the trial bodies, their known faults, the rebuild commands).

## 1. Your role: orchestrator

You are the orchestrator. You write the briefs, read the results, apply the gates of section 4 and write the morning report. You write no code and run no builds yourself.

| Role | Model | Effort | Does |
|---|---|---|---|
| Orchestrator (you) | Fable | high | Briefs, gates, review, morning report |
| Desk writer | `opus` | high | `tools/ecan_tube_study.py`, the trunk prototype script, their runs |
| Builder | `opus` | high | Trial keys, geometry code, builds, review blends. **One builder at a time** |
| Verifier | `opus` | xhigh | Checks a result from the code and the output files, without being told the writer's conclusion |
| Runner | `sonnet` | medium | Test suites, tables, copying the blends |

- Start every subagent with the Agent tool and an explicit `model` of `opus` or `sonnet`, and the effort above. **Never Fable. Never a fork** (a fork runs on Fable).
- A brief names the files the agent owns, the files it must not touch, the commands, and what "done" is. A subagent knows only its brief.
- Two agents never write the same file. The builder alone owns `tools/prototype_cone_neck.py`, `tools/chamber_trial_blend.py` and `ocarina_addon/`. The desk writer alone owns its two scripts. Blender builds run one at a time.
- A failed task gets one retry with the error in the brief. Then skip it, record why, and go on. **Nothing stops the night** (owner, 2026-12-08: front as much prototyping as possible, even where tests block part of it). A failing test or check is recorded and the next trial starts.

## 2. Rules of the night

- **Git.** First commit the tree as it stands on `prototype/cone-neck-yaw` ("State before the night run of 2026-12-08"; the owner approved this). Then work on a new branch `night/2026-12-08-internal-geometry`: one local commit per finished task. **No push.** No worktrees. Add `2>/dev/null` to git commands (exFAT).
- **No deletions.** Decision 22 (retiring trials) waits for the owner. Delete only scratch files you made tonight.
- **No preset, param or limit changes.** A trial is a key in `CHAMBER_TRIALS` (`tools/prototype_cone_neck.py`) or a code-only trial key, never a preset. A check that fails is reported as failing. Never loosen a limit; an expected failure is declared in `checks_geo.expected_failure`.
- **The ECAN3 study folder is read-only.** Work in a scratch copy, as `tools/chamber_floor_equal_analysis.py` does.
- **Outputs** stay in `addon_out/`. A report goes to `addon_checks/` only if the morning report or a doc cites it.
- **Blender:** keep `--python-exit-code 1` on every command. `OCARINA_PYTHON=$PWD/.venv/bin/python` for the suites.
- **New code** gets one small test or an assert-based self-check. Removed or moved code keeps its checks.
- **Open questions** go to [handover.md](handover.md) section 4 only, as proposals. Nowhere else.
- **Every pitch figure is the uncalibrated cell network's.** Say so wherever one is quoted. A new voicing hash has never been measured: say so.

## 3. The tasks

The owner wants the work front-loaded: **build every trial family tonight, in more than one approach each, each with a review blend.** A gate no longer stops a build. It ranks it: the morning report says which approaches the desk figures favour.

Each built trial is `addon_out/P4-bowl-sculpt-grip-75-cone-neck-lean-exp-<name>/`, built with `tools/prototype_cone_neck.py -- --variant lean --chamber-trial <name>` and then `tools/chamber_trial_blend.py -- <name>`, as on 2026-12-07. The blend is in the owner's frame: neck up (+Z), finger holes to the front (−Y). If a new part (a tube, a passage, a trunk) is not visible in the blend's existing cuts, the builder adds a cut that shows it.

### Phase 0. Baseline (runner)

N0. Kernel, plain and study suites on the starting tree. Record what fails. A failure here is the starting state, not tonight's: go on, and compare the closing run against this one.

### Phase 1. Desk work (desk writer; runs beside phase 2a)

| | Task | Done when |
|---|---|---|
| N1 | Write `tools/ecan_tube_study.py`. Run doc 15 step **1a**: the passages of the OoT right and left thumbs and each Eclipse tube, measured on the real meshes | A table per hole. States yes or no: would our `TUBE_CLEAR_WALL_MM` (5 mm) refuse what the Eclipse does |
| N2 | Step **1b**: move the OoT right thumb's opening to the window's side and seal the lens. Run at 2 mm cells and once at a finer cell (1.5 mm, or the finest that finishes in under an hour) | Cents at both cell sizes, and gate G1 |
| N3 | Step **1c**: replace each tube with a plain hole of the same conductance | Cents per hole |
| N4 | Step **2d**, network only: a script under `tools/` cuts each bypass shape of phase 2c into the saved `pockets` chamber | Per shape: E6's rise, the right thumb size E6 then needs, the next resonance with holes closed, the pressure in the bypass against the main chamber |

### Phase 2. Builds (builder, one trial at a time, in this order)

**2a. Eclipse tubes** (decision 23: approved as a trial on 2026-12-07; decision 1 stays for every preset). Base `pockets`, 75 cm³, voicing `ee4d2058d0a3`. *(2026-12-09: the voicing hash gained two inputs, the bowl's `bowl_normal_smooth` and the cut's `cut_widen_exit_mm`; with the same built voicing `ee4d2058d0a3` reads `688aa1f37671` and `5d6c7fc27fa2` reads `fc839fb5cb7b`.)* Fixed lengths through `size_body(tubes_mm=…)`.

| Trial | Tubes |
|---|---|
| `tubes6-all` | 6 mm on sub1, sub2, R_pinky, R_ring, R_middle, L_pinky |
| `tubes8-all` | 8 mm on the same six |
| `tubes8-sub` | 8 mm on sub1 and sub2 only |
| `eclipse-sheet-tubes8` | 8 mm on the six, on the `eclipse-sheet` body (the Eclipse has both) |

Report for each: bores before and after, cents per 0.1 mm of bore error, the network against its control, tube clearance.

**2b. Right thumb through the floor.** Base `oot-floor-v638` (trial voicing `5d6c7fc27fa2`, never measured). Brief this only after N1: the shape comes from 1a. **Ask the kernel first what size the right thumb then needs.**

| Trial | Passage |
|---|---|
| `oot-floor-rthumb-tube-v638` | A tube from the thumb hole through the floor into the finger side, bore cut through tube and floor together |
| `oot-floor-rthumb-collar-v638` | The other reading of 1a: the floor brought to about 4 mm from the hole with a short collar |

If 1a rules one reading out, still build both and say which one the real instrument has. If the kernel asks for more than 12 mm, build at the kernel's size, let the pad check fail, and report it. Do not write an oval-hole option.

**2c. Bypass on the right thumb.** Base `pockets`. Shapes N4 has already run on the network:

| Trial | Shape |
|---|---|
| `bypass-trunk35` | A channel along the thumb face, as wide as the hole, closed at its far end, 35 mm long, the hole at its open end |
| `bypass-trunk20` | The same, 20 mm |
| `bypass-pocket2` | The study's rule: a pocket of about 2 cm³ whose neck passes a third or less of what the hole passes |

Build the two that N4 ranks highest. Resize the right thumb by the kernel. Measure the hanging surface of each (`tools/print_pose_study.py`).

**2d. Thinner, longer body (stretch, last).** Only with the parameters the presets already have (depth and plan scale at 63.8 cm³, with the floor): `oot-floor-thin-v638`. If it needs new body code, do not write it: record what is missing. A new body is the owner's call.

**2e. If time remains (in this order, until 07:00).** Calibration starts within two days, so more prototypes now is worth more than tidiness.

| Trial | What |
|---|---|
| `-tuned` twins | For the best trial of each family: holes resized by the network to within 5 cents of its control, as `eclipse-sheet-tuned` was |
| `oot-floor-rthumb-*-tubes8-v638` | The better right thumb passage together with the 8 mm tubes |
| The bypass shape not built in 2c | The third of N4's shapes |
| `spencer-ramp30` | The ramped wall at 30% blocked, with a tracked report: doc 15 quotes 1.319 from a scratch table with no evidence |
| Print poses | `tools/print_pose_study.py -- <name> --pictures` on every trial built tonight |

A trial whose build fails a check still gets its review blend if the mesh exports: the owner wants to see it. A trial whose mesh does not export is recorded with its error and the builder moves on.

### Phase 3. Check and close

**The clock (owner, 2026-12-08).** The usage window ends at 07:30. Check the time (`date`) before starting any task. Start no new trial after 07:00, and no build after 06:45. From 07:00 only the closing below runs, in this order: blends, report, tests. The tests come last on purpose: if the window cuts the run off, only the closing test table is missing.

**Keep the result current all night.** After every finished trial, copy its blend into `owner_review/`, add its row to the morning report and commit. A cut-off at any hour then loses only the task in work.

- **Verifier** after each of N1 to N4 and after each build family. It gets the code and the output files, not the conclusion. It reports what it could not reproduce.
- **Runner:** the full test run, `.venv/bin/python tools/run_tests.py` (about 20 minutes).
- **Runner:** copy every review blend made tonight into `owner_review/` at the repository root: blend files only, flat, their own file names. The folder is git-ignored and temporary, an inbox for the owner. The originals stay in `addon_out/`. If a blend from an earlier night is rebuilt tonight as a control, copy it too.
- **You:** the morning report (section 5), then update [handover.md](handover.md) (state, section 2 E, section 4 proposals) and add a dated findings section to doc 15. Add a "history" note at the top of this file.

## 4. Gates (they rank, they do not stop builds)

- **G1, the passage (N2).** The OoT right thumb's step moves 50 cents or more at both cell sizes: the passage is the lever, 2b is the lead. Under 25 cents: the body is the lever, 2d is the lead. In between, or the two cell sizes differ by more than 15 cents: unsettled, say so.
- **G2, tubes (N3).** A few cents only: tubes are a sizing device that costs nothing in pitch. More than 10 cents on any hole: say which, and do not call tubes free.
- **G3, bypass (N4).** E6 rises 15 cents or more: worth a print test. Less: a trim, as doc 15 expects.
- **G4, the 12 mm pad limit.** Every trial reports the right thumb's diameter against it.

## 5. The morning report

`docs/generated/night-run-2026-12-08.md`, in plain language, the result first:

1. One table: every trial, built or not, checks passed or which failed (and whether the same check already fails on its control), its gate verdict, its blend's file name in `owner_review/`.
2. The four gate results with their numbers.
3. What was skipped or failed, and why.
4. What was not checked, and what is at risk.
5. The test run's table.

Finish with a short message in the session: the report's path, the count of blends in `owner_review/`, and anything that needs the owner first.
