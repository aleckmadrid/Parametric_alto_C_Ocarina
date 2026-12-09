# Cleanup repair rework: hand-over

Written 2026-12-09 for the next session. It covers one job: make the last repair pass of `meshutil.cleanup` settle, so that the two `oot-floor` trials pass `topology` like the other cone-neck bodies. Nothing in this plan has been started.

*2026-12-09, later: the five fixes listed in section 2 are committed on `night/2026-12-08-internal-geometry` and in [pull request 7](https://github.com/aleckmadrid/Parametric_alto_C_Ocarina/pull/7); start from that branch, not from the worktree. The tools of section 5 were copied to `addon_out/cleanup-repair/` of the main checkout (git-ignored); run the commands of section 5 from the repository root. Handover section 2 F, item 11, lists this job.*

## 1 Result wanted

- All four cone-neck bodies below come out of the build with **0 self-intersections** and **0 degenerate triangles**:
  - `--variant lean` (the prefab)
  - `--variant lean --chamber-trial spencer` (the walled test body)
  - `--variant lean --chamber-trial oot-floor --volume 63.8`
  - `--variant lean --chamber-trial oot-floor-rthumb-tube --volume 63.8`
- The self-intersection tolerance (`eps = 1e-7` in `meshutil._tri_tri_intersect`) stays as it is. Loosening it would also hide the small folds the repair makes. That is the owner's call, not this job's.
- One small Blender test covers the new rule.
- The Blender suite passes, and so does the plain suite.
- No commit unless the owner asks.

## 2 Where the work is

- Worktree: `.claude/worktrees/confident-lewin-9c6123`, branch `claude/confident-lewin-9c6123` at `f196c27d`.
- It holds earlier work from 2026-12-09 that is **not committed**. Five files changed:
  - `ocarina_addon/body.py`: `_pocket_depth` tries a ray again when it slips through a shell vertex. This removed a 0.16 mm spike beside the left thumb pocket.
  - `ocarina_addon/checks_geo.py`: the wall check probes every candidate face instead of 6000 at random (new function `thinnest_plastic`).
  - `ocarina_addon/meshutil.py`: the single-precision pass in `cleanup` keeps its best round instead of stopping at the first round that does not help.
  - `tests/blender/test_shell_edit.py`: `TestSpikeBesideThumbPocket`.
  - `tests/blender/test_geometry.py`: `TestCleanupKeepsItsBestRound`.
  - The Blender suite passed with all five: 116 tests, 0 failures, 1 skipped.
- Build on top of these changes. If the owner has committed or moved them by then, start from wherever they went.
- `CLAUDE.md` says no worktree stays inside the repository after a session. Do not delete this one while it holds uncommitted work.
- On 2026-12-09 another session had uncommitted work in `ocarina_addon/cone_neck.py`, `tools/prototype_mouth_cap.py` and `tools/prototype_cone_neck.py`. Check with the owner before editing those files.

## 3 The problem

**Where the crossings come from.** The windway cut (the Manifold Boolean) leaves 16 to 17 tiny crossings at the neck's mouth end in every cone-neck build. Each is a small triangle whose corners sit exactly on the edge of a long (about 50 mm) triangle of the windway wall. Blender stores meshes in single precision (float32). Rounding pushes those corners through the long triangle by about 4 millionths of a millimetre, so the topology check counts them as self-intersections.

**How the cleanup handles them.** `meshutil.cleanup` (line 693) runs in this order:

1. `_cleanup_core`: merges at several scales.
2. `repair_collinear_rows` (line 593) at its default height, 1e-6 mm.
3. A single-precision pass: up to four rounds of `repair_collinear_rows` at `SINGLE_PRECISION_STEP_MM` (2e-5 mm).

`repair_collinear_rows` finds a row of flat "needle" triangles along a straight line and deletes it. It then splits each proper triangle that borders the row into a fan at every row point on its edge. No vertex moves.

**What goes wrong.** In the single-precision pass, the crossing count swings from round to round instead of settling:

- prefab: 1, then 3, 0, 3, 0
- `oot-floor-v638`: 5 and 2, round after round
- `oot-floor-rthumb-tube-v638`: 1 and 2, round after round

Two of the crossings left on `oot-floor` poke through by about 1e-3 mm. That is far more than rounding can do, so the repair makes them itself. The likely cause, **not yet confirmed**: two row points lie closer together than the rounding step. The fan then makes a thin spike that rounding folds through its neighbour. The next round repairs that spike and rebuilds the old shape, so the count swings.

**What the earlier fix did.** On 2026-12-09 the pass was changed to keep the round with the fewest crossings. That fixed the prefab and the walled body, but not the `oot-floor` trials:

| Body | Before 2026-12-09 | Now |
|---|---|---|
| Prefab | 1 crossing | 0 |
| Walled test body (`spencer`) | 0 | 0 |
| `oot-floor-v638` | 3 | 2 |
| `oot-floor-rthumb-tube-v638` | 1, plus 1 degenerate triangle | the same |

`addon_out/cleanup-repair/cleanup_check.py` reproduced the "Now" column on 2026-12-09.

**Tried and dropped.**
- The Exact solver for the windway cut: the prefab got 14 crossings, and the `oot-floor` mesh was no longer closed.
- A merge (weld) at 1e-3 mm after each round: it clears every crossing, but leaves the `oot-floor` meshes no longer closed.
- A weld at 1e-5 mm plus spike flips: the count still swings.

## 4 Plan

1. **Confirm the cause.**
   - Run the single-precision pass one round at a time on the saved `oot-floor` input (section 5).
   - For each crossing left, find the triangles involved and what made them. Is it a fan spike next to two row points closer than 2e-5 mm?
   - If the cause is something else, stop and tell the owner before changing code.
2. **Merge near-touching row points.**
   - In `repair_collinear_rows`, merge row points closer than `height_mm` along the line into one point before the fans are built.
   - A point moves by at most 2e-5 mm, so the change in volume is negligible.
   - Keep the mesh closed (manifold). Skip a merge that would fold a neighbouring face.
3. **Check each fan before keeping it.**
   - Round the new triangles to float32, the way Blender stores them.
   - If a new triangle would cross a neighbour, leave that row as it was.
4. **Keep the best-of-rounds rule** in `cleanup` as a safety net. A mesh that still swings then ends no worse than today.
5. **Test.** Add one small Blender test in `tests/blender/test_geometry.py`:
   - A needle row with two row points 1e-5 mm apart.
   - One call of the repair leaves 0 crossings, and a second call changes nothing.
   - Run the existing needle-row tests too. To find them, grep `tests/blender` for `needle` and `collinear`.
6. **Check fast, then fully.**
   - Run `cleanup_check.py` on the four saved inputs. That takes a few minutes; you want 0 and 0 everywhere.
   - Rebuild the four bodies of section 1 with `tools/prototype_cone_neck.py` and read `topology` and `expected_failure` in each report.
   - Run the Blender suite (about 20 minutes, run it in the background) and the plain suite.
7. **The degenerate triangle on `oot-floor-rthumb-tube`** may have another cause. If steps 2 and 3 do not remove it, trace where it comes from and report it separately. Do not widen this change for it.
8. **Write it up.** Give the owner the result first. Date the code comments. Add a dated line to `prompts/handover.md` if it lists this item.

## 5 Tools saved for this job

All of these are in `addon_out/cleanup-repair/`. The folder is git-ignored and was made on 2026-12-09.

| File | What it is |
|---|---|
| `windway-out-lean.npz` | Mesh right after the windway cut, prefab (built with the pocket fix) |
| `windway-out-lean-spencer.npz` | The same, walled test body |
| `windway-out-lean-oot-floor-v638.npz` | The same, `oot-floor`, 63.8 cm³ |
| `windway-out-lean-oot-floor-rthumb-tube-v638.npz` | The same, `oot-floor-rthumb-tube`, 63.8 cm³ |
| `cleanup_check.py` | Runs `meshutil.cleanup` on these and prints crossings, manifold, degenerate faces and volume change (about 45 to 85 s each) |
| `fold_steps.py` and `folds.py` | Hooked build that saves every intermediate mesh, for making fresh inputs |

Run from the worktree root:

```bash
blender -b --factory-startup --python-exit-code 1 --python addon_out/cleanup-repair/cleanup_check.py -- addon_out/cleanup-repair/windway-out-*.npz
```

To make a fresh input, for example after the earlier cleanups change:

```bash
OCARINA_PYTHON=/Volumes/Projects_SS/Parametric_alto_C_Ocarina/.venv/bin/python blender -b --factory-startup --python-exit-code 1 --python addon_out/cleanup-repair/fold_steps.py -- --trial oot-floor --volume 63.8 --out addon_out/cleanup-repair/fold-oot-floor
```

It writes `meshes.pkl`: a list of `(step name, V, F)`. The cleanup input is the entry named `boolean: windway`. The pickle is about 500 MB, so keep it out of anything tracked. The worktree has no `.venv` of its own; use the main checkout's.

## 6 Risks

- Every build runs `meshutil.cleanup`, so every body's mesh may change slightly. That does not change the voicing: the voicing hash covers the window, windway and labium, not the cleanup.
- Tracked reports in `addon_checks/` may differ in their last digits if rebuilt.
- The saved inputs were built before the best-of-rounds change. That change also affects the cleanups that run before the windway cut. Use them for quick checks, and trust only the full rebuilds for the final verdict.
- If the count still does not reach zero, the bodies end no worse than now. Report what is left and leave the tolerance question to the owner.
