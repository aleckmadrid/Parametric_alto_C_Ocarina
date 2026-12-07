"""Compare the exported 75 cm³ cone-neck chamber trials. Run in Blender after their checks finish."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np
from mathutils import Vector

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from ocarina_addon import export, meshutil

PREFIX = "P4-bowl-sculpt-grip-75-cone-neck-lean-exp-"
TRIALS = ("pockets", "spencer", "spencer-refined", "spencer-wide-flanks", "patent50")


def wall_overhang(air, reference, walls, crest_mm, base_mm):
    """Area of new interior surfaces steeper than the 45° overhang line with the bulb end down."""
    vertices, faces = air
    triangles = vertices[faces]
    normals = np.cross(triangles[:, 1] - triangles[:, 0], triangles[:, 2] - triangles[:, 0])
    centres = triangles.mean(axis=1)
    twice_area = np.linalg.norm(normals, axis=1)
    # Air normals point into plastic. +X faces the tail of the body and is up in this print.
    overhang = normals[:, 0] > np.sqrt(0.5) * twice_area
    areas = {}
    for name, wall in walls.items():
        radius = 0.5 * max(crest_mm, base_mm) + wall["flank_mm"] + 0.5
        in_band = np.abs(centres[:, 0] - wall["x_mm"]) < radius
        area = 0.0
        for index in np.flatnonzero(overhang & in_band):
            # Exclude the unchanged shell. The pockets-only loft changes scale slightly, so use a 0.35 mm tolerance.
            distance = reference.find_nearest(Vector(centres[index]))[3]
            if distance is not None and distance > 0.35:
                area += 0.5 * twice_area[index]
        areas[name] = area
    return areas


def read_trial(root, name):
    body_id = PREFIX + name
    folder = root / body_id
    record = json.loads((folder / "cone-neck-checks.json").read_text(encoding="utf-8"))
    checks = json.loads((folder / f"{body_id}_checks.json").read_text(encoding="utf-8"))
    air = export.read_stl(folder / f"{body_id}_air_capped.stl")
    return record, checks, air


def main(argv):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT / "addon_out", help="parent folder for the trial builds")
    parser.add_argument("--pockets-root", type=Path, help="parent folder for a separately built pockets-only control")
    parser.add_argument("--out", type=Path, default=ROOT / "addon_out" / "chamber-experiments-2026-12-06" / "wall-comparison.json")
    parser.add_argument("--trials", nargs="+", choices=TRIALS[2:], default=TRIALS[2:],
                        help="variants to compare with both controls")
    args = parser.parse_args(argv)
    data = {"pockets": read_trial(args.pockets_root or args.root, "pockets")}
    data.update({name: read_trial(args.root, name) for name in ("spencer", *args.trials)})
    reference = meshutil.bvh(*data["pockets"][2])
    current = {h["name"]: h for h in data["spencer"][0]["chamber_trial"]["holes"]}
    comparison = {}
    for name, (record, checks, air) in data.items():
        chamber = record["chamber_trial"]
        walls = chamber["patches"]["partitions"]
        hole_delta = {h["name"]: dict(
            centre_mm=float(np.linalg.norm(np.asarray(h["centre"]) - current[h["name"]]["centre"])),
            diameter_mm=h["diameter_mm"] - current[h["name"]]["diameter_mm"],
            wall_mm=h["wall_mm"] - current[h["name"]]["wall_mm"])
            for h in chamber["holes"]}
        mode = checks["measurements"]["cavity_mode"]
        mode_check = next(c for c in checks["checks"] if c["name"] == "cavity_mode_computed")
        comparison[name] = dict(
            voicing_hash=record["voicing_hash_built"], capped_air_cm3=chamber["air_cm3"],
            loft_cm3=chamber["patches"]["loft_cm3"], partitions=walls,
            first_capped_mode_hz=mode.get("f1_hz"), first_capped_mode_over_f6=mode.get("ratio"),
            cavity_mode_status=mode_check["status"],
            bore_changes_from_spencer=hole_delta,
            bulb_down_wall_overhang_mm2=(wall_overhang(air, reference, walls["walls"], walls["thickness_mm"], walls["base_mm"])
                                         if walls else {}),
            unexpected_failures=record["body_unexpected_failures"])
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(comparison, indent=2, allow_nan=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main(sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else [])
