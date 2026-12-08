# Verify 2b · right thumb through the floor (independent check, 2026-12-08)

Checked from commit 2b25401b's code and the output files only. No Blender build, no Blender test suite, nothing changed outside this folder. Every pitch figure is the uncalibrated cell network's. Nothing here has been printed. The trial voicing `5d6c7fc27fa2` has never been measured.

## Result first

- **All three bodies are built and exported, and their checks are as the builder says.** Duct: only `hole_limits` fails (R_thumb 13.92 print / 14.75 nominal). Collar: nothing fails. Narrow tube: `hole_limits` and `topology` fail. The topology failure is 3 self-intersections with the genus right. All five bodies have hash `5d6c7fc27fa2`, built and expected.
- **The `topology` change is correct accounting, not a looser check.** I computed the genus (the number of handles) of each exported body myself: base 13, pockets 13, collar 13, duct 14, narrow 14. The capped air has genus 1 on the duct and narrow bodies and 0 on the others: the air wraps round a new solid post (shell, then passage, then floor). Bodies built before tonight keep their verdicts. Limit: the genus cannot tell a joined passage from one standing in a floor opening with a ring gap, because both give 14. I checked the joint directly instead (below).
- **The duct and the narrow tube are built as intended.** Each is closed round from the shell to its outlet and passes the floor all round, with at least 0.65 mm / 0.6 mm to spare. Each is joined to the floor with no gap, its outlet is open on the finger side with about 10 mm clear, and R_thumb's bore is clear. The duct stands right at the floor's free edge, though: about 40° of its circumference (about 11 %) has no floor beside it.
- **The comparison with the real instrument is not like for like. This changes the headline.** The real instrument's reference turns the floor *and the duct walls* into air: in `1b.md` the duct walls are counted as free walls. The new `sheet_as_air` keeps the passage's wall. I reran the analysis with the duct wall also turned into air, as the reference does. The duct trial's R_thumb floor step is then **−55 c** (k_hole 0.938, 2 and 3 mm cells), and −71 c at k_hole 0.8, against the real −71. With the floor alone it is −13 / −16. So "the duct covers about a third of the gap" holds only under the builder's convention. Under the reference's convention it covers about 80 % of the gap, or all of it. (k_hole is the hole end correction: 0.938 is the value fitted to the real instrument, 0.8 the one the kernel sized our holes with. Only a print can measure it.)
- **The duct's large A4 step (−51 c, real −50) is real geometry, not an effect of what the removal removes.** The duct is a 21.5 mm pillar joined to the floor at its free edge. At its station it closes off about 83 % of the window side's cross-section under the floor: 443 mm² becomes 75 mm². With the floor present, A4 drops 39 c below the base body. With the floor removed and the duct left standing, it is only 8 c below. The match with the real −50 is a different mechanism, so most likely a coincidence.
- **Code risk: the duct's all-round floor check never ran.** The record has `sheet_far_face_ring_mm: null`, so `beyond_sheet_all_round_mm` (3.29) is just the value on the axis. The real all-round margin is 0.65 mm. The refusal meant to catch a passage end buried in the leaning floor (the narrow tube's first try) would let such a duct through on this body.

## 1. Bodies, checks, air, mode

| Body | Fails (`cone-neck-checks.json`) | Also on oot-floor-v638 / pockets-v638? | Hash | Capped air cm³ | First capped mode × F6 |
|---|---|---|---|---:|---:|
| oot-floor-v638 | none | | 5d6c7fc27fa2 | 63.802 | 1.45 |
| pockets-v638 | topology (2 self-intersections, from its 2026-12-07 build) | | 5d6c7fc27fa2 | 63.803 | 1.48 |
| duct `…-rthumb-tube-v638` | hole_limits[print], [nominal] | no / no | 5d6c7fc27fa2 | 63.806 | 1.38 |
| collar `…-rthumb-collar-v638` | none | | 5d6c7fc27fa2 | 63.802 | 1.43 |
| narrow `…-rthumb-narrow-v638` | hole_limits ×2, topology (3 self-intersections, genus 14 = 14) | no / no, no / yes | 5d6c7fc27fa2 | 64.057 | 1.36 |

- **Air off target: the narrow tube, +0.257 cm³ (+0.40 %, limit 0.5 %; about −3.5 c at A4).** The tube is built after the volume solve, and its bore cuts through the floor. That gives back floor plastic as air: about 0.14 cm³ plus the lean. The part of the tube wall inside the floor (about 0.05 cm³) is counted as displacement twice. My estimate of the two is 0.19 to 0.26 cm³, consistent with the excess.
- I did not locate the narrow tube's 3 self-intersections. There is no tool for it here without rtree. The builder places them at the neck.

## 2. The `topology` change

The expected genus is openings − 1. Base: 12 holes + window + windway mouth = 14 openings → 13. A passage joined to the shell at the hole and to the floor closes one more loop of plastic: 14. My counts from the meshes (Euler characteristic, trimesh, all single watertight shells): base 13, pockets 13, collar 13, duct 14, narrow 14, matching the check's expectation on every body. The capped air confirms it independently: genus 1 on the duct and narrow bodies, 0 on the other three. That is a real handle.

- The check still fails a passage that ends short of the floor: that gives 13 against 14. It cannot see a ring gap between passage and floor, which also gives 14. This is not a loosening, but it is not a seal test either.
- Old bodies: `joined_passages` is absent from their records, so +0 and no verdict changes. Pockets' failure is its own self-intersections. No limit was changed and no expected failure was added (`expected: false` on all three).

## 3. The passages, measured on the exported body and capped air (0.15 mm voxels)

s = mm inward from R_thumb's inner end along its axis; r = radius from the axis; θ = 0 toward the tail (+x), 90° toward +y (the floor's free edge).

| | Real OoT (1a.md) | Duct (built) | Narrow tube (built) |
|---|---|---|---|
| Hole | 11.86 mm d_eq | 13.92 mm, bore clear (no plastic inside r < 6.66 from the skin to s = 26) | 15.11 mm, bore clear |
| Passage bore | lens 21.4 × 16.7 | 19.7 mm (r 9.85; 9.75 to 9.95 from s = 5.5 to 21.5) | 15.1 mm (r 7.55 to 7.6) |
| Wall | 0.72 (0.9 by the verifier) | 0.90 mm (0.75 to 0.95) | 1.20 mm (1.05 to 1.25) |
| Closed round | 12.0 mm rim to outlet | 0 of 36 directions open from s = −1.0 to 21.5 | the same, to 21.5 |
| Free in the chamber | 9.6 mm | about 19 mm (s 3 to 22) | about 19 mm (s 2 to 21.5) |
| Past the floor's far face | outlet at the floor | 0.65 mm on the bulb side (θ 180 to 200°, floor top 21.35) to 3.9 mm on the tail side | 0.6 mm (floor top 20.9) to about 3.4 mm |
| Floor joined | on the window's side | no air gap on any of 154 directions that have floor beside it; on θ 62 to 102° (about 11 %) the duct stands past the floor's free edge | joined, no gap, on all 180 directions |
| Clear beyond outlet | 12.5 mm to the finger face | 10.2 mm on the axis (record 10.23) | 10.85 mm (record 10.78) |

- Near the duct's root (s 0.5 to 5), the thumb pocket's cup wall reaches inside the duct's radius on part of the circumference: r down to 8.2 mm. That is a step, not a blockage. I found no new sliver there: thin cuts appear just as often on the base body, where the rays graze the cup.
- **Air paths from the window** (geodesic, 0.4 mm voxels, from the window cells the network uses). Inside the duct the path is 56 mm (s = 5), 51 mm (s = 10) and 47 mm (s = 15); just past the outlet, 45 mm. Just outside its wall at s = 10 the path is 15 mm (bulb side), 24 mm (−y), 34 mm (+y, toward the free edge) and 42 mm (tail side). So the duct's air is not the window's air: it joins the window side only through its outlet, round the free edge. Real instrument: 60.6 inside, 59.4 past the outlet, 40.2 / 67.8 / 54.0 just outside.
- **Collar.** The floor sits 10.6 to 10.8 mm from the hole's inner end on the axis (base 17.8 to 17.9). It is 4 to 6 mm over the chamber wall at r 11 to 14 mm, the rim of the 6.7 mm thumb-pocket cup. The hole still opens on the window's side: paths to its attached cells are 18 to 36 mm, the same as the base. So this is not 1a's reading B (floor 4.1 mm from the hole); it is a softer version, and the builder says so.
- **Side effect not reported.** The dip moves about 4.8 cm³ of air from the window side to the finger side: under the floor 26.6 → 21.8 cm³, over it 20.3 → 25.1. The record's `finger_side_share` of 0.43 is the value from before the dip, as the docstring warns. It does not describe the built collar.

## 4. Kernel sizes

| | R_thumb nominal | print | chimney | over 12? |
|---|---:|---:|---:|---|
| base, collar | 11.00 | 9.46 | 1.99 | no |
| duct | 14.75 | 13.92 | 12.99 | yes |
| narrow | 15.57 | 15.11 | 23.49 | yes |

- **The arithmetic is sound.** The equivalent tube is 22 × A_hole / A_duct = 22 / 2 = 11.0 mm, and 1.99 + 11.0 = 12.99. The built duct's inside diameter is 13.92 × √2 = 19.69 mm, twice the area of the built (print) hole: consistent with what the kernel assumed.
- **Caveats.** There are no end corrections at the hole-to-duct step or at the outlet; the `shortcut:` note says so. Not in the note: the duct holds 6.7 cm³ of air (10 % of V0), which the kernel counts both as chamber volume and, through the equivalent tube, as neck inertance. The network counts it once.
- **Why the hole grows.** The real duct is about 4.5 mm equivalent (9.6 mm long, 2.14 × the hole's area). Ours is 11 mm, because our floor is about 18 mm from the hole against about 10 mm on the real instrument. So 14 to 16 mm thumb holes are what the files show.

## 5. The floor analysis: what is removed, and the table

- `chamber_floor_equal_analysis.py` turns the voxels of `<id>_sheet.stl` into air, after removing those already air or bore. On the duct body, the floor inside the duct is already air, and the duct's wall (1.10 cm³) stays. On the narrow body, the tube stays and its bore remains part of the hole's neck. Only the floor goes in every trial, so the trials are comparable with each other.
- The real reference turns all free walls into air, the duct walls included (`1b.md`: "removing the floor removes the duct"). So it is not comparable with ours for any hole the duct affects.
- **Rerun** of `… oot-floor-rthumb-tube-v638,oot-floor-v638 0.938 …/verify/floor-equal-tube-rerun.json`: identical to the builder's file (largest difference 5e-12).

Steps in cents (floor present minus floor removed), k_hole 0.938, 2 mm / 3 mm cells. The real instrument's L_index, L_thumb and R_thumb are its D6, E6 and F6. Next resonance: holes closed, window open, F6 = 1397 Hz.

| | A4 | sub1 | sub2 | L_index | L_thumb | R_thumb | next resonance |
|---|---:|---:|---:|---:|---:|---:|---:|
| real OoT | −50.4 / −50.5 | −28.9 / −27.7 | −16.6 / −15.7 | −28.6 / −28.5 | +0.7 / +0.2 | −71.0 / −69.5 | 1487 (1.06) |
| base | −15.7 / −16.5 | +6.1 / +5.1 | +9.4 / +8.5 | −6.0 / −6.0 | +0.6 / +0.5 | +17.9 / +17.7 | 2087 (1.49) |
| duct | −50.7 / −52.0 | −22.7 / −23.9 | −14.5 / −15.7 | +9.9 / +8.7 | +9.2 / +9.1 | −13.1 / −15.7 | 1826 (1.31) |
| collar | −37.9 / −39.3 | −12.0 / −13.4 | −4.8 / −6.2 | +13.4 / +13.6 | +16.7 / +16.4 | +14.7 / +13.4 | 2036 (1.46) |
| narrow | −34.9 / −31.6 | −8.7 / −6.7 | −3.2 / −1.4 | +5.7 / +5.2 | +10.0 / +10.2 | −10.3 / −10.1 | 1900 (1.36) |
| **duct, wall also as air (the reference's way)** | −46.4 / −48.1 | | | | | **−54.8 / −54.1** | |
| duct, wall also as air, k_hole 0.8 | −46.4 / −48.1 | | | | | **−70.7 / −70.0** | |

The same for the narrow tube (wall as air: R_thumb +6.4 / +6.1) is not a fair counterfactual. The hole keeps its 23.5 mm neck with no tube round it. Script and file: `v2b_ductair.py`, `v2b_ductair.json`.

## 6. Why the duct's A4 step is so large

- **Same window** (network against oot-floor-v638, 0.4:2):
  - base: 440.0 Hz with the floor, about 444.0 with the floor removed;
  - duct: 430.1 Hz with the floor (−39 c against the base), 442.0 with the floor removed and the duct still standing (−8 c).
  - So about four fifths of the change sits in the body with its floor.
- **Cross-section of the window side under the floor** at the duct's station (x = 22 to 28 mm):

  | | mm² | change |
  |---|---:|---:|
  | base | 442 to 444 | |
  | duct | 73 to 82 | −83 % |
  | narrow | 135 to 149 | −68 % |
  | collar | 256 to 263 | −41 % |

  The duct blocks about 370 mm², its own section: 21.5 mm wide over the floor's 18 mm height. Under the floor at that station it leaves a strip about 9 mm wide on the attached side, plus the free-edge region (about 130 mm²).
- **So the duct acts nearly as a wall across the window side.** The air on the bulb side reaches the window through that strip and round the free edge. With the duct wall also turned into air, the A4 step is still −46 to −48 c, so the effect belongs to the floor and the duct together. It is real geometry. The real instrument's −50 has another cause (its own floor and thin body), so the agreement is most likely a coincidence.

## 7. Where the network attaches R_thumb (0.4:2, 7 mm along the air)

- **Duct:** 275 cells, all inside the duct (r ≤ 9.36 < 9.85, s 0.8 to 8.2, paths 50 to 64 mm). Right side of the floor.
- **Collar and base:** all on the window side (s 0.5 to 7, paths 18 to 36 mm). Right side.
- **Narrow:** 526 cells, mostly past the tube's end on the finger side. About 3 to 5 % of the weight sits on cells whose path from the window is 36 mm or less, just outside the tube near the free edge (r 9.5 to 13.7, s 16.7 to 21.5): the window's side. The builder's 6 % is reproduced roughly, with a different classifier.

## 8. Hanging surface of the passage (upright: bulb on the bed; face hangs when its normal points down more than 47°)

| | passage faces hanging, upright / lean 24.1° mm² | of it: bore ceiling / underside | base, same region |
|---|---:|---:|---:|
| duct | 573 / 566 | 301 / 272 | 16 |
| narrow | 544 / 506 | 275 / 269 | 27 |

That adds about +557 mm² (duct) and +517 mm² (narrow), against the builder's +546 and +543. Inside, unsupported, in a closed body. Not checked in a slicer.

## 9. Code review

- **Default path untouched.** `dips=()` is the default, `passage_specs` is empty without the key, `size_body` returns early, the `bypass.inner_end` refactor keeps the same logic, and `sheet_as_air` is unchanged without passages. Forbidden files: no `presets/*.toml`, `params/` or `kernel/` file changed, and no check limit changed (`checks_geo` only adds the handle count). The key is general: any hole on a body with a sheet. It is out of the hash: the hash is unchanged on all trials.
- **Refusals.**
  - Sound: unknown kind or key, a non-positive value, an area ratio of 1 or less, a tube passage without `hole_tubes_mm`, a hole that is not on the body, no sheet, a dip without `follow`, a passage short of the floor.
  - **Gap:** `_ring_far_mm` returning no points is treated as a pass. On this body it returned none for the duct, so the "inside the sheet at its outer radius" refusal never ran, and the record's `beyond_sheet_all_round_mm` is the axis value. I could not find why without Blender. No test covers it.
- **`shortcut:` notes are honest as far as they go.** The equivalent-tube note does not mention that the duct's air is counted as both volume and inertance. The dip's gap is measured from the chamber wall 6 to 10 mm out, not from the hole. The docstring says so, and so does the report.
- **Tests are meaningful.**
  - The box test checks closed round, joined, open at both ends, and both refusals; the step case exercises the ring check.
  - The sizing test checks that the duct sizes like a tube of half its length and builds no tube.
  - Missing: a ring with no hits, a passage at the sheet's free edge, and a dip over a hole in a cup.
- **Process.** The duct took a third try against a one-retry rule. It is disclosed.

## 10. Blends

The three review blends exist and are byte-identical to the copies in `owner_review/` (`cmp`). I opened the duct's copy read-only in Blender. The whole body spans Z −29.5 to 55.3, with the neck at the top (+Z). The finger face is at −Y (−31) and the thumbs at +Y. The objects "R_thumb passage, cut along the body" and "… cut across the body" exist. The across picture shows the duct spanning most of the chamber's section, consistent with section 6.

## 11. Claims in `2b-rthumb.md`

| Claim | Verdict |
|---|---|
| All three built and exported, blends in owner_review | reproduced |
| Duct moves R_thumb's floor step +18 → −13 (−16 at 3 mm); narrow −10, collar +15; "about a third of the gap" | reproduced as numbers. **Differs as a comparison:** with the duct wall removed too, as in the real reference, the step is −55 (k 0.938) / −71 (k 0.8) |
| Duct brings A4 −51, sub1 −23, sub2 −14 near the real −50 / −29 / −17; L_index the wrong way (+10) | numbers reproduced. Mechanism (not in the report): the duct closes about 83 % of the window side's section at its station. Most likely not the real instrument's mechanism |
| Kernel sizes 14.75 / 13.92 (duct), 15.57 / 15.11 (narrow), 11.00 / 9.46 (collar); built at that size, `hole_limits` fails | reproduced |
| "same-bore tube of 19.5 mm × … = 9.75 mm" (under the kernel table) | **differs:** stale from try 1. The build used 22.0 → 11.0 mm (chimney 12.99), as the report says elsewhere |
| About +540 mm² hanging for the duct and tube | reproduced (+557 / +517 on the passage faces) |
| Next resonance 1.49 → 1.31 duct, 1.36 tube, 1.46 collar; real 1.06 | reproduced |
| Capped mode 1.38 / 1.43 / 1.36 (base 1.45) | reproduced |
| Duct 22.0 mm: 3.3 past the floor on the axis, 0.73 at its outer edge | reproduced (3.3; 0.65 on the mesh). The code's own ring check recorded nothing for the duct |
| Tube 21.5 mm: 2.8 past on the axis, 1.07 at its outer edge | differs slightly: 0.6 mm minimum just outside its wall (180 directions) |
| Duct round, 19.69 inside, wall 0.9 | reproduced (19.7, 0.90) |
| Collar: floor 4 mm over the chamber wall, 10.8 mm from the inner end on the axis | reproduced. Not reported: about 4.8 cm³ of air moves from the window side to the finger side |
| Floor joined round most of the duct; the free edge crosses its lower side | reproduced (about 11 % of the circumference past the free edge) |
| Clear space beyond the outlet 10.2 / 10.8 | reproduced |
| Attachment: duct 100 % in the duct, collar 100 % window side, tube 94 / 6 | reproduced (narrow 3 to 5 % by my classifier) |
| Duct: only `hole_limits` fails; topology genus 14 = 13 + 1 | reproduced |
| Narrow topology: 3 self-intersections at the neck | genus reproduced. **Could not reproduce** the location (no tool here) |
| Narrow air +0.40 %, floor plastic counted twice | reproduced (+0.257 cm³; estimate 0.19 to 0.26) |
| Topology change is accounting for a real handle | reproduced, with the limit in section 2 |

## Wrong or risky

1. The headline comparison with the real instrument uses a different removal than the real reference. Report both conventions, or turn the passage wall into air as well in `sheet_as_air`.
2. The duct's A4 and sub-hole "match" comes from the duct closing most of the window side's section at its station. Most likely a coincidence, not a copy of the real mechanism.
3. `passages._ring_far_mm` can return nothing and the duct then passes unchecked; on this body it did.
4. The collar also moves about 4.8 cm³ of air across the floor; its record's finger share is from before the dip.
5. A stale 9.75 mm line in `2b-rthumb.md`.
6. All 14 to 16 mm thumb holes are over the 12 mm pad limit. The duct is 2.3 × the real one's length because our floor is farther from the hole.

Not checked: the narrow tube's self-intersection location, any slicer behaviour, and the Blender and installed-extension test suites (not run, as instructed). Scratch scripts and JSON for every figure are in this folder (`v2b_*.py`, `v2b_*.json`).
