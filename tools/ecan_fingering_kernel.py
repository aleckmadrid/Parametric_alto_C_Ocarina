"""The ECAN3 instruments' holes read by our one-volume kernel in the Taiwanese fingering (2026-12-09, handover 2 F).
Bulb end to centre the left row is index, middle, ring, pinky and opens C6, B5, A5, F6; left thumb D6, right thumb E6
(the order of params/alto_c_12hole.toml). Before 2026-12-09 the left-hand names were back to front; the two orders used
then are kept, renamed by place, as a historical comparison only. Reads the study's stored hole areas and chimneys;
writes nothing. Run: .venv/bin/python tools/ecan_fingering_kernel.py [--self-check]
shortcut: the kernel is one air volume and knows no floor, duct or tube; that gap is what this tool shows."""
import json, math, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "kernel"))
import ocarina_kernel as ok

NOTES = ["A4", "B4", "C5", "D5", "E5", "F5", "G5", "A5", "B5", "C6", "D6", "E6", "F6"]
MIDI = [69, 71, 72, 74, 76, 77, 79, 81, 83, 84, 86, 88, 89]
RIGHT = ["sub_L", "sub_R", "R_pinky", "R_ring", "R_middle", "R_index"]
TAIWANESE = RIGHT + ["L_ring", "L_middle", "L_index", "L_thumb", "R_thumb", "L_pinky"]
# Historical only, in today's names (the holes they opened, by place): wrong on the left hand.
HISTORICAL = {"study, 2026-11": RIGHT + ["L_index", "L_middle", "L_ring", "L_pinky", "L_thumb", "R_thumb"],
              "standard, 2026-12-08": RIGHT + ["L_middle", "L_ring", "L_pinky", "L_thumb", "R_thumb", "L_index"]}
K2 = (2 * math.pi / ok.c_air()) ** 2          # G = K2 f^2 V, lengths in m


def load(model):
    r = json.load(open(ROOT / f"Analizes_ocarinas/ECAN3_experimental/output/{model}/results.json"))
    hs = r["holes"]
    hs = hs if isinstance(hs, dict) else {h["name"]: h for h in hs}
    return r["volumes"]["V0_air_capped_at_outer_rims_mm3"] * 1e-9, {n: (h["A"] * 1e-6, h["t"] * 1e-3) for n, h in hs.items()}


def scale(V0, holes, order, k, extra=None):
    """Cents off target per note: the window is set so that A4 is exact; each opened hole adds its conductance and
    takes its chimney's air out of the volume (as the kernel's sizing does). extra: hole -> added passage, m."""
    Gw = K2 * ok.midi_f(69) ** 2 * V0
    G, V, out = Gw, V0, [0.0]
    for n, m in zip(order, MIDI[1:]):
        A, t = holes[n]
        G += ok.conductance(A, t + (extra or {}).get(n, 0.0), k)
        V -= A * t
        out.append(ok.cents(math.sqrt(G / (K2 * V)), ok.midi_f(m)))
    return out


def best_k(V0, holes, order):
    ks = [0.5 + 0.005 * i for i in range(161)]
    return min(ks, key=lambda k: sum(c * c for c in scale(V0, holes, order, k)))


def needed(V0, holes, order, k):
    """Per hole: the conductance its step needs with every earlier hole as built, the area that gives it at the hole's
    own chimney, and the chimney at which the hole as built would give it (all SI)."""
    Gw = K2 * ok.midi_f(69) ** 2 * V0
    G, V, out = Gw, V0, {}
    for n, m in zip(order, MIDI[1:]):
        A, t = holes[n]
        V -= A * t
        Gn = K2 * ok.midi_f(m) ** 2 * V - G
        d = ok.hole_diameter(Gn, t, k) if Gn > 0 else float("nan")
        out[n] = dict(G_need=Gn, G_has=ok.conductance(A, t, k), A_need=math.pi * d * d / 4, t_fit=A / Gn - k * ok.d_eq(A) if Gn > 0 else float("nan"))
        G += out[n]["G_has"]
    return out


def sized(V0, holes, order, k, extra=None):
    """Hole -> the area our kernel cuts on this volume for the order, each hole at its own chimney (plus extra, m)."""
    hs = [ok.Hole(n, holes[n][1] + (extra or {}).get(n, 0.0)) for n in order]
    ok.solve_linear_fingering([ok.midi_f(m) for m in MIDI], K2 * ok.midi_f(69) ** 2 * V0, hs, k=k)
    return {h.name: h.area for h in hs}


def network(model="oot", cell=2.0):
    """The cell network's floor step (floor present minus free walls as air) per note, Taiwanese order. Slow (minutes)."""
    import numpy as np
    sys.path.insert(0, str(ROOT / "tools"))
    import ecan_tube_study as ets
    m = ets.load(model)
    ref = ets.reference_case(m, cell, None)
    holes = m["holes"]
    net_p, net_r = ets.build(m, ref["cav_net"], holes, ref["att"], cell), ets.build(m, ref["cav_nw"], holes, ref["att_nw"], cell)
    print(f"\n## {model}, network at {cell:g} mm cells: floor present minus free walls as air, cents")
    for label, order in (("taiwanese", TAIWANESE),):
        m2 = dict(m, cfg=dict(m["cfg"], order=order))
        for k in (0.938, 0.8):
            bp = ets.play(m2, net_p, holes, k)
            br = ets.play(m2, net_r, holes, k, Gw=bp["Gw"])
            step = ets.cents(np.array(bp["f"]), np.array(br["f"]))
            off = ets.cents(np.array(bp["f"]), np.array(bp["targets"]))
            print(f"{label} k {k}: rms off target {float(np.sqrt(np.mean(off[1:] ** 2))):.1f}")
            print("  " + " | ".join(f"{n} {o}: step {s:+.0f}, off {t:+.0f}" for n, o, s, t in zip(NOTES, ["-"] + order, step, off)))


def rms(c):
    return math.sqrt(sum(x * x for x in c[1:]) / (len(c) - 1))


def self_check():
    V0, holes = 60e-6, {n: (20e-6, 3e-3) for n in TAIWANESE}
    des_holes = [ok.Hole(n, 3e-3) for n in TAIWANESE] if hasattr(ok, "Hole") else None
    nd = needed(V0, holes, TAIWANESE, 0.8)
    fixed = {n: (nd[n]["A_need"], 3e-3) for n in TAIWANESE}       # one pass is not a full solve; iterate to a fixed point
    for _ in range(60):
        nd = needed(V0, fixed, TAIWANESE, 0.8)
        fixed = {n: (nd[n]["A_need"], 3e-3) for n in TAIWANESE}
    assert max(abs(c) for c in scale(V0, fixed, TAIWANESE, 0.8)) < 1e-6, "holes sized by needed() must play in tune"
    print("self-check passed")


if __name__ == "__main__":
    if "--self-check" in sys.argv:
        self_check(); sys.exit()
    if "--network" in sys.argv:
        network(); sys.exit()
    for model in ("oot", "eclipse"):
        V0, holes = load(model)
        print(f"\n## {model}: V0 {V0 * 1e6:.1f} cm3, Taiwanese order")
        kf = best_k(V0, holes, TAIWANESE)
        c8, cf = scale(V0, holes, TAIWANESE, 0.8), scale(V0, holes, TAIWANESE, kf)
        print("note | opens | k 0.8 | best k")
        for i, nme in enumerate(NOTES):
            print(" | ".join([nme, TAIWANESE[i - 1] if i else "-", f"{c8[i]:+.0f}", f"{cf[i]:+.0f}"]))
        print(f"taiwanese: rms {rms(c8):.1f} cents at k 0.8; {rms(cf):.1f} at best k {kf:.3f}")
        for label, order in HISTORICAL.items():
            kh = best_k(V0, holes, order)
            print(f"historical ({label}, wrong left hand): rms {rms(scale(V0, holes, order, 0.8)):.1f} at k 0.8; "
                  f"{rms(scale(V0, holes, order, kh)):.1f} at best k {kh:.3f}")
        duct = {"oot": dict(R_thumb=9.6e-3 / 2.15)}.get(model)     # the duct's free length over its area ratio (1a.md)
        cols = [("k 0.8", 0.8, None), ("best k", kf, None)]
        if duct:
            cols.insert(1, ("k 0.8, duct as passage", 0.8, duct))
        tabs = [sized(V0, holes, TAIWANESE, k, e) for _, k, e in cols]
        print("hole | real mm2 | " + " | ".join(c[0] for c in cols))
        for n in TAIWANESE:
            print(f"{n} | {holes[n][0] * 1e6:.0f} (t {holes[n][1] * 1e3:.1f}) | " + " | ".join(f"{t[n] * 1e6:.0f}" for t in tabs))
        for k in (0.8, kf):
            nd = needed(V0, holes, TAIWANESE, k)
            for n in ("L_thumb", "R_thumb", "L_pinky"):
                A, t = holes[n]; x = nd[n]
                print(f"k {k:.3f} {n}: has {A * 1e6:.0f} mm2 at t {t * 1e3:.1f} mm, G {x['G_has'] * 1e3:.2f} mm; needs G {x['G_need'] * 1e3:.2f} mm"
                      f" = {x['A_need'] * 1e6:.0f} mm2 at its chimney; as built it fits at t {x['t_fit'] * 1e3:.1f} mm")
