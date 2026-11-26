"""Round bowl, B4 refined: a trial's record against s3-xB4's (system Python). Prints the numbers that define the body, the cutter
and the checks side by side, and the difference.

    python Analizes_ocarinas/Low_voicing/b4_compare.py s3-yA1 [s3-yB1 ...]      (against s3-xB4)
    python Analizes_ocarinas/Low_voicing/b4_compare.py --ref s3-yA1 s3-yB1 ...
"""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent


def rec(t):
    return json.loads((HERE / "trials_s3" / f"P4_{t}.json").read_text(encoding="utf-8"))


def nums(r):
    c = ((r.get("night") or {}).get("cut") or {})
    th = r.get("thumbs") or {}
    h = r.get("holes") or {}
    return {
        "plastic_cm3": r.get("plastic_cm3"),
        "capped_air_cm3": r.get("capped_air_cm3"),
        "cavity_mode_ratio": (r.get("cavity_mode") or {}).get("ratio"),
        "window_area_mm2": r.get("window_area_mm2"),
        "labium_angle_deg": r.get("labium_angle_deg"),
        "labium_edge_mm": r.get("labium_edge_mm"),
        "flare_steepest_deg": r.get("flare_steepest_deg"),
        "voicing_hash": r.get("voicing_hash"),
        "cutter_volume_mm3": c.get("cutter_volume_mm3"),
        "cutter_triangles": c.get("cutter_triangles"),
        "z_kept_exactly_mm": c.get("z_kept_exactly_mm"),
        "hole_xw": c.get("hole_extent_xw_mm"),
        "hole_y": c.get("hole_extent_y_mm"),
        "edge_z": c.get("edge_z_mm"),
        "depth_mm": c.get("bowl_depth_most_mm"),
        "under_mm": c.get("plastic_under_bowl_least_mm"),
        "roof_mm": c.get("roof_plastic_least_mm"),
        "ramp_rule_kept_mm": c.get("ramp_rule_kept_mm"),
        "ramp_kept_mm": c.get("ramp_kept_mm"),
        "L_thumb_wall": (h.get("L_thumb") or {}).get("wall_mm"),
        "R_thumb_wall": (h.get("R_thumb") or {}).get("wall_mm"),
        "L_thumb_d": (h.get("L_thumb") or {}).get("d_mm"),
        "R_thumb_d": (h.get("R_thumb") or {}).get("d_mm"),
        "L_rim_plastic": (th.get("L_thumb") or {}).get("plastic_on_skin_at_rim_mm"),
        "R_rim_plastic": (th.get("R_thumb") or {}).get("plastic_on_skin_at_rim_mm"),
        "unexpected": r.get("unexpected"),
        "warnings": r.get("warnings"),
        "seconds": r.get("seconds"),
        "build_failed": r.get("build_failed"),
    }


def fmt(v):
    if isinstance(v, float):
        return f"{v:.4f}"
    if isinstance(v, dict):
        return "{" + ", ".join(f"{k}: {fmt(x)}" for k, x in v.items()) + "}"
    if isinstance(v, list):
        return "[" + ", ".join(fmt(x) for x in v) + "]"
    return str(v)


if __name__ == "__main__":
    args = sys.argv[1:]
    ref = "s3-xB4"
    if "--ref" in args:
        i = args.index("--ref")
        ref = args[i + 1]
        del args[i:i + 2]
    R = nums(rec(ref))
    for t in args:
        N = nums(rec(t))
        print(f"== {t} against {ref}")
        for k in R:
            a, b = R[k], N[k]
            d = ""
            if isinstance(a, float) and isinstance(b, float):
                d = f"   diff {b - a:+.4f}"
            same = "" if a == b else "  *"
            print(f"  {k:20s} {fmt(a):>44s}  |  {fmt(b):<44s}{d}{same}")
