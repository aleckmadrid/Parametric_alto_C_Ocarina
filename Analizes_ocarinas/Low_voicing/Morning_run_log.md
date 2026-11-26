# Window dish, batch 2 (2026-11-25, morning)

Log of the second batch on the window dish of seed P4-80. It follows the night run (`Night_run_log.md`) and the owner's notes on it:

> "P4 s3-nE8 looks promising, the fault is in what was pointed, with making 2 separate cuts leaves a second ring"
> "S3-nb23 is not that smooth and is lopsided, moving the thin holes may be needed but still it's not smooth beyond the lopsided effect"
> "S3-nE10 still shows a less noticeable crease however it's still there and the finish on the lower edges of the dish is noticeable rather than a unified concave elipse cut"
> "Let's now run further tests and include rounded top and cut above the edge"
> "I am not totally clear on the difference with floor or scoop"

Where: worktree `.claude/worktrees/ocarina-low-voicing-dish-009b14`, as for the night run. Nothing is committed or pushed. No add-on file is changed: every change is a hook from outside, in `night_dish.py`. The working body is the night's (P4, port 20°, pipe +4° and 57 mm, cone neck tilted 6°, wall 3 / 6 mm).

Trials are named `s3-m*` (group `morning`) and defined in `morning_trials.py`. They are built with `morning_run.sh` (three at a time) and pictured as in the night run: `images_s3/P4_<trial>_*.png`, with `_thumbclose`, `_back34close` and `_dish` the ones to open first. Grades by eye against target 1 are in `morning_grades.json`: A is one smooth form, B has one seam, C is rough.

## Floor or scoop: the owner's question

See `floor_vs_scoop.png`, which shows sections through `s3-nB23` (floor) and `s3-nE10` (scoop) against the outside with no dish.
- **Floor:** the cut leaves the window, rounds over, then runs level at a set depth under the skin (1.2 to 1.5 mm). At the outline it rises in a short wall to the skin, like a shallow tray with a flat bottom and a rim.
- **Scoop:** there is no level part. One curve runs from the window straight up to the rim, like the bowl of a spoon or the bell of a trumpet.

The bowls of this batch are a third kind. They have one concave surface over the whole oval (deepest in the middle, rising to a clear rim all round), and the window's wall flows into it.

## What was wrong, and what the new cutter does

The night's dishes were built by sweeping a profile outward from the window's opening. Four causes of roughness turned up this morning, each shown by a picture or a number:

1. **The add-on's own window walls are faceted.** The rule's "ellipse" cut is a loft through 12 levels about 0.55 mm apart. Each level is a small crease, and every funnel of the night shows them as faint rings in raking light. The new cutter rebuilds the walls from the add-on's own formula (`voicing_geo.build`) every 0.1 mm. It is checked against the add-on's rings at the add-on's levels: the largest difference is under 1e-5 mm. So it is the same surface without the facets.
2. **The lip's two straight flanks are one segment each** in the add-on's outline (2.5 mm). The loft stretches them to 4.2 mm at the outer face, so the night's profiles were 4 mm apart there and left a flat strip at the bottom of every dish. The rings are now subdivided along their own edges to 0.25 mm (`subdivide`).
3. **The profile was sampled too coarsely.** The round-over had 14 steps and the floor 22. Each step is a facet edge of 5–8°, which shows as concentric rings in raking light (crease map of `s3-mT2`, `night_grids/crease_cmp.png`). With 48 steps spaced evenly along the curve, the share of the bowl's faces bent more than 3° falls from 9.1 % (`s3-mT2`) to 3.6 % (`s3-mU1`, where only this changed; `night_grids/crease_cmp2.png`). The night's best dishes are at 8–10 %. This is the likeliest "less noticeable crease" of `s3-nE10`.
4. **The bottom opened out.** The window sits on a dome of the thick skin (1.9 mm above the outer face at the lip). The skin falls back to the outer face's level at the window's upper edge and about 20 mm downstream (`night_probe.py`). A floor kept above the outer face therefore cannot close there. The bowl now follows the outside: it is the outside smoothed, less a depth that is greatest in the middle and nothing at the outline. Under it, a smooth floor keeps the rule's 4 mm of plastic over the chamber and the voicing pocket (`under`). So the rim closes all round, including the bottom.

The new cutter is `night_cut = {bowl: ...}`, in `night_dish._bowl_cut`. The window's wall is the rule's up to where it meets the bowl; a round-over then joins it to the bowl. The round-over is a quintic with no curvature at either end, so neither end leaves a line. Beyond it, the bowl runs to its outline, then just above the outside. Each profile runs away from the nearest point of a short segment on the window's middle line, and these lines cannot cross: the first deep cut, `s3-mJ2`, crossed itself when the profiles ran along the hole edge's own normals. Over the windway, where the bowl reaches above the window's upper edge, it keeps 1.6 mm of plastic over the windway's roof. In round 2 a hard floor did this and left a flat ledge with corners (`s3-mK1`, `s3-mK2`). From round 3 the bowl is made shallower smoothly there instead (`roof_mode = soft`).

**Marked plainly: in every bowl the rule's window cut is exact only up to a height, and above it the window's walls are the bowl's.** The window outline, its area (62.8 mm² in every trial), the lip and the pipe are the rule's, and the voicing hash stays `bc6b77560773`. The hash does not know about this cutter, so no test print has checked any of these bodies.
- The T family and everything built on it (S, K, M, U, V, W, G): the long round-over starts 2.5 mm up the wall, so the rule's cut is exact up to 2.52 mm. The ramp is the rule's for its first 6.0–7.5 mm (of 9.9), then rounds into the bowl.
- The crisp H family keeps more: exact up to 3.2–3.4 mm, ramp 8.1–8.5 mm.

The columns "Rule's cut exact up to" and "Ramp exact" give the numbers for every trial. They come from the cutter run again without the body (`morning_test_cut.py`, `night_grids/cut_records.json`), because the builds before round 4 did not record the round-over's start.

Columns of the tables:
- "Hole edge z": the height where the window's wall meets the bowl (the outer face is at 4.0).
- "Plastic under the bowl": the least plastic, measured along z, outside the hole.
- "Plastic over the windway": the least plastic under the bowl above the window's upper edge.
- "Bowl faces over 3°": inside 85 % of the outline, on faces less steep than 37°, the share of neighbouring faces on the 0.1 mm grid that differ by more than 3° (`morning_metrics.py`).

## Round 1: the bowl, crisp or flowing, and lowered at the window (from 06:20)

| Trial | Voicing hash | Window area mm² | Rule's cut exact up to, mm (outer face 4.0) | Ramp exact, mm (rule 9.9) | Hole edge z, mm | Plastic under the bowl, mm | Plastic over the windway, mm | L thumb to window, mm | Failed checks | Bowl faces over 3° | Build | Grade |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `s3-mR1` | bc6b77560773 | 62.8 | 4.00 | 9.9 | – | – | – | 13.3 | none | 10.1 % | 96 s | B |
| `s3-mH1` | bc6b77560773 | 62.8 | 3.22 | 8.1 | 3.63–4.50 | 4.09 | 1.94 | 13.3 | none | 8.7 % | 119 s | B |
| `s3-mH2` | bc6b77560773 | 62.8 | 3.41 | 8.5 | 3.63–4.50 | 4.09 | 1.94 | 13.3 | none | 7.2 % | 116 s | B |
| `s3-mT1` | bc6b77560773 | 62.8 | 2.52 | 7.5 | 3.63–4.50 | 4.09 | 1.94 | 13.3 | none | 9.7 % | 119 s | B+ |
| `s3-mT2` | bc6b77560773 | 62.8 | 2.52 | 7.0 | 3.63–4.50 | 4.09 | 1.94 | 13.3 | none | 9.1 % | 117 s | A- |
| `s3-mJ1` | bc6b77560773 | 62.8 | 2.52 | 6.0 | 2.85–3.42 | 3.12 | 1.67 | 13.3 | none | 18.2 % | 117 s | B |
| `s3-mJ2` | bc6b77560773 | 62.8 | 2.27 | 5.4 | 2.37–3.32 | 2.52 | 1.64 | 13.3 | none | 19.3 % | 104 s | C |

- `s3-mR1` is the night's `s3-nE10` with only the flanks subdivided. It looks as before: the bottom is still open, and the V below the window is still there. The subdivision alone is not the cure.
- `s3-mH1` and `s3-mH2` (the window's edge rounded over 0.8 mm or 0.4 mm) are one bowl with the rim closed all round, the bottom included. But the funnel's top edge reads as a sharp countersunk ring about 2.5 mm out from the window: a second ring.
- `s3-mT1` and `s3-mT2` let the wall flow into the bowl (round-over 1.5 mm down and 5 mm out, or 2 mm and 7 mm). The ring softens, and on `s3-mT2` only a faint change of shading is left on the bulb side. This is the direction for "one unified concave cut".
- `s3-mJ1` and `s3-mJ2` (NAMED TESTS of a lower wall at the window) lower the bowl around the window. That makes a pocket inside the bowl with its own edge: a bowl inside a bowl. It is worse, and the wall under the bowl falls to 3.1 and 2.5 mm.

## Round 2: from s3-mT2, the top, the shape, the thumb hole, 7 mm (from 06:28)

| Trial | Voicing hash | Window area mm² | Rule's cut exact up to, mm (outer face 4.0) | Ramp exact, mm (rule 9.9) | Hole edge z, mm | Plastic under the bowl, mm | Plastic over the windway, mm | L thumb to window, mm | Failed checks | Bowl faces over 3° | Build | Grade |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `s3-mT3` | bc6b77560773 | 62.8 | 2.52 | 6.5 | 3.63–4.50 | 4.09 | 1.94 | 13.3 | none | 8.8 % | 115 s | A- |
| `s3-mT4` | bc6b77560773 | 62.8 | 2.52 | 7.0 | 3.63–4.50 | 4.09 | 1.94 | 13.3 | none | 9.1 % | 116 s | B+ |
| `s3-mK1` | bc6b77560773 | 62.8 | 2.52 | 7.1 | 3.67–4.49 | 4.04 | 1.69 | 13.3 | none | 10.7 % | 104 s | B |
| `s3-mK2` | bc6b77560773 | 62.8 | 2.52 | 7.2 | 3.70–4.50 | 4.02 | 1.65 | 13.3 | none | 11.9 % | 103 s | B |
| `s3-mS1` | bc6b77560773 | 62.8 | 2.52 | 7.0 | 3.63–4.50 | 4.09 | 1.94 | 13.3 | none | 9.1 % | 107 s | A- |
| `s3-mS2` | bc6b77560773 | 62.8 | 2.52 | 6.5 | 3.44–4.28 | 4.06 | 1.93 | 13.3 | none | 8.7 % | 116 s | B+ |
| `s3-mS3` | bc6b77560773 | 62.8 | 2.52 | 6.5 | 3.45–4.23 | 4.07 | 1.93 | 13.3 | none | 8.5 % | 118 s | A- |
| `s3-mS4` | bc6b77560773 | 62.8 | 2.52 | 7.5 | 3.83–4.87 | 4.11 | 1.94 | 13.3 | none | 10.5 % | 120 s | B+ |
| `s3-mS5` | bc6b77560773 | 62.8 | 2.52 | 6.9 | 3.59–4.43 | 4.06 | 1.79 | 13.3 | none | 9.4 % | 103 s | A- |
| `s3-mM1` | bc6b77560773 | 62.8 | 2.52 | 7.0 | 3.63–4.38 | 4.07 | 1.87 | 16.1 (L thumb moved) | none | 8.4 % | 103 s | A- |
| `s3-mJ3` | bc6b77560773 | 62.8 | 2.52 | 6.0 | 2.85–3.42 | 3.12 | 1.66 | 13.3 | none | 8.6 % | 117 s | B |
| `s3-mG1` | bc6b77560773 | 62.8 | 2.52 | 8.2 | 4.08–4.83 | 4.38 | 2.57 | 13.1 | volume_capped_air | 7.4 % | 118 s | A- |

- **Flow length.** The longer flow of `s3-mT3` (2.5 mm down the wall, 9 mm out) is the most unified of the round. A fuller curve (`s3-mT4`, control points at 0.3 instead of 0.22 of the chord) makes the ring more visible again.
- **Top above the edge.** Reaching 3.5 or 5 mm above the edge (`s3-mK1`, `s3-mK2`) left a flat ledge cut into the neck's foot: the hard floor over the windway. Fixed in round 3.
- **Shape.**
  - A rim rounded over 1.2 mm (`s3-mS1`) is softer and still one clear rim.
  - A flatter floor (`s3-mS2`, p = 3) makes the funnel stand out.
  - Deeper (`s3-mS3`, 2.2 mm) reads more carved.
  - Shallower (`s3-mS4`, 1.3 mm) is soft but weak.
  - 26 × 35 mm (`s3-mS5`) is clean.
- **Thumb hole.** `s3-mM1` moves the left thumb hole 3 mm toward the bulb, through a hook on the add-on's template positions (`night_thumbs`). The hole goes from 13.3 to 16.1 mm from the window. That makes room for a 38 mm bowl centred on the window, the cure for "lopsided". **This is an ergonomic change**, not checked against the owner's hand layout.
- **Lowered wall.** `s3-mJ3` (NAMED TEST, lowered 1.0 mm and fading over 10 mm) still shows the inner pocket's edge, only wider.
- **7 mm face.** `s3-mG1`, 2.8 mm deep on the 7 mm face, is the look the owner called promising in `s3-nE8`: one deep, carved bowl with no second ring. It fails `volume_capped_air` at −0.57 % against a 0.5 % limit. The 7 mm wall causes that failure, not the dish: every 7 mm body of the night measured the same 79.545 cm³ whatever its dish, and the 6 mm bodies measure 79.656 cm³.

## Round 3: dense, even round-over and a smooth top (from 06:36)

| Trial | Voicing hash | Window area mm² | Rule's cut exact up to, mm (outer face 4.0) | Ramp exact, mm (rule 9.9) | Hole edge z, mm | Plastic under the bowl, mm | Plastic over the windway, mm | L thumb to window, mm | Failed checks | Bowl faces over 3° | Build | Grade |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `s3-mU1` | bc6b77560773 | 62.8 | 2.52 | 7.0 | 3.63–4.50 | 4.09 | 1.94 | 13.3 | none | 3.6 % | 125 s | A- |
| `s3-mU2` | bc6b77560773 | 62.8 | 2.52 | 6.8 | 3.58–4.43 | 4.09 | 2.06 | 13.3 | none | 3.7 % | 126 s | A |
| `s3-mU3` | bc6b77560773 | 62.8 | 2.52 | 6.9 | 3.61–4.42 | 4.04 | 1.76 | 13.3 | none | 5.4 % | 113 s | A- |
| `s3-mU4` | bc6b77560773 | 62.8 | 2.52 | 7.0 | 3.64–4.43 | 4.02 | 1.68 | 13.3 | none | 7.5 % | 111 s | B |
| `s3-mU5` | bc6b77560773 | 62.8 | 2.52 | 6.8 | 3.58–4.43 | 4.09 | 2.06 | 13.3 | none | 3.7 % | 107 s | A- |
| `s3-mU6` | bc6b77560773 | 62.8 | 2.52 | 6.8 | 3.58–4.31 | 4.07 | 1.97 | 16.1 (L thumb moved) | none | 4.2 % | 107 s | A |
| `s3-mU7` | bc6b77560773 | 62.8 | 2.52 | 6.4 | 3.58–4.43 | 4.09 | 2.06 | 13.3 | none | 3.9 % | 123 s | A |
| `s3-mU8` | bc6b77560773 | 62.8 | 2.52 | 6.9 | 3.61–4.35 | 4.03 | 1.74 | 13.3 | none | 5.8 % | 124 s | A- |
| `s3-mU9` | bc6b77560773 | 62.8 | 2.52 | 6.9 | 3.61–4.30 | 4.03 | 1.73 | 16.1 (L thumb moved) | none | 6.5 % | 106 s | A- |

- **Dense sampling.** With only the round-over's sampling changed (48 even steps), `s3-mU1` loses the concentric rings: 3.6 % of faces over 3°, against 9.1 % for `s3-mT2`. The cause in point 3 above is confirmed.
- **Smooth top.** `s3-mU2` adds the smooth top over the windway and the outside smoothed over 2.5 mm for the bowl. It is the cleanest bowl on the 6 mm face: the funnel flows in, the rim is one clear line round the whole oval including the bottom, and the top passes over the window's upper edge with no ledge.
- **Top above the edge, `s3-mU3` to `s3-mU4`.** With the smooth top, reaching 3.5 mm above the edge (`s3-mU3`) is a rounded notch in the neck's foot. At 5 mm (`s3-mU4`) the cut crosses the neck's flank and leaves diagonal streaks. About 3.5 mm above the edge is the limit on this neck.
- **Rim and flow.**
  - `s3-mU5`: the rim rounded 1.0 mm; softer, still clear.
  - `s3-mU7`: the longer flow, dense; as clean as `s3-mU2`, with the funnel even less visible.
- **38 mm with the thumb moved.** `s3-mU6` is 38 mm long, centred on the window, and needs the left thumb hole moved. Its proportions are the closest to target 1 so far: long along the body, with the window near the top.
- **Combinations.** `s3-mU8` and `s3-mU9` (top 3.5 mm above, 35 or 38 mm, rim rounded) are good, with the faint streaks at the neck's foot of a higher top.

## Round 4: s3-mG1's depth on the 6 mm face, and the best features together (from 06:44)

| Trial | Voicing hash | Window area mm² | Rule's cut exact up to, mm (outer face 4.0) | Ramp exact, mm (rule 9.9) | Hole edge z, mm | Plastic under the bowl, mm | Plastic over the windway, mm | L thumb to window, mm | Failed checks | Bowl faces over 3° | Build | Grade |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `s3-mV1` | bc6b77560773 | 62.8 | 2.52 | 6.0 | 3.44–4.11 | 4.02 | 1.73 | 13.3 | none | 6.4 % | 128 s | A- |
| `s3-mV2` | bc6b77560773 | 62.8 | 2.52 | 6.0 | 3.44–4.09 | 4.02 | 1.72 | 16.1 (L thumb moved) | none | 6.7 % | 107 s | A- |
| `s3-mV3` | bc6b77560773 | 62.8 | 2.52 | 7.5 | 3.96–4.11 | 4.02 | 1.73 | 13.3 | none | 7.5 % | 125 s | B+ |
| `s3-mV4` | bc6b77560773 | 62.8 | 2.52 | 6.0 | 3.39–4.14 | 4.06 | 1.99 | 13.3 | none | 4.6 % | 123 s | A |
| `s3-mW1` | bc6b77560773 | 62.8 | 2.52 | 6.0 | 2.98–3.67 | 3.45 | 2.00 | 13.3 | none | 3.1 % | 121 s | A- |
| `s3-mW2` | bc6b77560773 | 62.8 | 2.52 | 6.0 | 2.98–3.67 | 3.45 | 2.00 | 13.3 | none | 3.0 % | 111 s | A |
| `s3-mW3` | bc6b77560773 | 62.8 | 2.52 | 6.0 | 3.25–3.91 | 3.68 | 2.04 | 13.3 | none | 3.6 % | 124 s | A- |
| `s3-mW4` | bc6b77560773 | 62.8 | 2.52 | 6.0 | 3.06–3.44 | 3.19 | 1.71 | 13.3 | none | 4.2 % | 122 s | A- |
| `s3-mG2` | bc6b77560773 | 62.8 | 2.52 | 7.6 | 4.01–4.73 | 4.38 | 2.65 | 13.1 | volume_capped_air | 3.5 % | 130 s | A |

- **The best that keeps the rule's 4 mm.** `s3-mV4` is 25 × 35 mm, 2.2 mm deep, with the top 2 mm above the edge, the longer flow and the rim rounded 1.0 mm. It is one bowl with a soft but clear rim, and the funnel flows in. `s3-mV1` and `s3-mV2` are the same with the top 3.5 mm above the edge (`s3-mV2`: 38 mm with the left thumb hole moved). They carry the faint streaks of the higher top across the neck's foot.
- **Keeping the ramp whole.** `s3-mV3` keeps the rule's window cut whole up to the outer face at the ramp's far end (`keep_ramp`). That brings back an edge, across the bottom of the window's channel where the ramp ends. A unified look costs the ramp's last 2.5–3.5 mm. That is the owner's decision.
- **3 to 3.4 mm under the bowl** (NAMED TESTS, `s3-mW1` to `s3-mW4`). Letting the whole bowl leave 3 mm of plastic under it (rule 4 mm) gives `s3-mG1`'s carved depth on the 6 mm face, and these bodies pass every check. `s3-mW2` (longer flow, rim rounded) has the cleanest surface of the batch: 3.0 % of faces over 3°.
  - The window's walls are lower: the hole edge is at 3.0–3.7 mm against the rule's 4.0.
  - The least plastic under the bowl is 3.2–3.7 mm, measured along z. The add-on's `wall_thickness` check finds at least 3.04 mm in these bodies, the same as on every 6 mm body.
- **7 mm, dense.** `s3-mG2` is 7 mm with the dense round-over, smooth top, longer flow and rounded rim: the deepest, most target-like look. It keeps the rule's 4 mm under the bowl. It fails only `volume_capped_air` (−0.57 %, the 7 mm wall).

## Summary

37 trials were built on P4-80, from 06:20 to 06:52. The cutter was tested on its own first (`morning_test_cut.py`, 3 s each). 35 trials pass every check; the two 7 mm bodies (`s3-mG1`, `s3-mG2`) fail only `volume_capped_air`, which the 7 mm wall fails whatever the dish. None failed to build. The window area is 62.8 mm² and the voicing hash `bc6b77560773` in every trial.

**Does any reach target 1?** Closer than the night. `s3-mU2`, `s3-mU7`, `s3-mV4` and `s3-mU6` have one concave oval bowl, one clear rim closed all round (the bottom included), and no second ring in raking light. The window's wall flows into the bowl, and the bowl reaches 2 mm above the window's upper edge with a rounded top. Two things still separate them from target 1:
- the window's own funnel, plus the ramp's V-shaped channel below the lip, which are the rule's voicing;
- the rule's cut is exact only up to 2.5 mm; above that the window's walls are rounded into the bowl.

Owner's notes, point by point:
- **s3-nE8: one cut, not two.** Every bowl is one cutter, and the funnel flows into it with no ring left (`s3-mU2`, `s3-mU7`). s3-nE8's depth as one bowl is `s3-mG1` / `s3-mG2` on 7 mm, or `s3-mW2` on 6 mm (named test, 3 mm under the bowl).
- **s3-nB23 lopsided and not smooth.** The bowls are centred on the window. A 38 mm bowl centred on the window needs the left thumb hole moved about 3 mm toward the bulb (`s3-mU6`, `s3-mV2`); without the move, 32–35 mm. The roughness was the profile's coarse sampling and the add-on's faceted window walls (causes 1 and 3 above).
- **s3-nE10's crease and lower edges.** The crease: causes 1 and 3. The lower edges: the dish opened at the bottom (cause 4) and had a 4 mm facet there (cause 2). The bowl now closes all round.
- **Rounded top, cut above the edge.** Every bowl reaches above the window's upper edge with a rounded top. Up to 2 mm above is clean (`s3-mU2`, `s3-mV4`); 3.5 mm leaves faint streaks where the cut crosses the neck's coarse facets (`s3-mU3`, `s3-mV1`); 5 mm leaves clear ones (`s3-mU4`). Over the windway the bowl keeps 1.65–2.1 mm of plastic on the 6 mm face (at least 1.6 by construction).
- **Floor or scoop.** See the start of this log and `floor_vs_scoop.png`.

Open first: `sheet_s3_morning_best.png`. Then `sheet_s3_morning_2_dense.png` (the cause and the cure of the rings) and `sheet_s3_morning_5_thumb_and_7mm.png`.

# Batch 3 (2026-11-25, late morning): the window a straight prism, the smoothing a second solid

The owner's answer to batch 2:

> "A visible edge is not acceptable, so we can cut deeper with a smaller cut since the above render go way out, cutting depose allows more area for the smoothing. I instigar for this experiment attempting this have the voicing cut as just an extruded shape of the teardrop and the smithing made with a second book like the dish"

My reading, which the owner should confirm:
- the window cut becomes a straight extrusion (a prism) of the teardrop outline;
- the smoothing is a second solid, as with the dish trials;
- that solid is smaller than the morning's bowls and deeper.

The two solids are joined into one cutter (one Boolean union), and the add-on subtracts it once. Group `prism`, trials `s3-p*`, in `morning_trials.py`; the cutter is `night_dish._prism_bowl_cut` (night_cut key `prism`).

**Marked plainly: every body of this batch has a NEW WINDOW SHAPE.**
- The window's walls are straight up to the bowl, where the rule's cut flares.
- The bowl lowers them to a mean of 2.5–3.0 mm: 0.4 mm at the lip, 3.3–3.7 mm at the upper edge (rule: the outer face at 4.0).
- The voicing hash `bc6b77560773` does not see this. No print has checked it, and the tuning is not predicted.
- "Pitch context" gives a direction only. A shorter wall raises the window's conductance, so the notes would come out sharp. The column applies the kernel's G_w = A / (t + 0.8·d_eq) at the mean rim height against a nominal 4.0 mm wall. The rule's own window is already flared above about 2.5 mm and calibrated through eta_w, so the real shift against the rule is unknown, and probably smaller than the column says. It needs the kernel told about the new window, or a print.

## How the second solid is built

1. **A bare prism deletes the labium ramp.** The add-on's labium check fits the top surface on the middle line 0.5 to 4 mm beyond the lip, and reads the 0.4 mm edge at 0.02 mm. So the second solid carries the ramp.
   - On the middle line, from the lip to 4.5 mm beyond, the bowl is the rule's own ramp: e + (x − x_outline(|y|))·tan 20°, from the rule's formula.
   - Around that, the correction to the bowl spreads sideways as a bell (3.5 mm) and fades over 3 mm upstream and 5 mm downstream: one smooth surface, nothing to crease.
2. **Around the lip** (3 mm before it to 9.5 mm beyond, within about 10 mm of the middle line) the floors give way to the ramp's correction. From `s3-pC*` on, the plastic there is never thinner than both the rule's own labium surface and 1.4 mm (`labium_floor`; the labium's core on the middle line is exempt). The `s3-pA*` and `s3-pB*` bodies were built without that floor; see the findings.
3. **The windway roof** keeps 1.6 mm over it (smooth). So the hole's rim stays high at the window's upper edge (3.3–3.7 mm) and falls to the lip's 0.4 mm. "Deeper" can only happen at the sides and downstream.
4. **The plastic beside the window, away from the lip,** is at least 2 mm within 6 mm of the outline (`under_near`: a NAMED TEST of the 4 mm rule; 2.5 mm in `s3-pB8`), and 4 mm beyond.
5. **The hole's rim** is rounded 0.5 mm by the second solid, not at the lip.

**Two first tries failed and were replaced:**
- A narrow zone pinned to the ramp, then a "gutter" toward it, left a trench and then a box with straight crease lines below the window (the first `s3-pA1`).
- The first build of `s3-pA1` to `s3-pA8` failed `voicing_dimensions`: lip edge 0.272 mm against 0.4, window length 9.83 against 9.65, area 62.94 against 62.83. Grid cells of the second solid that straddled the window's outline took a low value from inside the window and pulled the lip down.
  - Fixed: the grid is filled inside the outline from outside, and the points on the outline at the lip are set to the rule's edge height.
  - Every trial was rebuilt (07:54 to 08:07). The failed builds were overwritten.

**A gap found in review, measured afterwards.** The add-on's `wall_thickness` check measures "away from the voicing", and my first plastic number left out the region of the ramp's correction. So neither looked at the plastic around the lip. `prism_thin.py` measures it on the finished body against the same place on `s3-mH1`, whose window cut is the rule's exactly up to 3.2 mm. The rule itself has 17.6 mm² under 1.32 mm there (its labium, least 0.40 mm).
- With the rule's V kept (`s3-pA*`), nothing around the lip is thinner than the rule.
- With the ramp level across (`s3-pA9`, `s3-pB*`), 3.6 to 12.9 mm² is thinner than the rule's labium AND under 1.32 mm (least 0.45–0.51 mm), beside the tip. **Those bodies break the 1.32 mm rule beyond what the rule itself does.** They stay as records, not recommended.
- The `s3-pC*` bodies add the labium floor; their column reads 0.

## Results (22 trials: s3-pA*, s3-pB* rebuilt 07:54 to 08:07; s3-pC* after the review)

| Trial | Voicing hash | Window area mm² | Labium angle / edge | Window wall, least / mean / most, mm (rule's outer face 4.0) | Plastic beside the window away from the lip / beyond 6 mm, mm | Around the lip: thinner than the rule's labium and under 1.32 mm, mm² | Over the windway, mm | Deepest, mm | Pitch context (direction only), cents | Failed checks | Build | Grade |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `s3-pA1` | bc6b77560773 | 62.83 | 20.00° / 0.400 | 0.53 / 2.85 / 3.48 | 2.71 / 4.69 | 0.0 | 1.66 | 3.0 | +94 | none | 107 s | B+ |
| `s3-pA2` | bc6b77560773 | 62.83 | 20.00° / 0.400 | 0.53 / 2.47 / 3.36 | 2.17 / 4.39 | 0.0 | 1.63 | 3.6 | +128 | none | 116 s | B+ |
| `s3-pA3` | bc6b77560773 | 62.83 | 20.00° / 0.400 | 0.53 / 2.71 / 3.45 | 2.48 / 4.31 | 0.0 | 1.65 | 3.3 | +107 | none | 102 s | B+ |
| `s3-pA4` | bc6b77560773 | 62.83 | 20.00° / 0.400 | 0.53 / 2.85 / 3.42 | 2.74 / 5.42 | 0.0 | 1.64 | 2.9 | +94 | none | 118 s | B+ |
| `s3-pA5` | bc6b77560773 | 62.83 | 20.00° / 0.400 | 0.53 / 2.70 / 3.39 | 2.35 / 4.69 | 0.0 | 1.62 | 3.3 | +107 | none | 112 s | B+ |
| `s3-pA6` | bc6b77560773 | 62.83 | 20.00° / 0.400 | 0.53 / 3.49 / 4.05 | 3.86 / 4.69 | 0.0 | 1.83 | 1.9 | +41 | voicing_keepouts | 102 s | C |
| `s3-pA7` | bc6b77560773 | 62.83 | 20.00° / 0.400 | 0.52 / 2.83 / 3.48 | 2.71 / 4.81 | 0.0 | 1.66 | 3.0 | +96 | none | 110 s | B+ |
| `s3-pA8` | bc6b77560773 | 62.83 | 20.00° / 0.400 | 0.53 / 3.02 / 3.71 | 2.83 / 4.96 | 0.0 | 1.83 | 2.9 | +79 | none | 110 s | B+ |
| `s3-pA9` | bc6b77560773 | 62.83 | 20.00° / 0.400 | 0.46 / 2.84 / 3.48 | 2.71 / 4.68 | 5.0 | 1.66 | 3.0 | +95 | none | 112 s | A |
| `s3-pB1` | bc6b77560773 | 62.83 | 20.00° / 0.400 | 0.45 / 2.46 / 3.36 | 2.17 / 4.38 | 9.8 | 1.63 | 3.6 | +129 | none | 116 s | A- |
| `s3-pB2` | bc6b77560773 | 62.83 | 20.00° / 0.400 | 0.46 / 2.70 / 3.45 | 2.48 / 4.29 | 8.1 | 1.65 | 3.3 | +108 | none | 100 s | A |
| `s3-pB3` | bc6b77560773 | 62.83 | 20.00° / 0.400 | 0.47 / 2.84 / 3.42 | 2.74 / 5.42 | 3.6 | 1.64 | 2.9 | +95 | none | 113 s | A- |
| `s3-pB4` | bc6b77560773 | 62.83 | 20.00° / 0.400 | 0.46 / 2.69 / 3.39 | 2.35 / 4.68 | 5.0 | 1.62 | 3.3 | +108 | none | 110 s | A |
| `s3-pB5` | bc6b77560773 | 62.83 | 20.00° / 0.400 | 0.46 / 3.01 / 3.71 | 2.83 / 4.95 | 4.5 | 1.83 | 2.9 | +80 | none | 114 s | A- |
| `s3-pB6` | bc6b77560773 | 62.83 | 20.00° / 0.400 | 0.46 / 2.84 / 3.48 | 2.71 / 4.68 | 5.0 | 1.66 | 3.0 | +95 | none | 116 s | A |
| `s3-pB7` | bc6b77560773 | 62.83 | 20.00° / 0.400 | 0.44 / 2.82 / 3.48 | 2.71 / 4.81 | 12.9 | 1.66 | 3.0 | +97 | none | 113 s | B+ |
| `s3-pB8` | bc6b77560773 | 62.83 | 20.00° / 0.400 | 0.46 / 2.86 / 3.48 | 2.79 / 4.68 | 5.0 | 1.67 | 2.9 | +93 | none | 112 s | A |
| `s3-pC1` | bc6b77560773 | 62.83 | 20.00° / 0.400 | 0.46 / 2.84 / 3.48 | 2.71 / 4.68 | 0.0 | 1.67 | 3.0 | +95 | none | 112 s | A- |
| `s3-pC2` | bc6b77560773 | 62.83 | 20.00° / 0.400 | 0.46 / 2.70 / 3.45 | 2.48 / 4.30 | 0.0 | 1.65 | 3.3 | +107 | none | 122 s | A- |
| `s3-pC3` | bc6b77560773 | 62.83 | 20.00° / 0.400 | 0.46 / 2.69 / 3.39 | 2.35 / 4.68 | 0.0 | 1.62 | 3.3 | +108 | none | 113 s | A- |
| `s3-pC4` | bc6b77560773 | 62.83 | 20.00° / 0.400 | 0.46 / 2.84 / 3.48 | 2.71 / 4.68 | 0.0 | 1.67 | 3.0 | +95 | none | 113 s | A- |
| `s3-pC5` | bc6b77560773 | 62.83 | 20.00° / 0.400 | 0.53 / 2.85 / 3.48 | 2.71 / 4.69 | 0.0 | 1.67 | 3.0 | +94 | none | 106 s | B+ |

- **Labium.** In every trial: 20.00°, edge 0.400 mm, offset −0.200 mm, window 9.650 × 8.806 mm and 62.83 mm², exactly the rule's (`voicing_dimensions`).
- **The rule's V at the pointed tip** (`s3-pA1` to `s3-pA8`, `s3-pC5`): the ramp's two faces meet on the middle line. In the second solid this shows as a light strip below the window. **These are the only bodies that keep the rule's labium shape across the window.** B+.
- **The ramp level across** (`s3-pA9`, `s3-pB*`, option `v_tip = False`) removes the strip and gives the most unified look of the day: one smaller, deeper bowl, the window a plain hole with a thin rounded rim, a smooth valley into the lip. But it thins the labium's sides beyond the rule (see above), so these bodies are not recommended.
- **The level ramp with the labium floor** (`s3-pC1` to `s3-pC4`) keeps that look, except for a short, faint V just below the tip. The floor brings the rule's V back only where the rule's labium is thinner than 1.4 mm. Further from the tip the labium is still level beside the middle line, instead of rising 13° each side: a change to its shape across, marked. A−.
- **What is left.** A soft shadow at the lip's height either side of the tip, where the bowl slopes down to the ramp: a slope, not an edge. A wider bell (`s3-pB7`) makes it a broader band, not a softer one.
- **The rule's 4 mm beside a straight window** (`s3-pA6`) fails the outside keep-out. The rim stands at about 4.05 mm, just above the outer face, right at the opening (1,690 points, 90° steep). It also looks like a raised plateau. A straight-walled window passes only when the bowl beside it lies below the outer face. C.
- **Size.** 18 × 22 mm (`s3-pB3`) is compact; 22 × 28 mm (`s3-pB2`, `s3-pC2`) has the most natural proportions. All clear the left thumb hole without moving it.

# Batch 4 (2026-11-25, midday): a hollow shaped to the teardrop, and a rounder window

The owner, with four photos of ocarinas with teardrop windows (white crackle ceramic, two of a wooden one, orange clay):

> "Got it, the addon may not be fully fit for this task I also encountered there is some inconsistency with our approach since we are looking to match the voicing cavity with a different voicing for tear drop shaped voicings I encountered the following shapes for the countour so let's keep the simpler cut refined before without a complicated dish cut"
> "Now let's explore a more tailored contour cut for this voicing and at the same time explore the same target shape but with a more round voicing"

The photos are kept only in the session's uploads and are not copied here. In all four, the window is a plain teardrop hole with straight walls and its own crisp edge, at the upper end of a hollow. The hollow follows the teardrop and runs on down the jet: a clear edge at the neck side and the sides, a softer end downstream.

Two branches, groups `contour` (`s3-q*`) and `round` (`s3-o*`), in `morning_trials.py`.

**The contour** (`night_dish._contour_poly` / `_contour_field`) is the kernel's own teardrop construction, scaled up and run on down the jet:
- the hull of a broad end (an ellipse around the window, `side` mm beyond it sideways, `back` mm above the upper edge) and a tip circle (`tip_r`), whose far point lies `down` mm beyond the lip;
- the depth falls to nothing at that outline, as (1 − ρ^p), with p 2.0 at the neck side and the sides and 1.3 downstream, blended over a wide angle;
- the cut crosses the skin at a finite angle everywhere (q = 1), as the night's Boolean faults require.

It was tried on both bases, because "the simpler cut refined before" can mean either:
- the morning's one cutter (`s3-qA*`);
- batch 3's prism with a second solid (`s3-qP*`), whose straight-walled hole matches the photos.

**The rounder window** is the kernel's own teardrop family with a larger tip radius. A trial parameter override sets `voicing_rules.teardrop_tip_radius_mm`: 2.5 or 3.7 mm against the rule's 1.0 (the owner's decision of 2026-11-17). The area stays 62.83 mm² and the cut-up length 9.65 mm; the kernel solves the width (8.67 or 8.24 mm) and the windway follows. **New voicing hashes, unprinted: `507db1c43af9` (2.5 mm) and `06d0e8a38945` (3.7 mm).**
- The bare builds (`s3-oR1`, `s3-oR2`) confirmed it before the rest: the measured window is the kernel's to 0.002 mm, with the labium at 20.00° and 0.400 mm.
- Both fail `voicing_keepouts`: the thick thumb face stands 0.13 mm above the outer face right at the window's upper edge (the check's steepest point: xw 0.00 mm, 0.127 mm high, on both), the same point and height as on the night's bare `s3-nE1` (tip radius 1). So the round window does not cause it; any of the cuts below removes it.

## What went wrong on the way

- **The contour's outline had a gap.** The hull's straight flanks (broad end to tip circle) were stored as two far-apart points. Interpolating the outline's radius in angle between them bulged the flank outward, and showed as a notch in the rim beside the window (the first `s3-qP1`). Filled along the straight line, the outline is smooth: the second difference of its radius is 0.0006 mm per 0.1°. Every contour trial was rebuilt.
- **The one cutter cannot take a teardrop hollow.** Its window keeps the rule's flare up to 2.5 mm, and above the outer face the flare goes on widening, to 12.8 mm sideways at its top. Wherever a hollow is shallow at its sides, the flare meets it late and far out, at its outline.
  - Rebuilt with the corrected outline, all six one-cutter contour trials (`s3-qA1` to `s3-qA5`, `s3-oC1`) are refused by their own cutter ("the hole's edge comes within 0.00 mm of the bowl's outline"; worst at 14.7 mm down the jet, 9.0 mm out, edge at 5.3 mm).
  - Their first builds passed only because the faulty outline bulged outward. On this base the hollow has to be about as large as the morning's oval: the oval is the answer there, and the teardrop hollow belongs to the prism base.
  - **Their pictures are stale.** The images of `s3-qA1` to `s3-qA5` and `s3-oC1` in `images_s3/`, their grids in `night_grids/` and their entries in `metrics_inside.json` and `cut_records.json` are from the faulty-outline build. They match no buildable trial.
- **Keeping the rule's ramp on a round window** (`s3-oP1`, `s3-oP2`, prism base, `v_tip = True`) leaves a U-shaped channel below the window. A round tip turns the ramp's V into a U with steep sides, so the strip of batch 3 becomes a channel; it does not vanish.

## Results

The prism base with the teardrop hollow (NEW WINDOW SHAPE, hash blind; NAMED TEST of 2 mm of plastic beside the window). The labium measure (`prism_thin.py`) compares each body with the bare body of the same window: `s3-mH1` for tip radius 1, `s3-oR1` and `s3-oR2` for the round ones.

| Trial | Voicing hash | Window area mm² | Labium angle / edge | Window wall, least / mean / most, mm (rule's outer face 4.0) | Plastic beside the window away from the lip / beyond the 2 mm zone, mm | Around the lip: thinner than the rule's labium and under 1.32 mm, mm² | Over the windway, mm | Deepest, mm | Pitch context (direction only), cents | Failed checks | Build | Grade |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `s3-qP1` | bc6b77560773 | 62.83 | 20.00° / 0.400 | 0.47 / 2.92 / 3.87 | 2.42 / 5.62 (beyond 6 mm) | 0.0 | 1.62 | 2.6 | +88 | none | 119 s | A- |
| `s3-qP2` | bc6b77560773 | 62.83 | 20.00° / 0.400 | 0.47 / 2.90 / 3.82 | 2.42 / 5.02 (beyond 6 mm) | 0.0 | 1.62 | 2.6 | +90 | none | 102 s | A- |
| `s3-qP3` | bc6b77560773 | 62.83 | 20.00° / 0.400 | 0.53 / 2.93 / 3.87 | 2.42 / 5.62 (beyond 6 mm) | 0.0 | 1.62 | 2.6 | +87 | none | 119 s | B+ |
| `s3-qP4` | bc6b77560773 | 62.83 | 20.00° / 0.400 | 0.47 / 2.92 / 3.87 | 2.42 / 5.62 (beyond 9 mm) | 0.0 | 1.62 | 2.6 | +88 | none | 118 s | A- |
| `s3-qP5` | bc6b77560773 | 62.83 | 20.00° / 0.400 | 0.47 / 2.90 / 3.82 | 2.42 / 5.02 (beyond 9 mm) | 0.0 | 1.62 | 2.6 | +90 | none | 117 s | A- |
| `s3-qP6` | bc6b77560773 | 62.83 | 20.00° / 0.400 | 0.47 / 2.84 / 3.73 | 2.37 / 5.62 (beyond 9 mm) | 0.0 | 1.62 | 2.7 | +95 | none | 117 s | A- |
| `s3-oP1` | 06d0e8a38945 | 62.83 | 20.00° / 0.400 | 0.53 / 2.55 / 3.96 | 2.37 / 5.63 (beyond 6 mm) | 0.0 | 1.62 | 2.6 | +120 | none | 122 s | B |
| `s3-oP2` | 507db1c43af9 | 62.83 | 20.00° / 0.400 | 0.53 / 2.65 / 3.88 | 2.42 / 5.62 (beyond 6 mm) | 0.0 | 1.62 | 2.7 | +112 | none | 103 s | B |
| `s3-oP3` | 06d0e8a38945 | 62.83 | 20.00° / 0.400 | 0.53 / 2.52 / 3.95 | 2.37 / 5.63 (beyond 9 mm) | 0.0 | 1.62 | 2.6 | +123 | none | 119 s | A- |
| `s3-oP4` | 507db1c43af9 | 62.83 | 20.00° / 0.400 | 0.52 / 2.63 / 3.88 | 2.42 / 5.62 (beyond 9 mm) | 0.0 | 1.62 | 2.7 | +114 | none | 114 s | A- |

The rounder windows with the morning's one-cutter bowls (the window's walls rounded into the bowl from 2.5 mm up, as `s3-mU2`), and the bare references:

| Trial | Voicing hash | Window area mm² | Rule's cut exact up to, mm (outer face 4.0) | Ramp exact, mm (rule 9.9) | Hole edge z, mm | Plastic under the bowl, mm | Plastic over the windway, mm | L thumb to window, mm | Failed checks | Bowl faces over 3° | Build | Grade |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `s3-oR1` | 507db1c43af9 | 62.8 | 4.00 | 9.9 | – | – | – | 13.4 | voicing_keepouts | nan % | 97 s | C |
| `s3-oR2` | 06d0e8a38945 | 62.8 | 4.00 | 9.9 | – | – | – | 13.4 | voicing_keepouts | nan % | 104 s | C |
| `s3-oB1` | 507db1c43af9 | 62.8 | 2.52 | 6.8 | 3.58–4.42 | 4.09 | 2.05 | 13.4 | none | 3.6 % | 122 s | A- |
| `s3-oB5` | 507db1c43af9 | 62.8 | 2.52 | 6.0 | 3.39–4.14 | 4.06 | 1.98 | 13.4 | none | 4.7 % | 117 s | A- |
| `s3-oB2` | 06d0e8a38945 | 62.8 | 2.52 | 6.8 | 3.58–4.40 | 4.08 | 2.03 | 13.4 | none | 3.4 % | 133 s | A- |
| `s3-oB4` | 06d0e8a38945 | 62.8 | 2.52 | 6.4 | 3.58–4.40 | 4.08 | 2.03 | 13.4 | none | 3.6 % | 133 s | A- |
| `s3-oB3` | 06d0e8a38945 | 62.8 | 2.52 | 6.0 | 3.39–4.13 | 4.06 | 1.98 | 13.4 | none | 4.6 % | 134 s | A- |

- **The teardrop hollow on the prism base** (`s3-qP1`, `s3-qP2`, `s3-qP4` to `s3-qP6`) is the look of the owner's photos. The window is a plain straight-walled hole at the upper end of a shield-shaped hollow that follows the teardrop and narrows down the jet, with one clear rim all round.
  - The long tail (`s3-qP2`, `s3-qP5`, 16 mm beyond the lip) comes nearest the white ceramic; the fuller one (`s3-qP6`, 6 mm beside the window, tip circle 5 mm) is nearest the wooden one.
  - Left from batch 3: the short faint V just below the tip (the labium floor), and a soft shadow at the lip's height. A−.
- **The same hollow on the rounder windows** (`s3-oP3` egg, `s3-oP4` blunt tip; level ramp with the labium floor) is as clean, with a rounder hole. A−.
- **The target shape with a rounder window** (`s3-oB1` to `s3-oB5`): the morning's oval bowls on the egg-shaped or blunt-tipped window. A near-oval hole in a clean oval bowl, the funnel flowing in, every check passing. This is the nearest yet to target 1's round hole in an oval dish. A−.
- **Every prism trial and every `s3-oB*` body is at least as thick as its own rule's labium** (0.0 mm² thinner and under 1.32 mm). On the prism bodies the plastic beside the window, away from the lip, is at least 2.4 mm within the named 2 mm zone and 5.0 mm beyond it; the `s3-oB*` bowls keep the rule's 4 mm (4.06 to 4.09 mm).
- **Count.** 23 trials built or attempted in batch 4: 15 pass every check, 2 bare references fail `voicing_keepouts`, 6 one-cutter contours are refused by their cutter.
