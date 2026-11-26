"""The owner asked: "I am not totally clear on the difference with floor or scoop". Sections through a dish with a floor
(s3-nB23) and a scoop (s3-nE10), from the night's height grids, against the outside without a dish (system Python).

    python Analizes_ocarinas/Low_voicing/floor_vs_scoop.py [floor_trial scoop_trial [more ...]]  -> floor_vs_scoop.png
"""
import pathlib
import sys

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = pathlib.Path(__file__).resolve().parent
G = HERE / "night_grids"
names = sys.argv[1:] or ["s3-nB23", "s3-nE10"]
labels = {"s3-nB23": "s3-nB23, dish with a FLOOR", "s3-nE10": "s3-nE10, SCOOP (no floor)"}
colours = ["tab:blue", "tab:red", "tab:green", "tab:purple"]
probe = np.load(G / "probe_s3-nE10.npz")
px, py, ps = probe["xw"], probe["y"], probe["skin"]
grids = {n: np.load(G / f"P4_{n}.npz") for n in names}

fig, ax = plt.subplots(3, 1, figsize=(13, 13))
cuts = [("across the body, 3 mm beyond the lip (xw = 12.6)", "y", 12.6), ("across the body through the window (xw = 5)", "y", 5.0),
        ("along the jet, 9 mm to the side of the window's middle (y = 9)", "x", 9.0)]
for a, (title, kind, at) in zip(ax, cuts):
    for k, n in enumerate(names):
        g = grids[n]
        xw, y, z, wall = g["xw"], g["y"], g["z"], float(g["wall"])
        if kind == "y":
            i = int(np.argmin(np.abs(xw - at)))
            a.plot(y, z[:, i] - wall, color=colours[k], lw=1.6, label=labels.get(n, n))
        else:
            j = int(np.argmin(np.abs(y - at)))
            a.plot(xw, z[j, :] - wall, color=colours[k], lw=1.6, label=labels.get(n, n))
    if kind == "y":
        i = int(np.argmin(np.abs(px - at)))
        a.plot(py, ps[:, i] - 4.0, "k--", lw=1.0, label="outside with no dish")
        a.set_xlim(-24, 24)
        a.set_xlabel("along the body, mm (tail to the right)")
    else:
        j = int(np.argmin(np.abs(py - at)))
        a.plot(px, ps[j, :] - 4.0, "k--", lw=1.0, label="outside with no dish")
        a.set_xlim(-6, 30)
        a.set_xlabel("along the jet, mm from the window's upper edge (neck to the left)")
    a.axhline(0, color="0.6", lw=0.7)
    a.set_ylim(-3.5, 2.8)
    a.set_ylabel("mm above the window's outer face")
    a.set_title(title)
    a.grid(alpha=0.3)
    a.legend(fontsize=9, loc="lower right")
ax[0].annotate("floor: level, a set depth under the skin,\nthen a rim wall up to the skin", xy=(-9, 0.55), xytext=(-23, -2.6),
               arrowprops=dict(arrowstyle="->", color="tab:blue"), color="tab:blue", fontsize=9)
ax[0].annotate("scoop: no level part; one curve\nfrom the window up to the rim", xy=(8, 0.7), xytext=(9, -2.6),
               arrowprops=dict(arrowstyle="->", color="tab:red"), color="tab:red", fontsize=9)
ax[0].text(-15.7, -1.2, "left thumb\nhole", fontsize=8, color="0.3")
fig.suptitle("Floor or scoop: sections of the night's two kinds of dish (heights in mm; the window itself is the gap in the middle)")
fig.tight_layout()
fig.savefig(HERE / "floor_vs_scoop.png", dpi=80)
print("wrote floor_vs_scoop.png")
