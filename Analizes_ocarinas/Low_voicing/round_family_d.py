"""Round bowl run, family D: one analytic bowl through the labium, solved from three conditions (system Python, no build).

    1. at the labium edge (xw = L = 8.89, y = 0) it passes through the top of the edge, z = 0.4 mm, rising at the rule's 20 deg
       along the jet;
    2. at the window's upper edge (xw = 0) it leaves 1.6 mm over the windway roof: z = 1.67 + 1.6 = 3.27 mm;
    3. it meets the outside at the rim (the outside's height read from the cutter grid of s3-xC3: the 6 mm face of P4).

Shapes: a paraboloid of revolution z = z0 + ((x - xc)^2 + y^2) / (2 R), a sphere of radius R, and an elliptic paraboloid with
its own radius across (Ry). Also the variant that makes the add-on's labium check read 20 deg (the check fits a line to the top
surface at 0.5, 1, 1.5, 2, 3, 4 mm beyond the lip) instead of condition 1's slope at the edge itself.

    python Analizes_ocarinas/Low_voicing/round_family_d.py      -> prints the table; night_grids/family_d.json
"""
import json
import pathlib

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
L, e, tan20 = 8.89, 0.4, np.tan(np.radians(20.0))
z_up = 1.67 + 1.6
g = np.load(HERE / "night_grids" / "cut_s3-xC3.npz")
xs, ys, S = g["xs"], g["ys"], g["S"]
SS = np.array([0.5, 1.0, 1.5, 2.0, 3.0, 4.0])


def S_at(x, y):
    i = np.clip(np.searchsorted(xs, x), 1, len(xs) - 1)
    j = np.clip(np.searchsorted(ys, y), 1, len(ys) - 1)
    return float(S[j, i])


def check_angle(zf):
    zt = np.array([zf(L + s) for s in SS])
    k = np.polyfit(SS, zt, 1)
    return float(np.degrees(np.arctan(k[0]))), float(np.abs(np.polyval(k, SS) - zt).max())


def rim(zf_xy, xc):
    """Where the surface meets the outside, along the jet (both ways) and across through xc: extents and depth at the window."""
    out = {}
    for name, (dx, dy) in dict(down=(1, 0), up=(-1, 0), side=(0, 1)).items():
        r = 0.0
        while r < 40:
            x, y = xc + r * dx, r * dy
            if zf_xy(x, y) >= S_at(x, y):
                break
            r += 0.05
        out[name] = r
    return out


res = {}
# 1. paraboloid of revolution through conditions 1 and 2 (slope at the edge itself)
#    (L - xc) / R = tan20;  (xc^2 - (L - xc)^2) / (2R) = z_up - e
R = (L * L) / (2 * (z_up - e) + 2 * L * tan20)
d = tan20 * R
xc = L - d
z0 = e - d * d / (2 * R)
zf = lambda x, y=0.0: z0 + ((x - xc) ** 2 + y * y) / (2 * R)          # noqa: E731
ang, resid = check_angle(lambda x: zf(x))
rr = rim(zf, xc)
res["paraboloid, slope at the edge"] = dict(R=R, xc=xc, z0=z0, check_angle_deg=ang, check_residual_mm=resid,
                                           width_across_mm=2 * rr["side"], length_along_mm=rr["up"] + rr["down"],
                                           depth_at_window_mm=S_at(L / 2, 4.5) - zf(L / 2, 4.5), depth_most_mm=S_at(xc, 0) - z0)
# 2. paraboloid through z(L) = e and z(0) = z_up whose fitted slope over 0.5..4 mm (the add-on's check) is 20 deg: for each R the
#    two heights give xc = (2 (z_up - e) R + L^2) / (2 L); bisection on R for the check's angle
def _par(Rq):
    xq = (2 * (z_up - e) * Rq + L * L) / (2 * L)
    zq = e - (L - xq) ** 2 / (2 * Rq)
    return xq, zq


lo_, hi_ = 3.0, 200.0
for _ in range(80):
    R2 = 0.5 * (lo_ + hi_)
    xc2, z02 = _par(R2)
    a_, _r = check_angle(lambda x: z02 + (x - xc2) ** 2 / (2 * R2))
    lo_, hi_ = (R2, hi_) if a_ > 20.0 else (lo_, R2)
zf2 = lambda x, y=0.0: z02 + ((x - xc2) ** 2 + y * y) / (2 * R2)     # noqa: E731
ang2, resid2 = check_angle(lambda x: zf2(x))
rr2 = rim(zf2, xc2)
res["paraboloid, check reads 20 deg"] = dict(R=R2, xc=xc2, z0=z02, z_at_upper_edge=zf2(0.0), check_angle_deg=ang2, check_residual_mm=resid2,
                                             slope_at_edge_deg=float(np.degrees(np.arctan((L - xc2) / R2))),
                                             width_across_mm=2 * rr2["side"], length_along_mm=rr2["up"] + rr2["down"],
                                             depth_at_window_mm=S_at(L / 2, 4.5) - zf2(L / 2, 4.5), depth_most_mm=S_at(xc2, 0) - z02)
# 3. sphere through conditions 1 and 2: centre (xc, zc), z = zc - sqrt(R^2 - (x - xc)^2 - y^2)
best = None
for Rs in np.arange(4.0, 40.0, 0.01):
    a = Rs * np.sin(np.arctan(tan20))
    xcs = L - a
    zcs = e + Rs * np.cos(np.arctan(tan20))
    if xcs ** 2 >= Rs ** 2:
        continue
    zu = zcs - np.sqrt(Rs ** 2 - xcs ** 2)
    if best is None or abs(zu - z_up) < best[0]:
        best = (abs(zu - z_up), Rs, xcs, zcs)
_, Rs, xcs, zcs = best
zfs = lambda x, y=0.0: zcs - np.sqrt(max(Rs ** 2 - (x - xcs) ** 2 - y * y, 0.0))   # noqa: E731
angs, resids = check_angle(lambda x: zfs(x))
rrs = rim(zfs, xcs)
res["sphere, slope at the edge"] = dict(R=Rs, xc=xcs, z_bottom=zcs - Rs, check_angle_deg=angs, check_residual_mm=resids,
                                        width_across_mm=2 * rrs["side"], length_along_mm=rrs["up"] + rrs["down"],
                                        depth_most_mm=S_at(xcs, 0) - (zcs - Rs))
# 4. the photo's proportions asked of a paraboloid: 25 mm across, 2.5 mm deep at the rim of the window -> its R, and what that
#    R does at the lip and the upper edge
Rp = (12.5 ** 2) / (2 * 2.5)
res["paraboloid at the photo's proportions (25 mm, 2.5 mm deep)"] = dict(
    R=Rp, note="for its slope at the lip to be 20 deg its bottom must lie tan20 * R = %.1f mm upstream of the lip, i.e. %.1f mm "
               "beyond the window's upper edge toward the neck; it then rises only %.2f mm from the bottom to the upper edge, "
               "so with the lip at 0.4 mm the upper edge would be at %.2f mm, under the 3.27 mm the windway roof needs"
               % (tan20 * Rp, tan20 * Rp - L, (L - tan20 * Rp) ** 2 / (2 * Rp) if tan20 * Rp > L else 0.0,
                  e - (tan20 * Rp) ** 2 / (2 * Rp) + (0 - (L - tan20 * Rp)) ** 2 / (2 * Rp)))
for k, v in res.items():
    print(k)
    for kk, vv in v.items():
        print(f"   {kk}: {vv:.3f}" if isinstance(vv, float) else f"   {kk}: {vv}")
(HERE / "night_grids" / "family_d.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
