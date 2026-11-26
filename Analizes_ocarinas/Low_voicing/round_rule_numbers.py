"""Round bowl run: the numbers that would define a bowl as a rule, for the owner's move into the kernel's voicing record and the
add-on's window cut (system Python). Reads the trial's record (its cutter's settings) and the finished body's height grid
(night_grids/P4_<trial>.npz, 0.1 mm, voicing frame: xw from the windway exit along the jet, y across, z out from the window's
inner plane; the rule's outer face is z = 4).

    python Analizes_ocarinas/Low_voicing/round_rule_numbers.py s3-xI1 [...]   -> night_grids/rule_numbers.json and a printout
"""
import json
import pathlib
import sys

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
G = HERE / "night_grids"


def heights(trial):
    g = np.load(G / f"P4_{trial}.npz")
    xw, y, Z = g["xw"], g["y"], g["z"]

    def at(x, yy):
        return float(Z[np.argmin(np.abs(y - yy)), np.argmin(np.abs(xw - x))])

    return at, float(g["L"])


def main(names):
    out = json.loads((G / "rule_numbers.json").read_text(encoding="utf-8")) if (G / "rule_numbers.json").exists() else {}
    bare, _ = heights("s3-oS1")
    for t in names:
        r = json.loads((HERE / "trials_s3" / f"P4_{t}.json").read_text(encoding="utf-8"))
        nc = r["night"]["cut"]
        rc = nc["cfg"]["rays"]
        at, L = heights(t)
        c = 0.5 * L
        a, b, xc = float(rc["a"]), float(rc["b"]), float(rc["xc"])
        rec = dict(
            window=dict(kind="round window, soft length, tip radius 1.0", length_mm=L, width_mm=9.048, area_mm2=r["window_area_mm2"],
                        voicing_hash=r["voicing_hash"], walls="straight (a prism of the outline), not the rule's flared cut",
                        hole_round_mm=rc.get("hole_round", 0.4), hole_round_in_lip_zone_mm=rc.get("rb_min", 0.03)),
            in_the_voicing_frame=dict(
                outline=dict(shape="ellipse" if float(rc.get("n", 2.0)) == 2.0 else f"superellipse n {rc.get('n')}",
                             along_jet_from_mm=xc - a, along_jet_to_mm=xc + a, across_half_mm=b,
                             top_above_upper_edge_mm=a - xc, beyond_lip_mm=xc + a - L,
                             window_centre_share_from_neck_end=(c - (xc - a)) / (2 * a)),
                depth_profile=dict(prof=rc.get("prof"), D_mm=rc.get("D"), p=rc.get("p"), rolled_rim_mm=rc.get("rim_w") if rc.get("prof") == "shoulder" else None,
                                   k_rim_mm=rc.get("k_rim"), hole_z_mm=rc.get("hole_z"), hole_slope=rc.get("hole_slope"),
                                   measured_from="the outside smoothed 2.5 mm (rays from the window's centre, rho 0 there, 1 at the rim)"),
                ramp=dict(angle_deg=r["labium_angle_deg"], edge_mm=r["labium_edge_mm"], held_on_middle_line_from_lip_mm=[0.0, rc.get("s_end", 4.5)],
                          across=f"level across (v_tip {rc.get('v_tip', False)}); plane within {rc.get('core_in', 1.0)} mm of the middle line, "
                                 f"the labium floor in full from {rc.get('core_out', 1.0)} mm",
                          bell_across_mm=rc.get("sig_y", 3.5), fade_upstream_mm=rc.get("s_up", 3.0), fade_downstream_mm=rc.get("s_dn", 5.0),
                          labium_floor=f"never thinner than both the rule's own labium and {rc.get('labium_min', 1.4)} mm beside the core"),
                floors=dict(beside_window_mm=rc.get("under_near"), within_mm_of_window=rc.get("near_r"), elsewhere_mm=rc.get("under"),
                            over_windway_roof_mm=rc.get("roof", 1.6)),
                hole_rim_z_mm=nc["hole_rim_z_mm"], plastic_beside_window_mm=nc["plastic_under_bowl_least_mm"]),
            follows_the_body=dict(
                rim_and_shoulder="ends on the outside (smoothed 0.4 mm) with no jump of slope; beyond it the cutter rises 0.03 d^2",
                base_surface="the outside smoothed 2.5 mm: the bowl's depth is counted from it, so the outer half of the bowl follows the body",
                skin_at_rim_mm=dict(neck_end=at(xc - a + 0.3, 0.0), far_end=at(xc + a - 0.3, 0.0), sides=at(c, b - 0.3))),
            stations_z_mm=dict(
                along_middle_line={f"{x:+.1f}": at(x, 0.0) for x in (-1.5, 9.39, 10.89, 12.89, 15.0, 17.0, 19.0)},
                across_at_window_centre={f"{yy:.1f}": at(c, yy) for yy in (5.0, 6.0, 8.0, 10.0, 12.0)},
                bare_body_across_at_window_centre={f"{yy:.1f}": bare(c, yy) for yy in (5.0, 6.0, 8.0, 10.0, 12.0)}),
            checks_failed=r.get("unexpected") or [],
        )
        sk = (r["night"].get("skin") or {})
        for k in ("crest", "pad"):
            if sk.get(k):
                rec["follows_the_body"][k] = {kk: sk[k].get(kk) for kk in ("h", "w", "off", "neck_fade")}
        out[t] = rec
        print(t, json.dumps(rec, indent=1, default=float)[:3000])
    (G / "rule_numbers.json").write_text(json.dumps(out, indent=1, default=float), encoding="utf-8")


if __name__ == "__main__":
    main(sys.argv[1:])
