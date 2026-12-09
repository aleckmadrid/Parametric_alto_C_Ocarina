# 2d · A thinner, longer body under the floor: `oot-floor-thin-v638` (night of 2026-12-08)

Nothing here has been printed or measured. The 63.8 cm³ bodies carry the trial voicing `5d6c7fc27fa2` (window 8.89 × 7.18 mm), which has never been measured. Every pitch figure is the **uncalibrated** cell network's.

## The result first

- **The thin body builds and exports, but it fails one check that `oot-floor-v638` passes: `voicing_keepouts`.** The inside of the window is clear. The free depth below the window is 10.3 mm against the 10 mm keep-out, where the base body has 14.0 mm. The failure is outside: 4,432 surface points stand inside the 45° flare from the window's rim, up to 4.2 mm high. The base body has none. On the flatter body the outside next to the window rises above it. This is most likely the neck's foot, whose base ring is fixed in millimetres, or the shell sitting higher next to the window. I did not look into it further. **As built, this body is not a candidate for print.** It is a desk trial of the shape.
- **No new code was needed.** One existing preset parameter does it: the seed's depth stations (`height`) times 0.65, as a code-only override in `CHAMBER_TRIALS`. No preset was edited. The volume solve made the body 16 % longer (loft 142 mm against 123) and wider.
- **The shape reached is near the targets but not on them.** One factor cannot reach both, because at a fixed volume a larger plan means a shallower mean depth.
  - Plan area: 4,521 mm² on the loft (base 3,370 by the same measure; target 4,150, so 9 % over).
  - Deepest section of the loft: 22.0 mm (base 29.2).
  - Depth of the air at the floor: 24.8 mm at the floor's middle, 29.2 mm at its deepest. The base has 32.0 and 34.4; the target is about 19.5 mm.
  - The section stays an ellipse; the real chamber is a crescent. Getting nearer would need the section's shape changed, which is new body work and the owner's call.
- **The body is a lever on the low end, by the uncalibrated cell network** (cents with the floor against the same body with its floor turned into air, k_hole 0.938):
  - A4 −33 cents, against −16 on the base and −50 on the real OoT. The gap halves, 35 → 17.
  - sub1 (B4) −1 against +6 (real −29); sub2 (C5) +4 against +9 (real −17). These gaps shrink only a little, 35 → 28 and 26 → 21.
  - L_index: −8 against −6 (real −29). Hardly changed.
  - **R_thumb: +18, exactly as on the base (real −71).** The body does not touch this gap. It needs the passage through the floor (doc 15, steps 1b and 2b).
  - The next resonance comes down to 1,813 Hz (1.30 × F6) from 2,087 (1.49). The real OoT has 1.06.
- **Right thumb: 11.00 mm nominal and 9.47 mm print, under the 12 mm pad limit**, as on the base body at this volume. Voicing hash `5d6c7fc27fa2`: the trial voicing of the 63.8 cm³ bodies, never measured. Air 63.80 cm³.
- **Rerun check:** the base body `oot-floor-v638` was run again in the same analysis. It matches the stored results within 0.07 cents.

## The trial

| Trial | Built | Unexpected failures | R_thumb nominal / print (pad limit 12 mm) | Voicing hash | Air cm³ | Review blend in `owner_review/` |
| --- | --- | --- | --- | --- | --- | --- |
| `oot-floor-thin-v638` | yes | voicing_keepouts (passes on oot-floor-v638; passes on pockets-v638) | 11.00 / 9.47 | `5d6c7fc27fa2` | 63.800 | P4-bowl-sculpt-grip-75-cone-neck-lean-exp-oot-floor-thin-v638-review.blend |

Expected failures: none. Warnings: shell_hole_walls, ergo_finger_pitch, ergo_hand_span, ergo_subholes, ergo_thumbs (on `oot-floor-v638`: shell_hole_walls, ergo_finger_pitch, ergo_hand_span, ergo_subholes, ergo_thumbs). R_thumb on `oot-floor-v638`: 11.00 / 9.46 mm.

- `voicing_keepouts`: inside: 0 of 3000 sample points within 10 mm of the labium are plastic; free depth below the window 10.3 mm; no tube inside the keep-out; outside: 4432 points of the surface inside the 45° flare from the window rim (the plastic above the outer face stands at most 90° steep seen from the rim, 4.2 mm …

## The shape reached

Two measures. The loft is the analytic chamber at the scale the build solved (no pockets, voicing pocket or floor); the handover's 3,258 mm² for the seed is this measure. The air is the capped air mesh on 0.4 mm voxels; its depth at the floor runs from the inside of the deck to the inside of the thumb face, through the floor.

| | Target (real OoT) | `oot-floor-thin-v638` | `oot-floor-v638` |
| --- | ---: | ---: | ---: |
| Depth stations | | × 0.65 | × 1 |
| Loft plan area | 4,150 mm² | 4,521 mm² | 3,370 mm² |
| Loft length | | 142.2 mm | 122.8 mm |
| Loft, deepest section | | 22.0 mm | 29.2 mm |
| Air plan area | | 4,500 mm² | 3,363 mm² |
| Air length along the body | | 141.6 mm | 122.4 mm |
| Air depth at the floor, deepest / at its middle | about 19.5 mm | 29.2 / 24.8 mm | 34.4 / 32.0 mm |
| Floor plan, share of the chamber's plan | 1,689 mm², 41 % | 2,612 mm², 61 % | 2,038 mm², 63 % |

## The floor against the real one, hole by hole

Cents: floor present minus floor removed (the same body with its floor turned into air), k_hole 0.938 for every hole, window fitted so each body with its floor plays A4. Real OoT: the stored figures at 2 mm cells (`addon_checks/chamber-experiments-2026-12-06/floor-equal-ecan-oot.json`). Ours: 3 mm / 2 mm cells. The two instruments open their holes in a different order from A5 up, so each row pairs one OoT note with ours by hole, as doc 15 section 3 does.

| Hole | OoT: note, cents | `oot-floor-thin-v638`: note, cents (3 / 2 mm) | `oot-floor-v638`: note, cents (3 / 2 mm) | Gap to the OoT, thin / base |
| --- | ---: | ---: | ---: | ---: |
| **(none)** | A4 -50 | A4 -35 / -33 | A4 -17 / -16 | 17 / 35 |
| **sub_L** | B4 -29 | B4 -2 / -1 | B4 +5 / +6 | 28 / 35 |
| **sub_R** | C5 -17 | C5 +3 / +4 | C5 +9 / +9 | 21 / 26 |
| R_pinky | D5 +5 | D5 +9 / +10 | D5 +12 / +13 | 4 / 7 |
| R_ring | E5 +12 | E5 +12 / +13 | E5 +14 / +15 | 1 / 2 |
| R_middle | F5 +11 | F5 +14 / +14 | F5 +15 / +15 | 4 / 4 |
| R_index | G5 +0 | G5 +11 / +11 | G5 +11 / +10 | 10 / 10 |
| L_pinky | A5 +10 | F6 +17 / +18 | F6 +18 / +18 | 8 / 8 |
| L_ring | B5 +3 | A5 +11 / +11 | A5 +10 / +10 | 8 / 7 |
| L_middle | C6 -10 | B5 -7 / -4 | B5 -2 / -2 | 6 / 8 |
| **L_index** | D6 -29 | C6 -12 / -8 | C6 -6 / -6 | 21 / 23 |
| L_thumb | E6 +1 | D6 -5 / -3 | D6 +0 / +1 | 3 / 0 |
| **R_thumb** | F6 -71 | E6 +18 / +18 | E6 +18 / +18 | 89 / 89 |

Next resonance (window open, every hole closed, 2 mm cells): ecan-oot 1,487 Hz (1.06 × F6), oot-floor-thin-v638 1,813 Hz (1.30 × F6), oot-floor-v638 2,087 Hz (1.49 × F6).

## What was not checked

- The shape uses one existing parameter only: the seed's depth stations (`height`) times 0.65, set as a code-only override in `CHAMBER_TRIALS` (no preset edited). The volume solve made the body longer and wider. Its section stays an ellipse, not the real crescent; plan and depth cannot both reach the target with one factor.
- The window's 4 mm move toward the bulb is converted with the 75 cm³ chamber length (`CHAMBER_LENGTH_75_MM`, a known shortcut); on this longer body it moves about 4.5 mm.
- The floor keeps the `oot-floor` recipe in millimetres (scaled only by the volume), so on the longer body it covers a different share of the plan.
- No print-pose study of this body: the tool's labels need a floor-free control of the same body, and its outside check compares every body with the 75 cm³ prefab.
- The network is not calibrated; the per-hole pairing assumes the study's reading of the OoT's fingering.

