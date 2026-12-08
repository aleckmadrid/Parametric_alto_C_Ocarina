"""A hole's passage through the chamber sheet (docs/15 step 2b; 2026-12-08). A trial, code only: `sheet_passages`, hole
name -> settings, on a body with a sheet (chamber_sheet_mm). Any thumb or finger hole. Three kinds:
- "duct": a round duct wider than the hole (area_ratio times its area), wall wall_mm, from the hole's inner end through
  the sheet, length_mm along the axis; its wall joins the sheet. The ECAN3 Ocarina of Time's right thumb has this (a
  lens 21.4 x 16.7 mm, twice the hole, wall 0.7 to 0.9 mm; addon_checks/night-2026-12-08/ecan-tube-study/1a.md).
  Optional dip_mm (2026-12-08, docs/15 step 2f): the sheet is first brought down to dip_mm over the chamber wall round
  the hole, as "near" does, so a shorter duct reaches through it.
- "tube": the hole's own inward tube (hole_tubes_mm) through the sheet, the sheet joined round it. Only checked here:
  body.py builds the tube.
- "near": no passage; the sheet is brought down to gap_mm over the chamber wall round the hole (partitions.cut_sheet's
  dips). The other reading of the mesh, not on it.
A duct or a tube joined to the sheet adds one handle to the body (checks_geo's topology counts it). A passage changes
only holes and the chamber, not the window: it is not in the voicing hash.
"""
from __future__ import annotations

import math

import numpy as np

KINDS = dict(duct=dict(length_mm=None, area_ratio=2.0, wall_mm=0.9, dip_mm=None), tube={}, near=dict(gap_mm=4.0))
OPTIONAL = ("dip_mm",)        # may stay None
SEGMENTS = 96
ROOT_MM = 1.5               # the duct's wall runs at least this far outward past the hole's inner end (into the shell)


def specs_of(raw: dict | None, tubes: dict | None = None) -> dict:
    """hole -> settings with the defaults filled in. Raises ValueError for an unknown kind, key or a bad value."""
    out = {}
    for name, s in (raw or {}).items():
        s = dict(s)
        kind = s.pop("kind", None)
        if kind not in KINDS:
            raise ValueError(f"sheet_passages[{name}]: kind is one of {', '.join(KINDS)}")
        unknown = sorted(set(s) - set(KINDS[kind]))
        if unknown:
            raise ValueError(f"sheet_passages[{name}] ({kind}) does not know {', '.join(unknown)}")
        spec = dict(KINDS[kind], **s, kind=kind)
        nums = [k for k in KINDS[kind] if not (k in OPTIONAL and spec[k] is None)]
        if not all(spec[k] is not None and math.isfinite(float(spec[k])) and float(spec[k]) > 0.0 for k in nums):
            raise ValueError(f"sheet_passages[{name}]: {', '.join(nums)} must be positive")
        if kind == "duct" and float(spec["area_ratio"]) <= 1.0:
            raise ValueError(f"sheet_passages[{name}]: a duct is wider than its hole (area_ratio over 1)")
        has_tube = bool(tubes and float(tubes.get(name, 0.0)) > 0.0)
        if (kind == "tube") != has_tube:
            raise ValueError(f"sheet_passages[{name}]: a 'tube' passage needs hole_tubes_mm on the hole, and only it may have one")
        out[name] = spec
    return out


def dips_of(specs: dict) -> tuple:
    """(hole, gap mm) for each place the sheet is brought down: a "near" passage, or a duct with dip_mm."""
    return tuple((n, float(s["gap_mm"] if s["kind"] == "near" else s["dip_mm"])) for n, s in specs.items()
                 if s["kind"] == "near" or s.get("dip_mm") is not None)


def equivalent_tubes(specs: dict) -> dict:
    """hole -> the same-bore tube the kernel sizes a duct's hole with: the duct in series with the hole, as a tube of
    length length_mm / area_ratio (the duct's inertance, L / A_duct, at the hole's area).
    shortcut: the kernel has no duct model; a plain series inertance, no end corrections at the duct's two ends and no
    lens shape, and the duct's air stays in the chamber volume too (counted twice: 6.7 cm³, 10 % of V0, on the 22 mm duct
    of oot-floor-rthumb-tube-v638; verify-2b, 2026-12-08); replace when a print of the duct is measured."""
    return {n: float(s["length_mm"]) / float(s["area_ratio"]) for n, s in specs.items() if s["kind"] == "duct"}


def cut_passages(air_before, air, holes, specs: dict, tube_wall_mm: float = 0.0) -> tuple:
    """The air with each duct cut in (its wall taken out, the sheet inside it given back as air), and a record per hole
    (where the passage meets the sheet). air_before: the air before the sheet was cut; air: after. tube_wall_mm: the
    inward tubes' wall (a "tube" passage must clear the sheet at its outer radius)."""
    from . import meshutil                                              # here: specs_of is read outside Blender too
    from .bypass import inner_end
    by = {h.name: h for h in holes}
    tree, tree0 = meshutil.bvh(*air), meshutil.bvh(*air_before)
    rec = {}
    for name, s in specs.items():
        if name not in by:
            raise ValueError(f"sheet_passages: no hole {name} on this body")
        h = by[name]
        axis = np.asarray(h.axis, float)
        c = inner_end(tree0, h)
        hits = meshutil.ray_hits(tree, c - 0.5 * axis, -axis, 80.0)       # from inside the chamber: sheet's faces, then the roof
        crossing = [d + 0.5 for d, _, _ in hits]
        r = dict(kind=s["kind"], inner_end=c.tolist(), sheet_from_inner_end_mm=crossing[:2] if len(crossing) >= 3 else None)
        if s["kind"] == "near":
            if crossing:
                r["gap_from_inner_end_mm"] = crossing[0]
            rec[name] = r
            continue
        if r["sheet_from_inner_end_mm"] is None:
            raise ValueError(f"sheet_passages[{name}]: the sheet does not lie over the hole along its axis")
        top = r["sheet_from_inner_end_mm"][1]
        length = float(s["length_mm"]) if s["kind"] == "duct" else float(h.tube_mm)
        rin = 0.5 * float(h.d_mm) * math.sqrt(float(s["area_ratio"])) if s["kind"] == "duct" else 0.5 * float(h.d_mm)
        rout = rin + (float(s["wall_mm"]) if s["kind"] == "duct" else float(tube_wall_mm))
        # the sheet leans: its far face is read on the passage's outer ring too, not only on the axis (2026-12-08, after a
        # tube that passed the sheet on its axis ended inside it on one side and left a 0.04 mm sliver)
        ring = _ring_far_mm(meshutil, tree, c, axis, rout, start=max(0.5, r["sheet_from_inner_end_mm"][0] - 5.0))
        if not ring:        # no reading round the ring is a refusal, not a pass (verify-2b point 3, 2026-12-08)
            raise ValueError(f"sheet_passages[{name}]: the sheet could not be read round the {s['kind']}'s outer radius "
                             f"{rout:.2f} mm (no ray from under it met the sheet)")
        top_all = max([top] + ring)
        r.update(length_mm=length, beyond_sheet_mm=length - top, beyond_sheet_all_round_mm=length - top_all,
                 sheet_far_face_ring_mm=[min(ring), max(ring)], ring_points=len(ring), to_roof_mm=crossing[2] - length)
        if length <= top:
            raise ValueError(f"sheet_passages[{name}]: the {s['kind']} ends {top - length:.2f} mm short of the sheet's far face")
        if length <= top_all:
            raise ValueError(f"sheet_passages[{name}]: the {s['kind']} ends {top_all - length:.2f} mm inside the sheet at its outer "
                             f"radius {rout:.2f} mm (the sheet leans)")
        if s["kind"] == "duct":
            # the sheet inside the duct given back: a disc through the sheet, a little wider than the duct's air so its
            # side lies in the wall (no surface shared with the wall's faces), from 1.5 mm under the sheet to 0.3 mm past
            # the outlet. shortcut: a sheet leaning more than 0.3 mm over the duct's radius above the outlet keeps a notch
            # there; read the sheet's height round the rim if a print shows one.
            bottom = r["sheet_from_inner_end_mm"][0]
            disc = meshutil.cylinder(c, axis, rin + 0.3 * float(s["wall_mm"]), -(length + 0.3), -(bottom - 1.5), SEGMENTS)
            given = meshutil.boolean(air, disc, "UNION")[:2]
            # the wall's root reaches the chamber wall all round (the thumb pocket leaves it further out than the inner
            # end on the ring), 1 mm into the plastic: the duct is closed from the shell (2026-12-08, after a build whose
            # 1.5 mm root ended near that surface and failed the Boolean).
            root = _root_mm(meshutil, tree, c, axis, 0.5 * (rin + rout))
            wall = meshutil.boolean(meshutil.cylinder(c, axis, rout, -length, root, SEGMENTS),
                                    meshutil.cylinder(c, axis, rin, -length - 1.0, root + 1.0, SEGMENTS), "DIFFERENCE")[:2]
            v_pre, v0 = meshutil.volume(*air), meshutil.volume(*given)
            air = meshutil.boolean(given, wall, "DIFFERENCE")[:2]
            r.update(inner_d_mm=2 * rin, outer_d_mm=2 * rout, wall_mm=float(s["wall_mm"]), area_ratio=float(s["area_ratio"]),
                     hole_d_mm=float(h.d_mm), root_mm=root, sheet_given_back_cm3=(v0 - v_pre) / 1000.0, wall_cut_cm3=(v0 - meshutil.volume(*air)) / 1000.0)
            tree = meshutil.bvh(*air)
        rec[name] = r
    return air, rec


def _root_mm(meshutil, tree, c, axis, r, n=24, back=3.0):
    """How far outward past the inner end c the wall must run to reach the chamber wall at radius r all round, plus
    1 mm into the plastic; at least ROOT_MM."""
    u = np.cross(axis, [1.0, 0.0, 0.0] if abs(axis[0]) < 0.9 else [0.0, 1.0, 0.0])
    u /= np.linalg.norm(u)
    v = np.cross(axis, u)
    reach = []
    for a in np.linspace(0.0, 2.0 * math.pi, n, endpoint=False):
        p = c + r * (math.cos(a) * u + math.sin(a) * v) - back * axis
        hit = meshutil.ray_hits(tree, p, axis, 30.0, limit=1) if meshutil.inside(tree, p) else []
        if hit:
            reach.append(hit[0][0] - back)
    return max([ROOT_MM] + [d + 1.0 for d in reach])


def _ring_far_mm(meshutil, tree, c, axis, r, start=0.5, n=36):
    """The sheet's far face, mm inward from the inner end c along the axis, on n points of the ring of radius r, cast
    from start mm inward (under the sheet: near the hole the chamber wall may stand inward of the inner end, as round a
    thumb pocket's cup); points whose ray does not meet the sheet (past its edge) are left out."""
    u = np.cross(axis, [1.0, 0.0, 0.0] if abs(axis[0]) < 0.9 else [0.0, 1.0, 0.0])
    u /= np.linalg.norm(u)
    v = np.cross(axis, u)
    out = []
    for a in np.linspace(0.0, 2.0 * math.pi, n, endpoint=False):
        p = c + r * (math.cos(a) * u + math.sin(a) * v) - start * axis
        if not meshutil.inside(tree, p):
            continue
        hits = meshutil.ray_hits(tree, p, -axis, 80.0)
        if len(hits) >= 3:                                  # the sheet's two faces, then the far wall
            out.append(hits[1][0] + start)
    return out
