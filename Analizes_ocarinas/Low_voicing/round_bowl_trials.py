"""Round bowl run (2026-11-25; group `bowl`, trials s3-x*): the round window (soft length, tip radius 1.0, hash
5f3adc096c76) in a round, soft bowl, after the owner's photo of a blue ceramic ocarina:

    "target this voicing bowl shape like in the pictured ones, here is a multi angle view"

Runner on top of morning_trials.py (same pictures and records), as morning_trials.py sits on night_trials.py:

    PYTHONIOENCODING=utf-8 blender -b --factory-startup --python Analizes_ocarinas/Low_voicing/round_bowl_trials.py -- --only P4:s3-xA1
    bash Analizes_ocarinas/Low_voicing/round_run.sh s3-xA1 s3-xB1 ...      (3 at a time, then night_views.py and round_views.py)

Families (Round_bowl_log.md):
    A  the reference: s3-oS3 built again, for the photo-matched views
    B  the one cutter (night_dish._bowl_cut) retuned to the photo: round outline, short round-over, rolled rim
    C  a straight window and a second solid (night_dish._prism_bowl_cut, then round_dish's ray cutter): NEW WINDOW SHAPE,
       NAMED TEST of the 4 mm rule (2 mm beside the window)
    D  one analytic bowl through the labium (round_dish, mode `rays`, profile `analytic`)
    E  the bowl pressed into the wall (round_dish.rskin: the thickness field), only the straight window cut
    F  the rolled rim (the ray cutter's quintic shoulder, or a rolling ball on a ring)
    G  a rim that stands proud (plastic added in a ring through the thickness field)
    H  depth (less plastic under the bowl, a local pad, the 7 mm face)
    I  size, place and the thumb holes
    J  own ideas: the lofted ray cutter (one profile per ray, no height field for the bowl), ...
Every trial: the round window is a NEW VOICING HASH against the rule of 2026-11-17 (soft length: a shorter cut-up, a different
voice), unprinted.
"""
from __future__ import annotations

import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import morning_trials as mt  # noqa: E402  (the morning's trials, hooks and helpers)
import round_dish  # noqa: E402  (the new cutter modes and the thickness-field bowl)

round_dish.install()
nt, s3, body, SK = mt.nt, mt.s3, mt.body, mt.SK
soft, ub, pbn, pbowl = mt.soft, mt.ub, mt.pbn, mt.pbowl
SUB = mt.SUB


def addr(name, family, what, over, par=None):
    """A trial of the round bowl run: always the round window (soft length, tip radius 1.0)."""
    s3.TRIALS[name] = ("bowl", f"[{family}] {what}", over, dict(nt.LONG57, **soft(), **(par or {})), nt.P4)


# ---------------------------------------------------------------- round 1
addr("s3-xA1", "A", "REFERENCE: s3-oS3 built again (round window, the morning's bowl of s3-mU2: 25 x 32 mm, round-over 2 mm down and 7 mm out)",
     body(night_skin=SK, night_cut=ub()))

# B: the one cutter. Round outlines, the window in the upper half (top 2 mm above the upper edge), a short round-over, a rolled rim.
addr("s3-xB1", "B", "one cutter, ROUND 26 x 26 mm (top 2 mm above the upper edge), short round-over (0.8 mm down, 2.5 mm out), rim rounded 3 mm",
     body(night_skin=SK, night_cut=ub(a=13.0, xc=11.0, b=13.0, lip=0.8, lip_out=2.5, rim_round=3.0)))
addr("s3-xB2", "B", "one cutter, 24 x 27 mm, shorter round-over still (0.6 mm down, 1.5 mm out), rim rounded 4 mm",
     body(night_skin=SK, night_cut=ub(a=12.0, xc=10.0, b=13.5, lip=0.6, lip_out=1.5, rim_round=4.0)))
addr("s3-xB3", "B", "one cutter, 26 x 30 mm, round-over 1.2 mm down and 4 mm out, rim rounded 2.5 mm, softer rim profile (q 1.5), 2.0 mm deep",
     body(night_skin=SK, night_cut=ub(a=13.0, xc=11.0, b=15.0, lip=1.2, lip_out=4.0, rim_round=2.5, q=1.5, D=2.0)))

# C: the straight window and a second solid, on the round window (s3-oP3's base with a round outline in place of the contour)
addr("s3-xC1", "C", "STRAIGHT WINDOW + second solid, ROUND 26 x 26 mm, 3 mm deep, level ramp with the labium floor, 2 mm floor across the bowl: NEW WINDOW SHAPE, NAMED TEST (2 mm beside the window)",
     body(night_skin=SK, night_cut=pbn(a=13.0, xc=11.0, b=13.0, D=3.0, labium_floor=True, near_r=9.0)))
addr("s3-xC2", "C", "s3-xC1 with the second solid on a 0.12 mm grid (0.25): does the saw-toothed rim go? NEW WINDOW SHAPE, NAMED TEST (2 mm beside the window)",
     body(night_skin=SK, night_cut=pbn(a=13.0, xc=11.0, b=13.0, D=3.0, labium_floor=True, near_r=9.0, grid=0.12)))

# ---------------------------------------------------------------- round 2: the ray cutter (round_dish._ray_cut): the window a straight
# prism of the rule's outline, the bowl one surface sampled along rays from the window's centre (no grid solid: s3-xC1's rim
# showed the grid). Marks in every one: NEW WINDOW SHAPE (straight walls, the hash does not see it); NAMED TEST of the 4 mm rule
# (2 mm of plastic beside the window, within near_r of it).
MK = "NEW WINDOW SHAPE, NAMED TEST (2 mm beside the window): "
RB = dict(a=13.0, xc=11.0, b=13.0, D=3.0, p=2.0, q=1.0, prof="pow", rim_w=3.0, under=4.0, under_near=2.0, near_r=9.0, hole_round=0.4,
          s_end=4.5, s_up=3.0, s_dn=5.0, sig_y=3.5, v_tip=False, labium_floor=True, sig=2.5, sig_rim=0.4, roof=1.6, c_out=0.03, ext=3.0)


def rays(**more):
    return dict(rays=dict(RB, **more), eps=0.3)


addr("s3-xC3", "C", MK + "RAY CUTTER, round 26 x 26 mm, 3 mm deep (paraboloid, crisp rim), level ramp with the labium floor, hole edge rounded 0.4 mm",
     body(night_skin=SK, night_cut=rays()))
addr("s3-xF1", "F", MK + "s3-xC3 with the ROLLED RIM: a quintic shoulder over the last 3 mm, ending level with the outside (no jump of slope or curvature)",
     body(night_skin=SK, night_cut=rays(prof="shoulder", rim_w=3.0)))
addr("s3-xF2", "F", MK + "s3-xC3 with a 5 mm rolled shoulder", body(night_skin=SK, night_cut=rays(prof="shoulder", rim_w=5.0)))
addr("s3-xC4", "C", MK + "ray cutter at the photo's proportions: 21 along the jet x 25 mm (top 2 mm above the upper edge, window centre at 0.31), 2.6 mm deep, rolled rim 3 mm",
     body(night_skin=SK, night_cut=rays(a=10.5, xc=8.5, b=12.5, D=2.6, prof="shoulder", rim_w=3.0)))
addr("s3-xC5", "C", MK + "s3-xF1 with the ramp's correction wider and longer (bell 5 mm, fading over 8 mm downstream): the ramp to read as the floor",
     body(night_skin=SK, night_cut=rays(prof="shoulder", rim_w=3.0, sig_y=5.0, s_dn=8.0)))
addr("s3-xC6", "C", MK + "s3-xF1 shallower: 2.2 mm deep (the floor beside the window stays on the 2 mm floor less often)",
     body(night_skin=SK, night_cut=rays(prof="shoulder", rim_w=3.0, D=2.2)))

# ---------------------------------------------------------------- round 3: the labium floor brought in smoothly across the core
# (plane within 0.3 mm of the middle line, the floor in full from 0.85 mm: the step at 1 mm was a groove, and read 0.05 mm under
# the bare body's labium at its edge); the thickness-field bowl (E); a crest (G); deeper (H)
F3 = dict(prof="shoulder", rim_w=5.0, core_in=0.3, core_out=0.85)
REF3 = [30.0, 24.0, 18.0]


def rays3(**more):
    return rays(**dict(F3, **more))


addr("s3-xF3", "F", MK + "s3-xF2 (rolled rim 5 mm) with the labium floor brought in smoothly across the core (no step at 1 mm)",
     body(night_skin=SK, night_cut=rays3()))
addr("s3-xC7", "C", MK + "s3-xF3 tilted: 3.2 mm deep, deeper toward the lip's side and shallower toward the neck (tilt 0.25), so the ramp's trough meets the floor",
     body(night_skin=SK, night_cut=rays3(D=3.2, tilt=0.25)))
addr("s3-xC8", "C", MK + "s3-xF3 with the ramp's correction wider (bell 4.5 mm), fading over 1.5 mm upstream (3) and 7 mm downstream (5)",
     body(night_skin=SK, night_cut=rays3(sig_y=4.5, s_up=1.5, s_dn=7.0)))
addr("s3-xE1", "E", "NEW WINDOW SHAPE, NAMED TEST (2 mm beside the window): the bowl PRESSED INTO THE WALL (thickness field): round 26 x 26 mm, 3 mm deep, rolled rim 5 mm, the lip's zone of the skin placed on the rule's plane; the cutter only makes the straight hole (rounded 0.4 mm); skin mesh refined 3 times within 18 mm",
     body(night_skin=dict(refine=REF3, rdish=dict(a=13.0, xc=11.0, b=13.0, D=3.0, prof="shoulder", rim_w=5.0, under=4.0, under_near=2.0, near_r=9.0,
                                                  ramp=True, labium_floor=True, c_grid="s3-xC3")),
          night_cut=rays(a=7.0, b=7.0, xc=4.445, skin_only=True, hole_round=0.4, n_bowl=10)))
addr("s3-xG1", "G", "FAULTY BUILD (the crest also added plastic on the deck side, fixed in s3-xG2): " + MK + "s3-xF3 with a PROUD RIM: a crest 0.5 mm high and 4 mm wide, its top 1 mm outside the rim, full away from the neck and fading toward it (thickness field)",
     body(night_skin=dict(refine=nt.REF26, crest=dict(h=0.5, w=4.0, off=1.0, a=13.0, b=13.0, xc=11.0, neck_fade=0.6)), night_cut=rays3()))
addr("s3-xH1", "H", MK + "s3-xF3 deeper: 3.8 mm (the floor beside the window then sits on the named 2 mm floor)",
     body(night_skin=SK, night_cut=rays3(D=3.8)))

# ---------------------------------------------------------------- round 4: the skin limited to the thumb face (xE1 built again: its first
# build failed, the skin folded on the deck side); the crest again (xG2); a denser, deeper, conical floor; size and place (I)
DENSE_R = dict(n_bowl=110, seg=0.10)
addr("s3-xG2", "G", MK + "s3-xF3 with a PROUD RIM: a crest 0.5 mm high and 4 mm wide, its top 1 mm outside the rim, full away from the neck and fading toward it (thickness field, thumb face only)",
     body(night_skin=dict(refine=nt.REF26, crest=dict(h=0.5, w=4.0, off=1.0, a=13.0, b=13.0, xc=11.0, neck_fade=0.6)), night_cut=rays3()))
addr("s3-xF4", "F", MK + "s3-xF3 deeper at the window and conical (3.6 mm, p 1.6), the rays sampled twice as densely (110 rings, outline every 0.1 mm)",
     body(night_skin=SK, night_cut=rays3(D=3.6, p=1.6, **DENSE_R)))
addr("s3-xI1", "I", MK + "s3-xF4 shorter downstream: 23 along the jet x 26 mm (the far rim on the body's crest, window centre at 0.28)",
     body(night_skin=SK, night_cut=rays3(D=3.6, p=1.6, a=11.5, xc=9.5, **DENSE_R)))
addr("s3-xI2", "I", MK + "s3-xF4 with the top 3.5 mm above the window's upper edge (27.5 x 26 mm, window centre at 0.29); the neck's own mesh is not refined",
     body(night_skin=SK, night_cut=rays3(D=3.6, p=1.6, a=13.75, xc=10.25, **DENSE_R)))

# ---------------------------------------------------------------- round 5: s3-xF4 failed `topology` (20 zero-length edges: the pure cosine
# ring spacing at 110 rings); the spacing now mixes even and cosine steps. Around s3-xI1 (23 x 26 mm, the far rim on the body's crest)
I1 = dict(D=3.6, p=1.6, a=11.5, xc=9.5, **DENSE_R)
CR = dict(off=1.0, a=11.5, b=13.0, xc=9.5, neck_fade=0.6)
addr("s3-xF5", "F", MK + "s3-xF4 built again with the mixed ring spacing (s3-xF4 failed topology: zero-length edges)",
     body(night_skin=SK, night_cut=rays3(D=3.6, p=1.6, **DENSE_R)))
addr("s3-xG3", "G", MK + "s3-xI1 with a PROUD RIM: crest 0.5 mm high, 4 mm wide, top 1 mm outside the rim, full away from the neck (thickness field)",
     body(night_skin=dict(refine=nt.REF26, crest=dict(CR, h=0.5, w=4.0)), night_cut=rays3(**I1)))
addr("s3-xG4", "G", MK + "s3-xI1 with a taller, wider crest: 0.8 mm high, 5 mm wide",
     body(night_skin=dict(refine=nt.REF26, crest=dict(CR, h=0.8, w=5.0)), night_cut=rays3(**I1)))
addr("s3-xH2", "H", MK + "s3-xI1 on a LOCAL PAD: the thumb face 1 mm thicker under the bowl's rim (7 mm there), 7 mm wide, all round but fading toward the neck",
     body(night_skin=dict(refine=nt.REF26, pad=dict(CR, h=1.0, w=7.0, off=-0.5, neck_fade=1.0)), night_cut=rays3(**I1)))
addr("s3-xJ1", "J", "FLAWED MESH (a 0.25 mm step at the rim, fixed in s3-xJ3): " + MK + "s3-xI1's outline with the rim from ONE NUMBER: the paraboloid run on past the rim and joined to the outside by a smooth minimum (blend 1.0 mm), as a signed-distance union",
     body(night_skin=SK, night_cut=rays3(**dict(I1, prof="smin", k_rim=1.0))))
addr("s3-xJ2", "J", MK + "s3-xI1's outline as a LOFT, one profile curve per ray (no bowl field): the hole's rim at 2.6 mm (raised to the windway roof at the upper edge), nearly level there, a quintic to the outside, tangent to it at the rim",
     body(night_skin=SK, night_cut=rays3(**dict(I1, prof="loft", hole_z=2.6, hole_slope=0.1))))
addr("s3-xE2", "E", "NEW WINDOW SHAPE, NAMED TEST (2 mm beside the window): s3-xE1's bowl pressed into the wall, and a small ray cutter (18 x 18 mm, 1 mm deep, rolled rim 3 mm) to carve the voicing's block and the ramp inside it",
     body(night_skin=dict(refine=REF3, rdish=dict(a=13.0, xc=11.0, b=13.0, D=3.0, prof="shoulder", rim_w=5.0, under=4.0, under_near=2.0, near_r=9.0,
                                                  ramp=True, labium_floor=True, c_grid="s3-xC3")),
          night_cut=rays3(a=9.0, b=9.0, xc=7.0, D=1.0, rim_w=3.0)))

# ---------------------------------------------------------------- round 6: B's best rim (and its end), the rule's V, the bowl's size,
# a thumb hole at the rim (marked), the 7 mm face and 3 mm under the bowl (named), a narrower roll
addr("s3-xB4", "B", "one cutter, the best rim it can give: round 26 x 26 mm, the long flow (2.5 mm down, 9 mm out), rim rounded 5 mm, q 1.5, 2.2 mm deep",
     body(night_skin=SK, night_cut=ub(a=13.0, xc=11.0, b=13.0, lip=2.5, lip_out=9.0, rim_round=5.0, q=1.5, D=2.2)))
addr("s3-xC9", "C", MK + "s3-xI1 with the rule's V kept as the ramp (v_tip): no level ramp, so no labium floor needed beside the tip",
     body(night_skin=SK, night_cut=rays3(**dict(I1, v_tip=True))))
addr("s3-xI3", "I", MK + "s3-xI1 smaller: 22 x 22 mm (top 2 mm above the upper edge, window centre at 0.29)",
     body(night_skin=SK, night_cut=rays3(**dict(I1, a=11.0, xc=9.0, b=11.0))))
addr("s3-xI4", "I", MK + "s3-xI1 larger: 26 along the jet x 30 mm", body(night_skin=SK, night_cut=rays3(**dict(I1, a=13.0, xc=11.0, b=15.0))))
addr("s3-xI5", "I", MK + "s3-xI1 with the RIGHT THUMB HOLE MOVED 4 mm toward the window, to sit at the rim as the photo (an ERGONOMIC CHANGE)",
     body(night_skin=SK, night_cut=rays3(**I1), night_thumbs={"R_thumb": (-4.0, 0.0)}))
addr("s3-xH3", "H", MK + "s3-xI1 on the whole 7 mm thumb face, 4.2 mm deep: for the look only (every 7 mm body fails volume_capped_air)",
     body(back=3.0, night_skin=SK, night_cut=rays3(**dict(I1, D=4.2))))
addr("s3-xH4", "H", MK + "s3-xI1 4.2 mm deep with 3 mm of plastic under the bowl away from the window: NAMED TEST of 3 mm under the dish (rule 4 mm)",
     body(night_skin=SK, night_cut=rays3(**dict(I1, D=4.2, under=3.0))))
addr("s3-xF6", "F", MK + "s3-xI1 with a narrower roll: 3.5 mm", body(night_skin=SK, night_cut=rays3(**dict(I1, rim_w=3.5))))

addr("s3-xJ3", "J", MK + "s3-xJ1 built again with the mesh run out to where the smooth minimum ends (s3-xJ1 left a 0.25 mm step at the outline), blend 1.5 mm",
     body(night_skin=SK, night_cut=rays3(**dict(I1, prof="smin", k_rim=1.5))))

# ---------------------------------------------------------------- round 7: around s3-xG3 (the closest so far): a shallower hole, the crest
# lighter or right at the rim, and the best guess together
addr("s3-xG5", "G", MK + "s3-xG3 with a shallower hole: 2.6 mm of plastic beside the window (2.0), 3.2 mm deep (3.6)",
     body(night_skin=dict(refine=nt.REF26, crest=dict(CR, h=0.5, w=4.0)), night_cut=rays3(**dict(I1, D=3.2, under_near=2.6))))
addr("s3-xG6", "G", MK + "s3-xI1 with a lighter crest, 0.35 mm high and 4.5 mm wide, fading to nothing further round toward the neck (fade 1.0)",
     body(night_skin=dict(refine=nt.REF26, crest=dict(CR, h=0.35, w=4.5, neck_fade=1.0)), night_cut=rays3(**I1)))
addr("s3-xG7", "G", MK + "s3-xI1 with the crest's top right on the rim (0.5 mm high, 4 mm wide): the bowl's own rim rises, rather than a crest outside it",
     body(night_skin=dict(refine=nt.REF26, crest=dict(CR, h=0.5, w=4.0, off=0.0)), night_cut=rays3(**I1)))
addr("s3-xG8", "G", MK + "together: s3-xG5's shallower hole (2.6 mm beside, 3.2 deep) with s3-xG6's lighter crest",
     body(night_skin=dict(refine=nt.REF26, crest=dict(CR, h=0.35, w=4.5, neck_fade=1.0)), night_cut=rays3(**dict(I1, D=3.2, under_near=2.6))))
addr("s3-xF7", "F", MK + "s3-xI1 with the hole's round 0.6 mm (0.4) and the labium floor's blend across the core 0.45 to 0.95 mm",
     body(night_skin=SK, night_cut=rays3(**dict(I1, hole_round=0.6, core_in=0.45, core_out=0.95))))

# ---------------------------------------------------------------- round 8, family K: the owner after the run: "the outer dish keep it 1mm or
# 2 mm away from the thumb holes, in the images it doesn't get to close". On the run's best the dish stops 4 mm (rim) or 1 mm
# (the crest's foot) from the left thumb hole and 9.4 to 12.6 mm from the right one (round_hole_gap.py). The template puts the
# right hole about 9 mm further out, so a bowl 1 to 2 mm from both is wider and shifted toward the tail (round_fit_holes.py:
# the outline's gap to the holes' edges; the finished dish reaches about 0.5 mm past its outline). xG8's depth and roll in all.
import json as _json
_TH = _json.loads((HERE / "night_grids" / "thumb_holes.json").read_text(encoding="utf-8"))
HOLES = [(h["centre_xw"], h["centre_y"], h["radius"]) for h in _TH.values()]
G8 = dict(I1, D=3.2, under_near=2.6)
SK36 = dict(refine=[36.0, 30.0])


def kcrest(a, b, xc, shift):
    return dict(SK36, crest=dict(h=0.35, w=4.5, off=1.0, a=a, b=b, xc=xc, shift=shift, neck_fade=1.0, holes=HOLES, hole_clear=1.0, hole_span=3.0))


KB = dict(a=11.5, xc=9.5)
addr("s3-xK1", "K", MK + "the dish 1.5 mm from BOTH thumb holes: 23 x 38.4 mm, shifted 4.8 mm toward the tail (outline 2.1 mm from the holes' edges); xG8's depth and roll, no crest; skin refined within 36 / 30 mm",
     body(night_skin=SK36, night_cut=rays3(**dict(G8, b=19.19, shift=4.84, **KB))))
addr("s3-xK2", "K", MK + "s3-xK1 with xG8's crest on the far rim, faded to nothing within 1 mm of the thumb holes",
     body(night_skin=kcrest(11.5, 19.19, 9.5, 4.84), night_cut=rays3(**dict(G8, b=19.19, shift=4.84, **KB))))
addr("s3-xK3", "K", MK + "s3-xK2 with the dish about 1.0 mm from both thumb holes (outline 1.6 mm: 23 x 39.5 mm, shifted 4.9 mm)",
     body(night_skin=kcrest(11.5, 19.76, 9.5, 4.89), night_cut=rays3(**dict(G8, b=19.76, shift=4.89, **KB))))
addr("s3-xK4", "K", MK + "s3-xK2 with the dish about 2.0 mm from both thumb holes (outline 2.6 mm: 23 x 37.3 mm, shifted 4.8 mm)",
     body(night_skin=kcrest(11.5, 18.63, 9.5, 4.79), night_cut=rays3(**dict(G8, b=18.63, shift=4.79, **KB))))
addr("s3-xK5", "K", MK + "the dish 1.5 mm from the LEFT thumb hole only, centred on the window: 23 x 28.6 mm, crest as s3-xK2 (the right hole stays about 10 mm off)",
     body(night_skin=kcrest(11.5, 14.30, 9.5, 0.0), night_cut=rays3(**dict(G8, b=14.30, **KB))))

# ---------------------------------------------------------------- round 9, family K: on the wide bowls the streak beside the hole at its
# widest point grew (the window's sides sit at 2.72 mm, its upper edge at 3.8); a plain rim ends about 1 mm inside its outline
addr("s3-xK6", "K", MK + "s3-xK3 with the floor beside the window held at 3.0 mm (2.6) and 3.0 mm deep (3.2), to soften the streak at the hole's widest points",
     body(night_skin=kcrest(11.5, 19.76, 9.5, 4.89), night_cut=rays3(**dict(G8, D=3.0, under_near=3.0, b=19.76, shift=4.89, **KB))))
addr("s3-xK7", "K", MK + "a PLAIN rolled rim (no crest) reaching about 1.5 mm from both thumb holes: outline 0.6 mm from the holes' edges, 23 x 41.8 mm, shifted 5.0 mm toward the tail",
     body(night_skin=SK36, night_cut=rays3(**dict(G8, b=20.92, shift=5.01, **KB))))

# ---------------------------------------------------------------- round 10 and later: below

s3.lv.TRIALS = {k: v[1:] for k, v in s3.TRIALS.items()}

if __name__ == "__main__":
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    s3.main(argv)
    sys.stdout.flush()
