"""Round bowl, B4 refined: the half-width b of a centred bowl outline (ellipse a, xc, b in the voicing frame) that passes a set
gap from the LEFT thumb hole's edge (night_grids/thumb_holes.json), and the gaps it leaves to both holes (system Python).

    python Analizes_ocarinas/Low_voicing/b4_fit_side.py GAP a xc [a xc ...]
    ... --ref s3-zR4    (a moved thumb hole, H7 round: the places in night_grids/thumb_holes_s3-zR4.json)
"""
import json
import pathlib
import sys

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
REF = sys.argv[sys.argv.index("--ref") + 1] if "--ref" in sys.argv else None
if REF:
    sys.argv[sys.argv.index("--ref"):sys.argv.index("--ref") + 2] = []
TH = json.loads((HERE / "night_grids" / (f"thumb_holes_{REF}.json" if REF else "thumb_holes.json")).read_text(encoding="utf-8"))
th = np.linspace(0, 2 * np.pi, 20001)


def gap(a, xc, b, h, shift=0.0):
    x, y = xc + a * np.cos(th), shift + b * np.sin(th)
    return float(np.min(np.hypot(x - h["centre_xw"], y - h["centre_y"])) - h["radius"])


def solve(g, a, xc):
    lo, hi = 5.0, 30.0
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        if gap(a, xc, mid, TH["L_thumb"]) > g:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


if __name__ == "__main__":
    g = float(sys.argv[1])
    v = [float(s) for s in sys.argv[2:]]
    for a, xc in zip(v[::2], v[1::2]):
        b = solve(g, a, xc)
        print(f"a {a:5.2f} xc {xc:5.2f} (xw {xc - a:+.1f} to {xc + a:.1f}): b {b:.2f} -> outline gap L {gap(a, xc, b, TH['L_thumb']):.2f}, "
              f"R {gap(a, xc, b, TH['R_thumb']):.2f} mm; {2 * b:.1f} x {2 * a:.1f} mm")
    print("s3-xB4 outline (13, 11, 13): L", round(gap(13, 11, 13, TH["L_thumb"]), 2), "R", round(gap(13, 11, 13, TH["R_thumb"]), 2))
