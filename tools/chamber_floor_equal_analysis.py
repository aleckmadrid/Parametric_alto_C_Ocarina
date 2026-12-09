"""One analysis for the ECAN3 Ocarina of Time and our floor bodies (docs/14, 2026-12-07; synthetic).
Cell network, cells 3 and 2 mm, attach 7 mm; window fitted so the body WITH its floor plays A4; holes at one k_hole;
per note: body against pitch, body against the same body with the free walls / floor turned into air.

    .venv/bin/python tools/chamber_floor_equal_analysis.py oot
    .venv/bin/python tools/chamber_floor_equal_analysis.py oot-floor-v638,oot-floor 0.938     # the OoT's fitted k_hole
    .venv/bin/python tools/chamber_floor_equal_analysis.py oot-floor-thin-v638,oot-floor-v638 0.938 OUT.json   # elsewhere (2026-12-08)
    .venv/bin/python tools/chamber_floor_equal_analysis.py NAME 0.938 OUT.json --walls-as-air    # passage walls removed too

Writes floor-equal-*.json into addon_out/chamber-experiments-2026-12-06/. The study's stage 2 runs in a scratch copy:
its own output folder is not touched."""
import json, shutil, sys, tomllib
from pathlib import Path
import numpy as np
from scipy.optimize import brentq
REPO = Path(__file__).resolve().parents[1]
STUDY = REPO / "Analizes_ocarinas/ECAN3_experimental"
sys.path[:0] = [str(REPO), str(REPO / "tools"), str(STUDY / "tools")]
HERE = REPO / "addon_out" / "chamber-experiments-2026-12-06"
out = {}
if "oot" in sys.argv[1:]:
    import analyze_model as am
    am.fig_faces = am.fig_labels = am.fig_modes = lambda *a, **k: None    # no matplotlib here; the figures are not needed
    for cell in (4.0, 3.0, 2.0):
        d = HERE / f"floor-equal-ecan-oot-cell{cell:g}"; d.mkdir(parents=True, exist_ok=True)
        for f in ("stage1.json", "stage1.npz"):
            shutil.copy(STUDY / "output/oot" / f, d / f)
        cfg = dict(am.load_cfg("oot"), cell_mm=cell)
        am.stage2("oot", cfg, d, d)
        r = json.loads((d / "results.json").read_text())
        out[f"ecan-oot cell {cell:g}"] = dict(k=r["k_fit"]["network"], window_g=r["window"]["G_fit_network_kernel_equiv"], closed_modes=r["network"]["closed_modes_hz"],
                                              vs_pitch=[x["network_kfit_cents"] for x in r["scale"]], vs_removed=[x["walls_effect_network_cents"] for x in r["scale"]])
    (HERE / "floor-equal-ecan-oot.json").write_text(json.dumps(out, indent=1))
else:
    import chamber_sheet_network as csn
    cn, ok = csn.cn, csn.ok
    params = tomllib.loads(csn.kernel_bridge.params_path().read_text(encoding="utf-8"))
    order = [r["name"] for r in params["fingering"]["holes"]]
    targets = [ok.midi_f(m, params["design"]["a4_hz"]) for m in params["design"]["notes_midi"]]
    c = ok.c_air(params["design"]["design_air_temp_c"]) * 1000.0
    walls = "--walls-as-air" in sys.argv          # the passages' walls removed with the floor, as the real reference (2026-12-08)
    if walls:
        sys.argv.remove("--walls-as-air")
    for name in sys.argv[1].split(","):
        for k in (0.8, float(sys.argv[2])):
            csn.K_HOLE = k
            for h, cell in ((0.8, 3.0), (0.4, 2.0)):
                body = csn.load_body(REPO / "addon_out", name, h)
                fill = csn.sheet_as_air(body, h, passage_walls=walls)
                net, net0 = csn.network(body, body["cav"], h, cell), csn.network(body, body["cav"] | fill, h, cell)
                closed = {n: x["A"] * x["t"] for n, x in body["holes"].items()}
                g = brentq(lambda g: cn.solve(net, {"window": cn.deembed(net, "window", g)}, c, n_modes=1, dV_closed=closed)[0][0] - targets[0], 0.2, 60.0, xtol=1e-6)
                a, b = csn.scale(body, net, g, order, c), csn.scale(body, net0, g, order, c)
                out[f"{name} k {k:g} cell {cell:g}"] = dict(k=k, window_g=g, closed_modes=a[0]["modes_hz"],
                    vs_pitch=[ok.cents(x["modes_hz"][0], t) for x, t in zip(a, targets)],
                    vs_removed=[ok.cents(x["modes_hz"][0], y["modes_hz"][0]) for x, y in zip(a, b)])
                print(name, k, cell, "done", flush=True)
    (Path(sys.argv[3]) if len(sys.argv) > 3 else HERE / "floor-equal-ours.json").write_text(json.dumps(out, indent=1))
