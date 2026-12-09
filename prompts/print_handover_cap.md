# Print hand-over: the pressure cap and its test (2026-12-09)

This is for whoever prints and tests the mouth cap. It covers the design, how to print it, and a test plan that needs **no reaming**: no hole on the cap or on the instrument is drilled, reamed or filed.

Nothing here has been printed or measured. Every force and every percentage is an estimate from arithmetic. Open decisions are not listed here; they live in `prompts/handover.md` section 4.

## 1. What it is for

The acoustic kernel assumes a blowing pressure for each note: about 150 Pa on A4 rising to about 600 Pa on F6. That curve is an assumption. The cap lets a manometer (a pressure gauge) read the real pressure in the mouth while a note sounds, so the curve can be replaced by measured numbers.

The gauge is an Hti-Xintai HT-1890, range ±2 psi. Read it in **inches of water (inH2O)**: that is its finest unit, 0.01 inH2O per step, which is 2.5 Pa. To convert: Pa = reading × 249.1.

| Note | Assumed pressure | On the display |
|---|---|---|
| A4 (lowest) | 150 Pa | 0.60 inH2O |
| F6 (highest) | 600 Pa | 2.41 inH2O |

## 2. The files

All in `addon_out/P4-bowl-sculpt-grip-75-cone-neck-lean-capgroove/` (git-ignored trial outputs).

| File | What | Material |
|---|---|---|
| `…_mouth_cap.stl` | The cap. **Two meshes in one file**: housing and seal | PETG + TPU |
| `…_test_neck.stl` | The neck's top 26 mm, closed: no windway | Same as the body |
| `….stl` | The prefab body with the cap groove on its neck | As the body |
| `…_collar.stl` | The neck collar, unchanged | As before |
| `…_step0_plate.stl`, `…_step0_neck.stl` | Print step 0 (2026-12-09, `tools/print_step0_samples.py -- --cap-groove`): a hole plate, and a 46.7 mm closed neck with the groove for the collar's fit. The long neck can stand in for the test neck | As the body |
| `mouth_cap_cut.png`, `mouth_cap_iso.png` | Section and outside view | |
| `…_mouth_cap.json` | Every size of the cap as built | |

To rebuild (the body takes about 10 minutes, the cap about 1):

```bash
OCARINA_PYTHON=$PWD/.venv/bin/python /opt/homebrew/bin/blender -b --factory-startup --python-exit-code 1 --python tools/prototype_cone_neck.py -- --variant lean --cap-groove
```

```bash
OCARINA_PYTHON=$PWD/.venv/bin/python /opt/homebrew/bin/blender -b --factory-startup --python-exit-code 1 --python tools/prototype_mouth_cap.py -- --renders
```

The cap's sizes are the constants at the top of `tools/prototype_mouth_cap.py`. The groove's sizes are in `ocarina_addon/cone_neck.py` (`CAP_GROOVE_…`).

## 3. The design

Lengths below are along the neck, measured from the **mouth face** (the flat end the lips touch). Negative is down the neck, positive is past the face, toward the player.

### 3.1 The neck side

The prefab's neck is an oval cone. Its mouth end is 15.8 × 9.6 mm with a 1.0 mm bevel, so the flat mouth face is 13.8 × 7.6 mm. One feature was added for the cap:

- **Cap groove:** from −4.4 to −2.0 mm, 2.4 mm wide, 0.35 mm deep, round in section. Its edges slope 27°, so a soft bead can ride out again.
- **Wall left at the groove:** 2.55 mm to the windway (limit 1.2 mm).
- **Side effect:** the lips reach this groove when the instrument is played without the cap. It is shallow but may be felt.
- **The voicing did not change.** Its hash reads `688aa1f37671` since 2026-12-09 (`ee4d2058d0a3` before; the hash gained two inputs, the built voicing is the same), still never measured.

The groove is off by default. The add-on panel has no option for it; only the prototype script's `--cap-groove` makes it.

### 3.2 The cap

It follows the owner's sketch "Captured TPU seal" (second version). Size: 31 × 28 mm across, 28 mm tall, about 6.1 g PETG and 1.1 g TPU.

**Housing (PETG).** One hard part does four jobs:

- **Skirt**, from −12 to −5 mm: guides the cap on the neck with 0.25 mm of play all round. The hard part centres the cap, not the soft one.
- **Pocket**, from −5 to +0.6 mm: holds the seal. Its outside is 5.4 mm off the neck, which leaves 2.2 mm of PETG behind the seal's rib and 2.9 mm elsewhere.
- **Blow tube**, from the mouth face to +16 mm: the bore equals the neck's mouth face (13.8 × 7.6 mm) and narrows slightly to 13.0 × 6.8 mm at the lip end. The last 9.4 mm is free for the lips. Outside at the lip end: 15.8 × 9.6 mm, the neck's own size.
- **Barb**, on the finger side, leaning 45° toward the body: see 3.3.

**Seal (TPU).** A short ring, 5.6 mm tall, 2.25 mm thick (2.9 mm at the bead):

- **No air between seal and housing.** It fills the pocket. The script checks that housing and seal together are exactly the one solid they were cut from.
- **Rib:** from −3.7 to −2.7 mm, 0.7 mm into the housing. With the ledge under the seal and the roof over it, the seal cannot be pulled out either way.
- **Bead:** at the seal's lower end, centred at −3.2 mm. Same round section as the groove, 0.05 mm higher than the groove is deep. It is the snap, and the first seal.
- **Bevel lip:** lies on the neck's 45° bevel and covers all of it. It sits 0.2 mm lower than the bevel, so the snap holds it pressed on. This is the second seal.
- **Between bead and lip** the seal stands 0.25 mm off the neck. This is deliberate: squeezed TPU keeps its volume and needs room to move into. This gap is on the neck side, not behind the seal.

**Overlap.** The seal's mesh reaches 0.4 mm into the housing's mesh (0.28 mm square to the roof). That shared volume is where the slicer interlaces the two materials.

### 3.3 The tap and the barb

- **Tap hole:** 1.5 mm, straight down the barb's axis, about 20 mm long. It opens into the blow tube 5.0 mm past the mouth face.
- **Barb**, for 1/8 inch (3.2 mm) silicone tube, measured along its axis from the cap's outside:

| Part | From–to | Diameter |
|---|---|---|
| Foot (half sunk in the housing) | to 7.0 mm | 6.5 mm |
| Shank | 8.5–11.0 mm | 3.6 mm |
| Barb | 11.3–12.1 mm | 4.4 mm |
| Nose | 12.1–15.5 mm | 4.4 → 3.0 mm |

The tube goes over the barb and closes on the shank behind it. The foot is long because the thick housing runs beside it; a tube up to 6.8 mm outside clears the housing.

### 3.4 Why the reading can be trusted

- **The tap reads the pressure that drives the windway.** The air in the blow tube is slow, so almost all of its pressure is still pressure, not speed. The reading is low by at most 2.1 %, and by the same fraction on every note.
- **A leak at the seal does not falsify the reading.** It only wastes breath. The tap is upstream of it.
- **A leak at the tube or barb does falsify it.** That joint has no flow in it when tight, so any leak there drops the reading.
- **The tap hole's size does not matter.** No air flows through it once the gauge has settled. It only has to be open. This is why it needs no reaming.

## 4. Printing

**Orientation.** The STLs are already in print position. Do not rotate them.

- **Cap:** stands on its lip end, an oval ring of 14.6 × 8.4 mm. The barb rises at 45°. No supports needed. Use a brim: the footprint is small for a 28 mm tall part.
- **Test neck:** stands on its cut end, 28.7 × 17.4 mm.

**Cap, in the slicer:**

1. Load the STL and split it into parts (not into objects). You get two: the large one is the housing, the small ring is the seal.
2. Housing → PETG, at least 3 walls. PETG walls are airtight; infill is not.
3. Seal → TPU, **1 wall, 15 to 20 % gyroid infill, no solid top or bottom layers**. See the warning below.
4. Leave the overlap for the slicer to resolve. If it asks which part wins, either works.
5. Layer height 0.2 mm or finer. The bead is 0.65 mm high in all.

**Why the seal must print as a sponge.** The TPU is backed by hard plastic all round, so it gives only as much as the material itself. Common 95A TPU is about seven times stiffer than O-ring rubber. Printed solid, the estimated force to push the cap on is 150 to 300 N: too much. Sparse infill makes it several times softer. This estimate is rough.

**Test neck and body.** Print the test neck in the same material, layer height and direction as the body's neck. The groove then comes out the same on both, and the test neck tells you something about the real one.

**Do not ream, drill or sand anything.** That includes the tap hole, the groove and the bevel. If a feature is wrong, change its number and reprint (section 6).

## 5. The test plan

Seven steps, cheapest first. Each has a pass mark. Stop at the first failure and go to section 6.

### Step 1. Look at the prints

| Check | Pass |
|---|---|
| Hold the cap to a light and look down the barb | Light shows through the tap hole |
| Blow gently into the barb with a finger off the tube | Air comes out inside the blow tube |
| Pull the seal with a fingernail at the bore | It does not lift from the PETG |
| Press the seal with a fingernail | It dents and comes back: sponge, not solid |
| Run a nail round the groove on the test neck | One even groove, no blobs or seam bump |

A tap hole that is open but smaller than 1.5 mm passes. Only a closed one fails.

### Step 2. Check the gauge against a water column (once)

The gauge's accuracy is not stated by its maker. Check it at three points.

1. Zero the gauge with both ports open.
2. Push a tube on the "+" port. Lower the tube's free end straight down into a tall glass of water.
3. Read at depths of 15, 30 and 60 mm.

| Depth | Should read |
|---|---|
| 15 mm | 0.59 inH2O |
| 30 mm | 1.18 inH2O |
| 60 mm | 2.36 inH2O |

Pass: within 0.05 inH2O at each depth. If it is off by a steady factor, write the factor down and apply it to every later reading.

### Step 3. Snap test on the test neck

1. Push the cap straight onto the test neck by hand.
2. Pull it off. Repeat five times.

Pass: it goes on with a firm thumb push, you feel or hear the bead drop into the groove, it does not rock, and it comes off by hand. After five cycles the seal is not torn and still sits in its pocket.

### Step 4. Seal test on the test neck (the dead end)

The test neck has no windway, so a tight cap is a closed box.

1. Cap on the test neck. Tube from the barb to the gauge's "+" port. Zero the gauge first.
2. Blow into the cap and hold about 2.4 inH2O (the top of the playing range).
3. **Flow check:** with a tight seal you cannot breathe out at all. If air keeps leaving your mouth, something leaks.
4. **Hold check:** while holding pressure, close the lip end with your tongue and watch the display for 5 seconds.
5. **Where it leaks:** wet the skirt's rim and the barb joint with soapy water and blow again. Bubbles show the place.

Pass: no flow you can feel, no bubbles, and the reading still above half after 5 seconds. The closed volume is only a few cm³, so a slow fall is normal; a drop to zero in a second is a leak.

Repeat at about 0.6 inH2O. A seal can be tight at high pressure and leak at low pressure, or the other way round.

### Step 5. Fit on the real neck

Only now put the cap on the instrument.

Pass: same snap feel as on the test neck. The skirt's rim stops about 7 mm above the collar and touches nothing.

A small leak here is acceptable (section 3.4). Judge it by breath: the note should not need clearly more air with the cap than without.

### Step 6. Does the cap change the reading or the note?

1. **Two-port check.** Cap tap on "+". A second tube held in the corner of your mouth on "−". Play a mid note. Pass: the display stays within 0.03 inH2O of zero. This shows the tap reads mouth pressure.
2. **Pitch check.** Play A4, C5, C6 and F6 with and without the cap, at the same loudness, into a tuner. Pass: each note within about 5 cents both ways. The cap is upstream of the windway, so it should not change pitch; this confirms it.

### Step 7. Measure the notes

This is the actual measurement. The finger holes stay **as printed**.

1. Zero the gauge. Note the room temperature.
2. Measure each finger hole as printed with a caliper or pin gauges and write the diameters down. The kernel is then fed the real holes, not the designed ones. This replaces reaming.
3. For each of the 21 notes of the fingering chart: play it steadily, in tune by the tuner if it will go there, and read the gauge. Use the gauge's AVG mode or film the display; it has no logging.
4. Record per note: fingering, inH2O, cents off, and whether the note was stable, airy or would not sound.
5. For four notes (A4, C5, C6, F6) also record the lowest pressure where the note starts and the highest before it breaks. That gives the usable range, not one point.
6. Play the whole set three times, not in the same order.

Notes that will not come into tune with as-printed holes are still worth recording: write the pressure where the note sounds best and the cents it is off.

## 6. If a step fails

| What you see | Likely cause | Change | Then reprint |
|---|---|---|---|
| Tap hole closed | Hole too small for the printer at 45° | `TAP_D_MM` 1.5 → 1.8 | Cap |
| Cap will not snap on, or needs force that could break the neck | TPU too stiff, or bead too high | First: fewer walls, less infill. Then `BEAD_SQUEEZE_MM` 0.05 → −0.10 | Cap |
| Cap goes on but no snap, falls off | Bead too low or groove printed shallow | `BEAD_SQUEEZE_MM` 0.05 → 0.15 | Cap |
| Leaks at the skirt on the test neck | Lip not pressed, or bead not sealing | `LIP_PRESS_MM` 0.2 → 0.35 | Cap |
| Cap rocks on the neck | Skirt too loose | `CLEAR_MM` 0.25 → 0.15 | Cap |
| Skirt binds before the bead reaches the groove | Skirt too tight | `CLEAR_MM` 0.25 → 0.35 | Cap |
| Seal pulls out of the housing | Materials did not bond | `KEY_MM` third number 0.7 → 1.0, `OVERLAP_MM` 0.4 → 0.6 | Cap |
| Tube slips off the barb | Barb too small for this tube | Fifth and sixth pair of `TIP_MM`: 4.4 → 4.8 | Cap |
| Barb snaps off | Thin shank printed across its layers | Shank diameter in `TIP_MM` 3.6 → 4.0 | Cap |
| Groove rough or uneven on both necks | Seam or layer height | Move the seam, finer layers | Test neck first |

Change one number at a time. All fixes are on the cap except the last, so the body is printed once.

## 7. What is not known

- **Snap force.** Estimated only. The TPU's stiffness as printed is the biggest unknown; step 3 measures it by hand.
- **How the slicer handles the shared volume.** Not tried in any slicer.
- **The tube's outside diameter.** Taken as at most 6.8 mm.
- **Barb strength.** 1.05 mm of wall at the shank, 0.75 mm at the nose's end. Push the tube on gently, with a twist.
- **The 2.1 % low reading** is an upper bound from flow arithmetic, not a measurement. Step 6 checks it.
- **The feel of the groove under the lips** when playing without the cap.
- **Tests:** the three cone-neck tests pass. The five full suites were run after this work on 2026-12-09 (finished 04:18) and all pass: kernel 166, plain 163, study 3, Blender 113 (1 skipped), extension 4. No test builds the cap or the groove; only a print checks them.
