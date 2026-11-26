"""Round bowl run: one line per trial from trials_s3/P4_<trial>.json (system Python).

    python Analizes_ocarinas/Low_voicing/round_table.py s3-xA1 s3-xB1 ...   [--md]   (--md: a Markdown table)
"""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent


def row(name):
    p = HERE / "trials_s3" / f"P4_{name}.json"
    if not p.exists():
        return dict(trial=name, missing=True)
    r = json.loads(p.read_text(encoding="utf-8"))
    nc = (r.get("night") or {}).get("cut") or {}
    sk = (r.get("night") or {}).get("skin") or {}
    out = dict(trial=name, hash=r["voicing_hash"], fail=",".join(r.get("unexpected") or []) or "-",
               lab=round(r["labium_angle_deg"], 2), edge=round(r["labium_edge_mm"], 3), area=round(r["window_area_mm2"], 2),
               air=round(r["capped_air_cm3"], 2), plastic=round(r["plastic_cm3"], 2),
               keep=r["checks"].get("voicing_keepouts", {}).get("status"), vcap=r["checks"].get("volume_capped_air", {}).get("status"),
               mode=nc.get("mode"))
    if nc.get("mode") == "bowl":
        ez = nc["edge_z_mm"]
        out.update(edge_z=f"{ez['least']:.2f}-{ez['most']:.2f}", depth=round(nc["bowl_depth_most_mm"], 2),
                   under=round(nc["plastic_under_bowl_least_mm"] or 0, 2), roof=round(nc.get("roof_plastic_least_mm") or 0, 2),
                   kept=round(nc.get("z_kept_exactly_mm", 0), 2))
    elif nc.get("mode") in ("prism_bowl", "rays"):
        hz = nc.get("hole_rim_z_mm") or {}
        out.update(rim_z=f"{hz.get('least', 0):.2f}/{hz.get('back', 0) or 0:.2f}", depth=round(nc.get("bowl_depth_most_mm", 0), 2),
                   beside=round(nc.get("plastic_under_bowl_least_mm", 0), 2), roof=round(nc.get("roof_plastic_least_mm") or 0, 2),
                   thin=nc.get("thinner_than_rule_and_1p32_mm2"))
    if sk.get("rdish"):
        out["skin"] = sk["rdish"]
    th = r.get("thumbs") or {}
    out["thumbs"] = "/".join(f"{(th.get(k) or {}).get('to_window_mm', 0):.1f}" for k in ("L_thumb", "R_thumb"))
    return out


if __name__ == "__main__":
    names = [a for a in sys.argv[1:] if not a.startswith("--")]
    for n in names:
        print(json.dumps(row(n), default=str))
