# 2f · Shorter ducts on the right thumb (night of 2026-12-08)

Nothing here has been printed or measured. Every pitch figure is the **uncalibrated** cell network's, used only as differences. The trial voicing `5d6c7fc27fa2` (63.8 cm³) has never been measured.

## Result first

- **Both short-duct trials built and exported. Both review blends, with the passage cut, are in `owner_review/`.** E7 took the one retry: at 14.5 mm the duct ended 0.02 mm inside the dipped floor at its outer edge, so it was rebuilt at 15.5 mm. Stopped at about 04:12 on 2026-12-08.
- **Shortening the duct does not bring R_thumb under the 12 mm pad.** The kernel was asked before each build, and each build was made at its size:

  | Body | Duct | R_thumb nominal / print | Change from the first duct |
  |---|---:|---|---:|
  | E7 (dipped floor plus duct) | 15.5 mm | 14.11 / 13.12 mm | −0.64 mm |
  | E8 (thinner body) | 18.0 mm | 14.39 / 13.47 mm | −0.36 mm |
  | First duct | 22 mm | 14.75 / 13.92 mm | – |

  In the kernel's model any duct adds an equivalent tube half its length to the hole. Asked at 12 mm, it still wants 13.64 mm nominal. The kernel also counts the duct's own air twice, as chamber volume and as hole length. (η_w and k_hole are only measurable on a print; k_hole is the hole end correction.)
- **Free length in the chamber.** Median round the duct, against the real instrument's 9.6 mm:

  | Body | Median | Range round the duct |
  |---|---:|---:|
  | First duct | 18.5 mm | 16.0 to 18.9 mm |
  | E7 | 12.8 mm | 9.7 to 13.0 mm |
  | E8 | 15.0 mm | 12.8 to 15.2 mm |

  E7's floor sits 11.5 mm from R_thumb's inner end on the axis. The collar trial had 10.8 mm; the larger hole moves the dip's flat area outward.
- **The window side's cross-section at the duct's station.** This is the verifier's measure: the air under the floor in the plane across the body.

  | Body | Base → trial | Closed |
  |---|---|---:|
  | First duct | 435 → 72 mm² | 84 % |
  | E7 | 435 → 42 mm² | 90 % |
  | E8 | 406 → 106 mm² | 74 % |

  E7 closes *more* than the first duct, because the dip brings the floor down right where the duct stands. E8 closes the least of the three.
- **The floor test.** The figures below use the real instrument's convention (floor and duct walls turned into air), at k_hole 0.938 / 0.8:

  | Hole | Real | E8 | First duct | E7 |
  |---|---:|---:|---:|---:|
  | R_thumb | −71 | −67 / −84 | −55 / −71 | −26 / −37 |
  | A4 | −50 | −68 | −46 | −68 |
  | sub1 | −29 | −31 | – | −37 |
  | sub2 | −17 | −17 | – | −24 |
  | L_index | −29 | +18 | +25 | +27 |

  - **E8 comes closest to the real R_thumb figure.** Its sub1 and sub2 match too, but A4 overshoots.
  - **E7 weakens the R_thumb effect** and overshoots A4 the same way.
  - L_index still moves the wrong way on all three.
  - Next resonance with holes closed: E8 1.19 × F6, E7 1.34, first duct 1.31, real 1.06.
- **Checks.**
  - Both bodies fail `hole_limits` print and nominal (R_thumb over 12 mm). Their bases pass it; the brief said to build at the kernel's size anyway.
  - E8 also fails `voicing_keepouts`. That is **the base's own failure**: the same 4432 points in the outside flare, the same message on `oot-floor-thin-v638`.
  - E8's capped mode is 1.23 × F6 (NEEDS FEM), against 1.26 (also NEEDS FEM) on its base. E7's is 1.40 (pass).
  - Topology passes on both (genus 14).
- **Hanging surface inside**, rough mesh figure, upright / leaning:

  | Body | Hanging mm² |
  |---|---|
  | E7 | 591 / 576 |
  | E8 | 669 / 665 |
  | First duct | 793 / 778 |
  | Base `oot-floor-v638` | 245 / 236 |
  | Base `oot-floor-thin-v638` | 243 / 223 |

- **Nothing here has been printed or measured.** Every pitch figure is the uncalibrated cell network's, used only as a difference. Both bodies carry the trial voicing `5d6c7fc27fa2`, which has never been measured.

## Choices I made (the safer reading, written down)

- **E7 needed a new code-only option.** A duct and a dip on one hole could not be combined: `sheet_passages` takes one setting per hole. I added `dip_mm` to the duct (`passages.py`, `passages.dips_of`). It brings the floor down to 4 mm over the chamber wall, the same as the collar trial, and then cuts the duct through it. It changes holes and the chamber only, so it stays out of the voicing hash. One small test covers it.
- **Duct lengths.** I read the floor's far face round the duct's ring on the collar and `oot-floor-thin` builds, then added about 1 mm (`duct_ring_2f.py`).
  - E7's first try, at 14.5 mm, ended 0.02 mm short of that at the outer radius. The retry at 15.5 mm clears it by 0.96 mm all round, 3.2 mm on the axis.
  - E8 at 18.0 mm clears it by 1.09 mm all round, 2.9 mm on the axis.
  - "About half as long" (11 mm) was not reachable. With a 13 mm hole the duct's ring meets the dipped floor up to 14.5 mm from the inner end. E7 is 70 % of the first duct's length, and its free length is 69 % of the first duct's.
- **The base rows of the floor test come from 2d's `floor-equal-thin.json`.** The new runs compute the same base figures again with the same tool.

## One row per trial

| Trial (base) | Built | Unexpected failures (on the base too?) | Expected failures | R_thumb nominal / print vs 12 mm | Hash | Capped air cm³ | Capped mode ×F6 | Blend |
|---|---|---|---|---|---|---:|---:|---|
| `oot-floor-rthumb-duct-near-v638` (`oot-floor-v638`) | yes | hole_limits[print] (no), hole_limits[nominal] (no) | none | 14.11 / 13.12, over | 5d6c7fc27fa2 | 63.805 | 1.400 | P4-bowl-sculpt-grip-75-cone-neck-lean-exp-oot-floor-rthumb-duct-near-v638-review.blend |
| `oot-floor-thin-rthumb-tube-v638` (`oot-floor-thin-v638`) | yes | hole_limits[print] (no), hole_limits[nominal] (no), voicing_keepouts (yes) | none | 14.39 / 13.47, over | 5d6c7fc27fa2 | 63.801 | 1.230 | P4-bowl-sculpt-grip-75-cone-neck-lean-exp-oot-floor-thin-rthumb-tube-v638-review.blend |

`oot-floor-rthumb-duct-near-v638`:
- `hole_limits[print]`: R_thumb 13.12 mm above the 12 mm pad limit
- `hole_limits[nominal]`: R_thumb 14.11 mm above the 12 mm pad limit

`oot-floor-thin-rthumb-tube-v638`:
- `hole_limits[print]`: R_thumb 13.47 mm above the 12 mm pad limit
- `hole_limits[nominal]`: R_thumb 14.39 mm above the 12 mm pad limit
- `voicing_keepouts`: inside: 0 of 3000 sample points within 10 mm of the labium are plastic; free depth below the window 10.3 mm; no tube inside the keep-out; outside: 4432 points of the surface inside the 45° flare from the window rim (the plastic above the outer face stands at most 90° steep seen from the rim, 4.2 mm high; allowed up to 45°)

## The duct as built

| | first duct `oot-floor-rthumb-tube-v638` | `oot-floor-rthumb-duct-near-v638` | `oot-floor-thin-rthumb-tube-v638` |
|---|---|---|---|
| R_thumb kernel nominal / print, mm | 14.75 / 13.92 | 14.11 / 13.12 | 14.39 / 13.47 |
| length from the inner end, mm | 22.0 | 15.5 | 18.0 |
| inner diameter, mm | 19.69 | 18.56 | 19.05 |
| floor from the inner end on the axis (near / far face), mm | 17.89 / 18.71 | 11.52 / 12.32 | 14.26 / 15.07 |
| free length in the chamber, median round the duct (least–most), mm | 18.5 (16.0–18.9) | 12.8 (9.7–13.0) | 15.0 (12.8–15.2) |
| past the floor on the axis, mm | 3.29 | 3.18 | 2.93 |
| least past the floor all round (fixed ring check, 72 points), mm | 0.70 | 0.96 | 1.09 |
| outlet to the roof, mm | 10.2 | 16.7 | 7.6 |
| window side's section under the floor, base → trial, at the narrowest station (x 20–31) | 435 → 72 mm² at x 25 (84 % closed) | 435 → 42 mm² at x 25 (90 % closed) | 406 → 106 mm² at x 26 (74 % closed) |
| hanging inside, rough mesh figure, upright / leaning mm² | 793 / 778 | 591 / 576 | 669 / 665 |

## The floor test in both conventions, hole by hole

Cents, floor present minus removed, 2 mm cells (3 mm in brackets); next resonance with holes closed, × F6. **Walls kept**: only the floor becomes air. **Walls removed**: the duct's wall becomes air too, as the real instrument's stored reference does. The real figures are the study's own (fitted k_hole), the same in both blocks.

k_hole 0.938:

| Body | convention | A4 | sub1 | sub2 | L_index | L_thumb | R_thumb | next resonance |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| real OoT | (its own) | -50 (-50) | -29 (-28) | -17 (-16) | -29 (-29) | +1 (+0) | -71 (-70) | 1.06 |
| `base oot-floor-v638` | – | -16 (-17) | +6 (+5) | +9 (+9) | -6 (-6) | +1 (+0) | +18 (+18) | 1.49 |
| `base oot-floor-thin-v638` | – | -33 (-35) | -1 (-2) | +4 (+3) | -8 (-12) | -3 (-5) | +18 (+18) | 1.30 |
| `first duct oot-floor-rthumb-tube-v638` | walls kept | -51 (-52) | -23 (-24) | -14 (-16) | +10 (+9) | +9 (+9) | -13 (-16) | 1.31 |
| `first duct oot-floor-rthumb-tube-v638` | walls removed | -46 (-48) | -20 (-21) | -7 (-9) | +25 (+25) | +21 (+22) | -55 (-54) | 1.31 |
| `oot-floor-rthumb-duct-near-v638` | walls kept | -74 (-75) | -43 (-45) | -31 (-32) | +17 (+17) | +13 (+12) | -2 (-6) | 1.34 |
| `oot-floor-rthumb-duct-near-v638` | walls removed | -68 (-69) | -37 (-38) | -24 (-24) | +27 (+28) | +23 (+23) | -26 (-24) | 1.34 |
| `oot-floor-thin-rthumb-tube-v638` | walls kept | -71 (-73) | -32 (-34) | -22 (-23) | +7 (+5) | +7 (+6) | -25 (-31) | 1.19 |
| `oot-floor-thin-rthumb-tube-v638` | walls removed | -68 (-69) | -31 (-31) | -17 (-17) | +18 (+17) | +14 (+13) | -67 (-71) | 1.19 |

k_hole 0.8:

| Body | convention | A4 | sub1 | sub2 | L_index | L_thumb | R_thumb | next resonance |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| real OoT | (its own) | -50 (-50) | -29 (-28) | -17 (-16) | -29 (-29) | +1 (+0) | -71 (-70) | 1.06 |
| `base oot-floor-v638` | – | -16 (-17) | +7 (+6) | +10 (+9) | -11 (-11) | -3 (-3) | +17 (+17) | 1.49 |
| `base oot-floor-thin-v638` | – | -33 (-35) | +1 (-1) | +6 (+4) | -14 (-19) | -7 (-10) | +17 (+17) | 1.30 |
| `first duct oot-floor-rthumb-tube-v638` | walls kept | -51 (-52) | -21 (-22) | -13 (-14) | +7 (+6) | +8 (+8) | -19 (-22) | 1.31 |
| `first duct oot-floor-rthumb-tube-v638` | walls removed | -46 (-48) | -18 (-20) | -6 (-7) | +22 (+21) | +20 (+20) | -71 (-70) | 1.31 |
| `oot-floor-rthumb-duct-near-v638` | walls kept | -74 (-75) | -41 (-43) | -29 (-30) | +15 (+15) | +13 (+12) | -6 (-11) | 1.34 |
| `oot-floor-rthumb-duct-near-v638` | walls removed | -68 (-69) | -36 (-36) | -22 (-22) | +25 (+26) | +23 (+23) | -37 (-35) | 1.34 |
| `oot-floor-thin-rthumb-tube-v638` | walls kept | -71 (-73) | -30 (-32) | -20 (-21) | +4 (+1) | +5 (+3) | -32 (-39) | 1.19 |
| `oot-floor-thin-rthumb-tube-v638` | walls removed | -68 (-69) | -29 (-29) | -15 (-15) | +14 (+13) | +11 (+11) | -84 (-88) | 1.19 |

