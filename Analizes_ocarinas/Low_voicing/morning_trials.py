"""Batch 2 of the window dish (2026-11-25, morning; group `morning`, trials s3-m*), after the owner's notes on the night run:

    "P4 s3-nE8 looks promising, the fault is in what was pointed, with making 2 separate cuts leaves a second ring"
    "S3-nb23 is not that smooth and is lopsided, moving the thin holes may be needed but still it's not smooth beyond the
     lopsided effect"
    "S3-nE10 still shows a less noticeable crease however it's still there and the finish on the lower edges of the dish is
     noticeable rather than a unified concave elipse cut"
    "Let's now run further tests and include rounded top and cut above the edge"

The new cutter (night_dish._bowl_cut, night_cut key `bowl`): one concave bowl over the window face, the window a hole in it.
Runner on top of night_trials.py (same pictures and records):

    PYTHONIOENCODING=utf-8 blender -b --factory-startup --python Analizes_ocarinas/Low_voicing/morning_trials.py -- --only P4:s3-mH1

Families:
    R  references (a night trial rebuilt with one change)
    H  the bowl, the rule's window kept up to where the bowl meets it (the 4 mm under the bowl keeps it near the outer face)
    T  the same with the window's wall flowing into the bowl over a long round-over (the night's scoop, done as one bowl)
    J  the bowl lowered near the window: a NAMED TEST of a lower wall at the window (the window's walls above that height are
       the bowl's; the outline, the area, the lip and the start of the ramp are the rule's)
    K  how far the bowl reaches above the window's upper edge, and its top's shape
    S  the bowl's shape: depth, floor (p), rim (q, round), size, the hole's lip
    M  the left thumb hole moved (an ergonomic change) to make room for a longer bowl centred on the window
    G  the 7 mm thumb face (s3-nE8's depth) as one cut
"""
from __future__ import annotations

import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import night_trials as nt  # noqa: E402  (the night's hooks, pictures and trials)

s3 = nt.s3
body = nt.body
SK = dict(refine=nt.REF26)
SUB = 0.25                           # the add-on's rings subdivided to 0.25 mm at the outer face


def add(name, family, what, over):
    s3.TRIALS[name] = ("morning", f"[{family}] {what}", over, nt.LONG57, nt.P4)


BASE = dict(a=12.5, xc=10.5, b=16.0, D=1.8, p=2.0, q=1.0, lip=0.8)


def bowl(eps=0.3, **bw):
    return dict(bowl=dict(BASE, **bw), eps=eps, subdivide=SUB)


# ---------------------------------------------------------------- round 1
add("s3-mR1", "R", "s3-nE10 rebuilt with the add-on's rings subdivided to 0.25 mm at the outer face (the lip's flanks were one 4.2 mm facet)",
    body(night_skin=SK, night_cut=dict(oval=nt.oval(**dict(nt.SC, g2=True, g2_smooth=12)), eps=0.35, start=-0.4, subdivide=SUB)))
add("s3-mH1", "H", "one bowl 25 x 32 mm (xw -2 to 23, centred across the body), depth 1.8 mm, paraboloid, clear rim; hole edge rounded 0.8 mm; 2 mm above the upper edge",
    body(night_skin=SK, night_cut=bowl()))
add("s3-mH2", "H", "s3-mH1 with a crisper hole edge (0.4 mm)", body(night_skin=SK, night_cut=bowl(lip=0.4)))
add("s3-mT1", "T", "s3-mH1 with the window's wall flowing into the bowl: round-over 1.5 mm down the wall and 5 mm out over the bowl",
    body(night_skin=SK, night_cut=bowl(lip=1.5, lip_out=5.0)))
add("s3-mT2", "T", "s3-mH1 with a longer flow: 2 mm down the wall, 7 mm out", body(night_skin=SK, night_cut=bowl(lip=2.0, lip_out=7.0)))
add("s3-mJ1", "J", "s3-mH1 lowered 1.0 mm within 4 mm of the rule's opening at the outer face: NAMED TEST of a lower wall at the window and a shorter ramp",
    body(night_skin=SK, night_cut=bowl(drop=1.0, drop_r=4.0, drop_shape="ring")))
add("s3-mJ2", "J", "s3-mH1 lowered 1.6 mm within 5 mm of the rule's opening at the outer face: NAMED TEST of a lower wall at the window and a shorter ramp",
    body(night_skin=SK, night_cut=bowl(drop=1.6, drop_r=5.0, drop_shape="ring")))

# ---------------------------------------------------------------- round 2: from s3-mT2 (the window's wall flowing into one bowl)
TF = dict(lip=2.0, lip_out=7.0)


def tb(**more):
    return bowl(**dict(TF, **more))


add("s3-mT3", "T", "s3-mT2 with a longer flow still: 2.5 mm down the wall, 9 mm out", body(night_skin=SK, night_cut=tb(lip=2.5, lip_out=9.0)))
add("s3-mT4", "T", "s3-mT2 with a fuller round-over curve (control points 0.3 of the chord)", body(night_skin=SK, night_cut=tb(lip_c=0.3)))
add("s3-mK1", "K", "s3-mT2 with the bowl's top 3.5 mm above the window's upper edge (25.5 x 32 mm)", body(night_skin=SK, night_cut=tb(a=13.25, xc=9.75)))
add("s3-mK2", "K", "s3-mT2 with the bowl's top 5 mm above the window's upper edge (27 x 32 mm)", body(night_skin=SK, night_cut=tb(a=14.0, xc=9.0)))
add("s3-mS1", "S", "s3-mT2 with a softer rim: the rim's edge rounded over 1.2 mm", body(night_skin=SK, night_cut=tb(rim_round=1.2)))
add("s3-mS2", "S", "s3-mT2 with a flatter floor and steeper sides (p = 3)", body(night_skin=SK, night_cut=tb(p=3.0)))
add("s3-mS3", "S", "s3-mT2 deeper: 2.2 mm in the middle (the 4 mm under the bowl holds it where it must)", body(night_skin=SK, night_cut=tb(D=2.2)))
add("s3-mS4", "S", "s3-mT2 shallower: 1.3 mm in the middle", body(night_skin=SK, night_cut=tb(D=1.3)))
add("s3-mS5", "S", "s3-mT2 larger: 26 x 35 mm (xw -2.5 to 23.5)", body(night_skin=SK, night_cut=tb(a=13.0, xc=10.5, b=17.5)))
add("s3-mM1", "M", "s3-mT2 38 mm along the body, centred on the window, with the LEFT THUMB HOLE MOVED 3 mm toward the bulb (an ergonomic change)",
    body(night_skin=SK, night_cut=tb(b=19.0), night_thumbs={"L_thumb": (-3.0, 0.0)}))
add("s3-mJ3", "J", "s3-mT2 lowered 1.0 mm, fading out over 10 mm from the rule's opening at the outer face: NAMED TEST of a lower wall at the window and a shorter ramp",
    body(night_skin=SK, night_cut=tb(drop=1.0, drop_r=10.0, drop_shape="ring")))
add("s3-mG1", "G", "s3-mT2 on a 7 mm thumb face (wall 3 / 7 mm), 2.8 mm deep in the middle (s3-nE8's depth, as one bowl)",
    body(back=3.0, night_skin=SK, night_cut=tb(D=2.8)))

# ---------------------------------------------------------------- round 3: the round-over sampled densely and evenly (its facets showed
# as rings: crease map of s3-mT2), the bowl's top made shallower smoothly over the windway (the hard floor left a ledge: s3-mK1)
DENSE = dict(even=True, m_l=48, m_b=30, m_f=8)
SOFT = dict(roof_mode="soft", sig=2.5)


def ub(**more):
    return bowl(**dict(TF, **DENSE, **SOFT, **more))


add("s3-mU1", "T", "s3-mT2 with the round-over sampled densely and evenly (48 steps instead of 14): only that changed",
    body(night_skin=SK, night_cut=bowl(**dict(TF, **DENSE))))
add("s3-mU2", "T", "s3-mU1 with the bowl's top made shallower smoothly over the windway, and the outside smoothed over 2.5 mm for the bowl",
    body(night_skin=SK, night_cut=ub()))
add("s3-mU3", "K", "s3-mU2 with the bowl's top 3.5 mm above the window's upper edge", body(night_skin=SK, night_cut=ub(a=13.25, xc=9.75)))
add("s3-mU4", "K", "s3-mU2 with the bowl's top 5 mm above the window's upper edge", body(night_skin=SK, night_cut=ub(a=14.0, xc=9.0)))
add("s3-mU5", "S", "s3-mU2 with the rim's edge rounded over 1.0 mm (softer, still one clear rim)", body(night_skin=SK, night_cut=ub(rim_round=1.0)))
add("s3-mU6", "M", "s3-mU2 38 mm along the body, centred on the window, LEFT THUMB HOLE MOVED 3 mm toward the bulb (ergonomic change)",
    body(night_skin=SK, night_cut=ub(b=19.0), night_thumbs={"L_thumb": (-3.0, 0.0)}))
add("s3-mU7", "T", "s3-mU2 with the longer flow (2.5 mm down the wall, 9 mm out)", body(night_skin=SK, night_cut=ub(lip=2.5, lip_out=9.0)))
add("s3-mU8", "K", "s3-mU3 (top 3.5 mm above the edge) 26.5 x 35 mm, rim rounded 1.0 mm", body(night_skin=SK, night_cut=ub(a=13.25, xc=9.75, b=17.5, rim_round=1.0)))
add("s3-mU9", "M", "s3-mU3 (top 3.5 mm above the edge) 26.5 x 38 mm, rim rounded 1.0 mm, LEFT THUMB HOLE MOVED 3 mm toward the bulb (ergonomic change)",
    body(night_skin=SK, night_cut=ub(a=13.25, xc=9.75, b=19.0, rim_round=1.0), night_thumbs={"L_thumb": (-3.0, 0.0)}))

# ---------------------------------------------------------------- round 4: s3-mG1's depth (7 mm face, fails volume_capped_air because of
# the wall) on the 6 mm face, and the best features together
LONG = dict(lip=2.5, lip_out=9.0)
add("s3-mW1", "W", "s3-mU2 2.8 mm deep on the 6 mm face, leaving 3 mm of plastic under the bowl: NAMED TEST of 3 mm under the dish (rule 4 mm)",
    body(night_skin=SK, night_cut=ub(D=2.8, under=3.0)))
add("s3-mW2", "W", "s3-mW1 with the longer flow and the rim rounded 1.0 mm: NAMED TEST of 3 mm under the dish (rule 4 mm)",
    body(night_skin=SK, night_cut=ub(D=2.8, under=3.0, rim_round=1.0, **LONG)))
add("s3-mW3", "W", "s3-mU2 2.4 mm deep, leaving 3.4 mm under the bowl: NAMED TEST of 3.4 mm under the dish (rule 4 mm)",
    body(night_skin=SK, night_cut=ub(D=2.4, under=3.4)))
add("s3-mG2", "G", "s3-mG1 (7 mm thumb face, 2.8 mm deep) with the dense round-over, the smooth top, the longer flow and the rim rounded 1.0 mm",
    body(back=3.0, night_skin=SK, night_cut=ub(D=2.8, rim_round=1.0, **LONG)))
add("s3-mV1", "V", "together: top 3.5 mm above the edge, 26.5 x 35 mm, 2.2 mm deep, longer flow, rim rounded 1.0 mm (rule's 4 mm under the bowl)",
    body(night_skin=SK, night_cut=ub(a=13.25, xc=9.75, b=17.5, D=2.2, rim_round=1.0, **LONG)))
add("s3-mV2", "V", "s3-mV1 38 mm along the body with the LEFT THUMB HOLE MOVED 3 mm toward the bulb (ergonomic change)",
    body(night_skin=SK, night_cut=ub(a=13.25, xc=9.75, b=19.0, D=2.2, rim_round=1.0, **LONG), night_thumbs={"L_thumb": (-3.0, 0.0)}))
add("s3-mV4", "V", "together, top 2 mm above the edge: 25 x 35 mm, 2.2 mm deep, longer flow, rim rounded 1.0 mm (rule's 4 mm under the bowl)",
    body(night_skin=SK, night_cut=ub(a=12.5, xc=10.5, b=17.5, D=2.2, rim_round=1.0, **LONG)))
add("s3-mW4", "W", "s3-mW2 with the top 3.5 mm above the edge, 26.5 x 35 mm: NAMED TEST of 3 mm under the dish (rule 4 mm)",
    body(night_skin=SK, night_cut=ub(a=13.25, xc=9.75, b=17.5, D=2.8, under=3.0, rim_round=1.0, **LONG)))
add("s3-mV3", "V", "s3-mV1 with the rule's window cut kept whole up to the outer face (the ramp's far end too: the bowl never dips under it)",
    body(night_skin=SK, night_cut=ub(a=13.25, xc=9.75, b=17.5, D=2.2, rim_round=1.0, keep_ramp=True, **LONG)))

# ---------------------------------------------------------------- batch 3 (group `prism`, s3-p*): the owner, 2026-11-25: "A visible edge is
# not acceptable, so we can cut deeper with a smaller cut since the above render go way out, cutting depose allows more area for
# the smoothing. I instigar for this experiment attempting this have the voicing cut as just an extruded shape of the teardrop and
# the smithing made with a second book like the dish". The window: a straight prism of the outline. The second solid: a smaller,
# deeper bowl, pinned to the rule's ramp at the lip. NEW WINDOW SHAPE in every one: the hash does not see it; unprinted; the
# tuning is not predicted (the kernel's window conductance assumes the rule's 4 mm wall).
def addp(name, family, what, over):
    s3.TRIALS[name] = ("prism", f"[{family}] {what}", over, nt.LONG57, nt.P4)


PB = dict(a=10.0, xc=8.0, b=13.0, D=3.0, p=2.0, q=1.0, under=4.0, under_near=2.0, near_r=6.0, hole_round=0.5,
          s_end=4.5, s_up=3.0, s_dn=5.0, sig_y=3.5, v_tip=True, sig=2.5, roof=1.6, labium_floor=False)   # pA*, pB* were built without it


def pbowl(eps=0.3, **more):
    return dict(prism=dict(PB, **more), eps=eps, subdivide=SUB)


addp("s3-pA1", "P", "prism window + bowl 20 x 26 mm (xw -2 to 18), 3 mm deep, falling smoothly to the rule's ramp at the lip; 2 mm of plastic beside the window (NAMED TEST), hole rim rounded 0.5 mm",
     body(night_skin=SK, night_cut=pbowl()))
addp("s3-pA2", "P", "s3-pA1 deeper: 3.8 mm (NAMED TEST, 2 mm beside the window)", body(night_skin=SK, night_cut=pbowl(D=3.8)))
addp("s3-pA3", "P", "s3-pA1 at 22 x 28 mm (xw -2 to 20), 3.4 mm deep; NAMED TEST: 2 mm of plastic beside the window", body(night_skin=SK, night_cut=pbowl(a=11.0, xc=9.0, b=14.0, D=3.4)))
addp("s3-pA4", "P", "s3-pA1 smaller: 18 x 22 mm (xw -2 to 16); NAMED TEST: 2 mm of plastic beside the window", body(night_skin=SK, night_cut=pbowl(a=9.0, xc=7.0, b=11.0)))
addp("s3-pA5", "P", "s3-pA1 with the hole rim rounded 1.0 mm; NAMED TEST: 2 mm of plastic beside the window", body(night_skin=SK, night_cut=pbowl(hole_round=1.0)))
addp("s3-pA6", "P", "s3-pA1 keeping the rule's 4 mm of plastic beside the window too (only the ramp's zone below it)", body(night_skin=SK, night_cut=pbowl(under_near=4.0)))
addp("s3-pA7", "P", "s3-pA1 with the ramp's correction spread wider sideways (bell 5 mm instead of 3.5); NAMED TEST: 2 mm of plastic beside the window", body(night_skin=SK, night_cut=pbowl(sig_y=5.0)))
addp("s3-pA9", "P", "s3-pA1 with the ramp level across (no V at the pointed tip; the labium's middle line unchanged); NAMED TEST: 2 mm of plastic beside the window", body(night_skin=SK, night_cut=pbowl(v_tip=False)))
addp("s3-pA8", "P", "s3-pA1 with a softer rim (q = 1.3); NAMED TEST: 2 mm of plastic beside the window", body(night_skin=SK, night_cut=pbowl(q=1.3)))

# ---------------------------------------------------------------- batch 4 (2026-11-25, midday): the owner sent four photos of teardrop
# windows in hollows that follow the teardrop and run on down the jet: "let's keep the simpler cut refined before without a
# complicated dish cut. Now let's explore a more tailored contour cut for this voicing and at the same time explore the same target
# shape but with a more round voicing". Groups: `contour` (s3-q*: the hollow shaped to the teardrop) and `round` (s3-o*: a rounder
# window from the kernel's own teardrop family, a larger tip radius: NEW VOICING HASH, unprinted; the owner's rule of 2026-11-17
# keeps 1.0 mm).
def addx(name, group, family, what, over, par=None):
    s3.TRIALS[name] = (group, f"[{family}] {what}", over, dict(nt.LONG57, **(par or {})), nt.P4)


def tipr(r):
    return {"voicing_rules.teardrop_tip_radius_mm": float(r)}


addx("s3-oR1", "round", "O", "the rule's cut, no dish, on a ROUNDER WINDOW: tip radius 2.5 mm (rule 1.0), same area and length, the kernel solves the width: NEW VOICING HASH",
     body(night_skin=SK), tipr(2.5))
addx("s3-oR2", "round", "O", "the rule's cut, no dish, on an EGG-SHAPED WINDOW: tip radius 3.7 mm (rule 1.0), same area and length: NEW VOICING HASH",
     body(night_skin=SK), tipr(3.7))


# round 2 of batch 3: from s3-pA9 (the ramp level across: no strip below the window)
def pbn(**more):
    return pbowl(**dict(dict(v_tip=False), **more))


addp("s3-pB1", "P", "s3-pA9 deeper: 3.8 mm (NAMED TEST, 2 mm beside the window)", body(night_skin=SK, night_cut=pbn(D=3.8)))
addp("s3-pB2", "P", "s3-pA9 at 22 x 28 mm, 3.4 mm deep; NAMED TEST: 2 mm of plastic beside the window", body(night_skin=SK, night_cut=pbn(a=11.0, xc=9.0, b=14.0, D=3.4)))
addp("s3-pB3", "P", "s3-pA9 smaller: 18 x 22 mm; NAMED TEST: 2 mm of plastic beside the window", body(night_skin=SK, night_cut=pbn(a=9.0, xc=7.0, b=11.0)))
addp("s3-pB4", "P", "s3-pA9 with the hole rim rounded 1.0 mm; NAMED TEST: 2 mm of plastic beside the window", body(night_skin=SK, night_cut=pbn(hole_round=1.0)))
addp("s3-pB5", "P", "s3-pA9 with a softer rim (q = 1.3); NAMED TEST: 2 mm of plastic beside the window", body(night_skin=SK, night_cut=pbn(q=1.3)))
addp("s3-pB6", "P", "s3-pA9 with the ramp's correction fading over 8 mm downstream instead of 5; NAMED TEST: 2 mm of plastic beside the window", body(night_skin=SK, night_cut=pbn(s_dn=8.0)))
addp("s3-pB7", "P", "s3-pA9 with the ramp's correction spread wider sideways (bell 5 mm); NAMED TEST: 2 mm of plastic beside the window", body(night_skin=SK, night_cut=pbn(sig_y=5.0)))
addp("s3-pB8", "P", "s3-pA9 with 2.5 mm of plastic beside the window (NAMED TEST)", body(night_skin=SK, night_cut=pbn(under_near=2.5)))

# round 3 of batch 3, after review: the level ramp thinned the labium's sides beyond the rule (5 to 10 mm^2 under 1.32 mm in s3-pA9,
# s3-pB*). The cutter now keeps, outside the labium's core, never less than both the rule's own labium and 1.4 mm (labium_floor).
addp("s3-pC1", "P", "s3-pA9 with the labium floor (never thinner than both the rule's labium and 1.4 mm beside the tip); NAMED TEST: 2 mm of plastic beside the window",
     body(night_skin=SK, night_cut=pbn(labium_floor=True)))
addp("s3-pC2", "P", "s3-pB2 (22 x 28 mm, 3.4 mm deep) with the labium floor; NAMED TEST: 2 mm of plastic beside the window",
     body(night_skin=SK, night_cut=pbn(a=11.0, xc=9.0, b=14.0, D=3.4, labium_floor=True)))
addp("s3-pC3", "P", "s3-pB4 (hole rim rounded 1.0 mm) with the labium floor; NAMED TEST: 2 mm of plastic beside the window",
     body(night_skin=SK, night_cut=pbn(hole_round=1.0, labium_floor=True)))
addp("s3-pC4", "P", "s3-pB6 (ramp's correction fading over 8 mm) with the labium floor; NAMED TEST: 2 mm of plastic beside the window",
     body(night_skin=SK, night_cut=pbn(s_dn=8.0, labium_floor=True)))
addp("s3-pC5", "P", "s3-pA1 (the rule's V kept) with the labium floor; NAMED TEST: 2 mm of plastic beside the window",
     body(night_skin=SK, night_cut=pbowl(labium_floor=True)))

# ---------------------------------------------------------------- batch 4, round 1
CT = dict(back=2.0, side=5.0, down=12.0, tip_r=4.0, p_up=2.0, p_down=1.3)      # the teardrop contour (night_dish._contour_poly)


def ct(**more):
    return dict(CT, **more)


# the contour on the morning's one cutter (the window's wall flowing into it from 2.5 mm up: hash-blind window change, as s3-mU2)
def qb(contour, **more):
    return ub(**dict(dict(contour=contour, D=2.0, **LONG), **more))


# On the one cutter the window's own flare (the rule's cut up to 2.5 mm, 19.5 x 14.8 mm at the outer face) has to lie inside the
# hollow, so the hollow cannot be narrower than an egg around it (the first tries, a 4 mm tip circle, failed: the hole's edge
# lay outside the hollow downstream). CTA: the smallest egg that holds it.
CTA = dict(back=2.0, side=7.0, down=16.0, tip_r=8.0, p_up=2.0, p_down=1.3)      # 13 mm beyond the lip was too short: the shallow tail let the flare reach it;
# 6 mm sideways held the flare only while the outline's flank bulged out (fixed: the flare reached it at 12.6 mm, 9.05 mm out)


def cta(**more):
    return dict(CTA, **more)


addx("s3-qA1", "contour", "Q", "ONE-CUTTER BASE (as s3-mU2): a hollow shaped to the window and its flare: 2 mm above the upper edge, 7 mm beyond the window sideways, 16 mm beyond the lip, tip circle 8 mm (an egg: the flare must lie inside); clear rim at the neck and sides, gentle downstream; 2 mm deep",
     body(night_skin=SK, night_cut=qb(cta())))
addx("s3-qA2", "contour", "Q", "s3-qA1 with a gentler fade downstream (p 1.0 there; a tighter egg, 5.5 mm sideways and 15 mm beyond the lip, failed the cutter test: the flare reached its outline)", body(night_skin=SK, night_cut=qb(cta(p_down=1.0))))
addx("s3-qA3", "contour", "Q", "s3-qA1 with a longer tail down the jet, as the white one: 19 mm beyond the lip", body(night_skin=SK, night_cut=qb(cta(down=19.0))))
addx("s3-qA4", "contour", "Q", "s3-qA1 deeper: 2.4 mm", body(night_skin=SK, night_cut=qb(cta(), D=2.4)))
addx("s3-qA5", "contour", "Q", "s3-qA1 with the rim rounded 1.0 mm", body(night_skin=SK, night_cut=qb(cta(), rim_round=1.0)))


# the contour on batch 3's prism + second solid (the window a straight hole, as in the photos), the level ramp with the labium floor
def qp(contour, **more):
    return pbowl(**dict(dict(contour=contour, D=3.0, v_tip=False, labium_floor=True), **more))


addx("s3-qP1", "contour", "Q", "PRISM BASE (as s3-pC1): the window a straight hole, the hollow shaped to the teardrop (as s3-qA1), 3 mm deep; NAMED TEST: 2 mm of plastic beside the window",
     body(night_skin=SK, night_cut=qp(ct())))
addx("s3-qP2", "contour", "Q", "s3-qP1 with the long tail (16 mm beyond the lip); NAMED TEST: 2 mm beside the window", body(night_skin=SK, night_cut=qp(ct(down=16.0))))
addx("s3-qP3", "contour", "Q", "s3-qP1 keeping the rule's V at the tip (the rule's labium shape); NAMED TEST: 2 mm beside the window", body(night_skin=SK, night_cut=qp(ct(), v_tip=True)))

# the rounder windows (NEW VOICING HASH)
addx("s3-oB1", "round", "O", "ROUNDER WINDOW (tip radius 2.5 mm, NEW HASH) with the morning's bowl (s3-mU2)", body(night_skin=SK, night_cut=ub()), tipr(2.5))
addx("s3-oB2", "round", "O", "EGG-SHAPED WINDOW (tip radius 3.7 mm, NEW HASH) with the morning's bowl (s3-mU2)", body(night_skin=SK, night_cut=ub()), tipr(3.7))
addx("s3-oB3", "round", "O", "EGG-SHAPED WINDOW (tip radius 3.7 mm, NEW HASH) with the bowl of s3-mV4 (25 x 35 mm, 2.2 mm deep, longer flow, rim rounded)",
     body(night_skin=SK, night_cut=ub(a=12.5, xc=10.5, b=17.5, D=2.2, rim_round=1.0, **LONG)), tipr(3.7))
addx("s3-oC1", "round", "O", "EGG-SHAPED WINDOW (tip radius 3.7 mm, NEW HASH) with the egg contour (as s3-qA1)", body(night_skin=SK, night_cut=qb(cta())), tipr(3.7))
addx("s3-oP1", "round", "O", "EGG-SHAPED WINDOW (tip radius 3.7 mm, NEW HASH), prism base with the contour, the rule's ramp kept as it is (no level change); NAMED TEST: 2 mm beside the window",
     body(night_skin=SK, night_cut=qp(ct(), v_tip=True)), tipr(3.7))
addx("s3-oP2", "round", "O", "ROUNDER WINDOW (tip radius 2.5 mm, NEW HASH), prism base with the contour, the rule's ramp kept; NAMED TEST: 2 mm beside the window",
     body(night_skin=SK, night_cut=qp(ct(), v_tip=True)), tipr(2.5))

# ---------------------------------------------------------------- batch 4, round 2: on the tight teardrop hollow the 2 mm-to-4 mm floor
# switched inside its rim and pinched the rim in at the lip's level (s3-qP1's crease map): the named 2 mm floor now spans the hollow
# (near_r 9); the round windows on the prism base take the level ramp with the labium floor (keeping the rule's ramp left a channel,
# s3-oP1, s3-oP2)
addx("s3-qP4", "contour", "Q", "s3-qP1 with the 2 mm floor across the whole hollow (near_r 9); NAMED TEST: 2 mm beside the window", body(night_skin=SK, night_cut=qp(ct(), near_r=9.0)))
addx("s3-qP5", "contour", "Q", "s3-qP2 (long tail) with the 2 mm floor across the hollow; NAMED TEST: 2 mm beside the window", body(night_skin=SK, night_cut=qp(ct(down=16.0), near_r=9.0)))
addx("s3-qP6", "contour", "Q", "s3-qP4 fuller: 6 mm beside the window, tip circle 5 mm; NAMED TEST: 2 mm beside the window", body(night_skin=SK, night_cut=qp(ct(side=6.0, tip_r=5.0), near_r=9.0)))
addx("s3-oP3", "round", "O", "EGG-SHAPED WINDOW (tip radius 3.7, NEW HASH), prism base with the contour, level ramp with the labium floor, 2 mm floor across the hollow; NAMED TEST",
     body(night_skin=SK, night_cut=qp(ct(), near_r=9.0)), tipr(3.7))
addx("s3-oP4", "round", "O", "ROUNDER WINDOW (tip radius 2.5, NEW HASH), prism base with the contour, level ramp with the labium floor, 2 mm floor across the hollow; NAMED TEST",
     body(night_skin=SK, night_cut=qp(ct(), near_r=9.0)), tipr(2.5))
addx("s3-oB4", "round", "O", "EGG-SHAPED WINDOW (tip radius 3.7, NEW HASH) with the bowl of s3-mU7 (the longer flow)", body(night_skin=SK, night_cut=ub(**LONG)), tipr(3.7))
addx("s3-oB5", "round", "O", "ROUNDER WINDOW (tip radius 2.5, NEW HASH) with the bowl of s3-mV4", body(night_skin=SK, night_cut=ub(a=12.5, xc=10.5, b=17.5, D=2.2, rim_round=1.0, **LONG)), tipr(2.5))

# ---------------------------------------------------------------- batch 5 (2026-11-25, review): the ROUND window. Roundness comes from the
# window's length, not from the tip radius: a circle of the rule's area (62.84 mm2 at 80 cm3) is 8.945 mm across, so at the SOFT
# length (8.89 mm, an existing rating) the kernel's window is 8.89 x 9.05 mm at any tip radius. The cut-up is shorter (Heuer's soft
# band): NEW VOICING HASH, a different voice.
def soft(r=None):
    par = {"voicing_rules.default_rating": "soft"}
    if r is not None:
        par.update(tipr(r))
    return par


addx("s3-oS1", "round", "O", "ROUND WINDOW: the SOFT length 8.89 mm (rule: medium 9.65), the rule's tip radius 1.0, no dish: NEW VOICING HASH",
     body(night_skin=SK), soft())
addx("s3-oS2", "round", "O", "ROUND WINDOW: the SOFT length 8.89 mm with tip radius 4.2 mm (no nub at the labium), no dish: NEW VOICING HASH",
     body(night_skin=SK), soft(4.2))
addx("s3-oS3", "round", "O", "ROUND WINDOW (soft length, tip radius 1.0, NEW HASH) with the morning's bowl (s3-mU2)", body(night_skin=SK, night_cut=ub()), soft())
addx("s3-oS4", "round", "O", "ROUND WINDOW (soft length, tip radius 4.2, NEW HASH) with the morning's bowl (s3-mU2)", body(night_skin=SK, night_cut=ub()), soft(4.2))

s3.lv.TRIALS = {k: v[1:] for k, v in s3.TRIALS.items()}

if __name__ == "__main__":
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    s3.main(argv)
    sys.stdout.flush()
