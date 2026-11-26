"""Round bowl run: test a trial's skin (the thickness field: rdish, crest, pad) without building the body (Blender).

    blender -b --factory-startup --python Analizes_ocarinas/Low_voicing/round_skin_test.py -- s3-xE1 [s3-xG2 ...]

Prints the skin's self-intersections (the add-on refuses a skin that intersects itself), the wall's least and most, and the
record of round_skin.
"""
import json
import pathlib
import sys

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import round_bowl_trials as mt  # noqa: E402
import night_dish  # noqa: E402
from ocarina_addon import kernel_bridge, meshutil, presets as presets_mod, shell_edit  # noqa: E402

P = kernel_bridge.load_params()
for name in sys.argv[sys.argv.index("--") + 1:]:
    what, over, par, _ = mt.s3.trial_spec("P4", name)
    preset = dict(presets_mod.get_preset("P4"), **over)
    night_dish._SKIN.clear()
    Q = mt.nt.lv.params_with(P, par)
    base = shell_edit.base_parts(preset, 80.0, params=Q, verbose=False)
    wall = float(Q["hole_rules"]["wall_at_holes_mm"])
    vs = base.voicing
    o, fx, fy, fz = (np.asarray(a, float) for a in vs.frame)
    half = 0.5 * float(base.sizing.voicing.window_length_mm)
    night_dish.LAST.clear()
    V, F, w = night_dish.night_skin(base.cavity, wall, float(preset["wall_front_less_mm"]), float(preset["wall_back_more_mm"]),
                                    (o - half * fx, fx, fz, half), preset.get("night_skin") or {})
    bad = meshutil.self_intersections(V, F)
    sk = night_dish.LAST.get("skin", {})
    print("RES", name, "self-intersections", bad, f"wall least {float(w.min()):.3f} most {float(w.max()):.3f}",
          json.dumps({k: sk.get(k) for k in ("rdish", "crest", "pad")}, default=float), flush=True)
