"""Round bowl, B4 refined: draw cutter previews (night_grids/preview_<trial>.npz from b4_preview.py) in rows (system Python).
Each row: raking light from the tail side, from beyond the labium, from the upper left (flat faces, as the mesh is), the crease
map, and the height difference from the first trial given (red higher, blue lower; nothing else should move in stage B).

    python Analizes_ocarinas/Low_voicing/b4_preview_plot.py OUT.png s3-yA1 s3-yB1 ... [--crop x0 x1 y0 y1]
"""
import json
import pathlib
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

HERE = pathlib.Path(__file__).resolve().parent
G = HERE / "night_grids"


def shade(N, light):
    l_ = np.asarray(light, float)
    l_ /= np.linalg.norm(l_)
    return np.clip((N * l_).sum(axis=2), 0.0, 1.0)


def load(t):
    g = np.load(G / f"preview_{t}.npz")
    d = {k: g[k] for k in g.files}
    ts = float(d["tail_sign"])
    Z, N, y = d["z"] - float(d["wall"]), d["n"].astype(float), d["y"]
    if ts < 0:                                        # the tail to the right
        Z, N, y = Z[::-1], N[::-1].copy(), -y[::-1]
        N[..., 1] *= -1.0
    d.update(H=Z.T, N=np.transpose(N, (1, 0, 2)), yy=y)
    return d


def crease(N):
    ang = np.zeros(N.shape[:2])
    c1 = np.clip((N[:, 1:] * N[:, :-1]).sum(axis=2), -1, 1)
    c2 = np.clip((N[1:] * N[:-1]).sum(axis=2), -1, 1)
    ang[:, 1:] = np.maximum(ang[:, 1:], np.degrees(np.arccos(c1)))
    ang[1:] = np.maximum(ang[1:], np.degrees(np.arccos(c2)))
    return ang


if __name__ == "__main__":
    args = sys.argv[1:]
    crop = None
    if "--crop" in args:
        i = args.index("--crop")
        crop = [float(a) for a in args[i + 1:i + 5]]
        del args[i:i + 5]
    out, trials = args[0], args[1:]
    D = [load(t) for t in trials]
    c20, s20, c45 = np.cos(np.radians(20)), np.sin(np.radians(20)), np.cos(np.radians(45))
    lights = [("tail side 20°", (0.0, c20, s20)), ("beyond the labium 20°", (c20, 0.0, s20)), ("upper left 45°", (-0.5 * c45, -0.866 * c45, c45))]
    nc = 5
    fig, ax = plt.subplots(len(D), nc, figsize=(4.1 * nc, 4.3 * len(D)), squeeze=False)
    H0 = D[0]["H"]
    for r, (t, d) in enumerate(zip(trials, D)):
        ext = (d["yy"][0], d["yy"][-1], d["xw"][-1], d["xw"][0])
        hole = ~np.isfinite(d["H"])
        for k, (nm, l_) in enumerate(lights):
            img = np.where(hole, 0.0, shade(d["N"], l_))
            ax[r, k].imshow(img, cmap="gray", vmin=0, vmax=1, extent=ext, interpolation="nearest")
            ax[r, k].set_title(f"{t}: {nm}", fontsize=9)
        cr = np.where(hole, np.nan, crease(d["N"]))
        ax[r, 3].imshow(cr, cmap="magma", vmin=0, vmax=15, extent=ext, interpolation="nearest")
        ax[r, 3].set_title(f"{t}: crease map (0-15°)", fontsize=9)
        dH = d["H"] - H0 if d["H"].shape == H0.shape else np.zeros_like(d["H"])
        ax[r, 4].imshow(np.where(hole, np.nan, dH), cmap="RdBu_r", vmin=-0.3, vmax=0.3, extent=ext, interpolation="nearest")
        rec = json.loads(str(d["rec"]))
        ax[r, 4].set_title(f"height - {trials[0]} (±0.3 mm); depth {rec.get('bowl_depth_most_mm', 0):.2f}", fontsize=9)
        for k in range(nc):
            if crop:
                ax[r, k].set_xlim(crop[2], crop[3])
                ax[r, k].set_ylim(crop[1], crop[0])
            ax[r, k].tick_params(labelsize=7)
    fig.tight_layout()
    fig.savefig(out, dpi=80)
    print("wrote", out)
