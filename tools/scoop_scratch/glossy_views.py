"""Scratch: the photo-matched glossy views (round_views.py of the low-voicing worktree) for bodies of the main checkout.
blender -b --factory-startup --python glossy_views.py -- FRAME.json L ID [ID ...]"""
import json, math, pathlib, sys
import bpy
import numpy as np
MAIN = pathlib.Path("/Volumes/Projects_SS/Parametric_alto_C_Ocarina")
sys.path.insert(0, str(MAIN / ".claude/worktrees/ocarina-low-voicing-dish-009b14/Analizes_ocarinas/Low_voicing"))
import round_views as rv
a = sys.argv[sys.argv.index("--") + 1:]
frame = tuple(np.asarray(x, float) for x in json.load(open(a[0])))
views = rv.views_for(frame, float(a[1]))
for bid in a[2:]:
    V, F = rv.read_stl(MAIN / "addon_out" / bid / f"{bid}.stl")
    scene = rv.render._reset_scene()
    ob = rv.meshutil.object_from_arrays("_rv_gbody", V, F)
    ob.data.shade_smooth()
    try:
        ob.data.set_sharp_from_angle(angle=math.radians(35.0))
    except AttributeError:
        pass
    for o_ in scene.objects:
        if o_.name not in ("_rv_gbody", "_rv_cam", "_rv_light"):
            o_.hide_render = True
    rv.glossy_setup(scene, ob, frame, "cycles")
    for key, (pos, aim, up) in views.items():
        rv.place_camera(scene, pos, aim, up)
        scene.render.filepath = str(MAIN / "addon_renders" / bid / f"glossy_{key}.png")
        rv.render._write_retry(lambda: bpy.ops.render.render(write_still=True))
    print("done", bid, flush=True)
