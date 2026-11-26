"""Round bowl, B4 refined: the gap from the left thumb hole's edge to the dish, estimated on a cutter preview (b4_preview.py:
night_grids/preview_<trial>.npz, which holds the bare skin `zs` and the finished outside `z`). The dish is where the outside lies
more than 0.03 mm under the skin, as round_hole_gap.py counts it on a built body. The left hole is a circle in plan
(night_grids/thumb_holes.json). Checked against built bodies before use (see the printout of a built trial).

    python Analizes_ocarinas/Low_voicing/b4_preview_gap.py s3-yA1 s3-yC1 ...
    ... --ref s3-zR4    (a moved thumb hole, H7 round: the places in night_grids/thumb_holes_s3-zR4.json)
"""
import json
import pathlib
import sys

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
REF = sys.argv[sys.argv.index("--ref") + 1] if "--ref" in sys.argv else None
if REF:
    sys.argv[sys.argv.index("--ref"):sys.argv.index("--ref") + 2] = []
TH = json.loads((HERE / "night_grids" / (f"thumb_holes_{REF}.json" if REF else "thumb_holes.json")).read_text(encoding="utf-8"))


def gap(t):
    g = np.load(HERE / "night_grids" / f"preview_{t}.npz")
    if "zs" not in g.files:
        return None
    xs, ys, Z, ZS = g["xw"], g["y"], g["z"], g["zs"]
    YY, XX = np.meshgrid(ys, xs, indexing="ij")
    ch = np.isfinite(Z) & np.isfinite(ZS) & (ZS - Z > 0.03)
    out = {}
    for k in ("L_thumb",):
        h = TH[k]
        d = np.hypot(XX[ch] - h["centre_xw"], YY[ch] - h["centre_y"]) - h["radius"]
        out[k] = float(d.min()) if d.size else None
    return out


if __name__ == "__main__":
    meas = json.loads((HERE / "night_grids" / "b4_gaps.json").read_text(encoding="utf-8"))
    for t in sys.argv[1:]:
        e = gap(t)
        m = meas.get(t, {}).get("L_thumb")
        print(t, "left gap from the preview", None if e is None else round(e["L_thumb"], 2), "| measured on the body", m)
