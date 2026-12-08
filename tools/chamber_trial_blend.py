"""A .blend to look inside a built chamber trial: the body whole and cut open three ways, and its air, side by side.

    blender -b --factory-startup --python tools/chamber_trial_blend.py -- eclipse-sheet [spencer-wide-flanks ...]

Reads the trial's build in addon_out/ (tools/prototype_cone_neck.py --chamber-trial NAME) and writes
<body id>-review.blend beside it, in the owner's frame: neck up (+Z), finger holes to the front (-Y), and pictures
<body id>-review-*.png: the row of pieces, the open deck, and a look into each thumb hole.
Pieces 6 and 7 are not in the owner's frame: they stand as on the printer (bulb on the bed at z = 0, upright and leant
until the neck touches the bed), cut along, with the faces that hang past the 45 degree line in red
(tools/print_pose_study.py).
A body with inward tubes gets pieces 8 and 9 (2026-12-08), in the owner's frame: the finger deck seen from inside with
the tubes on it, and the body cut by a plane through the tubes; pictures *-tubes-deck.png and *-tubes-cut.png.
A body with a chamber bypass (chamber_bypass, 2026-12-08) gets three more pieces, in the owner's frame: the body cut along
the bypass through the hole's centre (the hole, the pocket or trunk, its slot or mouth), the thumb deck cut at half
the bypass's depth (its plan from inside) and the bypass's walls alone; pictures *-bypass-cut.png and *-bypass-plan.png.
A body with a passage through the sheet (sheet_passages, 2026-12-08) gets two more pieces per passage, in the owner's
frame: the body cut through the hole's axis along the body and across it (the hole, the passage and the sheet);
pictures *-passage-<hole>-along.png and *-passage-<hole>-across.png.
The cuts are for looking only. Nothing here is read back by the add-on.
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

import bpy
import numpy as np
from mathutils import Vector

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
        return sheet.get("top_z_mm", sheet["z_mm"] + 0.5 * sheet["thickness_mm"]) + 3.0, x0 + 0.5 * (sheet["start_mm"] + sheet["end_mm"]), 2.0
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
        ob.data.set_sharp_from_angle(angle=math.radians(30.0))   # smooth skin, crisp rims: shading everything smooth drew
        ob.data.update()                                #   saw-teeth round every bore on 2026-12-06 (long thin triangles)
        ob.location.x = i * SPACING_MM                  # side by side; set to 0 to lay a piece over another
        ob.color = color
    print_poses(name, trial, pieces[3][1], len(pieces), scene)
    holes = json.loads((folder / f"{body_id}.json").read_text(encoding="utf-8"))["measurements"]["holes"]
    tubed = tube_pieces(body, [h for h in holes if h.get("tube_kernel_mm", 0.0) > 0.0], len(pieces) + 2, scene)
    bypass_at = len(pieces) + 2 + (2 if tubed else 0)
    bypass = bypass_pieces(body, trial.get("bypass"), folder / f"{body_id}_bypass.stl", bypass_at, scene)
    passages_at = bypass_at + (3 if bypass else 0)
    passage = passage_pieces(body, (trial.get("sheet") or {}).get("passages") or {}, passages_at, scene)
    scene.unit_settings.system = "METRIC"
    scene.unit_settings.scale_length = 0.001
    path = folder / f"{body_id}-review.blend"
    bpy.ops.wm.save_as_mainfile(filepath=str(path), compress=True)
    pictures(folder / f"{body_id}-review", trial, len(pieces) + 2 if tubed else None, (bypass_at, bypass) if bypass else None,
             (passages_at, passage) if passage else None)
    return path


def passage_pieces(body, passages: dict, first: int, scene) -> list:
    """Two pieces per passage through the sheet (2026-12-08): the body cut by the vertical plane through the hole's inner
    end along the body (the -y half, its cut face toward +y) and across it (the +x half, its cut face toward -x).
    Returns [(hole, inner end, where the pieces are)], empty for a body without a passage."""
    out = []
    for name, rec in passages.items():
        c = np.asarray(rec["inner_end"], float)
        cuts = [(f"{first + 1 + 2 * len(out)} {name} passage, cut along the body", (-BIG, BIG, -BIG, c[1], -BIG, BIG)),
                (f"{first + 2 + 2 * len(out)} {name} passage, cut across the body", (c[0], BIG, -BIG, BIG, -BIG, BIG))]
        for i, (label, box) in enumerate(cuts):
            V, F = meshutil.boolean(body, meshutil.box_local(*box), "INTERSECT")[:2]
            ob = meshutil.object_from_arrays(label[:63], np.asarray(V, float), np.asarray(F), collection=scene.collection)
            ob.data.transform(TO_OWNER_VIEW)
            ob.data.set_sharp_from_angle(angle=math.radians(30.0))
            ob.data.update()
            ob.location.x = (first + 2 * len(out) + i) * SPACING_MM
            ob.color = BODY_COLOR
        out.append((name, c, first + 2 * len(out)))
    return out


def bypass_frame(bp: dict):
    """The bypass's frame (build frame): origin at the hole's inner centre, along, across, into the chamber."""
    f = bp["frame"]
    return tuple(np.asarray(f[k], float) for k in ("origin", "along", "across", "into_chamber"))


def bypass_pieces(body, bp: dict | None, stl: Path, first: int, scene) -> dict | None:
    """Three more pieces for a body with a chamber bypass (2026-12-08): the body cut along the bypass's centre line
    (the half on the -across side, its cut face toward +across), the thumb deck cut at half the bypass's depth over the
    face (the mean of its two ends), and the bypass's walls alone. Returns where to look, or None for a body without a bypass."""
    if not bp:
        return None
    o, es, eu, up = bypass_frame(bp)
    w_mid = bp["face_at_hole_mm"] + 0.5 * (bp["face_rise_mm"] + bp["depth_mm"])      # the face rises along it: mid of both ends
    local = lambda box: (meshutil.frame_points(box[0], o, es, eu, up), box[1])
    s0, s1 = bp["box_s_mm"]
    pieces = [(f"{first + 1} Cut along the bypass at {bp['hole']}'s centre", meshutil.boolean(body, local(meshutil.box_local(-BIG, BIG, -BIG, 0.0, -BIG, BIG)), "INTERSECT")[:2]),
              (f"{first + 2} Thumb deck cut at half the bypass's depth", meshutil.boolean(body, local(meshutil.box_local(-BIG, BIG, -BIG, BIG, -BIG, w_mid)), "INTERSECT")[:2])]
    if stl.exists():
        pieces.append((f"{first + 3} The bypass's walls alone", export.read_stl(str(stl))))
    for i, (label, (V, F)) in enumerate(pieces):
        ob = meshutil.object_from_arrays(label[:63], np.asarray(V, float), np.asarray(F), collection=scene.collection)
        ob.data.transform(TO_OWNER_VIEW)
        ob.data.set_sharp_from_angle(angle=math.radians(30.0))
        ob.data.update()
        ob.location.x = (first + i) * SPACING_MM
        ob.color = BODY_COLOR
    return dict(centre=o + es * 0.5 * (s0 + s1) + up * w_mid, across=eu, up=up, span=max(s1 - s0, 20.0) + 2 * abs(s0) + 12.0)


def tube_plane(tubes: list) -> tuple:
    """A vertical plane (build frame) through the inward tubes: the line y = a + b x fitted to their mid points. Returns
    (a, b) and each tube's distance from the plane against its bore radius."""
    mid = np.array([np.asarray(h["centre"], float) - 0.5 * h["tube_kernel_mm"] * np.asarray(h["axis"], float) for h in tubes])
    b, a = np.polyfit(mid[:, 0], mid[:, 1], 1) if len(np.unique(mid[:, 0].round(3))) > 1 else (0.0, float(mid[0, 1]))
    off = (mid[:, 1] - (a + b * mid[:, 0])) / math.hypot(1.0, b)
    return float(a), float(b), {h["name"]: (float(o), 0.5 * h["d_kernel_mm"]) for h, o in zip(tubes, off)}


def tube_pieces(body, tubes: list, first: int, scene) -> bool:
    """Two more pieces for a body with inward tubes (2026-12-08): the finger deck seen from inside with the tubes standing
    on it, and the body cut by a vertical plane through the tubes (a tube whose axis is off the plane by more than its
    bore's radius shows its outside, not its bore). Nothing when the body has no tube."""
    if not tubes:
        return False
    z = min(float((np.asarray(h["centre"], float) - h["tube_kernel_mm"] * np.asarray(h["axis"], float))[2]) for h in tubes) - 2.0
    a, b, off = tube_plane(tubes)
    half = meshutil.box_local(-BIG, BIG, 0.0, BIG, -BIG, BIG)                 # y > 0, then turned and moved onto the plane
    t = math.atan(b)
    R = np.array([[math.cos(t), -math.sin(t), 0.0], [math.sin(t), math.cos(t), 0.0], [0.0, 0.0, 1.0]])
    half = (np.asarray(half[0], float) @ R.T + np.array([0.0, a, 0.0]), half[1])
    print("tube plane y = %.2f + %.4f x; off the plane / bore radius, mm: " % (a, b)
          + ", ".join(f"{n} {o:+.1f} / {r:.1f}" for n, (o, r) in off.items()), flush=True)
    cut = sorted(n for n, (o, r) in off.items() if abs(o) < r)
    pieces = [(f"{first + 1} Finger deck from inside, the tubes (over {z:.1f} mm)",
               meshutil.boolean(body, meshutil.box_local(-BIG, BIG, -BIG, BIG, z, BIG), "INTERSECT")[:2]),
              (f"{first + 2} Cut through the tubes ({', '.join(cut) or 'none'} through the bore)",
               meshutil.boolean(body, half, "INTERSECT")[:2])]
    for i, (label, (V, F)) in enumerate(pieces):
        ob = meshutil.object_from_arrays(label[:63], np.asarray(V, float), np.asarray(F), collection=scene.collection)
        ob.data.transform(TO_OWNER_VIEW)
        ob.data.set_sharp_from_angle(angle=math.radians(30.0))
        ob.data.update()
        ob.location.x = (first + i) * SPACING_MM
        ob.color = BODY_COLOR
    return True


def print_poses(name: str, trial: dict, half, first: int, scene) -> None:
    """The cut-along half standing as on the printer, once per pose, the hanging faces in red (a material: it shows in
    the viewport's default colouring)."""
    from tools import print_pose_study as pp                                    # here: that module imports this one
    window = trial.get("window") or pp.load("pockets")["trial"]["window"]          # every trial has the same voicing
    frame = {k: np.asarray(v, float) for k, v in window.items()}
    whole = pp.load(name)
    V, F = np.asarray(half[0], float), np.asarray(half[1])
    c, n, _ = pp.face_geometry(V, F)
    on_cut = (n[:, 1] < -0.999) & (np.abs(c[:, 1] - c[n[:, 1] < -0.999, 1].max()) < 1e-3)
    materials = []
    for label, color in (("printed", BODY_COLOR), ("hanging", (0.9, 0.08, 0.05, 1.0))):
        materials.append(bpy.data.materials.new(label))
        materials[-1].diffuse_color = color
    for i, (pose, lean) in enumerate((("upright", 0.0), ("leant to the bed", pp.lean_to_bed(whole["V"], frame, whole["voicing"])))):
        up = pp.up_vector(frame, lean)
        back = np.array([0.0, 1.0, 0.0]) - up[1] * up                              # the cut face to the front (-Y)
        back /= np.linalg.norm(back)
        W = V @ np.stack([np.cross(back, up), back, up], axis=1)
        W[:, 2] -= (np.asarray(whole["V"], float) @ up).min()                      # the bed at z = 0
        ob = meshutil.object_from_arrays(f"{first + 1 + i} Print pose {pose} ({lean:.0f} deg), hanging faces red"[:63], W, F, collection=scene.collection)
        for m in materials:
            ob.data.materials.append(m)
        ob.data.polygons.foreach_set("material_index", (pp.hanging(n, up) & ~on_cut).astype(np.int32))
        ob.data.set_sharp_from_angle(angle=math.radians(30.0))
        ob.data.update()
        ob.location.x = (first + i) * SPACING_MM
        ob.color = BODY_COLOR


def pictures(stem: Path, trial: dict, tubes_at: int | None = None, bypass=None, passage=None) -> None:
    """Check views of the saved scene (the camera is not saved). tubes_at: the place of the first tube piece, if any.
    bypass: (the place of the first bypass piece, where to look), if any."""
    scene = bpy.context.scene
    scene.render.engine = "BLENDER_WORKBENCH"
    shading = scene.display.shading
    shading.light, shading.color_type, shading.show_cavity, shading.cavity_type = "STUDIO", "OBJECT", True, "BOTH"
    camera = bpy.data.objects.new("camera", bpy.data.cameras.new("camera"))
    camera.data.type, camera.data.clip_end = "ORTHO", 5000.0
    scene.collection.objects.link(camera)
    scene.camera = camera
    views = [("row", (2.0 * SPACING_MM, -800.0, 15.0), (2.0 * SPACING_MM, 0.0, 15.0), 5.1 * SPACING_MM, (2000, 620)),
             ("open-deck", (SPACING_MM - 30.0, -600.0, 5.0), (SPACING_MM - 30.0, 0.0, 5.0), 150.0, (1500, 900)),
             ("print-poses", (5.5 * SPACING_MM, -800.0, 75.0), (5.5 * SPACING_MM, 0.0, 75.0), 2.1 * SPACING_MM, (1700, 900))]
    for h in trial["holes"]:
        if "thumb" in h["name"]:                         # straight into the bore of the whole body, from outside
            c, a = (TO_OWNER_VIEW @ Vector(h["centre"]), TO_OWNER_VIEW.to_3x3() @ Vector(h["axis"]))
            views.append((f"into-{h['name']}", c + 200.0 * a, c, 2.2 * h["diameter_mm"], (900, 900)))
    if tubes_at is not None:                             # the deck from inside (from behind, +Y); the tube cut from above (+Z)
        x = tubes_at * SPACING_MM - 25.0
        views += [("tubes-deck", (x, 600.0, 0.0), (x, 0.0, 0.0), 190.0, (1500, 900)),
                  ("tubes-cut", (x + SPACING_MM, -10.0, 600.0), (x + SPACING_MM, -10.0, 0.0), 190.0, (1500, 900))]
    if bypass is not None:                               # the cut face from +across; the deck from inside, along +into the chamber
        at, look = bypass
        R = TO_OWNER_VIEW.to_3x3()
        for i, (name, normal) in enumerate((("bypass-cut", look["across"]), ("bypass-plan", look["up"]))):
            c = TO_OWNER_VIEW @ Vector(look["centre"]) + Vector(((at + i) * SPACING_MM, 0.0, 0.0))
            views.append((name, c + 400.0 * (R @ Vector(normal)), c, look["span"], (1500, 1000)))
    if passage is not None:                              # each passage cut, seen square on its cut face
        R = TO_OWNER_VIEW.to_3x3()
        for hole, c, at in passage[1]:
            for i, (side, normal) in enumerate((("along", (0.0, 1.0, 0.0)), ("across", (-1.0, 0.0, 0.0)))):
                t = TO_OWNER_VIEW @ Vector(c + np.array([0.0, 0.0, 12.0])) + Vector(((at + i) * SPACING_MM, 0.0, 0.0))
                views.append((f"passage-{hole}-{side}", t + 400.0 * (R @ Vector(normal)), t, 60.0, (1200, 1000)))
    for name, where, target, scale, size in views:
        shading.color_type = "MATERIAL" if name == "print-poses" else "OBJECT"     # the red faces are a material
        camera.location = where
        camera.rotation_euler = (Vector(target) - Vector(where)).to_track_quat("-Z", "Y").to_euler()
        camera.data.ortho_scale = scale
        scene.render.resolution_x, scene.render.resolution_y = size
        scene.render.filepath = f"{stem}-{name}.png"
        bpy.ops.render.render(write_still=True)
    bpy.data.objects.remove(camera, do_unlink=True)


if __name__ == "__main__":
    _a, _b, _off = tube_plane([dict(name=n, centre=[x, 1.0 + 0.5 * x, 9.0], axis=[0.0, 0.0, 1.0], tube_kernel_mm=8.0, d_kernel_mm=4.0)
                               for n, x in (("p", 0.0), ("q", 10.0))])          # self-check: two tubes on y = 1 + x / 2
    assert abs(_a - 1.0) < 1e-9 and abs(_b - 0.5) < 1e-9 and all(abs(o) < 1e-9 for o, _ in _off.values()), (_a, _b, _off)
    names = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    for bad in [n for n in names if n.rpartition("-v")[0] not in CHAMBER_TRIALS and n not in CHAMBER_TRIALS]:   # NAME-v638: built with --volume 63.8
        raise SystemExit(f"unknown chamber trial {bad!r}; one of {', '.join(CHAMBER_TRIALS)}")
    for n in names or ["eclipse-sheet"]:
        print(f"wrote {build(n)}")
