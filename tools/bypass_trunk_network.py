"""Volume bypass on the right thumb, network only (doc 15, step 2d; night run of 2026-12-08). Synthetic, pre-calibration.

Cuts three bypass shapes into the saved air of the trial `pockets` (75 cm³, voicing ee4d2058d0a3) and runs the ECAN3
study's cell network on each against the unmodified chamber. No Blender, no body build.

    .venv/bin/python tools/bypass_trunk_network.py [--grid 0.4:2] [--fine 0.3:1.2]

Writes addon_out/night-2026-12-08/bypass-network/bypass-network.{md,json}. Every pitch figure is the uncalibrated cell
network's. The plastic walls are voxels of the chamber turned into wall; the air they take is given back to the main
chamber (see hold_volume), as the real build's loft would.
"""
from __future__ import annotations

import argparse
import json
import math
import re
import sys
import tomllib
from pathlib import Path

import numpy as np
from scipy import ndimage as ndi
from scipy.optimize import brentq

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "tools"), str(ROOT / "Analizes_ocarinas" / "ECAN3_experimental" / "tools")]

import chamber_sheet_network as csn                                     # noqa: E402

cn, ok = csn.cn, csn.ok
OUT = ROOT / "addon_out" / "night-2026-12-08" / "bypass-network"
HOLE = "R_thumb"
F6_HZ = 1396.913
PAD_LIMIT_MM = 12.0
GATE_CENTS = 15.0
WALL_MM = 1.2           # 2026-12-08: three 0.4 mm lines; 3 voxels at 0.4 mm, 4 at 0.3 mm, so a wall always seals
DEPTH_MM = 9.0          # trunk depth: 35 mm x 10.8 mm x 9 mm is doc 15's 3.5 cm³ hand estimate
FACE_BRIDGE_MM = 26.0   # 2026-12-08: the face under the roof bridges the hole's pocket (dimple, 23 mm across) along X,
FACE_SMOOTH_MM = 3.0    # then is smoothed along X so the roof has no step at the pocket's far rim
# the three shapes of the task, then two variants with the roof starting beyond the hole (the hole open from above)
SHAPES = {
    "bypass-trunk35": dict(kind="trunk", length=35.0, roof="mouth"),
    "bypass-trunk20": dict(kind="trunk", length=20.0, roof="mouth"),
    "bypass-pocket2": dict(kind="pocket", volume_cm3=1.9, width=14.0, depth=10.0, neck=(4.0, 3.0)),
    "variant-pocket2-wide-neck": dict(kind="pocket", volume_cm3=1.9, width=14.0, depth=10.0, neck=(5.0, 4.0)),
    "variant-trunk35-open": dict(kind="trunk", length=35.0, roof="beyond"),
    "variant-trunk20-open": dict(kind="trunk", length=20.0, roof="beyond"),
}
MAIN_SHAPES = ("bypass-trunk35", "bypass-trunk20", "bypass-pocket2")


def thumb_record(root: Path) -> dict:
    folder = root / (csn.PREFIX + "pockets")
    build = json.loads((folder / f"{csn.PREFIX}pockets.json").read_text(encoding="utf-8"))
    rec = next(r for r in build["measurements"]["holes"] if r["name"] == HOLE)
    msg = next(c["message"] for c in build["checks"] if c["name"] == "hole_limits[nominal]")
    rec["d_nominal_mm"] = float(re.search(HOLE + r" ([0-9.]+) mm", msg).group(1))
    return rec


def thumb_face(cav: np.ndarray, X: np.ndarray, h: float) -> np.ndarray:
    """z of the inner thumb face (the chamber's lowest air) per (x, y) column, the hole's pocket bridged along X.

    A closing along X only: a round footprint would also lift the face by the body's curvature across Y."""
    has = cav.any(axis=2)
    z = np.where(has, X[0, 0, 0, 2] + h * np.argmax(cav, axis=2), np.nan)
    z = np.where(has, z, np.nanmax(z))
    z = ndi.grey_closing(z, size=(int(round(FACE_BRIDGE_MM / h)), 1))
    return ndi.gaussian_filter1d(z, FACE_SMOOTH_MM / h, axis=0)


def cut(cav: np.ndarray, X: np.ndarray, h: float, centre, d: float, spec: dict) -> dict:
    """Turn chamber voxels into the walls of one bypass shape.

    Plan frame: s along +X from the hole's centre, u along +Y; height along +Z above the closed thumb face. The
    channel's floor is the chamber wall itself (no floor plate). Returns the new cavity, the device's air, the bypass
    air (the part whose pressure should fall when the hole opens), the walls and the geometry for a builder.
    """
    face = thumb_face(cav, X, h)
    s, u = X[..., 0] - centre[0], X[..., 1] - centre[1]
    hgt = X[..., 2] - face[..., None]
    r, t = 0.5 * d, WALL_MM
    if spec["kind"] == "trunk":
        w, depth = d, DEPTH_MM
        s_mouth = -r                                   # the hole at the open end: its near edge on the mouth plane
        s_roof = -r if spec["roof"] == "mouth" else r  # "beyond": roof and side walls start at the hole's far edge
        s_end = s_mouth + spec["length"]               # inner face of the closed end
        air = cav & (abs(u) < w / 2) & (s >= s_roof) & (s < s_end) & (hgt < depth)
        box = cav & (abs(u) < w / 2 + t) & (s >= s_roof) & (s < s_end + t) & (hgt < depth + t)
        wall = box & ~air
        bypass = air & (s > r)
        geo = dict(kind="trunk", mouth_s_mm=s_mouth, roof_from_s_mm=s_roof, closed_end_inner_s_mm=s_end, length_mm=spec["length"],
                   inner_width_mm=w, depth_mm=depth, hole_centre_s_mm=0.0, hole_from_mouth_mm=-s_mouth,
                   roof_covers_hole=spec["roof"] == "mouth")
    else:
        w, depth = spec["width"], spec["depth"]
        wn, hn = spec["neck"]
        s0 = r                                          # the pocket's near wall stands on the hole's far edge
        floor = X[0, 0, 0, 2] + h * np.argmax(cav, axis=2)          # the real floor: the neck slot sits on it
        slot = (abs(u) < wn / 2) & (X[..., 2] - floor[..., None] < hn) & (s >= s0) & (s < s0 + t)
        best = None
        for length in np.arange(4.0, 40.0, h):          # the pocket length that holds the target air
            a = cav & (abs(u) < w / 2) & (s >= s0 + t) & (s < s0 + t + length) & (hgt < depth)
            if best is None or abs(a.sum() * h ** 3 / 1000 - spec["volume_cm3"]) < abs(best[1].sum() * h ** 3 / 1000 - spec["volume_cm3"]):
                best = (length, a)
        length, pocket = best
        box = cav & (abs(u) < w / 2 + t) & (s >= s0) & (s < s0 + 2 * t + length) & (hgt < depth + t)
        air = pocket | (box & slot)
        wall = box & ~air
        bypass = pocket
        slot_mm2 = float((cav & slot).sum() * h ** 3 / t)
        g_neck = ok.conductance(slot_mm2, t, csn.K_HOLE)
        geo = dict(kind="pocket", near_wall_s_mm=s0, pocket_inner_s_mm=[s0 + t, s0 + t + float(length)], length_mm=float(length),
                   inner_width_mm=w, depth_mm=depth, neck_slot_mm=dict(across=wn, height_above_floor=hn, through_wall=t),
                   neck_area_voxels_mm2=slot_mm2, neck_conductance_formula_mm=g_neck)
    assert not (air & wall).any() and not (wall & ~cav).any() and not (air & ~cav).any()       # bookkeeping
    new = cav & ~wall
    assert new.sum() + wall.sum() == cav.sum()
    i = np.argmin(abs(X[:, 0, 0, 0] - centre[0]))
    j = np.argmin(abs(X[0, :, 0, 1] - centre[1]))
    prof = [[float(x - centre[0]), float(face[k, j])] for k, x in enumerate(X[:, 0, 0, 0])
            if -r - 1 <= x - centre[0] <= (geo.get("closed_end_inner_s_mm") or geo.get("pocket_inner_s_mm", [0, 0])[1]) + t + 1][::max(1, int(2.5 / h))]
    geo.update(wall_mm=t, plastic_cm3=float(wall.sum() * h ** 3 / 1000), device_air_cm3=float(air.sum() * h ** 3 / 1000),
               bypass_air_cm3=float(bypass.sum() * h ** 3 / 1000), face_z_at_hole_mm=float(face[i, j]),
               thumb_face_profile_s_z_mm=prof)
    return dict(cav=new, air=air, bypass=bypass, wall=wall, geo=geo)


def cell_share(net, mask: np.ndarray) -> np.ndarray:
    """Share of each cell's voxels that lie in `mask` (a full-grid boolean)."""
    lab = net.labels
    sub = mask[tuple(slice(o, o + n) for o, n in zip(net.offset, lab.shape))]
    hit = np.bincount(lab[sub & (lab > 0)].ravel(), minlength=net.n + 1)[1:]
    return hit / np.maximum(np.bincount(lab.ravel(), minlength=net.n + 1)[1:], 1)


def hold_volume(net, main: np.ndarray, target_mm3: float) -> float:
    """Give the walls' air back to the main chamber's cells so the cells hold the control's air.

    shortcut: scales the main cells' volume (not their shape or face conductances), the first-order effect of the
    build's loft rescale; upgrade by building the trunk into the body (a real build at 75 cm³)."""
    factor = 1.0 + (target_mm3 - net.V.sum()) / net.V[main].sum()
    net.V[main] *= factor
    return factor


def solve_row(body, net, window_g, order, j, c, g=None, n_modes=3):
    """One fingering (the first j holes open). g: hole name -> kernel conductance, overriding the build's."""
    g = g or {}
    openings = {"window": cn.deembed(net, "window", window_g)}
    for n in order[:j]:
        openings[n] = cn.deembed(net, n, g.get(n, body["holes"][n]["G"]))
    closed = {n: body["holes"][n]["A"] * body["holes"][n]["t"] for n in order[j:]}
    return cn.solve(net, openings, c, n_modes=n_modes, dV_closed=closed)


def ratio(net, mode, a, b) -> float:
    """Volume-weighted mean pressure of cells a over cells b."""
    return float(np.average(mode[a], weights=net.V[a]) / np.average(mode[b], weights=net.V[b]))


def analyse(body, net, window_g, order, c, bypass_cells=None, main_cells=None) -> dict:
    rows = [solve_row(body, net, window_g, order, j, c) for j in range(len(order) + 1)]
    out = dict(cells=int(net.n), air_cells_cm3=float(net.V.sum() / 1000), first_hz=[float(f[0]) for f, _ in rows],
               next_closed_hz=float(rows[0][0][1]), third_closed_hz=float(rows[0][0][2]))
    if bypass_cells is not None:
        k = order.index(HOLE)
        out["bypass_over_main"] = {"R_thumb open (E6)": ratio(net, rows[k + 1][1][:, 0], bypass_cells, main_cells),
                                   "R_thumb closed (D6)": ratio(net, rows[k][1][:, 0], bypass_cells, main_cells),
                                   "all closed (A4)": ratio(net, rows[0][1][:, 0], bypass_cells, main_cells)}
    return out


def diameter_for(body, net, window_g, order, c, f_target, t) -> float | None:
    """The R_thumb print diameter (k_hole 0.8) at which E6 is back on f_target, by the network."""
    j = order.index(HOLE) + 1

    def miss(d):
        return solve_row(body, net, window_g, order, j, c, {HOLE: ok.conductance(math.pi * d * d / 4, t, csn.K_HOLE)}, 1)[0][0] - f_target
    try:
        return brentq(miss, 4.0, 18.0, xtol=1e-3)
    except ValueError:
        return None


def tune(body, net, order, c, f_control) -> tuple[float, dict]:
    """A tuned twin: the window, then every hole in opening order, refitted so each note plays the control's pitch."""
    closed = {n: x["A"] * x["t"] for n, x in body["holes"].items()}
    gw = brentq(lambda x: cn.solve(net, {"window": cn.deembed(net, "window", x)}, c, n_modes=1, dV_closed=closed)[0][0] - f_control[0],
                0.2, 60.0, xtol=1e-6)
    g = {}
    for j, n in enumerate(order, 1):
        g0 = body["holes"][n]["G"]
        x = brentq(lambda x: solve_row(body, net, gw, order, j, c, dict(g, **{n: x * g0}), 1)[0][0] - f_control[j], 0.2, 5.0, xtol=1e-5)
        g[n] = x * g0
    return gw, g


def run_grid(root: Path, h: float, cell: float, names, order, targets, c, thumb) -> dict:
    control = csn.load_body(root, "pockets", h)
    net0 = csn.network(control, control["cav"], h, cell)
    closed0 = {n: x["A"] * x["t"] for n, x in control["holes"].items()}
    window_g = brentq(lambda g: cn.solve(net0, {"window": cn.deembed(net0, "window", g)}, c, n_modes=1, dV_closed=closed0)[0][0]
                      - targets[0], 0.2, 60.0, xtol=1e-6)
    base = analyse(control, net0, window_g, order, c)
    k = order.index(HOLE)
    t, d0 = thumb["chimney_kernel_mm"], thumb["d_kernel_mm"]
    g0 = ok.conductance(math.pi * d0 * d0 / 4, t, csn.K_HOLE)
    g_nom0 = ok.conductance(math.pi * thumb["d_nominal_mm"] ** 2 / 4, t, 1.0)
    # the lumped model's open conductance at E6: window from A4 on the control's air, plus every open hole
    v_closed = control["closed_cm3"] * 1000.0
    g_tot_e6 = (2 * math.pi * targets[0] / c) ** 2 * v_closed + sum(control["holes"][n]["G"] for n in order[:k + 1])

    def nominal(g):           # the same conductance ratio carried to the nominal (k_hole 1.0) size of the build's report
        return ok.hole_diameter(g / g0 * g_nom0, t, 1.0)

    out = dict(voxel_mm=h, cell_mm=cell, window_conductance_mm=window_g, control=base, shapes={})
    others = [n for n in control["holes"] if n != HOLE]
    for name in names:
        sh = cut(control["cav"], control["X"], h, np.asarray(thumb["centre"]), d0, SHAPES[name])
        # the walls must not touch another hole's bore or the window
        near = ndi.binary_dilation(sh["wall"], iterations=int(math.ceil(2.0 / h)))
        assert not any((near & ndi.binary_dilation(control["holes"][n]["bore"], iterations=2)).any() for n in others), name
        assert not near[tuple(control["window"].T)].any(), name
        net = csn.network(control, sh["cav"], h, cell)
        dev = cell_share(net, sh["air"]) >= 0.5
        byp = cell_share(net, sh["bypass"]) >= 0.5
        main = ~dev
        raw = analyse(control, net, window_g, order, c, byp, main)
        factor = hold_volume(net, main, net0.V.sum())
        held = analyse(control, net, window_g, order, c, byp, main)
        d_new = diameter_for(control, net, window_g, order, c, base["first_hz"][k + 1], t)
        rise = ok.cents(held["first_hz"][k + 1], base["first_hz"][k + 1])
        g_lumped = g0 - g_tot_e6 * (1.0 - 2.0 ** (-2.0 * rise / 1200.0))
        resized = None
        if d_new:
            g_new = ok.conductance(math.pi * d_new ** 2 / 4, t, csn.K_HOLE)
            f6 = solve_row(control, net, window_g, order, k + 2, c, {HOLE: g_new}, 1)[0][0]
            resized = dict(d_print_mm=d_new, d_nominal_mm=nominal(g_new), conductance_ratio=g_new / g0,
                           f6_cents_after_resize=ok.cents(f6, base["first_hz"][k + 2]))
        gw_t, g_t = tune(control, net, order, c, base["first_hz"])
        g_r = g_t[HOLE]
        step = rise - ok.cents(held["first_hz"][k], base["first_hz"][k])
        tuned = dict(window_conductance_mm=gw_t, hole_conductance_ratio={n: g_t[n] / control["holes"][n]["G"] for n in order},
                     d_print_mm=ok.hole_diameter(g_r, t, csn.K_HOLE), d_nominal_mm=nominal(g_r), conductance_ratio=g_r / g0)
        out["shapes"][name] = dict(
            geometry=sh["geo"], cells_device=int(dev.sum()), cells_bypass=int(byp.sum()), main_volume_factor=factor,
            held=held, raw=raw,
            cents_vs_control=[ok.cents(a, b) for a, b in zip(held["first_hz"], base["first_hz"])],
            cents_vs_control_raw=[ok.cents(a, b) for a, b in zip(raw["first_hz"], base["first_hz"])],
            e6_rise_cents=rise, e6_step_change_cents=step, resized_network=resized, tuned_twin=tuned,
            lumped_from_rise=dict(conductance_ratio=g_lumped / g0, d_print_mm=ok.hole_diameter(g_lumped, t, csn.K_HOLE),
                                  d_nominal_mm=nominal(g_lumped)),
            next_closed_x_f6=held["next_closed_hz"] / F6_HZ)
        print(f"  {name}: E6 {rise:+.1f} c (step {step:+.1f}), d {resized and resized['d_nominal_mm']}, tuned {tuned['d_nominal_mm']:.2f}, next {held['next_closed_hz']:.0f} Hz, "
              f"p {held['bypass_over_main']['R_thumb open (E6)']:.2f}/{held['bypass_over_main']['R_thumb closed (D6)']:.2f}", flush=True)
    out["control"]["next_closed_x_f6"] = base["next_closed_hz"] / F6_HZ
    out["control"]["d_print_mm"], out["control"]["d_nominal_mm"] = d0, thumb["d_nominal_mm"]
    return out


def verdict(rise: float) -> str:
    return "worth a print test" if rise >= GATE_CENTS else "a trim"


def report(result: dict) -> str:
    g = result["grids"][0]
    notes = result["notes"]
    sh = g["shapes"]
    # rank by what a builder wants: the smallest right thumb once the body's holes are retuned by the network
    rank = sorted(MAIN_SHAPES, key=lambda n: sh[n]["tuned_twin"]["d_nominal_mm"])
    best_any = min(sh, key=lambda n: sh[n]["tuned_twin"]["d_nominal_mm"])
    c0 = g["control"]

    def dcell(s):
        r = s["resized_network"]
        return f"{r['d_nominal_mm']:.2f} ({r['d_print_mm']:.2f})" if r else "not found"

    def tcell(s):
        return f"{s['tuned_twin']['d_nominal_mm']:.2f} ({s['tuned_twin']['d_print_mm']:.2f})"

    lines = [
        "# Volume bypass on the right thumb, cell network only (night run of 2026-12-08)",
        "",
        "Synthetic, pre-calibration. Every pitch here is the uncalibrated ECAN3 cell network's reading on the saved air of the "
        "trial `pockets` (75 cm³, voicing hash ee4d2058d0a3); nothing was built or printed. Doc 15, step 2d. "
        "Made by `.venv/bin/python tools/bypass_trunk_network.py`.",
        "",
        "## Result first",
        "",
        "- **Gate (E6 must rise 15 cents or more, same hole):** " + "; ".join(
            f"`{n}` {sh[n]['e6_rise_cents']:+.1f} cents, **{verdict(sh[n]['e6_rise_cents'])}**" for n in MAIN_SHAPES)
        + "." + (" No shape raises E6 at all: every one lowers it. By this model a bypass is not worth a body build on this hole."
                 if all(sh[n]["e6_rise_cents"] < 0 for n in MAIN_SHAPES) else ""),
        f"- **Right thumb:** the control needs {c0['d_nominal_mm']:.2f} mm nominal ({c0['d_print_mm']:.2f} mm print; the pad limit is 12 mm, "
        "judged at nominal). Kept at that size, every shape needs a bigger hole to put E6 back. With every hole of the body "
        "retuned by the network (a tuned twin), the best shape, " + f"`{rank[0]}`, needs {tcell(sh[rank[0]])} mm: "
        + ("under" if sh[rank[0]]["tuned_twin"]["d_nominal_mm"] <= PAD_LIMIT_MM else "still over") + " the limit.",
        f"- **Build first, if anything:** `{rank[0]}`, then `{rank[1]}` (ranked by the tuned twin's right thumb).",
        "- **Why it falls short here:** two things cost more than the bypass gains. (1) The device's air resonates (a closed tube, "
        "or a pocket on a neck), so with the hole closed its pressure is above the main chamber's (column 4, closed) and it "
        "acts larger than it is: the notes from E5 to D6 flatten. (2) A roof over the hole makes the trunk's mouth a pinch "
        "in front of the hole (the warning in Hickman's thread): the short trunk's D6 to E6 step narrows by "
        f"{sh['bypass-trunk20']['e6_step_change_cents']:+.1f} cents. "
        "The bypass itself is real but small: the pocket's pressure falls when the hole opens, and the D6 to E6 step widens "
        f"by {sh['bypass-pocket2']['e6_step_change_cents']:+.1f} cents.",
        "",
        f"## The four figures per shape (voxel {g['voxel_mm']:g} mm, cells {g['cell_mm']:g} mm, air held at the control's)",
        "",
        "Diameters are nominal (k_hole 1.0, how the pad limit is judged), print size (k_hole 0.8) in brackets. "
        "Column 2a: only R_thumb resized until E6 is back on the control's pitch, every other hole as built. "
        "Column 2b: the kernel's lumped model (one volume) given the network's rise, by the conductance ratio. "
        "Column 2c: the tuned twin, the window and every hole refitted by the network so that each note plays the control's pitch. "
        "Step: the change of the D6 to E6 interval, the bypass's own effect. "
        "Column 4: the volume-weighted mean pressure in the bypass air over the main chamber's, R_thumb open (E6) and closed (D6).",
        "",
        "| Shape | 1. E6 change | step D6→E6 | 2a. R_thumb, network | 2b. lumped | 2c. tuned twin | 3. next resonance, holes closed | 4. bypass / main, open | 4. closed |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|",
        f"| control `pockets` | 0 | 0 | {c0['d_nominal_mm']:.2f} ({c0['d_print_mm']:.2f}) | same | same | {c0['next_closed_hz']:.0f} Hz = {c0['next_closed_x_f6']:.2f} × F6 | – | – |",
    ]
    for n, s in sh.items():
        p = s["held"]["bypass_over_main"]
        lf = s["lumped_from_rise"]
        lines.append(f"| `{n}` | {s['e6_rise_cents']:+.1f} c | {s['e6_step_change_cents']:+.1f} c | {dcell(s)} | {lf['d_nominal_mm']:.2f} ({lf['d_print_mm']:.2f}) | {tcell(s)} | "
                     f"{s['held']['next_closed_hz']:.0f} Hz = {s['next_closed_x_f6']:.2f} × F6 | {p['R_thumb open (E6)']:.2f} | {p['R_thumb closed (D6)']:.2f} |")
    lines += ["", "The `variant-` rows are not among the three shapes asked for. `variant-pocket2-wide-neck`: the pocket with a 5 × 4 mm "
              "slot, because the network passes less through the 4 × 3 slot than the kernel formula says (its pocket resonates "
              "lower than the study's 1.5 × F6 aim). `variant-trunk*-open`: the trunks with the roof and side walls starting at the "
              "hole's far edge (the hole open from above), to see what the roof over the hole costs.",
              "", "## Every note against the control (cents, air held)", "",
              "| Shape | " + " | ".join(notes) + " |", "|---|" + "---:|" * len(notes)]
    for n, s in sh.items():
        lines.append(f"| `{n}` | " + " | ".join(f"{x:+.1f}" for x in s["cents_vs_control"]) + " |")
    lines += ["", "Without giving the walls' air back (raw, the volume change included):", "",
              "| Shape | plastic cm³ | " + " | ".join(notes) + " |", "|---|---:|" + "---:|" * len(notes)]
    for n, s in sh.items():
        lines.append(f"| `{n}` | {s['geometry']['plastic_cm3']:.2f} | " + " | ".join(f"{x:+.1f}" for x in s["cents_vs_control_raw"]) + " |")
    lines += ["", "After the resize to the network's diameter, F6 (which also has R_thumb open) moves by: "
              + "; ".join(f"`{n}` {s['resized_network']['f6_cents_after_resize']:+.1f} c" for n, s in sh.items() if s["resized_network"]) + ".", ""]
    if len(result["grids"]) > 1:
        lines += ["## Finer grid", ""]
        for gg in result["grids"][1:]:
            for n, s in gg["shapes"].items():
                c1 = g["shapes"][n]
                lines.append(f"- `{n}` at voxel {gg['voxel_mm']:g} mm, cells {gg['cell_mm']:g} mm ({s['held']['cells']} cells): E6 {s['e6_rise_cents']:+.1f} cents "
                             f"(coarse {c1['e6_rise_cents']:+.1f}), step {s['e6_step_change_cents']:+.1f} (coarse {c1['e6_step_change_cents']:+.1f}); "
                             f"tuned twin's R_thumb {tcell(s)} mm (coarse {tcell(c1)}); R_thumb alone {dcell(s)} mm (coarse {dcell(c1)}); next resonance {s['held']['next_closed_hz']:.0f} Hz "
                             f"(control {gg['control']['next_closed_hz']:.0f}); bypass / main open {s['held']['bypass_over_main']['R_thumb open (E6)']:.2f}.")
                a, b = c1["tuned_twin"]["d_nominal_mm"], s["tuned_twin"]["d_nominal_mm"]
                if (a - PAD_LIMIT_MM) * (b - PAD_LIMIT_MM) < 0:
                    lines.append(f"- The tuned twin's right thumb lands on the other side of the 12 mm limit on the finer grid ({a:.2f} against {b:.2f} mm): "
                                 "the grid does not settle whether it fits. The gate verdict does not change.")
                if s["next_closed_x_f6"] < 1.30:
                    lines.append(f"- The next resonance falls to {s['next_closed_x_f6']:.2f} × F6 on the finer grid, under the desk screen's 1.30 (itself a guess).")
        lines.append("")
    lines += ["## Ranking", ""]
    for i, n in enumerate(rank, 1):
        s = sh[n]
        lines.append(f"{i}. `{n}`: tuned twin's R_thumb {tcell(s)} mm; E6 {s['e6_rise_cents']:+.1f} cents as built, step {s['e6_step_change_cents']:+.1f}; "
                     f"next resonance {s['next_closed_x_f6']:.2f} × F6. {verdict(s['e6_rise_cents']).capitalize()}.")
    lines += ["", "## The shapes, in the body's frame", "",
              "The add-on's own frame of the `pockets` build (mm; the frame of its build JSON, not the hand-over blend's): the "
              f"thumb face is at the bottom (−Z), R_thumb's inner centre is at {', '.join(f'{x:.2f}' for x in result['thumb']['centre'])}, "
              "its axis points out along −Z (6° off). Every shape runs along **+X** (toward the tail): the only direction along "
              "the face that holds 35 mm inside the chamber clear of L_thumb (−X, 49 mm away), the window (−X, 27 mm) and the "
              "chamber's sides (±Y). s is measured along +X from the hole's centre, across along Y, height along +Z above the "
              f"thumb face, its pocket around the hole bridged along X (a grey closing {FACE_BRIDGE_MM:g} mm long, smoothed {FACE_SMOOTH_MM:g} mm; "
              "the face's height along the centreline is in the JSON, thumb_face_profile_s_z_mm). "
              "The channel's floor is the chamber wall itself; walls stand on it.", ""]
    for n, s in sh.items():
        geo = s["geometry"]
        if geo["kind"] == "trunk":
            lines.append(f"- `{n}`: mouth (open end) at s = {geo['mouth_s_mm']:.2f}, closed end's inner face at s = {geo['closed_end_inner_s_mm']:.2f} "
                         f"(length {geo['length_mm']:g}); inner width {geo['inner_width_mm']:.2f} (the hole's print diameter), depth {geo['depth_mm']:g}, "
                         f"walls {geo['wall_mm']:g}; roof and side walls from s = {geo['roof_from_s_mm']:.2f} "
                         f"({'the roof covers the hole' if geo['roof_covers_hole'] else 'the hole is left open from above'}); hole centre at s = 0. "
                         f"Air {geo['device_air_cm3']:.2f} cm³, beyond the hole {geo['bypass_air_cm3']:.2f} cm³, plastic {geo['plastic_cm3']:.2f} cm³.")
        else:
            ns = geo["neck_slot_mm"]
            lines.append(f"- `{n}`: a box pocket; near wall on the hole's far edge (s = {geo['near_wall_s_mm']:.2f}), inner s {geo['pocket_inner_s_mm'][0]:.2f} to "
                         f"{geo['pocket_inner_s_mm'][1]:.2f}, inner width {geo['inner_width_mm']:g}, depth {geo['depth_mm']:g}, walls {geo['wall_mm']:g}; "
                         f"neck: a slot {ns['across']:g} wide × {ns['height_above_floor']:g} high on the floor through the near wall "
                         f"({geo['neck_area_voxels_mm2']:.1f} mm² in voxels, conductance {geo['neck_conductance_formula_mm']:.2f} mm by the kernel formula "
                         f"against the hole's {result['thumb_g_mm']:.2f} mm, so {geo['neck_conductance_formula_mm'] / result['thumb_g_mm']:.2f} of it). "
                         f"Air {geo['bypass_air_cm3']:.2f} cm³, plastic {geo['plastic_cm3']:.2f} cm³.")
    lines += ["", "## How it was run, and the air volume", "",
              f"- `tools/chamber_sheet_network.py`'s loader and network: the capped air voxelised, bores as conductances (k_hole {csn.K_HOLE}), "
              f"openings attached over {csn.ATTACH_MM:g} mm, one window conductance for every body (the one that puts the control's A4 on pitch).",
              "- The walls are chamber voxels turned into plastic. Their air is given back to the main chamber's cells (scaled up "
              f"together, factor about {np.mean([s['main_volume_factor'] for s in sh.values()]):.3f}) so each body holds the control's air, as the real build's loft does. "
              "The raw table shows the effect of not doing so.",
              "- Bypass air: a trunk's air beyond the hole's far edge, or the pocket's air; a cell counts if half its voxels are in it.",
              "- Tuned twin: the window refitted for A4, then each hole in opening order scaled until its note plays the control's pitch "
              "(the network's own pitch, not the scale's: the control's own miss is not touched). The other holes' ratios are in the JSON.",
              "", "## Not checked, and at risk", "",
              "- The network is uncalibrated (it misses the tuned ECAN3 instruments by 20 to 35 cents RMS). Only differences against the control are used.",
              "- The bypass pressure depends on how the network spreads an open hole over its cells (7 mm attachment). That is the "
              "model's choice, validated on plain holes, never on a hole inside a channel.",
              "- Walls of 1.2 mm and slots of a few mm are one or two cells wide at 2 mm cells: the network smears them.",
              "- The volume is held by scaling cells, not by a re-lofted body; inertances of the bigger chamber are not changed.",
              "- No print-pose or overhang check: the roof is a hanging surface inside the chamber (doc 15, section 6). No tone, only passive pitch.",
              ""]
    return "\n".join(lines)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--root", type=Path, default=ROOT / "addon_out")
    parser.add_argument("--grid", default="0.4:2", help="voxel:cell in mm for all shapes")
    parser.add_argument("--fine", default="0.3:1.2", help="voxel:cell for the best shape's repeat ('' to skip)")
    parser.add_argument("--out", type=Path, default=OUT)
    args = parser.parse_args(argv)
    params = tomllib.loads(csn.kernel_bridge.params_path().read_text(encoding="utf-8"))
    order = [r["name"] for r in params["fingering"]["holes"]]
    targets = [ok.midi_f(m, params["design"]["a4_hz"]) for m in params["design"]["notes_midi"]]
    c = ok.c_air(params["design"]["design_air_temp_c"]) * 1000.0
    thumb = thumb_record(args.root)
    t, d0 = thumb["chimney_kernel_mm"], thumb["d_kernel_mm"]
    # the hash of 2026-12-08 (a label only: the network reads the saved air). The same voicing reads 688aa1f37671 since 2026-12-09
    result = dict(synthetic=True, uncalibrated_cell_network=True, date="2026-12-08", control="pockets", voicing_hash="ee4d2058d0a3",
                  notes=params["design"]["notes"], targets_hz=targets, opening_order=order, f6_hz=F6_HZ, gate_cents=GATE_CENTS,
                  pad_limit_mm=PAD_LIMIT_MM, k_hole=csn.K_HOLE, attach_mm=csn.ATTACH_MM, wall_mm=WALL_MM,
                  frame="add-on frame of the pockets build JSON (mm); thumb face -Z; shapes along +X; height along +Z above the closed thumb face",
                  thumb=dict(centre=thumb["centre"], axis=thumb["axis"], d_print_mm=d0, d_nominal_mm=thumb["d_nominal_mm"], chimney_mm=t),
                  thumb_g_mm=ok.conductance(math.pi * d0 * d0 / 4, t, csn.K_HOLE), shapes_spec=SHAPES, grids=[])
    h, cell = (float(x) for x in args.grid.split(":"))
    print(f"voxel {h:g} mm, cells {cell:g} mm", flush=True)
    result["grids"].append(run_grid(args.root, h, cell, list(SHAPES), order, targets, c, thumb))
    if args.fine:
        best = min(MAIN_SHAPES, key=lambda n: result["grids"][0]["shapes"][n]["tuned_twin"]["d_nominal_mm"])
        h, cell = (float(x) for x in args.fine.split(":"))
        print(f"voxel {h:g} mm, cells {cell:g} mm: {best}", flush=True)
        result["grids"].append(run_grid(args.root, h, cell, [best], order, targets, c, thumb))
    args.out.mkdir(parents=True, exist_ok=True)
    (args.out / "bypass-network.json").write_text(json.dumps(result, indent=1, default=float) + "\n", encoding="utf-8")
    (args.out / "bypass-network.md").write_text(report(result), encoding="utf-8")
    print(f"wrote {args.out / 'bypass-network.md'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
