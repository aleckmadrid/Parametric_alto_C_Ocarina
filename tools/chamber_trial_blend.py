"""A .blend to look inside a built chamber trial: the body whole and cut open three ways, and its air, side by side.

    blender -b --factory-startup --python tools/chamber_trial_blend.py -- eclipse-sheet [spencer-wide-flanks ...]

Reads the trial's build in addon_out/ (tools/prototype_cone_neck.py --chamber-trial NAME) and writes
<body id>-review.blend beside it, in the owner's frame: neck up (+Z), finger holes to the front (-Y).
The cuts are for looking only. Nothing here is read back by the add-on.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import bpy
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from ocarina_addon import export, meshutil                               # noqa: E402
from tools.prototype_cone_neck import CHAMBER_TRIALS, TO_OWNER_VIEW      # noqa: E402
from tools.prototype_neck_collar import BODY_COLOR                       # noqa: E402

PREFIX = "P4-bowl-sculpt-grip-75-cone-neck-lean-exp-"
AIR_COLOR = (0.35, 0.6, 0.9, 1.0)
SPACING_MM = 170.0
BIG = 500.0


def cut_planes(trial: dict) -> tuple:
    """Where to cut (build frame, mm): the height under which the deck is lifted off, and the planes across and along."""
    sheet, walls = trial.get("sheet"), ((trial.get("patches") or {}).get("partitions") or {}).get("walls")
    if sheet:                                           # just over the sheet; through its middle; through its free part
        x0 = trial["window"]["labium"][0]
        return sheet["z_mm"] + 0.5 * sheet["thickness_mm"] + 3.0, x0 + 0.5 * (sheet["start_mm"] + sheet["end_mm"]), 2.0
    if walls:                                           # just over the crests; through the right thumb's wall; down the middle
        return max(w["top_z_mm"] for w in walls.values()) + 3.0, walls["R_thumb"]["x_mm"], 6.5
    return 12.0, 18.0, 6.5


def build(name: str) -> Path:
    body_id = PREFIX + name
    folder = ROOT / "addon_out" / body_id
    trial = json.loads((folder / "cone-neck-checks.json").read_text(encoding="utf-8"))["chamber_trial"]
    body = export.read_stl(str(folder / f"{body_id}.stl"))
    air = export.read_stl(str(folder / f"{body_id}_air_capped.stl"))
    z, x, y = cut_planes(trial)

    def kept(box):
        return meshutil.boolean(body, meshutil.box_local(*box), "INTERSECT")[:2]

    pieces = [("1 Whole body", body, BODY_COLOR),
              (f"2 Finger deck lifted off (cut at height {z:.1f} mm)", kept((-BIG, BIG, -BIG, BIG, -BIG, z)), BODY_COLOR),
              (f"3 Cut across the body ({x:+.1f} mm from the labium, tail half)", kept((x, BIG, -BIG, BIG, -BIG, BIG)), BODY_COLOR),
              (f"4 Cut along the body (the half away from the neck, at {y:+.1f} mm)", kept((-BIG, BIG, y, BIG, -BIG, BIG)), BODY_COLOR),
              ("5 Chamber air (holes and window capped)", air, AIR_COLOR)]
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    for i, (label, (V, F), color) in enumerate(pieces):
        ob = meshutil.object_from_arrays(label[:63], np.asarray(V, float), np.asarray(F), collection=scene.collection)
        ob.data.transform(TO_OWNER_VIEW)                # the owner's frame, baked: every object keeps rotation 0
        ob.data.update()
        ob.location.x = i * SPACING_MM                  # side by side; set to 0 to lay a piece over another
        ob.color = color
    scene.unit_settings.system = "METRIC"
    scene.unit_settings.scale_length = 0.001
    path = folder / f"{body_id}-review.blend"
    bpy.ops.wm.save_as_mainfile(filepath=str(path), compress=True)
    return path


if __name__ == "__main__":
    names = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    for bad in [n for n in names if n not in CHAMBER_TRIALS]:
        raise SystemExit(f"unknown chamber trial {bad!r}; one of {', '.join(CHAMBER_TRIALS)}")
    for n in names or ["eclipse-sheet"]:
        print(f"wrote {build(n)}")
