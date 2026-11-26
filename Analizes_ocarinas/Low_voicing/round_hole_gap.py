"""Round bowl run: the two thumb holes in the voicing frame, and the gap from each hole's edge to the dish's outer edge on a
finished body (system Python, numpy and scipy).

The holes come from the wide grid of the bare round-window body (night_grids/wide_s3-oS1.npz, round_wide_grid.py): the places
where a ray from outside goes through the thumb face. The dish's outer edge on a trial is where its outside departs from the bare
body's by more than 0.03 mm (the crest's outer foot, when there is one). The gap is the least distance in plan (xw, y) from a
hole's edge to that changed surface.

    python Analizes_ocarinas/Low_voicing/round_hole_gap.py s3-xG8 [...]     -> night_grids/thumb_holes.json, a printout
    python Analizes_ocarinas/Low_voicing/round_hole_gap.py --ref s3-zR4 s3-zB4 [...]
        a moved thumb hole (H7 round): the holes and the bare outside from the bare body with the same move
        -> night_grids/thumb_holes_s3-zR4.json (thumb_holes.json, the template's places, is left as it is)
"""
import json
import pathlib
import sys

import numpy as np
from scipy import ndimage

HERE = pathlib.Path(__file__).resolve().parent
G = HERE / "night_grids"


REF = "s3-oS1"                       # the bare round-window body


def holes(ref=REF):
    g = np.load(G / f"wide_{ref}.npz")
    xs, ys, Z, wall = g["xw"], g["y"], g["z"], float(g["wall"])
    YY, XX = np.meshgrid(ys, xs, indexing="ij")
    # through the thumb face: the ray reaches the deck's inside (far below) or misses; only within the body's outline
    body = ndimage.binary_fill_holes(np.isfinite(Z) & (Z > -40))
    deep = (~np.isfinite(Z) | (Z < wall - 6.0)) & body
    lab, n = ndimage.label(deep)
    out = {}
    for k in range(1, n + 1):
        m = lab == k
        cx, cy = float(XX[m].mean()), float(YY[m].mean())
        if m.sum() < 300 or (abs(cy) < 6 and 0 < cx < 9):           # small specks, the window
            continue
        edge = m & ~ndimage.binary_erosion(m)
        ex, ey = XX[edge], YY[edge]
        A = np.column_stack([2 * ex, 2 * ey, np.ones_like(ex)])
        s = np.linalg.lstsq(A, ex ** 2 + ey ** 2, rcond=None)[0]
        r = float(np.sqrt(s[2] + s[0] ** 2 + s[1] ** 2))
        name = "L_thumb" if cy < 0 else "R_thumb"
        out[name] = dict(centre_xw=float(s[0]), centre_y=float(s[1]), radius=r, edge=np.column_stack([ex, ey]).tolist())
    return out


def gap(trial, H, ref=REF):
    b = np.load(G / f"wide_{ref}.npz")
    t = np.load(G / f"wide_{trial}.npz")
    xs, ys = b["xw"], b["y"]
    YY, XX = np.meshgrid(ys, xs, indexing="ij")
    Zb, Zt = b["z"], t["z"]
    ok = np.isfinite(Zb) & np.isfinite(Zt) & (Zb > float(b["wall"]) - 6.0) & (Zt > float(b["wall"]) - 6.0)
    changed = ok & (np.abs(Zt - Zb) > 0.03)
    pts = np.column_stack([XX[changed], YY[changed]])
    res = {}
    for name, h in H.items():
        e = np.asarray(h["edge"])
        far = np.hypot(pts[:, 0] - h["centre_xw"], pts[:, 1] - h["centre_y"]) < h["radius"] + 15.0
        p = pts[far]
        res[name] = float(min(np.min(np.hypot(p[:, 0] - x, p[:, 1] - y)) for x, y in e[::2])) if len(p) else None
    return res


def ref_arg(argv):
    """(reference, the other arguments) from `--ref NAME` (default s3-oS1)."""
    if "--ref" not in argv:
        return REF, argv
    i = argv.index("--ref")
    return argv[i + 1], argv[:i] + argv[i + 2:]


def holes_file(ref=REF):
    return G / ("thumb_holes.json" if ref == REF else f"thumb_holes_{ref}.json")


if __name__ == "__main__":
    ref, names = ref_arg(sys.argv[1:])
    H = holes(ref)
    holes_file(ref).write_text(json.dumps({k: {kk: v for kk, v in h.items() if kk != "edge"} for k, h in H.items()}, indent=1), encoding="utf-8")
    for k, h in H.items():
        print(k, f"centre xw {h['centre_xw']:.2f}, y {h['centre_y']:.2f}, radius {h['radius']:.2f} (at the outside, in plan)")
    for t in names:
        print(t, "gap from the hole's edge to the dish's outer edge:", {k: (round(v, 2) if v is not None else None) for k, v in gap(t, H, ref).items()})
