"""A volume bypass beside a hole, inside the chamber (docs/15 section 4, step 2c; 2026-12-08). A trial, code only.

Two shapes, built as plastic walls cut from the chamber's air, standing on the chamber wall around one hole:
- "pocket": a closed box of air beside the hole, its near wall on the hole's far edge, open to the chamber only through
  a neck (a slot on the chamber floor through the near wall).
- "trunk": a channel along the face, as wide as the hole, roofed and closed at its far end; the hole sits under the
  roof at the open end (the mouth on the hole's near edge), or beyond the roof (roof "beyond").

Frame (per hole): s along the face in plan (direction_deg from the body's +x, toward the tail at 0), u across it, w
into the chamber (+z for a thumb hole, -z for a finger hole). Heights are taken above the face: the chamber's lowest
air in each column, bridged over the hole's own pocket along s (a grey closing FACE_BRIDGE_MM long) and smoothed
FACE_SMOOTH_MM along s. This is the recipe of tools/bypass_trunk_network.py (the cell-network study that chose the
shapes), so the built roof follows the same face. The floor of the channel and of the pocket is the chamber wall.

The walls are drawn from a field (negative in the plastic) with marching tetrahedra (partitions.py), the box's own
planes in (s, u, height). They run down past the chamber wall, so the Boolean joins them to it. The bypass's air is
part of the chamber's air: the loft's volume solve gives the plastic back, and the capped air (V0) counts the
bypass's air too. A bypass changes only the chamber, not the window: it is not in the voicing hash.
shortcut: sharp inner corners (the grid's 0.3 mm), no fillet where a wall meets the chamber; add the sheet's
quarter-round if a print shows a crack or a stress line there.
"""
from __future__ import annotations

import math

import numpy as np

from . import meshutil
from .partitions import marching_tets

GRID_MM = 0.3
WALL_MM = 1.2               # three 0.4 mm lines (the network study's wall)
FACE_BRIDGE_MM = 26.0       # the face bridges the hole's pocket (a dimple about 23 mm across on the prefab) along s
FACE_SMOOTH_MM = 3.0        # ... then is smoothed along s, so the roof has no step at the dimple's far rim
MARGIN_MM = 2.0             # the field's grid beyond the walls
ROOM_SHARE = 0.95           # this share of the bypass's plan must lie over the chamber's air, or the body has no room
BORE_CLEAR_MM = 2.0         # the walls stay this far outside every other hole's bore
OPEN_MM = 0.5               # an open end (a trunk's mouth, a slot) runs on this far past its wall
BORE_GAP_MM = 0.15          # walls beside the hole's own bore stand this far off it (2026-12-08): a wall exactly tangent
#                             to the bore leaves slivers where the bore's cutter (a polygon a little outside the circle)
#                             grazes it. So a trunk is the hole's width plus 0.3 mm, and a pocket's near wall stands
#                             0.15 mm past the hole's far edge.
DEFAULTS = dict(
    trunk=dict(length_mm=35.0, depth_mm=9.0, width_mm=None, roof="mouth"),
    pocket=dict(air_cm3=1.9, width_mm=14.0, depth_mm=10.0, neck_mm=(4.0, 3.0), length_max_mm=40.0),
)
COMMON = dict(hole=None, kind=None, wall_mm=WALL_MM, direction_deg=0.0)


def spec_of(raw: dict) -> dict:
    """The bypass's settings with the defaults filled in. Raises ValueError for an unknown key or a bad value."""
    raw = dict(raw or {})
    kind = raw.get("kind")
    if kind not in DEFAULTS or not raw.get("hole"):
        raise ValueError(f"chamber_bypass needs hole (a hole's name) and kind ({' or '.join(DEFAULTS)})")
    spec = dict(COMMON, **DEFAULTS[kind])
    unknown = sorted(set(raw) - set(spec))
    if unknown:
        raise ValueError(f"chamber_bypass ({kind}) does not know {', '.join(unknown)}")
    spec.update(raw)
    lengths = ["wall_mm", "depth_mm"] + (["length_mm"] if kind == "trunk" else ["air_cm3", "width_mm", "length_max_mm"])
    if spec.get("width_mm") is not None:
        lengths.append("width_mm")
    if not all(math.isfinite(float(spec[k])) and float(spec[k]) > 0.0 for k in lengths):
        raise ValueError("chamber_bypass: " + ", ".join(lengths) + " must be positive")
    if kind == "trunk" and spec["roof"] not in ("mouth", "beyond"):
        raise ValueError("chamber_bypass: a trunk's roof starts at its mouth ('mouth') or beyond the hole ('beyond')")
    if kind == "pocket":
        wn, hn = (float(x) for x in spec["neck_mm"])
        if not (0.0 < wn < float(spec["width_mm"]) and 0.0 < hn < float(spec["depth_mm"])):
            raise ValueError("chamber_bypass: the neck slot must be narrower and lower than the pocket")
        spec["neck_mm"] = (wn, hn)
    return spec


def _sliding(z, n: int, fn):
    """fn over a window of n points along axis 0 (the edges mirrored)."""
    p = np.pad(z, ((n // 2, n // 2),) + ((0, 0),) * (z.ndim - 1), mode="symmetric")
    return fn(np.lib.stride_tricks.sliding_window_view(p, n, axis=0)[:len(z)], axis=-1)


def face_of(floor, h: float):
    """The face under the bypass from the lowest air per column (rows along s): grey closing, then a Gaussian, along s."""
    n = int(round(FACE_BRIDGE_MM / h)) | 1
    z = _sliding(_sliding(floor, n, np.max), n, np.min)
    sig = FACE_SMOOTH_MM / h
    x = np.arange(-int(4 * sig + 0.5), int(4 * sig + 0.5) + 1)
    g = np.exp(-0.5 * (x / sig) ** 2)
    g /= g.sum()
    p = np.pad(z, ((len(x) // 2, len(x) // 2), (0, 0)), mode="symmetric")
    return np.stack([np.convolve(p[:, j], g, mode="valid") for j in range(z.shape[1])], axis=1)


def _slab(x, lo, hi):
    return np.maximum(lo - x, x - hi)


def _air_below(cols, top):
    """Air length in each column below the height `top` (per column)."""
    out = np.zeros(top.shape)
    for (i, j), segs in cols.items():
        out[i, j] = sum(max(0.0, min(b, top[i, j]) - a) for a, b in segs)
    return out


def inner_end(tree, hole):
    """The hole's inner end on this air (tree: its BVH). A thumb pocket (body.thumb_pockets) moves the chamber out along
    the axis after the layout put the centre on the loft (on the prefab's R_thumb 4.5 mm deeper, 0.45 mm off in plan;
    2026-12-08). The layout's centre when the air is not there."""
    c0, axis = np.asarray(hole.centre, float), np.asarray(hole.axis, float)
    start = c0 - 5.0 * axis
    hit = meshutil.ray_hits(tree, start, axis, 30.0, limit=1) if meshutil.inside(tree, start) else []
    return start + axis * hit[0][0] if hit else c0


def cut_bypass(air, holes, raw_spec: dict, labium=None, keepout_mm: float | None = None, *, seal: bool = False):
    """The chamber air (V, F) with the bypass's walls cut from it, and a record. The record's "solid" is the plastic that
    was air, as a closed mesh. seal: close the neck or the mouth too (for the tests: the bypass's air comes out as a
    shell of its own). Raises ValueError when the body has no room for it beside the hole."""
    spec = spec_of(raw_spec)
    by = {h.name: h for h in holes}
    if spec["hole"] not in by:
        raise ValueError(f"chamber_bypass: no hole {spec['hole']} on this body")
    hole, kind, t, depth = by[spec["hole"]], spec["kind"], float(spec["wall_mm"]), float(spec["depth_mm"])
    c0, axis = np.asarray(hole.centre, float), np.asarray(hole.axis, float)
    c = inner_end(meshutil.bvh(*air), hole)
    r = 0.5 * float(hole.d_mm)
    up = np.array([0.0, 0.0, 1.0 if axis[2] < 0.0 else -1.0])          # into the chamber
    th = math.radians(float(spec["direction_deg"]))
    e_s = np.array([math.cos(th), math.sin(th), 0.0])
    e_u = np.cross(up, e_s)                                             # (e_s, e_u, up) is right-handed
    w_in = float(spec["width_mm"]) if spec.get("width_mm") is not None else 2.0 * (r + BORE_GAP_MM)
    a_out = 0.5 * w_in + t
    if kind == "trunk":
        s_mouth = -r
        s_roof = -r if spec["roof"] == "mouth" else r
        s_end = s_mouth + float(spec["length_mm"])
        box_s = (s_roof, s_end + t)
        reach = box_s[1]
    else:
        s0 = r + BORE_GAP_MM                                            # the near wall stands on the hole's far edge
        box_s = (s0, None)
        reach = s0 + 2 * t + float(spec["length_max_mm"])

    # columns of the air in the bypass's frame: the face needs the closing's reach on both sides
    pad = 0.5 * FACE_BRIDGE_MM + 4.0 * FACE_SMOOTH_MM
    h = GRID_MM
    x0, y0 = box_s[0] - MARGIN_MM - pad, -a_out - MARGIN_MM
    nx, ny = int(math.ceil((reach + MARGIN_MM + pad - x0) / h)), int(math.ceil(2 * (a_out + MARGIN_MM) / h))
    hits, dx, dy = meshutil.column_hits(*air, c, e_s, e_u, up, (x0, x0 + nx * h, y0, y0 + ny * h), nx, ny)
    S = x0 + (np.arange(nx) + 0.371390676) * h                          # the columns' positions (meshutil.column_hits)
    U = y0 + (np.arange(ny) + 0.618033989) * h
    cols = {k: meshutil._inside_intervals(v) for k, v in hits.items()}
    cols = {k: v for k, v in cols.items() if v}
    floor = np.full((nx, ny), np.nan)
    roof = np.full((nx, ny), np.nan)
    for (i, j), segs in cols.items():
        floor[i, j], roof[i, j] = segs[0][0], segs[-1][1]
    if np.isnan(floor).all():
        raise ValueError(f"chamber_bypass: no chamber air beside {hole.name}")
    face = face_of(np.where(np.isnan(floor), np.nanmax(floor), floor), h)
    plan_u = np.abs(U)[None, :]

    def in_plan(lo, hi, half):
        """Each column's share inside the plan [lo, hi) x |u| < half (a column stands for an h x h square)."""
        return (np.clip(np.minimum(S - lo, hi - S) / h + 0.5, 0.0, 1.0)[:, None]
                * np.clip((half - plan_u) / h + 0.5, 0.0, 1.0))

    below_top = _air_below(cols, face + depth)                          # the bypass's air per column, if it were inside
    geo = dict(kind=kind, hole=hole.name, hole_d_mm=2 * r, bore_gap_mm=BORE_GAP_MM, centre_from_layout_mm=(c - c0).tolist(), direction_deg=float(spec["direction_deg"]), wall_mm=t,
               inner_width_mm=w_in, depth_mm=depth, frame=dict(origin=c.tolist(), along=e_s.tolist(), across=e_u.tolist(),
                                                                 into_chamber=up.tolist()))
    if kind == "trunk":
        inner_s = (s_roof + t if seal else s_roof - OPEN_MM, s_end)
        dev = in_plan(s_roof, s_end, 0.5 * w_in)
        geo.update(mouth_s_mm=s_mouth, roof_from_s_mm=s_roof, closed_end_inner_s_mm=s_end, length_mm=float(spec["length_mm"]),
                   roof_covers_hole=spec["roof"] == "mouth", mouth_mm2=float(np.sum(below_top[np.argmin(np.abs(S - s_roof))] * in_plan(-np.inf, np.inf, 0.5 * w_in)[0]) * h),
                   device_air_cm3=float((below_top * dev).sum() * dx * dy / 1000.0),
                   bypass_air_cm3=float((below_top * in_plan(r, s_end, 0.5 * w_in)).sum() * dx * dy / 1000.0))
    else:
        want = 1000.0 * float(spec["air_cm3"])
        row = (below_top * in_plan(-np.inf, np.inf, 0.5 * w_in)).sum(axis=1) * dx * dy   # air per row of columns along s
        start = s0 + t
        lo = S - 0.5 * h                                                # each row stands for [S - h/2, S + h/2)
        cum, length = 0.0, None
        for i in np.nonzero(S + 0.5 * h > start)[0]:
            part = min(h, S[i] + 0.5 * h - start)
            if cum + row[i] * part / h >= want:
                length = (max(lo[i], start) - start) + (want - cum) / max(row[i] / h, 1e-9)
                break
            cum += row[i] * part / h
        if length is None or length > float(spec["length_max_mm"]):
            raise ValueError(f"chamber_bypass: no room for a {spec['air_cm3']:g} cm³ pocket beside {hole.name} within "
                             f"{spec['length_max_mm']:g} mm")
        box_s = (s0, s0 + 2 * t + length)
        inner_s = (start, start + length)
        wn, hn = spec["neck_mm"]
        dev = in_plan(*inner_s, 0.5 * w_in)
        slot_cols = in_plan(s0, s0 + t, 0.5 * wn)
        slot_air = _air_below(cols, np.where(np.isnan(floor), -1e9, floor) + hn)
        geo.update(near_wall_s_mm=s0, pocket_inner_s_mm=list(inner_s), length_mm=float(length),
                   neck_slot_mm=dict(across=wn, height_above_floor=hn, through_wall=t),
                   neck_area_mm2=float((slot_air * slot_cols).sum() * dx * dy / t),
                   device_air_cm3=float((below_top * dev).sum() * dx * dy / 1000.0))
        geo["bypass_air_cm3"] = geo["device_air_cm3"]
    plan_air = float(((below_top > 0.0) * dev).sum() / dev.sum())
    if plan_air < ROOM_SHARE:
        raise ValueError(f"chamber_bypass: no room beside {hole.name}: only {100 * plan_air:.0f} % of its plan lies over the chamber")
    boxed = (in_plan(box_s[0], box_s[1], a_out) > 0.0) & ~np.isnan(roof)
    clear = roof - (face + depth + t)
    geo.update(roof_clear_least_mm=float(clear[boxed].min()), face_at_hole_mm=float(face[np.argmin(np.abs(S)), np.argmin(np.abs(U))]),
               face_rise_mm=float(face[np.argmin(np.abs(S - box_s[1])), np.argmin(np.abs(U))] - face[np.argmin(np.abs(S - box_s[0])), np.argmin(np.abs(U))]),
               box_s_mm=list(box_s))

    # the field over the walls' grid: negative in the plastic
    i0, i1 = np.searchsorted(S, box_s[0] - MARGIN_MM), np.searchsorted(S, box_s[1] + MARGIN_MM)
    sub = (slice(i0, i1), slice(None))
    w_lo = float(np.nanmin(floor[sub][boxed[sub]])) - 1.5 if boxed[sub].any() else float(np.nanmin(floor)) - 1.5
    w_hi = float(face[sub].max()) + depth + t + 1.5
    W = w_lo + h * np.arange(int(math.ceil((w_hi - w_lo) / h)) + 1)
    Ss, Uu, Ww = S[i0:i1, None, None], U[None, :, None], W[None, None, :]
    hgt = Ww - face[sub][:, :, None]
    d_out = np.maximum(np.maximum(np.abs(Uu) - a_out, _slab(Ss, *box_s)), hgt - (depth + t))
    d_in = np.maximum(np.maximum(np.abs(Uu) - 0.5 * w_in, _slab(Ss, *inner_s)), hgt - depth)
    phi = np.maximum(d_out, -d_in)
    if kind == "pocket" and not seal:
        fl = np.where(np.isnan(floor[sub]), w_lo, floor[sub])[:, :, None]
        d_slot = np.maximum(np.maximum(np.abs(Uu) - 0.5 * wn, _slab(Ss, s0 - OPEN_MM, s0 + t + OPEN_MM)), (Ww - fl) - hn)
        phi = np.maximum(phi, -d_slot)
    phi = np.broadcast_to(phi, (len(Ss), len(U), len(W))).copy()
    phi[[0, -1]] = 1.0
    phi[:, [0, -1]] = 1.0
    phi[:, :, [0, -1]] = 1.0
    pV, pF = marching_tets(phi, (S[i0], U[0], W[0]), h)
    plastic = (meshutil.frame_points(pV, c, e_s, e_u, up), pF)
    vol_air = meshutil.volume(*air)
    cV, cF, _ = meshutil.boolean(air, plastic, "DIFFERENCE")
    sV, sF, _ = meshutil.boolean(plastic, air, "INTERSECT")
    srep = meshutil.manifold_report(sV, sF)
    if srep["shells"] != 1:
        raise meshutil.GeometryError(f"the bypass's walls beside {hole.name} came out as {srep['shells']} pieces: a loose shell")
    for g in holes:                                                     # clear of every other bore and of the labium
        if g.name != hole.name:
            gap = float(np.linalg.norm(sV - np.asarray(g.centre, float), axis=1).min()) - 0.5 * float(g.d_mm)
            if gap < BORE_CLEAR_MM:
                raise ValueError(f"chamber_bypass: its walls come {gap:.1f} mm from the bore of {g.name}")
    if labium is not None and keepout_mm is not None:
        geo["to_labium_mm"] = float(np.linalg.norm(sV - np.asarray(labium, float), axis=1).min())
        if geo["to_labium_mm"] < keepout_mm:
            raise ValueError("chamber_bypass: its walls come within the labium's keep-out")
    rel = sV - c                                                        # its own bore: the walls stay outside it
    near = np.abs(rel @ axis) < 2.0
    geo["own_bore_clear_mm"] = (float(np.linalg.norm(rel[near] - np.outer(rel[near] @ axis, axis), axis=1).min() - r)
                                if near.any() else None)
    geo.update(removed_cm3=(vol_air - meshutil.volume(cV, cF)) / 1000.0, plastic_shells=int(srep["shells"]), sealed=bool(seal),
               solid=(sV, sF))
    return (cV, cF), geo

