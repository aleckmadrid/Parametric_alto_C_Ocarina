# Verify 2f · two shorter ducts on the right thumb (independent check, 2026-12-08)

I checked commit fb060543's code and the output files only. I did not run Blender or any test suite, and changed nothing outside this folder. Every pitch figure comes from the uncalibrated cell network. Nothing here has been printed. The trial voicing `5d6c7fc27fa2` has never been measured.

Names: **E7** = `oot-floor-rthumb-duct-near-v638` (dipped floor plus duct, base `oot-floor-v638`). **E8** = `oot-floor-thin-rthumb-tube-v638` (duct on the thinner body, base `oot-floor-thin-v638`). **First duct** = `oot-floor-rthumb-tube-v638`. k_hole is the hole end correction: 0.938 was fitted to the real instrument, 0.8 is what the kernel sizes our holes with. Only a print can measure it.

## Result first

- **Both bodies are built and exported. Their checks are as the builder says.** E7 fails only `hole_limits` (print and nominal); its base passes. E8 fails `hole_limits` (its base passes) and `voicing_keepouts`. The `voicing_keepouts` failure is the base's own: the same 4432 flare points and the same message. Hash `5d6c7fc27fa2` (built = expected), capped air 63.805 / 63.801 cm³, genus 14 with no self-intersections on both.
- **Shortening the duct barely moves R_thumb.** It is 14.11 / 13.12 mm (E7) and 14.39 / 13.47 mm (E8), nominal / print, against 14.75 / 13.92 for the first duct. All are over the 12 mm pad. I reran the kernel: even a 12 mm duct still asks for 13.64 mm nominal.
- **Both ducts are built as intended.** Each is round, with a 0.9 mm wall, the length asked, closed round its sides and joined to the floor with no gap. Each is sealed from the window side: with its outlet plugged, the duct's air is an island. Each opens on the finger side.
  - E7's outlet sits in the dip's funnel. On the bulb side the dipped floor rises 0.45 mm *above* the outlet 2 mm outside the wall.
  - Least margin past the floor at the wall: 0.80 mm (E7) and 1.00 mm (E8). The builder's 72-point ring gives 0.96 and 1.09. The margin is positive either way.
- **The floor test: my table matches the stored files.** I reran one case in each convention and got the stored JSON back to 2e-12.
  - **E8 is nearest the real R_thumb only at k_hole 0.938.** Floor and duct walls as air: E8 −67 / −71 against the real −71 / −70 (2 mm / 3 mm cells).
  - **At k_hole 0.8 the first duct is nearest**: −71 / −70 against E8's −84 / −88. The builder's table shows both numbers, but the headline does not say the verdict flips.
  - **E7 is the worst of the three on R_thumb**: −26 / −24 with the walls as air, and only −2 / −6 with the walls kept. On A4 it overshoots to −68.
- **E7 is the only trial whose free length below the floor matches the real one** (my reading: 8.9 mm median, 7.8 to 10.8, against the real 9.6). Its pitch steps match the real one worst. **So free length is not what drives the R_thumb step.**
- **E8 is not a candidate as built. It is a study direction.**
  - It inherits the thin body's `voicing_keepouts` failure.
  - Its capped mode is 1.23 × F6, below the 1.30 screen (status `needs_fem`; the base has 1.26).
  - Its R_thumb hole is 14.4 mm.
  - Half its A4 and sub-hole "match" is the thin body itself, not the duct. On R_thumb the two bases are equal (+18 c), so the R_thumb comparison is fair.
- **Not reported by the builder:** E7's dip moves about 2.4 to 3.3 cm³ of air from the window side to the finger side, compared with the first duct. It also narrows the window side 30 to 43 % well away from the duct (x 12 to 14 and 34 to 38). The record's `finger_side_share` of 0.43 is from before the dip.

## 1. Bodies, checks, air, mode

| Body | Fails (`cone-neck-checks.json`) | Also on its base? | Hash built / expected | Capped air cm³ | Capped mode × F6 (1.5 / 2 mm grid) | Genus |
|---|---|---|---|---:|---|---:|
| oot-floor-v638 (base) | none | | 5d6c7fc27fa2 / same | 63.802 | 1.450 / 1.451 pass | 13 |
| first duct | hole_limits[print], [nominal] | no | same | 63.806 | 1.383 / 1.403 pass | 14 |
| **E7** | hole_limits[print] (13.12), [nominal] (14.11) | no | same | 63.805 | **1.399** / 1.408 pass | 14 |
| oot-floor-thin-v638 (base) | voicing_keepouts | | same | 63.800 | 1.264 / 1.264 **needs_fem** | 13 |
| **E8** | hole_limits[print] (13.47), [nominal] (14.39), voicing_keepouts | no, no, **yes** (identical message) | same | 63.801 | **1.232** / 1.237 **needs_fem** | 14 |

- The two new bodies have the same 39 checks as their bases. Nothing is marked expected (`expected: false` throughout), and no limit was changed.
- `cavity_mode_c2L` (information only): 1.01 on the standard body and 0.87 on the thin one. Base and trial agree.
- Air: E7 is +0.008 % off target and E8 +0.002 %. The duct and the dip are cut inside the volume solve's `cut()`, and the measured air shows it: it is on target.

## 2. Kernel sizes (my rerun of `presets.size_body`, the build's own call; `v2f_kernel.py`)

| Duct | R_thumb nominal / print mm | chimney mm | over 12? |
|---|---|---:|---|
| none (base) | 11.00 / 9.46 | 1.99 | no |
| 12.0 mm (asked by the builder) | 13.64 / 12.56 | 7.99 | yes |
| 15.5 mm, E7 | 14.11 / 13.12 | 9.74 | yes |
| 18.0 mm on the thin base, E8 | 14.39 / 13.47 | 11.00 | yes |
| 22.0 mm, first duct | 14.75 / 13.92 | 12.99 | yes |

Each chimney is the wall plus half the duct's length (for E7, 1.99 + 7.75). The built bore of each duct is the print hole × √2: 18.56 and 19.05 mm, as recorded and as measured (section 3). The duct's air counts twice in the kernel (the `shortcut:` note says so): about 4.0 cm³ on E7 and 5.0 on E8 (6.3 % and 7.8 % of V0), measured as the sealed island in section 3.

## 3. The ducts, measured on the exported body, capped air and floor solid (0.15 mm voxels; `v2f_passage.py`, `v2f_farface.py`)

s = mm inward from the record's inner end along R_thumb's axis; r = radius from the axis; θ = 0 toward +x (the tail), 90° toward the floor's free edge.

| | Real OoT (1a.md) | First duct | E7 | E8 |
|---|---|---|---|---|
| Bore (inner diameter) | lens 21.4 × 16.7 | 19.75 (r 9.75 to 9.95) | **18.6** (r 9.2 to 9.4) | **19.1** (r 9.45 to 9.65) |
| Wall | 0.72 (0.9 by the verifier) | 0.90 (0.75 min) | 0.90 (0.75 min) | 0.90 (0.75 min) |
| End, from the inner end | 12.0 rim to outlet | 22.0 | 15.45 (15.40 to 15.55) | 17.95 (17.90 to 18.05) |
| Closed round | yes | s −1 to the end, 0 open directions | the same | the same |
| Leaves the shell at s (min / median / max) | | 3.1 / 3.6 / 6.05 | 2.5 / 2.85 / 5.85 | 2.75 / 3.1 / 5.2 |
| Free, shell to outlet (median) | **9.6** (shell to outlet; the outlet is at the floor) | 18.4 | 12.65 | 14.85 |
| Free below the floor (median, range) | 9.6 | 15.0 (13.4 to 16.45) | **8.9 (7.8 to 10.75)** | 11.7 (10.85 to 13.05) |
| Stub past the floor's far face | 0 | 0.6 to 4.1 | 0.6 to 3.95 | 1.0 to 2.8 |
| Least margin past the floor, at 0.15 / 0.6 / 1.0 / 2.0 mm outside the wall | | 0.65 / 0.60 / 0.60 / 0.35 | **0.80 / 0.60 / 0.25 / −0.45** (θ 195°, bulb side) | 1.00 / 1.00 / 0.95 / 0.75 |
| Floor beside the duct | | 62 of 72 directions; none at θ 60 to 105° (free edge) | 62 of 72; none at θ 60 to 105° | **72 of 72** |
| Joined, no ring gap | | all 62 | all 62 | all 72 |
| Hole bore clear | | yes | yes | yes |
| Sealed from the window side (outlet plugged) | yes (by air paths) | yes, island 6.5 cm³ | yes, island 4.0 cm³ | yes, island 5.0 cm³ |
| Open through the outlet | finger side | yes | yes | yes |
| Clear beyond the outlet: axis / at r ≈ bore − 0.3 | 12.5 to the finger face | 10.3 / 7.4 to 11.75 | **16.85** / 14.25 to 18.25 | **7.6** / 6.1 to 8.55 |

- **E7 dip.** It is flat only 3 mm past the hole's edge (`DIP_RIM_MM`) and then rises at 0.6. The duct's wall stands 3.6 mm past the hole's edge, so the duct goes through the *slope*. On the bulb side the floor 2 mm outside the wall is 0.45 mm higher than the duct's end. The outlet is still open: 14 to 18 mm clear along the axis. But it sits in a shallow moat. This also explains why "about half as long" (11 mm) could not be reached. The floor at the duct's ring is 14.5 to 14.65 mm from the inner end, and the builder says the same.
- The build's own ring check recorded 33 of 36 points and 1.07 mm on E7. The builder's 72-point recheck gives 0.96, and I get 0.80 at 0.15 mm outside the wall. All are positive. On a dipped floor the margin depends on the radius it is read at.
- **Window side's cross-section under the floor** (the y-z plane; floor columns from `_sheet.stl`; the duct's own columns count as "no floor"; 0.25 mm voxels; `v2f_section.py`):

  | x mm | base | first duct | E7 | thin base | E8 |
  |---:|---:|---:|---:|---:|---:|
  | 12 | 405 | 404 | **284 (−30 %)** | 363 | 362 |
  | 20 | 434 | 95 | 70 | 397 | 141 |
  | 24 | 441 | 73 (−83 %) | **44 (−90 %)** | 411 | 109 (−73 %) |
  | 26 | 429 | 72 (−83 %) | 43 (−90 %) | 405 | **106 (−74 %)** |
  | 30 | 381 | 98 | 56 | 365 | 129 |
  | 38 | 257 | 258 | **162 (−37 %)** | 269 | 266 |

  Totals, under the floor / over it (cm³): base 26.6 / 20.3; first duct 20.9 / 16.6; E7 18.5 / 19.9; thin base 25.7 / 19.6; E8 21.2 / 16.9.

  E7's dip spans roughly 40 mm across. That is an estimate: a 7.2 mm drop at a slope of 0.6, plus the 3 mm rim, plus the hole. It takes window-side section where no duct stands, and it moves air to the finger side: about −2.4 / +3.3 cm³ against the first duct.

## 4. The floor test, hole by hole (`v2f_floor_table.py` → `v2f-floor-table.json`)

Steps in cents, floor present minus floor removed, 2 mm cells / 3 mm cells. "Kept" = only the floor becomes air. "Walls" = the duct's wall becomes air too, as in the real instrument's stored reference. The real figures use its own fitted k_hole (0.934 to 0.938). Next resonance = second closed mode / F6 (2 mm cells).

k_hole 0.938:

| | A4 | sub1 | sub2 | L_index | L_thumb | R_thumb | next |
|---|---:|---:|---:|---:|---:|---:|---:|
| real OoT | −50.4 / −50.5 | −28.9 / −27.7 | −16.6 / −15.7 | −28.6 / −28.5 | +0.7 / +0.2 | −71.0 / −69.5 | 1.065 |
| base | −15.7 / −16.5 | +6.1 / +5.1 | +9.4 / +8.5 | −6.0 / −6.0 | +0.6 / +0.5 | +17.9 / +17.7 | 1.494 |
| thin base | −33.0 / −35.0 | −0.7 / −2.3 | +4.1 / +2.8 | −7.7 / −11.9 | −2.6 / −5.2 | +18.2 / +17.7 | 1.298 |
| first duct, kept | −50.7 / −52.0 | −22.7 / −23.9 | −14.5 / −15.7 | +9.9 / +8.7 | +9.2 / +9.1 | −13.1 / −15.7 | 1.307 |
| first duct, walls | −46.4 / −48.1 | −19.5 / −21.5 | −7.4 / −8.8 | +24.6 / +24.6 | +21.4 / +21.9 | −54.8 / −54.1 | 1.307 |
| E7, kept | −73.9 / −75.4 | −42.8 / −44.6 | −30.8 / −32.2 | +16.8 / +16.6 | +12.9 / +12.0 | −1.6 / −5.7 | 1.337 |
| E7, walls | −67.8 / −68.5 | −37.2 / −38.1 | −23.6 / −24.2 | +27.3 / +28.0 | +23.0 / +23.0 | −26.3 / −24.3 | 1.337 |
| E8, kept | −71.2 / −72.9 | −31.9 / −33.5 | −22.1 / −23.3 | +7.5 / +5.2 | +6.7 / +5.6 | −24.6 / −30.6 | 1.192 |
| E8, walls | −68.3 / −68.8 | −30.6 / −31.0 | −17.3 / −17.5 | +18.3 / +17.1 | +13.7 / +13.4 | **−67.3 / −70.6** | 1.192 |

k_hole 0.8, R_thumb (A4 does not depend on k_hole): first duct kept −18.7 / −21.6, walls **−70.7 / −70.0**; E7 kept −5.8 / −10.5, walls −36.9 / −34.8; E8 kept −32.0 / −38.9, walls **−84.1 / −88.2**. The bases are +17.4 (standard) and +17.2 (thin).

**Consistency.**
- My reruns (`v2f-floor-duct-near-default-rerun.json`, E7 kept; `v2f-floor-thin-duct-walls-rerun.json`, E8 walls) match the stored files to 2.3e-12 in every value.
- The two bases give the same figures in both conventions (1e-12): they have no passage.
- The thin base in the 2f files equals 2d's `floor-equal-thin.json` (2e-12).

**Nearest to the real instrument**, mean of the two cells, |ours − real|:

| | kept, k 0.938 | kept, k 0.8 | walls, k 0.938 | walls, k 0.8 | sensitive? |
|---|---|---|---|---|---|
| R_thumb | E8 (43 off) | E8 (35) | E8 (1.3) | **first duct (0.1)**, E8 16 | **to k_hole, in the reference's convention** |
| A4 | first duct (0.9) | same | first duct (3.2) | same | no |
| sub1 | E8 (4.4; first 5.0) | E8 | E8 | E8 | no (marginal when kept) |
| sub2 | **first duct (1.1)** | first duct | **E8 (1.3)** | E8 | **to the convention** |
| L_index | thin base (19); every duct the wrong way (+5 to +28) | thin base | thin base | thin base | no; no duct trial is near |
| L_thumb | base (0.1) | base / E8 tie (3.5) | base | base | no |
| next resonance | E8 (1.19 against 1.07) | same | same | same | no |

**The duct's own effect, trial minus its own base** (mean of cells, k 0.938, kept / walls): what the real asks of a duct on these bases is about −88 c at R_thumb.

| | A4 | sub1 | sub2 | L_index | R_thumb | next |
|---|---:|---:|---:|---:|---:|---:|
| first duct | −35 / −31 | −29 / −26 | −24 / −17 | +15 / +31 | −32 / −72 | −0.19 |
| E7 | −59 / −52 | −49 / −43 | −40 / −33 | +23 / +34 | −21 / −43 | −0.16 |
| E8 | −38 / −35 | −31 / −29 | −26 / −21 | +16 / +28 | −46 / −87 | −0.11 |

## 5. Is the thin-body comparison fair?

- **On R_thumb, yes.** Both bases give +18 c, so E8's larger step (−46 / −87 against the first duct's −32 / −72) is the duct's own. It comes with a 4 mm shorter duct and a floor 3.6 mm lower.
- **On A4, the sub-holes and the next resonance, only in part.** The thin body alone already moves A4 by −17 c, sub1 by −7, and the next resonance from 1.49 to 1.30. E8's "sub1 and sub2 match" and its A4 overshoot are partly the thin body. The duct's own A4 effect (−38) is about the first duct's (−35). Each trial should be read against its own base, as in the table above.
- **As a candidate, no.**
  - E8 fails `voicing_keepouts`. Plastic stands up to 90° steep and 4.2 mm high inside the window's outside 45° flare. That is a voicing problem of the thin body, not of the duct.
  - Its capped first mode is 1.23 × F6, below the 1.30 screen. The kernel's c/(2L) estimate is 0.87 × F6. A FEM check of the top notes would be required.
  - With the hole limit added, E8 carries three independent failures. It shows a direction (a lower floor, a shorter duct, a stronger R_thumb step), not a body to build.

## 6. Code review (read only)

- **Default untouched.** Without `sheet_passages`, `specs_of` returns `{}` and `dips_of({})` returns `()`, as the old inline expression did. A `near` passage gives the same `(name, gap)` pairs as before, now as float.
- **`dip_mm` is general.** It works on any duct, on any hole, on a body with a sheet. It goes through the same `cut_sheet` dips as `near`, including the refusal for a dip without `follow`.
- **Refusals are sound.**
  - `dip_mm` on `near` or `tube` is refused ("does not know"). So are zero, a negative value and NaN ("must be positive"). `None` is allowed through `OPTIONAL`.
  - The retry rule worked: try 1 (14.5 mm) was refused by the build's own ring check ("ends 0.02 mm inside the sheet at its outer radius"), the check that verify-2b found could pass unread.
- **The test is meaningful but narrow.** It checks that a dipped duct yields one dip, that a plain duct yields none, and that zero is refused. Nothing tests the dipped duct end-to-end in a build; the E7 build itself is the evidence (`dips: R_thumb gap 4.0`, genus 14).
- **Hash.** Dips and passages change only the chamber and holes, so they stay out of the voicing hash, consistent with `passages.py`'s rule. Built = expected on both.
- **Forbidden files.** fb060543 touches only `passages.py`, `body.py` (one line), `tests/blender/test_shell_edit.py`, `tools/prototype_cone_neck.py` and two report files. No preset, `params/`, `kernel/` or `checks_geo` file changed in it or in the two later commits (those touch only docs and prompts). The working tree is clean.
- Cosmetic: the `-tuned` line in `prototype_cone_neck.py` lost its space after `:`.
- Risk, not a bug: `DIP_RIM_MM` (3 mm flat) was made for a 9.5 mm hole with no duct. With a 13 mm hole and a duct of 10.2 mm outer radius, the duct stands on the slope (section 3).

## 7. Blends

- Both review blends exist in `addon_out/…/` and are byte-identical to the copies in `owner_review/` (`cmp`).
- Both hold "R_thumb passage, cut along the body" and "… cut across the body". I read the object names from the decompressed file.
- E8's lean pose is 28° (object name), E7's 24°.
- I did not open Blender, so the orientation (neck +Z, finger holes −Y) was not checked numerically. The review code path did not change in this commit, and verify-2b confirmed that orientation on a blend from the same code.
- I looked at E7's across-cut picture. The duct fills most of the thumb side, with the dipped floor running down to it.

## 8. Hanging surface (my measure: faces in the duct's wall cylinder, the same convention as verify-2b; `v2f_hang.py`)

Added over the base in the same region, upright / leant 24.1°: E7 +330 / +314 mm², E8 +430 / +440, first duct +559 / +546. The builder's whole-interior differences are +346 / +340 (E7), +426 / +442 (E8) and +548 / +542 (first). They agree. The surfaces are inside a closed body and unsupported. Not checked in a slicer.

## 9. Claims in `2f-short-ducts.md` (identical in `addon_out/` and `addon_checks/`)

| Claim | Verdict |
|---|---|
| Both built and exported, blends in `owner_review/` | reproduced (cmp identical, passage cuts present) |
| E7 retry: 14.5 mm ended 0.02 mm inside the dipped floor | reproduced (try-1 log) |
| R_thumb 14.11 / 13.12 (E7), 14.39 / 13.47 (E8), 14.75 / 13.92; −0.64 / −0.36 mm | reproduced (kernel rerun) |
| "Asked at 12 mm, it still wants 13.64 mm nominal" | reproduced (13.64 / 12.56) |
| Kernel counts the duct's air twice | reproduced (4.0 / 5.0 cm³ islands) |
| Free length median 18.5 / 12.8 / 15.0, ranges 16.0–18.9 / 9.7–13.0 / 12.8–15.2 | reproduced as shell-to-outlet (mine 18.4 / 12.65 / 14.85), the real 9.6's own definition. **Not said:** below the floor, E7 is 8.9 (7.8 to 10.75), at the real figure, yet its R_thumb step is the weakest |
| E7's floor 11.5 mm from the inner end on the axis (collar 10.8) | consistent with the build record (11.52); the axis floor is cut away inside the duct, so not measurable on the mesh |
| Window-side section 435 → 72 (84 %), 435 → 42 (90 %), 406 → 106 (74 %) | reproduced (441 / 429 → 73 / 72; → 44 / 43; 411 / 405 → 109 / 106). **Not said:** E7's dip also takes 30 to 43 % far from the duct and moves about 3 cm³ to the finger side |
| Floor-test tables, both conventions, both k | reproduced to the rounding; reran one case per convention, identical |
| "E8 comes closest to the real R_thumb figure" | **differs in part:** true at k 0.938 in both conventions. At k 0.8 with the walls as air (the reference's convention), the first duct is exact (−71 / −70) and E8 overshoots (−84 / −88) |
| "Its sub1 and sub2 match too, but A4 overshoots" | reproduced with the walls as air. With the walls kept, the first duct is nearer on sub2. Part of the match is the thin body itself (section 5) |
| E7 weakens R_thumb and overshoots A4 | reproduced (−26 / −24 walls; A4 −68) |
| L_index the wrong way on all three | reproduced (+17 to +28 with walls, +5 to +17 kept; real −29) |
| Next resonance 1.19 / 1.34 / 1.31, real 1.06 | reproduced (1.192 / 1.337 / 1.307; real 1.065) |
| `hole_limits` fails on both, not on the bases; E8's `voicing_keepouts` is the base's own | reproduced (identical message) |
| Capped mode 1.23 (needs FEM, base 1.26), E7 1.40 pass; genus 14 | reproduced |
| Hanging 591 / 576, 669 / 665, 793 / 778; bases 245 / 236, 243 / 223 | reproduced as differences over the base (my duct-region figures) |
| Clears the floor by 0.96 (E7) / 1.09 (E8) all round, 3.2 / 2.9 on the axis | differs slightly: 0.80 / 1.00 at 0.15 mm outside the wall on 0.15 mm voxels. On E7 the floor rises above the outlet 2 mm out (−0.45 mm). The axis figures are the build's rays, not measurable (floor cut away) |
| Inner d 18.56 / 19.05; outlet to roof 16.7 / 7.6 | reproduced (18.6 / 19.1; 16.85 / 7.6) |
| Result table: first duct's sub1 / sub2 shown as "–" | omission: walls −20 / −7 (2 mm, k 0.938), further from the real than E8 |
| `dip_mm`: code only, out of the hash, one test | reproduced (section 6) |
| Base rows from 2d's file equal the new runs | reproduced (2e-12) |
| Commit title "the thin body's duct is closest to the real right thumb" | true at k 0.938 only (see above) |

## Wrong or risky

1. **The "closest on R_thumb" headline depends on k_hole.** In the reference's convention, k 0.8 gives the first duct, not E8. Both numbers are in the builder's table, but the conclusion does not say this.
2. **E8 cannot be a candidate as built.** Its failures are the thin body's voicing flare, a capped mode of 1.23 × F6 below the 1.30 screen, and a 14.4 mm hole. Its A4 and sub-hole "match" is half the thin body.
3. **E7's dip goes beyond the duct.** It moves about 3 cm³ of air across the floor, and the record's finger share (0.43) is from before the dip. It narrows the window side far from the duct, and its outlet sits on the dip's slope in a shallow moat (floor 0.45 mm above the rim 2 mm out).
4. **Free length does not explain the R_thumb step.** E7 has the real free length below the floor and the weakest step. The mechanism is still not understood.
5. **No duct of any length clears the 12 mm pad** in the kernel's model (12 mm → 13.64 nominal). The model is a plain series inertance with the duct's air counted twice, and only a print can settle it.

Not checked: orientation of the blends in Blender (no Blender), slicer behaviour, the Blender and installed-extension test suites (not run, as instructed), and any geodesic air paths for the new ducts (my sealing test is voxel connectivity with the outlet plugged). Scripts and JSON for every figure are in this folder (`v2f_*.py`, `v2f*.json`, `v2f_*.log`).
