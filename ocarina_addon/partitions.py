"""Partial partitions inside the chamber (US 7,799,980 B1 and the Spencer workshop photos; Analizes_ocarinas/
Patent_US7799980): one wall across the thumb-face half between the window and each thumb hole, nearer the thumb hole,
rising from the thumb face, with a rounded top and concave fillets wherever it meets the chamber, so that it joins it
smoothly. An option of the shell-edit build with the inside thumb pockets (thumb_partitions, body.py): the walls take the
pockets' air back, their height solved so that the capped air is V0 with the loft at the shell's scale.

Geometry, in body coordinates (x along the body, z toward the finger deck). A wall stands across the band
x_k +- (t/2 + r). The chamber is sliced at each x of a 3-D grid over the band, and d(y, z) is the signed distance to the
section's outline (positive in the air). The wall's own section, in (|x - x_k|, z), is a tapered slab with a half-round
top at T = F0 + beta (Z0 - F0) (F0 the lowest floor, Z0 the highest roof on the wall's centre plane); a(x, z) is the
distance to it. The wall with its flanks is the set
    r - sqrt((r - a)^2 + (r - d)^2) < 0     where a < r and d < r     (a < 0 elsewhere)
a quarter-round of radius r between the wall and the chamber, in both senses: the wall sweeps out onto the chamber wall
(along the thumb face and up the side walls), and its top edge rises into the side walls.

2026-12-06: the field is now a distance in mm in every direction. The first field measured along x only
(|x - x_k| minus a half-width), so a surface that did not face along the body was placed on the grid's steps: a comb of
0.3 mm teeth where the wall's top rises into the side walls, and a special grid alignment for the stock wall.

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
TOE_MM = 0.1                # the flanks end this far outside the chamber's surface: no surface shared with the air.
#                             They land on the chamber at acos(1 - TOE_MM / r): about 10 deg at r = 6 mm (0.4 mm, until
#                             2026-12-06, gave 21 deg and a visible outline round each wall)
VOLUME_TOL_MM3 = 0.5
RAMP_ROOM_MM = 20.0         # the tallest wall that may have a ramped underside (thumb_partition_underside_deg): its grid
#                             reaches this far over tan(angle) toward the bulb
#                             shortcut: a fixed 20 mm, size the grid from the chamber's depth if a body needs a taller wall

# The lengthwise sheet (cut_sheet), after the ECAN3 Eclipse (docs/14, "Wall dimensions"; measured 2026-12-06)
SHEET_MM = 1.6              # the Eclipse sheet is 1.60-1.62 mm
SHEET_START_MM = -12.0      # along the body from the labium (+ toward the tail): where the sheet has its full width
SHEET_END_MM = 48.0         # ... and its tail end
SHEET_EDGE_MM = 10.0        # its free edge, across the body from the labium, away from the neck
SHEET_LEAD_DEG = 45.0       # the end toward the bulb leaves the wall at this angle to the body's axis: printed bulb down,
#                             every layer of the sheet is carried by the one below (90: a square end, an overhang)
SHEET_FINGER_SHARE = 0.27   # the air over the sheet on the finger side, as a share of the air on both sides (Eclipse 0.27)
SHEET_CORNER_MM = 4.0       # the rounding of the sheet's corners in plan
SHEET_FILLET_MM = 2.0       # the quarter-round where the sheet meets the chamber wall
SHEET_BORE_CLEAR_MM = 2.0   # a thumb bore that the sheet's edge would cross gets a bay this much wider than the bore
#                             (2026-12-06: the first sheet's edge crossed R_thumb's bore; in the ECAN3 models no bore is half
#                             behind a sheet, and the Ocarina of Time's sheet has an opening round R_thumb's tube)
SHEET_PART_COVER = (0.05, 0.95)   # a thumb bore covered by a share between these is a fault
SHEET_COLUMN_MM = 1.5       # the chamber's depth is read in columns this far apart
DIP_RIM_MM = 3.0            # a dip (cut_sheet's dips, 2026-12-08): flat this far past the hole's edge,
DIP_FACE_MM = (6.0, 10.0)   # its height taken from the chamber wall this far past the hole's edge (clear of its pocket),
DIP_SLOPE = 0.6             # then rising back to the sheet at this slope (31 degrees)
SHEET_SMOOTH_PASSES = 16    # a following sheet's height is averaged over its neighbours this many times (about 5 mm; 4 passes left 1.5 mm steps over the thumb pockets, 2026-12-07)


def wall_centres(holes, labium_x: float, keepout_mm: float, t: float, t_base: float,
                 position: float = 0.5) -> dict:
    """Place each crest between the thumb rim and labium keep-out while keeping room for its widest part.

    The default position is halfway between them. The flanks are carved as they approach the hole and keep-out.
    """
    if not 0.0 <= position <= 1.0:
        raise ValueError("partition position must be between the thumb rim (0) and the labium keep-out (1)")
    out = {}
    for h in holes:
        if h.deck != "bottom":
            continue
        xh, s = float(h.centre[0]), float(np.sign(labium_x - h.centre[0]))
        rim, ko = xh + s * 0.5 * h.d_mm, labium_x - s * keepout_mm
        room = s * (ko - rim)
        half_width = 0.5 * max(t, t_base)
        needed = half_width + CARVE_MARGIN_MM
        if room < 2.0 * needed:
            raise ValueError(f"no room for the partition beside {h.name}: {room:.1f} mm between its rim and the labium's "
                             f"keep-out, the wall needs {2.0 * needed:.1f} mm")
        offset = float(np.clip(position * room, needed, room - needed))
        centre = 0.5 * (rim + ko) if position == 0.5 else rim + s * offset
        out[h.name] = dict(x=centre, room_mm=room,
                           crest_clear_mm=min(offset, room - offset) - 0.5 * t)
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


def _smax(a, b, k: float):
    """Smooth maximum (a polynomial blend of width k): the intersection of two sets with its edge rounded."""
    h = np.clip(0.5 + 0.5 * (b - a) / k, 0.0, 1.0)
    return a * (1.0 - h) + b * h + k * h * (1.0 - h)


def _round_union(a, b, r: float):
    """Two solids given by their distances (negative inside), joined by a quarter-round of radius r where they meet."""
    return np.maximum(r, np.minimum(a, b)) - np.hypot(np.maximum(r - a, 0.0), np.maximum(r - b, 0.0))


def _bilinear(gx, gy, G):
    """A function (x, y) -> G on the regular grid gx, gy: linear between its points, held beyond its edges."""
    def at(x, y):
        fa = np.clip((np.asarray(x, float) - gx[0]) / (gx[1] - gx[0]), 0.0, len(gx) - 1.001)
        fb = np.clip((np.asarray(y, float) - gy[0]) / (gy[1] - gy[0]), 0.0, len(gy) - 1.001)
        a, b = np.floor(fa).astype(int), np.floor(fb).astype(int)
        u, v = fa - a, fb - b
        return G[a, b] * (1 - u) * (1 - v) + G[a + 1, b] * u * (1 - v) + G[a, b + 1] * (1 - u) * v + G[a + 1, b + 1] * u * v
    return at


def bowl_radius(height, H, rho0: float, e: float):
    """A bowl's radius at a height over its floor: rho0 at the floor (tangent to it), e at H (upright there), a quarter
    ellipse between, e above."""
    u = np.clip(height / max(H, 0.5), 0.0, 1.0)
    return rho0 + (e - rho0) * np.sqrt(1.0 - (1.0 - u) ** 2)


def field(xs, Y, Z, D, xk: float, T: float, t: float, r_max: float, F0: float, bowls=(),
          t_base: float = THICKNESS_BASE_MM, flank_per_height: float = FLANK_PER_HEIGHT, underside_deg: float | None = None):
    """The wall's field over the grid: negative inside the wall, and a distance in mm (see the module text). D: signed
    distances per slice. bowls: dicts (c, a, zf, rho0): a bowl round the axis through c along a (into the chamber) with
    its floor at height zf, rho0 wide there and rising to the crest's face; it is taken out of the wall with a smooth
    blend. underside_deg: the face toward the bulb (-x, the bed when the body is printed standing on its bulb) leaves
    the crest at this angle from the body's axis instead of the taper: 45 prints without support."""
    r = min(r_max, flank_per_height * max(T - F0, 0.0)) + 1e-6
    r_base, r_top = 0.5 * t_base, 0.5 * t
    h = max(T - r_top - F0, 1e-6)                                      # floor to the centre of the round top
    sb = float(np.clip((r_base - r_top) / h, -0.95, 0.95))             # the taper of the faces
    cb = float(np.sqrt(1.0 - sb * sb))
    zc = Z - F0
    crest = r_top + (r_base - r_top) * np.clip((h - zc) / h, 0.0, 1.0)  # the half thickness at each height
    faces = {False: (sb, cb, r_base, crest)}
    if underside_deg is not None:                                      # the bed side: a ramp tangent to the round top
        su, cu = float(np.cos(np.radians(underside_deg))), float(np.sin(np.radians(underside_deg)))
        faces[True] = (su, cu, r_top + su * h, (r_top + su * np.clip(h - zc, 0.0, None)) / cu)
    phi = np.empty((len(xs),) + Y.shape)
    for i, x in enumerate(xs):
        u = abs(x - xk)
        sb, cb, r_base, _ = faces[x < xk and underside_deg is not None]
        # the distance to the wall's section: its round top, or its tapered face (which runs on below the floor)
        a = np.where(cb * zc - sb * u > cb * h, np.hypot(u, zc - h) - r_top, cb * u + sb * zc - r_base)
        b = D[i] + TOE_MM
        f = np.maximum(_round_union(a, b, r), Z - (T + r + 1.0))                           # nothing above the flanks: only plastic there
        P = np.stack([np.full(Y.shape, x), Y, Z], axis=-1)
        for bw in bowls:
            rel = P - bw["c"]
            s_ax = rel @ bw["a"]                                        # along the axis, into the chamber
            rho = np.linalg.norm(rel - s_ax[..., None] * bw["a"], axis=-1)
            at_top = bw["c"][0] + (T - bw["c"][2]) * bw["a"][0] / bw["a"][2]
            ramped = at_top < xk and underside_deg is not None                              # the face on the bowl's side
            _, cs, _, crest = faces[ramped]
            face = abs(xk - at_top) - (r_top / cs if ramped else r_top)
            face_z = np.abs(xk - (bw["c"][0] + (Z - bw["c"][2]) * bw["a"][0] / bw["a"][2])) - crest    # the tapered crest
            H = (T - r_top) - bw["zf"]
            g = np.minimum(bowl_radius(s_ax - bw["s_floor"], H, bw["rho0"], max(face, bw["rho0"])),
                           np.maximum(face_z, bw["rho0"])) - rho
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
                  r: float = FILLET_MM, t_base: float = THICKNESS_BASE_MM, *, position: float = 0.5,
                  blocked_share: float | None = None, flank_per_height: float = FLANK_PER_HEIGHT,
                  underside_deg: float | None = None):
    """The chamber air with the two walls cut from it, their height (one beta for both) solved so that the air holds
    target_mm3. labium: the labium point (the keep-out's centre); labium_normal: into the chamber there. Returns the
    air (V, F) and a record. With blocked_share, solve each wall to that section coverage instead of balancing volume.
    underside_deg: see field."""
    if not all(np.isfinite(p) and p > 0.0 for p in (t, r, t_base, flank_per_height)):
        raise ValueError("partition crest, base, fillet and flank ratio must be positive and finite")
    if underside_deg is not None and not 20.0 <= underside_deg < 90.0:
        raise ValueError("the partition underside must be at 20 to under 90 degrees from the body's axis")
    if blocked_share is not None and not 0.0 < blocked_share < 1.0:
        raise ValueError("partition blocked share must be strictly between 0 and 1")
    aV, aF = air
    labium, n_in = np.asarray(labium, float), np.asarray(labium_normal, float) / np.linalg.norm(labium_normal)
    walls = wall_centres(holes, float(labium[0]), keepout_mm, t, t_base, position)
    tree = meshutil.bvh(aV, aF)
    sig = (aV.shape, round(float(aV.sum()), 6), round(float((aV * aV).sum()), 3))
    grids, bowls = {}, {}
    window = dict(c=labium, a=n_in, s_floor=0.0, zf=float(labium[2]), rho0=keepout_mm + CARVE_MARGIN_MM)
    for h in holes:
        if h.name not in walls:
            continue
        xk = walls[h.name]["x"]
        n_half = int(np.ceil((0.5 * max(t, t_base) + r) / GRID_MM)) + 2
        half = n_half * GRID_MM
        # a ramped underside reaches toward the bulb by the wall's height over tan(angle): room for a wall RAMP_ROOM_MM tall
        n_ramp = 0 if underside_deg is None else int(np.ceil(RAMP_ROOM_MM / np.tan(np.radians(underside_deg)) / GRID_MM))
        key = sig + (h.name, round(xk, 6), round(half, 6), n_ramp)
        if key not in _GRIDS:
            near = aV[(aV[:, 0] - xk < half + 3.0) & (xk - aV[:, 0] < half + n_ramp * GRID_MM + 3.0)]
            lo = np.array([xk - half - n_ramp * GRID_MM, near[:, 1].min() - 1.5, near[:, 2].min() - 1.5])
            yz_hi = near[:, 1:].max(axis=0) + 1.5
            n_yz = np.ceil((yz_hi - lo[1:]) / GRID_MM).astype(int) + 1
            ys, zs = (start + GRID_MM * np.arange(count) for start, count in zip(lo[1:], n_yz))
            xs = xk + GRID_MM * np.arange(-n_half - n_ramp, n_half + 1)  # a slice on the crest's centre plane
            Y, Z = np.meshgrid(ys, zs, indexing="ij")
            segs = [section_yz(aV, aF, x) for x in xs]              # a slice beyond the chamber's end (a long ramp): plastic
            D = np.stack([signed_distance(Y, Z, g) if len(g) else np.full(Y.shape, -1e3) for g in segs])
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
    if blocked_share is None and vol_air <= target_mm3:
        raise ValueError("the chamber holds no more than its target: there is no air for the partitions to take back")

    def wall_field(name, beta, section=False):
        _, xs, Y, Z, D, F0, Z0 = grids[name]
        if section:
            middle = int(np.argmin(np.abs(xs - walls[name]["x"])))
            slices = slice(middle - 1, middle + 2)
            xs, D = xs[slices], D[slices]
        if underside_deg is not None and beta * (Z0 - F0) > RAMP_ROOM_MM:
            raise ValueError(f"a partition {beta * (Z0 - F0):.1f} mm tall is too tall for a ramped underside (at most {RAMP_ROOM_MM:g} mm)")
        return field(xs, Y, Z, D, walls[name]["x"], F0 + beta * (Z0 - F0), t, r, F0, bowls[name], t_base, flank_per_height,
                     underside_deg)

    def blocked(phi, section_air):
        """The wall's share of a section. The field is a distance, so a cell on the surface counts in part: the share
        changes evenly with the wall's height (whole cells made the fixed-share height jump, and the loft's solve with it)."""
        return float((np.clip(0.5 - phi / GRID_MM, 0.0, 1.0) * section_air).sum() / section_air.sum())

    def build(betas):
        Vs, Fs, m = [], [], 0
        for name, grid in grids.items():
            lo = grid[0]
            V, Fw = marching_tets(wall_field(name, betas[name]), lo, GRID_MM)
            Vs.append(V)
            Fs.append(Fw + m)
            m += len(V)
        cV, cF, _ = meshutil.boolean((aV, aF), (np.vstack(Vs), np.vstack(Fs)), "DIFFERENCE")
        return (cV, cF), meshutil.volume(cV, cF)

    if blocked_share is not None:
        betas = {}
        for name, (_, xs, _, _, D, F0, Z0) in grids.items():
            section_air = D[int(np.argmin(np.abs(xs - walls[name]["x"])))] > 0
            lo, hi = 0.02, 0.95 if underside_deg is None else min(0.95, RAMP_ROOM_MM / (Z0 - F0))   # no probe taller than the ramp's room
            for _ in range(24):
                mid = (lo + hi) / 2.0
                if blocked(wall_field(name, mid, section=True)[1], section_air) < blocked_share:
                    lo = mid
                else:
                    hi = mid
            betas[name] = hi
        c1, v1 = build(betas)
    else:
        b0, b1 = 0.3, 0.5
        (_, v0), (c1, v1) = (build(dict.fromkeys(grids, beta)) for beta in (b0, b1))
        for _ in range(12):
            if abs(v1 - target_mm3) < VOLUME_TOL_MM3:
                break
            if abs(v1 - v0) < 1e-9 or b1 == b0:
                raise meshutil.GeometryError(f"the partition volume stopped changing at {v1 - target_mm3:+.2f} mm3 from target")
            b0, b1, v0 = b1, float(np.clip(b1 + (target_mm3 - v1) * (b1 - b0) / (v1 - v0), 0.02, 0.95)), v1
            c1, v1 = build(dict.fromkeys(grids, b1))
        if abs(v1 - target_mm3) >= VOLUME_TOL_MM3:
            raise meshutil.GeometryError(f"the partitions' height did not settle (beta {b1:.3f}, {v1 - target_mm3:+.2f} mm3)")
        betas = dict.fromkeys(grids, b1)
    crossings = meshutil.self_intersections(*c1)
    if crossings:                    # a sliver where a flank or a bowl meets the chamber at a grazing angle
        cl = meshutil.cleanup(*c1, no_self_intersection=True)
        after = meshutil.self_intersections(*cl)
        if after < crossings and meshutil.manifold_report(*cl)["manifold"]:
            c1, v1, crossings = cl, meshutil.volume(*cl), after
    rec = dict(beta=None if blocked_share is not None else b1, target_blocked_share=blocked_share,
               position_from_thumb=position, thickness_mm=t, base_mm=t_base, fillet_mm=r, flank_per_height=flank_per_height,
               underside_deg=underside_deg,
               removed_cm3=(vol_air - v1) / 1000.0, crossings=int(crossings), walls={})
    for name, (_, xs, Y, Z, D, F0, Z0) in grids.items():
        T = F0 + betas[name] * (Z0 - F0)
        phi = wall_field(name, betas[name])
        ic = int(np.argmin(np.abs(xs - walls[name]["x"])))
        c = D[ic] > 0
        solid = (phi < 0) & (D > 0)                                     # the wall where the air was
        X3 = np.broadcast_to(xs[:, None, None], phi.shape)
        pts = np.column_stack([X3[solid], np.broadcast_to(Y, phi.shape)[solid], np.broadcast_to(Z, phi.shape)[solid]])
        rec["walls"][name] = dict(x_mm=walls[name]["x"], beta=betas[name], top_z_mm=float(T), floor_z_mm=F0, roof_z_mm=Z0,
                                  flank_mm=float(min(r, flank_per_height * (T - F0))),
                                  blocked_share=blocked(phi[ic], c),
                                  crest_clear_mm=walls[name]["crest_clear_mm"],
                                  to_labium_mm=float(np.linalg.norm(pts - labium, axis=1).min()) if len(pts) else None)
    if blocked_share is not None and any(
        not blocked_share <= w["blocked_share"] <= blocked_share + 0.01 for w in rec["walls"].values()
    ):
        raise meshutil.GeometryError("the partitions could not reach their target blocked share within one percentage point")
    if any(w["to_labium_mm"] is not None and w["to_labium_mm"] < keepout_mm for w in rec["walls"].values()):
        raise ValueError("a partition comes within the labium's keep-out")
    return c1, rec


def cut_sheet(air, holes, labium, across, keepout_mm: float, t: float = SHEET_MM, *, start: float = SHEET_START_MM,
              end: float = SHEET_END_MM, edge: float = SHEET_EDGE_MM, lead_deg: float = SHEET_LEAD_DEG,
              finger_share: float = SHEET_FINGER_SHARE, corner: float = SHEET_CORNER_MM, fillet: float = SHEET_FILLET_MM,
              edge_gap: float | None = None, follow: bool = False, clear=(), lean: float = 0.0, dips=()):
    """The chamber air with a lengthwise sheet cut from it: a flat wall parallel to the finger deck, attached to the
    side wall on the neck's side and free on its other edges, as in the ECAN3 Eclipse. It divides the chamber by depth
    and leaves a shallow channel under the finger holes above it.

    labium: the labium point; the sheet's plan is laid out from it (start, end along the body; edge across it).
    across: a direction across the body away from the neck (the jet's); only the sign of its y is used.
    edge_gap: the free edge follows the chamber's far wall this far from it, instead of running straight at edge.
    follow: the sheet lies at one share of the chamber's depth everywhere (a curved floor), instead of flat.
    clear: names of thumb holes that get a bay even where the sheet would cover them whole.
    lean: with follow, the share of the depth changes by this much per mm across the body, away from the neck (the
          ECAN3 Ocarina of Time's floor: -0.0078, nearer the finger deck at its attached edge; docs/14, 2026-12-07).
    With edge_gap and follow it is the Ocarina of Time's floor (docs/14).
    dips: (hole name, gap mm) pairs, with follow only: the sheet is brought down to gap mm over the chamber wall round
          that hole (its face, read clear of the hole's pocket), flat over the hole and DIP_RIM_MM past it, rising back
          at DIP_SLOPE (docs/15 step 2b, reading B, 2026-12-08). The finger share is solved before the dips.
    The sheet's height is set so that finger_share of the air over it lies on the finger side. Its volume is not
    balanced here: the loft's solve gives the air back. Returns the air (V, F) and a record; the record's "solid" is the
    sheet where the air was, as a closed mesh (V, F)."""
    if not all(np.isfinite(p) and p > 0.0 for p in (t, corner, fillet)) or not 0.0 < finger_share < 1.0 or not 0.0 < lead_deg <= 90.0 \
            or end <= start:
        raise ValueError("sheet thickness, corner and fillet must be positive, the finger share between 0 and 1, the lead "
                         "angle over 0 and at most 90 degrees, and the end beyond the start")
    aV, aF = air
    labium = np.asarray(labium, float)
    s = 1.0 if across[1] >= 0.0 else -1.0
    th = np.radians(lead_deg)
    across_y = s * (aV[:, 1] - labium[1])
    free = lambda x: edge                                                    # the free edge, across the body from the labium
    if edge_gap is not None:                                                 # ... or the far wall's outline in plan, less the gap
        bins = np.arange(aV[:, 0].min(), aV[:, 0].max() + SHEET_COLUMN_MM, SHEET_COLUMN_MM)
        wall = np.array([across_y[np.abs(aV[:, 0] - b) < SHEET_COLUMN_MM].max() for b in bins])
        wall = np.convolve(np.pad(wall, 2, mode="edge"), np.ones(5) / 5.0, mode="valid") - edge_gap
        free = lambda x: np.interp(x, bins, wall)

    bays = []

    def plan(x, y):
        """The sheet's outline in plan, as a distance (negative inside): the free edge, the tail end and the slanted
        end toward the bulb, with rounded corners, less the bays. The neck's side has no edge: the sheet runs into the
        chamber wall. A bay is a disc with a 90 degree point toward the tail (a teardrop): printed bulb down, its upper
        edge is carried like the slanted end. Where the disc reaches the free edge, the flank on the sheet's side runs on
        to that edge (the point's other flank would leave a spur hanging from the sheet above)."""
        w = s * (y - labium[1]) - free(x)
        p = _smax(_smax(w, (x - labium[0]) - end, corner), -(x - labium[0] - start) * np.sin(th) + w * np.cos(th), corner)
        for cx, cy, rad in bays:
            u, out = x - cx, s * (y - cy)                               # along the body; toward the free edge
            v = -out if s * (cy - labium[1]) - free(cx) + rad > 0.0 else np.abs(out)
            tear = np.minimum(np.hypot(u, out) - rad,                   # the point's flanks leave the disc at 45 degrees
                              np.maximum((v + u - rad * np.sqrt(2.0)) / np.sqrt(2.0), rad / np.sqrt(2.0) - u))
            p = _smax(p, -tear, min(corner, 2.0))
        return p

    by_name = {h.name: h for h in holes}
    if any(n not in by_name for n, _ in dips):
        raise ValueError("a dip in the sheet names a hole this body does not have")
    dip_rec = {}

    def dip(G, gx, gy, floor, roof, h, gap):
        """The sheet's heights G with the dip round hole h: gap mm (plus half the sheet) from the chamber wall."""
        rho = np.hypot(gx[:, None] - h.centre[0], gy[None, :] - h.centre[1]) - 0.5 * h.d_mm
        ring = (rho > DIP_FACE_MM[0]) & (rho < DIP_FACE_MM[1])
        bottom = h.deck == "bottom"
        wall = (floor if bottom else roof)[ring]
        if not np.isfinite(wall).any():
            raise ValueError(f"no chamber wall round {h.name} to bring the sheet down to")
        face = float(np.nanmedian(wall))
        sgn = 1.0 if bottom else -1.0
        cap = face + sgn * (gap + 0.5 * t) + sgn * DIP_SLOPE * np.maximum(rho - DIP_RIM_MM, 0.0)
        dip_rec[h.name] = dict(gap_mm=gap, face_z_mm=face, sheet_mid_z_over_hole_mm=face + sgn * (gap + 0.5 * t))
        return np.minimum(G, cap) if bottom else np.maximum(G, cap)

    tree = meshutil.bvh(aV, aF)
    reach = float(np.max(free(aV[:, 0]))) - across_y.min()                  # from the neck-side wall to the free edge
    z_mid = 0.5 * (float(aV[:, 2].min()) + float(aV[:, 2].max()))
    x_hi = labium[0] + end + fillet + 1.0

    def divide():
        """The sheet's height for the present plan, so that finger_share of the air over the plan is on the finger side:
        the chamber's floor and roof in columns SHEET_COLUMN_MM apart, by rays from mid height. Flat, one height; with
        follow, one share of the depth in every column, smoothed and carried on beyond the chamber for the field."""
        x_lo = max(float(aV[:, 0].min()) - 1.0, labium[0] + start - reach / np.tan(th) - (fillet + 1.0) / np.sin(th))
        steps = np.arange(np.floor((aV[:, 0].min() - x_lo) / SHEET_COLUMN_MM), np.ceil((aV[:, 0].max() - x_lo) / SHEET_COLUMN_MM))
        gx, gy = x_lo + SHEET_COLUMN_MM * steps, np.arange(aV[:, 1].min(), aV[:, 1].max(), SHEET_COLUMN_MM)   # the whole chamber
        floor, roof = np.full((len(gx), len(gy)), np.nan), np.full((len(gx), len(gy)), np.nan)
        for a, x in enumerate(gx):
            for b, y in enumerate(gy):
                up = meshutil.ray_hits(tree, (x, y, z_mid), (0.0, 0.0, 1.0), 80.0, limit=1)
                down = meshutil.ray_hits(tree, (x, y, z_mid), (0.0, 0.0, -1.0), 80.0, limit=1)
                if len(up) == 1 and len(down) == 1 and up[0][1][2] > 0.0 and down[0][1][2] < 0.0:     # from inside: both hits face out
                    floor[a, b], roof[a, b] = z_mid - down[0][0], z_mid + up[0][0]
        air_here = ~np.isnan(floor)
        over = air_here & (plan(gx[:, None], gy[None, :]) < 0.0)
        if over.sum() < 20:
            raise ValueError("the sheet's plan lies outside the chamber")
        f, r = floor[over], roof[over]
        lo, hi = (-1.0, 2.0) if follow else (float(f.min()), float(r.max()))           # wide: a leaning floor's share is q at the labium's line
        share = lambda q: np.clip(q + lean * s * (gy[None, :] - labium[1]) + 0.0 * gx[:, None], 0.1, 0.9)
        for _ in range(40):                                                  # the finger side's share falls as the sheet rises
            q = 0.5 * (lo + hi)
            z = f + share(q)[over] * (r - f) if follow else np.full(len(f), q)
            above, below = np.clip(r - (z + 0.5 * t), 0.0, None), np.clip((z - 0.5 * t) - f, 0.0, None)
            lo, hi = (q, hi) if above.sum() > finger_share * (above.sum() + below.sum()) else (lo, q)
        if follow:
            G = floor + share(q) * (roof - floor)
            for _ in range(len(gx) + len(gy)):                               # carried on beyond the chamber, cell by cell
                gap = np.isnan(G)
                if not gap.any():
                    break
                P = np.pad(G, 1, constant_values=np.nan)
                near = np.stack([P[:-2, 1:-1], P[2:, 1:-1], P[1:-1, :-2], P[1:-1, 2:]])
                seen = (~np.isnan(near)).sum(axis=0)
                G = np.where(gap & (seen > 0), np.nansum(near, axis=0) / np.maximum(seen, 1), G)
            for _ in range(SHEET_SMOOTH_PASSES):                             # the pockets' dimples and the mesh's facets ironed out
                P = np.pad(G, 1, mode="edge")
                G = sum(P[a:a + G.shape[0], b:b + G.shape[1]] for a in range(3) for b in range(3)) / 9.0
            for name, gap in dips:
                G = dip(G, gx, gy, floor, roof, by_name[name], float(gap))
            da, db = np.gradient(G, SHEET_COLUMN_MM)
            height, tilt = _bilinear(gx, gy, G), _bilinear(gx, gy, np.sqrt(1.0 + da * da + db * db))
            z = G[over]
        else:
            if dips:
                raise ValueError("a dip in the sheet needs chamber_sheet_follow")
            height, tilt = (lambda x, y: q + 0.0 * np.asarray(y, float)), (lambda x, y: 1.0)
        return dict(height=height, tilt=tilt, x_lo=x_lo, columns=int(over.sum()), chamber_columns=int(air_here.sum()),
                    z=float(np.median(z)), z_range=(float(np.min(z)), float(np.max(z))), above=above, below=below)

    def sight(h):
        """Where the bore's centre line meets the sheet: what is seen looking into the hole.
        shortcut: along the bore's axis only (from about 30 degrees off it the sheet's edge can still be seen); sample
        a cone of directions if a player's eye or a reamer must clear the sheet."""
        c, axis = np.asarray(h.centre, float), np.asarray(h.axis, float)
        p = c
        for _ in range(2):                                                   # twice: a following sheet's height is the point's own
            p = c + axis * (float(cut["height"](p[0], p[1])) - c[2]) / axis[2]
        return p

    def cover(h):
        """The share of a bore that has the sheet behind it, seen along the bore.
        shortcut: the bore's outline at the sheet is taken as a circle (a bore tilted 15 degrees is 4 % longer there),
        project the true ellipse if a thumb bore leans more than that."""
        c, rad = sight(h), 0.5 * h.d_mm
        ring = [(c[0] + rad * q * np.cos(a), c[1] + rad * q * np.sin(a)) for q in (0.35, 0.7, 1.0) for a in np.linspace(0, 2 * np.pi, 12, endpoint=False)]
        return float(np.mean([plan(x, y) < 0.0 for x, y in ring + [(c[0], c[1])]]))

    # a thumb bore opens toward the sheet's back: wholly behind it or clear of it, never across its edge. A bore on the
    # slanted end moves that end toward the tail (a bay there would leave a spur of sheet); any other gets a bay.
    # The height is solved once without bays, to know where each bore looks at the sheet, and again with them
    cut = divide()
    crossed = [h for h in holes if h.deck == "bottom" and (SHEET_PART_COVER[0] < cover(h) < SHEET_PART_COVER[1]
                                                           or (h.name in clear and cover(h) > 0.0))]
    start_asked, moved = start, {}
    for h in crossed:
        c, rad = sight(h), 0.5 * h.d_mm + SHEET_BORE_CLEAR_MM
        beyond = -(c[0] - labium[0] - start) * np.sin(th) + (s * (c[1] - labium[1]) - free(c[0])) * np.cos(th)
        if beyond > -rad:                                                    # the bay's disc would touch the slanted end
            moved[h.name] = float((rad - beyond) / np.sin(th))
            start += moved[h.name]
        else:
            bays.append((float(c[0]), float(c[1]), rad))
    if end <= start:
        raise ValueError("no sheet is left between the thumb bores and its tail end")
    cut = divide()
    height, tilt, x_lo, above, below, (z_low, z_high) = (cut[k] for k in ("height", "tilt", "x_lo", "above", "below", "z_range"))

    # the field on a grid over the sheet's band: a plate with a half-round edge, joined to the chamber by a quarter-round
    n_half = int(np.ceil((0.5 * t + fillet) / GRID_MM)) + 3
    near = aV[(aV[:, 0] > x_lo - 3.0) & (aV[:, 0] < x_hi + 3.0)]
    origin = np.array([x_lo, near[:, 1].min() - 1.5, z_low - n_half * GRID_MM])
    xs = origin[0] + GRID_MM * np.arange(int(np.ceil((x_hi - x_lo) / GRID_MM)) + 1)
    ys = origin[1] + GRID_MM * np.arange(int(np.ceil((near[:, 1].max() + 1.5 - origin[1]) / GRID_MM)) + 1)
    zz = origin[2] + GRID_MM * np.arange(int(np.ceil((z_high - z_low) / GRID_MM)) + 2 * n_half + 1)
    Y, Z = np.meshgrid(ys, zz, indexing="ij")
    phi = np.empty((len(xs),) + Y.shape)
    D = np.empty_like(phi)
    for i, x in enumerate(xs):
        segs = section_yz(aV, aF, x)
        D[i] = signed_distance(Y, Z, segs) if len(segs) else -1e3     # a slice beyond the chamber's end: plastic
        dz = np.abs(Z - height(x, Y)) / tilt(x, Y)                  # across a leaning sheet, not up and down
        a = np.hypot(np.maximum(plan(x, Y) + 0.5 * t, 0.0), dz) - 0.5 * t
        phi[i] = _round_union(a, D[i] + TOE_MM, fillet)
    phi[:, [0, -1], :] = 1.0
    phi[:, :, [0, -1]] = 1.0
    phi[[0, -1]] = 1.0
    sV, sF = marching_tets(phi, origin, GRID_MM)
    vol_air = meshutil.volume(aV, aF)
    cV, cF, _ = meshutil.boolean((aV, aF), (sV, sF), "DIFFERENCE")
    crossings = meshutil.self_intersections(cV, cF)
    if crossings:
        cl = meshutil.cleanup(cV, cF, no_self_intersection=True)
        after = meshutil.self_intersections(*cl)
        if after < crossings and meshutil.manifold_report(*cl)["manifold"]:
            (cV, cF), crossings = cl, after
    solid = (phi < 0) & (D > 0)                                              # the sheet where the air was
    X3 = np.broadcast_to(xs[:, None, None], phi.shape)
    pts = np.column_stack([X3[solid], np.broadcast_to(Y, phi.shape)[solid], np.broadcast_to(Z, phi.shape)[solid]])
    to_labium = float(np.linalg.norm(pts - labium, axis=1).min())
    if to_labium < keepout_mm:
        raise ValueError("the sheet comes within the labium's keep-out")
    over = {}
    for h in holes:                                                          # how much of each bore opens over the sheet
        inside, z, zs = cover(h), float(h.centre[2]), float(height(h.centre[0], h.centre[1]))
        if h.deck == "bottom" and (SHEET_PART_COVER[0] < inside < SHEET_PART_COVER[1] or (h.name in clear and inside > SHEET_PART_COVER[0])):
            raise ValueError(f"the sheet's edge crosses the bore of {h.name} ({100 * inside:.0f} % of it is behind the sheet)")
        if inside > 0.0:
            over[h.name] = dict(share_of_bore=round(inside, 2), side="finger" if z > zs else "thumb",
                                air_mm=round(abs(z - zs) - 0.5 * t, 2))      # from the bore's inner end to the sheet's face
    rec = dict(thickness_mm=t, z_mm=cut["z"], z_range_mm=[z_low, z_high], top_z_mm=z_high + 0.5 * t, follows_depth=bool(follow), lean_per_mm=lean,
               start_mm=start, end_mm=end, edge_mm=edge, edge_gap_mm=edge_gap, lead_deg=lead_deg, corner_mm=corner,
               fillet_mm=fillet, attached_side_y=-s, plan_mm2=float(cut["columns"] * SHEET_COLUMN_MM ** 2),
               plan_share=cut["columns"] / cut["chamber_columns"], reach_mm=float(reach),
               removed_cm3=(vol_air - meshutil.volume(cV, cF)) / 1000.0, crossings=int(crossings),
               finger_side_share=float(above.sum() / (above.sum() + below.sum())),
               air_cm3=dict(finger=float(above.sum() * SHEET_COLUMN_MM ** 2 / 1000.0), thumb=float(below.sum() * SHEET_COLUMN_MM ** 2 / 1000.0)),
               depth_mm=dict(finger=[float(v) for v in np.percentile(above, (10, 50, 90))],
                             thumb=[float(v) for v in np.percentile(below, (10, 50, 90))]),
               to_labium_mm=to_labium, holes_over=over,
               start_asked_mm=start_asked, start_moved_for=moved,
               bays={h.name: dict(radius_mm=0.5 * h.d_mm + SHEET_BORE_CLEAR_MM) for h in crossed if h.name not in moved},
               # a bay that reaches neither the free edge nor the tail end is a hole through the sheet: one more handle
               # on the finished body (checks_geo's topology check expects it)
               through_openings=sum(1 for cx, cy, rad in bays if s * (cy - labium[1]) - free(cx) + rad <= 0.0
                                    and cx - labium[0] + rad * np.sqrt(2.0) < end),
               dips=dip_rec,
               solid=marching_tets(np.maximum(phi, -D), origin, GRID_MM))
    # the plan's count against the mesh: each hole through the sheet is one handle more on the air (one closed shell)
    handles = lambda V, F: 1 - (len(np.unique(F)) - len(F) // 2) // 2
    if handles(cV, cF) - handles(aV, aF) != rec["through_openings"]:
        raise meshutil.GeometryError(f"the sheet has {handles(cV, cF) - handles(aV, aF)} openings through it where its plan has "
                                     f"{rec['through_openings']}: it meets the chamber wall somewhere it should not, or a bay is cut by a wall")
    return (cV, cF), rec

