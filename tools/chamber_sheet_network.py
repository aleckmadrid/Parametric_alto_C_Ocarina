"""The ECAN3 cell network on a chamber trial (docs/14): the scale of the trial body, of the same body with its sheet
turned into air (same holes; only for a body with a sheet), and of the pockets-only control (same air volume, its own
holes). Synthetic, pre-calibration.

    .venv/bin/python tools/chamber_sheet_network.py [--body eclipse-sheet] [--grid 0.8:3 0.4:2]

Reads the two trial builds in addon_out/ (tools/prototype_cone_neck.py --chamber-trial pockets | NAME) and writes
addon_out/chamber-experiments-2026-12-06/<NAME>-network.json (sheet-network.json for eclipse-sheet). Needs scikit-image
(cellnet.py). A grid is voxel:cell in mm. Pick voxels that divide the sheet's thickness, or the voxel sheet is the wrong
thickness.
An inward tube is read as a longer hole neck (chimney = wall + tube, as the kernel sizes it), opening at the tube's inner
end (2026-12-08). shortcut: the tube's wall is in the voxels only, and a gap under one cell between the tube's end and a
wall or sheet is smeared; upgrade with a finer grid if a tube ends within 2 mm of a surface.
"""
from __future__ import annotations

import argparse
import json
import math
import sys
import tomllib
from pathlib import Path

import numpy as np
from scipy import ndimage as ndi
from scipy.optimize import brentq

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "Analizes_ocarinas" / "ECAN3_experimental" / "tools"))

import cellnet as cn                                                    # noqa: E402
from ocarina_addon import kernel_bridge                                 # noqa: E402
from ocarina_addon.cavity_mode_solver import read_triangles, voxelize   # noqa: E402

PREFIX = "P4-bowl-sculpt-grip-75-cone-neck-lean-exp-"
ATTACH_MM = 7.0             # an opening's attachment radius, as validated in the study's test_cellnet.py
K_HOLE = 0.8                # the print holes' end correction, as the kernel sized them
ok = kernel_bridge.kernel().ocarina_kernel


def load_body(root: Path, name: str, h: float, window: dict | None = None) -> dict:
    """The trial's capped air as voxels, its bores taken out (the network gets them as conductances), and its window."""
    folder = root / (PREFIX + name)
    trial = json.loads((folder / "cone-neck-checks.json").read_text(encoding="utf-8"))["chamber_trial"]
    measured = json.loads((folder / f"{PREFIX}{name}.json").read_text(encoding="utf-8"))["measurements"]
    path = folder / f"{PREFIX}{name}_air_capped.stl"
    mask, mesh_mm3, _ = voxelize(path, h)
    box = read_triangles(path)[1:3]
    origin = box[0] + 0.5 * h
    X = origin + h * np.stack(np.meshgrid(*[np.arange(n) for n in mask.shape], indexing="ij"), axis=-1)
    holes, bores = {}, np.zeros_like(mask)
    for r in measured["holes"]:
        rel = X - np.asarray(r["centre"])
        axis = np.asarray(r["axis"])
        s = rel @ axis
        # an inward tube is part of the hole's neck (its chimney is wall + tube, 2026-12-08): its bore leaves the chamber's
        # cells too, and the hole opens into the chamber at the tube's inner end
        tube = float(r.get("tube_kernel_mm") or 0.0)
        bore = mask & (s > -tube) & (np.linalg.norm(rel - s[..., None] * axis, axis=-1) < 0.5 * r["d_kernel_mm"])
        area = math.pi * r["d_kernel_mm"] ** 2 / 4.0
        holes[r["name"]] = dict(bore=bore, A=area, t=r["chimney_kernel_mm"], G=ok.conductance(area, r["chimney_kernel_mm"], K_HOLE),
                                tube_mm=tube, beyond_end=(s < -tube + 0.5 * h) if tube > 0 else None, axis=axis, d_mm=r["d_kernel_mm"],
                                tube_wall_mm=r.get("tube_wall_measured_mm"))
        bores |= bore
    cav = mask & ~bores
    # the window: the capped end of the voicing pocket, behind the labium (the edge the jet strikes)
    w = trial.get("window") or window                               # a build from before 2026-12-06 has none: the control's
    labium, jet, outward = (np.asarray(w[k], float) for k in ("labium", "jet", "outward"))
    rel = X - (labium - 0.5 * measured["voicing"]["window_length_mm"] * jet)
    s = rel @ outward
    column = cav & (np.linalg.norm(rel - s[..., None] * outward, axis=-1) < 3.5)
    window = np.argwhere(column & (s > s[column].max() - 1.5 * h))
    closed_mm3 = cav.sum() * h ** 3 + sum(x["A"] * x["t"] for x in holes.values())
    assert abs(closed_mm3 / mesh_mm3 - 1.0) < 0.01, (name, closed_mm3, mesh_mm3)     # the voxel air is the mesh's air
    return dict(cav=cav, X=X, origin=origin, holes=holes, window=window, labium=labium, sheet=trial.get("sheet"), window_record=w,
                bores=bores, box=box, sheet_stl=folder / f"{PREFIX}{name}_sheet.stl",
                mesh_cm3=mesh_mm3 / 1000.0, closed_cm3=closed_mm3 / 1000.0)


def sheet_as_air(body: dict, h: float, passage_walls: bool = False) -> np.ndarray:
    """The sheet's voxels on the body's grid, from the solid the build wrote (<body id>_sheet.stl). A duct through the
    sheet (passages.py, 2026-12-08) gave the sheet inside it back as air: that part is air already, and by default a
    passage's own wall stays. passage_walls: the walls of the sheet's ducts and tubes become air too, as the ECAN3
    study's reference for the real instrument removes its duct with its floor (verify-2b point 1, 2026-12-08): the
    plastic in the wall's cylinder (radius inside - 0.6 voxel to outside + 0.6 voxel) from 0.5 mm inside the hole's inner
    end to one voxel past the passage's end. A tube's bore stays the hole's neck (the hole keeps the conductance it was
    sized with). shortcut: the cylinder also takes the shell's own plastic inside it (a thumb pocket's cup rim near the
    root); upgrade with the build's wall solid if the figure is used beyond a comparison."""
    fill = voxelize(body["sheet_stl"], h, box=body["box"])[0] & ~body["cav"] & ~body["bores"]
    passages = (body["sheet"].get("passages") or {}) if body["sheet"] else {}
    removed = body["sheet"]["removed_cm3"] - sum(p.get("sheet_given_back_cm3", 0.0) for p in passages.values())
    assert abs(fill.sum() * h ** 3 / 1000.0 / removed - 1.0) < 0.1, (fill.sum() * h ** 3, removed)
    if passage_walls:
        for name, p in passages.items():
            if p["kind"] == "near":
                continue
            hole = body["holes"][name]
            rel = body["X"] - np.asarray(p["inner_end"])
            depth = -(rel @ hole["axis"])                                    # mm inward from the inner end
            r = np.linalg.norm(rel + depth[..., None] * hole["axis"], axis=-1)
            rin, rout = (0.5 * p["inner_d_mm"], 0.5 * p["outer_d_mm"]) if p["kind"] == "duct" else \
                (0.5 * hole["d_mm"], 0.5 * hole["d_mm"] + hole["tube_wall_mm"])
            fill = fill | (~body["cav"] & ~body["bores"] & (r > rin - 0.6 * h) & (r < rout + 0.6 * h) & (depth > 0.5) & (depth < p["length_mm"] + h))
    return fill


def network(body: dict, cav: np.ndarray, h: float, cell: float):
    net = cn.build_cells(cav, body["origin"], h, cell_mm=cell)
    cn.attach_opening(net, "window", body["window"], radius_mm=ATTACH_MM)
    six = ndi.generate_binary_structure(3, 1)
    for name, hole in body["holes"].items():
        at = ndi.binary_dilation(hole["bore"], six, iterations=2) & cav
        if hole["beyond_end"] is not None:          # a tube: only the cells at its open end, not those along its outside
            at &= hole["beyond_end"]
            assert at.any(), (name, "no chamber cell at the tube's open end")
        cn.attach_opening(net, name, np.argwhere(at), radius_mm=ATTACH_MM)
    return net


def scale(body: dict, net, window_g: float, order: list, c: float) -> list:
    """The first three modes of every fingering of the scale, and how evenly the air takes part in the first."""
    rows = []
    for j in range(len(order) + 1):
        openings = {"window": cn.deembed(net, "window", window_g)}
        openings.update({n: cn.deembed(net, n, body["holes"][n]["G"]) for n in order[:j]})
        closed = {n: body["holes"][n]["A"] * body["holes"][n]["t"] for n in order[j:]}
        f, modes = cn.solve(net, openings, c, n_modes=3, dV_closed=closed)
        rows.append(dict(modes_hz=[float(x) for x in f], participation_ratio=cn.participation(net, modes[:, 0])[2]))
    return rows


def run(root: Path, name: str, h: float, cell: float, order: list, targets: list, c: float, control: str = "pockets") -> dict:
    """The record keeps the keys "sheet" (the trial body) and "sheet_removed" whatever the trial is."""
    control = load_body(root, control, h)
    sheet = load_body(root, name, h, control["window_record"])               # every trial has the same voicing
    fill = sheet_as_air(sheet, h) if sheet["sheet"] else np.zeros_like(sheet["cav"])
    nets = dict(pockets=(control, network(control, control["cav"], h, cell)), sheet=(sheet, network(sheet, sheet["cav"], h, cell)))
    if sheet["sheet"]:
        nets["sheet_removed"] = (sheet, network(sheet, sheet["cav"] | fill, h, cell))
    # one window for all three bodies (they share the voicing): the one that puts the control's lowest note on pitch
    net0 = nets["pockets"][1]
    closed0 = {n: x["A"] * x["t"] for n, x in control["holes"].items()}
    window_g = brentq(lambda g: cn.solve(net0, {"window": cn.deembed(net0, "window", g)}, c, n_modes=1, dV_closed=closed0)[0][0]
                      - targets[0], 0.2, 60.0, xtol=1e-6)
    out = dict(voxel_mm=h, cell_mm=cell, window_conductance_mm=window_g, sheet_as_air_cm3=float(fill.sum() * h ** 3 / 1000.0),
               displacement_cents=ok.cents(1.0 + fill.sum() * h ** 3 / 1000.0 / sheet["closed_cm3"], 1.0) / 2.0, bodies={})
    for name, (body, net) in nets.items():
        out["bodies"][name] = dict(cells=net.n, closed_air_cm3=body["closed_cm3"] + (out["sheet_as_air_cm3"] if name == "sheet_removed" else 0.0),
                                   scale=scale(body, net, window_g, order, c))
    return out


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--root", type=Path, default=ROOT / "addon_out", help="parent folder of the two trial builds")
    parser.add_argument("--grid", nargs="+", default=["0.8:3", "0.4:2"], help="voxel:cell sizes in mm")
    parser.add_argument("--body", default="eclipse-sheet", help="the chamber trial to compare with the control")
    parser.add_argument("--control", default="pockets", help="the plain body to compare with (pockets-v638 for a 63.8 cm³ trial)")
    parser.add_argument("--out", type=Path, help="default: <body>-network.json in addon_out/chamber-experiments-2026-12-06/")
    args = parser.parse_args(argv)
    args.out = args.out or ROOT / "addon_out" / "chamber-experiments-2026-12-06" / f"{'sheet' if args.body == 'eclipse-sheet' else args.body}-network.json"
    params = tomllib.loads(kernel_bridge.params_path().read_text(encoding="utf-8"))
    order = [r["name"] for r in params["fingering"]["holes"]]
    notes = params["design"]["notes"]
    targets = [ok.midi_f(m, params["design"]["a4_hz"]) for m in params["design"]["notes_midi"]]
    c = ok.c_air(params["design"]["design_air_temp_c"]) * 1000.0
    result = dict(synthetic=True, body=args.body, notes=notes, targets_hz=targets, opening_order=order, k_hole=K_HOLE, attach_mm=ATTACH_MM, grids=[])
    for grid in args.grid:
        h, cell = (float(x) for x in grid.split(":"))
        r = run(args.root, args.body, h, cell, order, targets, c, args.control)
        result["grids"].append(r)
        first = {name: [row["modes_hz"][0] for row in b["scale"]] for name, b in r["bodies"].items()}
        nxt = {name: [row["modes_hz"][1] for row in b["scale"]] for name, b in r["bodies"].items()}
        removed = "sheet_removed" in first                                # a walled body has no sheet to remove
        print(f"{args.body}, voxel {h:g} mm, cells {cell:g} mm: sheet as air {r['sheet_as_air_cm3']:.3f} cm3 (displacement alone {r['displacement_cents']:+.1f} cents)")
        print("note  control Hz   body - control   body - removed   next mode: control / body / removed")
        for j, n in enumerate(notes):
            print(f"{n:4s} {first['pockets'][j]:9.1f} {ok.cents(first['sheet'][j], first['pockets'][j]):+12.1f} c "
                  + (f"{ok.cents(first['sheet'][j], first['sheet_removed'][j]):+12.1f} c" if removed else f"{'':14s}")
                  + f"   {nxt['pockets'][j]:8.0f} {nxt['sheet'][j]:6.0f}" + (f" {nxt['sheet_removed'][j]:6.0f}" if removed else ""))
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(result, indent=1) + "\n", encoding="utf-8")
    print(f"wrote {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
