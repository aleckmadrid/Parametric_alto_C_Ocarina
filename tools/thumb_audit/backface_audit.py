# Scratch audit of a built body's back (thumb) face: outside skin against the designed skin, the bowl against the as-built
# body, and the back wall's thickness against the intended pocket profile.  args: body id, patch wall mm
import sys
import numpy as np
ROOT = "/Volumes/Projects_SS/Parametric_alto_C_Ocarina"
sys.path.insert(0, ROOT)
from ocarina_addon import body as B, export, kernel_bridge, meshutil, presets, shell_edit
args = sys.argv[sys.argv.index("--") + 1:]
bid, pw = args[0], float(args[1])
P = kernel_bridge.load_params()
COMMON = dict(windway_length_mm=50.0, neck_side_wall_mm=2.5, neck_base_width_mm=38.0, neck_width_exponent=1.5, neck_cover_mm=3.3,
              neck_floor_mm=3.3, neck_base_depth_mm=26.0, neck_depth_exponent=1.5, neck_tilt_deg=0.0)
pre = dict(presets.get_preset("P4-bowl"), **COMMON)
base = shell_edit.base_parts(pre, 80.0, params=P, verbose=False)
(skin, neck), _ = shell_edit._uneven_of(pre, base, P)
body = export.read_stl(f"{ROOT}/addon_out/{bid}/{bid}.stl")
ref = export.read_stl(f"{ROOT}/addon_out/P4-bowl-80-sculpt-neck/P4-bowl-80-sculpt-neck.stl")
tb, tr = meshutil.bvh(*body), meshutil.bvh(*ref)
sV, sF = np.asarray(skin[0], float), np.asarray(skin[1])
sN = meshutil.vertex_normals(sV, sF)
vs, v = base.voicing, base.sizing.voicing
o, fx = np.asarray(vs.frame[0], float), np.asarray(vs.frame[1], float)
win = o - 0.5 * v.window_length_mm * fx
thumbs = [h for h in base.layout.holes if h.deck == "bottom"]
back = np.nonzero(sN[:, 2] < -0.3)[0]
dev, thick, bowl_dev, where_dev, thin = [], [], [], [], []
for i in back:
    p, n = sV[i], sN[i]
    near_hole = any(np.linalg.norm((p - h.centre) - ((p - h.centre) @ h.axis) * np.asarray(h.axis)) < 0.5 * 13.0 + 0.6 for h in thumbs)
    in_bowl = np.linalg.norm(p - win) < 26.0
    hb = meshutil.ray_hits(tb, p + 3.0 * n, -n, 30.0, limit=2)
    if not hb or near_hole:
        continue
    d_out = hb[0][0] - 3.0                                   # + = the body's outside lies under the designed skin
    if in_bowl:
        hr = meshutil.ray_hits(tr, p + 3.0 * n, -n, 30.0, limit=1)
        if hr:
            bowl_dev.append(abs(hb[0][0] - hr[0][0]))
        continue
    dev.append(d_out)
    if abs(d_out) > 0.01:
        where_dev.append(np.round(p, 1))
    if len(hb) >= 2:
        t = hb[1][0] - hb[0][0]
        dmin = min(np.linalg.norm(p - h.centre) for h in thumbs)
        thick.append((dmin, t))
        if t < pw - 0.05:
            thin.append((np.round(p, 1), round(t, 3)))
dev = np.array(dev)
print(f"AUDIT {bid}: back-face skin points {len(dev)}; outside vs designed skin: max |dev| {np.abs(dev).max():.4f} mm, "
      f"points off by more than 0.01 mm: {len(where_dev)}", flush=True)
if where_dev:
    print("AUDIT   off-skin points (first 8):", [list(x) for x in where_dev[:8]], flush=True)
bd = np.array(bowl_dev)
print(f"AUDIT   bowl region vs the as-built body: {len(bd)} points, max difference {bd.max():.4f} mm, "
      f"over 0.05 mm: {int((bd > 0.05).sum())}", flush=True)
T = np.array(thick)
print(f"AUDIT   back wall: least {T[:,1].min():.3f} mm, points under {pw - 0.05:.2f} mm: {len(thin)} {thin[:6]}", flush=True)
# the pocket's profile: thickness against distance from the nearest thumb centre, in 0.5 mm bins
bins = np.arange(4.0, 16.01, 0.5)
for a, b in zip(bins[:-1], bins[1:]):
    sel = (T[:, 0] >= a) & (T[:, 0] < b)
    if sel.sum():
        print(f"AUDIT   r {a:4.1f}-{b:4.1f}: wall {T[sel,1].min():.2f}..{T[sel,1].max():.2f} mm (spread {np.ptp(T[sel,1]):.2f}, n {sel.sum()})", flush=True)
