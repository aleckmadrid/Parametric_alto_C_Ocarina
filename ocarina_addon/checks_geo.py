"""Pre-export checks (docs/02, Phase 4 step 8) and the geometry measurements behind them.

Every number here is MEASURED on a mesh: slices, ray casts, areas and volumes of the final body. The
kernel record says what the number should be. `measure()` works on any (V, F), so the geometry check
script can run it on the STL file that was written to disk.

    run_all(body, params)            measure body.solid, fill body.measurements and body.checks
    measure(body, V, F)              the measurements alone, on the given mesh

A check is a dict: name, status, value, limit, message, expected. The status is one of

    "pass"       inside the rule (the docs say "ok")
    "needs_fem"  the cavity-mode desk check lies between the hard limit and the comfortable margin
    "fail"       outside a hard limit
    "warn"       a soft check is outside its range: an ergonomic check (ergo_*), or, on a body with an edited
                 shell (the shell-edit build), shell_hole_walls or shell_hole_rims. A warning is never a failure:
                 unexpected_failures() ignores it, and so does --strict.
    "info"       a number that is reported and decides nothing

`expected` marks a failure that the notes list as expected (see expected_failure); it is not a bug.

Two groups of checks do not come from the mesh alone:
    ergo_*                 the hand layout, measured by ocarina_addon/ergonomics.py on the built hole centres
    cavity_mode_computed   the first cavity mode of the exported capped air mesh, computed in a second Python
                           process (ocarina_addon/cavity_mode.py). The kernel's c/(2L) result is shown as
                           cavity_mode_c2L with status "info".
"""
from __future__ import annotations

import math
import os
import shutil
import tempfile

import numpy as np

from . import body as body_mod
from . import cavity_math, cavity_mode, ergonomics, export, kernel_bridge, meshutil, render, voicing_geo

TOL_MM = 0.05                  # hole diameter, chimney, window sizes (the Phase 4 gate)
TOL_VOLUME = 0.005             # 0.5 %
TOL_AREA_REL = 0.002
TOL_ANGLE_DEG = 0.5
TOL_AXIS_DEG = 2.0             # hole axis against the local cavity normal (the mesh is faceted)
MIN_GAP_MM = 3.4
TUBE_CLEAR_WALL_MM = 5.0       # an inward tube must end this far from the opposite cavity wall
TUBE_CLEAR_TUBE_MM = 2.0
MIN_FLOOR_LIP_MM = 0.8         # plastic under the windway floor at the exit
MIN_PLASTIC_MM = 0.4           # thinner plastic than one extrusion line cannot be printed (the labium edge is 0.4 mm)
WALL_TOL_MM = 0.03             # the offset skin is faceted: 4.00 mm measures as about 3.99


def expected_failure(preset_id: str, v0_cm3: float, name: str, status: str) -> bool:
    """Failures that the build notes list as expected (prompts/addon-v1-notes.md, "Expected failing checks")."""
    if name == "hole_limits[nominal]" and status == "fail":
        return v0_cm3 >= 65.0 - 1e-9
    if name == "hole_limits[print]" and status == "fail":
        return v0_cm3 >= 80.0 - 1e-9
    if name == "hole_limits[fitted]" and status == "fail":
        # Stage 3: holes sized with the fitted constants. A hole above the pad limit is the round-hole verdict
        # of doc 04 (Gate 2), which the stage report states in a block of its own. It is not a fault of the build.
        return True
    return False


def _check(name, ok, value, limit, message, status=None):
    return dict(name=name, status=status or ("pass" if ok else "fail"), value=value, limit=limit, message=message,
                expected=False)


# ====================================================================== measurements

def _loop_through(segs2d, seed_index):
    """Connected chain of 2-D segments that contains segment `seed_index` (end points matched by rounding)."""
    key = lambda p: (round(float(p[0]), 5), round(float(p[1]), 5))
    ends = {}
    for i, s in enumerate(segs2d):
        for p in s:
            ends.setdefault(key(p), []).append(i)
    seen, stack = {seed_index}, [seed_index]
    while stack:
        i = stack.pop()
        for p in segs2d[i]:
            for j in ends[key(p)]:
                if j not in seen:
                    seen.add(j)
                    stack.append(j)
    return segs2d[sorted(seen)]


def _loop_stats(loop, centre=(0.0, 0.0)):
    """Area (star-shaped about `centre`), perimeter, centroid and radius range of a loop of 2-D segments."""
    c = np.asarray(centre, float)
    a, b = loop[:, 0, :] - c, loop[:, 1, :] - c
    cross = np.abs(a[:, 0] * b[:, 1] - a[:, 1] * b[:, 0])
    area = 0.5 * float(cross.sum())
    perim = float(np.linalg.norm(loop[:, 1, :] - loop[:, 0, :], axis=1).sum())
    w = cross / max(cross.sum(), 1e-30)
    centroid = ((loop[:, 0, :] + loop[:, 1, :] + c) / 3.0 * w[:, None]).sum(axis=0)
    r = np.linalg.norm(loop.reshape(-1, 2) - c, axis=1)
    return dict(area=area, perimeter=perim, centroid=centroid, r_min=float(r.min()), r_max=float(r.max()))


def _plane_basis(n):
    n = np.asarray(n, float) / np.linalg.norm(n)
    h = np.array([1.0, 0.0, 0.0]) if abs(n[0]) < 0.9 else np.array([0.0, 1.0, 0.0])
    u = np.cross(n, h)
    u /= np.linalg.norm(u)
    return u, np.cross(n, u), n


def _chords(loop, xs, y_limit=None):
    """Width of a loop (2-D segments in x, y) along each vertical line x = xs[i]: max y - min y."""
    out = np.zeros(len(xs))
    x0, y0, x1, y1 = loop[:, 0, 0], loop[:, 0, 1], loop[:, 1, 0], loop[:, 1, 1]
    for i, x in enumerate(xs):
        hit = ((x0 - x) * (x1 - x) <= 0) & (np.abs(x1 - x0) > 1e-12)
        if not hit.any():
            continue
        y = y0[hit] + (y1[hit] - y0[hit]) * (x - x0[hit]) / (x1[hit] - x0[hit])
        if y_limit is not None:
            y = y[np.abs(y) <= y_limit]
        if len(y) >= 2:
            out[i] = y.max() - y.min()
    return out


def measure_voicing(body, V, F, tree) -> dict:
    """Window, windway and labium numbers measured on the mesh, in the voicing frame."""
    from mathutils import Vector
    v, vs = body.sizing.voicing, body.voicing
    o, fx, fy, fz = vs.frame
    L, W, wall, e = v.window_length_mm, v.window_width_mm, v.wall_at_window_mm, v.labium_edge_thickness_mm
    Lw = v.windway_length_mm
    m = {}

    def to_body(xw, y, z):
        return o + fx * (xw - L) + fy * y + fz * z

    def slice_z(z):
        S = render.section_2d(V, F, to_body(0.0, 0.0, z), fz, fx, fy)        # u = xw, v = y
        return S

    do, dfx, dfy, dfz = vs.windway_frame()                                   # the windway's own frame (windway pitch)

    def to_duct(xw, y, z):
        return do + dfx * (xw - L) + dfy * y + dfz * z

    # --- window: the labium half from the slice at the edge level, the windway half from a slice above the windway roof
    A = slice_z(0.5 * e)
    B = slice_z(vs.info.get("window_slice_z_mm") or 0.6 * wall)
    selA = A[(np.abs(A[..., 1]).max(axis=1) <= 0.5 * W + 1.0) & (A[..., 0].min(axis=1) >= -1.0) & (A[..., 0].max(axis=1) <= L + 1.0)]
    selB = B[(np.abs(B[..., 1]).max(axis=1) <= 0.5 * W + 0.02) & (B[..., 0].min(axis=1) >= -1.0) & (B[..., 0].max(axis=1) <= L + 1.0)]
    ptsA = selA.reshape(-1, 2)
    m["window_width_mm"] = float(ptsA[:, 1].max() - ptsA[:, 1].min())
    wide = ptsA[np.abs(ptsA[:, 1]) >= 0.5 * m["window_width_mm"] - 2e-5]     # the mesh has a vertex at the widest point
    x_split = float(wide[:, 0].max())                                         # the widest point, measured
    m["widest_point_xw_mm"] = x_split
    tip_x = float(ptsA[:, 0].max())
    back_x = float(selB.reshape(-1, 2)[:, 0].min())
    m["window_tip_xw_mm"] = tip_x
    m["window_back_xw_mm"] = back_x
    m["window_length_mm"] = tip_x - back_x
    # the tip is a point on a teardrop and a straight edge on a rounded rectangle: take the middle of what lies at the far end
    far = ptsA[ptsA[:, 0] >= tip_x - 2e-5]
    m["window_tip_y_mm"] = float(0.5 * (far[:, 1].max() + far[:, 1].min()))
    xs_back = np.linspace(back_x, x_split, 600)
    xs_front = np.linspace(x_split, tip_x, 900)
    if vs.info.get("window_area_by_projection"):
        # The "ellipse" cut: next to the widest points the windway half starts to open below any level where it
        # could be sliced. So the window is measured as the free opening seen straight in: the points where a ray
        # along the normal passes from outside into the chamber without touching plastic. This is the narrowest
        # opening at every point, so a wall that leaned in over the window would make the area too small.
        def is_open(xw, y):
            return tree.ray_cast(Vector(to_body(xw, y, 30.0)), Vector(-fz), 32.0)[0] is None      # from z = 30 down to z = -2

        def half_chord(xw, sign):
            lo, hi = 0.0, 0.5 * W + 1.0
            if not is_open(xw, 0.0):
                return 0.0
            for _ in range(24):                                                # to 1e-6 mm
                mid = 0.5 * (lo + hi)
                lo, hi = (mid, hi) if is_open(xw, sign * mid) else (lo, mid)
            return 0.5 * (lo + hi)

        xs = np.linspace(back_x, tip_x, 1200)
        chords = np.array([half_chord(float(x), 1.0) + half_chord(float(x), -1.0) for x in xs])
        area = float(np.trapezoid(chords, xs))
        m["window_area_method"] = "free opening seen along the normal"
        m["window_width_free_mm"] = float(chords.max())
    else:
        area = float(np.trapezoid(_chords(selB, xs_back, 0.5 * W + 0.02), xs_back) + np.trapezoid(_chords(selA, xs_front), xs_front))
    m["window_area_mm2"] = area
    if vs.info.get("pocket_blend"):                                           # the pocket blend: how far it reached to meet the chamber wall
        m["pocket_blend"] = dict(vs.info["pocket_blend"])
    if vs.info.get("neck"):                                                   # the neck: the sizes it was built with
        m["neck"] = dict(vs.info["neck"])
    if vs.info.get("cone"):                                                   # an experimental cut: the numbers it was built with
        m["window_cut"] = dict(vs.info["cone"], style=vs.info["cut_style"], shelf_angle_deg=vs.info.get("shelf_angle_deg"))
    m["broad_end_at_windway"] = bool(x_split - back_x <= 0.5 * (tip_x - back_x) + 0.02)

    # --- windway cross-sections just inside the exit and just inside the mouth end
    def duct_at(xw):
        S = render.section_2d(V, F, to_duct(xw, 0.0, 0.0), dfx, dfy, dfz)    # u = y, v = z
        zc = voicing_geo.windway_centre_z(v)
        S = S[(np.abs(S[..., 0]).max(axis=1) <= 0.5 * W + 0.5) & (np.abs(S[..., 1] - zc).max(axis=1) <= 1.5)]
        if len(S) == 0:
            return None
        mid = 0.5 * (S[:, 0, :] + S[:, 1, :])
        seed = int(np.argmin(np.hypot(mid[:, 0], mid[:, 1] - zc - 0.5 * v.windway_exit_height_mm)))
        loop = _loop_through(S, seed)
        p = loop.reshape(-1, 2)
        return dict(width=float(p[:, 0].max() - p[:, 0].min()), height=float(p[:, 1].max() - p[:, 1].min()),
                    centre_y=float(0.5 * (p[:, 0].max() + p[:, 0].min())), centre_z=float(0.5 * (p[:, 1].max() + p[:, 1].min())),
                    floor_z=float(p[:, 1].min()), roof_z=float(p[:, 1].max()))

    d_off = 0.3                     # slice a little inside each end, then extend the measured taper to the end
    ex, inl = duct_at(-d_off), duct_at(-Lw + d_off)
    if ex is None or inl is None:
        raise meshutil.GeometryError("the windway was not found in the mesh")
    slope = (inl["height"] - ex["height"]) / (Lw - 2 * d_off)
    m["windway_exit_height_mm"] = ex["height"] - slope * d_off
    m["windway_inlet_height_mm"] = inl["height"] + slope * d_off
    m["windway_exit_width_mm"] = ex["width"]
    m["windway_inlet_width_mm"] = inl["width"]
    m["windway_exit_centre_z_mm"] = ex["centre_z"]
    m["windway_exit_centre_y_mm"] = ex["centre_y"]
    m["windway_exit_floor_z_mm"] = ex["floor_z"]
    m["windway_roof_thickness_mm"] = wall - ex["roof_z"]
    # the mouth end: from inside the pipe, looking out along it, nothing may be in the way. A neck that the user made
    # longer than the pipe closes it (the shell-edit build; the pipe keeps the length of the voicing record).
    # Five rays, so that one that slips through an edge of the mesh cannot make a closed pipe look open.
    zc_in, found = voicing_geo.windway_centre_z(v), []
    for dy, dz in ((0.0, 0.0), (0.25 * W, 0.0), (-0.25 * W, 0.0), (0.0, 0.2 * v.windway_inlet_height_mm), (0.0, -0.2 * v.windway_inlet_height_mm)):
        hits = meshutil.ray_hits(tree, to_duct(-Lw + d_off, dy, zc_in + dz), -dfx, 300.0, limit=1)
        if hits:
            found.append(hits[0][0] - d_off)
    m["windway_mouth_blocked_after_mm"] = float(min(found)) if found else None

    # --- labium: top surface behind the edge (rays from outside), underside (rays from the cavity)
    def top_z(xw, y=0.0):
        hits = meshutil.ray_hits(tree, to_body(xw, y, 30.0), -fz, 60.0)
        return 30.0 - hits[0][0] if hits else None

    def under_z(xw, y=0.0):
        hits = meshutil.ray_hits(tree, to_body(xw, y, -4.0), fz, 30.0)
        return -4.0 + hits[0][0] if hits else None

    ss = np.array([0.5, 1.0, 1.5, 2.0, 3.0, 4.0])
    zt = np.array([top_z(tip_x + s) for s in ss], dtype=float)
    k = np.polyfit(ss, zt, 1)
    m["labium_angle_deg"] = math.degrees(math.atan(k[0]))
    m["labium_ramp_residual_mm"] = float(np.abs(np.polyval(k, ss) - zt).max())
    s0 = 0.02
    zt0, zb0 = top_z(tip_x + s0), under_z(tip_x + s0)
    m["labium_edge_thickness_mm"] = float(zt0 - zb0 - s0 * k[0])
    m["labium_edge_mid_z_mm"] = float(0.5 * (zt0 - s0 * k[0] + zb0))
    m["labium_offset_mm"] = m["labium_edge_mid_z_mm"] - ex["centre_z"]
    m["labium_underside_z_mm"] = float(zb0)

    # --- floor lip under the windway exit: plastic between the windway floor and the cavity, just behind the exit
    hits = meshutil.ray_hits(tree, to_duct(-0.15, 0.0, ex["floor_z"] - 0.02), -dfz, 30.0)
    m["windway_floor_lip_mm"] = float(hits[0][0] + 0.02) if hits else float("nan")

    # --- orientation
    # the windway runs toward +x and ends at the back of the window; the labium tip lies ahead of it on the centre line
    m["windway_exit_faces_labium"] = bool(tip_x > back_x and abs(back_x) < 0.05 and abs(ex["centre_y"]) < 0.05
                                          and abs(m["window_tip_y_mm"]) < 0.05 and ex["floor_z"] < m["labium_edge_mid_z_mm"] < ex["roof_z"])
    mid = to_body(x_split, 0.0, 0.5 * wall)
    out_hits = meshutil.ray_hits(tree, mid, fz, 400.0)
    in_hits = meshutil.ray_hits(tree, mid, -fz, 400.0)
    m["window_opens_outward"] = bool(len(out_hits) == 0)
    m["depth_below_window_mm"] = float(in_hits[0][0] - 0.5 * wall) if in_hits else float("inf")

    # --- keep-out outside: no plastic inside the flare that opens from the window rim at the outer face
    m.update(measure_keepout_outside(V, F, vs, v))
    return m


FLARE_BOX_MM = 45.0            # the outside keep-out is tested this far around the window
FLARE_TOL_MM = 0.02            # a point this little inside the flare is not counted (mesh noise at the rim)


def measure_keepout_outside(V, F, vs, v) -> dict:
    """Keep-out outside (the record's keepout_outside_flare_deg, 45 degrees): the window must see open space.

    The flare is the cone that opens from the window rim at the outer face (z = wall), at the flare angle from the
    normal. A point of the surface that stands h above the outer face is INSIDE the flare when its distance d from
    the window outline, measured in the outer face, is less than h * tan(flare); a point over the window is always
    inside. Tested on the vertices, the edge midpoints and the face centres within FLARE_BOX_MM of the window.

    Until 2026-11-18 this check counted every vertex above the outer face. That was the same thing while nothing
    stood above the outer face (the box stub ends there). A neck that stands off the body (owner decision 6 of
    2026-11-18) rises behind the window, so the check now measures the flare itself. The limit did not change.
    """
    o, fx, fy, fz = vs.frame
    L, wall = v.window_length_mm, v.wall_at_window_mm
    flare = float(v.keepout_outside_flare_deg)
    R = np.stack([fx, fy, fz], axis=1)
    Pv = (V - o) @ R                                                           # x, y, z in the voicing frame
    T = Pv[F]
    pts = np.concatenate([Pv, T.mean(axis=1), 0.5 * (T[:, 0] + T[:, 1]), 0.5 * (T[:, 1] + T[:, 2]), 0.5 * (T[:, 2] + T[:, 0])])
    pts = pts[(np.abs(pts[:, 0] + 0.5 * L) < FLARE_BOX_MM) & (np.abs(pts[:, 1]) < FLARE_BOX_MM) & (pts[:, 2] > wall + 1e-3)]
    out = dict(points_above_outer_face=int(len(pts)), flare_violations=0, max_height_above_outer_face_mm=0.0,
               flare_steepest_deg=0.0, flare_limit_deg=90.0 - flare, flare_steepest_at=None)
    if not len(pts):
        return out
    poly = np.asarray(vs.outline, dtype=np.float64)[:, :2]                     # xw, y: closed, counter-clockwise, convex
    q = np.column_stack([pts[:, 0] + L, pts[:, 1]])
    a, b = poly, np.roll(poly, -1, axis=0)
    ab = b - a
    d = np.empty(len(q))
    for i0 in range(0, len(q), 4000):                                          # in blocks: points x outline segments
        qq = q[i0:i0 + 4000]
        t = np.clip(((qq[:, None, :] - a[None]) * ab[None]).sum(axis=2) / np.maximum((ab * ab).sum(axis=1), 1e-30)[None], 0.0, 1.0)
        dd = np.linalg.norm(qq[:, None, :] - (a[None] + t[..., None] * ab[None]), axis=2).min(axis=1)
        cross = ab[None, :, 0] * (qq[:, None, 1] - a[None, :, 1]) - ab[None, :, 1] * (qq[:, None, 0] - a[None, :, 0])
        dd[(cross >= 0).all(axis=1)] = 0.0                                     # over the window itself
        d[i0:i0 + 4000] = dd
    h = pts[:, 2] - wall
    inside = d < h * math.tan(math.radians(flare)) - FLARE_TOL_MM
    elev = np.degrees(np.arctan2(h, np.maximum(d, 1e-9)))                      # how steeply the point stands, seen from the rim
    i = int(np.argmax(elev))
    out.update(flare_violations=int(inside.sum()), max_height_above_outer_face_mm=float(h.max()),
               flare_steepest_deg=float(elev[i]),
               flare_steepest_at=dict(xw_mm=float(q[i, 0]), y_mm=float(q[i, 1]), height_mm=float(h[i]), from_rim_mm=float(d[i])))
    return out


def measure_keepout_inside(body, tree, n: int = 3000, seed: int = 1) -> dict:
    """Keep-out inside: within keepout_inside_mm of the labium, on the cavity side, there must be no plastic
    where the cavity air (loft joined with the pocket) should be. Sampled with a fixed seed."""
    v, vs = body.sizing.voicing, body.voicing
    o, fx, fy, fz = vs.frame
    r = v.keepout_inside_mm
    rng = np.random.default_rng(seed)
    air_tree = meshutil.bvh(*body.voicing_air)
    bad = tested = 0
    while tested < n:
        p = rng.uniform(-r, r, 3)
        if p[2] > -0.2 or np.linalg.norm(p) > r:
            continue
        q = o + fx * p[0] + fy * p[1] + fz * p[2]
        if not meshutil.inside(air_tree, q):
            continue                               # in the wall beside the pocket: the wall that carries the labium
        tested += 1
        if meshutil.inside(tree, q):
            # a point within 0.05 mm of a surface is not an intrusion: all six neighbours must be plastic too
            d = 0.05
            if all(meshutil.inside(tree, q + s * d * ax) for ax in (fx, fy, fz) for s in (-1.0, 1.0)):
                bad += 1
    return dict(points_tested=tested, points_in_plastic=bad)


def measure_holes(body, V, F, tree) -> list:
    """Per hole: diameter from a slice at mid wall, chimney from an axis ray on the body before the cuts,
    bore wall length, axis against the cavity normal, tube numbers."""
    pre_tree = meshutil.bvh(*body.precut)
    cav_tree = meshutil.bvh(body.cavity.V, body.cavity.F)
    cav_normals = meshutil.face_normals(body.cavity.V, body.cavity.F)
    FN = meshutil.face_normals(V, F)
    FC = V[F].mean(axis=1)
    a_, b_, c_ = V[F[:, 0]], V[F[:, 1]], V[F[:, 2]]
    FA = 0.5 * np.linalg.norm(np.cross(b_ - a_, c_ - a_), axis=1)
    tube_wall = body.params["tube_wall_mm"]
    edited = (body.info.get("shell_edit") or {}).get("holes", {})      # the shell-edit build: the walls measured before the cuts
    out = []
    for h in body.layout.holes:
        p, n = np.asarray(h.centre, float), np.asarray(h.axis, float)
        u, w, _ = _plane_basis(n)
        row = dict(name=h.name, deck=h.deck, d_kernel_mm=h.d_mm, chimney_kernel_mm=h.chimney_mm, tube_kernel_mm=h.tube_mm,
                   moved_mm=h.moved_mm, tilt_deg=h.tilt_deg, centre=[float(x) for x in p], axis=[float(x) for x in n])
        if h.name in edited:
            e = edited[h.name]
            row.update(shell_wall_mean_mm=e["wall_mean_mm"], shell_added_mm=e["added_mm"], shell_wall_axis_mm=e["wall_axis_mm"],
                       shell_rim_relief_mm=e["rim_relief_mm"])

        def loops_at(depth):
            S = render.section_2d(V, F, p + n * depth, n, u, w)
            if len(S) == 0:
                return []
            mid = 0.5 * (S[:, 0, :] + S[:, 1, :])
            rad = np.hypot(mid[:, 0], mid[:, 1])
            near = S[rad < 0.5 * h.d_mm + tube_wall + 3.0]
            found = []
            remaining = near
            for _ in range(3):
                if len(remaining) == 0:
                    break
                mid = 0.5 * (remaining[:, 0, :] + remaining[:, 1, :])
                seed = int(np.argmin(np.hypot(mid[:, 0], mid[:, 1])))
                loop = _loop_through(remaining, seed)
                found.append(_loop_stats(loop))
                key = {tuple(np.round(s.ravel(), 5)) for s in loop}
                remaining = np.array([s for s in remaining if tuple(np.round(s.ravel(), 5)) not in key]).reshape(-1, 2, 2)
            return found

        loops = loops_at(0.5 * h.wall_mm)
        if not loops:
            raise meshutil.GeometryError(f"hole {h.name}: no bore found in the mesh")
        bore = loops[0]
        row["d_measured_mm"] = 2.0 * math.sqrt(bore["area"] / math.pi)
        row["d_error_mm"] = row["d_measured_mm"] - h.d_mm
        row["bore_r_min_mm"], row["bore_r_max_mm"] = bore["r_min"], bore["r_max"]
        row["centre_offset_mm"] = float(np.linalg.norm(bore["centroid"]))

        # chimney: axis ray on the body BEFORE the hole cut (doc 02, Phase 4 step 5: "chimney ray-cast")
        hits = meshutil.ray_hits(pre_tree, p + n * 40.0, -n, 120.0)
        row["chimney_measured_mm"] = float(hits[1][0] - hits[0][0]) if len(hits) >= 2 else float("nan")
        # On an edited shell the kernel's chimney is the MEAN wall over the hole; the axis ray is compared with the
        # wall that was measured on the axis before the cuts (body.shell_over_holes), plus the tube.
        row["chimney_reference_mm"] = (edited[h.name]["wall_axis_mm"] + h.tube_mm) if h.name in edited else h.chimney_mm
        row["chimney_error_mm"] = row["chimney_measured_mm"] - row["chimney_reference_mm"]

        # bore wall of the final mesh: faces on the cylinder, normals toward the axis
        rel = FC - p
        ax = rel @ n
        radial = rel - np.outer(ax, n)
        rho = np.linalg.norm(radial, axis=1)
        inward = -(np.einsum("ij,ij->i", FN, radial)) / np.maximum(rho, 1e-9)
        r_c = 0.5 * row["d_measured_mm"]
        sel = (np.abs(rho - r_c) < 0.06 * r_c + 0.02) & (inward > 0.9) & (ax > -(h.tube_mm + 1.0)) & (ax < h.wall_mm + 2.5)
        if sel.sum() >= 8:
            row["bore_wall_mean_length_mm"] = float(FA[sel].sum() / bore["perimeter"])
            _, _, vt = np.linalg.svd(FN[sel], full_matrices=False)
            axis_m = vt[-1]
            axis_m = axis_m if axis_m @ n > 0 else -axis_m
            loc, nrm, idx, dist = cav_tree.find_nearest(tuple(p))
            row["axis_vs_cavity_normal_deg"] = math.degrees(math.acos(min(1.0, abs(float(axis_m @ cav_normals[idx])))))
            row["axis_vs_formula_deg"] = math.degrees(math.acos(min(1.0, abs(float(axis_m @ n)))))
            vsel = V[np.unique(F[sel])]
            row["bore_inner_end_mm"] = float(((vsel - p) @ n).min())
        else:
            row["bore_wall_mean_length_mm"] = float("nan")
            row["axis_vs_cavity_normal_deg"] = float("nan")

        if h.tube_mm > 0:
            tl = loops_at(-0.5 * h.tube_mm)
            row["tube_length_measured_mm"] = -row.get("bore_inner_end_mm", float("nan"))
            if len(tl) >= 2:
                r_in, r_out = math.sqrt(tl[0]["area"] / math.pi), math.sqrt(tl[1]["area"] / math.pi)
                row["tube_wall_measured_mm"] = r_out - r_in
                row["tube_bore_d_measured_mm"] = 2.0 * r_in
            end = p - n * h.tube_mm
            # against the cavity loft, not the finished body: the ray may point at a hole in the opposite wall
            hits = meshutil.ray_hits(cav_tree, end - n * 0.05, -n, 300.0)
            row["tube_to_opposite_wall_mm"] = float(hits[0][0] + 0.05) if hits else float("inf")
            lab = np.asarray(body.voicing.frame[0], float)
            t = np.clip((lab - p) @ (-n), 0.0, h.tube_mm)
            row["tube_to_labium_mm"] = float(np.linalg.norm(lab - (p - n * t)) - (0.5 * h.d_mm + tube_wall))
        out.append(row)
    # edge gaps from the measured bores (at the cavity surface: the axes spread outward, so this is the smallest)
    # a subhole and its parent with a gap of their own (preset subhole_gap_mm): that gap is kept apart, as "pair_gap_mm"
    for i, a in enumerate(out):
        a["nearest_gap_mm"], a["nearest_hole"], a["nearest_ruled_gap_mm"], a["nearest_ruled_hole"] = float("inf"), "", float("inf"), ""
    for i, a in enumerate(out):
        for b in out[i + 1:]:
            gap = float(np.linalg.norm(np.array(a["centre"]) - np.array(b["centre"])) - 0.5 * (a["d_measured_mm"] + b["d_measured_mm"]))
            if body.layout.is_subhole_pair(a["name"], b["name"]):
                a["pair_gap_mm"] = b["pair_gap_mm"] = gap
            else:
                for r, other in ((a, b), (b, a)):
                    if gap < r["nearest_ruled_gap_mm"]:
                        r["nearest_ruled_gap_mm"], r["nearest_ruled_hole"] = gap, other["name"]
            if gap < a["nearest_gap_mm"]:
                a["nearest_gap_mm"], a["nearest_hole"] = gap, b["name"]
            if gap < b["nearest_gap_mm"]:
                b["nearest_gap_mm"], b["nearest_hole"] = gap, a["name"]
    # tube to tube
    tubes = [r for r in out if r["tube_kernel_mm"] > 0]
    for i, a in enumerate(tubes):
        a["tube_to_tube_mm"] = float("inf")
        for b in tubes:
            if a is b or body.layout.is_subhole_pair(a["name"], b["name"]):      # that pair's tubes may merge
                continue
            d = _segment_distance(np.array(a["centre"]), np.array(a["centre"]) - np.array(a["axis"]) * a["tube_kernel_mm"],
                                  np.array(b["centre"]), np.array(b["centre"]) - np.array(b["axis"]) * b["tube_kernel_mm"])
            a["tube_to_tube_mm"] = min(a["tube_to_tube_mm"], d - 0.5 * (a["d_kernel_mm"] + b["d_kernel_mm"]) - 2 * tube_wall)
    return out


def _segment_distance(p1, q1, p2, q2, n: int = 40):
    t = np.linspace(0.0, 1.0, n)
    A = p1[None, :] + (q1 - p1)[None, :] * t[:, None]
    B = p2[None, :] + (q2 - p2)[None, :] * t[:, None]
    return float(np.linalg.norm(A[:, None, :] - B[None, :, :], axis=2).min())


RIM_MARGIN_MM = 0.5            # a hole's edge keeps this distance from the voicing block and from the labium ramp
RIM_PLASTIC_TOL_MM = 0.3       # plastic on the plain skin beside a rim below this is not counted (the skin height is an estimate)
RIM_SAMPLES = 48


def plastic_on_skin_at_rim(body, row, cav_tree, env_tree, shell_tree=None) -> float:
    """The most plastic that stands ON THE PLAIN SKIN beside the rim of a hole, RIM_MARGIN_MM outside it: how far the
    envelope (the skin joined with the mouthpiece) is higher there than the skin alone would be. 0 on a plain wall.

    For each of RIM_SAMPLES points around the rim a line parallel to the hole's axis is followed inward from outside.
    Where it meets the chamber wall the plain skin would lie wall / (normal . axis) further out; where it meets the
    envelope the body's surface really is. On a curved wall that skin height is good to about 0.1 mm.

    On an edited shell the skin is the user's: a boss or a thicker deck is not the neck. With shell_tree (the user's
    shell WITHOUT the neck) the envelope is compared with that shell on the same line, which is exact."""
    from mathutils import Vector

    c, ax = np.asarray(row["centre"], float), np.asarray(row["axis"], float)
    wall = body.params["wall_mm"]
    u = np.cross(ax, [1.0, 0.0, 0.0] if abs(ax[0]) < 0.9 else [0.0, 1.0, 0.0])
    u /= np.linalg.norm(u)
    w = np.cross(ax, u)
    rad = 0.5 * row["d_measured_mm"] + RIM_MARGIN_MM
    most = 0.0
    for t in np.linspace(0.0, 2.0 * math.pi, RIM_SAMPLES, endpoint=False):
        start = c + ax * (wall + 40.0) + rad * (math.cos(t) * u + math.sin(t) * w)
        loc_e, _, _, dist_e = env_tree.ray_cast(Vector(start), Vector(-ax), 80.0)
        if shell_tree is not None:
            loc_s, _, _, dist_s = shell_tree.ray_cast(Vector(start), Vector(-ax), 80.0)
            if loc_e is not None and loc_s is not None:
                most = max(most, dist_s - dist_e)
            continue
        loc_c, nrm_c, _, dist_c = cav_tree.ray_cast(Vector(start), Vector(-ax), 80.0)
        if loc_e is None or loc_c is None:
            continue                                       # beside a hole at the edge of the body: no wall under this point
        slope = abs(float(np.dot(np.asarray(nrm_c), ax)))
        if slope < 0.5:
            continue                                       # the wall is too steep here for the estimate
        most = max(most, (dist_c - dist_e) - wall / slope)
    return float(most)


def measure_hole_to_voicing(body, holes) -> dict:
    """3-D distance from each hole edge (at the outer skin) to the window outline, to the rim of the labium
    ramp and to the voicing block with its mouthpiece stub.

    to_block_mm is the distance to a BOX: the block's length, its greatest width and its height. For the box stub
    that is the stub itself. A neck is as wide as that only at its foot, so for a neck the box says where the neck
    MIGHT be, not where it is: a hole 15 mm from the window lay "in" the box of a neck whose plastic was nowhere near
    it (2026-11-19, the left thumb hole with the voicing at port 30). For a neck the check therefore uses
    plastic_on_skin_at_rim, which measures the body that was built.

    The shell-edit build: the envelope is the user's shell joined with the user's neck. The neck's plastic is then
    the envelope against the user's shell alone. A shell that came as one piece with its neck cannot be measured
    this way: no value is given, and the check says so."""
    v, vs = body.sizing.voicing, body.voicing
    edit = body.info.get("shell_edit")
    user_shell = getattr(body, "user_shell", None)
    neck = (user_shell is not None) if edit else bool(vs.info.get("neck"))
    cav_tree = meshutil.bvh(body.cavity.V, body.cavity.F) if neck else None
    env_tree = meshutil.bvh(*body.envelope) if neck else None
    shell_tree = meshutil.bvh(*user_shell) if neck and edit else None
    o, fx, fy, fz = vs.frame
    L, wall = v.window_length_mm, v.wall_at_window_mm
    out2 = vs.outline[:, :2]
    reach = (wall - v.labium_edge_thickness_mm) / math.tan(math.radians(v.labium_ramp_angle_deg))
    nx, ny = np.cos(vs.outline[:, 2]), np.sin(vs.outline[:, 2])
    if v.shape != "rounded_rectangle":
        f = np.array([voicing_geo.ramp_reach_factor(abs(t)) for t in vs.outline[:, 2]])
    else:
        f = np.array([1.0 if abs(t) < math.radians(45.0) else 0.0 for t in vs.outline[:, 2]])
    scoop = out2 + (f * reach)[:, None] * np.column_stack([nx, ny])           # rim of the ramp at the outer face
    half_w = vs.info["block_half_width_mm"]
    lo = np.array([-v.windway_length_mm, -half_w, vs.info["block_z_bottom_mm"]])
    hi = np.array([L + voicing_geo.BLOCK_FRONT_MM, half_w, wall])
    res = {}
    for r in holes:
        p = np.asarray(r["centre"], float) + np.asarray(r["axis"], float) * body.params["wall_mm"]     # at the outer skin
        q = (p - o) @ np.stack([fx, fy, fz], axis=1)
        q[0] += L                                                             # xw, y, z
        rad = 0.5 * r["d_measured_mm"]
        d_win = float(np.sqrt((out2[:, 0] - q[0]) ** 2 + (out2[:, 1] - q[1]) ** 2 + (wall - q[2]) ** 2).min() - rad)
        d_scoop = float(np.sqrt((scoop[:, 0] - q[0]) ** 2 + (scoop[:, 1] - q[1]) ** 2 + (wall - q[2]) ** 2).min() - rad)
        d_block = float(np.linalg.norm(q - np.clip(q, lo, hi)) - rad)
        res[r["name"]] = dict(to_window_mm=d_win, to_ramp_mm=d_scoop, to_block_mm=d_block)
        if neck:
            res[r["name"]]["plastic_on_skin_at_rim_mm"] = plastic_on_skin_at_rim(body, r, cav_tree, env_tree, shell_tree)
    return res


PLASTIC_PROBE_MM = 0.25        # bowl bodies: faces near the voicing are probed this far apart (each one at least at its centre)
PLASTIC_RAY_MM = 40.0
PLATE_ANGLE_DEG = 15.0         # a thin probe is a plate when the surface it meets lies within this of parallel (else an edge)
PLATE_WIDTH_MM = MIN_PLASTIC_MM  # a thin plate fails when it is this wide every way along the surface (one extrusion line):
                                 # narrower, it is a ledge no slicer prints, and it is reported with its area
SEAL_PROBE_MM = 3.0            # bowl bodies: the uncut outside around each hole is followed this far out from its edge
SEAL_STEP_MM = 0.1
SEAL_MIN_MM = RIM_MARGIN_MM    # provisional: the margin a hole's edge keeps from the voicing block and the ramp elsewhere
SEAL_CUT_MM = 0.05             # the finished outside this much under the uncut outside is cut away


def plastic_along_normals(V, F, tree, to_frame, lo, hi, step: float = PLASTIC_PROBE_MM, seed: int = 1):
    """Local plastic thickness inside a box (lo, hi, in the coordinates that to_frame ((n, 3) -> (n, 3)) gives): from points on
    every face that reaches into the box, the distance along the inward normal to the next surface. A face is probed at its
    centre and at one more random point per step² of its area (a long face of the windway is probed where it is in the box),
    so a narrow plate cannot fall between the probes. Returns a dict of arrays: points, q (box coordinates), normals
    (outward), thickness (inf where the ray met nothing within PLASTIC_RAY_MM: plastic that thick, along the mouthpiece),
    hit_normals, area (the face area each probe stands for). An open mesh is the topology check's to find."""
    V, F = np.asarray(V, float), np.asarray(F)
    Q = to_frame(V)[F]
    sel = np.flatnonzero((Q.max(axis=1) >= lo).all(axis=1) & (Q.min(axis=1) <= hi).all(axis=1))
    a, b, c = V[F[sel, 0]], V[F[sel, 1]], V[F[sel, 2]]
    cr = np.cross(b - a, c - a)
    area2 = np.linalg.norm(cr, axis=1)
    good = area2 > 1e-12
    sel, a, b, c, cr, area2 = sel[good], a[good], b[good], c[good], cr[good], area2[good]
    extra = np.floor(0.5 * area2 / step ** 2).astype(int)
    rep = np.repeat(np.arange(len(sel)), extra)
    u, w = np.random.default_rng(seed).random((2, len(rep)))
    flip = u + w > 1.0
    u[flip], w[flip] = 1.0 - u[flip], 1.0 - w[flip]
    k = np.concatenate([np.arange(len(sel)), rep])
    P = np.concatenate([(a + b + c) / 3.0, a[rep] + u[:, None] * (b[rep] - a[rep]) + w[:, None] * (c[rep] - a[rep])])
    q = to_frame(P)
    inside = (q >= lo).all(axis=1) & (q <= hi).all(axis=1)
    P, q, k = P[inside], q[inside], k[inside]
    N = cr[k] / area2[k, None]
    T, H = np.full(len(P), np.inf), np.zeros_like(P)
    for i in range(len(P)):
        hits = meshutil.ray_hits(tree, P[i] - 1e-4 * N[i], -N[i], PLASTIC_RAY_MM, limit=1)
        if hits:
            T[i], H[i] = hits[0][0] + 1e-4, np.asarray(hits[0][1], float)
    return dict(points=P, q=q, normals=N, thickness=T, hit_normals=H, area=0.5 * area2[k] / (1 + extra[k]))


def _plate_is_wide(tree, p, n, limit: float, cos_plate: float, half: float = 0.5 * PLATE_WIDTH_MM) -> bool:
    """True when the thin plate under the surface point p (outward normal n) is still there, thinner than `limit` and
    parallel, half a plate width away along the surface in each of four directions: a plate one extrusion line wide."""
    u, w, _ = _plane_basis(n)
    for d in (u, -u, w, -w):
        p2 = p + half * d
        on = meshutil.ray_hits(tree, p2 + 0.05 * n, -n, 0.1, limit=1)           # the surface is there (not the window's air)
        if not on:
            return False
        s2 = p2 + (0.05 - on[0][0]) * n
        hit = meshutil.ray_hits(tree, s2 - 1e-4 * n, -n, limit + 1e-3, limit=1)
        if not hit or abs(float(np.dot(np.asarray(hit[0][1], float), n))) < cos_plate:
            return False
    return True


def measure_bowl_local(body, V, F, tree, g: dict, step: float = PLASTIC_PROBE_MM) -> dict:
    """The round bowl's local plastic, on the mesh read back (handover phase D): the thickness along the inward normal of
    every face near the voicing, by region, each with its own limit (a global one would reject the designed labium edge):

        windway_floor           facing up into the windway, across its full width, from 6 mm inside to the window's widest
                                point (the exit corners and the strips in the window): MIN_FLOOR_LIP_MM, the floor lip's rule
        windway_roof            facing down, over the windway (xw < -0.3): SHELL_MIN_WALL_MM (the bowl's own 1.6 mm,
                                bowl_roof_mm, holds straight up; along the normal, beside the pipe's walls, it is less)
        windway_roof_in_window  the same beyond the exit, the rule's own plastic under the flare: MIN_PLASTIC_MM
        labium                  the ramp's first 1.5 mm and its 0.4 mm edge, along the ramp's normal: edge x cos(ramp)
        surround                everything else around the window and in the bowl: MIN_PLASTIC_MM

    A region fails on PLATES: probes thinner than its limit whose opposite surface lies within PLATE_ANGLE_DEG of parallel,
    where the plate is PLATE_WIDTH_MM wide every way along the surface (_plate_is_wide). An edge (the opposite surface at a larger angle: the labium, the windway's
    exit, the rule's corner strips under the flare) is thin at its tip by design; its least thickness is reported only.
    Also the capped air as one piece (the pocket joined to the chamber)."""
    v, vs = body.sizing.voicing, body.voicing
    o, fx, fy, fz = (np.asarray(x, float) for x in vs.frame)
    do, dfx, dfy, dfz = (np.asarray(x, float) for x in vs.windway_frame())
    L = float(v.window_length_mm)
    a_, b_, xc = float(v.bowl_half_length_mm), float(v.bowl_half_width_mm), float(v.bowl_centre_xw_mm)
    lo = np.array([min(-6.0, xc - a_ - 2.0), -b_ - 2.0, -4.0])
    hi = np.array([xc + a_ + 2.0, b_ + 2.0, 20.0])

    def in_frame(P, origin=o, x=fx, y=fy, z=fz):
        q = (np.asarray(P, float) - origin) @ np.stack([x, y, z], axis=1)
        q[:, 0] += L
        return q

    pr = plastic_along_normals(V, F, tree, in_frame, lo, hi, step)
    q, N, T, A = pr["q"], pr["normals"], pr["thickness"], pr["area"]
    qd = in_frame(pr["points"], do, dfx, dfy, dfz)
    zc, tip, xb = voicing_geo.windway_centre_z(v), float(g["window_tip_xw_mm"]), float(g["widest_point_xw_mm"])
    hh = np.array([voicing_geo.windway_half_height(v, float(x)) for x in qd[:, 0]])
    span = (np.abs(qd[:, 1]) <= 0.5 * v.windway_width_mm + 0.3) & (qd[:, 0] >= -6.0) & (qd[:, 0] <= xb + 0.3)
    up = N @ dfz
    floor = span & (up > 0.5) & (np.abs(qd[:, 2] - (zc - hh)) <= 0.3)
    roof = span & (up < -0.5) & (np.abs(qd[:, 2] - (zc + hh)) <= 0.3)
    labium = ~floor & ~roof & (q[:, 0] >= tip - 0.3) & (q[:, 0] <= tip + 1.5) & (np.abs(q[:, 1]) <= 0.5 * v.window_width_mm + 0.3)
    edge_lim = float(v.labium_edge_thickness_mm) * math.cos(math.radians(float(v.labium_ramp_angle_deg))) - TOL_MM
    regions = dict(windway_floor=(floor, MIN_FLOOR_LIP_MM), windway_roof=(roof & (qd[:, 0] < -0.3), body_mod.SHELL_MIN_WALL_MM),
                   windway_roof_in_window=(roof & (qd[:, 0] >= -0.3), MIN_PLASTIC_MM), labium=(labium, edge_lim),
                   surround=(~floor & ~roof & ~labium, MIN_PLASTIC_MM))
    cos_plate = math.cos(math.radians(PLATE_ANGLE_DEG))
    plate = np.abs((N * pr["hit_normals"]).sum(axis=1)) >= cos_plate
    found = np.isfinite(T)
    out = {}
    map_samples = []
    for name, (mask, lim) in regions.items():
        thin = mask & found & plate & (T < lim)
        wide = [int(i) for i in np.flatnonzero(thin) if _plate_is_wide(tree, pr["points"][i], N[i], lim, cos_plate)]
        r = dict(limit_mm=float(lim), probes=int(mask.sum()), least_mm=None, least_plate_mm=None, thin_plate_mm2=float(A[thin].sum()),
                 thin_edge_mm2=float(A[mask & found & ~plate & (T < lim)].sum()), wide_thin_plate_probes=len(wide))
        if wide:
            i = min(wide, key=lambda j: T[j])
            r.update(least_wide_plate_mm=float(T[i]), at_wide_plate_xw_y_z=[round(float(x), 3) for x in q[i]])
        for key, at, sub in (("least_mm", "at_xw_y_z", mask & found), ("least_plate_mm", "at_plate_xw_y_z", mask & found & plate)):
            if sub.any():
                i = int(np.flatnonzero(sub)[np.argmin(T[sub])])
                r[key], r[at] = float(T[i]), [round(float(x), 3) for x in q[i]]
        out[name] = r
        # Inspection map: retain the thinnest probe of each class in each 0.5 mm
        # plan cell. The checks above always use ALL probes, never this reduction.
        wide_set = set(wide)
        cells = {}
        for i in np.flatnonzero(mask & found):
            category = ("wide_thin_plate" if i in wide_set else
                        "thin_plate" if plate[i] and T[i] < lim else
                        "thin_edge" if T[i] < lim else "within_limit")
            cell = (int(math.floor(q[i, 0] / 0.5)), int(math.floor(q[i, 1] / 0.5)), category)
            if cell not in cells or T[i] < T[cells[cell]]:
                cells[cell] = i
        for (_, _, category), i in cells.items():
            map_samples.append(dict(region=name, category=category, thickness_mm=round(float(T[i]), 4),
                                    xw_y_z=[round(float(x), 3) for x in q[i]]))
    return dict(regions=out, probe_step_mm=float(step), probes=int(len(T)), plate_angle_deg=PLATE_ANGLE_DEG, plate_width_mm=PLATE_WIDTH_MM,
                air_shells=int(meshutil.manifold_report(*body.air_capped)["shells"]), map_samples=map_samples)


def measure_seal(body, holes, tree) -> dict:
    """For each hole, how far out from its edge the finished outside is uncut (equal to the outside before any cut, the
    envelope), up to SEAL_PROBE_MM or half the gap to the nearest hole: the surface a finger pad seals on. Bowl bodies:
    the recess is cut out of the outside, and this measures what it left (handover phase D)."""
    env_tree = meshutil.bvh(*body.envelope)
    out = {}
    for r in holes:
        c, (u, w, ax) = np.asarray(r["centre"], float), _plane_basis(r["axis"])
        rad = 0.5 * float(r["d_measured_mm"])
        reach = min(SEAL_PROBE_MM, 0.5 * float(r.get("nearest_gap_mm") or 2 * SEAL_PROBE_MM))
        seal = reach
        for s_ in np.arange(SEAL_STEP_MM, reach + 1e-9, SEAL_STEP_MM):
            for ang in np.linspace(0.0, 2 * math.pi, 48, endpoint=False):
                p = c + (rad + s_) * (math.cos(ang) * u + math.sin(ang) * w) + 30.0 * ax
                h0 = meshutil.ray_hits(env_tree, p, -ax, 60.0, limit=1)
                h1 = meshutil.ray_hits(tree, p, -ax, 60.0, limit=1)
                if h0 and (not h1 or h1[0][0] - h0[0][0] > SEAL_CUT_MM):
                    seal = s_ - SEAL_STEP_MM
                    break
            if seal < reach:
                break
        out[r["name"]] = dict(seal_mm=float(seal), probed_to_mm=float(reach))
    return out


def measure_wall(body, V, F, tree) -> dict:
    """Wall thickness. (1) Cavity to envelope along the cavity normals (the plain wall, before any cut).
    (2) Thinnest plastic in the final mesh away from the voicing and the tubes: one ray through the plastic from every face."""
    cav = body.cavity
    env_tree = meshutil.bvh(*body.envelope)
    N = meshutil.vertex_normals(cav.V, cav.F)
    idx = np.arange(0, len(cav.V), 7)
    t = []
    for i in idx:
        hits = meshutil.ray_hits(env_tree, cav.V[i] + N[i] * 1e-3, N[i], 60.0)
        if hits:
            t.append(hits[0][0] + 1e-3)
    t = np.array(t)
    out = dict(shell_min_mm=float(t.min()), shell_median_mm=float(np.median(t)), shell_samples=int(len(t)))

    v, vs = body.sizing.voicing, body.voicing
    o, fx, fy, fz = vs.frame
    L, W = v.window_length_mm, v.window_width_mm
    reach = vs.info["ramp_reach_mm"]
    FC = V[F].mean(axis=1)
    Pv = (FC - o) @ np.stack([fx, fy, fz], axis=1)
    in_voicing = ((Pv[:, 0] > -L - v.windway_length_mm - 1.0) & (Pv[:, 0] < reach + 2.0)
                  & (np.abs(Pv[:, 1]) < 0.5 * W + reach + 2.0) & (Pv[:, 2] > -6.0) & (Pv[:, 2] < v.wall_at_window_mm + 1.0))
    near_tube = np.zeros(len(FC), dtype=bool)
    tw = body.params["tube_wall_mm"]
    for h in body.layout.holes:
        if h.tube_mm <= 0:
            continue
        rel = FC - np.asarray(h.centre)
        ax = rel @ np.asarray(h.axis)
        rho = np.linalg.norm(rel - np.outer(ax, h.axis), axis=1)
        near_tube |= (rho < 0.5 * h.d_mm + tw + 0.3) & (ax < 0.5) & (ax > -h.tube_mm - 0.5)
    a_, b_, c_ = V[F[:, 0]], V[F[:, 1]], V[F[:, 2]]
    big = 0.5 * np.linalg.norm(np.cross(b_ - a_, c_ - a_), axis=1) > 2e-3      # skip sliver triangles: their normals are noise
    cand = np.nonzero(~in_voicing & ~near_tube & big)[0]
    thin, where = thinnest_plastic(V, F, tree, cand)
    out["final_min_thickness_mm"] = float(thin)
    out["final_min_thickness_at"] = [float(x) for x in where] if where is not None else None
    out["final_samples"] = int(len(cand))
    return out


def thinnest_plastic(V, F, tree, faces) -> tuple:
    """The thinnest plastic under the given faces of (V, F), tree its BVH: from each face's centre, the way along the inward
    normal to the next surface. Every face given is probed (one ray each, about 2 s for a body). Until 2026-12-09 it was 6000
    faces at random, and the verdict hung on the sample: one 0.16 mm spike failed one body and was missed on its twin.
    Returns (thickness mm, the face centre), or (inf, None) when no ray meets a wall."""
    FN, FC = meshutil.face_normals(V, F), V[F].mean(axis=1)
    thin, where = float("inf"), None
    for i in faces:
        hits = meshutil.ray_hits(tree, FC[i] - FN[i] * 0.02, -FN[i], 80.0, limit=1)
        # A wall has two faces that look away from each other. Next to an edge (a hole rim) a ray leaves
        # through the neighbouring face after a very short way; that is not a thin wall, so it is skipped.
        if hits and float(np.dot(FN[i], hits[0][1])) < -0.5 and hits[0][0] + 0.02 < thin:
            thin, where = hits[0][0] + 0.02, FC[i]
    return thin, where


def _reach(S, sign: float, gap_mm: float = 1.0) -> float:
    """How far the solid reaches from u = 0 in the direction `sign` along the u axis of a section (segments
    S in plane coordinates). The segments of a closed section cover its whole extent, so the reach is the end
    of the run of covered u that starts at 0; a break longer than gap_mm ends the run. Where nothing covers u = 0
    (a thumb hole right under the pinky hole: the section passes through both), the run starts at the first
    cover within start_mm, about a hole's width."""
    u = np.sort(S[..., 0] * sign, axis=1)
    order = np.argsort(u[:, 0])
    reach, start_mm = 0.0, 8.0
    for lo, hi in u[order]:
        if hi < 0.0:
            continue
        if reach == 0.0 and gap_mm < lo <= start_mm:
            reach = lo
        if lo > reach + gap_mm:
            break
        reach = max(reach, hi)
    return float(reach)


def measure_ergonomics(body, V, F, holes) -> dict:
    """The hand layout in the frame of the hands (ocarina_addon/ergonomics.py).

    inner   metrics from the hole centres on the cavity surface. They decide the ergo_* checks: this is the
            convention of docs/06 and of measure_cad_references.py for the add-on bodies.
    outer   the same from the hole centres at the outer skin (centre + wall x axis), where the fingers are.
            The hole axes spread outward, so these distances are larger. Reported beside the others.
    rest    from each pinky hole centre to the end of the body, along the hand axis in the plan view, measured
            on the mesh: the body is cut by the vertical plane through the hole centre along the hand axis.
    """
    if not holes:
        return {}
    wall = body.params["wall_mm"]
    inner, outer = {}, {}
    for r in holes:
        c, ax = np.asarray(r["centre"], float), np.asarray(r["axis"], float)
        inner[r["name"]] = dict(centre=ergonomics.body_to_player(c), axis=ergonomics.body_to_player(ax), d_mm=r["d_measured_mm"])
        outer[r["name"]] = dict(centre=ergonomics.body_to_player(c + wall * ax), axis=ergonomics.body_to_player(ax), d_mm=r["d_measured_mm"])
    m_in, m_out = ergonomics.layout_metrics(inner), ergonomics.layout_metrics(outer)
    a = m_in["a"]
    a3 = np.array([a[0], -a[1], 0.0])                       # the hand axis in body coordinates (player Y = -body Y)
    z3 = np.array([0.0, 0.0, 1.0])
    by = {r["name"]: r for r in holes}
    rest = {}
    for end, name, sign in (("bulb", ergonomics.LEFT[0], -1.0), ("tail", ergonomics.RIGHT[0], 1.0)):
        S = render.section_2d(V, F, np.asarray(by[name]["centre"], float), np.cross(z3, a3), a3, z3)
        rest[end] = _reach(S, sign)
    return dict(inner=m_in, outer=m_out, rest=rest, taped=body.layout.kind == "relative")


def measure_cavity_mode(body) -> dict:
    """First cavity mode of the capped air mesh, computed outside Blender on the exported STL file. When the
    body was not exported, the air mesh is written to a temporary file for the solver."""
    sz = body.sizing
    path = body.files.get("air_capped_stl")
    tmp = None
    if not path or not os.path.isfile(path):
        tmp = tempfile.mkdtemp(prefix="oca_mode_")
        path = export.write_stl(os.path.join(tmp, f"{body.body_id}_air_capped.stl"), *body.air_capped)
    try:
        res = cavity_mode.run(path, float(sz.f_targets_hz[-1]), float(sz.c_m_s))
    finally:
        if tmp:
            shutil.rmtree(tmp, ignore_errors=True)
    res["source"] = "a temporary export of the air mesh" if tmp else os.path.basename(path)
    if tmp:
        res.pop("result_file", None)
        res.pop("stl", None)
    return res


def measure(body, V=None, F=None, capped_step_mm: float = 0.25) -> dict:
    """All measurements on the mesh (default: the body's final mesh)."""
    if V is None:
        V, F = body.solid
    tree = meshutil.bvh(V, F)
    rep = meshutil.manifold_report(V, F)
    rep["self_intersections"] = meshutil.self_intersections(V, F)
    n_v, n_f = rep["vertices"] - rep["unused_vertices"], rep["triangles"]
    n_e = 3 * n_f // 2
    rep["euler_characteristic"] = n_v - n_e + n_f
    rep["genus"] = (2 * rep["shells"] - rep["euler_characteristic"]) // 2
    sz = body.sizing
    m = dict(topology=rep)
    m["volume"] = dict(
        cavity_mesh_target_cm3=sz.cavity_volume_for_mesh_cm3, cavity_mesh_cm3=body.cavity_air_cm3,
        loft_cm3=body.cavity.volume_cm3, pocket_cm3=body.pocket_cm3,
        v0_target_cm3=body.params.get("capped_target_cm3", sz.v0_cm3), v0_kernel_cm3=sz.v0_cm3,
        volume_factor=sz.volume_factor, capped_air_built_cm3=body.air_capped_cm3,
        capped_air_measured_cm3=body_mod.measure_capped_air_cm3(body.envelope, (V, F), body.voicing, sz.voicing, capped_step_mm),
        capped_air_measure_step_mm=capped_step_mm, body_plastic_cm3=meshutil.volume(V, F) / 1000.0,
        air_fem_cm3=meshutil.volume(*body.air_fem) / 1000.0)
    m["voicing"] = measure_voicing(body, V, F, tree)
    m["keepout_inside"] = measure_keepout_inside(body, tree)
    m["holes"] = measure_holes(body, V, F, tree)
    m["hole_to_voicing"] = measure_hole_to_voicing(body, m["holes"])
    if body.info.get("bowl_cut"):
        m["bowl_local"] = measure_bowl_local(body, V, F, tree, m["voicing"])
        m["seal"] = measure_seal(body, m["holes"], tree)
    m["wall"] = measure_wall(body, V, F, tree)
    m["ergonomics"] = measure_ergonomics(body, V, F, m["holes"])
    m["layout"] = dict(kind=body.layout.kind, hand_overlap_mm=body.layout.overlap_mm, subholes=body.layout.subholes,
                       sideways_limits=[(n, float(a), float(u)) for n, a, u in body.layout.clamps],
                       messages=body.layout.messages,
                       smallest_gaps=[(a, b, float(g)) for a, b, g in body.layout.gaps[:5]])
    m["cavity"] = dict(length_mm=body.cavity.length_mm, scale=body.cavity.scale,
                       port_vertex_distance_mm=float(np.linalg.norm(body.cavity.V, axis=1).min()))
    return m


# ====================================================================== checks

def evaluate(body, m, params) -> list:
    k = kernel_bridge.kernel()
    sz, v = body.sizing, body.sizing.voicing
    C = []

    # ---- kernel checks (range ratio, cavity length ratio, W/h, hole floor and pad limits)
    for c in sz.checks:
        d = dict(c.to_dict(), expected=False)
        if d["name"] == "cavity_mode":
            # The kernel's c/(2L) estimate stays in the kernel unchanged. Here it is a reported number only
            # (owner decision of 2026-11-15, doc 02 Q9 / A12): the verdict is cavity_mode_computed below.
            d = dict(name="cavity_mode_c2L", status="info", value=d["value"], limit=d["limit"], expected=False,
                     message=f"kernel estimate from the length of the chamber, reported only: {d['message']} "
                             f"(the kernel's own status: {d['status']}). c/(2L) is the lowest estimate; the verdict is "
                             f"`cavity_mode_computed`")
        C.append(d)
    C.append(_cavity_mode_check(m.get("cavity_mode"), params))

    # ---- volume
    vol = m["volume"]
    e1 = vol["cavity_mesh_cm3"] / vol["cavity_mesh_target_cm3"] - 1.0
    C.append(_check("volume_cavity_mesh", abs(e1) <= TOL_VOLUME, 100 * e1, 100 * TOL_VOLUME,
                    f"cavity mesh (loft {vol['loft_cm3']:.3f} + voicing pocket {vol['pocket_cm3']:.3f}) = {vol['cavity_mesh_cm3']:.4f} cm³ "
                    f"against the kernel's {vol['cavity_mesh_target_cm3']:.4f} cm³: {100 * e1:+.4f} % (limit 0.5 %)"))
    e2 = vol["capped_air_measured_cm3"] / vol["v0_target_cm3"] - 1.0
    e3 = vol["capped_air_built_cm3"] / vol["v0_target_cm3"] - 1.0
    C.append(_check("volume_capped_air", abs(e2) <= TOL_VOLUME and abs(e3) <= TOL_VOLUME, 100 * e2, 100 * TOL_VOLUME,
                    f"capped air measured on the final mesh {vol['capped_air_measured_cm3']:.4f} cm³ ({100 * e2:+.4f} %), "
                    f"air mesh {vol['capped_air_built_cm3']:.4f} cm³ ({100 * e3:+.4f} %), against "
                    + (f"V0 {vol['v0_target_cm3']:.4f} cm³" if abs(vol["v0_target_cm3"] - vol["v0_kernel_cm3"]) < 1e-6 else
                       f"the model target {vol['v0_target_cm3']:.4f} cm³ (V0 {vol['v0_kernel_cm3']:.4f} cm³ in the print, volume factor "
                       f"{vol['volume_factor']:.4f}, holes drawn with the hole offset)") + " (limit 0.5 %)"))
    if body.kind == "stub":
        C.append(_check("stub_volume", abs(e2) <= TOL_VOLUME, vol["capped_air_measured_cm3"], vol["v0_target_cm3"],
                        f"voicing stub: capped air measured on the final mesh {vol['capped_air_measured_cm3']:.4f} cm³ against the stub volume "
                        f"{vol['v0_target_cm3']:.4f} cm³ ({100 * e2:+.4f} %, limit 0.5 %). The window is capped at its inner plane, as on a body"))
        pitch = getattr(sz, "predicted_pitch_hz", None)
        if pitch:
            C.append(_check("stub_pitch_predicted", None, pitch, 0.0,
                            f"predicted pitch of the stub, not measured: {pitch:.1f} Hz with the prior eta_w {sz.eta_w:.2f} at "
                            f"{sz.internal_temp_c:.0f} °C internal air. The measured pitch gives eta_w · G_w for this voicing", status="info"))
    bad = [s["name"] for s in body.booleans if not (s["ok"] and s["manifold"])]
    worst = max((abs(s["delta_mm3"] - s["expected_mm3"]) / max(abs(s["expected_mm3"]), 1.0)
                 for s in body.booleans if s.get("expected_mm3") is not None), default=0.0)
    C.append(_check("booleans", not bad, len(body.booleans), 0,
                    f"{len(body.booleans)} Booleans, all manifold, each volume change as expected "
                    f"(largest deviation {100 * worst:.2f} % of the expected change)" if not bad else "failed: " + ", ".join(bad)))

    # ---- topology
    t = m["topology"]
    n_open = len(body.layout.holes) + 2                       # holes, window, windway mouth
    through = int((body.info.get("chamber_sheet") or {}).get("through_openings", 0))   # a bay closed all round (partitions.cut_sheet)
    # 2026-12-08: a duct or tube joined to the sheet (passages.py) bridges the shell and the sheet: one handle each
    through += int((body.info.get("chamber_sheet") or {}).get("joined_passages", 0))
    ok = (t["manifold"] and t["shells"] == 1 and t["zero_length_edges"] == 0 and t["degenerate_faces"] == 0
          and t["self_intersections"] == 0 and t["genus"] == n_open - 1 + through)
    C.append(_check("topology", ok, t["genus"], n_open - 1 + through,
                    f"manifold {t['manifold']}, shells {t['shells']}, boundary edges {t['boundary_edges']}, non-manifold edges "
                    f"{t['nonmanifold_edges']}, zero-length edges {t['zero_length_edges']}, degenerate triangles {t['degenerate_faces']}, "
                    f"self-intersections {t['self_intersections']}, genus {t['genus']} (expected {n_open - 1 + through}: {len(body.layout.holes)} holes, "
                    f"the window and the windway" + (f", and {through} opening through or passage joined to the chamber sheet" if through else "") + ")"))

    # ---- voicing hash and voicing numbers
    again = k.voicing.voicing_hash_of(v)
    stored = body.voicing_hash
    C.append(_check("voicing_hash", again == v.version_hash == stored, 0, 0,
                    f"hash {stored}; recomputed from the record: {again}"))
    g = m["voicing"]
    rows = [("window length", g["window_length_mm"], v.window_length_mm, TOL_MM),
            ("window width", g["window_width_mm"], v.window_width_mm, TOL_MM),
            ("windway exit height", g["windway_exit_height_mm"], v.windway_exit_height_mm, TOL_MM),
            ("windway exit width", g["windway_exit_width_mm"], v.windway_width_mm, TOL_MM),
            ("windway inlet height", g["windway_inlet_height_mm"], v.windway_inlet_height_mm, TOL_MM),
            ("windway inlet width", g["windway_inlet_width_mm"], v.windway_width_mm, TOL_MM),
            ("labium edge thickness", g["labium_edge_thickness_mm"], v.labium_edge_thickness_mm, TOL_MM),
            ("labium offset", g["labium_offset_mm"], v.labium_offset_mm, TOL_MM)]
    bad = [f"{n} {a:.3f} against {b:.3f} mm" for n, a, b, tol in rows if abs(a - b) > tol]
    a_err = g["window_area_mm2"] / v.window_area_mm2 - 1.0
    if abs(a_err) > TOL_AREA_REL:
        bad.append(f"window area {g['window_area_mm2']:.2f} against {v.window_area_mm2:.2f} mm²")
    if abs(g["labium_angle_deg"] - v.labium_ramp_angle_deg) > TOL_ANGLE_DEG:
        bad.append(f"labium angle {g['labium_angle_deg']:.2f} against {v.labium_ramp_angle_deg:.2f}°")
    C.append(_check("voicing_dimensions", not bad, max(abs(a - b) for _, a, b, _ in rows), TOL_MM,
                    ("measured on the mesh: window " f"{g['window_length_mm']:.3f} × {g['window_width_mm']:.3f} mm, {g['window_area_mm2']:.2f} mm² "
                     f"(record {v.window_length_mm:.3f} × {v.window_width_mm:.3f}, {v.window_area_mm2:.2f}); windway exit "
                     f"{g['windway_exit_height_mm']:.3f} × {g['windway_exit_width_mm']:.3f} mm, inlet {g['windway_inlet_height_mm']:.3f} × "
                     f"{g['windway_inlet_width_mm']:.3f} mm; labium {g['labium_angle_deg']:.2f}°, edge {g['labium_edge_thickness_mm']:.3f} mm, "
                     f"offset {g['labium_offset_mm']:+.3f} mm"
                     + (f"; the window area is the {g['window_area_method']} (widest there: {g['window_width_free_mm']:.3f} mm)"
                        if g.get("window_area_method") else "")) if not bad else "; ".join(bad)))
    # A teardrop has its broad end at the windway. A rounded rectangle (forced shape, stub V-b only) has the same
    # width from end to end, so that part of the check does not apply to it.
    teardrop = v.shape == "teardrop"
    ok = g["windway_exit_faces_labium"] and (g["broad_end_at_windway"] or not teardrop) and g["window_opens_outward"]
    C.append(_check("voicing_orientation", ok, 0, 0,
                    f"windway exit faces the labium: {g['windway_exit_faces_labium']}; "
                    + (f"broad end at the windway: {g['broad_end_at_windway']} (widest point {g['widest_point_xw_mm']:.2f} mm from the exit, "
                       f"window {g['window_length_mm']:.2f} mm long); " if teardrop else
                       f"broad end: not applicable to an ellipse, widest at its middle ({g['widest_point_xw_mm']:.2f} mm from the exit of "
                       f"{g['window_length_mm']:.2f} mm); " if v.shape == "ellipse" else
                       f"broad end: not applicable to a {v.shape.replace('_', ' ')}, which has one width (full width from "
                       f"{v.corner_radius_mm:.1f} mm to {g['widest_point_xw_mm']:.2f} mm of the {g['window_length_mm']:.2f} mm length); ")
                    + f"window opens outward: {g['window_opens_outward']}"))
    kin = m["keepout_inside"]
    tubes_near = [r for r in m["holes"] if r.get("tube_to_labium_mm", 1e9) < v.keepout_inside_mm]
    ok = (kin["points_in_plastic"] == 0 and g["depth_below_window_mm"] >= v.keepout_inside_mm and not tubes_near
          and g["flare_violations"] == 0)
    C.append(_check("voicing_keepouts", ok, g["depth_below_window_mm"], v.keepout_inside_mm,
                    f"inside: {kin['points_in_plastic']} of {kin['points_tested']} sample points within {v.keepout_inside_mm:.0f} mm of the labium "
                    f"are plastic; free depth below the window {g['depth_below_window_mm']:.1f} mm; "
                    + ("tubes inside the keep-out: " + ", ".join(r["name"] for r in tubes_near) + "; " if tubes_near else "no tube inside the keep-out; ")
                    + f"outside: {g['flare_violations']} points of the surface inside the {v.keepout_outside_flare_deg:.0f}° flare from the window rim"
                    + (f" (the plastic above the outer face stands at most {g['flare_steepest_deg']:.0f}° steep seen from the rim, "
                       f"{g['max_height_above_outer_face_mm']:.1f} mm high; allowed up to {g['flare_limit_deg']:.0f}°)"
                       if g.get("points_above_outer_face") else " (nothing stands above the outer face)")))
    C.append(_check("windway_floor_lip", g["windway_floor_lip_mm"] >= MIN_FLOOR_LIP_MM, g["windway_floor_lip_mm"], MIN_FLOOR_LIP_MM,
                    f"plastic under the windway floor at the exit: {g['windway_floor_lip_mm']:.2f} mm (at least {MIN_FLOOR_LIP_MM} mm); "
                    f"windway roof {g['windway_roof_thickness_mm']:.2f} mm"))
    blocked = g.get("windway_mouth_blocked_after_mm")
    if blocked is not None or body.info.get("shell_edit"):
        # Shown on a body with an edited shell, and on any body whose pipe is closed.
        C.append(_check("windway_mouth_end", blocked is None, 0.0 if blocked is None else blocked, 0.0,
                        "the pipe is open at the mouth end of the neck" if blocked is None else
                        f"the pipe is CLOSED at the mouth end: plastic stands in it {max(blocked, 0.0):.1f} mm past its end. The pipe keeps "
                        f"the length of the voicing record ({v.windway_length_mm:g} mm), so the neck may not be longer than that: take "
                        f"the mouth end of the neck back to where the base had it"))

    # ---- holes: the Phase 4 gate
    H = m["holes"]
    if H:
        C.extend(_hole_checks(body, m, params, H, v))

    # ---- wall
    w = m["wall"]
    wall = body.params["wall_mm"]
    # Plastic thinner than one extrusion line is a sliver that the slicer drops or prints as a blob: a build error.
    # An edited shell (the shell-edit build) has a least wall of its own; the plain wall is the rule's wall only
    # where the user did not touch the shell.
    least = body.params.get("min_wall_mm")
    C.append(_check("wall_thickness",
                    w["shell_min_mm"] >= (wall - WALL_TOL_MM if least is None else least) and w["final_min_thickness_mm"] >= MIN_PLASTIC_MM,
                    w["shell_min_mm"], wall if least is None else least,
                    f"plain wall, cavity to outside along the normal: minimum {w['shell_min_mm']:.3f} mm, median {w['shell_median_mm']:.3f} mm "
                    + (f"(target {wall:.1f} mm, {w['shell_samples']} rays)" if least is None else
                       f"(edited shell: at least {least:g} mm, three printed walls; the base has {wall:.1f} mm; {w['shell_samples']} rays)")
                    + f". Thinnest plastic of the finished body away from the voicing and the "
                    f"tubes: {w['final_min_thickness_mm']:.2f} mm (it must be at least {MIN_PLASTIC_MM} mm, one extrusion line)"))
    pb = g.get("pocket_blend")
    if pb:
        # The labium half of the window outline is where the blend matters: every direction there must end on the
        # chamber wall (or at the chamber's upright side wall) without a ledge. The two back corners, beside the
        # windway exit, are reported.
        ends = "; ".join(f"{c['reach_mm']:.1f} mm, ends at the chamber's side wall" if c["ends"] == "side wall" else
                         f"{c['reach_mm']:.1f} mm, meets the wall" if c["ends"] == "met" else
                         f"{c['reach_mm']:.1f} mm, a steep wall with {c['step_left_mm']:.2f} mm left to the chamber wall" for c in pb["corners"]) or "none: the pocket's back edge follows the window (pocket_back_margin_mm)"
        C.append(_check("pocket_blend", pb["full_reach_directions"] == 0, pb["step_left_mm"], 0.0,
                        f"the pocket ceiling falls away behind the labium on a {pb['radius_mm']:g} mm radius until it meets the chamber wall: "
                        f"{pb['met_directions']} of {pb['directions']} directions around the labium half of the window meet it"
                        + (f", {pb['side_wall_directions']} end at the chamber's upright side wall" if pb["side_wall_directions"] else "")
                        + (f", {pb['full_reach_directions']} DO NOT (a ledge of up to {pb['step_left_mm']:.2f} mm is left)" if pb["full_reach_directions"] else "")
                        + f"; reach {pb['reach_min_mm']:.1f} to {pb['reach_max_mm']:.1f} mm beyond the flat part. Back corners beside the windway exit: {ends}"))

    # ---- hand layout: soft checks, "pass" or "warn"
    e = m.get("ergonomics") or {}
    if e:
        for c in ergonomics.evaluate(e["inner"], params.get("ergonomics"), rest=e["rest"], taped=e["taped"], outer=e["outer"]):
            C.append(dict(c, expected=False))

    for c in C:
        c["expected"] = bool(c["status"] in ("fail", "needs_fem") and expected_failure(body.preset_id, body.v0_cm3, c["name"], c["status"]))
    return C


def _cavity_mode_check(cm, params) -> dict:
    """The cavity-mode verdict from the computed first mode (doc 02 Q9 / A12 as revised in docs/06 section 3.10)."""
    margin = float(params["constraints"].get("cavity_mode_margin", 1.0))
    fem = float(params["constraints"].get("cavity_mode_fem_margin", 1.3))
    rule = (f"Rule: pass at {fem:g} × F6 or more, needs_fem from {margin:g} to {fem:g}, fail below {margin:g}. This is a desk check "
            f"with closed holes: the {fem:g} margin is a guess, and the Stage 2 spectra remain the real test")
    if not cm or not cm.get("computed"):
        why = (cm or {}).get("reason", "the cavity-mode step did not run")
        return _check("cavity_mode_computed", False, float("nan"), fem,
                      f"NOT COMPUTED: {why}. The check does not pass by default. To run it by hand: "
                      f"python ocarina_addon/cavity_mode_solver.py <body>_air_capped.stl. {rule}")
    ratio = float(cm["ratio"])
    other = "; ".join(f"{g['grid_mm']:g} mm grid: {g['f1_hz']:.0f} Hz" for g in cm.get("grids", [])[1:])
    return _check("cavity_mode_computed", None, ratio, fem,
                  f"first cavity mode of the capped air mesh ({cm.get('source', 'air mesh')}; holes and window closed): "
                  f"{cm['f1_hz']:.0f} Hz = {ratio:.2f} × F6 on a {cm['grid_mm']:g} mm grid of {cm['cells']} cells"
                  + (f" ({other})" if other else "") + f". {rule}", status=cavity_mode.verdict(ratio, margin, fem))


def _hole_checks(body, m, params, H, v) -> list:
    C = []
    worst_d = max(H, key=lambda r: abs(r["d_error_mm"]))
    worst_c = max(H, key=lambda r: abs(r["chimney_error_mm"]))
    ok = abs(worst_d["d_error_mm"]) <= TOL_MM and abs(worst_c["chimney_error_mm"]) <= TOL_MM
    C.append(_check("hole_sizes_phase4_gate", ok, max(abs(worst_d["d_error_mm"]), abs(worst_c["chimney_error_mm"])), TOL_MM,
                    f"12 holes measured on the mesh against the kernel: largest diameter error {worst_d['d_error_mm']:+.4f} mm ({worst_d['name']}), "
                    f"largest chimney error {worst_c['chimney_error_mm']:+.4f} mm ({worst_c['name']}); limit {TOL_MM} mm"))
    E = [r for r in H if "shell_wall_mean_mm" in r]
    if E:
        # The shell-edit build (prototype). Both checks are soft: the limits are provisional numbers of the prototype.
        rule = body.info["shell_edit"]["wall_rule_mm"]
        far = [r for r in E if abs(r["shell_wall_mean_mm"] - rule) > body_mod.SHELL_WALL_WARN_MM]
        lo, hi = min(E, key=lambda r: r["shell_wall_mean_mm"]), max(E, key=lambda r: r["shell_wall_mean_mm"])
        pushed = body.info["shell_edit"].get("pushed_above_pad_limit") or {}
        C.append(_check("shell_hole_walls", None, max(abs(r["shell_wall_mean_mm"] - rule) for r in E), body_mod.SHELL_WALL_WARN_MM,
                        f"edited shell: wall at the holes from {lo['shell_wall_mean_mm']:.2f} mm ({lo['name']}) to {hi['shell_wall_mean_mm']:.2f} mm "
                        f"({hi['name']}); the rule's wall is {rule:g} mm. Each hole is sized for its own wall"
                        + ("; more than " f"{body_mod.SHELL_WALL_WARN_MM:g} mm from the rule's wall, which no test print has measured: "
                           + ", ".join(f"{r['name']} {r['shell_wall_mean_mm']:.2f} mm" for r in far) if far else
                           f"; every hole is within {body_mod.SHELL_WALL_WARN_MM:g} mm of it")
                        + "".join(f". A deeper hole must be wider: the edit pushed above the finger-pad limit, in the `{key}` set: "
                                  + ", ".join(f"{n} {d:.2f} mm (limit {lim:g})" for n, d, lim in rows) for key, rows in pushed.items()),
                        status="warn" if far or pushed else "pass"))
        rough = [r for r in E if r["shell_rim_relief_mm"] > body_mod.SHELL_RIM_WARN_MM]
        worst_r = max(E, key=lambda r: r["shell_rim_relief_mm"])
        C.append(_check("shell_hole_rims", None, worst_r["shell_rim_relief_mm"], body_mod.SHELL_RIM_WARN_MM,
                        f"edited shell: relief around the rim of a hole, against the plain skin: at most {worst_r['shell_rim_relief_mm']:.2f} mm "
                        f"({worst_r['name']})"
                        + (f"; above {body_mod.SHELL_RIM_WARN_MM:g} mm, where a finger pad may not seal the hole: "
                           + ", ".join(f"{r['name']} {r['shell_rim_relief_mm']:.2f} mm" for r in rough) if rough else
                           f"; every rim is within {body_mod.SHELL_RIM_WARN_MM:g} mm"),
                        status="warn" if rough else "pass"))
    tubed = [r for r in H if r["tube_kernel_mm"] > 0]
    if tubed:
        bad = []
        for r in tubed:
            if abs(r.get("tube_length_measured_mm", float("nan")) - r["tube_kernel_mm"]) > TOL_MM:
                bad.append(f"{r['name']} tube length {r.get('tube_length_measured_mm')}")
            if abs(r.get("tube_wall_measured_mm", float("nan")) - body.params["tube_wall_mm"]) > TOL_MM:
                bad.append(f"{r['name']} tube wall {r.get('tube_wall_measured_mm')}")
            if r["tube_to_opposite_wall_mm"] < TUBE_CLEAR_WALL_MM:
                bad.append(f"{r['name']} ends {r['tube_to_opposite_wall_mm']:.1f} mm from the opposite wall")
            if r.get("tube_to_tube_mm", float("inf")) < TUBE_CLEAR_TUBE_MM:
                bad.append(f"{r['name']} is {r['tube_to_tube_mm']:.1f} mm from another tube")
            if r["tube_to_labium_mm"] < v.keepout_inside_mm:
                bad.append(f"{r['name']} is {r['tube_to_labium_mm']:.1f} mm from the labium")
        C.append(_check("inward_tubes", not bad, len(tubed), 0,
                        "; ".join(f"{r['name']}: length {r.get('tube_length_measured_mm', float('nan')):.3f} mm (kernel {r['tube_kernel_mm']:.1f}), wall "
                                  f"{r.get('tube_wall_measured_mm', float('nan')):.3f} mm, {r['tube_to_opposite_wall_mm']:.1f} mm to the opposite wall, "
                                  f"{r['tube_to_labium_mm']:.1f} mm to the labium"
                                  + (f", {r['tube_to_tube_mm']:.1f} mm to the nearest other tube" if r.get("tube_to_tube_mm", float("inf")) < 1e9 else "")
                                  for r in tubed) if not bad else "; ".join(bad)))
    worst_a = max(H, key=lambda r: r["axis_vs_cavity_normal_deg"] if r["axis_vs_cavity_normal_deg"] == r["axis_vs_cavity_normal_deg"] else 999)
    C.append(_check("hole_axes", worst_a["axis_vs_cavity_normal_deg"] <= TOL_AXIS_DEG, worst_a["axis_vs_cavity_normal_deg"], TOL_AXIS_DEG,
                    f"largest angle between a hole axis and the cavity mesh normal: {worst_a['axis_vs_cavity_normal_deg']:.2f}° ({worst_a['name']}); "
                    f"limit {TOL_AXIS_DEG}°"))
    gmin = min(H, key=lambda r: r["nearest_ruled_gap_mm"])
    paired = [r for r in H if "pair_gap_mm" in r and r["name"] in body.layout.subholes]
    sub_gap = body.layout.subhole_gap_mm
    C.append(_check("hole_spacing", gmin["nearest_ruled_gap_mm"] >= MIN_GAP_MM - 1e-6 and all(r["pair_gap_mm"] >= sub_gap - 1e-6 for r in paired),
                    gmin["nearest_ruled_gap_mm"], MIN_GAP_MM,
                    f"smallest edge gap {gmin['nearest_ruled_gap_mm']:.2f} mm ({gmin['name']} to {gmin['nearest_ruled_hole']}); at least {MIN_GAP_MM} mm"
                    + "".join(f"; {r['name']} to its parent {body.layout.subholes[r['name']]['parent']} {r['pair_gap_mm']:.2f} mm, at least "
                              f"{sub_gap:g} mm (preset subhole_gap_mm: closer than any reference instrument)" for r in paired)))
    moved = max(H, key=lambda r: r["moved_mm"])
    lay = body.layout
    C.append(_check("hole_layout", moved["moved_mm"] <= 2.0 + 1e-6, moved["moved_mm"], 2.0,
                    f"record of moves: largest move from the layout position {moved['moved_mm']:.2f} mm ({moved['name']}; up to 2 mm "
                    f"allowed); layout '{lay.kind}'"
                    + ("".join(f"; {s} slides {r['slide_mm']:.2f} mm from {r['parent']}" for s, r in lay.subholes.items()))
                    + ("; " + "; ".join(lay.messages) if lay.messages else "")
                    + ("; the finger pitch is never compressed: a deck that is too short shows in the ergo_* checks"
                       if lay.kind == "template" else f"; {ergonomics.TAPED_MESSAGE}")))
    hv = m["hole_to_voicing"]
    lim = float(params["constraints"]["hole_to_window_min_mm"])
    nearest = min(hv.items(), key=lambda kv: kv[1]["to_window_mm"])
    # A hole touches the mouthpiece when plastic of it stands beside the hole's rim. For the box stub that is the
    # distance to the box. A neck is measured on the body itself (measure_hole_to_voicing says why).
    on_rim = {n: d["plastic_on_skin_at_rim_mm"] for n, d in hv.items() if "plastic_on_skin_at_rim_mm" in d}
    one_piece = bool(body.info.get("shell_edit")) and not on_rim       # the user's shell came with its neck: nothing to compare
    cut = [n for n, d in hv.items() if d["to_ramp_mm"] < RIM_MARGIN_MM
           or (on_rim[n] > RIM_PLASTIC_TOL_MM if n in on_rim else (not one_piece and d["to_block_mm"] < RIM_MARGIN_MM))]
    most = max(on_rim.items(), key=lambda kv: kv[1]) if on_rim else None
    C.append(_check("hole_to_voicing", nearest[1]["to_window_mm"] >= lim and not cut, nearest[1]["to_window_mm"], lim,
                    f"nearest hole edge to the window: {nearest[0]}, {nearest[1]['to_window_mm']:.1f} mm (at least {lim:.0f} mm)"
                    + ("; holes that touch the voicing block or the labium ramp: " + ", ".join(cut) if cut else
                       "; no hole touches the voicing block or the labium ramp")
                    + (f"; the most plastic of the neck beside a rim: {most[1]:.2f} mm ({most[0]}; counted from {RIM_PLASTIC_TOL_MM:g} mm)"
                       if most else "")
                    + ("; the shell came in one piece with its neck: the plastic of the neck beside the rims was not measured"
                       if one_piece else "")))
    if "bowl_local" in m:
        bl = m["bowl_local"]
        reg = bl["regions"]
        f2 = lambda x: "–" if x is None else f"{x:.2f}"
        bad = [f"{n}: a plate {r['least_wide_plate_mm']:.2f} mm thick (limit {r['limit_mm']:.2f}) and {bl['plate_width_mm']:g} mm wide at xw "
               f"{r['at_wide_plate_xw_y_z'][0]:.2f}, y {r['at_wide_plate_xw_y_z'][1]:+.2f}, z {r['at_wide_plate_xw_y_z'][2]:.2f} "
               f"({r['thin_plate_mm2']:.2f} mm² thinner than the limit)" for n, r in reg.items() if r["wide_thin_plate_probes"]]
        ledges = [f"{n} {r['thin_plate_mm2']:.2f} mm² down to {r['least_plate_mm']:.2f} mm" for n, r in reg.items()
                  if r["thin_plate_mm2"] and not r["wide_thin_plate_probes"]]
        worst = min((r["least_plate_mm"] - r["limit_mm"] for r in reg.values() if r["least_plate_mm"] is not None), default=0.0)
        C.append(_check("bowl_local_plastic", not bad and bl["air_shells"] == 1, worst, 0.0,
                        ("thin plates: " + "; ".join(bad) if bad else "no plate thinner than its region allows")
                        + (f"; narrower than {bl['plate_width_mm']:g} mm (ledges, not printed as plates): " + ", ".join(ledges) if ledges else "")
                        + " (least plate / least edge / limit: " + ", ".join(
                            f"{n} {f2(r['least_plate_mm'])} / {f2(r['least_mm'])} / {r['limit_mm']:.2f}" for n, r in reg.items() if r["probes"])
                        + f" mm along the inward normals, {bl['probes']} probes {bl['probe_step_mm']:g} mm apart; an edge, its far surface more "
                        f"than {bl['plate_angle_deg']:g}° from parallel, is reported only)"
                        + (f"; the capped air is in {bl['air_shells']} pieces: the pocket is not joined to the chamber" if bl["air_shells"] != 1
                           else "; the pocket is joined to the chamber (the capped air is one piece)")))
        seal = m["seal"]
        short = {n: d for n, d in seal.items() if d["seal_mm"] < min(SEAL_MIN_MM, d["probed_to_mm"])}
        least = min(seal.items(), key=lambda kv: kv[1]["seal_mm"])
        C.append(_check("hole_seal_surface", not short, least[1]["seal_mm"], SEAL_MIN_MM,
                        (f"holes whose rim the recess cuts into: " + ", ".join(f"{n} {d['seal_mm']:.1f} mm" for n, d in short.items()) if short
                         else "every hole keeps an uncut outside around its rim")
                        + f" (least {least[0]} {least[1]['seal_mm']:.1f} mm of {least[1]['probed_to_mm']:.1f} probed; at least "
                        f"{SEAL_MIN_MM:g} mm, a provisional limit: the margin a rim keeps from the voicing)"))
    return C


def run_all(body, params=None, V=None, F=None, cavity_mode_step: bool = True) -> None:
    """Measure the mesh (default: the body's final mesh) and evaluate every check. The cavity-mode step runs a
    second Python process on the exported air mesh; with cavity_mode_step=False the check reports that it
    was not computed (a failure, never a pass)."""
    params = params if params is not None else kernel_bridge.load_params()
    body.measurements = measure(body, V, F)
    body.measurements["cavity_mode"] = (measure_cavity_mode(body) if cavity_mode_step else
                                        dict(computed=False, reason="the cavity-mode step was switched off for this run"))
    body.checks = evaluate(body, body.measurements, params)


def unexpected_failures(body) -> list:
    """Failed checks that the notes do not list as expected. Warnings (status "warn") are never failures."""
    return [c for c in body.checks if c["status"] == "fail" and not c["expected"]]


def expected_failures(body) -> list:
    return [c for c in body.checks if c["status"] in ("fail", "needs_fem") and c["expected"]]


def warnings(body) -> list:
    return [c for c in body.checks if c["status"] == "warn"]
