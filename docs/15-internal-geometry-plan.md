# 15 · Internal geometry: review of the trials and a plan after the ECAN3 instruments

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

### Step 3. Measure the real instruments (owner, any time)

The owner has printed the OoT and the Eclipse. Record the pitch of every fingering at one steady breath, three takes each. That gives the network's real miss on the two shapes this whole plan copies. Without it, every figure in sections 3 and 4 is the model's word. This step needs decision 4 (a pitch tool, and a manometer if one is available). It also answers the thumb-order question, by ear.

## 6. What this plan cannot see

- **Tone.** The patent claims better tone, and so does ECAN3 ("reduce airy high notes"). Hickman claims cleaner top notes too. Every tool here gives passive pitch and resonance only. Prints decide.
- **The network is not calibrated.** It misses the tuned OoT's scale by 20 cents RMS and the Eclipse's by 35 cents. Here only differences between two bodies are used, which should be better than that, but nothing proves it.
- **Small gaps.** A tube end 1 to 2 mm from a sheet is narrower than one cell (2 mm). The network smears such a gap.
- **Hanging surfaces of new parts.** A trunk (2d) is an inside channel with a roof. Neither its hanging surface nor its loose strands have been measured.
