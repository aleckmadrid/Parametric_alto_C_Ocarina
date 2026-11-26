# Round bowl, B4 refined (2026-11-25): `s3-xB4` made clean and repeatable

Worktree `.claude/worktrees/ocarina-low-voicing-dish-009b14`. Seed P4-80 only: port 20°, pipe +4° and 57 mm, cone neck tilted 6°,
wall 3 / 6 mm, mesh refined within 30 / 24 mm of the window. Prompt: `low_voicing_round_B4.md`. Trials `s3-y*`, group `b4`,
in `round_b4_trials.py`. Nothing committed, no add-on file changed, nothing printed.

**What the owner chose (2026-11-25):** "From the run the one that hold more closely accurate is the P4-s3-xb4 work a plan to refine
this approach in a subsequent run". Asked what reads right: "What looks right, the voicing hole does not get some sharp edges to
the sides, the  wide flow of the bowl that allows a seamless transition onto the shell, the round shape although it could be more
elipsed but only if the height of the blend can be compromise if not a the more round look is acceptable since I also clarified
that it should collide with the thumb holes". And earlier: "the outer dish keep it 1mm or 2 mm await from the thumb holes".

**Marks on every trial (not repeated below):**
- the round window: soft length, tip radius 1.0, 8.890 × 9.048 mm, 62.83 mm², hash `5f3adc096c76`, a NEW VOICING HASH
  against the rule of 2026-11-17;
- the window's walls rounded into the bowl above about 2.5 mm, a window shape the hash does not see (as `s3-xB4`).

**Checks on every built trial**, unless a trial says otherwise: no unexpected failure. Fails `hole_limits[print]` and
`hole_limits[nominal]` (the thumb holes above the 12 mm pad limit), as every body of this series, listed as expected by the
runner. Warns `shell_hole_walls`, `ergo_finger_pitch`, `ergo_hole_lean_side`. The labium is 20.00° with a 0.400 mm edge on
every body (`voicing_dimensions`).

New tools: `b4_preview.py` (Blender; a cutter's finished outside without building the body, about 6 s: the skin with the
cutter's underside taken out, ray-cast on a 0.1 mm grid with flat normals; it does not reproduce the Boolean's own trim line),
`b4_preview_plot.py`, `b4_compare.py` (a record against `s3-xB4`'s), `b4_rim_map.py` (where the rim's creases sit),
`b4_fit_side.py` (the outline's half-width for a set gap to the left thumb hole), `b4_strip.py` (the same crop of several
trials side by side), `round_b4_run.sh`, `round_b4_test_cut.py`.

## Stage A: the reference

- **s3-yA1**, `s3-xB4` built again unchanged. **The record repeats exactly:** plastic 68.9372 cm³, capped air 79.6575 cm³,
  cutter 2426.576 mm³ (61 976 triangles), hole xw 0 to 16.959, y −8.554 to +8.740 mm, edge z 3.34 to 4.94 mm, depth 1.555 mm,
  4.318 mm under the bowl, 2.406 mm over the windway roof, walls kept exactly to 2.52 mm, thumb-hole walls 6.010 / 6.016 mm,
  nothing on the skin at their rims, the same checks. Only the cavity mode differs, in the fifth decimal (1.36015).
- **The rim's worst crease (52.8°) is not at the neck's foot.** `b4_rim_map.py` puts it at xw −0.5, y ±1 mm: 0.5 mm above the
  window's upper edge on the middle line, 0.14 mm above the outer face. That is the small raised lip of point 4. Its cause (cutter
  grids): above the upper edge the outside has a valley where the neck's flank meets the domed skin. Smoothed over 2.5 mm for the
  bowl, the valley is filled, so the bowl field lies 0.1 to 0.5 mm **above** the outside there. The cutter cuts nothing above the
  upper edge (the bowl's "top 2 mm above the edge" is never cut), and the hole's round-over meets the skin at about 48°.
- **What limits the depth** (checked again on `cut_s3-yA1.npz`): as the prompt says, about 0.45 mm of room beside the hole and
  none on the middle line beyond the lip, where the 4 mm floor binds.
- **The wedge (point 2)** is the rule's ramp, kept exactly up to 2.52 mm, which is 6.0 mm along the ramp from the lip at the tip
  (xw 8.9 to 14.9). Its V crease down the middle comes from the rule's pointed tip (tip radius 1.0). The round-over starts at
  2.6 mm there.
- **The flow is not 9 mm anywhere.** It is capped at 55 % of the way from the hole's edge to the outline. On this outline the
  room is at most 7.0 mm (at the ramp's tip; 2.0 at the upper edge, 3.6 to 3.9 at the sides), so the flow is 3.9 mm at the tip,
  2.0 mm at the sides and 1.1 mm at the upper edge (`flow` in the new cutter record). `lip_out` 9 never binds on this outline.
- **The notch (point 3)**: the round-over's start height jumps from 2.6 to 3.8 mm between neighbouring curves at the hole's upper
  corners, and each curve leaves the wall in the direction of one 0.1 mm segment of the flare, which jumps where the flare
  bends above the outer face. The result is short streaks along the flow at the upper corners.

**The edits to `night_dish.py` are off by default** (all in `_bowl_cut`): `top_follow`, `lip_cap`, `lip_cap_tip`, `flow_smooth`
(+ `flow_smooth_deg`), `lip_z`, `fs_smooth`, `t1_fd`, `t2_du`, `rim_prof = "quintic"` (+ `rim_out`, `c_out`, `sig_rim`, `m_r`),
and, for the record only, `flow` in `LAST["cut"]` and the cutter's curves in `GRID_LAST`. **Proof:** the `s3-yA1` cutter tested
before and after the edits is bit-identical (the grids S, B, C, E and rho, and every record field). The cutters of `s3-xA1`,
`s3-xB1`, `s3-mU2`, `s3-mV4`, `s3-oS3` (bowl), `s3-pC1` (prism), `s3-nB23` (night oval), `s3-xG8` and `s3-xK5` (rays) match
their saved build records to within 5·10⁻⁵ mm³; the same difference shows in modes the edit does not touch, so it is the test
path against the build path, not the edit.
- **s3-yA2**, `s3-yA1` rebuilt after every edit to `night_dish.py` of this run (all new options off): **its record equals
  `s3-yA1`'s in every field** (plastic, cutter volume and triangles, hole extent, edge heights, depth, under, checks); only the
  build time differs.

## Stage B: the same shape, cleaner

Judged by whether the fault goes and nothing else moves. Creases from `morning_metrics.py` (bowl: inside 85 % of the outline,
faces no steeper than 37°; band: 0.5 to 4 mm outside the window's outline; rim: 85 to 110 % of the outline).

| Trial | Change | Cutter mm³ | Bowl p99 / >3° | Band p99 / max | Rim p99 / max | Ramp end max | Result |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `s3-yA1` | none | 2426.58 | 4.51° / 2.0 % | 8.16° / 47.0° | 12.6° / 52.8° | 1.76° | reference |
| `s3-yB1` | grid 0.2 mm | 2426.56 | 4.51 / 2.0 | 8.23 / 47.3 | 12.6 / 48.6 | 1.79 | no change |
| `s3-yB2` | grid 0.15 mm | 2426.44 | 4.45 / 1.9 | 8.11 / 46.9 | 12.6 / 48.6 | 1.74 | no change |
| `s3-yB3` | top 1 mm above the edge | — | — | — | — | — | **refused** |
| `s3-yB4` | `top_follow` | 2435.54 | 4.61 / 2.1 | 6.92 / 43.0 | 12.0 / **38.0** | 1.76 | **the raised lip goes** |
| `s3-yB5` | skin split 3× within 24 mm | 2426.55 | 4.51 / 2.0 | 8.16 / 47.0 | 12.6 / 52.7 | 1.76 | no change (build +33 s) |
| `s3-yB8` | `keep_ramp` | 2420.42 | 5.29 / 2.9 | 8.16 / 47.0 | 12.6 / 52.8 | **7.50** | worse: a ridge at the ramp's end |
| `s3-yB9` | `lip_cap_tip` 0.85 | 2422.96 | 4.51 / 2.0 | 8.16 / 47.0 | 12.6 / 52.8 | 1.94 | no visible change |
| `s3-yB10` | `flow_smooth` 20 | 2426.37 | 4.51 / 2.0 | 8.16 / 47.0 | 12.6 / 52.8 | 1.68 | slight: lines beyond the kept ramp fainter |
| `s3-yB14` | `t1_fd` 0.4 | 2426.45 | **3.59 / 1.5** | **5.72 / 17.4** | 12.6 / 52.7 | 1.74 | **the streaks at the corners shorter** |
| `s3-yB6` | rays along the hole's normals | 2457.42 | **3.63 / –** | **5.64 / 28.4** | 11.2 / – | – | the corners as clean as `s3-yB14`; the staircase stays |
| `s3-yB17` | `subdivide` 0.15 (more rays) | 2426.80 | 8.14 / – | 14.06 / 47.8 | 12.8 / – | – | **worse**: radial streaks around the hole |

All built B trials pass (no unexpected failure; the labium is the rule's; the thumb-hole walls 6.010 / 6.016 mm and nothing on
the skin at their rims, as `s3-xB4`). Plastic within 0.007 cm³ of `s3-xB4`.

- **s3-yB1, s3-yB2** (the bowl's grid 0.2 and 0.15 mm): the stepped rim at the upper left stays exactly as it is in the glossy face
  view. It is not the bowl's grid.
- **s3-yB3** (top 1 mm above the upper edge, far rim kept): **refused by the cutter** ("the hole's edge comes within 1.00 mm of the
  bowl's outline", at the upper edge). The cutter needs at least 1.33 mm of room there (the flow is at most 55 % of it and must
  leave 0.6 mm), so a top 1 mm or 0 mm above the upper edge cannot be built on this cutter. Not built; the 0 mm one not tried.
- **s3-yB4** (`top_follow`: above the window's upper edge the bowl is held at most 0.05 mm under the outside, smoothed only
  0.6 mm there, by a smooth minimum, fading out by the window's widest point; the windway roof's floor applied again after):
  **the raised lip at the upper edge is gone.** The section shows the plastic over the windway rounding straight into the hole.
  The rim's worst crease falls from 52.8° to 38.0°, now at xw −2.4, y 4.4, where the bowl's top meets the neck's own foot.
  Plastic over the windway roof 2.10 mm (2.41; floor 1.6). Cutter +9 mm³; depth unchanged.
- **s3-yB5** (the skin split a third time within 24 mm): numbers unchanged, and the stepped rim at the upper left is still there.
  It is not the skin's facets either. The steps are about 0.4 mm apart, the spacing of the cutter's rays along the rim, and they
  show only at the upper corners, where the rays fan out from the stadium's end and cross the rim obliquely. Tested next in
  stage H: more points along the ring (`subdivide` 0.15) and rays along the hole's own normals.
- **s3-yB6, s3-yB7, s3-yB11, s3-yB12, s3-yB13** (previewed only, `b4_preview.py`): rays along the hole edge's normals, the stadium
  from the widest point, denser round-over sampling, the round-over starting 2.5 mm below the edge in height (`lip_z`), and its
  start smoothed along the ring (`fs_smooth` 30). None removes the streaks at the upper corners; `lip_z` adds a crease line at
  each corner (it leaves plastic there, up to 0.3 mm). Not built.
- **s3-yB8** (`keep_ramp`: the rule's cut whole to the outer face): the ramp's end becomes a ridge 7.5° across, the second ring of
  `s3-mV3` again; the depth falls to 1.29 mm and the hole reaches xw 18.76. Worse.
- **s3-yB9** (the flow up to 85 % of the room toward the tip only; the first try, 80 % all round, was refused by the cutter at the
  upper edge): the tip's flow grows from 3.9 to about 6 mm and leaves up to 0.3 mm more plastic near the far rim's middle. No
  visible change to the wedge.
- **s3-yB10** (the round-over smoothed along the ring within 60° of the jet, 20 passes, nothing at its ends): the two faint lines
  that run on from the kept ramp between xw 14.9 and 17 are fainter. The V itself, from the hole to xw 14.9, is the rule's ramp
  and stays.
- **s3-yB14** (`t1_fd` 0.4: the wall's direction at the round-over's start taken over ±0.4 mm of the wall instead of one 0.1 mm
  segment): **the streaks at the upper corners are shorter and fainter** in the preview, in the matte view from the tail, and in
  the numbers (band max 47° → 17°, bowl p99 4.5° → 3.6°). `t2_du` 0.45 (the bowl's slope where the flow meets it, previewed as
  `s3-yB15`) adds nothing to it.

- **s3-yB6** (built after the preview; rays along the hole edge's own normals, smoothed 6 passes): by the numbers as good as
  `t1_fd` at the corners (band p99 5.64°, max 28°, bowl p99 3.63°) and a little softer at the rim's upper corners (sector p99
  10.8° against 13.0°). In the pictures the corners look as `s3-yB14`'s; the staircase at the upper-left rim stays. The cutter
  takes 31 mm³ more. Tried with `t1_fd` in stage H (`s3-yH7`).
- **s3-yB17** (the add-on's rings subdivided to 0.15 mm, 118 584 cutter triangles against 61 976): **worse**. Radial streaks
  around the hole's upper half (bowl p99 8.14°, band p99 14.06°): finer rays follow the flare's twist at the corners more
  closely. The staircase stays. Not carried on.

**The wedge, stated plainly:** from the hole to xw 14.9 it is the rule's own ramp, kept exactly to 2.52 mm, with the V of the
pointed tip. It cannot go without leaving the rule's ramp, so it stays. What runs on beyond it is softened a little by
`flow_smooth`.

**Why stage B stopped:** two faults have a fix that moves nothing else (`top_follow` for the raised lip, `t1_fd` for the
notch); the wedge is the rule's; the stepped rim at the upper corners is neither grid nor skin, and is carried into stage H.

**The stepped rim, found later (on the finished bodies' 0.1 mm grids):** the rim is a crease line all round (about 10°, where the
cutter's rolled rim crosses the skin). At the upper corners it runs diagonally across the cutter's rays, which fan out from the
stadium's end almost along the body there, so the trim line zigzags from ray to ray. The steps are the rays' spacing (about 0.4 mm).
Two ways are tested in stages D and H: a rim with no crease (the quintic shoulder) and more or differently aimed rays
(`subdivide` 0.15, rays along the hole's own normals).

## Stage C: the rim 1 to 2 mm from the thumb holes

The owner: "the outer dish keep it 1mm or 2 mm await from the thumb holes"; the outline settled the same day: centred on the
window, symmetric across it, the sides fixed by the left thumb hole, slightly shorter than `s3-xB4`. The half-width `b` is fitted
with `b4_fit_side.py` for an outline 1.25 mm from the left hole's edge (on `s3-xB4` the dish ended 0.24 mm inside its outline:
3.16 mm outline, 3.40 mm measured). Gaps are measured on each finished body (`round_wide_grid.py`, `b4_gaps.py`).

| Trial | Outline (along the body × along the jet) | Far rim | Gaps L / R (measured) | Flow out: tip / sides / upper edge | Hole to xw | Depth | Bowl p99 | Band p99 | Rim p99 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `s3-yA1` | 26 × 26 | xw 24 | 3.40 / 11.59 | 3.9 / 2.2 / 1.1 | 16.96 | 1.55 | 4.51° | 8.16° | 12.6° |
| `s3-yC1` | 29.8 × 26 (b 14.92) | xw 24 | **1.61** / 9.95 | 3.9 / 3.5 / 1.1 | 16.96 | 1.57 | 5.00 | 9.43 | 12.3 |
| `s3-yC2` | 30.1 × 24 (b 15.07) | xw 22 | **1.61** / 10.18 | 2.3 / 3.8 / 1.1 | 17.79 | 1.39 | 6.60 | 11.30 | 12.9 |
| `s3-yC6` | 30.4 × 23 (b 15.19) | xw 21 | **1.61** / 10.32 | 1.4 / 3.9 / 1.1 | 18.38 | 1.38 | 6.19 | 9.89 | 13.0 |
| `s3-yC3` | 30.6 × 22 (b 15.32) | xw 20 | — | — | — | — | — | — | **refused** |
| `s3-yC4` | 31.0 × 21 (b 15.50) | xw 19 | — | — | — | — | — | — | **refused** |
| `s3-yC5` | 39.8 × 24, 4.78 mm toward the tail | xw 22 | 1.81 / 2.15 | 1.8 / 9.0 (tail) / 0.9 | 18.17 | 1.87 | 8.37 | 16.90 | 13.5 |

All built C trials pass (no unexpected failure). The thumb holes are unchanged on every one: walls 6.010 / 6.016 mm, nothing of the
bowl on the skin at their rims (0.000 mm), the same as `s3-xB4`. Plastic within 0.06 cm³ of `s3-xB4` (0.17 for `s3-yC5`).

- **The sides:** the fitted outline puts the dish 1.61 mm from the left hole's edge on all three centred bowls, inside the
  owner's 1 to 2 mm. The dish ends 0.36 mm inside its outline here (0.24 on `s3-xB4`), so no second fit was needed. The right
  hole stays 10.0 to 10.3 mm off, as the prompt expected; that side was not pushed out.
- **Widening the sides lengthens the flow at the sides** (3.5 to 3.9 mm, from 2.2): there is more room between the hole and the
  outline. The bowl reads wider and flatter across; the stepped rim at the upper corners shows more.
- **s3-yC1** (sides only, far rim kept at 24): the round look of `s3-xB4`, a little wider, the left hole just outside the rim.
- **s3-yC2** (far rim at xw 22): an oval wider than long. The flow below the lip shortens to 2.3 mm and the bowl is shallower at the
  tip, so the hole reaches further down the jet (xw 17.8). In the low view from beyond the labium the far rim begins to read
  as a line.
- **s3-yC6** (far rim at xw 21): the flow below the lip is 1.4 mm and the roll starts 1.7 mm beyond the hole's edge. The far rim
  reads as an edge in the low and face views. **This is where the flow below the lip starts to read as an edge.**
- **s3-yC3, s3-yC4** (far rim at xw 20 and 19): **refused by the cutter.** With the bowl that short, the bowl is shallow at the
  tip, the rule's ramp meets it at xw 18.95 to 19.2 (the ramp reaches the outer face at xw 18.8), and the hole's edge comes
  within 1.05 mm (xw 20) and 0 mm (xw 19) of the outline. A far rim nearer than about xw 21 cannot be built without cutting the
  rule's ramp short (a change of the rule's ramp, not built) or making the bowl deeper at the tip.
- **s3-yC5** (off the main line: one outline 1.25 mm from both holes, shifted toward the tail): a broad oval with the window
  off-centre; the tail side shows streaks fanning from the hole (bowl p99 8.4°, band p99 16.9°), as family K did. The gaps came
  out 1.81 / 2.15 mm (the right one just over 2; not refitted, it is a comparison column).

**The steps for the owner** (decision 1 of the prompt): far rim at xw 24 (`s3-yC1`, round), 22 (`s3-yC2`, slightly shorter, the
far rim begins to read) or 21 (`s3-yC6`, the shortest that builds, the far rim reads as an edge).

**Why stage C stopped:** the sides are met at the first fit; the far rim cannot come nearer than xw 21; the shifted oval is no
better than family K's.

## Stage D: the rim's roll

On `s3-xB4`'s outline. Rim creases from `b4_rim_map.py` by direction from the bowl's centre: the far rim (0 to 30° off the jet)
and the side (90 to 120°).

| Trial | Change | Rim p99 / far rim / side | Gaps L / R | Depth | Seen |
| --- | --- | --- | --- | --- | --- |
| `s3-yA1` | rim rounded 5 mm, cubic in height, ends 3 mm past the outline 0.3 mm over the outside | 12.6° / 10.3° / 11.1° | 3.40 / 11.59 | 1.55 | reference |
| `s3-yD1` | rounded 3 mm | 16.4 / 11.8 / 14.8 | 3.61 / 11.89 | 1.55 | the rim a clearer line |
| `s3-yD2` | rounded 7 mm | 11.4 / 8.5 / 8.8 | 3.20 / 11.40 | 1.55 | softer, blends further into the shell; the staircase at the upper left stays |
| `s3-yD3` | q 1.2 | 14.2 / 10.7 / 12.1 | 3.01 / 11.26 | 1.69 | the rim crisper |
| `s3-yD4` | q 2.0 | 11.6 / 7.6 / 8.9 | 3.61 / 11.89 | 1.33 | the far rim softer, a rim line at the sides; shallower |
| `s3-yD5` | **quintic shoulder**, ending on the outline | **9.7 / 3.3 / 5.5** | 3.80 / 11.93 | 1.55 | **no crease at the rim and no staircase**; a soft ring of curvature inside the outline |
| `s3-yD7` | quintic shoulder run on 1.5 mm past the outline | **9.9 / 1.9 / 1.2** (upper corners 2.9) | 2.81 / 11.02 | 1.55 | **no rim line in any view**: the bowl runs onto the shell; the neck's foot facets show a little more (cut ≤ 0.02 mm) |
| `s3-yD6` | quintic shoulder run on 3 mm past the outline | 10.4 / 1.9 / 1.4 (upper corners 4.1) | 2.40 / 10.55 | 1.55 | as `s3-yD7`, the dish a little larger (cutter 3577 mm³ against 2958) |

All D bodies pass (no unexpected failure); the thumb holes and capped air unchanged; plastic within 0.04 cm³.

- **The new option `rim_prof = "quintic"`** (the ray cutter's rolled shoulder on this cutter): the depth under the outside
  (smoothed 0.4 mm) falls from the bowl's to nothing along a quintic with no jump of slope or curvature at either end, reaching
  0 at `rim_out` mm past the outline; beyond, the cutter rises 0.03·d² over the outside for 3 mm, so it never crosses the skin
  at an angle.
- **The rim's crease was the cause of the staircase at the upper corners.** With the quintic (`s3-yD5`) the rim crease falls to
  3.3° on the far side and 5.5° at the sides, and the staircase is gone from the glossy face view: the trim line still zigzags
  across the cutter's rays, but with no crease it does not show.
- Ending on the outline, the quintic's roll is 5 mm long (the old cubic ran over 8 mm), and the curvature gathers into a soft
  ring inside the outline (glossy and matte views from the tail). Run on past the outline the ring goes (`s3-yD7`, `s3-yD6`).
- A wider cubic roll (7 mm, `s3-yD2`) softens the rim but keeps a crease (8.5° to 8.8°) and the staircase. q changes the bowl's
  own shape more than the rim (q 1.2 deeper and crisper, q 2.0 shallower).

**Why stage D stopped:** the quintic run on past the outline removes the rim's line and the staircase together; 1.5 mm of
run-on is enough (3 mm only makes the dish larger and brings it nearer the thumb holes). It goes to stage H.

## Stage E: depth, with the 4 mm kept

On `s3-xB4`'s outline. Depth is the deepest point of the bowl under the outside, outside the hole (cutter record).

| Trial | Change | Depth | Under the bowl | Hole's edge: sides / tip | Hole to xw | Gaps L / R | Bowl / band / rim p99 | Checks |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `s3-yA1` | none (D 2.2) | 1.55 | 4.32 | 4.82 / 3.34 | 16.96 | 3.40 / 11.59 | 4.5° / 8.2° / 12.6° | pass |
| `s3-yE1` | D 2.6 | 1.84 | 4.28 | 4.61 / 3.18 | 16.52 | 3.40 / 11.54 | 4.8 / 8.6 / 12.9 | pass |
| `s3-yE2` | D 3.0 | 1.94 | 4.24 | 4.39 / 3.11 | 16.35 | 3.40 / 11.50 | 5.1 / 8.6 / 13.6 | pass |
| `s3-yE3` | p 2.5 | 1.75 | 4.25 | 4.55 / 3.22 | 16.64 | 3.21 / 11.45 | 5.0 / 8.8 / 13.4 | pass |
| `s3-yE4` | p 3.0 | 1.85 | 4.19 | 4.32 / 3.17 | 16.50 | 3.20 / 11.26 | 4.8 / 9.0 / 14.7 | pass |
| `s3-yE5` | local pad 1 mm under the rim | 1.51 | 4.32 | 5.10 / 3.37 | 17.04 | 1.80 / 9.22 | 5.8 / 7.9 / 23.2 | **FAILS `topology`** |
| `s3-yE6` | NAMED TEST: D 3.0 with 3.4 mm under | 2.39 | 3.78 | 4.34 / 2.84 | 15.60 | **0.40** / 11.45 | 4.2 / 8.3 / 14.1 | pass |

On every E body: plastic within 0.07 cm³ of `s3-xB4` (+0.11 for the pad), capped air 79.6575 cm³ (−0.43 %, limit 0.5 %),
cavity mode 1.36 × F6, thumb holes unchanged (11.83 / 13.76 mm, walls 6.010 / 6.016 mm, nothing on the skin at their rims).

- **With the 4 mm kept, about 0.4 mm more depth is all there is:** `D` 2.6 gives 1.84 mm and `D` 3.0 gives 1.94 mm (the prompt's
  0.45 mm of room beside the hole). A flatter floor gives the same (p 2.5: 1.75, p 3.0: 1.85). The 4 mm floor then binds
  over most of the floor (4.19 to 4.28 mm under).
- Deeper bowls lower the hole's edge at the sides (4.82 → 4.32 to 4.39 mm), so the hole's soft sides start lower; the floor
  beyond the lip deepens by about 0.2 mm, and the hole at the floor ends a little sooner down the jet. In the glossy views they
  read a little deeper and otherwise the same as `s3-xB4`. The rim's crease grows a little (12.6° → 13.4 to 14.7°).
- **s3-yE5** (the pad, untested with this cutter): **fails `topology`**: two shells and one self-intersection (a sliver of plastic
  left where the cutter's rim crosses the padded skin). The look: a rim standing proud all round, with a dark band under the far
  rim, a raised ring rather than the photo's soft shoulder; it brought the dish to 1.80 mm of the left hole. The prompt said to
  check the first pad's record before planning more: it fails, so no more pad trials.
- **s3-yE6** (NAMED TEST OF THE 4 mm RULE, for the look only: 3.4 mm under, set 3.0 deep): 2.39 mm deep, 3.78 mm under. The bowl
  reads deeper; the dish's edge comes to **0.40 mm** of the left thumb hole (the deeper bowl moves the 0.03 mm contour out). It
  breaks the owner's 1 to 2 mm and the 4 mm rule. Not carried on.

**Why stage E stopped:** the room inside the rule is used up at 1.9 mm; the pad fails; the named test shows that more depth
costs both the rule and the thumb-hole gap.

## Stage F: the flow

The owner named "the  wide flow of the bowl that allows a seamless transition onto the shell" and the soft sides of the hole as
what reads right. On `s3-xB4`'s outline.

- **`lip_out` 7 and 11 (`s3-yF4`, `s3-yF5`) are inert on this outline:** their cutters are identical to `s3-yA1`'s (2426.576 mm³).
  The flow out over the bowl is capped at 55 % of the room to the outline everywhere, and the room is at most 7.0 mm, so the
  setting of 9 mm never binds. Not built. The flow's real length is set by the cap (`lip_cap`) and by the outline.
- **`lip`** (how far down the wall the flow starts, never below 2.6 mm) changes only where the flare above the outer face is
  shallow (the hole's upper corners and sides); on the steep walls and the ramp the 2.6 mm floor binds anyway:

| Trial | Change | Round-over starts at z | Flow out: tip / sides | Bowl / band p99 (band max) | Seen |
| --- | --- | --- | --- | --- | --- |
| `s3-yA1` | lip 2.5 | 2.60 to 3.93 mm | 3.9 / 2.2 | 4.51° / 8.16° (47°) | reference |
| `s3-yF1` | lip 2.0 | 2.60 to 4.14 | 3.9 / 2.2 | 4.30 / 7.04 (38°) | the corners a little cleaner; the flow starts higher there |
| `s3-yF2` | lip 3.0 | 2.60 to 3.72 | 3.9 / 2.2 | 4.47 / 8.49 (36°) | as `s3-xB4`, the upper-left streaks a little stronger |
| `s3-yF3` | lip 3.4 | 2.60 to 3.55 | 3.9 / 2.2 | 5.27 / 10.16 (59°) | the upper-left streaks stronger still |
| `s3-yF6` | `lip_cap` 0.65 | 2.60 to 3.93 | **4.6 / 2.6** | 5.04 / 8.67 (48°) | the flow around the hole a little wider; otherwise as `s3-xB4` |

All F bodies pass; plastic within 0.003 cm³ of `s3-xB4`; the thumb holes and gaps unchanged (3.40 / 11.59 mm).
`s3-xB1` to `s3-xB3` (the short flows of the last run) are the other side of this comparison: each showed a ring at the funnel's
top, which the long flow does not.

- A longer flow down the wall (`lip` 3.0, 3.4) starts the round-over lower at the upper corners, where the flare twists, and the
  streaks there grow. A shorter one (`lip` 2.0) is cleaner by the numbers but starts the round-over higher there: a slightly
  shorter flow, which the owner asked not to have.
- A longer flow out (`lip_cap` 0.65) is the one way to lengthen it on this outline: 4.6 mm at the tip (3.9) and 2.6 mm at the
  sides (2.2). It reads as `s3-xB4` with a slightly wider soft band around the hole. On the stage C outline the room at the sides
  is 6.4 to 7.2 mm (4.0 here), so the cap gives a wider flow there anyway (3.5 to 3.9 mm at 55 %).

**Why stage F stopped:** `lip` trades the streaks at the corners against the flow's length; `lip_out` is inert; the cap is the
lever, and it goes to stage H as the owner's decision 2 (the flow as `s3-xB4`'s or longer).

## Stage G: a rim that stands proud on the far side (untested pairing)

`s3-xG8`'s crest (plastic added in the thickness field, thumb face only, faded toward the neck and near the thumb holes) on the
one cutter, on `s3-xB4`'s outline.

| Trial | Crest | Gaps L / R | Rim p99 | Checks | Seen |
| --- | --- | --- | --- | --- | --- |
| `s3-yA1` | none | 3.40 / 11.59 | 12.6° | pass | reference |
| `s3-yG1` | 0.35 mm high, 4.5 mm wide, top 1 mm outside the rim | 1.80 / 8.94 | 15.4° | pass | a proud far rim: a lip with a dark band below it in the low view |
| `s3-yG2` | 0.5 mm high, 4 mm wide, top on the rim | 2.20 / 10.00 | 27.0° | **FAILS `topology`** (1 self-intersection) | a raised ring all round, crisper |

Both: plastic +0.03 to +0.04 cm³; capped air and the thumb holes unchanged (walls 6.010 / 6.016 mm; nothing on the skin at the
holes' rims: the fade keeps the crest off them). The gaps are measured to the crest's outer foot, so they shrink.

- **s3-yG1** gives the photo's proud far rim (the crescent, then a dark band). It also makes the far rim a feature, where the
  owner praised "a seamless transition onto the shell". Kept for stage H as the owner's decision 3, on the stage H outline.
- **s3-yG2** fails `topology`: the cutter's rim crosses the crest right at its top and leaves one self-intersection. As with the
  pad (`s3-yE5`), plastic added in the skin under the one cutter's rim is fragile; a crest outside the rim (`s3-yG1`) is not.

**Why stage G stopped:** the pairing works only with the crest outside the rim; whether to have it is the owner's choice.

## Stage H: together

The base of stage H, from stages B to D: `top_follow` (the raised lip), `t1_fd` 0.4 (the corner streaks), `flow_smooth` 20 (the
lines beyond the kept ramp), and the quintic shoulder run on 1.5 mm past the outline (`rim_prof` "quintic", `rim_out` 1.5: no
rim line, no staircase). The sides are refitted with cutter previews (`b4_preview_gap.py`, checked against built bodies: it reads
0.03 to 0.15 mm low) for 1.5 mm from the left thumb hole. Not in the base: more depth (stage E; tried as a neighbour), the longer
flow and the crest (the owner's decisions 2 and 3; neighbours), the pad (fails).

| Trial | What | Outline (along the body × jet) | Gaps L / R | Flow tip / sides | Depth | Bowl p99 | Band p99 (max) | Rim: far / side / upper corners |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `s3-yA1` | `s3-xB4` | 26 × 26 | 3.40 / 11.59 | 3.9 / 2.2 | 1.55 | 4.51° | 8.16° (47.0°) | 10.3° / 11.1° / 13.0° |
| `s3-yH1` | base, far rim xw 24 | 28.8 × 26 (b 14.38) | 1.60 / 9.81 | 3.9 / 3.2 | 1.56 | 3.74 | 6.28 (15.0) | 1.9 / 1.4 / 2.7 |
| `s3-yH2` | base, far rim xw 22 | 29.1 × 24 (b 14.53) | 1.46 / 10.06 | 2.3 / 3.4 | 1.32 | 4.06 | 6.06 (11.8) | 1.6 / 1.6 / 3.4 |
| `s3-yH3` | base, far rim xw 21 | 29.3 × 23 (b 14.65) | 1.46 / 10.14 | 1.4 / 3.5 | 1.33 | 5.11 | 6.27 (13.7) | 1.6 / 1.7 / 4.2 |
| `s3-yH4` | `s3-yH2` + longer flow (`lip_cap` 0.65) | as `s3-yH2` | 1.46 / 10.00 | 2.7 / 4.1 | 1.32 | 4.19 | 5.78 (12.4) | 1.5 / 1.5 / 3.2 |
| `s3-yH5` | `s3-yH2` + proud far rim (crest) | as `s3-yH2` | 1.46 / 7.28 | 2.3 / 3.4 | 1.32 | 4.10 | 5.98 (11.8) | 3.5 / 3.9 / 3.5 |
| `s3-yH6` | `s3-yH2` set 2.6 deep | as `s3-yH2` | 1.46 / 10.00 | 2.6 / 3.6 | 1.60 | 4.64 | 6.13 (11.3) | 1.9 / 1.7 / 4.7 |
| `s3-yH7` | `s3-yH2` + rays along the hole's normals | as `s3-yH2` | 1.46 / 10.00 | 2.3 / 3.4 | 1.32 | 4.49 | **4.82 (8.5)** | 1.6 / 1.7 / 4.4 |
| `s3-yH8` | `s3-yH2` with the quintic ending ON the outline (rolled band) | 31.2 × 24 (b 15.60) | 1.46 / 10.12 | 2.3 / 4.1 | 1.45 | 4.97 | 6.88 (14.0) | 3.5 / 2.9 / 4.6 |
| `s3-yH9` | `s3-yH8` + rays along the normals | 31.2 × 24 (b 15.60) | 1.46 / 10.12 | 2.3 / 4.1 | 1.45 | 4.49 | **4.82 (10.5)** | 3.5 / 3.0 / 4.2 |
| `s3-yH10` | `s3-yH1` + rays along the normals | 28.8 × 26 (b 14.38) | 1.60 / 9.81 | 3.9 / 3.2 | 1.56 | 3.63 | **4.65 (9.0)** | 2.0 / 1.6 / 2.5 |

**All stage H bodies pass** (no unexpected failure; the expected `hole_limits` failures and the three warnings, as every body).
On every one: the labium 20.00° with a 0.400 mm edge; voicing hash `5f3adc096c76`; plastic 68.89 to 68.97 cm³ (`s3-xB4` 68.94);
capped air 79.6575 cm³ (−0.43 %, limit 0.5 %); cavity mode 1.36 × F6; 4.21 to 4.22 mm under the bowl; 2.05 to 2.06 mm over the
windway roof (floor 1.6); the walls kept exactly to 2.52 mm and the rule's ramp exact for 6.0 mm beyond the lip; thumb holes
11.83 / 13.76 mm, walls 6.010 / 6.016 mm, nothing on the skin at their rims (the same as `s3-xB4`).

- **The rim is gone as a line.** On every base body the bowl runs onto the shell in the glossy and matte views; the rim's crease
  is 1.4° to 1.9° on the far side and at the sides (10° to 11° on `s3-xB4`), and the staircase at the upper corners is gone.
- **The upper edge is clean** (`top_follow`): no raised lip; the plastic over the windway rounds straight into the hole.
- **The corners** (the notch): shorter streaks with `t1_fd`; almost gone with `t1_fd` and the rays along the hole's normals
  together (`s3-yH7`: band max 8.5°, the matte view from the tail shows no notch).
- **The wedge stays**: it is the rule's ramp (see stage B).
- **The far rim steps (decision 1):** with the quintic shoulder the far rim does not read as an edge even at xw 21 (`s3-yH3`),
  unlike the cubic rim of stage C (`s3-yC6`). The step only changes the proportion: at xw 24 the round look of `s3-xB4`, a little
  wider; at 22 a slightly shorter oval; at 21 shorter still, the hole reaching further down the jet (xw 18.4) and the bowl
  shallower at the tip. Depth 1.56 mm at 24, 1.32 to 1.33 mm at 22 and 21.
- **The longer flow (decision 2, `s3-yH4`):** 2.7 mm at the tip and 4.1 at the sides (2.3 / 3.4); a slightly wider soft band
  around the hole, otherwise as `s3-yH2`; the rim softest of all (rim p99 6.7°).
- **The proud far rim (decision 3, `s3-yH5`):** the far rim stands as a lip with a dark band under it in the low view (the photo's
  crescent), a ring in the matte thumb-face view; it brings the dish's outer edge to 7.3 mm of the right thumb hole; the left
  gap stays 1.46 mm (the crest fades there).
- **Deeper (`s3-yH6`):** 1.60 mm (1.32); the hole's sides start a little lower; the look otherwise the same.
- **The rolled band (`s3-yH8`):** the quintic ending on the outline, as `s3-yD5`. The bowl's edge reads as a soft rolled band, as
  the photo's shoulder and as `s3-xB4`'s soft rim did, with no crease (3.5° far, 2.9° side) and no staircase. The dish
  ends nearer its outline, so the outline is wider (31.2 mm; b refitted to 15.60) for the same 1.46 mm gap.
- **s3-yH9, s3-yH10:** the rays along the hole's normals added to `s3-yH8` and `s3-yH1`, so that each of the best three has the
  cleanest corners. Both pass; the band beside the hole falls to 4.8° and 4.7° (p99), as on `s3-yH7`.

**Why stage H stopped:** every fault named in the prompt is either gone (the raised lip, the rim's line, the staircase, the notch)
or shown to be the rule's (the wedge); the rim sits 1.5 to 1.6 mm from the left thumb hole; what is left are the owner's choices.

## The best three

All three: seed P4-80, port 20°, pipe +4° and 57 mm, cone neck tilted 6°, wall 3 / 6 mm, skin refined within 30 / 24 mm; the
round window (soft length, tip radius 1.0, 8.890 × 9.048 mm, 62.83 mm², hash `5f3adc096c76`); the one cutter
(`night_dish._bowl_cut`) with the rule's window walls kept exactly to 2.52 mm and rounded into the bowl above (hash-blind); the
rule's ramp exact on the middle line for 6.0 mm beyond the lip (20.00°, 0.400 mm edge); 4.21 to 4.22 mm of plastic under the bowl
(rule 4); 2.05 to 2.06 mm over the windway roof (floor 1.6); every check passes but the two `hole_limits` every body fails.

**The settings** (`round_b4_trials.py`; all keys of `night_cut.bowl`, eps 0.3, subdivide 0.25):

| | `s3-yH7` | `s3-yH9` | `s3-yH10` |
| --- | --- | --- | --- |
| Outline (a, xc, b) | 12, 10, 14.53: xw −2 to 22, ±14.53 | 12, 10, 15.60: xw −2 to 22, ±15.60 | 13, 11, 14.38: xw −2 to 24, ±14.38 |
| Depth set D, floor p, q | 2.2, 2.0, 1.5 | 2.2, 2.0, 1.5 | 2.2, 2.0, 1.5 |
| Flow | lip 2.5 (never below 2.6 mm), lip_out 9, cap 55 % | same | same |
| Rim | quintic shoulder, rim_round 5, run on 1.5 mm past the outline | quintic shoulder, rim_round 5, ending on the outline | as `s3-yH7` |
| Upper edge | top_follow (0.05 mm under the outside, smoothed 0.6, to xw 4.4) | same | same |
| Corners | t1_fd 0.4, rays "normal" (u_smooth 6) | same | same |
| Tip | flow_smooth 20 within 60° of the jet | same | same |
| Sampling | grid 0.3, sig 2.5, roof_mode soft, even, m_l 48, m_b 30, m_f 8 | same | same |

**What they give:**

| | `s3-yH7` | `s3-yH9` | `s3-yH10` |
| --- | --- | --- | --- |
| Gaps to the thumb holes, L / R (measured) | 1.46 / 10.00 mm | 1.46 / 10.12 mm | 1.60 / 9.81 mm |
| Depth (deepest under the outside) | 1.32 mm | 1.45 mm | 1.56 mm |
| Hole at the bowl's floor | xw 0 to 17.79, y −8.11 to +8.24 | xw 0 to 17.79, y −7.94 to +8.06 | xw 0 to 16.96, y −8.21 to +8.35 |
| Hole's edge height: sides / upper edge / tip | 4.48 / 4.29 / 3.64 mm | 4.36 / 4.28 / 3.64 mm | 4.57 / 4.31 / 3.34 mm |
| Flow out: tip / sides / upper edge | 2.3 / 3.4–3.5 / 1.1 mm | 2.3 / 4.1–4.2 / 1.1 mm | 3.9 / 3.2–3.3 / 1.1 mm |
| Rim's roll (from the hole's edge, along the ray): tip / side | 2.6 → 5.7 / 3.7 → 7.8 mm | 2.6 → 4.2 / 4.4 → 7.5 mm | 4.2 → 8.5 / 3.5 → 7.3 mm |
| Crease: bowl p99 / band p99 (max) | 4.49° / 4.82° (8.5°) | 4.49° / 4.82° (10.5°) | 3.63° / 4.65° (9.0°) |
| Rim crease: far / side / upper corners | 1.6° / 1.7° / 4.4° | 3.5° / 3.0° / 4.2° | 2.0° / 1.6° / 2.5° |
| Cutter / plastic | 2903.7 mm³ / 68.927 cm³ | 2535.8 mm³ / 68.908 cm³ | 3255.7 mm³ / 68.889 cm³ |

Heights of the finished outside (z, mm, voicing frame; the rule's outer face is 4.0; `night_grids/b4_numbers.json`):

| Beyond the lip, middle line | 0.5 | 2 | 4 | 6 | 8 | 10 | 12 | 14 mm |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `s3-xB4` | 0.59 | 1.13 | 1.86 | 2.59 | 3.18 | 3.21 | 2.92 | 2.50 |
| `s3-yH7` | 0.59 | 1.13 | 1.86 | 2.59 | 3.30 | 3.60 | 3.35 | 2.74 |
| `s3-yH9` | 0.59 | 1.13 | 1.86 | 2.59 | 3.30 | 3.60 | 3.38 | 2.75 |
| `s3-yH10` | 0.59 | 1.13 | 1.86 | 2.59 | 3.18 | 3.21 | 2.92 | 2.50 |

| Across at the window's centre (both sides averaged) | 5 | 6 | 8 | 10 | 12 | 14 mm |
| --- | --- | --- | --- | --- | --- | --- |
| `s3-xB4` | 2.31 | 3.69 | 4.79 | 5.06 | 5.17 | 5.02 |
| `s3-yH7` | 2.31 | 3.70 | 4.56 | 4.81 | 5.00 | 5.02 |
| `s3-yH9` | 2.31 | 3.70 | 4.48 | 4.70 | 4.93 | 5.02 |
| `s3-yH10` | 2.31 | 3.70 | 4.65 | 4.90 | 5.06 | 5.02 |

0.5 mm above the window's upper edge: 4.11 mm on `s3-xB4` (the raised lip), 3.98 mm on all three.

**What each still shows:**
- all three: the wedge below the hole (the rule's ramp, kept exactly, with the V of the pointed tip); the neck's own coarse facets
  at its foot above the window (the add-on's neck mesh, as on `s3-xB4`); a faint shadow at the hole's upper corners in the glossy
  view from the tail, much less than on `s3-xB4`; the right thumb hole 10 mm from the dish (the left one sets the sides);
- `s3-yH7`: the bowl's outline reads only as shading: no rim at all; the far rim at xw 22 (slightly shorter than `s3-xB4`);
- `s3-yH9`: a soft rolled band at the rim, like the photo's shoulder and `s3-xB4`'s soft rim, but with no crease; the outline is
  wider (31.2 mm) for the same gap, because this dish ends nearer its outline;
- `s3-yH10`: as `s3-yH7` at the round proportion of `s3-xB4` (far rim xw 24), a little wider (28.8 mm).

## Checks that failed, and what was refused

- **`s3-yE5`** (local pad under the rim): **fails `topology`** (two shells, one self-intersection).
- **`s3-yG2`** (crest on the rim): **fails `topology`** (one self-intersection).
- Every other built body: no unexpected failure. All bodies fail `hole_limits[print]` and `hole_limits[nominal]` (thumb holes
  above the 12 mm pad limit), as every body of this series.
- Refused by the cutter, not built: `s3-yB3` (top 1 mm above the upper edge), `s3-yC3` and `s3-yC4` (far rim xw 20 and 19), the
  first `s3-yB9` (flow cap 80 % all round).
- Previewed only, not built: `s3-yB7`, `s3-yB11`, `s3-yB12`, `s3-yB13`, `s3-yB15`, `s3-yB16`; inert, not built: `s3-yF4`, `s3-yF5`.
- Marked departures: the round window (new voicing hash) and the walls rounded above 2.5 mm, on every trial; NAMED TEST of the
  4 mm rule `s3-yE6` (3.4 mm under; its dish also comes 0.40 mm from the left thumb hole). No thumb hole was moved. No voicing
  hash beyond the round window's.

**Built: 45 bodies** (`s3-yA1` to `s3-yH10`; `s3-yB3` was refused at the cutter during its build, so it has a record but no body); 43 pass, 2 fail `topology`. A side repair: `night_grids/metrics.json` had a stray closing brace from an
earlier session (so `night_views.py` had stopped before the close-up crops on every `s3-y` trial); it is repaired, and
`night_views.py` now reads it tolerantly and writes it through a temporary file.

## Decisions left to the owner

1. **How short along the jet** (sides fixed 1.5 mm from the left thumb hole): far rim at xw 24 (`s3-yH10`, the round look),
   22 (`s3-yH7`, slightly shorter) or 21 (`s3-yH3`, the shortest that builds). With the quintic rim none of them reads as an edge.
2. **The flow:** as `s3-xB4`'s (55 % of the room) or longer (`s3-yH4`, 65 %: 2.7 mm at the tip and 4.1 at the sides).
3. **A proud far rim** (`s3-yH5`: the photo's crescent and dark band; a ring in the matte view) or a level one.
4. **The rim's look** (new, from stage D): no rim line at all (`s3-yH7`, `s3-yH10`) or a soft rolled band at the rim
   (`s3-yH9`), both crease-free.
5. Carried over: whether the right thumb hole stays 10 mm off (moving it is an ergonomic change; `s3-xI5` failed
   `volume_capped_air`); whether to tell the kernel about the rounded walls before any print. No print is proposed.

**The owner's choice (2026-11-25):** `s3-yH7`, in the owner's words "s3-yH7 (xw 22)". This settles 1 (far rim at xw 22) and
4 (no rim line). Then, the same day, on 2: "Keep yH7's flow" (`s3-xB4`'s flow, capped at 55 % of the room; not `s3-yH4`).
On 3: "Keep it level" (not `s3-yH5`). So `s3-yH7` as built is the owner's shape. On 5, the same day: "keep it centered, you
can try moving the left thumb hole farther, prepare a plan for an extra round of testing and iteration, in this case full
testing to incorporate with the main and keeping to the standards and researched theory". The right thumb hole stays; the
next run moves the left one toward the bulb and brings the design into the add-on: `low_voicing_round_H7.md` (not run yet).

Sheets: `sheet_s3_round_b4_A_B.png`, `_C`, `_D`, `_E`, `_F`, `_G`, `_H` and `sheet_s3_round_b4_best.png` (`sheet_series3.py --b4`,
from `morning_sheets.json`). `round_b4_vs_photo.png` puts the photo above `s3-yA1`, `s3-yH7`, `s3-yH9` and `s3-yH10`: it contains
the third-party photo, so keep it out of git.
