# Verification of N1 (doc 15 step 1a): ECAN3 passages

Verifier, 2026-12-08, 00:41 to 01:10. Checked from the STL files first, then against `addon_out/night-2026-12-08/ecan-tube-study/1a.md` (commit b32ebdac).

## Result

- **The writer's four answers hold.** I measured on my own and got the same answers. The OoT right thumb is a thin-walled duct that crosses the back compartment and opens through the floor, on the finger side. The OoT left thumb is not a tube. The Eclipse has six tubes about 7.5 mm long. Our 5 mm check, as coded, would not refuse any of them. It would refuse three of them if it measured to the sheet.
- **Two numbers are wrong in the writer's file, and one explanation is incomplete:**
  - The Eclipse **tube wall** is about 1.1 to 1.3 mm. The writer gives 2.0 to 2.1 for sub_L, R_middle and R_ring. The code takes a median over slices that include the thick face (walls of 2.5 to 11 mm). The note under the table says those slices are left out, but the code does not leave them out.
  - The free part of **sub_L** is about 1.3 mm, not 3.4. A side recess of chamber air starts at 4 mm depth, but the wall there is still 2.6 mm thick.
  - **Why the study read 1.5 to 14.5 mm** on the left thumb: the writer says the spread of the probe rays explains it. Its own probes only reach 8.85 mm. I reproduced the study's rays exactly: min 1.47, median 8.44, max 14.46. The 13.1 and 14.46 mm readings are a fault in the study's method, not geometry. Those rays start inside an internal wall, so the study's in/out pairing slips and counts the air of the bore and pocket as solid. Without the three rays that start inside solid: 1.47 to 8.79 mm, median 8.25.
- **The tool runs clean.** Self-check passed. `1a` rerun: `1a.md` and `1a.json` came out byte-identical to the snapshot. Unit test: 2 tests OK. Nothing in `Analizes_ocarinas/ECAN3_experimental/` changed: all 66 files have the same time and size before and after, and `git status` is clean there.

## How I measured (independent of the writer's code)

Source: the STL files only (Eclipse turned 135.2° about z, as in the study's `stage1.json`), hole centres and axes from `config/models.toml` and the study's `results.json`. I did not use the study's voxel labels, which the writer's tool uses.
- `N1_mesh_tools.py`: an exact solid/air grid along each hole's axis, made by counting ray-triangle crossings on the whole mesh, 0.12 mm cells. Checked on a sphere (523.33 against 523.32 mm³) and an annulus (156.5 against 156.1 mm³). Plus plane cuts drawn as pictures.
- `N1_profile.py`, `N1_summary.py`: slices across the axis. The passage is the run of slices where the air round the axis is closed in. I also measure the bore (area and extents), the wall thickness (distance across solid to other air), and what the axis meets beyond the inner end.
- `N1_extra.py`: where the wall becomes free-standing (90% of the bore outline within 2 mm of other air), and the nearest solid ahead of the inner end.
- `N1_study_rays.py`: the study's own chimney rays (`voxcav.measure_hole`), redone with exact ray-triangle hits, with and without its 18 mm crop.
- Results: `N1_verifier_holes.json`. Pictures: `N1_oot_R_thumb_zcuts.png`, `N1_oot_L_thumb_axiscuts.png`, `N1_slices_across_axes.png`.

One flaw in my own method, found and corrected: "closed in the 40 mm window" overshoots where the chamber itself is narrower than 40 mm (OoT L_pinky, Eclipse L_pinky). There the writer's rule (stop when the area triples) is right. My corrected values agree with the writer's.

## My answers

Depth w is measured inward from the study's hole centre. The writer's "offset" is −w.

**1. OoT right thumb: a duct through the floor, opening on the finger side.**
- Hole in the shell: 110.3 mm², 14.8 × 11.4 mm (lens), shell 2.4 mm (rays 0.5 mm outside the bore: 2.4 to 2.6 mm).
- A closed passage runs from w −0.66 (lowest point of the outer rim) to w 11.34: **12.0 mm** rim to outlet.
- It widens behind the shell into a teardrop duct: 184 mm² at w 1.5, then 231 mm² (16.4 × 21.4 mm) in the middle, then 245 mm² at the outlet. That is about twice the hole.
- From w 2.6 to the outlet (**8.7 mm**), the wall all round is a thin sheet with air behind it: **0.91 mm** median, 0.85 mm at the 10th percentile. The exception is its lower tip, where it runs along the thick bottom of the chamber.
- In the z-cuts at z 70 to 83 (`N1_oot_R_thumb_zcuts.png`), the duct's side walls turn straight into the floor plates at y ≈ −1.5 to −2.5. The air beside the duct, between the back shell and the floor, is walled off from it. The outlet lies in the floor's plane and faces the finger shell.
- **Gap to the floor: none.** The floor is not "brought close" with a collar: the duct's wall becomes the floor.
- **To the opposite wall:** 12.4 mm along the axis to the inner skin of the finger face (solid from w 23.76). The nearest solid in any direction ahead of the outlet's centre is 6.1 mm away.

**2. OoT left thumb: a lens hole through a thick, wedge-shaped rim. No tube of its own.**
- Closed for **4.3 mm** (w 0.42 to 4.74), widening from 104 to 138 mm². Bore 13.7 × 11.5 mm.
- The solid round the bore is thick: 4.4 mm at the 10th percentile and 6.4 mm median, measured across to other air. It has no thin wall anywhere.
- Rays 0.5 mm outside the lens outline: 8.4 to 8.8 mm on the +x side (toward the window and voicing), 2.5 mm on the ±z sides. On the −x side they read 4 to 7.5 mm, and the outer rim there stands up to 3.4 mm proud of the centre.
- It opens on the window side of the septum: along the axis, the septum (0.84 mm) is at w 15.24, 10.5 mm past the passage end, and the finger face is 20.7 mm past it.
- The study's 1.5 to 14.5 mm is explained in the Result above. 1.47 is a ray at the lens tip, where the probe circle (radius d_eq/2 + 0.35, not the lens outline) grazes the rim. 8.44 is the thick +x side. 13.1 and 14.46 come from rays whose origin (12 mm inward of the chimney middle) lies inside an internal wall. They get an odd number of hits (3), so the pairing slips. It happens with or without the crop.

**3. Eclipse: six tubes (sub_L, sub_R, R_pinky, R_ring, R_middle, L_pinky).** Each is a teardrop bore through a locally thick finger face, about 5.6 to 6.2 mm of solid. Five of them end in a short free collar with a 1.1 to 1.3 mm wall. L_pinky ends flush.

| Tube | bore area, extents | d_eq | rim to inner end | free collar | to sheet (axis) | to opposite wall (axis) |
|---|---|---:|---:|---:|---:|---:|
| sub_L | 14.2 mm², 4.1 × 5.3 | 4.25 | 7.6 | 1.3 | 4.4 | 21.7 |
| sub_R | 8.4 mm², 3.2 × 4.1 | 3.27 | 7.9 | 1.5 | 4.5 | 23.2 |
| R_pinky | 20.0 mm², 4.8 × 6.2 | 5.05 | 7.7 | 1.3 | none on axis | 8.9 |
| R_ring | 36.7 mm², 6.5 × 8.5 | 6.84 | 7.6 | 1.0 | none on axis | 13.0 |
| R_middle | 20.0 mm², 4.8 × 6.5 | 5.05 | 7.7 | 1.3 | 4.4 | 23.2 |
| L_pinky | 29.2 mm², 5.9 × 7.6 | 6.10 | about 5.9 (area triples at 5.7 to 6.0) | 0 | none on axis | none on axis: the ray leaves through the L_thumb hole, about 29 mm on |

The sheet is 1.56 mm thick on the axis. The other six holes have no tube: R_index, L_ring, L_middle, L_index and both thumbs have a short bore (1 to 2 mm) that widens into a recess or the chamber. Nearest solid ahead of the inner end, in any direction: sub_R 3.7, R_middle 4.0, sub_L 4.4 mm.

**4. Would `TUBE_CLEAR_WALL_MM` (5 mm) refuse the Eclipse? As coded: no.**
- `checks_geo.py` lines 444 to 447: `tube_to_opposite_wall_mm` is a ray from the tube's end along the axis to `cav_tree`.
- `cav_tree` is built from `body.cavity`, which is `solved.cav`: the loft after `shape` (thumb pockets, balance walls) but before `cut`.
- `body.py` lines 282 to 300: the chamber sheet, and the thumb partitions too, are cut later from the joined air by `cut`. So the check never sees a sheet or a partition.
- Every Eclipse tube ends at least 8.9 mm from the outer chamber wall (R_pinky).
- If the sheet counted, the answer is yes for sub_L, sub_R and R_middle (4.4 to 4.5 mm on the axis).

## The writer's claims, one by one

Tolerance: within 0.5 mm, or within the writer's stated ±0.3 to 0.5 mm.

| Claim in 1a.md | Writer | Mine | Verdict |
|---|---|---|---|
| R_thumb hole: d_eq, area, extents | 11.86, 110, 14.8 × 11.6 | 11.85, 110.3, 14.8 × 11.4 | reproduced |
| R_thumb passage, rim to outlet | 12.0 (+0.6 to −11.4) | 12.0 (−0.66 to 11.34) | reproduced |
| R_thumb duct section | 21.4 × 16.7, 236 mm²; 245 at the end | 21.4 × 16.4, 231 mid; 245 at the end | reproduced |
| R_thumb duct wall | 0.72 mm | 0.91 median (p10 0.85), 0.12 mm cells | **differs**: 0.3 mm voxels read about 0.2 mm thin. The build table's "wall about 0.8 mm" should read about 0.9 |
| R_thumb stands in the chamber | 9.9 mm | 8.7 mm with thin wall all round; some chamber air from w 1.5 | differs by definition only. Both describe a free duct of about 9 to 10 mm |
| Duct wall turns into the floor; gap to floor none | yes | yes (z-cuts 70 to 83) | reproduced |
| Air comes out on the finger side | by air path | by the cuts: walled off from the back compartment, outlet in the floor plane facing the finger face | reproduced (by different evidence) |
| Outlet 12.5 mm short of the finger face | 12.5 | 12.4 | reproduced |
| Nearest sheet from the outlet | 6.1 | 6.06 (nearest solid of any kind) | reproduced |
| Outlet slant: wall reach −16.4 / −16.2 / −12.6 / −11.8 | | first opening at 11.34 matches −11.8. The other three not reproduced: the wall bends into the floor, so a "reach" depends on the band chosen | could not reproduce (method-bound) |
| Air-path numbers (60.6 inside, 40.2 beside, 35.9 straight) | | not recomputed | not checked |
| Study's "to wall 4.1 mm" is from the patch to the duct's own wall | | plausible (the duct wall stands 2.5 to 3 mm outside the bore edge), not recomputed | not checked |
| Plane fit: outlet +2.0 mm from the floor plane | | not recomputed | not checked |
| Kernel arithmetic: G 8.14 for the hole, 6.07 with the duct in series | | 110.3/(2.42 + 0.94 × 11.86) = 8.13; in series with 236/9.9 = 23.8 gives 6.06 | reproduced (arithmetic only; uncalibrated) |
| L_thumb closed run, area | 4.5 mm, 104 to 139 mm² | 4.3 mm, 104 to 138 mm² | reproduced |
| L_thumb: thick wedge-shaped rim, long toward +x/window, short toward the mouthpiece, not a slanted tube | yes | yes (thick solid all round, ≥4.4 mm; rays 8.4 to 8.8 on +x, 2.5 on ±z) | reproduced |
| L_thumb probe table (0.35 mm circle) | 2.25 to 8.85 | same circle on exact geometry: 1.6 to 8.8 | reproduced (one grazing ray at the lens tip differs) |
| "That spread, read by probe rays, is the study's 1.5 to 14.5" | | 1.47 and the median 8.44 are geometry. 13.1 and 14.46 are a ray-pairing fault in the study (origin inside solid) | **incomplete**: the 14.5 end is not explained by the writer's own probes |
| L_thumb to floor / opposite wall | 10.4 / 20.6 | 10.5 / 20.7 | reproduced |
| Eclipse: which six holes have tubes | 6 named | the same 6 | reproduced |
| Eclipse bores | 3.3 to 6.8 mm d_eq | 3.27 to 6.84 | reproduced |
| Eclipse rim to inner end | 6.0, 7.2, 7.5, 7.2, 7.5, 7.5 | about 5.9, 7.56, 7.68, 7.56, 7.68, 7.92 | reproduced (mine 0.2 to 0.4 mm longer; the study's t 6.2 to 8.0 is closer to mine) |
| Thick face of about 6 mm solid | yes | 5.6 to 6.2 mm | reproduced |
| Free in the chamber "0.0 to 3.4 mm" | sub_L 3.4, others 0 to 1.6 | sub_L 1.3, others 0 to 1.5 | **differs for sub_L** (a side recess, not a free tube, from 4 mm depth) |
| Tube wall | sub_L 2.1, R_middle 2.0, R_ring 2.1, R_pinky 1.2, sub_R 1.6; "tube wall 11.3" for L_pinky in the every-hole table | 1.1 to 1.3 for all five free collars; L_pinky has none | **differs**: the median includes thick-face slices. 11.3 is the face thickness, not a wall |
| Inner end to sheet on the axis: sub_L, R_middle, sub_R | 4.4, 4.3, 4.8 | 4.4, 4.4, 4.5 | reproduced |
| To opposite wall | 21.6, 23.5, 12.9, 8.8, 25.2, 29.4 | 21.7, 23.2, 13.0, 8.9, **23.2**, about 29 (through the L_thumb hole) | reproduced, except **sub_R differs by 2.0 mm** (23.2 against 25.2; same verdict) |
| Check as coded measures to the loft, not the sheet | yes; "not checked whether a sheet body adds the sheet to the loft" | checked: it does not. The sheet and partitions are cut from the air after the loft | reproduced, and the writer's open point is closed |
| Verdict: as coded no; with the sheet yes for 3 of 6 | | same | reproduced |
| "4 mm would pass all of the Eclipse's" | on the axis | on the axis yes (4.4 minimum). Nearest solid in any direction: sub_R 3.7 | true on the axis only. Thin margin |
| OoT other holes (spot check): sub_L, R_middle, R_pinky, sub_R, L_pinky | passage 4.2, 4.0, 4.0, 4.5, 3.8; areas 6, 10, 8, 2, 20 | 4.4, 4.2, 4.1, 4.6, about 3.8; areas 6.8, 10.7, 8.0, 2.3, 20.2; R_pinky to opposite 8.0 against 8.0; sub_L to floor 6.7 against 6.8 | reproduced. The other OoT rows were not checked |

## Wrong or risky in the code (`tools/ecan_tube_study.py`)

1. **`passage()`, `wall_median`.** The median runs over slices with `ring_free > 0.5`. On the Eclipse that includes slices in the thick face (2.5 to 11.4 mm), so the tube wall is inflated (sub_L 2.07, R_middle 2.05, R_ring 2.10, L_pinky 11.26). The report's note says those slices are not counted, but no such filter exists in the code. Fix: use only slices where `chamber_around` is above 0.5, or cap the wall at about 3 mm.
2. **`inner_skin`** is the first slice where 25% of the annulus is chamber air. One side recess is enough to trigger it, which is how sub_L got 3.4 mm "free in chamber".
3. **The self-check covers too little.** Its tube is axis-aligned and free-standing over its full length. It does not cover a bore through thick solid (the Eclipse case where item 1 shows), an oblique axis, the air-path test, `wall_reach` or the probes.
4. **"Finger side" rests on one probe point.** `separated_from_window_air` compares the inside of the duct with the minimum of four points beside it. Only one of them (−u, 40.2 mm) is far below the inside (60.6). The others are 54.0 and 67.8, and one is None. The geometry supports the result, but the test is thin and ±10% coarse.
5. **No writes to the study folder.** The tool reads `stage1.npz` from a scratch copy, sets `sys.dont_write_bytecode` before importing the study's tools, and writes only under `addon_out/night-2026-12-08/ecan-tube-study/`. Confirmed by file times before and after.
6. **Risk outside this tool**, from the check's design: `TUBE_CLEAR_WALL_MM` does not see sheets or thumb partitions in our own bodies. A tube in one of our sheet bodies could end against the sheet and still pass.
7. **Risk in the study** (finished, read-only, so no change is proposed): its chimney rays mis-pair whenever the ray origin, 12 mm inward of the chimney middle, falls inside solid. Other holes' `t_range` values (and, more mildly, `t`) can be affected the same way. Not surveyed.

## The weakest inference in the writer's file

"That spread, read by probe rays, is the study's 1.5 to 14.5 mm chimney" (left thumb). The writer's own probes reach only 8.85 mm, and nothing in the file produces 14.5. The true cause is a fault in the study's method (above). Runner-up: the finger-side verdict rests on a single coarse air-path point. It is right, but by the geometry, not by that test.

## Not checked

- The air-path figures, the floor-plane fit, and the meaning of the study's "to wall 4.1 mm" were not recomputed. The R_thumb and L_thumb pictures were looked at; the L_thumb picture was not.
- 7 of the 12 OoT rows and the Eclipse non-tube rows were not checked one by one; I only confirmed their kind.
- Steps 1b and 1c are not part of this check. The tool file has changed since b32ebdac (1b and 1c added), but its `1a` output is byte-identical to the committed one.
- Everything here is CAD geometry. Nothing was printed or measured. My scripts and pictures are in this folder; I deleted none of the writer's files.
