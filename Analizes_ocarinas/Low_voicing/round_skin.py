"""Round bowl run (2026-11-25): the bowl, a crest and a pad drawn into the wall-thickness field (families E, G, H).

night_dish.night_skin builds the thick thumb face as a thickness per vertex of the refined chamber mesh (outside = chamber vertex
+ w * normal). Here, after that field is made (and after its `smooth` pass), w is changed per vertex by where the vertex lands
in the voicing frame (xw from the windway exit, y across, z out; the frame comes from the window tuple of the skin hook):

    rdish = dict(a, b, xc, shift, n, D, prof, p, q, rim_w,            the bowl: the depth profile of round_dish's ray cutter, along
                 under, under_near, near_r, roof,                     rays from the window's centre, D mm under the 6 mm face;
                 ramp=True, s_end, s_up, s_dn, sig_y, y_core,         floors over the chamber and pocket (a NAMED TEST below 4);
                 labium_floor=True, labium_min=1.4, c_grid)           the rule's ramp: vertices in the lip's zone placed exactly
                                                                      on the rule's plane (level across), blended out around it
    crest = dict(h, w, off, neck_fade, xc, a, b, ...)                 plastic added in a ring (h mm high, w mm wide, its top `off`
                                                                      mm outside the rim outline a, b, xc), full on the side away
                                                                      from the neck, fading to nothing toward the neck
    pad = same keys as crest                                          (a crest under the rim, family H)

The chamber and pocket heights (for the floors) are read from a cutter grid of the same window (night_grids/cut_<c_grid>.npz):
the skin is made before the voicing, so the pocket is not built yet. Every value is a thickness change along the vertex normal,
divided by the normal's share along the frame's z (so a change of z in the frame), solved again three times as the landing point moves.
"""
from __future__ import annotations

import pathlib

import numpy as np

import night_dish
from night_dish import _smooth5, _s3, _smax
from round_dish import _quintic, _rim_table

HERE = pathlib.Path(__file__).resolve().parent
_CG: dict = {}


def _c_grid(name):
    if name not in _CG:
        d = np.load(HERE / "night_grids" / f"cut_{name}.npz")
        _CG[name] = (d["xs"], d["ys"], d["C"], d["outline"])
    return _CG[name]


def _bilin(Z, xs, ys, x, y):
    return night_dish._interp(Z, xs, ys, x, y)


def _prof(rc, r, Rr):
    rho = r / Rr
    p_, q_ = float(rc.get("p", 2.0)), float(rc.get("q", 1.0))
    if rc.get("prof", "pow") == "pow":
        return np.clip(1.0 - np.clip(rho, 0, None) ** p_, 0.0, None) ** q_
    w = np.minimum(float(rc.get("rim_w", 3.0)), 0.6 * Rr)
    rs = Rr - w
    ps = rs / Rr
    g0, d0 = 1.0 - ps ** p_, -p_ * ps ** (p_ - 1) / Rr * w
    c0 = -p_ * (p_ - 1) * ps ** (p_ - 2) / Rr ** 2 * w * w
    t = np.clip((r - rs) / np.maximum(w, 1e-6), 0.0, 1.0)
    return np.where(r < rs, 1.0 - np.clip(rho, 0, None) ** p_, np.where(r < Rr, _quintic(g0, d0, c0, t), 0.0))


def _ring(cr, x, y, c, ts):
    """A crest's height (0..h) at (x, y): a smooth bump across the ring `off` mm outside the outline (a, b, xc), full away from
    the neck (xw > xc), fading to nothing toward the neck (neck_fade: the share of the half toward the neck where it fades)."""
    th_tab, r_tab = _rim_table(c, dict(a=cr["a"], b=cr["b"], xc=cr["xc"], shift=cr.get("shift", 0.0), n=cr.get("n", 2.0)), ts)
    dx, dy = x - c[0], y - c[1]
    r = np.hypot(dx, dy)
    Rr = np.interp(np.arctan2(dy, dx), th_tab, r_tab, period=2 * np.pi)
    h, w, off = float(cr["h"]), float(cr["w"]), float(cr.get("off", 1.0))
    t = (r - (Rr + off)) / (0.5 * w)
    bump = np.where(np.abs(t) < 1.0, (1.0 - t * t) ** 3, 0.0)          # C2 at both feet
    # strongest away from the neck: by the direction from the window's centre (cos of the angle to the jet)
    cs = dx / np.maximum(r, 1e-9)
    nf = float(cr.get("neck_fade", 1.0))
    side = _smooth5((cs + nf) / (1.0 + nf)) if nf > 0 else np.ones_like(cs)
    # family K: nothing within hole_clear mm of a thumb hole's edge, full from hole_clear + hole_span (the holes' centres and radii
    # at the outside, in plan, from night_grids/thumb_holes.json), so that no crest reaches a hole and changes its chimney
    for hx, hy, hr in cr.get("holes", ()):
        de = np.hypot(x - hx, y - hy) - hr
        side = side * _smooth5((de - float(cr.get("hole_clear", 1.0))) / float(cr.get("hole_span", 3.0)))
    return h * bump * side


def rskin(plain_skin, cav, wall, front_less, back_more, window, cfg):
    base_cfg = {k: v for k, v in cfg.items() if k not in ("rdish", "crest", "pad")}
    keep = dict(night_dish.LAST)
    # night_skin returns the outside and w, not the chamber's vertices and normals: run its refinement again here (same code)
    V0, F0, w0 = plain_skin(cav, wall, front_less, back_more, window, base_cfg)
    cV = np.asarray(cav.V, float)
    cF = np.asarray(cav.F, np.int64)
    n = night_dish.meshutil.vertex_normals(cV, cF)
    for _ in range(int(base_cfg.get("splits", 0))):
        cV, cF, n = night_dish._edge_split(cV, cF, n, np.ones(len(cF), bool))
    c_w, fx, fz, half = window
    c_w, fx, fz = (np.asarray(a, float) for a in (c_w, fx, fz))
    for rad in base_cfg.get("refine", ()):
        near = np.linalg.norm(cV - c_w, axis=1) < float(rad)
        cV, cF, n = night_dish._edge_split(cV, cF, n, near[cF].any(axis=1))
    if len(cV) != len(w0) or not np.allclose(cV + w0[:, None] * n, V0, atol=1e-6):
        raise night_dish.meshutil.GeometryError("rskin: the refined chamber does not match night_skin's")
    fy = np.cross(fz, fx)
    ts = float(np.sign(fy[0]) or 1.0)
    fy = fy * ts                                         # toward the tail, as night_skin
    L = 2.0 * float(half)
    o = c_w + half * fx                                  # the lip, on the window's inner plane
    nzf = n @ fz
    w = w0.copy()
    c2 = np.array([0.5 * L, 0.0])

    def land(wv):
        P = cV + wv[:, None] * n - o
        return P @ fx + L, P @ fy, P @ fz

    rec = {}
    # only the thumb face near the window: the voicing frame's footprint also covers the deck side of the body (normals the other
    # way, landing 25 mm and more below the window); the first build of s3-xE1 thinned the deck there until the skin folded, and
    # s3-xG1's crest added plastic on the deck
    _x0, _y0, _z0 = land(w)
    zone = (np.linalg.norm(cV - c_w, axis=1) < 40.0) & (nzf > 0.35) & (_z0 > -2.0)
    for key in ("pad", "crest"):
        cr = cfg.get(key)
        if not cr:
            continue
        x, y, z = land(w)
        dz = _ring(cr, x, y, c2, ts) * zone
        w = w + dz / np.maximum(nzf, 0.3)
        rec[key] = dict(cr, added_most_mm=float(dz.max()))
    rd = cfg.get("rdish")
    if rd:
        xs, ys, C, ol = _c_grid(rd.get("c_grid", "s3-xC3"))
        th_tab, r_tab = _rim_table(c2, rd, ts)
        e, tan_r = 0.4, np.tan(np.radians(20.0))
        xb = float(ol[np.argmax(ol[:, 1]), 0])
        lab = ol[ol[:, 0] >= xb]
        order = np.argsort(np.abs(lab[:, 1]))
        lab_y, lab_x = np.abs(lab[order, 1]), lab[order, 0]
        D = float(rd.get("D", 2.5))
        w_start = w.copy()
        for it in range(4):
            x, y, z_now = land(w)
            # the outside without the bowl at this landing point (the field before: w_start)
            z0 = z_now - (w - w_start) * nzf
            dx, dy = x - c2[0], y - c2[1]
            r = np.hypot(dx, dy)
            Rr = np.interp(np.arctan2(dy, dx), th_tab, r_tab, period=2 * np.pi)
            f = _prof(rd, r, Rr)
            zt = z0 - D * f
            # the windway roof: shallower over it, smoothly
            zr = 1.67 + np.maximum(-x, 0.0) * 0.0
            hw0 = 0.5 * 9.048 + 1.5
            st0 = _smooth5((hw0 + 3.0 - np.abs(y)) / 3.0) * _smooth5((2.5 - x) / 2.5)
            roof = float(rd.get("roof", 1.6))
            zt = np.where(st0 > 0, _smax(zt, zr + roof - 10.0 * (1.0 - st0), 0.2), zt)
            # floors over the chamber and the pocket
            Cv = _bilin(C, xs, ys, x, y)
            dist = np.full(x.shape, np.inf)
            for px, py in ol[::3]:
                dist = np.minimum(dist, np.hypot(x - px, y - py))
            under, under_near, near_r = float(rd.get("under", 4.0)), float(rd.get("under_near", 4.0)), float(rd.get("near_r", 6.0))
            u_eff = under - (under - under_near) * _smooth5(1.0 - dist / near_r)
            s_ = x - L
            if rd.get("ramp", True):
                s_end, s_up, s_dn = float(rd.get("s_end", 4.5)), float(rd.get("s_up", 3.0)), float(rd.get("s_dn", 5.0))
                sg, ycr = float(rd.get("sig_y", 3.5)), float(rd.get("y_core", 1.2))
                wy = np.exp(-0.5 * (np.maximum(np.abs(y) - ycr, 0.0) / sg) ** 2)
                w_pin = wy * _smooth5((s_ + s_up) / s_up) * _smooth5((s_end + s_dn - s_) / s_dn)
            else:
                w_pin = np.zeros_like(x)
            zt = _smax(zt, Cv + u_eff - 20.0 * w_pin, 0.4)
            Fr = e + np.maximum(s_, 0.0) * tan_r
            zt = zt + (Fr - zt) * w_pin
            if rd.get("labium_floor", True):
                F_rule = e + np.maximum(x - np.interp(np.abs(y), lab_y, lab_x), 0.0) * tan_r
                core = (np.abs(y) < 1.0) & (s_ >= -0.1) & (s_ <= float(rd.get("s_end", 4.5)))
                lf = np.minimum(F_rule, Cv + float(rd.get("labium_min", 1.4)))
                zt = np.where(core, zt, _smax(zt, lf, 0.1))
            # never above the outside without the bowl (the bowl only takes plastic away); only near the window
            zt = np.minimum(zt, z0)
            act = zone & (r < Rr + 1.0)
            # exact on the plane where the pin is full: solve the landing on the plane (linear in w)
            full = act & (w_pin > 0.999) & (s_ >= 0.0)
            wn = w + np.where(act, (zt - z_now) / np.maximum(nzf, 0.3), 0.0)
            if full.any():
                P0 = cV[full] - o
                nn = n[full]
                wp = (e - P0 @ fz + tan_r * (P0 @ fx)) / (nn @ fz - tan_r * (nn @ fx))
                wn[full] = wp
            w = wn
        x, y, z_now = land(w)
        rec["rdish"] = dict(D=D, a=rd.get("a"), b=rd.get("b"), xc=rd.get("xc"), prof=rd.get("prof", "pow"),
                            vertices_moved=int((np.abs(w - w_start) > 1e-4).sum()), wall_least_mm=float(w.min()),
                            on_plane=int(full.sum()))
    LAST_SKIN = dict(keep.get("skin") or {}, **night_dish._jsonable(rec))
    night_dish.LAST["skin"] = dict(night_dish.LAST.get("skin") or {}, **LAST_SKIN)
    return cV + w[:, None] * n, cF.copy(), w
