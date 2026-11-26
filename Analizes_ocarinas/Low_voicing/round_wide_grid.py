"""Round bowl run: the outside's height over a wide grid of the window face (both thumb holes in it), from a trial's STL in its
voicing frame (Blender). The pictures' grid (night_grids/P4_<trial>.npz) spans only 26 mm either side and cuts the right thumb
hole off.

    blender -b --factory-startup --python Analizes_ocarinas/Low_voicing/round_wide_grid.py -- s3-oS1 [s3-xK1 ...]
        -> night_grids/wide_<trial>.npz (xw, y, z; NaN where a ray misses; 0.2 mm)
"""
import pathlib
import sys

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent.parent))
from mathutils import Vector  # noqa: E402

import round_views  # noqa: E402
from ocarina_addon import meshutil  # noqa: E402

for name in sys.argv[sys.argv.index("--") + 1:]:
    bid = f"P4-80-{name}"
    V, F = round_views.read_stl(HERE.parent.parent / "addon_out" / bid / f"{bid}.stl")
    g = np.load(HERE / "night_grids" / f"P4_{name}.npz")
    o, fx, fy, fz = (np.asarray(a, float) for a in g["frame"])
    L = float(g["L"])
    tree = meshutil.bvh(V, F)
    xs = np.round(np.arange(-14.0, 40.0 + 1e-9, 0.2), 3)
    ys = np.round(np.arange(-44.0, 44.0 + 1e-9, 0.2), 3)
    Z = np.full((len(ys), len(xs)), np.nan)
    d = Vector(tuple(-fz))
    for j, yy in enumerate(ys):
        base = o + yy * fy + 40.0 * fz
        for i, xw in enumerate(xs):
            loc, nrm, idx, dist = tree.ray_cast(Vector(tuple(base + (xw - L) * fx)), d, 90.0)
            if loc is not None:
                Z[j, i] = 40.0 - dist
    np.savez_compressed(HERE / "night_grids" / f"wide_{name}.npz", xw=xs, y=ys, z=Z, L=L, wall=float(g["wall"]))
    print("wrote wide grid", name, flush=True)
