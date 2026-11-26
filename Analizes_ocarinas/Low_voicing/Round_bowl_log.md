# Round bowl run (2026-11-25): the round window in a round soft bowl, against the owner's photo

Worktree `.claude/worktrees/ocarina-low-voicing-dish-009b14`. Seed P4-80 only; port 20°, pipe +4° and 57 mm, cone neck tilted 6°,
wall 3 / 6 mm, mesh refined within 30 / 24 mm of the window. The round window everywhere: the soft length, the rule's tip radius 1.0
(8.890 × 9.048 mm, 62.83 mm², hash `5f3adc096c76`): **a new voicing hash against the rule of 2026-11-17 in every trial**, unprinted.
Nothing is committed. No add-on file is changed. Written as the run went, round by round.

The target: `reference_photos/round_bowl_targets/target_3_blue_ceramic_round_bowl_four_views.png` (third-party, kept on this disk,
not for git). The owner: "target this voicing bowl shape like in the pictured ones, here is a multi angle view".

## 1. What the photo measures (fractions; millimetres only through our window, 8.89 mm)

Read on a 2× enlargement of the four panels (each panel 627 px). The window's diameter is taken at the outer edge of its
unglazed ring (top left panel: 91.5 px across, 84.5 px tall, so the camera there is about 23° off the hole's axis, from beyond the labium).

| Quantity | Photo | How sure | In our mm |
| --- | --- | --- | --- |
| Bowl width (along the body) / window diameter | 2.86 (outer edge of the rim highlights); 2.6 on the middle of the rim band | fair (±0.2) | 23–25.5 mm |
| Bowl length (along the jet) / window diameter | 2.62 (corrected for the 23° view) | fair (±0.25) | 23.3 mm |
| Bowl length / width | 0.92: the bowl is a little longer along the body than along the jet | fair | — |
| Window centre along the bowl (0 at the neck end, 1 at the far end) | 0.40 | fair (±0.05) | — |
| Rim above the window's upper edge | 0.205 of the bowl length | poor (the top rim is a faint highlight under the band) | 4.8 mm |
| Rim beyond the window's far edge | 0.41 of the bowl length | fair | 9.6 mm |
| Window centred across the bowl | yes (centres 2.5 px apart) | good | — |
| Rim band (the highlight band of the rolled shoulder) / bowl width | 0.06–0.10 (15–25 px of 261) | fair | 1.5–2.5 mm of highlight; the rolled zone itself is wider, a radius of about 3–5 mm |
| Depth / width | 0.11 from the near rim in the low view (window 105 × 52 px, so a 60° view); the far rim gives 0.03, spoiled by the rise toward the neck | poor | about 2.7 mm at the window |
| Hole's bevel | about 4.5 px of 91.5 each side | fair | 0.4–0.5 mm |
| Thumb holes / window diameter | 1.0 and 1.05 | good | — |
| Gap from the rim to the nearer thumb hole | 0.1 of a window diameter (left) and 0.55 (right) | fair | 1 and 5 mm |

What the four views show, point by point against the prompt's reading:

1. **A plain round hole: yes.** Crisp edge, a narrow unglazed bevel, no funnel. In the low view the hole's neck-side wall shows
   tall inside the hole (the windway roof is thick there, as ours) and the far edge shows a short light bevel: the labium ramp is a
   short bevel at the hole's far edge, then the glazed floor goes on rising.
2. **Close to round: yes**, 0.92 along the jet against the body.
3. **The window in the upper half: yes (0.40).** The rim's top is close to the band but not on it (2.5 mm in the low view, more in the
   others, where the band's edge is foreshortened). Our window's upper edge sits at the neck's foot, so our bowl's top can be 2 mm
   above it (clean) or 3.5 mm (streaks from the neck's facets): the photo's 4.8 mm is out of reach, and the window will sit higher in
   our bowl (0.27–0.33).
4. **One concave floor, deepest at the hole: yes.**
5. **A rolled shoulder: yes.** Broad highlight bands, 1.5–2.5 mm wide, all round.
6. **Proud rim: likely.** Outside the bright crescent on the far side there is a dark band and then a second highlight about 5 mm
   further out, in two views (top left and low). A convex body would turn steadily away from the light; a second highlight needs the
   surface to turn back, so outside the crest there is a shallow hollow: the rim stands a little proud on the far side. Not proven
   (a flattened belly would do the same). Settled by trial, family G.
7. **The floor is the ramp: mostly.** Beyond a short bevel at the hole's far edge, the floor rises to the rim with no mark.
8. **Thumb holes at the rim: yes**, one almost touching it.
9. **Shallow: about 0.1 of the width**, poorly measured. Settled by trial, family H.

## 2. The pictures (family A)

- `round_views.py` (Blender): four views matched to the photo, from the trial's STL in the voicing frame of the build:
  `face` (straight at the face, 22° from beyond the labium, as the photo's top left), `tail34` and `bulb34` (38° to either side,
  18° from beyond), `low` (62° from the face, from beyond the labium back toward the neck). Perspective, 100 mm lens, 54 mm across
  at the aim point. Each twice: **matte** (`_rv_*`, the add-on's Workbench look, flat faces) and **glossy** (`_rg_*`, EEVEE, a dark
  blue glaze, roughness 0.21 with a thin coat, one disc light 240 mm across from the neck side and above; smooth shading split at
  35°, so the window's edge stays crisp).
- `round_card.py`: the glossy (and matte) views of several trials in rows, the photo's four panels in the first row with `--photo`
  (such a card stays out of git).
- The glossy views show at once what the matte views hid on `s3-oS3`: a thin bright line all round the rim (a crisp edge), a
  bright ring around the hole (the funnel), and a bright streak down the middle of the far side (the ramp's wedge). On `s3-oP3`
  (egg window, straight hole, teardrop hollow) they show the hollow's rim as a saw-toothed line: the second solid is a height
  field on a 0.25 mm grid, and where it crosses the skin at a shallow angle its grid shows. Any prism trial needs a finer rim.

## 3. Trials

Every trial below carries the mark **new voicing hash** (`5f3adc096c76`, the round window); it is not repeated per trial.
"Checks" lists the add-on's unexpected failures; `prism_thin` is `prism_thin.py --ref s3-oS1` (plastic around the lip against the
bare round window: the area that is thinner than both the bare body's labium and 1.32 mm). Grades: A reads as the photo, B one
difference left, C rough or a different form. Pictures: `images_s3/P4_<trial>_rg_*.png` (glossy), `_rv_*` (matte), and the
night's `_dish*`, `_thumbclose`, `_back34close`.

### Round 1 (A, B, C on the existing cutters)

- **s3-xA1** (A): `s3-oS3` built again. Identical record (plastic 68.82 cm³, hole edge 3.49–4.47 mm, 1.41 mm deep, 4.19 mm
  under the bowl): the build repeats. Marks: walls rounded into the bowl above 2.5 mm (hash-blind). Checks: none. prism_thin 0.
  Glossy: a thin bright line all round the rim (a crisp edge), a bright ring around the hole (the funnel), and a bright streak down
  the far slope (the ramp's wedge); the bowl is long along the body. **C** (a different form: funnel, wedge, crisp rim).
- **s3-xB1** (B): round 26 × 26 mm, top 2 mm above the upper edge, round-over 0.8 mm down and 2.5 mm out, rim rounded 3 mm.
  Marks: walls rounded above 3.06 mm. Checks: none. prism_thin 0. The hole still sits in a cone: the rule's flare is the funnel,
  and the short round-over only puts a ring at the funnel's top. The rim is softer than xA1 but still a line in the
  three-quarter views. **C**.
- **s3-xB2** (B): 24 × 27 mm, round-over 0.6 / 1.5 mm, rim rounded 4 mm. Same as xB1, the funnel's top ring crisper. **C**.
- **s3-xB3** (B): 26 × 30 mm, round-over 1.2 / 4 mm, rim rounded 2.5 mm, q 1.5, 2.0 mm deep. A softer funnel, still a funnel;
  the rim reads as a soft step. **C**.
- **s3-xC1** (C, existing prism cutter): straight window + second solid, round 26 × 26 mm, 3 mm deep, level ramp with the labium
  floor, 2 mm floor across the bowl. Marks: **new window shape** (straight walls, hash-blind); **named test of the 4 mm rule**.
  Checks: none. prism_thin 0 (least 0.40 mm, at the lip). The hole is a plain hole, as the photo, but a horizontal ridge crosses the
  bowl below it (where the ramp's correction ends) with a dent beside it, the rim shows the 0.25 mm grid in places, and the hole's
  top rim is notched. **C**.
- **s3-xC2** (C): xC1 with the second solid on a 0.12 mm grid. The rim is smoother; the ridge stays. Lip edge 0.393 mm (rule
  0.400, within the check's 0.05). Same marks, checks none, prism_thin 0. **C**. The rim's line was not only the grid: in xC1's
  cutter grid the field crosses the skin anywhere from 0.45 mm inside to 0.2 mm outside the outline (the smoothed outside, σ 2.5,
  lies off the true skin), so the rim ends at a varying angle. This is why the ray cutter ends its rim on the outside smoothed only
  0.4 mm.

**Family B's limit, met in round 1:** the rule's flare widens to about 13 mm at the bowl's floor (the cutter keeps the rule's cut
to 2.9–3.3 mm here), so the hole at the floor is a funnel whatever the round-over: a short one leaves a ring at the funnel's top, a
long one (xA1) a broad cone. No setting of the round-over, the outline or the rim hides it. Two more B trials are kept for the
best rim B can give (round 3); then this family stops.

### Round 2: the ray cutter (C, F)

New cutter, `round_dish._ray_cut` (`night_cut = {"rays": ...}`): the window a straight prism of the rule's outline (subdivided
to 0.15 mm), and the bowl one surface sampled along rays from the window's centre, ring by ring, out to the rim and 3 mm beyond.
No rectangular height-field solid and no Boolean union inside the cutter: the rim is a ring of the mesh. The field is the prism
mode's (floors, roof, ramp held on the middle line, labium floor), evaluated pointwise with bicubic interpolation. The rim ends
on the outside smoothed only 0.4 mm; beyond it the cutter rises 0.03·d² over the skin. Profile `pow` (1 − ρ²) or `shoulder`
(that floor, then a quintic over the last `rim_w` mm that ends level with the outside, with no jump of slope or curvature).
All of round 2: marks **new window shape**, **named test of the 4 mm rule** (2 mm floor within 9 mm of the window).

- **s3-xC3** (C): round 26 × 26 mm, 3 mm deep, paraboloid (a crisp rim), hole rounded 0.4 mm. Checks: none. Hole rim 2.85 mm
  (sides) to 3.42 (upper edge), 2.85 mm of plastic beside the window. prism_thin: 0.03 mm² at |y| = 1.0 mm (the core's edge),
  0.05 mm under the bare body there. One round bowl and a plain hole, at last; but a thin rim line, a narrow groove below the hole
  (the labium floor's step at the core's edge), and the ramp's trough makes the far slope steep in the low view. **C**.
- **s3-xF1** (F): xC3 with a 3 mm rolled shoulder. Checks: none. Same prism_thin point. The rim line is gone; the shoulder reads
  as a soft roll. Groove and trough as xC3. **B** (left: the groove and the trough).
- **s3-xF2** (F): 5 mm shoulder. Checks: none. Same prism_thin point. The softest rim so far, a broad roll close to the photo's
  highlight band. **B** (same two).
- **s3-xC4** (C): 21 along the jet × 25 mm (the photo's proportions with the top 2 mm above the upper edge: window centre at
  0.31), 2.6 mm deep, 3 mm shoulder. Checks: none. prism_thin 0. A compact bowl; the hole reads large in it and the far slope is
  short and steep (the ramp has to rise 3 mm in 10 mm). **C**.
- **s3-xC5** (C): xF1 with the ramp's correction wider (bell 5 mm) and longer (8 mm). Checks: none. The wide pin pulls the hole's
  sides down toward the lip's height: a horizontal crease across the bowl at the window's level. Worse. **C**.
- **s3-xC6** (C): xF1 2.2 mm deep. Checks: none. Shallower: the groove and trough read more against a shallow floor. **B−**.

Fix for round 3: the labium floor now comes in smoothly across the core (the ramp's plane within 0.3 mm of the middle line, the
floor in full from 0.85 mm); the step and its 0.05 mm deficit go.

### Family D: one analytic bowl through the labium (solved, not built)

`round_family_d.py` (results in `night_grids/family_d.json`). Conditions: through the top of the labium edge (xw 8.89, z 0.4 mm)
at the rule's 20°; 3.27 mm at the window's upper edge (1.6 mm over the windway roof at 1.67); meeting the 6 mm face's outside.

| Surface | Radius | Bowl it forces | Depth | What the add-on's labium check would read |
| --- | --- | --- | --- | --- |
| Paraboloid, 20° at the edge itself | R 6.5 mm, bottom 2.4 mm upstream of the lip | 17 mm across, 16 along the jet | 5.9 mm (3.7 at the window's sides) | 35.5° (fails, ±0.5°) |
| Paraboloid whose check reads 20° | R 9.8 mm | 20.5 × 18 mm | 5.6 mm (3.7 at the sides) | 20.0°, but 7.5° at the edge and a 0.08 mm residual: a curved ramp |
| Sphere, 20° at the edge | R 7.6 mm | 15 × 14 mm | 5.9 mm | 41.9° (fails) |
| Paraboloid at the photo's proportions (25 mm, 2.5 mm deep) | R 31 mm | — | — | its bottom would lie 2.5 mm beyond the upper edge toward the neck, and the upper edge would sit 1.6 mm under the window's inner plane: impossible |

**Verdict:** on a 6 mm face the rule's labium (0.4 mm, 5.5 mm under the outside) and the windway roof (3.27 mm at the upper
edge) force any single quadric to be a small deep cup, 15–20 mm across and 5.6–5.9 mm deep (depth / width 0.28–0.4 against the
photo's 0.1), and a ramp that curves through the band the check reads. The photo's proportions and the rule's labium cannot both
hold in one analytic bowl. What can hold is a surface that is straight at 20° through the band the check reads (0.5 to 4 mm
beyond the lip) and curves only beyond and beside it: that is the ray cutter's field with the ramp held on the middle line
(families C, F, J). For such surfaces the deciding measure is `prism_thin.py` beside the tip, not the labium check.

Crease numbers (`morning_metrics.py`, extended to the ray cutter: the rim band 0.85–1.10 of the outline, the 99th percentile of the
angle between neighbouring faces on the 0.1 mm grid): xA1 52.5°, xC1 66°, xC3 36°, **xF1 12.8°, xF2 8.5°**. The rolled shoulder
takes the rim's line away; the matte crease map agrees (no line at the rim of xF2). Inside the bowl the ray trials show 9–10 % of
faces over 3° against 2.3 % for xA1: the crease map shows the ray rings as faint concentric facet edges (0.34 mm apart, 5–10°
across the tight shoulder) and the core's two lines below the hole. Denser rings from round 4.

### Round 3 (the core blended; E, G, H begin)

- **s3-xF3** (F): xF2 with the labium floor brought in smoothly across the core. Marks: new window shape, named test (2 mm).
  Checks: none. prism_thin **0** (the core's edge fixed). Rim p99 8.5°. One round bowl with a soft rolled rim and a plain hole;
  the groove below the hole is down to a short faint tick (about 2 mm). A broad highlight lies across the far slope rather than
  at the rim. **B** (left: the far rim does not catch the light as the photo's crescent does).
- **s3-xC7** (C): xF3, 3.2 mm deep and tilted (deeper on the lip's side, tilt 0.25). Same marks; checks none; prism_thin 0. The
  tilt puts a fold beside the window at its widest. Worse. **C**.
- **s3-xC8** (C): xF3 with the ramp's correction wider (4.5 mm) and a short upstream fade (1.5 mm). Same marks; checks none;
  prism_thin 0. A hard horizontal crease at the window's level (rim p99 18°, bowl p99 21°): the short fade pulls the hole's sides
  down abruptly. **C**. The ramp's correction stays at 3.5 mm and fades over 3 mm upstream.
- **s3-xE1** (E), first build: **failed** ("the uneven skin intersects itself"). The voicing frame's footprint also covers the
  deck side of the body, and the dish pulled those vertices too (normals the other way): it thinned the deck until the skin
  folded. Fixed (only the thumb face near the window: normal's share along the frame's z over 0.35, landing above −2 mm); the
  fixed skin tests clean (0 self-intersections, 459 vertices placed exactly on the ramp's plane). Built again in round 4.
- **s3-xG1** (G): xF3 with a crest 0.5 mm high, 4 mm wide, 1 mm outside the rim, full away from the neck. **Faulty build**:
  the same leak added up to 1.7 mm of plastic on the deck side under the bowl's footprint (plastic 69.07 cm³ against 68.86).
  Kept as a record only; built again as s3-xG2. On the thumb face it shows what a proud rim does: the far rim catches the light
  as a bright crescent, with a dark band and a second highlight outside it, as the photo's two top views and its low view.
  Thumb holes unchanged (L 11.83 mm, chimney 6.01 mm, as xF3).
- **s3-xH1** (H): xF3 3.8 mm deep (the floor beside the window then on the 2 mm floor: 2.33 mm of plastic there). Same marks;
  checks none; prism_thin 0. Deeper; the low view shows more of the far wall, and the photo's low view looks shallower than
  this. **B−**.

### Round 4 (E built again, G again, denser rings, size and place)

- **s3-xE1** (E), second build: the bowl pressed into the wall (thickness field: round 26 × 26 mm, 3 mm deep, 5 mm rolled
  shoulder, the lip's zone of the skin placed on the rule's plane, 459 vertices exactly on it), and a cutter that only makes the
  straight hole. Marks: new window shape, named test (2 mm). **Checks FAIL: `voicing_dimensions`, `voicing_orientation`**
  (labium −20.70° against 20.00°, edge 3.21 mm against 0.40, offset 1.21 against −0.20). The pressed bowl itself is the softest
  surface of the run, but a collar stands round the hole and the lip is not cut. The cutter's grid shows why: inside the 6 mm
  wall the voicing's own solid (the block over the pocket, which the rule's cut carves) stands up to 3.0 mm just beyond the lip and
  falls to the ramp's plane 3 mm downstream; beside the window it stands at 3.1–3.3 mm. A skin pressed below it leaves it standing.
  So the night's "ring inside" (`s3-nD1`, `s3-nD5`) was this solid, not only the window's flare, and a straight window does not
  take it away. prism_thin 0 (the lip is thick, not thin). **C**.
- **s3-xG2** (G): the crest of xG1 with the leak fixed (thumb face only): 0.5 mm high, 4 mm wide, 1 mm outside the rim, full
  away from the neck. Marks: new window shape, named test (2 mm). Checks: none. prism_thin 0. Thumb holes unchanged (11.83 /
  13.76 mm). Plastic 68.91 cm³ (+0.05 against xF3). The far rim catches the light as a bright crescent with a darker band and a
  second highlight outside it, as the photo. Rim p99 12.7° (the crest's own curvature counted in the rim band). **B** (the
  groove's tick below the hole; the bowl a little long downstream).
- **s3-xF4** (F): xF3 3.6 mm deep and conical (p 1.6), rays twice as dense (110 rings, outline every 0.1 mm). Marks: new window
  shape, named test. **Checks FAIL: `topology`** (20 zero-length edges: the pure cosine ring spacing put the first ring 0.003 mm
  from the hole's round). The surface itself is the smoothest of the ray trials so far (bowl p99 8.6°, 6.2 % of faces over 3°
  against 9.6 %). prism_thin 0. Built again as xF5 with a mixed ring spacing. **B** on the look, failed on topology.
- **s3-xI1** (I): xF4's bowl 23 along the jet × 26 mm (the far rim on the body's crest; window centre at 0.28). Marks: new
  window shape, named test. Checks: none (the same dense rings passed here). prism_thin 0. The far rim is close enough to
  catch the light: a bright crescent at the bottom of the bowl, as the photo's top left, with no crest. The hole reads deep.
  **B** (left: the hole's depth and the tick below it).
- **s3-xI2** (I): xF4 with the top 3.5 mm above the upper edge (27.5 × 26 mm; window centre at 0.29). Marks: new window shape,
  named test. Checks: none. prism_thin 0. The top runs into the neck's foot and shows a small notch and streaks there (the neck's
  own coarse facets, not refined here), as the night run found. The window still sits at 0.29, not the photo's 0.40. **B−**.

### Round 5 (around s3-xI1: crests, a pad, the two J profiles, E with a carving cutter)

From here the hole's round has a floor of 0.03 mm in the lip's zone (0.01 before): the labium edge reads 0.398 mm (rule 0.400,
check ±0.05). Thumb holes unchanged in every trial of the round (L 11.83 mm, R 13.76 mm), so no crest or pad reached them.

- **s3-xF5** (F): xF4 built again with the mixed ring spacing. Marks: new window shape, named test (2 mm). Checks: none (the
  topology failure is gone). prism_thin 0. Rim p99 8.3°, bowl p99 8.4°, 5.7 % of faces over 3° (the least of the ray trials).
  26 × 26 mm, 3.6 mm deep, conical: a smooth round bowl with a crescent on the far slope. **B** (the tick below the hole, the hole
  reads deep).
- **s3-xG3** (G): xI1 with a crest 0.5 mm high, 4 mm wide, top 1 mm outside the rim, full away from the neck. Marks: new window
  shape, named test. Checks: none (`voicing_keepouts` passes; `volume_capped_air` passes, 79.66 cm³). prism_thin 0. Plastic 68.97
  cm³ (+0.05). The closest to the photo so far: one round bowl, a plain hole, the far rim a little proud and catching a bright
  crescent, a darker band and a second, fainter highlight outside it, as the photo's top views. **B+** (left: the short tick below
  the hole; the hole reads deeper than the photo's).
- **s3-xG4** (G): the crest 0.8 mm high and 5 mm wide. Same marks; checks none; prism_thin 0; plastic 69.02 cm³. The proud rim
  is plain to see from every angle; it begins to read as a lip added to the bowl rather than the bowl's own shoulder. **B**.
- **s3-xH2** (H): xI1 on a local pad, the face 1 mm thicker (7 mm) under the rim, 7 mm wide, all round, fading toward the neck.
  Same marks; checks none (`volume_capped_air` passes: the pad is outside the chamber); prism_thin 0; plastic 69.09 cm³ (+0.24).
  The bowl's rim stands proud all round: a raised collar, more than the photo shows. **B−**.
- **s3-xJ1** (J): the rim from one number (a smooth minimum, blend 1.0 mm). **Flawed mesh**: the blend still lay under the
  outside at the outline (by k/4) where the mesh switched to "outside + 0.03 d²": a 0.25 mm step all round (rim p99 42.8°).
  Checks: none. Built again as xJ3 with the mesh run out to where the blend ends. **C** (the step).
- **s3-xJ2** (J): a loft, one profile curve per ray, no bowl field: the hole's rim at 2.6 mm (raised to the windway roof at the
  upper edge), nearly level there (slope 0.1), a quintic to the outside, tangent to it at the rim. Same marks; checks none;
  prism_thin 0. The floor near the hole is flatter, but the quintic's steep middle and the roof's rise make folds beside the
  window at its widest (rim p99 16.8°, bowl p99 13.7°). Less round than xI1. **C**.
- **s3-xE2** (E): xE1's pressed bowl with a small ray cutter (18 × 18 mm, 1 mm deep, 3 mm roll) to carve the voicing's block and
  the ramp. Marks: new window shape, named test. Checks: none (the labium is the rule's again: 20.00°, 0.398 mm). prism_thin 0.
  But a bowl inside a bowl: the small cutter's roll shows as a second ring inside the pressed bowl (rim p99 32.8°, 23 % of faces
  over 3°). **C**.

**Family E stops here.** The pressed bowl gives the softest outer surface of the run, but on this body the voicing's own solid
stands inside the 6 mm wall around the window up to 3.0–3.3 mm. A skin pressed below that leaves a collar (xE1, failing the
labium check), and a cutter that carves it leaves a second ring (xE2). E would need the voicing's block made to the pressed
surface, which is the add-on's own geometry.

### Round 6 (B's end, the rule's V, size, a thumb hole at the rim, depth, a narrower roll)

- **s3-xB4** (B): the one cutter's best rim: round 26 × 26 mm, the long flow (2.5 mm down, 9 out), rim rounded 5 mm, q 1.5,
  2.2 mm deep. Marks: walls rounded above 2.5 mm (hash-blind). Checks: none. prism_thin 0. The softest B (bowl p99 4.5°, 2 % of
  faces over 3°: the smoothest surface measured in the run), but the hole still sits at the bottom of a cone: the funnel. **C**.
  **Family B ends here**, as stated in round 1: no setting hides the rule's flare.
- **s3-xC9** (C): xI1 with the rule's V as the ramp (no level ramp, no labium floor needed). Marks: new window shape, named test.
  Checks: none. prism_thin 0. A plain channel below the hole, its two walls catching the light as two lines, as `s3-qP3` and
  `s3-oP1` before. Worse than the level ramp's short tick. **C**.
- **s3-xJ3** (J): the smooth-minimum rim (blend 1.5 mm) with the mesh run out to where the blend ends. Same marks; checks none;
  prism_thin 0. The rim is soft now (p99 10.5°), but the blend meets the floors beside the window and folds there (a bright
  band at the window's height on both sides). The quintic shoulder (F) does the same rim without the fold. **B−**.
- **s3-xI3** (I): 22 × 22 mm. Same marks; checks none; prism_thin 0. The hole fills the bowl; the roll is tight (rim p99 17°).
  Smaller than the photo's 2.86 window diameters (2.4 here). **C**.
- **s3-xI4** (I): 26 along the jet × 30 mm. Same marks; checks none; prism_thin 0. A wide soft bowl, the window high in it
  (0.25); smooth (bowl p99 7.8°, 5 % over 3°). Wider than the photo (3.3 window diameters). **B**.
- **s3-xI5** (I): xI1 with the RIGHT THUMB HOLE MOVED 4 mm toward the window (21.66 → 18.05 mm from it): it sits at the rim's
  shoulder as the photo's. Marks: new window shape, named test, **moved thumb hole (ergonomic change)**. **Checks FAIL:
  `volume_capped_air`** (79.51 cm³, −0.61 %, limit 0.5 %): moving the hole changes the capped air. **B** on the look, failed.
- **s3-xH3** (H): xI1 on the whole 7 mm face, 4.2 mm deep, for the look only. Marks: new window shape, named test.
  **Checks FAIL: `volume_capped_air`** (−0.57 %, as every 7 mm body) **and `voicing_keepouts`** (the thicker face stands up to
  50° steep inside the 45° flare from the window's rim, 7.2 mm high). The bowl looks deeper but no closer to the photo. **B−**, failed.
- **s3-xH4** (H): xI1 4.2 mm deep with 3 mm of plastic under the bowl away from the window. Marks: new window shape, named test
  of 2 mm beside the window, **named test of 3 mm under the dish**. Checks: none. prism_thin 0. Deeper (3.5 mm at the window's
  sides); the hole reads deeper still, further from the photo's shallow bowl. **B−**.
- **s3-xF6** (F): xI1 with a narrower roll (3.5 mm). Marks: new window shape, named test. **Checks FAIL: `topology`** (2
  self-intersections in the finished body; cause not found). The look is as xI1. **B** on the look, failed.

### Round 7 (around s3-xG3)

All five: marks **new window shape**, **named test of the 4 mm rule**; checks: none; prism_thin 0; thumb holes unchanged
(11.83 / 13.76 mm).

- **s3-xG5** (G): xG3 with a shallower hole: 2.6 mm of plastic beside the window (2.0) and 3.2 mm deep (3.6); the floor
  beside the window then sits at 2.97 mm. Rim p99 12.1°, bowl p99 8.0°. The hole no longer reads as a well: the floor comes up
  to it closer to the photo's, and the far rim's crescent stays. **B+** (the tick below the hole).
- **s3-xG6** (G): xI1 with a lighter crest (0.35 mm, 4.5 mm wide) fading further round toward the neck. Subtle: the far rim
  barely stands out. **B**.
- **s3-xG7** (G): the crest's top right on the rim (0.5 mm, 4 mm wide): the bowl's own shoulder rises instead of a crest outside
  it. One soft rim line, a little proud on the far side; no second highlight outside it. **B+**.
- **s3-xG8** (G): xG5's shallower hole with xG6's lighter crest. **The nearest to the photo of the run**: one soft round
  bowl, a plain round hole with a narrow round, the floor running up to it, a rolled rim catching a crescent on the far side, the
  rim a little proud there. **B+** (left: a short tick, about 2 mm, below the hole, where the labium floor brings the rule's V
  back beside the level ramp; and in the low view the far slope is steeper than the photo's, because the rule's 20° ramp runs
  4.5 mm beyond the lip on a 6 mm face).
- **s3-xF7** (F): xI1 with the hole's round 0.6 mm and the core's blend 0.45–0.95 mm. The tick is no shorter; a broader round
  shows a ring at the hole's edge in the glossy views. **B**.

## 4. Where the run ends

- **Built: 43 bodies** (s3-xA1 to s3-xJ3), and one first build that failed (s3-xE1, rebuilt). Checks failed on 5 bodies, each named
  above: xE1 (`voicing_dimensions`, `voicing_orientation`), xF4 and xF6 (`topology`), xI5 (`volume_capped_air`, the moved
  thumb hole), xH3 (`volume_capped_air`, `voicing_keepouts`: the 7 mm face). Two records are faulty builds, kept as records
  only: xG1 (the crest leaked to the deck) and xJ1 (a step at the rim from the mesh).
- **No trial reaches the photo in full (no A).** The best, s3-xG8, then s3-xG5, s3-xG3 and s3-xG7, all **B+**: they differ
  from the photo by the short tick below the hole and a steeper far slope in the low view.
- **What reached the photo, point by point** (for s3-xG8): 1 plain round hole with a narrow round (yes); 2 close to round, 23 ×
  26 mm, 2.9 window diameters across (yes); 3 the window in the upper half (yes, 0.28, not the photo's 0.40); 4 one concave floor,
  deepest at the hole (yes, with the ramp's valley beyond the lip); 5 a rolled shoulder (yes, 5 mm quintic); 6 the far rim a
  little proud (yes, a 0.35 mm crest); 7 the floor is the ramp (mostly: the rule's ramp is the floor on the middle line, with a
  short tick at the tip); 8 the thumb holes at the rim (no: they stay where the template puts them, 4.5 mm and more outside;
  moving one fails `volume_capped_air`, xI5); 9 shallow (2.7 mm at the window's sides, 0.1 of the width: yes).
- **Dead ends:** B (the rule's flare is a funnel at any setting), D (no single quadric through the labium and the windway roof
  can be wider than 20 mm or shallower than 5.6 mm on a 6 mm face), E (the voicing's block stands inside the wall around the
  window: a collar, or a second ring when carved), the rule's V on the round tip (a channel: xC9), the tilt and the short ramp
  fades (folds: xC7, xC8), the loft and the smooth-minimum rim (folds beside the window: xJ2, xJ3).
- **The two unsure points:** the proud rim (point 6) is real enough to matter: a crest of 0.35–0.5 mm, 4–4.5 mm wide, full away
  from the neck, gives the photo's crescent, dark band and second highlight (xG3, xG8); without it the far rim only catches a
  crescent when the bowl is short downstream (xI1). The depth (point 9): the photo's 0.1 of the width is about 2.7 mm here; the
  run's 2.7–3.1 mm at the window's sides matches it, and deeper bowls (3.5 mm, xH1, xH4) read further from the photo, not nearer.

## 5. Checked at full size, and what was not tried

**The best one at full size** (`P4_s3-xG8_rv_face.png`, the matte view; `P4_s3-xG8_dish.png`, raking light and crease map). The
grades above came from the glossy views at 200–250 px, which are smooth-shaded. At full size and flat-shaded, `s3-xG8` shows
three more marks beside the tick and the far slope:
- faint concentric facet rings over the whole bowl: the ray cutter's rings, about 5° between neighbouring faces on the crease
  map (6.7 % of the bowl's faces over 3°, against 2.3 % for the one cutter's `s3-xA1`);
- a short streak beside the hole at its widest point, plainest on the tail side. It is also a faint horizontal line across the
  window's middle in the raking light from beyond the labium: the ramp's correction fading upstream (over 3 mm) where the hole's
  rim descends toward the lip;
- the crest's outer foot shows as a faint second contour outside the rim in the flat-shaded view.

`s3-xG5` has the same cutter field as `s3-xG8` (only its crest differs) and `s3-xG3` nearly the same, so the same marks are
expected there. Their matte views were not opened at full size.

**What the grades mean, then:** a sign (B+, B−) ranks within a letter. No trial has a single difference left: every B above names
what remains, and on the best those are the tick, the steeper far slope, the faint ring facets and the streak at the widest
points. Grade A (reads as the photo) was given to none.

**Faulty records:** the faulty mark of `s3-xG1` (the crest leaked to the deck) and `s3-xJ1` (a step at the rim) was added to
`round_bowl_trials.py` after they were built. Their records in `trials_s3/` and `series3_trials.json` carry the first description;
this log and the trials file carry the mark. Rebuilding them now gives the fixed result (as `s3-xG2` and `s3-xJ3`).

**Thumb holes against the crest** (`trials_s3`, fields `holes.*.wall_mm` and `thumbs.*.plastic_on_skin_at_rim_mm`): on the best
three the walls read 6.010 / 6.016 mm and nothing stands on the skin at the holes' rims, the same as the crest-less `s3-xI1`. No
crest reached a hole, so no chimney changed.

**Floors measured:** beyond 9 mm of the window the plastic under the bowl is 5.5 mm at its least on the best three (the 4 mm floor
is not reached there); beside the window 2.97 mm (`xG8`, `xG5`) and 2.64 mm (`xG3`).

**Not tried:**
- F's second way, a rolling-ball fillet from `blend_fillet.py` limited to a ring around the rim. The quintic shoulder had already
  taken the rim's crease to 8°, and the time went to G.
- H's 3.4 mm under the bowl. Only 3.0 mm was built (`xH4`), and its look already went the wrong way.
- I's refinement of the neck's own mesh at its foot. The neck is the add-on's, and hooking its mesh was left undone; the 3.5 mm
  top was built without it (`xI2`).
- G's crest deliberately reaching a thumb hole. Not built, since it is a tuning change.

## 6. Family K: the dish 1–2 mm from the thumb holes (after the owner's note)

The owner, on the photo: "the outer dish keep it 1mm or 2 mm away from the thumb holes, in the images it doesn't get to close".

**The holes and the gaps before.** The thumb holes in the voicing frame (`round_hole_gap.py` on a wide grid of the bare
`s3-oS1`, `round_wide_grid.py`; `night_grids/thumb_holes.json`), centre and radius at the outside, in plan:
- left: xw 12.75, y −21.55, radius 5.47 mm;
- right: xw 17.70, y +30.15 (toward the tail), radius 6.34 mm.

The gap is measured from a hole's edge to where the dish's outside departs from the bare body's by more than 0.03 mm.

| Trial | Left hole | Right hole | Note |
| --- | --- | --- | --- |
| `s3-xG8`, `xG5`, `xG3` | 1.0 mm | 9.4–9.5 mm | the left gap is the crest's outer foot |
| `s3-xI1`, `xF5` | 4.0 mm | 12.1–12.6 mm | the plain rim |
| `s3-xA1` (`s3-oS3`) | 0.3 mm | 8.7 mm | |

The template puts the right hole about 9 mm further from the window than the left. So a bowl centred on the window can come
1–2 mm from one hole only.

**The outlines** (`round_fit_holes.py`): the ray cutter's ellipse, its top kept 2 mm above the window's upper edge, its half-width
and its shift toward the tail solved for a set gap from both holes' edges (or the half-width alone for the left hole). The crest
of `xG8` is kept on the far rim and faded to nothing within 1 mm of a hole's edge (full from 4 mm). The skin is refined within
36 / 30 mm. `xG8`'s depth and roll throughout.

All seven: marks **new voicing hash**, **new window shape**, **named test of the 4 mm rule** (2.6–3.0 mm beside the window).
Checks: none. prism_thin 0. Thumb holes unchanged (walls 6.010 / 6.017 mm, nothing on the skin at their rims).

- **s3-xK1** (K): 23 × 38.4 mm, shifted 4.8 mm toward the tail, no crest. Gaps 3.1 / 3.3 mm: a plain rolled rim ends about 1 mm
  inside its outline, so its outline was too far out for the target. A wide oval with the window off-centre across it. **B−**.
- **s3-xK2** (K): xK1 with the crest faded at the holes. Gaps **1.8 / 1.6 mm**. The bowl reaches both holes as asked, but it
  reads as a broad oval along the body, not the photo's round bowl, and the streak beside the hole at its widest points is
  stronger than on `xG8`. The window's sides sit deeper (2.72 mm) while its upper edge stays at 3.8 mm. **B−**.
- **s3-xK3** (K): outline 1.6 mm from the holes (23 × 39.5 mm). Gaps **1.6 / 1.6 mm** (the crest's fade sets them). As xK2. **B−**.
- **s3-xK4** (K): outline 2.6 mm (23 × 37.3 mm). Gaps **1.8 / 1.65 mm**. As xK2. **B−**.
- **s3-xK5** (K): centred on the window, 23 × 28.6 mm, for the left hole only. Gaps **1.6 mm** (left) / 8.2 mm (right). It keeps
  `xG8`'s round look, a little wider, with the left hole just outside the rim as the photo's; the right hole stays off.
  **B+** (as `xG8`, and the right hole's gap not met).
- **s3-xK6** (K): xK3 with the floor beside the window held at 3.0 mm and 3.0 mm deep. Gaps **1.6 / 1.6 mm**. The streak at the
  hole's widest points is softer than on xK3, but still there; still the broad oval. **B**.
- **s3-xK7** (K): a plain rolled rim (no crest) reaching both holes: outline 0.6 mm from them, 23 × 41.8 mm, shifted 5.0 mm.
  Gaps **1.65 / 1.84 mm**. The widest bowl; the oval and the streak as xK3. **B−**.

**What it comes to.**
- With the template's thumb holes, a dish 1–2 mm from both is a broad oval, about 23 × 38–42 mm, set 5 mm toward the tail with
  the window off-centre across it (xK2, xK3, xK4, xK6, xK7).
- A dish 1–2 mm from the left hole keeps the photo's round bowl (xK5), but leaves the right hole 8 mm off.
- The photo has both: a round bowl and both holes just outside it. That needs the right thumb hole about 7 mm nearer the window.
  That is an ergonomic change, and moving it 4 mm already failed `volume_capped_air` (`s3-xI5`). Not built.

Sheet: `sheet_s3_round_bowl_K.png`. Tools: `round_wide_grid.py`, `round_hole_gap.py`, `round_fit_holes.py`.

## 7. The owner's choice after the run: `s3-xB4` (2026-11-25)

The owner: "From the run the one that hold more closely accurate is the P4-s3-xb4 work a plan to refine this approach in a subsequent run".

- **This overrides the grades above.** This log grades `s3-xB4` a C, closes family B as "a funnel" and names `s3-xG8` the best. Those were my readings. "No funnel" was the prompt's reading of the photo, not the owner's. The owner did not say what reads right in `s3-xB4`.
- **What `s3-xB4` has that the others lack:** the rule's own window (hash unchanged, 4.32 mm under the bowl, no straight walls), a round 26 × 26 mm outline with the window in its upper half, the long flow (2.5 mm down, 9 out), and a rim rounded 5 mm with q 1.5.
- **Measured now:** its dish ends 3.4 mm from the left thumb hole and 11.6 mm from the right (`round_wide_grid.py`, `round_hole_gap.py`); the owner asks 1 to 2 mm. Its depth is 1.55 mm, not the 2.2 mm of the setting quoted in round 6.
- **Next run:** `low_voicing_round_B4.md` (trials `s3-y*`). Nothing built for it yet.

Asked what reads right in `s3-xB4`, the owner (2026-11-25): "What looks right, the voicing hole does not get some sharp edges to the sides, the  wide flow of the bowl that allows a seamless transition onto the shell, the round shape although it could be more elipsed but only if the height of the blend can be compromise if not a the more round look is acceptable since I also clarified that it should collide with the thumb holes". Read into `low_voicing_round_B4.md`: keep the soft sides of the hole and the wide flow; round is accepted, an ellipse only if the blend does not suffer; no collision with the thumb holes.
