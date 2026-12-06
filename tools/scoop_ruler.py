"""The scoop around the window measured from crest to crest, as the rough sculpt's was (plain Python, numpy only).

    python tools/scoop_ruler.py addon_out/P4-bowl-sculpt-grip-75/P4-bowl-sculpt-grip-75.stl [more STL files] [--preset P4]

The report's "measured ... mm deep" is the most the bowl's cut removes under the outside. A straightedge laid on the
thumb face reads something else, and that is how the sculpt's scoop was measured (docs/11, prompts/sculpt-scoop-
iterations.md). This script reads the STL back from disk and lays that straightedge at fixed stations:

1. The top profile: the highest point of the mesh along a section plane, 0.1 mm apart, in the voicing frame (xw from
   the windway exit along the jet, y across it, z out of the window's inner plane; exit_corner_plastic.frame_of).
2. The crests: the highest point of the profile on each side of the hole. Width or length is the distance between them.
3. The depth: the largest gap under the straight line through the two crests, normal to it, outside the hole.

4. The dish through the window's centre: the gap under that line at |y| = 6, 7 and 8 mm, the mean of the two sides.
   This is the like-for-like depth: the sculpt read the same way, at the same shares of the body's section, gives
   1.98, 1.65 and 1.28 mm on the 75 cm3 body (prompts/sculpt-scoop-iterations.md).
5. Smoothness: the largest change of the profile's slope over 0.6 mm between the window's wall and the crest, on the
   section across the window's widest point (the section the add-on renders as section_window_across.png). The start
   build has 18 deg; a flat floor (bowl_floor_exponent 3) brought it to 31 deg and more, and it showed. And the
   bank: how much the slope climbs again on the way out to the crest. A plain dish has 0 (its slope only falls); a
   flat beside the window with a steep rim behind it has 10 deg, which reads as a step in the section.

Stations (the same for every body, so the rows compare): across the jet at xw 10.0 and xw 4.4, within |y| <= 22 mm,
the hole taken as |y| < 7.9 mm; along the jet at y 0 and y +-10, within xw -6 to 24 mm. On the centre line the gap is
the window and its ramp, so only the length is given, and the neck-side crest's distance to the window's centre. The
land over the exit is flat, so its crest there is the point nearest the hole within 0.05 mm of the land's top.

The preset is the body id up to its volume unless --preset is given. It changes nothing and adds no check.
"""
from __future__ import annotations

import json
import math
import pathlib
import sys

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

STEP_MM = 0.1
OFF_MM = 0.003                 # the section planes stand this far off the mesh's own round numbers
ACROSS_AT_XW_MM = (10.0, 4.4)  # the start bowl's centre and the window's centre
ACROSS_REACH_MM, HOLE_HALF_MM = 22.0, 7.9
WIDEST_XW_MM = 4.24            # the window's widest point: the add-on's own across section
DISH_AT_Y_MM = (6.0, 7.0, 8.0) # the dish's depth is read here on the section through the window's centre
ALONG_AT_Y_MM = (0.0, 10.0, -10.0)
ALONG_RANGE_MM = (-6.0, 24.0)
ALONG_SPLIT_XW_MM = 8.0        # beside the hole the crests are looked for on each side of this
CENTRE_HOLE_XW_MM = (-0.35, 18.05)   # on the centre line: the exit wall to just short of the ramp's end
LAND_TIE_MM = 0.05             # the land over the exit is flat: its crest is the point nearest the hole within this of its top
BELOW_MM = -2.5                # a profile point lower than this is inside a hole


def load_stl(path) -> np.ndarray:
    """The triangles of a binary STL, (n, 3, 3)."""
    raw = np.fromfile(path, dtype=np.uint8)
    n = int(np.frombuffer(raw[80:84].tobytes(), "<u4")[0])
    if len(raw) != 84 + 50 * n:
        raise ValueError(f"{path}: not a binary STL")
    rec = np.dtype([("n", "<f4", 3), ("v", "<f4", (3, 3)), ("a", "<u2")])
    return np.frombuffer(raw[84:].tobytes(), dtype=rec)["v"].astype(float)


def top_profile(T, axis: int, at: float, s) -> np.ndarray:
    """Highest z of the triangles T (n, 3, 3) at the samples s along `axis` (0 = xw, 1 = y), the other one held at `at`."""
    c = 1 - axis
    z = np.full(len(s), -np.inf)
    for t in T[(T[:, :, c].min(1) <= at) & (T[:, :, c].max(1) >= at)]:
        pts = []
        for i in range(3):                                   # the plane cuts the triangle in a segment
            a, b = t[i], t[(i + 1) % 3]
            if (a[c] - at) * (b[c] - at) <= 0 and a[c] != b[c]:
                pts.append(a + (at - a[c]) / (b[c] - a[c]) * (b - a))
        if len(pts) < 2:
            continue
        p, q = sorted(pts[:2], key=lambda v: v[axis])
        m = (s >= p[axis]) & (s <= q[axis])
        if m.any():
            w = (s[m] - p[axis]) / max(q[axis] - p[axis], 1e-12)
            z[m] = np.maximum(z[m], p[2] + w * (q[2] - p[2]))
    return np.where(z < BELOW_MM, np.nan, z)


def crest(s, z, lo: float, hi: float, hole_lo: float, hole_hi: float, left_tie: float = 0.0):
    """(left crest, right crest, depth): the highest point of the profile on each side of the hole within [lo, hi], and
    the largest gap under the line through them, normal to it, outside the hole. left_tie: on the left, the point
    nearest the hole that is within this of the highest (a flat land has no highest point)."""
    ok = (s >= lo) & (s <= hi) & np.isfinite(z)
    left, right = np.nonzero(ok & (s < hole_lo))[0], np.nonzero(ok & (s > hole_hi))[0]
    i, j = left[z[left] >= z[left].max() - left_tie][-1], right[np.argmax(z[right])]
    slope = (z[j] - z[i]) / (s[j] - s[i])
    gap = (z[i] + slope * (s - s[i]) - z) / math.hypot(1.0, slope)
    between = ok & (s > s[i]) & (s < s[j]) & ((s < hole_lo) | (s > hole_hi))
    return float(s[i]), float(s[j]), max(float(gap[between].max()), 0.0) if between.any() else 0.0


def gaps_at(s, z, a: float, b: float, at) -> list:
    """The gap under the line through the crests at s = a and s = b, at +-each station of `at` (the two sides' mean)."""
    i, j = int(np.argmin(np.abs(s - a))), int(np.argmin(np.abs(s - b)))
    slope = (z[j] - z[i]) / (s[j] - s[i])
    gap = (z[i] + slope * (s - s[i]) - z) / math.hypot(1.0, slope)
    return [float(np.nanmean([gap[np.argmin(np.abs(s - y))], gap[np.argmin(np.abs(s + y))]])) for y in at]


def slope_break(s, z, span_mm: float = 0.6) -> tuple:
    """(break, bank) in degrees, the worse side: the largest change of slope angle over span_mm between the window's
    wall and the crest, and the largest climb of the slope going outward from 5.5 mm to the crest."""
    worst, bank = 0.0, 0.0
    for sign in (1.0, -1.0):
        m = (sign * s > 4.0) & (sign * s < 20.0) & np.isfinite(z) & (z > 2.0)
        y, zz = sign * s[m], z[m]
        o = np.argsort(y)
        y, zz = y[o][2:-2], np.convolve(zz[o], np.ones(5) / 5.0, mode="valid")       # 0.5 mm running mean: the facets
        ang = np.degrees(np.arctan(np.gradient(zz, y)))
        n, crest = int(round(span_mm / STEP_MM)), int(np.argmax(zz))
        if crest > n:
            worst = max(worst, float(np.abs(ang[n:] - ang[:-n])[:crest - n].max()))
        a = ang[(y >= 5.5) & (np.arange(len(y)) <= crest)]
        if len(a) > 1:
            bank = max(bank, float((a - np.minimum.accumulate(a)).max()))
    return worst, bank


def measure(T, frame, L: float) -> dict:
    """The ruler's readings; T (n, 3, 3) in body coordinates, L the window's length."""
    o, fx, fy, fz = (np.asarray(a, float) for a in frame)
    D = T - o
    Q = np.stack([D @ fx + L, D @ fy, D @ fz], axis=2)                       # xw, y, z
    Q = Q[(Q[:, :, 2].max(1) > BELOW_MM) & (np.abs(Q[:, :, 1]).min(1) < 30.0) & (Q[:, :, 0].min(1) < 30.0) & (Q[:, :, 0].max(1) > -12.0)]
    ys = np.arange(-ACROSS_REACH_MM - 2.0, ACROSS_REACH_MM + 2.0 + 1e-9, STEP_MM)
    xs = np.arange(ALONG_RANGE_MM[0] - 2.0, ALONG_RANGE_MM[1] + 2.0 + 1e-9, STEP_MM)
    out = {"across": {}, "along": {}}
    for xw in ACROSS_AT_XW_MM:
        z = top_profile(Q, 1, xw + OFF_MM, ys)
        a, b, d = crest(ys, z, -ACROSS_REACH_MM, ACROSS_REACH_MM, -HOLE_HALF_MM, HOLE_HALF_MM)
        out["across"][xw] = dict(crests=(a, b), width_mm=b - a, depth_mm=d, dish_mm=gaps_at(ys, z, a, b, DISH_AT_Y_MM))
    for y in ALONG_AT_Y_MM:
        hole = CENTRE_HOLE_XW_MM if y == 0.0 else (ALONG_SPLIT_XW_MM, ALONG_SPLIT_XW_MM)
        a, b, d = crest(xs, top_profile(Q, 0, y + OFF_MM, xs), *ALONG_RANGE_MM, *hole, left_tie=LAND_TIE_MM if y == 0.0 else 0.0)
        out["along"][y] = dict(crests=(a, b), length_mm=b - a, depth_mm=d)
    out["neck_rim_to_window_centre_mm"] = 0.5 * L - out["along"][0.0]["crests"][0]
    out["slope_break_deg"], out["bank_deg"] = slope_break(ys, top_profile(Q, 1, WIDEST_XW_MM + OFF_MM, ys))
    return out


def _self_check() -> None:
    """A ring crest at +-12 on a face that falls 0.02 d^2 either side of it: 24 wide, 0.32 deep at the hole's edge (8)."""
    s = np.arange(-20.0, 20.0 + 1e-9, 0.1)
    a, b, d = crest(s, 5.0 - 0.02 * (np.abs(s) - 12.0) ** 2, -20.0, 20.0, -8.0, 8.0)
    assert abs(a + 12.0) < 1e-6 and abs(b - 12.0) < 1e-6 and abs(d - 0.32) < 0.01, (a, b, d)
    tri = np.array([[[0.0, -1.0, 1.0], [10.0, -1.0, 2.0], [5.0, 1.0, 1.5]]])            # one sloping triangle, cut at y = 0
    z = top_profile(tri, 0, 0.0, np.array([2.5, 5.0, 7.5]))
    assert np.allclose(z, [1.25, 1.5, 1.75]), z
    brk, bank = slope_break(s, np.where(np.abs(s) < 10.0, 3.0, 3.0 + 0.5 * (np.abs(s) - 10.0)))        # a flat, then a 27 deg bank
    assert brk > 20.0 and bank > 20.0, (brk, bank)
    brk, bank = slope_break(s, 5.0 - 0.02 * (np.abs(s) - 12.0) ** 2)                                  # a plain dish
    assert brk < 2.0 and bank < 0.5, (brk, bank)
    assert abs(gaps_at(s, 5.0 - 0.02 * (np.abs(s) - 12.0) ** 2, -12.0, 12.0, [8.0])[0] - 0.32) < 1e-6


def main(argv) -> int:
    from ocarina_addon import presets
    from tools import exit_corner_plastic as ecp
    _self_check()
    pid = None
    if "--preset" in argv:
        i = argv.index("--preset")
        pid, argv = argv[i + 1], argv[:i] + argv[i + 2:]
    print("| Body | Across at xw 10: width (crests at y) | depth | Across at xw 4.4: width | dish at |y| 6 / 7 / 8 | Along the centre line: length (crests at xw) | "
          "Neck-side crest to the window's centre | Along at y +10 / -10: depth | Slope break at the window's edge / bank |")
    print("| --- | --- | --- | --- | --- | --- | --- | --- | --- |")
    for stl in argv:
        path = pathlib.Path(stl)
        g = json.loads(path.with_name(path.stem + "_checks.json").read_text(encoding="utf-8"))["measurements"]["voicing"]
        r = measure(load_stl(path), ecp.frame_of(presets.get_preset(pid or ecp.preset_of(path.stem))), float(g["window_length_mm"]))
        a10, a44, c0 = r["across"][10.0], r["across"][4.4], r["along"][0.0]
        print(f"| {path.stem} | {a10['width_mm']:.1f} mm ({a10['crests'][0]:+.1f} / {a10['crests'][1]:+.1f}) | {a10['depth_mm']:.2f} mm | "
              f"{a44['width_mm']:.1f} mm | {' / '.join(f'{v:.2f}' for v in a44['dish_mm'])} mm | {c0['length_mm']:.1f} mm ({c0['crests'][0]:+.1f} / {c0['crests'][1]:+.1f}) | "
              f"{r['neck_rim_to_window_centre_mm']:.1f} mm | {r['along'][10.0]['depth_mm']:.2f} / {r['along'][-10.0]['depth_mm']:.2f} mm | {r['slope_break_deg']:.0f} / {r['bank_deg']:.0f} deg |", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
