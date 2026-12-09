"""Matched 75 cm³ passive acoustic coupons for the vent-at-the-pocket-entrance hypothesis.

Run the synthetic pressure model with the project Python. Add --meshes in Blender to cut
the printable trays and lids and check the assembled capped air. The lid is sealed to the
tray with tape for a bench test. The small excitation port substitutes for a window.
"""
from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from ocarina_addon import kernel_bridge

DEFAULT_OUT = ROOT / "addon_out" / "chamber-experiments-2026-12-06" / "bypass-coupons"
V0 = 75_000.0
LID = 2.4
WALL = 3.0
MAIN_W = 50.0
MAIN_DEPTH = 25.0
CHANNEL_LENGTH = 4.0
JUNCTION = (12.0, 14.0, 10.0)
POCKET_PLAN = (9.0, 14.0)
LARGE_POCKET_MM3 = 1_500.0
FEED = (8.0, 7.0)
COUPONS = {
    "control": (None, 0.0),
    "wide": ((11.0, 9.0), LARGE_POCKET_MM3),
    "restricted": ((4.5, 4.0), LARGE_POCKET_MM3),
    "small-wide": ((11.0, 9.0), 1_000.0),
}
EXCITER = (-48.0, 0.0, 6.8)
SCALE_VENTS = tuple((x, y, 10.5) for x, y in
                    ((-46.0, -14.0), (-46.0, 14.0), (-28.0, 0.0), (-10.0, -14.0), (-10.0, 14.0)))
BYPASS_VENT = (CHANNEL_LENGTH + JUNCTION[0] / 2.0, 0.0, 11.5)
PORTS = (EXCITER, *SCALE_VENTS, BYPASS_VENT)
F6_HZ = 1396.913


def aperture_area(port):
    return math.pi * (port[2] / 2.0) ** 2


def geometry(neck, pocket_volume):
    feed_volume = math.prod(FEED) * CHANNEL_LENGTH
    neck_volume = math.prod(neck) * CHANNEL_LENGTH if neck is not None else 0.0
    pocket_length = POCKET_PLAN[0] * pocket_volume / LARGE_POCKET_MM3
    pocket_depth = (pocket_volume - 0.5 * neck_volume) / (pocket_length * POCKET_PLAN[1]) if pocket_length else 0.0
    main_volume = V0 - sum(map(aperture_area, PORTS)) * LID - math.prod(JUNCTION) - pocket_volume - feed_volume - 0.5 * neck_volume
    return main_volume / (MAIN_W * MAIN_DEPTH), pocket_length, pocket_depth


def pressure_modes(neck, pocket_volume, scale_open, bypass_open):
    """Synthetic three-volume lossless model of the main chamber, vent junction and pocket."""
    acoustics = kernel_bridge.kernel().ocarina_kernel
    main_length, _, _ = geometry(neck, pocket_volume)
    feed_v = math.prod(FEED) * CHANNEL_LENGTH
    neck_v = math.prod(neck) * CHANNEL_LENGTH if neck is not None else 0.0
    main = main_length * MAIN_W * MAIN_DEPTH + 0.5 * feed_v
    junction = math.prod(JUNCTION) + 0.5 * (feed_v + neck_v)
    if not scale_open:
        main += LID * sum(map(aperture_area, SCALE_VENTS))
    if not bypass_open:
        junction += LID * aperture_area(BYPASS_VENT)
    volumes = np.array((main, junction, pocket_volume))

    # shortcut: circular end correction for rectangular passages, replace with geometry-resolved flow for sizing.
    gm = acoustics.conductance(math.prod(FEED), CHANNEL_LENGTH)
    gp = acoustics.conductance(math.prod(neck), CHANNEL_LENGTH) if neck is not None else 0.0
    gw = acoustics.conductance(aperture_area(EXCITER), LID)
    if scale_open:
        gw += sum(acoustics.conductance(aperture_area(p), LID) for p in SCALE_VENTS)
    gv = acoustics.conductance(aperture_area(BYPASS_VENT), LID) if bypass_open else 0.0
    k = np.array([[gm + gw, -gm, 0.0], [-gm, gm + gp + gv, -gp], [0.0, -gp, gp]])
    if neck is None:
        volumes, k = volumes[:2], k[:2, :2]
    mass_root = np.sqrt(volumes)
    values, vectors = np.linalg.eigh(k / mass_root[:, None] / mass_root)
    freqs = acoustics.c_air() * 1000.0 * np.sqrt(np.maximum(values, 0)) / (2 * math.pi)
    p = vectors[:, 0] / mass_root
    capped = k - np.diag((gw, gv, 0.0)[:len(volumes)])
    fully_capped_v = volumes.copy()
    fully_capped_v[0] += LID * (aperture_area(EXCITER) + (sum(map(aperture_area, SCALE_VENTS)) if scale_open else 0))
    fully_capped_v[1] += LID * aperture_area(BYPASS_VENT) if bypass_open else 0
    cap_root = np.sqrt(fully_capped_v)
    capped_values = np.linalg.eigvalsh(capped / cap_root[:, None] / cap_root)
    c_mm_s = acoustics.c_air() * 1000.0
    return dict(fundamental_hz=float(freqs[0]), next_mode_hz=float(freqs[1]),
                capped_first_mode_hz=float(c_mm_s * np.sqrt(capped_values[1]) / (2 * math.pi)),
                pocket_pressure_over_main=float(abs(p[2] / p[0])) if neck is not None else None,
                junction_pressure_over_main=float(abs(p[1] / p[0])),
                feed_conductance_mm=gm, pocket_conductance_mm=gp, vent_conductance_mm=gv,
                pressure_below_half_main_volume_pct=float(100 * volumes[abs(p) < 0.5 * abs(p[0])].sum() / volumes.sum()))


def build_meshes(out, name, neck, pocket_volume):
    from ocarina_addon import export, meshutil as mesh

    main_length, pocket_length, pocket_depth = geometry(neck, pocket_volume)
    feed_end = CHANNEL_LENGTH
    junction_end = feed_end + JUNCTION[0]
    pocket_start = junction_end + CHANNEL_LENGTH
    pocket_end = pocket_start + pocket_length
    pad = 0.05

    def volume_box(x0, x1, width, depth):
        return mesh.box_local(x0, x1, -width / 2, width / 2, MAIN_DEPTH - depth, MAIN_DEPTH + pad)

    air = volume_box(-main_length, 0.0, MAIN_W, MAIN_DEPTH)
    chambers = [volume_box(-pad, feed_end + pad, *FEED),
                volume_box(feed_end, junction_end, *JUNCTION[1:])]
    if neck is not None:
        chambers.extend((volume_box(junction_end - pad, pocket_start + pad, *neck),
                         volume_box(pocket_start, pocket_end, POCKET_PLAN[1], pocket_depth)))
    for chamber in chambers:
        air = mesh.boolean(air, chamber, "UNION")[:2]
    stock_length = geometry(*COUPONS["control"])[0]
    footprint = (-stock_length - WALL, pocket_start + POCKET_PLAN[0] + WALL, -MAIN_W / 2 - WALL, MAIN_W / 2 + WALL)
    tray_stock = mesh.box_local(*footprint, -WALL, MAIN_DEPTH)
    tray = mesh.boolean(tray_stock, air, "DIFFERENCE")[:2]
    capped = mesh.boolean(tray_stock, air, "INTERSECT")[:2]
    lid = mesh.box_local(*footprint, MAIN_DEPTH, MAIN_DEPTH + LID)
    for x, y, diameter in PORTS:
        port = mesh.cylinder((x, y, MAIN_DEPTH), (0, 0, 1), diameter / 2, -pad, LID + pad)
        lid = mesh.boolean(lid, port, "DIFFERENCE")[:2]
        capped_port = mesh.cylinder((x, y, MAIN_DEPTH), (0, 0, 1), diameter / 2, -pad, LID)
        capped = mesh.boolean(capped, capped_port, "UNION")[:2]
    measured_air = (mesh.volume(*tray_stock) - mesh.volume(*tray)
                    + math.prod((footprint[1] - footprint[0], footprint[3] - footprint[2], LID))
                    - mesh.volume(*lid))
    if max(abs(measured_air - V0), abs(mesh.volume(*capped) - measured_air)) > 0.2:
        raise ValueError(f"{name} capped air is {measured_air:.2f} mm³, expected {V0:.2f} mm³")
    paths = []
    for part, (vertices, faces) in (("tray", tray), ("lid", lid), ("air-capped", capped)):
        stock_floor = -WALL if part == "tray" else MAIN_DEPTH
        vertices = vertices - (0.0, 0.0, stock_floor)
        path = out / f"P4-bypass-75-{name}-{part}.stl"
        export.write_stl(path, vertices, faces)
        checked = export.read_stl(path)
        stats = mesh.manifold_report(*checked)
        if not stats["manifold"] or stats["shells"] != 1 or mesh.self_intersections(*checked):
            raise ValueError(f"{path.name} did not round-trip as one closed solid")
        paths.append(path.name)
    return dict(capped_air_cm3=measured_air / 1000, print_parts=paths[:2], capped_air_mesh=paths[2])


def exported_air_modes(out, name, grid_mm):
    """Cross-check the two high-vent states on the exported geometry with ECAN3's cell model."""
    sys.path.insert(0, str(ROOT / "Analizes_ocarinas" / "ECAN3_experimental" / "tools"))
    import cellnet
    from ocarina_addon.cavity_mode_solver import read_triangles, voxelize

    path = out / f"P4-bypass-75-{name}-air-capped.stl"
    mask, _, _ = voxelize(path, grid_mm)
    _, origin, _, _ = read_triangles(path)
    origin = origin + grid_mm / 2
    # Air meshes are exported with the lid's underside at z=0. Represent the bores analytically.
    z = origin[2] + grid_mm * np.arange(mask.shape[2])
    mask[:, :, z >= 0.0] = False
    ceiling = int(np.flatnonzero(z < 0.0)[-1])
    roof_xy = np.argwhere(mask[:, :, ceiling])
    points = origin[:2] + grid_mm * roof_xy
    network = cellnet.build_cells(mask, origin, grid_mm, cell_mm=2.0)
    acoustics = kernel_bridge.kernel().ocarina_kernel
    conductance = {}
    for i, port in enumerate(PORTS):
        x, y, diameter = port
        on_port = np.linalg.norm(points - (x, y), axis=1) <= diameter / 2.0
        voxels = np.column_stack((roof_xy[on_port], np.full(on_port.sum(), ceiling, dtype=int)))
        cellnet.attach_opening(network, i, voxels, radius_mm=max(3.0, diameter / 2.0))
        conductance[i] = cellnet.deembed(network, i, acoustics.conductance(aperture_area(port), LID))
    main = network.X[:, 0] < -2.0
    pocket = network.X[:, 0] > 2 * CHANNEL_LENGTH + JUNCTION[0] + grid_mm
    result = {}
    for state, bypass_open in (("scale_vents_open", False), ("all_vents_open", True)):
        vent = len(PORTS) - 1
        active = conductance if bypass_open else {i: g for i, g in conductance.items() if i != vent}
        closed = {} if bypass_open else {vent: LID * aperture_area(BYPASS_VENT)}
        frequencies, modes = cellnet.solve(network, active, acoustics.c_air() * 1000, n_modes=2, dV_closed=closed)
        p = modes[:, 0]
        main_pressure = np.average(p[main], weights=network.V[main])
        pocket_ratio = abs(np.average(p[pocket], weights=network.V[pocket]) / main_pressure) if pocket.any() else None
        result[state] = dict(fundamental_hz=float(frequencies[0]), next_mode_hz=float(frequencies[1]),
                             pocket_pressure_over_main=pocket_ratio)
    return result


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT)
    parser.add_argument("--meshes", action="store_true", help="export tray and lid inside Blender")
    parser.add_argument("--network-grid", type=float, nargs="+", help="check exported meshes with the ECAN3 cell model at these voxel sizes in mm")
    args = parser.parse_args(argv)
    if args.network_grid and any(not math.isfinite(grid) or grid <= 0 for grid in args.network_grid):
        parser.error("network voxel sizes must be positive and finite")
    args.out.mkdir(parents=True, exist_ok=True)
    cases = {}
    for name, (neck, pocket_volume) in COUPONS.items():
        main_length, pocket_length, pocket_depth = geometry(neck, pocket_volume)
        modes = {state: pressure_modes(neck, pocket_volume, scale, vent)
                 for state, scale, vent in (("low", False, False), ("scale_vents_open", True, False),
                                             ("all_vents_open", True, True))}
        cases[name] = dict(neck_mm=neck, pocket_target_cm3=pocket_volume / 1000, main_length_mm=main_length,
                           pocket_length_mm=pocket_length, pocket_depth_mm=pocket_depth, states=modes)
        if args.meshes:
            cases[name]["mesh"] = build_meshes(args.out, name, neck, pocket_volume)
        if args.network_grid:
            cases[name]["air_mesh_network"] = {grid: exported_air_modes(args.out, name, grid) for grid in args.network_grid}
    payload = dict(synthetic=True, f6_hz=F6_HZ, capped_target_cm3=V0 / 1000,
                   feed_mm=FEED, channel_length_mm=CHANNEL_LENGTH, lid_mm=LID, ports_x_y_d_mm=PORTS, coupons=cases)
    filename = "bypass-coupons.json" if args.meshes else "bypass-synthetic.json"
    if args.network_grid:
        filename = "bypass-synthetic-network.json"
    (args.out / filename).write_text(json.dumps(payload, indent=2, allow_nan=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main(sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else None)
