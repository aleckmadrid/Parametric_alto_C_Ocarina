"""How a chamber trial prints standing on its bulb: which surfaces hang, on which feature, and how far (docs/14).

    blender -b --factory-startup --python tools/print_pose_study.py -- [NAME ...] [--pictures]

Poses: "upright" stands the body on its bulb end, its long axis vertical (the hand-over's proposal); "lean" tips it
toward the neck until the neck's mouth end touches the bed. A sweep of lean angles is reported beside them.
A face hangs when it faces down more than LIMIT_DEG from vertical. Reads the trial builds in addon_out/
(tools/prototype_cone_neck.py --chamber-trial NAME) and writes addon_out/chamber-experiments-2026-12-06/print-poses.json;
--pictures also writes <body id>-pose-<pose>-<cut>.png beside each build, the hanging faces in red.

shortcut: measured on the mesh's faces, not in a slicer (no layers, bridges or support settings); slice the chosen
body before a print.
shortcut: "farthest from support" is the straight distance to the nearest supported edge anywhere on the mesh, so a
hanging patch with no supported edge of its own borrows a neighbour's and reads too short (review of 2026-12-07);
group the hanging faces into patches when a body is chosen for a print.
shortcut: "outside: neck" is every outside face behind the window along the jet, which takes in about 26 mm2 of the
body's flank; split by the neck's own solid if the neck's support is ever priced from this.
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

import bpy
import numpy as np
from mathutils import Matrix, Vector
from mathutils.kdtree import KDTree

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from ocarina_addon import export, meshutil                               # noqa: E402
from tools.chamber_trial_blend import PREFIX, cut_planes                 # noqa: E402
from tools.prototype_cone_neck import CHAMBER_TRIALS                     # noqa: E402

LIMIT_DEG = 47.0            # the 45 degree print rule plus 2 degrees: a face built at 45 degrees must not flicker in and out
FLAT_DEG = 70.0             # hanging and within 20 degrees of level: a shelf or a ceiling
SWEEP_DEG = (0.0, 10.0, 20.0, 30.0, 40.0)
ON_MM = 0.05                # a body face this near the capped air is a face of the chamber or of a bore
NEW_MM = 0.35               # farther than this from the control's air: plastic the trial added (as compare_chamber_trials.py)
OUTSIDE_AS = "spencer"      # the body whose outside every trial must have: the prefab with its stock walls
OUTSIDE_MM = 0.1            # ... within this
BASE_MM = 5.0               # outside faces this near the bed belong to the foot of the print
OUTSIDE = ("outside: neck", "outside: foot", "outside: body")
INSIDE = ("added walls or sheet", "thumb pockets", "under the labium", "chamber shell", "bores",
          "windway roof", "windway floor", "windway sides", "window and ramp")
FEATURES = OUTSIDE + INSIDE
VOICING = ("under the labium", "windway roof", "windway floor", "windway sides", "window and ramp")
OUT = ROOT / "addon_out" / "chamber-experiments-2026-12-06" / "print-poses.json"


def face_geometry(V, F):
    tri = V[F]
    n = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0])
    twice = np.linalg.norm(n, axis=1)
    return tri.mean(axis=1), n / np.maximum(twice, 1e-30)[:, None], 0.5 * twice


def hanging(normals, up, limit_deg=LIMIT_DEG):
    """Faces of plastic that face the bed more than limit_deg from vertical. The normals point out of the plastic."""
    return normals @ up < -math.sin(math.radians(limit_deg))


def up_vector(frame, lean_deg):
    """Up, in the build frame, for a body standing on its bulb (tail up, +x) and leaned toward its neck."""
    x = np.array([1.0, 0.0, 0.0])
    toward_body = frame["jet"] - (frame["jet"] @ x) * x       # the mouth end is behind the jet: it drops as the body leans
    a = math.radians(lean_deg)
    return math.cos(a) * x + math.sin(a) * toward_body / np.linalg.norm(toward_body)


def lean_to_bed(V, frame, voicing):
    """The lean at which the neck's mouth end comes down to the bed the bulb stands on, degrees."""
    u = (V - frame["labium"]) @ frame["jet"]
    mouth = u < -(voicing["window_length_mm"] + voicing["neck"]["length_mm"] - 15.0)

    def gap(deg):
        height = V @ up_vector(frame, deg)
        return height[mouth].min() - height[~mouth].min()

    lo, hi = 0.0, 80.0
    assert gap(lo) > 0.0 > gap(hi), (gap(lo), gap(hi))
    for _ in range(40):
        mid = 0.5 * (lo + hi)
        lo, hi = (mid, hi) if gap(mid) > 0.0 else (lo, mid)
    return 0.5 * (lo + hi)


def load(name):
    folder = ROOT / "addon_out" / (PREFIX + name)
    trial = json.loads((folder / "cone-neck-checks.json").read_text(encoding="utf-8"))["chamber_trial"]
    voicing = json.loads((folder / f"{PREFIX}{name}.json").read_text(encoding="utf-8"))["measurements"]["voicing"]
    V, F = export.read_stl(str(folder / f"{PREFIX}{name}.stl"))
    return dict(name=name, folder=folder, trial=trial, voicing=voicing, V=V, F=F,
                air=export.read_stl(str(folder / f"{PREFIX}{name}_air_capped.stl")))


def label_faces(body, control_air, frame):
    """The feature every face of the finished body belongs to, as an index into FEATURES. "outside: body" is refined
    per pose (neck, foot). Positions are in the voicing frame: u along the jet from the labium, w across, h outward."""
    V, F, trial, voicing = body["V"], body["F"], body["trial"], body["voicing"]
    c, n, _ = face_geometry(V, F)
    rel = c - frame["labium"]
    u, w, h = rel @ frame["jet"], rel @ frame["across"], rel @ frame["outward"]
    air, control, own = meshutil.bvh(*body["air"]), meshutil.bvh(*control_air), meshutil.bvh(V, F)
    label = np.full(len(F), FEATURES.index("outside: body"))
    inside = np.array([air.find_nearest(Vector(p), ON_MM)[0] is not None for p in c])
    label[inside] = FEATURES.index("chamber shell")
    label[inside & (np.linalg.norm(rel, axis=1) < voicing["pocket_blend"]["radius_mm"])] = FEATURES.index("under the labium")
    radius, fade = trial["patches"]["radius_mm"], trial["patches"]["fade_mm"]
    bore = np.zeros(len(F), bool)
    for hole in trial["holes"]:
        to, axis = c - np.asarray(hole["centre"]), np.asarray(hole["axis"])
        s = to @ axis
        off = np.linalg.norm(to - s[:, None] * axis, axis=1)
        if hole["name"] in radius:
            label[inside & (off < radius[hole["name"]] + fade) & (np.abs(s) < 12.0)] = FEATURES.index("thumb pockets")
        bore |= (off < 0.5 * hole["diameter_mm"] + 0.5) & (s > -0.5) & (s < hole["wall_mm"] + 1.0)
    for i in np.flatnonzero(inside & ~bore):
        if control.find_nearest(Vector(c[i]), NEW_MM)[0] is None:
            label[i] = FEATURES.index("added walls or sheet")
    label[bore] = FEATURES.index("bores")
    # the windway: faces behind its exit that look at an opposite wall of the duct
    back, half = -voicing["window_length_mm"], 0.5 * voicing["windway_exit_width_mm"]
    for i in np.flatnonzero(~inside & ~bore & (u < back + 0.3) & (np.abs(w) < half + 0.5)):
        hit = own.ray_cast(Vector(c[i] + 1e-3 * n[i]), Vector(n[i]), 2.0 * half + 1.0)
        if hit[0] is None or n[hit[2]] @ n[i] > -0.8:
            continue
        side = abs(n[i] @ frame["across"]) > 0.7
        if side or hit[3] < voicing["windway_inlet_height_mm"] + 0.6:
            label[i] = FEATURES.index("windway sides" if side else "windway roof" if n[i] @ frame["outward"] < 0.0 else "windway floor")
    cut = voicing["window_cut"]
    bowl = (((u - back - cut["ellipse_centre_xw_mm"]) / (0.5 * cut["ellipse_length_mm"] + 0.5)) ** 2
            + (w / (0.5 * cut["ellipse_width_mm"] + 0.5)) ** 2 < 1.0)
    label[bowl & ~bore & (u > back - 0.3) & (h > -0.6)] = FEATURES.index("window and ramp")
    return label


def outside_from_reference(body, label, reference):
    """The farthest an outside face of the body lies from the reference body's surface, mm, away from the holes (their
    sizes differ from body to body). The trials change the chamber only: this must stay near zero. (2026-12-06: it was
    0.85 mm on the bodies without walls. The left thumb's pocket took the plastic the window's bowl keeps over the
    chamber, and the bowl left a raised pad; thumb_patch_bowl_clear, body.py.)"""
    c, _, _ = face_geometry(body["V"], body["F"])
    far = label == FEATURES.index("outside: body")
    for hole in body["trial"]["holes"] + reference["trial"]["holes"]:     # the reference's holes too: a trial may move a
        to, axis = c - np.asarray(hole["centre"]), np.asarray(hole["axis"])   # hole (a wider tubed subhole, 2026-12-08)
        far &= np.linalg.norm(to - (to @ axis)[:, None] * axis, axis=1) > 0.5 * hole["diameter_mm"] + 2.0
    tree = meshutil.bvh(reference["V"], reference["F"])
    return max(tree.find_nearest(Vector(p))[3] for p in c[far])


def neighbours(F, n_vertices):
    """For each face, the face across each of its three edges (a closed manifold mesh)."""
    a, b = F, np.roll(F, -1, axis=1)
    key = (np.minimum(a, b).astype(np.int64) * n_vertices + np.maximum(a, b)).ravel()
    order = np.argsort(key, kind="stable")
    assert len(order) % 2 == 0 and np.array_equal(key[order[0::2]], key[order[1::2]]), "the mesh is not a closed manifold"
    other = np.empty(len(key), np.int64)
    other[order[0::2]], other[order[1::2]] = order[1::2] // 3, order[0::2] // 3
    return other.reshape(-1, 3)


def measure(body, label, nb, frame, lean_deg):
    """What hangs in one pose: per feature the hanging area, the part of it that is nearly level, and the farthest a
    hanging face is from a supported edge (an edge of the hanging surface where it meets plastic printed before it, or
    turns an inside corner into plastic of its own layer)."""
    V, F, voicing = body["V"], body["F"], body["voicing"]
    c, n, area = face_geometry(V, F)
    up = up_vector(frame, lean_deg)
    height = c @ up - (V @ up).min()
    hang, flat = hanging(n, up), hanging(n, up, FLAT_DEG)
    label = label.copy()
    outside = label == FEATURES.index("outside: body")
    label[outside & ((c - frame["labium"]) @ frame["jet"] < -voicing["window_length_mm"])] = FEATURES.index("outside: neck")
    label[outside & (height < BASE_MM)] = FEATURES.index("outside: foot")
    inner = hang & (label >= len(OUTSIDE))
    faces, edge = np.nonzero(hang[:, None] & ~hang[nb])
    a, b = V[F[faces, edge]], V[F[faces, (edge + 1) % 3]]
    across = c[nb[faces, edge]]                                             # supported: the face across the edge was printed
    held = (across @ up < 0.5 * (a + b) @ up) | (((across - c[faces]) * n[faces]).sum(axis=1) > 1e-9)   # first, or it is an
    a, b = a[held], b[held]                                                 #   inside corner (plastic beside it in the layer)
    steps = np.maximum(np.ceil(np.linalg.norm(b - a, axis=1) / 0.5).astype(int), 1)   # points every 0.5 mm: the export
    of = np.repeat(np.arange(len(a)), steps)                                           #   leaves edges tens of mm long
    k = np.arange(len(of)) - np.repeat(np.cumsum(steps) - steps, steps)
    roots = a[of] + ((k + 0.5) / steps[of])[:, None] * (b - a)[of]
    tree = KDTree(max(len(roots), 1))
    for i, p in enumerate(roots):
        tree.insert(Vector(p), i)
    tree.balance()
    far = np.zeros(len(F))
    if len(roots):
        for i in np.flatnonzero(inner):
            far[i] = tree.find(Vector(c[i]))[2]
    rows = {}
    for k, feature in enumerate(FEATURES):
        on = hang & (label == k)
        rows[feature] = dict(hanging_mm2=float(area[on].sum()), level_mm2=float(area[flat & on].sum()),
                             reach_mm=float(far[on].max()) if on.any() and k >= len(OUTSIDE) else None)
        if k < len(OUTSIDE):      # the room under it down to the bed: an upper bound on the support (it may land on the body)
            rows[feature]["under_it_cm3"] = float((area[on] * -(n[on] @ up) * height[on]).sum() / 1000.0)
    return dict(lean_deg=lean_deg, past_bed_contact=bool(lean_deg > lean_to_bed(V, frame, voicing) + 0.05), height_mm=float((V @ up).max() - (V @ up).min()), features=rows,
                inside_mm2=float(area[inner].sum()),
                voicing_mm2=float(sum(rows[f]["hanging_mm2"] for f in VOICING)))


def study(name, control, reference, frame):
    body = load(name)
    label = label_faces(body, control["air"], frame)
    apart = outside_from_reference(body, label, reference)
    assert apart < OUTSIDE_MM, f"{name}: the outside is {apart:.2f} mm from that of the {OUTSIDE_AS} body"
    nb = neighbours(body["F"], len(body["V"]))
    lean = lean_to_bed(body["V"], frame, body["voicing"])
    _, _, area = face_geometry(body["V"], body["F"])
    poses = {"upright": measure(body, label, nb, frame, 0.0), "lean": measure(body, label, nb, frame, lean)}
    return body, dict(lean_to_bed_deg=lean, faces=len(body["F"]), outside_from_reference_mm=apart,
                      surface_mm2={f: float(area[label == k].sum()) for k, f in enumerate(FEATURES)},
                      poses=poses, sweep=[measure(body, label, nb, frame, a) for a in SWEEP_DEG[1:]])


def pictures(body, frame, poses):
    """Two cut-open views of the body in each pose, up on the page as on the printer, the hanging faces in red."""
    z, _, y = cut_planes(body["trial"])
    whole = (body["V"], body["F"])
    pieces = [("deck-off", (-500.0, 500.0, -500.0, 500.0, -500.0, z), (0.0, 0.0, -1.0)),      # looked at from the finger side
              ("cut-along", (-500.0, 500.0, y, 500.0, -500.0, 500.0), (0.0, 1.0, 0.0))]       # looked at from the neck side
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.render.engine = "BLENDER_WORKBENCH"
    shading = scene.display.shading
    shading.light, shading.color_type, shading.show_cavity, shading.cavity_type = "STUDIO", "MATERIAL", True, "BOTH"
    materials = []
    for label, color in (("printed", (0.75, 0.75, 0.72, 1.0)), ("hanging", (0.9, 0.08, 0.05, 1.0))):
        materials.append(bpy.data.materials.new(label))
        materials[-1].diffuse_color = color
    camera = bpy.data.objects.new("camera", bpy.data.cameras.new("camera"))
    camera.data.type, camera.data.clip_end = "ORTHO", 5000.0
    scene.collection.objects.link(camera)
    scene.camera = camera
    scene.render.resolution_x, scene.render.resolution_y = 1400, 1400
    for cut, box, view in pieces:
        V, F = (np.asarray(a) for a in meshutil.boolean(whole, meshutil.box_local(*box), "INTERSECT")[:2])
        c, n, _ = face_geometry(V, F)
        view = np.asarray(view)
        on_cut = (n @ view < -0.999) & (np.abs(c @ view - (c @ view)[n @ view < -0.999].max()) < 1e-3)
        ob = meshutil.object_from_arrays(cut, V, F, collection=scene.collection)
        for m in materials:
            ob.data.materials.append(m)
        ob.data.set_sharp_from_angle(angle=math.radians(30.0))
        for pose, lean_deg in poses.items():
            up = up_vector(frame, lean_deg)
            ob.data.polygons.foreach_set("material_index", (hanging(n, up) & ~on_cut).astype(np.int32))
            ob.data.update()
            page_up = up - (up @ view) * view
            page_up /= np.linalg.norm(page_up)
            right = np.cross(view, page_up)
            centre = 0.5 * (V.max(axis=0) + V.min(axis=0))
            camera.matrix_world = Matrix.Translation(Vector(centre - 400.0 * view)) @ Matrix((right, page_up, -view)).transposed().to_4x4()
            camera.data.ortho_scale = 1.1 * max(np.ptp(V @ right), np.ptp(V @ page_up))
            scene.render.filepath = str(body["folder"] / f"{PREFIX}{body['name']}-pose-{pose}-{cut}.png")
            bpy.ops.render.render(write_still=True)
        bpy.data.objects.remove(ob, do_unlink=True)


def table(result):
    lines = ["| Body | Pose | Lean | Hangs inside | Walls or sheet (level part; farthest from support) | Thumb pockets | Bores "
             "| Voicing surfaces | Outside: neck | Outside: foot and body |", "|---|---|---|---|---|---|---|---|---|---|"]
    for name, r in result["bodies"].items():
        for pose, m in r["poses"].items():
            f = m["features"]
            added = f["added walls or sheet"]
            lines.append(f"| {name} | {pose} | {m['lean_deg']:.0f}° | {m['inside_mm2']:.0f} | {added['hanging_mm2']:.0f} "
                         f"({added['level_mm2']:.0f}; {added['reach_mm'] or 0.0:.1f} mm) | {f['thumb pockets']['hanging_mm2']:.0f} "
                         f"| {f['bores']['hanging_mm2']:.0f} | {m['voicing_mm2']:.0f} | {f['outside: neck']['hanging_mm2']:.0f} "
                         f"| {f['outside: foot']['hanging_mm2'] + f['outside: body']['hanging_mm2']:.0f} |")
    return "\n".join(lines)


def main(argv):
    cube = meshutil.box_local(0.0, 10.0, 0.0, 10.0, 0.0, 10.0)                       # self-check: a cube hangs by its bottom face
    c, n, area = face_geometry(np.asarray(cube[0], float), np.asarray(cube[1]))
    assert abs(area[hanging(n, np.array([0.0, 0.0, 1.0]))].sum() - 100.0) < 1e-9
    names = [a for a in argv if not a.startswith("--")] or ["pockets", "spencer", "spencer-wide-flanks", "patent50", "eclipse-sheet"]
    for bad in [n for n in names if n not in CHAMBER_TRIALS]:
        raise SystemExit(f"unknown chamber trial {bad!r}; one of {', '.join(CHAMBER_TRIALS)}")
    control, reference = load("pockets"), load(OUTSIDE_AS)
    frame = {k: np.asarray(v, float) for k, v in control["trial"]["window"].items()}       # every trial has the same voicing
    result = json.loads(OUT.read_text(encoding="utf-8")) if OUT.exists() else {}
    result.update(synthetic=True, limit_deg=LIMIT_DEG, level_deg=FLAT_DEG,
                  note="areas in mm2 of faces hanging past limit_deg from vertical; measured on the mesh, not sliced")
    result.setdefault("bodies", {})
    for name in names:
        body, result["bodies"][name] = study(name, control, reference, frame)
        if "--pictures" in argv:
            pictures(body, frame, {"upright": 0.0, "lean": result["bodies"][name]["lean_to_bed_deg"]})
        print(f"{name}: lean to the bed {result['bodies'][name]['lean_to_bed_deg']:.1f} deg")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(result, indent=1) + "\n", encoding="utf-8")
    print(table(result))
    print(f"wrote {OUT}")


if __name__ == "__main__":
    main(sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else [])
