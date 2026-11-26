"""Batch 3, after review: the plastic around the lip of the prism bodies, against the rule's own labium (system Python).

The add-on's wall check measures "away from the voicing", so it does not look at the plastic beside the labium, and the
cutter's own number left out the region of the ramp's correction. Here, on the finished body's 0.1 mm height grid, within 3 mm
before to 9.5 mm beyond the lip and 10.6 mm either side (outside the window and outside the labium's core: the middle line from
the lip to 4.5 mm, 1 mm either side), the plastic over the chamber and the voicing pocket is compared with the same place on
s3-mH1, whose window cut is the rule's exactly up to 3.2 mm (its labium is the rule's).

    python Analizes_ocarinas/Low_voicing/prism_thin.py s3-pA1 ...      -> night_grids/thin_vs_rule.json
"""
import json
import pathlib
import sys

import numpy as np
from matplotlib.path import Path

HERE = pathlib.Path(__file__).resolve().parent
G = HERE / "night_grids"
_argv = sys.argv[1:]
CAV = _argv[_argv.index("--cav") + 1] if "--cav" in _argv else "s3-pA9"
c = np.load(G / f"cut_{CAV}.npz")                       # the chamber and pocket height grid (cut_<trial>.npz of a trial on the same window)
cx, cy, C, ol = c["xs"], c["ys"], c["C"], c["outline"]
args = [a_ for i_, a_ in enumerate(sys.argv[1:]) if a_ != "--cav" and (i_ == 0 or sys.argv[1:][i_ - 1] != "--cav")]
REFN = "s3-mH1"
if "--ref" in args:
    REFN = args[args.index("--ref") + 1]
    args = [a_ for i_, a_ in enumerate(args) if a_ != "--ref" and (i_ == 0 or args[i_ - 1] != "--ref")]
ref = np.load(G / f"P4_{REFN}.npz")     # the rule's labium for this window (s3-mH1: tip radius 1; s3-oR1, s3-oR2: the bare round windows)
xw, y = ref["xw"], ref["y"]
YY, XX = np.meshgrid(y, xw, indexing="ij")
L = float(ref["L"])
h = cx[1] - cx[0]
i = np.clip(((np.clip(XX, cx[0], cx[-1]) - cx[0]) / h).astype(int), 0, len(cx) - 2)
j = np.clip(((np.clip(YY, cy[0], cy[-1]) - cy[0]) / h).astype(int), 0, len(cy) - 2)
zone = (XX > L - 3) & (XX < L + 9.5) & (np.abs(YY) < 10.6) & (XX > cx[0]) & (XX < cx[-1]) & (YY > cy[0]) & (YY < cy[-1])
Cg = np.where(zone, C[j, i], np.nan)
ins = Path(ol).contains_points(np.column_stack([XX.ravel(), YY.ravel()])).reshape(XX.shape)
core = (np.abs(YY) < 1.0) & (XX - L >= -0.1) & (XX - L <= 4.5)
m = zone & ~ins & ~core
tr = ref["z"] - Cg
out_path = G / "thin_vs_rule.json"
res = json.loads(out_path.read_text(encoding="utf-8")) if out_path.exists() else {}
res[f"rule ({REFN})"] = dict(under_1p32_mm2=float(np.nansum(np.where(m, tr < 1.32, False)) * 0.01), least_mm=float(np.nanmin(np.where(m, tr, np.nan))))
for t in args:
    g = np.load(G / f"P4_{t}.npz")
    Z = g["z"].copy()
    # a probe ray that lands exactly on a vertex of the bowl's grid can slip through (s3-pC2: one point read the chamber's
    # ceiling, its eight neighbours 1.3 to 1.5 mm): a single point more than 0.5 mm below all four neighbours takes their mean
    P_ = np.pad(Z, 1, mode="edge")
    nb = np.stack([P_[:-2, 1:-1], P_[2:, 1:-1], P_[1:-1, :-2], P_[1:-1, 2:]])
    lone = np.isfinite(Z) & np.all(np.isfinite(nb), axis=0) & np.all(nb - Z[None] > 0.5, axis=0)
    Z = np.where(lone, nb.mean(axis=0), Z)
    tt = Z - Cg
    mm = m & np.isfinite(Z) & (Z > -5)
    thin = mm & (tt < 1.32)
    worse = thin & (tt < tr - 0.05)
    res[t] = dict(least_outside_core_mm=float(np.nanmin(np.where(mm, tt, np.nan))), under_1p32_mm2=float(thin.sum() * 0.01),
                  thinner_than_rule_and_1p32_mm2=float(worse.sum() * 0.01),
                  least_where_thinner_than_rule_mm=float(np.nanmin(np.where(worse, tt, np.nan))) if worse.any() else None)
    print(t, json.dumps(res[t]))
out_path.write_text(json.dumps(res, indent=1), encoding="utf-8")
