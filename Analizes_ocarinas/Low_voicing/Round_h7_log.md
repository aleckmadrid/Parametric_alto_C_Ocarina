# Round bowl, the left thumb hole moved (2026-11-25): Part 1 of the H7 round

Worktree `.claude/worktrees/ocarina-low-voicing-dish-009b14`. Seed P4-80 only: port 20°, pipe +4° and 57 mm, cone neck tilted 6°,
wall 3 / 6 mm, skin refined within 30 / 24 mm of the window. Prompt: `low_voicing_round_H7.md`, Part 1. Trials `s3-z*`, group `h7`,
in `round_h7_trials.py`. 11 bodies built (no build failed; the three bare references fail `voicing_keepouts`, as `s3-oS1` does); nothing committed; no add-on file changed; nothing printed.
**Every record of this round is from Blender 5.1.2**, the version of the committed records (rebuilt 2026-11-26; first built on 5.2.0, which gave the same bodies: "Rebuilt on Blender 5.1.2" below).

**What the owner chose (2026-11-25):** "s3-yH7 (xw 22)"; on the flow "Keep yH7's flow"; on the far rim "Keep it level"; and on the
thumb holes: "keep it centered, you can try moving the left thumb hole farther, prepare a plan for an extra round of testing and
iteration, in this case full testing to incorporate with the main and keeping to the standards and researched theory". So: the
bowl is `s3-yH7` as built, centred and symmetric on the window; the right thumb hole stays; the left one moves toward the bulb
(template `ds` negative, `night_thumbs = {"L_thumb": (ds, 0)}`), with the bowl unchanged (stage B) or widened with it (stage C).

## This machine

The run was planned for the owner's Windows machine and ran on a Mac from a copy of the folder.

- macOS 15 (Darwin 24.6), Apple M4 Pro, 12 cores; the repository on an exFAT volume.
- **Blender 5.1.2** (hash `ec6e62d40fa9`, built 2026-05-19; `~/Applications/Blender-5.1.2.app`, the default in `round_h7_run.sh`):
  the version of the committed records; every record and picture of this round now in the folder is from it. The round was first
  built on **Blender 5.2.0 LTS** (hash `fbe6228777e7`, built 2026-07-14; `/Applications/Blender.app`, left as it is).
- System Python for the scripts and for `cavity_mode_computed`: a venv outside the repository (`~/.venvs/ocarina`, Python
  3.12.16, numpy 2.5.5, scipy 1.18.1, trimesh, pillow), passed to Blender as `OCARINA_PYTHON`. I added matplotlib 3.11.2 to it
  (`night_views.py` needs it); numpy and scipy unchanged.
- A build takes 51 to 65 s here; three at a time with their views, 77 s for three; all 11 in 4 min 57 s on 5.1.2.

**Two differences had to be met from outside the add-on** (`machine_compat.py`, installed by `round_h7_trials.py`; no add-on file
is changed):

1. **Blender 5.2 refuses the add-on's way of setting a Geometry Nodes modifier's inputs.** The first launch of all seven bodies
   failed in `ocarina_addon/cavity_nodes.set_modifier_inputs` (`modifier[identifier] = value`: "id properties not supported for
   this type"). Blender 5.2 sets them as `modifier.properties.inputs.<identifier>.value`. The replacement tries the add-on's form
   first and uses the 5.2 form only when the first is refused. It is the only place in `ocarina_addon/`, `kernel/` and `tools/`
   that uses the old form. **The add-on as committed cannot build a body on Blender 5.2;** Part 2 (another session, its own
   branch) needs the same fix in `cavity_nodes.py`, or Blender 5.1.
2. **exFAT keeps a file's extended attributes in a twin `._<name>`.** `series3_trials.merge()` globbed `trials_s3/._P4_*.json`
   and failed on them (not UTF-8); the replacement skips them.

On Blender 5.1.2 the first replacement does nothing (the add-on's own form is accepted); the second is still needed on exFAT.
`s3-zA1` (stage A) is the check that neither changes a body: it repeats `s3-yH7`'s Windows record (below), on 5.2 and on 5.1.2.

**Rebuilt on Blender 5.1.2 (2026-11-26).** Once 5.1.2 was installed (the owner approved it), all 11 bodies were built again with it
(no failure), then the wide grids, the gaps, the crease and height numbers, the cutter previews and the sheets; the 5.2 records were
compared with them before being replaced:
- every check gives the same result on every body; the same unexpected failures (`voicing_keepouts` on the three bare references)
  and the same warnings;
- plastic, capped air and cutter volume agree within 1.5e-6 cm³ (float noise; plastic 68.92740 cm³ on `s3-zA1` both times);
- the gaps (`b4_gaps.json`) are identical; the moved holes (`thumb_holes_s3-zR*.json`) are identical byte for byte; the cutter
  previews are identical byte for byte;
- the heights and crease numbers agree to three decimals; the outside grids within 0.00002 mm, except `s3-zC2`: 26 of 119 511 cells
  differ by more than 0.001 mm (at most 0.019 mm, scattered over the bowl: the boolean triangulated differently), which moves its
  crease p99 from 4.90° to 4.87° and its rim p99 from 8.066° to 8.064°;
- three check messages read differently through the same float noise: the sampled thinnest plastic away from the voicing (for
  example `s3-zB2` 2.80 → 2.52 mm, `s3-zC2` 2.57 → 2.41 mm; all 2.41 to 2.67 mm now), and on `s3-zC2` the window's widest point
  (3.89 → 4.42 mm from the exit, on a near-flat width) and the free depth below the window (29.9 → 30.1 mm);
- `metrics.json` now has all 11 bodies (the 5.2 run had lost `s3-zC4`, `s3-zR2` and `s3-zR55` there: three `night_views.py`
  writing it at the same time).
No number quoted below changed.

**Marks on every trial (not repeated below):**
- the round window: soft length, tip radius 1.0, 8.890 × 9.048 mm, 62.83 mm², hash `5f3adc096c76`, a NEW VOICING HASH against the
  rule of 2026-11-17;
- every trial with the bowl: the window's walls kept exactly to 2.52 mm and rounded into the bowl above (a window shape the hash
  does not see);
- every trial but `s3-zA1`: **the LEFT THUMB HOLE MOVED toward the bulb, an ERGONOMIC CHANGE** (`thumbs_moved` in the record).

**Checks on every built trial,** unless a row says otherwise: no unexpected failure; fails `hole_limits[print]` and
`hole_limits[nominal]` (thumb holes over the 12 mm pad: L 13.06 mm nominal, R 13.76 / 15.25 mm), listed as expected; warns
`shell_hole_walls` (the 6 mm thumb face), `ergo_finger_pitch`, `ergo_hole_lean_side`. Labium 20.00° with a 0.400 mm edge; capped air
within the 0.5 % limit; cavity mode 1.36 × F6 (pass from 1.3); thinnest plastic away from the voicing 2.41 to 2.67 mm (sampled;
at least 1.32 mm).

**New and changed tools:** `round_h7_trials.py`, `round_h7_run.sh` (`BL`, `PY` for this machine), `round_h7_test_cut.py`,
`machine_compat.py`. `round_hole_gap.py`, `b4_gaps.py`, `b4_fit_side.py`, `b4_preview_gap.py` take `--ref <bare body>`; with it
`round_hole_gap.py` writes `night_grids/thumb_holes_<ref>.json` and the fitting scripts read that file. Without `--ref` they behave
as before. `night_grids/thumb_holes.json` (the template's places, read by `round_bowl_trials.HOLES` and `round_skin`) is as it was:
a run without `--ref` once rewrote it with the same numbers to the 14th digit (newer numpy); I put the committed bytes back.
`b4_preview.py` loads `round_h7_trials` (a superset of `round_b4_trials`). `sheet_series3.py --h7`. New records:
`night_grids/h7_notes.json`, `thumb_holes_s3-zR2.json`, `_s3-zR4.json`, `_s3-zR55.json`; the gaps in `b4_gaps.json`, the crease
numbers in `metrics_inside.json`, the heights in `b4_numbers.json`.

## Stage A: the reference

**`s3-zA1`, `s3-yH7` built again unchanged: the record repeats.**

| | `s3-yH7` (Windows, Blender 5.1) | `s3-zA1` (this Mac, Blender 5.1.2; 5.2 gave the same) |
| --- | --- | --- |
| Plastic / capped air | 68.92740 / 79.65751 cm³ | 68.92740 / 79.65750 cm³ |
| Cutter | 2903.678 mm³, 69 088 triangles | 2903.677 mm³, 69 088 triangles |
| Hole at the bowl's floor | xw 0 to 17.791, y −8.108 to +8.243 | the same (to 5 µm) |
| Depth / under the bowl / over the roof | 1.3196 / 4.2179 / 2.0607 mm | the same |
| Gaps to the thumb holes, L / R | 1.46 / 10.00 mm | 1.46 / 10.00 mm |
| Cavity mode | 1.36015 × F6 | 1.36015 × F6 |
| Crease numbers, heights at the stations | | identical to three decimals |
| Checks | | the same results; three messages differ only in float noise (an angle 1.13° against 1.14°, `+0°` against `−0°`, and which hole is named where two tie at 0.00 mm) |

## Stage R: bare references for the moved hole

`round_hole_gap.py` finds the thumb holes on a bare body and calls "the dish" every place where a trial's outside differs from it
by more than 0.03 mm. With the hole moved, the bare body must have the same move: `s3-zR2`, `s3-zR4`, `s3-zR55` are `s3-oS1`
(round window, no bowl) with the left hole moved 2, 4 and 5.5 mm.

**All three fail `voicing_keepouts`, unexpected, exactly as `s3-oS1`'s own record does:** with no bowl, the 6 mm thumb face stands
inside the 45° flare from the window's rim (1085 to 1094 surface points, 7.2 mm high). They are measuring references only, never
candidates. Otherwise as every body.

The template move goes almost straight across the jet in the voicing frame (`ds` −2 / −4 / −5.5 → y −2.02 / −4.07 / −5.62 mm, xw
−0.04 / −0.09 / −0.13 mm).

## The left thumb hole at each step

The same at every step of B and C (the hole depends only on `ds`):

| `ds` | Bare reference | Centre in the voicing frame (outside, in plan) | Radius at the outside | Diameter / chimney wall | To the window / ramp / block | `ergo_thumbs` (ok +4 to +10) | Capped air |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 0 (`s3-yH7`, `s3-zA1`) | `s3-oS1` | xw 12.75, y −21.55 | 5.47 mm | 11.83 / 6.01 mm | 12.9 / 3.4 / 3.0 mm | +9.8 | −0.43 % |
| −2 | `s3-zR2` | xw 12.71, y −23.57 | 5.48 mm | 11.83 / 6.01 mm | 14.8 / 5.4 / 5.0 mm | +7.8 | −0.30 % |
| −4 | `s3-zR4` | xw 12.66, y −25.62 | 5.48 mm | 11.83 / 6.01 mm | 16.7 / 7.4 / 7.1 mm | +5.9 | −0.17 % |
| −5.5 | `s3-zR55` | xw 12.62, y −27.17 | 5.48 mm | 11.83 / 6.01 mm | 18.2 / 9.0 / 8.6 mm | +4.5 | −0.09 % |

- **Pitch:** the hole keeps its wall (6.01 mm: the thumb face is 6 mm all over where it moves) and its diameter (11.83 mm, sized by
  the add-on for that wall). In the lumped model the place does not enter the pitch, so the kernel's hole is the same at every step.
  The 6 mm chimney is still unmeasured by any print (`shell_hole_walls` warns, as on `s3-yH7`).
- **Pad limit:** `hole_limits[nominal]` L thumb 13.06 mm at every step (unchanged).
- **Cavity mode:** 1.36 × F6 at every step (1.3597 to 1.3601).
- **Capped air** moves toward zero as the hole moves (−0.43 → −0.09 %, limit 0.5 %).
- **Hand:** `ergo_thumbs` passes at every step; at −5.5 mm it is 0.5 mm from the limit.
- **Voicing:** `hole_to_voicing` passes at every step (at least 10 mm); nothing of the bowl on the skin at the hole's rim
  (`shell_hole_rims` 0.06 mm at most, on the right hole).
- **Sideways:** no step limits the left thumb's sideways offset (`hole_layout` lists only R index and L index, as on `s3-yH7`).

**`ergo_rest_space` warns at −5.5 mm** (`s3-zR55`, `s3-zB55`, `s3-zC55`): "the bulb end is 14.0 mm too short: −4.0 mm past the
L pinky hole edge". I checked it on the mesh: the check cuts the body by a vertical plane through the L pinky's centre along the
hand axis and walks from that centre toward the bulb until the first break in the solid. At −5.5 mm the thumb hole (centre 4.5 mm
toward the tail from the pinky, 1.3 mm off the plane, 11.8 mm across) opens the far wall at the pinky's own station, so the walk
stops at once (reach 0.0). The body still reaches 18.77 mm toward the bulb from the pinky's centre, as at every other step (land
14.8 mm). Reported as it came out; my reading is that this is how the check measures, not a loss of land. At −4 mm the thumb
hole's edge only touches that station and the check passes.

## Stage B: the hole moved, the bowl as `s3-yH7`

The cutter, the bowl and every number of it are `s3-yH7`'s exactly on all three (cutter 2903.7 mm³, depth 1.32, 4.22 under, 2.06 over
the roof, hole xw 0 to 17.79, the heights at every station, every crease number). Only the hole and the gap to it change.

| Trial | `ds` | Gaps L / R (measured against the bare body with the same move) | Plastic | Extra warning |
| --- | --- | --- | --- | --- |
| `s3-zA1` | 0 | 1.46 / 10.00 mm | 68.927 cm³ | none |
| `s3-zB2` | −2 | 3.45 / 10.00 mm | 68.927 cm³ | none |
| `s3-zB4` | −4 | 5.49 / 10.00 mm | 68.927 cm³ | none |
| `s3-zB55` | −5.5 | 7.05 / 10.00 mm | 68.927 cm³ | `ergo_rest_space` (above) |

All pass (no unexpected failure).

**The pictures at the left hole:** the bowl reads exactly as `s3-yH7`. A strip of plain thumb face opens between the bowl's soft
outer edge and the hole, 3.5, 5.5 and 7.1 mm wide; in the matte and glossy face views the bowl becomes a round island on the plain
face, the left hole sliding off to the side (at −5.5 mm it is almost out of the glossy frame). The three-quarter view from the bulb
side shows the hole's rim untouched by the bowl at every step. The close thumb-face crop (`_thumbclose`) cuts the left hole off at
its edge even on `s3-zA1`, so the sheets add the full thumb-face view.

## Stage C: the hole moved, the bowl widened with it

The half-width `b` is refitted so the dish stays about 1.5 mm from the moved hole; `a` 12, `xc` 10 (far rim at xw 22), the flow, the
rim and the depth settings are `s3-yH7`'s. The bowl stays centred and symmetric, so its right side widens by the same amount.

**The fit:**
1. `b4_fit_side.py --ref s3-zR<step>` for an outline gap of 1.82 mm (on `s3-yH7` the dish reaches 0.32 mm past its outline toward the
   left hole: outline 1.78, measured 1.46): b 16.50 / 18.55 / 20.11.
2. Cutter previews (`b4_preview.py`, `b4_preview_gap.py --ref`): 1.53 / 1.64 / 1.76 mm. The dish reaches less far past a wider
   outline. Corrected about 1:1 (one wrong-way try, b 16.41 / 18.35 / 19.79, read 1.61 / 1.84 / 2.06 and showed the slope) to
   b 16.59 / 18.75 / 20.45: previews 1.48 / 1.51 / 1.40 mm.
3. Built and measured: **1.61 / 1.71 / 1.60 mm.** Here the preview read 0.13 to 0.20 mm low (0.06 on `s3-zA1`; the prompt says 0.03 to
   0.15). `s3-zC4` was 0.21 mm over 1.5, outside the 0.2 mm allowed: built again as **`s3-zC4b`** (b 18.96): **1.52 mm.**
   `s3-zC4` is kept as built.

| Trial | b | Outline (along the body × jet) | Gaps L / R | Flow out: tip / upper edge / tail side / bulb side | Rim's roll at the sides (from the hole's edge) | Depth | Under / roof | Hole y at the floor | Plastic / cutter |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `s3-zA1` (= `s3-yH7`) | 14.53 | 29.1 × 24 | 1.46 / 10.00 | 2.3 / 1.1 / 3.4 / 3.5 | 3.7 → 7.8, 3.8 → 7.9 | 1.32 | 4.22 / 2.06 | −8.11 / +8.24 | 68.927 / 2903.7 |
| `s3-zC2` | 16.59 | 33.2 × 24 | 1.61 / 8.25 | 2.3 / 1.1 / 4.7 / 4.8 | 5.0 → 10.1, 5.1 → 10.2 | 1.54 | 4.20 / 2.03 | −7.83 / +7.94 | 68.867 / 3208.6 |
| `s3-zC4` | 18.75 | 37.5 × 24 | 1.71 / 6.44 | 2.3 / 1.1 / 6.0 / 6.0 | 6.3 → 12.4, 6.3 → 12.5 | 1.66 | 4.18 / 2.01 | −7.68 / +7.76 | 68.804 / 3538.3 |
| `s3-zC4b` | 18.96 | 37.9 × 24 | **1.52** / 6.35 | 2.3 / 1.1 / 6.1 / 6.1 | 6.4 → 12.7, 6.4 → 12.7 | 1.66 | 4.18 / 2.00 | −7.67 / +7.75 | 68.798 / 3571.0 |
| `s3-zC55` | 20.45 | 40.9 × 24 | 1.60 / 5.10 | 2.3 / 1.1 / 7.0 / 7.0 | 7.7 → 14.2, 7.7 → 14.2 | 1.71 | 4.17 / 1.98 | −7.61 / +7.68 | 68.755 / 3806.8 |

The rim's roll at the tip (2.6 → 5.7 mm) and the upper edge (1.4 → 3.5 mm) is `s3-yH7`'s on every C body: only the sides change.
The far rim and the upper edge do not move; the rule's ramp is exact for 6.55 mm beyond the lip on all.

| | Bowl p99 | Band beside the hole p99 (max) | Rim p99 | Rim by sector p99: far (0–30°) / sides (60–120°) / upper corners (120–150°, 210–240°) | Hole edge at the sides | Across at the window's centre, 8 / 12 / 16 mm |
| --- | --- | --- | --- | --- | --- | --- |
| `s3-zA1` | 4.49° | 4.82° (8.5°) | 8.4° | 1.6 / 1.4–1.7 / 4.4, 4.2 | 4.48 mm | 4.56 / 5.00 / 4.85 |
| `s3-zC2` | 4.35° | 5.14° (11.0°) | 8.1° | 1.6 / 1.6–1.8 / 4.5, 4.3 | 4.28 mm | 4.42 / 4.77 / 4.85 |
| `s3-zC4b` | 3.97° | 5.75° (10.5°) | 7.6° | 1.7 / 1.6–2.0 / 4.8, 4.8 | 4.16 mm | 4.32 / 4.54 / 4.75 |
| `s3-zC55` | 4.18° | 6.09° (9.5°) | 7.5° | 1.7 / 1.7–2.1 / 5.2, 5.9 | 4.11 mm | 4.28 / 4.43 / 4.62 |

(The sectors toward the neck, 150° to 210°, read 29° to 36° on every body: the neck's own coarse facets at its foot, as on `s3-yH7`.)

All C bodies pass (no unexpected failure); `s3-zC55` adds the `ergo_rest_space` warning of −5.5 mm. The right gap shrinks as the
bowl widens but stays far over the owner's 1 mm (8.25 / 6.35 / 5.10).

**The pictures:** a wider bowl is wider and flatter across: the outside at the sides is up to 0.6 mm lower, the hole's sides start
0.2 to 0.4 mm lower, and the soft flow runs out toward both thumb holes. `s3-zC2` still reads as `s3-yH7`, a little wider. `s3-zC4b`
and `s3-zC55` read as a broad oval, 1.6 and 1.7 times wider than long; in the glossy face view their upper corners beside the neck
show a little more ripple in the highlight than `s3-yH7` (the upper-corner sectors 4.8° to 5.9° against 4.4°). At the left hole the
dish ends about 1.5 mm from its rim, as on `s3-yH7`; nothing of it on the hole's rim.

## Stage D: not built

The prompt allows one diagonal move only if B or C shows a problem a sideways part could fix: the hole near the face's edge
(`SIDE_LIMIT` 0.35 of the half section) or the hole's chimney wall. Neither shows: no step limits the left thumb's sideways offset
(`hole_layout`), and the chimney is 6.01 mm at every step, the thumb face being 6 mm all over the hole's path, so a sideways part
would not change it. The one new flag, `ergo_rest_space` at −5.5 mm, comes from how the check cuts through the thumb hole; moving
the hole sideways to satisfy it would be fitting the body to a measurement, not fixing it.

## The best two of B and of C, and my pick

**My pick (the owner picks): `s3-zB4`, stage B, `ds` −4 mm.** Why: the owner chose `s3-yH7` as built and said "keep it centered,
you can try moving the left thumb hole farther"; stage B moves only the hole and keeps every number of the chosen bowl. At −4 mm
the thumb gets 5.5 mm of plain face before the bowl's edge, `ergo_thumbs` sits mid-band (+5.9 mm, 1.9 mm from the limit), the
capped air comes nearer zero (−0.17 %), and no check changes. −5.5 mm takes the thumb to 0.5 mm from the `ergo_thumbs` limit and
trips `ergo_rest_space` (as measured); −2 mm leaves 3.5 mm. **Against it:** the owner's earlier note "the outer dish keep it 1mm or
2 mm await from the thumb holes"; if that is meant for any place of the hole, stage C is the answer (`s3-zC2` or `s3-zC4b`).

| | `s3-zB4` (my pick) | `s3-zB2` | `s3-zC2` | `s3-zC4b` |
| --- | --- | --- | --- | --- |
| Left hole moved | 4 mm toward the bulb | 2 mm | 2 mm | 4 mm |
| Bowl | `s3-yH7`'s, 29.1 × 24 mm | `s3-yH7`'s | widened: 33.2 × 24 mm (b 16.59) | widened: 37.9 × 24 mm (b 18.96) |
| Gaps L / R | 5.49 / 10.00 mm | 3.45 / 10.00 mm | 1.61 / 8.25 mm | 1.52 / 6.35 mm |
| Hole to the window | 16.7 mm | 14.8 mm | 14.8 mm | 16.7 mm |
| `ergo_thumbs` | +5.9 mm | +7.8 mm | +7.8 mm | +5.9 mm |
| Capped air / cavity | −0.17 % / 1.36 × F6 | −0.30 % / 1.36 | −0.30 % / 1.36 | −0.17 % / 1.36 |
| Depth | 1.32 mm | 1.32 mm | 1.54 mm | 1.66 mm |
| Flow at the sides | 3.4–3.5 mm | 3.4–3.5 mm | 4.7–4.8 mm | 6.1 mm |
| Band p99 | 4.82° | 4.82° | 5.14° | 5.75° |
| Checks | as `s3-yH7` | as `s3-yH7` | as `s3-yH7` | as `s3-yH7` |

**What each still shows:**
- all four: the wedge below the hole (the rule's ramp, kept exactly); the neck's own coarse facets at its foot; the faint shadow at
  the hole's upper corners; the 6 mm chimney of both thumb holes, unmeasured by any print;
- `s3-zB4`, `s3-zB2`: the bowl is `s3-yH7`'s; a strip of plain thumb face (5.5 / 3.5 mm) between it and the moved hole, so the bowl
  no longer follows the left hole as the owner's 1 to 2 mm note asked;
- `s3-zC2`: a little wider and flatter across than `s3-yH7`, the flow at the sides 1.3 mm longer;
- `s3-zC4b`: a broad oval; the flow at the sides 6.1 mm; a little more ripple at the upper corners beside the neck; the right hole
  6.4 mm from the dish.

## Checks that failed

- Every body: `hole_limits[print]` and `hole_limits[nominal]` (expected, as every body of this series).
- `s3-zR2`, `s3-zR4`, `s3-zR55` (bare references): **`voicing_keepouts`, unexpected**, as `s3-oS1`'s own record.
- Warnings: `shell_hole_walls`, `ergo_finger_pitch`, `ergo_hole_lean_side` on every body; **`ergo_rest_space` on `s3-zR55`,
  `s3-zB55`, `s3-zC55`** (see "The left thumb hole at each step").
- `s3-zC4`: built and passing, but its gap (1.71 mm) was 0.21 mm off the target; refitted as `s3-zC4b`.
- The first launch of seven bodies failed on Blender 5.2 before `machine_compat.py` (no body was built); all were built again.
  All 11 were then rebuilt on Blender 5.1.2 with no failure.
- Nothing refused by the cutter. No other build failed.

**Built: 11 bodies** (`s3-zA1`; `s3-zR2`, `s3-zR4`, `s3-zR55`; `s3-zB2`, `s3-zB4`, `s3-zB55`; `s3-zC2`, `s3-zC4`, `s3-zC4b`,
`s3-zC55`; and no stage D). Marked departures: the round window (new hash) and the rounded walls on every bowl body; the left
thumb hole moved (ergonomic change) on every body but `s3-zA1`. No new voicing hash beyond the round window's.

## Decisions left to the owner

1. **How far the left thumb hole moves:** 2, 4 or 5.5 mm toward the bulb, or not at all.
2. **Whether the bowl widens with it** (stage C: the dish keeps 1.5 mm from the hole and grows to 33 to 41 mm across) or stays as
   `s3-yH7` (stage B: plain face between the dish and the hole).
3. Carried over: the 6 mm chimney of the thumb holes is unmeasured; whether `ergo_rest_space` should look past a thumb hole on the
   far wall is a question for the add-on's check, not settled here.

No print is proposed.

Sheets: `sheet_s3_round_h7_A_C.png` (A, then B beside C by step) and `sheet_s3_round_h7_best.png` (`sheet_series3.py --h7`, from
`morning_sheets.json`; notes in `night_grids/h7_notes.json`).

**How to rebuild** (from the worktree's root, on this Mac):

    bash Analizes_ocarinas/Low_voicing/round_h7_run.sh s3-zA1 s3-zB4         # 3 at a time; BL (Blender 5.1.2) and PY at the top of the script
    PYTHONIOENCODING=utf-8 ~/Applications/Blender-5.1.2.app/Contents/MacOS/Blender -b --factory-startup --python Analizes_ocarinas/Low_voicing/round_wide_grid.py -- s3-zR4 s3-zB4
    ~/.venvs/ocarina/bin/python Analizes_ocarinas/Low_voicing/round_hole_gap.py --ref s3-zR4 s3-zB4     # holes of the bare body with the same move
    ~/.venvs/ocarina/bin/python Analizes_ocarinas/Low_voicing/b4_gaps.py --ref s3-zR4 s3-zB4
    PYTHONIOENCODING=utf-8 ~/Applications/Blender-5.1.2.app/Contents/MacOS/Blender -b --factory-startup --python Analizes_ocarinas/Low_voicing/b4_preview.py -- s3-zC4b
    ~/.venvs/ocarina/bin/python Analizes_ocarinas/Low_voicing/b4_preview_gap.py --ref s3-zR4 s3-zC4b
    ~/.venvs/ocarina/bin/python Analizes_ocarinas/Low_voicing/sheet_series3.py --h7
