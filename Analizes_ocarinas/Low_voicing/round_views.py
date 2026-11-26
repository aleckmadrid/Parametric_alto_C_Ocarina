"""Round bowl run (2026-11-25): four views matched to the owner's photo of the blue ceramic ocarina
(reference_photos/round_bowl_targets/target_3_blue_ceramic_round_bowl_four_views.png), each rendered twice:

    matte  : the add-on's Workbench look (flat faces, studio light, cavity), as the other pictures of series 3
    glossy : a dark blue glossy glaze under one large soft light from the neck side (Cycles or EEVEE), smooth shading split at
             35 deg: the photo shows the form through its highlights, and a matte grey render hides exactly that

The body is read back from the trial's STL (addon_out/P4-80-<trial>/P4-80-<trial>.stl) and placed in the voicing frame saved by
the build (night_grids/P4_<trial>.npz), so a trial's views can be made again without building it.

    blender -b --factory-startup --python Analizes_ocarinas/Low_voicing/round_views.py -- s3-xA1 [s3-xB1 ...] [--engine eevee|cycles]

Writes images_s3/P4_<trial>_rv_<view>.png (matte) and _rg_<view>.png (glossy), views: face, tail34, bulb34, low.
Experiment code; no add-on file is changed.
"""
from __future__ import annotations

import math
import os
import pathlib
import sys
import time

import numpy as np

import bpy
from mathutils import Matrix, Vector

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(ROOT))
from ocarina_addon import meshutil, render  # noqa: E402

IMG = HERE / "images_s3"
GRIDS = HERE / "night_grids"
SIZE = 640
LENS = 100.0                       # mm on a 36 mm sensor: a macro look, little distortion, as the photo
FIELD = 54.0                       # mm across the picture at the aim point


def read_stl(path):
    """Binary STL -> (V, F) with the corners welded (smooth shading needs shared vertices)."""
    data = pathlib.Path(path).read_bytes()
    n = int(np.frombuffer(data, np.uint32, 1, 80)[0])
    rec = np.frombuffer(data, np.dtype([("n", "<f4", 3), ("v", "<f4", (3, 3)), ("a", "<u2")]), n, 84)
    P = rec["v"].reshape(-1, 3).astype(float)
    key = np.round(P / 1e-4).astype(np.int64)
    _, first, inv = np.unique(key, axis=0, return_index=True, return_inverse=True)
    return P[first], inv.reshape(-1, 3)


def views_for(frame, L):
    """name: (camera position, aim point, up). The photo's four angles: straight at the face and close (a little from beyond
    the labium, as the photo, which shows the neck-side wall inside the hole); three-quarter from the tail side and from the
    bulb side; low and grazing from beyond the labium, back toward the neck."""
    o, fx, fy, fz = frame
    ts = 1.0
    aim = o + (6.5 - L) * fx + 4.0 * fz                    # just beyond the window's centre, on the rule's outer face
    dist = FIELD * LENS / 36.0

    def cam(tilt_down_deg, side_deg, side_sign):
        t, s = math.radians(tilt_down_deg), math.radians(side_deg)
        d = math.cos(t) * fz + math.sin(t) * fx                       # tilted toward beyond the labium
        d = math.cos(s) * d + math.sin(s) * side_sign * fy            # then toward one side
        d = d / np.linalg.norm(d)
        return aim + dist * d

    return {"face": (cam(22.0, 0.0, 1.0), aim, -fx),
            "tail34": (cam(18.0, 38.0, ts), aim, -fx),
            "bulb34": (cam(18.0, 38.0, -ts), aim, -fx),
            "low": (cam(62.0, 0.0, 1.0), aim + 1.5 * fx, -fx + 0.5 * fz)}


def place_camera(scene, pos, aim, up):
    cam = bpy.data.objects.get("_rv_cam")
    if cam is None:
        cam = bpy.data.objects.new("_rv_cam", bpy.data.cameras.new("_rv_cam"))
        scene.collection.objects.link(cam)
    cam.data.type = "PERSP"
    cam.data.lens = LENS
    cam.data.sensor_width = 36.0
    cam.data.clip_start, cam.data.clip_end = 1.0, 3000.0
    look = Vector(tuple(aim - pos)).normalized()
    right = look.cross(Vector(tuple(up))).normalized()
    upv = right.cross(look).normalized()
    rot = Matrix((right, upv, -look)).transposed()
    cam.matrix_world = Matrix.Translation(Vector(tuple(pos))) @ rot.to_4x4()
    scene.camera = cam
    scene.render.resolution_x = scene.render.resolution_y = SIZE
    scene.render.resolution_percentage = 100
    return cam


def glossy_setup(scene, obj, frame, engine):
    o, fx, fy, fz = frame
    if engine == "eevee":
        scene.render.engine = "BLENDER_EEVEE"
        try:
            scene.eevee.taa_render_samples = 64
            scene.eevee.use_raytracing = True
        except AttributeError:
            pass
    else:
        scene.render.engine = "CYCLES"
        scene.cycles.device = "CPU"
        scene.cycles.samples = 48
        scene.cycles.use_denoising = True
        scene.cycles.max_bounces = 4
    scene.view_settings.view_transform = "Standard"
    scene.view_settings.look = "None"
    scene.render.film_transparent = False
    if scene.world is None:
        scene.world = bpy.data.worlds.new("rv_world")
    w = scene.world
    w.use_nodes = True
    bg = w.node_tree.nodes.get("Background")
    bg.inputs[0].default_value = (0.012, 0.012, 0.014, 1.0)
    bg.inputs[1].default_value = 1.0
    mat = bpy.data.materials.get("rv_glaze") or bpy.data.materials.new("rv_glaze")
    mat.use_nodes = True
    nt = mat.node_tree
    bsdf = nt.nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = (0.018, 0.07, 0.32, 1.0)
    bsdf.inputs["Roughness"].default_value = 0.21
    for key in ("Specular IOR Level", "Specular"):
        if key in bsdf.inputs:
            bsdf.inputs[key].default_value = 0.6
    if "Coat Weight" in bsdf.inputs:
        bsdf.inputs["Coat Weight"].default_value = 0.35
        bsdf.inputs["Coat Roughness"].default_value = 0.08
    obj.data.materials.clear()
    obj.data.materials.append(mat)
    # one soft light, from the neck side and above (as the photo's highlights: crescents on the bowl's far slope)
    li = bpy.data.objects.get("_rv_light")
    if li is None:
        ld = bpy.data.lights.new("_rv_light", "AREA")
        li = bpy.data.objects.new("_rv_light", ld)
        scene.collection.objects.link(li)
    li.data.shape = "DISK"
    li.data.size = 240.0
    li.data.energy = 1.4e6
    aim = o + (6.5 - 8.89) * fx + 4.0 * fz
    d = 0.62 * fz - 0.70 * fx + 0.25 * fy
    d = d / np.linalg.norm(d)
    pos = aim + 260.0 * d
    look = Vector(tuple(aim - pos)).normalized()
    right = look.cross(Vector(tuple(fy))).normalized()
    upv = right.cross(look).normalized()
    li.matrix_world = Matrix.Translation(Vector(tuple(pos))) @ Matrix((right, upv, -look)).transposed().to_4x4()
    li.hide_render = False


def main(argv):
    engine = "cycles"
    if "--engine" in argv:
        engine = argv[argv.index("--engine") + 1]
        argv = [a for a in argv if a not in ("--engine", engine)]
    only = None
    if "--only" in argv:                                   # matte or glossy
        only = argv[argv.index("--only") + 1]
        argv = [a for a in argv if a not in ("--only", only)]
    for name in argv:
        t0 = time.time()
        bid = f"P4-80-{name}"
        stl = ROOT / "addon_out" / bid / f"{bid}.stl"
        g = np.load(GRIDS / f"P4_{name}.npz")
        frame = tuple(np.asarray(a, float) for a in g["frame"])
        L = float(g["L"])
        V, F = read_stl(stl)
        views = views_for(frame, L)
        if only != "glossy":
            # matte: the add-on's own Workbench settings (flat faces), with the chamber dark as in the other pictures
            scene = render._reset_scene()
            ob = meshutil.object_from_arrays("_rv_body", V, F)
            ob.data.shade_flat()
            ob.color = (0.78, 0.74, 0.62, 1.0)
            for o_ in scene.objects:
                if o_.name not in ("_rv_body", "_rv_cam"):
                    o_.hide_render = True
            for key, (pos, aim, up) in views.items():
                place_camera(scene, pos, aim, up)
                scene.render.filepath = str(IMG / f"P4_{name}_rv_{key}.png")
                render._write_retry(lambda: bpy.ops.render.render(write_still=True))
            m = ob.data
            bpy.data.objects.remove(ob, do_unlink=True)
            bpy.data.meshes.remove(m)
        if only != "matte":
            scene = bpy.context.scene
            ob = meshutil.object_from_arrays("_rv_gbody", V, F)
            me = ob.data
            me.shade_smooth()
            try:
                me.set_sharp_from_angle(angle=math.radians(35.0))
            except AttributeError:
                pass
            for o_ in scene.objects:
                if o_.name not in ("_rv_gbody", "_rv_cam", "_rv_light"):
                    o_.hide_render = True
            glossy_setup(scene, ob, frame, engine)
            for key, (pos, aim, up) in views.items():
                place_camera(scene, pos, aim, up)
                scene.render.filepath = str(IMG / f"P4_{name}_rg_{key}.png")
                render._write_retry(lambda: bpy.ops.render.render(write_still=True))
            bpy.data.objects.remove(ob, do_unlink=True)
            bpy.data.meshes.remove(me)
        print(f"[round_views] {name}: {time.time() - t0:.0f} s ({engine})", flush=True)


if __name__ == "__main__":
    main(sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else [])
    sys.stdout.flush()
