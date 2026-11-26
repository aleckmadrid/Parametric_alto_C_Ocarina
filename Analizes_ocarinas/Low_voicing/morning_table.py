"""One line per trial of batch 2 (2026-11-25, morning), for Morning_run_log.md (system Python).

    python Analizes_ocarinas/Low_voicing/morning_table.py [s3-mH1 ...]      (no names: every s3-m* trial)
"""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
MET = json.loads((HERE / "night_grids" / "metrics.json").read_text(encoding="utf-8")) if (HERE / "night_grids" / "metrics.json").exists() else {}
GR = json.loads((HERE / "morning_grades.json").read_text(encoding="utf-8")) if (HERE / "morning_grades.json").exists() else {}
# the cutter's record computed again by morning_test_cut.py (the same cutter, no body): the round-over's start was not recorded
# in the builds before round 4
CR = json.loads((HERE / "night_grids" / "cut_records.json").read_text(encoding="utf-8")) if (HERE / "night_grids" / "cut_records.json").exists() else {}
MI = json.loads((HERE / "night_grids" / "metrics_inside.json").read_text(encoding="utf-8")) if (HERE / "night_grids" / "metrics_inside.json").exists() else {}


def line(trial):
    p = HERE / "trials_s3" / f"P4_{trial}.json"
    if not p.exists():
        return f"| `{trial}` | not built |"
    r = json.loads(p.read_text(encoding="utf-8"))
    if r.get("build_failed"):
        return f"| `{trial}` | BUILD FAILED: {r['build_failed'][:160]} |"
    bad = ", ".join(r["unexpected"]) or "none"
    th = r.get("thumbs") or {}
    m = MET.get(f"P4_{trial}", {})
    nt = r.get("night") or {}
    c = nt.get("cut") or {}
    if c.get("mode") == "bowl":
        c2 = CR.get(trial, c)
        ez = c["edge_z_mm"]
        bowl = (f"{c2['z_kept_exactly_mm']:.2f} | {c2['ramp_rule_kept_mm']:.1f} | {ez['least']:.2f}–{ez['most']:.2f} | {c['plastic_under_bowl_least_mm']:.2f} | "
                f"{(c.get('roof_plastic_least_mm') or float('nan')):.2f}")
    else:
        bowl = "4.00 | 9.9 | – | – | –"
    moved = " (L thumb moved)" if nt.get("thumbs_moved") else ""
    mi = MI.get(trial, {})
    return (f"| `{trial}` | {r['voicing_hash']} | {r['window_area_mm2']:.1f} | {bowl} | "
            f"{th.get('L_thumb', {}).get('to_window_mm', float('nan')):.1f}{moved} | {bad} | "
            f"{100 * mi.get('bowl_share_over_3deg', float('nan')):.1f} % | {r['seconds']:.0f} s | {GR.get(trial, '?')} |")


if __name__ == "__main__":
    names = sys.argv[1:] or sorted(p.stem[3:] for p in (HERE / "trials_s3").glob("P4_s3-m*.json"))
    print("| Trial | Voicing hash | Window area mm² | Rule's cut exact up to, mm (outer face 4.0) | Ramp exact, mm (rule 9.9) | Hole edge z, mm | "
          "Plastic under the bowl, mm | Plastic over the windway, mm | L thumb to window, mm | Failed checks | Bowl faces over 3° | Build | Grade |")
    print("| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |")
    for t in names:
        print(line(t))
