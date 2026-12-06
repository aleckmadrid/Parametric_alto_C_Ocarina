"""Scratch: glossy cutaway along the windway's mid-plane (the voicing frame's y = 0), seen three-quarter and square on.
blender -b --factory-startup --python glossy_cut.py -- FRAME.json L ID [ID ...]"""
import json, math, pathlib, sys
import bpy, bmesh
import numpy as np
from mathutils import Vector
MAIN = pathlib.Path("/Volumes/Projects_SS/Parametric_alto_C_Ocarina")
sys.path.insert(0, str(MAIN / ".claude/worktrees/ocarina-low-voicing-dish-009b14/Analizes_ocarinas/Low_voicing"))
import round_views as rv
a = sys.argv[sys.argv.index("--") + 1:]
frame = tuple(np.asarray(x, float) for x in json.load(open(a[0])))
o, fx, fy, fz = frame
L = float(a[1])
R = np.column_stack([fx, fy, fz])                      # body -> voicing frame (x along the jet from the labium, z out of the wall)
frame = (np.zeros(3), np.array([1.0, 0, 0]), np.array([0, 1.0, 0]), np.array([0, 0, 1.0]))
aim = np.array([-7.0, 0.0, 0.5])                     # between the windway and the window
dist = 38.0 * rv.LENS / 36.0
def cam(side_deg, up_deg, along_deg):
    s, u, w = (math.radians(x) for x in (side_deg, up_deg, along_deg))
    d = np.array([math.sin(w), math.cos(s) * math.cos(u), math.sin(u)])
    return aim + dist * d / np.linalg.norm(d)
views = {"cut34": (cam(0.0, 36.0, 20.0), aim, (0.0, 0.0, 1.0)), "cut_square": (cam(0.0, 3.0, 0.0), aim, (0.0, 0.0, 1.0))}
for bid in a[2:]:
    V, F = rv.read_stl(MAIN / "addon_out" / bid / f"{bid}.stl")
    V = (np.asarray(V, float) - o) @ R
    lo, hi = V.min(axis=0) - 5.0, V.max(axis=0) + 5.0
    hV, hF, _ = rv.meshutil.boolean((V, np.asarray(F)), rv.meshutil.box_local(lo[0], hi[0], lo[1], 0.137, lo[2], hi[2]), "INTERSECT")
    capf = np.all(np.abs(hV[hF][:, :, 1] - 0.137) < 1e-4, axis=1)
    scene = rv.render._reset_scene()
    ob = rv.meshutil.object_from_arrays("_rv_gbody", hV, hF[~capf])
    cp = rv.meshutil.object_from_arrays("_rv_cap", hV, hF[capf])
    ob.data.shade_smooth()
    try:
        ob.data.set_sharp_from_angle(angle=math.radians(35.0))
    except AttributeError:
        pass
    for o_ in scene.objects:
        if o_.name not in ("_rv_gbody", "_rv_cap", "_rv_cam", "_rv_light"):
            o_.hide_render = True
    rv.glossy_setup(scene, ob, frame, "cycles")
    m = bpy.data.materials.new("_cut"); m.use_nodes = True
    nt = m.node_tree; nt.nodes.clear()
    em, out = nt.nodes.new("ShaderNodeEmission"), nt.nodes.new("ShaderNodeOutputMaterial")
    em.inputs[0].default_value = (0.86, 0.84, 0.78, 1.0); em.inputs[1].default_value = 0.9
    nt.links.new(em.outputs[0], out.inputs[0])
    cp.data.materials.append(m)
    for key, (pos, at, up) in views.items():
        rv.place_camera(scene, np.asarray(pos), np.asarray(at), np.asarray(up))
        scene.render.filepath = str(MAIN / "addon_renders" / bid / f"glossy_{key}.png")
        rv.render._write_retry(lambda: bpy.ops.render.render(write_still=True))
    print("done", bid, flush=True)
