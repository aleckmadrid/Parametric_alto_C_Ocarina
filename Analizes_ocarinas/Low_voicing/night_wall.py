"""The wall under the dish: the least distance from the outside to the chamber over the dish, outside the window's own cut
(system Python, numpy + scipy). The add-on's checks measure the wall at the holes and the least plastic (1.32 mm); the rule of
the night (at least 4 mm under the dish) is measured here.

    python Analizes_ocarinas/Low_voicing/night_wall.py s3-nB4 ...       (or no names: every night trial with a grid)

Zone: points of the height grid that lie below the plain thick skin by 0.1 mm or more (the dish), at least 1 mm outside the
window's cut at the outer face (the 18.7 x 14.8 mm ellipse of the rule's cut, measured on the grid as the region below the
outer face's level next to the window), and away from the holes. Writes night_grids/wall.json.
"""
import json
import pathlib
import struct
import sys

import numpy as np
from scipy.spatial import cKDTree

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
GRIDS = HERE / "night_grids"


def read_stl(path):
    data = pathlib.Path(path).read_bytes()
    n = struct.unpack("<I", data[80:84])[0]
    rec = np.frombuffer(data[84:84 + n * 50], dtype=np.dtype([("n", "<f4", 3), ("v", "<f4", (3, 3)), ("a", "<u2")]))
    return rec["v"].astype(float)


def point_tri_dist(p, T):
    """Distances from points p (m, 3) to triangles T (m, k, 3, 3), least over k (Ericson's closest point)."""
    a, b, c = T[..., 0, :], T[..., 1, :], T[..., 2, :]
    p = p[:, None, :]
    ab, ac, ap = b - a, c - a, p - a
    d1, d2 = (ab * ap).sum(-1), (ac * ap).sum(-1)
    bp = p - b
    d3, d4 = (ab * bp).sum(-1), (ac * bp).sum(-1)
    cp = p - c
    d5, d6 = (ab * cp).sum(-1), (ac * cp).sum(-1)
    va = d3 * d6 - d5 * d4
    vb = d5 * d2 - d1 * d6
    vc = d1 * d4 - d3 * d2
    den = np.where(np.abs(va + vb + vc) < 1e-18, 1e-18, va + vb + vc)
    v, w = vb / den, vc / den
    q = a + v[..., None] * ab + w[..., None] * ac                       # inside the face
    def seg(x, y):
        t = np.clip(((p - x) * (y - x)).sum(-1) / np.maximum(((y - x) ** 2).sum(-1), 1e-18), 0, 1)
        return x + t[..., None] * (y - x)
    cands = [q, seg(a, b), seg(b, c), seg(c, a)]
    inside = (va >= 0) & (vb >= 0) & (vc >= 0)
    dist = np.stack([np.linalg.norm(p - x, axis=-1) for x in cands], 0)
    dq = np.where(inside, dist[0], np.inf)
    return np.minimum(dq, dist[1:].min(0)).min(-1)


def wall_under_dish(trial, ref_grid="P4_s3-u6"):
    g = np.load(GRIDS / f"P4_{trial}.npz")
    xw, y, Z = g["xw"], g["y"], g["z"]
    L, wall = float(g["L"]), float(g["wall"])
    o, fx, fy, fz = g["frame"]
    r = json.loads((HERE / "trials_s3" / f"P4_{trial}.json").read_text(encoding="utf-8"))
    bid = r["body_id"]
    air = read_stl(ROOT / "addon_out" / bid / f"{bid}_air_capped.stl")
    nrm = np.cross(air[:, 1] - air[:, 0], air[:, 2] - air[:, 0])
    nrm /= np.maximum(np.linalg.norm(nrm, axis=1), 1e-18)[:, None]
    air = air[np.abs(nrm @ fz) > 0.5]                                     # the chamber's faces under the dish, not the holes' bores
    cen = air.mean(axis=1)
    tree = cKDTree(cen)
    YY, XX = np.meshgrid(y, xw, indexing="ij")
    H = Z - wall
    ok = np.isfinite(H) & (H > -4.5)
    # the window's own cut: below the outer face within 11 mm of the window's middle, plus 1 mm; and the ramp's strip
    near_win = (np.hypot(XX - 0.5 * L - 4.0, YY) < 12.5) & (H < 0.05)
    grow = near_win.copy()
    for _ in range(10):                                                   # 1 mm on the 0.1 mm grid
        grow |= np.roll(grow, 1, 0) | np.roll(grow, -1, 0) | np.roll(grow, 1, 1) | np.roll(grow, -1, 1)
    holes = ~ok & ~(np.hypot(XX - 0.5 * L, YY) < 8.0)                  # the holes (not the window's throat)
    for _ in range(45):                                                  # keep 4.5 mm off every hole's bore
        holes |= np.roll(holes, 1, 0) | np.roll(holes, -1, 0) | np.roll(holes, 1, 1) | np.roll(holes, -1, 1)
    zone = ok & ~grow & ~holes & (XX > 0.5) & (((XX - 12.0) / 13.0) ** 2 + (YY / 19.5) ** 2 < 1.0)    # the dishes' area
    pts = (o[None] + (XX[zone] - L)[:, None] * fx + YY[zone][:, None] * fy + Z[zone][:, None] * fz)
    _, idx = tree.query(pts, k=12)
    d = point_tri_dist(pts, air[idx])
    k = int(np.argmin(d))
    res = dict(trial=trial, points=int(zone.sum()), wall_least_mm=float(d.min()),
               at_xw_mm=float(XX[zone][k]), at_y_mm=float(YY[zone][k]), at_height_mm=float(H[zone][k]),
               share_under_4mm=float((d < 4.0 - 1e-3).mean()))
    return res


if __name__ == "__main__":
    names = sys.argv[1:] or sorted(p.stem[3:] for p in GRIDS.glob("P4_s3-n*.npz"))
    out_p = GRIDS / "wall.json"
    allr = json.loads(out_p.read_text(encoding="utf-8")) if out_p.exists() else {}
    for t in names:
        try:
            res = wall_under_dish(t)
        except FileNotFoundError as exc:
            print(t, "missing", exc)
            continue
        allr[t] = res
        print(json.dumps(res))
    out_p.write_text(json.dumps(allr, indent=1), encoding="utf-8")
