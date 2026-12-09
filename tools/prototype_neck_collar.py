"""Build the 75 cm³ rough-sculpt collar experiment as two separate parts.

blender -b --factory-startup --python-exit-code 1 --python tools/prototype_neck_collar.py -- --renders
"""
from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path

import bpy
import numpy as np
from mathutils import Vector

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from ocarina_addon import (
    api, body as body_mod, checks_geo, export, kernel_bridge, meshutil, presets, report, shell_edit, voicing_geo,
)
from tools import exit_corner_plastic


BASE_ID = "P4-bowl-sculpt-grip-75-bowl-review-shoulder"
BODY_ID = "P4-bowl-sculpt-grip-75-neck-collar"
BODY_COLOR = (0.19, 0.34, 0.53, 1.0)
COLLAR_COLOR = (0.8, 0.5, 0.24, 1.0)
SEAT_ANGLE_DEG = 17.0
STOP_MM = 39.75
COLLAR_LENGTH_MM = 3.8
COLLAR_CLEARANCE_MM = 0.22
STOP_GAP_MM = 0.035
REAR_RISE_MM = 1.12
RING_POINTS = 144


def base_preset():
    return dict(
        presets.get_preset("P4-bowl-sculpt-grip"),
        wall_back_more_mm=2.5,
        bowl_half_width_mm=15.0,
        bowl_half_length_mm=12.0,
        bowl_centre_xw_mm=10.0,
        bowl_depth_mm=3.1,
        bowl_floor_exponent=2.0,
        cone_widen_mm=5.0,
        cone_widen_exit_mm=3.5,
        bowl_rim_exponent=1.0,
        bowl_rim_round_mm=4.0,
    )


def seat_frame(base):
    """A slide axis from the mouth toward the fuller deck side of the neck."""
    v = base.sizing.voicing
    origin, jet, across, normal = voicing_geo.pitched_frame(
        base.voicing.frame, voicing_geo.windway_centre_z(v), v.stub_pitch_deg
    )
    neck_vertices = base.neck[0]
    axial = (neck_vertices - origin) @ jet
    mouth_ring = neck_vertices[np.isclose(axial, axial.min(), atol=1e-6, rtol=0)]
    mouth_centre = mouth_ring.mean(axis=0)
    pitch = math.radians(SEAT_ANGLE_DEG)
    slide = math.cos(pitch) * jet - math.sin(pitch) * normal
    outward = math.sin(pitch) * jet + math.cos(pitch) * normal
    return mouth_centre, slide, across, outward


def section_radii(tree, centre, rays):
    """Outside radius in each direction. The ray starts beyond the part."""
    result = np.zeros(len(rays))
    for i, ray in enumerate(rays):
        hit, _, _, distance = tree.ray_cast(Vector(centre + 50.0 * ray), Vector(-ray), 50.0)
        if hit is not None:
            result[i] = 50.0 - distance
    return result


def annulus(outside, inside):
    """Join nested rings into a single closed collar with open bore."""
    rings = [*outside, *reversed(inside)]
    faces = []
    for i in range(len(rings)):
        a, b = i * RING_POINTS, (i + 1) % len(rings) * RING_POINTS
        for j in range(RING_POINTS):
            k = (j + 1) % RING_POINTS
            faces.extend(((a + j, a + k, b + k), (a + j, b + k, b + j)))
    V, F = np.concatenate(rings), np.array(faces, dtype=np.int64)
    return (V, F if meshutil.volume(V, F) > 0 else F[:, ::-1])


def make_parts(base):
    mouth, slide, across, outward = seat_frame(base)
    neck_tree = meshutil.bvh(*base.neck)
    angle = np.arange(RING_POINTS) * (2.0 * np.pi / RING_POINTS)
    rays = np.cos(angle)[:, None] * across + np.sin(angle)[:, None] * outward

    def radii(station):
        return section_radii(neck_tree, mouth + station * slide, rays)

    def ring(station, radius):
        return mouth + station * slide + radius[:, None] * rays

    # The bore clears the entire mouth-to-seat envelope observed at each angle.
    rear = STOP_MM - STOP_GAP_MM
    stations = np.linspace(rear - COLLAR_LENGTH_MM, rear, 17)
    path = np.linspace(-5.0, stations[0], 185)
    swept = np.maximum.reduce([radii(s) for s in path])
    inside, outside = [], []
    for s, t in zip(stations, np.linspace(0.0, 1.0, len(stations))):
        swept = np.maximum(swept, radii(s))
        bore = swept + COLLAR_CLEARANCE_MM
        # A small lead bevel reduces the lip at the mouthward seam.
        wall = REAR_RISE_MM - COLLAR_CLEARANCE_MM - 0.28 * max(1.0 - 5.0 * t, 0.0)
        inside.append(ring(s, bore))
        outside.append(ring(s, bore + wall))
    collar = annulus(outside, inside)

    # The first face stops the collar. The additional material rounds into the
    # neck and is absorbed by the existing shell on the two sides.
    runout_mm = 4.0
    shelf_rings = []
    for u in np.linspace(0.0, runout_mm, 19):
        t = u / runout_mm
        fade = 1.0 - t * t * (3.0 - 2.0 * t)
        extension = REAR_RISE_MM * fade - 0.10 * t * t
        station = STOP_MM + u
        shelf_rings.append(ring(station, radii(station) + extension))
    shoulder = meshutil.prism_from_rings(shelf_rings)
    V, F, _ = meshutil.boolean(base.neck, shoulder, "UNION")
    thumb_point = shelf_rings[0][RING_POINTS // 4]
    result = dict(
        baseline=BASE_ID,
        slide_angle_deg=SEAT_ANGLE_DEG,
        collar_length_mm=COLLAR_LENGTH_MM,
        design_radial_clearance_mm=COLLAR_CLEARANCE_MM,
        axial_stop_gap_mm=STOP_GAP_MM,
        maximum_rear_radial_step_mm=float(np.max(np.abs(
            np.linalg.norm(outside[-1] - (mouth + rear * slide), axis=1)
            - np.linalg.norm(shelf_rings[0] - (mouth + STOP_MM * slide), axis=1)
        ))),
        thumb_side_stop_from_window_centre_mm=float(-(thumb_point - base.voicing.frame[0]) @ base.voicing.frame[1]
                                                     - 0.5 * base.sizing.voicing.window_length_mm),
    )
    return (V, F), collar, slide, result


def check_fit(solid, collar, slide, body, result):
    V, F = solid
    CV, CF = collar
    collar_tree = meshutil.bvh(CV, CF)
    solid_tree = meshutil.bvh(V, F)
    # Triangle intersections along the insertion path, supplemented by a solid
    # intersection at the installed pose and a test past the mechanical stop.
    collisions = []
    insertion = np.linspace(-STOP_MM - 8.0, 0.0, 193)
    for shift in insertion:
        tree = meshutil.bvh(CV + slide * shift, CF) if shift else collar_tree
        pairs = solid_tree.overlap(tree)
        if pairs:
            collisions.append(dict(shift_mm=float(shift), pairs=len(pairs)))
    installed_v, installed_f, _ = meshutil.boolean(solid, collar, "INTERSECT")
    combined = np.concatenate((V, CV)), np.concatenate((F, CF + len(V)))
    voicing = checks_geo.measure_keepout_outside(*combined, body.voicing, body.sizing.voicing)
    installed_volume = abs(meshutil.volume(installed_v, installed_f)) if len(installed_f) else 0.0
    stop_pairs = solid_tree.overlap(meshutil.bvh(CV + slide * 0.12, CF))
    # The bore rim is the first outer-surface hit just outside each hole's drill.
    closest = (math.inf, None)
    for h in body.layout.holes:
        p, axis = np.asarray(h.centre), np.asarray(h.axis)
        u, w, _ = checks_geo._plane_basis(axis)
        for a in np.linspace(0.0, 2.0 * np.pi, 96, endpoint=False):
            start = p + 40.0 * axis + (h.d_mm / 2.0 + 0.10) * (np.cos(a) * u + np.sin(a) * w)
            hit, _, _, _ = solid_tree.ray_cast(Vector(start), Vector(-axis), 45.0)
            if hit is not None:
                _, _, _, d = collar_tree.find_nearest(hit)
                if d < closest[0]:
                    closest = (float(d), h.name)
    collar_mesh = meshutil.manifold_report(CV, CF)
    collar_mesh["self_intersections"] = meshutil.self_intersections(CV, CF)
    result.update(
        insertion_step_mm=float(insertion[1] - insertion[0]),
        insertion_samples=len(insertion),
        insertion_collisions=collisions,
        installed_intersection_mm3=installed_volume,
        stop_engages_at_0_12_mm_overtravel=bool(stop_pairs),
        installed_voicing_flare=voicing,
        closest_hole_rim_mm=closest[0],
        closest_hole=closest[1],
        collar_mesh=collar_mesh,
    )


def save_scene(out, solid, collar):
    for obj in list(bpy.context.scene.objects):
        bpy.data.objects.remove(obj, do_unlink=True)
    for name, mesh, color in (("Ocarina body with collar seat", solid, BODY_COLOR),
                              ("Separate slip-on collar", collar, COLLAR_COLOR)):
        obj = meshutil.object_from_arrays(name, *mesh)
        obj.color = color
        obj.data.shade_smooth()
    scene = bpy.context.scene
    scene.unit_settings.system = "METRIC"
    scene.unit_settings.scale_length = 0.001
    scene.unit_settings.length_unit = "MILLIMETERS"
    V = solid[0]
    low, high = V.min(axis=0), V.max(axis=0)
    for screen in bpy.data.screens:
        for area in screen.areas:
            if area.type == "VIEW_3D":
                space = area.spaces.active
                space.shading.color_type = "OBJECT"
                view = space.region_3d
                view.view_perspective = "ORTHO"
                view.view_location = Vector(0.5 * (low + high))
                view.view_distance = 1.2 * float(np.max(high - low))
                view.view_rotation = Vector((0.4, -0.7, -1.0)).to_track_quat("Z", "Y")
    bpy.ops.wm.save_as_mainfile(filepath=str(out / f"{BODY_ID}.blend"))


def main(argv):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=ROOT / "addon_out" / BODY_ID)
    parser.add_argument("--renders", action="store_true")
    args = parser.parse_args(argv)
    out = args.out.resolve()
    out.mkdir(parents=True, exist_ok=True)

    preset = base_preset()
    params = kernel_bridge.load_params()
    base = shell_edit.base_parts(preset, 75.0, params=params, body_id=BODY_ID)
    (shell, _), _ = shell_edit._uneven_of(preset, base, params)
    neck, collar, slide, fit = make_parts(base)
    body = api.build_checked_body(preset, 75.0, out, params=params, root=ROOT, body_id=BODY_ID, outer=(shell, neck))
    solid = export.read_stl(body.files["stl"])
    collar_path = out / f"{BODY_ID}_collar.stl"
    export.write_stl(str(collar_path), *collar)
    collar = export.read_stl(str(collar_path))
    check_fit(solid, collar, slide, body, fit)

    v = body.sizing.voicing
    fit.update(
        voicing_hash=body.voicing_hash,
        baseline_voicing_hash=base.sizing.voicing.version_hash,
        exit_corners=exit_corner_plastic.measure(*solid, body.voicing.frame, v.window_length_mm,
                                                 0.5 * v.window_width_mm, v.windway_exit_height_mm),
        body_unexpected_failures=[c["name"] for c in checks_geo.unexpected_failures(body)],
    )
    (out / "collar-fit.json").write_text(json.dumps(fit, indent=2, allow_nan=False) + "\n")
    report.write_body_report(body, out, written_by="Built with tools/prototype_neck_collar.py.",
                             json_default=body_mod._json_default)
    save_scene(out, solid, collar)
    if args.renders:
        from ocarina_addon import render

        for name, meshes in (("seat", [(*solid, BODY_COLOR)]),
                             ("assembled", [(*solid, BODY_COLOR), (*collar, COLLAR_COLOR)])):
            render.render_views(meshes, str(out), prefix=f"{name}-", views=("bottom", "iso_bottom"), size_px=1100)

    print("Collar fit", json.dumps(fit, indent=2), flush=True)
    roof, floor = (fit["exit_corners"][side] for side in ("roof", "floor"))
    return int(any((
        fit["body_unexpected_failures"],
        fit["insertion_collisions"],
        fit["installed_intersection_mm3"] > 0.001,
        fit["maximum_rear_radial_step_mm"] > 0.12,
        not fit["stop_engages_at_0_12_mm_overtravel"],
        not fit["collar_mesh"]["manifold"],
        fit["collar_mesh"]["shells"] != 1,
        fit["collar_mesh"]["self_intersections"],
        fit["installed_voicing_flare"]["flare_violations"],
        fit["closest_hole_rim_mm"] < 0.50,
        roof is None or roof["thinnest_mm"] < 1.20,
        floor is None or floor["thinnest_mm"] < 0.18,
        fit["voicing_hash"] != fit["baseline_voicing_hash"],
    )))


if __name__ == "__main__":
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    if main(argv):
        raise RuntimeError("Neck collar prototype failed a geometry or assembly check. See collar-fit.json.")
