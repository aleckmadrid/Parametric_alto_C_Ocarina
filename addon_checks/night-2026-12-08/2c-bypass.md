# 2c · A volume bypass on the right thumb, built: two trial bodies (night of 2026-12-08)

Nothing here has been printed or measured. Every network figure is the **uncalibrated** ECAN3 cell network's (it misses real instruments by 20 to 35 cents RMS; only differences against the control `pockets` are used). R_thumb is sized by the kernel's lumped model, which does not see the bypass.

## Result first

- **Both bodies built, exported and passed every check that `pockets` passes.** Voicing hash ee4d2058d0a3 on both (unchanged). Capped air 75.003 cm³ on both. The only failure is the declared one, `hole_limits[nominal]` (R_thumb over the 12 mm pad limit). `pockets` fails it too.
- **R_thumb is not helped.** The kernel sized it for each body as usual: 12.63 mm nominal (10.81 print) beside the pocket, 12.64 (10.81) under the trunk, against the control's 12.62 (10.81). All three are over 12 mm. The lumped kernel does not see the bypass, so this is expected: only a tuned twin (note_offsets_cents, later) could use what the network says.
- **The cell network sees the built bodies much as the desk study saw the cut ones** (uncalibrated; 0.4 mm voxels, 2 mm cells). Pocket: E6 −6.1 cents (desk −4.9), D6→E6 step +11.6 (desk +10.8). Trunk: E6 −26.5 cents (desk −19.1), step −14.2 (desk −8.1). Neither raises E6. The trunk comes out 7 cents worse at E6 than the desk said. The verifier's warning still holds: the pocket's small step gain is mostly the network spreading the hole into the pocket through its slot (verify-N4: +3.2 c, not +10.8, with that kept out).
- **Next resonance (holes closed).** The build's own capped-mode check: pocket 1.32 × F6, trunk 1.36, control 1.40. Both stay over the 1.30 screen (itself a guess). The network says lower for the pocket: 1.28 × F6, under the screen (desk 1.31).
- **Hanging surface.** The pocket adds 353 mm² of hanging plastic upright and 346 mm² leant 24°. The trunk adds 143 and 144 mm². Almost all of it is the end faces that face the bulb. Each is a flat ceiling when the body stands on its bulb:
  - for the pocket: the closed inner face of its far wall (14 × 10 mm, inside the pocket, reachable only through the 4 × 3 mm slot) and the hole side of its near wall;
  - for the trunk: the inner face of its closed end (11.1 × 9 mm).
  The roofs never hang in these poses: they run along the body, so they stand vertical. The farthest hanging face is 6.3 mm (pocket) and 6.5 mm (trunk) from a support.

## How the 75 cm³ is counted

The capped air is the main chamber plus the bypass's own air: pocket 1.90 cm³, trunk 4.05 cm³ (2.52 cm³ of it beyond the hole's far edge). The volume solve takes the walls' plastic out of the joined air and scales the loft until the total is the target. Plastic: pocket 1.06 cm³, trunk 1.60 cm³. Loft: control 71.43 cm³, scale 1.2826, internal length 128.26 mm. Pocket 72.56 cm³, scale 1.2893, 128.93 mm. Trunk 73.14 cm³, scale 1.2927, 129.27 mm. The window is not touched, so the hash stays. The desk study held the volume another way: it scaled the network's cells, not a re-lofted body.

## Where the build departs from the network's geometry

- **Clear of the bore.** A wall beside R_thumb's own bore stands 0.15 mm off it. A wall exactly tangent to the bore leaves slivers where the bore's polygon cutter grazes it.
  - The trunk is 11.11 mm wide inside, not 10.81 (+0.30 mm, +2.8 %).
  - The pocket's near wall stands at s = 5.56 mm, not 5.40.
- **Pocket length and neck.** The pocket is 13.19 mm long inside (desk 12.80) to hold 1.90 cm³ (desk 1.88 on voxels). Its slot is 12.0 mm² (desk 12.8 mm² on voxels). By the kernel's formula it passes 0.32 of what the hole passes (desk 0.34): a third or less, as asked.
- **The frame starts on the real hole.** It starts on the hole's inner end in the pocketed air (26.79, 7.70, −4.49), which matches the desk's centre. The layout first gives the centre on the loft, 4.5 mm higher and 0.45 mm off in plan. The first pocket build used that point. It was rebuilt once the code had moved to the inner end (logs/build-bypass-pocket2.log, the first try; its only failure was two sliver triangles at the neck, the known Boolean accident, which the rebuild did not have).
- **The face** follows the desk's recipe (lowest air, bridged 26 mm along +X, smoothed 3 mm). It lies 3.70 mm above the hole's centre (z −0.78 against the desk's −0.75) and rises 3.9 mm along the pocket and 5.9 mm along the trunk.
- **Corners.** No fillets: the inner corners are sharp to the field's 0.3 mm grid (a `shortcut:` in bypass.py).

## Not checked, and at risk

- No print, no measurement. The network is uncalibrated. The 0.8 mm voxel grid makes the 1.2 mm walls 1.5 voxels thick, so they may leak or blur there; the 0.4 mm grid is the one to read. The network still spreads each hole over 7 mm, through the pocket's slot and past the trunk's mouth (verify-N4, item 1). That favours the bypass.
- Why the built trunk reads 7 cents worse at E6 than the desk's: not settled. Three candidates:
  - the 0.3 mm wider channel;
  - a loft re-solved rather than cells scaled;
  - the voxel and cell placement on another mesh.
- The hanging figures come from the mesh's faces, not a slicer. Two parts are not costed: the pocket's closed ceiling (support cannot be taken out through a 4 × 3 mm slot) and a 14 mm bridge.
- Tone, and the tuned twins (note_offsets_cents), are not tried.

## One row per trial

| Trial | Built | Checks failed (unexpected) | R_thumb nominal (print), mm, against 12 | Voicing hash | Capped air cm³ | Review blend |
|---|---|---|---|---|---:|---|
| control `pockets` | yes | none | 12.62 (10.81) | ee4d2058d0a3 | 75.003 | – |
| `bypass-pocket2` | yes | none | 12.63 (10.81), over | ee4d2058d0a3 | 75.003 | P4-bowl-sculpt-grip-75-cone-neck-lean-exp-bypass-pocket2-review.blend |
| `bypass-trunk35` | yes | none | 12.64 (10.81), over | ee4d2058d0a3 | 75.003 | P4-bowl-sculpt-grip-75-cone-neck-lean-exp-bypass-trunk35-review.blend |

## Built geometry against the desk study's

| | Desk (bypass-network.json) | Built |
|---|---|---|
| **`bypass-pocket2`** | | |
| air of the device, cm³ | 1.90 | 1.90 |
| bypass air (beyond the hole / the pocket), cm³ | 1.88 | 1.90 |
| plastic, cm³ | 1.06 | 1.06 |
| length, mm | 12.80 | 13.19 |
| inner width, mm | 14.00 | 14.00 |
| depth over the face, mm | 10.00 | 10.00 |
| face height at the hole, z mm (build frame) | -0.75 | -0.78 |
| neck area, mm² | 12.80 | 12.00 |
| neck conductance / hole's (kernel formula) | 0.34 | 0.32 |
| **`bypass-trunk35`** | | |
| air of the device, cm³ | 4.00 | 4.05 |
| bypass air (beyond the hole / the pocket), cm³ | 2.48 | 2.52 |
| plastic, cm³ | 1.60 | 1.60 |
| length, mm | 35.00 | 35.00 |
| inner width, mm | 10.81 | 11.11 |
| depth over the face, mm | 9.00 | 9.00 |
| face height at the hole, z mm (build frame) | -0.75 | -0.79 |
| mouth (open end) at s, mm | -5.40 | -5.41 |
| closed end's inner face at s, mm | 29.60 | 29.59 |
| mouth's air cross-section, mm² | – | 146.79 |

## The cell network against the desk prediction (uncalibrated)

| Trial | Grid (voxel:cell mm) | E6 change, built | E6 change, desk | D6→E6 step change, built | desk | Next mode, holes closed, ×F6 body / control |
|---|---|---:|---:|---:|---:|---|
| `bypass-pocket2` | 0.8:3 | -4.4 c | -4.9 c | +18.7 c | +10.8 c | 1.23 / 1.44 |
| `bypass-pocket2` | 0.4:2 | -6.1 c | -4.9 c | +11.6 c | +10.8 c | 1.28 / 1.44 |
| `bypass-trunk35` | 0.8:3 | -17.9 c | -19.1 c | -10.4 c | -8.1 c | 1.38 / 1.44 |
| `bypass-trunk35` | 0.4:2 | -26.5 c | -19.1 c | -14.2 c | -8.1 c | 1.38 / 1.44 |

Every note, body minus control, cents (finer grid last):

| Trial | Grid | A4 | B4 | C5 | D5 | E5 | F5 | G5 | A5 | B5 | C6 | D6 | E6 | F6 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `bypass-pocket2` | 0.8:3 | -2.4 | -3.1 | -2.9 | -5.4 | -12.3 | -14.3 | -13.9 | -13.2 | -14.8 | -17.1 | -23.1 | -4.4 | -4.8 |
| `bypass-pocket2` | 0.4:2 | -0.6 | -1.1 | -1.5 | -3.2 | -11.2 | -12.6 | -12.8 | -11.7 | -12.2 | -14.2 | -17.7 | -6.1 | -7.2 |
| `bypass-pocket2` | desk 0.4:2 | -1.8 | -2.1 | -2.0 | -3.3 | -11.3 | -13.7 | -13.5 | -11.7 | -11.9 | -13.3 | -15.7 | -4.9 | -6.1 |
| `bypass-trunk35` | 0.8:3 | +3.1 | +3.2 | +3.1 | -0.1 | -11.0 | -12.2 | -12.8 | -7.1 | -6.7 | -7.6 | -7.5 | -17.9 | -16.7 |
| `bypass-trunk35` | 0.4:2 | +1.2 | +1.0 | +0.5 | -4.0 | -15.3 | -17.1 | -17.8 | -14.8 | -13.8 | -15.7 | -12.3 | -26.5 | -23.1 |
| `bypass-trunk35` | desk 0.4:2 | -0.1 | +0.2 | +0.1 | -4.9 | -16.7 | -19.5 | -20.0 | -15.7 | -13.7 | -15.2 | -11.0 | -19.1 | -16.6 |

## The build's own capped mode (holes and window closed; the 1.30 screen is a guess)

- control `pockets`: 1957 Hz = 1.40 × F6
- `bypass-pocket2`: 1849 Hz = 1.32 × F6, above the 1.30 screen
- `bypass-trunk35`: 1906 Hz = 1.36 × F6, above the 1.30 screen

## Hanging surface inside (tools/print_pose_study.py; faces past 47° from vertical, mm²)

The bypass's walls and roof are the plastic farther than 0.35 mm from the control's air (the tool's "added walls or sheet").

| Body | Pose | Lean | Hangs inside, all | Bypass walls and roof hanging (level part; farthest from a support) | Thumb pockets |
|---|---|---:|---:|---:|---:|
| pockets | upright | 0.0° | 396 | 0 (0; 0.0 mm) | 125 |
| pockets | lean | 24.1° | 386 | 0 (0; 0.0 mm) | 125 |
| bypass-pocket2 | upright | 0.0° | 752 | 353 (341; 6.3 mm) | 130 |
| bypass-pocket2 | lean | 24.1° | 725 | 346 (4; 6.2 mm) | 120 |
| bypass-trunk35 | upright | 0.0° | 525 | 143 (134; 6.5 mm) | 118 |
| bypass-trunk35 | lean | 24.1° | 513 | 144 (9; 6.5 mm) | 116 |

The bypass's own faces on the finished body, by which way they face (mm²; hanging upright / leaning):

- `bypass-pocket2`: roof underside 200 in all, hanging 0 / 0; roof top or floor 417 in all, hanging 0 / 1; end faces (along) 743 in all, hanging 394 / 378; side faces (across) 594 in all, hanging 0 / 3; all hanging 394 / 382.
- `bypass-trunk35`: roof underside 450 in all, hanging 0 / 0; roof top or floor 746 in all, hanging 0 / 1; end faces (along) 324 in all, hanging 182 / 174; side faces (across) 1441 in all, hanging 0 / 1; all hanging 182 / 176.

## Checks

- `bypass-pocket2`: unexpected failures none; expected hole_limits[nominal]; warnings shell_hole_walls, ergo_hand_span, ergo_subholes, ergo_thumbs.
- `bypass-trunk35`: unexpected failures none; expected hole_limits[nominal]; warnings shell_hole_walls, ergo_hand_span, ergo_subholes, ergo_thumbs.
- control `pockets`: unexpected failures none; expected hole_limits[nominal].
