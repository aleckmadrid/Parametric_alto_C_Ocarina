# Verify 2c: the volume bypass on the right thumb (night of 2026-12-08)

An independent check of commit 061cc5a0 (`chamber_bypass`, trials `bypass-pocket2` and `bypass-trunk35`), made from the code and the output files. Nothing was rebuilt in Blender. No Blender test was run. Nothing has been printed or measured. Every network figure is the uncalibrated ECAN3 cell network's; only differences against the control `pockets` mean anything.

My own scripts and numbers are in this folder: `verify_2c.py` → `verify-2c-numbers.json` (log `verify_2c.log`), `wall_edt.py` → `wall-edt.json`, `trunk_leak2.py`, `thin_spot.py`, and the network rerun `bypass-pocket2-rerun.json/.log`. In `verify-2c-numbers.json`, ignore `wall_runs_mm`: that crude run count picks up corner grazes. Read `wall-edt.json` for wall thickness instead.

## Result first

- **The work is sound and the report is mostly right.** Both bodies are built and exported, with hash `ee4d2058d0a3` and air 75.003 cm³. Every check has the same status as on `pockets`. The only failure is the declared `hole_limits[nominal]`, and `pockets` has it too. The pocket is closed except for its 4 × 3 mm slot. It holds 1.90 cm³ of air and its slot is 12.0 mm². The trunk is closed except for its mouth, and R_thumb's bore opens inside it at the mouth. Every wall is 1.2 mm thick and joined to the chamber wall. R_thumb's bore is fully clear. The network rerun matches the stored JSON to 4e-12 Hz.
- **The outside of the body is not bigger. The cost is paid inside instead, and the report leaves this out.** The bounding box is identical to 0.01 mm: 137.84 × 88.86 × 40.12 mm on all three bodies. The plastic volume is the same to 0.0003 cm³ (69.127 cm³). The shell's outside is fixed, so the bigger loft thins the shell from inside:
  - the walls at the finger holes are thinner: up to 3.42 mm on `pockets`, 3.24 mm with the pocket and 3.15 mm with the trunk; the median plain wall goes 4.96 → 4.87 → 4.80 mm;
  - the kernel makes every finger hole smaller to match: L_middle 7.62 → 7.52 → 7.47 mm, R_pinky 3.74 → 3.66 → 3.62 mm, sub2 2.16 → 2.11 → 2.09 mm (print sizes). sub2 moves closer to the 2.0 mm print floor.
- **The thinnest-plastic figure dropped, and the report does not mention it.** The `wall_thickness` check gives the thinnest plastic of the finished body as 0.71 mm with the pocket and 1.06 mm with the trunk, against 1.91 mm on `pockets`. That is under the printable 0.8 mm for the pocket body. The check passes only because its limit is 0.4 mm. I looked at both points: each is on a convex top corner of the box, where the plastic within 1 mm is 1.30 mm (pocket) and 1.16 mm (trunk) thick. So it is very likely the ray probe cutting across a sharp corner, not a thin wall. It should still be said.
- **The E6 figures depend on a model choice.** The network spreads an open hole over every cell within 7 mm of it, measured along paths through the air. On the pocket body, 3.9 % of R_thumb's spread (0.4 mm voxels) reaches into the pocket through the slot. Keep it out, and E6 goes from −6.1 to −11.3 cents and the D6→E6 gain from +11.6 to +6.3 cents. So the spread makes up about half of the gain. The report says "mostly". On the trunk, 22 % of R_thumb's spread leaks out through the mouth. Keep it inside the trunk, and E6 goes from −26.5 to −36.1 cents. Both choices favour the bypass, as the report says. Neither shape raises E6 either way.
- **The pocket body's first closed mode passes the 1.30 × F6 screen only on the check's 1.5 mm grid.** That grid gives 1849 Hz (1.32 × F6). The check's own 2 mm grid gives 1819 Hz (1.30). The network gives 1712 Hz (1.23, 0.8 mm voxels) and 1788 Hz (1.28, 0.4 mm). The desk study's finest grid gave 1.25. The report says the network figure, not the 2 mm one. The screen itself is a guess.

## 1. Built, checks, hash, air

| | `pockets` | `bypass-pocket2` | `bypass-trunk35` |
|---|---|---|---|
| Built and exported (STL, air meshes, `_bypass.stl`, report, blend) | yes (2026-12-07 build) | yes | yes |
| Unexpected failures | none | none | none |
| Expected failure | hole_limits[nominal] (R_thumb 12.62) | the same (12.63) | the same (12.64) |
| Warnings | shell_hole_walls, ergo_hand_span, ergo_subholes, ergo_thumbs | the same | the same |
| Voicing hash (built) | ee4d2058d0a3 | ee4d2058d0a3 | ee4d2058d0a3 |
| Air mesh / capped air on the final mesh, cm³ | 75.0032 / 75.0063 | 75.0031 / 75.0151 | 75.0030 / 74.9600 |
| Capped first mode, 1.5 mm grid (2 mm grid) | 1957 Hz = 1.40 × F6 (1948) | 1849 Hz = 1.32 (1819 = 1.30) | 1906 Hz = 1.36 (1885 = 1.35) |
| Thinnest plastic of the finished body (`wall_thickness`, limit 0.4) | 1.91 mm | **0.71 mm** | 1.06 mm |
| Loft cm³ / scale / internal length mm | 71.43 / 1.2826 / 128.26 | 72.56 / 1.2893 / 128.93 | 73.14 / 1.2927 / 129.27 |

All 38 checks have the same status on the three bodies. Values move a little through the loft scale; `ergo_hole_lean_side`'s value changes from 40.39 to −0.14, but its message and its pass are identical.

A small reporting glitch in the build report: the `volume_cavity_mesh` line on each bypass body calls the voicing pocket 1.472 or 0.923 cm³, against 2.547 on `pockets`. The difference is exactly the bypass's plastic (1.06 and 1.60 cm³). That term is a remainder, so the label is wrong. The total is right.

## 2. Geometry from the exported meshes (0.1 mm voxels of `_air_capped.stl`)

**Pocket (`bypass-pocket2`).**
- Before the slot is cut, the pocket's air is joined to the chamber. With the slot region cut away, the pocket's air is a separate piece that does not touch the crop. So the pocket is closed except for its slot.
- Pocket air: 1.900 cm³ (record 1.90).
- Slot through the middle of the near wall: 12.0 mm², 4.0 mm across by 3.1 mm high (record 12.0).
- Wall thickness at mid-surfaces, measured as twice the distance to the nearest air (`wall-edt.json`):
  - side, near and far walls: 1.20 mm everywhere;
  - roof: 0.92 to 1.08 mm when sampled straight up. The roof slopes about 14°, so its true thickness is about 1.15 mm.
  - No wall is under 0.8 mm.
- The build reports one body (`topology`: shells 1), so no wall is a loose piece. No gap under any wall was found at 0.1 mm.
- R_thumb's disc is 100 % air at +1, +0.3, −0.3, −1 and −2 mm along the axis. The near wall stands 0.61 mm outside the bore (record).

**Trunk (`bypass-trunk35`).**
- Before the mouth is cut, the trunk's air is joined to the chamber. With the mouth plane cut up to the roof's top, the trunk's air is a separate piece of 4.16 cm³:
  - that is the trunk's 4.05 cm³, plus about 0.18 cm³ of R_thumb's capped bore, minus my 0.5 mm cut;
  - it runs from s = −4.86 (my cut) to 29.54 mm (record: closed inner end at 29.59), and is 11.0 mm wide in voxels (record 11.11).
- So the trunk is closed at its far end and open only at its mouth. R_thumb's bore opens into this piece, with the hole under the roof at the mouth.
- My first two cuts were too low and showed a false leak. It was the 0.3 mm bevel the field leaves on the roof's front edge, not a hole.
- Walls: side and far walls are 1.20 mm; the roof is 0.92 to 1.15 mm sampled straight up (it slopes about 10°). The inside is 9.0 mm high along the closed part and about 14 to 15 mm over the hole, where the floor is the thumb pocket's dimple.
- R_thumb's disc is 100 % air at every offset. But the side walls stand only 0.09 mm outside the bore (record `own_bore_clear_mm`): not a blockage, but a hairline ledge of shell that a printer will not form as drawn.

## 3. The 75 cm³ and the outside

- The capped air is the main chamber plus the bypass's air. The volume solve took the walls' plastic (1.06 and 1.60 cm³) out of the joined air and grew the loft by 1.13 and 1.71 cm³; the extra 0.05 to 0.1 cm³ covers the smaller holes. The loft numbers in the report are right.
- **The outside is not bigger.** Bounding box, plastic volume and envelope (plastic plus capped air) match `pockets` to 0.01 mm and 0.0003 cm³. This is an edited shell: its outside is fixed. The cost is a thinner shell inside and smaller finger holes (see the result list). This is the cost to report. The 2c report does not mention it.

## 4. R_thumb and the other holes

- R_thumb, nominal (print): 12.62 (10.805) on `pockets`, 12.63 (10.810) beside the pocket, 12.64 (10.813) under the trunk. All three are over the 12 mm pad limit.
- I did not rerun the kernel. It is plausible that it sizes R_thumb the same, because the kernel does not see the bypass. Its inputs barely move: V0 75; R_thumb's wall 1.9928, 1.9925, 1.9924 mm; the same window. The other holes shift a little because their walls thin by 0.15 to 0.27 mm.

## 5. Cell network

- The rerun of `tools/chamber_sheet_network.py --body bypass-pocket2 --control pockets` matches the stored `bypass-pocket2-network-vs-pockets.json` to 4e-12 Hz on both grids.
- How the network spreads R_thumb: it ties an open hole to every cell within 7 mm of it, measured along paths through the cells. Cells follow the air, so this spread never crosses a wall: no cell on R_thumb's own rim is inside the pocket on either grid. It can only pass through the slot or the mouth.

| Body, grid | Share of R_thumb's spread inside the bypass | E6, as stored | E6, spread kept out of the pocket / inside the trunk | D6→E6 step change, stored → alternative |
|---|---:|---:|---:|---:|
| pocket, 0.8:3 | 5.6 % | −4.4 c | −9.1 c | +18.7 → +13.8 c |
| pocket, 0.4:2 | 3.9 % | −6.1 c | −11.3 c | +11.6 → +6.3 c |
| trunk, 0.8:3 | 66 % (34 % out through the mouth) | −17.9 c | −34.6 c | −10.4 → −26.9 c |
| trunk, 0.4:2 | 78 % (22 % out through the mouth) | −26.5 c | −36.1 c | −14.2 → −23.7 c |

Flow through the slot and out of the mouth is partly physical. Spreading the hole over 7 mm is the model's own choice, never validated for a hole beside a pocket or inside a channel. The verdict, neither shape raises E6, holds either way.

## 6. Capped mode and hanging surface

- The capped-mode figures are in the checks exactly as reported: 1.32, 1.36 and 1.40 × F6. The grid dependence on the pocket body is in the result list.
- Hanging surface, my own count on `_bypass.stl`. A face hangs when it faces down more than 47° from vertical. The body stands on its bulb with up = +x; the lean is 24.1° toward the neck, as in `tools/print_pose_study.py`.

| Body | Upright: hanging (level part) mm² | Leant 24.1°: hanging (level part) mm² | Reported upright / leant |
|---|---:|---:|---:|
| pocket | 365 (352) | 358 (4) | 353 (341) / 346 (4) |
| trunk | 149 (139) | 148 (9) | 143 (134) / 144 (9) |

My counts are 3 to 4 % higher because I count every face of the walls' solid. The pattern is confirmed: almost all of it is the walls' end faces, which face the bed when the body stands upright, and the roofs do not hang. The "farthest from support" figures (6.3 and 6.5 mm) were not checked.

## 7. Code review (`ocarina_addon/bypass.py` and its hook, as committed)

- **General?** Yes, within limits. Any named hole works, kind `pocket` or `trunk`, at any plan direction (`direction_deg`), with any wall, depth, width and neck. A finger hole gets "into the chamber" = −z. Two limits are not noted in the code:
  - the bypass's frame is always vertical in z, not along the hole's axis: on a steeply tilted finger hole (R_index leans about 40°) the walls would stand at an angle to the face;
  - the body is assumed to run along x.
- **Refusals.** These are sound: an unknown key, a value that is not positive, a neck as big as the pocket, a missing hole, a plan less than 95 % over air, a pocket too long for its air, walls in more than one piece, and the labium keep-out. Two are weak or missing:
  - The check against other bores measures from the wall's points to each other hole's *centre point*, minus its radius. That is a sphere, not the bore's cylinder, so it can overstate the clearance to a bore beside a wall.
  - **There is no refusal when the roof would run into the chamber's ceiling.** `roof_clear_least_mm` is recorded but never tested. In a shallow chamber the roof would be cut away without warning, leaving the bypass open on top. Here the clearance is 6.1 mm (pocket) and 4.5 mm (trunk), so these bodies are fine.
- **Default path.** Without the key, nothing changes. The new block in `body.py` runs only `if bypass_spec:`; the report line and the blend pieces only when the record exists. It refuses to be combined with partitions or the sheet. `prototype_cone_neck.py` now writes `"bypass": null` into every chamber trial's record, which is harmless. The `pockets` control predates the commit (built 2026-12-07) and was not rebuilt, so "default unchanged" rests on reading the code, not on a rebuild.
- **Voicing hash.** Leaving the key out is right. The bypass changes only the chamber; window, windway and labium are untouched. The built hash confirms it. This matches the sheet, tube and thin-body trials.
- **`shortcut:` note** (sharp corners, no fillet). Honest. It could add that sharp convex corners are where the thinnest-plastic probe now reads 0.71 mm.
- **Test class `TestChamberBypass`** (read, not run). It is meaningful:
  - closure is proved by sealing the neck or mouth and counting two shells;
  - it checks the air volume, length, neck area and trunk width, and that the walls' recorded plastic equals the mesh volume;
  - it covers the inner-end correction and three refusals.
  - Not tested: the other-bore and labium refusals, a finger hole (−z), a non-zero direction except in a refusal, and the roof-to-ceiling case above.
- **Forbidden files.** The commit touches no preset TOML, `params/`, `kernel/` or `checks_geo.py`. The `presets.py` change only adds the key to `CODE_ONLY_KEYS`. The commit also carries a one-line correction to `2a-tubes.md`, unrelated to 2c.
- The working tree now holds another agent's uncommitted changes (`body.py`, `bypass.py`, `checks_geo.py`, `partitions.py`, `presets.py`, tests, new `passages.py`). They are not part of 2c. The one in `bypass.py` moves the inner-end lookup into a function, with the same logic. I reviewed the committed version.

## 8. Blends

- Both review blends exist in `addon_out/…/`, and `cmp` finds `owner_review/` copies byte-identical.
- I opened the trunk blend read-only:
  - pieces 8 (cut along the bypass), 9 (thumb deck cut at half depth) and 10 (the walls alone) are present;
  - the frame is the owner's: the body is 88.9 mm tall along +Z (neck up) and the finger deck sits at −Y;
  - the walls lie at y −17 to +4.6 mm, rising from the thumb face at the back, and at x −57.6 to −21.4. That matches s = −5.4 to 30.8 after the frame's x flip.
- The pocket blend was not opened (my first attempt printed nothing); only its `cmp` was checked.

## 9. The claims of `2c-bypass.md` (identical to the copy in `addon_checks/`)

| Claim | Mine | Verdict |
|---|---|---|
| Both built and exported, pass every check `pockets` passes; only hole_limits[nominal], which `pockets` fails too | the same; all 38 statuses identical | reproduced |
| Hash ee4d2058d0a3, capped air 75.003 cm³ on both | 75.0031 / 75.0030 (air mesh); 75.0151 / 74.9600 on the final mesh | reproduced |
| R_thumb 12.63 (10.81) and 12.64 (10.81) against 12.62 (10.81) | 10.810 / 10.813 / 10.805 print | reproduced (kernel not rerun) |
| Pocket E6 −6.1, step +11.6; trunk E6 −26.5, step −14.2 (0.4:2); 0.8:3 rows | −6.09 / +11.59; −26.49 / −14.17; 0.8 rows equal | reproduced |
| "The pocket's small step gain is mostly the network spreading the hole into the pocket (+3.2 c with that kept out)" | on the built body: +6.3 c kept out (0.4), +13.8 c (0.8); the spread is about half the gain | differs (about half, not most; +3.2 was the desk geometry) |
| Spread through the slot and past the mouth favours the bypass | yes: 3.9–5.6 % into the pocket; 22–34 % out of the trunk; both alternatives lower E6 | reproduced, quantified |
| 0.8 mm grid "may leak" through the 1.2 mm walls | no leak on either grid: the pocket and trunk come out as separate air when their slot or mouth is cut; no cell on R_thumb's rim lands inside the pocket | could not reproduce a leak (it blurs: 1.77 cm³ instead of 1.90) |
| Capped mode 1.32 / 1.36 / 1.40 × F6, both over 1.30 | as in the checks; the pocket is 1.30 on the check's 2 mm grid, 1.23–1.28 in the network | reproduced; risk under-stated |
| Hanging: pocket 353 / 346, trunk 143 / 144 mm²; end faces; roofs do not hang | 365 / 358 and 149 / 148 on the walls' own faces | reproduced (within 4 %) |
| Farthest hanging face 6.3 / 6.5 mm from a support | – | not checked |
| 75 cm³ = main chamber plus bypass air; plastic 1.06 / 1.60; loft figures | the same | reproduced |
| Pocket 13.19 mm long, 14 wide, 10 deep, air 1.90, slot 12.0 mm², a third of the hole (0.32) | air 1.900, slot 12.0 mm² (4.0 × 3.1); 0.32 by the kernel formula (2.77 / 8.63 mm) | reproduced |
| Pocket closed except its slot; near wall on the hole's far edge (s 5.56) | closed except the slot; near wall at r + 0.15 mm | reproduced |
| Trunk 35 mm, 11.11 wide, 9 deep, closed end at 29.59, mouth at −5.41, hole under the roof, air 4.05 | closed except the mouth; end at 29.54 in voxels; width 11.0 in voxels; air 4.16 including the bore | reproduced |
| Walls 1.2 mm, sharp inner corners | side, end and near walls 1.20; roof about 1.15 | reproduced |
| "The trunk comes out 7 cents worse than the desk"; cause not settled | −26.5 against −19.1 | reproduced (cause not studied) |
| Review blends in `owner_review/` | byte-identical; the trunk's frame and bypass pieces are right | reproduced |
| (absent) Outside size; finger walls and holes | outside identical; finger walls −0.15 to −0.27 mm, holes up to −0.14 mm | missing from the report |
| (absent) Thinnest plastic 0.71 mm on the pocket body | a sharp convex corner, the plastic around it 1.3 mm | missing from the report |
| (control row) `pockets`: no warnings listed | `pockets` has the same four warnings as the bypass bodies | small omission |

## What is wrong or at risk

1. The report leaves out that the bypass is paid for inside a fixed outside: a thinner shell and smaller finger holes. sub2 comes down to 2.09 mm print, against the 2.0 mm floor.
2. The report leaves out the thinnest-plastic drop to 0.71 mm, which is under the 0.8 mm printable wall. Most likely it is a corner artefact of the probe, but a slicer should confirm it before a print.
3. The pocket's first closed mode sits right at the 1.30 × F6 screen or under it, depending on the tool and grid.
4. The E6 figures move 5 to 17 cents with how the network spreads R_thumb, which is the model's own choice.
5. In the code, there is no refusal when the roof would breach the chamber's ceiling, and the other-bore clearance is measured to a centre point. Neither affects these two bodies.
6. The trunk's side walls stand 0.09 mm from R_thumb's bore. That hairline ledge will not print as drawn. Harmless for the bore.
7. Support inside the closed pocket cannot be taken out (as the report says).

Not checked: the kernel was not rerun for R_thumb; the hanging "farthest from support" figures; the pocket blend's contents; the Blender suite (not run, by instruction); tone. The default path's "unchanged" rests on reading the code, since `pockets` was not rebuilt with the new code.
