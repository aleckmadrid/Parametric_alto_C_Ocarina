"""The low-poly cone neck, its collar as a separate piece, and the owner's oval bowl (demos of 2026-12-05).

blender -b --factory-startup --python-exit-code 1 --python tools/prototype_cone_neck.py -- --variant lean --renders

The neck is a truncated cone of a few rings (32 points each, creased, a subdivision modifier), built around the pipe:
the base ring sits in the body at the windway exit, the top is the mouth end with a chamfer. The mouth end is
brought toward the bulb end in two ways at once (the variant "lean"; the variant "shift", the second way alone by
12 mm, was dropped by the owner on 2026-12-06):

    yaw     the whole voicing turns about the window's normal (preset value port_yaw_deg), the neck with it
    shift   the window, the straight pipe and both thumb holes move toward the bulb end (port_u, thumb_offsets_mm);
            the finger holes stay on the body (layout_centre_from_port_mm)

The collar is the neck thickened between two heights. It is a separate printed piece that slides down the cone and
is glued, so it is not part of the body: the neck alone encloses the pipe. Its lower rim is fitted to the body, or
flat with --collar-plain.

The .blend keeps the shell, the neck and the collar as separate objects (nothing is joined) and is saved in the
owner's viewing frame: neck up (+Z), face holes to the front (-Y).
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import bpy
import numpy as np
from mathutils import Matrix, Vector

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from ocarina_addon.cone_neck import (OVERSHOOT_MM, COLLAR_HEIGHT_MM, COLLAR_START_MM, COLLAR_THICKNESS_MM, NECK_BEVEL_MM, POINTS, SUBSURF_LEVELS,
                                    TOP_COVER_MM, TOP_SIDE_WALL_MM, Cone, bowl_keep_out, cap_groove_at, bevel_cut_edge, collar_piece, collar_rings, cone_rings, frustum_object)
from ocarina_addon import api, body as body_mod, bowl_cut, checks_geo, export, kernel_bridge, meshutil, presets, report, shell_edit, voicing_geo
from tools.prototype_neck_collar import BODY_COLOR, COLLAR_COLOR, base_preset

BASE_ID = "P4-bowl-sculpt-grip-75-cone-neck"
# yaw: port_yaw_deg (from 10 the bowl cutter of the old 30 x 24 mm bowl folded on the neck). shift: the window toward the
# bulb end, mm. base: the base ring, width x depth. base_shift: the base ring toward the tail, across the pipe.
VARIANTS = {
    "lean": dict(yaw=7.0, shift=4.0, base=(41.0, 24.9), base_shift=0.0),      # the owner's moved neck of 2026-12-06 (38 x 25.7 mm there: this keeps the roof plate over the pipe)
}
# The owner's oval (Torus.001 of the Desktop demo): only its outline counts, projected straight back onto the thumb face
# (owner, 2026-12-05); its depth does not. Projected it is 31.3 mm across and runs from xw 1.27 to 20.14 along the jet.
# The window's own hole runs from the exit (xw 0) to xw 19.83 at the outside and the cutter needs 1.33 mm of bowl around
# it, so the oval is the nearest that builds: the owner's width, xw -1.35 to 21.21 (1.07 mm past the owner's lower edge,
# 2.62 mm past the upper one, onto the neck's foot). These are fields of the voicing record: the hash changes with them.
# Owner, 2026-12-06: 1.4 mm longer toward the neck (xw -1.35 to 22.61), chosen from the renders.
BOWL = dict(bowl_half_width_mm=15.65, bowl_half_length_mm=11.98, bowl_centre_xw_mm=10.63)
CHAMBER_LENGTH_75_MM = 129.33  # shortcut: the chamber's length at 75 cm3, read off a build (mm of shift -> port_u); compute it if the volume varies
# The subholes as near their parents as a 2.5 mm edge gap allows (owner, 2026-12-05). The slides are asked just under
# what that gap needs at 75 cm3 (7.57 and 5.72 mm) and the layout lengthens them to it; a slide asked far too short
# counts as a move of the hole and fails hole_layout (more than 2 mm).
SUBHOLE_SLIDES = dict(sub1_slide_mm=7.4, sub2_slide_mm=5.7, subhole_gap_mm=2.5)
# The holes that have a subhole, and their subholes, are sized by diameter alone: no tube inward (owner, 2026-12-05).
NO_TUBES = dict(no_tube_holes=["L_middle", "sub1", "R_middle", "sub2"])
# 2026-12-06: chamber trials share the same outer shell recipe, voicing settings and test subhole gap.
NO_WALL = dict(thumb_partitions=0, thumb_patch_bowl_clear=True)   # without the left wall the left pocket must leave the window's
#                                                                   bowl its plastic, or the bowl leaves a pad outside (2026-12-06)
CHAMBER_TRIALS = {
    "pockets": dict(NO_WALL),
    "spencer": {},
    "spencer-refined": dict(thumb_partition_position=0.35, thumb_partition_mm=2.6, thumb_partition_fillet_mm=3.6),
    "spencer-wide-flanks": dict(thumb_partition_flank_per_height=0.9),
    "patent50": dict(thumb_partition_position=0.35, thumb_partition_blocked_share=0.50),
    # walls that block 20 % of the section each (the stock walls block 17.8 % and 22.1 %), their bed side a 45° ramp
    "spencer-printable": dict(thumb_partition_underside_deg=45.0, thumb_partition_blocked_share=0.20),
    "eclipse-sheet": dict(NO_WALL, chamber_sheet_mm=1.6),                 # a lengthwise sheet, docs/14
    # end 48.5, not 50 or 49: this body's final Boolean left two or three crossing sliver triangles on the outside of the
    # neck at 50 (at its root) and, with the smoother floor, at 49 (40 to 56 mm from the chamber); the topology check
    # refuses them. A Boolean accident of the neck's union, not of the floor: any body can meet it (2026-12-07)
    "oot-floor": dict(NO_WALL, chamber_sheet_mm=0.8, chamber_sheet_start_mm=-30.0, chamber_sheet_end_mm=48.5,   # after the ECAN3
                      chamber_sheet_edge_gap_mm=7.5, chamber_sheet_follow=True, chamber_sheet_finger_share=0.43),  # Ocarina of Time
}
# Nearer the real floor (docs/14, 2026-12-07): its lean across the body, and the right thumb clear of it with a wider gap
CHAMBER_TRIALS["oot-floor-lean"] = dict(CHAMBER_TRIALS["oot-floor"], chamber_sheet_lean_per_mm=-0.0078)
CHAMBER_TRIALS["oot-floor-open"] = dict(CHAMBER_TRIALS["oot-floor"], chamber_sheet_edge_gap_mm=12.0, chamber_sheet_clear=["R_thumb"])
CHAMBER_TRIALS["oot-floor-lean-open"] = dict(CHAMBER_TRIALS["oot-floor-open"], chamber_sheet_lean_per_mm=-0.0078)
# Holes aimed off pitch by what the cell network says the sheet or floor does to each note (docs/14; synthetic). Cents per
# note, set round by round from tools/chamber_sheet_network.py --body NAME-tuned; A4 has no hole and stays where it is.
NOTE_OFFSETS = {
    "eclipse-sheet": dict(B4=2.2, C5=2.4, D5=0.7, E5=0.4, F5=2.9, G5=16.2, A5=18.9, B5=25.7, C6=25.9, D6=21.3, E6=11.6, F6=12.6),
    "oot-floor": dict(B4=14.6, C5=12.0, D5=8.3, E5=5.4, F5=5.1, G5=14.6, A5=20.4, B5=42.0, C6=48.2, D6=34.3, E6=11.9, F6=15.6),   # round 2
    # 2026-12-08 (docs/15 step 2e): against pockets (bypass) and pockets-v638 (the two right-thumb passages, --volume 63.8)
    "bypass-pocket2": dict(B4=1.1, C5=1.5, D5=3.2, E5=11.2, F5=12.6, G5=12.8, A5=11.7, B5=12.2, C6=14.2, D6=17.7, E6=6.1, F6=7.2),
    "oot-floor-rthumb-tube": dict(B4=45.9, C5=36.5, D5=20.7, E5=14.5, F5=11.4, G5=9.6, A5=11.0, B5=18.1, C6=20.4, D6=21.6, E6=13.1, F6=23.1),  # round 2
    "oot-floor-rthumb-collar": dict(B4=32.1, C5=25.4, D5=16.0, E5=9.5, F5=6.0, G5=3.5, A5=3.9, B5=11.6, C6=16.0, D6=10.0, E6=12.0, F6=10.7),
}  # the "-tuned" trials are made below, after every trial they copy
# Inward tubes of a fixed length on the low-note holes, after the ECAN3 Eclipse (docs/15 step 2a, decision 23; 2026-12-08):
# a small hole gets a larger bore. hole_tubes_mm changes only holes, so it is not in the voicing hash.
LOW_HOLES = ("sub1", "sub2", "R_pinky", "R_ring", "R_middle", "L_index")   # the bulb-end hole: "L_pinky" until 2026-12-09, and not a low-note hole (C6)
CHAMBER_TRIALS["tubes6-all"] = dict(CHAMBER_TRIALS["pockets"], hole_tubes_mm=dict.fromkeys(LOW_HOLES, 6.0))
CHAMBER_TRIALS["tubes8-all"] = dict(CHAMBER_TRIALS["pockets"], hole_tubes_mm=dict.fromkeys(LOW_HOLES, 8.0))
CHAMBER_TRIALS["tubes8-sub"] = dict(CHAMBER_TRIALS["pockets"], hole_tubes_mm=dict.fromkeys(("sub1", "sub2"), 8.0))
CHAMBER_TRIALS["eclipse-sheet-tubes8"] = dict(CHAMBER_TRIALS["eclipse-sheet"], hole_tubes_mm=dict.fromkeys(LOW_HOLES, 8.0))
# A thinner, longer body under the floor, after the OoT's thin chamber (docs/15 step 2c, 2026-12-08): the seed's depth
# stations times 0.65 and nothing else; the volume solve makes it longer and wider. Build it with --volume 63.8. One factor
# cannot reach both targets (19.5 to 20 mm deep at the floor, 4,150 mm² in plan): 0.65 misses each by 5 to 10 % on the
# loft. Only the chamber's shape changes, not the window: not in the voicing hash (the volume sets the window).
THIN_DEPTH = 0.65
CHAMBER_TRIALS["oot-floor-thin"] = dict(CHAMBER_TRIALS["oot-floor"], height=[THIN_DEPTH * x for x in base_preset()["height"]])
# A volume bypass on the right thumb (docs/15 step 2c, 2026-12-08), the two shapes the cell network ranked first
# (addon_checks/night-2026-12-08/bypass-network): its geometry as tools/bypass_trunk_network.py cut it. Only the chamber
# changes: not in the voicing hash.
CHAMBER_TRIALS["bypass-pocket2"] = dict(CHAMBER_TRIALS["pockets"], chamber_bypass=dict(
    hole="R_thumb", kind="pocket", air_cm3=1.9, width_mm=14.0, depth_mm=10.0, neck_mm=[4.0, 3.0]))
CHAMBER_TRIALS["bypass-trunk35"] = dict(CHAMBER_TRIALS["pockets"], chamber_bypass=dict(
    hole="R_thumb", kind="trunk", length_mm=35.0, depth_mm=9.0))
# The right thumb through the floor (docs/15 step 2b, 2026-12-08), on oot-floor at 63.8 cm³ (build with --volume 63.8).
# Each passage runs from the hole's inner end through the floor and about 0.65 mm past its far face all round its outer
# radius: the floor leans, so its far face along R_thumb's axis is 18.85 mm on its axis but up to 20.9 mm at the tube's
# outer radius (8.75 mm) and up to 21.3 mm at the duct's (10.74 mm). A first try at 19.5 mm (0.65 mm past the face on the
# axis) left the tube's end inside the floor on one side. The real Ocarina of Time's duct is 9.6 mm (its floor is nearer
# the hole; 1a.md). Holes and chamber only: not in the voicing hash.
DUCT_MM, TUBE_MM = 22.0, 21.5
CHAMBER_TRIALS["oot-floor-rthumb-tube"] = dict(CHAMBER_TRIALS["oot-floor"], sheet_passages={"R_thumb": dict(kind="duct", length_mm=DUCT_MM)})
CHAMBER_TRIALS["oot-floor-rthumb-collar"] = dict(CHAMBER_TRIALS["oot-floor"], sheet_passages={"R_thumb": dict(kind="near", gap_mm=4.0)})
CHAMBER_TRIALS["oot-floor-rthumb-narrow"] = dict(CHAMBER_TRIALS["oot-floor"], hole_tubes_mm={"R_thumb": TUBE_MM},
                                                 sheet_passages={"R_thumb": dict(kind="tube")})
# docs/15 step 2e (2026-12-08): the duct with the 8 mm tubes on the low holes (--volume 63.8); the desk study's third
# bypass shape; the printable ramped walls at 30 % of the section each. Holes and chamber only: not in the voicing hash.
# At 8 mm everywhere (try 1) sub2's and R_middle's tubes ran into the duct's outlet (sub2 0.8 mm past its end plane, 8.7 mm
# from its axis against its 10.66 mm outer radius): those two are shortened to clear the outlet by 1 mm.
CHAMBER_TRIALS["oot-floor-rthumb-tube-tubes8"] = dict(CHAMBER_TRIALS["oot-floor-rthumb-tube"],
                                                      hole_tubes_mm=dict(dict.fromkeys(LOW_HOLES, 8.0), sub2=6.2, R_middle=5.8))
CHAMBER_TRIALS["bypass-trunk20"] = dict(CHAMBER_TRIALS["pockets"], chamber_bypass=dict(hole="R_thumb", kind="trunk", length_mm=20.0, depth_mm=9.0))
CHAMBER_TRIALS["spencer-ramp30"] = dict(CHAMBER_TRIALS["spencer-printable"], thumb_partition_blocked_share=0.30)
# docs/15 step 2e, E6 (2026-12-08): mixed tube lengths on pockets; and the sheet body with each low tube as long as keeps
# 1 mm of air to the built eclipse-sheet's sheet, capped at 8 mm (measured by addon_out/night-2026-12-08/e6_tube_lengths.py
# with the 8 mm bore's outer radius). Holes only: not in the voicing hash.
CHAMBER_TRIALS["tubes-mixed"] = dict(CHAMBER_TRIALS["pockets"], hole_tubes_mm=dict(sub1=6.0, sub2=6.0, R_pinky=6.0, R_ring=8.0))
CHAMBER_TRIALS["eclipse-sheet-tubes-clear"] = dict(CHAMBER_TRIALS["eclipse-sheet"], hole_tubes_mm=dict(
    sub1=6.3, sub2=5.7, R_pinky=8.0, R_ring=8.0, R_middle=4.3, L_index=8.0))
# docs/15 step 2f (2026-12-08): shorter ducts (--volume 63.8). The floor dipped to 4 mm over the chamber wall round R_thumb
# (as the collar trial) with the duct through it; and the duct on the thinner body. Lengths: the sheet's far face read
# round the duct's ring on the collar and oot-floor-thin builds, plus about 1 mm (duct_ring_2f.py). Not in the hash.
CHAMBER_TRIALS["oot-floor-rthumb-duct-near"] = dict(CHAMBER_TRIALS["oot-floor"],
                                                    sheet_passages={"R_thumb": dict(kind="duct", length_mm=15.5, dip_mm=4.0)})
CHAMBER_TRIALS["oot-floor-thin-rthumb-tube"] = dict(CHAMBER_TRIALS["oot-floor-thin"], sheet_passages={"R_thumb": dict(kind="duct", length_mm=18.0)})
CHAMBER_TRIALS.update({f"{name}-tuned":dict(CHAMBER_TRIALS[name], note_offsets_cents=offsets) for name, offsets in NOTE_OFFSETS.items()})
TO_OWNER_VIEW = Matrix(((-1, 0, 0, 0), (0, 0, -1, 0), (0, -1, 0, 0), (0, 0, 0, 1)))


def preset_of(variant: dict, bowl: dict | None = None, ellipse_mm: float | None = None, v0_cm3: float = 75.0):
    preset = dict(base_preset(), port_yaw_deg=variant["yaw"], windway_overshoot_mm=OVERSHOOT_MM, **SUBHOLE_SLIDES, **NO_TUBES, **(BOWL if bowl is None else bowl))
    shift = float(variant["shift"])
    if shift:
        scale = float(presets.at_volume(preset, v0_cm3).get("layout_scale", 1.0))     # preset lengths are scaled to the volume
        preset["port_u"] = preset["port_u"] - shift / (CHAMBER_LENGTH_75_MM * (v0_cm3 / 75.0) ** (1.0 / 3.0))   # shortcut: the length taken to go with the cube root of the volume
        preset["layout_centre_from_port_mm"] = preset["layout_centre_from_port_mm"] + shift / scale
        thumbs = float(variant.get("thumbs", shift))                               # the thumb holes go with the window
        preset["thumb_offsets_mm"] = {k: [a - thumbs / scale, b] for k, (a, b) in preset["thumb_offsets_mm"].items()}
    if ellipse_mm is not None:      # the aperture an ellipse of the same area, this long along the jet (variants P4-bowl-e*)
        preset.update(window_shape="ellipse", window_length_mm=float(ellipse_mm))
    return preset


def plastic_around_pipe(solid, base, placing, upto_mm=2.0):
    """Least distance from the pipe's wall to the outside of `solid`, from 3 mm inside the mouth end to upto_mm before the exit."""
    v = base.sizing.voicing
    L, frame = placing
    a, zc, tree = 0.5 * v.window_width_mm, voicing_geo.windway_centre_z(v), meshutil.bvh(*solid)
    least, at = np.inf, 0.0
    for xw in np.arange(-v.windway_length_mm + 3.0, -upto_mm, 0.5):      # not the flat mouth end itself: see mouth_face_plastic
        hh = voicing_geo.windway_half_height(v, xw)
        P = np.array([[xw - L, y, z] for y in (-a, 0.0, a) for z in (zc - hh, zc + hh)] + [[xw - L, -a, zc], [xw - L, a, zc]])
        for p in meshutil.frame_points(P, *frame):
            if not meshutil.inside(tree, p):
                return 0.0, float(xw)
            d = tree.find_nearest(Vector(p))[3]
            if d < least:
                least, at = float(d), float(xw)
    return least, at


def mouth_face_plastic(base):
    """Least plastic between the pipe's opening and the rim of the flat mouth face (the ring left by the chamfer)."""
    v = base.sizing.voicing
    a, hh = 0.5 * v.window_width_mm, voicing_geo.windway_half_height(v, -v.windway_length_mm)
    phi = np.linspace(0.0, 2.0 * np.pi, 4000)
    rim = np.column_stack([(a + TOP_SIDE_WALL_MM) * np.cos(phi), (hh + TOP_COVER_MM) * np.sin(phi)])
    return float(min(np.linalg.norm(rim - np.array(c), axis=1).min() for c in ((a, hh), (a, 0.0), (0.0, hh))))


def save_blend(path, base, shell, window, finished, cone, collar, piece, layout, soft=(), groove_at=None):
    for ob in list(bpy.data.objects):
        bpy.data.objects.remove(ob, do_unlink=True)
    scene = bpy.context.scene

    def collection(name, hidden=False):
        col = bpy.data.collections.new(name)
        scene.collection.children.link(col)
        bpy.context.view_layer.layer_collection.children[col.name].hide_viewport = hidden
        return col

    def add(name, mesh, col, wire=False, color=None):
        ob = meshutil.object_from_arrays(name, *mesh, collection=col)
        ob.display_type = "WIRE" if wire else "TEXTURED"
        ob.hide_render = wire
        if color:
            ob.color = color
        return ob

    edit = collection("Edit these (kept separate)")
    add("Shell", shell, edit, color=BODY_COLOR).data.shade_smooth()
    frustum_object("Cone neck", cone.neck(groove_at), edit, cone.placing)[0].color = BODY_COLOR
    if collar is not None:
        frustum_object("Collar", collar, edit, cone.placing, soft)[0].color = COLLAR_COLOR
    cutters = collection("Voicing cutters")
    add("Windway", base.voicing.windway, cutters, wire=True)
    add("Window and labium", window, cutters, wire=True)
    add("Chamber", base.air, cutters, wire=True)
    holes = collection("Finger holes (locked)")
    segments = int(kernel_bridge.load_params()["constraints"].get("mesh_hole_segments", body_mod.HOLE_SEGMENTS_DEFAULT))
    for h in layout.holes:                            # the finished body's holes when it was built (it sizes and spaces them again)
        guide = meshutil.cylinder(h.centre, h.axis, 0.5 * h.d_mm, -max(h.tube_mm, 0.5), h.wall_mm + 1.0, segments, area_true=True)
        add(f"Hole {h.name}", guide, holes, wire=True).hide_select = True
    reference = collection("Finished parts (reference, hidden)", hidden=True)
    if finished is not None:
        add("Finished body", finished, reference, color=BODY_COLOR).data.shade_smooth()
    if piece is not None:
        add("Collar piece (print)", piece, reference, color=COLLAR_COLOR)
    for ob in bpy.data.objects:                       # the owner's viewing frame, baked: every object keeps rotation 0,
        if ob.matrix_world == Matrix.Identity(4):     # but the cones, whose own axes are the cone's (tilt = the object's rotation)
            ob.data.transform(TO_OWNER_VIEW)
            ob.data.update()
        else:
            ob.matrix_world = TO_OWNER_VIEW @ ob.matrix_world
    scene.unit_settings.system = "METRIC"
    scene.unit_settings.scale_length = 0.001
    scene.unit_settings.length_unit = "MILLIMETERS"
    bpy.context.preferences.filepaths.save_version = 0
    bpy.ops.wm.save_as_mainfile(filepath=str(path))


def main(argv):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--variant", choices=sorted(VARIANTS), default="lean")
    parser.add_argument("--out", type=Path, default=None)
    parser.add_argument("--yaw", type=float, default=None, help="replace the variant's port_yaw_deg")
    parser.add_argument("--shift", type=float, default=None, help="replace the variant's shift of the window toward the bulb end, mm")
    parser.add_argument("--thumbs", type=float, default=None, help="replace how far the thumb holes go with the window, mm")
    parser.add_argument("--ellipse-mm", type=float, default=None, help="the aperture an ellipse of the same area, this long along the jet (7.56, 8.89, 10.22)")
    parser.add_argument("--bowl-centre", type=float, default=None, help="replace bowl_centre_xw_mm (a trial)")
    parser.add_argument("--bowl-half-length", type=float, default=None, help="replace bowl_half_length_mm (a trial)")
    parser.add_argument("--collar-start", type=float, default=COLLAR_START_MM, help="mm along the neck from its base ring")
    parser.add_argument("--collar-height", type=float, default=COLLAR_HEIGHT_MM, help="mm from the start to the upper rim; 0: no collar")
    parser.add_argument("--collar-thickness", type=float, default=COLLAR_THICKNESS_MM, help="the collar's wall, mm")
    parser.add_argument("--collar-rim", choices=("cut", "above", "trim", "blend"), default="above", help="a fitted collar's lower rim (see cone_neck.collar_rings)")
    parser.add_argument("--collar-plain", action="store_true", help="a flat lower rim: do not fit it to the body")
    parser.add_argument("--cap-groove", action="store_true", help="a groove round the neck below the mouth end, for the snap of tools/prototype_mouth_cap.py")
    parser.add_argument("--renders", action="store_true")
    parser.add_argument("--chamber-trial", choices=CHAMBER_TRIALS, help="build a chamber experiment with the 3.4 mm test gap (75 cm³ unless --volume)")
    parser.add_argument("--volume", type=float, default=75.0, help="air volume, cm³; another volume gives another window, so a new voicing hash (a chamber trial only)")
    parser.add_argument("--no-body", action="store_true", help="only the .blend: do not build and check the body")
    args = parser.parse_args(argv)
    variant = dict(VARIANTS[args.variant])
    variant.update({k: x for k, x in (("yaw", args.yaw), ("shift", args.shift), ("thumbs", args.thumbs)) if x is not None})
    body_id = f"{BASE_ID}-{args.variant}" + ("" if args.ellipse_mm is None else f"-e{round(100 * args.ellipse_mm)}")
    if args.cap_groove:
        body_id += "-capgroove"
    if args.chamber_trial:
        body_id += f"-exp-{args.chamber_trial}" + ("" if args.volume == 75.0 else f"-v{round(10 * args.volume)}")
    out = (args.out or ROOT / "addon_out" / body_id).resolve()
    out.mkdir(parents=True, exist_ok=True)
    params = kernel_bridge.load_params()
    preset = preset_of(variant, dict(BOWL, **{k: x for k, x in (("bowl_centre_xw_mm", args.bowl_centre), ("bowl_half_length_mm", args.bowl_half_length)) if x is not None}), args.ellipse_mm, args.volume)
    if args.chamber_trial:
        preset.update(CHAMBER_TRIALS[args.chamber_trial], subhole_gap_mm=3.4)
        preset.pop("no_tube_holes", None)
        if args.volume != 75.0:                         # the sheet's ends are mm at 75 cm3: they go with the body's length
            preset.update({k: preset[k] * (args.volume / 75.0) ** (1.0 / 3.0) for k in ("chamber_sheet_start_mm", "chamber_sheet_end_mm") if k in preset})
    elif args.volume != 75.0:
        parser.error("--volume is for a chamber trial: the prefab is 75 cm³")
    base = shell_edit.base_parts(preset, args.volume, params=params, body_id=body_id, verbose=False)
    (shell, _), _ = shell_edit._uneven_of(preset, base, params)
    v = base.sizing.voicing
    cone = Cone(*cone_rings(base, variant["base"], variant["base_shift"]))

    scratch = bpy.data.collections.new("scratch")
    bpy.context.scene.collection.children.link(scratch)       # in the scene: the reading at the finish levels needs the depsgraph
    groove_at = cap_groove_at(cone) if args.cap_groove else None
    _, neck = frustum_object("neck", cone.neck(groove_at), scratch, cone.placing)
    envelope = body_mod.join_user_shell((shell, neck), meshutil.BooleanLog())       # the collar is not part of the body
    least, at = plastic_around_pipe(envelope, base, (v.window_length_mm, base.voicing.windway_frame()))
    face = mouth_face_plastic(base)
    inside = cone.leaves_body(shell)
    by = {h.name: h for h in base.layout.holes}
    o, fx, fy = (np.asarray(x, float) for x in base.voicing.frame[:3])
    result = dict(
        body_id=body_id, variant=variant, voicing_hash=v.version_hash, bowl={k: preset[k] for k in BOWL},
        cone=dict(points=POINTS, subsurf_levels=SUBSURF_LEVELS, length_mm=cone.length, bevel_mm=NECK_BEVEL_MM,
                  mouth_face_mm=[2 * (cone.rings[1][1] - NECK_BEVEL_MM), 2 * (cone.rings[1][2] - NECK_BEVEL_MM)],
                  base_mm=[2 * cone.rings[0][1], 2 * cone.rings[0][2]],
                  top_centre_from_base_centre_xyz_mm=(cone.at(cone.length).mean(axis=0) - cone.at(0.0).mean(axis=0)).tolist(),
                  inside_body_along_neck_mm=[float(inside.min()), float(inside.max())]),
        plastic_around_pipe=dict(least_mm=least, at_mm_from_exit=-at, mouth_face_least_mm=face, limit_mm=voicing_geo.NECK_MIN_WALL_MM),
        thumbs_from_window={n: dict(across_mm=float((np.asarray(by[n].centre) - o) @ fy), d_mm=by[n].d_mm,
                                    edge_to_bowl_outline_mm=float(abs((np.asarray(by[n].centre) - o) @ fy) - 0.5 * by[n].d_mm - preset["bowl_half_width_mm"]))
                            for n in ("L_thumb", "R_thumb")},
    )
    print("CONE", json.dumps(result, indent=1), flush=True)

    window, finished, body, collar, piece = base.voicing.window, None, None, None, None
    if v.window_cut == "bowl":
        window = bowl_cut.cutter(base.voicing, v, envelope, base.air)[:2]
    if args.collar_height > 0:
        collar, result["collar"] = collar_rings(cone, inside, args.collar_start, args.collar_height, not args.collar_plain, args.collar_thickness,
                                                keep_out=bowl_keep_out(base), rim="cut" if args.collar_rim == "trim" else args.collar_rim, shell=shell)
        outside = frustum_object("collar", collar, scratch, cone.placing, result["collar"]["soft_rings"])[1]
        piece, result["collar"]["piece"] = collar_piece(outside, neck, shell, None if v.window_cut == "bowl" else window)
        if args.collar_rim == "trim":
            piece, result["collar"]["piece"] = bevel_cut_edge(piece, shell, outside, result["collar"]["bevel_mm"])
        export.write_stl(out / f"{body_id}_collar.stl", *piece)
    if not args.no_body:
        body = api.build_checked_body(preset, args.volume, out, params=params, root=ROOT, body_id=body_id, outer=(shell, neck))
        finished = export.read_stl(body.files["stl"])
        result["body_unexpected_failures"] = [c["name"] for c in checks_geo.unexpected_failures(body)]
        result["voicing_hash_built"] = body.voicing_hash
        if args.chamber_trial:
            if "chamber_sheet_solid" in body.info:                          # for tools/chamber_sheet_network.py
                export.write_stl(out / f"{body_id}_sheet.stl", *body.info["chamber_sheet_solid"])
            if "chamber_bypass_solid" in body.info:                         # 2026-12-08: the bypass's walls, for the review blend
                export.write_stl(out / f"{body_id}_bypass.stl", *body.info["chamber_bypass_solid"])
            result["chamber_trial"] = dict(name=args.chamber_trial, patches=body.info.get("thumb_patches"),
                                           sheet=body.info.get("chamber_sheet"), bypass=body.info.get("chamber_bypass"),
                                           window=dict(zip(("labium", "jet", "across", "outward"),
                                                           ([float(x) for x in f] for f in body.voicing.frame))),
                                           air_cm3=body.air_capped_cm3,
                                           holes=[dict(name=h.name, centre=list(h.centre), axis=list(h.axis),
                                                       diameter_mm=h.d_mm, wall_mm=h.wall_mm) for h in body.layout.holes])
        built = {h.name: h for h in body.layout.holes}
        result["subholes_built"] = {s: dict(parent=r["parent"], slide_mm=r["slide_mm"], d_mm=built[s].d_mm, parent_d_mm=built[r["parent"]].d_mm,
                                            edge_gap_mm=r["slide_mm"] - 0.5 * built[s].d_mm - 0.5 * built[r["parent"]].d_mm,
                                            span_over_both_mm=r["slide_mm"] + 0.5 * built[s].d_mm + 0.5 * built[r["parent"]].d_mm)
                                    for s, r in body.layout.subholes.items()}
        report.write_body_report(body, out, written_by="Built with tools/prototype_cone_neck.py.", json_default=body_mod._json_default)
    (out / "cone-neck-checks.json").write_text(json.dumps(result, indent=2, allow_nan=False) + "\n")
    if args.renders and finished is not None:
        from ocarina_addon import render

        parts = [(*finished, BODY_COLOR)] + ([(*piece, COLLAR_COLOR)] if piece is not None else [])
        render.render_views(parts, str(out), views=("bottom", "iso_bottom", "top"), size_px=1100)
    save_blend(out / f"{body_id}.blend", base, shell, window, finished, cone, collar, piece, body.layout if body is not None else base.layout,
               result.get("collar", {}).get("soft_rings", ()), groove_at)
    bad_piece = piece is not None and not (result["collar"]["piece"]["closed"] and result["collar"]["piece"]["pieces"] == 1)
    return int(min(least, face) < voicing_geo.NECK_MIN_WALL_MM or bool(result.get("body_unexpected_failures")) or bad_piece)


if __name__ == "__main__":
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    if main(argv):
        raise RuntimeError("The cone neck prototype failed a check. See cone-neck-checks.json.")
