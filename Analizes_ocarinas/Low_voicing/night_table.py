"""One line per night trial, for the log: checks, hash, window, plastic, thumb holes, seconds, crease numbers (system Python).

    python Analizes_ocarinas/Low_voicing/night_table.py [s3-nE1 ...]
"""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
MET = json.loads((HERE / "night_grids" / "metrics.json").read_text(encoding="utf-8")) if (HERE / "night_grids" / "metrics.json").exists() else {}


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
    cut = (r.get("night") or {}).get("cut") or {}
    return (f"| `{trial}` | {r['voicing_hash']} | {r['window_area_mm2']:.1f} | {r['labium_angle_deg']:.1f}° / {r['labium_edge_mm']:.2f} | "
            f"{r['plastic_cm3']:.1f} | {(r.get('holes') or {}).get('L_thumb', {}).get('d_mm', float('nan')):.1f} | "
            f"{bad} | {m.get('crease_p99_deg', float('nan')):.0f}° / {m.get('crease_max_deg', float('nan')):.0f}° | {r['seconds']:.0f} s |")


if __name__ == "__main__":
    names = sys.argv[1:] or sorted(p.stem[3:] for p in (HERE / "trials_s3").glob("P4_s3-n*.json"))
    print("| Trial | Voicing hash | Window area mm² | Labium angle / edge | Plastic cm³ | L thumb d | Failed checks | Crease p99 / max in the dish | Build |")
    print("| --- | --- | --- | --- | --- | --- | --- | --- | --- |")
    for t in names:
        print(line(t))
