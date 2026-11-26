"""Raking-light pictures of the window and dish, from the height grids that night_trials.py writes (system Python).

    python Analizes_ocarinas/Low_voicing/night_views.py s3-nE1 s3-nF1 ...      (or no names: every grid)

For each trial writes images_s3/P4_<trial>_dish.png: six panels over the window face (the neck at the top, the tail to the
right, 0.1 mm grid, the faces of the mesh shaded flat, as they are):
  1. light from the tail side, 20 deg above the surface      2. light from beyond the labium, 20 deg
  3. light from the upper left, 45 deg                       4. height above the window's outer face, contours 0.25 mm
  5. crease map: the angle between neighbouring faces         6. profiles: across the body through the window and beyond the
     (a crease shows as a bright line)                            lip, and along the jet through the middle
and adds a line to night_grids/metrics.json: the largest crease angles outside the window's own cut.
Facets and seams hide in a flat-lit top view; the raking lights and the crease map show them.
"""
import json
import pathlib
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

HERE = pathlib.Path(__file__).resolve().parent
GRIDS = HERE / "night_grids"
IMG = HERE / "images_s3"


def load(tag):
    g = np.load(GRIDS / f"{tag}.npz")
    return {k: g[k] for k in g.files}


def shade(N, light):
    l = np.asarray(light, float)
    l /= np.linalg.norm(l)
    return np.clip((N * l).sum(axis=2), 0.0, 1.0)


def views(tag, title=None):
    g = load(tag)
    xw, y, Z, N = g["xw"], g["y"], g["z"], g["n"].astype(float)
    L, wall, ts = float(g["L"]), float(g["wall"]), float(g["tail_sign"])
    H = Z - wall
    hole = ~np.isfinite(H) | (H < -5.0)                  # rays that went down the window or past the body
    # columns: toward the tail to the right; rows: the neck (xw < 0) at the top
    if ts < 0:
        H, N, hole, y = H[::-1], N[::-1], hole[::-1], -y[::-1]
        N = N.copy()
        N[..., 1] *= -1.0
    Ht, Nt, holet = H.T, np.transpose(N, (1, 0, 2)), hole.T          # (xw, y)
    ext = (y[0], y[-1], xw[-1], xw[0])
    ol = g["outline"].copy()
    ol_y = ol[:, 1] * (1.0 if ts > 0 else -1.0)
    c20, s20, c45 = np.cos(np.radians(20)), np.sin(np.radians(20)), np.cos(np.radians(45))
    lights = [("light from the tail side, 20°", (0.0, c20, s20)), ("light from beyond the labium, 20°", (c20, 0.0, s20)),
              ("light from the upper left, 45°", (-0.5 * c45, -0.866 * c45, c45))]
    fig, ax = plt.subplots(2, 3, figsize=(15, 10.4))
    for k, (name, l) in enumerate(lights):
        img = shade(Nt, l)
        img = np.where(holet, 0.0, img)
        a = ax.flat[k]
        a.imshow(img, cmap="gray", vmin=0, vmax=1, extent=ext, interpolation="nearest")
        a.set_title(name, fontsize=10)
    a = ax.flat[3]
    Hm = np.where(holet, np.nan, Ht)
    im = a.imshow(Hm, cmap="viridis", vmin=-2.5, vmax=3.0, extent=ext, interpolation="nearest")
    a.contour(y, xw, Hm, levels=np.arange(-3.0, 4.01, 0.25), colors="k", linewidths=0.35)
    a.contour(y, xw, Hm, levels=[0.0], colors="r", linewidths=0.8)
    fig.colorbar(im, ax=a, fraction=0.046, pad=0.02, label="mm above the window's outer face")
    a.set_title("height; contours 0.25 mm; red = the outer face's level", fontsize=10)
    # crease map: angle between a face and its neighbours on the grid
    cos_r = np.clip((Nt[:, 1:] * Nt[:, :-1]).sum(axis=2), -1, 1)
    cos_d = np.clip((Nt[1:] * Nt[:-1]).sum(axis=2), -1, 1)
    ang = np.zeros(Ht.shape)
    ang[:, 1:] = np.maximum(ang[:, 1:], np.degrees(np.arccos(cos_r)))
    ang[1:] = np.maximum(ang[1:], np.degrees(np.arccos(cos_d)))
    near_hole = holet.copy()
    for sh in (1, 2, 3):
        near_hole |= np.roll(holet, sh, 0) | np.roll(holet, -sh, 0) | np.roll(holet, sh, 1) | np.roll(holet, -sh, 1)
    angm = np.where(near_hole, np.nan, ang)
    a = ax.flat[4]
    im = a.imshow(angm, cmap="magma", vmin=0, vmax=25, extent=ext, interpolation="nearest")
    fig.colorbar(im, ax=a, fraction=0.046, pad=0.02, label="degrees between neighbouring faces")
    a.set_title("crease map (bright = a crease or a facet edge)", fontsize=10)
    for a in list(ax.flat[:5]):
        a.plot(ol_y, ol[:, 0], color="c", lw=0.6)
        a.axhline(0.0, color="orange", lw=0.6, ls="--")            # the window's upper edge
        a.set_xlabel("along the body, mm (tail →)", fontsize=8)
        a.set_ylabel("along the jet from the window's upper edge, mm", fontsize=8)
        a.tick_params(labelsize=7)
    a = ax.flat[5]
    for xv, c in ((0.5 * L, "C0"), (L + 3.0, "C1"), (L + 7.0, "C2")):
        i = int(np.argmin(np.abs(xw - xv)))
        a.plot(y, np.where(holet[i], np.nan, Ht[i]), color=c, lw=1.0, label=f"across the body at {xv - L:+.1f} mm from the lip")
    j = int(np.argmin(np.abs(y)))
    a.plot(xw - L, np.where(holet[:, j], np.nan, Ht[:, j]), color="k", lw=1.0, label="along the jet, middle (x = mm from the lip)")
    a.axhline(0.0, color="r", lw=0.5)
    a.set_ylim(-3.0, 3.0)
    a.set_xlim(-26, 26)
    a.grid(alpha=0.3)
    a.legend(fontsize=7, loc="lower left")
    a.set_title("profiles: mm above the outer face", fontsize=10)
    a.set_aspect(3.0)
    # numbers: the largest crease outside the window's own cut and away from holes, in the dish zone
    yy, xx = np.meshgrid(y, xw)
    zone = (np.hypot(yy, xx - 0.5 * L) < 22.0) & (xx > -2.0) & ~near_hole
    above = zone & (Ht > 0.05)                      # above the outer face: the dish and rim (not the rule's cut below it)
    vals = ang[above]
    met = dict(trial=tag, crease_p99_deg=float(np.percentile(vals, 99)) if vals.size else None,
               crease_p999_deg=float(np.percentile(vals, 99.9)) if vals.size else None,
               crease_max_deg=float(vals.max()) if vals.size else None,
               share_over_10deg=float((vals > 10).mean()) if vals.size else None,
               height_max_mm=float(np.nanmax(np.where(zone, Ht, np.nan))))
    fig.suptitle(title or tag, fontsize=12)
    fig.tight_layout()
    out = IMG / f"{tag}_dish.png"
    fig.savefig(out, dpi=72)
    plt.close(fig)
    mpath = GRIDS / "metrics.json"
    # B4 run: three runs in parallel wrote this file at once and left two objects in it; read the first whole object, and write
    # through a temporary file renamed into place (the pictures and the numbers are unchanged)
    allm = {}
    if mpath.exists():
        try:
            allm = json.JSONDecoder().raw_decode(mpath.read_text(encoding="utf-8").lstrip())[0]
        except ValueError:
            allm = {}
    allm[tag] = met
    import os
    tmp = mpath.with_name(f"metrics.{os.getpid()}.tmp")
    tmp.write_text(json.dumps(allm, indent=1), encoding="utf-8")
    os.replace(tmp, mpath)
    return out, met


def close_crops(tag):
    """Close crops of the owner's two usual views (thumb face, from below and beyond), around the window: P4_<trial>_thumbclose.png and
    _back34close.png. The renders are the add-on's (flat-shaded faces); only cut out and enlarged."""
    from PIL import Image
    for view, box, name in (("thumbface", (0.25, 0.36, 0.65, 0.76), "thumbclose"), ("back34", (0.33, 0.28, 0.77, 0.62), "back34close")):
        p = IMG / f"{tag}_{view}.png"
        if not p.exists():
            continue
        im = Image.open(p).convert("RGB")
        w, h = im.size
        c = im.crop((int(w * box[0]), int(h * box[1]), int(w * box[2]), int(h * box[3])))
        c = c.resize((760, int(760 * c.height / c.width)), Image.LANCZOS)
        c.save(IMG / f"{tag}_{name}.png")


if __name__ == "__main__":
    names = sys.argv[1:] or sorted(p.stem.split("_", 1)[1] for p in GRIDS.glob("P4_*.npz"))
    for nm in names:
        tag = nm if nm.startswith("P4_") else f"P4_{nm}"
        trial = tag[3:]
        tj = HERE / "trials_s3" / f"{tag}.json"
        title = trial
        if tj.exists():
            r = json.loads(tj.read_text(encoding="utf-8"))
            title = f"{trial}: {r.get('what', '')[:150]}"
        out, met = views(tag, title)
        close_crops(tag)
        print(out.name, json.dumps(met))
