# Scratch diagnostic: how much built capped air lies inside the V0 cap box k1 (it should be ~0: k1 is the window's side).
import sys
import numpy as np
ROOT = "/Volumes/Projects_SS/Parametric_alto_C_Ocarina"
sys.path.insert(0, ROOT)
from ocarina_addon import body as B, meshutil, presets
COMMON = dict(windway_length_mm=50.0, neck_side_wall_mm=2.5, neck_base_width_mm=38.0, neck_width_exponent=1.5, neck_cover_mm=3.3,
              neck_floor_mm=3.3, neck_base_depth_mm=26.0, neck_depth_exponent=1.5, neck_tilt_deg=0.0)
for pw in (None, 2.0, 1.6):
    preset = dict(presets.get_preset("P4-bowl"), **COMMON)
    if pw is not None:
        preset["thumb_patch_wall_mm"] = pw
    b = B.build_body(preset, 80.0, run_checks=False, cavity_mode_step=False, verbose=False)
    k1, k2 = B.cap_boxes(b.voicing, b.sizing.voicing)
    air = b.air_capped
    V = air[0]; lo, hi = V.min(axis=0) - 1.0, V.max(axis=0) + 1.0
    I = np.eye(3)
    def vol(inc, exc=()):
        return meshutil.column_volume(inc, list(exc), (0, 0, 0), I[0], I[1], I[2], (lo[0], hi[0], lo[1], hi[1]), 0.25) / 1000.0
    in_k1, in_k2 = vol([air, k1]), vol([air, k2])
    meas = B.measure_capped_air_cm3(b.envelope, b.solid, b.voicing, b.sizing.voicing)
    # where the air inside k1 is: the points of the air mesh inside k1, nearest thumb hole
    tree = meshutil.bvh(*k1)
    inside = np.array([meshutil.inside(tree, p) for p in V[::3]])
    pts = V[::3][inside]
    thumbs = {h.name: np.asarray(h.centre) for h in b.layout.holes if h.deck == "bottom"}
    near = {n: int((np.linalg.norm(pts - c, axis=1) < 16.0).sum()) for n, c in thumbs.items()}
    print(f"PROBE patch={pw}: air mesh {meshutil.volume(*air)/1000:.4f} cm3, STL measure {meas:.4f}, air inside k1 {in_k1:.4f}, "
          f"inside k2 {in_k2:.4f}; air-mesh points inside k1: {len(pts)} (within 16 mm of {near})", flush=True)
