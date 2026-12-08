# Verification of N2/N3: docs/15 steps 1b and 1c (`tools/ecan_tube_study.py`)

Verifier, 2026-12-08, 01:19 to 01:40. I read the code first, ran my own checks, then compared with `1b.md` and `1c.md`. Every pitch figure is from the uncalibrated cell network: only differences between bodies mean anything.

## The result first

- **The reruns match.** `1b 2`, `1b 1.5` and `1c` rewrote `1b.*` and `1c.*` with the same content as before: the `.md` files are byte-identical and every number in the `.json` files is equal (only the run time differs). `--self-check` passes. The unit test passes (2 tests). The unchanged code path reproduces the stored reference on all 13 notes (largest difference 0.00 cents; window G 11.791 as stored). Copies of the files before the rerun are in `verify/orig-N2N3/`.
- **No leaks.** I checked the voxels at full resolution (face steps, 0.30 mm). No variant opens a path through a wall that is thinner than a cell. The 1 mm caps seal. No variant punches through the floor. The cell network's attachment never crosses a wall.
- **G1 (my numbers): unsettled.** That is the writer's word too, but there are more reasons than the writer gives:
  1. The two ways of moving the hole disagree (*cap* about 0, *open* +28 at F6).
  2. **The F6 step is the step of the body with both thumbs open.** Read with the right thumb open alone (left thumb closed: E6 in the swapped order), moving the hole takes +43 to +45 cents (*cap*) and +70 to +71 cents (*open*) off a step of −115.
  3. **The *cap* result depends on the attachment radius.** With the right thumb's radius at 4, 7 or 10 mm, *cap* moves the F6 step by −23, +0.1 and +26 cents. *open* stays between +27 and +36.
- **G2 (my numbers): more than 10 cents on some holes:** OoT L_thumb (E6 −18.8, F6 −23.5) and Eclipse R_ring (E5 −10.6, only 0.6 over the limit). Eclipse L_pinky is just under (−9.5). The other Eclipse holes are 3 to 7 cents.
- **Weakest inference in `1b.md`:** "the path the thumb's air takes, alone, is not the lever", and "most of the −71 stays with the body". Both rest on *cap* at F6 with the 7 mm attachment radius. That reading changes sign with the radius, and it ignores that F6 has both thumbs open.
- **Weakest inference in `1c.md`:** that what volume does not explain (5 to 6 cents per hole) is "the network's own (attachment, de-embedding)". Untested. The plain hole sits at the top of a recess about 6 mm deep that the tool chose, and the recess's own inertance is an equally likely cause. The R_ring call in G2 depends on it.

## 1. What each 1b variant really changes (from the code and the cell arrays)

The geometry of the OoT right thumb, in offsets along the hole's axis (0 = the study's hole centre, + outward): inner skin −1.5, duct outlet (end of the closed ring) −11.38. The study's bore runs from z_in −1.25 to z_out +1.16, d_eq 11.86 mm, area 110 mm². The window-side sectors are 120° to 195° round the axis: the bulb side, tilted toward +v.

| variant | wall → air | air → wall | net air, mm³ | where the hole attaches | what the old duct is joined to |
|---|---|---|---:|---|---|
| before | – | – | 0 | offsets −2.44 to +1.19, at the top of the duct. 65% of the network attachment weight is inside the duct below −4.5 | finger side (graph path from the window: 72 mm) |
| cap | 33.6 mm³ of duct wall in the top 3 mm (−4.5 to −1.5), window-side sectors, 6.5 to 10.2 mm from the axis | 1 mm cap, −5.5 to −4.5 (224.8 mm³) | −191 | the same voxels, now a 3 mm plenum (660 mm³). 0% of the attachment weight is below the cap | the duct below the cap (1,390 mm³) stays on the finger side (path 71 mm, unchanged) |
| open | 110.1 mm³ of wall from −10.38 to −1.5, same sectors (80% free sheet, 21.9 mm³ joint solid) | 1 mm cap at the outlet, −11.38 to −10.38 (237.2 mm³) | −127 | the same voxels. 55% of the weight is in the old duct, which is now window side | the window's pocket (path 46 mm, against 72) |
| filled | as cap | cap plus the duct below it | **−1,581** (the tool says −1,806) | as cap | filled |
| air_moved | as cap, plus 52.0 mm³ of free sheet from −9.88 to −5.88 | cap plus outlet cap | −376 | as cap (0.5% of the weight below the cap) | the window's pocket through the low window (path 46 mm) |
| air_moved_book | as cap | as cap | −191, then 1,154 mm³ moved from "finger" cells to "window" cells | as cap | finger side |
| wide_air_stays | as open | as open | −127, then 1,154 mm³ moved from "window" cells to "finger" cells | as open | window's pocket |
| narrow_tube | – | 1,190 mm³ of duct air more than 5.93 mm from the axis: a round tube of the hole's bore through the floor | −1,190 | offsets −2.44 to +1.19, inside the tube (graph path 65 to 83 mm, as before) | finger side |
| narrow_tube_given_back | as narrow_tube | as narrow_tube | −1,190, then +1,190 to the "finger" cells | as narrow_tube | finger side |

How I checked (scripts `N2N3_connectivity.py`, `N2_steps.py`, `N2_slot.py`):

- **Seal and floor, at voxel level.** Take one point in the window's pocket beside the duct and one point 4 mm below the outlet. The shortest face-connected air path between them is 41.7 mm in the reference and in *every* variant. A leak through a cap, or a hole punched in the floor by the opened sectors, would make it about 20 mm. The tool's own check, `geodesic()`, works on a grid twice as coarse and counts a coarse voxel as air only when all eight fine voxels are air. It cannot see a leak one voxel wide. The fine check covers that.
- **Seal, in the network.** The cells of the old duct below the cap are 71.3 mm from the window by the cell graph in *cap*, against 72.1 before. The attachment cells of the moved hole are 35 to 60 mm (mean 48), against 64 to 85 (mean 74) before. So in *cap* the hole really is on the window's side, and the duct below really is sealed from it.
- **Window.** It is re-set in every row by the same rule (A4 exact on the floor-present body). Window G: 11.791 before; 11.582 cap; 11.428 open; 11.349 air_moved; 10.980 filled. A second column keeps the reference window; it differs by at most 1.2 cents at F6.
- **Floor-removed body.** It is the same network object (`net_r`) in every row. Only the window G passed to it changes. Fair, apart from the joint solid opened in *open* (21.9 mm³), which the reference's floor-removed body keeps as solid.
- **Not a clean move (new finding).** The *cap* plenum opens to the window's pocket only through the opened band, about 40 to 65 mm² of voxel faces (the staircase count of 65 mm² overstates a slanted face). The hole is 110 mm². So *cap*'s moved hole leaves through a slot a third to a half of its own area. *open*'s passage is about 130 to 220 mm². This is one reason *cap* and *open* differ.

## 2. Step figures (floor present minus floor removed, cents)

Recomputed with `cellnet.solve` directly on explicit open sets (`N2_steps.py`). F6 = every hole open. R alone = the eight finger holes and the right thumb (E6 in the swapped order). L alone = the eight finger holes and the left thumb (E6 in the study order). The change from "before" is in brackets. At 2 mm my F6 figures equal the tool's to 0.1 cent. At 1.5 mm I used k_hole 0.9346 (the tool fitted 0.9353), and F6 is within 0.1 of the tool's.

| body | F6, 2 mm | F6, 1.5 mm | R alone, 2 mm | R alone, 1.5 mm | L alone, 2 mm | D6, 2 mm |
|---|---:|---:|---:|---:|---:|---:|
| before | −71.0 | −71.8 | −114.5 | −114.7 | +0.7 | −28.6 |
| cap | −70.9 (+0.1) | −74.3 (−2.5) | −69.1 (+45.4) | −71.6 (+43.1) | −0.2 | −34.1 |
| open | −42.9 (+28.1) | −44.5 (+27.3) | −43.7 (+70.8) | −44.4 (+70.3) | −11.8 | −48.3 |
| filled | −49.0 (+22.0) | −52.2 (+19.6) | −55.2 (+59.3) | −57.6 (+57.1) | +17.8 | −22.5 |
| air_moved | −64.0 (+7.0) | −66.1 (+5.7) | −68.8 (+45.7) | −70.1 (+44.6) | −6.7 | −43.8 |
| air_moved_book | −72.0 (−1.0) | | −74.0 (+40.5) | | −5.4 | −41.9 |
| wide_air_stays | −42.0 (+29.0) | | −39.2 (+75.3) | | −6.1 | −40.4 |
| narrow_tube | −77.0 (−6.0) | | −122.7 (−8.2) | | +18.1 | −17.4 |
| narrow_tube_given_back | −88.9 (−17.9) | | −133.0 (−18.5) | | +4.7 | −29.2 |

**Attachment radius of the right thumb only** (`N2_attach_radius.py`, 2 mm cells, changed in the floor-present and floor-removed bodies alike):

| body | F6 at r 4 / 7 / 10 mm | R alone at r 4 / 7 / 10 mm |
|---|---|---|
| before | −72.4 / −71.0 / −68.3 | −115.8 / −114.5 / −112.5 |
| cap | −95.4 / −70.9 / −42.8 (move −23.0 / +0.1 / +25.5) | −98.9 / −69.1 / −36.4 (move +16.9 / +45.4 / +76.1) |
| open | −45.5 / −42.9 / −32.4 (move +26.9 / +28.1 / +35.9) | −47.7 / −43.7 / −31.9 (move +68.1 / +70.8 / +80.6) |

At r 4 mm the hole's attachment stays inside the 3 mm plenum: 716 mm³, so the slot sits in series. At r 10 mm the attachment reaches past the slot into the pocket: 1,484 mm³, so the slot is bypassed. The reference body and *open* hardly care about the radius; *cap* does. **Point 6 of the task (attachment on the wrong side of a wall):** no attachment lands across a wall in any variant, and none could. The 7 mm spread runs through the cell graph, and cells are face-connected pieces of air. The 1 mm cap blocks it: 0% of the weight is below it, though the cells there are within 7 mm in a straight line. So "confined to the right side" changes nothing. The real model risk is different: a spread that reaches *through a narrow slot* removes the slot's inertance from the model.

## 3. Bookkeeping variants

- Adding ΔV to every cell on one side in proportion to its volume raises that side's compliance evenly. That is sound only where the pressure is nearly uniform over the side. At F6 the next resonance is only 1.4 × F6 away (1,959 against 1,397 Hz), so where the air sits matters by a few cents.
- "Side" is decided by a plane: the floor's mean height in each (x, z) column. It is not the acoustic compartment. About 30.4 of the 61 cm³ lie beyond the floor's footprint and get nothing. The duct's own cells lie above the floor's plane, so they count as "window side", although acoustically they are finger side.
- **The twins do not agree closely enough to separate small effects.** The air moved, relative to *cap*: the mesh twin *air_moved* gives F6 +6.9 and +8.2 cents (2 and 1.5 mm); the bookkeeping twin gives −1.1 and −1.1. On R alone: +0.3 against −4.9. The two also differ in total air by 185 mm³ (the outlet cap and the low window), so they are not exact twins. The bookkeeping is good to about ±8 to 10 cents, no better.
- What that supports: "the duct's air side is small" (both twins say under 10 cents) holds. "Narrow tube, volume given back: −18" rests on bookkeeping that by itself shifts the result by 12 cents (−6.0 without the give-back), so it carries ±8 to 10 cents. "A wide space at the hole: +29" (*wide_air_stays*) agrees with *open* (+28), but the wide-space effect itself is the attachment-radius effect above.

## 4. Thumb order

The swapped run is what it says. The order list has its last two entries exchanged (R_thumb opens at E6, L_thumb at F6). The hole dictionary, A, t and k_hole are unchanged. The window fit uses only the all-closed note, so it is identical. My explicit open sets give: right thumb alone −114.5, left thumb alone +0.7, both −71.0 (−114.7 / +0.8 / −71.8 at 1.5 mm). These equal the writer's table. F6 is the same open set in both orders, so its step cannot depend on the order. Confirmed. I did not recompute the RMS column independently; the rerun reproduces it.

## 5. 1c checks

- **Equal conductance, by hand** with the kernel's formula G = A / (t + k·d_eq(A)). The study's d_eq is √(4A/π), so the tool's d and the kernel's d are the same number.
  - OoT L_thumb, k 0.9346: G = 103.53 / (8.444 + 0.9346 × 11.481) = 5.3996 mm. Plain hole through 2.6 mm: d′ = (2/π)(Gk + √((Gk)² + πG·2.6)) = 8.523 mm, so G′ = 57.05 / (2.6 + 0.9346 × 8.523) = 5.3995. Equal.
  - Eclipse L_pinky, k 0.977: G = 29.219 / (6.156 + 0.977 × 6.099) = 2.4118. Plain hole through 1.61 mm: d′ = 4.18 mm, G′ = 2.4116. Equal.
  - All six Eclipse holes agree within 0.03%.
- **Double counting.** None found. In the tube body the bore (radius d/2 + 0.6, from z_in − 0.6 to z_out + 3) is carved out and A·t is added back while the hole is closed. In the plain body the counterbore turns only solid (shell or joint wall, never free wall) into air. The old bore below the plain chimney becomes cells, and only A′·t′ is carved and added back. A small asymmetry: each carve also removes 0.6 mm of chamber air below its z_in that is never added back (tens of mm³, about 0.5 cent). It is not in the kernel column.
- **How much is plain volume** (single-volume Helmholtz, my own script `N3_kernel_hand.py`; it gives the tool's kernel column exactly):

| hole (opening note) | network | volume alone | of it: recess | of it: chimney A·t → A′·t′ | left to the network |
|---|---:|---:|---:|---:|---:|
| OoT L_thumb (E6) | −18.8 | −13.7 | −3.7 | −10.0 | −5.1 |
| Eclipse L_pinky (A5) | −9.5 | −3.8 | −2.0 | −1.8 | −5.7 |
| Eclipse R_ring (E5) | −10.6 | −4.9 | −1.9 | −3.0 | −5.7 |

  Volume explains 73% for L_thumb and about 40 to 46% for the Eclipse holes. The 5 to 6 cents left per hole were not taken apart. Two causes are possible: the attachment and de-embedding, or the recess. The recess has radius bore + 2 mm and is about 6 mm deep, so the plain hole has a short wide pipe in series. That is a real acoustic effect of the chosen recess, not only a model artefact.
- **Attachment (point 6) for 1c:** not measured hole by hole. By construction the spread cannot cross a wall (see section 2). Round a tube's inner end it wraps back up the tube's outside, which the air also does.

## 6. Claims table

`1b.md`:

| claim | verdict |
|---|---|
| Reproduction of the stored reference: 0.00 cents, window G 11.791 | reproduced (rerun, and independently at D6, E6, F6) |
| Wall opened 33.6 mm³; cap 224.8; *open* 110.1 / 237.2 | reproduced |
| *filled* turns "1614.7 mm³ more" into wall; air change −1,806 | **differs**: the cap lies inside the fill set (same slices), so it is 1,390 more and the air change is −1,581. The body is right; only the reported figure double-counts |
| The hole now lands in the plenum; air path 37 (median 43) | reproduced (attachment voxels above −2.44, all above the cap at −4.5; graph path 35 to 60 against 64 to 85) |
| *cap*: the hole no longer reaches the finger side | reproduced at voxel level and in the network |
| *open*: the duct joins the window's pocket and no longer leads to the finger side | reproduced (outlet cap seals; duct path 46 against 72) |
| The floor-removed body is the reference's own; only the floor-present body changes; window re-set by the rule | reproduced |
| Air volume per variant | reproduced except *filled* (above) |
| Per-note step tables at 2 and 1.5 mm | reproduced (rerun identical; my solve equal to 0.1 cent) |
| k_hole at 1.5 mm equals the 2 mm value to three decimals | reproduced when rounded (0.9353 against 0.9346) |
| G1 table figures (+0.1, −2.6, +28.1, +27.3); the two cell sizes within 2.7 cents | reproduced |
| G1: unsettled | **same verdict, more grounds**: also unsettled because the right thumb alone moves +43 to +71, and because *cap* swings from −23 to +26 with the attachment radius |
| *cap* alone: "the body is the lever" | reproduced at F6 only. **Differs** for the right thumb alone (+45 / +43: unsettled) and is not robust to the radius |
| "Moving only the place where the hole opens changes the right thumb's step by 3 cents at most … the path the thumb's air takes, alone, is not the lever" | **differs**: true only for F6 (both thumbs open) at r 7 mm. The *cap* plenum also exits through a slot about ⅓ to ½ of the hole's area |
| *air_moved* +7.0 / +5.6; *air_moved_book* −1.0 / −3.7; "their agreement says how far the bookkeeping can be trusted" | figures reproduced. They agree only to 8 to 9 cents, the size of the effect itself |
| "A wide space at the hole … +29, +28"; "the hole opening into a confined space adds at least 28 cents" | figures reproduced. **The attribution differs**: *open* minus *cap* is +50 / +28 / +10 at r 4 / 7 / 10 mm, so it is largely the attachment rule (the writer flagged this as untested; now tested) |
| Narrow tube, volume given back: −18, −19 | figures reproduced. They rest on bookkeeping that moves the result by 12 cents, so ±8 to 10 |
| "The rest of the −71, most of it, stays with the body and its floor as a whole" | **not supported** beyond F6 at r 7. For the right thumb alone, *open* removes 71 of 115 cents and *cap* 45. Also, this sentence is hard-coded in `reading_1b()`, not derived from the numbers |
| Thumb order table: E6 +0.7 / −114.5, F6 −71.0 in both orders | reproduced |
| F6 cannot depend on the order | reproduced |
| Opened alone: right thumb −115, left +1 | reproduced (−114.5, +0.7) |
| *open*: 21.8 mm³ of opened wall was joint solid | reproduced (21.9) |
| RMS miss 20.4 / 31.3 | could not reproduce independently (not recomputed). The tool's rerun gives the same |

`1c.md`:

| claim | verdict |
|---|---|
| Plain bore of equal kernel conductance | reproduced by hand (L_thumb, L_pinky; all six within 0.03%) |
| No double count of bore and plastic | reproduced from the code (a 0.6 mm carve below z_in is not added back in either body: small) |
| Network cents per hole and all at once | reproduced (rerun identical) |
| Single-volume kernel column | reproduced by an independent script |
| "The window is re-set … so a uniform volume change is absorbed" | **differs in degree**: absorbed only at A4. The recess alone still gives −2 to −4 cents at the opening note |
| "The rest is the network's own (where the hole attaches, the de-embedding)" | **not shown**: 5 to 6 cents per hole are left, and the recess's series inertance is an untested alternative |
| Every change is flat (plain flatter) | reproduced (every note ≤ 0.0) |
| G2: more than 10 cents on R_ring and L_thumb | reproduced. R_ring is −10.6, just over; L_pinky −9.5 just under. L_thumb is over on volume alone (−13.7). But 1a reads L_thumb as a hole through a wedge of thick shell, not a tube, so its "tube" is the study's 8.44 mm chimney model |
| Eclipse k_hole fitted here (0.977) | not refitted independently |

## 7. Wrong or risky in the code

1. **`run_1b` 'filled' air change double-counts the cap.** `fill` (end to skin − 3) contains `cap` (skin − 4 to skin − 3): same slices, same regions. The `np.vstack` duplicates are harmless to the body, but `air_change_mm3` and "1614.7 mm³ more" in `1b.md` are overstated by 225 mm³.
2. **The *cap* move is throttled.** The plenum's only exit is the opened 3 mm band, about 40 to 65 mm² against the hole's 110. Any reading of *cap* as "only the side changed" mixes in a constriction a builder would not make.
3. **The leak check in the tool is too coarse to detect a leak.** `geodesic()` uses 2× voxels that are air only when all 8 fine voxels are air, so a 1-voxel leak is invisible to it. My fine check found none, so the results stand. The tool's "air path" figures cannot be used as a seal test.
4. **Fixed text in the reports, not drawn from the run's numbers:** "the rest of the −71, most of it, stays with the body" (`reading_1b`); "(straight line about 36 mm; before the move about 60 mm)"; "60.6 mm on the real one"; "× F6" divides by a hard-coded 1396.9; "Our body at 63.8 cm³ steps +18 cents"; "k_hole at 1.5 mm … equal to three decimals". These are true today but will not follow a change.
5. **G1 is read at F6 only.** The gate's "note that opens it" depends on the assumed thumb order. The code computes the swapped order but never applies the gate to it.
6. **1c reads its OoT plain thickness from the generated `1a.json`** (median of the probes up to 5 mm). A rerun of 1a can shift 1c silently.
7. **`1b.json` accumulates both cell sizes, and each run rewrites `1b.md` from the merged file.** A code change between the 2 and 1.5 mm runs would leave a mixed report. Not the case now: the rerun is identical.
8. **No test covers the 1b or 1c network paths.** The self-check covers only `passage`, `duct_interior` and `plain_bore` on a synthetic box.

## 8. The study folder

Nothing was written. `find Analizes_ocarinas/ECAN3_experimental -newermt 2026-12-07` returns nothing, `._` files included. `git status` there is clean; only the ignored STL, npz and log files are untouched. `tools/__pycache__` is dated 2026-12-06. My scripts load the study through a scratch copy under `verify/scratch_N2N3/` (deleted at the end).

## Not checked

- The causes of the 1c remainder (attachment against recess inertance).
- The attachment radius on the bookkeeping, narrow-tube and *air_moved* variants.
- The radius test at 1.5 mm.
- The Eclipse k_hole refit.
- The RMS column of the thumb-order table.
- Any 1c hole's attachment cell by cell.

Files: `verify/N2N3_connectivity.py` (+ `_2.json`, `_2.log`), `verify/N2_steps.py` (+ `_2`, `_1.5` json and log), `verify/N2_attach_radius.py` (+ json, log), `verify/N2_slot.py`, `verify/N3_kernel_hand.py`, `verify/N2N3-rerun-1b.log`, `verify/orig-N2N3/` (outputs before the rerun).
