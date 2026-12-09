# Print poses of the tube trials (night of 2026-12-08)

Measured on the mesh's faces by `tools/print_pose_study.py`, not sliced. A face hangs when it faces down more than 47° from vertical (the 45° rule plus 2°). Upright: the body stands on its bulb end. Leaning: tipped toward the neck until the neck's mouth end touches the bed. Areas in mm². The tubes are counted under "added": plastic farther than 0.35 mm from the control's air (the column the tool calls "added walls or sheet").

## The result first

- **The tubes are what hangs.** Standing on its bulb, a body's finger holes face the side, so each tube lies nearly level and the lower half of its outside, and of its bore, hangs. The tool counts this as "added" plastic, because the tubes stand where the control has air.
  - `tubes8-sub` (two tubes): about 140 to 160 mm² hang, so the body hangs 125 to 141 mm² more inside than `pockets`.
  - `tubes6-all` (six tubes): about 310 mm² hang, +357 mm² inside.
  - `tubes8-all` (six tubes): about 515 mm² hang, +502 to +506 mm² inside.
  - For scale: `pockets` hangs 386 to 396 mm² inside, and the stock Spencer walls hang 276 to 287 mm².
- **The farthest any hanging tube face lies from a supported edge is 4.0 to 5.3 mm.** Each tube is short and joined to the deck at its root, so it should bridge or sag a little rather than fall. That is a guess; nothing was sliced or printed.
- **Leaning does not help the tubes:** the figures within 15 mm² of upright. Leaning only spares support under the neck (outside: neck 368 → 269 mm², the same on every body).
- **The outside is unchanged:** 0.020 to 0.022 mm from the `spencer` prefab, against the 0.1 mm limit.
- `oot-floor-thin-v638` was not studied. The tool needs a floor-free control of the same body, and its outside check compares every body with the 75 cm³ prefab, which a different body cannot pass.

| Body | Pose | Lean | Hangs inside, all | Added = tubes (level part; farthest from support) | Thumb pockets | Bores | Voicing | Outside: neck | Outside: foot and body |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| pockets | upright | 0.0° | 396 | 0 (0; 0.0 mm) | 125 | 150 | 121 | 368 | 545 |
| pockets | lean | 24.1° | 386 | 0 (0; 0.0 mm) | 125 | 145 | 114 | 269 | 674 |
| tubes6-all | upright | 0.0° | 754 | 308 (110; 4.0 mm) | 124 | 200 | 121 | 368 | 545 |
| tubes6-all | lean | 24.1° | 741 | 307 (103; 4.0 mm) | 123 | 195 | 114 | 269 | 674 |
| tubes8-all | upright | 0.0° | 898 | 517 (190; 5.3 mm) | 124 | 90 | 121 | 368 | 545 |
| tubes8-all | lean | 24.1° | 892 | 515 (183; 5.3 mm) | 123 | 85 | 114 | 269 | 674 |
| tubes8-sub | upright | 0.0° | 537 | 156 (59; 4.4 mm) | 125 | 135 | 121 | 368 | 545 |
| tubes8-sub | lean | 24.1° | 511 | 141 (47; 4.5 mm) | 124 | 131 | 114 | 269 | 674 |

Against `pockets` (inside hanging, trial minus control):

- `tubes6-all`: +357 mm² upright, +355 mm² leaning; outside of the body against the `spencer` prefab: 0.021 mm (must stay under 0.1).
- `tubes8-all`: +502 mm² upright, +506 mm² leaning; outside of the body against the `spencer` prefab: 0.020 mm (must stay under 0.1).
- `tubes8-sub`: +141 mm² upright, +125 mm² leaning; outside of the body against the `spencer` prefab: 0.022 mm (must stay under 0.1).

Source: `addon_out/chamber-experiments-2026-12-06/print-poses.json` (merged: the entries of earlier bodies stay; the `pockets` entry is the run of 2026-12-07). Pictures `<body id>-pose-*.png` beside each build.

