# Prompt: shape the scoop around the window after the neck is decided

> Note, 2026-12-06: history. The neck this prompt waits for became the cone neck with a collar, and the scoop became the owner's oval bowl. The current state is in `docs/generated/project-review-2026-12-06.md`.

Written 2026-11-28, brought up to date after Phase 2 (`docs/12-thumb-pockets-and-partitions.md`), then revised the same day after both meshes were measured with one ruler and the cutter's own limits were read (section "What the review found"). The neck's station is decided: `port_u = 0.31`, both hands following in full, the preset `P4-bowl-sculpt-grip`. Paste everything below the line into a session started in the repository root. The log at the end of this file carries the state between rounds.

---

<context>
I'm building a 3D-printed 12-hole alto C ocarina with a Blender add-on in this repository. The body is the variant `P4-bowl-sculpt-grip` at **75 cm³**: `P4-bowl` with its neck reshaped and moved after a rough sculpt, the thumb pockets and partition walls, and the hand placement Phase 2 selected. Read `docs/11-rough-sculpt-integration.md`, then Phase 2 and Phase 4 of `docs/12-thumb-pockets-and-partitions.md`.

The start build:

```bash
blender -b --factory-startup --python tools/geometry_check.py -- body P4-bowl-sculpt-grip 75 --renders
```

Its report is `addon_checks/P4-bowl-sculpt-grip-75.md` (voicing hash `2e9692673a50`, no unexpected failure, 2 warnings) and its views are in `addon_renders/P4-bowl-sculpt-grip-75/`. One build and its checks take about 3 minutes.

`prompts/sculpt-offset-iterations.md` is history only. Its accepted row was superseded by Phase 2, and every capped-air number in that log was measured before the Phase 0 cap-box fix.

Two things about the tools, as of 2026-11-28:

- `.venv` has no `trimesh`, so `tools/exit_corner_plastic.py` stops at its import. Ask me before installing it (`.venv/bin/pip install trimesh`).
- The scoop's numbers are in two header lines of `addon_checks/<id>.md` ("Round bowl" and "The window's throat with the bowl"). They are not in the JSON.
</context>

<what_the_review_found>
Four facts that the earlier version of this prompt did not have. Each one changes what a build can do. The numbers marked *predicted* come from the cut's formula, not from a build.

**1. One ruler for both meshes.** The sculpt's scoop was measured from crest to crest. The start build's "measured 1.39 mm deep" is something else: the most the cut removes under the outside. Measured the same way as the sculpt (see `<ruler>`), the start build reads:

| Section | Crest to crest | Deepest under the crest chord, outside the hole |
|---|---:|---:|
| Across the jet at xw 10 (the bowl's center) | 29.4 mm (crests at y ±14.7) | 1.01 mm |
| Across the jet at xw 4.4 (the window's center) | 26.4 mm | 0.46 mm |
| Along the jet on the centerline | 19.2 mm (xw −0.6 to 18.6) | the window and the ramp |
| Along the jet beside the hole (y ±10) | no hollow | 0.00 mm: the face is convex there |

The same ruler on the sculpt gives 32.8 mm across and 21.9 mm along (doc 11 has 33.0 and 21.0), and 2.7 to 3.5 mm deep depending on the station (doc 11 has 3.03).

**2. The cutter refuses a small outline.** `bowl_cut.py` (line 297) raises "make the bowl larger" when any point of the hole's edge is less than about 1.34 mm inside the outline. The hole at the bowl's floor runs from xw 0.00 to 17.70 mm and y ±7.70 mm, and without depth at its tip the 20° ramp runs to xw 18.78. So the outline's near end must stay at xw −1.4 or lower (it is at −2.0), and its far end at about xw 20.2 or higher (it is at 22.0). The earlier first trial (`bowl_half_length_mm=7.9`, `bowl_centre_xw_mm=7.0`, an outline from −0.9 to 14.9) cannot be built.

**3. The length along the jet is set by the window, not by the scoop.** On the centerline the hollow runs from the top of the exit wall (xw −0.8) to the crest where the ramp ends (xw 18.6). Both belong to the voicing, which this prompt does not touch. The sculpt's 15.9 mm cannot be reached; about 19.5 mm is the floor.

**4. The depth setting is not the only limit.** The start build leaves 4.26 mm of plastic under the bowl against `bowl_under_mm = 4.0`, so the bowl is within 0.1 mm of its plastic floor at one point at least. Where, and how much room the rest has, the report does not say. Build B below measures it.

Also: the bowl is one ellipse, symmetric across the jet (`bowl_math.bowl_field`). It cannot be made smaller on one thumb's side only.
</what_the_review_found>

<round_1_result>
Round 1 was run on 2026-11-28: five builds, every one with no unexpected failure and the window unchanged. The rows are in the log. What it settled, and what it corrected above:

- **G1 is met by the outline.** Half width 12.3 gives 25.4 mm. The crests stand 0.4 mm outside the outline, and 0.8 mm outside it once the bowl is deep, so the deep builds read 26.2 mm, 0.2 mm over the band. Half width 11.7 is *predicted* to bring them to 25.0.
- **The ceiling of G2 at 4.0 mm of plastic is 1.67 mm** (build C; 4.06 mm left under the bowl, so it stands on its floor). That is short of Tier 0's 1.95 mm. More depth needs a tier.
- **Depth costs the roof over the exit corners, and `bowl_roof_mm` does not give it back.** The thinnest plate there, at xw 2.5 and y ±4.0, went 1.52 mm (start) → 1.54 (A) → 1.38 (B) → 1.23 (C and D). Build D again with `bowl_roof_mm=1.95` left it at 1.23: that floor ends at xw 2.0. The check's own numbers stay far inside their limits (`windway_roof` 1.50 against 1.32, `windway_roof_in_window` 1.97 against 0.40), so this fails only the rule "no thinner than the start build's". **A, at 0.97 mm deep, is the deepest build that keeps that rule.**
- **Finding 3 holds only for a shallow bowl.** A deeper bowl cuts the ramp short (the hole's tip moves from xw 17.7 to 16.3) and the far crest goes to the outline's far end. G3 is 22.1 mm with the far end at 22.0 (C) and 20.9 mm with it at 20.4 (D). D's far end is the nearest the cutter allows, so about 20.7 mm is the floor of G3 at this depth.
- **D reads as a scoop.** In `bottom.png` it is a round bowl with a clear rim around the window, where the start build is a faint dish. It is still rounder than the sculpt's oval: 26.2 across by 20.9 along, against the sculpt's shares of 25.0 by 15.9.
- **Predictions against builds:** A's width 24.9 predicted, 25.4 built; A's depth 0.7 predicted, 0.97 built; B's depth 1.0 to 1.3 predicted, 1.25 built; D's length 19 to 20.5 predicted, 20.9 built; the roof contingency predicted to hold the roof, and it did not.

Best candidate so far, short of the roof rule: `P4-bowl-sculpt-grip-75-scoop-w123-d34-p3-l112`, hash `87ab59693085`.

**Decided 2026-11-28:** the least plate over the exit corners is 1.2 mm. G2's tier is Tier 1 for now: `bowl_under_mm = 3.5` may be tried (builds G and H). **Still open:** Tier 2; and whether a round 26 by 21 mm bowl is acceptable where the sculpt's is an oval.
</round_1_result>

<owner_direction_2026_11_28>
After builds A to H, shown side by side, I gave two corrections. They overrule G1's target and add a goal.

1. **The scoop must be wide toward the sides,** as on the blue ceramic ocarina (`Analizes_ocarinas/Low_voicing/reference_photos/round_bowl_targets/`, on the low-voicing branch) and on the sculpt's STL: an oval dish that runs out toward both thumb holes. A round 25 by 21 mm bowl is not it.
2. **The sections across the window had lost their smoothness.**

What that changed:

- **Width is read against the thumb spacing, not the body's section.** The thumbs were left at hand size, so the two bodies' thumb spacings differ by 0.932 where their sections differ by 0.756. The sculpt's scoop is 0.623 of its thumb spacing wide and 0.416 long: **30.6 mm by 20.4 mm** here. The start build's 29.4 mm was nearly right, and narrowing it to 25 mm was the wrong way. This also makes the length reachable.
- **G7, smoothness:** a bank of at most 5°. The bank was 0° on the start build and 7 to 16° on C to H. It came with `bowl_floor_exponent=3`: the floor went flat beside the window and a steep rim stood behind it. Keep the exponent at 2.
- **Half width 15.0 is the most this body allows.** At 15.5 (K) `bowl_local_plastic` fails on a 0.12 mm plate beside L_thumb. The bowl is symmetric, so the nearer thumb sets the limit for both sides.
- **The dish is about half as deep as the sculpt's and the plastic sets that.** On the paraboloid floor, `bowl_depth_mm` 4.8 is refused by the cutter, and 3.5 mm of plastic (N) buys 0.05 mm.
- `bowl_flow_floor_mm=3.0` does not change the smoothness; it gives 0.11 mm of exit-corner roof (J against L).

**Candidates now:** **M** (`bowl_half_width_mm=15.0 bowl_depth_mm=2.8 bowl_half_length_mm=11.2 bowl_centre_xw_mm=9.2`), the smoothest, with the start build's own round-over; and **J** (the same with `bowl_depth_mm=3.4 bowl_flow_floor_mm=3.0`), 0.05 to 0.15 mm deeper with a bank of 4°. Builds A to H are superseded.
</owner_direction_2026_11_28>

<side_flare_2026_11_29>
I then said the start build, A, B, J, M and N look smooth, and asked for a stronger side flare of the window, as on the analysed STLs (`Analizes_ocarinas/Window_cutout/Window_cutout.md`: the NBN's sides flare at about 35°, the Eclipse's open into a dish at about 45°). The key is `cone_widen_mm`, how far the window's cut opens on each side at the outer face. It is 3 mm on this preset; doc Window_cutout tried 3, 4 and 6 (P3, P1, P2). It is in the voicing hash. Built on M:

- **The flare does what was asked.** The break at the window's edge falls from 25° (M) to 13° at 4 mm, 10° at 5 and 8° at 6, with no bank, and the dish by the window deepens toward the sculpt's (2.26 at 6 mm from the axis): 1.13 (M), 1.50, 1.87, 2.14.
- **It is paid for at the exit corners.** The wider cut stands on the windway's roof beside the exit: 1.35 mm (M), 1.34 at 4 mm, 1.15 at 4.5, 1.03 at 5, 0.77 at 6. Against my 1.2 mm limit, **4 mm passes and costs nothing; 4.5 mm is 0.05 mm under.** `bowl_flow_floor_mm` does not give it back.
- **It moves the window's throat.** t_eff to the rim goes 2.413 (M) → 2.346 → 2.313 → 2.282 → 2.222; the start build has 2.360. 4 mm is the nearest to the start build.

**Candidate now: P**, M with `cone_widen_mm=4`. A stronger flare needs either a lower limit over the exit corners (5 mm needs 1.0, 6 mm needs 0.75), or a cut that flares at the sides but not over the exit corners, which is new code in `voicing_geo`.
</side_flare_2026_11_29>

<cutter_change_2026_11_29>
I liked R and S and chose the cutter change. It is one option of the "ellipse" window cut, `cone_widen_exit_mm` (`voicing_geo.build`, mirrored in `bowl_cut._fine_rings`; a prototype setting, **not in the voicing hash** *(2026-12-09: in the record and the hash since, as `cut_widen_exit_mm`)*, named in the report): the sideways opening on the windway half of the window. The opening changes from `cone_widen_mm` at the widest points to this value over 50° of the outline (`ELLIPSE_START_BLEND_DEG`). The labium half and the widest points are untouched. Without the key the cut is the old one.

- **The dish seen in the section across the window is cut by the windway half**, the same part that stands on the exit corners (each outline point slides along the jet as it rises). So the two cannot be fully separated: a small exit value gives the roof back and loses the smooth edge (6 / 3: roof 1.39, break 21°, dish 1.68).
- **6 mm with 4.5 mm on the windway half is the balance (build T):** roof 1.21 mm (limit 1.2), break 9°, dish 1.97 / 1.27 / 0.82, against S's 0.77 mm, 8° and 2.14 / 1.54 / 1.09. 6 / 4 gives the same roof (1.21) with less dish, so 4.5 is kept.
- 7 and 8 mm at the sides are refused by the bowl cutter: the flare's hole reaches the bowl's outline at half width 15.0.
- `shelf_land_mm` (start the flare higher over the roof) does not do it: with 1.6 the flare's hole reaches the bowl's outline. `bowl_cut` used to assume the default land and now reads the level the window cut used.
- T has the hash of S (`665d10d5b2c0`) because the key is not hashed; the id and the report line tell them apart. t_eff to the rim 2.237 (start 2.360).

**Candidate now: T**, M with `cone_widen_mm=6 cone_widen_exit_mm=4.5`. Its margin over the exit corners is 0.01 mm. P stays the fallback.
</cutter_change_2026_11_29>

<thicker_thumb_face_2026_11_29>
I then asked to move the neck, the voicing and the windway a little toward the front (the face side) and to make up for it with thickness, so that the smoothing has room and the voicing's walls are not altered. The chamber and the voicing sit where they are; the same thing relative to the outside is a thicker thumb face, `wall_back_more_mm` (2.0 on this preset: 6 mm on the thumb face). The voicing then lies deeper under the outside and the bowl can be deeper before its plastic floors stop it. (This reading of "toward the front" is mine; turning the port toward the deck, `port_angle_deg`, would put the window where the wall is thinner.)

- **A thicker face needs the bowl's far end back at xw 22** (`bowl_half_length_mm=12.0 bowl_centre_xw_mm=10.0`, the start build's): the 20° ramp runs longer through the thicker wall and its end must stay inside the bowl.
- **The strong flare and the thicker face do not go together.** Above the rule's outer face the flare runs on nearly flat, so with 6 mm at the sides its hole reaches the bowl's outline (refused at 3 and 4 mm more wall). The thicker face gets its dish from the bowl instead, with a mild flare.
- **Fixed on the way (`bowl_cut._bowl`):** the cutter's top was set from its rim; on a domed face thicker than 6 mm the outside over the window stands higher, and a flake of skin was left floating over the labium (two shells, every voicing check failed). The top now also clears the outside inside the bowl's outline. T rebuilt with the fix reads the same in every number.
- **6.5 mm (`wall_back_more_mm=2.5`) passes; 7 mm does not.** At 7 mm with the bowl 3.0 or 3.6 deep `voicing_keepouts` fails (plastic up to 59° steep seen from the window's rim, 45° allowed). At 7.5 mm the cutter intersects itself.
- **Build U, `scoop-w150-p2-wb25-l120-d31-cw4`** (`wall_back_more_mm=2.5 bowl_half_width_mm=15.0 bowl_half_length_mm=12.0 bowl_centre_xw_mm=10.0 bowl_depth_mm=3.1 bowl_floor_exponent=2 cone_widen_mm=4`): no unexpected failure; width 30.6, length 20.1, dish 2.02 / 1.38 / 0.91, break 12° / bank 0, cut 1.60 deep, 4.46 mm of plastic under the bowl, 2.33 over the windway's roof, exit corners 1.27 / 0.18, t_eff to the rim 2.386 (V0 88.15; start 88.40), hash `0c35e2654f6d`. Shell 132.38 cm³ (T: 129.53). It does not need `cone_widen_exit_mm`.
- Its neighbours, all passing: bowl 3.1 with flare 3 (`…-d31`): dish 1.50 / 1.01 / 0.76, exit 1.57; bowl 2.5 with flare 4 (`…-d25-cw4`): same dish as U, exit 1.06 (under the limit); bowl 3.1 with flare 5 and 4 on the windway side (`…-d31-cw5-ce4`): dish 2.21 / 1.51 / 1.00, break 10°, exit 1.07 (under the limit).

**Candidate now: U.** Against T it has the same dish, 0.06 mm more over the exit corners, 0.26 mm more plastic under the bowl, a break of 12° instead of 9°, and about a sixth of the pitch shift. T and P stay as fallbacks.
</thicker_thumb_face_2026_11_29>

<deep_builds_2026_11_29>
I confirmed that the thicker thumb face is what I meant. **Builds on it are labelled Deep**: U is **Deep U**. I asked whether this approach lets more be taken at the sides, as R (5 mm) and S (6 mm) did. All on Deep U's bowl (`wall_back_more_mm=2.5`, half width 15.0, xw −2 to 22, exponent 2):

- **5 mm at the sides works, with 3.5 mm on the windway side: Deep V**, `scoop-w150-p2-wb25-l120-d31-cw5-ce35` (Deep U's overrides with `cone_widen_mm=5 cone_widen_exit_mm=3.5`). No unexpected failure; width 30.9, length 20.1, dish 2.09 / 1.34 / 0.87, break 9° / bank 0, cut 1.40 deep, 4.46 under, 2.33 over the windway's roof, exit corners 1.27 / 0.18, t_eff to the rim 2.337 (V0 88.61; start 88.40), hash `0e218b4e4493`.
- **6 mm is refused at every bowl depth tried** (2.8, 3.1, 3.5, with 4 or 4.5 on the windway side): the flare's hole reaches the bowl's outline at the widest point, and the outline cannot be wider than 15.0 (L_thumb).
- **Only bowl depth 3.1 takes a 5 mm flare.** At 3.3 and 3.5 the cutter intersects itself; a shallower bowl (2.5 with flare 4) loses the exit corners (1.06).
- Other passing neighbours at depth 3.1: 5 / 3 (dish 1.95 / 1.18 / 0.82, break 14°, exit 1.25). Under the 1.2 limit: 5 / 4 (1.07), 4.5 uniform (1.03), 4.5 / 4 (1.05).
- **The exit-corner reading jumps between neighbours** (4 uniform 1.27, 4.5 / 4 1.05, 5 / 3.5 1.27): the thinnest point moves between two spots, so treat a margin under 0.1 mm as soft.
- **The neck is unchanged** on the Deep builds: the same neck settings, and `tools/neck_view_metrics.py` reads station 0.30, offset +1 %, mouth out 1.56 (start 1.58, the section is 0.5 mm larger), lean +1.7°, width 0.37 / 0.44 / 0.52, depth 0.26 / 0.30 / 0.36 on Deep U against 0.37 / 0.44 / 0.53 and 0.26 / 0.30 / 0.36 on the start build.

**Candidate now: Deep V.** Deep U is the fallback without the windway-side option.
</deep_builds_2026_11_29>

<deep_shorter_span_2026_11_29>
I asked for Deep U with a shorter span downward (toward the ramp's tip) at the same width, for a more oval feel. **The bowl's settings cannot give it: the labium ramp fixes that span.**

- The 20° ramp climbs from the edge (z 0.4 at xw 8.89) to the bowl, and the bowl is held at `bowl_under_mm` 4.0 over the chamber (4.46 measured), so the ramp's tip sits at xw 19.8 whatever the bowl's length, depth or floor exponent. The bowl's outline must end about 0.8 mm past it.
- Refused ("the hole's edge comes within … of the bowl's outline", worst at xw 19.8): outline ends at xw 20 (half length 11.0, centre 9.0; floor exponent 2, 3 and 4), 19 (10.5 / 8.5, exponent 4), 18 (10.0 / 8.0) and 16 (9.0 / 7.0).
- Built: outline end at xw 21, `scoop-w150-p2-wb25-l115-d31-cw4` (Deep U with `bowl_half_length_mm=11.5 bowl_centre_xw_mm=9.5`). No unexpected failure; width 30.6, length 20.1 (unchanged, −0.6 / +19.5), dish 2.01 / 1.36 / 0.92, break 12°, exit corners 1.26 / 0.18, t_eff to the rim 2.431 (V0 87.72), hash `98867fea2807`. On the glossy views it is not told apart from Deep U (`addon_renders/glossy_deepU_top_shorter_bottom.png`).
- What would shorten it: a lower `bowl_under_mm` (about 1.4 mm of span for each 0.5 mm of plastic; my tier decision), a thinner thumb face (the start build's tip is at xw 18.6, 0.9 mm shorter), or a steeper ramp (changes the voicing; not allowed).

Deep U against the start build: outside plastic seen from the window's rim 33° steep against 9° (limit 45°; 7 mm of thumb face gives 59°), exit-corner roof 1.27 against 1.52 mm, body plastic 64.87 against 62.33 cm³, section 40.2 against 39.7 mm, ramp tip at xw 19.5 against 18.6.
</deep_shorter_span_2026_11_29>

<goal>
Reshape the shallow scoop on the thumb face around the window so it reads like the sculpt's, without thinning the plastic around the windway and without touching the window itself.

Targets are the sculpt's scoop (21.0 mm along the jet, 33.0 across, 3.03 deep on its mesh) as shares of the body's section at the neck (52.2 mm on the sculpt, 39.45 mm on this body). "Now" is the start build on the crest ruler.

| # | Goal | Sculpt share | Target | Now | Reachable with `bowl_*` | Accept |
|---|---|---:|---:|---:|---|---|
| G1 | Width across the jet at xw 10, crest to crest. **Target revised 2026-11-28 to 30.6 mm** (accept 29.6 to 31.6), see my direction below Round 1's result | 0.63 | 25.0 mm | 29.4 mm | yes | 24.0 to 26.0 mm |
| G2 | Depth under the crest chord at xw 10, outside the hole. **Superseded 2026-11-28 by the Dish reading** (see Round 2 and the log): 1.98 / 1.65 / 1.28 mm at \|y\| 6 / 7 / 8 through the window's center | 0.058 | 2.25 mm | 1.01 mm | partly: see tiers | the tier I pick, ± 0.2 mm |
| G3 | Length along the centerline, crest to crest | 0.40 | 15.9 mm | 19.2 mm | no (finding 3) | no longer than 21.0 mm |
| G4 | Neck-side rim to the window's center | 0.13 | 5.3 mm | 5.0 mm | met as built | unchanged ± 0.5 mm |
| G5 | Plastic and voicing guards (`<rules>`) | – | – | all pass | – | all pass |
| G6 | The window's throat: t_eff to the bowl's rim, and the kernel's V0 for it | – | – | 2.360 mm, 88.40 cm³ | – | recorded for every build; decides nothing alone |

G2's tiers, because depth past the ceiling of the present plastic costs plastic under the bowl:

- **Tier 0:** no thinner than now. Build C measures the ceiling at `bowl_under_mm = 4.0`. If that ceiling is 1.95 mm or more, G2 is met and Round 2 is not needed.
- **Tier 1:** `bowl_under_mm = 3.5`. *Predicted* about 0.5 mm over the ceiling.
- **Tier 2:** `bowl_under_mm = 3.0`, the finger deck's wall. *Predicted* about 1.0 mm over the ceiling.

I pick the tier after Round 1. Do not lower `bowl_under_mm` before I do.

**Normalisation.** This prompt uses the section shares, because the volume scale was dropped for the neck. Doc 11's table "Measured differences" reads the same mesh times 1.089: 22.9 mm along, 35.9 across, 3.3 deep. That reading asks for a scoop 6.5 mm **wider** than the built one, toward both thumbs at once. If you think doc 11's reading is the right one, say so at step 0 and stop; do not average them.

Whether the scoop's millimetres then follow the body from one volume to the next is a separate decision (Phase 4 step 1 of doc 12). It is not this round's: this round sizes the scoop on the 75 cm³ body only.
</goal>

<ruler>
Every G1 to G4 number comes from one measurement, on the STL read back from disk (plain Python, numpy only, a second or so):

```bash
.venv/bin/python tools/scoop_ruler.py addon_out/<id>/<id>.stl
```

Run it on the start build first; it must give the four rows of finding 1. What it does:

- Frame: `tools.exit_corner_plastic.frame_of(preset)`, with `xw = (P − o)·x + window_length_mm`, y across the jet, z out of the window's inner plane. Check: on the start build's centerline the ramp is at z 0.80 at xw 10.
- Profile: the highest point of the mesh along a section plane, 0.1 mm apart.
- Crests: the highest point on each side of the hole, within |y| ≤ 22 mm across the jet, and within xw −6 to 24 along it. The land over the exit is flat, so on the centerline its crest is the point nearest the hole within 0.05 mm of the land's top.
- Width or length: the distance between the two crests.
- Depth: the largest gap under the straight line through the crests, normal to it, outside the hole (|y| ≥ 7.9 mm across the jet).
- Stations are fixed for every build so the rows compare: across at xw 10.0 and xw 4.4, along at y 0 and y ±10.
- It does not read the sculpt, which has no voicing frame; the sculpt's numbers in finding 1 were taken once, in the frame of `addon_renders/rough-sculpt-reference/geometry-reference.toml`.
</ruler>

<what_moves_what>
Every `bowl_*` key is in the voicing hash. Each scoop that differs is a new voicing with no η_w, the same standing as the start build.

| Key | Default | What it does | Limit |
|---|---:|---|---|
| `bowl_half_width_mm` | 14.53 | half the outline across the jet; the crests stand about 0.2 mm outside it | 9.1 or more *(predicted)*, by finding 2 |
| `bowl_half_length_mm`, `bowl_centre_xw_mm` | 12.0, 10.0 | the outline's ends along the jet: center ∓ half length | near end −1.4 or lower, far end 20.2 or higher |
| `bowl_depth_mm` (D) | 2.2 | depth at the outline's center, which lies inside the hole | – |
| `bowl_floor_exponent` (p) | 2.0 | 2 a paraboloid, larger a flatter floor | – |
| `bowl_rim_exponent` (q) | 1.5 | 1 a clear rim, larger a softer one | – |
| `bowl_under_mm` | 4.0 | least plastic over the chamber and the pocket | mine to change (G2) |
| `bowl_roof_mm` | 1.6 | least plastic over the windway's roof; 2.08 mm is left now | may only go up |

The depth the formula asks for at a point is D · (1 − ρ^p)^q, with ρ = 1 on the outline. At the hole's side edge (xw 10, y 7.7), *predicted*:

| Half width | D | p | Formula depth there |
|---:|---:|---:|---:|
| 14.53 (start) | 2.2 | 2 | 1.34 mm |
| 12.3 | 2.2 | 2 | 1.04 mm |
| 12.3 | 3.4 | 2 | 1.61 mm |
| 12.3 | 3.4 | 3 | 2.23 mm |
| 12.3 | 3.8 | 3 | 2.49 mm |

The bowl is cut to this depth or to its plastic floors, whichever is shallower. Narrowing the bowl alone therefore makes it shallower at the hole.

The defaults are the kernel's (`voicing.BOWL_BUILD`); no preset carries them. They are not in `presets.PROPORTIONAL_KEYS`, so an override is used **verbatim at any volume**.

The window, the windway exit and the labium do not change. The sculpt's small round opening is not adopted.
</what_moves_what>

<iterations>
One change per build. The suffix names every override, so a file name says what is in it. Add one row to the log after each build. If a *predicted* number misses by more than 0.3 mm, stop and tell me before spending another build.

**Step 0. Look first, no build.** Lay `addon_renders/P4-bowl-sculpt-grip-75/bottom.png` beside `addon_renders/rough-sculpt-reference/sculpt-thumb-face-grid.png`. Run the ruler on the start build and confirm the log's first row. Tell me whether the start build's scoop already reads like the sculpt's; if it does, stop here. Say in the same breath which normalisation you are working to.

**Round 1: the outline, and the ceiling of the present plastic.** `bowl_under_mm` stays 4.0. At most five builds.

| Build | Suffix | Overrides added to the build before | Predicted | It answers | If it misses |
|---|---|---|---|---|---|
| A | `scoop-w123` | `bowl_half_width_mm=12.3` | G1 24.9 mm; G2 falls to about 0.7 mm | Does the width meet G1? | under 24.0: rebuild at 12.8; over 26.0: at 11.8 |
| B | `scoop-w123-d34` | `bowl_depth_mm=3.4` | G2 between 1.0 mm (on its floor already) and 1.3 mm | How much room is there over the plastic floor? | – |
| C | `scoop-w123-d34-p3` | `bowl_floor_exponent=3` | the formula asks for 2.23 mm, more than 4.0 mm of plastic is likely to allow | **The ceiling of G2 at 4.0 mm of plastic** | if "plastic under it" still reads over 4.3 mm, the formula is the limit: one more build at `bowl_depth_mm=3.8` |
| D | `scoop-w123-d34-p3-l112` | `bowl_half_length_mm=11.2 bowl_centre_xw_mm=9.2` (far end 22.0 → 20.4, near end stays −2.0) | G3 19 to 20.5 mm | Does a shorter far end stop the scoop running down the far flank? | refused by the cutter: 11.4 and 9.4 |

Keep D's outline only if G3 does not grow and the far rim reads cleaner in `bottom.png` and `section_windway.png`; otherwise go on from C.

If B or C thins the windway's roof (the report's "over the windway's roof" under 2.08 mm, or the exit-corner roof under 1.52 mm), rebuild it once with `bowl_roof_mm=1.95` added. (Done in Round 1: it does not reach the exit corners. Do not repeat it.)

If C's across section reads as a flat pan with a hard break at the hole, build C again with `bowl_floor_exponent=2` and `bowl_depth_mm=4.8` (the same 2.27 mm at the hole's edge, on a paraboloid) and show me both.

**Stop after Round 1** and report. I pick G2's tier.

**Round 2: depth, once I have named the plastic and the least plate over the exit corners.** Start from D's overrides (`scoop-w123-d34-p3-l112`). One change per build. At most five builds.

| Build | Suffix | Override changed from the build before | Predicted |
|---|---|---|---|
| E | `scoop-w117-d34-p3-l112` | `bowl_half_width_mm=11.7` | G1 25.0 mm; G2 about 1.5 mm |
| F | `…-ff30` | `bowl_flow_floor_mm=3.0` | untested: whether a round-over that starts higher on the window's wall gives the exit corners their plate back. The window's walls are then kept to about 2.9 mm, not 2.52; that is more of the rule's wall, not less |
| G | `…-u35` | `bowl_under_mm=3.5` | G2 about 1.9 mm, where the formula (2.23 mm at the hole's edge) becomes the limit |
| H | `…-u35-d38` | `bowl_depth_mm=3.8` | G2 about 2.1 mm |
| I | `…-u30-d38` | `bowl_under_mm=3.0` | only for Tier 2: G2 about 2.3 mm |

**E and F were built on 2026-11-28.** E: G1 24.8 mm as predicted, G2 1.58 mm, exit-corner roof 1.20 mm, on the limit. F: the higher round-over gives 0.18 mm of that roof back (1.38 mm) for 0.05 mm of depth (G2 1.53 mm), keeps the window's walls to 2.92 mm, and brings t_eff to the rim to 2.400 mm, nearer the rule's own cut (2.391) than the start build's 2.360. **F is the candidate to go on from**: G1, G3, G4 and every guard met, G2 at 1.53 of 2.25 mm. Builds G to I add `bowl_flow_floor_mm=3.0` and wait for my tier.

**G and H were built on 2026-11-28, and they showed that G2 was measured at the wrong place.** With 3.5 mm under the bowl the cut removes 0.44 mm more (1.93 → 2.37 mm), yet G2 at xw 10 moved by 0.06 mm. Two reasons. At xw 10 the opening is the ramp's funnel, so "outside the hole" has no edge to stand on, and the fixed |y| ≥ 7.9 mm looks at a ring the formula limits, not the floor. And the sculpt's 3.03 mm was read at the edge of its opening, on the section through the opening's center, where this body has its window. Read there, at the same shares of the section, the sculpt's dish is 1.98 / 1.65 / 1.28 mm deep at |y| 6 / 7 / 8 mm. The log's **Dish** column is that reading, and it replaces G2:

- the start build has about 40 to 55 % of the sculpt's dish; F has 70 to 75 %, G 75 to 80 %, H 80 to 85 %;
- beyond the labium (xw 10) every deep build is already **deeper** than the sculpt at the matching station (about 1.2 mm on the sculpt at |y| 6 to 8, against 1.5 to 2.3 mm here), because of the ramp;
- 3.5 mm of plastic bought 0.05 to 0.08 mm of dish over F, 0.10 mm of exit-corner roof (1.38 → 1.48 mm) and a t_eff equal to the rule's own cut (2.391 mm). H's larger D adds another 0.06 to 0.13 mm of dish and takes G3 to 21.3 mm, 0.3 mm over its limit.

Do not build I (`bowl_under_mm=3.0`) for depth: the dish at these stations is limited by the formula, not by the plastic. What is left of the difference is the dish's fullness between 7 and 10 mm from the axis, which is the outline's and the rim's shape (Round 3), not depth. Expect every step from G on to thin the exit corners further; if one goes under my number, stop there and report the build before it.

**Round 3: the look, only if a section still looks wrong.** One build each for `bowl_rim_exponent` 1.2 and 2.0 on the kept candidate.

**Last: the same overrides at 70 cm³,** ruler and checks, reported only. It decides nothing here; it is the evidence for Phase 4 step 1.
</iterations>

<rules>
- Each build is an override of the preset, not an edit of it:

  ```bash
  blender -b --factory-startup --python tools/geometry_check_variant.py -- P4-bowl-sculpt-grip 75 scoop-w123 bowl_half_width_mm=12.3 --renders
  ```

  The third argument is the body id's suffix, so the start build's files stay as they are. It writes the same report, JSON, STL and renders as the start build.
- An override's **name** is checked now (`presets.check_override_keys`): an unknown key stops the build. Its **value** is not. Check every candidate's hash against the build before it; an unchanged hash means the override did not land. Two builds with the same scoop must have the same hash.
- The window must read back unchanged: **8.89 × 8.48 mm** at 75 cm³, exit 1.20 mm high, labium 20°, the window's walls kept exactly to 2.52 mm. `voicing_dimensions` and the "Round bowl" line report them.
- `bowl_local_plastic` must pass with zero wide thin-plate probes.
- The plate at the windway's exit corners: **at least 1.2 mm over the roof** (my decision of 2026-11-28 after Round 1; the start build has 1.52 mm) and no thinner than the start build's **0.18 mm under the floor** (`tools/exit_corner_plastic.py addon_out/<id>/<id>.stl`, the two "thinnest" columns). Compare the numbers, not only the status.
- "Plastic under it" in the "Round bowl" line must be no less than `bowl_under_mm`.
- `windway_floor_lip`, `voicing_keepouts`, `pocket_blend`, `hole_seal_surface` and `hole_to_voicing` must pass. Both thumbs gain room when the bowl narrows; if one of these fails anyway, stop and tell me rather than moving a thumb.
- A candidate is acceptable only with no unexpected failed check.
- Extend `bowl_math.py` or `bowl_cut.py` only after showing me the section that proves the keys cannot do it. Two wishes already need code and are out of this prompt: a scoop that is smaller on one side, and a far rim nearer than the ramp's end.
- Do not edit `variants.toml` or the presets, and do not touch `addon_out/baseline-print-P4-bowl-80/`.
- At most eight builds per round. Then stop and report.
</rules>

<report>
End each round with:

1. The log table, updated in this file.
2. The best candidate's command in full, its voicing hash and its check summary.
3. G1 to G6 for the best candidate against their targets, each marked met, short, or not reachable.
4. `bottom.png`, `section_windway.png`, `section_window_across.png` and `section_window_plan.png` of the best candidate from `addon_renders/<id>/`, beside the start build's.
5. The plastic numbers at the exit corners, start build against candidate.
6. Every *predicted* number against what was measured.
7. The decision you need from me. After Round 1 that is G2's tier.
</report>

## Log

Ruler columns are from `tools/scoop_ruler.py`; the rest are read from the report's two bowl lines and from `tools/exit_corner_plastic.py`. All lengths in mm.

- **Width** and **Length**: crest to crest, across the jet at xw 10 and along the center line. Targets since 2026-11-28: 30.6 and 20.4 (the sculpt's shares of the thumb spacing).
- **Dish**: the gap under the crest chord at |y| 6 / 7 / 8 on the section through the window's center. The sculpt reads 2.26 / 2.06 / 1.82 with its stations scaled by the thumb spacing and its depth by the body's section.
- **Break / bank** (degrees, on the section across the window's widest point): the largest change of slope over 0.6 mm at the window's edge, and how much the slope climbs again on the way out to the crest. A plain dish has a bank of 0.

| Build | Half width | Half length / center | D / p | Round-over from | `bowl_under_mm` | Width | Length | Dish at 6 / 7 / 8 | Break / bank | Depth the cut removes | Plastic under / over the roof | Exit corners, roof / floor | t_eff to the rim / V0 | Voicing hash |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| start build (`P4-bowl-sculpt-grip-75`) | 14.53 | 12.0 / 10.0 | 2.2 / 2 | 2.6 | 4.0 | 29.4 | 19.2 | 1.06 / 0.64 / 0.44 | 18 / 0 | 1.39 | 4.26 / 2.08 | 1.52 / 0.18 | 2.360 / 88.40 | `2e9692673a50` |
| A `scoop-w123` | 12.3 | 12.0 / 10.0 | 2.2 / 2 | 2.6 | 4.0 | 25.4 | 19.2 | 1.17 / 0.59 / 0.33 | 15 / 0 | 1.11 | 4.26 / 2.13 | 1.54 / 0.18 | 2.386 / 88.14 | `70cb3a9f6548` |
| B `scoop-w123-d34` | 12.3 | 12.0 / 10.0 | 3.4 / 2 | 2.6 | 4.0 | 25.8 | 20.7 | 1.23 / 0.82 / 0.56 | 20 / 0 | 1.91 | 4.18 / 2.13 | 1.38 / 0.18 | 2.331 / 88.67 | `ca9267f082da` |
| C `scoop-w123-d34-p3` | 12.3 | 12.0 / 10.0 | 3.4 / 3 | 2.6 | 4.0 | 26.2 | 22.1 | 1.44 / 1.19 / 0.93 | 30 / 7 | 2.00 | 4.06 / 2.13 | 1.23 / 0.18 | 2.267 / 89.30 | `8ef2874eb29b` |
| D `scoop-w123-d34-p3-l112` | 12.3 | 11.2 / 9.2 | 3.4 / 3 | 2.6 | 4.0 | 26.2 | 20.9 | 1.46 / 1.26 / 1.03 | 33 / 10 | 1.93 | 4.04 / 2.11 | 1.23 / 0.18 | 2.376 / 88.24 | `87ab59693085` |
| D + `bowl_roof_mm=1.95` (`…-l112-r195`) | 12.3 | 11.2 / 9.2 | 3.4 / 3 | 2.6 | 4.0 | 26.2 | 20.7 | not read | not read | 1.93 | 4.04 / 2.19 | 1.23 / 0.18 | 2.378 / 88.22 | `cd78345bda7c` |
| E `scoop-w117-d34-p3-l112` | 11.7 | 11.2 / 9.2 | 3.4 / 3 | 2.6 | 4.0 | 24.8 | 20.9 | 1.46 / 1.21 / 0.92 | 30 / 9 | 1.93 | 4.05 / 2.13 | 1.20 / 0.18 | 2.389 / 88.11 | `5709b1851f5b` |
| F `scoop-w117-d34-p3-l112-ff30` | 11.7 | 11.2 / 9.2 | 3.4 / 3 | 3.0 | 4.0 | 24.8 | 20.9 | 1.44 / 1.20 / 0.91 | 31 / 9 | 1.93 | 4.05 / 2.13 | 1.38 / 0.18 | 2.400 / 88.01 | `a8a523625d40` |
| G `scoop-w117-d34-p3-l112-ff30-u35` | 11.7 | 11.2 / 9.2 | 3.4 / 3 | 3.0 | 3.5 | 25.0 | 21.0 | 1.52 / 1.28 / 0.96 | 34 / 10 | 2.37 | 3.58 / 2.13 | 1.48 / 0.18 | 2.391 / 88.09 | `87a09563316e` |
| H `scoop-w117-d38-p3-l112-ff30-u35` | 11.7 | 11.2 / 9.2 | 3.8 / 3 | 3.0 | 3.5 | 25.0 | 21.3 | 1.58 / 1.40 / 1.09 | 37 / 16 | 2.44 | 3.55 / 2.11 | 1.50 / 0.18 | 2.374 / 88.26 | `9e6bf7078e7e` |
| **J** `scoop-w150-d34-p2-l112-ff30` | 15.0 | 11.2 / 9.2 | 3.4 / 2 | 3.0 | 4.0 | 30.6 | 19.9 | 1.18 / 0.95 / 0.83 | 28 / 4 | 1.88 | 4.07 / 2.06 | 1.38 / 0.18 | 2.400 / 88.01 | `617c2171c735` |
| K `scoop-w155-d34-p2-l112-ff30` (**fails `bowl_local_plastic`**: a 0.12 mm plate beside L_thumb) | 15.5 | 11.2 / 9.2 | 3.4 / 2 | 3.0 | 4.0 | 31.4 | 19.9 | 1.15 / 0.94 / 0.84 | 29 / 5 | 1.89 | 4.06 / 2.03 | 1.38 / 0.18 | 2.393 / 88.07 | `7b4697bc0829` |
| L `scoop-w150-d34-p2-l112` | 15.0 | 11.2 / 9.2 | 3.4 / 2 | 2.6 | 4.0 | 30.6 | 20.0 | 1.20 / 0.97 / 0.84 | 28 / 4 | 1.88 | 4.07 / 2.06 | 1.27 / 0.18 | 2.394 / 88.06 | `731b23d0e71c` |
| **M** `scoop-w150-d28-p2-l112` | 15.0 | 11.2 / 9.2 | 2.8 / 2 | 2.6 | 4.0 | 30.5 | 19.5 | 1.13 / 0.84 / 0.68 | 25 / 1 | 1.78 | 4.16 / 2.06 | 1.35 / 0.18 | 2.413 / 87.88 | `64b7f81a3c55` |
| N `scoop-w150-d34-p2-l112-ff30-u35` | 15.0 | 11.2 / 9.2 | 3.4 / 2 | 3.0 | 3.5 | 30.4 | 19.9 | 1.23 / 1.01 / 0.88 | 30 / 4 | 2.30 | 3.66 / 2.06 | 1.38 / 0.18 | 2.396 / 88.05 | `0f54ecd616a9` |

| **P** `scoop-w150-d28-p2-l112-cw4` (M + side flare `cone_widen_mm=4`) | 15.0 | 11.2 / 9.2 | 2.8 / 2 | 2.6 | 4.0 | 30.4 | 19.5 | 1.50 / 0.96 / 0.71 | 13 / 1 | 1.60 | 4.20 / 2.06 | 1.34 / 0.18 | 2.346 / 88.53 | `ffc319a37583` |
| Q `…-cw45` (side flare 4.5) | 15.0 | 11.2 / 9.2 | 2.8 / 2 | 2.6 | 4.0 | 30.6 | 19.5 | 1.70 / 1.08 / 0.75 | 11 / 0 | 1.43 | 4.20 / 2.06 | **1.15** / 0.18 | 2.313 / 88.84 | `18545799970b` |
| R `…-cw5` (side flare 5) | 15.0 | 11.2 / 9.2 | 2.8 / 2 | 2.6 | 4.0 | 30.6 | 19.5 | 1.87 / 1.25 / 0.82 | 10 / 0 | 1.19 | 4.20 / 2.06 | **1.03** / 0.19 | 2.282 / 89.14 | `7c9559227d30` |
| S `…-cw6` (side flare 6) | 15.0 | 11.2 / 9.2 | 2.8 / 2 | 2.6 | 4.0 | 31.0 | 19.5 | 2.14 / 1.54 / 1.09 | 8 / 0 | 0.84 | 4.20 / 2.06 | **0.77** / 0.20 | 2.222 / 89.74 | `665d10d5b2c0` |
| `…-cw5-ce3` (side 5, windway side 3) | 15.0 | 11.2 / 9.2 | 2.8 / 2 | 2.6 | 4.0 | 30.6 | 19.5 | 1.43 / 0.94 / 0.71 | 22 / 0 | 1.39 | 4.20 / 2.06 | 1.26 / 0.18 | 2.297 / 89.00 | `7c9559227d30` |
| `…-cw6-ce3` (side 6, windway side 3) | 15.0 | 11.2 / 9.2 | 2.8 / 2 | 2.6 | 4.0 | 30.9 | 19.5 | 1.68 / 1.01 / 0.74 | 21 / 0 | 1.32 | 4.20 / 2.06 | 1.39 / 0.19 | 2.243 / 89.53 | `665d10d5b2c0` |
| `…-cw6-ce4` (side 6, windway side 4) | 15.0 | 11.2 / 9.2 | 2.8 / 2 | 2.6 | 4.0 | 30.9 | 19.5 | 1.89 / 1.16 / 0.78 | 12 / 0 | 1.18 | 4.20 / 2.06 | 1.21 / 0.20 | 2.240 / 89.56 | `665d10d5b2c0` |
| **T** `…-cw6-ce45` (side 6, windway side 4.5: `cone_widen_mm=6 cone_widen_exit_mm=4.5`) | 15.0 | 11.2 / 9.2 | 2.8 / 2 | 2.6 | 4.0 | 31.0 | 19.5 | 1.97 / 1.27 / 0.82 | 9 / 0 | 1.12 | 4.20 / 2.06 | 1.21 / 0.20 | 2.237 / 89.59 | `665d10d5b2c0` |

Bold in P to S: under the 1.2 mm limit over the exit corners. R and S were also built with `bowl_flow_floor_mm` 3.0, and S with 3.4 (`…-cw5-ff30` `62efb5120193`, `…-cw6-ff30` `c232f3087d7d`, `…-cw6-ff34` `10becb7f3029`): the exit corners read 1.06, 0.77 and 0.77, so that key does not help here.

Every build but K: no unexpected failure, 2 warnings (the start build's own), the window read back 8.89 × 8.48 mm. The least plate over the exit corners is 1.2 mm since 2026-11-28; every row passes it. One more was refused by the cutter: `scoop-w150-d48-p2-l112-ff30` (`bowl_depth_mm=4.8`), "the window and bowl cutter intersects itself".
