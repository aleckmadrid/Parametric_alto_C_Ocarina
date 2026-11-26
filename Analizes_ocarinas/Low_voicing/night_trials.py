"""Night run of 2026-11-25/26 (group `night`): a smooth window and dish on the seed P4. Runner on top of series3_trials.py.

    PYTHONIOENCODING=utf-8 blender -b --factory-startup --python Analizes_ocarinas/Low_voicing/night_trials.py -- --only P4:s3-nE1

Writes, as series 3 does: trials_s3/P4_<trial>.json, images_s3/P4_<trial>_*.png, addon_checks/, addon_out/. Adds:
    images_s3/P4_<trial>_dishtop.png, _dishside.png, _dishlow.png   close views of the window and dish (crop 24 mm)
    night_grids/P4_<trial>.npz                                     the height of the outside over the window face on a
                                                                   0.1 mm grid (night_views.py makes the raking-light pictures)
The record is Night_run_log.md. All of it is experiment code: no add-on file is changed (hooks in night_dish.py).
"""
from __future__ import annotations

import os
import pathlib
import sys

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import series3_trials as s3  # noqa: E402  (installs the hooks of series 3)
import night_dish  # noqa: E402
from mathutils import Vector  # noqa: E402

night_dish.install()
lv = s3.lv
GRIDS = HERE / "night_grids"

T6 = s3.cone(tilt=6.0)
LONG57 = s3.LONG57
P4 = ("P4",)


def body(front=1.0, back=2.0, **more):
    """The working body of the night: P4, port 20 deg, pipe +4 deg and 57 mm, cone neck tilted 6 deg, wall 3 / (4 + back) mm."""
    return dict(T6, wall_front_less_mm=front, wall_back_more_mm=back, **more)


REF26 = [30.0, 24.0]                 # local refinement: split once within 30 mm of the window, twice within 24 mm


def add(name, family, what, over):
    s3.TRIALS[name] = ("night", f"[{family}] {what}", over, LONG57, P4)


# ---------------------------------------------------------------- round 1
add("s3-nA1", "A", "no dish; the add-on's cut with flare exponent 3 (rule 1.6) runs on through the 6 mm back as the dish; CUT CHANGED by an unhashed setting (hash stays, cut differs from the rule)",
    body(wall_back_no_dish=True, cone_flare_exponent=3.0))
add("s3-nA2", "A", "the dish of s3-d1 (18 x 26 mm, rim 2.5) with the add-on's cut at flare exponent 4 (rule 1.6): a softer edge on the floor; CUT CHANGED by an unhashed setting (hash stays)",
    body(wall_ramp_oval_mm=dict(len=18.0, wid=26.0, rim=2.5, splits=2), cone_flare_exponent=4.0))
add("s3-nE1", "E", "one cutter: the rule's cut below the outer face, swept on to a rim 9 mm out sideways, 2 mm past the ramp, rim 0.3 mm above the skin",
    body(night_skin=dict(refine=REF26), night_cut=dict(side=9.0, tip=2.0, eps=0.3, q=1.0)))
add("s3-nE2", "E", "as s3-nE1 with the rim point on the skin (eps 0): a rim that fades out",
    body(night_skin=dict(refine=REF26), night_cut=dict(side=9.0, tip=2.0, eps=0.0, q=1.0)))
add("s3-nF1", "F", "the dish of s3-d1 (18 x 26, rim 2.5) with the mesh refined only near the window (30 / 24 mm) instead of everywhere twice",
    body(night_skin=dict(dish=dict(len=18.0, wid=26.0, rim=2.5), refine=REF26)))
add("s3-nC1", "C", "a larger dish, 24 mm along the jet x 34 mm along the body, rim 3 mm, from the window's upper edge; the rule's cut",
    body(night_skin=dict(dish=dict(len=24.0, wid=34.0, rim=3.0), refine=REF26)))

add("s3-nR4", "ref", "reference twin of s3-d4 (dish 21 x 26 begun 3 mm above the window's upper edge, window opening 0.6 mm: hash 5942a1fe403b), mesh refined near the window instead of split twice",
    body(night_skin=dict(dish=dict(len=21.0, wid=26.0, rim=2.5, start=-3.0), refine=REF26), cone_widen_mm=0.6))

# ---------------------------------------------------------------- round 2: the cut run on into an oval (night_cut oval mode)
SK = dict(refine=REF26)


def oval(a=12.0, xc=12.0, b=17.0, **more):
    return dict(a=a, xc=xc, b=b, **more)


add("s3-nB1", "B", "one cutter into an oval 24 x 34 mm (top at the window's upper edge; the sweep may reach 0.4 mm above it, under the neck): round-over 2.5 mm, level floor 1.0 mm under the skin, rim 3.5 mm",
    body(night_skin=SK, night_cut=dict(oval=oval(depth=1.0, round=2.5, rim=3.5), eps=0.2, start=-0.4)))
add("s3-nB2", "B", "as s3-nB1, the oval's top 4 mm above the window's upper edge and cut off at that edge (a D: flat top along the edge)",
    body(night_skin=SK, night_cut=dict(oval=oval(a=14.0, xc=10.0, depth=1.0, round=2.5, rim=3.5), eps=0.2, start=-0.4)))
add("s3-nB3", "B", "as s3-nB1 with a deeper floor (1.4 mm under the skin), a steeper rim (3 mm) and a tighter round-over (2 mm)",
    body(night_skin=SK, night_cut=dict(oval=oval(depth=1.4, round=2.0, rim=3.0), eps=0.2, start=-0.4)))
add("s3-nE3", "E", "one cutter into the oval 24 x 34 mm with no floor: the window's flare sweeps up all the way to the rim (a scoop)",
    body(night_skin=SK, night_cut=dict(oval=oval(depth=0.0, round=30.0, rim=2.0, fa=0.5), eps=0.2)))
add("s3-nE4", "E", "as s3-nE3 (oval scoop, no floor) with the sweep allowed 0.4 mm above the window's upper edge, at the foot of the neck (keep-out)",
    body(night_skin=SK, night_cut=dict(oval=oval(depth=0.0, round=30.0, rim=2.0, fa=0.5), eps=0.2, start=-0.4)))

add("s3-nB4", "B", "s3-nB1 with the cut's wall at the window's upper edge leaning back at 45 deg (at most 0.4 mm above the edge, under the neck's foot)",
    body(night_skin=SK, night_cut=dict(oval=oval(depth=1.0, round=2.5, rim=3.5, chamfer=1.0), eps=0.2, start=-0.4)))
add("s3-nB5", "B", "s3-nB2 (the D) with the same 45 deg lean at the upper edge",
    body(night_skin=SK, night_cut=dict(oval=oval(a=14.0, xc=10.0, depth=1.0, round=2.5, rim=3.5, chamfer=1.0), eps=0.2, start=-0.4)))
add("s3-nE5", "E", "s3-nE4 (the oval scoop) with the same 45 deg lean at the upper edge",
    body(night_skin=SK, night_cut=dict(oval=oval(depth=0.0, round=30.0, rim=2.0, fa=0.5, chamfer=1.0), eps=0.2, start=-0.4)))

# ---------------------------------------------------------------- round 3: depth, shape, place, smoothing, and the cut's settings
B1 = dict(depth=1.0, round=2.5, rim=3.5)


def cutB(eps=0.2, start=-0.4, **ov):
    return dict(oval=oval(**dict(B1, **ov)), eps=eps, start=start)


add("s3-nG7", "G", "s3-nB1 on a 7 mm thumb face (wall 3 / 7 mm): floor 1.0 mm under the skin, so 6 mm of wall under it",
    body(back=3.0, night_skin=SK, night_cut=cutB()))
add("s3-nG5", "G", "s3-nB1 on a 5 mm thumb face (wall 3 / 5 mm): the floor 0.6 mm under the skin (less room)",
    body(back=1.0, night_skin=SK, night_cut=cutB(depth=0.6)))
add("s3-nC2", "C", "the oval of s3-nB1 with its top 3 mm ABOVE the window's upper edge (start -3): the other side of the owner's line",
    body(night_skin=SK, night_cut=cutB(a=13.5, xc=10.5, start=-3.0)))
add("s3-nC3", "C", "s3-nB1 as a squarer oval (superellipse n 2.6)", body(night_skin=SK, night_cut=cutB(n=2.6)))
add("s3-nC4", "C", "s3-nB1 with the oval moved 3 mm toward the tail and 2 mm wider (window nearer its bulb end, as on target 1)",
    body(night_skin=SK, night_cut=cutB(b=18.0, shift=3.0)))
add("s3-nC5", "C", "s3-nB1 with a crisper rim: 2.5 mm wide, rim point 0.5 mm above the skin", body(night_skin=SK, night_cut=cutB(rim=2.5, eps=0.5)))
add("s3-nC6", "C", "s3-nB1 with a softer window edge (round-over 3.5 mm) and a floor 1.2 mm deep", body(night_skin=SK, night_cut=cutB(round=3.5, depth=1.2)))
add("s3-nA3", "A", "s3-nB1 with the window opening 4.5 mm to each side at the outer face (rule 3.0): NEW HASH",
    body(night_skin=SK, night_cut=cutB(), cone_widen_mm=4.5))
add("s3-nA4", "A", "s3-nB1 with the window opening 1.5 mm to each side (rule 3.0): NEW HASH",
    body(night_skin=SK, night_cut=cutB(r_smooth=10), cone_widen_mm=1.5))
add("s3-nD1", "D", "the dish of s3-nC1 (24 x 34 mm, rim 3, the rule's cut) with the wall thickness smoothed 40 times within 26 mm of the window",
    body(night_skin=dict(dish=dict(len=24.0, wid=34.0, rim=3.0), refine=REF26, smooth=(40, 26.0))))
add("s3-nD2", "D", "the dish of s3-nC1 placed by the skin points (at_skin) and smoothed 120 times within 26 mm",
    body(night_skin=dict(dish=dict(len=24.0, wid=34.0, rim=3.0), at_skin=True, refine=REF26, smooth=(120, 26.0))))

# ---------------------------------------------------------------- round 4: more of the same families
SC = dict(depth=0.0, round=30.0, rim=2.0, fa=0.5)          # the scoop (no floor)
add("s3-nE6", "E", "the oval scoop of s3-nE5 with a clearer rim (rim point 0.5 mm above the skin, rim 1.5 mm)",
    body(night_skin=SK, night_cut=dict(oval=oval(**dict(SC, rim=1.5)), eps=0.5, start=-0.4)))
add("s3-nE7", "E", "the oval scoop, longer along the body and shorter along the jet (22 x 38 mm)",
    body(night_skin=SK, night_cut=dict(oval=oval(a=11.0, xc=11.0, b=19.0, **SC), eps=0.2, start=-0.4)))
add("s3-nE8", "E", "the oval scoop on a 7 mm thumb face (wall 3 / 7 mm)",
    body(back=3.0, night_skin=SK, night_cut=dict(oval=oval(**SC), eps=0.2, start=-0.4)))
add("s3-nB6", "B", "s3-nB4 with a floor just 0.15 mm over the outer face at least and 1.2 mm under the skin, round-over 3 mm",
    body(night_skin=SK, night_cut=cutB(depth=1.2, fmin=0.15, round=3.0)))
add("s3-nB7", "B", "s3-nB4 with a fuller round-over (control points 0.9 / 0.8 of the way): the window's edge rolls over more slowly",
    body(night_skin=SK, night_cut=cutB(fa=0.9, fb=0.8)))
add("s3-nF2", "F", "the dish of s3-nC1 with the mesh split only once within 30 mm (one level of refinement): what a coarser rim looks like",
    body(night_skin=dict(dish=dict(len=24.0, wid=34.0, rim=3.0), refine=[30.0])))
add("s3-nF3", "F", "s3-nB4 with a finer cutter (16 round-over, 6 floor and 20 rim levels) and the skin split three times within 20 mm",
    body(night_skin=dict(refine=[30.0, 24.0, 20.0]), night_cut=cutB(n1=16, n2=6, n3=20)))

add("s3-nB8", "B", "s3-nB4 with the floor allowed to sink up to 1.5 mm below the outer face's level beyond the ramp's end, so the dish has a rim downstream too",
    body(night_skin=SK, night_cut=cutB(drop=1.5)))
add("s3-nB9", "B", "s3-nB8 with the oval 22 x 36 mm (shorter along the jet, longer along the body), floor 1.2 mm deep",
    body(night_skin=SK, night_cut=cutB(drop=1.5, a=11.0, xc=11.0, b=18.0, depth=1.2)))

add("s3-nB10", "B", "s3-nB4 with the round-over as a quintic (no change of curvature where it meets the floor, nor at the outer face)",
    body(night_skin=SK, night_cut=cutB(g2=True)))
add("s3-nB11", "B", "s3-nB8 (floor sinking beyond the ramp, a rim downstream) with the quintic round-over",
    body(night_skin=SK, night_cut=cutB(drop=1.5, g2=True)))
add("s3-nE9", "E", "the oval scoop of s3-nE5 with the quintic profile (the window's flare rolls into the rim with no change of curvature)",
    body(night_skin=SK, night_cut=dict(oval=oval(**dict(SC, g2=True)), eps=0.2, start=-0.4)))

add("s3-nB12", "B", "the oval 22 x 36 mm of s3-nB9, floor 1.2 mm deep fading to nothing downstream (no trench past the ramp), quintic round-over",
    body(night_skin=SK, night_cut=cutB(a=11.0, xc=11.0, b=18.0, depth=1.2, taper=1.0, g2=True)))
add("s3-nB13", "B", "the oval 24 x 34 mm of s3-nB4, floor fading out downstream, quintic round-over",
    body(night_skin=SK, night_cut=cutB(taper=1.0, g2=True)))
add("s3-nB14", "B", "as s3-nB12 with the oval 24 x 38 mm and its middle 2 mm toward the tail",
    body(night_skin=SK, night_cut=cutB(a=12.0, xc=12.0, b=19.0, shift=2.0, depth=1.2, taper=1.0, g2=True)))

add("s3-nD3", "D", "the smoothed dish of s3-nD1 with one cutter whose flare rolls into the smoothed floor (oval 22 x 26, no floor of its own, quintic)",
    body(night_skin=dict(dish=dict(len=24.0, wid=34.0, rim=3.0), refine=REF26, smooth=(40, 26.0)),
         night_cut=dict(oval=oval(a=11.0, xc=11.0, b=13.0, depth=0.0, round=30.0, rim=1.0, fa=0.5, g2=True), eps=0.1, start=-0.4)))
add("s3-nD4", "D", "as s3-nD3 with the smoothing kept below the window's upper edge (the dish placed by the skin points, start +1 mm)",
    body(night_skin=dict(dish=dict(len=23.0, wid=34.0, rim=3.0, start=1.0), at_skin=True, refine=REF26, smooth=(40, 22.0)),
         night_cut=dict(oval=oval(a=11.0, xc=11.0, b=13.0, depth=0.0, round=30.0, rim=1.0, fa=0.5, g2=True), eps=0.1, start=-0.4)))

# ---------------------------------------------------------------- round 5: around the best of round 4 (s3-nB12)
B12 = dict(a=11.0, xc=11.0, b=18.0, depth=1.2, taper=1.0, g2=True)


def cut12(eps=0.2, start=-0.4, **more):
    return dict(oval=oval(**dict(B12, **more)), eps=eps, start=start)


add("s3-nC7", "C", "s3-nB12 with the oval's top 3 mm ABOVE the window's upper edge (start -3): the rim passes over the window, as on target 1, against the owner's line",
    body(night_skin=SK, night_cut=cut12(a=12.5, xc=9.5, start=-3.0)))
add("s3-nC8", "C", "s3-nB12 with the oval's top 1.5 mm above the window's upper edge (start -1.5): half way",
    body(night_skin=SK, night_cut=cut12(a=11.75, xc=10.25, start=-1.5)))
add("s3-nB15", "B", "s3-nB12 with a clearer rim: the rim point 0.45 mm above the skin, rim 2.8 mm", body(night_skin=SK, night_cut=cut12(eps=0.45, rim=2.8)))
add("s3-nB16", "B", "s3-nB12 deeper: floor 1.5 mm under the skin, rim 3 mm", body(night_skin=SK, night_cut=cut12(depth=1.5, rim=3.0)))
add("s3-nB17", "B", "s3-nB12 longer along the body: 22 x 40 mm", body(night_skin=SK, night_cut=cut12(b=20.0)))
add("s3-nB18", "B", "s3-nB12 with the floor's depth fading over 2 mm of skin height instead of 1 (the dish closes later downstream)",
    body(night_skin=SK, night_cut=cut12(taper=2.0)))
add("s3-nG5b", "G", "s3-nB12 on a 5 mm thumb face, floor 0.7 mm deep", body(back=1.0, night_skin=SK, night_cut=cut12(depth=0.7)))
add("s3-nG7b", "G", "s3-nB12 on a 7 mm thumb face, floor 1.7 mm deep", body(back=3.0, night_skin=SK, night_cut=cut12(depth=1.7)))
add("s3-nG7c", "G", "s3-nG7b with the 45 deg lean allowed 1.0 mm above the window's upper edge (the 7 mm skin stands 0.94 mm above the outer face there)",
    body(back=3.0, night_skin=SK, night_cut=cut12(depth=1.7, start=-1.0)))

add("s3-nB19", "B", "s3-nB12 with the switch between the quintic and the cubic round-over smoothed along the ring (no line from the widest points)",
    body(night_skin=SK, night_cut=cut12(g2_smooth=12)))
add("s3-nD5", "D", "a smoothed skin dish that keeps 1.0 mm of the extra wall as its floor (24 x 34 mm, 40 rounds within 26 mm), and one cutter rolling the window's flare into it",
    body(night_skin=dict(dish=dict(len=24.0, wid=34.0, rim=3.0, floor=1.0, start=1.0), at_skin=True, refine=REF26, smooth=(40, 24.0)),
         night_cut=dict(oval=oval(a=11.0, xc=11.0, b=13.0, depth=0.0, round=30.0, rim=1.0, fa=0.5, g2=True, g2_smooth=12), eps=0.1, start=-0.4)))

# ---------------------------------------------------------------- round 6: polishing the best (s3-nB12 / s3-nB19 family)
add("s3-nB20", "C", "s3-nB19 with the oval's middle 3 mm toward the tail and 2 mm longer (the window nearer the dish's bulb end, as on target 1)",
    body(night_skin=SK, night_cut=cut12(g2_smooth=12, b=19.0, shift=3.0)))
add("s3-nB21", "B", "s3-nB19 with a wide, soft rim (5 mm)", body(night_skin=SK, night_cut=cut12(g2_smooth=12, rim=5.0)))
add("s3-nB22", "B", "s3-nB19 with a long round-over (5 mm): the window's flare rolls slowly into a smaller floor",
    body(night_skin=SK, night_cut=cut12(g2_smooth=12, round=5.0)))
add("s3-nF4", "F", "s3-nB19 with the finest mesh of the night: cutter 16 / 6 / 20 levels, skin split three times within 20 mm",
    body(night_skin=dict(refine=[30.0, 24.0, 20.0]), night_cut=cut12(g2_smooth=12, n1=16, n2=6, n3=20)))
add("s3-nE10", "E", "the scoop of s3-nE9 with the profile switch smoothed along the ring (g2_smooth) and a soft definite rim (eps 0.35)",
    body(night_skin=SK, night_cut=dict(oval=oval(**dict(SC, g2=True, g2_smooth=12)), eps=0.35, start=-0.4)))
add("s3-nE11", "E", "the scoop as an oval 22 x 36 mm (shorter along the jet, longer along the body), quintic, smoothed switch",
    body(night_skin=SK, night_cut=dict(oval=oval(a=11.0, xc=11.0, b=18.0, **dict(SC, g2=True, g2_smooth=12)), eps=0.25, start=-0.4)))

# ---------------------------------------------------------------- round 7: family A on the best body (which of the add-on's cuts joins the cutter best)
add("s3-nA5", "A", "s3-nB19 with the add-on's older 'cone' window cut (two halves meeting at the widest points): NEW HASH",
    body(night_skin=SK, night_cut=cut12(g2_smooth=12), window_cut="cone"))
add("s3-nA6", "A", "s3-nB19 with the cut's flare exponent 2.4 (rule 1.6): CUT CHANGED by an unhashed setting (hash stays)",
    body(night_skin=SK, night_cut=cut12(g2_smooth=12), cone_flare_exponent=2.4))
add("s3-nA7", "A", "s3-nB19 with the window opening 2.0 mm to each side at the outer face (rule 3.0): NEW HASH",
    body(night_skin=SK, night_cut=cut12(g2_smooth=12, r_smooth=6), cone_widen_mm=2.0))
add("s3-nA8", "A", "s3-nB19 with the cut's flare exponent 1.2 (rule 1.6), a straighter flare: CUT CHANGED by an unhashed setting (hash stays)",
    body(night_skin=SK, night_cut=cut12(g2_smooth=12), cone_flare_exponent=1.2))
add("s3-nE12", "E", "the scoop of s3-nE10 on a 5 mm thumb face", body(back=1.0, night_skin=SK, night_cut=dict(oval=oval(**dict(SC, g2=True, g2_smooth=12)), eps=0.35, start=-0.4)))

add("s3-nC9", "C", "s3-nC7 built again with the numbers moved a hair (rim point 0.27 mm above the skin, top 2.9 mm above the upper edge): the first build's Boolean failed",
    body(night_skin=SK, night_cut=cut12(a=12.45, xc=9.55, start=-2.9, eps=0.27)))

# ---------------------------------------------------------------- round 8: the smoothed dish with the cutter (s3-nD5) toward a clearer rim
CUT_IN = dict(oval=oval(a=11.0, xc=11.0, b=13.0, depth=0.0, round=30.0, rim=1.0, fa=0.5, g2=True, g2_smooth=12), eps=0.1, start=-0.4)
add("s3-nD6", "D", "s3-nD5 smoothed only 12 times (a clearer rim), floor keeping 1.0 mm of the extra wall",
    body(night_skin=dict(dish=dict(len=24.0, wid=34.0, rim=3.0, floor=1.0, start=1.0), at_skin=True, refine=REF26, smooth=(12, 24.0)), night_cut=CUT_IN))
add("s3-nD7", "D", "s3-nD5 deeper: the floor keeps 0.7 mm of the extra wall, rim 3.5 mm, smoothed 20 times",
    body(night_skin=dict(dish=dict(len=24.0, wid=36.0, rim=3.5, floor=0.7, start=1.0), at_skin=True, refine=REF26, smooth=(20, 24.0)), night_cut=CUT_IN))
add("s3-nD8", "D", "s3-nD6 with the dish 22 x 38 mm (long along the body, as target 1)",
    body(night_skin=dict(dish=dict(len=22.0, wid=38.0, rim=3.0, floor=1.0, start=1.0), at_skin=True, refine=REF26, smooth=(12, 24.0)), night_cut=CUT_IN))

add("s3-nB23", "B", "the two best features together: s3-nB20's oval (22 x 38, middle 3 mm toward the tail) with s3-nB16's floor 1.5 mm deep, rim 3 mm",
    body(night_skin=SK, night_cut=cut12(g2_smooth=12, b=19.0, shift=3.0, depth=1.5)))
add("s3-nB24", "B", "s3-nB23 with a slightly clearer rim (rim point 0.3 mm above the skin)",
    body(night_skin=SK, night_cut=cut12(g2_smooth=12, b=19.0, shift=3.0, depth=1.5, eps=0.3)))
add("s3-nE13", "E", "the scoop of s3-nE10 as an oval 22 x 38 mm with its middle 3 mm toward the tail (the layout of target 1)",
    body(night_skin=SK, night_cut=dict(oval=oval(a=11.0, xc=11.0, b=19.0, shift=3.0, **dict(SC, g2=True, g2_smooth=12)), eps=0.35, start=-0.4)))

add("s3-nG7d", "G", "s3-nG7c with the dish 22 x 30 mm (shorter along the body, to keep off the left thumb hole, 12.3 mm wide on a 7 mm wall)",
    body(back=3.0, night_skin=SK, night_cut=cut12(depth=1.7, start=-1.0, b=15.0, g2_smooth=12)))

s3.lv.TRIALS = {k: v[1:] for k, v in s3.TRIALS.items()}


# ---------------------------------------------------------------- pictures
_plain_pictures = lv.pictures


def dish_grid(body_, tag):
    V, F = body_.solid
    v, vs = body_.sizing.voicing, body_.voicing
    o, fx, fy, fz = (np.asarray(a, float) for a in vs.frame)
    L, wall = float(v.window_length_mm), float(v.wall_at_window_mm)
    tree = night_dish.meshutil.bvh(V, F)
    xs = np.round(np.arange(-14.0, 32.0 + 1e-9, 0.1), 3)
    ys = np.round(np.arange(-26.0, 26.0 + 1e-9, 0.1), 3)
    Z = np.full((len(ys), len(xs)), np.nan)
    N = np.zeros((len(ys), len(xs), 3))
    R = np.stack([fx, fy, fz], axis=1)
    d = Vector(tuple(-fz))
    for j, y in enumerate(ys):
        base = o + y * fy + 40.0 * fz
        for i, xw in enumerate(xs):
            loc, nrm, idx, dist = tree.ray_cast(Vector(tuple(base + (xw - L) * fx)), d, 90.0)
            if loc is not None:
                Z[j, i] = 40.0 - dist
                N[j, i] = np.asarray(nrm) @ R
    GRIDS.mkdir(exist_ok=True)
    np.savez_compressed(GRIDS / f"{tag}.npz", xw=xs, y=ys, z=Z, n=N.astype(np.float32), L=L, wall=wall,
                        outline=np.asarray(vs.outline, float)[:, :2], frame=np.stack([o, fx, fy, fz]),
                        tail_sign=float(np.sign(fy[0]) or 1.0))


def pictures(body_, tag):
    files, outline = _plain_pictures(body_, tag)
    try:
        dish_grid(body_, tag)
    except Exception as exc:                       # noqa: BLE001 - a missing picture must not lose the trial
        print(f"[{tag}] dish grid failed: {exc}", flush=True)
    V, F = body_.solid
    v, vs = body_.sizing.voicing, body_.voicing
    o, fx, fy, fz = (np.asarray(a, float) for a in vs.frame)
    L, wall = float(v.window_length_mm), float(v.wall_at_window_mm)
    ts = float(np.sign(fy[0]) or 1.0)
    centre = o + 2.0 * fx + wall * fz                     # a little beyond the lip, on the outer face
    cV, cF = lv.crop(V, F, centre, 24.0)
    dark = (np.asarray(body_.cavity.V, float), np.asarray(body_.cavity.F), lv.DARK_COLOR)
    views = {"_dishtop": (tuple(-fz), tuple(-fx)),                                  # straight at the window face, the neck at the top
             "_dishside": (tuple(-0.5 * fz - 0.866 * ts * fy), tuple(-fx)),        # from the bulb side, 60 deg off the face
             "_dishlow": (tuple(-0.5 * fz - 0.866 * fx), tuple(fz * 0.866 - fx * 0.5))}   # from beyond the labium, back toward the neck
    for key, (look, up) in views.items():
        lv.render.VIEWS[key] = (look, up)
        try:
            p = lv.render.render_views([(cV, cF, lv.BODY_COLOR), dark], str(lv.IMG), prefix=tag, views=(key,), size_px=820)[0]
            target = str(lv.IMG / f"{tag}{key}.png")
            os.replace(p, target)
            files[key[1:]] = target
        except Exception as exc:                   # noqa: BLE001
            print(f"[{tag}] view {key} failed: {exc}", flush=True)
    return files, outline


lv.pictures = pictures
_plain_one = lv.one


def one(pid, name, P0):
    night_dish.LAST.clear()
    row = _plain_one(pid, name, P0)
    row["night"] = dict(night_dish.LAST)
    return row


lv.one = one

if __name__ == "__main__":
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    s3.main(argv)
    sys.stdout.flush()
