"""Plain-Python tests of ocarina_addon/holes_layout.py (no Blender).

The cavity is the analytic surface of cavity_math at the scale of the 80 cm3 body. The real build solves
the scale on the mesh, which differs by less than 0.1 %.
"""
import math
import pathlib
import sys
import types
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from ocarina_addon import cavity_math, ergonomics as eg, holes_layout as hl, kernel_bridge, presets  # noqa: E402

K = kernel_bridge.kernel()
P = kernel_bridge.load_params()


def cavity_of(preset: dict, v0: float):
    sz = K.sizing.size_body(v0, params=P)
    cav = cavity_math.Cavity.from_preset(preset)
    cav.scale = cav.scale_for_volume(sz.cavity_volume_for_mesh_cm3 * 1000.0)
    cav.snap_port_to_grid(129, 128)
    return cav, sz


_CACHE = {}


def layout_of(name: str, v0: float = 80.0, rows=None, **overrides):
    """(layout, cavity, kernel sizing). Layouts with the kernel's own rows are cached: a layout takes a few seconds."""
    key = (name, v0, tuple(sorted(overrides.items())))
    if rows is None and key in _CACHE:
        return _CACHE[key]
    preset = dict(presets.get_preset(name), **overrides)
    cav, sz = cavity_of(preset, v0)
    out = hl.make_layout(cav, preset, rows if rows is not None else sz.holes.solutions["print"]), cav, sz
    if rows is None:
        _CACHE[key] = out
    return out


def metrics(lay):
    return eg.layout_metrics({h.name: dict(centre=eg.body_to_player(h.centre), axis=eg.body_to_player(h.axis), d_mm=h.d_mm)
                              for h in lay.holes})


def bigger(rows, **scale):
    """Kernel rows with some diameters multiplied (to force an edge-gap conflict)."""
    return [types.SimpleNamespace(name=r.name, d_mm=r.d_mm * scale.get(r.name, 1.0), tube_mm=r.tube_mm, wall_mm=r.wall_mm) for r in rows]


class TestSubholeRule(unittest.TestCase):
    """Owner decisions of 2026-11-15, 2026-11-18 and 2026-12-09: sub1 11 mm from L_middle (9.5 until 2026-11-18, 10 until
    2026-12-09), sub2 7.5 mm from R_middle, along the hand-line normal."""

    def test_slide_length_and_direction(self):
        for name in ("P1", "P2", "P3", "P4"):
            lay, _, _ = layout_of(name)
            m = metrics(lay)
            self.assertEqual(m["sub1"]["parent"], "L_middle", name)
            self.assertEqual(m["sub2"]["parent"], "R_middle", name)
            self.assertAlmostEqual(m["sub1"]["dist_3d"], 11.0, delta=1e-4, msg=name)
            self.assertAlmostEqual(m["sub2"]["dist_3d"], 7.5, delta=1e-4, msg=name)
            self.assertAlmostEqual(m["sub1"]["off_normal_deg"], 0.0, delta=0.01, msg=name)
            self.assertAlmostEqual(m["sub2"]["off_normal_deg"], 0.0, delta=0.01, msg=name)
            self.assertGreater(m["sub1"]["forward"], 9.5, name)             # toward the fingertips, never behind the finger
            self.assertGreater(m["sub2"]["forward"], 7.0, name)
            self.assertEqual(lay.subholes["sub1"]["parent"], "L_middle")
            self.assertAlmostEqual(lay.subholes["sub1"]["slide_mm"], 11.0, delta=1e-4)

    def test_sub1_is_toward_the_player_and_sub2_away(self):
        for name in ("P1", "P2", "P3", "P4"):
            by = layout_of(name)[0].by_name()
            self.assertLess(by["sub1"].centre[1], by["L_middle"].centre[1], name)       # +Y is away from the player
            self.assertGreater(by["sub2"].centre[1], by["R_middle"].centre[1], name)
            for sub in ("sub1", "sub2"):
                self.assertEqual(by[sub].deck, "top")
                self.assertLess(by[sub].tilt_deg, hl.MAX_TILT_DEG)

    def test_edge_gap_holds(self):
        for name in ("P1", "P2", "P3", "P4"):
            lay, _, _ = layout_of(name)
            self.assertGreaterEqual(lay.min_gap_mm, hl.MIN_GAP_MM - 1e-6, f"{name}: {lay.gaps[0]}")
            self.assertFalse([m for m in lay.messages if m.startswith("edge gap")], name)

    def test_parent_and_slide_are_preset_values(self):
        lay, _, _ = layout_of("P1", sub1_slide_mm=10.5, sub2_parent="R_ring", sub2_slide_mm=8.0)
        m = metrics(lay)
        self.assertAlmostEqual(m["sub1"]["dist_3d"], 10.5, delta=1e-4)
        self.assertEqual(lay.subholes["sub2"]["parent"], "R_ring")
        by = lay.by_name()
        self.assertAlmostEqual(math.dist(by["sub2"].centre, by["R_ring"].centre), 8.0, delta=1e-4)
        with self.assertRaises(ValueError):
            layout_of("P1", sub1_parent="L_thumb")
        with self.assertRaises(ValueError):
            layout_of("P1", sub1_slide_mm=12.0)                # above the largest slide, 11 mm

    def test_a_slide_is_lengthened_to_keep_the_gap_and_never_turned_around(self):
        _, _, sz = layout_of("P1")
        rows = bigger(sz.holes.solutions["print"], L_middle=1.3)                # a larger L_middle hole: 10 mm is no longer enough
        # (L_middle is the B5 hole beside the left subhole since the names were corrected on 2026-12-09: 1.5 would need
        # more than the 11 mm slide). The presets ask 11 mm since 2026-12-09, the largest slide: ask 10 here.
        lay, _, _ = layout_of("P1", rows=rows, sub1_slide_mm=10.0)
        m = metrics(lay)
        self.assertGreater(m["sub1"]["dist_3d"], 10.0 + 0.2)
        self.assertLessEqual(m["sub1"]["dist_3d"], hl.SUBHOLE_SLIDE_MAX_MM + 1e-6)
        self.assertAlmostEqual(m["sub1"]["off_normal_deg"], 0.0, delta=0.01)   # still straight forward
        self.assertGreater(m["sub1"]["forward"], 0.0)
        self.assertGreaterEqual(lay.min_gap_mm, hl.MIN_GAP_MM - 1e-6)
        self.assertTrue([msg for msg in lay.messages if msg.startswith("sub1: the slide from L_middle was lengthened")], lay.messages)

    def test_the_slide_stops_at_the_largest_slide_and_the_rest_is_reported(self):
        _, _, sz = layout_of("P1")
        lay, _, _ = layout_of("P1", rows=bigger(sz.holes.solutions["print"], L_middle=1.9))
        self.assertAlmostEqual(lay.subholes["sub1"]["slide_mm"], hl.SUBHOLE_SLIDE_MAX_MM, delta=1e-4)
        self.assertLess(lay.min_gap_mm, hl.MIN_GAP_MM)
        self.assertTrue([msg for msg in lay.messages if msg.startswith("edge gap")])

    def test_subholes_are_not_limited_sideways_without_a_message(self):
        # the subhole is placed in the plan view: its slide has the full length, whatever the 35 % limit does to finger holes
        for name in ("P1", "P2", "P3", "P4"):
            lay, _, _ = layout_of(name)
            self.assertFalse([c for c in lay.clamps if c[0].startswith("sub")])
            for sub, rule in lay.subholes.items():
                self.assertGreaterEqual(rule["slide_mm"], rule["slide_nominal_mm"] - 1e-6)


class TestTemplateAndOverlap(unittest.TestCase):
    def test_the_template_is_the_miracle_spacing(self):
        t = hl._template_nominal()
        self.assertAlmostEqual(math.dist(t["L_index"], t["L_middle"]), 17.14, delta=0.01)       # Miracle_M.md section 4.2
        self.assertAlmostEqual(t["R_pinky"][0] - t["L_index"][0], 104.2, delta=0.01)
        self.assertNotIn("sub1", t)                                                            # subholes are placed by rule

    def test_overlap_slides_each_hand_along_its_own_line_and_keeps_every_distance_in_the_hand(self):
        a, b = hl._template_nominal(0.0), hl._template_nominal(12.0)
        for hand in ("L", "R"):
            names = [n for n in a if n.startswith(hand + "_")]
            for i, n in enumerate(names):
                for q in names[i + 1:]:
                    self.assertAlmostEqual(math.dist(a[n], a[q]), math.dist(b[n], b[q]), places=9, msg=f"{n}-{q}")
            pinky, index = a[(eg.LEFT if hand == "L" else eg.RIGHT)[0]], a[(eg.LEFT if hand == "L" else eg.RIGHT)[3]]
            u = ((index[0] - pinky[0]) / math.dist(pinky, index), (index[1] - pinky[1]) / math.dist(pinky, index))
            for n in names:                                   # the whole hand, thumb hole included, moved 12 mm along its line
                self.assertAlmostEqual(b[n][0] - a[n][0], 12.0 * u[0], places=9)
                self.assertAlmostEqual(b[n][1] - a[n][1], 12.0 * u[1], places=9)
        self.assertGreater(b["L_index"][0], a["L_index"][0])      # the left hand moves toward the tail
        self.assertLess(b["R_pinky"][0], a["R_pinky"][0])         # the right hand moves toward the bulb
        self.assertLess((b["R_pinky"][0] - b["L_index"][0]), (a["R_pinky"][0] - a["L_index"][0]) - 20.0)

    def test_p3_without_overlap_does_not_fit_and_says_what_to_change(self):
        with self.assertRaises(ValueError) as cm:
            layout_of("P3", hand_overlap_mm=0.0)
        self.assertIn("hand_overlap_mm", str(cm.exception))
        self.assertIn("too short", str(cm.exception))

    def test_p3_with_its_preset_overlap(self):
        lay, _, _ = layout_of("P3")
        self.assertEqual(lay.overlap_mm, presets.get_preset("P3")["hand_overlap_mm"])
        m = metrics(lay)
        self.assertLess(m["index_along"], -15.0)                  # the hands overlap: R index lies toward the bulb from L pinky
        for hand in ("L", "R"):                                   # the pinky, ring and middle distances are those of P1: nothing is compressed
            self.assertAlmostEqual(m["pitches_3d"][hand][0], 17.1, delta=0.4)
            self.assertAlmostEqual(m["pitches_3d"][hand][1], 17.7, delta=0.5)
        self.assertTrue([msg for msg in lay.messages if "slid 12 mm along its own line" in msg], lay.messages)

    def test_the_sideways_limit_is_reported(self):
        lay, cav, _ = layout_of("P2")
        self.assertEqual(sorted(c[0] for c in lay.clamps), ["L_pinky", "R_index"])
        for name, asked, used in lay.clamps:
            self.assertLess(abs(used), abs(asked))
            self.assertTrue([m for m in lay.messages if m.startswith(f"{name}: the sideways offset was limited")])

    def test_p1_and_p2_do_not_overlap(self):
        for name in ("P1", "P2"):
            lay, _, _ = layout_of(name)
            self.assertEqual(lay.overlap_mm, 0.0)
            self.assertLess(max(h.moved_mm for h in lay.holes), 1e-9, name)       # no hole had to move

    def test_axes_are_the_cavity_normals(self):
        lay, cav, _ = layout_of("P1")
        for h in lay.holes:
            n = cav.normal(h.theta, h.phi)
            self.assertAlmostEqual(sum(a * b for a, b in zip(n, h.axis)), 1.0, places=12)
            self.assertLess(math.dist(cav.point(h.theta, h.phi), h.centre), 1e-12)
            self.assertEqual(h.deck, "bottom" if h.name.endswith("thumb") else "top")
            self.assertEqual(h.axis[2] > 0, h.deck == "top", h.name)


class TestRelativeAndOthers(unittest.TestCase):
    def test_p0_layout_scales_with_the_body(self):
        small, cav_s, _ = layout_of("P0", 65.0)
        large, cav_l, _ = layout_of("P0", 125.0)
        self.assertEqual(small.kind, "relative")
        self.assertEqual(small.subholes, {})                     # the taped test layout has no subhole rule
        ratio = cav_l.length_mm / cav_s.length_mm
        for a, b in zip(small.holes, large.holes):
            self.assertEqual(a.name, b.name)
            self.assertAlmostEqual(b.s_nominal_mm / a.s_nominal_mm, ratio, places=9, msg=a.name)
            self.assertAlmostEqual(b.w_nominal_mm / a.w_nominal_mm, ratio, places=9, msg=a.name)
        for lay in (small, large):
            self.assertGreaterEqual(lay.min_gap_mm, hl.MIN_GAP_MM)   # 4.0 mm or more on every P0 body (the 2026-11-18 places; 3.61 mm for a few hours on 2026-12-09)

    def test_twelve_holes_in_the_kernel_order(self):
        lay, _, sz = layout_of("P2")
        self.assertEqual([h.name for h in lay.holes], [r.name for r in sz.holes.solutions["print"]])
        self.assertEqual(len(lay.holes), 12)
        for h, r in zip(lay.holes, sz.holes.solutions["print"]):
            self.assertEqual((h.d_mm, h.tube_mm, h.wall_mm), (r.d_mm, r.tube_mm, r.wall_mm))

    def test_no_holes(self):
        preset = presets.get_preset("S0")
        cav, _ = cavity_of(preset, 80.0)
        lay = hl.make_layout(cav, preset, [])
        self.assertEqual((lay.kind, lay.holes, lay.gaps), ("none", [], []))
        self.assertEqual(lay.min_gap_mm, float("inf"))

    def test_unknown_kind(self):
        with self.assertRaises(ValueError):
            layout_of("P1", layout="spiral")

    def test_with_rows_keeps_the_positions_and_reports_the_gaps(self):
        """Stage 3: corrected diameters at the round-1 positions (doc 04 D10)."""
        lay, _, sz = layout_of("P1")
        nominal = sz.holes.solutions["nominal"]                  # the k_hole 1.0 diameters: larger holes
        again = hl.with_rows(lay, nominal)
        for a, b, r in zip(lay.holes, again.holes, nominal):
            self.assertEqual((a.name, a.centre, a.axis, a.theta, a.phi), (b.name, b.centre, b.axis, b.theta, b.phi))
            self.assertEqual(b.d_mm, r.d_mm)
        self.assertLess(again.min_gap_mm, lay.min_gap_mm)
        self.assertIn("the hole positions are those of the round-1 layout", " ".join(again.messages))
        # 2026-12-09: the hole beside the left subhole is L_middle, the B5 hole (the Taiwanese charts). At the k 1.0
        # diameters the 11 mm slide leaves 4.55 mm (the 10 mm slide left 3.55 mm; 4.28 mm while the smaller A5 hole sat
        # there, 2026-11-18 to 2026-12-09; the limit is 3.4 mm). The right pair is the tightest: 4.08 mm while sub2 had a
        # tube and a 3.06 mm bore; with the 2.0 mm floor (2026-12-06) sub2 is 2.43 mm and its pair is 4.39 mm.
        by = {r.name: r.d_mm for r in nominal}
        sub = next(g for g in again.gaps if {g[0], g[1]} == {"sub1", "L_middle"})
        self.assertAlmostEqual(sub[2], 11.0 - 0.5 * (by["L_middle"] + by["sub1"]), delta=1e-3)
        self.assertAlmostEqual(sub[2], 4.55, delta=0.01)
        self.assertEqual({again.gaps[0][0], again.gaps[0][1]}, {"sub2", "R_middle"})
        self.assertEqual({again.gaps[1][0], again.gaps[1][1]}, {"sub1", "L_middle"})
        self.assertAlmostEqual(again.gaps[0][2], 4.39, delta=0.01)
        self.assertGreaterEqual(again.gaps[0][2], hl.MIN_GAP_MM)
        self.assertEqual(again.gaps[0][2] < hl.MIN_GAP_MM, bool([m for m in again.messages if m.startswith("edge gap")]))


class TestProportionalAndTubes(unittest.TestCase):
    """Owner, 2026-11-28: a proportional preset is one body scaled (presets.at_volume, layout_scale)."""

    def lay(self, v0):
        preset = presets.at_volume(presets.get_preset("P4-bowl-sculpt"), v0)
        cav, sz = cavity_of(preset, v0)
        return hl.make_layout(cav, preset, sz.holes.solutions["print"]), preset

    def test_at_volume_scales_the_lengths_once_and_refuses_a_larger_body(self):
        raw = presets.get_preset("P4-bowl-sculpt")
        plain = presets.get_preset("P4")
        self.assertIs(presets.at_volume(plain, 70.0), plain)                      # no option: the preset itself
        q, s = presets.at_volume(raw, 70.0), (70.0 / raw["proportional_ref_cm3"]) ** (1.0 / 3.0)
        self.assertAlmostEqual(q["layout_scale"], s)
        for key in ("windway_length_mm", "neck_base_width_mm", "sub2_slide_mm", "layout_centre_from_port_mm"):
            self.assertAlmostEqual(q[key], s * raw[key])
        self.assertAlmostEqual(q["thumb_offsets_mm"]["L_thumb"][0], s * raw["thumb_offsets_mm"]["L_thumb"][0])
        self.assertEqual(q["neck_width_exponent"], raw["neck_width_exponent"])     # a ratio, not a length
        self.assertEqual(q["thumb_patch_wall_mm"], raw["thumb_patch_wall_mm"])     # a printed wall stays in millimetres
        self.assertIs(presets.at_volume(q, 70.0), q)                               # final: nothing is scaled twice
        with self.assertRaises(ValueError):
            presets.at_volume(raw, 76.0)                                            # v0_max_cm3

    def test_the_hands_scale_with_the_body(self):
        (a, _), (b, pb) = self.lay(75.0), self.lay(70.0)
        s = (70.0 / 75.0) ** (1.0 / 3.0)
        A, B = a.by_name(), b.by_name()
        for m, n in (("L_index", "L_middle"), ("L_ring", "L_pinky"), ("R_index", "R_pinky"), ("L_index", "R_pinky"), ("L_thumb", "R_thumb")):
            self.assertAlmostEqual(math.dist(B[m].centre, B[n].centre) / math.dist(A[m].centre, A[n].centre), s, delta=0.004, msg=(m, n))
        self.assertTrue([msg for msg in b.messages if msg.startswith("PROPORTIONAL LAYOUT")], b.messages)

    def test_a_hand_is_moved_and_turned_as_a_whole(self):
        plain, cav, sz = layout_of("P4")
        moved = hl.make_layout(cav, dict(presets.get_preset("P4"), hand_turn_deg={"L": 4.0}, hand_shift_mm={"L": [3.0, 1.0]},
                                         side_limit=0.6), sz.holes.solutions["print"])
        A, B = plain.by_name(), moved.by_name()
        self.assertGreater(B["L_index"].s_nominal_mm, A["L_index"].s_nominal_mm + 2.0)
        self.assertAlmostEqual(B["L_thumb"].s_nominal_mm - A["L_thumb"].s_nominal_mm, 3.0)        # the thumb follows along the body
        self.assertEqual(B["L_thumb"].w_nominal_mm, A["L_thumb"].w_nominal_mm)
        for m, n in (("L_index", "L_middle"), ("L_index", "L_pinky")):                                # the hand keeps its distances
            self.assertAlmostEqual(math.dist((B[m].s_nominal_mm, B[m].w_nominal_mm), (B[n].s_nominal_mm, B[n].w_nominal_mm)),
                                   math.dist((A[m].s_nominal_mm, A[m].w_nominal_mm), (A[n].s_nominal_mm, A[n].w_nominal_mm)))
        self.assertEqual(B["R_ring"].centre, A["R_ring"].centre)                                    # the other hand stays
        self.assertTrue([msg for msg in moved.messages if msg.startswith("MOVED HAND")])

    def test_subhole_gap_brings_a_subhole_to_its_parent_and_nothing_else(self):
        lay, cav, sz = layout_of("P4")
        rows = sz.holes.solutions["print"]
        near = hl.make_layout(cav, dict(presets.get_preset("P4"), sub1_slide_mm=4.0, sub2_slide_mm=4.0, subhole_gap_mm=2.5), rows)
        by = near.by_name()
        for sub, rule in near.subholes.items():
            gap = rule["slide_mm"] - 0.5 * (by[sub].d_mm + by[rule["parent"]].d_mm)
            self.assertAlmostEqual(gap, 2.5, delta=0.06, msg=sub)
            self.assertTrue(near.is_subhole_pair(sub, rule["parent"]))
        for a, b, gap in near.gaps:                                     # every other pair keeps the rule
            if not near.is_subhole_pair(a, b):
                self.assertGreaterEqual(gap, hl.MIN_GAP_MM - 1e-6, f"{a} {b}")
        self.assertFalse(lay.is_subhole_pair("sub1", "L_middle"))           # off unless the preset asks
        with self.assertRaises(ValueError):
            hl.make_layout(cav, dict(presets.get_preset("P4"), subhole_gap_mm=0.5), rows)

    def test_two_inward_tubes_keep_their_distance(self):
        lay, cav, sz = layout_of("P4")
        rows = [types.SimpleNamespace(name=r.name, d_mm=r.d_mm, wall_mm=r.wall_mm, tube_mm=4.0 if r.name in ("sub2", "R_middle") else r.tube_mm)
                for r in sz.holes.solutions["print"]]
        before = lay.subholes["sub2"]["slide_mm"]
        tubed = hl.make_layout(cav, presets.get_preset("P4"), rows)
        by = tubed.by_name()
        a, b = by["sub2"], by["R_middle"]
        ends = [tuple(c - 4.0 * x for c, x in zip(h.centre, h.axis)) for h in (a, b)]
        self.assertGreaterEqual(math.dist(*ends) - 0.5 * (a.d_mm + b.d_mm) - 2.0 * hl.TUBE_WALL_MM, hl.TUBE_GAP_MM - 1e-6)
        self.assertGreater(tubed.subholes["sub2"]["slide_mm"], before)             # the slide grew; nothing else moved
        self.assertEqual(by["R_middle"].centre, lay.by_name()["R_middle"].centre)


if __name__ == "__main__":
    unittest.main()
