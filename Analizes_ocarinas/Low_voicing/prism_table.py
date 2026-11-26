"""One line per trial of batch 3 (group `prism`, s3-p*: the window a straight prism, the smoothing a second solid), for
Morning_run_log.md (system Python). Run morning_metrics.py on the trials first.

    python Analizes_ocarinas/Low_voicing/prism_table.py s3-pA1 ...      (no names: every s3-p* trial)

"Window wall" is the hole's rim on the finished body (0.2 to 0.45 mm outside the outline), in the voicing frame: the window's
inner plane is at about 0 and the rule's outer face at 4.0. "Pitch context" is, for context only and not a prediction: the
kernel's window conductance G_w = A / (t + 0.8 d_eq) with t the mean rim height, against t = 4.0 (the rule's), as the shift
of a closed-note frequency proportional to sqrt(G_w) with nothing else changed.
"""
import json
import math
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
MI = json.loads((HERE / "night_grids" / "metrics_inside.json").read_text(encoding="utf-8")) if (HERE / "night_grids" / "metrics_inside.json").exists() else {}
TH = json.loads((HERE / "night_grids" / "thin_vs_rule.json").read_text(encoding="utf-8")) if (HERE / "night_grids" / "thin_vs_rule.json").exists() else {}
GR = json.loads((HERE / "morning_grades.json").read_text(encoding="utf-8")) if (HERE / "morning_grades.json").exists() else {}


def cents(t, A=62.83):
    d_eq = math.sqrt(4.0 * A / math.pi)
    g, g4 = A / (t + 0.8 * d_eq), A / (4.0 + 0.8 * d_eq)
    return 1200.0 * math.log2(math.sqrt(g / g4))


def line(trial):
    p = HERE / "trials_s3" / f"P4_{trial}.json"
    if not p.exists():
        return f"| `{trial}` | not built |"
    r = json.loads(p.read_text(encoding="utf-8"))
    if r.get("build_failed"):
        return f"| `{trial}` | BUILD FAILED: {r['build_failed'][:160]} |"
    bad = ", ".join(r["unexpected"]) or "none"
    c = (r.get("night") or {}).get("cut") or {}
    m = MI.get(trial, {})
    t = m.get("rim_z_mean_mm", float("nan"))
    under = c.get("plastic_under_bowl_least_mm", float("nan"))
    far = c.get("plastic_under_bowl_far_least_mm") or float("nan")
    return (f"| `{trial}` | {r['voicing_hash']} | {r['window_area_mm2']:.2f} | {r['labium_angle_deg']:.2f}° / {r['labium_edge_mm']:.3f} | "
            f"{m.get('rim_z_least_mm', float('nan')):.2f} / {t:.2f} / {m.get('rim_z_most_mm', float('nan')):.2f} | "
            f"{under:.2f} / {far:.2f} (beyond {float((c.get('cfg') or {}).get('prism', {}).get('near_r', 6.0)):g} mm) | {TH.get(trial, {}).get('thinner_than_rule_and_1p32_mm2', float('nan')):.1f} | "
            f"{(c.get('roof_plastic_least_mm') or float('nan')):.2f} | {c.get('bowl_depth_most_mm', float('nan')):.1f} | "
            f"{cents(t):+.0f} | {bad} | {r['seconds']:.0f} s | {GR.get(trial, '?')} |")


if __name__ == "__main__":
    names = sys.argv[1:] or sorted(p.stem[3:] for p in (HERE / "trials_s3").glob("P4_s3-p*.json"))
    print("| Trial | Voicing hash | Window area mm² | Labium angle / edge | Window wall, least / mean / most, mm (rule's outer face 4.0) | "
          "Plastic beside the window away from the lip / beyond the 2 mm zone, mm | Around the lip: thinner than the rule's labium and under 1.32 mm, mm² | "
          "Over the windway, mm | Deepest, mm | Pitch context (direction only), cents | Failed checks | Build | Grade |")
    print("| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |")
    for t in names:
        print(line(t))
