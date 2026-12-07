"""The ECAN3 cell network on the eclipse-sheet chamber trial (docs/14): the scale with the sheet, with the sheet turned
into air (same holes), and on the pockets-only control (same air volume, its own holes). Synthetic, pre-calibration.

    .venv/bin/python tools/chamber_sheet_network.py [--grid 0.8:3 0.4:2]

Reads the two trial builds in addon_out/ (tools/prototype_cone_neck.py --chamber-trial pockets | eclipse-sheet) and
writes addon_out/chamber-experiments-2026-12-06/sheet-network.json. Needs scikit-image (cellnet.py).
A grid is voxel:cell in mm. Pick voxels that divide the sheet's 1.6 mm, or the voxel sheet is the wrong thickness.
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


def load_body(root: Path, name: str, h: float) -> dict:
    """The trial's capped air as voxels, its bores taken out (the network gets them as conductances), and its window."""
    folder = root / (PREFIX + name)
    trial = json.loads((folder / "cone-neck-checks.json").read_text(encoding="utf-8"))["chamber_trial"]
    measured = json.loads((folder / f"{PREFIX}{name}.json").read_text(encoding="utf-8"))["measurements"]
    path = folder / f"{PREFIX}{name}_air_capped.stl"
    mask, mesh_mm3, _ = voxelize(path, h)
    origin = read_triangles(path)[1] + 0.5 * h
    X = origin + h * np.stack(np.meshgrid(*[np.arange(n) for n in mask.shape], indexing="ij"), axis=-1)
    holes, bores = {}, np.zeros_like(mask)
    for r in measured["holes"]:
        rel = X - np.asarray(r["centre"])
        axis = np.asarray(r["axis"])
        s = rel @ axis
        bore = mask & (s > 0.0) & (np.linalg.norm(rel - s[..., None] * axis, axis=-1) < 0.5 * r["d_kernel_mm"])
        area = math.pi * r["d_kernel_mm"] ** 2 / 4.0
        holes[r["name"]] = dict(bore=bore, A=area, t=r["chimney_kernel_mm"], G=ok.conductance(area, r["chimney_kernel_mm"], K_HOLE))
        bores |= bore
    cav = mask & ~bores
    # the window: the capped end of the voicing pocket, behind the labium (the edge the jet strikes)
    w = trial["window"]
    labium, jet, outward = (np.asarray(w[k], float) for k in ("labium", "jet", "outward"))
    rel = X - (labium - 0.5 * measured["voicing"]["window_length_mm"] * jet)
    s = rel @ outward
    column = cav & (np.linalg.norm(rel - s[..., None] * outward, axis=-1) < 3.5)
    window = np.argwhere(column & (s > s[column].max() - 1.5 * h))
    closed_mm3 = cav.sum() * h ** 3 + sum(x["A"] * x["t"] for x in holes.values())
    assert abs(closed_mm3 / mesh_mm3 - 1.0) < 0.01, (name, closed_mm3, mesh_mm3)     # the voxel air is the mesh's air
    return dict(cav=cav, X=X, origin=origin, holes=holes, window=window, labium=labium, sheet=trial.get("sheet"),
                mesh_cm3=mesh_mm3 / 1000.0, closed_cm3=closed_mm3 / 1000.0)


def sheet_as_air(body: dict, h: float) -> np.ndarray:
    """The sheet's voxels: the plastic inside each cross-section's convex outline, near the sheet's height. (The chamber's
    section is convex there, so this also gives back the thin wedge of air that the sheet's root closed.)"""
    from skimage.morphology import convex_hull_image

    cav, sheet, X = body["cav"], body["sheet"], body["X"]
    x = X[:, 0, 0, 0] - body["labium"][0]
    band = np.abs(X[0, :, :, 2] - sheet["z_mm"]) <= 0.5 * sheet["thickness_mm"] + sheet["fillet_mm"] + h
    fill = np.zeros_like(cav)
    for i in np.flatnonzero((x > sheet["start_mm"] - 3.0) & (x < sheet["end_mm"] + 3.0)):
        if cav[i].any():
            fill[i] = convex_hull_image(cav[i]) & ~cav[i] & band
    assert abs(fill.sum() * h ** 3 / 1000.0 / sheet["removed_cm3"] - 1.0) < 0.1, (fill.sum() * h ** 3, sheet["removed_cm3"])
    return fill


def network(body: dict, cav: np.ndarray, h: float, cell: float):
    net = cn.build_cells(cav, body["origin"], h, cell_mm=cell)
    cn.attach_opening(net, "window", body["window"], radius_mm=ATTACH_MM)
    six = ndi.generate_binary_structure(3, 1)
    for name, hole in body["holes"].items():
        cn.attach_opening(net, name, np.argwhere(ndi.binary_dilation(hole["bore"], six, iterations=2) & cav), radius_mm=ATTACH_MM)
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


def run(root: Path, h: float, cell: float, order: list, targets: list, c: float) -> dict:
    control, sheet = load_body(root, "pockets", h), load_body(root, "eclipse-sheet", h)
    fill = sheet_as_air(sheet, h)
    nets = dict(pockets=(control, network(control, control["cav"], h, cell)), sheet=(sheet, network(sheet, sheet["cav"], h, cell)),
                sheet_removed=(sheet, network(sheet, sheet["cav"] | fill, h, cell)))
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
    parser.add_argument("--out", type=Path, default=ROOT / "addon_out" / "chamber-experiments-2026-12-06" / "sheet-network.json")
    args = parser.parse_args(argv)
    params = tomllib.loads(kernel_bridge.params_path().read_text(encoding="utf-8"))
    order = [r["name"] for r in params["fingering"]["holes"]]
    notes = params["design"]["notes"]
    targets = [ok.midi_f(m, params["design"]["a4_hz"]) for m in params["design"]["notes_midi"]]
    c = ok.c_air(params["design"]["design_air_temp_c"]) * 1000.0
    result = dict(synthetic=True, notes=notes, targets_hz=targets, opening_order=order, k_hole=K_HOLE, attach_mm=ATTACH_MM, grids=[])
    for grid in args.grid:
        h, cell = (float(x) for x in grid.split(":"))
        r = run(args.root, h, cell, order, targets, c)
        result["grids"].append(r)
        first = {name: [row["modes_hz"][0] for row in b["scale"]] for name, b in r["bodies"].items()}
        nxt = {name: [row["modes_hz"][1] for row in b["scale"]] for name, b in r["bodies"].items()}
        print(f"voxel {h:g} mm, cells {cell:g} mm: sheet as air {r['sheet_as_air_cm3']:.3f} cm3 (displacement alone {r['displacement_cents']:+.1f} cents)")
        print("note  control Hz  sheet - control  sheet - removed   next mode: control / sheet / removed")
        for j, n in enumerate(notes):
            print(f"{n:4s} {first['pockets'][j]:9.1f} {ok.cents(first['sheet'][j], first['pockets'][j]):+12.1f} c "
                  f"{ok.cents(first['sheet'][j], first['sheet_removed'][j]):+12.1f} c   {nxt['pockets'][j]:8.0f} {nxt['sheet'][j]:6.0f} {nxt['sheet_removed'][j]:6.0f}")
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(result, indent=1) + "\n", encoding="utf-8")
    print(f"wrote {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
