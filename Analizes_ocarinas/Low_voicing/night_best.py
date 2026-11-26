"""The table of the best night trials for section 15 of Low_voicing.md (system Python).

    python Analizes_ocarinas/Low_voicing/night_best.py s3-nB19 s3-nB16 ...
"""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
GR = json.loads((HERE / "night_grades.json").read_text(encoding="utf-8"))
MET = json.loads((HERE / "night_grids" / "metrics.json").read_text(encoding="utf-8"))


def settings(r):
    o = r["overrides"]
    back = 4.0 + float(o.get("wall_back_more_mm", 0.0))
    cut = o.get("night_cut")
    sk = o.get("night_skin") or {}
    bits = [f"wall 3 / {back:g} mm"]
    if cut and cut.get("oval"):
        ov = cut["oval"]
        kind = "scoop" if float(ov.get("depth", 1.0)) == 0 else f"floor {ov['depth']:g} mm deep"
        bits.append(f"one cutter, oval {2 * ov['a']:g} × {2 * ov['b']:g} mm" + (f" shifted {ov['shift']:+g}" if ov.get("shift") else "")
                    + f", {kind}, rim {ov.get('rim', 3):g} mm, rim point {cut.get('eps', 0.2):g} mm over the skin")
        extra = [k for k in ("g2", "taper", "g2_smooth", "drop") if ov.get(k)]
        if extra:
            bits.append(", ".join(f"{k} {ov[k]}" if not isinstance(ov[k], bool) else k for k in extra))
        top = -float(cut.get("start", 0.0))
        bits.append(f"top cut {top:g} mm above the upper edge" if top > 0.45 else "45° lean ≤ 0.4 mm at the upper edge")
    elif cut:
        bits.append(f"one cutter, sweep {cut.get('side')} mm sideways")
    if sk.get("dish"):
        d = sk["dish"]
        bits.append(f"skin dish {d['len']:g} × {d['wid']:g} mm" + (f", floor keeps {d['floor']:g} mm" if d.get("floor") else "")
                    + (f", smoothed {sk['smooth'][0]}×" if sk.get("smooth") else ""))
    for k in ("cone_widen_mm", "cone_flare_exponent", "window_cut"):
        if k in o:
            bits.append(f"{k} {o[k]}")
    return "; ".join(bits)


print("| Trial | Settings | Voicing hash | Checks | Plastic | Crease p99 | Grade |")
print("| --- | --- | --- | --- | --- | --- | --- |")
for t in sys.argv[1:]:
    r = json.loads((HERE / "trials_s3" / f"P4_{t}.json").read_text(encoding="utf-8"))
    bad = ", ".join(r["unexpected"]) or "all pass"
    m = MET.get(f"P4_{t}", {})
    print(f"| `{t}` | {settings(r)} | `{r['voicing_hash']}` | {bad} | {r['plastic_cm3']:.1f} cm³ | {m.get('crease_p99_deg', float('nan')):.0f}° | {GR.get(t, '?')} |")
