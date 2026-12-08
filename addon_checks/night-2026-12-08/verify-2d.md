# Verify 2d: thin floor body, tube-trial rebuild, print poses (night of 2026-12-08)

Independent check of commit 29ad49a2, from its code and the output files only. No Blender builds. Two review blends were opened read-only. Nothing has been printed or measured. Every pitch figure is the uncalibrated cell network's, or the kernel's lumped model.

Scripts and their outputs are beside this file: `v2d_*.py`, `v2d_*.json`, `v2d_rerun_notube.log`.

## The result first

- **A. `oot-floor-thin-v638` builds and exports. It fails one check that `oot-floor-v638` and `pockets-v638` pass: `voicing_keepouts`.** I re-ran the check in numpy on the STL and got the same count: 4,432 surface points inside the 45° flare. **The builder's account of where they are is wrong.**
  - The points sit at the window's back edge, at the windway exit. They run from 0.9 mm behind that edge to 0.4 mm inside the window, across 5 mm of its 7.2 mm width. They stand at most 0.89 mm above the window's outer face, over about 7.6 mm² of surface.
  - The "4.2 mm high" in the report is the neck, which is outside the flare. The neck's foot is not the cause.
  - The cause is that the skin around the window sits about 0.8 mm higher on the thin body. Same voicing record, but the build report shows the bowl's rim at z 5.19 mm against 4.37, and 3.12 mm of plastic over the windway roof against 2.41. The back wall of the bowl at the windway exit is therefore taller and steeper than 45°.
- **Risk: the same voicing hash now names two different built windows.** On the thin body the window's effective wall (t_eff) is 2.151 / 2.270 mm, against 2.065 / 2.094 on the base (to the outer face / to the bowl's rim). The kernel's V0 for the window alone drops from 78.69 to 77.03 cm³. The hash `5d6c7fc27fa2` does not see the skin's height, so it is unchanged. CLAUDE.md says anything that changes the built voicing belongs in the hash.
- **The shape moved most of the way to the targets.**
  - Plan area: 2 to 11 % over 4,150 mm², depending on how it is measured.
  - Depth at the floor: at or slightly under the real instrument if the median is used. The builder's "24.8 mm against 19.5" compares the deepest point of one cross-section with a target whose measure no file records.
  - The override really is one existing preset key: `height`, times 0.65. No preset, `params/`, `kernel/` or check limit changed.
- **The hole-by-hole floor table is reproduced, all 13 rows.**
  - A4 is −33 cents, against −16 on the base and −50 on the real instrument (2 mm cells). The thin body halves the low-end gap and leaves the right-thumb gap at 89 cents.
  - The base body's re-run does not match the stored file "within 0.07 cents". It drifts by up to 0.29 cents with the floor (3 mm cells) and 0.89 cents against pitch. I traced the cause: the earlier commit 8c3f28bc made the network treat sub2's 0.5 mm kernel tube as part of the hole. With that tube read as zero, my re-run matches the stored file exactly. The change to `chamber_floor_equal_analysis.py` in this commit only moves the output file.
- **B. The `shell_edit.py` fix is right, and the default path (no tubes key) is unchanged.**
  - The rebuilt tube bodies have the same outside as `pockets`. Body plus air is 144.1302 cm³ on all four, to 0.00002 cm³. Away from the holes, every outer vertex either coincides with one of `pockets` or lies within 0.024 mm of one.
  - The tubes are there, 6 and 8 mm long on the right holes.
  - Hash `ee4d2058d0a3`. Air 75.008 to 75.061 cm³.
  - The review blends in `owner_review/` are byte-identical to those in `addon_out/`.
  - **Not reported:** the walls at the finger holes are now 0.04 to 0.19 mm thinner than on `pockets`. The chamber grew to give back the tubes' plastic, inside an outer shell that no longer grows.
- **C. The pose figures are of the right size.** Without Blender I get +357, +502 and +141 mm² of inside surface hanging more than `pockets` upright. The tool reports +357, +502 and +141. The new rule that skips faces near the reference body's holes is fair. It hides only sub2's 5.5 mm move, which `hole_layout` already reports.
- **Risks the builder's reports do not raise:**
  - The thin body's first cavity mode falls to 1.26 × F6. `cavity_mode_computed` goes from pass (1.45) to NEEDS FEM, and the kernel's c/(2L) estimate is 0.87 × F6, which the kernel itself rates a fail.
  - The free depth below the window is 10.3 mm against the 10 mm keep-out, so a thinner body would fail inside too.

## A. `oot-floor-thin-v638`

### A1. Checks, hash, air, right thumb

| | `oot-floor-thin-v638` | `oot-floor-v638` | `pockets-v638` |
|---|---|---|---|
| Built, STL exported | yes | yes | yes |
| Unexpected failures | `voicing_keepouts` | none | `topology` (2 self-intersections, a control's own fault) |
| Keep-out outside: points in the 45° flare | 4,432 (steepest 90°) | 0 (29°) | 0 (29°) |
| Free depth below the window (limit 10 mm) | 10.3 mm | 14.0 mm | 27.1 mm |
| `cavity_mode_computed` | NEEDS FEM, 1,766 Hz = 1.26 × F6 | pass, 2,026 Hz = 1.45 × F6 | |
| Voicing hash, stored / built | `5d6c7fc27fa2` / `5d6c7fc27fa2` | same | same |
| Capped air | 63.800 cm³ | 63.802 | 63.803 |
| R_thumb print diameter as cut (2.0 mm patch wall) | 9.468 mm | 9.463 | 9.456 |

- **Right thumb by the kernel (my query, P4-bowl-sculpt-grip at 63.8 cm³):**
  - At the 2.0 mm patch wall: 11.005 mm nominal, 9.470 mm print. Both are under the 12 mm pad limit, and `hole_limits` passes both ways.
  - At the rule's 4 mm wall it would be 12.05 nominal, which is over the limit. The thumb patch is what keeps it under.
- **Where the keep-out fails.** I re-ran `checks_geo.measure_keepout_outside` on the exported STL (`v2d_flare.py`). The frame is the window record in `cone-neck-checks.json`; the outline is the kernel's teardrop, 8.89 × 7.18 mm.
  - Thin body: 266,527 points above the outer face and 4,432 inside the flare. Base body: 166,033 points and 0. Both counts match the build exactly.
  - The offending points lie at window position xw −0.86 to +0.43 mm, where 0 is the windway exit. Across the jet they lie at y −2.6 to +2.3 mm.
  - Their height above the outer face is at most 0.885 mm, median 0.62. 288 of them stand directly over the window outline.
  - The faces there point up and toward the labium (mean normal 0.46, 0.02, 0.76 in the window frame). That is the bowl's back wall behind the window.
  - Height of the plastic above the outer face along the centre line, just behind the window: up to 0.91 mm on the thin body, up to 0.28 mm on the base.
- **Why.** The build reports give the same bowl cut for both bodies, but it comes out differently on each.

| Bowl as built | thin | base |
|---|---:|---:|
| Measured depth | 2.24 mm | 2.36 mm |
| Plastic under the bowl | 4.34 mm | 4.16 mm |
| Plastic over the windway roof | 3.12 mm | 2.41 mm |
| Bowl rim height (z) | 5.19 mm | 4.37 mm |
| Cutter volume | 3,081 mm³ | 3,728 mm³ |
| Window t_eff, to the outer face / to the bowl's rim | 2.151 / 2.270 mm | 2.065 / 2.094 mm |

  The thinner chamber leaves the skin around the window higher. The voicing record, and so the hash, does not see this.

### A2. Shape, measured on the meshes (`v2d_shape.py`)

z is the deck normal (finger holes +z). Plan is the shadow of the capped air on the xy plane: 0.5 mm grid, surface samples, holes in the shadow filled. "Depth at the floor" is, for each 0.5 mm column over the floor's plan (taken from `_sheet.stl`), the highest air point minus the lowest.

| | Target (real OoT) | thin | base `oot-floor-v638` | thin / base |
|---|---:|---:|---:|---:|
| Air length (x) | | 142.0 mm (loft 142.2) | 122.6 mm (loft 122.8) | +16 % |
| Air width (y) | | 44.4 mm | 38.4 mm | +16 % |
| Plan, full shadow of the air | 4,150 mm² (measure unknown) | 4,593 mm² (+11 %) | 3,439 mm² | +34 % |
| Plan, air cut at mid height | | 4,344 mm² (+5 %) | 3,298 mm² | +32 % |
| Plan, the add-on's chamber columns (sheet plan ÷ share) | | 4,250 mm² (+2.4 %) | **3,258 mm²** | +30 % |
| Depth at the floor: median, 10th–90th percentile | about 19.5 mm; doc 14's medians 8.7 + 11.7 = 20.4 | **18.7**, 10.7–24.4 mm | 25.1, 13.7–31.1 mm | −25 % |
| Depth at the floor: add-on's medians, finger + thumb + 0.8 mm floor | | 7.7 + 10.1 + 0.8 = 18.6 | 10.4 + 13.8 + 0.8 = 25.1 | |
| Depth at the floor: deepest column | | 28.9 mm | 34.6 mm | |
| Floor plan and its share | 1,689 mm², 41 % | 2,612 mm², 61 % | 2,038 mm², 63 % | |

- **The handover's 3,258 mm² is not the loft measure,** as `2d-thin.md` says. It is exactly the add-on's chamber-column count for `oot-floor-v638` (2,038.5 / 0.62569). By that measure the thin body is 4,250 mm², 2.4 % over the target, not 9 %.
- **I found no file that records how the OoT's 19.5 mm or 4,150 mm² were measured.** By the medians doc 14 used for the OoT (8.7 / 11.7 mm), the thin body is at or a little under the real one at the floor. By the builder's measure (deepest point of one section) it is still 5 mm deeper.
- **The override is a single existing preset key.** `CHAMBER_TRIALS["oot-floor-thin"]` sets `height` to the P4 seed's 7 depth stations (`cavity_presets.toml`) times 0.65, on top of `oot-floor`. No new body code.
- **No forbidden file changed.** `git diff --stat 8c3f28bc 29ad49a2 -- ocarina_addon/presets params kernel` is empty, and `checks_geo.py` is untouched. The only code changes are `shell_edit.py` (2 lines), `chamber_floor_equal_analysis.py` (output path), `print_pose_study.py` (2 lines) and `prototype_cone_neck.py` (the trial). The uncommitted change to `tools/ecan_tube_study.py` in the working tree is not part of this commit.
- **Orientation.** In the review blend, "1 Whole body" spans x −107.0 to 43.1, y −24.2 to 7.2 and z −33.6 to 56.2. That is exactly the STL's box turned by `TO_OWNER_VIEW`: neck up (+Z), finger holes to the front (−Y). Correct.

### A3. The floor against the real one, hole by hole (`v2d_floor_table.py`)

Cents: floor present minus floor turned into air, k_hole 0.938 (k_hole is the hole's end correction), each figure for 3 mm / 2 mm cells. From A5 up the two instruments open different holes. Ours opens L_ring, L_middle, L_index, L_thumb, R_thumb, L_pinky; the OoT opens L_pinky, L_ring, L_middle, L_index, L_thumb, R_thumb. Rows are paired by hole, as in doc 15 section 3.

| Hole | OoT note: 3 / 2 mm | thin note: 3 / 2 mm | base, stored: 3 / 2 mm | Gap to OoT at 2 mm, thin / base |
|---|---:|---:|---:|---:|
| none | A4 −50.5 / −50.4 | A4 −35.0 / −33.0 | A4 −16.5 / −15.7 | 17 / 35 |
| sub1 (sub_L) | B4 −27.7 / −28.9 | B4 −2.3 / −0.7 | B4 +5.1 / +6.1 | 28 / 35 |
| sub2 (sub_R) | C5 −15.7 / −16.6 | C5 +2.8 / +4.1 | C5 +8.7 / +9.4 | 21 / 26 |
| R_pinky | D5 +5.8 / +5.2 | D5 +8.6 / +9.7 | D5 +12.0 / +12.5 | 4 / 7 |
| R_ring | E5 +12.3 / +12.2 | E5 +12.5 / +13.4 | E5 +14.0 / +14.5 | 1 / 2 |
| R_middle | F5 +11.0 / +10.8 | F5 +13.7 / +14.4 | F5 +14.6 / +15.0 | 4 / 4 |
| R_index | G5 +0.2 / +0.4 | G5 +10.9 / +10.8 | G5 +10.4 / +10.4 | 10 / 10 |
| L_pinky | A5 +10.0 / +10.0 | F6 +17.4 / +18.1 | F6 +17.9 / +17.8 | 8 / 8 |
| L_ring | B5 +2.7 / +3.0 | A5 +10.9 / +11.5 | A5 +9.9 / +9.9 | 8 / 7 |
| L_middle | C6 −11.1 / −9.9 | B5 −6.6 / −4.0 | B5 −2.4 / −2.0 | 6 / 8 |
| L_index | D6 −28.5 / −28.6 | C6 −11.9 / −7.7 | C6 −6.3 / −6.0 | 21 / 23 |
| L_thumb | E6 +0.2 / +0.7 | D6 −5.2 / −2.6 | D6 +0.2 / +0.6 | 3 / 0 |
| R_thumb | F6 −69.5 / −71.0 | E6 +17.7 / +18.2 | E6 +17.6 / +17.9 | 89 / 89 |

- **Next resonance** (window open, all holes closed, 2 mm cells): OoT 1,487 Hz (1.06 × F6), thin 1,813 Hz (1.30 × F6), base 2,087 Hz (1.49 × F6).
- **The two k_hole values give different results.** On the thin body the floor effect at k_hole 0.8 differs from that at 0.938 by up to 7.0 cents (3 mm cells) and 6.4 cents (2 mm cells). The table uses 0.938, the OoT's fitted value, as doc 15 does.
- **The stored base results are no longer exactly reproducible.** The base body re-run in `floor-equal-thin.json` against `floor-equal-ours.json`:
  - 3 mm cells: up to 0.29 cents with the floor and 0.89 cents against pitch.
  - 2 mm cells: up to 0.07 and 0.11 cents.
  - Closed modes: up to 0.07 Hz.
  - The drift starts at C5, the note that opens sub2. `v2d_rerun_notube.py` re-runs 3 mm cells at k_hole 0.938 with every `tube_kernel_mm` read as 0 and matches the stored file to 0.0000 cents.
  - **Cause:** `chamber_sheet_network.py` from commit 8c3f28bc reads sub2's 0.5 mm kernel tube (1.0 mm on the thin body) as part of the hole's neck. This commit's change to `chamber_floor_equal_analysis.py` (the output path) changes no result.

## B. The shell-size fix and the three tube rebuilds

### B1. The code

- **Before the fix,** `base_parts` sized the base with `presets_mod.size_body`, which adds the trial's `hole_tubes_mm`. The tube plastic raised the mesh target, so the base chamber grew, and the plain skin grew with it (about 0.1 mm).
- **Now the base uses `k.sizing.size_body(...)` directly.** `build_body` still sizes the tubes (body.py line 211 in the commit) and lays out the holes from its own tubed rows (lines 311–329). So hole positions and tube spacing still come from the tubed sizing.
- While I checked, another agent left uncommitted changes in `body.py`, `presets.py`, `report.py`, `tests/blender/test_shell_edit.py`, `tools/chamber_trial_blend.py`, `tools/prototype_cone_neck.py` and a new `ocarina_addon/bypass.py`. They are not mine. The code I relied on is the same in the commit.
- **The default path is unchanged.** Without `hole_tubes_mm`, `presets.size_body` returns exactly `k.sizing.size_body(float(v0), rating, wall, params=P)`, the same call.
- `base_parts` now also builds its own layout and cut guides without tubes. They are used only for the base's guides and for `thumbs_from_window` in the prototype; the finished body does not use them.
- **No test pins the fix.** `tests/test_hole_tubes.py` covers `presets.size_body` only.

### B2. The rebuilt bodies against `pockets`, from the STLs (`v2d_tubes.py`, `v2d_tubes_contig.py`, `v2d_outer_vertices.py`)

| | pockets | tubes6-all | tubes8-all | tubes8-sub |
|---|---:|---:|---:|---:|
| Body + capped air (the outer envelope) | 144.1302 cm³ | 144.1302 | 144.1302 | 144.1302 |
| Base shell, from the report | 92,970 tris, 132.31 cm³ | same | same | same |
| Outer vertices identical to a pockets vertex | | 69 % | 67 % | 77 % |
| Largest offset of the other outer vertices, away from holes | | 0.016 mm | 0.024 mm | 0.007 mm |
| Largest offset near holes (sub2 moved, or a wider subhole) | | 1.0 mm | 1.0 mm | 0.007 mm |
| Outer skin area away from holes (sampled) | 16,701 mm² | 16,411 | 16,345 | 16,640 |
| Tubes: the bore's own surface runs into the chamber | none | 6.0–6.25 mm on sub1, sub2, R_pinky, R_ring, R_middle, L_pinky | 8.0–8.25 mm on the same six | 8.0–8.25 mm on sub1, sub2 |
| Capped air | 75.003 cm³ | 75.053 | 75.061 | 75.008 |
| Voicing hash | `ee4d2058d0a3` | same | same | same |
| Unexpected failures | none | `hole_limits[print]`, `hole_layout` | `hole_limits[print]`, `inward_tubes`, `hole_layout` | `hole_layout` |
| Wall at the finger holes, against pockets | | −0.09 to −0.13 mm | −0.14 to −0.19 mm | −0.04 to −0.05 mm |

- **Tube lengths** are measured from the bore's own surface in 0.25 mm bins.
- **The outer skin areas** differ only where the hole rims differ. The outside surface away from holes matches, as the vertex test shows.
- **The wall change at the finger holes** is a side effect of the fix: the chamber now grows inside a fixed shell. The thumbs keep their 2.0 mm patch wall.
- **The old and the new `2a-tubes.json`** (git 8c3f28bc against now):
  - Print diameters of the tubed holes moved by at most 0.035 mm.
  - Holes without a tube moved by up to 0.082 mm (L_middle on `tubes8-all`), and chimneys by up to 0.17 mm. This is the thinner wall.
  - Network cents moved by up to 1.66 (`tubes8-all`, E5, 2 mm cells).
  - Every check verdict is the same as before.
- **Review blends:** `cmp` finds `owner_review/*-{oot-floor-thin-v638,tubes6-all,tubes8-all,tubes8-sub}-review.blend` identical to the copies in `addon_out/`. The `tubes6-all` blend has the expected orientation (neck +Z, finger deck −Y).

## C. Print poses

### C1. The change to `print_pose_study.py`

**What the change does.** `outside_from_reference` now also skips faces within r + 2 mm of each of the reference body's (`spencer`'s) hole axes.

**It is a fair fix.**
- In the tube trials sub2 slid 5.5 mm and the subholes widened. Where `spencer` has a hole, the trial has skin, up to about 1 mm from the reference's nearest surface. That is a hole move, which `hole_layout` already fails.
- Away from the holes of both bodies, the outer skin matches `pockets` within 0.024 mm (vertex test above). The tool reports 0.020 to 0.022 mm against `spencer`.

**One limit (already there before this change).** Each skip zone is an endless cylinder along the hole's axis. A thumb hole's cylinder therefore also blanks skin on the finger deck opposite it. Adding the reference's holes mostly repeats the body's own cylinders.

### C2. Rough re-count without Blender (`v2d_hang.py`)

Method:
- The body stands upright on its bulb end, so up = +x.
- A face hangs when n·up < −sin 47°, the tool's rule.
- "Inside" means a body face within 0.08 mm of a dense sample of the capped air.
- The "tube zone" is the inside faces within r + 1.5 mm of a tubed axis, more than 0.5 mm into the chamber.

| Upright | pockets | tubes6-all | tubes8-all | tubes8-sub |
|---|---:|---:|---:|---:|
| Mine: inside hanging | 278 | 635 | 780 | 419 |
| Mine: minus pockets | | **+357.4** | **+502.2** | **+141.3** |
| Tool: inside hanging (print-poses.json) | 396 | 754 | 898 | 537 |
| Tool: minus pockets | | **+357** | **+502** | **+141** |
| Mine: tube zone / tool: "added" | | 308.0 / 308 | 564 / 517 | 156.4 / 156 |
| Mine: outside hanging / tool: neck + foot + body + voicing | 1,031 / 1,034 | 1,031 | 1,031 | 1,031 |

**What my method cannot match:**
- My "inside" leaves out the windway and window surfaces (the tool's voicing column, 121 mm² upright), so my totals run about 118 mm² low. The differences match.
- I did not redo the tool's labels. Some tube-bore faces fall in my tube zone but in the tool's "bores", hence 564 against 517 on `tubes8-all`.
- I did not recompute the lean pose or "farthest from support".
- My 0.08 mm sampled tolerance stands in for the tool's exact 0.05 mm.

## The builder's claims

**`2d-thin.md`**

| Claim | Verdict |
|---|---|
| Builds and exports; one failure, `voicing_keepouts`, which passes on `oot-floor-v638` and `pockets-v638` | reproduced (`pockets-v638` has its own `topology` failure) |
| Free depth 10.3 mm against the base's 14.0 mm; inside clear | reproduced |
| 4,432 points inside the 45° flare | reproduced exactly, by re-running the check on the STL |
| "up to 4.2 mm high" | **differs**: the offending points are at most 0.89 mm high; 4.2 mm is the neck, outside the flare |
| "most likely the neck's foot ... or the shell sitting higher" | **differs**: the cause is the skin and bowl back wall at the windway exit, about 0.8 mm higher (bowl rim z 5.19 against 4.37) |
| One existing preset parameter (`height` × 0.65), no preset edited, no new body code | reproduced |
| 16 % longer (loft 142 against 123 mm) and wider | reproduced (142.0 / 122.6 on the air; 16 % wider) |
| Loft plan 4,521 against 3,370; air plan 4,500 against 3,363 | close: my air shadow is 4,593 / 3,439 (+2 %); I could not measure the loft (not exported) |
| "the handover's 3,258 mm² for the seed is this [loft] measure"; plan 9 % over | **differs**: 3,258 is the add-on's column measure; by it the thin body is 4,250 mm², 2.4 % over |
| Deepest loft section 22.0 against 29.2 mm | could not reproduce (the loft is not exported; the air includes pockets) |
| Air depth at the floor, deepest / middle: 29.2 / 24.8 against 34.4 / 32.0; target about 19.5 | the figures are reproduced (28.9 / about 24–25; 34.6 / about 31.5); **the reading differs**: the median over the floor is 18.7 against 25.1, at or under the OoT by doc 14's measure |
| Floor table, all 13 rows and the gaps; A4 −33 against −16 against −50 | reproduced |
| Next resonance 1,813 / 2,087 / 1,487 Hz (1.30 / 1.49 / 1.06 × F6) | reproduced |
| R_thumb 11.00 nominal / 9.47 print, under the 12 mm pad limit | reproduced (kernel 11.005 / 9.470 at the 2.0 mm wall) |
| Hash `5d6c7fc27fa2`, air 63.80 cm³ | reproduced (but see the risk above: same hash, different built window) |
| "Rerun: the base matches the stored results within 0.07 cents" | **differs**: true only at 2 mm cells with the floor; 0.29 cents (3 mm, with the floor) and 0.89 (against pitch); cause traced to 8c3f28bc |
| Review blend in `owner_review/` | reproduced (identical; orientation correct) |
| Window moves about 4.5 mm on this body | not checked |

**`2a-tubes.md` (regenerated)**

| Claim | Verdict |
|---|---|
| Tubes measured 6.00 / 8.00 mm, wall 1.20 mm | reproduced |
| Hash `ee4d2058d0a3`; air within 0.09 % | reproduced (largest +0.081 %) |
| sub1 2.97 → 4.84, sub2 2.16 → 3.60 mm; 6 mm tubes give about 0.8 of the growth | reproduced (0.79) |
| Cents per 0.1 mm (9.5 → 6.5 and so on) | not recomputed |
| Network: under 4 cents; 2.5 on `tubes6-all` and `tubes8-sub`, 3.9 on `tubes8-all` | reproduced from the network JSONs (2.46 / 2.45 / 3.88) |
| Failures: L_pinky 10.10 / 10.55; sub2 moves 5.5 mm; sub1 2.10–2.12; R_pinky 4.6 mm from the wall | reproduced |
| Layout-bug explanation (`least_gap == min_gap_mm`) | not checked |
| R_thumb 12.46–12.58 nominal, 10.68–10.77 print | reproduced |
| Rebuilt; the shells now match (132.31 cm³) | reproduced, also from the mesh (outer envelope identical) |
| The first builds' shells were about 0.12 mm larger, caught by the pose tool | could not reproduce: the first STLs and pose logs were overwritten; the old JSON's chimneys 0.09–0.17 mm longer support it |
| "differ from the first builds by at most 0.04 mm and 1.4 cents" | **differs**: true for the tubed holes (0.035 mm); holes without a tube up to 0.082 mm, network up to 1.66 cents |
| Review blends in `owner_review/` | reproduced (identical) |
| `eclipse-sheet-tubes8` stops before export | not checked |

**`print-poses-tubes.md`**

| Claim | Verdict |
|---|---|
| Inside hanging against `pockets`: +357 / +502 / +141 mm² upright | reproduced, from the JSON and by my own count (+357.4 / +502.2 / +141.3) |
| Leaning: +355 / +506 / +125 mm² | matches the JSON; not recomputed |
| Tubes ("added") 308 / 517 / 156 mm² upright | matches the JSON; mine 308 / 564 / 156 (labels differ) |
| Farthest from support 4.0–5.3 mm | matches the JSON; not recomputed |
| Outside 0.020–0.022 mm from `spencer` | matches the JSON; my own test: within 0.024 mm of `pockets` away from holes |
| `pockets` 386–396; Spencer walls 276–287 mm² | matches the JSON (the Spencer lean figure not checked) |
| `oot-floor-thin-v638` not studied | true; its review blend still shows two print-pose pictures and a "tubes" view (sub2's 1 mm kernel tube) |

## Wrong or risky

1. **The thin body's keep-out failure is a change to the built window, not to the neck.** The window's back edge sits up to 0.9 mm below the skin, with a near-vertical step. t_eff grows by 0.09 to 0.18 mm. Under the same hash this is a voicing that has never been measured. The report says "the window does not change".
2. **The plan and depth comparisons depend on measures nobody recorded for the OoT.** Before any decision on the thin body, measure the real mesh the same way. My shadow, mid-height and column measures, and median and deepest depth, are in `v2d_shape.json`.
3. **The thin body's first cavity mode is 1.26 × F6** (NEEDS FEM). Copying the OoT's long body brings this risk with it. The report does not mention it.
4. **The free depth below the window has a 0.3 mm margin.** A thinner factor fails the inside keep-out too.
5. **The stored `floor-equal-ours.json` is no longer reproducible exactly** by the current network code (up to about 0.9 cents). Docs citing it are good to about 1 cent. Other stored network files for bodies with a kernel tube probably drift the same way; I did not check them.
6. **After the fix, the tube trials have walls 0.04 to 0.19 mm thinner than their control.** The bore comparisons in 2a mix that into the tubes' effect, a little.
7. **Another agent wrote to `print-poses.json` while I checked** (01:19, entry `bypass-pocket2`). The entries for these bodies were not changed.

**Not checked:** `eclipse-sheet-tubes8`; the lumped cents per 0.1 mm; the layout-bug explanation; the loft's own plan and depth; the lean pose and reach by my own count; the first builds' 0.12 mm shell.
