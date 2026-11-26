"""Probe of the working body around the window (Blender, no body built): the add-on's window cutter rings, the outline, the
voicing numbers, and on a 0.1 mm grid over the window face the height of the thick skin, of the chamber wall under it and of
the neck block. Saved to night_grids/probe_<trial>.npz for the design of the one-bowl cutter (batch 2).

    blender -b --factory-startup --python Analizes_ocarinas/Low_voicing/night_probe.py -- s3-nE10
"""
import json
import pathlib
import sys

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import night_trials as nt  # noqa: E402
import night_dish  # noqa: E402
from ocarina_addon import kernel_bridge, meshutil, presets as presets_mod, shell_edit, voicing_geo  # noqa: E402
from mathutils import Vector  # noqa: E402

argv = sys.argv[sys.argv.index("--") + 1:]
P = kernel_bridge.load_params()
for name in argv:
    what, over, par, _ = nt.s3.trial_spec("P4", name)
    preset = dict(presets_mod.get_preset("P4"), **over)
    Q = nt.lv.params_with(P, par)
    base = shell_edit.base_parts(preset, 80.0, params=Q, verbose=False)
    v, vs = base.sizing.voicing, base.voicing
    wall_h = float(Q["hole_rules"]["wall_at_holes_mm"])
    o, fx, fy, fz = (np.asarray(a, float) for a in vs.frame)
    L, wall = float(v.window_length_mm), float(v.wall_at_window_mm)
    half = 0.5 * L
    V, F, w = night_dish.night_skin(base.cavity, wall_h, float(preset["wall_front_less_mm"]), float(preset["wall_back_more_mm"]),
                                    (o - half * fx, fx, fz, half), preset.get("night_skin") or {})
    R = np.stack([fx, fy, fz], axis=1)
    WV, WF = vs.window
    Pw = (np.asarray(WV, float) - o) @ R
    Pw[:, 0] += L
    nO = len(vs.outline)
    nr = (len(Pw) - 2) // nO
    rings = Pw[:nr * nO].reshape(nr, nO, 3)
    trees = {"skin": meshutil.bvh(V, F), "cav": meshutil.bvh(np.asarray(base.cavity.V, float), np.asarray(base.cavity.F)),
             "neck": meshutil.bvh(*base.neck)}
    xs = np.round(np.arange(-14.0, 32.0 + 1e-9, 0.2), 3)
    ys = np.round(np.arange(-26.0, 26.0 + 1e-9, 0.2), 3)
    out = {}
    d = Vector(tuple(-fz))
    for key, tree in trees.items():
        Z = np.full((len(ys), len(xs)), np.nan)
        for j, y in enumerate(ys):
            b0 = o + y * fy + 40.0 * fz
            for i, xw in enumerate(xs):
                loc, nrm, idx, dist = tree.ray_cast(Vector(tuple(b0 + (xw - L) * fx)), d, 90.0)
                if loc is not None:
                    Z[j, i] = 40.0 - dist
        out[key] = Z
    info = {k: (float(val) if isinstance(val, (int, float, np.floating)) else val) for k, val in vs.info.items()
            if isinstance(val, (int, float, str, np.floating))}
    info.update(L=L, W=float(v.window_width_mm), wall=wall, e=float(v.labium_edge_thickness_mm),
                ramp_deg=float(v.labium_ramp_angle_deg), exit_h=float(v.windway_exit_height_mm),
                zc0=float(voicing_geo.windway_centre_z(v)), tail_sign=float(np.sign(fy[0]) or 1.0))
    np.savez_compressed(HERE / "night_grids" / f"probe_{name}.npz", xw=xs, y=ys, skin=out["skin"], cav=out["cav"], neck=out["neck"],
                        rings=rings, outline=np.asarray(vs.outline, float), info=json.dumps(info))
    print(name, json.dumps(info)[:3000], flush=True)
    print("ring z:", np.round(rings[:, 0, 2], 3).tolist(), flush=True)
