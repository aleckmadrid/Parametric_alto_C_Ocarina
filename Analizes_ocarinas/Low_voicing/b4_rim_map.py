"""Round bowl, B4 refined: where the rim's creases sit (system Python). Reads the pictures' grid night_grids/P4_<trial>.npz (0.1 mm,
the finished body's outside and normals in the voicing frame) with morning_metrics' rim zone (85 to 110 % of the bowl's outline),
and prints the worst points, the rim's crease by direction from the window's centre (every 30 deg; 0 = down the jet, toward the
far rim; 180 = toward the neck), and the share of rim faces over 10 deg in each sector. Writes images_s3/P4_<trial>_rimmap.png.

    python Analizes_ocarinas/Low_voicing/b4_rim_map.py s3-xB4 [s3-yA1 ...]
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


def rim_map(trial, plot=True):
    g = np.load(G / f"P4_{trial}.npz")
    r = json.loads((HERE / "trials_s3" / f"P4_{trial}.json").read_text(encoding="utf-8"))
    ov = r["night"]["cut"]["cfg"]["bowl"]
    xw, y, Z, N = g["xw"], g["y"], g["z"], g["n"].astype(float)
    ts = float(g["tail_sign"])
    a, b, xc = float(ov["a"]), float(ov["b"]), float(ov["xc"])
    yc = ts * float(ov.get("shift", 0.0))
    pn = float(ov.get("n", 2.0))
    YY, XX = np.meshgrid(y, xw, indexing="ij")
    rho = (np.abs((XX - xc) / a) ** pn + np.abs((YY - yc) / b) ** pn) ** (1.0 / pn)
    wall = float(g["wall"])
    hole = ~np.isfinite(Z) | (Z - wall < -5.0)
    near = hole.copy()
    for sh in (1, 2, 3):
        near |= np.roll(hole, sh, 0) | np.roll(hole, -sh, 0) | np.roll(hole, sh, 1) | np.roll(hole, -sh, 1)
    cos_r = np.clip((N[:, 1:] * N[:, :-1]).sum(axis=2), -1, 1)
    cos_d = np.clip((N[1:] * N[:-1]).sum(axis=2), -1, 1)
    ang = np.zeros(Z.shape)
    ang[:, 1:] = np.maximum(ang[:, 1:], np.degrees(np.arccos(cos_r)))
    ang[1:] = np.maximum(ang[1:], np.degrees(np.arccos(cos_d)))
    rim = (rho >= 0.85) & (rho < 1.10) & ~near
    # direction from the bowl's centre: 0 = toward +xw (down the jet), 90 = toward +y (the tail side when ts > 0)
    th = np.degrees(np.arctan2((YY - yc) * ts, XX - xc)) % 360
    order = np.argsort(-np.where(rim, ang, -1).ravel())[:12]
    worst = [dict(xw=float(XX.ravel()[k]), y=float(YY.ravel()[k]), deg=float(ang.ravel()[k]), rho=float(rho.ravel()[k]),
                  dir_deg=float(th.ravel()[k]), z=float(Z.ravel()[k]) - wall) for k in order]
    sectors = {}
    for s0 in range(0, 360, 30):
        m = rim & (th >= s0) & (th < s0 + 30)
        if m.any():
            sectors[f"{s0}-{s0 + 30}"] = dict(p99=float(np.percentile(ang[m], 99)), max=float(ang[m].max()),
                                              over10=float((ang[m] > 10).mean()))
    if plot:
        fig, ax = plt.subplots(1, 2, figsize=(13, 6.2))
        im0 = ax[0].imshow(np.where(rim, ang, np.nan).T, origin="upper", extent=(y[0], y[-1], xw[-1], xw[0]), vmin=0, vmax=25,
                           cmap="magma", aspect="equal")
        ax[0].imshow(np.where(rim, np.nan, np.where(np.isfinite(Z), 0.0, np.nan)).T, origin="upper",
                     extent=(y[0], y[-1], xw[-1], xw[0]), cmap="gray", vmin=-1, vmax=1, alpha=0.3, aspect="equal")
        for w_ in worst[:5]:
            ax[0].plot(w_["y"], w_["xw"], "c+", ms=12)
        ax[0].set_ylim(xc + a + 3, xc - a - 3)
        ax[0].set_xlim(yc - b - 3, yc + b + 3)
        ax[0].set_title(f"{trial}: rim zone (85-110 % of the outline), angle between faces")
        ax[0].set_xlabel("along the body, mm (tail ->)")
        ax[0].set_ylabel("along the jet from the window's upper edge, mm")
        fig.colorbar(im0, ax=ax[0], shrink=0.8, label="deg")
        # height of the rim across a band near the neck's foot
        ax[1].imshow((Z - wall).T, origin="upper", extent=(y[0], y[-1], xw[-1], xw[0]), cmap="viridis", vmin=-2.5, vmax=3, aspect="equal")
        ax[1].contour(YY, XX, Z - wall, levels=np.arange(-3, 3.01, 0.1), colors="k", linewidths=0.3)
        ax[1].set_ylim(4, -6)
        ax[1].set_xlim(-16, 0)
        ax[1].set_title("height near the neck's foot, upper left (contours 0.1 mm)")
        fig.tight_layout()
        fig.savefig(HERE / "images_s3" / f"P4_{trial}_rimmap.png", dpi=90)
        plt.close(fig)
    return dict(worst=worst, sectors=sectors)


if __name__ == "__main__":
    for t in sys.argv[1:]:
        m = rim_map(t)
        print(t, "worst rim points (xw, y mm; deg; rho; direction; z over the outer face):")
        for w_ in m["worst"][:8]:
            print(f"   xw {w_['xw']:6.2f}  y {w_['y']:6.2f}  {w_['deg']:5.1f} deg  rho {w_['rho']:.3f}  dir {w_['dir_deg']:5.0f}  z {w_['z']:+.2f}")
        for k, v in m["sectors"].items():
            print(f"   sector {k:>8}: p99 {v['p99']:5.1f}  max {v['max']:5.1f}  share over 10 deg {100 * v['over10']:4.1f} %")
