import sys
import numpy as np
from mathutils import Vector
ROOT = "/Volumes/Projects_SS/Parametric_alto_C_Ocarina"
sys.path.insert(0, ROOT)
from ocarina_addon import export, kernel_bridge, meshutil, presets, shell_edit
args = sys.argv[sys.argv.index("--") + 1:]
bid = args[0]
P = kernel_bridge.load_params()
COMMON = dict(windway_length_mm=50.0, neck_side_wall_mm=2.5, neck_base_width_mm=38.0, neck_width_exponent=1.5, neck_cover_mm=3.3,
              neck_floor_mm=3.3, neck_base_depth_mm=26.0, neck_depth_exponent=1.5, neck_tilt_deg=0.0)
pre = dict(presets.get_preset("P4-bowl"), **COMMON)
base = shell_edit.base_parts(pre, 80.0, params=P, verbose=False)
(skin, neck), _ = shell_edit._uneven_of(pre, base, P)
bV, bF = export.read_stl(f"{ROOT}/addon_out/{bid}/{bid}.stl")
rV, rF = export.read_stl(f"{ROOT}/addon_out/P4-bowl-80-sculpt-neck/P4-bowl-80-sculpt-neck.stl")
tb, tr = meshutil.bvh(bV, bF), meshutil.bvh(rV, rF)
# 1. the off-skin point: nearest distance to the body
p = np.array([26.5, 26.9, 5.4])
sV = np.asarray(skin[0]); k = np.argmin(np.linalg.norm(sV - p, axis=1))
loc, nrm, idx, dist = tb.find_nearest(Vector(sV[k]))
print("LOC off-skin point: nearest body surface", round(dist, 4), "mm", flush=True)
if "--skip-bowl" in sys.argv:
    pass
# 2. where the bowl differs: compare the two bodies' outsides along the window's outward normal over the bowl
vs, v = base.voicing, base.sizing.voicing
o, fx, fy, fz = (np.asarray(a, float) for a in vs.frame)
diffs = []
for a in np.arange(-26, 26.1, 0.5):
    for b in np.arange(-26, 26.1, 0.5):
        q = o + a * fx + b * fy + 25.0 * fz
        h1 = meshutil.ray_hits(tb, q, -fz, 40.0, limit=1); h2 = meshutil.ray_hits(tr, q, -fz, 40.0, limit=1)
        if h1 and h2 and abs(h1[0][0] - h2[0][0]) > 0.05:
            diffs.append((a, b, round(h2[0][0] - h1[0][0], 3)))
print("LOC bowl differences (xw along jet, across, ref-minus-new):", len(diffs), flush=True)
if diffs:
    D = np.array(diffs)
    print("LOC   xw", D[:, 0].min(), D[:, 0].max(), "across", D[:, 1].min(), D[:, 1].max(), "diff", D[:, 2].min(), D[:, 2].max(), flush=True)
    # where in body coordinates
    pts = np.array([o + a * fx + b * fy for a, b, _ in diffs])
    print("LOC   body x", round(pts[:, 0].min(), 1), round(pts[:, 0].max(), 1), "y", round(pts[:, 1].min(), 1), round(pts[:, 1].max(), 1), flush=True)
    for h in base.layout.holes:
        if h.deck == "bottom":
            print("LOC   nearest to", h.name, round(float(np.min(np.linalg.norm(pts - h.centre, axis=1))), 1), "mm", flush=True)
# 3. faceting: crease angles on the inner surface around the thumb pockets (bores left out)
FN = meshutil.face_normals(bV, bF); FC = bV[bF].mean(axis=1)
thumbs = [h for h in base.layout.holes if h.deck == "bottom"]
sel = np.zeros(len(bF), bool)
for h in thumbs:
    c, ax = np.asarray(h.centre, float), np.asarray(h.axis, float) / np.linalg.norm(h.axis)
    rel = FC - c; s = rel @ ax; rho = np.linalg.norm(rel - s[:, None] * ax, axis=1)
    sel |= (np.linalg.norm(rel, axis=1) < 13.0) & (rho > 0.5 * 13.0 + 0.5) & (FN @ -ax > 0.3) & (s > -6.0) & (s < 1.0)
idx_f = np.nonzero(sel)[0]
edges = {}
for fi in idx_f:
    a, b, c = bF[fi]
    for e in ((a, b), (b, c), (c, a)):
        edges.setdefault(tuple(sorted(e)), []).append(fi)
pairs = [f for f in edges.values() if len(f) == 2]
ang = np.array([np.degrees(np.arccos(np.clip(FN[f[0]] @ FN[f[1]], -1, 1))) for f in pairs])
mid = np.array([0.5 * (FC[f[0]] + FC[f[1]]) for f in pairs])
inwall = (np.abs(mid[:, 0] + 14.88) < 9.0) | (np.abs(mid[:, 0] - 16.55) < 9.0)
for name, m in (("pocket only", ~inwall), ("in a wall's band", inwall)):
    a = ang[m]
    print(f"LOC   {name}: {m.sum()} edges, median {np.median(a):.2f}, 95% {np.percentile(a, 95):.2f}, 99% {np.percentile(a, 99):.2f}, "
          f"max {a.max():.2f}, over 10 deg {int((a > 10).sum())}", flush=True)
print(f"LOC pocket inner surface: {len(idx_f)} faces, crease angles median {np.median(ang):.2f} deg, 95% {np.percentile(ang, 95):.2f}, "
      f"99% {np.percentile(ang, 99):.2f}, max {ang.max():.2f}, edges over 10 deg: {int((ang > 10).sum())}", flush=True)
