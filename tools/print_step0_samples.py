"""The samples of print step 0 (prompts/handover.md section 3; 2026-12-09), read from a built cone-neck body.

blender -b --factory-startup --python-exit-code 1 --python tools/print_step0_samples.py -- [--cap-groove]

Two STLs beside the body's files, both in print position (do not rotate them):
    <id>_step0_plate.stl   a 3 mm plate on a foot, its bores horizontal as on a body that stands on its bulb end.
                           Bottom row: the three smallest bores. Then, left to right: the left pair (the subhole
                           above its parent) at the body's own spacing and 0.9 mm wider (the 3.4 mm test gap), the
                           right pair the same way, and the plain control's thumb hole.
    <id>_step0_neck.stl    the neck from just under the collar to the mouth end, closed (no windway), for the
                           collar's fit. With --cap-groove it has the cap groove, so it also serves as the pressure
                           cap's test neck (tools/prototype_mouth_cap.py writes a shorter one).
The collar itself is the body's <id>_collar.stl.

shortcut: the plate is flat and the pairs are at their distance on the skin, so the feel is the spacing's, not the
body's curve; upgrade to a patch cut from the body if the plate does not settle the subhole spacing.
Nothing here is measured.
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
from ocarina_addon.cone_neck import COLLAR_START_MM, Cone, cap_groove_at, cone_rings, frustum_object
from tools.prototype_cone_neck import BASE_ID, VARIANTS, preset_of

PLATE_MM = 3.0                 # the wall of the small bores on the body (their chimneys are 3.0 mm)
TEST_GAP_MORE_MM = 3.4 - 2.5   # the test prints' subhole gap less the add-on layout's (handover section 3)
THUMB_D_MM = 13.4              # the plain control's right thumb hole at print size (handover section 3: 13.36 mm)
MARGIN_MM = 5.0                # plastic round every bore and between groups
FOOT_MM = (2.0, 14.0)          # the foot: its height, its depth to each side of the plate
NECK_BELOW_COLLAR_MM = 6.0     # the neck sample starts this far under the collar's flat rim


def plate(holes, skin):
    """The plate as (V, F), standing: x along it, y through it (the bores' axis), z up. And what was cut."""
    d = {h["name"]: float(h["d_kernel_mm"]) for h in holes}
    small = sorted(d, key=d.get)[:3]
    cuts, x = [], MARGIN_MM
    for name in small:                                             # the bottom row
        cuts.append((name, x + 0.5 * d[name], d[name]))
        x += d[name] + MARGIN_MM
    z_row = FOOT_MM[0] + MARGIN_MM + 0.5 * max(d[n] for n in small)
    pairs, top = [], z_row
    x, z_pair = MARGIN_MM, z_row + 0.5 * max(d[n] for n in small) + MARGIN_MM
    for sub in ("sub1", "sub2"):
        parent = skin[sub]["parent"]
        for more in (0.0, TEST_GAP_MORE_MM):
            dist, cx = float(skin[sub]["dist_3d"]) + more, x + 0.5 * d[parent]
            pairs += [(parent, cx, z_pair + 0.5 * d[parent], d[parent]), (sub, cx, z_pair + 0.5 * d[parent] + dist, d[sub])]
            top = max(top, z_pair + 0.5 * d[parent] + dist + 0.5 * d[sub])
            x += d[parent] + MARGIN_MM
    pairs.append(("thumb", x + 0.5 * THUMB_D_MM, z_pair + 0.5 * THUMB_D_MM, THUMB_D_MM))
    width, top = x + THUMB_D_MM + MARGIN_MM, max(top, z_pair + THUMB_D_MM) + MARGIN_MM
    solid = meshutil.boolean(meshutil.box_local(0.0, width, 0.0, PLATE_MM, 0.0, top),
                             meshutil.box_local(0.0, width, -FOOT_MM[1], PLATE_MM + FOOT_MM[1], 0.0, FOOT_MM[0]), "UNION")[:2]
    cuts = [(n, cx, z_row, dd) for n, cx, dd in cuts] + pairs
    for _, cx, cz, dd in cuts:
        solid = meshutil.boolean(solid, meshutil.cylinder((cx, 0.0, cz), (0.0, 1.0, 0.0), 0.5 * dd, -1.0, PLATE_MM + 1.0), "DIFFERENCE")[:2]
    return solid, dict(size_mm=[width, PLATE_MM, top], bores=[dict(hole=n, x_mm=cx, z_mm=cz, d_mm=dd) for n, cx, cz, dd in cuts])


def main(argv):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--variant", choices=sorted(VARIANTS), default="lean")
    parser.add_argument("--cap-groove", action="store_true", help="read the body built with --cap-groove; the neck sample gets the groove")
    args = parser.parse_args(argv)
    variant, body_id = VARIANTS[args.variant], f"{BASE_ID}-{args.variant}" + ("-capgroove" if args.cap_groove else "")
    out = ROOT / "addon_out" / body_id
    m = json.loads((out / f"{body_id}_checks.json").read_text())["measurements"]     # the body as built: run prototype_cone_neck.py first
    (pV, pF), result = plate(m["holes"], m["ergonomics"]["outer"])
    result["plate_closed"] = bool(meshutil.manifold_report(pV, pF)["manifold"])
    assert len(result["bores"]) == 12 and min(b["d_mm"] for b in result["bores"]) >= 2.0     # 3 small, 2 x 2 pairs, the thumb; the print floor

    base = shell_edit.base_parts(preset_of(variant), 75.0, params=kernel_bridge.load_params(), body_id=body_id, verbose=False)
    cone = Cone(*cone_rings(base, variant["base"], variant["base_shift"]))
    scratch = bpy.data.collections.new("scratch")
    bpy.context.scene.collection.children.link(scratch)       # in the scene: the reading at the finish levels needs the depsgraph
    stub = cone.neck(cap_groove_at(cone) if args.cap_groove else None)
    stub[0] = cone.at(COLLAR_START_MM - NECK_BELOW_COLLAR_MM)
    nV, nF = frustum_object("step 0 neck", stub, scratch, cone.placing)[1]
    result["neck_closed"] = bool(meshutil.manifold_report(nV, nF)["manifold"])
    result["neck_mm"] = cone.length - COLLAR_START_MM + NECK_BELOW_COLLAR_MM
    export.write_stl(out / f"{body_id}_step0_plate.stl", pV, pF)
    export.write_stl(out / f"{body_id}_step0_neck.stl", (nV - cone.at(cone.length).mean(axis=0)) @ np.array(cone.placing[1:]).T, nF)   # on its cut end
    (out / f"{body_id}_step0.json").write_text(json.dumps(result, indent=1))
    print("STEP 0", json.dumps(result, indent=1), flush=True)
    return int(not (result["plate_closed"] and result["neck_closed"]))


if __name__ == "__main__":
    sys.exit(main(sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []))
