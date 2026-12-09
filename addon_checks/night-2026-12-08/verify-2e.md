# Verify 2e (night of 2026-12-08)

Independent check of commit `aeae2a79` (task 2e and fixes V1, V2), from the code and the output files. Started 03:45, written 04:10. Nothing here has been printed or measured. Every network figure is from the uncalibrated cell network and is only good as a difference.

## Result first

- **All eight trial bodies were built and exported.** Each has an STL, air meshes, a report, `cone-neck-checks.json` and a review blend, and each blend is byte-identical to its copy in `owner_review/`. Every hash is right: `ee4d2058d0a3` on the 75 cm³ bodies and `5d6c7fc27fa2` on the 63.8 cm³ ones. No forbidden file changed: no preset, `params/`, `kernel/` or check limit.
- **Tuned twins.** I reran the network on all three. The output is bit-identical to the builder's stored files.
  - On the finer grid (0.4:2) every note from B4 up is within 5 cents: bypass 2.44, duct 2.33, collar 3.16.
  - On the coarse grid (0.8:3) **`bypass-pocket2-tuned` misses at D6, −5.85 c**. The other two pass on both grids.
  - The way the offsets were made is sound. Round 2 of the duct twin is exactly round 1 minus round 1's residual.
- **The duct twin's R_thumb is over the 12 mm pad at both sizes:** 13.70 mm print, 14.50 mm nominal. Because these are 63.8 cm³ bodies, this is an *unexpected* failure (the code expects a nominal failure only at 65 cm³ or more). The bypass twin's nominal is 12.13, the prefab's usual expected failure. The collar twin is under at both sizes.
- **`spencer-ramp30` sits right on the 1.30 screen.** Its first capped mode is 1.291 × F6 on the 2.0 mm grid, 1.298 on 1.5 mm and 1.300 on 1.25 mm. The verdict depends on the grid. Doc 15's 1.319 is not reproduced. Each wall blocks about 30 % of the section (my measure 0.29 / 0.30). The tracked report copy is identical to the build's.
- **`tubes-mixed` passes every check `pockets` passes.** The only status that differs is `inward_tubes`, which passes (pockets has no tubes). The tubes are 6 / 6 / 6 / 8 mm on the right holes. sub2 moved only 1.24 mm.
- **`eclipse-sheet-tubes-clear` fails three checks that `eclipse-sheet` passes:**
  - L_pinky is 10.52 mm, over its 10 mm pad;
  - sub2 moved 4.81 mm;
  - the mesh has self-intersections at the neck, about 50 mm from any hole. My count is 6 touching triangle pairs, all at the neck; the build counts 1.
  - No tube touches the sheet. Air from each tube's end to the sheet: sub1 about 1.0 mm, sub2 1.2, R_middle 1.4.
  - R_pinky's tube passes the 5 mm opposite-wall limit by 0.014 mm.
- **V1 and V2 behave as stated.**
  - V1, my own reading on the mesh: the duct/tube ends 0.57 to 0.73 mm past the floor's far face all round, on all four passage bodies. It is positive, but thin. The plain duct body's stored record (3.29 mm) is stale: it was built before the fix and reads 0.70 mm on the mesh.
  - V2, default path: unchanged (bit-identical rerun).
  - V2 with walls as air: R_thumb's note E6 is −54.8 c at k_hole 0.938 and −70.7 c at 0.8; A4 is −46.4 c at both (cell 2 mm). This reproduces the stored files exactly.
  - The real instrument's reference does turn the duct's walls into air with its floor.
- **Two counting slips in `2e-extras.md`:**
  - It says nine bodies; I count eight distinct trial bodies in `owner_review/`.
  - It says the bypass twin's capped air is 75.003. That is the air-mesh figure; the final mesh measures 74.973 (−0.04 %, inside the limit).

## 1 · Every trial: checks, control, hash, air, mode, holes

η_w and k_hole are not involved here. "Print" is the diameter cut (k_hole 0.8); "nominal" is the k_hole 1.0 size the pad check also reads. Sources: each `<id>_checks.json`, `cone-neck-checks.json` and `<id>.json`, read by `v_checks.py` and `v_holes.py` (results in `v-checks.json`, `v-holes.json`).

| Trial (control) | Fails (expected? / also on control?) | Hash | Capped air cm³ (final mesh / air mesh) | 1st capped mode × F6 (1.5 / 2.0 mm) | R_thumb print / nominal vs 12 |
|---|---|---|---|---|---|
| `bypass-pocket2-tuned` (`pockets`) | hole_limits[nominal] (expected / yes) | ee4d2058d0a3 | 74.973 / 75.003 | 1.345 / 1.322 | 10.40 / 12.13: nominal over |
| `oot-floor-rthumb-tube-tuned-v638` (`pockets-v638`) | hole_limits[print], hole_limits[nominal] (**unexpected** / no) | 5d6c7fc27fa2 | 63.802 / 63.805 | 1.381 / 1.395 | **13.70 / 14.50: over at both** |
| `oot-floor-rthumb-collar-tuned-v638` (`pockets-v638`) | none (the control fails topology: 2 self-intersections) | 5d6c7fc27fa2 | 63.801 / 63.802 | 1.432 / 1.437 | 9.64 / 11.21: under |
| `oot-floor-rthumb-tube-tubes8-v638` (`oot-floor-rthumb-tube-v638`) | hole_limits[print] and [nominal] (unexpected / yes); inward_tubes, R_pinky 4.38 mm (unexpected / no); hole_layout, sub2 5.80 mm (unexpected / no) | 5d6c7fc27fa2 | 63.849 / 63.848 | 1.358 / 1.391 | 13.82 / 14.63: over at both |
| `bypass-trunk20` (`pockets`) | hole_limits[nominal] (expected / yes) | ee4d2058d0a3 | 74.973 / 75.003 | 1.359 / 1.344 | 10.81 / 12.63 |
| `spencer-ramp30` (`spencer-printable`) | hole_limits[nominal] (expected / yes); cavity_mode_computed **needs_fem** (pass on control) | ee4d2058d0a3 | 75.005 / 75.003 | **1.298 / 1.291** | 10.82 / 12.65 |
| `tubes-mixed` (`pockets`) | hole_limits[nominal] (expected / yes) | ee4d2058d0a3 | 75.025 / 75.023 | 1.388 / 1.383 | 10.72 / 12.52 |
| `eclipse-sheet-tubes-clear` (`eclipse-sheet`) | hole_limits[print], L_pinky 10.52 (unexpected / no); topology, 1 self-intersection (unexpected / no); hole_layout, sub2 4.81 mm (unexpected / no); hole_limits[nominal], R_thumb 12.51 and L_pinky 11.12 (expected / R_thumb yes) | ee4d2058d0a3 | 75.058 / 75.057 | 1.362 / 1.324 | 10.72 / 12.51 |

- **Built hash:** `voicing_hash_built` equals the record on all eight.
- **Expected failures:** none was added. On the 63.8 cm³ bodies, `checks_geo.expected_failure` treats a nominal failure as expected only from 65 cm³, so those bodies report it, rightly, as unexpected.
- **Other holes:**
  - No hole other than R_thumb is over a limit on any body, except L_pinky on `eclipse-sheet-tubes-clear`.
  - The smallest print hole is sub2: 2.04 mm on the duct twin, 2.06 on the collar twin, against the 2.0 mm floor.
  - On `oot-floor-rthumb-tube-tubes8-v638`, L_pinky is 9.34 mm print. Its nominal is close to the 10 mm pad: about 9.95 by my estimate, and the build's check passes it.
- **Nominal diameters:** for every over-limit case I took the build's own check message. My separate estimate (the same conductance at k 1.0 as the print hole at k 0.8, from the kernel's `conductance` / `hole_diameter`) comes out 0.07 mm higher on plain holes: 12.20 against 12.13 on the bypass twin. It ignores the duct's equivalent tube, so it reads 16.26 on the duct twin. No verdict changes, but I could not explain the 0.07 mm.

## 2 · Tuned twins: network rerun

Reruns: `bypass-pocket2-tuned-rerun.json`, `oot-floor-rthumb-tube-tuned-v638-rerun.json`, `oot-floor-rthumb-collar-tuned-v638-rerun.json`; residuals in `v-residuals.json` (`v_residuals.py`). Each is identical to the builder's stored network file (largest difference 0.000 c). Residual = twin minus control, in cents.

| Twin, grid | A4 | B4 | C5 | D5 | E5 | F5 | G5 | A5 | B5 | C6 | D6 | E6 | F6 | Worst B4+ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| bypass 0.8:3 | −2.5 | −2.1 | −1.5 | −2.6 | −3.2 | −4.1 | −3.4 | −2.5 | −3.5 | −3.5 | **−5.9** | −1.7 | −4.5 | **5.85** |
| bypass 0.4:2 | −0.6 | +0.1 | +0.2 | +0.2 | −1.1 | −2.4 | −2.3 | −1.3 | −1.5 | −1.5 | −1.8 | +0.8 | −0.4 | 2.44 |
| duct 0.8:3 | −77.2 | −1.7 | −0.7 | −1.4 | −0.7 | −1.2 | +0.1 | +0.5 | −1.0 | −1.6 | −1.4 | +0.2 | −1.3 | 1.72 |
| duct 0.4:2 | −75.5 | +0.6 | +0.7 | +0.7 | +1.2 | +1.0 | +1.2 | +1.1 | −0.3 | −0.8 | +0.3 | −1.3 | −2.3 | 2.33 |
| collar 0.8:3 | −59.8 | +1.3 | +0.7 | +0.8 | −0.2 | +0.6 | +0.1 | −1.6 | −2.8 | −4.0 | −3.4 | −1.8 | −1.2 | 4.02 |
| collar 0.4:2 | −59.0 | +2.2 | +1.1 | +1.9 | +3.2 | +3.0 | +2.3 | −0.0 | −1.6 | −2.2 | −0.8 | +0.1 | +0.0 | 3.16 |

**A4.** A4 has no hole. On the 63.8 cm³ bodies it stays −75.5 c (duct) and −59.0 c (collar) below `pockets-v638`: the floor lowers the all-closed note.

**Hole diameters, print (mm), untuned → tuned:**

| Hole | bypass-pocket2 | duct (v638) | collar (v638) |
|---|---|---|---|
| sub1 | 2.92 → 2.93 | 2.58 → 3.00 | 2.59 → 2.88 |
| sub2 | 2.11 → 2.12 | 2.11 → 2.04 | 2.11 → 2.06 |
| R_pinky | 3.66 → 3.69 | 3.21 → 3.11 | 3.22 → 3.17 |
| R_ring | 4.27 → 4.40 | 3.75 → 3.71 | 3.75 → 3.71 |
| R_middle | 3.02 → 3.08 | 2.67 → 2.64 | 2.68 → 2.63 |
| R_index | 5.47 → 5.53 | 4.82 → 4.83 | 4.82 → 4.80 |
| L_ring | 6.36 → 6.40 | 5.58 → 5.65 | 5.58 → 5.61 |
| L_middle | 7.52 → 7.61 | 6.58 → 6.83 | 6.59 → 6.82 |
| L_index | 5.23 → 5.35 | 4.59 → 4.73 | 4.60 → 4.79 |
| L_thumb | 8.96 → 9.22 | 7.87 → 8.06 | 7.87 → 7.77 |
| R_thumb | 10.81 → 10.40 | 13.92 → 13.70 | 9.46 → 9.64 |
| L_pinky | 7.75 → 7.86 | 6.64 → 7.24 | 6.80 → 6.79 |

These match the builder's table.

**How the offsets were made.** `tuned_2e_offsets.py` uses offset = old offset − (body − control) on the finer grid, for B4 to F6. I checked the result against the stored untuned networks:

- the bypass and collar offsets are exactly minus the untuned residual;
- the duct's round 2 is exactly round 1 minus round 1's residual (`tuned-round1/`; for example F6: 14.7 + 8.4 = 23.1).

The sign is right, since a flat note gets a positive offset. The kernel re-solves each hole for its own target, so offsets per note are independent in its lumped model, and iterating covers the network's non-linearity. The method is sound.

## 3 · `spencer-ramp30`

- **First capped mode.** I reran `cavity_mode_solver.py` on `..._air_capped.stl`, the file the build passes (`cavity_mode.py`). Results:
  - 1.5 mm grid: 1812.8 Hz = 1.2977 × F6;
  - 2.0 mm grid: 1803.5 Hz = 1.2910;
  - 1.25 mm grid: 1816.1 Hz = 1.3001.

  These agree with the stored file to 0.1 Hz. The verdict sits on the 1.30 screen and depends on the grid, so `needs_fem` is the honest reading. Doc 15's 1.319 is not reproduced.
- **Share of the section blocked.** The build's record says 0.300 / 0.300. I measured it on the capped air mesh: the section at each wall's plane, against `pockets`' section at the same scaled place (the loft scales evenly in 3D; its volume follows scale³). That gives 0.286 (L_thumb) and 0.300 (R_thumb). A second rough way, against the mean section 8 to 10 mm either side, gives 0.30 / 0.32. The same method on `spencer-printable` gives 0.18 / 0.20 against 0.20 recorded (`v-ramp-sections.json`).
- **Crests.**
  - The record's `top_z_mm` is 8.98 (L) / 9.12 (R). This is the "9.0 / 9.1" the builder quotes, but it is a height in the body frame, not a height above the floor.
  - Above the floor, the crests stand 10.9 and 10.0 mm.
  - On the 20 % body: 6.47 / 6.56 in the frame, 8.4 / 7.5 above the floor.
- **Labium.** The record gives 10.96 / 10.53 mm to the labium against the 10 mm keep-out. `voicing_keepouts` passes on the final mesh: 0 of 3000 points within 10 mm are plastic. My own quick reading on the mesh was not clean (it picked up the chamber floor), so I rely on the check.
- **Tracked report.** `addon_checks/chamber-experiments-2026-12-06/...-spencer-ramp30.md` is identical (`cmp`) to the one in `addon_out`.

## 4 · `tubes-mixed`

- **Checks.** Every status matches `pockets` except `inward_tubes`, which passes and is absent on pockets. The only failure is hole_limits[nominal] for R_thumb, expected on both. The same four warnings appear on both.
- **Tubes on the STL.** I followed 12 lines parallel to each hole's axis at the tube wall's mid-radius (exact line/triangle crossings). The solid run is wall + tube:

  | Hole | Solid run (mm) | Record (mm) |
  |---|---|---|
  | sub1 | 9.00–9.14 | chimney 9.17 = wall 3.17 + tube 6 |
  | sub2 | 9.08–9.17 | 9.19 |
  | R_pinky | 8.83–9.20 | 9.22 |
  | R_ring | 10.79–11.18 | 11.19 (8 mm tube) |

  On the axis each tube's inner end is at exactly −6.00 or −8.00 mm from the hole's recorded centre, which is on the inner skin. R_middle and L_pinky have no tube.
- **Clearances.**
  - Tube to tube: at least 7.9 mm.
  - R_pinky to the opposite wall: 6.45 mm on its axis (limit 5).
  - Least sideways air past the tube's first millimetre: sub1 3.8, sub2 4.5, R_pinky 0.95 (by the curved inner skin near the root), R_ring 2.3 mm.
- **sub2's move.** 1.24 mm, against 0.70 on pockets and the 2 mm limit. Its parent R_middle has no tube here, so sub2 does not slide; on tubes6-all it moved 5.5 mm.

## 5 · Tube clearances: `eclipse-sheet-tubes-clear` and the duct with tubes

Method (`v_tube_gaps.py`, `v_tube_profile.py`): from just outside each tube's outer surface, rays go out sideways at 8 depths × 24 angles, and from its end ring rays go straight ahead and at 45°. Each ray reports the air to the next plastic on the as-built body STL. The first millimetre near the root is left out, because there the curved inner skin touches every tube.

| Body, hole | Tube mm | Least side air past 1 mm | Least air from the end ring |
|---|---:|---:|---:|
| eclipse-sheet-tubes-clear sub1 | 6.3 | 1.15 | **1.06** |
| eclipse-sheet-tubes-clear sub2 | 5.7 | 1.58 | 1.24 |
| eclipse-sheet-tubes-clear R_pinky | 8.0 | 1.33 | 1.94 |
| eclipse-sheet-tubes-clear R_ring | 8.0 | 2.44 | 8.24 |
| eclipse-sheet-tubes-clear R_middle | 4.3 | 1.54 | 1.37 |
| eclipse-sheet-tubes-clear L_pinky | 8.0 | 1.60 | 11.5 |
| duct + tubes sub1 | 8.0 | 2.82 | 2.52 |
| duct + tubes sub2 | 6.2 | 1.26 | **1.00** |
| duct + tubes R_pinky | 8.0 | 1.45 | 1.61 |
| duct + tubes R_ring | 8.0 | 2.55 | 7.64 |
| duct + tubes R_middle | 5.8 | 2.75 | 2.61 |
| duct + tubes L_pinky | 8.0 | 2.00 | 2.31 |

- **No tube touches the sheet or the duct.** Rays only sample directions, so the true least distance can be a little smaller: the builder's sub1 0.94, sub2 1.13 and R_middle 1.26 are consistent with mine.
- **Why the checks fail:**
  - On eclipse-sheet-tubes-clear: L_pinky's 8 mm tube grows its bore to 10.52 mm, over the 10 mm pad. sub2 and its parent R_middle both have tubes, so sub2 slides 4.81 mm. The topology failure comes from self-intersections at the neck.
  - On the duct body: R_pinky's 8 mm tube ends 4.38 mm from the opposite wall (limit 5), and sub2 moved 5.80 mm.
- **Self-intersections.** I located them with Blender's BVH overlap test, read-only on the STL (`v_selfint_blender.py`; no build). On eclipse-sheet-tubes-clear: 6 pairs of triangles that share no vertex, all at y −48 to −56 mm, x −2 to −12, z 10–11 (the neck), 50–58 mm from the labium and from every hole. On eclipse-sheet: 0. My count (6) is higher than the build's (1), but they are at the same place; the BVH overlap with zero tolerance probably also counts touching pairs.

## 6 · `bypass-trunk20`

On the body STL (`v_trunk.py`, `v-trunk.json`):

- inside the channel is air;
- the side walls are plastic (18 of 18 points);
- the roof (1.2 mm, about 12.7 mm above the hole's inner end) is plastic over the whole length from s −4 to 14 mm;
- the closed end at s 15.5 is solid from the shell to the roof;
- the mouth is open (air just past it).

R_thumb's centre is at the trunk frame's origin, under the roof. Its axis runs into the chamber (cos 0.994) and the bore is air. So the trunk is closed except at its mouth, and the hole opens inside it.

**Network rerun against `pockets`** (identical to stored): E6 −35.9 c and F6 −37.7 c on the finer grid (−31.8 / −32.8 on the coarse grid). Notes below E6 move up to 5.8 c on the finer grid (G5) and up to 4.6 c on the coarse one, consistent with the builder's "6 cents or less".

**Risk:** the trunk's side walls clear the bore by 0.15 mm by design (0.09 mm recorded, `own_bore_clear_mm`). A print tolerance could close that gap.

## 7 · V1 and V2

**V1 (`passages.py`).**

- *The fix.* When no point round the ring reads the floor, the check now raises an error instead of passing. The new Blender test covers a duct buried on one side past a cup, and a floor that is only a strip over the axis. I did not run it: Blender suites were off limits.
- *My reading on the mesh* (`v_ring.py`, `v-ring.json`). I read the floor on the body STL along 72 lines at the passage's outer radius + 0.15 mm, counting only solid runs under 3 mm thick:

  | Body | Least clearance (+0.15 / +0.5 mm) | Stored record |
  |---|---|---|
  | duct `oot-floor-rthumb-tube-v638` | **0.70** / 0.63 | 3.29 (pre-fix, no ring points; **stale**) |
  | narrow tube | 0.67 / 0.59 | 1.07 |
  | duct twin | 0.73 / 0.66 | 0.76 |
  | duct + tubes | 0.64 / 0.57 | 0.67 |

  Every passage clears the floor all round, by about 0.6–0.7 mm on its high side.
- *Limit of the fix.* It refuses only zero readings; a ring with a few readings still passes. On the ducts, 6 to 10 of 72 lines pass the floor's edge and meet the roof. That is legitimate, but no minimum coverage is enforced.

**V2 (`--walls-as-air`, `sheet_as_air(passage_walls=…)`).**

- *Default path unchanged.* I reran `chamber_floor_equal_analysis.py oot-floor-rthumb-tube-v638 0.938` without the flag. Against the stored `floor-equal-oot-floor-rthumb-tube-v638.json` the largest difference is 0.0000 c on every k and cell. The change only adds fields to `load_body` and a guarded branch.
- *With the flag* (identical to the stored `...-walls-removed.json`). Each figure is body with floor against body with floor and walls removed:

  | k_hole, cell | A4 | E6 (R_thumb) | F6 | Default E6 |
  |---|---:|---:|---:|---:|
  | 0.938, 2 mm | −46.4 | −54.8 | −53.8 | −13.1 |
  | 0.938, 3 mm | −48.1 | −54.1 | | |
  | 0.8, 2 mm | −46.4 | −70.7 | −70.5 | −18.7 |
  | 0.8, 3 mm | −48.1 | −70.0 | | |

  The default path's A4 is −50.7 at both k (cell 2 mm).
- *Is this what the real instrument's reference does?* Yes. `analyze_model.stage2` (ECAN3) turns the *free walls* into air: wall voxels deeper than shell thickness + 0.4 mm from the outside air, minus components near the window, minus components within 1.5 mm of a hole's bore. The OoT's duct is twice the hole's area, so its walls stand more than 1.5 mm off the bore and belong to the floor's free-wall component. `tools/ecan_tube_study.py` says the duct's walls "are the floor sheet". Its cut picture `oot_R_thumb_cuts.png` shows them red (free) down to the shell.
- *Two small differences.* The reference keeps the first shell thickness + 0.4 mm as shell, where V2 starts 0.5 mm past the hole's inner end. V2's cylinder can also take shell plastic (its own `shortcut:` note). Both remove the free duct wall.

## 8 · Blends

`blend-cmp.txt`: there are 17 blends in `owner_review/`. All 17 have an original in `addon_out/<id>/` and are byte-identical (`cmp`). None is older than its original; copies are 0–7 s newer. The eight 2e trials are all among them.

## 9 · Forbidden files, then the claims

`git diff aeae2a79~1 aeae2a79` touches no file under presets, `params/`, `kernel/` or `checks_geo.py`. The commit changes only `passages.py` (V1), the Blender test, the two network tools (V2), `prototype_cone_neck.py` (trial keys and offsets) and reports. The trial dicts are copies: no base trial is edited in place, so moving the `-tuned` line leaves `eclipse-sheet-tuned` and `oot-floor-tuned` unchanged. `addon_checks/night-2026-12-08/2e-extras.md/.json` is identical to the copy in `addon_out`.

**Claims in `2e-extras.md` against mine:**

| Claim | Mine | Status |
|---|---|---|
| Nine bodies built under 2e, all nine with blends in `owner_review/` | Eight distinct trial bodies, all exported, all blends identical in `owner_review/`. The duct twin's round-1 blend is only in `tuned-round1/` | differs (count) |
| Tuned twins within 5 c from B4 up, finer grid: 2.4 / 2.3 / 3.2 | 2.44 / 2.33 / 3.16; the coarse grid misses at D6 −5.85 on the bypass twin (the builder's notes say so) | reproduced |
| A4 −75.5 (duct), −59.0 (collar) | −75.5 / −59.0 | reproduced |
| R_thumb: bypass 12.13 / 10.40, duct 14.50 / 13.70, collar 11.21 / 9.64 | Print sizes identical. Nominal from the build's check where over; collar under by the check (my estimate 11.27) | reproduced |
| No other hole over a limit (twins) | none | reproduced |
| Hole tables before → after (print) | identical | reproduced |
| E2 retry: inward_tubes R_pinky, hole_layout sub2, hole_limits R_thumb 14.63 / 13.82 | same; R_pinky 4.38 mm, sub2 5.80 mm | reproduced |
| E2: tubes move every note by ≤ 5.4 c against the plain duct (finer grid) | 5.4 (D6) on the finer grid; 6.6 (F5) on the coarse grid | reproduced (finer grid only) |
| E2 try 1: sub2's tube ran into the duct's outlet | not checked (try 1's STL was not kept) | could not reproduce |
| trunk20: no unexpected failure; E6 −35.9, F6 −37.7 | same; trunk closed but for its mouth, hole inside it | reproduced |
| trunk20 capped mode 1.36 | 1.359 | reproduced |
| ramp30: 1813 Hz = 1.298, needs FEM; 2 mm 1.291 | 1812.8 Hz, 1.2977 / 1.2910; 1.3001 at 1.25 mm | reproduced (and grid-sensitive) |
| ramp30 crests 9.0 / 9.1 mm | These are crest heights in the body frame; above the floor 10.9 / 10.0 | reproduced, wording ambiguous |
| ramp30 clearance to labium 11.0 / 10.5; keep-out passes | record and check agree; my own mesh reading not clean | reproduced from the record, not measured independently |
| ramp30 network vs pockets: A4 −25.8, C5 −20.8, D6 −20.1, F6 −19.0 | identical | reproduced |
| ramp30 report copied to addon_checks | identical | reproduced |
| tubes-mixed passes every check pockets passes; lengths 6/6/6/8; bores 4.45/3.31/5.45/6.70; R_pinky 6.5 mm from opposite wall; tube to tube 7.9 | same; tubes found on the STL at those lengths | reproduced |
| tubes-mixed within 2.5 c of pockets | 2.5 (B5) finer grid; 2.4 coarse | reproduced |
| eclipse-sheet-tubes-clear: three failures (L_pinky 10.52, sub2 4.81, 1 self-intersection at the neck) | same failures; at the neck I find 6 touching pairs (the build counts 1), none near a tube | reproduced (count differs) |
| eclipse: end gaps sub1 0.94, sub2 1.13, R_middle 1.26, L_pinky 1.98, R_ring 3.72 | Sampled rays: 1.06 / 1.24 / 1.37 from the end. L_pinky's least air is 1.6 sideways, R_ring's 2.4 sideways | consistent |
| eclipse: R_pinky 5.0 mm from the opposite wall | 5.014 mm, 0.014 mm over the limit | reproduced |
| eclipse within 5.4 c of eclipse-sheet | 5.4 (F5) finer, 5.2 coarse | reproduced |
| Hash on every body | same | reproduced |
| Capped air (table) 75.003 etc. | Air-mesh figures; the final mesh reads 74.973 on the bypass twin and trunk20 (−0.04 %) | reproduced (different field) |
| Capped mode per trial (1.35 / 1.38 / 1.43 / 1.36 / 1.36 / 1.30 / 1.39 / 1.36) | same at 1.5 mm | reproduced |
| E5 hanging surfaces | not checked | could not reproduce (time) |

## Wrong or at risk

1. **`bypass-pocket2-tuned` misses 5 c on the coarse grid (D6 −5.85).** "Within 5 c" holds on the finer grid only.
2. **`spencer-ramp30`'s mode straddles the 1.30 screen** depending on the grid (1.291 to 1.300). Only a finer FEM can settle it.
3. **The duct twin's R_thumb (13.70 / 14.50) breaks the pad limit at both sizes.** This is a real, unexpected failure.
4. **All four passage bodies end only 0.6–0.7 mm past the floor all round.** The plain duct body's stored record (3.29 mm) is stale.
5. **Thin passes:**
   - eclipse-sheet-tubes-clear's R_pinky tube is 0.014 mm inside the 5 mm opposite-wall limit;
   - its sub1 end has about 1 mm of air to the sheet;
   - on the duct body, sub2's end has 1.0 mm to the next plastic;
   - trunk20's walls clear the bore by 0.09 mm.
6. **V1 refuses only an empty ring.** A ring with very few readings still passes.

## Not checked

- The Blender test suites (off limits); the V1 test was read, not run.
- E2 try 1's geometry (its STL was not kept).
- The print-pose hanging figures.
- The wall-to-labium distance measured independently.
- Why my nominal estimate is 0.07 mm above the build's on plain holes.

## Files (all under `addon_out/night-2026-12-08/verify/`)

- **Scripts:** `v_checks.py`, `v_holes.py`, `v_residuals.py`, `v_tubes.py`, `v_tube_gaps.py`, `v_tube_profile.py`, `v_ring.py`, `v_trunk.py`, `v_ramp_sections.py`, `v_selfint_blender.py` (read-only Blender BVH on an STL).
- **Results:** `v-*.json`, `blend-cmp.txt`, network reruns `*-rerun.json`, floor reruns `floor-equal-duct-*-rerun.json`, `spencer-ramp30-mode-rerun.json`, logs `log-*.txt`.
