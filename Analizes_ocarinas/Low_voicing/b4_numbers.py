"""Round bowl, B4 refined: the numbers that define a trial's bowl (system Python). The cutter's settings from the trial's record,
what they gave (cutter record), and the finished body's heights at fixed stations (night_grids/P4_<trial>.npz, 0.1 mm, voicing
frame: xw from the windway exit along the jet, y across, z out from the window's inner plane; the rule's outer face is z = 4),
beside the bare round-window body s3-oS1 and s3-xB4.

    python Analizes_ocarinas/Low_voicing/b4_numbers.py s3-yH2 [...]   -> night_grids/b4_numbers.json and a printout
"""
import json
import pathlib
import sys

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
G = HERE / "night_grids"
ALONG = (0.5, 2.0, 4.0, 6.0, 8.0, 10.0, 12.0, 14.0)            # mm beyond the lip, middle line
ACROSS = (5.0, 6.0, 8.0, 10.0, 12.0, 14.0, 16.0)               # mm from the middle line at the window's centre (both sides averaged)
ABOVE = (-0.5, -1.0, -2.0, -3.0)                               # xw above the upper edge, middle line


def grid(t):
    g = np.load(G / f"P4_{t}.npz")
    xw, y, Z, L = g["xw"], g["y"], g["z"], float(g["L"])

    def at(x, yy):
        return float(Z[np.argmin(np.abs(y - yy)), np.argmin(np.abs(xw - x))])
    return at, L


def numbers(t):
    r = json.loads((HERE / "trials_s3" / f"P4_{t}.json").read_text(encoding="utf-8"))
    c = r["night"]["cut"]
    at, L = grid(t)
    xc_w = 0.5 * L
    h = dict(
        along_beyond_lip={f"{d:g}": round(at(L + d, 0.0), 3) for d in ALONG},
        across_at_window_centre={f"{d:g}": round(0.5 * (at(xc_w, d) + at(xc_w, -d)), 3) for d in ACROSS},
        above_upper_edge={f"{d:g}": round(at(d, 0.0), 3) for d in ABOVE},
    )
    bw = c["cfg"]["bowl"]
    return dict(trial=t, what=r["what"], settings=dict(bw, eps=c["cfg"].get("eps"), subdivide=c["cfg"].get("subdivide")),
                skin=r["night"].get("skin", {}).get("cfg"), crest=r["night"].get("skin", {}).get("crest"),
                outline=dict(xw=c["rim_extent_xw_mm"], y=c["rim_extent_y_mm"]), hole_xw=c["hole_extent_xw_mm"], hole_y=c["hole_extent_y_mm"],
                edge_z=c["edge_z_mm"], kept_exactly_z=c["z_kept_exactly_mm"], roundover_start_z=c.get("roundover_start_z_mm"),
                depth=c["bowl_depth_most_mm"], under=c["plastic_under_bowl_least_mm"], roof=c["roof_plastic_least_mm"],
                flow=c.get("flow"), cutter_mm3=c["cutter_volume_mm3"], plastic_cm3=r["plastic_cm3"], heights=h,
                hash=r["voicing_hash"], unexpected=r["unexpected"], labium=(r["labium_angle_deg"], r["labium_edge_mm"]))


if __name__ == "__main__":
    out = json.loads((G / "b4_numbers.json").read_text(encoding="utf-8")) if (G / "b4_numbers.json").exists() else {}
    names = sys.argv[1:]
    for t in ["s3-oS1", "s3-xB4"] + names:
        at, L = grid(t)
        print(f"{t:8s} along beyond the lip " + " ".join(f"{d:g}:{at(L + d, 0):.2f}" for d in ALONG)
              + " | across at the centre " + " ".join(f"{d:g}:{0.5 * (at(0.5 * L, d) + at(0.5 * L, -d)):.2f}" for d in ACROSS)
              + " | above the edge " + " ".join(f"{d:g}:{at(d, 0):.2f}" for d in ABOVE))
    for t in names:
        out[t] = numbers(t)
    (G / "b4_numbers.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
