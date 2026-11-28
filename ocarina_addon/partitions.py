"""Partial partitions inside the chamber (US 7,799,980 B1 and the Spencer workshop photos; Analizes_ocarinas/
Patent_US7799980): one wall across the thumb-face half between the window and each thumb hole, nearer the thumb hole,
rising from the thumb face, with a rounded top and concave fillets wherever it meets the chamber, so that it joins it
smoothly. An option of the shell-edit build with the inside thumb pockets (thumb_partitions, body.py): the walls take the
pockets' air back, their height solved so that the capped air is V0 with the loft at the shell's scale.

Geometry, in body coordinates (x along the body, z toward the finger deck). A wall stands across the band
x_k +- (t/2 + r). The chamber is sliced at each x of a 3-D grid over the band, and d(y, z) is the signed distance to the
section's outline (positive in the air). The wall is the set
    |x - x_k| <= t/2 * round(z) + q(d)     and     z <= T + q(d)
    q(d) = r - sqrt(r^2 - (r - d)^2) on 0 <= d <= r (r outside the air, 0 deeper than r)
with T = F0 + beta (Z0 - F0) on the wall's centre plane (F0 the lowest floor, Z0 the highest roof there) and round(z) the
half-round top of the wall's thickness. q(d) is a quarter-round flank of radius r in both senses: the wall sweeps out
onto the chamber wall (along the thumb face and up the side walls), and its top edge rises into the side walls.

The clay walls are where two bowls meet (the owner's sketches of 2026-11-28 on the Spencer photo): a narrow round crest
and long concave flanks falling into the pockets. So the crest is thin and r is large, and two places are carved out of
the wall with a smooth blend instead of keeping the flanks short: the labium's keep-out (a sphere, the voicing's rule)
and a cylinder round each thumb hole's axis (its rim stays the patch wall). The thumb-side flank therefore runs down to
the thumb hole: the thumb pocket becomes a bowl from the hole up to the crest, as in the photo.

The surface is drawn from that set with marching tetrahedra on the grid, and the wall is cut from the chamber air.
"""
from __future__ import annotations

import numpy as np

from . import meshutil

THICKNESS_MM = 3.0          # the crest under its round top (the clay walls are 3-5 mm, Spencer report section 7.1)
THICKNESS_BASE_MM = 5.0     # the crest at the floor: it widens evenly from the top down (owner, 2026-11-28: thicker base)
FILLET_MM = 10.0            # the largest flank radius: the concave sweep where a wall meets the chamber
FLANK_PER_HEIGHT = 0.65     # the flank radius is this share of the wall's height (low ridges round, tall walls sweeping)
CARVE_MARGIN_MM = 0.5       # the keep-out and the thumb holes' rims are kept this much clear
BLEND_MM = 2.0              # the smooth blend where a bowl meets the wall
GRID_MM = 0.3               # the grid the wall's surface is drawn on
TOE_MM = 0.4                # the flanks end this far outside the chamber's surface: no surface shared with the air
VOLUME_TOL_MM3 = 0.5


def wall_centres(holes, labium_x: float, keepout_mm: float, t: float, r: float) -> dict:
    """x of each wall's crest: midway between its thumb hole's rim and the labium's keep-out, on the window side of the
    hole. Raises when the crest does not fit there (the flanks are carved where they reach the hole or the keep-out)."""
    out = {}
    for h in holes:
        if h.deck != "bottom":
            continue
        xh, s = float(h.centre[0]), float(np.sign(labium_x - h.centre[0]))
        rim, ko = xh + s * 0.5 * h.d_mm, labium_x - s * keepout_mm
        room = abs(ko - rim)
        if room < THICKNESS_BASE_MM + 2.0 * CARVE_MARGIN_MM:
            raise ValueError(f"no room for the partition beside {h.name}: {room:.1f} mm between its rim and the labium's "
                             f"keep-out, the crest needs {THICKNESS_BASE_MM + 2.0 * CARVE_MARGIN_MM:.1f} mm")
        out[h.name] = dict(x=0.5 * (rim + ko), room_mm=room, crest_clear_mm=0.5 * room - 0.5 * t)
    return out


def section_yz(V, F, x: float):
    """The outline of the mesh's section by the plane at x, as (n, 2, 2) segments in (y, z)."""
    d = V[:, 0] - x
    d = np.where(np.abs(d) < 1e-9, 1e-9, d)
    dF = d[F]
    pos = dF > 0
    cut = pos.any(axis=1) & ~pos.all(axis=1)
    T, D = F[cut], dF[cut]
    m = np.zeros((len(T), 3), bool)
    P = np.zeros((len(T), 3, 2))
    for e, (a, b) in enumerate(((0, 1), (1, 2), (2, 0))):
        m[:, e] = (D[:, a] > 0) != (D[:, b] > 0)
        t = D[:, a] / np.where(m[:, e], D[:, a] - D[:, b], 1.0)
        P[:, e] = (V[T[:, a]] + (V[T[:, b]] - V[T[:, a]]) * t[:, None])[:, 1:]
    pick = np.argsort(~m, axis=1, kind="stable")[:, :2]
    return np.take_along_axis(P, pick[:, :, None], axis=1)


def signed_distance(Y, Z, segs, chunk: int = 4096):
    """Signed distance from the points (Y, Z) to the closed outline segs (positive inside)."""
    p = np.column_stack([Y.ravel(), Z.ravel()])
    a, b = segs[:, 0], segs[:, 1]
    ab = b - a
    L2 = np.maximum((ab * ab).sum(axis=1), 1e-18)
    out = np.empty(len(p))
    for s in range(0, len(p), chunk):
        q = p[s:s + chunk, None, :]
        t = np.clip(((q - a) * ab).sum(axis=2) / L2, 0.0, 1.0)
        dist = np.sqrt(((q - (a + t[:, :, None] * ab)) ** 2).sum(axis=2)).min(axis=1)
        ya, za, yb, zb = a[:, 0], a[:, 1], b[:, 0], b[:, 1]          # crossings of a ray toward +y
        qz, qy = q[:, :, 1], q[:, :, 0]
        straddle = (za > qz) != (zb > qz)
        yc = ya + (qz - za) * (yb - ya) / np.where(zb != za, zb - za, 1.0)
        inside = (straddle & (yc > qy)).sum(axis=1) % 2 == 1
        out[s:s + chunk] = np.where(inside, dist, -dist)
    return out.reshape(Y.shape)


def _q(d, r):
    dd = np.clip(d, 0.0, r)
    return r - np.sqrt(np.maximum(r * r - (r - dd) ** 2, 0.0))


def _smax(a, b, k: float):
    """Smooth maximum (a polynomial blend of width k): the intersection of two sets with its edge rounded."""
    h = np.clip(0.5 + 0.5 * (b - a) / k, 0.0, 1.0)
    return a * (1.0 - h) + b * h + k * h * (1.0 - h)


def bowl_radius(height, H, rho0: float, e: float):
    """A bowl's radius at a height over its floor: rho0 at the floor (tangent to it), e at H (upright there), a quarter
    ellipse between, e above."""
    u = np.clip(height / max(H, 0.5), 0.0, 1.0)
    return rho0 + (e - rho0) * np.sqrt(1.0 - (1.0 - u) ** 2)


def field(xs, Y, Z, D, xk: float, T: float, t: float, r_max: float, F0: float, bowls=(), t_base: float = THICKNESS_BASE_MM):
    """The wall's field over the grid: negative inside the wall (see the module text). D: signed distances per slice.
    bowls: dicts (c, a, zf, rho0): a bowl round the axis through c along a (into the chamber) with its floor at height zf,
    rho0 wide there and rising to the crest's face; it is taken out of the wall with a smooth blend."""
    r = min(r_max, FLANK_PER_HEIGHT * max(T - F0, 0.0)) + 1e-6
    phi = np.empty((len(xs),) + Y.shape)
    for i, x in enumerate(xs):
        q = _q(D[i] + TOE_MM, r)
        top = T + q
        zr = top - 0.5 * t
        crest = 0.5 * t + 0.5 * (t_base - t) * np.clip((zr - Z) / max(T - 0.5 * t - F0, 1e-6), 0.0, 1.0)
        rnd = np.sqrt(np.clip(1.0 - ((Z - zr) / (0.5 * t)) ** 2, 0.0, 1.0))
        # the round top spans the crest and its flank, so the width closes to nothing at the top with no step (near the
        # side walls q > 0: a step of q there drew a comb of teeth where the top edge rises into the side wall)
        half = np.where(Z > top, 0.0, np.where(Z <= zr, crest + q, (0.5 * t + q) * rnd))
        f = abs(x - xk) - half
        P = np.stack([np.full(Y.shape, x), Y, Z], axis=-1)
        for b in bowls:
            rel = P - b["c"]
            s_ax = rel @ b["a"]                                         # along the axis, into the chamber
            rho = np.linalg.norm(rel - s_ax[..., None] * b["a"], axis=-1)
            face = abs(xk - (b["c"][0] + (T - b["c"][2]) * b["a"][0] / b["a"][2])) - 0.5 * t
            face_z = np.abs(xk - (b["c"][0] + (Z - b["c"][2]) * b["a"][0] / b["a"][2])) - crest    # the tapered crest
            H = (T - 0.5 * t) - b["zf"]
            g = np.minimum(bowl_radius(s_ax - b["s_floor"], H, b["rho0"], max(face, b["rho0"])), np.maximum(face_z, b["rho0"])) - rho
            f = _smax(f, g, BLEND_MM)
        phi[i] = f
    phi[:, [0, -1], :] = 1.0                                            # closed at the grid's sides (outside the air)
    phi[:, :, [0, -1]] = 1.0
    phi[[0, -1]] = 1.0
    return phi


CORNERS = np.array([(a & 1, (a >> 1) & 1, (a >> 2) & 1) for a in range(8)])
TETS = np.array([(0, 1, 3, 7), (0, 1, 5, 7), (0, 2, 3, 7), (0, 2, 6, 7), (0, 4, 5, 7), (0, 4, 6, 7)])   # Freudenthal: one diagonal


def marching_tets(phi, origin, h: float):
    """A closed, manifold mesh of the set phi < 0 (phi positive on the grid's border): marching tetrahedra on the
    Freudenthal split of every cube, the same in every cube, so neighbouring cubes agree and no case is ambiguous."""
    nx, ny, nz = phi.shape
    phi = np.where(np.abs(phi) < 1e-3 * h, 1e-3 * h, phi)               # no corner exactly on the surface
    inside = phi < 0
    cnt = np.zeros((nx - 1, ny - 1, nz - 1), np.int8)
    for i, j, k in CORNERS:
        cnt += inside[i:nx - 1 + i, j:ny - 1 + j, k:nz - 1 + k]
    cubes = np.argwhere((cnt > 0) & (cnt < 8))
    ijk = cubes[:, None, :] + CORNERS[None]
    ids = ((ijk[..., 0] * ny + ijk[..., 1]) * nz + ijk[..., 2])[:, TETS].reshape(-1, 4)
    f = phi.ravel()[ids]
    ins = f < 0
    n_in = ins.sum(axis=1)
    tris = []
    for case in (1, 3):                                                # one corner apart: a triangle
        sel = n_in == case
        order = np.argsort(ins[sel] if case == 3 else ~ins[sel], axis=1, kind="stable")
        v = np.take_along_axis(ids[sel], order, axis=1)
        tris.append(np.stack([np.stack([v[:, 0], v[:, k]], axis=1) for k in (1, 2, 3)], axis=1))
    sel = n_in == 2                                                    # two and two: a quad, as two triangles
    v = np.take_along_axis(ids[sel], np.argsort(~ins[sel], axis=1, kind="stable"), axis=1)
    e = [np.stack([v[:, a], v[:, b]], axis=1) for a, b in ((0, 2), (0, 3), (1, 3), (1, 2))]
    tris.append(np.stack([e[0], e[1], e[2]], axis=1))
    tris.append(np.stack([e[0], e[2], e[3]], axis=1))
    E = np.vstack(tris)                                                # (t, 3, 2): the grid edge under each corner
    key = np.sort(E, axis=2).reshape(-1, 2)
    uniq, inv = np.unique(key, axis=0, return_inverse=True)
    p, q = uniq[:, 0], uniq[:, 1]
    fp, fq = phi.ravel()[p], phi.ravel()[q]

    def grid(i):
        return np.column_stack([i // (ny * nz), (i // nz) % ny, i % nz]).astype(float)
    t = fp / (fp - fq)
    V = np.asarray(origin, float) + h * (grid(p) + t[:, None] * (grid(q) - grid(p)))
    Ft = inv.reshape(-1, 3)
    a, b, c = V[Ft[:, 0]], V[Ft[:, 1]], V[Ft[:, 2]]
    ends = E.reshape(-1, 2)                                            # outward: toward the corners outside the set
    outv = np.where(phi.ravel()[ends[:, 0]] > 0, ends[:, 0], ends[:, 1]).reshape(-1, 3)
    inv_ = np.where(phi.ravel()[ends[:, 0]] > 0, ends[:, 1], ends[:, 0]).reshape(-1, 3)
    out_dir = grid(outv.ravel()).reshape(-1, 3, 3).mean(axis=1) - grid(inv_.ravel()).reshape(-1, 3, 3).mean(axis=1)
    flip = (np.cross(b - a, c - a) * out_dir).sum(axis=1) < 0
    Ft[flip] = Ft[flip][:, ::-1]
    return V, Ft


_GRIDS: dict = {}                # the chamber's slices per air mesh and wall (the air is the same in every sizing round)


def cut_to_target(air, holes, labium, labium_normal, keepout_mm: float, target_mm3: float, t: float = THICKNESS_MM,
                  r: float = FILLET_MM, t_base: float = THICKNESS_BASE_MM):
    """The chamber air with the two walls cut from it, their height (one beta for both) solved so that the air holds
    target_mm3. labium: the labium point (the keep-out's centre); labium_normal: into the chamber there. Returns the
    air (V, F) and a record."""
    aV, aF = air
    labium, n_in = np.asarray(labium, float), np.asarray(labium_normal, float) / np.linalg.norm(labium_normal)
    walls = wall_centres(holes, float(labium[0]), keepout_mm, t, r)
    tree = meshutil.bvh(aV, aF)
    sig = (aV.shape, round(float(aV.sum()), 6), round(float((aV * aV).sum()), 3))
    grids, bowls = {}, {}
    window = dict(c=labium, a=n_in, s_floor=0.0, zf=float(labium[2]), rho0=keepout_mm + CARVE_MARGIN_MM)
    for h in holes:
        if h.name not in walls:
            continue
        xk, half = walls[h.name]["x"], 0.5 * t + r + 2.0 * GRID_MM
        key = sig + (h.name, round(xk, 6), round(half, 6))
        if key not in _GRIDS:
            near = aV[np.abs(aV[:, 0] - xk) < half + 3.0]
            lo = np.array([xk - half, near[:, 1].min() - 1.5, near[:, 2].min() - 1.5])
            n = np.ceil((np.array([xk + half, near[:, 1].max() + 1.5, near[:, 2].max() + 1.5]) - lo) / GRID_MM).astype(int) + 1
            xs, ys, zs = (lo[a] + GRID_MM * np.arange(n[a]) for a in range(3))
            Y, Z = np.meshgrid(ys, zs, indexing="ij")
            D = np.stack([signed_distance(Y, Z, section_yz(aV, aF, x)) for x in xs])
            c = D[int(np.argmin(np.abs(xs - xk)))] > 0
            _GRIDS.clear() if len(_GRIDS) > 8 else None
            _GRIDS[key] = (lo, xs, Y, Z, D, float(Z[c].min()), float(Z[c].max()))
        grids[h.name] = _GRIDS[key]
        ax = np.asarray(h.axis, float) / np.linalg.norm(h.axis)              # outward
        c = np.asarray(h.centre, float)
        hit = meshutil.ray_hits(tree, c + 20.0 * ax, -ax, 60.0, limit=1)     # the floor of the thumb pocket on the axis
        s_floor = -(20.0 - hit[0][0]) if hit else 0.0
        bowls[h.name] = [dict(c=c, a=-ax, s_floor=s_floor, zf=float((c - s_floor * ax)[2]),    # the floor point c + s_floor (-ax)
                              rho0=0.5 * h.d_mm + CARVE_MARGIN_MM), window]
    vol_air = meshutil.volume(aV, aF)
    if vol_air <= target_mm3:
        raise ValueError("the chamber holds no more than its target: there is no air for the partitions to take back")

    def build(beta):
        Vs, Fs, m = [], [], 0
        for name, (lo, xs, Y, Z, D, F0, Z0) in grids.items():
            V, Fw = marching_tets(field(xs, Y, Z, D, walls[name]["x"], F0 + beta * (Z0 - F0), t, r, F0, bowls[name], t_base), lo, GRID_MM)
            Vs.append(V)
            Fs.append(Fw + m)
            m += len(V)
        cV, cF, _ = meshutil.boolean((aV, aF), (np.vstack(Vs), np.vstack(Fs)), "DIFFERENCE")
        return (cV, cF), meshutil.volume(cV, cF)

    b0, b1 = 0.3, 0.5
    (c0, v0), (c1, v1) = build(b0), build(b1)
    for _ in range(12):
        if abs(v1 - target_mm3) < VOLUME_TOL_MM3:
            break
        b0, b1, v0 = b1, float(np.clip(b1 + (target_mm3 - v1) * (b1 - b0) / (v1 - v0), 0.02, 0.95)), v1
        c1, v1 = build(b1)
    else:
        raise meshutil.GeometryError(f"the partitions' height did not settle (beta {b1:.3f}, {v1 - target_mm3:+.2f} mm3)")
    crossings = meshutil.self_intersections(*c1)
    if crossings:                    # a sliver where a flank or a bowl meets the chamber at a grazing angle
        cl = meshutil.cleanup(*c1, no_self_intersection=True)
        after = meshutil.self_intersections(*cl)
        if after < crossings and meshutil.manifold_report(*cl)["manifold"]:
            c1, v1, crossings = cl, meshutil.volume(*cl), after
    rec = dict(beta=float(b1), thickness_mm=t, base_mm=t_base, fillet_mm=r, removed_cm3=(vol_air - v1) / 1000.0, crossings=int(crossings), walls={})
    for name, (lo, xs, Y, Z, D, F0, Z0) in grids.items():
        T = F0 + b1 * (Z0 - F0)
        phi = field(xs, Y, Z, D, walls[name]["x"], T, t, r, F0, bowls[name], t_base)
        ic = int(np.argmin(np.abs(xs - walls[name]["x"])))
        c = D[ic] > 0
        solid = (phi < 0) & (D > 0)                                     # the wall where the air was
        X3 = np.broadcast_to(xs[:, None, None], phi.shape)
        pts = np.column_stack([X3[solid], np.broadcast_to(Y, phi.shape)[solid], np.broadcast_to(Z, phi.shape)[solid]])
        rec["walls"][name] = dict(x_mm=walls[name]["x"], top_z_mm=float(T), floor_z_mm=F0, roof_z_mm=Z0,
                                  flank_mm=float(min(r, FLANK_PER_HEIGHT * (T - F0))),
                                  blocked_share=float((c & (phi[ic] < 0)).sum() / c.sum()),
                                  crest_clear_mm=walls[name]["crest_clear_mm"],
                                  to_labium_mm=float(np.linalg.norm(pts - labium, axis=1).min()) if len(pts) else None)
    if any(w["to_labium_mm"] is not None and w["to_labium_mm"] < keepout_mm for w in rec["walls"].values()):
        raise ValueError("a partition comes within the labium's keep-out")
    return c1, rec
