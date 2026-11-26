"""Quick look at a tested bowl cutter (system Python): the bowl's depth under the outside, its height, and a raking-light
shading of the outside with the bowl taken out (no lip, no rim round: the bowl field only).

    python Analizes_ocarinas/Low_voicing/morning_plot_cut.py s3-mH1 [s3-mJ1 ...]   -> night_grids/cut_<trial>.png
"""
import json
import pathlib
import sys

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = pathlib.Path(__file__).resolve().parent


def shade(Z, h, az=135.0, alt=25.0):
    gy, gx = np.gradient(Z, h)
    nx, ny, nz = -gx, -gy, np.ones_like(Z)
    nn = np.sqrt(nx * nx + ny * ny + 1)
    a, e = np.radians(az), np.radians(alt)
    L = np.array([np.cos(e) * np.cos(a), np.cos(e) * np.sin(a), np.sin(e)])
    return (nx * L[0] + ny * L[1] + nz * L[2]) / nn


for name in sys.argv[1:]:
    d = np.load(HERE / "night_grids" / f"cut_{name}.npz")
    xs, ys, S, B, E, rho, out = d["xs"], d["ys"], d["S"], d["B"], d["E"], d["rho"], d["outline"]
    rec = json.loads(str(d["rec"]))
    h = xs[1] - xs[0]
    X, Y = np.meshgrid(xs, ys)
    Z = np.where(rho < 1.0, np.minimum(S, B), S)
    from matplotlib.path import Path
    hole = Path(E[:, :2]).contains_points(np.column_stack([X.ravel(), Y.ravel()])).reshape(X.shape)
    fig, ax = plt.subplots(1, 3, figsize=(19, 7))
    ext = [ys[0], ys[-1], xs[-1], xs[0]]
    for k, (az, title) in enumerate([(90.0, "light from the tail side, 25 deg"), (0.0, "light from beyond the labium, 25 deg")]):
        sh = shade(Z.T, h, az=az + 90.0)
        sh = np.where(hole.T, np.nan, sh)
        ax[k].imshow(sh, cmap="gray", extent=ext, vmin=0.2, vmax=1.0, aspect="equal")
        ax[k].plot(E[:, 1], E[:, 0], "c-", lw=0.6)
        ax[k].set_xlim(-24, 24); ax[k].set_ylim(30, -8); ax[k].set_title(title)
    dep = np.where(rho < 1.0, S - B, np.nan)
    im = ax[2].imshow(dep.T, extent=ext, cmap="viridis", aspect="equal", vmin=0, vmax=5.0)
    cs = ax[2].contour(Y.T, X.T, (B - 4.0).T, levels=np.arange(-3, 3, 0.25), colors="k", linewidths=0.4)
    ax[2].plot(E[:, 1], E[:, 0], "r-", lw=0.8)
    ax[2].plot(out[:, 1], out[:, 0], "w-", lw=0.6)
    ax[2].set_xlim(-24, 24); ax[2].set_ylim(30, -8)
    ax[2].set_title("depth under the outside (colour, mm); bowl height contours 0.25 mm")
    plt.colorbar(im, ax=ax[2], shrink=0.7)
    ez = rec.get("edge_z_mm") or {k: (rec.get("hole_rim_z_mm") or {}).get(k2) for k, k2 in (("least", "least"), ("most", "lip"), ("back", "back"), ("sides", "sides"), ("tip", "lip"))}
    fig.suptitle(f"{name}: hole rim z least {ez.get('least') or 0:.2f} (back {ez.get('back') or 0:.2f}, sides {ez.get('sides') or 0:.2f}, lip {ez.get('tip') or 0:.2f}); "
                 f"pin error {rec.get('pin_error_mm') or 0:.3f}; plastic under {rec.get('plastic_under_bowl_least_mm') or 0:.2f}; roof {rec.get('roof_plastic_least_mm') or 0:.2f}")
    fig.tight_layout()
    fig.savefig(HERE / "night_grids" / f"cut_{name}.png", dpi=60)
    print("wrote", name)
