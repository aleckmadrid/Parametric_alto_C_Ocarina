# Verify N4: volume bypass on the right thumb, cell network only (2026-12-08)

Independent check of `tools/bypass_trunk_network.py` (commit f10270b9) and its output
`addon_out/night-2026-12-08/bypass-network/bypass-network.{md,json}`. Synthetic, pre-calibration: every pitch is the
uncalibrated ECAN3 cell network's (a model that splits the chamber air into small cells joined by passages). Started
00:47, finished about 01:05. Scratch scripts and logs are in `verify/N4/`.

## Result first

- **The numbers reproduce exactly.** The rerun matched the copied JSON on all 1082 values (to 1e-9), and the `.md` came out byte-identical. The unit test passes (2 tests).
- **The gate verdict holds: no shape is worth a print test.** No shape raises E6 (the note that opens R_thumb). My own runs and a hand model agree on the sign. The model choices I could test all push *toward* the bypass, and once they are removed every shape moves further from +15 cents.
- **One finding changes the story, though not the verdict.** The pocket's small gain is mostly an artefact of the model. The network spreads R_thumb's opening over every cell within 7 mm, and that reaches through the pocket's slot into the pocket. So 6.4 % of the hole (8.4 % on the finer grid) drains the pocket without passing its neck. With the hole kept out of the pocket:
  - the pocket's D6→E6 step falls from +10.8 to +3.2 cents (finer grid: +14.9 to +3.5);
  - its tuned-twin R_thumb becomes 12.59 mm nominal, not 12.09 (control 12.62). The finer grid's "11.83 mm, under the limit" should not be trusted.
- **The writer's first reason is only partly right.** The notes from E5 to A5 flatten mainly because the long shapes block 20 to 38 % of the chamber's narrowing tail. That is not mainly the device air resonating. A solid block with the trunk35 outline gives E5–G5 −12 to −13.5 cents on its own.

## Claims checked

| Claim (writer's file) | Check | Status |
|---|---|---|
| Whole JSON / md | Rerun after copying the originals to `verify/N4/*.orig.*`. 380 s, peak 1.94 GB | Reproduced, identical |
| `tests.test_bypass_trunk_network` | Ran | Passes (2 tests) |
| E6 change: trunk35 −19.1, trunk20 −33.0, pocket −4.9 c (finer grid pocket −4.6) | Rerun, and my own solve of the same networks (`n4_attach_sensitivity.py`) | Reproduced |
| D6→E6 step: −8.1 / −32.7 / +10.8 c (finer grid pocket +14.9) | Same | Reproduced as numbers. The pocket's figure is mostly an artefact (row "pocket bypass is real" below) |
| Trunks closed at the far end, open only at the mouth | Faces between trunk air and chamber air (`n4_geometry_check.py`, voxel 0.4) | Confirmed: all 906 contact voxels sit on the mouth plane (s = −5.49 mm), 0 elsewhere. Trunk air is one piece |
| Pocket open only through its slot | Same | Confirmed: 80 contact voxels, all at the slot. With the slot removed the pocket is sealed. Pocket air 1.88 cm³, slot 12.8 mm² |
| Walls seal at the cell size used | Same; cells cannot cross a wall (watershed inside the air) | Confirmed: 1.2 mm = 3 voxels. The cell builder drops no air beyond the control's own 4 stray voxels |
| Hole attached inside the trunk's open end | Attachment cells of R_thumb | Mostly: 77 % of the hole's weight is in trunk cells (11 % beyond the hole). **23 % is in chamber cells outside the mouth** (up to 3.7 mm out). This under-models the mouth's pinch |
| R_thumb needs, 2a (network, R_thumb alone): trunk35 14.31 (12.19) mm | Put 12.186 mm print back into the network | Reproduced: E6 lands +0.000 c from the control. Nominal by the conductance ratio 14.308 |
| R_thumb needs, 2b (lumped): 13.83 / 14.73 / 12.93 mm | Recomputed by hand from the JSON's rises, my own inversion of G = A/(t + k d) | Reproduced to 3 decimals |
| R_thumb needs, 2c (tuned twin): pocket 12.09 mm | Replayed its window and 12 hole ratios | Self-consistent: every note within 0.00 c of the control. But it rests on the artefact: **12.59 mm** with the hole kept out of the pocket (trunk35: 14.72, not 13.46) |
| Next resonance, holes closed: control 2007, trunk35 1924, trunk20 1915, pocket 1836 Hz (finer grid 1744 against 2002) | Rerun, plus a hand estimate | Reproduced. Plausible: a 35 mm closed trunk alone resonates at 2226–2481 Hz (c/4L, with or without a 4 mm end correction). That is above the chamber's 2007 Hz mode, so it pulls that mode down. The pocket's own resonance is 1748 Hz (neck as the network passes it) to 2156 Hz (formula neck). The finer-grid 1.25 × F6 sits under the 1.30 screen, as the writer says |
| Bypass/main pressure: open 0.80 / 0.64 / 1.18, closed 1.48 / 1.21 / 1.84 | Rerun. Hand model for D6 | Reproduced. The trunks' D6 flattening matches a closed-tube compliance: trunk35 −10.7 c by hand against −11.0 network; trunk20 −1.9 against −0.3 |
| Pocket "neck passes a third or less" | Formula conductance 2.89 mm against the hole's 8.62 mm | 0.335 (reported 0.34), a hair over a third. As the network passes it, about 1.9 mm (0.22): I inverted the network's closed pressure ratio 1.84 |
| Reason (1): device resonance flattens E5 to D6 | Hand tube model; solid-block test (`n4_solid_block.py`) | **Differs for E5–A5.** At E5 a 35 mm closed tube is only about 1.08 × its volume (−3.7 c), and the network shows −16.7. A solid block of the same outline (beyond s = 6.4 mm, air held) gives E5 −11.9, F5 −13.5, G5 −12.2 alone (pocket outline −7.2 / −9.3 / −8.5). The trunk35 takes 20–38 % of the chamber's cross-section from x = 25 to 57 mm, where the chamber narrows toward R_ring and R_pinky (`n4_cross_section.log`). Reason (1) is right at D6 |
| Reason (2): the roof makes the mouth a pinch | Hand model, confined attachment | Agree, and it is worse than shown. With the hole kept inside the trunk: trunk35 E6 −29.6 (step −18.5), trunk20 −44.9 (step −44.5) |
| "The bypass itself is real but small: the pocket's step +10.8" | Hole attachment kept out of the pocket | **Differs**: step +3.2 c (coarse), +3.5 c (finer grid); E6 −12.4 / −15.8 |
| Finer grid: tuned twin R_thumb 11.83 mm, other side of 12 mm | Same artefact (8.4 % of the hole in the pocket) | Not trustworthy. The confined coarse twin is 12.59 mm. I did not run the confined finer twin |
| Air held: walls' air given back | Read `hold_volume`. Compared raw | Fair. The trial's volume is its air, and the build's loft rescales to it. Without it (raw), E6 is +0.6 / −20.3 / +7.7 c, still under 15. The raw lift is lost air (A4 +11 to +19 c), not a bypass |
| Control by the same code path | Read `run_grid` | Yes: same loader, cell builder, window conductance (fitted once on the control's A4), hole conductances and closed chimney volumes. Small, favourable difference: the trunk's smaller attachment region gives R_thumb 10.19 mm network-side against the control's 10.06 (+1.3 %, about +2 c for the trunks) |
| Sign of "E6 change" | `ok.cents(shape, control)` | Correct: positive means higher. "Every one lowers it" is right |
| Attachment radius 4 mm instead of 7 | `n4_attach_sensitivity.py` | Same sign, slightly worse: −22.4 / −36.0 / −6.7 c |

## Independent estimate (hand model, `verify/N4/n4_lumped.py`)

The hand model has three volumes:
- the main chamber;
- a hole node: the air around R_thumb, joined to the main chamber through the trunk's mouth (conductance Gm) and to the outside through the hole;
- behind the hole node, a closed stub (A·tan(kL)/k) or a pocket on a neck.

The total air is held at 75 cm³, as the script holds it.

- **Trunk, E6 against Gm.** trunk35: −62 c (Gm 8 mm), −34 (20), −21 (40), −3.7 (no pinch). trunk20: −74, −40, −23, −0.3. **It is never positive.** The stub's air is bypassed only because the hole node's pressure drops, and that drop *is* the pinch. In series, the mouth always costs the hole more conductance than the bypassed air gains. The network's −19 / −33 sit at an equivalent Gm of about 40 / 25 mm, which is plausible for a 145 mm² mouth 5.4 mm from the hole's centre.
- **Ceiling.** If the bypass air vanished at E6 with no pinch at all: trunk35 +29, trunk20 +12, pocket +22 c. A trunk cannot reach that, because pinch and bypass come together.
- **Pocket** (1.9 cm³). Here α is the pressure at the neck's mouth over the main chamber's, with the hole open. With the formula neck (2.89 mm): E6 −12.7 (α 1), +4.4 (α 0.5), +22 (α 0). With the neck as the network passes it (1.9 mm): −27, −3.4, +22. The network's −4.9, with an open pressure ratio of 1.18, matches α ≈ 0.5. To pass +15 the pocket would need α ≲ 0.2 *and* a stiffer neck, so its neck mouth would have to sit almost in the hole's own throat.
- **Verdict of the estimate.** Every shape moving E6 down is physics: the pinch, the device's resonance below its own note, and the outline. It is not mainly an artefact of how the shapes were cut. The artefacts I found (attachment through the mouth and through the slot, the de-embedding) all favour the bypass.

Not explained: in the network, trunk20 is 14 c worse than trunk35 at E6. The hand model gives only 2 to 6 c between them at equal Gm. Part of it may be that the 7 mm attachment covers nearly all of trunk20's 9 mm stub. It does not affect the verdict.

## Wrong or risky in the code

1. **The hole attachment leaks through openings** (`chamber_sheet_network.network` → `cn.attach_opening`, radius 7 mm geodesic). For the pocket it reaches through the slot and carries most of the pocket's gain. For the trunks it reaches past the mouth and softens the pinch. The writer lists "validated on plain holes, never on a hole inside a channel" as a risk but did not test it. It decides the pocket's step and its tuned-twin size. It needs a fix (keep a hole's attachment on its own side of any constriction narrower than the hole) or a stated `shortcut:` marker before these figures are used again.
2. **"E6 change" and "step" mix the bypass with the outline's own effects.** A solid block of the same outline already costs E6 3.6 c (trunk35) or 7.0 c (pocket), and narrows the step by 9.9 c or 12.4 c. The gate asks for E6 against the unmodified body, so the verdict is right. But the ranking text calls the step "the bypass's own effect", and it is not. Placing the shapes along +X, where the chamber narrows, costs pitch on its own.
3. Minor: the pocket's neck is 0.335 of the hole by the formula, not "a third or less". The network passes about 0.22, so the shape does meet the rule as the network sees it.
4. The finer-grid repeat runs only the best shape, so the coarse ranking of the other two is not grid-checked.

## Geometry in the JSON for a builder

Nearly enough for a first cut:
- what it gives: the frame (add-on frame of the build JSON, stated; it differs from the hand-over blend's frame); R_thumb's inner centre and axis; the direction (+X); inner widths, depths and walls; the closed end's position; the pocket's position, length and slot; the volumes; the centreline height of the thumb face every 2.4 mm.
- what is missing:
  - the face height across Y. The roof follows a face that is closed over 26 mm along X and smoothed 3 mm, not a plane, so off the centreline the roof height is only in the code's recipe.
  - a note that the face is 3.7 mm above the hole's actual centre (−0.75 against −4.49 mm), because it bridges the dimple around the hole, and that the roof rises about 6 mm along trunk35.

A builder would need `thumb_face()` itself or a mesh to cut the same shape.

## Ranking and gate verdict

- **Ranking (pocket, then trunk35, then trunk20): I agree with the order.** It holds on E6 change, on step, and with the hole attachment confined: pocket −12.4, trunk35 −29.6, trunk20 −44.9 c.
- **"Build first, if anything: the pocket": I disagree.** Its tuned-twin advantage disappears when the hole is kept out of the pocket (12.59 against the control's 12.62 mm). I would say: build none.
- **Gate verdict: I agree, no shape reaches +15 c.** The label "a trim" is the gate's wording. Strictly, these shapes do not trim E6 up at all: all three lower it.

## Not checked

- The finer grid with the confined attachment for the trunks, and the confined finer-grid tuned twin of the pocket.
- Which attachment rule is physically right for a hole inside a channel. Only a print or a finer acoustic model (finite elements) can settle it.
- Tone, print pose, the roof overhang, and the two `variant-` rows (beyond reading them).
- The network itself (uncalibrated, 20–35 cents RMS against the tuned ECAN3 instruments).
