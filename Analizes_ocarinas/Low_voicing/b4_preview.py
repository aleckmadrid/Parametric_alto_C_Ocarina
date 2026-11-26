"""Round bowl, B4 refined: preview a cutter's finished outside without building the body (Blender, about 10 s a trial).

The cutter is made as round_b4_test_cut.py makes it (the trial's own skin, block and pocket). Then, on a 0.1 mm grid over the
window face, the outside is taken as the lower of (1) the skin, ray from outside along -z of the voicing frame, and (2) the
cutter's underside, ray from inside the plastic (0.6 mm above the window's inner plane) along +z: a hit on a face that looks
down is the cutter's underside; a hit on a face that looks up means the ray started inside the cutter (the hole: NaN).
The flat normals of the hit faces are kept, so the shading shows facets as the finished mesh does (the Boolean's own trim
line is not reproduced: where the cutter crosses the skin, the lower of the two is shown).

    blender -b --factory-startup --python Analizes_ocarinas/Low_voicing/b4_preview.py -- s3-yA1 [s3-yB1 ...]
        -> night_grids/preview_<trial>.npz; then python b4_preview_plot.py <trial> ...
"""
import json
import pathlib
import sys
import time

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import round_h7_trials as mt  # noqa: E402  (H7 round: a superset of round_b4_trials, adds the s3-z* trials)
import night_dish  # noqa: E402
from mathutils import Vector  # noqa: E402
from mathutils.bvhtree import BVHTree  # noqa: E402
from ocarina_addon import kernel_bridge, presets as presets_mod, shell_edit  # noqa: E402

argv = sys.argv[sys.argv.index("--") + 1:]
P = kernel_bridge.load_params()
XS = np.round(np.arange(-6.0, 28.0 + 1e-9, 0.1), 3)
YS = np.round(np.arange(-22.0, 22.0 + 1e-9, 0.1), 3)


def tree_of(V, F):
    return BVHTree.FromPolygons([tuple(map(float, p)) for p in V], [tuple(map(int, f)) for f in F], epsilon=0.0)


for name in argv:
    t0 = time.time()
    what, over, par, _ = mt.s3.trial_spec("P4", name)
    preset = dict(presets_mod.get_preset("P4"), **over)
    night_dish._SKIN.clear()
    Q = mt.nt.lv.params_with(P, par)
    base = shell_edit.base_parts(preset, 80.0, params=Q, verbose=False)
    wall_h = float(Q["hole_rules"]["wall_at_holes_mm"])
    vs = base.voicing
    v = base.sizing.voicing
    o, fx, fy, fz = (np.asarray(a, float) for a in vs.frame)
    L, wall = float(v.window_length_mm), float(v.wall_at_window_mm)
    half = 0.5 * L
    skin_cfg = preset.get("night_skin") or {}
    if any(k in skin_cfg for k in ("rdish", "crest", "pad")):
        import round_skin
        V, F, w = round_skin.rskin(night_dish.night_skin, base.cavity, wall_h, float(preset["wall_front_less_mm"]),
                                   float(preset["wall_back_more_mm"]), (o - half * fx, fx, fz, half), skin_cfg)
    else:
        V, F, w = night_dish.night_skin(base.cavity, wall_h, float(preset["wall_front_less_mm"]), float(preset["wall_back_more_mm"]),
                                        (o - half * fx, fx, fz, half), skin_cfg)
    night_dish._SKIN.clear()
    night_dish._SKIN.update(cav=(np.asarray(base.cavity.V, float), np.asarray(base.cavity.F)), block=vs.block, pocket=vs.pocket, mesh=(V, F))
    night_dish.LAST.clear()
    try:
        cV, cF = night_dish.extend_window(vs, v, preset["night_cut"], (V, F))
    except Exception as exc:                       # noqa: BLE001
        print(name, "CUTTER FAILED", exc, flush=True)
        continue
    rec = json.loads(json.dumps(night_dish.LAST.get("cut"), default=float))
    ts_skin = tree_of(V, F)
    bV, bF = vs.block
    ts_block = tree_of(np.asarray(bV, float), np.asarray(bF))
    tc = tree_of(np.asarray(cV, float), np.asarray(cF))
    R = np.stack([fx, fy, fz], axis=1)
    Z = np.full((len(YS), len(XS)), np.nan)
    ZS = np.full((len(YS), len(XS)), np.nan)
    N = np.zeros((len(YS), len(XS), 3), np.float32)
    down, up = Vector(tuple(-fz)), Vector(tuple(fz))
    for j, yy in enumerate(YS):
        for i, xw in enumerate(XS):
            p = o + (xw - L) * fx + yy * fy
            best, bn = None, None
            for tr in (ts_skin, ts_block):
                loc, nrm, idx, dist = tr.ray_cast(Vector(tuple(p + 40.0 * fz)), down, 80.0)
                if loc is not None and (best is None or 40.0 - dist > best):
                    best, bn = 40.0 - dist, np.asarray(nrm)
            if best is None:
                continue
            ZS[j, i] = best
            z0 = 0.6
            loc, nrm, idx, dist = tc.ray_cast(Vector(tuple(p + z0 * fz)), up, 60.0)
            if loc is not None:
                nn = np.asarray(nrm)
                if float(nn @ fz) > 0.0:           # started inside the cutter: the hole
                    continue
                zc = z0 + dist
                if zc < best:
                    best, bn = zc, -nn             # the outside's normal is the cutter face's inward side
            Z[j, i] = best
            N[j, i] = bn @ R
    np.savez_compressed(HERE / "night_grids" / f"preview_{name}.npz", xw=XS, y=YS, z=Z, n=N, L=L, wall=wall,
                        outline=np.asarray(vs.outline, float)[:, :2], tail_sign=float(np.sign(fy[0]) or 1.0),
                        rec=json.dumps(rec), what=what, zs=ZS,
                        **{f"g_{k}": np.asarray(vv) for k, vv in night_dish.GRID_LAST.items() if vv is not None and k in
                           ("Fs", "Be", "u", "lip_out", "reach", "lipr", "flare", "Rk", "E", "B", "S", "xs", "ys")})
    print(name, "OK", f"{time.time() - t0:.0f} s", "cutter", f"{rec.get('cutter_volume_mm3', 0):.3f} mm3",
          "depth", f"{rec.get('bowl_depth_most_mm', 0):.3f}", "under", f"{rec.get('plastic_under_bowl_least_mm', 0):.3f}", flush=True)
