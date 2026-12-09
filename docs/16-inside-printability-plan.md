# 16. Inside shapes after the owner's review: thumb duct, floor, fins, hand ridge

> **Note, 2026-12-09: the left-hand hole names in this document are the old ones.** Until 2026-12-09 the four left-hand names were back to front. From the bulb end to the centre the left hand really runs index, middle, ring, pinky (the Taiwanese fingering, [handover section 2 F](../prompts/handover.md)). Read L_pinky here as today's L_index, L_ring as L_middle, L_middle as L_ring and L_index as L_pinky. The places and sizes written here did not change; which note each left-hand place plays did.

> **Correction, 2026-12-09.** Section 2 compared the study's order with a "standard" order that still used the reversed left-hand names. Both were wrong on the left hand. In the Taiwanese order the left-hand misfit reported here goes away (the hole of 53 mm² is the F6 hole, the one of 20 mm² the C6 hole). Reference numbers refitted on 2026-12-09 in the Taiwanese order (ECAN3 CAD files; k_hole is the hole end correction): Ocarina of Time one-volume k_hole 0.95 at 27 cents RMS, cell network 0.98 at 16; Eclipse 1.11 at 51 and 1.06 at 34; V0N3 (order assumed) 1.07 at 24 and 1.02 at 26. The thumb table used an 8.4 mm rim for the left thumb; the closer measurement of the night run gives a closed ring of 4.5 mm, so "within 8%" on the left thumb is not established.

Written 2026-12-08, after the owner looked at the review blends of the [night run](generated/night-run-2026-12-08.md). It answers the owner's five points and proposes the work, in order. Nothing here is built yet. Nothing has been printed or measured, and every pitch figure is the uncalibrated cell network's (the model that cuts the chamber air into small cells).

Two reference instruments are meant throughout: the printed ECAN3 Ocarina of Time ("OoT") and the ECAN3 Eclipse. Print pose for both: standing on the mouthpiece, no supports.

## The answers in short

1. **Our duct runs past the floor; the real one ends in it.** Agreed, and it is a fault of how ours is built, not a need. The real duct *is* the floor, folded up to the thumb hole. Fix: build the duct as part of the floor (step 1).
2. **The right thumb hole grew because the duct makes the hole act smaller.** The kernel then widens the hole to bring the note back to pitch. Details below.
3. **The floor should follow the finger face at one distance.** Ours is placed by a share of the chamber's depth, so its distance from the holes changes along the body. A constant-distance floor is a small change (step 2).
4. **Fins under the tubes:** confirmed on the Eclipse mesh as thin pieces of 0.65 to 0.8 mm near the holes. Added to the task list (step 3).
5. **The Eclipse's wall between the hands:** it is a low ridge on the inside of the finger face, not a free wall (step 1b, with the duct).

## 1. What was looked at

Two new cuts of the real meshes, made for this note:

![OoT cut through the right thumb](../addon_renders/internal-printability-2026-12-08/oot-right-thumb-cuts.png)

*OoT, two cuts through the right thumb hole. Right picture: the thumb hole is the gap at the top. The two thin walls that run down from its edges are the floor itself. Each turns outward at the bottom and goes on as the floor. Nothing stands past the floor.*

![Eclipse cut under the finger face](../addon_renders/internal-printability-2026-12-08/eclipse-under-finger-face.png)

*Eclipse, cut parallel to the finger face, 8 mm (left) and 11 mm (right) into the body. At 11 mm the air is in two lobes, one under each hand, with a solid ridge between them. At 8 mm the ridge is gone and the air is one space.*

Also read: the stored wall list of the Eclipse (`Analizes_ocarinas/ECAN3_experimental/output/eclipse/free_walls.json`), the tube measurements of the night ([1a.md](../addon_checks/night-2026-12-08/ecan-tube-study/1a.md)), and our duct code (`ocarina_addon/passages.py`).

## 2. Why the right thumb hole grew

- A hole's pitch effect depends on its area and on the length of the passage behind it. A longer passage makes the same hole act like a smaller one, so the note goes flat.
- Our duct is 22 mm long. The kernel counts it as 11 mm of extra passage (length divided by the duct's area ratio of 2). The hole's own wall is only a few millimetres, so this is a large addition.
- To bring the note back, the kernel widens the hole: 11.00 mm without the duct, 14.75 mm with it.
- This is the same effect as the night's main finding, seen from the other side. The duct lowers the right thumb's note by 55 to 71 cents; the bigger hole is what pays that back.
- **The real instrument pays too.** Its right thumb is 14.8 × 11.6 mm (110 mm², the area of an 11.9 mm round hole), the largest hole on it, with a duct that stands only 9.6 mm in the chamber.
- **The 14.75 mm figure is rough.** The kernel has no duct model. It counts the duct's 6.7 cm³ of air twice (as chamber and as passage). The network retuning gave 14.50 mm, so the size is probably right to about 0.5 mm for *this* duct, but a shorter, flared duct has not been sized by either.

**What this means for round holes.** The owner prefers round holes outside and accepts supports outside. That works for every hole except a ducted right thumb: by the kernel's arithmetic even a 12 mm duct asks for 13.6 mm, over the 12 mm the thumb pad can cover. The real maker's answer is the oval (11.6 mm on its short side). So the choice for this one hole is: an oval outside, or no duct. This is decision 24 in the [handover](../prompts/handover.md), unchanged.

### Why the OoT's two thumb holes look alike and ours do not

*Rewritten 2026-12-08 after sizing the real instrument's holes with our kernel (`tools/ecan_fingering_kernel.py`).*

**The test.** Our kernel was given the OoT's air volume (63.8 cm³) and each hole's own passage length, and asked to cut all twelve holes for the standard fingering (left thumb opens D6, right thumb E6, left pinky F6; the owner confirmed on 2026-12-08 that every reference instrument follows it). The kernel treats the chamber as one air volume and knows no floor. Hole end correction 0.8, as for our own bodies.

| What the kernel is told about the thumbs | Left thumb | Right thumb | Right is larger by |
|---|---:|---:|---:|
| Both plain holes through a 2.4 mm wall | 52 mm² | 75 mm² | 44% |
| Left through its real thick rim (8.4 mm), right plain | 96 mm² | 73 mm² | – |
| Left through its rim, right through the real duct (9.6 mm at 2.15 times the hole's area, counted as 4.5 mm of passage) | **96 mm²** | **114 mm²** | 19% |
| **The real instrument** | **104 mm²** | **110 mm²** | 6% |
| Left plain, right through a duct as long as ours (counted as 11 mm) | 52 mm² | 154 mm² | 196% |
| Our duct body as built (`oot-floor-rthumb-tube-v638`) | about 66 mm² | 171 mm² | 160% |

- **The kernel lands within 8% on the left thumb and 4% on the right** once it is told about the rim and the duct. So the real thumb sizes are what our kernel would cut.
- **The OoT's thumbs are alike because both sit behind a passage.** The thick rim nearly doubles the left thumb (52 to 96 mm²). The short duct adds half to the right (75 to 114 mm²). Without either, the right would be 44% larger, the same as on our body without a duct (66 and 95 mm², 43%).
- **Ours are far apart for two reasons the table separates:** our duct counts as 11 mm of passage against the real 4.5 mm, and our left thumb has no rim.
- **So the two fixes in step 1 are the right ones, by the kernel:** a duct that ends in the floor (shorter), and a thick rim on the left thumb.
- The areas of the real holes are counted pixel by pixel on the mesh cuts (0.2 mm pixels), not computed from the two axes, so the lens shape is taken as it is. An ellipse with the same axes would be 135 and 119 mm²; the lenses are 82% and 87% of that. The older study measured the same holes another way and got the same 110 and 104 mm².

**A contradiction this test found, not settled.** The ECAN3 study, and with it the night run, opened the OoT's holes in another order: left pinky at A5, left thumb at E6, right thumb at F6.

| Left-hand hole | Real | Kernel, standard order | Kernel, the study's order |
|---|---:|---:|---:|
| L_ring | 34 mm² | 22 | 31 |
| L_middle | 31 mm² | 40 | 19 |
| L_index | 53 mm² | 14 | 52 |
| L_pinky | 20 mm² | 40 | 29 |
| L_thumb (rim counted) | 104 mm² | 96 | 127 |
| R_thumb (duct counted) | 110 mm² | 114 | 56 |

- **The thumbs fit the standard order. The left-hand fingers fit the study's order,** above all the left index (53 real, 14 against 52) and the left pinky (20 real, 40 against 29). Over all twelve holes the study's order fits a little better (areas off by a factor of 1.41 on average, against 1.65).
- The cell network says the same: in the standard order it reads the real instrument 85 to 110 cents sharp from A5 to D6, against 21 cents on average in the study's order.
- The owner's word and the maker's own page say standard fingering, so the likeliest reading is that **both models misjudge the left-hand holes of this instrument**: two of them (left ring, left index) open into recesses and all four into the floor's channel, which neither model handles well. A recording of the printed instrument would settle it.
- **The night's finding does not depend on the order.** The floor's effect on the right thumb reads −74 cents in the standard order and −71 in the study's (2 mm cells, k_hole 0.938). The Eclipse was run through the kernel too and is as mixed: neither order fits all its holes.

## 3. The work, in order

Each step is a code-only trial key, as in the night run. No preset, parameter or limit changes. Each new shape gets a small test. Builds go to `addon_out/`.

### Step 1. The duct as part of the floor (the owner's first point)

**Now:** `passages.py` makes a round tube of fixed length, checks that it reaches *past* the floor's far face, and cuts it in. That is why it pokes through, and why it adds 350 to 550 mm² of hanging surface.

**Proposed:** a new kind, `funnel`, built in `partitions.cut_sheet` where the floor is made, not afterwards:

- The floor's own surface rises to the thumb hole's inner rim round the hole and is open in the middle. Wall thickness stays the floor's (0.8 mm; OoT 0.7 to 0.9).
- The opening is a lens at the floor, about twice the hole's area (OoT: 21.4 × 16.7 mm, 236 mm²), with its points along the print's up direction. A lens has no level roof, so it prints without support. The hole outside stays whatever shape the body gives it.
- The walls flare from the hole to the floor, as on the OoT (the cut shows about 15°).
- Nothing extends past the floor. The check "reaches past the far face" goes; the check "closed all round, sealed from the window's side" stays.
- The existing `dips` code already lifts the floor toward a hole with a set slope. The funnel is that dip carried all the way to the rim and opened, so most of the machinery exists.

**Then measure, on the 63.8 cm³ floor body:** the hanging surface against the first duct (793 mm²), the right thumb's floor step against −55 (first duct) and −71 (real), and the hole size the network retuning asks for.

**Risk.** The night's dipped-floor trial weakened the thumb's step to −26, because the dip closed 90% of the window's side of the chamber. A funnel lifts less floor than that dip did (a cone, not a 3 mm flat rim), but it may show the same loss. Our chamber is also deeper at this hole than the OoT's (floor 17.9 mm from the hole against about 10), so our funnel will be longer than the real one whatever its shape. That is the prefab body, not the duct.

### Step 2. A floor at one distance from the finger holes (the owner's third point)

**Now:** with `follow`, the floor lies at one *share* of the chamber's depth. Where the body is deep the floor is far from the holes, where it is shallow it is near.

**The references:** the floor or sheet lies at a near-constant distance from the holes' inner ends: 6 to 8 mm on the OoT, 4 to 6 mm on the Eclipse.

**Proposed:** one more way to place the sheet, `chamber_sheet_offset_mm`: the sheet is the finger face's inner surface moved inward by a fixed distance (trial values 7 mm for the floor, 5 mm for the Eclipse sheet). The share of air on the finger side then becomes a result to report, not an input.

**Then measure:** the same floor-step table as the night, against `oot-floor-v638`. The left index moved the wrong way on every floor of the night (+6 to +27 cents where the real one has −29); a floor that keeps its distance there is the first thing that might turn it.

**Risk.** A constant distance moves air between the two sides, so A4 will shift; by how much is not known. The first cavity mode must be rechecked against the 1.30 screen.

### Step 3. Fins under the tubes (the owner's fourth point; inside printability)

**The reference:** the Eclipse's wall list holds three thin pieces of 0.65 to 0.8 mm near holes on the finger side, 35 to 52 mm³ each. They match what the owner saw: a triangular blade under a tube, pointing down in the print pose, so the tube's underside starts on a point and grows at 45° instead of hanging.

**Proposed:** `hole_tube_fins`, on by default for any inward tube and for the funnel's outside:

- A blade in the plane of the tube's axis and the print's up direction, under the tube, from the tube's free end back to the chamber wall at 45°. Thickness 0.8 mm (two lines of a 0.4 mm nozzle).
- It needs the print's up direction. The add-on already knows the two print poses (`tools/print_pose_study.py`); the fin takes the pose the build is made for.
- Measured with the print-pose tool: hanging surface under the tubes before and after. Target: the tubes add nothing that hangs past 45°.

**Also in this step:** the same tool does not take 63.8 cm³ bodies yet, so the night's hanging figures for the floor bodies are rough. That gap is closed here, so steps 1 and 2 can be measured properly.

**Acoustics:** a fin of 40 mm³ is 0.05% of the chamber. No pitch effect is expected; the network will confirm it within its limits.

### Step 1b. The ridge between the hands (the owner's fifth point)

*Moved into step 1 on the owner's word, 2026-12-08: it is built and measured together with the duct, on the floor as it is now.*

**The reference:** on the Eclipse the finger face is about 6 mm thick, with a recess under each hand. Between the two recesses the face stays thick. That is the "wall": a ridge about 3 mm high in a channel about 6 mm deep, so it closes roughly half of the channel between the hands. It is present 11 mm into the body and gone at 8 mm. It is not a free wall and adds no hanging surface.

**Proposed:** a trial key that leaves a ridge on the finger face between the left-hand and right-hand holes, its height a share of the channel's depth (trial: half). The network compares with and without.

**Honest expectation:** unknown. The maker gives no reason for it. It may be a by-product of thickening the face under each hand, not a tuned feature. One trial settles whether the model sees anything.

## 4. What stays as it is

- **Tubes:** the owner's reading is right. Ours are already the Eclipse's kind, a bore through the shell that stands a little into the chamber. `tubes-mixed` is the set that passes every check. Only the fins are missing.
- **Outside holes round:** recorded as the owner's preference, supports outside accepted. No work needed except the ducted right thumb (section 2).

## 5. Not checked, and at risk

- The fins and the ridge were read from cuts and from the stored wall list. Their exact outlines were not measured (thickness to about 0.2 mm, the ridge's height to about 1 mm).
- The OoT funnel's flare angle is read from one cut.
- Whether the funnel keeps the right thumb's step is not known until it is built (step 1's risk).
- The network cannot judge a duct or tube finely: one of its settings alone moves these figures by 5 to 25 cents. Recording the two printed ECAN3 instruments is still the stronger evidence (doc 15, step 3).
