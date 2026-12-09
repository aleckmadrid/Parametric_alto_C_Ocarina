# 15 · Internal geometry: review of the trials and a plan after the ECAN3 instruments

> **Note, 2026-12-09: the left-hand hole names in this document are the old ones.** Until 2026-12-09 the four left-hand names were back to front. From the bulb end to the centre the left hand really runs index, middle, ring, pinky (the Taiwanese fingering, [handover section 2 F](../prompts/handover.md)). Read L_pinky here as today's L_index, L_ring as L_middle, L_middle as L_ring and L_index as L_pinky. The places and sizes written here did not change; which note each left-hand place plays did.

> **Correction, 2026-12-09.** The Ocarina of Time column of the hole-by-hole table (section with the floor comparison) was read in a wrong fingering order; six of its rows are fingerings the instrument never plays. "Left thumb agrees exactly", "the left index and left thumb move the wrong way" and "2.23 × the conductance" are not established. The Eclipse tubes are not on "low-note holes" only: the bulb-end hole (L_pinky then, L_index now) opens C6. Reference numbers refitted on 2026-12-09 in the Taiwanese order (ECAN3 CAD files; k_hole is the hole end correction): Ocarina of Time one-volume k_hole 0.95 at 27 cents RMS, cell network 0.98 at 16; Eclipse 1.11 at 51 and 1.06 at 34; V0N3 (order assumed) 1.07 at 24 and 1.02 at 26. The night trials were not rerun.

Written 2026-12-07. It reviews the chamber trials of [doc 14](14-chamber-experiments.md) and the [internal geometry handover](../prompts/internal-geometry-handover.md), and plans the next steps from the two ECAN3 instruments: the Ocarina of Time v3 (OoT) and the Eclipse. Nothing here has been printed. Every pitch figure is the cell network's (the ECAN3 study's model that cuts the air into small cells, so the air must flow round a wall). That network is not calibrated against any recording.

The owner's decisions this plan needs are rows 22 and 23 of [handover section 4](../prompts/handover.md#4-open-decisions-the-owners).

## 1. The answer in short

- **The Spencer walls and the patent walls are one device, not two approaches.** The same code builds both (`partitions.cut_to_target`). Only the height differs: about 20% of the section blocked against 50%. On every count the desk can measure, the taller wall is worse. The gain the patent claims (tone when a thumb hole opens) cannot be seen on the desk. **Keep the printable Spencer wall (`spencer-printable`, 20%) as the one wall to print.** Retire three wall trials (section 2).
- **The ECAN3 tubes do not make a volume bypass.** On the real meshes at least 97% of the air takes part in every fingering. At most 1.4% of the OoT's air is bypassed, and none of the Eclipse's. Volume bypass is a real idea, but at alto size it is worth about 20 to 25 cents at most (section 4).
- **The tubes do two other things, and both are worth copying:**
  - **Eclipse:** tubes about 8 mm long on six low-note holes. A small-conductance hole then gets a larger bore that prints more reliably. This is the cheapest feature to adopt: the add-on already builds inward tubes.
  - **OoT:** the right thumb opens through the floor into the finger side. **Compared hole by hole, this hole is where our floor falls short at the top:** −71 cents on the real instrument against +18 on ours. The left thumb, which does not pass the floor, agrees exactly (+1 against +1).
- **One correction to the handover.** Its floor table compares the two instruments note by note. But the OoT (as the study reads its fingering) and our body open the holes in a different order from A5 up. So that table compares different holes on the top four notes. Compared hole by hole, the gap sits on the right thumb, the left index, and the low end (section 3).

## 2. Walls and the patent: one device

| | Stock Spencer | Printable (`spencer-printable`) | Patent (`patent50`) |
|---|---:|---:|---:|
| Section blocked, left / right | 17.8% / 22.1% | 20% / 20% | 50% / 50% |
| First capped mode / F6 (screen 1.30) | 1.343 | 1.343 | **1.177** |
| Wall surface hanging, bulb down | 276 mm² | 139 mm² | 722 mm² (older method of 2026-12-06) |
| Pitch against the pockets-only body, by the network | −6 to −13 cents at both ends | −7 to −14 | never run |

The capped mode is the first resonance of the chamber air with every hole closed.

- **What the height buys, by the desk tools:** nothing they can see. Height lowers the capped mode, adds hanging surface and plastic, and flattens the notes. The patent's claim is about the tone of the notes after a thumb hole opens, and no tool here models the air jet at the window.
- **So the choice is made by printability, not by acoustics.** The printable wall is the only one of the five that both keeps the mode margin and halves the hanging surface.
- **The patent's height stays as one parameter**, `thumb_partition_blocked_share`, not as a trial of its own. Test it only if a print of the 20% wall shows a benefit. The tallest ramped wall that keeps the 1.30 screen is about 30% (1.319, from a scratch table with no tracked evidence). That would be the next step up, not 50%.
- **Retire these trials (decision 22):**
  - `spencer-refined`: more hanging surface (422 mm²) and a lower margin than stock.
  - `spencer-wide-flanks`: a weaker wall (15.4% / 19.2%), replaced by the printable one.
  - `patent50`: the same wall at a height the screen rejects.

  Keep `pockets` (the control), `spencer` (the walled prefab) and `spencer-printable`. Their tracked reports stay in `addon_checks/` as the record that doc 14 cites. If decision 22 is taken, decision 17 shrinks to stock or printable.
- **The floor's side trials are settled too.** `oot-floor-lean-v638`, `-open-v638` and `-lean-open-v638` ruled out the lean and a smaller floor. Doc 14 records them, so their outputs can go. Keep `oot-floor-v638` and `pockets-v638` as the base for step 2b.

Crosswise walls (Spencer) and lengthwise sheets (ECAN3) are two separate families. Sheets print standing with almost nothing hanging; walls do not. Both real ECAN3 instruments, which are printed, use sheets. Spencer's instruments are pressed ceramic, so his ridges come from the moulds. **For FDM the sheet family is the one to develop.** That is the subject of the rest of this plan.

## 3. The floor against the real one, hole by hole

> **Rerun, 2026-12-09, in the Taiwanese order.** The real Ocarina of Time (`tools/chamber_floor_equal_analysis.py oot`) and our floor bodies, rebuilt with the corrected left-hand names, at the refitted k_hole 0.972 (2 mm cells; `addon_checks/chamber-experiments-2026-12-06/floor-equal-ecan-oot.json`, ours in `addon_out/night-2026-12-08/rerun-2026-12-09/`, not in git). Both instruments now open the holes in the same order, so a note and a hole are compared at once. Cents, floor present minus removed; the duct counted as the real instrument is (its walls removed with the floor). Uncalibrated network.
>
> | Hole (note) | Real OoT | Ours, `oot-floor-v638` | Ours with the duct, `oot-floor-rthumb-tube-v638` |
> |---|---:|---:|---:|
> | none (A4) | −50 | −15 | −46 |
> | sub1 (B4) | −29 | +6 | −20 |
> | sub2 (C5) | −17 | +9 | −8 |
> | R_pinky, R_ring, R_middle (D5 to F5) | +5 to +12 | +13 to +15 | +7 to +17 |
> | R_index (G5) | +1 | +11 | +24 |
> | L_ring (A5) | −3 | +8 | +29 |
> | L_middle (B5) | −8 | −1 | +26 |
> | L_index (C6) | −8 | −9 | +19 |
> | L_thumb (D6) | +13 | +5 | +19 |
> | **R_thumb (E6)** | **−55** | **+20** | **−49** |
> | **L_pinky (F6, the centre hole)** | **−67** | **+18** | **−49** |
>
> What changes in the reading below: the gap at the top is on two holes, the right thumb and the centre hole, not on the right thumb alone. The duct closes most of both. The left thumb agrees in sign (+19 against +13); the left index and the four holes from G5 to B5 move the wrong way with the duct (+19 to +29 against −8 to +1). On the thinner body the duct gives −64 on both top notes. The figures of the table below and of section 7 are of the old order.

The same stored results as handover section 4.5 (`floor-equal-*.json`: cells of 2 mm, k_hole 0.938), re-read per hole instead of per note. k_hole is the hole's end correction. Cents: floor present minus floor removed.

| Hole | OoT: note, cents | Ours at 63.8 cm³: note, cents | Gap |
|---|---:|---:|---:|
| none (lowest note) | A4 −50 | A4 −16 | 34 |
| sub_L / sub1 | B4 −29 | B4 +6 | 35 |
| sub_R / sub2 | C5 −17 | C5 +9 | 26 |
| R_pinky, R_ring, R_middle | D5 to F5 +5 to +12 | D5 to F5 +13 to +15 | 3 to 8 |
| R_index | G5 0 | G5 +10 | 10 |
| L_pinky | A5 +10 | F6 +18 | 8 |
| L_ring | B5 +3 | A5 +10 | 7 |
| L_middle | C6 −10 | B5 −2 | 8 |
| L_index | D6 −29 | C6 −6 | 23 |
| L_thumb | E6 +1 | D6 +1 | 0 |
| **R_thumb** | **F6 −71** | **E6 +18** | **89** |

- **Most holes agree within 10 cents.** Our floor is not a weaker copy across the board.
- **The right thumb is the outlier.** On the OoT its air enters the finger side of the floor. The air path from the window is 63 mm, against 36 mm in a straight line (study report). On ours it opens on the window's side, so the floor is not in its path. This is the "tube from a back hole" the owner pointed to. By the network it works by lengthening the path, not by bypassing air.
- **The low end (A4 and the two subholes) is the second gap.** A4 has no hole open, so no tube can explain it. The body is still the lead: the OoT's chamber is a thin crescent (19.5 mm deep at the floor) and ours is rounder and deeper.
- **Unsettled:** the study measured the right thumb's chimney at only 2.4 mm. That does not fit a long tube through the floor. The floor may instead come within about 4 mm of the hole ("to wall 4.1 mm" in the study's table) with a short lens-shaped collar. Step 1a measures it.
- **The OoT's thumb order is still the study's assumption.** It was never checked against ECAN3's fingering chart. A per-hole comparison depends on it less than a per-note one.

## 4. Volume bypass: what the sources and the models say

**Hickman's proposal** ([Pure Ocarinas](https://pureocarinas.com/ocarina-chamber-shape-range-chamber-volume-bypassing); [forum thread](https://theocarinanetwork.com/ocarina-volume-bypass-dynamically-reducing-chamber-t22560.html), 2016):

- Enclose a hole in a tunnel about as wide as the hole. The tunnel is open to the main chamber at one end and closed at the other.
- When the hole opens, the air in the tunnel beyond it drops out of the sounding volume.
- He tried it on the two thumb holes of one bass and reports cleaner, louder top notes. He gives no measurements and no dimensions, and says more testing is needed.
- Points made in the thread:
  - A tunnel open at its far end defeats the purpose.
  - It must not form a pinch point.
  - It may add unwanted resonances.
  - It may starve the thumb hole of air movement.

**What this project already has:**

- **The real ECAN3 meshes:** at least 0.97 participation (1 means the whole chamber at one pressure) and at most 1.4% of the air bypassed. ECAN3's pockets are 10 to 40 times too large, and too open, to be bypassed.
- **The study's rule** (ECAN3 study §5.3): a bypass pocket that works and does not mistune must be about 2 cm³ or less. Its neck must pass a third or less of what the hole passes. That gives about 25 cents of leverage.
- **The bench coupons** (doc 14): opening the junction vent shifts the 1.0 cm³ tray about 25 Hz more than the control, near 2 kHz. That is about 20 cents.
- **A tunnel instead of a pocket (hand estimate, not run):**
  - A closed tunnel 11 mm wide resonates by itself at c/4L. To keep that at 1.5 × F6 or more, the tunnel can be about 35 mm long. That holds about 3.5 cm³.
  - With the hole open, about half of that air still moves: the coupons' pocket pressure is 0.33 to 0.52 of the main.
  - Net: again about 20 to 25 cents. **Three routes agree: at alto size bypass is a trim of about 20 to 25 cents, not a range extender.**

**Where 20 cents would pay:**

- The prefab's one expected failure is the right thumb: 12.64 mm nominal against the 12 mm pad limit.
- A trunk on that hole would raise E6 when it opens. The hole could then be smaller for the same note.
- By a hand estimate, 20 cents at E6 cuts the conductance (how easily air passes) the hole needs by about a tenth. That is enough to bring the hole near or under 12 mm. Step 2d tests it.

## 5. The plan

Steps 1 and 2a can start now and do not depend on each other. Steps 2b and 2c wait for step 1. Step 3 can run at any time and is worth the most.

### Step 1. Desk work on the real meshes (no builds)

Write a new tool, `tools/ecan_tube_study.py`. Build it the way `tools/chamber_floor_equal_analysis.py` uses the study's stage 2: work in a scratch copy and leave the study folder untouched.

| | What | Done when |
|---|---|---|
| 1a | **Measure the passages.** OoT right thumb: on which side of the floor its air comes out, the length of the collar or tube, and the gap to the floor. OoT left thumb: why its chimney runs from 1.5 to 14.5 mm (a slanted tube?). Eclipse: each tube's inner end, and its distance to the sheet or the opposite wall. | A table per hole. Our check refuses a tube that ends within 5 mm of the opposite wall (`TUBE_CLEAR_WALL_MM`). If the Eclipse's front-channel tubes end closer than that to its sheet, the check would refuse what ECAN3 did on purpose. Say so. |
| 1b | **Move the right thumb's opening.** On the OoT, attach the right thumb to cells on the window's side and seal the lens. | If its step moves from −71 most of the way toward +18 (say 50 cents or more), the passage is the lever. Go to 2b. If not, the body is the lever. Go to 2c. |
| 1c | **Replace each tube with a plain hole.** Same conductance, plain bore: the Eclipse's six tubes and the OoT's left thumb. | Expect a few cents only, because the network treats a tube as part of the hole's neck. That confirms tubes as a sizing device that costs nothing in pitch. |

### Step 2. Builds on the prefab

| | Trial | How | Gate and risk |
|---|---|---|---|
| 2a | **Eclipse tubes** on `pockets` (75 cm³, voicing `ee4d2058d0a3`) | Fixed tube lengths of 6 to 8 mm on sub1, sub2, R_pinky, R_ring, R_middle and L_pinky. The kernel already takes fixed lengths (`size_body(tubes_mm=…)`). A code-only trial key passes them. `body.py` builds and checks the tubes. | Needs decision 23: since 2026-12-06 a tube is allowed only under the 2.0 mm print floor. Report bores before and after, cents per 0.1 mm of bore error, the network against the control, and tube clearance. A bigger bore is less sensitive to print error whatever the network says. That makes this the safest ECAN3 feature to adopt. |
| 2b | **Right thumb through the floor** (`oot-floor-v638` with a passage) | Copy the passage measured in 1a. The bore is cut through the tube and the floor together. | Only if 1b passes. **Before building, ask the kernel what size the right thumb then needs.** A longer chimney asks for a bigger bore, and this hole is already over the pad limit. The OoT pays for it with a lens-shaped hole (2.23 × the conductance single-volume theory needs). If the kernel asks for more than 12 mm, stop: it needs an oval-hole option, which is new code and an owner decision. |
| 2c | **A thinner, longer body** at 63.8 cm³ with the floor | A new body: about 20 mm deep at the floor and about 4,150 mm² in plan, like the OoT. | It is the only lead left for the low end. A new body is a big job and the owner's call. The result is the passive network reading only, which is a stand-in for what matters. |
| 2d | **Bypass trunk on the right thumb** | Prototype first: a script under `tools/` cuts the trunk into the saved `pockets` chamber, and only the network runs, as the wall height table did. Shape: a channel along the thumb face, about as wide as the hole, closed at its far end, at most about 35 mm long, with the thumb hole at its open end. | Report E6's rise, the right thumb size E6 then needs, the next resonance with the holes closed, and the trunk's pressure against the main chamber. Build a body only if E6 rises by 15 cents or more. The bench coupons (decision 18) stay the physical test of the mechanism. |

*2026-12-09: the voicing hash gained two inputs (the bowl's `bowl_normal_smooth` and the cut's `cut_widen_exit_mm`), so every bowl body has a new hash with the same built voicing: the prefab's `ee4d2058d0a3` reads `688aa1f37671`, the 63.8 cm³ voicing's `5d6c7fc27fa2` reads `fc839fb5cb7b`.*

### Step 3. Measure the real instruments (owner, any time)

The owner has printed the OoT and the Eclipse. Record the pitch of every fingering at one steady breath, three takes each. That gives the network's real miss on the two shapes this whole plan copies. Without it, every figure in sections 3 and 4 is the model's word. This step needs decision 4 (a pitch tool, and a manometer if one is available). It also answers the thumb-order question, by ear.

## 6. What this plan cannot see

- **Tone.** The patent claims better tone, and so does ECAN3 ("reduce airy high notes"). Hickman claims cleaner top notes too. Every tool here gives passive pitch and resonance only. Prints decide.
- **The network is not calibrated.** It misses the tuned OoT's scale by 20 cents RMS and the Eclipse's by 35 cents. Here only differences between two bodies are used, which should be better than that, but nothing proves it.
- **Small gaps.** A tube end 1 to 2 mm from a sheet is narrower than one cell (2 mm). The network smears such a gap.
- **Hanging surfaces of new parts.** A trunk (2d) is an inside channel with a roof. Neither its hanging surface nor its loose strands have been measured.

## 7. Findings of the night run of 2026-12-08

Steps 1a to 1c and 2a to 2d were carried out in one unattended run. The full record, with every trial, check and verification, is the [night report](generated/night-run-2026-12-08.md); its evidence is in `addon_checks/night-2026-12-08/`. Nothing was printed. Every pitch figure is still the uncalibrated cell network's, and the 63.8 cm³ bodies carry the trial voicing `5d6c7fc27fa2`, never measured. What this plan should now read differently:

- **Section 1 and step 1a: the OoT right thumb is a duct through the floor.** A lens-shaped duct about 21.4 × 16.5 mm, twice the hole's area, wall about 0.9 mm, 12.0 mm from the outer rim to its outlet on the finger side. The "unsettled" point of section 3 is settled: there is no short collar with the floor 4 mm away. The OoT left thumb is a hole through a thick rim, not a tube. The Eclipse's six tubes are 6 to 8 mm from rim to inner end, but only 1.0 to 1.5 mm of each stands free in the chamber: the rest runs through a finger face 6 mm thick.
- **Step 1a, the 5 mm rule:** as coded, `TUBE_CLEAR_WALL_MM` would not refuse any Eclipse tube, because it measures to the outer wall only and never sees a sheet. Three Eclipse tubes end 4.3 to 4.8 mm from its sheet.
- **Step 1b (gate G1): unsettled on the desk, and the passage is the lever by the build.** On the real mesh, moving the hole's opening gives between 0 and 71 cents depending on how the move is built, on which thumb is open, and on one setting of the model. On our own body, a duct through the floor takes the right thumb's step from +18 to −55 cents, counted the way the real instrument's −71 is counted, and to −67 on the thinner body (at k_hole 0.8 instead of 0.938: −71 and −84). The duct's cost: the kernel asks for a right thumb of 14 to 15 mm on every duct tried, and the duct hangs 350 to 550 mm² inside the body. A floor dipped toward the hole to shorten the duct weakens the effect (−26).
- **Step 1c (gate G2): tubes are not free in pitch on the real meshes**, where a plain hole of the same conductance plays 3 to 11 cents flatter (19 on the OoT left thumb; 18 in the 2026-12-09 rerun in the Taiwanese order, the same two holes over 10 cents). On our own builds, where the kernel resizes the holes, the network sees 4 cents at most. The network models a tube with the flush hole's end correction, so only a print can settle it.
- **Step 2a: tubes work as a sizing device and fail on layout.** With 8 mm tubes sub1 grows from 2.97 to 4.84 mm and sub2 from 2.16 to 3.60 mm (print size), and a bore error counts about a third less. No tube should go on L_pinky (over its 10 mm limit). sub2 and R_middle cannot both carry one in the present layout. A tube lies level when the body stands on its bulb, so its lower half hangs: 140 to 500 mm² more inside the body.
- **Step 2c of the plan (the thinner body; the night called it 2d): a lever on the low end only, and the best base for the duct.** The duct on the thinner body is the nearest to the real instrument built so far at k_hole 0.938 (right thumb −67 against −71, both subholes within 2 cents, next resonance 1.19 × F6 against 1.06); A4 overshoots (−68 against −50). With the depth stations at 0.65 the A4 gap to the real instrument halves and the next resonance comes down to 1.30 × F6. The right thumb's step does not move. The body fails `voicing_keepouts` beside the window and is not a print candidate.
- **Section 2, the wall's height:** built, the ramped wall at 30% has its first capped mode at 1.291 to 1.300 × F6 depending on the grid, not 1.319. Its report is tracked in `addon_checks/chamber-experiments-2026-12-06/`. 20% is the tallest ramped wall that keeps a margin on this body.
- **Section 4 and step 2d of the plan (the bypass; the night called it 2c): no shape raises E6.** Three shapes on the network and three built bodies agree. A trunk's mouth costs the hole more than the bypass gains; the pocket's small gain is partly an artefact of the model. The estimate of "20 to 25 cents" in section 4 did not hold on this hole. The right thumb stays over 12 mm.
- **Section 6, one more limit found:** the network spreads an open hole over every cell within 7 mm of its inner end. For a hole that opens into a duct, a tube, a pocket or a trunk, that setting alone moves results by 5 to 25 cents.

The owner's decisions that follow from this are rows 24 to 28 of [handover section 4](../prompts/handover.md#4-open-decisions-the-owners).

