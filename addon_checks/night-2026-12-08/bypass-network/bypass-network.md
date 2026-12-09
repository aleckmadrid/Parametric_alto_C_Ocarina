# Volume bypass on the right thumb, cell network only (night run of 2026-12-08)

Synthetic, pre-calibration. Every pitch here is the uncalibrated ECAN3 cell network's reading on the saved air of the trial `pockets` (75 cm³, voicing hash ee4d2058d0a3); nothing was built or printed. Doc 15, step 2d. Made by `.venv/bin/python tools/bypass_trunk_network.py`.

## Result first

- **Gate (E6 must rise 15 cents or more, same hole):** `bypass-trunk35` -19.1 cents, **a trim**; `bypass-trunk20` -33.0 cents, **a trim**; `bypass-pocket2` -4.9 cents, **a trim**. No shape raises E6 at all: every one lowers it. By this model a bypass is not worth a body build on this hole.
- **Right thumb:** the control needs 12.62 mm nominal (10.81 mm print; the pad limit is 12 mm, judged at nominal). Kept at that size, every shape needs a bigger hole to put E6 back. With every hole of the body retuned by the network (a tuned twin), the best shape, `bypass-pocket2`, needs 12.09 (10.37) mm: still over the limit.
- **Build first, if anything:** `bypass-pocket2`, then `bypass-trunk35` (ranked by the tuned twin's right thumb).
- **Why it falls short here:** two things cost more than the bypass gains. (1) The device's air resonates (a closed tube, or a pocket on a neck), so with the hole closed its pressure is above the main chamber's (column 4, closed) and it acts larger than it is: the notes from E5 to D6 flatten. (2) A roof over the hole makes the trunk's mouth a pinch in front of the hole (the warning in Hickman's thread): the short trunk's D6 to E6 step narrows by -32.7 cents. The bypass itself is real but small: the pocket's pressure falls when the hole opens, and the D6 to E6 step widens by +10.8 cents.

## The four figures per shape (voxel 0.4 mm, cells 2 mm, air held at the control's)

Diameters are nominal (k_hole 1.0, how the pad limit is judged), print size (k_hole 0.8) in brackets. Column 2a: only R_thumb resized until E6 is back on the control's pitch, every other hole as built. Column 2b: the kernel's lumped model (one volume) given the network's rise, by the conductance ratio. Column 2c: the tuned twin, the window and every hole refitted by the network so that each note plays the control's pitch. Step: the change of the D6 to E6 interval, the bypass's own effect. Column 4: the volume-weighted mean pressure in the bypass air over the main chamber's, R_thumb open (E6) and closed (D6).

| Shape | 1. E6 change | step D6→E6 | 2a. R_thumb, network | 2b. lumped | 2c. tuned twin | 3. next resonance, holes closed | 4. bypass / main, open | 4. closed |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| control `pockets` | 0 | 0 | 12.62 (10.81) | same | same | 2007 Hz = 1.44 × F6 | – | – |
| `bypass-trunk35` | -19.1 c | -8.1 c | 14.31 (12.19) | 13.83 (11.80) | 13.46 (11.49) | 1924 Hz = 1.38 × F6 | 0.80 | 1.48 |
| `bypass-trunk20` | -33.0 c | -32.7 c | 15.98 (13.55) | 14.73 (12.53) | 15.97 (13.54) | 1915 Hz = 1.37 × F6 | 0.64 | 1.21 |
| `bypass-pocket2` | -4.9 c | +10.8 c | 12.94 (11.06) | 12.93 (11.06) | 12.09 (10.37) | 1836 Hz = 1.31 × F6 | 1.18 | 1.84 |
| `variant-pocket2-wide-neck` | -3.8 c | +6.4 c | 12.87 (11.01) | 12.86 (11.00) | 12.32 (10.56) | 1905 Hz = 1.36 × F6 | 1.06 | 1.60 |
| `variant-trunk35-open` | -0.4 c | +2.8 c | 12.65 (10.83) | 12.65 (10.83) | 12.52 (10.73) | 1951 Hz = 1.40 × F6 | 1.05 | 1.26 |
| `variant-trunk20-open` | -4.5 c | -5.2 c | 12.91 (11.05) | 12.90 (11.03) | 12.97 (11.10) | 1948 Hz = 1.39 × F6 | 0.90 | 1.12 |

The `variant-` rows are not among the three shapes asked for. `variant-pocket2-wide-neck`: the pocket with a 5 × 4 mm slot, because the network passes less through the 4 × 3 slot than the kernel formula says (its pocket resonates lower than the study's 1.5 × F6 aim). `variant-trunk*-open`: the trunks with the roof and side walls starting at the hole's far edge (the hole open from above), to see what the roof over the hole costs.

## Every note against the control (cents, air held)

| Shape | A4 | B4 | C5 | D5 | E5 | F5 | G5 | A5 | B5 | C6 | D6 | E6 | F6 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `bypass-trunk35` | -0.1 | +0.2 | +0.1 | -4.9 | -16.7 | -19.5 | -20.0 | -15.7 | -13.7 | -15.2 | -11.0 | -19.1 | -16.6 |
| `bypass-trunk20` | -1.3 | -1.4 | -0.6 | -0.3 | -4.1 | -6.1 | -7.0 | -4.0 | -2.7 | -3.5 | -0.3 | -33.0 | -34.9 |
| `bypass-pocket2` | -1.8 | -2.1 | -2.0 | -3.3 | -11.3 | -13.7 | -13.5 | -11.7 | -11.9 | -13.3 | -15.7 | -4.9 | -6.1 |
| `variant-pocket2-wide-neck` | -1.5 | -1.7 | -1.5 | -2.7 | -10.5 | -12.8 | -12.3 | -9.9 | -9.2 | -10.1 | -10.2 | -3.8 | -4.2 |
| `variant-trunk35-open` | +0.2 | +0.4 | +0.3 | -3.9 | -13.8 | -15.1 | -13.3 | -9.7 | -7.2 | -7.0 | -3.2 | -0.4 | +1.6 |
| `variant-trunk20-open` | -0.8 | -0.8 | -0.4 | -0.1 | -3.0 | -4.0 | -3.5 | -1.7 | -0.7 | -0.8 | +0.8 | -4.5 | -5.2 |

Without giving the walls' air back (raw, the volume change included):

| Shape | plastic cm³ | A4 | B4 | C5 | D5 | E5 | F5 | G5 | A5 | B5 | C6 | D6 | E6 | F6 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `bypass-trunk35` | 1.60 | +19.0 | +19.2 | +19.1 | +14.0 | +2.1 | -0.7 | -1.3 | +3.0 | +5.0 | +3.4 | +7.3 | +0.6 | +3.1 |
| `bypass-trunk20` | 1.04 | +11.1 | +11.0 | +11.8 | +12.0 | +8.1 | +6.1 | +5.2 | +8.2 | +9.6 | +8.8 | +12.0 | -20.3 | -22.2 |
| `bypass-pocket2` | 1.06 | +10.8 | +10.4 | +10.5 | +9.1 | +1.1 | -1.3 | -1.1 | +0.6 | +0.4 | -1.1 | -3.8 | +7.7 | +6.5 |
| `variant-pocket2-wide-neck` | 1.05 | +11.0 | +10.7 | +10.9 | +9.7 | +1.9 | -0.5 | +0.1 | +2.4 | +3.1 | +2.1 | +1.9 | +8.9 | +8.4 |
| `variant-trunk35-open` | 1.09 | +13.2 | +13.3 | +13.2 | +9.0 | -0.9 | -2.3 | -0.4 | +3.1 | +5.6 | +5.9 | +9.6 | +12.7 | +14.7 |
| `variant-trunk20-open` | 0.53 | +5.5 | +5.4 | +5.8 | +6.1 | +3.2 | +2.2 | +2.7 | +4.5 | +5.5 | +5.5 | +7.1 | +1.9 | +1.1 |

After the resize to the network's diameter, F6 (which also has R_thumb open) moves by: `bypass-trunk35` +1.8 c; `bypass-trunk20` -3.7 c; `bypass-pocket2` -1.3 c; `variant-pocket2-wide-neck` -0.5 c; `variant-trunk35-open` +2.0 c; `variant-trunk20-open` -0.9 c.

## Finer grid

- `bypass-pocket2` at voxel 0.3 mm, cells 1.2 mm (42288 cells): E6 -4.6 cents (coarse -4.9), step +14.9 (coarse +10.8); tuned twin's R_thumb 11.83 (10.16) mm (coarse 12.09 (10.37)); R_thumb alone 12.92 (11.05) mm (coarse 12.94 (11.06)); next resonance 1744 Hz (control 2002); bypass / main open 1.11.
- The tuned twin's right thumb lands on the other side of the 12 mm limit on the finer grid (12.09 against 11.83 mm): the grid does not settle whether it fits. The gate verdict does not change.
- The next resonance falls to 1.25 × F6 on the finer grid, under the desk screen's 1.30 (itself a guess).

## Ranking

1. `bypass-pocket2`: tuned twin's R_thumb 12.09 (10.37) mm; E6 -4.9 cents as built, step +10.8; next resonance 1.31 × F6. A trim.
2. `bypass-trunk35`: tuned twin's R_thumb 13.46 (11.49) mm; E6 -19.1 cents as built, step -8.1; next resonance 1.38 × F6. A trim.
3. `bypass-trunk20`: tuned twin's R_thumb 15.97 (13.54) mm; E6 -33.0 cents as built, step -32.7; next resonance 1.37 × F6. A trim.

## The shapes, in the body's frame

The add-on's own frame of the `pockets` build (mm; the frame of its build JSON, not the hand-over blend's): the thumb face is at the bottom (−Z), R_thumb's inner centre is at 26.79, 7.66, -4.49, its axis points out along −Z (6° off). Every shape runs along **+X** (toward the tail): the only direction along the face that holds 35 mm inside the chamber clear of L_thumb (−X, 49 mm away), the window (−X, 27 mm) and the chamber's sides (±Y). s is measured along +X from the hole's centre, across along Y, height along +Z above the thumb face, its pocket around the hole bridged along X (a grey closing 26 mm long, smoothed 3 mm; the face's height along the centreline is in the JSON, thumb_face_profile_s_z_mm). The channel's floor is the chamber wall itself; walls stand on it.

- `bypass-trunk35`: mouth (open end) at s = -5.40, closed end's inner face at s = 29.60 (length 35); inner width 10.81 (the hole's print diameter), depth 9, walls 1.2; roof and side walls from s = -5.40 (the roof covers the hole); hole centre at s = 0. Air 4.00 cm³, beyond the hole 2.48 cm³, plastic 1.60 cm³.
- `bypass-trunk20`: mouth (open end) at s = -5.40, closed end's inner face at s = 14.60 (length 20); inner width 10.81 (the hole's print diameter), depth 9, walls 1.2; roof and side walls from s = -5.40 (the roof covers the hole); hole centre at s = 0. Air 2.53 cm³, beyond the hole 1.01 cm³, plastic 1.04 cm³.
- `bypass-pocket2`: a box pocket; near wall on the hole's far edge (s = 5.40), inner s 6.60 to 19.40, inner width 14, depth 10, walls 1.2; neck: a slot 4 wide × 3 high on the floor through the near wall (12.8 mm² in voxels, conductance 2.89 mm by the kernel formula against the hole's 8.62 mm, so 0.34 of it). Air 1.88 cm³, plastic 1.06 cm³.
- `variant-pocket2-wide-neck`: a box pocket; near wall on the hole's far edge (s = 5.40), inner s 6.60 to 19.40, inner width 14, depth 10, walls 1.2; neck: a slot 5 wide × 4 high on the floor through the near wall (20.8 mm² in voxels, conductance 3.91 mm by the kernel formula against the hole's 8.62 mm, so 0.45 of it). Air 1.88 cm³, plastic 1.05 cm³.
- `variant-trunk35-open`: mouth (open end) at s = -5.40, closed end's inner face at s = 29.60 (length 35); inner width 10.81 (the hole's print diameter), depth 9, walls 1.2; roof and side walls from s = 5.40 (the hole is left open from above); hole centre at s = 0. Air 2.48 cm³, beyond the hole 2.48 cm³, plastic 1.09 cm³.
- `variant-trunk20-open`: mouth (open end) at s = -5.40, closed end's inner face at s = 14.60 (length 20); inner width 10.81 (the hole's print diameter), depth 9, walls 1.2; roof and side walls from s = 5.40 (the hole is left open from above); hole centre at s = 0. Air 1.01 cm³, beyond the hole 1.01 cm³, plastic 0.53 cm³.

## How it was run, and the air volume

- `tools/chamber_sheet_network.py`'s loader and network: the capped air voxelised, bores as conductances (k_hole 0.8), openings attached over 7 mm, one window conductance for every body (the one that puts the control's A4 on pitch).
- The walls are chamber voxels turned into plastic. Their air is given back to the main chamber's cells (scaled up together, factor about 1.015) so each body holds the control's air, as the real build's loft does. The raw table shows the effect of not doing so.
- Bypass air: a trunk's air beyond the hole's far edge, or the pocket's air; a cell counts if half its voxels are in it.
- Tuned twin: the window refitted for A4, then each hole in opening order scaled until its note plays the control's pitch (the network's own pitch, not the scale's: the control's own miss is not touched). The other holes' ratios are in the JSON.

## Not checked, and at risk

- The network is uncalibrated (it misses the tuned ECAN3 instruments by 20 to 35 cents RMS). Only differences against the control are used.
- The bypass pressure depends on how the network spreads an open hole over its cells (7 mm attachment). That is the model's choice, validated on plain holes, never on a hole inside a channel.
- Walls of 1.2 mm and slots of a few mm are one or two cells wide at 2 mm cells: the network smears them.
- The volume is held by scaling cells, not by a re-lofted body; inertances of the bigger chamber are not changed.
- No print-pose or overhang check: the roof is a hanging surface inside the chamber (doc 15, section 6). No tone, only passive pitch.
