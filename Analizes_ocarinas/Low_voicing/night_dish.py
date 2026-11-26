"""Night run of 2026-11-25/26: a smooth window and dish for the low voicing (seed P4 only). Experiment code, outside the add-on.

The owner rejected every dish and scoop of series 3 on the look ("the scoop leaves a non smoth surface", "this experiments
fails"). The cause I test here: the add-on's window cutter ("ellipse" cut) is a loft from the window outline to an ellipse
at the outer face (18.7 x 14.8 mm on the seed), and above the outer face it goes on flaring up to z_top. Any dish floor at
the level of the outer face meets that loft at a crease (about 37 deg at the sides, 20 deg at the ramp, 90 deg at the back):
the "second ring" inside the dish.

Two hooks, both installed from outside (no add-on file is changed):

1. night_cut (preset key, a dict): the window cutter is rebuilt from its own rings. Every ring of the add-on's cutter below
   the outer face (z = wall in the voicing frame) is kept exactly as the add-on made it, and a ring exactly at z = wall is
   put on the add-on's own facets. Above the outer face the cutter is no longer the add-on's flare but a smooth sweep: for
   each point of the outline a cubic curve that leaves the outer face along the add-on's own facet (no crease there) and
   arrives level at a rim point, a set distance outward, just above the skin. So the window's flare runs on into the dish
   as one surface, and the dish's rim is where that surface crosses the skin at a shallow angle. The window up to its outer
   face (throat, labium, ramp, area) is the rule's; the voicing hash names it and does not change.
   Keys: side (mm reach beyond the outer-face ellipse, sideways; or tail / bulb apart), tip (reach downstream of the ramp's
   end), q (how fast the reach falls to nothing toward the window's upper edge), eps (the rim point stands this far above
   the skin: 0 is a rim that fades out, 0.4 a clear rim), a, b (fullness of the curve at the window and at the rim),
   start (the sweep never reaches nearer the player than this line, mm from the window's upper edge; 0 = that edge),
   levels (rings of the sweep), out (the level run beyond the rim point).

2. night_skin (preset key, a dict): replaces uneven_wall.skin for this trial. The thick back as in uneven_wall, with:
   dish = dict(len, wid, rim, start, shift, n, floor): a dish whose outline is a superellipse of exponent n (2 = ellipse),
       a level floor that keeps `floor` mm of the extra wall, and a rim `rim` mm wide whose profile has no kink;
   refine = [radius_mm, ...]: every triangle within the radius of the window split in four, one radius per level, with
       closure triangles at the edge of the region (no T-junctions: the shell stays one closed solid);
   splits = n: the whole mesh split n times instead (as uneven_wall);
   smooth = (iterations, radius_mm): the thickness field smoothed over the surface near the window (Laplacian).
"""
from __future__ import annotations

import sys

import numpy as np

from ocarina_addon import meshutil, voicing_geo
import uneven_wall

LAST: dict = {}
_SKIN: dict = {}            # the skin of the build in progress, for the rim heights of night_cut


def _smooth5(u):
    u = np.clip(u, 0.0, 1.0)
    return u * u * u * (u * (6.0 * u - 15.0) + 10.0)


def _s3(x):
    return x * x * (3.0 - 2.0 * x)


def _jsonable(o):
    if isinstance(o, dict):
        return {k: _jsonable(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)):
        return [_jsonable(v) for v in o]
    return o


# ------------------------------------------------------------------ the skin

def _edge_split(cV, cF, n, mark):
    """Split the edges of the marked triangles; close the others with 2-way splits (red-green). Returns cV, cF, n."""
    e_all = np.sort(np.stack([cF[:, [0, 1]], cF[:, [1, 2]], cF[:, [2, 0]]], axis=1), axis=2)      # (T, 3, 2)
    ue, inv = np.unique(e_all.reshape(-1, 2), axis=0, return_inverse=True)
    inv = inv.reshape(-1, 3)
    split = np.zeros(len(ue), bool)
    split[inv[mark].ravel()] = True
    while True:                                   # a triangle with two split edges gets all three (closure)
        two = split[inv].sum(axis=1) == 2
        if not two.any():
            break
        split[inv[two].ravel()] = True
    idx = -np.ones(len(ue), np.int64)
    k = np.flatnonzero(split)
    idx[k] = len(cV) + np.arange(len(k))
    mn = n[ue[k, 0]] + n[ue[k, 1]]
    n = np.vstack([n, mn / np.linalg.norm(mn, axis=1)[:, None]])
    cV = np.vstack([cV, 0.5 * (cV[ue[k, 0]] + cV[ue[k, 1]])])
    cnt = split[inv].sum(axis=1)
    out = [cF[cnt == 0]]
    T3 = cF[cnt == 3]
    m3 = idx[inv[cnt == 3]]                                    # midpoints of edges 01, 12, 20
    a, b, c = T3.T
    out += [np.column_stack([a, m3[:, 0], m3[:, 2]]), np.column_stack([m3[:, 0], b, m3[:, 1]]),
            np.column_stack([m3[:, 2], m3[:, 1], c]), m3]
    T1, I1 = cF[cnt == 1], inv[cnt == 1]
    s1 = split[I1]
    for j in range(3):                                         # the split edge is edge j (vertices j, j+1)
        sel = s1[:, j]
        if not sel.any():
            continue
        t = T1[sel]
        m = idx[I1[sel, j]]
        p, q, r = t[:, j], t[:, (j + 1) % 3], t[:, (j + 2) % 3]
        out += [np.column_stack([p, m, r]), np.column_stack([m, q, r])]
    return cV, np.vstack(out), n


def night_skin(cav, wall, front_less, back_more, window, cfg):
    cV, cF = np.asarray(cav.V, float), np.asarray(cav.F, np.int64)
    n = meshutil.vertex_normals(cV, cF)
    c, fx, fz, half = window
    c, fx, fz = (np.asarray(a, float) for a in (c, fx, fz))
    for _ in range(int(cfg.get("splits", 0))):
        cV, cF, n = _edge_split(cV, cF, n, np.ones(len(cF), bool))
    for rad in cfg.get("refine", ()):
        near = np.linalg.norm(cV - c, axis=1) < float(rad)
        cV, cF, n = _edge_split(cV, cF, n, near[cF].any(axis=1))
    nz = np.clip(n[:, 2], -1.0, 1.0)
    more = back_more * _s3(np.maximum(-nz, 0.0))
    # at_skin: place the dish and the masks by where the skin point lands, not by the chamber's vertex under it. Along the jet
    # the chamber is curved (radius 25 mm), so a skin point lies 1 to 2 mm further from the port than its vertex; the dish of
    # s3-d1 was placed by the vertex, so its rim reaches 1 to 2 mm beyond the line it was given (above the window's upper edge).
    if cfg.get("at_skin"):
        d = cV + (wall + more)[:, None] * n - (c + float(cfg.get("skin_lift", wall)) * fz)
    else:
        d = cV - c
    along = d @ fx
    fy = np.cross(fz, fx)
    fy = fy * (np.sign(fy[0]) or 1.0)                          # toward the tail
    dish = cfg.get("dish")
    extra = more.copy()
    nc = cfg.get("neck_clear")
    if nc:
        # Under the foot of the neck, just above the window's upper edge, the thick skin stood 0.1 to 0.2 mm above the
        # window's outer face and out of the neck's flank (s3-nE1, s3-nA1 failed voicing_keepouts there). Here the extra wall
        # fades to nothing, inside the neck: the neck's own flank is what shows. xw = along + half (0 at the upper edge).
        xw = along + half
        back, inn, hw, soft = float(nc.get("back", 8.0)), float(nc.get("in", 0.6)), float(nc.get("half", 7.0)), float(nc.get("soft", 1.5))
        mx = _s3(np.clip((xw + back + soft) / soft, 0, 1)) * _s3(np.clip((inn + soft - xw) / soft, 0, 1))
        my = _s3(np.clip((hw + soft - np.abs(d @ fy)) / soft, 0, 1))
        extra = extra * (1.0 - mx * my)
    if dish:
        a, b = 0.5 * float(dish["len"]), 0.5 * float(dish["wid"])
        p = float(dish.get("n", 2.0))
        x = along + half - a - float(dish.get("start", 0.0))
        y = d @ fy - float(dish.get("shift", 0.0))
        ax, ay = np.abs(x) / a, np.abs(y) / b
        rho = (ax ** p + ay ** p) ** (1.0 / p)
        grad = np.hypot(ax ** (p - 1.0) / a, ay ** (p - 1.0) / b) * np.maximum(rho, 1e-9) ** (1.0 - p)
        dist = (rho - 1.0) / np.maximum(grad, 1e-9)
        rise = _smooth5(1.0 + dist / float(dish["rim"]))
        floor = float(dish.get("floor", 0.0))
        extra = np.minimum(extra, floor + (extra - floor) * rise) if floor > 0 else extra * rise
    w = wall - front_less * _s3(np.maximum(nz, 0.0)) + extra
    sm = cfg.get("smooth")
    if sm:
        its, rad = int(sm[0]), float(sm[1])
        zone = np.linalg.norm(cV - c, axis=1) < rad
        E = np.concatenate([cF[:, [0, 1]], cF[:, [1, 2]], cF[:, [2, 0]]])
        E = np.concatenate([E, E[:, ::-1]])
        deg = np.bincount(E[:, 0], minlength=len(cV)).astype(float)
        for _ in range(its):
            avg = np.bincount(E[:, 0], weights=w[E[:, 1]], minlength=len(cV)) / np.maximum(deg, 1.0)
            w = np.where(zone, 0.5 * w + 0.5 * avg, w)
        w = np.maximum(w, wall - front_less * _s3(np.maximum(nz, 0.0)))     # never thinner than without the extra wall
    LAST["skin"] = dict(cfg=_jsonable(cfg), vertices=int(len(cV)), triangles=int(len(cF)), wall_least_mm=float(w.min()),
                        wall_most_mm=float(w.max()))
    return cV + w[:, None] * n, cF.copy(), w


# ------------------------------------------------------------------ the window cutter run on into the dish

def _bezier(P0, P1, P2, P3, s):
    s = s[:, None, None]
    return ((1 - s) ** 3) * P0 + 3 * ((1 - s) ** 2) * s * P1 + 3 * (1 - s) * s * s * P2 + s ** 3 * P3


def extend_window(vs, v, cfg, skin):
    o, fx, fy, fz = (np.asarray(a, float) for a in vs.frame)
    R = np.stack([fx, fy, fz], axis=1)
    L, wall = float(v.window_length_mm), float(v.wall_at_window_mm)
    WV, WF = vs.window
    n = len(vs.outline)
    P = (np.asarray(WV, float) - o) @ R
    P[:, 0] += L                                                    # xw: 0 at the exit, L at the lip
    nr = (len(P) - 2) // n
    rings = P[:nr * n].reshape(nr, n, 3)
    z = rings[:, :, 2].mean(axis=1)
    if np.abs(rings[:, :, 2] - z[:, None]).max() > 1e-6 or not np.all(np.diff(z) > 0):
        raise meshutil.GeometryError("night_cut: the add-on's window cutter is not a stack of level rings")
    if (cfg.get("bowl") and cfg["bowl"].get("fine", 0.1)) or cfg.get("prism"):
        rings = _fine_rings(vs, v, rings, float((cfg.get("bowl") or {}).get("fine", 0.1)))
        z = rings[:, :, 2].mean(axis=1)
    if cfg.get("subdivide"):
        # the lip's two straight flanks are one segment each in the add-on's outline (2.5 mm), stretched to 4.2 mm at the outer
        # face by the loft: the profiles of the cut were 4 mm apart there, a flat strip at the bottom of every dish
        rings = _subdivide(rings, int(np.argmin(np.abs(z - wall))), float(cfg["subdivide"]))
        n = rings.shape[1]
    if cfg.get("prism"):
        return _prism_bowl_cut(vs, v, cfg, cfg["prism"], rings, (o, fx, fy, fz), L, wall, float(np.sign(fy[0]) or 1.0), skin)
    if cfg.get("bowl"):
        return _bowl_cut(vs, v, cfg, cfg["bowl"], rings, (o, fx, fy, fz), L, wall, float(np.sign(fy[0]) or 1.0), skin)
    J = int(np.flatnonzero(z < wall - 1e-6).max())
    k = (wall - z[J]) / (z[J + 1] - z[J])
    Rw = rings[J] + k * (rings[J + 1] - rings[J])                 # on the add-on's own facets, at the outer face
    D0 = rings[J + 1] - rings[J]
    D0 /= np.linalg.norm(D0, axis=1)[:, None]
    # outward direction in the outer face (the ring is counter-clockwise seen from outside)
    t = np.roll(Rw[:, :2], -1, axis=0) - np.roll(Rw[:, :2], 1, axis=0)
    u = np.column_stack([t[:, 1], -t[:, 0]])
    u /= np.linalg.norm(u, axis=1)[:, None]
    if (u * (Rw[:, :2] - Rw[:, :2].mean(axis=0))).sum() < 0:
        u = -u
    ts = float(np.sign(fy[0]) or 1.0)                              # +y of the voicing frame is toward the tail if ts > 0
    phi = np.arctan2(u[:, 1], u[:, 0])
    tail = u[:, 1] * ts > 0
    Rs = np.where(tail, float(cfg.get("tail", cfg.get("side", 8.0))), float(cfg.get("bulb", cfg.get("side", 8.0))))
    Rt = float(cfg.get("tip", 2.0))
    q = float(cfg.get("q", 1.0))
    ap = np.abs(phi)
    reach = np.where(ap <= 0.5 * np.pi, Rt * np.cos(ap) ** 2 + Rs * np.sin(ap) ** 2,
                     Rs * np.cos(np.clip((ap - 0.5 * np.pi) / (0.5 * np.pi), 0.0, 1.0) * 0.5 * np.pi) ** q)
    for _ in range(3):                                             # gently along the ring
        reach = (np.roll(reach, 1) + 2.0 * reach + np.roll(reach, -1)) / 4.0
    x_min = float(cfg.get("start", 0.0))
    back = u[:, 0] < -1e-9
    lim = np.where(back, (Rw[:, 0] - x_min) / np.maximum(-u[:, 0], 1e-9), np.inf)
    reach = np.maximum(np.minimum(reach, lim), 0.0)
    out = float(cfg.get("out", 0.5)) * np.clip(reach / 2.0, 0.0, 1.0)
    room = np.where(back, (Rw[:, 0] + reach * u[:, 0] - x_min) / np.maximum(-u[:, 0], 1e-9), np.inf)
    out = np.minimum(out, np.maximum(room, 0.0))

    # the skin's height over the rim points (rays from outside along -z of the voicing frame)
    tree = meshutil.bvh(*skin)

    def skin_z(xy):
        zs = []
        for xw, y in xy:
            p = o + (xw - L) * fx + y * fy + 40.0 * fz
            hits = meshutil.ray_hits(tree, p, -fz, 80.0, limit=1)
            zs.append(40.0 - hits[0][0] if hits else -1e9)
        return np.array(zs)

    ov = cfg.get("oval")
    if ov:
        return _oval_cut(vs, v, cfg, ov, rings, J, Rw, D0, u, skin_z, x_min, (o, fx, fy, fz), L, wall, ts)
    P1xy = Rw[:, :2] + reach[:, None] * u
    hz = np.maximum.reduce([skin_z(P1xy), skin_z(P1xy + 0.5 * out[:, None] * u), skin_z(P1xy + out[:, None] * u)])
    eps = float(cfg.get("eps", 0.25))
    h1 = np.maximum(hz + eps, wall + 0.1)
    for _ in range(int(cfg.get("h_smooth", 2))):                    # the rim height along the ring, gently
        h1 = np.maximum((np.roll(h1, 1) + 2.0 * h1 + np.roll(h1, -1)) / 4.0, hz + 0.5 * eps)
    z_top = float(vs.info["z_top_mm"])
    z_cap = max(z_top, float(h1.max()) + 0.6)
    P0 = Rw
    P3 = np.column_stack([P1xy, h1])
    U3 = np.column_stack([u, np.zeros(n)])
    rise = h1 - wall
    du = (D0 * U3).sum(axis=1)
    a_frac, b_frac = float(cfg.get("a", 0.6)), float(cfg.get("b", 0.5))
    lim_r = np.where(du > 1e-6, reach / np.maximum(du, 1e-6), np.inf)
    alpha = a_frac * np.minimum(rise / np.maximum(D0[:, 2], 1e-6), lim_r)
    beta = b_frac * reach
    P1c = P0 + alpha[:, None] * D0
    P2c = P3 - beta[:, None] * U3
    nl = int(cfg.get("levels", 16))
    s = 0.5 - 0.5 * np.cos(np.pi * np.arange(1, nl + 1) / nl)
    sweep = _bezier(P0[None], P1c[None], P2c[None], P3[None], s)    # (nl, n, 3)
    flat = np.column_stack([P1xy + out[:, None] * u, h1])
    cap = flat.copy()
    cap[:, 2] = z_cap
    allr = [rings[i] for i in range(J + 1)] + [Rw] + list(sweep) + [flat, cap]
    V, F = meshutil.prism_from_rings(allr)
    V[:, 0] -= L
    V = meshutil.frame_points(V, o, fx, fy, fz)
    if meshutil.volume(V, F) < 0:
        F = F[:, ::-1]
    bad = meshutil.self_intersections(V, F)
    if bad:
        raise meshutil.GeometryError(f"night_cut: the swept window cutter intersects itself ({bad} pairs)")
    LAST["cut"] = dict(cfg=_jsonable(cfg), rings_kept=J + 1, z_outer_face_mm=wall, z_cap_mm=z_cap, z_top_addon_mm=z_top,
                       reach_side_max_mm=float(reach.max()), reach_tip_mm=float(reach[np.argmin(np.abs(phi))]),
                       rim_height_min_mm=float(h1.min() - wall), rim_height_max_mm=float(h1.max() - wall),
                       rim_xw_min_mm=float((P1xy[:, 0] + out * u[:, 0]).min()),
                       rim_y_extent_mm=[float(P1xy[:, 1].min()), float(P1xy[:, 1].max())],
                       rim_xw_extent_mm=[float(P1xy[:, 0].min()), float(P1xy[:, 0].max())],
                       cutter_triangles=int(len(F)), cutter_volume_mm3=float(meshutil.volume(V, F)))
    return V, F


def _oval_reach(P0, u, ov, ts):
    """Distance from each P0 along u to the superellipse rim outline (0 where P0 is outside it)."""
    a, b, n = float(ov["a"]), float(ov["b"]), float(ov.get("n", 2.0))
    xc, yc = float(ov["xc"]), ts * float(ov.get("shift", 0.0))

    def f(p):
        return (np.abs((p[:, 0] - xc) / a) ** n + np.abs((p[:, 1] - yc) / b) ** n) ** (1.0 / n)

    inside = f(P0) < 1.0
    lo, hi = np.zeros(len(P0)), np.full(len(P0), 2.0 * max(a, b))
    for _ in range(40):
        mid = 0.5 * (lo + hi)
        ok = f(P0 + mid[:, None] * u) < 1.0
        lo, hi = np.where(ok, mid, lo), np.where(ok, hi, mid)
    return np.where(inside, lo, 0.0)


def _oval_cut(vs, v, cfg, ov, rings, J, Rw, D0, u, skin_z, x_min, frame, L, wall, ts):
    """The window's cut run on into an oval dish, as one surface: from the outer face along the add-on's own facet, a round-over
    that ends level at the floor, a level floor, and a rim that rises with no kink at either end to just above the skin at the
    oval outline. depth = how far the floor lies under the skin at the rim (0 = no floor: a scoop that rises to the rim)."""
    o, fx, fy, fz = frame
    n = len(Rw)
    P0 = Rw
    # Each profile runs in the upright plane of the add-on's own facet direction at the outer face, so it does not bend in
    # plan: profiles that left along the ramp (downstream) and turned toward the ring's normal crossed each other (first
    # builds of s3-nB1, s3-nB2). Where the add-on's wall is upright (the upper edge) the ring's normal is used.
    Dh = D0[:, :2]
    mag = np.linalg.norm(Dh, axis=1)
    wm = _s3(np.clip(mag / 0.35, 0.0, 1.0))[:, None]
    ue = wm * Dh / np.maximum(mag, 1e-9)[:, None] + (1.0 - wm) * u
    # never more than 30 deg off the ring's normal (near the widest points the add-on's facets slide along the ring), and
    # the turn smoothed along the ring
    th = np.arctan2(u[:, 0] * ue[:, 1] - u[:, 1] * ue[:, 0], (u * ue).sum(axis=1))
    th = np.clip(th, -np.radians(float(ov.get("turn_max", 0.0))), np.radians(float(ov.get("turn_max", 0.0))))
    for _ in range(int(ov.get("u_smooth", 4))):
        th = (np.roll(th, 1) + 2.0 * th + np.roll(th, -1)) / 4.0
    c_, s_ = np.cos(th), np.sin(th)
    u = np.column_stack([c_ * u[:, 0] - s_ * u[:, 1], s_ * u[:, 0] + c_ * u[:, 1]])
    # the facet direction laid into the upright plane of u (no bend in plan); where it was turned the start keeps its slope
    D0 = np.column_stack([np.maximum((D0[:, :2] * u).sum(axis=1), 0.0)[:, None] * u, D0[:, 2:3]])
    D0 /= np.linalg.norm(D0, axis=1)[:, None]
    reach = _oval_reach(P0[:, :2], u, ov, ts)
    for _ in range(int(ov.get("r_smooth", 2))):
        reach = (np.roll(reach, 1) + 2.0 * reach + np.roll(reach, -1)) / 4.0
    back = u[:, 0] < -1e-9
    lim = np.where(back, (Rw[:, 0] - x_min) / np.maximum(-u[:, 0], 1e-9), np.inf)
    reach = np.maximum(np.minimum(reach, lim), 0.0)
    rimw = np.minimum(float(ov.get("rim", 3.0)), 0.55 * reach)
    rf = np.minimum(float(ov.get("round", 2.5)), 0.8 * np.maximum(reach - rimw, 0.0))        # keep some floor: no coincident rings
    Pr_xy = P0[:, :2] + reach[:, None] * u
    out = float(cfg.get("out", 0.5)) * np.clip(reach / 2.0, 0.0, 1.0)
    out = np.minimum(out, np.where(back, np.maximum((Pr_xy[:, 0] - x_min) / np.maximum(-u[:, 0], 1e-9), 0.0), np.inf))
    hz = np.maximum.reduce([skin_z(Pr_xy), skin_z(Pr_xy + 0.5 * out[:, None] * u), skin_z(Pr_xy + out[:, None] * u)])
    eps = float(cfg.get("eps", 0.2))
    hr = np.maximum(hz + eps, wall + 0.1)
    for _ in range(int(cfg.get("h_smooth", 3))):
        hr = np.maximum((np.roll(hr, 1) + 2.0 * hr + np.roll(hr, -1)) / 4.0, hz + 0.5 * eps)
    depth, fmin = float(ov.get("depth", 1.0)), float(ov.get("fmin", 0.3))
    # drop: beyond the ramp's end the floor may sink below the outer face's level (the body curves away fast along the jet), so
    # the dish keeps a rim downstream too. Never more than `depth` under the skin: the wall under it stays over 4 mm.
    x_tip = float(Rw[:, 0].max())
    low = wall + fmin - float(ov.get("drop", 0.0)) * _s3(np.clip((Pr_xy[:, 0] - (x_tip - 3.0)) / 5.0, 0.0, 1.0))
    if ov.get("taper"):
        # the floor's depth fades to nothing where the skin at the rim stands barely above the outer face (downstream, where
        # the body curves away): there the dish merges into the ramp's end as the scoop does, with no trench (s3-nB8, s3-nB9)
        depth = depth * _s3(np.clip((hz - wall - fmin) / float(ov["taper"]), 0.0, 1.0))
    hf = np.maximum(low, hr - depth)
    for _ in range(int(cfg.get("h_smooth", 3))):
        hf = (np.roll(hf, 1) + 2.0 * hf + np.roll(hf, -1)) / 4.0
    hf = np.minimum(np.maximum(hf, low), hr)
    U3 = np.column_stack([u, np.zeros(n)])
    # segment 1: the round-over, a cubic from the outer face (tangent to the add-on's facet) to the floor, level at its end
    Pf = np.column_stack([P0[:, :2] + rf[:, None] * u, hf])
    du = (D0 * U3).sum(axis=1)
    rise = np.maximum(np.abs(hf - wall), 0.05)
    a1 = float(ov.get("fa", 0.6)) * np.minimum(rise / np.maximum(D0[:, 2], 1e-6), np.where(du > 1e-6, rf / np.maximum(du, 1e-6), np.inf))
    c1 = P0 + a1[:, None] * D0
    c2 = Pf - (float(ov.get("fb", 0.5)) * rf)[:, None] * U3
    n1, n2, n3 = int(ov.get("n1", 10)), int(ov.get("n2", 3)), int(ov.get("n3", 12))
    s1 = 0.5 - 0.5 * np.cos(np.pi * np.arange(1, n1 + 1) / n1)
    seg1 = _bezier(P0[None], c1[None], c2[None], Pf[None], s1)
    if ov.get("g2"):
        # The round-over as a quintic height over the distance: it starts on the add-on's facet slope with no curvature and
        # ends level with no curvature, so the floor follows on with no change of curvature either (the cubic left a soft
        # ring there, s3-nB4). H(t) = m t + (10 - 6m) t^3 + (8m - 15) t^4 + (6 - 3m) t^5, m = start slope x rf / rise; it rises
        # without overshoot for m up to about 2.5, so the round-over is made shorter where the start is steep.
        dz = hf - wall
        s0 = D0[:, 2] / np.maximum(np.linalg.norm(D0[:, :2], axis=1), 1e-6)
        sg = np.where(np.abs(dz) > 1e-3, np.sign(dz), 1.0)
        rf2 = np.minimum(rf, 2.5 * np.maximum(np.abs(dz), 0.05) / np.maximum(s0, 1e-3))
        rf2 = np.where(dz < 0, rf, rf2)                     # going down after the ramp: the full length, it crests first
        m = s0 * rf2 / (sg * np.maximum(np.abs(dz), 0.05))
        t = np.arange(1, n1 + 1) / n1
        H = m[None] * t[:, None] + (10 - 6 * m)[None] * t[:, None] ** 3 + (8 * m - 15)[None] * t[:, None] ** 4 + (6 - 3 * m)[None] * t[:, None] ** 5
        g2 = np.concatenate([P0[None, :, :2] + (t[:, None] * rf2[None])[..., None] * u[None], (wall + dz[None] * H)[..., None]], axis=2)
        wg = _s3(np.clip(4.0 - s0, 0.0, 1.0))[None, :, None]          # steeper than about 76 deg: keep the cubic
        if ov.get("g2_smooth"):
            # the switch between the quintic and the cubic, and the shortened round-over, smoothed along the ring: a narrow switch
            # left a straight line on the floor from the window's widest points (s3-nB10, s3-nB14)
            k = int(ov["g2_smooth"])
            w1 = _s3(np.clip((5.0 - s0) / 3.0, 0.0, 1.0))
            for _ in range(k):
                w1 = (np.roll(w1, 1) + 2.0 * w1 + np.roll(w1, -1)) / 4.0
                rf2 = (np.roll(rf2, 1) + 2.0 * rf2 + np.roll(rf2, -1)) / 4.0
            m = s0 * rf2 / (sg * np.maximum(np.abs(dz), 0.05))
            H = m[None] * t[:, None] + (10 - 6 * m)[None] * t[:, None] ** 3 + (8 * m - 15)[None] * t[:, None] ** 4 + (6 - 3 * m)[None] * t[:, None] ** 5
            g2 = np.concatenate([P0[None, :, :2] + (t[:, None] * rf2[None])[..., None] * u[None], (wall + dz[None] * H)[..., None]], axis=2)
            wg = w1[None, :, None]
        seg1 = wg * g2 + (1.0 - wg) * seg1
        rf = (np.maximum(wg[0, :, 0] * rf2 + (1.0 - wg[0, :, 0]) * rf, 1e-3) if ov.get("g2_smooth")
              else np.where(wg[0, :, 0] > 0.5, np.maximum(rf2, 1e-3), rf))
    # segment 2: the floor, level
    s2 = np.arange(1, n2 + 1) / (n2 + 1)
    r2 = rf[None] + s2[:, None] * (reach - rimw - rf)[None]
    seg2 = np.concatenate([P0[None, :, :2] + r2[..., None] * u[None], np.broadcast_to(hf, r2.shape)[..., None]], axis=2)
    # segment 3: the rim, quintic in height (no kink at the floor or at the top)
    s3 = np.arange(0, n3 + 1) / n3
    r3 = (reach - rimw)[None] + s3[:, None] * rimw[None]
    z3 = hf[None] + (hr - hf)[None] * _smooth5(s3)[:, None]
    seg3 = np.concatenate([P0[None, :, :2] + r3[..., None] * u[None], z3[..., None]], axis=2)
    prof = np.concatenate([seg1, seg2, seg3], axis=0)                  # (levels, n, 3)
    # where the reach is nearly nothing (at the window's upper edge) the profile is a wall leaning back at the keep-out's own
    # 45 deg (chamfer = 1; 0 = upright as the add-on's square roof cut): the thick skin stands 0.1 to 0.2 mm above the outer face
    # there, and an upright wall left it inside the flare (s3-nE1, s3-nA1 failed voicing_keepouts on exactly that point).
    zv = wall + (hr - wall)[None] * (np.arange(1, len(prof) + 1) / len(prof))[:, None]
    lean_max = max(-x_min, 0.0) / np.maximum(-u[:, 0], 0.5)
    lean = np.minimum(float(ov.get("chamfer", 1.0)) * (zv - wall), lean_max[None, :])
    vert = np.concatenate([P0[None, :, :2] + lean[..., None] * u[None], zv[..., None]], axis=2)
    wgt = _s3(np.clip(reach / 1.5, 0.0, 1.0))[None, :, None]
    prof = wgt * prof + (1.0 - wgt) * vert
    LAST["debug0"] = dict(P0=P0[0].tolist(), D0=D0[0].tolist(), u=u[0].tolist(), reach=float(reach[0]), rf=float(rf[0]), rimw=float(rimw[0]),
                          hf=float(hf[0]), hr=float(hr[0]), wall=wall, a1=float(a1[0]), prof=np.round(prof[:, 0, :], 3).tolist())
    z_top = float(vs.info["z_top_mm"])
    z_cap = max(z_top, float(hr.max()) + 0.6)
    flat = np.column_stack([prof[-1, :, :2] + np.maximum(out, 0.05)[:, None] * u, hr])       # on outward from the profile's last point
    cap = flat.copy()
    cap[:, 2] = z_cap
    allr = [rings[i] for i in range(J + 1)] + [Rw] + list(prof) + [flat, cap]
    V, F = meshutil.prism_from_rings(allr)
    V[:, 0] -= L
    V = meshutil.frame_points(V, o, fx, fy, fz)
    if meshutil.volume(V, F) < 0:
        F = F[:, ::-1]
    bad = meshutil.self_intersections(V, F)
    if bad:
        raise meshutil.GeometryError(f"night_cut: the oval window cutter intersects itself ({bad} pairs)")
    LAST["cut"] = dict(cfg=_jsonable(cfg), mode="oval", rings_kept=J + 1, z_cap_mm=z_cap, z_top_addon_mm=z_top,
                       reach_min_mm=float(reach.min()), reach_max_mm=float(reach.max()),
                       floor_above_outer_face_mm=[float(hf.min() - wall), float(hf.max() - wall)],
                       rim_above_outer_face_mm=[float(hr.min() - wall), float(hr.max() - wall)],
                       rim_xw_extent_mm=[float(Pr_xy[:, 0].min()), float(Pr_xy[:, 0].max())],
                       rim_y_extent_mm=[float(Pr_xy[:, 1].min()), float(Pr_xy[:, 1].max())],
                       cutter_triangles=int(len(F)), cutter_volume_mm3=float(meshutil.volume(V, F)))
    return V, F


# ------------------------------------------------------------------ batch 2 (2026-11-25, morning): one concave bowl, the window a hole in it

def _subdivide(rings, top, max_len):
    """Insert points along every ring's own edges where ring `top` has an edge longer than max_len, at the same parameters in
    every ring. The new points lie on the add-on's ring edges, so the rule's surface is kept (only the facets' diagonals move,
    by far less than 0.01 mm)."""
    nr, n, _ = rings.shape
    seg = np.linalg.norm(np.roll(rings[top, :, :2], -1, axis=0) - rings[top, :, :2], axis=1)
    cols = []
    for i in range(n):
        j = (i + 1) % n
        cols.append(rings[:, i:i + 1, :])
        m = int(np.ceil(seg[i] / max_len)) - 1
        if m > 0:
            t = (np.arange(1, m + 1) / (m + 1))[None, :, None]
            cols.append(rings[:, i:i + 1, :] * (1.0 - t) + rings[:, j:j + 1, :] * t)
    return np.concatenate(cols, axis=1)


def _fine_rings(vs, v, rings, step, extra=3.0):
    """The add-on's "ellipse" window cut from its own formula (voicing_geo.build) at levels `step` mm apart and at the add-on's
    own levels, checked against the add-on's rings (to 1e-5 mm): the same surface without its 0.55 mm facets, whose small
    creases showed as rings inside every funnel of the night run. Carried on `extra` mm above the add-on's top ring."""
    cone = vs.info.get("cone") or {}
    if cone.get("style") != "ellipse":
        raise meshutil.GeometryError("bowl: fine rings need the 'ellipse' window cut")
    out = np.asarray(vs.outline, float)
    n0 = len(out)
    e, wall = float(v.labium_edge_thickness_mm), float(v.wall_at_window_mm)
    p_ = float(cone["flare_exponent"])
    ex_c, ex_a, ex_b = float(cone["ellipse_centre_xw_mm"]), 0.5 * float(cone["ellipse_length_mm"]), 0.5 * float(cone["ellipse_width_mm"])
    zl = rings[:, 0, 2]
    roof = float(vs.info["windway_roof_at_exit_plane_z_mm"])
    z_shelf = float(zl[np.argmin(np.abs(zl - min(max(roof + voicing_geo.SHELF_LAND_DEFAULT_MM, e + 0.2), wall - 0.2)))])
    nx, ny = np.cos(out[:, 2]), np.sin(out[:, 2])
    xb = float(out[np.argmax(out[:, 1]), 0])
    psi = np.arctan2(out[:, 1], out[:, 0] - xb)
    qx, qy = ex_c + ex_a * np.cos(psi), ex_b * np.sin(psi)
    uu = np.clip((np.degrees(np.abs(psi)) - 90.0) / voicing_geo.ELLIPSE_START_BLEND_DEG, 0.0, 1.0)
    z0 = e + (z_shelf - e) * (uu * uu * (3.0 - 2.0 * uu))
    dx, dy = qx - out[:, 0], qy - out[:, 1]

    def ring_at(zz):
        t = np.clip((zz - z0) / (wall - z0), 0.0, None)
        sx, sy = dx * t, dy * t ** p_
        sn = np.minimum(sx * nx + sy * ny, 0.0) if voicing_geo.ELLIPSE_NO_OVERHANG else np.zeros(n0)
        return np.column_stack([out[:, 0] + sx - sn * nx, out[:, 1] + sy - sn * ny, np.full(n0, zz)])

    err = max(float(np.abs(ring_at(float(zl[k])) - rings[k]).max()) for k in range(len(zl)) if zl[k] > e + 1e-9)
    if err > 1e-5:
        raise meshutil.GeometryError(f"bowl: the window cut's formula differs from the add-on's rings by {err:.2e} mm")
    lev = list(zl[zl > e + 1e-9])
    for zz in np.arange(e + step, float(zl.max()) + extra + 1e-9, step):
        if np.abs(np.asarray(lev) - zz).min() > 0.3 * step:
            lev.append(float(zz))
    LAST["fine_rings"] = dict(step_mm=step, levels=len(lev), formula_vs_addon_max_mm=err, z_shelf_mm=z_shelf)
    return np.stack([rings[k] for k in range(len(zl)) if zl[k] <= e + 1e-9] + [ring_at(zz) for zz in sorted(lev)])


def _bezier5(P, s):
    s = s[:, None, None]
    c = [1, 5, 10, 10, 5, 1]
    return sum(c[k] * s ** k * (1 - s) ** (5 - k) * P[k][None] for k in range(6))


def _cast_grid(meshes, frame, L, xs, ys):
    """Height (voicing frame z) of the topmost of the meshes over a grid of (xw, y), rays from outside along -z. NaN = miss."""
    o, fx, fy, fz = frame
    trees = [meshutil.bvh(np.asarray(V, float), np.asarray(F)) for V, F in meshes]
    Z = np.full((len(ys), len(xs)), np.nan)
    for j, y in enumerate(ys):
        b0 = o + float(y) * fy + 40.0 * fz - L * fx
        for i, xw in enumerate(xs):
            p = b0 + float(xw) * fx
            best = np.nan
            for tree in trees:
                hits = meshutil.ray_hits(tree, p, -fz, 90.0, limit=1)
                if hits:
                    zz = 40.0 - hits[0][0]
                    if not best >= zz:
                        best = zz
            Z[j, i] = best
    return Z


def _gauss(Z, sigma, h):
    """Gaussian smoothing of a grid with holes (normalised convolution); the holes stay holes."""
    if sigma <= 0:
        return Z.copy()
    r = int(np.ceil(3.0 * sigma / h))
    k = np.exp(-0.5 * (np.arange(-r, r + 1) * h / sigma) ** 2)
    k /= k.sum()
    m = np.isfinite(Z).astype(float)
    A = np.where(np.isfinite(Z), Z, 0.0)

    def conv(M):
        M = np.apply_along_axis(lambda row: np.convolve(row, k, mode="same"), 1, M)
        return np.apply_along_axis(lambda col: np.convolve(col, k, mode="same"), 0, M)

    out = conv(A) / np.maximum(conv(m), 1e-9)
    return np.where(np.isfinite(Z), out, np.nan)


def _fill(Z):
    """Holes of a grid filled from their neighbours (a few rings outward), the rest with the lowest value."""
    Z = Z.copy()
    for _ in range(40):
        bad = ~np.isfinite(Z)
        if not bad.any():
            break
        P = np.pad(Z, 1, constant_values=np.nan)
        nb = np.stack([P[:-2, 1:-1], P[2:, 1:-1], P[1:-1, :-2], P[1:-1, 2:]])
        with np.errstate(invalid="ignore"):
            avg = np.nanmean(np.where(np.isfinite(nb), nb, np.nan), axis=0)
        Z = np.where(bad & np.isfinite(avg), avg, Z)
    return np.where(np.isfinite(Z), Z, np.nanmin(Z))


def _interp(Z, xs, ys, x, y):
    h = xs[1] - xs[0]
    gx = np.clip((np.asarray(x) - xs[0]) / h, 0.0, len(xs) - 1.000001)
    gy = np.clip((np.asarray(y) - ys[0]) / h, 0.0, len(ys) - 1.000001)
    i0, j0 = np.floor(gx).astype(int), np.floor(gy).astype(int)
    tx, ty = gx - i0, gy - j0
    return ((1 - ty) * ((1 - tx) * Z[j0, i0] + tx * Z[j0, i0 + 1]) + ty * ((1 - tx) * Z[j0 + 1, i0] + tx * Z[j0 + 1, i0 + 1]))


def _smax(a, b, k):
    """Smooth maximum: never below max(a, b), at most k / 2 above it where a = b."""
    return 0.5 * (a + b + np.sqrt((a - b) ** 2 + k * k)) if k > 0 else np.maximum(a, b)


def _inside(poly, x, y):
    """Points (x, y) inside the closed polygon poly (n, 2): even-odd rule."""
    x, y = np.asarray(x, float), np.asarray(y, float)
    ins = np.zeros(x.shape, bool)
    px, py = poly[:, 0], poly[:, 1]
    qx, qy = np.roll(px, -1), np.roll(py, -1)
    for a, b, c, d in zip(px, py, qx, qy):
        cond = (b > y) != (d > y)
        with np.errstate(divide="ignore", invalid="ignore"):
            xc = a + (y - b) * (c - a) / (d - b)
        ins ^= cond & (x < xc)
    return ins


def _bowl_cut(vs, v, cfg, bw, rings, frame, L, wall, ts, skin):
    """One concave bowl with the window as a hole in it (batch 2).

    The bowl is one smooth height field over the window face: B = S - d, where S is the outside (the thick skin and the neck)
    smoothed over `sig` mm, and d = D * ((1 - rho^p)+)^q is the depth inside a superellipse (rho = 1 on the outline): p = 2 is a
    paraboloid, larger p a flatter floor with steeper sides; q = 1 a clear rim, larger q a softer one. Floors under it:
    - `under` mm of plastic over the chamber and the voicing pocket (the rule's 4 mm under the dish), smooth maximum;
    - `roof` mm of plastic over the windway (where the bowl reaches above the window's upper edge);
    - `drop` mm lower within `drop_r` mm of the window outline, and `under` less by as much there: a named test of a lower wall
      at the window (the window's walls above that height become the bowl's).
    The window cutter is the add-on's own up to where its surface meets B, point by point (the hole's edge), then a round-over
    of `lip` mm, then B along the outward normal of the hole's edge to the bowl's outline, then just above the outside."""
    o, fx, fy, fz = frame
    nr, n, _ = rings.shape
    h = float(bw.get("grid", 0.3))
    xs = np.round(np.arange(-12.0, 36.0 + 1e-9, h), 4)
    ys = np.round(np.arange(-30.0, 30.0 + 1e-9, h), 4)
    outer = [skin] + ([_SKIN["block"]] if _SKIN.get("block") is not None else [])
    S = _cast_grid(outer, frame, L, xs, ys)
    inner = [m for m in (_SKIN.get("cav"), _SKIN.get("pocket")) if m is not None]
    C = _fill(_cast_grid(inner, frame, L, xs, ys)) if inner else None
    S = _fill(S)
    Ss = _gauss(S, float(bw.get("sig", 1.5)), h)
    X, Y = np.meshgrid(xs, ys)
    D, p_, q_ = float(bw.get("D", 1.5)), float(bw.get("p", 2.0)), float(bw.get("q", 1.0))
    if bw.get("contour"):
        # batch 4: the hollow shaped to the teardrop (night_dish._contour_field)
        rho, p_g, CP = _contour_field(X, Y, bw["contour"], np.asarray(vs.outline, float), L)
        a_, xc = 0.5 * float(CP[:, 0].max() - CP[:, 0].min()), 0.5 * float(CP[:, 0].max() + CP[:, 0].min())
        b_, yc, pn = float(CP[:, 1].max()), 0.0, 2.0
    else:
        a_, b_ = float(bw["a"]), float(bw["b"])
        xc, yc, pn = float(bw["xc"]), ts * float(bw.get("shift", 0.0)), float(bw.get("n", 2.0))
        rho = (np.abs((X - xc) / a_) ** pn + np.abs((Y - yc) / b_) ** pn) ** (1.0 / pn)
        p_g = p_
    d = D * np.clip(1.0 - rho ** p_g, 0.0, None) ** q_
    if bw.get("roof_mode") == "soft":
        # over the windway (above the window's upper edge) the bowl is made shallower smoothly, so that it keeps `roof` mm over
        # the windway's roof: the hard floor of s3-mK1 left a flat ledge with corners there
        info_ = vs.info
        zr0 = float(info_.get("windway_roof_at_exit_plane_z_mm", 1.67)) + np.maximum(-X, 0.0) * np.tan(np.radians(float(info_.get("windway_pitch_deg", 0.0))))
        hw0 = 0.5 * float(getattr(v, "windway_width_mm", v.window_width_mm)) + 1.5
        st0 = _smooth5((hw0 + 3.0 - np.abs(Y)) / 3.0) * _smooth5((2.5 - X) / 2.5)
        d_lim = np.maximum(Ss - (zr0 + float(bw.get("roof", 1.6)) + float(bw.get("roof_margin", 0.15))), 0.0) + 10.0 * (1.0 - st0)
        d_lim = _gauss(d_lim, float(bw.get("roof_sig", 1.5)), h)
        kk_ = float(bw.get("roof_k", 0.3))
        d = 0.5 * (d + d_lim - np.sqrt((d - d_lim) ** 2 + kk_ * kk_))          # smooth minimum
        d = np.maximum(d, 0.0)
    # the window term: distance to the window outline (0 inside)
    out = np.asarray(vs.outline, float)[:, :2]
    poly = out
    if bw.get("drop_shape") == "ring":
        # lowered around the rule's opening at the outer face (the ramp's sides too), not only around the window: the edge
        # comes down the wall all round, the ramp is cut shorter
        zz = rings[:, 0, 2]
        kw = int(np.flatnonzero(zz < wall).max())
        tw = (wall - zz[kw]) / (zz[kw + 1] - zz[kw])
        poly = (rings[kw] + tw * (rings[kw + 1] - rings[kw]))[:, :2]
    dist = np.full(X.shape, np.inf)
    for px, py in poly[::2]:
        dist = np.minimum(dist, np.hypot(X - px, Y - py))
    dist = np.where(_inside(poly, X, Y), 0.0, dist)
    drop, drop_r = float(bw.get("drop", 0.0)), float(bw.get("drop_r", 5.0))
    K = _smooth5(1.0 - dist / max(drop_r, 1e-6)) if drop > 0 else np.zeros_like(X)
    B = Ss - d - drop * K
    k_s = float(bw.get("k", 0.4))
    under = bw.get("under", 4.0)
    if under is not None and C is not None:
        # the chamber's height taken at its highest within 0.6 mm (no smoothing below the true surface), then softened
        Cd = C.copy()
        rr = max(int(round(0.6 / h)), 1)
        for dj in range(-rr, rr + 1):
            for di in range(-rr, rr + 1):
                Cd = np.maximum(Cd, np.roll(np.roll(C, dj, axis=0), di, axis=1))
        B = _smax(B, _gauss(Cd, 0.4, h) + float(under) - drop * K, k_s)
    if bw.get("keep_ramp"):
        # never below the outer face inside the rule's opening at the outer face: the window's cut is then the rule's all the
        # way up to the outer face, the ramp's far end included (the bowl dipped under it by up to 0.4 mm there: s3-mT2)
        zz = rings[:, 0, 2]
        kw = int(np.flatnonzero(zz < wall).max())
        tw = (wall - zz[kw]) / (zz[kw + 1] - zz[kw])
        poly_w = (rings[kw] + tw * (rings[kw + 1] - rings[kw]))[:, :2]
        insw = _inside(poly_w, X, Y)
        dw = np.full(X.shape, np.inf)
        for px, py in poly_w[::2]:
            dw = np.minimum(dw, np.hypot(X - px, Y - py))
        lift = np.where(insw, 1.0, _smooth5(1.0 - dw / 0.6))              # held up to 0.6 mm outside, fading
        B = np.maximum(B, B + lift * np.maximum(wall + 0.02 - B, 0.0))
    # the windway roof under the bowl above the window's upper edge
    roof = float(bw.get("roof", 1.6))
    info = vs.info
    z_roof_exit = float(info.get("windway_roof_at_exit_plane_z_mm", 1.67))
    pitch = np.radians(float(info.get("windway_pitch_deg", 0.0)))
    half_w = 0.5 * float(getattr(v, "windway_width_mm", v.window_width_mm)) + 1.5
    zr = z_roof_exit + np.maximum(-X, 0.0) * np.tan(pitch)
    strip = _smooth5((half_w + 2.5 - np.abs(Y)) / 2.5) * _smooth5((2.0 - X) / 2.0)
    B = np.where(strip > 0, _smax(B, zr + roof - 10.0 * (1.0 - strip), k_s), B)
    tf = bw.get("top_follow")
    if tf:
        # B4 run (2026-11-25), off by default: above the window's upper edge the outside has a valley where the neck's flank meets
        # the domed skin; smoothed over `sig` mm it is filled, so there B lay 0.1 to 0.5 mm ABOVE the outside (s3-xB4): the
        # cutter cut nothing above the upper edge and the hole's round-over met the skin at about 48 deg (the raised lip at the
        # upper edge, the rim's worst crease). Here B is held at most `gap` mm under the outside (smoothed only `sig` mm), by a
        # smooth minimum, upstream of xw = x0 (fading over `fade` mm); the windway roof's floor is applied again after it.
        tf = tf if isinstance(tf, dict) else {}
        Sx_t = _gauss(S, float(tf.get("sig", 0.6)), h)
        tgt = Sx_t - float(tf.get("gap", 0.05))
        k_t = float(tf.get("k", 0.15))
        Bm = 0.5 * (B + tgt - np.sqrt((B - tgt) ** 2 + k_t * k_t))
        Wt = _smooth5((float(tf.get("x0", 4.4)) - X) / float(tf.get("fade", 2.0)))
        B = B + Wt * np.minimum(Bm - B, 0.0)
        B = np.where(strip > 0, _smax(B, zr + roof - 10.0 * (1.0 - strip), k_s), B)
    if bw.get("smooth_after", 0.0):
        B = _gauss(B, float(bw["smooth_after"]), h)

    def Bf(x, y):
        return _interp(B, xs, ys, x, y)

    def Sf(x, y):
        return _interp(S, xs, ys, x, y)

    # the add-on's flare, point by point, carried on beyond its top ring
    Fp = np.concatenate([rings, np.stack([rings[-1] + m * (rings[-1] - rings[-2]) for m in (1.0, 2.0, 4.0, 8.0, 16.0, 32.0, 64.0)])], axis=0)
    Kp = len(Fp)
    fval = Fp[:, :, 2] - Bf(Fp[:, :, 0], Fp[:, :, 1])
    z_low = float(bw.get("edge_low", 1.2))
    k_lo = int(np.flatnonzero(rings[:, 0, 2] >= z_low)[0])
    if (fval[k_lo] >= 0).any():
        bad = int((fval[k_lo] >= 0).sum())
        raise meshutil.GeometryError(f"bowl: the bowl lies below {z_low:g} mm at {bad} points of the window's wall (too deep at the window)")
    above = fval >= 0
    above[:k_lo] = False
    if not above.any(axis=0).all():
        raise meshutil.GeometryError("bowl: the window's wall never meets the bowl at some points")
    kk = np.argmax(above, axis=0) - 1                                   # segment kk -> kk + 1 crosses
    idx = np.arange(n)
    A0, A1 = Fp[kk, idx], Fp[kk + 1, idx]
    lo, hi = np.zeros(n), np.ones(n)
    for _ in range(30):
        mid = 0.5 * (lo + hi)
        Pm = A0 + mid[:, None] * (A1 - A0)
        up = Pm[:, 2] - Bf(Pm[:, 0], Pm[:, 1]) >= 0
        lo, hi = np.where(up, lo, mid), np.where(up, mid, hi)
    tE = 0.5 * (lo + hi)
    E = A0 + tE[:, None] * (A1 - A0)
    # arc length along each flare line, the lip's start lip mm below the edge (never below the level kept exactly)
    seg = np.linalg.norm(np.diff(Fp, axis=0), axis=2)                  # (Kp - 1, n)
    cum = np.vstack([np.zeros(n), np.cumsum(seg, axis=0)])              # (Kp, n)
    sE = cum[kk, idx] + tE * seg[kk, idx]
    lip = max(float(bw.get("lip", 0.8)), 0.05)                  # the round-over's length down the window's wall
    lip_out = max(float(bw.get("lip_out", lip)), 0.05)          # and out over the bowl
    lip_floor = float(bw.get("lip_floor", 2.6))                 # it never starts lower on the wall than this

    def at_s(s):
        k = np.clip(np.array([np.searchsorted(cum[:, i], s[i]) - 1 for i in range(n)]), 0, Kp - 2)
        t = np.clip((s - cum[k, idx]) / np.maximum(seg[k, idx], 1e-12), 0.0, 1.0)
        P_ = Fp[k, idx] + t[:, None] * (Fp[k + 1, idx] - Fp[k, idx])
        T_ = Fp[k + 1, idx] - Fp[k, idx]
        return P_, T_ / np.maximum(np.linalg.norm(T_, axis=1), 1e-12)[:, None]

    s_floor = np.array([np.interp(lip_floor, Fp[:, i, 2], cum[:, i]) for i in range(n)])
    sF = np.maximum(sE - lip, np.minimum(s_floor, sE - 0.05))
    if bw.get("lip_z") is not None:
        # B4 run, off by default: the round-over starts `lip_z` mm below the hole's edge in HEIGHT (not `lip` mm of arc down the
        # wall). On s3-xB4 the arc put the start at 2.6 mm on the steep walls and at up to 3.9 mm where the flare above the
        # outer face is shallow, and it jumped between the two at the hole's upper corners (the notch)
        s_lz = np.array([np.interp(float(E[i, 2]) - float(bw["lip_z"]), Fp[:, i, 2], cum[:, i]) for i in range(n)])
        sF = np.maximum(s_lz, np.minimum(s_floor, sE - 0.05))
    if int(bw.get("fs_smooth", 0)) > 0:
        # B4 run, off by default: the round-over's start smoothed along the ring (in arc length down each wall line), never below
        # the floor and never closer than 0.05 mm to the edge
        for _ in range(int(bw["fs_smooth"])):
            sF = 0.25 * (np.roll(sF, 1) + 2.0 * sF + np.roll(sF, -1))
            sF = np.clip(sF, np.minimum(s_floor, sE - 0.05), sE - 0.05)
    Fs, T1 = at_s(sF)
    if bw.get("t1_fd"):
        # B4 run, off by default: the wall's direction at the round-over's start as a central difference over +-t1_fd mm of arc
        # (the flare is a polyline of 0.1 mm levels: one segment's direction jumps from point to point where the flare bends
        # above the outer face, and each round-over curve then leaves the wall at its own angle: streaks along the flow)
        dd_ = float(bw["t1_fd"])
        Pa_, _ = at_s(sF + dd_)
        Pb_, _ = at_s(np.maximum(sF - dd_, 0.0))
        T1 = Pa_ - Pb_
        T1 /= np.maximum(np.linalg.norm(T1, axis=1), 1e-12)[:, None]
    z_keep = min(float(Fs[:, 2].min()) - 0.08, wall)
    if z_keep < z_low - 0.3:
        raise meshutil.GeometryError(f"bowl: the round-over would start at {z_keep:.2f} mm, below the window's walls kept")
    zr_ = rings[:, 0, 2]
    Jk = int(np.flatnonzero(zr_ < z_keep).max())
    kz = (z_keep - zr_[Jk]) / (zr_[Jk + 1] - zr_[Jk])
    Rk = rings[Jk] + kz * (rings[Jk + 1] - rings[Jk])
    sK = cum[Jk, idx] + kz * seg[Jk, idx]
    m_f = int(bw.get("m_f", 6))
    flare = [at_s(sK + (sF - sK) * j / m_f)[0] for j in range(1, m_f + 1)]
    Exy = E[:, :2]
    if bw.get("rays", "stadium") == "normal":
        # outward normals of the hole's edge, in plan, smoothed along it (crossed each other where the edge has a dent: s3-mJ2)
        t2 = np.roll(Exy, -1, axis=0) - np.roll(Exy, 1, axis=0)
        u = np.column_stack([t2[:, 1], -t2[:, 0]])
        u /= np.maximum(np.linalg.norm(u, axis=1), 1e-12)[:, None]
        if (u * (Exy - Exy.mean(axis=0))).sum() < 0:
            u = -u
        for _ in range(int(bw.get("u_smooth", 6))):
            u = (np.roll(u, 1, axis=0) + 2.0 * u + np.roll(u, -1, axis=0)) / 4.0
            u /= np.maximum(np.linalg.norm(u, axis=1), 1e-12)[:, None]
    else:
        # away from the nearest point of a segment on the window's middle line (the normals of a stadium): these lines never
        # cross; sideways beside the segment, fanning out beyond its ends (the upper edge, the ramp's end)
        x1, x2 = (float(t) for t in bw.get("ray_x", (2.5, 12.0)))
        q = np.column_stack([np.clip(Exy[:, 0], x1, x2), np.zeros(n)])
        u = Exy - q
        u /= np.maximum(np.linalg.norm(u, axis=1), 1e-12)[:, None]
    if bw.get("contour"):
        reach = _reach_field(Exy, u, rho, xs, ys)
    else:
        reach = _oval_reach(Exy, u, dict(a=a_, xc=xc, b=b_, n=pn, shift=float(bw.get("shift", 0.0))), ts)
    # the round-over never takes more than 55 % of the way to the bowl's outline (at the upper edge the bowl is short), smoothly
    # (B4 run: `lip_cap`, the share, 0.55 by default; at the ramp's tip it bound s3-xB4's 9 mm flow to 3.9 mm)
    cap_ = float(bw.get("lip_cap", 0.55))
    if bw.get("lip_cap_tip") is not None:
        # B4 run, off by default: a larger share toward the ramp's tip only (full down the jet, `lip_cap` from 90 deg off it)
        a_tip = np.degrees(np.abs(np.arctan2(u[:, 1], u[:, 0])))
        cap_ = cap_ + (float(bw["lip_cap_tip"]) - cap_) * _smooth5((90.0 - a_tip) / 90.0)
    lip_out = np.minimum(lip_out, cap_ * reach)
    for _ in range(8):
        lip_out = np.minimum((np.roll(lip_out, 1) + 2.0 * lip_out + np.roll(lip_out, -1)) / 4.0, cap_ * reach)
    lip_out = np.maximum(lip_out, 0.05)
    if (reach < lip_out + 0.6).any():
        k_ = int(np.argmin(reach - lip_out))
        raise meshutil.GeometryError(f"bowl: the hole's edge comes within {float(reach.min()):.2f} mm of the bowl's outline "
                                     f"(points {int((reach < lip_out + 0.6).sum())}; worst at xw {Exy[k_, 0]:.2f}, y {Exy[k_, 1]:.2f}, "
                                     f"edge z {E[k_, 2]:.2f}); make the bowl larger or move it")

    def slope_u(P2, du=0.15):
        return (Bf(P2[:, 0] + du * u[:, 0], P2[:, 1] + du * u[:, 1]) - Bf(P2[:, 0] - du * u[:, 0], P2[:, 1] - du * u[:, 1])) / (2 * du)

    Be_xy = Exy + lip_out[:, None] * u
    Be = np.column_stack([Be_xy, Bf(Be_xy[:, 0], Be_xy[:, 1])])
    # B4 run: `t2_du` (default 0.15 mm), the step of the bowl's slope where the round-over meets it; within one cell of the
    # bilinear grid the slope is constant, so a step under the cell size jumps from point to point
    T2 = np.column_stack([u, slope_u(Be_xy, float(bw.get("t2_du", 0.15)))])
    T2 /= np.linalg.norm(T2, axis=1)[:, None]
    ch = np.linalg.norm(Be - Fs, axis=1)
    m_l = int(bw.get("m_l", 8 if max(lip, float(lip_out.max())) < 2.0 else 14))
    sl = np.arange(1, m_l + 1) / m_l
    if bw.get("lip_g2", True):
        # quintic with three control points in line at each end: no curvature where it leaves the wall and where it meets
        # the bowl, so neither end leaves a line in raking light (the cubic of the night had a jump of curvature at both)
        c_ = float(bw.get("lip_c", 0.22)) * ch[:, None]
        Pq = [Fs, Fs + c_ * T1, Fs + 2 * c_ * T1, Be - 2 * c_ * T2, Be - c_ * T2, Be]
        if bw.get("even"):
            # the points evenly along the curve (the quintic's parameter runs slowly at both ends, so even steps of it left
            # the middle, where it bends most, with the widest facets: rings in raking light, s3-mT2)
            fine = _bezier5(Pq, np.linspace(0.0, 1.0, 241))                    # (241, n, 3)
            sl_ = np.vstack([np.zeros((1, n)), np.cumsum(np.linalg.norm(np.diff(fine, axis=0), axis=2), axis=0)])
            tgt = sl[:, None] * sl_[-1][None, :]
            lipr = []
            for k in range(m_l):
                j = np.clip(np.array([np.searchsorted(sl_[:, i], tgt[k, i]) for i in range(n)]), 1, 240)
                w_ = ((tgt[k] - sl_[j - 1, idx]) / np.maximum(sl_[j, idx] - sl_[j - 1, idx], 1e-12))[:, None]
                lipr.append(fine[j - 1, idx] + w_ * (fine[j, idx] - fine[j - 1, idx]))
        else:
            lipr = list(_bezier5(Pq, sl))
    else:
        lipr = list(_bezier(Fs[None], (Fs + 0.42 * ch[:, None] * T1)[None], (Be - 0.42 * ch[:, None] * T2)[None], Be[None], sl))
    fsm = int(bw.get("flow_smooth", 0))
    if fsm > 0:
        # B4 run, off by default: the round-over's inner rings smoothed along the ring, in the sector within `flow_smooth_deg` of
        # the jet (the ramp's tip), strongest half-way along the curve and nothing at its ends (the wall's start Fs and the
        # bowl's Be stay where they are): the rule's V at the pointed tip ran on into the flow as lines (the ramp's wedge)
        ang_ = np.degrees(np.abs(np.arctan2(u[:, 1], u[:, 0])))
        wdir = _smooth5((float(bw.get("flow_smooth_deg", 60.0)) - ang_) / 20.0)
        for k in range(m_l - 1):
            wk = (np.sin(np.pi * sl[k]) ** 2) * wdir
            P_ = lipr[k].copy()
            for _ in range(fsm):
                P_ = P_ + wk[:, None] * (0.25 * (np.roll(P_, 1, axis=0) + 2.0 * P_ + np.roll(P_, -1, axis=0)) - P_)
            lipr[k] = P_
    # the bowl along the normal, then the rim
    m_b = int(bw.get("m_b", 22))
    w_r = float(bw.get("rim_round", 0.0))
    eps = float(cfg.get("eps", 0.3))
    r_end = np.maximum(reach - w_r, lip_out + 0.3) if w_r > 0 else reach
    sb = 0.5 - 0.5 * np.cos(np.pi * np.arange(1, m_b + 1) / m_b)
    bowl = []
    for s_ in sb:
        r = lip_out + s_ * (r_end - lip_out)
        xy = Exy + r[:, None] * u
        bowl.append(np.column_stack([xy, Bf(xy[:, 0], xy[:, 1])]))
    last = bowl[-1]
    rim = []
    if w_r > 0 and bw.get("rim_prof") == "quintic":
        # B4 run, off by default: the ray cutter's rolled shoulder on this cutter. The depth under the outside (smoothed only
        # `sig_rim` mm) falls from the bowl's to nothing along a quintic, with no jump of slope or curvature at either end; it
        # reaches 0 at `rim_out` mm beyond the outline (0: on it); beyond, the cutter rises c_out * d^2 over the outside for
        # 3 mm, so it never crosses the skin at an angle where the profile ends
        Sx_r = _gauss(S, float(bw.get("sig_rim", 0.4)), h)
        dlt = Sx_r - B

        def Df(xy_):
            return _interp(dlt, xs, ys, xy_[:, 0], xy_[:, 1])

        r0, r1 = r_end, reach + float(bw.get("rim_out", 0.0))
        r1 = np.maximum(r1, r0 + 0.5)
        Ln = r1 - r0
        du_ = 0.3
        xy0 = Exy + r0[:, None] * u
        d0 = Df(xy0)
        dp = (Df(xy0 + du_ * u) - Df(xy0 - du_ * u)) / (2 * du_)
        dpp = (Df(xy0 + du_ * u) - 2.0 * d0 + Df(xy0 - du_ * u)) / (du_ * du_)
        from round_dish import _quintic
        m_r = int(bw.get("m_r", 16))
        for s_ in np.arange(1, m_r + 1) / m_r:
            r = r0 + s_ * Ln
            xy = Exy + r[:, None] * u
            rim.append(np.column_stack([xy, _interp(Sx_r, xs, ys, xy[:, 0], xy[:, 1]) - _quintic(d0, dp * Ln, dpp * Ln * Ln, s_)]))
        c_out = float(bw.get("c_out", 0.03))
        for dd in (0.5, 1.0, 1.5, 2.0, 2.5, 3.0):
            xy = Exy + (r1 + dd)[:, None] * u
            rim.append(np.column_stack([xy, _interp(Sx_r, xs, ys, xy[:, 0], xy[:, 1]) + c_out * dd * dd]))
    elif w_r > 0:
        # cubic Hermite in height from the bowl (its slope) to just above the outside, w_r beyond the outline (its slope)
        r0, r1 = r_end, reach + 0.6 * w_r
        xy1 = Exy + r1[:, None] * u
        z0, z1 = last[:, 2], Sf(xy1[:, 0], xy1[:, 1]) + eps
        g0 = slope_u(last[:, :2])
        g1 = (Sf(xy1[:, 0] + 0.15 * u[:, 0], xy1[:, 1] + 0.15 * u[:, 1]) - Sf(xy1[:, 0] - 0.15 * u[:, 0], xy1[:, 1] - 0.15 * u[:, 1])) / 0.3
        Ln = r1 - r0
        for s_ in np.arange(1, 9) / 8.0:
            h00, h10, h01, h11 = 2 * s_ ** 3 - 3 * s_ ** 2 + 1, s_ ** 3 - 2 * s_ ** 2 + s_, -2 * s_ ** 3 + 3 * s_ ** 2, s_ ** 3 - s_ ** 2
            r = r0 + s_ * Ln
            xy = Exy + r[:, None] * u
            rim.append(np.column_stack([xy, h00 * z0 + h10 * Ln * g0 + h01 * z1 + h11 * Ln * g1]))
    else:
        g0 = slope_u(last[:, :2])
        for dd in (0.25, 0.5, 0.8):
            xy = Exy + (reach + dd)[:, None] * u
            rim.append(np.column_stack([xy, np.maximum(last[:, 2] + g0 * dd, Sf(xy[:, 0], xy[:, 1]) + eps * dd / 0.8)]))
    endr = rim[-1]
    z_cap = max(float(vs.info["z_top_mm"]), float(np.max([r_[:, 2].max() for r_ in bowl + rim])) + 0.6)
    flat = np.column_stack([endr[:, :2] + 0.3 * u, endr[:, 2]])
    cap = flat.copy()
    cap[:, 2] = z_cap
    allr = [rings[k] for k in range(Jk + 1)] + [Rk] + flare + lipr + bowl + rim + [flat, cap]
    V, F = meshutil.prism_from_rings(allr)
    V[:, 0] -= L
    V = meshutil.frame_points(V, o, fx, fy, fz)
    if meshutil.volume(V, F) < 0:
        F = F[:, ::-1]
    bad = meshutil.self_intersections(V, F)
    if bad:
        raise meshutil.GeometryError(f"bowl: the window and bowl cutter intersects itself ({bad} pairs)")
    # measures for the record
    inb = (rho < 1.0) & ~_inside(Exy, X, Y)
    xb = float(out[np.argmax(out[:, 1]), 0])
    side = np.abs(np.abs(E[:, 1]) - np.abs(E[:, 1]).max()) < 0.3
    backm = (E[:, 0] < 0.3) & (np.abs(E[:, 1]) < 3.0)
    tip = int(np.argmax(E[:, 0]))
    roof_left = B - zr
    LAST["cut"] = dict(cfg=_jsonable(cfg), mode="bowl", ring_points=int(n), z_kept_exactly_mm=float(z_keep), z_cap_mm=z_cap,
                       edge_z_mm=dict(least=float(E[:, 2].min()), most=float(E[:, 2].max()), sides=float(E[side, 2].mean()),
                                      back=float(E[backm, 2].mean()) if backm.any() else None, tip=float(E[tip, 2])),
                       wall_at_window_rule_mm=wall,
                       # where the round-over leaves the rule's walls: below this the window's cut is the rule's, above it the bowl's
                       roundover_start_z_mm=dict(least=float(Fs[:, 2].min()), most=float(Fs[:, 2].max()), tip=float(Fs[tip, 2])),
                       ramp_rule_kept_mm=float(Fs[tip, 0] - L),
                       ramp_kept_mm=float(E[tip, 0] - L), ramp_rule_mm=float((wall - float(v.labium_edge_thickness_mm)) / np.tan(np.radians(float(v.labium_ramp_angle_deg)))),
                       hole_extent_xw_mm=[float(E[:, 0].min()), float(E[:, 0].max())], hole_extent_y_mm=[float(E[:, 1].min()), float(E[:, 1].max())],
                       bowl_depth_most_mm=float(np.nanmax(np.where(inb, S - B, np.nan))),
                       plastic_under_bowl_least_mm=(float(np.nanmin(np.where(inb, B - C, np.nan))) if C is not None else None),
                       roof_plastic_least_mm=float(np.nanmin(np.where((strip > 0.99) & (rho < 1.0) & (X < -0.05), roof_left, np.nan)))
                       if ((strip > 0.99) & (rho < 1.0) & (X < -0.05)).any() else None,
                       rim_extent_xw_mm=[float(xc - a_), float(xc + a_)], rim_extent_y_mm=[float(yc - b_), float(yc + b_)],
                       widest_xw_mm=xb, cutter_triangles=int(len(F)), cutter_volume_mm3=float(meshutil.volume(V, F)))
    # B4 run (record only, no change to the cutter): the flow's length out over the bowl, the room to the outline, and where the
    # rim's roll starts and ends (mm from the hole's edge along the ray), at the tip, the upper edge and the widest points
    if w_r > 0 and bw.get("rim_prof") == "quintic":
        r_fin = np.maximum(reach + float(bw.get("rim_out", 0.0)), r_end + 0.5)
    elif w_r > 0:
        r_fin = reach + 0.6 * w_r
    else:
        r_fin = reach + 0.8
    i_back = int(np.argmin(np.where(E[:, 0] < 0.3, np.abs(E[:, 1]), np.inf)))
    i_tail, i_bulb = int(np.argmax(E[:, 1] * ts)), int(np.argmin(E[:, 1] * ts))
    pts = dict(tip=tip, back=i_back, tail=i_tail, bulb=i_bulb)
    LAST["cut"]["flow"] = {k: dict(xw=float(E[i, 0]), y=float(E[i, 1]), reach_mm=float(reach[i]), flow_out_mm=float(lip_out[i]),
                                   rim_from_mm=float(r_end[i]), rim_to_mm=float(r_fin[i])) for k, i in pts.items()}
    LAST["cut"]["flow"]["flow_out_least_mm"] = float(lip_out.min())
    LAST["cut"]["flow"]["flow_out_most_mm"] = float(lip_out.max())
    GRID_LAST.clear()
    GRID_LAST.update(xs=xs, ys=ys, S=S, B=B, C=C, E=E, rho=rho)
    # B4 run: the cutter's own curves, for diagnosis only (b4_preview.py saves them)
    GRID_LAST.update(Fs=Fs, Be=Be, u=u, lip_out=lip_out, reach=reach, lipr=np.stack(lipr), flare=np.stack(flare), Rk=Rk)
    return V, F


GRID_LAST: dict = {}


# ------------------------------------------------------------------ batch 4 (2026-11-25, midday): a hollow shaped to the teardrop (the owner's
# four photos of teardrop windows: the hollow follows the teardrop and runs on down the jet)

def _contour_poly(ct, outline, L):
    """The hollow's outline: the hull of a broad end (an ellipse centred on the window's widest chord, reaching `side` mm beyond
    the window sideways and `back` mm beyond its upper edge) and a tip circle of radius `tip_r` whose far point lies `down` mm
    beyond the lip: the kernel's own teardrop construction, scaled up and run on down the jet."""
    out = np.asarray(outline, float)[:, :2]
    xb = float(out[np.argmax(out[:, 1]), 0])
    a = float(out[:, 1].max())
    back, side, down, rt = (float(ct.get(k, dv)) for k, dv in (("back", 2.0), ("side", 5.0), ("down", 12.0), ("tip_r", 4.0)))
    a_c, b_c = a + side, xb + back
    ctip = L + down - rt
    ph = np.linspace(-np.pi, np.pi, 4001)[:-1]
    q = np.sqrt((b_c * np.cos(ph)) ** 2 + (a_c * np.sin(ph)) ** 2)
    he = xb * np.cos(ph) + q
    ht = ctip * np.cos(ph) + rt
    pe = np.column_stack([xb + b_c * b_c * np.cos(ph) / q, a_c * a_c * np.sin(ph) / q])
    pt = np.column_stack([ctip + rt * np.cos(ph), rt * np.sin(ph)])
    P = np.where((he >= ht)[:, None], pe, pt)
    # The hull's straight flanks (from the broad end to the tip circle) are a jump between two far-apart points here; filled in
    # along the straight line, every 0.1 mm. Without it the polar interpolation in _contour_field bowed the flank inward: a notch
    # in the rim beside the window (s3-qP1, s3-qP4, first builds).
    seg = np.roll(P, -1, axis=0) - P
    ln = np.linalg.norm(seg, axis=1)
    pts = []
    for i in range(len(P)):
        k = max(int(np.ceil(ln[i] / 0.1)), 1)
        t = np.arange(k)[:, None] / k
        pts.append(P[i] + t * seg[i])
    return np.vstack(pts), (xb, 0.0)


def _contour_field(X, Y, ct, outline, L):
    """rho (0 at the centre of the window's broad end, 1 on the hollow's outline, by the polar radius of the outline: smooth
    outside the window) and the exponent p of the depth profile, from p_up toward the neck and at the sides to p_down
    downstream, blended over a wide angle (a narrow switch would show as a seam)."""
    P, (cx, cy) = _contour_poly(ct, outline, L)
    ang = np.arctan2(P[:, 1] - cy, P[:, 0] - cx)
    rad = np.hypot(P[:, 0] - cx, P[:, 1] - cy)
    o_ = np.argsort(ang)
    th = np.arctan2(Y - cy, X - cx)
    rr = np.hypot(X - cx, Y - cy)
    rho = rr / np.interp(th, ang[o_], rad[o_], period=2.0 * np.pi)
    w = _smooth5((np.cos(th) - float(ct.get("w_from", -0.3))) / float(ct.get("w_span", 1.1)))
    p_grid = float(ct.get("p_up", 2.0)) + (float(ct.get("p_down", 1.3)) - float(ct.get("p_up", 2.0))) * w
    return rho, p_grid, P


def _reach_field(P0, u, rho_g, xs, ys, rmax=40.0):
    """Distance from each P0 along u to the level rho = 1 of a grid field (bisection on the bilinear field)."""
    lo, hi = np.zeros(len(P0)), np.full(len(P0), rmax)
    for _ in range(40):
        mid = 0.5 * (lo + hi)
        q = P0 + mid[:, None] * u
        ok = _interp(rho_g, xs, ys, q[:, 0], q[:, 1]) < 1.0
        lo, hi = np.where(ok, mid, lo), np.where(ok, hi, mid)
    return np.where(_interp(rho_g, xs, ys, P0[:, 0], P0[:, 1]) < 1.0, lo, 0.0)


# ------------------------------------------------------------------ batch 3 (2026-11-25, late morning): the window a straight prism of the
# teardrop, the smoothing a second solid (a bowl), joined into one cutter

def _heightfield_solid(xs, ys, Zb, z_top):
    """Closed mesh between the surface z = Zb over a rectangular grid and the level z_top above it."""
    nx, ny = len(xs), len(ys)
    X, Y = np.meshgrid(xs, ys)
    bot = np.column_stack([X.ravel(), Y.ravel(), Zb.ravel()])
    top = np.column_stack([X.ravel(), Y.ravel(), np.full(nx * ny, z_top)])
    V = np.vstack([bot, top])
    idx = np.arange(nx * ny).reshape(ny, nx)
    a, b, c, d = idx[:-1, :-1].ravel(), idx[:-1, 1:].ravel(), idx[1:, 1:].ravel(), idx[1:, :-1].ravel()
    Fb = np.concatenate([np.column_stack([a, c, b]), np.column_stack([a, d, c])])          # facing down (-z)
    off = nx * ny
    Ft = np.concatenate([np.column_stack([a, b, c]), np.column_stack([a, c, d])]) + off    # facing up
    ring = np.concatenate([idx[0, :], idx[1:, -1], idx[-1, -2::-1], idx[-2:0:-1, 0]])
    r2 = np.roll(ring, -1)
    Fs = np.concatenate([np.column_stack([ring, r2, r2 + off]), np.column_stack([ring, r2 + off, ring + off])])
    F = np.concatenate([Fb, Ft, Fs])
    if meshutil.volume(V, F) < 0:
        F = F[:, ::-1]
    return V, F


def _prism_bowl_cut(vs, v, cfg, pb, rings, frame, L, wall, ts, skin):
    """The window as a straight prism of the teardrop outline (the owner, 2026-11-25: "have the voicing cut as just an
    extruded shape of the teardrop and the smithing made with a second book like the dish"), and a second solid: a bowl
    under a smooth height field B. The two are joined (one Boolean union) and the add-on subtracts them once.

    B = the outside smoothed (sig), less D * ((1 - rho^p)+)^q inside a superellipse; near the lip it is pinned to the rule's
    own window surface (the ramp: the add-on's labium check fits the top surface from 0.5 to 4 mm beyond the lip, and reads
    the edge at 0.02 mm), fading back to the bowl over `pin_blend` mm; the hole's rim is rounded over `hole_round` mm (not at
    the lip); floors: `under` mm of plastic over the chamber and pocket (`under_near` within `near_r` mm of the window: a
    NAMED TEST when below 4), the ramp's zone exempt; `roof` mm over the windway (smooth, as roof_mode soft)."""
    o, fx, fy, fz = frame
    nr, n, _ = rings.shape
    h = float(pb.get("grid", 0.25))
    if pb.get("contour"):
        CP0, _c0 = _contour_poly(pb["contour"], np.asarray(vs.outline, float), L)
        a_, xc = 0.5 * float(CP0[:, 0].max() - CP0[:, 0].min()), 0.5 * float(CP0[:, 0].max() + CP0[:, 0].min())
        b_, yc, pn = float(CP0[:, 1].max()), 0.0, 2.0
    else:
        a_, b_ = float(pb["a"]), float(pb["b"])
        xc, yc, pn = float(pb["xc"]), ts * float(pb.get("shift", 0.0)), float(pb.get("n", 2.0))
    x0, x1 = xc - 1.08 * a_ - 0.5, xc + 1.08 * a_ + 0.5
    y0, y1 = yc - 1.08 * b_ - 0.5, yc + 1.08 * b_ + 0.5
    # grid lines on the lip (xw = L) and on the window's middle line (y = 0): the labium check reads the ramp there, and the
    # ramp's V-shaped bottom must not fall between two grid lines
    xs = np.round(L + h * np.arange(np.floor((x0 - L) / h), np.ceil((x1 - L) / h) + 1), 4)
    ys = np.round(h * np.arange(np.floor(y0 / h), np.ceil(y1 / h) + 1), 4)
    X, Y = np.meshgrid(xs, ys)
    outer = [skin] + ([_SKIN["block"]] if _SKIN.get("block") is not None else [])
    S = _fill(_cast_grid(outer, frame, L, xs, ys))
    inner = [m for m in (_SKIN.get("cav"), _SKIN.get("pocket")) if m is not None]
    C = _fill(_cast_grid(inner, frame, L, xs, ys))
    Ss = _gauss(S, float(pb.get("sig", 2.5)), h)
    D, p_, q_ = float(pb.get("D", 3.0)), float(pb.get("p", 2.0)), float(pb.get("q", 1.0))
    if pb.get("contour"):
        rho, p_, _cp = _contour_field(X, Y, pb["contour"], np.asarray(vs.outline, float), L)
    else:
        rho = (np.abs((X - xc) / a_) ** pn + np.abs((Y - yc) / b_) ** pn) ** (1.0 / pn)
    d = D * np.clip(1.0 - rho ** p_, 0.0, None) ** q_
    # over the windway: shallower, smoothly (keeps `roof` mm over its roof)
    info_ = vs.info
    zr = float(info_.get("windway_roof_at_exit_plane_z_mm", 1.67)) + np.maximum(-X, 0.0) * np.tan(np.radians(float(info_.get("windway_pitch_deg", 0.0))))
    hw0 = 0.5 * float(getattr(v, "windway_width_mm", v.window_width_mm)) + 1.5
    st0 = _smooth5((hw0 + 3.0 - np.abs(Y)) / 3.0) * _smooth5((2.5 - X) / 2.5)
    roof = float(pb.get("roof", 1.6))
    d_lim = np.maximum(Ss - (zr + roof + 0.15), 0.0) + 10.0 * (1.0 - st0)
    d_lim = _gauss(d_lim, 1.5, h)
    d = np.maximum(0.5 * (d + d_lim - np.sqrt((d - d_lim) ** 2 + 0.09)), 0.0)
    B = Ss - d
    # distance to the window outline (0 inside)
    out = rings[0, :, :2]
    dist = np.full(X.shape, np.inf)
    for px, py in out[::2]:
        dist = np.minimum(dist, np.hypot(X - px, Y - py))
    ins = _inside(out, X, Y)
    dist = np.where(ins, 0.0, dist)
    s_ = X - L
    # The rule's ramp, from the rule's own formula: on the labium half the cut rises at the ramp angle along the jet from the
    # outline at the edge's height, F(x, y) = e + (x - x_ol(|y|)) tan(ramp), x_ol the outline's downstream boundary at |y| (the
    # V of the pointed tip; v_tip False: level across, from the lip). On the middle line this is exactly the rule's ramp, which
    # the add-on's labium check reads (0.5 to 4 mm beyond the lip, the edge at 0.02 mm).
    e_ = float(v.labium_edge_thickness_mm)
    tan_r = np.tan(np.radians(float(v.labium_ramp_angle_deg)))
    xb_ = float(out[np.argmax(out[:, 1]), 0])
    lab = out[out[:, 0] >= xb_]
    order = np.argsort(np.abs(lab[:, 1]))
    x_ol = np.interp(np.abs(Y), np.abs(lab[order, 1]), lab[order, 0])
    if not pb.get("v_tip", True):
        x_ol = np.full(X.shape, L)
    Fr = e_ + np.maximum(X - x_ol, 0.0) * tan_r
    # One smooth correction instead of a pinned zone and a gutter (both left creases: s3-pA1): on the middle line, from the lip to
    # s_end beyond it, the bowl is the ramp; the correction spreads sideways as a bell (sig_y) and fades upstream over s_up and
    # downstream over s_dn.
    s_end = float(pb.get("s_end", pb.get("pin_s", 4.5)))
    s_up, s_dn, sg = float(pb.get("s_up", 3.0)), float(pb.get("s_dn", 5.0)), float(pb.get("sig_y", 3.5))
    w_pin = np.exp(-0.5 * (Y / sg) ** 2) * _smooth5((s_ + s_up) / s_up) * _smooth5((s_end + s_dn - s_) / s_dn)
    Frf = Fr
    # the hole's rim rounded (less where the ramp's correction holds), before the floors so that they still hold
    hr_ = float(pb.get("hole_round", 0.5))
    if hr_ > 0:
        t_ = np.clip(dist / hr_, 0.0, 1.0)
        B = B - hr_ * (1.0 - np.sqrt(np.clip(1.0 - (1.0 - t_) ** 2, 0.0, 1.0))) * (1.0 - w_pin) * (dist > 0)
    # floors (where the ramp's correction holds they give way: the rule's own labium is thinner than any floor)
    under, under_near, near_r = float(pb.get("under", 4.0)), float(pb.get("under_near", pb.get("under", 4.0))), float(pb.get("near_r", 6.0))
    Kn = _smooth5(1.0 - dist / near_r)
    u_eff = under - (under - under_near) * Kn
    Cd = C.copy()
    rr = max(int(round(0.6 / h)), 1)
    for dj in range(-rr, rr + 1):
        for di in range(-rr, rr + 1):
            Cd = np.maximum(Cd, np.roll(np.roll(C, dj, axis=0), di, axis=1))
    floor_ = _gauss(Cd, 0.4, h) + u_eff - 20.0 * w_pin
    B = _smax(B, floor_, float(pb.get("k", 0.4)))
    floor_r = np.where(st0 > 0.0, zr + roof - 10.0 * (1.0 - st0), -1e9)
    B = _smax(B, floor_r, 0.2)
    B = B + (Frf - B) * w_pin
    # Outside the labium's core (the middle line, the lip to s_end, 1 mm either side) the plastic over the chamber and pocket is
    # never thinner than BOTH the rule's own labium surface (with its V) and 1.4 mm: the level ramp (v_tip False) thinned the
    # labium's sides beyond the rule, 5 to 10 mm^2 under 1.32 mm (s3-pA9, s3-pB*; the add-on's wall check stays away from
    # the voicing, so it did not see it).
    F_rule = e_ + np.maximum(X - np.interp(np.abs(Y), np.abs(lab[order, 1]), lab[order, 0]), 0.0) * tan_r
    core = (np.abs(Y) < 1.0) & (s_ >= -0.1) & (s_ <= s_end)
    if pb.get("labium_floor", True):
        lf = np.minimum(F_rule, Cd + float(pb.get("labium_min", 1.4)))
        B = np.where(core | ins, B, _smax(B, lf, 0.1))
    # outside the outline the cutter stands just above the outside; inside it carries on (q = 1: it crosses the skin at the rim)
    eps = float(cfg.get("eps", 0.3))
    Bext = Ss + D * (rho ** p_ - 1.0)
    Zb = np.where(rho < 1.0, B, np.maximum(Bext, S + eps))
    # inside the window (and on its outline) the prism cuts anyway; there the surface takes its outside neighbours' heights, so
    # that no grid cell across the outline dips: cells that took a low value from inside pulled the lip down to 0.27 mm
    # (s3-pA1 to pA3, first build: voicing_dimensions)
    Zb = _fill(np.where(ins | (dist < 0.05), np.nan, Zb))
    # on the outline in the lip's zone the rule's edge stands at its own height (labium_edge_thickness): the grid point at the
    # pointed tip must not borrow a neighbour's higher ramp value either
    tipn = (dist < 0.13) & (w_pin > 0.5) & (s_ > -2.0)
    Zb = np.where(tipn, float(v.labium_edge_thickness_mm), Zb)
    LAST["lip_grid"] = dict(z_at_tip=float(Zb[np.argmin(np.abs(ys)), np.argmin(np.abs(xs - L))]),
                            z_quarter_beyond=float(Zb[np.argmin(np.abs(ys)), np.argmin(np.abs(xs - L - 0.25))]),
                            z_quarter_before=float(Zb[np.argmin(np.abs(ys)), np.argmin(np.abs(xs - L + 0.25))]), tip_points=int(tipn.sum()))
    z_cap = float(np.max(Zb)) + 0.8
    bowlV, bowlF = _heightfield_solid(xs, ys, Zb, z_cap)
    # the prism: the outline from below the inner plane to above the bowl's top
    ring_lo = rings[0].copy()
    ring_top = ring_lo.copy()
    ring_top[:, 2] = z_cap + 0.4
    pV, pF = meshutil.prism_from_rings([ring_lo, ring_top])
    for VV in (bowlV, pV):
        VV[:, 0] -= L
    bowlV = meshutil.frame_points(bowlV, o, fx, fy, fz)
    pV = meshutil.frame_points(pV, o, fx, fy, fz)
    if meshutil.volume(pV, pF) < 0:
        pF = pF[:, ::-1]
    V, F, solver = meshutil.boolean((pV, pF), (bowlV, bowlF), "UNION")
    # measures
    def at_rim(sel):
        return float(np.nanmean(np.where(sel, B, np.nan))) if sel.any() else None
    rimband = (dist > 0.05) & (dist < 0.3)
    widest = float(out[:, 1].max())
    pinline = (np.abs(Y) < 0.3) & (s_ >= 0.3) & (s_ <= 4.2) & np.isfinite(Fr)
    inb = (rho < 1.0) & ~ins & (w_pin < 0.01)
    zcav_rim = float(np.nanmean(np.where(rimband, C, np.nan)))
    LAST["cut"] = dict(cfg=_jsonable(cfg), mode="prism_bowl", solver=solver, ring_points=int(n), z_cap_mm=z_cap,
                       hole_rim_z_mm=dict(least=float(np.nanmin(np.where(rimband & (w_pin < 0.01), B, np.nan))),
                                          back=at_rim(rimband & (X < 0.4) & (np.abs(Y) < 3.0)),
                                          sides=at_rim(rimband & (np.abs(np.abs(Y) - widest) < 0.6)),
                                          lip=at_rim(rimband & (s_ > -1.0) & (np.abs(Y) < 1.0))),
                       chamber_z_under_rim_mm=zcav_rim, wall_at_window_rule_mm=wall,
                       rule_flare_starts_mm=dict(labium_half=float(v.labium_edge_thickness_mm), windway_half=float((LAST.get("fine_rings") or {}).get("z_shelf_mm", float("nan")))),
                       pin_error_mm=float(np.nanmax(np.abs(np.where(pinline, B - Fr, np.nan)))) if pinline.any() else None,
                       bowl_depth_most_mm=float(np.nanmax(np.where(inb, S - B, np.nan))),
                       plastic_under_bowl_least_mm=float(np.nanmin(np.where(inb, B - C, np.nan))),
                       # batch 3, after review: over the whole bowl except the labium's core
                       plastic_outside_core_least_mm=float(np.nanmin(np.where((rho < 1.0) & ~ins & ~core & (dist > 0.15), B - C, np.nan))),
                       thinner_than_rule_and_1p32_mm2=float(np.nansum((rho < 1.0) & ~ins & ~core & (dist > 0.15) & (B - C < 1.32) & (B < F_rule - 0.05)) * h * h),
                       plastic_under_bowl_far_least_mm=float(np.nanmin(np.where(inb & (dist > near_r), B - C, np.nan))) if (inb & (dist > near_r)).any() else None,
                       roof_plastic_least_mm=float(np.nanmin(np.where((st0 > 0.99) & (rho < 1.0) & (X < -0.05), B - zr, np.nan)))
                       if ((st0 > 0.99) & (rho < 1.0) & (X < -0.05)).any() else None,
                       rim_extent_xw_mm=[float(xc - a_), float(xc + a_)], rim_extent_y_mm=[float(yc - b_), float(yc + b_)],
                       cutter_triangles=int(len(F)), cutter_volume_mm3=float(meshutil.volume(V, F)))
    GRID_LAST.clear()
    GRID_LAST.update(xs=xs, ys=ys, S=S, B=np.where(rho < 1.0, B, np.nan), C=C, E=np.column_stack([out, np.zeros(len(out))]), rho=rho)
    return V, F


# ------------------------------------------------------------------ install

def install():
    plain_skin = uneven_wall.skin

    def skin(cav, wall, front_less, back_more, window=None, oval=None):
        preset = sys._getframe(1).f_locals.get("preset") or {}
        cfg = preset.get("night_skin")
        _SKIN.clear()
        _SKIN["cav"] = (np.asarray(cav.V, float), np.asarray(cav.F))
        if cfg is not None and window is not None:
            V, F, w = night_skin(cav, wall, front_less, back_more, window, cfg)
        else:
            V, F, w = plain_skin(cav, wall, front_less, back_more, window=window, oval=oval)
        _SKIN["mesh"] = (V, F)
        return V, F, w

    uneven_wall.skin = skin
    under = voicing_geo.build

    def build(v, port_frame, *args, **kw):
        preset = sys._getframe(1).f_locals.get("preset") or {}       # read again by the hook under this one (tandem_neck)
        vs = under(v, port_frame, *args, **kw)
        cfg = preset.get("night_cut")
        if cfg is not None and _SKIN.get("mesh") is not None:
            _SKIN["block"], _SKIN["pocket"] = vs.block, vs.pocket
            vs.window = extend_window(vs, v, cfg, _SKIN["mesh"])
        return vs

    voicing_geo.build = build

    # batch 2: a trial may move the thumb holes from outside (preset key night_thumbs = {"L_thumb": (ds, dw), ...}, mm in the
    # template's own deck coordinates: s along the hand axis, + toward the tail). An ergonomic change, marked in every record.
    from ocarina_addon import holes_layout
    plain_nominal = holes_layout._template_nominal

    def nominal(overlap_mm=0.0):
        res = plain_nominal(overlap_mm)
        try:
            preset = sys._getframe(1).f_locals.get("preset") or {}
        except Exception:                              # noqa: BLE001
            preset = {}
        mv = preset.get("night_thumbs") if isinstance(preset, dict) else None
        if mv:
            for name, (ds, dw) in mv.items():
                if name in res:
                    res[name] = (res[name][0] + float(ds), res[name][1] + float(dw))
            LAST["thumbs_moved"] = _jsonable(mv)
        return res

    holes_layout._template_nominal = nominal
