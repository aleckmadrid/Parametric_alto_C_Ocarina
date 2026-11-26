"""Quick test of a night cutter without building the body (Blender): base parts, the skin, the cutter, self-intersections.

    blender -b --factory-startup --python Analizes_ocarinas/Low_voicing/night_test_cut.py -- s3-nB1 [s3-nB2 ...]
"""
import json
import pathlib
import sys

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import night_trials as nt  # noqa: E402
import night_dish  # noqa: E402
import uneven_wall  # noqa: E402
from ocarina_addon import kernel_bridge, meshutil, presets as presets_mod, shell_edit  # noqa: E402

argv = sys.argv[sys.argv.index("--") + 1:]
P = kernel_bridge.load_params()
for name in argv:
    what, over, par, _ = nt.s3.trial_spec("P4", name)
    preset = dict(presets_mod.get_preset("P4"), **over)
    Q = nt.lv.params_with(P, par)
    base = shell_edit.base_parts(preset, 80.0, params=Q, verbose=False)
    wall = float(Q["hole_rules"]["wall_at_holes_mm"])
    o, fx, fy, fz = (np.asarray(a, float) for a in base.voicing.frame)
    half = 0.5 * float(base.sizing.voicing.window_length_mm)
    V, F, w = night_dish.night_skin(base.cavity, wall, float(preset["wall_front_less_mm"]), float(preset["wall_back_more_mm"]),
                                    (o - half * fx, fx, fz, half), preset.get("night_skin") or {})
    night_dish.LAST.clear()
    try:
        cV, cF = night_dish.extend_window(base.voicing, base.sizing.voicing, preset["night_cut"], (V, F))
        print(name, "OK", json.dumps(night_dish.LAST.get("cut"))[:900], flush=True)
    except Exception as exc:                       # noqa: BLE001
        print(name, "FAILED", exc, flush=True)
        # find where: rebuild without the check and list the rings of the intersecting faces
        keep = meshutil.self_intersections
        meshutil.self_intersections = lambda *a, **k: 0
        try:
            cV, cF = night_dish.extend_window(base.voicing, base.sizing.voicing, preset["night_cut"], (V, F))
        finally:
            meshutil.self_intersections = keep
        print(" debug0", json.dumps(night_dish.LAST.get("debug0")), flush=True)
        n = len(base.voicing.outline)
        tree = meshutil.bvh(cV, cF)
        from mathutils.bvhtree import BVHTree
        pairs = tree.overlap(tree)
        T = cF
        bad = []
        for a_, b_ in pairs:
            if a_ >= b_ or set(T[a_]) & set(T[b_]):
                continue
            if meshutil._tri_tri_intersect(cV[T[a_]], cV[T[b_]], 1e-7):
                bad.append((a_, b_))
        rings_of = lambda f: sorted({int(i) // n for i in T[f] if i < len(cV) - 2})     # noqa: E731
        pts_of = lambda f: sorted({int(i) % n for i in T[f] if i < len(cV) - 2})        # noqa: E731
        from collections import Counter
        cr = Counter()
        cp = Counter()
        for a_, b_ in bad[:20000]:
            for r in rings_of(a_) + rings_of(b_):
                cr[r] += 1
            for p in pts_of(a_) + pts_of(b_):
                cp[p // 10 * 10] += 1
        print(" overlapping face pairs (bbox):", len(bad), "rings:", cr.most_common(12), "points:", cp.most_common(12), flush=True)
        R = np.stack([fx, fy, fz], axis=1)
        out = np.asarray(base.voicing.outline)
        Rm = np.stack([fx, fy, fz], axis=1)
        for a_, b_ in bad[:8]:
            print("  pair", [(int(i) // n, int(i) % n) for i in T[a_]], [(int(i) // n, int(i) % n) for i in T[b_]],
                  np.round(((cV[T[a_]].mean(0) - o) @ Rm), 2), flush=True)
        print(" outline n", n, "angles of busy points:", [(p, round(float(np.degrees(out[p, 2])), 1)) for p, _ in cp.most_common(6)], flush=True)
