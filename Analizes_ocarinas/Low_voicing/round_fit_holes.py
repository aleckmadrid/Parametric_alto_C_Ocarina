"""Round bowl run, family K (the owner, after the run: "the outer dish keep it 1mm or 2 mm away from the thumb holes"): the
bowl's outline sized so that its rim comes a set gap from the thumb holes' edges (system Python).

The holes are night_grids/thumb_holes.json (round_hole_gap.py: centre and radius at the outside, in plan, voicing frame). The
outline is the ray cutter's ellipse: its top fixed 2 mm above the window's upper edge (xc = a - 2), half-length a along the jet;
the solver finds the half-width b and the shift across (toward the tail, +y) for the gap to both holes, or b alone (centred
on the window) for the gap to the nearer, left hole.

    python Analizes_ocarinas/Low_voicing/round_fit_holes.py 1.6 2.1 2.6 --a 11.5
"""
import json
import pathlib
import sys

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
H = json.loads((HERE / "night_grids" / "thumb_holes.json").read_text(encoding="utf-8"))
T = np.linspace(0, 2 * np.pi, 4000, endpoint=False)


def gaps(a, b, shift):
    xc = a - 2.0
    px, py = xc + a * np.cos(T), shift + b * np.sin(T)
    return {k: float(np.min(np.hypot(px - h["centre_xw"], py - h["centre_y"])) - h["radius"]) for k, h in H.items()}


def solve_both(g, a):
    # bisection in two unknowns: b (sum of the gaps) and shift (their difference)
    b, sh = 15.0, 0.0
    for _ in range(200):
        d = gaps(a, b, sh)
        eL, eR = d["L_thumb"] - g, d["R_thumb"] - g
        b += 0.4 * 0.5 * (eL + eR)
        sh += 0.4 * 0.5 * (eR - eL)
    return b, sh, gaps(a, b, sh)


def solve_left(g, a):
    lo, hi = 5.0, 40.0
    for _ in range(80):
        b = 0.5 * (lo + hi)
        lo, hi = (b, hi) if gaps(a, b, 0.0)["L_thumb"] > g else (lo, b)
    return b, gaps(a, b, 0.0)


if __name__ == "__main__":
    a = float(sys.argv[sys.argv.index("--a") + 1]) if "--a" in sys.argv else 11.5
    for g in [float(x) for x in sys.argv[1:] if x[0].isdigit()]:
        b, sh, d = solve_both(g, a)
        print(f"gap {g:.2f} to both holes, a {a}: b {b:.2f} shift {sh:+.2f} -> {2 * a:.1f} x {2 * b:.1f} mm, gaps {d}")
        b1, d1 = solve_left(g, a)
        print(f"gap {g:.2f} to the left hole only, centred: b {b1:.2f} -> {2 * a:.1f} x {2 * b1:.1f} mm, gaps {d1}")
