# Handover: the bowl (scoop) around the window

> Note, 2026-12-06: history. This work is committed on `prototype/cone-neck-yaw`; the branch and the worktree named below no longer exist, so the two glossy scripts in `tools/scoop_scratch/` no longer run. The open question (Deep V or Deep U) was overtaken by the owner's oval bowl, now 24 mm long. The current state is in `docs/generated/project-review-2026-12-06.md`.

State on 2026-11-29. Branch `claude/thumb-pockets-partitions`, **nothing committed** (dirty tree). The full log, with every build and number, is [sculpt-scoop-iterations.md](sculpt-scoop-iterations.md); this page is the short version.

The [follow-up bowl review](#follow-up-bowl-review) compares the later prototypes with Deep V and the Desktop STL.

## Goal

Reshape the round bowl on the thumb face around the window so it reads like the rough sculpt and the blue ceramic reference: a wide, smooth dish with no visible break at the window's edge. The window itself must not change: 8.89 × 8.48 mm, labium at 20°, the window's walls kept exactly to 2.52 mm.

Body: preset `P4-bowl-sculpt-grip` at 75 cm³. All build ids start with `P4-bowl-sculpt-grip-75-`.

## The owner's rules

- Roof over the windway's exit corners at least **1.2 mm**; floor under them at least 0.18 mm.
- Do not lower `bowl_under_mm` (4.0) before the owner decides. This decision is open (see "Open question").
- Do not edit values in `variants.toml` or the presets files; builds use overrides on the command line.
- Do not touch `addon_out/baseline-print-P4-bowl-80/`.
- Do not modify the low-voicing worktree (`.claude/worktrees/ocarina-low-voicing-dish-009b14/`); the glossy render scripts only read from it.
- The blue ceramic photo is third-party: keep it on disk only, never on sheets or published pages.
- Ask before installing anything in `.venv`. Do not commit unless asked.

## Where it stands

Two routes reach a sculpt-like dish. The owner confirmed the second, **Deep**, is the one they meant.

| | Start | T (strong flare) | Deep U | Deep V |
|---|---:|---:|---:|---:|
| Thumb face thickness (mm) | 6.0 | 6.0 | 6.5 | 6.5 |
| Side flare / windway side (mm) | – | 6 / 4.5 | 4 / 4 | 5 / 3.5 |
| Dish depth at 6 / 7 / 8 mm from the centre (mm) | 1.06 / 0.64 / 0.44 | 1.97 / 1.27 / 0.82 | 2.02 / 1.38 / 0.91 | 2.09 / 1.34 / 0.87 |
| Break at the window's edge | 18° | 9° | 12° | 9° |
| Roof over the exit corners (mm) | 1.52 | 1.21 | 1.27 | 1.27 |
| Plastic under the bowl (mm) | 4.26 | 4.20 | 4.46 | 4.46 |
| Kernel's V0 for the window (cm³) | 88.40 | 89.59 | 88.15 | 88.61 |
| Estimated shift of the lowest note | 0 | +12 cents | −2 cents | +2 cents |
| Voicing hash | – | `665d10d5b2c0` | `0c35e2654f6d` | `0e218b4e4493` |

- **Deep V is the current candidate**, Deep U the fallback. The owner has not yet answered which to keep.
- Ids: T `scoop-w150-d28-p2-l112-cw6-ce45`; Deep U `scoop-w150-p2-wb25-l120-d31-cw4`; Deep V `scoop-w150-p2-wb25-l120-d31-cw5-ce35`.
- Deep U's overrides: `wall_back_more_mm=2.5 bowl_half_width_mm=15.0 bowl_half_length_mm=12.0 bowl_centre_xw_mm=10.0 bowl_depth_mm=3.1 bowl_floor_exponent=2 cone_widen_mm=4`. Deep V adds `cone_widen_mm=5 cone_widen_exit_mm=3.5`.
- The neck is unchanged on the Deep builds (same settings, same `tools/neck_view_metrics.py` numbers): `addon_renders/neck_side_start_vs_deep_U.png`.

## Limits found (do not retry these)

- **Bowl width** cannot exceed half width 15.0: the left thumb hole's plate.
- **6 mm side flare on Deep** is refused at every bowl depth (2.8, 3.1, 3.5): the hole reaches the bowl's outline.
- **5 mm flare on Deep** works only at bowl depth 3.1 with 3.5 mm on the windway side. Depth 3.3 and 3.5 self-intersect; 2.5 drops the exit roof to 1.06.
- **Thumb face thicker than 6.5 mm**: 7 mm fails `voicing_keepouts` (59° against 45°); 7.5 mm self-intersects.
- **Shorter span downward** (toward the ramp's tip) is not reachable with the bowl's settings. The 20° ramp climbs to a bowl held 4.0 mm above the chamber, so its tip sits 19.8 mm from the windway's exit. Six shorter bowls were refused; the one that builds (`…-l115-d31-cw4`, outline 1 mm shorter) looks the same as Deep U.
- **`shelf_land_mm`** as a way to protect the exit corners: dropped (land 1.6 is refused).
- **The exit-corner reading jumps** between close settings (two competing thin spots). Treat a margin under 0.1 mm as soft.

## Deep U's costs against the start

- The window sits in a deeper well: outside plastic 33° steep seen from the window's rim, against 9° (limit 45°). The pitch estimate does not model this; unknown until a print.
- Exit-corner roof 1.27 against 1.52 mm.
- Ramp 0.9 mm longer; body plastic 64.87 against 62.33 cm³; section 40.2 against 39.7 mm.

## Open question for the owner

Asked, not answered:

1. Keep Deep V or Deep U as the scoop?
2. Build Deep U with `bowl_under_mm=3.5` to shorten the span downward (about 1.4 mm shorter per 0.5 mm, estimated, not built), or keep 4.0?

## Code changed this stretch (uncommitted)

- `ocarina_addon/voicing_geo.py`: new option `cone_widen_exit_mm` on `build` (narrower flare on the windway half of the ellipse cut); cone info gains `ellipse_width_exit_mm` and `start_shelf_z_mm`.
- `ocarina_addon/bowl_cut.py`: `_fine_rings` mirrors that formula from the cone info; `z_cap` raised over the highest skin inside the bowl (fixes a floating flake over the labium on thumb faces thicker than 6 mm). An unused `roof = …` line remains in `_fine_rings`.
- `ocarina_addon/presets.py`: `cone_widen_exit_mm` added to `UNHASHED_KEYS`. *(2026-12-09: it left that list; it is the record's `cut_widen_exit_mm` and in the voicing hash when set.)*
- `tests/blender/test_geometry.py`: `TestEllipseWindowCut.test_exit_side_opening_narrows_only_the_windway_half`.

Tests: plain suite 152 OK (2 skipped); Blender `TestRoundBowl` and `TestEllipseWindowCut` 15 OK. **The rest of the Blender suite has not been run** since these changes.

## How to build and measure

One build, about 3 minutes:

```bash
blender -b --factory-startup --python tools/geometry_check_variant.py -- P4-bowl-sculpt-grip 75 <suffix> key=value ... --renders
```

It writes `addon_checks/<id>.md`, `addon_out/<id>/` and `addon_renders/<id>/`.

Helper scripts, copied from the session's scratch folder into `tools/scoop_scratch/` (untested from that location):

- `builds.sh "suffix key=value ..." ...`: several builds in parallel, logs beside the script.
- `summ2.sh <suffix> ...`: one block per build with the result line, bowl line, t_eff and V0, guard checks, `tools/scoop_ruler.py` row and the exit corners.
- `glossy_views.py` (run in Blender: `-- frame.json 8.89 <id> ...`): the four photo-matched blue views into `addon_renders/<id>/glossy_*.png`. It imports `round_views.py` from the low-voicing worktree.
- `glossy_cut.py`: the cutaway through the voicing and windway.

Pitch estimate from the report's "kernel's V0 for this window" (rim value): cents ≈ 865.6 · ln(V0 / 88.40). Uncalibrated, lowest note only.

## Results to look at

- Page (private): [Scoop sweep](https://claude.ai/artifact/GXU6vFEr7n3tfLqtB9eaBN), version 6; it does not include the shorter-span builds. Its generator lived in the session's scratch folder and may be gone.
- Sheets in `addon_renders/`: `glossy_deepU_top_deepV_bottom.png`, `glossy_deepU_top_shorter_bottom.png`, `glossy_T_top_U_bottom.png`, `glossy_P_top_T_bottom.png`, `glossy_cut_P_top_T_bottom.png`, `sections_P_top_T_bottom.png`.

## Not done

- Rebuild of the kept overrides at 70 cm³ (report only).
- Full Blender test suite.
- Any tuning run or print; all pitch figures are estimates.
- Small jagged teeth seen at the neck and body junction on the P and T glossy renders: not investigated.

## Follow-up bowl review

The Desktop STL matches the SHA-256 in [the registration record](../addon_renders/rough-sculpt-reference/geometry-reference.toml). I used its fitted opening centre and mouth axis to align the transverse section. Scaling by the body section ratio (39.45/52.2) gives 1.97, 1.65 and 1.28 mm under the crest chord at |y| = 6, 7 and 8 mm. The blue ceramic photo guided the outline and the appearance of the transition. The [matched glossy views](../addon_renders/bowl-review/comparison.jpg) use the same camera and light for each exported STL. The [window sections](../addon_renders/bowl-review/sections.png) show how the broader shoulder changes the transverse profile and the ramp run-out.

| 75 cm³ body | Depth at 6 / 7 / 8 mm | Crest width at xw 10 × centreline length | Edge break / bank | Exit-corner roof / floor |
| --- | --- | --- | --- | --- |
| Start | 1.06 / 0.64 / 0.44 mm | 29.4 × 19.2 mm | 18° / 0° | 1.52 / 0.18 mm |
| Deep V | 2.09 / 1.34 / 0.87 mm | 30.9 × 20.1 mm | 9° / 0° | 1.27 / 0.18 mm |
| Broader shoulder | 2.07 / 1.47 / 1.21 mm | 31.6 × 22.4 mm | 17° / 3° | 1.33 / 0.18 mm |
| Softer rim | 2.07 / 1.44 / 1.17 mm | 31.5 × 22.1 mm | 16° / 2° | 1.40 / 0.18 mm |
| Shorter bowl, 3.5 mm chamber-floor setting | 2.05 / 1.50 / 1.22 mm | 31.4 × 21.2 mm | 17° / 2° | **1.13** / 0.18 mm |
| Longer round-over, narrower flare | 1.86 / 1.33 / 1.07 mm | 31.4 × 22.1 mm | 16° / 3° | 1.38 / 0.18 mm |
| Local shoulder relief | 1.99 / 1.31 / 0.95 mm | 30.8 × 20.1 mm | 11° / 0° | 1.42 / 0.18 mm |
| Lower windway, paired neck | 2.21 / 1.51 / 1.12 mm | 31.4 × 21.7 mm | 10° / 1° | 1.39 / **0.14** mm |

The floor readings use the precision in the original handover. The start mesh measures 0.17587 mm before rounding and the broader shoulder measures 0.18428 mm. The stock Blender check `windway_floor_lip` samples a different part of the windway. The shorter bowl and lower windway passed the stock checks and miss a local corner limit.

**The broader shoulder is the 75 cm³ choice for the closest sculpt match.** The root-mean-square depth error at the three stations is 0.13 mm, down from 0.31 mm on Deep V. The broader shoulder uses Deep V with `bowl_rim_exponent=1` and `bowl_rim_round_mm=4`. The cut reaches farther across the shoulders and the dish reads as a fuller oval from the thumb face. The steeper transition is visible as a line in grazing light. The 8.89 × 8.48 mm opening, 20° labium and 2.52 mm preserved wall were verified in the mesh report. The measured minimum under the bowl is 4.19 mm. The maximum exterior angle seen from the window rim drops from 33° to 11°. The rim-based kernel estimate moves from 88.61 to 89.20 cm³ in equivalent V0, about +6 cents relative to Deep V. A physical test is needed for pitch, attack and response to breath pressure. The softer-rim variant is the option with more exit-roof margin. It uses Deep V with `bowl_rim_exponent=1.05 bowl_rim_round_mm=5 bowl_flow_cap=0.62 bowl_flow_smooth=28`. Its depth error is 0.15 mm and the rim shows a slightly softer highlight.

The 3.5° duct-only trial was refused with 1.13 mm over a mouthpiece corner. Matching the neck angle to 3.5° and giving the neck 3.5 mm nominal cover and floor recovered the roof. The lower duct still leaves 0.136 mm under the exit and changes the jet angle. The stronger prototype that added material removal only at the bowl shoulders folded the cutter where it met the flare (251 self-intersections). The softer version passed, with a smaller gain at the 8 mm station. It used the Deep V settings with `cone_widen_mm=4.5`, plus a temporary addition to the raw height-field removal `d` before applying the floors. The added depth in millimetres was `0.85 * smooth5((abs(Y) - 3.8) / 4.8) * exp(-0.5 * ((X - 4.48) / 4.2)**2) * max(1 - rho**2, 0)**2`. The command-only report and voicing hash for this prototype omit that temporary field term.

Both 75 cm³ finalists passed their geometry reports with the two existing soft warnings. The regional plastic test at 0.12 mm spacing found zero wide thin-plate probes on either finalist.

The plain Python suite ran 152 tests with two skipped and no failures. The full Blender 5.1.2 suite ran 94 tests with one skipped and one failure. The existing `TestRoundBowl.test_the_local_plastic_by_region` fixture on P4-bowl at 80 cm³ read 1.460 mm at 0.12 mm sampling and 1.522 mm at 0.25 mm sampling. Their 0.062 mm difference exceeds the test's 0.05 mm comparison tolerance. The 75 cm³ variants used command-line overrides.

At 70 cm³, the broader shoulder meets both local exit-corner limits (1.33 mm roof and 0.19 mm floor), but the finished-body wall check reports a 0.062 mm spot near the neck and body junction. The original 70 cm³ build passed that check. The 70 cm³ experiment needs a wall fix before printing. [70 cm³ geometry report](../addon_checks/P4-bowl-sculpt-grip-70-bowl-review-shoulder.md)

[Broader-shoulder geometry report](../addon_checks/P4-bowl-sculpt-grip-75-bowl-review-shoulder.md) · [Broader-shoulder STL](../addon_out/P4-bowl-sculpt-grip-75-bowl-review-shoulder/P4-bowl-sculpt-grip-75-bowl-review-shoulder.stl)

[Softer-rim geometry report](../addon_checks/P4-bowl-sculpt-grip-75-bowl-review-soft-rim.md) · [Softer-rim STL](../addon_out/P4-bowl-sculpt-grip-75-bowl-review-soft-rim/P4-bowl-sculpt-grip-75-bowl-review-soft-rim.stl)
