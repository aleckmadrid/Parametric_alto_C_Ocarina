"""Round bowl, the left thumb hole moved (2026-11-25; a copy of round_b4_test_cut.py that loads round_h7_trials.py): test a cutter without building the body (Blender). Prints the cutter's record and saves
the bowl's grids to night_grids/cut_<trial>.npz (morning_plot_cut.py draws them).

    blender -b --factory-startup --python Analizes_ocarinas/Low_voicing/round_h7_test_cut.py -- s3-zA1 [s3-zB2 ...]
"""
import json
import pathlib
import sys
import time

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import round_h7_trials as mt  # noqa: E402
import night_dish  # noqa: E402
from ocarina_addon import kernel_bridge, presets as presets_mod, shell_edit  # noqa: E402

argv = sys.argv[sys.argv.index("--") + 1:]
P = kernel_bridge.load_params()
for name in argv:
    t0 = time.time()
    what, over, par, _ = mt.s3.trial_spec("P4", name)
    preset = dict(presets_mod.get_preset("P4"), **over)
    night_dish._SKIN.clear()                       # else the hook cuts during base_parts with the last trial's skin
    Q = mt.nt.lv.params_with(P, par)
    base = shell_edit.base_parts(preset, 80.0, params=Q, verbose=False)
    wall = float(Q["hole_rules"]["wall_at_holes_mm"])
    vs = base.voicing
    o, fx, fy, fz = (np.asarray(a, float) for a in vs.frame)
    half = 0.5 * float(base.sizing.voicing.window_length_mm)
    V, F, w = night_dish.night_skin(base.cavity, wall, float(preset["wall_front_less_mm"]), float(preset["wall_back_more_mm"]),
                                    (o - half * fx, fx, fz, half), preset.get("night_skin") or {})
    night_dish._SKIN.clear()
    night_dish._SKIN.update(cav=(np.asarray(base.cavity.V, float), np.asarray(base.cavity.F)), block=vs.block, pocket=vs.pocket, mesh=(V, F))
    night_dish.LAST.clear()
    try:
        cV, cF = night_dish.extend_window(vs, base.sizing.voicing, preset["night_cut"], (V, F))
        print(name, "OK", f"{time.time() - t0:.0f} s", json.dumps(night_dish.LAST.get("cut"), default=float)[:1600], flush=True)
        rp = HERE / "night_grids" / "cut_records.json"
        recs = json.loads(rp.read_text(encoding="utf-8")) if rp.exists() else {}
        recs[name] = json.loads(json.dumps(night_dish.LAST.get("cut"), default=float))
        rp.write_text(json.dumps(recs, indent=1), encoding="utf-8")
        g = night_dish.GRID_LAST
        if g:
            np.savez_compressed(HERE / "night_grids" / f"cut_{name}.npz", xs=g["xs"], ys=g["ys"], S=g["S"], B=g["B"],
                                C=g["C"] if g["C"] is not None else np.zeros(1), E=g["E"], rho=g["rho"],
                                outline=np.asarray(vs.outline, float)[:, :2], rec=json.dumps(night_dish.LAST.get("cut"), default=float))
    except Exception as exc:                       # noqa: BLE001
        print(name, "FAILED", exc, flush=True)
        if "intersects itself" in str(exc):
            from ocarina_addon import meshutil
            keep = meshutil.self_intersections
            got = {}
            orig_prism = meshutil.prism_from_rings

            def prism(rings):
                got["rings"] = [np.asarray(r) for r in rings]
                return orig_prism(rings)

            meshutil.self_intersections = lambda *a, **k: 0
            meshutil.prism_from_rings = prism
            try:
                cV, cF = night_dish.extend_window(vs, base.sizing.voicing, preset["night_cut"], (V, F))
            finally:
                meshutil.self_intersections = keep
                meshutil.prism_from_rings = orig_prism
            n = got["rings"][0].shape[0]
            tree = meshutil.bvh(cV, cF)
            from collections import Counter
            cr, cp = Counter(), Counter()
            npair = 0
            for a_, b_ in tree.overlap(tree):
                if a_ >= b_ or set(cF[a_]) & set(cF[b_]):
                    continue
                if meshutil._tri_tri_intersect(cV[cF[a_]], cV[cF[b_]], 1e-7):
                    npair += 1
                    for f in (a_, b_):
                        for i in cF[f]:
                            if i < len(cV) - 2:
                                cr[int(i) // n] += 1
                                cp[int(i) % n // 10 * 10] += 1
            print("  pairs", npair, "rings (index: count)", sorted(cr.most_common(10)), "points", cp.most_common(8),
                  "rings in all", len(got["rings"]), flush=True)
            R0 = got["rings"]
            for k, _ in cr.most_common(3):
                i = cp.most_common(1)[0][0] + 5
                print(f"   ring {k} point {i}:", np.round(R0[k][i], 2).tolist(), " next ring:", np.round(R0[min(k + 1, len(R0) - 1)][i], 2).tolist(), flush=True)
