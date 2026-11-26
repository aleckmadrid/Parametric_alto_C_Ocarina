"""Crease numbers inside the dish and on its rim, apart (system Python). The night's number (metrics.json) took the rim and the
inside together, so a clear rim all round raised it; here the inside of the dish is measured on its own.

    python Analizes_ocarinas/Low_voicing/morning_metrics.py s3-mT2 s3-nE10 ...     -> night_grids/metrics_inside.json

Inside: within 85 % of the dish's outline (its own ellipse: the bowl's or the night's oval), more than 0.3 mm from where the
rays went down the window, any height (the window's walls included). Rim: from 85 % to 110 % of the outline.
Each number is the angle between neighbouring faces seen on the 0.1 mm grid (the mesh is about 0.4 mm there).
"""
import json
import pathlib
import sys

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
G = HERE / "night_grids"


def measure(trial):
    g = np.load(G / f"P4_{trial}.npz")
    r = json.loads((HERE / "trials_s3" / f"P4_{trial}.json").read_text(encoding="utf-8"))
    cfg = ((r.get("night") or {}).get("cut") or {}).get("cfg") or {}
    ov = cfg.get("bowl") or cfg.get("oval") or cfg.get("prism") or cfg.get("rays")
    if ov and ov.get("skin_only"):            # round bowl run, family E: the bowl is in the skin (round_skin.rdish)
        ov = ((r.get("night") or {}).get("skin") or {}).get("rdish") or ov
    if not ov:
        return None
    xw, y, Z, N = g["xw"], g["y"], g["z"], g["n"].astype(float)
    ts = float(g["tail_sign"])
    wall = float(g["wall"])
    a, b, xc = float(ov["a"]), float(ov["b"]), float(ov["xc"])
    yc = ts * float(ov.get("shift", 0.0))
    pn = float(ov.get("n", 2.0))
    YY, XX = np.meshgrid(y, xw, indexing="ij")
    rho = (np.abs((XX - xc) / a) ** pn + np.abs((YY - yc) / b) ** pn) ** (1.0 / pn)
    hole = ~np.isfinite(Z) | (Z - wall < -5.0)
    near = hole.copy()
    for sh in (1, 2, 3):
        near |= np.roll(hole, sh, 0) | np.roll(hole, -sh, 0) | np.roll(hole, sh, 1) | np.roll(hole, -sh, 1)
    cos_r = np.clip((N[:, 1:] * N[:, :-1]).sum(axis=2), -1, 1)
    cos_d = np.clip((N[1:] * N[:-1]).sum(axis=2), -1, 1)
    ang = np.zeros(Z.shape)
    ang[:, 1:] = np.maximum(ang[:, 1:], np.degrees(np.arccos(cos_r)))
    ang[1:] = np.maximum(ang[1:], np.degrees(np.arccos(cos_d)))
    inside = (rho < 0.85) & ~near
    rim = (rho >= 0.85) & (rho < 1.10) & ~near
    vi, vr = ang[inside], ang[rim]
    # the bowl itself: inside, and no steeper than 37 deg (the window's walls and the ramp channel's sides are steeper)
    vs_ = ang[inside & (N[..., 2] >= 0.8)]
    # batch 3: where every second ring so far sat: a band 0.5 to 4 mm outside the window's outline, and the zone where the
    # ramp ends (3 to 9 mm beyond the lip, within 4 mm of the middle line). The centre line itself (|y| < 0.3: the V of the
    # rule's pointed tip) is left out of the second number.
    ol = g["outline"]
    L = float(g["L"])
    dist = np.full(Z.shape, np.inf)
    for px, py in ol[::2]:
        dist = np.minimum(dist, np.hypot(XX - px, YY - py))
    from matplotlib.path import Path
    insd = Path(ol).contains_points(np.column_stack([XX.ravel(), YY.ravel()])).reshape(XX.shape)
    # faces no steeper than 45 deg (not the walls), below the window's upper edge by 1.5 mm (the neck's own coarse facets lie
    # above it), off the middle line (the V of the rule's pointed tip)
    band = (dist >= 0.5) & (dist <= 4.0) & ~insd & ~near & (N[..., 2] >= 0.7) & (XX > 1.5) & (np.abs(YY) > 0.3)
    rampz = (XX - L >= 3.0) & (XX - L <= 9.0) & (np.abs(YY) < 4.0) & (np.abs(YY) > 0.3) & ~near
    # the turn of the surface across 1 mm (normals 10 grid steps apart, both no steeper than 53 deg): a ring is a narrow band
    # of tight curvature, which neighbouring samples 0.1 mm apart barely show (s3-mH1's ring read lower than s3-mU2)
    k10 = 10
    turn = np.zeros(Z.shape)
    for A_, B_, sl in ((N[:, k10:], N[:, :-k10], (slice(None), slice(k10, None))), (N[k10:], N[:-k10], (slice(k10, None), slice(None)))):
        ok_ = (A_[..., 2] >= 0.6) & (B_[..., 2] >= 0.6)
        t_ = np.where(ok_, np.degrees(np.arccos(np.clip((A_ * B_).sum(axis=2), -1, 1))), 0.0)
        turn[sl] = np.maximum(turn[sl], t_)
    # the hole's rim on the finished body: the outside 0.2 to 0.45 mm beyond the outline (batch 3: the window's wall height)
    rimz = (dist >= 0.2) & (dist <= 0.45) & ~insd & ~near
    extra0 = dict(rim_z_mean_mm=float(np.nanmean(np.where(rimz, Z, np.nan))), rim_z_least_mm=float(np.nanmin(np.where(rimz, Z, np.nan))),
                  rim_z_most_mm=float(np.nanmax(np.where(rimz, Z, np.nan))))
    extra = dict(**extra0, band_turn1mm_p99_deg=float(np.percentile(turn[band], 99)), band_turn1mm_max_deg=float(turn[band].max()),
                 ramp_end_turn1mm_max_deg=float(turn[rampz].max()),
                 band_p99_deg=float(np.percentile(ang[band], 99)), band_max_deg=float(ang[band].max()),
                 ramp_end_p99_deg=float(np.percentile(ang[rampz], 99)), ramp_end_max_deg=float(ang[rampz].max()))
    return dict(**extra,bowl_p99_deg=float(np.percentile(vs_, 99)), bowl_p999_deg=float(np.percentile(vs_, 99.9)),
                bowl_share_over_3deg=float((vs_ > 3).mean()),
                inside_p99_deg=float(np.percentile(vi, 99)), inside_p999_deg=float(np.percentile(vi, 99.9)),
                inside_share_over_5deg=float((vi > 5).mean()), rim_p99_deg=float(np.percentile(vr, 99)), rim_max_deg=float(vr.max()))


if __name__ == "__main__":
    path = G / "metrics_inside.json"
    allm = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
    for t in sys.argv[1:]:
        m = measure(t)
        if m:
            allm[t] = m
            print(t, json.dumps({k: round(v, 3) for k, v in m.items()}))
    path.write_text(json.dumps(allm, indent=1), encoding="utf-8")
