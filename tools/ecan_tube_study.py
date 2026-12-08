"""The passages (tubes, ducts, collars) of the two ECAN3 instruments, measured on the real meshes (docs/15 step 1, 2026-12-08).

    .venv/bin/python tools/ecan_tube_study.py 1a            # measure the passages; writes 1a.md, 1a.json, pictures
    .venv/bin/python tools/ecan_tube_study.py --self-check  # a synthetic tube of known length and bore

Writes into addon_out/night-2026-12-08/ecan-tube-study/. The study's stage 2 runs from a scratch copy of its stage 1
(as tools/chamber_floor_equal_analysis.py does): nothing in Analizes_ocarinas/ is written. 1a reads the study's
output/<model>/stage1.npz (git-ignored, made by its stage 1), results.json and free_walls.json; not the STL files.
Frame of the study: x body length, y thickness (between the two playing faces), z height above the mouthpiece tip.
Everything in 1a is geometry on the voxel grid (0.30 mm OoT, 0.33 mm Eclipse); no pitch is computed.
Steps 1b and 1c of doc 15 will be added here as further subcommands.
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
    return dict(model=model, L=r["L"], free=r["walls"], tube=r["tubes"], sheet=sheet, origin=np.asarray(g.origin, float), h=float(g.h),
                holes=r["holes"], window=np.asarray(r["window"], float), sheet_thick_p50=walls_study[0]["thickness_mm_p10_50_90"][1])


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
    tube_rows = [r for r in rows if r["ring_free"] > 0.5]
    return dict(outer_end=round(float(start), 2), inner_end=round(float(end), 2), length=round(float(start - end), 2),
                inner_skin=round(float(skin), 2), inside_chamber=round(float(skin - end), 2),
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
            p["solid_round_bore"] = round(p["outer_end"] - p["inner_skin"], 2)          # shell (or boss) the bore crosses before the chamber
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
    L_duct = p["inner_skin"] - p["inner_end"]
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
      f"Chamber air surrounds it from {R['inner_skin']:+.1f}, so {R['inside_chamber']:.1f} mm of it is a duct standing in the chamber. "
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
    w("- The OoT's thumb order (which thumb plays E6 and which F6) is still the study's assumption. This step does not depend on it.")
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
    print("self-check passed:", {k: p[k] for k in ("length", "inside_chamber", "bore_median_area", "wall_median", "axis_to_free_wall", "axis_to_opposite_wall")})


if __name__ == "__main__":
    arg = sys.argv[1] if len(sys.argv) > 1 else ""
    if arg == "1a":
        run_1a()
    elif arg == "--self-check":
        self_check()
    else:
        sys.exit(__doc__)
