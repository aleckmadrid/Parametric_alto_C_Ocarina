"""The passages (tubes, ducts, collars) of the two ECAN3 instruments, measured on the real meshes (docs/15 step 1, 2026-12-08).

    .venv/bin/python tools/ecan_tube_study.py 1a            # measure the passages; writes 1a.md, 1a.json, pictures
    .venv/bin/python tools/ecan_tube_study.py 1b 2         # move the OoT right thumb's opening (cells of 2 mm; 1.5 for step C)
    .venv/bin/python tools/ecan_tube_study.py 1c            # each tube against a plain hole of the same conductance
    .venv/bin/python tools/ecan_tube_study.py --self-check  # a synthetic tube of known length and bore

Writes into addon_out/night-2026-12-08/ecan-tube-study/. The study's stage 2 runs from a scratch copy of its stage 1
(as tools/chamber_floor_equal_analysis.py does): nothing in Analizes_ocarinas/ is written. 1a reads the study's
output/<model>/stage1.npz (git-ignored, made by its stage 1), results.json and free_walls.json; not the STL files.
Frame of the study: x body length, y thickness (between the two playing faces), z height above the mouthpiece tip.
Everything in 1a is geometry on the voxel grid (0.30 mm OoT, 0.33 mm Eclipse); no pitch is computed.
1b and 1c use the study's cell network as tools/chamber_floor_equal_analysis.py does; every pitch figure from it is
uncalibrated. 1b adds each cell size to 1b.json (run 2 first, then 1.5).
"""
import json, re, shutil, sys
from pathlib import Path
import numpy as np
from scipy import ndimage as ndi

REPO = Path(__file__).resolve().parents[1]
STUDY = REPO / "Analizes_ocarinas/ECAN3_experimental"
OUT = REPO / "addon_out/night-2026-12-08/ecan-tube-study"
SHELL, CAV, WALL = 1, 2, 3                 # labels of the study's stage1 grid (0 outside air, 4 air outside the cavity)
STEP = 0.25                                # mm between slices along a hole's axis
PIX = 0.2                                  # mm per pixel of a slice (finer than the voxel; nearest-voxel sampling)
HALF = 20.0                                # half-width of a slice, mm: a passage wider than 40 mm is not enclosed
PAL = np.array([[255, 255, 255], [150, 150, 150], [150, 205, 240], [120, 120, 120], [255, 235, 160], [215, 45, 45], [255, 150, 0]], np.uint8)


def rule_mm():
    """Our TUBE_CLEAR_WALL_MM, read from the add-on's source (importing checks_geo would need Blender)."""
    return float(re.search(r"^TUBE_CLEAR_WALL_MM\s*=\s*([\d.]+)", (REPO / "ocarina_addon/checks_geo.py").read_text(), re.M).group(1))


def load(model):
    """The study's masks for one model, from a scratch copy of its stage 1."""
    sys.path[:0] = [str(STUDY / "tools")]
    sys.dont_write_bytecode = True                        # no caches in the study folder
    import analyze_model as am
    d = OUT / "scratch" / model
    d.mkdir(parents=True, exist_ok=True)
    for f in ("stage1.json", "stage1.npz"):
        shutil.copy(STUDY / "output" / model / f, d / f)
    r = am.stage2(model, am.load_cfg(model), d, d, walls_only=True)
    g = r["grid"]
    lab, n = ndi.label(r["walls"], structure=np.ones((3, 3, 3), bool))
    sheet = lab == 1 + int(np.argmax(ndi.sum(r["walls"], lab, range(1, n + 1))))   # the largest free wall: floor or sheet
    walls_study = json.loads((STUDY / "output" / model / "free_walls.json").read_text())["walls"]   # read only
    for n, hh in json.loads((STUDY / "output" / model / "results.json").read_text())["holes"].items():   # read only
        r["holes"][n]["dist_to_internal_wall"] = hh["dist_to_internal_wall"]       # the study's "to wall" (from the hole's contact patch)
    meta = json.loads((d / "stage1.json").read_text())
    z = np.load(d / "stage1.npz")
    win_id = next(o["id"] for o in meta["openings"] if o["is_window"])
    patches = {n: z[f"p{hh['id']}"] for n, hh in r["holes"].items()}
    return dict(model=model, L=r["L"], cav=r["cav"], free=r["walls"], tube=r["tubes"], sheet=sheet, origin=np.asarray(g.origin, float), h=float(g.h),
                holes=r["holes"], window=np.asarray(r["window"], float), sheet_thick_p50=walls_study[0]["thickness_mm_p10_50_90"][1],
                cfg=am.load_cfg(model), win_patch=z[f"p{win_id}"], patches=patches, am=am)


# --------------------------------------------------------------------------- the cell network (steps 1b, 1c)
# The same analysis as tools/chamber_floor_equal_analysis.py (the study's stage 2): bores carved out of the cells,
# holes attached next to the bore's inner end over 7 mm, de-embedded; the window set so the floor-present body plays
# the lowest note with every hole closed; each note against the same body with the free walls turned into air.
# Every pitch figure from it is the uncalibrated cell network's.

def attach_voxels(m, cav_net, bore_vox, name):
    """The study's rule: chamber voxels within two steps of the hole's carved bore, else its contact patch."""
    b = np.zeros_like(cav_net)
    if len(bore_vox):
        b[tuple(bore_vox.T)] = True
    a = np.argwhere(ndi.binary_dilation(b, ndi.generate_binary_structure(3, 1), iterations=2) & cav_net)
    return a if len(a) else m["patches"][name]


def build(m, cav_net, holes, att, cell):
    """The cell network on cav_net, with the window and every hole attached (7 mm geodesic spread)."""
    cn, cfg = m["am"].cn, m["cfg"]
    net = cn.build_cells(cav_net, m["origin"], m["h"], cell_mm=cell)
    cn.attach_opening(net, "window", m["win_patch"], radius_mm=cfg["attach_mm"])
    for n in holes:
        cn.attach_opening(net, n, att[n], radius_mm=cfg["attach_mm"])
    return net


def play(m, net, holes, k, Gw=None, n_modes=3):
    """The scale on a built network. holes: name -> dict(A, t); k: k_hole. The window (kernel-equivalent G) is fitted
    so the body plays the lowest note with every hole closed, unless Gw is given."""
    am = m["am"]
    cn, ok, cfg = am.cn, am.ok, m["cfg"]
    c = ok.c_air(cfg["temp_c"]) * 1000.0
    targets = [ok.midi_f(am.midi_of(n)) for n in cfg["notes"]]
    dvc = {n: hh["A"] * hh["t"] for n, hh in holes.items()}
    if Gw is None:
        Gw = am.fit_network_window(net, targets[0], c, dvc)
    hk = {}
    for n, hh in holes.items():
        G = ok.conductance(hh["A"], hh["t"], k)
        hk[n] = dict(hh, G=G, G_net=cn.deembed(net, n, G))
    Gwn = cn.deembed(net, "window", Gw)
    f = am.network_predict(net, Gwn, hk, cfg["order"], c)[0]
    closed = cn.solve(net, {"window": Gwn}, c, n_modes=n_modes, dV_closed=dvc)[0].tolist()
    top = cn.solve(net, dict({"window": Gwn}, **{n: hk[n]["G_net"] for n in cfg["order"]}), c, n_modes=n_modes)[0].tolist()
    return dict(f=[float(x) for x in f], Gw=float(Gw), closed_modes=closed, top_note_modes=top, cells=int(net.n), targets=targets)


def fit_k(m, net, holes):
    """k_hole that minimises the network's RMS cents over the scale, window refitted (the study's rule)."""
    from scipy.optimize import minimize_scalar
    Gw = play(m, net, holes, 0.9, n_modes=1)["Gw"]                  # the window fit does not depend on k
    def rms(k):
        r = play(m, net, holes, k, Gw=Gw, n_modes=1)
        return float(np.sqrt(np.mean(cents(np.array(r["f"]), np.array(r["targets"])) ** 2)))
    return float(minimize_scalar(rms, bounds=(0.3, 4.0), method="bounded", options={"xatol": 1e-3}).x)


def cents(a, b):
    return 1200.0 * np.log2(a / b)


def reference_case(m, cell, k):
    """The stored reference, recomputed: floor present and floor removed, the study's bores and attachments."""
    am = m["am"]
    g = am.vc.Grid(origin=m["origin"], h=m["h"], shape=m["L"].shape)
    bores, bore_idx = am.compute_bores(m["cav"], g, m["holes"])
    cav_net = m["cav"] & ~bores
    cav_nw = cav_net | m["free"]
    att = {n: attach_voxels(m, cav_net, bore_idx[n], n) for n in m["holes"]}
    att_nw = {n: attach_voxels(m, cav_nw, bore_idx[n], n) for n in m["holes"]}
    return dict(bores=bores, bore_idx=bore_idx, cav_net=cav_net, cav_nw=cav_nw, att=att, att_nw=att_nw)


def frame(axis):
    a = np.asarray(axis, float) / np.linalg.norm(axis)
    u = np.cross(a, [0.0, 0.0, 1.0] if abs(a[2]) < 0.9 else [1.0, 0.0, 0.0])
    u /= np.linalg.norm(u)
    return a, u, np.cross(a, u)


def sample(vol, pts, origin, h):
    idx = ((pts - origin) / h).reshape(-1, 3).T
    return ndi.map_coordinates(vol, idx, order=0, mode="constant", cval=0).reshape(pts.shape[:-1])


def lens(mask):
    """Long and short axis (mm) and area (mm2) of a region of slice pixels."""
    s = (np.arange(mask.shape[0]) - mask.shape[0] // 2) * PIX
    U, V = np.meshgrid(s, s, indexing="ij")
    p = np.c_[U[mask], V[mask]]
    q = (p - p.mean(0)) @ np.linalg.eigh(np.cov(p.T))[1]
    ext = q.max(0) - q.min(0) + PIX
    return float(ext[1]), float(ext[0]), float(mask.sum() * PIX * PIX)


def passage(m, centre, axis):
    """Walk inward along a hole's axis. The passage is the run of slices where the air around the axis is enclosed
    (a bore, tube or duct). Returns its outer and inner ends (offsets along the axis, + outward), bore per slice,
    wall thickness, and what the axis meets beyond the inner end."""
    L, h, o = m["L"], m["h"], m["origin"]
    c = np.asarray(centre, float)
    a, u, v = frame(axis)
    s = np.arange(-HALF, HALF + 1e-9, PIX)
    U, V = np.meshgrid(s, s, indexing="ij")
    k0 = len(s) // 2
    rows, start, end = [], None, None
    for off in np.arange(4.0, -45.0, -STEP):
        P = c + off * a + U[..., None] * u + V[..., None] * v
        lab = sample(L, P, o, h)
        open_ = (lab != SHELL) & (lab != WALL)
        if not open_[k0, k0]:
            if start is not None:
                break
            continue
        cl, _ = ndi.label(open_)
        reg = cl == cl[k0, k0]
        enclosed = not (reg[0].any() or reg[-1].any() or reg[:, 0].any() or reg[:, -1].any())
        if rows and reg.sum() * PIX * PIX > 3.0 * rows[-1]["area"]:
            enclosed = False                                                     # the bore has joined the chamber (a small chamber is enclosed too)
        if not enclosed:
            if start is not None:
                break
            continue
        if start is None:
            start = off + STEP / 2
        end = off - STEP / 2
        free = sample(m["free"].view(np.uint8), P, o, h).astype(bool) | sample(m["tube"].view(np.uint8), P, o, h).astype(bool)
        ring = ndi.binary_dilation(reg) & ~reg                                   # the solid pixels touching the bore
        outer = open_ & ~reg                                                     # air outside the bore in this slice
        d_out = ndi.distance_transform_edt(~outer) * PIX                         # distance to that air
        annulus = ndi.binary_dilation(reg, iterations=int(3.5 / PIX)) & ~ndi.binary_dilation(reg, iterations=int(1.5 / PIX))
        long_, short, area = lens(reg)
        rows.append(dict(off=round(float(off), 2), long=long_, short=short, area=area,
                         wall=float(np.median(d_out[ring])) if outer[ring.nonzero()].size and outer.any() else float("nan"),
                         ring_free=float(free[ring].mean()), chamber_around=float((lab[annulus] == CAV).mean())))
    if start is None:
        return None
    # the chamber's inner skin: the first slice where chamber air surrounds the bore (a quarter of a 1.5-3.5 mm band)
    skin = next((r["off"] for r in rows if r["chamber_around"] > 0.25), end)
    # beyond the inner end, along the axis: the first free wall (floor or sheet), and the first other solid
    # (the opposite shell, or outside air through another hole); our TUBE_CLEAR_WALL_MM ray sees only the second
    t = np.arange(0.0, 120.0, 0.05)
    P = c + (end - t)[:, None] * a
    lab = sample(L, P, o, h)
    fr = sample(m["free"].view(np.uint8), P, o, h).astype(bool)
    hit_free = t[fr]
    other = t[((lab == SHELL) | (lab == WALL) | (lab == 0)) & ~fr]
    # the free part (N2b fix, 2026-12-08, after the verifier's 0.12 mm measurement): the trailing run of slices whose wall,
    # to the air outside it, is under 2 mm. The chamber-air test above (inner_skin, kept for 1b) is tripped by a side recess.
    i = len(rows)
    while i > 0 and rows[i - 1]["wall"] == rows[i - 1]["wall"] and rows[i - 1]["wall"] < 2.0:
        i -= 1
    tube_rows = rows[i:]
    free_from = rows[i]["off"] if tube_rows else end
    return dict(outer_end=round(float(start), 2), inner_end=round(float(end), 2), length=round(float(start - end), 2),
                inner_skin=round(float(skin), 2), free_from=round(float(free_from), 2), inside_chamber=round(float(free_from - end), 2),
                bore_min=min(rows, key=lambda r: r["area"]), bore_inner=rows[-1],
                bore_median_area=round(float(np.median([r["area"] for r in rows])), 1),
                wall_median=round(float(np.nanmedian([r["wall"] for r in tube_rows])), 2) if tube_rows else None,
                axis_to_free_wall=round(float(hit_free[0]), 2) if len(hit_free) else None,
                axis_to_opposite_wall=round(float(other[0]), 2) if len(other) else None,
                inner_point=(c + end * a).tolist(), rows=rows)


def side_of_sheet(m, point, keep_out_mm, axis_c, axis_a):
    """Signed distance (mm) of a point from a plane fitted to the sheet near it, and the side the window and the
    finger holes are on. Sheet voxels closer than keep_out_mm to the hole's axis line (the passage's own walls) are left out."""
    o, h = m["origin"], m["h"]
    idx = np.argwhere(m["sheet"])
    pts = o + idx * h
    near = np.linalg.norm(pts - point, axis=1) < 22.0
    rel = pts - axis_c
    rad = np.linalg.norm(rel - np.outer(rel @ axis_a, axis_a), axis=1)
    sel = pts[near & (rad > keep_out_mm)]
    if len(sel) < 50:
        return None
    cen = sel.mean(0)
    n = np.linalg.eigh(np.cov((sel - cen).T))[1][:, 0]
    n = n if n[1] > 0 else -n                                                    # + toward +y (the window's face on both)
    fingers = np.mean([hh["centre"] for k, hh in m["holes"].items() if "thumb" not in k], axis=0)
    sd = lambda p: float((np.asarray(p) - cen) @ n)
    side = lambda p: "window side" if np.sign(sd(p)) == np.sign(sd(m["window"])) else "finger side"
    return dict(point_mm=round(sd(point), 2), point_side=side(point), window_mm=round(sd(m["window"]), 1),
                fingers_mm=round(sd(fingers), 1), plane_rms_mm=round(float(np.sqrt(np.mean(((sel - cen) @ n) ** 2))), 2), n_vox=int(len(sel)))


def geodesic(m):
    """Shortest air path (mm) from the window to every cavity voxel, on a 2x coarser grid (a coarse voxel is air only if
    all eight fine voxels are cavity air, so a 0.85 mm floor cannot leak). Returns (field, at) with at(point) -> mm.
    shortcut: 18-neighbour steps read up to ~10% long or short against a true geodesic, fine for comparing two paths;
    use a fast-marching solver if a number is ever quoted alone."""
    cav = m["L"] == CAV
    s = tuple(n // 2 * 2 for n in cav.shape)
    c2 = cav[:s[0], :s[1], :s[2]].reshape(s[0] // 2, 2, s[1] // 2, 2, s[2] // 2, 2).all(axis=(1, 3, 5))
    h2, o2 = 2 * m["h"], m["origin"] + 0.5 * m["h"]

    def nearest(p):                      # the coarse air voxel next to a point that is itself chamber air, else None
        if sample(m["L"], np.asarray(p, float)[None], m["origin"], m["h"])[0] != CAV:
            return None
        i = np.round((np.asarray(p) - o2) / h2).astype(int)
        box = c2[i[0] - 2:i[0] + 3, i[1] - 2:i[1] + 3, i[2] - 2:i[2] + 3]
        q = np.argwhere(box)
        return tuple(q[np.argmin(((q - 2) ** 2).sum(1))] + i - 2) if len(q) else None
    D = np.full(c2.shape, np.inf, np.float32)
    idx = np.argwhere(c2)                                                       # seed: the coarse air within 3 mm of the window
    near = np.linalg.norm(o2 + idx * h2 - m["window"], axis=1) < 3.0
    assert near.any(), "no chamber air within 3 mm of the window"
    front = np.zeros_like(c2)
    front[tuple(idx[near].T)] = True
    D[front] = 0.0
    st, k = ndi.generate_binary_structure(3, 2), 0
    while front.any():
        k += 1
        front = ndi.binary_dilation(front, st) & c2 & np.isinf(D)
        D[front] = k * h2

    def at(p):
        j = nearest(p)
        return round(float(D[j]), 1) if j and np.isfinite(D[j]) else None
    return dict(D=D, o=o2, h=h2), at


def picture(m, centre, axis, path, half=22.0, depth=(-32.0, 6.0), geo=None):
    """Two cuts through a hole's axis (axis upright, outside at the top): shell grey, free walls red, tube and boss
    walls orange, chamber air blue, outside air white. With geo: a second row, the chamber air shaded by its air path
    from the window (dark = near, light = far, 0 to 100 mm; yellow beyond 100)."""
    L = m["L"].copy()
    L[m["free"]] = 5
    L[m["tube"]] = 6
    a, u, v = frame(axis)
    c = np.asarray(centre, float)
    t = np.arange(depth[1], depth[0], -PIX)
    s = np.arange(-half, half, PIX)
    from PIL import Image
    gap = np.full((len(t), 10, 3), 255, np.uint8)
    rows = [[], []]
    for w in (u, v):
        T, S = np.meshgrid(t, s, indexing="ij")
        P = c + T[..., None] * a + S[..., None] * w
        lab = sample(L, P, m["origin"], m["h"])
        rows[0].append(PAL[lab])
        if geo:
            d = sample(geo["D"], P, geo["o"], geo["h"])
            img = PAL[lab].copy()
            air = (lab == CAV) & np.isfinite(d)
            g = np.clip(d / 100.0, 0, 1)
            img[air] = np.stack([40 + 200 * g[air], 60 + 180 * g[air], 120 + 120 * g[air]], 1).astype(np.uint8)
            img[air & (d > 100)] = (255, 220, 0)
            rows[1].append(img)
    out = [np.concatenate([r[0], gap, r[1]], axis=1) for r in rows if r]
    if len(out) == 2:
        out.insert(1, np.full((10, out[0].shape[1], 3), 255, np.uint8))
    img = np.concatenate(out, axis=0)
    Image.fromarray(img).resize((2 * img.shape[1], 2 * img.shape[0]), Image.NEAREST).save(path)


def wall_reach(m, centre, axis, rows):
    """How deep the passage's inner wall goes on each side (offset of its deepest inner-wall pixel, free or joint, in a band
    from 2.5 mm inside to 3.5 mm outside the bore's edge; the walls slant), in the two cuts through the axis."""
    a, u, v = frame(axis)
    c = np.asarray(centre, float)
    t = np.arange(0.0, -30.0, -PIX)
    out = {}
    for wn, w in (("u", u), ("v", v)):
        for sgn in (1, -1):
            # the bore's edge on this side, from the slice at the middle of the run
            r = rows[len(rows) // 2]
            edge = 0.5 * (r["short"] if wn == "u" else r["long"])
            s = sgn * np.arange(edge - 2.5, edge + 3.5, PIX)
            T, S = np.meshgrid(t, s, indexing="ij")
            lab = sample(m["L"], c + T[..., None] * a + S[..., None] * w, m["origin"], m["h"])
            cl, _ = ndi.label((lab == WALL) | (lab == SHELL))
            top = np.unique(cl[0][cl[0] > 0])                                      # solid joined to the shell at the skin
            hit = np.flatnonzero((np.isin(cl, top) & (lab == WALL)).any(axis=1))
            out[f"{'+-'[sgn < 0]}{wn}"] = round(float(t[hit[-1]]), 1) if len(hit) else None
    return out


def g_kernel(A, t, d, k):
    return A / (t + k * d)


def run_1a():
    OUT.mkdir(parents=True, exist_ok=True)
    rule = rule_mm()
    res = dict(date="2026-12-08", rule_TUBE_CLEAR_WALL_MM=rule, frame="x body length, y thickness, z height (study frame)", models={})
    for model in ("oot", "eclipse"):
        m = load(model)
        out = dict(voxel_mm=m["h"], sheet_thickness_p50_mm=m["sheet_thick_p50"], holes={})
        D_free = ndi.distance_transform_edt(~m["free"], sampling=m["h"]).astype(np.float32)
        for name, hh in m["holes"].items():
            p = passage(m, hh["centre"], hh["axis"])
            if p is None:
                out["holes"][name] = dict(error="no enclosed bore found along the axis")
                continue
            a = frame(hh["axis"])[0]
            keep = 0.5 * p["bore_inner"]["long"] + 2.5
            p["sheet"] = side_of_sheet(m, np.array(p["inner_point"]), keep, np.asarray(hh["centre"]), a)
            ip = tuple(np.round((np.array(p["inner_point"]) - m["origin"]) / m["h"]).astype(int))
            p["nearest_free_wall_mm"] = round(float(D_free[ip]), 2)                  # any direction, from the bore's centre at the inner end
            p["study"] = dict(d_eq=round(hh["d_eq"], 2), A_min=round(hh["A"], 1), t=round(hh["t"], 2), t_range=[round(x, 2) for x in hh["t_range"]],
                              z_in=round(hh["z_in"], 2), z_out=round(hh["z_out"], 2), to_wall=round(hh["dist_to_internal_wall"], 1))
            spread = p["bore_median_area"] / p["bore_min"]["area"]
            p["kind"] = ("tube" if p["length"] >= 5.5 and spread <= 1.2 else "duct" if p["inside_chamber"] >= 2.0 and spread > 1.2
                         else "hole into a recess" if spread > 1.2 else "plain hole")
            p["is_tube"] = p["kind"] == "tube"
            p["bore_d"] = round(float(2.0 * np.sqrt(p["bore_median_area"] / np.pi)), 2)
            p["solid_round_bore"] = round(p["outer_end"] - p["free_from"], 2)           # shell (or boss) the bore crosses before it stands free
            out["holes"][name] = p
        if model == "oot":
            geo, at = geodesic(m)
            for name in ("R_thumb", "L_thumb"):
                p, hh = out["holes"][name], m["holes"][name]
                a, u, v = frame(hh["axis"])
                c = np.asarray(hh["centre"])
                mid = 0.5 * (p["inner_skin"] + p["inner_end"])
                r_out = 0.5 * p["bore_inner"]["long"] + 3.0
                p["air_path_from_window_mm"] = dict(
                    inside_passage=at(c + mid * a), just_beyond_inner_end=at(c + (p["inner_end"] - 1.5) * a),
                    outside_passage_same_depth={f"{'+-'[sgn < 0]}{wn}": at(c + mid * a + sgn * r_out * w) for wn, w in (("u", u), ("v", v)) for sgn in (1, -1)},
                    straight_line=round(float(np.linalg.norm(c + mid * a - m["window"])), 1),
                    u=[round(float(x), 2) for x in u], v=[round(float(x), 2) for x in v])
                p["wall_reach"] = wall_reach(m, c, hh["axis"], p["rows"])
                ap = p["air_path_from_window_mm"]
                beside = min(x for x in ap["outside_passage_same_depth"].values() if x is not None)
                # the passage wall is under 1 mm thick: 15 mm more path inside than beside it means the wall parts two compartments
                p["separated_from_window_air"] = bool(ap["inside_passage"] - beside >= 15.0)
                picture(m, c, hh["axis"], OUT / f"oot_{name}_cuts.png", geo=geo)
            # the ray probes just outside the left thumb's bore (the study's chimney method, here on the voxels)
            hh = m["holes"]["L_thumb"]
            a, u, v = frame(hh["axis"])
            c = np.asarray(hh["centre"])
            r = 0.5 * hh["d_eq"] + 0.35
            probes = []
            for th in np.arange(0, 360, 15):
                w = np.cos(np.radians(th)) * u + np.sin(np.radians(th)) * v
                tt = np.arange(4.0, -30.0, -0.05)
                lab = sample(m["L"], c + r * w + tt[:, None] * a, m["origin"], m["h"])
                solid = (lab == SHELL) | (lab == WALL)
                lip = sample((m["free"] | m["tube"]).view(np.uint8), c + r * w + tt[:, None] * a, m["origin"], m["h"]).astype(bool)
                i = np.flatnonzero(solid)
                if not len(i) or tt[i[0]] < -3.0:                  # no wall within 3 mm of the skin: the bore is open on this side
                    probes.append(dict(angle=int(th), toward=[round(float(x), 2) for x in w], open_side=True))
                    continue
                j = i[0]
                while j + 1 < len(tt) and solid[j + 1]:
                    j += 1
                run = slice(i[0], j + 1)
                probes.append(dict(angle=int(th), toward=[round(float(x), 2) for x in w], solid_from=round(float(tt[i[0]]), 2), solid_to=round(float(tt[j]), 2),
                                   length=round(float(tt[i[0]] - tt[j]), 2), of_it_shell=round(float((~lip[run]).sum() * 0.05), 2),
                                   of_it_inner_wall=round(float(lip[run].sum() * 0.05), 2)))
            out["L_thumb_probes"] = probes
        if model == "eclipse":
            picture(m, m["holes"]["sub_L"]["centre"], m["holes"]["sub_L"]["axis"], OUT / "eclipse_sub_L_cuts.png")
        res["models"][model] = out
    res["build_readings"] = build_readings(res)
    (OUT / "1a.json").write_text(json.dumps(res, indent=1, default=float) + "\n")
    (OUT / "1a.md").write_text(report(res))
    print((OUT / "1a.md").read_text())


def build_readings(res):
    """Dimensions a builder would copy for the right thumb through the floor, in the two readings of doc 15 section 3."""
    oot = res["models"]["oot"]
    p = oot["holes"]["R_thumb"]
    k = 0.94                                    # the study's network-fitted k_hole for the OoT (uncalibrated)
    duct = [r for r in p["rows"] if r["ring_free"] > 0.5]
    A_hole, d_hole, t_hole = p["study"]["A_min"], p["study"]["d_eq"], p["study"]["t"]
    A_duct = float(np.median([r["area"] for r in duct]))
    L_duct = p["inside_chamber"]
    G_hole = g_kernel(A_hole, t_hole, d_hole, k)
    G_both = 1.0 / (1.0 / G_hole + L_duct / A_duct)
    s = p["sheet"]
    return dict(
        through_floor=dict(
            what="a lens-shaped duct from the inner skin under the thumb hole, through the floor; its walls are the floor sheet",
            hole_in_shell=dict(d_eq=d_hole, area=A_hole, long=round(p["bore_min"]["long"], 1), short=round(p["bore_min"]["short"], 1), shell_t=t_hole),
            duct_length_inside_chamber=round(L_duct, 1), passage_length_rim_to_outlet=p["length"],
            duct_long=round(float(np.median([r["long"] for r in duct])), 1), duct_short=round(float(np.median([r["short"] for r in duct])), 1),
            duct_area=round(A_duct, 0), duct_wall=p["wall_median"], floor_thickness=oot["sheet_thickness_p50_mm"],
            gap_outlet_to_floor=("none: the duct's wall turns into the floor (outlet %.1f mm from a plane fitted to the floor near it)" % abs(s["point_mm"])) if s else None,
            outlet_side="finger side" if p["separated_from_window_air"] else "window side", outlet_to_opposite_wall=p["axis_to_opposite_wall"],
            G_kernel_hole_only=round(G_hole, 2), G_kernel_with_duct=round(G_both, 2)),
        floor_close_collar=dict(
            what="the study's alternative reading: a short collar (the shell), the floor about 4 mm inside it, air out on the window side",
            collar_length=t_hole, bore_d_eq=d_hole, bore_area=A_hole, collar_wall=t_hole, gap_to_floor=p["study"]["to_wall"],
            floor_thickness=oot["sheet_thickness_p50_mm"], outlet_side="window side"))


def side_cell(p):
    sh = p["sheet"]
    plane = "%s (%+.1f)" % (sh["point_side"], sh["point_mm"]) if sh else "no sheet near"
    if "separated_from_window_air" not in p:
        return plane
    return ("finger side by the air path" if p["separated_from_window_air"] else "window side by the air path") + f"; plane {plane}"


def report(res):
    rule = res["rule_TUBE_CLEAR_WALL_MM"]
    oot, ecl = res["models"]["oot"], res["models"]["eclipse"]
    R, Lt = oot["holes"]["R_thumb"], oot["holes"]["L_thumb"]
    tf, fc = res["build_readings"]["through_floor"], res["build_readings"]["floor_close_collar"]
    tubes = {n: p for n, p in ecl["holes"].items() if p.get("is_tube")}
    refused = [n for n, p in tubes.items() if p["axis_to_opposite_wall"] < rule]
    by_sheet = [n for n, p in tubes.items() if p["axis_to_free_wall"] is not None and p["axis_to_free_wall"] < rule]
    f1 = lambda x: "none" if x is None else f"{x:.1f}"
    W = []
    w = W.append
    w("# ECAN3 passages measured on the real meshes (doc 15 step 1a)\n")
    w("Written 2026-12-08 by `tools/ecan_tube_study.py 1a`. Geometry only, on the study's voxel grid (OoT 0.30 mm, Eclipse 0.33 mm), "
      "sliced every 0.25 mm along each hole's axis at 0.2 mm pixels. Lengths are ± about 0.3 to 0.5 mm. No pitch is computed here. "
      "Frame of the study: x along the body, y through it (finger face at −y on the OoT, +y on the Eclipse; the window and the thumbs on the other face), "
      "z up from the mouthpiece tip. \"Offset\" runs along the hole's axis: 0 at the study's hole centre, + outward.\n")
    w("*Corrected 2026-12-08 (task N2b), after a verifier measured the meshes at 0.12 mm:* the part of a tube that \"stands free\" and its wall "
      "are now read from the trailing slices whose wall is under 2 mm thick. Before, a side recess of chamber air (Eclipse sub_L) counted as free "
      "(3.4 mm, now 1.6) and the wall median took in slices inside the thick finger face (2.0 to 2.1 mm and \"11.3\", now about 1.0 to 1.3). "
      f"The right thumb's duct now reads {R['inside_chamber']:.1f} mm free instead of 9.9 (its top is a fillet over 2 mm thick). The verifier reads the duct wall at "
      "0.9 mm; these 0.30 mm voxels read 0.7. No conclusion changes.\n")
    ap = R["air_path_from_window_mm"]
    o = ap["outside_passage_same_depth"]
    w("## The answer in short\n")
    w(f"- **OoT right thumb: a duct through the floor.** The thumb hole (d_eq {tf['hole_in_shell']['d_eq']} mm, {tf['hole_in_shell']['area']:.0f} mm²) "
      f"opens into a lens-shaped duct {tf['duct_long']} × {tf['duct_short']} mm ({tf['duct_area']:.0f} mm², twice the hole). The duct's walls are the floor sheet, "
      f"{tf['duct_wall']} mm thick. It stands {tf['duct_length_inside_chamber']} mm into the chamber and ends where its wall turns into the floor. "
      f"Its air comes out on the **{tf['outlet_side']}**, {tf['outlet_to_opposite_wall']} mm short of the finger face. "
      "The study's 2.4 mm chimney is the shell only: its method stops where the bore widens past 1.6 × the narrowest section, and the duct is twice the hole.")
    w(f"- **OoT left thumb: not a tube, a hole through a wedge of thick shell.** The ring round its bore is closed for {Lt['length']:.1f} mm only. "
      "Mostly on the side toward the window the shell is about 7 mm thick, with a short inner lip of 1 to 2 mm; elsewhere it is 2 to 3 mm. "
      "The cuts show a rounded, thickened inner rim round the hole, deep on the window side and absent toward the mouthpiece. "
      "That spread, read by probe rays, is the study's 1.5 to 14.5 mm chimney.")
    w(f"- **Eclipse: {len(tubes)} tubes**, {', '.join(tubes)}. Bores {min(t['bore_d'] for t in tubes.values()):.1f} to {max(t['bore_d'] for t in tubes.values()):.1f} mm, "
      f"{min(t['length'] for t in tubes.values()):.1f} to {max(t['length'] for t in tubes.values()):.1f} mm from rim to inner end. Most of that length is a thick finger "
      f"face (about {np.median([t['solid_round_bore'] for t in tubes.values()]):.0f} mm of solid); only {min(t['inside_chamber'] for t in tubes.values()):.1f} to "
      f"{max(t['inside_chamber'] for t in tubes.values()):.1f} mm stands free in the chamber. "
      + (f"{len(by_sheet)} of them end {min(tubes[n]['axis_to_free_wall'] for n in by_sheet):.1f} to {max(tubes[n]['axis_to_free_wall'] for n in by_sheet):.1f} mm short of the sheet." if by_sheet else ""))
    w(f"- **Would our {rule:g} mm rule refuse what the Eclipse does? As our check is coded: {'yes' if refused else 'no'}.** It measures to the outer chamber wall, "
      f"and every Eclipse tube ends {min(p['axis_to_opposite_wall'] for p in tubes.values()):.1f} mm or more from it. "
      f"**If the sheet counted as the wall: yes, for {len(by_sheet)} of {len(tubes)}** ({', '.join(by_sheet) or 'none'}).\n")
    for model, title in (("oot", "OoT"), ("eclipse", "Eclipse")):
        w(f"## {title}: every hole\n")
        w("Kind: *tube* = a constant bore 5.5 mm or longer; *duct* = a passage wider than its hole standing 2 mm or more into the chamber; "
          "*hole into a recess* = the bore widens into a pocket before the chamber; *plain hole* = the rest. "
          "Passage = rim to the inner end of the closed ring. Solid = shell or boss the bore crosses before chamber air surrounds it. "
          "Distances run from the bore's centre at the inner end: along the axis to the floor or sheet, and to the opposite wall "
          "(our rule's ray: shell, or outside air through another hole); \"nearest sheet\" in any direction. Side: of a plane fitted to the floor or sheet near the inner end.\n")
        w("| Hole | kind | passage | solid | inside chamber | narrowest bore: long × short, area (study A_min) | at inner end | tube wall | to floor/sheet | nearest sheet | to opposite wall | side |")
        w("|---|---|---:|---:|---:|---|---|---:|---:|---:|---:|---|")
        for n, p in res["models"][model]["holes"].items():
            if "error" in p:
                w(f"| {n} | {p['error']} |")
                continue
            b, bi, sh = p["bore_min"], p["bore_inner"], p["sheet"]
            w(f"| {n} | {p['kind']} | {p['length']:.1f} | {p['solid_round_bore']:.1f} | {p['inside_chamber']:.1f} | {b['long']:.1f} × {b['short']:.1f}, {b['area']:.0f} ({p['study']['A_min']:.0f}) | "
              f"{bi['long']:.1f} × {bi['short']:.1f}, {bi['area']:.0f} | {f1(p['wall_median']) if p['kind'] in ('tube', 'duct') else '-'} | {f1(p['axis_to_free_wall'])} | "
              f"{p['nearest_free_wall_mm']:.1f} | {f1(p['axis_to_opposite_wall'])} | {side_cell(p)} |")
        w("")
    w("## 1. OoT right thumb\n")
    w("Slices across the axis, every 1 mm (every 0.25 mm in 1a.json):\n")
    w("| offset mm | bore long × short mm | area mm² | ring that is floor sheet | chamber air round it |")
    w("|---:|---|---:|---:|---:|")
    for r in R["rows"][::4]:
        w(f"| {r['off']:+.1f} | {r['long']:.1f} × {r['short']:.1f} | {r['area']:.0f} | {100 * r['ring_free']:.0f}% | {100 * r['chamber_around']:.0f}% |")
    sh = R["sheet"]
    w(f"\n- The ring round the axis is closed from offset {R['outer_end']:+.1f} (outer rim) to {R['inner_end']:+.1f}: {R['length']:.1f} mm. "
      f"Chamber air surrounds it from {R['inner_skin']:+.1f}; its wall is under 2 mm thick from {R['free_from']:+.1f}, so {R['inside_chamber']:.1f} mm of it is a duct standing free in the chamber. "
      "From about 3 mm inside the skin, three quarters or more of the ring is floor sheet; the rest is where the lens's lower tip runs along the shell.")
    wr = R["wall_reach"]
    w(f"- The outlet is cut on a slant. The duct's wall reaches offset {wr['-u']} on the bulb side (−u), where it turns into the floor; {wr['+v']} on the "
      f"bottom side (+v), where the lens's tip runs along the shell; {wr['+u']} on the tail side (+u) and {wr['-v']} on the top side (−v). "
      f"So the duct is closed all round for {R['inside_chamber']:.1f} mm, and its outlet faces the finger face, tilted toward the tail and the top. "
      f"(Directions: u = {ap['u']}, v = {ap['v']} in the study frame.)")
    w(f"- **Side of the floor, by the air path from the window** (coarse voxel path, ±10%): {ap['inside_passage']} mm to the middle of the duct and "
      f"{ap['just_beyond_inner_end']} mm to just past its outlet. Just outside the duct at the same depth, behind its {tf['duct_wall']} mm wall: "
      f"{o['-u']} mm on the bulb side (−u), {o['+u']} mm on the tail side (+u), {o['-v']} mm above (−v), {o['+v'] if o['+v'] is not None else 'shell, no air'} below (+v). Straight line {ap['straight_line']} mm. "
      + ("A wall under 1 mm thick parts paths that differ by 15 mm or more: **the duct's air is not the window's air**. It joins the compartment the window "
         "reaches only round the floor's free edge, the one the right-hand finger holes open into (the study's air paths for R_index and R_middle: 60 and 66 mm)."
         if R["separated_from_window_air"] else "The paths do not differ by more than 15 mm: the duct is not separated from the window's air."))
    w(f"- A plane fitted to the floor within 22 mm of the outlet (leaving out the duct's own walls) puts the outlet {sh['point_mm']:+.1f} mm from it "
      f"(window {sh['window_mm']:+.1f}, finger holes {sh['fingers_mm']:+.1f}; floor rms {sh['plane_rms_mm']} mm about the plane). So the outlet is at the floor's level: "
      "the duct ends where its wall becomes the floor. The plane alone cannot tell the side; the air path can.")
    w("- Picture `oot_R_thumb_cuts.png`: top row, two cuts through the axis (outside at the top; grey shell, red free walls (floor), orange tube walls, blue chamber air). "
      "Bottom row, the same cuts with the air shaded by its path from the window (dark near, light far): the pocket between floor and back shell on the bulb side is dark "
      "(the window's), the duct and the space it opens into are light.")
    w(f"\n**Which reading the mesh shows: the duct through the floor (reading A).** It is not a floor brought close with a short collar. "
      f"The study's \"to wall 4.1 mm\" is from the hole's contact patch to the duct's own wall (the floor sheet turned up to the shell), not to a floor across the hole. "
      "Confidence: high on the shape (every slice from the skin to the outlet is closed by a wall of two voxels or more; the cuts show it); ±0.5 mm on the lengths; "
      f"the side rests on the air-path test: {R['air_path_from_window_mm']['inside_passage'] - R['air_path_from_window_mm']['outside_passage_same_depth']['-u']:.0f} mm "
      f"more path inside the duct than just behind its {tf['duct_wall']} mm bulb-side wall.\n")
    w("## 2. OoT left thumb\n")
    ap = Lt["air_path_from_window_mm"]
    w(f"The ring round its bore is closed from {Lt['outer_end']:+.1f} to {Lt['inner_end']:+.1f} ({Lt['length']:.1f} mm), widening from "
      f"{Lt['bore_min']['area']:.0f} to {Lt['bore_inner']['area']:.0f} mm² ({Lt['bore_inner']['long']:.1f} × {Lt['bore_inner']['short']:.1f} mm). "
      f"Air path from the window {ap['inside_passage']} mm to the bore, {', '.join(str(x) for x in ap['outside_passage_same_depth'].values() if x is not None)} mm round it: "
      + ("no wall parts it from the window's air (it is in the window's back pocket, as the study says)." if not Lt["separated_from_window_air"] else "a wall parts it from the window's air.")
      + " Probes 0.35 mm outside the bore, parallel to the axis (the study's chimney method), solid run from the outer skin inward:\n")
    w("| angle ° | probe direction (x, y, z) | solid from → to (offset mm) | length mm | of it shell | of it inner lip (wall) |")
    w("|---:|---|---|---:|---:|---:|")
    for q in oot["L_thumb_probes"]:
        if q.get("open_side"):
            w(f"| {q['angle']} | {q['toward']} | inside the bore: the lens is longer than the probe circle this way | - | | |")
        else:
            w(f"| {q['angle']} | {q['toward']} | {q['solid_from']:+.2f} → {q['solid_to']:+.2f} | {q['length']:.2f} | {q['of_it_shell']:.2f} | {q['of_it_inner_wall']:.2f} |")
    long_ = [q for q in oot["L_thumb_probes"] if (q.get("length") or 0) > 5]
    short_ = [q for q in oot["L_thumb_probes"] if q.get("length") and q["length"] <= 5]
    w(f"\nOn {len(long_)} of {len(oot['L_thumb_probes'])} probe directions the solid runs past 5 mm (angles {', '.join(str(q['angle']) for q in long_)}; "
      "mostly toward +x, the window and the voicing, and two toward −x/+z): "
      f"there the shell is {min(q['of_it_shell'] for q in long_):.1f} to {max(q['of_it_shell'] for q in long_):.1f} mm thick, with an inner lip of "
      f"{min(q['of_it_inner_wall'] for q in long_):.1f} to {max(q['of_it_inner_wall'] for q in long_):.1f} mm. "
      f"Elsewhere it is {min(q['length'] for q in short_):.1f} to {max(q['length'] for q in short_):.1f} mm. "
      "So the left thumb is a hole drilled through a sloping, wedge-shaped part of the back shell: long on one side, short on the other. Not a slanted tube "
      "with its own wall. Picture: `oot_L_thumb_cuts.png`.\n" if long_ else "\n")
    w(f"## 3 and 4. Eclipse tubes, and our `TUBE_CLEAR_WALL_MM` ({rule:g} mm)\n")
    w("Our check (`ocarina_addon/checks_geo.py`, `tube_to_opposite_wall_mm`) casts a ray from a tube's inner end along the hole's axis and measures "
      "to the cavity loft, the outer chamber wall (its comment: \"against the cavity loft, not the finished body\"). It does not see an internal sheet. "
      "Not checked: whether one of our bodies with a sheet would add the sheet to that loft.\n")
    w("| Eclipse tube | bore d_eq mm | rim to inner end mm | of it in solid face / free in chamber | tube wall mm | inner end to sheet (axis) | nearest sheet | to opposite wall: what our rule compares | verdict as coded | if the sheet counted |")
    w("|---|---:|---:|---|---:|---:|---:|---:|---|---|")
    for n, p in tubes.items():
        fw, ow = p["axis_to_free_wall"], p["axis_to_opposite_wall"]
        w(f"| {n} | {p['bore_d']:.2f} | {p['length']:.1f} | {p['solid_round_bore']:.1f} / {p['inside_chamber']:.1f} | {f1(p['wall_median']) if p['inside_chamber'] >= 0.5 else '- (all in the face)'} | {f1(fw)} | {p['nearest_free_wall_mm']:.1f} | "
          f"{ow:.1f} | {'refused' if ow < rule else 'passes'} | {'refused' if fw is not None and fw < rule else 'passes (no sheet on the axis)' if fw is None else 'passes'} |")
    w(f"\n**As coded: {'yes, ' + ', '.join(refused) if refused else 'no'}.** **If the sheet counted as the opposite wall: yes, {', '.join(by_sheet) or 'none'}.** "
      "The front-channel tubes end 4 to 5 mm short of the sheet; ECAN3 did that on purpose and printed it. If a sheet is ever added to our check's loft, "
      "the rule needs a separate, smaller limit for a sheet (4 mm would pass all of the Eclipse's).")
    w("Bore d_eq here is from the median slice area along the tube; the study's mesh-measured d_eq is in its report. "
      "Tube wall: the solid's thickness round the free part, median over slices (where the tube runs in the thick face the solid is 5 mm or more, not counted).\n")
    w("## 5. For the build task: right thumb through the floor\n")
    w("| | A: duct through the floor (the OoT has this) | B: floor about 4 mm inside the hole, short collar (not on the mesh) |")
    w("|---|---|---|")
    h = tf["hole_in_shell"]
    w(f"| Hole in the shell | d_eq {h['d_eq']} mm, {h['area']:.0f} mm², {h['long']} × {h['short']} mm, through a {h['shell_t']} mm shell | the same |")
    w(f"| Passage length | {tf['passage_length_rim_to_outlet']} mm rim to outlet: shell, then {tf['duct_length_inside_chamber']} mm of duct | {fc['collar_length']} mm (the shell is the collar) |")
    w(f"| Bore | the hole, then the duct: lens {tf['duct_long']} × {tf['duct_short']} mm, {tf['duct_area']:.0f} mm² | the hole: d_eq {fc['bore_d_eq']} mm, {fc['bore_area']:.0f} mm² |")
    w(f"| Wall of the duct / collar | {tf['duct_wall']} mm measured (the floor sheet: {tf['floor_thickness']} mm by the study) | the shell, {fc['collar_wall']} mm |")
    w(f"| Gap to the floor | {tf['gap_outlet_to_floor']} | {fc['gap_to_floor']} mm |")
    w(f"| Floor thickness | {tf['floor_thickness']} mm | {fc['floor_thickness']} mm |")
    w(f"| Air comes out on | the {tf['outlet_side']}, {tf['outlet_to_opposite_wall']} mm from the finger face along the axis | the window side |")
    w(f"| Hole conductance, kernel arithmetic (k_hole 0.94, the study's fit; uncalibrated) | {tf['G_kernel_hole_only']} mm for the hole; {tf['G_kernel_with_duct']} mm with the duct in series | {tf['G_kernel_hole_only']} mm |")
    w("\n**The real instrument has reading A.** A builder copies: the thumb hole as it is; a lens duct about 21 × 17 mm inside, wall about 0.8 mm, "
      "from the inner skin to the floor (about 10 mm here, set by where the floor is); the floor joined to the duct on the window's side so that the "
      "window's air cannot reach the duct except round the floor's free edge; the outlet facing the finger face, about 12 mm clear of it. "
      "The duct's own inertance is about a third of the hole's, which is why the series figure drops by a quarter; that is plain arithmetic, not a fit, "
      "and the kernel would size the thumb hole larger for the same note (doc 15 step 2b's warning). Reading B's figures are the study's table values, "
      "kept so the two readings can be compared; nothing on the mesh shows it.\n")
    w("## Not measured, or unsure\n")
    w("- Lengths on 0.30 / 0.33 mm voxels: ±0.3 to 0.5 mm. Walls of 0.6 to 0.9 mm are two or three voxels; the duct wall (0.7 mm) reads a little under the study's sheet median (0.85 mm).")
    w("- The air-path lengths are on a 0.6 / 0.66 mm grid with 18-neighbour steps: ±10%. Only their differences are used.")
    w("- \"To opposite wall\" is along the axis only. Sideways an outlet may be closer to a curved wall.")
    w("- I did not check whether one of our sheet bodies puts the sheet into the loft that `TUBE_CLEAR_WALL_MM` measures against.")
    w("- The thumb order is the Taiwanese one (left thumb D6, right thumb E6; owner 2026-12-09). This step does not depend on it.")
    w("- No pitch was computed. Steps 1b and 1c are not done here.")
    return "\n".join(W) + "\n"


def self_check():
    """A synthetic box: shell, a sheet, and a tube of known length and bore from the top face inward. Asserts the
    passage walk finds them (2026-12-08)."""
    h = 0.25
    n = (161, 161, 161)                                   # 40 mm cube
    o = np.full(3, -20.0)
    x, y, z = np.meshgrid(*[o[i] + np.arange(n[i]) * h for i in range(3)], indexing="ij")
    L = np.zeros(n, np.uint8)
    L[(np.abs(x) < 18) & (np.abs(y) < 18) & (np.abs(z) < 18)] = SHELL
    L[(np.abs(x) < 16) & (np.abs(y) < 16) & (np.abs(z) < 16)] = CAV
    sheet = (np.abs(z + 4.0) < 0.5) & (L == CAV) & (np.abs(x) < 12)       # a sheet 1 mm thick at z = -4, free on two sides
    r = np.hypot(x, y)
    tube = (r >= 2.0) & (r < 3.0) & (z > 5.0) & (z < 16) & (L == CAV)     # tube wall 1 mm, from the skin (z 16) down to z 5
    bore = (r < 2.0) & (z > 5.0) & (L > 0)                                 # bore 4 mm, through shell and tube
    L[sheet | tube] = WALL
    L[bore & (z >= 16)] = 0                                                # the hole through the 2 mm shell
    m = dict(L=L, free=sheet, tube=tube, sheet=sheet, origin=o, h=h, holes={"f": dict(centre=[0, 0, -18], axis=[0, 0, -1])}, window=np.array([0, 10.0, 10]))
    p = passage(m, [0, 0, 18.0], [0, 0, 1.0])
    assert abs(p["inner_end"] - (5.0 - 18.0)) < 0.4, p["inner_end"]                       # inner end at z = 5
    assert abs(p["inside_chamber"] - 11.0) < 0.6, p["inside_chamber"]                     # 11 mm inside the chamber
    assert abs(p["bore_median_area"] - np.pi * 4) < 2.0, p["bore_median_area"]            # 4 mm bore, 12.6 mm2
    assert abs(p["wall_median"] - 1.0) < 0.35, p["wall_median"]
    assert abs(p["axis_to_free_wall"] - 8.5) < 0.4, p["axis_to_free_wall"]                # z 5 to the sheet's top at -3.5
    assert abs(p["axis_to_opposite_wall"] - 21.0) < 0.4, p["axis_to_opposite_wall"]       # z 5 to the far skin at -16
    s = side_of_sheet(m, np.array(p["inner_point"]), 4.0, np.zeros(3), np.array([0, 0, 1.0]))
    assert s and abs(abs(s["point_mm"]) - 9.0) < 0.4, s
    # 1b: the voxels inside the passage between two offsets (tube bore 4 mm from z 15 to z 6: 9 mm, 113 mm3)
    ax, ux, vx = frame([0, 0, 1.0])
    di = duct_interior(m, np.array([0, 0, 18.0]), ax, ux, vx, -12.0, -3.0, 4.0)
    assert abs(len(di) * h ** 3 / (np.pi * 4 * 9.0) - 1.0) < 0.15, len(di) * h ** 3
    # 1c: a plain bore through 1.6 mm with the conductance of a 4 mm bore 8 mm long
    d2 = plain_bore(np.pi * 4, 8.0, 4.0, 0.95, 1.6)
    assert abs(np.pi * d2 * d2 / 4 / (1.6 + 0.95 * d2) - np.pi * 4 / (8.0 + 0.95 * 4)) < 1e-9 and d2 < 4.0, d2
    print("self-check passed:", {k: p[k] for k in ("length", "inside_chamber", "bore_median_area", "wall_median", "axis_to_free_wall", "axis_to_opposite_wall")})


# --------------------------------------------------------------------------- step 1b: move the OoT right thumb's opening

REF_JSON = REPO / "addon_checks/chamber-experiments-2026-12-06/floor-equal-ecan-oot.json"
SHEET_NOTE = ("Every pitch figure here is the cell network's (the ECAN3 study's model that cuts the air into small cells). "
              "It is not calibrated against any recording; only differences between two bodies are read.")


def slice_region(m, c, a, u, v, off):
    """The enclosed air region round the axis in the slice at this offset (pixels of PIX mm), or None."""
    s = np.arange(-HALF, HALF + 1e-9, PIX)
    U, V = np.meshgrid(s, s, indexing="ij")
    lab = sample(m["L"], c + off * a + U[..., None] * u + V[..., None] * v, m["origin"], m["h"])
    open_ = (lab != SHELL) & (lab != WALL)
    k0 = len(s) // 2
    if not open_[k0, k0]:
        return None
    cl, _ = ndi.label(open_)
    reg = cl == cl[k0, k0]
    return None if (reg[0].any() or reg[-1].any() or reg[:, 0].any() or reg[:, -1].any()) else reg


def local_coords(m, c, a, u, v, radius, lo, hi):
    """Voxel indices within `radius` of the axis and offsets [lo, hi], with their (offset, u, v) coordinates."""
    ends = [c + lo * a, c + hi * a]
    bmin = np.maximum(np.floor((np.min(ends, 0) - radius - m["origin"]) / m["h"]).astype(int), 0)
    bmax = np.minimum(np.ceil((np.max(ends, 0) + radius - m["origin"]) / m["h"]).astype(int) + 1, m["L"].shape)
    idx = np.indices(tuple(bmax - bmin)).reshape(3, -1).T + bmin
    rel = m["origin"] + idx * m["h"] - c
    t, pu, pv = rel @ a, rel @ u, rel @ v
    keep = (t >= lo) & (t <= hi) & (np.hypot(pu, pv) <= radius)
    return idx[keep], t[keep], pu[keep], pv[keep]


def duct_interior(m, c, a, u, v, lo, hi, radius):
    """Chamber voxels inside the passage's enclosed region, offsets [lo, hi] (the slices of `passage`)."""
    idx, t, pu, pv = local_coords(m, c, a, u, v, radius, lo, hi)
    inside = np.zeros(len(idx), bool)
    k0 = int(round(HALF / PIX))
    for off in np.arange(hi, lo - 1e-9, -m["h"] / 2):
        sel = np.abs(t - off) <= m["h"] / 4 + 1e-9
        reg = slice_region(m, c, a, u, v, off)
        if reg is None or not sel.any():
            continue
        i = np.clip(np.round(pu[sel] / PIX).astype(int) + k0, 0, reg.shape[0] - 1)
        j = np.clip(np.round(pv[sel] / PIX).astype(int) + k0, 0, reg.shape[1] - 1)
        inside[np.flatnonzero(sel)] = reg[i, j]
    idx = idx[inside]
    return idx[m["L"][tuple(idx.T)] == CAV]


def moved_body(m, ref, p1a, geo_at):
    """The OoT right thumb opened to the window's side, duct sealed (2026-12-08):
    - the duct's top 3 mm under the skin becomes a plenum: its wall is opened (wall -> air) on the sides where the air
      behind it is the window's (air path at least 15 mm shorter than into the duct, the 1a criterion);
    - a cap 1 mm thick (air -> wall) closes the duct under the plenum, so the hole no longer reaches the finger side;
      the duct's air below the cap stays chamber air, open to the finger side as before (variant 'filled' fills it).
    The hole keeps its own bore and attachment rule (next to the bore's inner end): it now lands in the plenum."""
    hh = m["holes"]["R_thumb"]
    a, u, v = frame(hh["axis"])
    c = np.asarray(hh["centre"], float)
    skin, end = p1a["inner_skin"], p1a["inner_end"]
    long_ = max(r["long"] for r in p1a["rows"])
    inside_path = geo_at(c + 0.5 * (skin + end) * a)
    sectors = []
    for th in np.arange(0, 360, 15):
        w = np.cos(np.radians(th)) * u + np.sin(np.radians(th)) * v
        d = geo_at(c + (skin - 1.5) * a + (0.5 * long_ + 2.0) * w)
        if d is not None and d <= inside_path - 15.0:
            sectors.append(int(th))
    assert sectors, "no window-side air beside the duct"
    idx, t, pu, pv = local_coords(m, c, a, u, v, 0.5 * long_ + 2.5, skin - 3.0, skin)
    ang = np.degrees(np.arctan2(pv, pu)) % 360
    near = np.min(np.abs(((ang[:, None] - np.array(sectors)[None, :]) + 180) % 360 - 180), axis=1) <= 7.5
    lab = m["L"][tuple(idx.T)]
    opened = idx[near & (lab == WALL)]
    cap = duct_interior(m, c, a, u, v, skin - 4.0, skin - 3.0, 0.5 * long_ + 2.0)
    fill = duct_interior(m, c, a, u, v, end, skin - 3.0, 0.5 * long_ + 2.0)
    # variant 'open': the same sides opened over the duct's whole depth, the cap at the outlet instead: the duct's air
    # joins the window's pocket and the duct no longer leads to the finger side ("as if the duct were not there")
    idx2, t2, pu2, pv2 = local_coords(m, c, a, u, v, 0.5 * long_ + 2.5, end + 1.0, skin)
    ang2 = np.degrees(np.arctan2(pv2, pu2)) % 360
    near2 = np.min(np.abs(((ang2[:, None] - np.array(sectors)[None, :]) + 180) % 360 - 180), axis=1) <= 7.5
    opened_full = idx2[near2 & (m["L"][tuple(idx2.T)] == WALL)]
    cap_outlet = duct_interior(m, c, a, u, v, end, end + 1.0, 0.5 * long_ + 2.0)
    # N2b (2026-12-08): 'air_moved' opens the same sides in a band low in the duct (1.5 to 5.5 mm above the outlet) and caps
    # the outlet, keeping the plenum and its cap: the duct's air joins the window's pocket there, the hole still opens into the plenum
    idx3, t3, pu3, pv3 = local_coords(m, c, a, u, v, 0.5 * long_ + 2.5, end + 1.5, end + 5.5)
    ang3 = np.degrees(np.arctan2(pv3, pu3)) % 360
    near3 = np.min(np.abs(((ang3[:, None] - np.array(sectors)[None, :]) + 180) % 360 - 180), axis=1) <= 7.5
    opened_low = idx3[near3 & (m["L"][tuple(idx3.T)] == WALL)]
    # 'narrow_tube': the duct's air outside a circle of the thumb hole's bore is filled: a plain tube through the floor
    duct = duct_interior(m, c, a, u, v, end, skin, 0.5 * long_ + 2.0)
    rel = m["origin"] + duct * m["h"] - c
    rad = np.linalg.norm(rel - np.outer(rel @ a, a), axis=1)
    narrow_fill = duct[rad > 0.5 * hh["d_eq"]]
    moved = duct_interior(m, c, a, u, v, end + 1.0, skin - 4.0, 0.5 * long_ + 2.0)        # finger-side air in 'cap', window-side in 'open'
    return dict(sectors=sectors, opened=opened, cap=cap, fill=fill, inside_path=inside_path, opened_full=opened_full, cap_outlet=cap_outlet,
                opened_low=opened_low, narrow_fill=narrow_fill, moved_mm3=float(len(moved) * m["h"] ** 3))


def cell_sides(m, net):
    """+1 for a cell above the floor (the window's side), -1 below it (the finger side), 0 beyond the floor's footprint.
    The floor's height in each column (x, z) is the mean y of its voxels there."""
    S = m["sheet"]
    cnt = S.sum(axis=1)
    mid = np.einsum("ijk,j->ik", S.astype(np.float32), np.arange(S.shape[1], dtype=np.float32)) / np.maximum(cnt, 1)
    i = np.clip(np.round((net.X - m["origin"]) / m["h"]).astype(int), 0, np.array(S.shape) - 1)
    has = cnt[i[:, 0], i[:, 2]] > 0
    return np.where(has, np.sign(i[:, 1] - mid[i[:, 0], i[:, 2]]), 0).astype(int)


def shift_volume(m, net, to_window, to_finger):
    """Volume bookkeeping in the network (N2b, 2026-12-08): add to_window mm3 to the window-side cells and to_finger to the
    finger-side cells, each spread in proportion to the cells' volumes. shortcut: moves air without moving any wall, so it
    cannot say where the air sits on its side; use a mesh variant when one can be built (air_moved is the mesh twin of air_moved_book)."""
    side = cell_sides(m, net)
    for sg, dv in ((1, to_window), (-1, to_finger)):
        sel = side == sg
        net.V[sel] = net.V[sel] + dv * net.V[sel] / net.V[sel].sum()
    return dict(window_side_cm3=round(float(net.V[side == 1].sum()) / 1000, 2), finger_side_cm3=round(float(net.V[side == -1].sum()) / 1000, 2),
                beyond_floor_cm3=round(float(net.V[side == 0].sum()) / 1000, 2))


def body_variant(m, ref, add_air, add_wall):
    """cav_net and attachments for a floor-present body with voxels turned to air / to wall (bores as the reference)."""
    cav = m["cav"].copy()
    cav[tuple(add_air.T)] = True
    cav[tuple(add_wall.T)] = False
    cav_net = cav & ~ref["bores"]
    att = {n: attach_voxels(m, cav_net, ref["bore_idx"][n], n) for n in m["holes"]}
    return cav_net, att


def run_1b(cell):
    import time
    t0 = time.time()
    m = load("oot")
    ref = reference_case(m, cell, None)
    stored = json.loads(REF_JSON.read_text())
    key = f"ecan-oot cell {cell:g}"
    holes = m["holes"]
    order, notes = m["cfg"]["order"], m["cfg"]["notes"]
    net_p = build(m, ref["cav_net"], holes, ref["att"], cell)
    net_r = build(m, ref["cav_nw"], holes, ref["att_nw"], cell)
    k = stored[key]["k"] if key in stored else fit_k(m, net_p, holes)
    k_src = "stored reference" if key in stored else "fitted here by the study's rule (RMS over the scale, window refitted)"
    bp = play(m, net_p, holes, k)
    br = play(m, net_r, holes, k, Gw=bp["Gw"])
    step_before = cents(np.array(bp["f"]), np.array(br["f"]))
    repro = None
    if key in stored:
        repro = dict(stored=stored[key]["vs_removed"], max_abs_diff_cents=float(np.max(np.abs(step_before - np.array(stored[key]["vs_removed"])))),
                     stored_window_g=stored[key]["window_g"], window_g=bp["Gw"])
    # the move
    p1a = passage(m, holes["R_thumb"]["centre"], holes["R_thumb"]["axis"])
    geo, at = geodesic(m)
    mv = moved_body(m, ref, p1a, at)
    vv = m["h"] ** 3
    out = dict(cell_mm=cell, k_hole=k, k_source=k_src, cells=bp["cells"], notes=notes, opened_by=["-"] + order,
               reproduction=repro, before=dict(step_cents=step_before.tolist(), window_g=bp["Gw"], closed_modes=bp["closed_modes"],
                                                top_note_modes=bp["top_note_modes"], removed_closed_modes=br["closed_modes"]),
               move=dict(window_side_sectors_deg=mv["sectors"], air_path_into_duct_mm=mv["inside_path"],
                         wall_opened_mm3=round(len(mv["opened"]) * vv, 1), cap_mm3=round(len(mv["cap"]) * vv, 1),
                         duct_filled_mm3=round(len(mv["fill"]) * vv, 1), open_wall_opened_mm3=round(len(mv["opened_full"]) * vv, 1),
                         open_cap_at_outlet_mm3=round(len(mv["cap_outlet"]) * vv, 1),
                         opened_not_free_wall_mm3=round(float((~m["free"][tuple(mv["opened_full"].T)]).sum()) * vv, 1),
                         duct_air_moved_by_open_mm3=round(mv["moved_mm3"], 1), low_wall_opened_mm3=round(len(mv["opened_low"]) * vv, 1),
                         narrow_tube_fill_mm3=round(len(mv["narrow_fill"]) * vv, 1)), variants={})
    none = np.zeros((0, 3), int)
    dvm, dvn = mv["moved_mm3"], len(mv["narrow_fill"]) * vv
    hh_r = holes["R_thumb"]
    duct_mid = np.asarray(hh_r["centre"]) + 0.5 * (p1a["inner_skin"] + p1a["inner_end"]) * frame(hh_r["axis"])[0]
    for name, air, wall, shift in (("cap", mv["opened"], mv["cap"], None), ("open", mv["opened_full"], mv["cap_outlet"], None),
                                   ("filled", mv["opened"], np.vstack([mv["cap"], mv["fill"]]), None),
                                   ("air_moved", np.vstack([mv["opened"], mv["opened_low"]]), np.vstack([mv["cap"], mv["cap_outlet"]]), None),
                                   ("air_moved_book", mv["opened"], mv["cap"], (dvm, -dvm)),
                                   ("wide_air_stays", mv["opened_full"], mv["cap_outlet"], (-dvm, dvm)),
                                   ("narrow_tube", none, mv["narrow_fill"], None),
                                   ("narrow_tube_given_back", none, mv["narrow_fill"], (0.0, dvn))):
        cav_net, att = body_variant(m, ref, air, wall)
        # the hole now lands where? air path from the window to its attachment voxels, on the moved body
        Lm = m["L"].copy()
        Lm[tuple(air.T)] = CAV
        Lm[tuple(wall.T)] = WALL
        _, at_m = geodesic(dict(m, L=Lm))
        pts = m["origin"] + att["R_thumb"] * m["h"]
        land = [x for x in (at_m(q) for q in pts[:: max(1, len(pts) // 40)]) if x is not None]
        net_m = build(m, cav_net, holes, att, cell)
        sides = shift_volume(m, net_m, *(shift or (0.0, 0.0)))
        ap = play(m, net_m, holes, k)                                   # window re-set by the rule (lowest note exact)
        ar = play(m, net_r, holes, k, Gw=ap["Gw"])                       # the same floor-removed body as before
        a0 = play(m, net_m, holes, k, Gw=bp["Gw"])                       # window kept at the reference setting
        out["variants"][name] = dict(
            air_change_mm3=round((len(air) - len(wall)) * vv, 1), attach_air_path_mm=[min(land), float(np.median(land))] if land else None,
            step_cents=cents(np.array(ap["f"]), np.array(ar["f"])).tolist(), window_g=ap["Gw"],
            step_cents_window_kept=cents(np.array(a0["f"]), np.array(br["f"])).tolist(),
            closed_modes=ap["closed_modes"], top_note_modes=ap["top_note_modes"],
            duct_air_path_mm=at_m(duct_mid), shift_mm3=list(shift) if shift else None, sides_after=sides)
    # N2b: the two thumbs swapped in the order (2026-12-09: by name; they are no longer the last two), the reference bodies
    sw = list(order)
    i, j = sw.index("L_thumb"), sw.index("R_thumb")
    sw[i], sw[j] = sw[j], sw[i]
    m2 = dict(m, cfg=dict(m["cfg"], order=sw))
    bp2 = play(m2, net_p, holes, k)
    br2 = play(m2, net_r, holes, k, Gw=bp2["Gw"])
    out["thumb_order"] = dict(study=dict(order=order, step_cents=step_before.tolist()),
                              swapped=dict(order=sw, step_cents=cents(np.array(bp2["f"]), np.array(br2["f"])).tolist(),
                                           net_cents_vs_target=cents(np.array(bp2["f"]), np.array(bp2["targets"])).tolist()),
                              study_net_cents_vs_target=cents(np.array(bp["f"]), np.array(bp["targets"])).tolist())
    out["seconds"] = round(time.time() - t0, 1)
    path = OUT / "1b.json"
    allr = json.loads(path.read_text()) if path.exists() else dict(date="2026-12-08", note=SHEET_NOTE, cells={})
    allr["cells"][f"{cell:g}"] = out
    path.write_text(json.dumps(allr, indent=1, default=float) + "\n")
    (OUT / "1b.md").write_text(report_1b(allr))
    print((OUT / "1b.md").read_text())


def rthumb_note(C):
    """Index of the right thumb's step in a cell's step_cents (0 is A4, no hole). 2026-12-09: by name; it was the last
    note (F6) in the order of the study until its left-hand names were put right, the E6 step since."""
    k_ = next(iter(C))
    return C[k_]["thumb_order"]["study"]["order"].index("R_thumb") + 1 if "thumb_order" in C[k_] else -1


def reading_1b(C, keys):
    """N2b: what the right thumb's step on the real instrument comes from, as far as these runs tell (the numbers decide the wording)."""
    rt = rthumb_note(C)

    def mv(vn):
        return [C[k_]["variants"][vn]["step_cents"][rt] - C[k_]["before"]["step_cents"][rt] for k_ in keys]
    big = lambda x: min(abs(v) for v in x) >= 15
    side, air, wide, narrow = mv("cap"), mv("air_moved"), mv("wide_air_stays"), mv("narrow_tube_given_back")
    parts = []
    parts.append(f"the opening's side alone moves the right thumb's step by {', '.join(f'{v:+.0f}' for v in side)} cents")
    parts.append(f"the duct's air moved to the window's side (the hole unchanged) by {', '.join(f'{v:+.0f}' for v in air)}")
    parts.append(f"a wide space at the hole with the air left where it was by {', '.join(f'{v:+.0f}' for v in wide)}")
    parts.append(f"a narrow tube instead of the wide duct (volume given back) by {', '.join(f'{v:+.0f}' for v in narrow)}")
    # A positive move means the real instrument's feature (the one the variant removes) adds that much to the negative step.
    feats = (("the opening on the finger side", side), ("the duct's air on the finger side", air),
             ("the hole opening into a confined space (duct or plenum) rather than a wide one", wide), ("the wide lens duct rather than a narrow tube", narrow))
    adds = [f"{n} (at least {min(x):.0f} cents)" for n, x in feats if big(x) and min(x) > 0]
    against = [f"{n} (at least {-max(x):.0f} cents)" for n, x in feats if big(x) and max(x) < 0]
    small = [n for n, x in feats if not big(x)]
    mixed = [n for n, x in feats if big(x) and min(x) < 0 < max(x)]
    real = [C[k_]["before"]["step_cents"][rt] for k_ in keys]
    txt = (f"**Where the right thumb's step comes from, as far as these runs tell.** Against the real instrument's "
           f"{', '.join(f'{v:+.0f}' for v in real)} (cells " + ", ".join(k_ + " mm" for k_ in keys) + "): " + "; ".join(parts) + ". ")
    txt += "A positive move means the feature of the real instrument that the variant takes away adds that much to the negative step. "
    if adds:
        txt += "Adds 15 cents or more at both cell sizes: " + "; ".join(adds) + ". "
    else:
        txt += "No feature adds 15 cents or more at both cell sizes. "
    if against:
        txt += "Works the other way (taking it away makes the step more negative still): " + "; ".join(against) + ". "
    if small:
        txt += "Under 15 cents at one cell size or both: " + "; ".join(small) + ". "
    if mixed:
        txt += "Changes sign between the cell sizes: " + "; ".join(mixed) + ". "
    if not adds:          # 2026-12-09: said only when the numbers say it (it was said always)
        txt += "Most of the step stays with the body and its floor as a whole, not with the right thumb's passage. "
    txt += "Every figure is the uncalibrated network's."
    return txt


def report_1b(allr):
    C = allr["cells"]
    W = []
    w = W.append
    w("# OoT right thumb moved to the window's side (doc 15 step 1b)\n")
    w(f"Written 2026-12-08 by `tools/ecan_tube_study.py 1b`; rerun 2026-12-09 with the study's left-hand names put right (Taiwanese order). **{SHEET_NOTE}**\n")
    rt = rthumb_note(C)
    w("Each step is the note on the body with its floor minus the same body with its free walls (floor and duct walls) turned into air, "
      "in cents, as in doc 15 section 3 and `tools/chamber_floor_equal_analysis.py`. Window: fitted so the floor-present body plays A4 "
      "with every hole closed; the floor-removed body keeps that window.\n")
    for key in sorted(C, key=float, reverse=True):
        r = C[key]
        if r.get("reproduction"):
            rp = r["reproduction"]
            w(f"## Reproduction of the stored reference ({key} mm cells)\n")
            w(f"Code path unchanged (the study's bores, attachments and window rule; k_hole {r['k_hole']:.3f} from `{REF_JSON.relative_to(REPO)}`). "
              f"Largest difference from the stored steps: **{rp['max_abs_diff_cents']:.2f} cents**; window G {rp['window_g']:.3f} against {rp['stored_window_g']:.3f} stored.\n")
            w("| note | opens | stored | here |")
            w("|---|---|---:|---:|")
            for n, o, a, b in zip(r["notes"], r["opened_by"], rp["stored"], r["before"]["step_cents"]):
                w(f"| {n} | {o} | {a:+.1f} | {b:+.1f} |")
            w("")
    r0 = C[sorted(C, key=float, reverse=True)[0]]
    mv = r0["move"]
    w("## How the opening was moved\n")
    w(f"- **Opened to the window's side:** the duct's top 3 mm under the skin (offsets {''}from the inner skin down 3 mm) becomes a plenum. Its wall is turned into air "
      f"on the sides where the air behind it is the window's: an air path from the window at least 15 mm shorter than into the duct "
      f"(into the duct: {mv['air_path_into_duct_mm']} mm). Those sides, as angles round the axis (0° = u, toward the tail; 180° = the bulb): {mv['window_side_sectors_deg']}. "
      f"Wall turned into air: {mv['wall_opened_mm3']} mm³.")
    w(f"- **Lens sealed:** a cap 1 mm thick turns the duct's air just under the plenum into wall ({mv['cap_mm3']} mm³), so the hole no longer reaches the finger side. "
      f"The duct's air below the cap stays chamber air, a pocket open to the finger side as before. Variant *filled* also turns that air into wall "
      f"({mv['duct_filled_mm3']} mm³ more): a check on the volume, not the main result.")
    w(f"- **Variant *open*** (\"as if the duct were not there\"): the same sides of the duct's wall are opened over its whole depth "
      f"({mv['open_wall_opened_mm3']} mm³ of wall into air) and the cap sits at the outlet instead ({mv['open_cap_at_outlet_mm3']} mm³). "
      "The duct's air then belongs to the window's pocket and no longer leads to the finger side; the hole opens into that wide space instead of a 3 mm plenum.")
    w("- **The hole itself** keeps its bore, conductance and the study's attachment rule (cells next to the bore's inner end, spread 7 mm). It now lands in the plenum: "
      + "; ".join(f"{n}: air path from the window to its attachment {v['attach_air_path_mm'][0]:.0f} mm (median {v['attach_air_path_mm'][1]:.0f})" for n, v in r0["variants"].items() if v["attach_air_path_mm"])
      + f" (straight line about 36 mm; before the move about 60 mm).")
    w("- **Fair comparison:** the floor-removed body is the reference's own (removing the floor removes the duct and the cap with it), so only the floor-present body changes. "
      "The window is re-set by the same rule (A4 exact on the floor-present body); a second column keeps the reference's window instead.")
    w(f"- Air volume of the floor-present body: {', '.join(f'{n} {v['air_change_mm3']:+.0f} mm³' for n, v in r0['variants'].items())} (of about 63,400).\n")
    for key in sorted(C, key=float, reverse=True):
        r = C[key]
        V = r["variants"]
        w(f"## Steps per note, {key} mm cells ({r['cells']} cells, k_hole {r['k_hole']:.3f}: {r['k_source']})\n")
        w("| note | opens | before | after (cap) | change | after (cap), window kept | after (open) | change | after (filled) |")
        w("|---|---|---:|---:|---:|---:|---:|---:|---:|")
        for i, (n, o) in enumerate(zip(r["notes"], r["opened_by"])):
            b, a, op = r["before"]["step_cents"][i], V["cap"]["step_cents"][i], V["open"]["step_cents"][i]
            w(f"| {n} | {o} | {b:+.1f} | {a:+.1f} | {a - b:+.1f} | {V['cap']['step_cents_window_kept'][i]:+.1f} | {op:+.1f} | {op - b:+.1f} | {V['filled']['step_cents'][i]:+.1f} |")
        bm, am_ = r["before"], V["cap"]
        w(f"\nNext resonance, every hole closed (floor present): {bm['closed_modes'][1]:.0f} Hz before, {am_['closed_modes'][1]:.0f} Hz after "
          f"({am_['closed_modes'][1] / r['before']['closed_modes'][0] if False else am_['closed_modes'][1] / 1396.9:.2f} × F6). "
          f"With every hole open (F6): {bm['top_note_modes'][1]:.0f} Hz before, {am_['top_note_modes'][1]:.0f} Hz after. "
          f"Window G {bm['window_g']:.3f} before, {am_['window_g']:.3f} after the re-set.\n")
    # gate G1
    keys = sorted(C, key=float, reverse=True)
    w("## Gate G1\n")
    w("| cells | variant | R_thumb step before | after | moved by | median move of the other notes | moved by, less that median |")
    w("|---|---|---:|---:|---:|---:|---:|")
    for vn in ("cap", "open"):
        for k_ in keys:
            sb, sa = np.array(C[k_]["before"]["step_cents"]), np.array(C[k_]["variants"][vn]["step_cents"])
            med = float(np.median(np.delete(sa - sb, rt)))
            w(f"| {k_} mm | {vn} | {sb[rt]:+.1f} | {sa[rt]:+.1f} | {sa[rt] - sb[rt]:+.1f} | {med:+.1f} | {sa[rt] - sb[rt] - med:+.1f} |")
    mv_ = {(vn, k_): C[k_]["variants"][vn]["step_cents"][rt] - C[k_]["before"]["step_cents"][rt] for vn in ("cap", "open") for k_ in keys}
    if len(keys) >= 2:
        spread = max(abs(mv_[(vn, keys[0])] - mv_[(vn, keys[1])]) for vn in ("cap", "open"))
        bands = {("passage" if x >= 50 else "body" if abs(x) < 25 else "mid") for x in mv_.values()}
        if spread > 15:
            verdict = f"**unsettled**: the two cell sizes differ by {spread:.1f} cents (more than 15)"
        elif len(bands) > 1:
            verdict = "**unsettled**: the two ways of moving the opening disagree (see the lines below)"
        elif all(x >= 50 for x in mv_.values()):
            verdict = "**the passage is the lever** (it moves 50 cents or more at both cell sizes)"
        elif all(abs(x) < 25 for x in mv_.values()):
            verdict = "**the body is the lever** (it moves less than 25 cents at both cell sizes)"
        else:
            verdict = "**unsettled** (between 25 and 50 cents)"
        w(f"\nBoth variants and both cell sizes are judged together; the cell sizes differ by at most {spread:.1f} cents on the move. G1: {verdict}. Rule: 50 cents or more at both sizes = the passage is the lever; "
          "under 25 = the body is the lever; otherwise, or sizes more than 15 cents apart = unsettled. The gate reads the raw move (column 5). "
          "Our body at 63.8 cm³ steps +18 cents at E6 (R_thumb) by the same analysis.\n")
        for vn in ("cap", "open"):
            x = [mv_[(vn, k_)] for k_ in keys]
            w(f"- *{vn}* alone: " + ("the passage is the lever" if all(v >= 50 for v in x) else "the body is the lever" if all(abs(v) < 25 for v in x) else "unsettled")
              + f" ({', '.join(f'{v:+.1f}' for v in x)} cents at {', '.join(k_ + ' mm' for k_ in keys)}).")
        r0m = C[keys[0]]["move"]
        oth = float(np.median((np.array(C[keys[0]]["variants"]["open"]["step_cents"]) - np.array(C[keys[0]]["before"]["step_cents"]))[:-1]))
        w("\n**What the two variants say together.** Moving only the place where the hole opens (*cap*: the hole now opens to the window's side, "
          f"the duct's air stays on the finger side) changes the right thumb's step by {max(abs(mv_[('cap', k_)]) for k_ in keys):.0f} cents at most. "
          f"*open* changes two things at once: about {r0m.get('duct_air_moved_by_open_mm3', r0m['cap_mm3'] + r0m['duct_filled_mm3']) / 1000:.1f} cm³ of the duct's air changes sides (finger side to the window's pocket), "
          f"and the hole opens into a wide space instead of a 3 mm plenum. It raises the right thumb's step by {mv_[('open', keys[0])]:.0f} cents and moves the other notes by {oth:+.0f} (median). "
          + ("The next section separates the two (N2b). " if all("air_moved" in C[k_]["variants"] for k_ in keys) else "The network cannot tell those two apart here. ")
          # 2026-12-09: these two sentences follow the numbers (they were fixed text, true of the old order only)
          + ("What it does say: the path the thumb's air takes, alone, is not the lever. " if max(abs(mv_[("cap", k_)]) for k_ in keys) < 25 else "")
          + (f"The gate as written reads unsettled, because {' and '.join(sorted({f'*{vn}*' for (vn, _), x in mv_.items() if 25 <= abs(x) < 50}))} "
             "lands between 25 and 50.\n" if any(25 <= abs(x) < 50 for x in mv_.values()) else "\n"))
    else:
        w("\nOnly one cell size so far: G1 waits for the second.\n")
    # N2b: separating what 'open' changes, and the narrow tube
    if all("air_moved" in C[k_]["variants"] for k_ in keys):
        mv0 = C[keys[0]]["move"]
        what = {"cap": f"opening moved to the window's side (3 mm plenum); duct air stays on the finger side",
                "open": "opening moved, wide space at the hole, and the duct's air moved to the window's side",
                "air_moved": f"as cap, plus the duct's air ({mv0['duct_air_moved_by_open_mm3'] / 1000:.1f} cm³) joined to the window's pocket through a window low in the duct "
                             f"({mv0['low_wall_opened_mm3']:.0f} mm³ of wall opened), outlet capped; the hole still opens into the small plenum",
                "air_moved_book": "as cap, with the same volume moved from the finger side's cells to the window side's (bookkeeping, no wall moved): the twin of air_moved",
                "wide_air_stays": "as open (wide space at the hole), with the duct's volume given back from the window side's cells to the finger side's (bookkeeping)",
                "narrow_tube": f"no move: the lens duct becomes a plain tube of the thumb hole's bore through the floor, still to the finger side ({mv0['narrow_tube_fill_mm3'] / 1000:.1f} cm³ of duct air filled)",
                "narrow_tube_given_back": "as narrow_tube, with the filled volume given back to the finger side's cells (bookkeeping)",
                "filled": "as cap, with the duct below the cap filled (a volume check)"}
        w("## Separating what *open* changes (task N2b, 2026-12-08)\n")
        w("Bookkeeping variants move air between the cells above the floor (the window's side) and below it (the finger side), in proportion to the cells' "
          "volumes, without moving a wall; cells beyond the floor's footprint are left alone. *air_moved* is the mesh version of *air_moved_book*, "
          "so their agreement says how far the bookkeeping can be trusted.\n")
        w("| variant | what it changes | net air mm³ | air path into the duct mm | " + " | ".join(f"R_thumb step moved by, {k_} mm (others' median)" for k_ in keys) + " |")
        w("|---|---|---:|---:|" + "---:|" * len(keys))
        for vn in ("cap", "air_moved", "air_moved_book", "wide_air_stays", "open", "narrow_tube", "narrow_tube_given_back", "filled"):
            V0 = C[keys[0]]["variants"][vn]
            cellsx = []
            for k_ in keys:
                sb, sa = np.array(C[k_]["before"]["step_cents"]), np.array(C[k_]["variants"][vn]["step_cents"])
                cellsx.append(f"{sa[rt] - sb[rt]:+.1f} ({float(np.median(np.delete(sa - sb, rt))):+.1f})")
            net_air = V0["air_change_mm3"] + sum(V0["shift_mm3"] or [0.0])
            w(f"| {vn} | {what[vn]} | {round(net_air):+d} | {V0['duct_air_path_mm'] if V0['duct_air_path_mm'] is not None else 'filled'} | " + " | ".join(cellsx) + " |")
        w("\nAir path into the duct: from the window to the middle of the old duct, on that body (60.6 mm on the real one; about 40 means the window's pocket).\n")
        w("Full per-note steps of every variant are in 1b.json.\n")
        w(reading_1b(C, keys) + "\n")
    if all("thumb_order" in C[k_] for k_ in keys):
        w("## The thumb order (task N2b)\n")
        T0 = C[keys[0]]["thumb_order"]
        a, b = sorted(T0["study"]["order"].index(n) + 1 for n in ("L_thumb", "R_thumb"))    # note indices of the two thumb steps
        na, nb = C[keys[0]]["notes"][a], C[keys[0]]["notes"][b]
        w(f"The reference order (models.toml) opens {T0['study']['order'][a - 1]} at {na} and {T0['study']['order'][b - 1]} at {nb}. Here the reference analysis "
          "runs once more with the two thumbs swapped, same bodies, same k_hole, window re-set by the same rule. Steps: floor present minus floor removed.\n")
        w(f"| cells | order | {na} opens | {na} step | {nb} opens | {nb} step | network RMS miss of the scale, cents |")
        w("|---|---|---|---:|---|---:|---:|")
        for k_ in keys:
            T = C[k_]["thumb_order"]
            for lab_, o, st, nt in (("reference", T["study"]["order"], T["study"]["step_cents"], T["study_net_cents_vs_target"]),
                                   ("swapped", T["swapped"]["order"], T["swapped"]["step_cents"], T["swapped"]["net_cents_vs_target"])):
                w(f"| {k_} mm | {lab_} | {o[a - 1]} | {st[a]:+.1f} | {o[b - 1]} | {st[b]:+.1f} | {float(np.sqrt(np.mean(np.array(nt) ** 2))):.1f} |")
        w("\nThe RMS column is the network against the target scale at the stored k_hole, a weak hint only of which order the instrument plays: "
          "the network misses by about 20 cents RMS anyway. Doc 15 section 3 compares holes by name, so it depends on the order through which "
          "note each thumb's step is read at.\n")
    w("## Not checked, or unsure\n")
    if all("air_moved" in C[k_]["variants"] for k_ in keys):
        w("- The bookkeeping variants spread a volume over many cells in proportion to their size; the real air would sit in one place. "
          "*air_moved* against *air_moved_book* is the only check of that, and only for the duct's air.")
        w("- The wide-space effect runs through the network's attachment rule: the hole's air is spread over the cells within 7 mm (geodesic) of its inner end, "
          "and the kernel's end correction assumes a wide space. In a 3 mm plenum or a duct that spread is squeezed. How much of the wide-space effect is real "
          "and how much is that rule was not tested.")
    else:
        w("- Three ways of moving the opening were tried (*cap*, *open*, *filled*); they disagree, so the result depends on how the move is built. "
          "A variant that moves the duct's air without widening the room round the hole (or the reverse) would separate the two effects in *open*; not run.")
    if not all("thumb_order" in C[k_] for k_ in keys):
        w("- The thumb order is the Taiwanese one (left thumb D6, right thumb E6; owner 2026-12-09).")
    else:
        w("- The swapped run only shows how much depends on the thumb order. The swap re-used the k_hole fitted for the reference order.")
    w(f"- The floor-removed body is the reference's own; in *open*, {r0['move']['opened_not_free_wall_mm3']} mm³ of opened wall was joint solid (not free wall), "
      "which the reference's floor-removed body keeps as solid. Negligible against 63,400 mm³, but not exactly the same body.")
    w("- k_hole at 1.5 mm was fitted by the study's rule; it came out equal to the 2 mm value to three decimals.")
    w("- The network has no jet, no finger shading and no tone; it is a passive pitch reading only, not calibrated.")
    return "\n".join(W) + "\n"


# --------------------------------------------------------------------------- step 1c: each tube against a plain hole of the same conductance

# 2026-12-09: the Eclipse bulb-end tube hole is L_index (it was called L_pinky before the left-hand names were corrected).
TUBES = {"eclipse": ["L_index", "sub_L", "R_middle", "R_ring", "R_pinky", "sub_R"], "oot": ["L_thumb"]}


def plain_bore(A, t, d, k, t_plain):
    """Bore d' (mm) of a hole through t_plain with the same kernel conductance A / (t + k d)."""
    G = A / (t + k * d)
    return (G * k + np.sqrt((G * k) ** 2 + np.pi * G * t_plain)) / (np.pi / 2.0)


def counterbore(m, hh, p1a, t_plain):
    """Solid round the tube turned into air, so the hole goes through t_plain of shell at the same place (2026-12-08):
    radius = the tube's bore radius + 2 mm (the Eclipse's tube walls are 1.2 to 2.1 mm), from the tube's inner end up to
    t_plain under the outer rim; never a free wall (floor, sheet), and t_plain of shell is kept to the outside everywhere."""
    a, u, v = frame(hh["axis"])
    c = np.asarray(hh["centre"], float)
    r_cb = 0.5 * hh["d_eq"] + 2.0
    lo, hi = min(p1a["inner_end"], hh["z_in"]), hh["z_out"] - t_plain
    idx, t, pu, pv = local_coords(m, c, a, u, v, r_cb, lo, hi)
    L = m["L"]
    solid = ((L[tuple(idx.T)] == SHELL) | (L[tuple(idx.T)] == WALL)) & ~m["free"][tuple(idx.T)]
    idx = idx[solid]
    # distance to the outside air (not counting the hole's own bore): keep t_plain of shell
    pad = int(np.ceil((t_plain + 1.0) / m["h"]))
    b0 = np.maximum(idx.min(0) - pad, 0)
    b1 = np.minimum(idx.max(0) + pad + 1, L.shape)
    box = tuple(slice(x, y) for x, y in zip(b0, b1))
    ii = np.indices(tuple(b1 - b0)).reshape(3, -1).T + b0
    rel = m["origin"] + ii * m["h"] - c
    rad = np.linalg.norm(rel - np.outer(rel @ a, a), axis=1).reshape(tuple(b1 - b0))
    ext = (L[box] == 0) & (rad > 0.5 * hh["d_eq"] + 0.5)
    D = ndi.distance_transform_edt(~ext, sampling=m["h"])
    q = idx - b0
    return idx[D[tuple(q.T)] >= t_plain]


def plain_variant(m, ref, names, k, t_plain):
    """cav_net, attachments and hole set with the named tubes replaced by plain holes."""
    am = m["am"]
    g = am.vc.Grid(origin=m["origin"], h=m["h"], shape=m["L"].shape)
    cav = m["cav"].copy()
    holes = {n: dict(hh) for n, hh in m["holes"].items()}
    info = {}
    for n in names:
        hh = m["holes"][n]
        p1a = passage(m, hh["centre"], hh["axis"])
        cb = counterbore(m, hh, p1a, t_plain[n])
        cav[tuple(cb.T)] = True
        d2 = float(plain_bore(hh["A"], hh["t"], hh["d_eq"], k, t_plain[n]))
        holes[n] = dict(hh, A=np.pi * d2 * d2 / 4.0, t=t_plain[n], d_eq=d2, z_in=hh["z_out"] - t_plain[n])
        info[n] = dict(t_tube=hh["t"], d_tube=hh["d_eq"], t_plain=t_plain[n], d_plain=round(d2, 3),
                       G_kernel=round(hh["A"] / (hh["t"] + k * hh["d_eq"]), 4), G_plain=round(holes[n]["A"] / (t_plain[n] + k * d2), 4),
                       closed_chimney_tube_mm3=round(hh["A"] * hh["t"], 1), closed_chimney_plain_mm3=round(holes[n]["A"] * t_plain[n], 1),
                       counterbore_air_added_mm3=round(len(cb) * m["h"] ** 3, 1))
    bores, bore_idx = am.compute_bores(cav, g, holes)
    cav_net = cav & ~bores
    att = {n: attach_voxels(m, cav_net, bore_idx[n], n) for n in holes}
    return cav_net, att, holes, info


def run_1c(cell=2.0):
    res = dict(date="2026-12-08", note=SHEET_NOTE, cell_mm=cell, models={})
    stored = json.loads(REF_JSON.read_text())
    for model in ("eclipse", "oot"):
        m = load(model)
        ref = reference_case(m, cell, None)
        net = build(m, ref["cav_net"], m["holes"], ref["att"], cell)
        key = f"ecan-oot cell {cell:g}"
        k = stored[key]["k"] if model == "oot" and key in stored else fit_k(m, net, m["holes"])
        base = play(m, net, m["holes"], k)
        order, notes = m["cfg"]["order"], m["cfg"]["notes"]
        if model == "oot":
            r1a = json.loads((OUT / "1a.json").read_text())["models"]["oot"]
            short = [q["length"] for q in r1a["L_thumb_probes"] if q.get("length") and q["length"] <= 5]
            t_plain = {"L_thumb": round(float(np.median(short)), 2)}         # the left thumb's own thin side
        else:
            t_plain = {n: round(float(json.loads((STUDY / "output/eclipse/results.json").read_text())["volumes"]["shell_thickness_used_mm"]), 2)
                       for n in TUBES[model]}                                # the Eclipse's plain-hole chimney
        out = dict(k_hole=k, k_source="stored reference" if model == "oot" and key in stored else "fitted here by the study's rule",
                   notes=notes, opened_by=["-"] + order, tube_body=dict(window_g=base["Gw"], f=base["f"], closed_modes=base["closed_modes"]), holes={})
        cases = [[n] for n in TUBES[model]] + ([TUBES[model]] if len(TUBES[model]) > 1 else [])
        for names in cases:
            cav_net, att, holes, info = plain_variant(m, ref, names, k, t_plain)
            r = play(m, build(m, cav_net, holes, att, cell), holes, k)
            dc = cents(np.array(r["f"]), np.array(base["f"]))
            # the single-volume kernel's view of the same swap: V0 gains the counterbore air; an open hole takes A*t out of V0
            am, ok = m["am"], m["am"].ok
            V0 = json.loads((STUDY / "output" / model / "results.json").read_text())["volumes"]["V0_air_capped_at_outer_rims_mm3"]
            cc = ok.c_air(m["cfg"]["temp_c"]) * 1000.0
            def kern(hs, V):
                hk = {n: dict(A=hh["A"], t=hh["t"], G=ok.conductance(hh["A"], hh["t"], k)) for n, hh in hs.items()}
                return np.array(am.kernel_predict(V, V / ok.volume_for(1.0, base["targets"][0], cc), hk, order, cc))
            kc = cents(kern(holes, V0 + sum(i["counterbore_air_added_mm3"] for i in info.values())), kern(m["holes"], V0))
            rec = dict(info=info, cents_plain_minus_tube=dc.tolist(), kernel_cents_plain_minus_tube=kc.tolist(), window_g=r["Gw"], closed_modes=r["closed_modes"])
            if len(names) == 1:
                j = order.index(names[0]) + 1
                others = [i for i in range(len(notes)) if i != j]
                worst = max(others, key=lambda i: abs(dc[i]))
                rec.update(opening_note=notes[j], opening_note_cents=float(dc[j]), largest_other=notes[worst], largest_other_cents=float(dc[worst]),
                           kernel_opening_note_cents=float(kc[j]), kernel_largest_other_cents=float(kc[worst]))
                out["holes"][names[0]] = rec
            else:
                out["all_at_once"] = rec
            print(model, names, [round(x, 1) for x in dc], flush=True)
        res["models"][model] = out
        (OUT / "1c.json").write_text(json.dumps(res, indent=1, default=float) + "\n")
    (OUT / "1c.md").write_text(report_1c(res))
    print((OUT / "1c.md").read_text())


def report_1c(res):
    W = []
    w = W.append
    w("# Each tube against a plain hole of the same conductance (doc 15 step 1c)\n")
    w(f"Written 2026-12-08 by `tools/ecan_tube_study.py 1c`; rerun 2026-12-09 in the Taiwanese order; cells of {res['cell_mm']:g} mm. **{res['note']}**\n")
    w("**How a tube became a plain hole.** One hole at a time (then all six Eclipse tubes together):\n"
      "- the plain hole goes through the instrument's plain shell at the same place: the Eclipse's plain-hole chimney (1.6 mm, the study's), "
      "and for the OoT left thumb the thin side of its own rim (median of the 1a probes up to 5 mm);\n"
      "- its bore is set so its kernel conductance A / (t + k_hole·d) equals the tube's at the same k_hole;\n"
      "- the solid round the tube (radius = bore radius + 2 mm, from the tube's inner end up to the plain thickness under the rim) becomes chamber air, "
      "as the Eclipse's own plain holes sit in recesses; free walls (floor, sheet) are never touched and the plain thickness of shell is kept to the outside;\n"
      "- no double count: in the tube body the bore is carved out of the cells and its volume A·t is added back while the hole is closed. "
      "In the plain body the old bore and the tube's plastic are cells (counted once, as air), and only the plain chimney A'·t' is carved and added back;\n"
      "- the window is re-set by the study's rule (the lowest note exact) for every body, so a uniform volume change is absorbed.\n")
    gate = []
    for model, title in (("eclipse", "Eclipse"), ("oot", "OoT")):
        M = res["models"][model]
        w(f"## {title} (k_hole {M['k_hole']:.3f}, {M['k_source']})\n")
        w("| hole | tube: t × d mm | plain: t × d mm | conductance mm | closed chimney tube / plain mm³ | air added mm³ | note that opens it: cents | largest other: note, cents | single-volume kernel, same two notes |")
        w("|---|---|---|---:|---|---:|---:|---|---|")
        for n, r in M["holes"].items():
            i = r["info"][n]
            w(f"| {n} | {i['t_tube']:.2f} × {i['d_tube']:.2f} | {i['t_plain']:.2f} × {i['d_plain']:.2f} | {i['G_kernel']:.3f} | {i['closed_chimney_tube_mm3']:.0f} / {i['closed_chimney_plain_mm3']:.0f} | "
              f"{i['counterbore_air_added_mm3']:.0f} | {r['opening_note']}: {r['opening_note_cents']:+.1f} | {r['largest_other']}: {r['largest_other_cents']:+.1f} | "
              f"{r['kernel_opening_note_cents']:+.1f}, {r['kernel_largest_other_cents']:+.1f} |")
            if abs(r["opening_note_cents"]) > 10 or abs(r["largest_other_cents"]) > 10:
                gate.append(f"{title} {n}")
        if "all_at_once" in M:
            dc = M["all_at_once"]["cents_plain_minus_tube"]
            w(f"\nAll {len(M['holes'])} together, plain minus tube, per note (network): " + ", ".join(f"{n} {x:+.1f}" for n, x in zip(M["notes"], dc)) + ".")
            w("Single-volume kernel, the same swap: " + ", ".join(f"{n} {x:+.1f}" for n, x in zip(M["notes"], M["all_at_once"]["kernel_cents_plain_minus_tube"])) + ".")
        w("")
    w("## Gate G2\n")
    w("**" + ("A few cents only on every hole" if not gate else "More than 10 cents on these holes: " + ", ".join(gate)) + "** (threshold: 10 cents on the note that opens the hole or on any other note).\n")
    w("Read: at equal conductance the swap changes only volumes and the place the hole attaches. The plain body has more air: the recess, and, "
      "once the hole is open, the tube's bore (A·t) that the kernel takes out of the chamber for an open hole while a plain hole takes out only A'·t'. "
      "The single-volume kernel column shows how much of the network's figure is that volume bookkeeping alone; the rest is the network's own "
      "(where the hole attaches, the de-embedding). Every change is flat (plain flatter), and it carries on to every later note because the hole stays open. "
      "A builder who swaps a tube for a plain hole re-sizes the hole against the new volume anyway; the gate reads the raw swap. Tone and the real print are not in it.\n")
    w("## Not checked, or unsure\n")
    w("- The counterbore radius (bore + 2 mm) is a choice; a wider recess adds more air, which the window re-set mostly absorbs.")
    w("- The plain thickness for the OoT left thumb is read from the voxel probes (±0.3 mm).")
    w("- The Eclipse's k_hole was fitted here at these cells, not taken from a stored run.")
    return "\n".join(W) + "\n"


if __name__ == "__main__":
    arg = sys.argv[1] if len(sys.argv) > 1 else ""
    if arg == "1a":
        run_1a()
    elif arg == "1b":
        run_1b(float(sys.argv[2]) if len(sys.argv) > 2 else 2.0)
    elif arg == "1c":
        run_1c()
    elif arg == "--self-check":
        self_check()
    else:
        sys.exit(__doc__)
