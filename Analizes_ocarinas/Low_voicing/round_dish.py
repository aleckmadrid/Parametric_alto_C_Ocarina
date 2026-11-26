"""Round bowl run (2026-11-25): new cutter modes and a thickness-field bowl for the round window. Experiment code, outside the
add-on: it hooks into night_dish (which hooks into the add-on), and the modes of night_dish keep building as they do.

    night_cut = {"rays": {...}}          (_ray_cut) the window a straight prism of the rule's outline, the bowl one surface
                                         sampled along rays from the window's centre: no rectangular height-field solid, so the
                                         rim is a ring of the mesh (the prism mode's rim showed the 0.25 mm grid as saw teeth)
    night_skin = {..., "rdish": {...}}   (rskin) the bowl, a crest or a pad drawn into the wall-thickness field

The field of the ray cutter is the prism mode's (night_dish._prism_bowl_cut): the outside smoothed, less a depth inside the
rim; the floors over the chamber and the pocket (`under`, and `under_near` within `near_r` of the window: a NAMED TEST when
below 4); the windway roof; the rule's ramp held on the middle line from the lip to `s_end` (the add-on's labium check reads
0.5 to 4 mm beyond the lip); the labium floor beside the tip. What is new:
    - the depth profile along each ray, from the window's centre (rho 0) to the rim (rho 1): `prof` "pow" (1 - rho^p)^q, or
      "shoulder": that floor out to `rim_w` mm inside the rim, then a quintic that ends level with the outside with no jump of
      slope or curvature (the rolled rim of the photo);
    - the rim ends on the outside itself (smoothed only `sig_rim`, 0.4 mm), and beyond it the cutter rises as c_out * d^2 over
      the skin: no step, no crossing at an angle where the profile ends;
    - the hole's edge rounded `hole_round` mm as a quarter round on the floor (not in the lip's zone).
"""
from __future__ import annotations

import numpy as np

import night_dish
from night_dish import _smooth5, _gauss, _fill, _cast_grid, _smax, _inside
from ocarina_addon import meshutil

LAST = night_dish.LAST


def install():
    plain_extend = night_dish.extend_window
    plain_skin = night_dish.night_skin

    def extend_window(vs, v, cfg, skin):
        if cfg.get("rays"):
            return _ray_entry(vs, v, cfg, skin)
        return plain_extend(vs, v, cfg, skin)

    def night_skin(cav, wall, front_less, back_more, window, cfg):
        if cfg.get("rdish") or cfg.get("crest") or cfg.get("pad") or cfg.get("ramp_skin"):
            return rskin(plain_skin, cav, wall, front_less, back_more, window, cfg)
        return plain_skin(cav, wall, front_less, back_more, window, cfg)

    night_dish.extend_window = extend_window
    night_dish.night_skin = night_skin


# ------------------------------------------------------------------ helpers

def _bicubic(Z, xs, ys, x, y):
    """Catmull-Rom bicubic interpolation of a regular grid Z[j(y), i(x)] at points (x, y) (C1, no grid-line kinks)."""
    h = xs[1] - xs[0]
    x, y = np.asarray(x, float), np.asarray(y, float)
    gx = np.clip((x - xs[0]) / h, 1.0, len(xs) - 2.000001)
    gy = np.clip((y - ys[0]) / h, 1.0, len(ys) - 2.000001)
    i0, j0 = np.floor(gx).astype(int), np.floor(gy).astype(int)
    tx, ty = gx - i0, gy - j0

    def w(t):
        return np.stack([((-t + 2) * t - 1) * t / 2, ((3 * t - 5) * t * t + 2) / 2, ((-3 * t + 4) * t + 1) * t / 2, (t - 1) * t * t / 2])

    wx, wy = w(tx), w(ty)
    out = np.zeros(x.shape)
    for a in range(4):
        row = np.zeros(x.shape)
        for b in range(4):
            row += wx[b] * Z[np.clip(j0 - 1 + a, 0, len(ys) - 1), np.clip(i0 - 1 + b, 0, len(xs) - 1)]
        out += wy[a] * row
    return out


def _quintic(g0, d0, c0, t):
    """Quintic on t in [0, 1] with value g0, slope d0, curvature c0 at 0 and value, slope and curvature 0 at 1."""
    t2, t3, t4, t5 = t * t, t ** 3, t ** 4, t ** 5
    h0 = 1 - 10 * t3 + 15 * t4 - 6 * t5
    h1 = t - 6 * t3 + 8 * t4 - 3 * t5
    h2 = 0.5 * t2 - 1.5 * t3 + 1.5 * t4 - 0.5 * t5
    return g0 * h0 + d0 * h1 + c0 * h2


def _rim_table(c, rc, ts):
    """Distance from the window's centre c to the rim outline (superellipse a, b, xc, shift, n) along 4096 directions."""
    a, b = float(rc["a"]), float(rc["b"])
    xc, yc, pn = float(rc["xc"]), ts * float(rc.get("shift", 0.0)), float(rc.get("n", 2.0))
    th = np.linspace(-np.pi, np.pi, 4097)
    u = np.column_stack([np.cos(th), np.sin(th)])

    def f(p):
        return (np.abs((p[:, 0] - xc) / a) ** pn + np.abs((p[:, 1] - yc) / b) ** pn) ** (1.0 / pn)

    if f(np.array([c]))[0] >= 1.0:
        raise meshutil.GeometryError("rays: the window's centre lies outside the bowl's outline")
    lo, hi = np.zeros(len(th)), np.full(len(th), 3.0 * max(a, b))
    for _ in range(50):
        mid = 0.5 * (lo + hi)
        ok = f(c + mid[:, None] * u) < 1.0
        lo, hi = np.where(ok, mid, lo), np.where(ok, hi, mid)
    return th, 0.5 * (lo + hi)


# ------------------------------------------------------------------ the ray cutter

def _ray_entry(vs, v, cfg, skin):
    o, fx, fy, fz = (np.asarray(a, float) for a in vs.frame)
    R = np.stack([fx, fy, fz], axis=1)
    L, wall = float(v.window_length_mm), float(v.wall_at_window_mm)
    WV, WF = vs.window
    n = len(vs.outline)
    P = (np.asarray(WV, float) - o) @ R
    P[:, 0] += L
    nr = (len(P) - 2) // n
    rings = P[:nr * n].reshape(nr, n, 3)
    return _ray_cut(vs, v, cfg, cfg["rays"], rings, (o, fx, fy, fz), L, wall, float(np.sign(fy[0]) or 1.0), skin)


def _subdivide_outline(out, max_len):
    pts = []
    for i in range(len(out)):
        p, q = out[i], out[(i + 1) % len(out)]
        k = max(int(np.ceil(np.linalg.norm(q - p) / max_len)), 1)
        for j in range(k):
            pts.append(p + (q - p) * j / k)
    return np.array(pts)


class _Field:
    """The bowl's height B(x, y) in the voicing frame (xw from the windway exit, y across, z up), pointwise."""

    def __init__(self, vs, v, cfg, rc, frame, L, wall, ts, skin, c, outline):
        self.rc, self.L, self.wall, self.c = rc, L, wall, c
        h = float(rc.get("grid", 0.25))
        self.h = h
        th_tab, r_tab = _rim_table(c, rc, ts)
        self.th_tab, self.r_tab = th_tab, r_tab
        rmax = float(r_tab.max())
        ext = float(rc.get("ext", 3.0)) + 1.5
        x0, x1 = c[0] - rmax - ext, c[0] + rmax + ext
        y0, y1 = -rmax - ext, rmax + ext
        self.xs = np.round(L + h * np.arange(np.floor((x0 - L) / h), np.ceil((x1 - L) / h) + 1), 4)
        self.ys = np.round(h * np.arange(np.floor(y0 / h), np.ceil(y1 / h) + 1), 4)
        outer = [skin] + ([night_dish._SKIN["block"]] if night_dish._SKIN.get("block") is not None else [])
        S = _fill(_cast_grid(outer, frame, L, self.xs, self.ys))
        inner = [m for m in (night_dish._SKIN.get("cav"), night_dish._SKIN.get("pocket")) if m is not None]
        C = _fill(_cast_grid(inner, frame, L, self.xs, self.ys))
        self.S = S
        self.C = C
        self.Sb = _gauss(S, float(rc.get("sig", 2.5)), h)                  # the outside for the bowl's base shape
        self.Sr = _gauss(S, float(rc.get("sig_rim", 0.4)), h)              # the outside where the rim ends (nearly S itself)
        Cd = C.copy()
        rr = max(int(round(0.6 / h)), 1)
        for dj in range(-rr, rr + 1):
            for di in range(-rr, rr + 1):
                Cd = np.maximum(Cd, np.roll(np.roll(C, dj, axis=0), di, axis=1))
        self.Cd = _gauss(Cd, 0.4, h)
        self.outline = outline
        ang_ = np.arctan2(outline[:, 1] - c[1], outline[:, 0] - c[0])
        o_ = np.argsort(ang_)
        self.ol_th, self.ol_r = ang_[o_], np.hypot(outline[:, 0] - c[0], outline[:, 1] - c[1])[o_]
        self.e = float(v.labium_edge_thickness_mm)
        self.tan_r = np.tan(np.radians(float(v.labium_ramp_angle_deg)))
        xb = float(outline[np.argmax(outline[:, 1]), 0])
        lab = outline[outline[:, 0] >= xb]
        order = np.argsort(np.abs(lab[:, 1]))
        self.lab_y, self.lab_x = np.abs(lab[order, 1]), lab[order, 0]
        info = vs.info
        self.zr0 = float(info.get("windway_roof_at_exit_plane_z_mm", 1.67))
        self.pitch = np.tan(np.radians(float(info.get("windway_pitch_deg", 0.0))))
        self.hw0 = 0.5 * float(getattr(v, "windway_width_mm", v.window_width_mm)) + 1.5

    def rim_r(self, th):
        return np.interp(th, self.th_tab, self.r_tab, period=2 * np.pi)

    def rho(self, x, y):
        dx, dy = x - self.c[0], y - self.c[1]
        return np.hypot(dx, dy) / self.rim_r(np.arctan2(dy, dx))

    def depth_profile(self, x, y):
        """f in [0, 1] along the ray through (x, y), 0 at the rim and beyond."""
        rc = self.rc
        dx, dy = x - self.c[0], y - self.c[1]
        r = np.hypot(dx, dy)
        Rr = self.rim_r(np.arctan2(dy, dx))
        rho = r / Rr
        p_, q_ = float(rc.get("p", 2.0)), float(rc.get("q", 1.0))
        prof = rc.get("prof", "pow")
        if prof == "pow":
            return np.clip(1.0 - np.clip(rho, 0, None) ** p_, 0.0, None) ** q_
        if prof == "shoulder":
            w = np.minimum(float(rc.get("rim_w", 3.0)), 0.6 * Rr)
            rs = Rr - w
            f0 = 1.0 - np.clip(rho, 0, None) ** p_
            ps = rs / Rr
            g0 = 1.0 - ps ** p_
            d0 = -p_ * ps ** (p_ - 1) / Rr * w
            c0 = -p_ * (p_ - 1) * ps ** (p_ - 2) / Rr ** 2 * w * w
            t = np.clip((r - rs) / np.maximum(w, 1e-6), 0.0, 1.0)
            f1 = _quintic(g0, d0, c0, t)
            return np.where(r < rs, f0, np.where(r < Rr, f1, 0.0))
        raise meshutil.GeometryError(f"rays: unknown profile {prof}")

    def B(self, x, y, with_floors=True):
        rc, L = self.rc, self.L
        x, y = np.asarray(x, float), np.asarray(y, float)
        rho = self.rho(x, y)
        Sb = _bicubic(self.Sb, self.xs, self.ys, x, y)
        Sr = _bicubic(self.Sr, self.xs, self.ys, x, y)
        base = Sb + (Sr - Sb) * _smooth5((rho - float(rc.get("rim_blend0", 0.55))) / float(rc.get("rim_blend", 0.4)))
        D = float(rc.get("D", 3.0))
        tilt = float(rc.get("tilt", 0.0))
        if tilt:
            # deeper toward the lip's side, shallower toward the neck (cos of the direction from the window's centre)
            dx_, dy_ = x - self.c[0], y - self.c[1]
            D = D * (1.0 + tilt * dx_ / np.maximum(np.hypot(dx_, dy_), 1e-9))
        if rc.get("prof") == "smin":
            # family J: the bowl (a paraboloid run on past its rim, where it rises above the outside) and the outside joined by a
            # polynomial smooth minimum of blend height k_rim: the rolled rim from one number, as a signed-distance union would
            dx_, dy_ = x - self.c[0], y - self.c[1]
            rho_ = np.hypot(dx_, dy_) / self.rim_r(np.arctan2(dy_, dx_))
            a_ = base - D * (1.0 - rho_ ** float(rc.get("p", 2.0)))
            k_ = float(rc.get("k_rim", 1.0))
            hh = np.clip(0.5 + 0.5 * (Sr - a_) / k_, 0.0, 1.0)
            d = np.maximum(base - (Sr + (a_ - Sr) * hh - k_ * hh * (1.0 - hh)), 0.0)
        elif rc.get("prof") == "loft":
            # family J: no bowl field at all, one profile curve per ray: a quintic from the hole's rim (height hole_z, raised to
            # the windway roof near the upper edge; slope hole_slope; no curvature) to the outside at the rim (its height, its
            # slope along the ray, no curvature): the floor arrives at the hole nearly level, the rim rolls into the outside
            dx_, dy_ = x - self.c[0], y - self.c[1]
            r_ = np.hypot(dx_, dy_)
            th_ = np.arctan2(dy_, dx_)
            ux, uy = np.cos(th_), np.sin(th_)
            Rr_ = self.rim_r(th_)
            r0_ = np.interp(th_, self.ol_th, self.ol_r, period=2 * np.pi) + float(rc.get("hole_round", 0.4))
            span = np.maximum(Rr_ - r0_, 0.5)
            t_ = np.clip((r_ - r0_) / span, 0.0, 1.0)
            x0_, y0_ = self.c[0] + r0_ * ux, self.c[1] + r0_ * uy
            zr0_ = self.zr0 + np.maximum(-x0_, 0.0) * self.pitch
            st_ = _smooth5((self.hw0 + 3.0 - np.abs(y0_)) / 3.0) * _smooth5((2.5 - x0_) / 2.5)
            p0 = _smax(np.full(x.shape, float(rc.get("hole_z", 2.6))), zr0_ + float(rc.get("roof", 1.6)) + 0.15 - 10.0 * (1.0 - st_), 0.3)
            x1_, y1_ = self.c[0] + Rr_ * ux, self.c[1] + Rr_ * uy
            p1 = _bicubic(self.Sr, self.xs, self.ys, x1_, y1_)
            s1 = (_bicubic(self.Sr, self.xs, self.ys, x1_ + 0.25 * ux, y1_ + 0.25 * uy)
                  - _bicubic(self.Sr, self.xs, self.ys, x1_ - 0.25 * ux, y1_ - 0.25 * uy)) / 0.5
            m0, m1 = float(rc.get("hole_slope", 0.1)) * span, s1 * span
            t3, t4, t5 = t_ ** 3, t_ ** 4, t_ ** 5
            zl = (p0 * (1 - 10 * t3 + 15 * t4 - 6 * t5) + m0 * (t_ - 6 * t3 + 8 * t4 - 3 * t5)
                  + p1 * (10 * t3 - 15 * t4 + 6 * t5) + m1 * (-4 * t3 + 7 * t4 - 3 * t5))
            zl = np.where(r_ >= Rr_, Sr, zl)
            d = np.maximum(base - zl, 0.0)
        else:
            d = D * self.depth_profile(x, y)
        # over the windway: shallower, smoothly (keeps `roof` mm over its roof), as the prism mode
        zr = self.zr0 + np.maximum(-x, 0.0) * self.pitch
        st0 = _smooth5((self.hw0 + 3.0 - np.abs(y)) / 3.0) * _smooth5((2.5 - x) / 2.5)
        roof = float(rc.get("roof", 1.6))
        d_lim = np.maximum(Sb - (zr + roof + 0.15), 0.0) + 10.0 * (1.0 - st0)
        kk = float(rc.get("roof_k", 0.3))
        d = np.maximum(0.5 * (d + d_lim - np.sqrt((d - d_lim) ** 2 + kk * kk)), 0.0)
        B = base - d
        if not with_floors:
            return B
        # distance to the window outline (0 inside)
        out = self.outline
        dist = np.full(x.shape, np.inf)
        for px, py in out[::2]:
            dist = np.minimum(dist, np.hypot(x - px, y - py))
        ins = _inside(out, x, y)
        dist = np.where(ins, 0.0, dist)
        s_ = x - L
        x_ol_v = np.interp(np.abs(y), self.lab_y, self.lab_x)
        x_ol = x_ol_v if rc.get("v_tip", False) else np.full(x.shape, L)
        Fr = self.e + np.maximum(x - x_ol, 0.0) * self.tan_r
        s_end, s_up, s_dn = float(rc.get("s_end", 4.5)), float(rc.get("s_up", 3.0)), float(rc.get("s_dn", 5.0))
        sg, yc_ = float(rc.get("sig_y", 3.5)), float(rc.get("y_core", 1.0))
        wy = np.exp(-0.5 * (np.maximum(np.abs(y) - yc_, 0.0) / sg) ** 2)
        w_pin = wy * _smooth5((s_ + s_up) / s_up) * _smooth5((s_end + s_dn - s_) / s_dn)
        under, under_near, near_r = float(rc.get("under", 4.0)), float(rc.get("under_near", rc.get("under", 4.0))), float(rc.get("near_r", 6.0))
        Kn = _smooth5(1.0 - dist / near_r)
        u_eff = under - (under - under_near) * Kn
        Cd = _bicubic(self.Cd, self.xs, self.ys, x, y)
        B = _smax(B, Cd + u_eff - 20.0 * w_pin, float(rc.get("k", 0.4)))
        floor_r = np.where(st0 > 0.0, zr + roof - 10.0 * (1.0 - st0), -1e9)
        B = _smax(B, floor_r, 0.2)
        B = B + (Fr - B) * w_pin
        F_rule = self.e + np.maximum(x - x_ol_v, 0.0) * self.tan_r
        core = (np.abs(y) < 1.0) & (s_ >= -0.1) & (s_ <= s_end)
        if rc.get("labium_floor", True):
            lf = np.minimum(F_rule, Cd + float(rc.get("labium_min", 1.4)))
            Bf = _smax(B, lf, 0.1)
            # round 3: the floor comes in smoothly across the core (plane within c_in of the middle line, the floor in full from
            # c_out): the step at |y| = 1 showed as a thin groove below the hole, and its edge read 0.05 mm under the bare
            # body's labium (prism_thin, s3-xF1)
            c_in, c_out = float(rc.get("core_in", 1.0)), float(rc.get("core_out", 1.0))
            in_s = (s_ >= -0.1) & (s_ <= s_end)
            if c_out > c_in:
                wc = _smooth5((np.abs(y) - c_in) / (c_out - c_in))
                B = np.where(ins, B, np.where(in_s, B + (Bf - B) * wc, Bf))
            else:
                B = np.where(core | ins, B, Bf)
        if rc.get("skin_only"):
            # family E: the bowl is in the skin; the cutter only makes the straight hole (and its round), a hair above the skin
            B = _bicubic(self.Sr, self.xs, self.ys, x, y) + float(rc.get("lift", 0.03))
        self.last = dict(w_pin=w_pin, dist=dist, ins=ins, core=core, F_rule=F_rule, Fr=Fr, Cd=Cd, rho=rho)
        return B


def _ray_cut(vs, v, cfg, rc, rings, frame, L, wall, ts, skin):
    o, fx, fy, fz = frame
    out0 = rings[0, :, :2]
    outline = _subdivide_outline(out0, float(rc.get("seg", 0.15)))
    m = len(outline)
    # the window's centre: middle of the outline along xw, on the middle line
    c = np.array([0.5 * (outline[:, 0].min() + outline[:, 0].max()), 0.0])
    Fd = _Field(vs, v, cfg, rc, frame, L, wall, ts, skin, c, outline)
    du = outline - c
    r0 = np.linalg.norm(du, axis=1)
    u = du / r0[:, None]
    th = np.arctan2(u[:, 1], u[:, 0])
    Rr = Fd.rim_r(th)
    if (Rr - r0 < 1.2).any():
        k_ = int(np.argmin(Rr - r0))
        raise meshutil.GeometryError(f"rays: the rim comes within {float((Rr - r0).min()):.2f} mm of the window (at xw {outline[k_, 0]:.2f}, y {outline[k_, 1]:.2f})")
    # the hole's rim and its round (none in the lip's zone)
    Bh = Fd.B(outline[:, 0], outline[:, 1])
    w_pin_h = Fd.last["w_pin"]
    hr = float(rc.get("hole_round", 0.4))
    rb_min = float(rc.get("rb_min", 0.03))
    rb = np.maximum(hr * (1.0 - _smooth5(w_pin_h / 0.5)), rb_min)
    for _ in range(4):
        rb = np.maximum((np.roll(rb, 1) + 2 * rb + np.roll(rb, -1)) / 4.0, rb_min)
    z_lo = float(rings[0, 0, 2])
    allr = [np.column_stack([outline, np.full(m, z_lo)])]
    nb = int(rc.get("n_bevel", 6))
    for j in range(nb + 1):
        ph = 0.5 * np.pi * j / nb
        off = rb * (1.0 - np.cos(ph))
        xy = outline + off[:, None] * u
        zz = Fd.B(xy[:, 0], xy[:, 1]) - rb * (1.0 - np.sin(ph))
        allr.append(np.column_stack([xy, zz]))
    # the bowl along the rays, to the rim; finer near both ends
    r_start = r0 + rb
    if rc.get("prof") == "smin":
        # the smooth minimum still lies under the outside a little beyond the outline (by k / 4 at it): mesh the bowl out to
        # where the blend ends, rho = sqrt(1 + k / D) (s3-xJ1 ended at the outline and left a 0.25 mm step there)
        Rr = Rr * np.sqrt(1.0 + float(rc.get("k_rim", 1.0)) / max(float(rc.get("D", 3.0)), 0.1)) * 1.03
    nbw = int(rc.get("n_bowl", 60))
    sb = np.arange(1, nbw + 1) / nbw
    if rc.get("cos_steps", True):
        # finer near both ends, but never tiny: a pure cosine spacing at 110 rings put the first ring 0.003 mm from the hole's
        # round, and the body had 20 zero-length edges (s3-xF4, topology)
        sb = (1.0 - float(rc.get("cos_mix", 0.4))) * sb + float(rc.get("cos_mix", 0.4)) * (0.5 - 0.5 * np.cos(np.pi * sb))
    bowl_z = []
    for s_ in sb:
        rr_ = r_start + s_ * (Rr - r_start)
        xy = c + rr_[:, None] * u
        zz = Fd.B(xy[:, 0], xy[:, 1])
        allr.append(np.column_stack([xy, zz]))
        bowl_z.append(zz)
    # beyond the rim: the outside (barely smoothed) plus c_out * d^2, rising clear of the skin
    c_out, ext = float(rc.get("c_out", 0.03)), float(rc.get("ext", 3.0))
    no = int(rc.get("n_out", 10))
    for k in range(1, no + 1):
        dd = ext * k / no
        xy = c + (Rr + dd)[:, None] * u
        zz = np.maximum(Fd.B(xy[:, 0], xy[:, 1]), _bicubic(Fd.Sr, Fd.xs, Fd.ys, xy[:, 0], xy[:, 1]) + c_out * dd * dd)
        allr.append(np.column_stack([xy, zz]))
    last = allr[-1]
    z_cap = max(float(vs.info["z_top_mm"]), float(np.max([r_[:, 2].max() for r_ in allr])) + 0.8)
    flat = np.column_stack([last[:, :2] + 0.3 * u, last[:, 2]])
    cap = flat.copy()
    cap[:, 2] = z_cap
    allr += [flat, cap]
    V, F = meshutil.prism_from_rings(allr)
    V[:, 0] -= L
    V = meshutil.frame_points(V, o, fx, fy, fz)
    if meshutil.volume(V, F) < 0:
        F = F[:, ::-1]
    bad = meshutil.self_intersections(V, F)
    if bad:
        raise meshutil.GeometryError(f"rays: the cutter intersects itself ({bad} pairs)")
    # measures, on a grid (also for prism_thin.py)
    xs, ys = Fd.xs, Fd.ys
    X, Y = np.meshgrid(xs, ys)
    Bg = Fd.B(X, Y)
    lg = Fd.last
    rho_g = lg["rho"]
    inb = (rho_g < 1.0) & ~lg["ins"] & (lg["w_pin"] < 0.01)
    rimband = (lg["dist"] > 0.05) & (lg["dist"] < 0.3)
    widest = float(outline[:, 1].max())
    s_ = X - L

    def at_rim(sel):
        return float(np.nanmean(np.where(sel, Bg, np.nan))) if sel.any() else None

    pinline = (np.abs(Y) < 0.3) & (s_ >= 0.3) & (s_ <= 4.2)
    core = lg["core"]
    sel_all = (rho_g < 1.0) & ~lg["ins"] & ~core & (lg["dist"] > 0.15)
    near_r = float(rc.get("near_r", 6.0))
    LAST["cut"] = dict(cfg=night_dish._jsonable(cfg), mode="rays", ring_points=int(m), rings=len(allr), z_cap_mm=z_cap,
                       hole_rim_z_mm=dict(least=float(np.nanmin(np.where(rimband & (lg["w_pin"] < 0.01), Bg, np.nan))),
                                          back=at_rim(rimband & (X < 0.4) & (np.abs(Y) < 3.0)),
                                          sides=at_rim(rimband & (np.abs(np.abs(Y) - widest) < 0.6)),
                                          lip=at_rim(rimband & (s_ > -1.0) & (np.abs(Y) < 1.0))),
                       hole_round_mm=hr, wall_at_window_rule_mm=wall,
                       pin_error_mm=float(np.nanmax(np.abs(np.where(pinline, Bg - lg["Fr"], np.nan)))),
                       bowl_depth_most_mm=float(np.nanmax(np.where(inb, Fd.S - Bg, np.nan))),
                       depth_at_window_sides_mm=float(np.nanmean(np.where(rimband & (np.abs(np.abs(Y) - widest) < 0.6), Fd.S - Bg, np.nan))),
                       plastic_under_bowl_least_mm=float(np.nanmin(np.where(inb, Bg - Fd.C, np.nan))),
                       plastic_outside_core_least_mm=float(np.nanmin(np.where(sel_all, Bg - Fd.C, np.nan))),
                       thinner_than_rule_and_1p32_mm2=float(np.nansum(sel_all & (Bg - Fd.C < 1.32) & (Bg < lg["F_rule"] - 0.05)) * Fd.h ** 2),
                       plastic_under_bowl_far_least_mm=float(np.nanmin(np.where(inb & (lg["dist"] > near_r), Bg - Fd.C, np.nan))) if (inb & (lg["dist"] > near_r)).any() else None,
                       roof_plastic_least_mm=None,
                       rim_extent_xw_mm=[float((c[0] + Rr * u[:, 0]).min()), float((c[0] + Rr * u[:, 0]).max())],
                       rim_extent_y_mm=[float((Rr * u[:, 1]).min()), float((Rr * u[:, 1]).max())],
                       window_centre_xw_mm=float(c[0]),
                       cutter_triangles=int(len(F)), cutter_volume_mm3=float(meshutil.volume(V, F)))
    zr = Fd.zr0 + np.maximum(-X, 0.0) * Fd.pitch
    st0 = _smooth5((Fd.hw0 + 3.0 - np.abs(Y)) / 3.0) * _smooth5((2.5 - X) / 2.5)
    sel_r = (st0 > 0.99) & (rho_g < 1.0) & (X < -0.05)
    if sel_r.any():
        LAST["cut"]["roof_plastic_least_mm"] = float(np.nanmin(np.where(sel_r, Bg - zr, np.nan)))
    night_dish.GRID_LAST.clear()
    night_dish.GRID_LAST.update(xs=xs, ys=ys, S=Fd.S, B=np.where(rho_g < 1.0, Bg, np.nan), C=Fd.C,
                                E=np.column_stack([outline, np.zeros(m)]), rho=rho_g)
    return V, F


# ------------------------------------------------------------------ the thickness-field bowl (round_skin.py)

def rskin(plain_skin, cav, wall, front_less, back_more, window, cfg):
    import round_skin
    return round_skin.rskin(plain_skin, cav, wall, front_less, back_more, window, cfg)
