"""Measure the free internal walls of an ECAN3 model as sheets: size, thickness, where they stand, what they divide.

    python Analizes_ocarinas/ECAN3_experimental/tools/measure_walls.py oot eclipse

Reads output/<model>/stage1.npz (analyze_model.py stage 1) and writes output/<model>/free_walls.json.
Frame: x body length, y thickness (between the two playing faces), z height above the mouthpiece tip.
Everything here is measured on the CAD mesh at the voxel size; nothing is acoustic.
"""
import json
import sys
from pathlib import Path

import numpy as np
from scipy import ndimage as ndi
from scipy.spatial import cKDTree

sys.path.insert(0, str(Path(__file__).resolve().parent))
import analyze_model as am      # noqa: E402

MIN_WALL_MM3 = 30.0             # smaller pieces are crumbs of the classification, listed only as a total
AXES = "xyz"


def pct(a, ps=(10, 50, 90)):
    return [round(float(v), 2) for v in np.percentile(a, ps)] if len(a) else []


def measure_wall(mask, res, lo):
    """One free wall. mask: the wall's voxels in its bounding box (padded by 2); lo: the box's index offset."""
    g, L, cav = res["grid"], res["L"], res["cav"]
    h = g.h
    idx = np.argwhere(mask) + lo
    pts = g.world(idx)
    vol = len(idx) * h ** 3
    # the sheet: principal axes (length, height, normal)
    c = pts.mean(axis=0)
    w, E = np.linalg.eigh(np.cov((pts - c).T))
    E = E[:, ::-1].T                                              # rows: longest first, the normal last
    q = (pts - c) @ E.T
    ext = [float(np.percentile(q[:, i], 99.5) - np.percentile(q[:, i], 0.5)) for i in range(3)]
    through = int(np.argmax(np.abs(E[2])))                        # the grid axis nearest the sheet's normal
    # columns through the sheet: its footprint, and the air on each side of it
    other = [a for a in range(3) if a != through]
    shape2 = [L.shape[a] for a in other]
    cnt = np.zeros(shape2)
    ssum = np.zeros(shape2)
    np.add.at(cnt, (idx[:, other[0]], idx[:, other[1]]), 1)
    np.add.at(ssum, (idx[:, other[0]], idx[:, other[1]]), idx[:, through])
    foot = cnt > 0
    mid = np.where(foot, ssum / np.maximum(cnt, 1), np.nan)       # the sheet's position in each column, voxels
    # thickness: the wall's voxels through each column, turned by the sheet's local slope (averaging over columns
    # reads finer than one voxel)
    gi, gj = np.gradient(ndi.uniform_filter(np.nan_to_num(mid), 5) / np.maximum(ndi.uniform_filter(foot.astype(float), 5), 1e-9))
    inner = ndi.binary_erosion(foot, iterations=3)                # away from the edges, where the slope is not defined
    thick = (cnt * h / np.sqrt(1.0 + gi ** 2 + gj ** 2))[inner] if inner.any() else (cnt * h)[foot]
    cav_t = np.moveaxis(cav, through, 2)
    k = np.arange(cav_t.shape[2])[None, None, :]
    minus = (cav_t & (k < np.nan_to_num(mid)[..., None])).sum(axis=2)[foot] * h
    plus = (cav_t & (k > np.nan_to_num(mid)[..., None])).sum(axis=2)[foot] * h
    # the footprint's edge: attached where the next column is not air at the sheet's position, free where it is
    edge = foot & ~ndi.binary_erosion(foot)
    att, free = [], []
    for i, j in np.argwhere(edge):
        m = int(round(mid[i, j]))
        solid = False
        for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            a, b = i + di, j + dj
            if 0 <= a < shape2[0] and 0 <= b < shape2[1] and not foot[a, b]:
                solid |= not cav_t[a, b, max(m - 1, 0):m + 2].all()
        p = np.zeros(3)
        p[other[0]], p[other[1]], p[through] = i, j, m
        (att if solid else free).append(g.world(p))
    att, free = np.array(att).reshape(-1, 3), np.array(free).reshape(-1, 3)
    # the chamber seen through the sheet: how much of it the wall covers, and the opening left beyond its free edge
    plan = cav_t.any(axis=2) | foot
    room = ndi.distance_transform_edt(plan) * h
    gap = np.array([room[i, j] for i, j in np.argwhere(edge)
                    if any(0 <= i + di < shape2[0] and 0 <= j + dj < shape2[1] and not foot[i + di, j + dj]
                           and cav_t[i + di, j + dj, max(int(round(mid[i, j])) - 1, 0):int(round(mid[i, j])) + 2].all()
                           for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)))])
    # the share of the chamber's section the wall fills, slice by slice along the body (x)
    xs = np.unique(idx[:, 0])
    wall_a = np.bincount(idx[:, 0], minlength=L.shape[0])[xs] * h * h
    cav_a = cav[xs].sum(axis=(1, 2)) * h * h
    share = wall_a / (wall_a + cav_a)
    return dict(
        volume_mm3=round(vol, 1), centre_mm=[round(float(v), 1) for v in c],
        bounds_mm={AXES[a]: [round(float(pts[:, a].min()), 1), round(float(pts[:, a].max()), 1)] for a in range(3)},
        length_mm=round(ext[0], 1), height_mm=round(ext[1], 1), bow_mm=round(ext[2], 1),
        normal=[round(float(v), 3) for v in E[2] * np.sign(E[2][through])], normal_nearest_axis=AXES[through],
        length_direction=[round(float(v), 3) for v in E[0]],
        thickness_mm_p10_50_90=pct(thick), thickness_mm_mean=round(float(np.mean(thick)), 2),
        footprint_mm2=round(float(foot.sum() * h * h), 1), share_of_chamber_plan=round(float(foot.sum() / plan.sum()), 3),
        free_edge_to_chamber_wall_mm_p10_50_90=pct(gap),
        air_depth_mm_minus_side_p10_50_90=pct(minus), air_depth_mm_plus_side_p10_50_90=pct(plus),
        air_under_footprint_cm3=dict(minus=round(float(minus.sum() * h * h / 1000.0), 2), plus=round(float(plus.sum() * h * h / 1000.0), 2)),
        edge_mm=dict(attached=round(len(att) * h, 1), free=round(len(free) * h, 1)),
        attached_edge_bounds_mm={AXES[a]: pct(att[:, a], (0, 50, 100)) for a in other} if len(att) else {},
        free_edge_bounds_mm={AXES[a]: pct(free[:, a], (0, 50, 100)) for a in other} if len(free) else {},
        section_share_along_x=dict(x_mm=[round(float(g.world([xs[0], 0, 0])[0]), 1), round(float(g.world([xs[-1], 0, 0])[0]), 1)],
                                   p50=round(float(np.median(share)), 4), max=round(float(share.max()), 4)),
    ), (pts, mid, foot, through, other, att, free)


def side_of(p, g, mid, foot, through, other, tree, reach_mm=2.0):
    """Where a point is against a wall: its distance, and its side when it lies over the wall's footprint."""
    d = float(tree.query(p)[0])
    i = g.index(p)
    near = ndi.binary_dilation(foot, iterations=max(1, int(round(reach_mm / g.h))))
    a, b = int(i[other[0]]), int(i[other[1]])
    inside = 0 <= a < foot.shape[0] and 0 <= b < foot.shape[1] and bool(near[a, b])
    side = None
    if inside:
        ia, ib = np.argwhere(foot)[np.argmin(((np.argwhere(foot) - (a, b)) ** 2).sum(axis=1))]
        side = "plus" if i[through] > mid[ia, ib] else "minus"
    return dict(to_wall_mm=round(d, 1), over_footprint=inside, side=side)


def main(models):
    for model in models:
        cfg = am.load_cfg(model)
        outdir = am.ROOT / "output" / model
        res = am.stage2(model, cfg, outdir, am.ROOT / "images", walls_only=True)
        g, cav, walls = res["grid"], res["cav"], res["walls"]
        h = g.h
        ci = np.argwhere(cav)
        cw = g.world(ci)
        finger = np.array([hh["centre"] for n, hh in res["holes"].items() if "thumb" not in n])
        out = dict(model=model, voxel_mm=h, frame="x body length, y thickness between the playing faces, z height above the mouthpiece tip",
                   cavity=dict(volume_cm3=round(float(len(ci) * h ** 3 / 1000.0), 2),
                               bounds_mm={AXES[a]: [round(float(cw[:, a].min()), 1), round(float(cw[:, a].max()), 1)] for a in range(3)},
                               finger_holes_mean_mm=[round(float(v), 1) for v in finger.mean(axis=0)],
                               window_mm=[round(float(v), 1) for v in res["window"]]),
                   free_walls_mm3=round(float(walls.sum() * h ** 3), 1), walls=[])
        lab, n = ndi.label(walls, structure=np.ones((3, 3, 3), bool))
        small = 0.0
        for i, sl in enumerate(ndi.find_objects(lab), start=1):
            pad = tuple(slice(max(s.start - 2, 0), s.stop + 2) for s in sl)
            mask = lab[pad] == i
            if mask.sum() * h ** 3 < MIN_WALL_MM3:
                small += mask.sum() * h ** 3
                continue
            rec, (pts, mid, foot, through, other, att, free) = measure_wall(mask, res, np.array([s.start for s in pad]))
            tree = cKDTree(pts[::3])
            rec["window"] = side_of(np.asarray(res["window"], float), g, mid, foot, through, other, tree)
            rec["holes"] = {}
            for name, hh in res["holes"].items():
                inner = np.asarray(hh["centre"], float) + np.asarray(hh["axis"], float) * hh["z_in"]   # the bore's inner end
                rec["holes"][name] = side_of(inner, g, mid, foot, through, other, tree)
            rec["finger_face_side"] = "plus" if finger.mean(axis=0)[through] > rec["centre_mm"][through] else "minus"
            out["walls"].append(rec)
        out["walls"].sort(key=lambda r: -r["volume_mm3"])
        out["small_pieces_mm3"] = round(float(small), 1)
        (outdir / "free_walls.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
        print(f"[{model}] {len(out['walls'])} free walls, {out['free_walls_mm3']:.0f} mm3 (small pieces {small:.0f} mm3) -> {outdir / 'free_walls.json'}")


if __name__ == "__main__":
    main(sys.argv[1:] or ["oot", "eclipse"])
