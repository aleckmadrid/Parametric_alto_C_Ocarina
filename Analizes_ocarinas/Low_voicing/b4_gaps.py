"""Round bowl, B4 refined: the measured gaps from each thumb hole's edge to the dish (round_hole_gap.gap on the wide grids from
round_wide_grid.py), saved to night_grids/b4_gaps.json for the sheets (system Python).

    python Analizes_ocarinas/Low_voicing/b4_gaps.py s3-yA1 s3-yC1 ...
    python Analizes_ocarinas/Low_voicing/b4_gaps.py --ref s3-zR4 s3-zB4 s3-zC4     (a moved thumb hole: its bare body as reference)
"""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import round_hole_gap as rg  # noqa: E402

if __name__ == "__main__":
    path = HERE / "night_grids" / "b4_gaps.json"
    allg = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
    ref, names = rg.ref_arg(sys.argv[1:])
    H = rg.holes(ref)
    for t in names:
        if not (HERE / "night_grids" / f"wide_{t}.npz").exists():
            print(t, "no wide grid (run round_wide_grid.py first)")
            continue
        g = rg.gap(t, H, ref)
        allg[t] = g
        print(t, {k: round(v, 2) for k, v in g.items() if v is not None})
    path.write_text(json.dumps(allg, indent=1), encoding="utf-8")
