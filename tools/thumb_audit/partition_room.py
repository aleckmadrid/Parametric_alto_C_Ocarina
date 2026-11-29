# Scratch: where the partitions could stand on the seed body (base loft), and the chamber's section there.
import sys
import numpy as np
sys.path.insert(0, "/Volumes/Projects_SS/Parametric_alto_C_Ocarina")
from ocarina_addon import kernel_bridge, meshutil, presets, shell_edit, voicing_geo
P = kernel_bridge.load_params()
COMMON = dict(windway_length_mm=50.0, neck_side_wall_mm=2.5, neck_base_width_mm=38.0, neck_width_exponent=1.5, neck_cover_mm=3.3,
              neck_floor_mm=3.3, neck_base_depth_mm=26.0, neck_depth_exponent=1.5, neck_tilt_deg=0.0)
base = shell_edit.base_parts(dict(presets.get_preset("P4-bowl"), **COMMON), 80.0, params=P, verbose=False)
cav, vs, v = base.cavity, base.voicing, base.sizing.voicing
L0 = np.asarray(cav.V, float)
o, fx, fy, fz = (np.asarray(a, float) for a in vs.frame)
win = o - 0.5 * v.window_length_mm * fx
print("ROOM window centre", np.round(win, 1), "jet dir fx", np.round(fx, 2), "window across fy", np.round(fy, 2), "outward fz", np.round(fz, 2))
edge = [o + s * fy for s in np.linspace(-0.5 * v.window_width_mm, 0.5 * v.window_width_mm, 9)]
print("ROOM labium edge x from", round(min(p[0] for p in edge), 1), "to", round(max(p[0] for p in edge), 1))
for h in base.layout.holes:
    if h.deck == "bottom":
        print("ROOM", h.name, "centre", np.round(h.centre, 1), "axis", np.round(h.axis, 2), "d", round(h.d_mm, 1))
air = meshutil.boolean((L0, cav.F), vs.pocket, "UNION")
tree = meshutil.bvh(air[0], air[1])
for x in np.arange(-40, 41, 5.0):
    sl = L0[np.abs(L0[:, 0] - x) < 0.8]
    if not len(sl):
        continue
    ys = np.linspace(sl[:, 1].min(), sl[:, 1].max(), 120)
    area, top, bot = 0.0, -1e9, 1e9
    for y in ys:
        hits = meshutil.ray_hits(tree, np.array([x, y, -80.0]), np.array([0, 0, 1.0]), 200.0)
        if len(hits) >= 2:
            z0, z1 = hits[0][0] - 80.0, hits[1][0] - 80.0
            area += (z1 - z0) * (ys[1] - ys[0]); top, bot = max(top, z1), min(bot, z0)
    print(f"ROOM x {x:+5.0f}: width {sl[:,1].max()-sl[:,1].min():5.1f} (y {sl[:,1].min():+.1f}..{sl[:,1].max():+.1f}), "
          f"floor {bot:+.1f} roof {top:+.1f} height {top-bot:5.1f}, section {area:6.0f} mm2")
