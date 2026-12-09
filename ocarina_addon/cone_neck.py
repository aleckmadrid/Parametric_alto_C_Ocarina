"""The low-poly cone neck and its collar (owner's demos of 2026-12-05).

The neck is a cone of 32-point rings from a base ring at the windway's exit to a flat, chamfered mouth face, with every
ring creased under a subdivision modifier: the owner moves or scales a ring and the surface follows. It leans sideways
with the voicing (preset key port_yaw_deg): the pipe runs along the cone's axis.

The collar is a second, thicker cone around part of the neck, printed as a part of its own that slides on and is
glued. It is never part of the body: the neck alone encloses the pipe. Its lower rim is flat, or fitted (it follows
the body's surface and ends just inside it).
"""
from __future__ import annotations

import bpy
import numpy as np
from mathutils import Matrix

from . import meshutil, voicing_geo

BASE_MM = (46.0, 25.7)         # the base ring, width x depth (the owner's first demo, at 75 cm3)
POINTS = 32
SUBSURF_LEVELS = 2
# The mouth end: the rules' plastic beside and over the pipe (2.5 and 2.2 mm: 13.5 x 7.4 mm) is the flat face that is
# left after the chamfer, so the chamfer never thins the wall around the pipe (owner, 2026-12-05).
TOP_SIDE_WALL_MM = voicing_geo.NECK_SIDE_WALL_DEFAULT_MM
TOP_COVER_MM = voicing_geo.CONE_COVER_MM
NECK_BEVEL_MM = 1.0
OVERSHOOT_MM = 3.0             # preset key windway_overshoot_mm of a body with this neck: the pipe is cut this far past its end
MOUTH_PAST_MM = 0.4            # the tilted mouth face clears the pipe's end by this (the inlet is measured 0.3 mm inside it)
EXIT_COVER_MM = voicing_geo.CONE_COVER_EXIT_MM     # plastic over the pipe's roof at the exit, as the cone neck of the rules
# The collar. Lengths are along the neck from its base ring.
COLLAR_START_MM = 10.0         # the flat lower rim (and the highest a fitted rim goes)
COLLAR_HEIGHT_MM = 20.0        # from there to the upper rim
COLLAR_THICKNESS_MM = 2.0      # its wall (owner, 2026-12-06, from the 0.8-2.5 mm comparison)
COLLAR_CLEARANCE_MM = 0.2      # between its bore and the neck, all round
COLLAR_BEVEL_MM = 0.6          # chamfer of its outer edges
COLLAR_SINK_MM = 0.6           # a fitted rim ends this far inside the body (the body is cut out of the piece)
COLLAR_BOWL_CLEAR_MM = 0.5     # a fitted rim stays this far outside the bowl's rim
COLLAR_FIT_SMOOTH = 2          # passes of smoothing of the fitted rim along the ring
# The cap groove (2026-12-09): a shallow round groove round the neck 1 mm below the mouth end's chamfer, for the bead of a
# snap-on part (the pressure cap of tools/prototype_mouth_cap.py; owner's reference "captured TPU seal"). The lips reach
# it when the instrument is played without the part. Off unless Cone.neck is asked for it.
CAP_GROOVE_FROM_FACE_MM = 4.4  # from the mouth face (the cone's sharp top) down to the groove's lower edge
# Its section, (mm along the neck from its lower edge, depth): an arc of 2.2 mm radius, 2.4 mm wide and 0.35 mm deep. Its
# sides are 27 degrees at the edge: steeper, and a soft bead would lock in it.
CAP_GROOVE_PROFILE_MM = ((0.0, 0.0), (0.4, 0.20), (0.8, 0.31), (1.2, 0.35), (1.6, 0.31), (2.0, 0.20), (2.4, 0.0))
RIMS = ("cut", "above", "blend")   # a fitted collar's lower rim, see collar_rings
RIM_GAP_MM = 0.25
RIM_FLARE_MM = 2.5


def cone_rings(base, base_mm=BASE_MM, base_shift=0.0):
    """The cone as its rings [(mm along the axis, half width, half depth)], the base ring and the sharp top ring, and its
    placing (the base ring's centre, the width axis, the depth axis, the cone's axis) in body coordinates.

    A straight cone (owner's example 'CONE NECK', 2026-12-05): the rings are centred on one axis and square to it, so
    one differs from another by its size only, and the cone is tilted as a whole. The axis runs from the base ring's
    centre (its crown EXIT_COVER_MM over the pipe's roof at the exit) to the pipe's centre at the mouth end. The sharp
    top is the mouth end without its chamfer."""
    v, vs = base.sizing.voicing, base.voicing
    L, Lw, a = v.window_length_mm, v.windway_length_mm, 0.5 * v.window_width_mm
    zc = voicing_geo.windway_centre_z(v)
    roof = zc + voicing_geo.windway_half_height(v, 0.0) + EXIT_COVER_MM
    width, depth = base_mm
    low = np.array([-L, float(base_shift), roof - 0.5 * depth])
    hw, hd, past = a + TOP_SIDE_WALL_MM + NECK_BEVEL_MM, voicing_geo.windway_half_height(v, -Lw) + TOP_COVER_MM + NECK_BEVEL_MM, 0.0
    for _ in range(3):
        P = meshutil.frame_points(np.array([low, [-Lw - past - L, 0.0, zc], low + (0.0, 1.0, 0.0), low - (1.0, 0.0, 0.0)]), *vs.windway_frame())
        k = P[1] - P[0]
        length = float(np.linalg.norm(k))
        k /= length
        i = P[2] - P[0] - ((P[2] - P[0]) @ k) * k
        i /= np.linalg.norm(i)
        j, pipe = np.cross(k, i), P[3] - P[0]
        # The mouth face is square to the cone, not to the pipe. It is larger by 1 / cos of the angle between them, so the
        # plastic around the pipe's opening is still the rules'. Over the pipe's opening it lies between MOUTH_PAST_MM and
        # the cutter's overshoot past the pipe's end: the pipe is nowhere shorter than the voicing record's, and open.
        grow = 1.0 / float(k @ pipe)
        slant = a * abs(float(i @ pipe)) + voicing_geo.windway_half_height(v, -Lw) * abs(float(j @ pipe))
        past = MOUTH_PAST_MM + slant
    overshoot = float(base.state["preset"].get("windway_overshoot_mm") or voicing_geo.WINDWAY_OVERSHOOT_MM)
    if past + slant > overshoot - 0.05:
        raise ValueError(f"the cone is tilted too far against the pipe: its mouth face would slant {2 * slant:.2f} mm over the pipe's "
                         f"opening, and the pipe is cut only {overshoot:g} mm past its end. Make the base ring less deep or shift it less")
    return [(0.0, 0.5 * width, 0.5 * depth), (length, hw * grow, hd * grow)], (P[0], i, j, k)


def ring_points(ring, placing, proud=0.0):
    """One ring (mm along the axis, half width, half depth) in body coordinates, `proud` larger all round."""
    t, A, D = ring
    centre, i, j, k = placing
    phi = np.linspace(0.0, 2.0 * np.pi, POINTS, endpoint=False)
    # The subdivided surface runs inside its creased ring of points, at (2 + cos(2 pi / n)) / 3 of the radius: the ring is
    # drawn that much larger, so the finished part has the sizes asked for.
    cage = 3.0 / (2.0 + np.cos(2.0 * np.pi / POINTS))
    return centre + t * k + np.outer(cage * (A + proud) * np.cos(phi), i) + np.outer(cage * (D + proud) * np.sin(phi), j)


class Cone:
    """The cone's lines: point i of the base ring to point i of the sharp top ring. at(s, proud): the points s mm along
    the axis from the base ring (one length, or one per line), `proud` off the cone."""

    def __init__(self, rings, placing):
        self.rings, self.placing = rings, placing
        self.length = float(rings[1][0])

    def at(self, s, proud=0.0):
        low, high = ring_points(self.rings[0], self.placing, proud), ring_points(self.rings[1], self.placing, proud)
        return low + (np.broadcast_to(np.asarray(s, float), (POINTS,)) / self.length)[:, None] * (high - low)

    def neck(self, groove_at=None):
        """The neck's rings: base, the chamfer's shoulder, the flat mouth face.
        groove_at: mm from the base ring to the lower edge of a cap groove (cap_groove_at), a ring for each point of its section."""
        groove = [] if groove_at is None else [self.at(groove_at + x, -depth) for x, depth in CAP_GROOVE_PROFILE_MM]
        if NECK_BEVEL_MM <= 0:
            return [self.at(0.0), *groove, self.at(self.length)]
        return [self.at(0.0), *groove, self.at(self.length - NECK_BEVEL_MM), self.at(self.length, -NECK_BEVEL_MM)]

    def leaves_body(self, shell, proud=0.0):
        """Along each line (`proud` off the cone): how far (mm along the axis, as at() counts) it is still inside the shell."""
        low, high = self.at(0.0, proud), self.at(self.length, proud)
        tree, inside = meshutil.bvh(*shell), []
        for p, q in zip(low, high):
            length = float(np.linalg.norm(q - p))
            hits = meshutil.ray_hits(tree, p, (q - p) / length, length)
            inside.append(hits[-1][0] * self.length / length if hits else 0.0)
        return np.array(inside)


def frustum_object(name, rings, collection, placing=None, soft=()):
    """A stack of rings as an object the owner can edit: n-gon ends, every ring creased (but those numbered in `soft`,
    which the subdivision rounds), a subdivision modifier.
    placing (a Cone's): the object's own axes are the cone's, Z along it, so a ring is scaled or slid in local
    coordinates and the whole cone is tilted by rotating the object."""
    n, k = POINTS, len(rings)
    points, world = np.vstack(rings), None
    if placing is not None:
        turn, origin = np.column_stack(placing[1:]), points.mean(axis=0)
        points = (points - origin) @ turn
        world = Matrix.Translation(origin.tolist()) @ Matrix(turn.tolist()).to_4x4()
    faces = [list(range(n))[::-1], list(range((k - 1) * n, k * n))]
    faces += [[j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i] for j in range(k - 1) for i in range(n)]
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(points.tolist(), [], faces)
    crease = mesh.attributes.new("crease_edge", "FLOAT", "EDGE")
    for edge in mesh.edges:
        crease.data[edge.index].value = float(edge.vertices[0] // n == edge.vertices[1] // n and edge.vertices[0] // n not in soft)
    ob = bpy.data.objects.new(name, mesh)
    collection.objects.link(ob)
    if world is not None:
        ob.matrix_world = world
    ob.modifiers.new("Subdivision", "SUBSURF").levels = SUBSURF_LEVELS
    ob.modifiers[0].render_levels = meshutil.FINISH_SUBSURF_LEVELS
    V, F, _ = meshutil.evaluated_arrays(ob, meshutil.FINISH_SUBSURF_LEVELS)     # the finished part's mesh
    if meshutil.volume(V, F) < 0:
        mesh.flip_normals()
        V, F, _ = meshutil.evaluated_arrays(ob, meshutil.FINISH_SUBSURF_LEVELS)
    return ob, (V, F)


def bowl_keep_out(base):
    """For a "bowl" window: a function of points (body coordinates) that tells which lie over the bowl, its outline and the
    rim around it, seen along the window's normal. None for another window cut."""
    v = base.sizing.voicing
    if v.window_cut != "bowl":
        return None
    o, fx, fy = (np.asarray(x, float) for x in base.voicing.frame[:3])
    reach = float(v.bowl_rim_out_mm) + COLLAR_BOWL_CLEAR_MM

    def over(points):
        d = np.asarray(points, float) - o
        return ((d @ fx + v.window_length_mm - v.bowl_centre_xw_mm) / (v.bowl_half_length_mm + reach)) ** 2 + (d @ fy / (v.bowl_half_width_mm + reach)) ** 2 < 1.0
    return over


def collar_upper_rim(cone, start=COLLAR_START_MM, height=COLLAR_HEIGHT_MM):
    """mm from the base ring to the collar's upper rim: it stops short of the mouth end's chamfer."""
    return min(start + height, cone.length - NECK_BEVEL_MM - 2.0)


def cap_groove_at(cone):
    """mm from the base ring to the cap groove's lower edge."""
    return cone.length - CAP_GROOVE_FROM_FACE_MM


def collar_rings(cone, inside, start=COLLAR_START_MM, height=COLLAR_HEIGHT_MM, fitted=True, thickness=COLLAR_THICKNESS_MM,
                 bevel=COLLAR_BEVEL_MM, keep_out=None, rim="above", shell=None):
    """The collar's outside as a stack of rings (body coordinates) and a record. inside: Cone.leaves_body's distances.
    keep_out (bowl_keep_out): a fitted rim stops short of the bowl instead of being cut by it (owner, 2026-12-05).
    rim, for a fitted collar (the three trials of 2026-12-06; "above" and "blend" need the shell):
      "cut"    the rim is sunk into the body and cut off by it: a flat edge without a bevel ("trim": bevel_cut_edge after);
      "above"  the rim follows the body RIM_GAP_MM above it and keeps its bevel ring (the owner's choice, 2026-12-06);
      "blend"  the rim flares RIM_FLARE_MM outward into the body, the ring above it left soft."""
    if rim not in RIMS:
        raise ValueError(f"rim {rim!r}: one of {RIMS}")
    above, flare = fitted and rim == "above", RIM_FLARE_MM if fitted and rim == "blend" else 0.0
    proud = COLLAR_CLEARANCE_MM + thickness
    bevel = min(bevel, 0.6 * thickness)
    top = collar_upper_rim(cone, start, height)
    if top - start < 2.0 * bevel + 1.0:
        raise ValueError(f"the collar would be {top - start:.1f} mm high: start it lower or make the neck longer")
    s = np.full(POINTS, float(start))
    if fitted:
        if above:      # the body's highest point under the rim's width
            s = np.clip(np.max([cone.leaves_body(shell, x) for x in (COLLAR_CLEARANCE_MM, proud - bevel, proud)], axis=0) + RIM_GAP_MM, 0.0, start)
        else:
            s = np.clip((cone.leaves_body(shell, proud + flare) if flare else inside) - COLLAR_SINK_MM, 0.0, start)
        for _ in range(COLLAR_FIT_SMOOTH):       # only ever one way: the rim stays out of the body, or in it
            s = (np.maximum if above else np.minimum)(s, 0.25 * (np.roll(s, 1) + 2.0 * s + np.roll(s, -1)))
        if keep_out is not None:
            for _ in range(int(start / 0.25) + 1):
                over = keep_out(cone.at(s, proud + flare)) & (s < start)
                if not over.any():
                    break
                s = np.where(over, np.minimum(s + 0.25, start), s)
            for _ in range(COLLAR_FIT_SMOOTH):
                s = np.maximum(s, 0.25 * (np.roll(s, 1) + 2.0 * s + np.roll(s, -1)))  # here only ever up: the rim stays off the bowl
    soft = [1] if flare else []
    if flare:
        rings = [cone.at(s, proud + flare), cone.at(s + 1.5 * flare, proud)]
    else:
        rings = [cone.at(s, proud)] if (fitted and not above) or bevel <= 0 else [cone.at(s, proud - bevel), cone.at(s + bevel, proud)]
    rings += [cone.at(top, proud)] if bevel <= 0 else [cone.at(top - bevel, proud), cone.at(top, proud - bevel)]
    return rings, dict(fitted=bool(fitted), rim=rim, soft_rings=soft, thickness_mm=thickness, clearance_mm=COLLAR_CLEARANCE_MM, bevel_mm=bevel,
                       upper_rim_mm=float(top), lower_rim_mm=[float(s.min()), float(s.max())], height_mm=float(top - start))


def collar_piece(outside, neck, shell, window=None, clearance=COLLAR_CLEARANCE_MM):
    """The printed collar: its outside with the neck (grown by the clearance) and the body cut out; the window's cutter
    too when it is given (not a bowl's: the rim stops short of a bowl, see collar_rings).
    It is a part of its own (slid on and glued): the neck alone must enclose the pipe."""
    V, F = np.asarray(neck[0], float), neck[1]
    piece = outside
    for tool in ((V + clearance * meshutil.vertex_normals(V, F), F), shell, window):
        if tool is not None:
            piece = meshutil.boolean(piece, tool, "DIFFERENCE")[:2]
    rep = meshutil.manifold_report(*piece)
    return piece, dict(volume_cm3=meshutil.volume(*piece) / 1000.0, closed=bool(rep["manifold"]), pieces=int(rep["shells"]))


def bevel_cut_edge(piece, shell, outside, width=COLLAR_BEVEL_MM):
    """The "trim" rim: bevel the edge the body's cut left on a collar piece, between its outside and the cut face."""
    import bmesh
    from mathutils import Vector

    mesh = meshutil.mesh_from_arrays("collar_trim", *piece)
    bm = bmesh.new()
    bm.from_mesh(mesh)
    on_body, on_outside = meshutil.bvh(*shell), meshutil.bvh(*outside)

    def lies_on(face, tree):
        return tree.find_nearest(Vector(face.calc_center_median()))[3] < 2e-2

    edges = [e for e in bm.edges if len(e.link_faces) == 2 and any(
        lies_on(a, on_body) and lies_on(b, on_outside) and not lies_on(b, on_body) for a, b in (tuple(e.link_faces), tuple(e.link_faces)[::-1]))]
    bmesh.ops.bevel(bm, geom=edges, offset=width, offset_type="OFFSET", segments=1, profile=0.5, affect="EDGES", clamp_overlap=True)
    bmesh.ops.triangulate(bm, faces=bm.faces)
    bm.to_mesh(mesh)
    bm.free()
    V, F = meshutil.arrays_from_mesh(mesh)[:2]
    bpy.data.meshes.remove(mesh)
    rep = meshutil.manifold_report(V, F)
    return (V, F), dict(volume_cm3=meshutil.volume(V, F) / 1000.0, closed=bool(rep["manifold"]), pieces=int(rep["shells"]), bevelled_edges=len(edges))
