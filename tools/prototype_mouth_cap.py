"""A snap-on mouth cap with a pressure tap, for measuring the blowing pressure (2026-12-09).

blender -b --factory-startup --python-exit-code 1 --python tools/prototype_mouth_cap.py -- --renders

The cap goes over the neck's mouth end and continues past the mouth face as an oval tube that narrows to the lips.
The air in it is slow, so the tap reads the pressure that drives the windway: at most
(windway exit area / lip opening area)^2 low, about 2 %, the same fraction on every note. A hose barb on the finger
side leans 45 degrees toward the body, for the gauge's 1/8 inch silicone tube. No metal part.

The neck needs its cap groove (tools/prototype_cone_neck.py --cap-groove). The joint is the owner's second sketch of
2026-12-09, "captured TPU seal". Two meshes in one STL for a tool changer; split it into its parts in the slicer:
    the housing (PETG)  the blow tube, the barb, a pocket for the seal and below it a skirt that guides the cap on the
                        neck with CLEAR_MM of play
    the seal (TPU)      a short ring that fills the pocket: no air between it and the housing. A rib on its outside
                        keys it into the housing. It touches the neck in two bands only: a bead with the groove's
                        round section at its lower end (the snap, and a seal) and a lip on the neck's chamfer (the
                        bevel seal, pressed on by the snap). Between them it stands CLEAR_MM off the neck: squeezed
                        TPU keeps its volume and needs that room.
The seal's mesh reaches OVERLAP_MM into the housing's: that shared volume is where the slicer interlaces the materials.
The seal is backed by hard plastic all round, so it gives only as much as the TPU itself. Solid 95A TPU is about seven
times stiffer than O-ring rubber: print the seal with 1 wall and 15 to 20 % gyroid infill, as a sponge.

Print standing on the lip end: the barb rises at 45 degrees and nothing needs supports. Both STLs are written in that
position. The test neck is the neck's upper end with the groove and no windway: with the cap on it no air may pass.
Nothing here is measured: the sizes are from flow arithmetic.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import bpy
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from ocarina_addon import export, kernel_bridge, meshutil, shell_edit
from ocarina_addon.cone_neck import (CAP_GROOVE_FROM_FACE_MM, CAP_GROOVE_PROFILE_MM, COLLAR_THICKNESS_MM, NECK_BEVEL_MM, Cone, cap_groove_at,
                                    cone_rings, frustum_object)
from tools.prototype_cone_neck import BASE_ID, VARIANTS, preset_of
from tools.prototype_neck_collar import BODY_COLOR, COLLAR_COLOR

# Lengths along the neck are from the mouth face, negative down the neck. Sizes across it are from the neck's cone.
SEAL_BOTTOM_MM = -5.0          # the seal stands on a ledge of the housing here, 0.6 mm below the groove
SEAL_MM = 2.5                  # the pocket's wall: the TPU is this thick less CLEAR_MM (it was 1.0 with a gap behind it)
KEY_MM = (-3.7, -2.7, 0.7)     # the seal's rib into the housing: from, to, how far beyond the pocket's wall
CLEAR_MM = 0.25                # between the neck and the cap, housing and seal alike, outside the bead and the lip
BEAD_SQUEEZE_MM = 0.05         # the bead is this much higher than the groove is deep. Too stiff to snap on: make it negative
LIP_PRESS_MM = 0.2             # the lip sits this much lower than the neck's chamfer: the snap presses it on
ROOF_TOP_MM = 0.6              # the pocket's roof meets the tube's bore here
ROOF_RUN = 0.45                # mm the roof drops for each mm outward
HOUSING_MM = 5.4               # the housing's outside round the seal (it was 3.1): 2.2 mm of PETG behind the rib
OVERLAP_MM = 0.4               # the seal's mesh reaches this far into the housing's
TUBE_BORE_MM = -NECK_BEVEL_MM  # the blow tube's bore is the neck's mouth face, so the lip covers the whole chamfer
LIP_NARROW_MM = 2.0            # the lip end is this much smaller all round than the tube (the neck's own size before its chamfer)
LIP_WALL_MM = 1.4              # the wall at the lip end
BOX_MM = 16.0                  # the tube past the mouth face: the barb's foot ends 6.6 mm along it, the rest is for the lips
LIP_BEVEL_MM = 0.6
TAP_AT_MM = 2.0                # the barb's centre on the outside, past the mouth face
TAP_D_MM = 1.5
# The barb, (mm along its axis from the cap's outside, diameter): a foot, a shank, one barb, a nose (owner's picture,
# 2026-12-09). For 1/8 inch (3.2 mm) silicone tube: it goes over the 4.4 mm barb and closes on the 3.6 mm shank behind it.
# The foot is long: the housing round the seal runs beside it, and a tube of 6.8 mm outside clears that only from 8.2 mm on.
TIP_MM = ((-2.0, 6.5), (7.0, 6.5), (8.5, 3.6), (11.0, 3.6), (11.3, 4.4), (12.1, 4.4), (15.5, 3.0))
TEST_NECK_MM = 26.0            # the test neck's length: the cap covers 12 mm of it
TPU_G_CM3, PETG_G_CM3 = 1.21, 1.27
LINER_COLOR = (0.85, 0.25, 0.2, 1.0)
CUT_AT_MM = 0.05               # the picture's cut, just off the middle: the rings have points exactly on it
CAP_COLOR = (0.75, 0.75, 0.72, 1.0)
SKIRT_BOTTOM_MM = -12.0        # the housing's rim


def cap(cone, scratch):
    """The printed cap for the cone neck as (V, F) of the PETG housing, of the TPU seal and of the seal without its overlap; the neck; a record."""
    neck = frustum_object("neck", cone.neck(cap_groove_at(cone)), scratch, cone.placing)[1]
    centre, i, j, k = cone.placing
    L, tube = cone.length, COLLAR_THICKNESS_MM

    def solid(name, section):
        """The solid inside a section [(mm from the mouth face, mm off the neck's cone)]; past the face the cone is not continued."""
        return frustum_object(name, [cone.at(L + min(u, 0.0), off) + max(u, 0.0) * k for u, off in section], scratch, cone.placing)[1]

    def pocket(grow):
        """The seal's outside, `grow` mm larger: the ledge, the wall with its rib, the roof up into the tube's bore."""
        wall, rib, roof = SEAL_MM + grow, SEAL_MM + KEY_MM[2] + grow, lambda off: ROOF_TOP_MM + grow - (off + NECK_BEVEL_MM) * ROOF_RUN
        return solid("pocket", [(SEAL_BOTTOM_MM - grow, wall), (KEY_MM[0] - grow, wall), (KEY_MM[0] - grow, rib), (KEY_MM[1] + grow, rib),
                                (KEY_MM[1] + grow, wall), (roof(wall), wall), (roof(-2.0), -2.0)])

    deep = max(d for _, d in CAP_GROOVE_PROFILE_MM)
    lips_mm = BOX_MM - TAP_AT_MM - 0.5 * TIP_MM[0][1] * np.sqrt(2.0)          # what is left of the tube past the barb's foot
    narrow, lip_bore = BOX_MM - lips_mm, tube - LIP_NARROW_MM - LIP_WALL_MM
    wide = HOUSING_MM - tube
    outside = solid("housing", [(SKIRT_BOTTOM_MM, tube), (SKIRT_BOTTOM_MM + wide, HOUSING_MM), (TAP_AT_MM - 0.4 - wide, HOUSING_MM), (TAP_AT_MM - 0.4, tube),
                                (narrow, tube), (BOX_MM - LIP_BEVEL_MM, tube - LIP_NARROW_MM), (BOX_MM, tube - LIP_NARROW_MM - LIP_BEVEL_MM)])
    # The neck's side of the cap: clear of the neck, the bead, clear again, the lip on the chamfer, the tube's bore
    # (no ring of the bore on the end face).
    inside = solid("bore", [(SKIRT_BOTTOM_MM - 1.0, CLEAR_MM)]
                   + [(x - CAP_GROOVE_FROM_FACE_MM, CLEAR_MM - (CLEAR_MM + deep + BEAD_SQUEEZE_MM) * d / deep) for x, d in CAP_GROOVE_PROFILE_MM]
                   + [(-NECK_BEVEL_MM - LIP_PRESS_MM - CLEAR_MM, CLEAR_MM), (TUBE_BORE_MM + NECK_BEVEL_MM - LIP_PRESS_MM, TUBE_BORE_MM), (narrow, TUBE_BORE_MM),
                      (BOX_MM + 1.0, TUBE_BORE_MM + (lip_bore - TUBE_BORE_MM) * (lips_mm + 1.0) / lips_mm)])
    side = j if j[2] > 0 else -j                      # the finger side (+Z of the add-on's frame): up when played
    axis = (side - k) / np.sqrt(2.0)
    foot = cone.at(L).mean(axis=0) + TAP_AT_MM * k + (cone.rings[1][2] + tube) * side
    phi, across, top = np.linspace(0.0, 2.0 * np.pi, 32, endpoint=False), np.cross(axis, i), TIP_MM[-1][0]
    tV, tF = meshutil.prism_from_rings([foot + z * axis + 0.5 * d * (np.outer(np.cos(phi), i) + np.outer(np.sin(phi), across)) for z, d in TIP_MM])
    if meshutil.volume(tV, tF) < 0:
        tF = tF[:, ::-1]
    piece = meshutil.boolean(outside, (tV, tF), "UNION")[:2]
    for cut in (inside, meshutil.cylinder(foot, axis, 0.5 * TAP_D_MM, -6.0, top + 1.0, 24)):
        piece = meshutil.boolean(piece, cut, "DIFFERENCE")[:2]
    through = np.sqrt(2.0) * (tube - TUBE_BORE_MM)    # the tap's way through the wall
    tap_open = not meshutil.ray_hits(meshutil.bvh(*piece), foot + (top + 1.0) * axis, -axis, top + 1.0 + through + 1.0)
    # One piece shared out: the housing is all of it outside the pocket, the seal all of it inside the pocket grown by the overlap.
    housing, seal = meshutil.boolean(piece, pocket(0.0), "DIFFERENCE")[:2], meshutil.boolean(piece, pocket(OVERLAP_MM), "INTERSECT")[:2]
    exact = meshutil.boolean(piece, pocket(0.0), "INTERSECT")[:2]             # the seal without the overlap, for the pictures
    reps = [meshutil.manifold_report(*m) for m in (housing, seal)]
    cm3 = [meshutil.volume(*m) / 1000.0 for m in (housing, seal)]
    tree = meshutil.bvh(*housing)                     # the seal's mesh reaches into the housing's: every 20th point of the seal is asked
    keyed = float(np.mean([meshutil.inside(tree, q) for q in seal[0][::20]]))
    la, lb = cone.rings[1][1] + lip_bore, cone.rings[1][2] + lip_bore
    return (housing, seal, exact), neck, dict(
        closed=all(r["manifold"] for r in reps), pieces=[int(r["shells"]) for r in reps], tap_open=bool(tap_open),
        petg_g=cm3[0] * PETG_G_CM3, tpu_g=cm3[1] * TPU_G_CM3, seal_points_inside_housing=keyed,
        # no air between the two: together, less what they share, they are the one piece they were cut from
        gap_between_parts_mm3=float(meshutil.volume(*piece) - meshutil.volume(*housing) - meshutil.volume(*exact)),
        from_mouth_face_mm=dict(housing_rim=SKIRT_BOTTOM_MM, seal=[SEAL_BOTTOM_MM, ROOF_TOP_MM], rib=list(KEY_MM[:2]), bead=1.2 - CAP_GROOVE_FROM_FACE_MM,
                                lip=[-NECK_BEVEL_MM - LIP_PRESS_MM - CLEAR_MM, TUBE_BORE_MM + NECK_BEVEL_MM - LIP_PRESS_MM]),
        seal_mm=SEAL_MM - CLEAR_MM, rib_mm=KEY_MM[2], bead_mm=CLEAR_MM + deep + BEAD_SQUEEZE_MM, bead_squeeze_mm=BEAD_SQUEEZE_MM, lip_press_mm=LIP_PRESS_MM,
        clear_mm=CLEAR_MM, housing_outside_mm=HOUSING_MM, petg_behind_rib_mm=HOUSING_MM - SEAL_MM - KEY_MM[2], overlap_mm=OVERLAP_MM,
        tube_wall_mm=tube - TUBE_BORE_MM, box_mm=BOX_MM, lips_mm=lips_mm,
        lip_end_outside_mm=[2 * (la + LIP_WALL_MM), 2 * (lb + LIP_WALL_MM)], lip_end_bore_mm=[2 * la, 2 * lb], lip_end_bore_area_mm2=float(np.pi * la * lb),
        tap_d_mm=TAP_D_MM, tap_opens_past_mouth_face_mm=TAP_AT_MM + tube - TUBE_BORE_MM, barb_mm=TIP_MM, barb_least_wall_mm=0.5 * (TIP_MM[-1][1] - TAP_D_MM),
        barb_lean_deg=45.0)


def main(argv):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--variant", choices=sorted(VARIANTS), default="lean")
    parser.add_argument("--out", type=Path, default=None)
    parser.add_argument("--renders", action="store_true", help="pictures, with the built body if its STL is in the folder")
    parser.add_argument("--test-neck", action="store_true", help="the pictures show the cap on the test neck, not on the body")
    args = parser.parse_args(argv)
    variant, body_id = VARIANTS[args.variant], f"{BASE_ID}-{args.variant}-capgroove"
    out = (args.out or ROOT / "addon_out" / body_id).resolve()
    out.mkdir(parents=True, exist_ok=True)
    base = shell_edit.base_parts(preset_of(variant), 75.0, params=kernel_bridge.load_params(), body_id=body_id, verbose=False)
    cone = Cone(*cone_rings(base, variant["base"], variant["base_shift"]))
    scratch = bpy.data.collections.new("scratch")
    bpy.context.scene.collection.children.link(scratch)       # in the scene: the reading at the finish levels needs the depsgraph
    (shell, liner, shown), neck, result = cap(cone, scratch)
    v = base.sizing.voicing                           # the jet leaves the windway's exit with the whole pressure as speed
    result["reads_low_at_most"] = (v.windway_width_mm * v.windway_exit_height_mm / result["lip_end_bore_area_mm2"]) ** 2
    stub = cone.neck(cap_groove_at(cone))             # the test neck: the neck's upper end, closed
    stub[0] = cone.at(cone.length - TEST_NECK_MM)
    test = frustum_object("test neck", stub, scratch, cone.placing)[1]
    result["test_neck_closed"] = bool(meshutil.manifold_report(*test)["manifold"])
    frame = np.array(cone.placing[1:]).T              # both files as they print: the cap on its lip end, the test neck on its cut
    printed = lambda V, up: (V - cone.at(cone.length).mean(axis=0)) @ frame * (1.0, up, up)
    export.write_stl(out / f"{body_id}_mouth_cap.stl", printed(np.vstack([shell[0], liner[0]]), -1.0), np.vstack([shell[1], liner[1] + len(shell[0])]))
    export.write_stl(out / f"{body_id}_test_neck.stl", printed(test[0], 1.0), test[1])
    (out / f"{body_id}_mouth_cap.json").write_text(json.dumps(result, indent=1))
    print("MOUTH CAP", json.dumps(result, indent=1), flush=True)
    if args.renders:
        from ocarina_addon import render

        body, collar = (out / f"{body_id}{s}.stl" for s in ("", "_collar"))
        parts = [(*((test if args.test_neck else export.read_stl(body)[:2]) if args.test_neck or body.exists() else neck), BODY_COLOR), (*shell, CAP_COLOR), (*shown, LINER_COLOR)]
        parts += [(*export.read_stl(collar), COLLAR_COLOR)] if collar.exists() and not args.test_neck else []
        centre, i, j, k = cone.placing
        top = cone.at(cone.length).mean(axis=0)
        half = meshutil.frame_points(meshutil.box_local(-60.0, CUT_AT_MM, -30.0, 30.0, -22.0, 40.0)[0], top, i, j, k), meshutil.box_local(0, 1, 0, 1, 0, 1)[1]
        cut = []
        for V, F, color in parts:                     # the cut faces darker, so the windway and the tap read as air
            hV, hF, _ = meshutil.boolean((V, F), half, "INTERSECT")
            on = np.all(np.abs((hV[hF] - top) @ i - CUT_AT_MM) < 1e-4, axis=1)
            cut += [(hV, hF[~on], color), (hV, hF[on], (*(0.5 * c for c in color[:3]), 1.0))]
        render.VIEWS["_cap_cut"] = (tuple(-i), tuple(k))
        render.VIEWS["_cap_iso"] = (tuple(-0.5 * i - j - 0.6 * k), tuple(k))
        mouth = meshutil.frame_points(meshutil.box_local(-60.0, 60.0, -40.0, 40.0, -45.0, 40.0)[0], top, i, j, k), half[1]
        near = [(*meshutil.boolean(p[:2], mouth, "INTERSECT")[:2], p[2]) for p in parts]
        for name, meshes in (("_cap_cut", cut), ("_cap_iso", near)):
            Path(render.render_views(meshes, str(out), views=(name,), size_px=1100)[0]).replace(out / f"mouth{name}.png")
    return int(not (result["closed"] and result["pieces"] == [1, 1] and result["tap_open"] and result["seal_points_inside_housing"] > 0.02
                    and abs(result["gap_between_parts_mm3"]) < 0.5 and result["test_neck_closed"]))


if __name__ == "__main__":
    sys.exit(main(sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []))
