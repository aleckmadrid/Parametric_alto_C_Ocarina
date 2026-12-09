"""The trial key hole_tubes_mm (presets.size_body; docs/15 step 2a, 2026-12-08). Plain Python, no Blender."""
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from ocarina_addon import kernel_bridge, presets  # noqa: E402


class TestHoleTubes(unittest.TestCase):
    def setUp(self):
        self.k, self.P = kernel_bridge.kernel(), kernel_bridge.load_params()

    def rows(self, sz):
        return {r.name: r for r in sz.holes.solutions["print"]}

    def test_without_the_key_the_sizing_is_the_kernels(self):
        a = presets.size_body(self.k, {}, self.P, 75.0)
        b = self.k.sizing.size_body(75.0, params=self.P)
        self.assertEqual(a.holes.tubes_mm, b.holes.tubes_mm)
        self.assertEqual([r.d_mm for r in a.holes.solutions["print"]], [r.d_mm for r in b.holes.solutions["print"]])

    def test_named_holes_get_their_tube_and_a_larger_bore_the_rest_and_the_voicing_stay(self):
        plain = presets.size_body(self.k, {}, self.P, 75.0)
        tubed = presets.size_body(self.k, {"hole_tubes_mm": {"sub1": 8.0, "R_ring": 6.0}}, self.P, 75.0)
        a, b = self.rows(plain), self.rows(tubed)
        self.assertEqual((b["sub1"].tube_mm, b["R_ring"].tube_mm), (8.0, 6.0))
        self.assertGreater(b["sub1"].d_mm, a["sub1"].d_mm + 0.3)
        self.assertGreater(b["R_ring"].d_mm, a["R_ring"].d_mm + 0.3)
        for n in a:
            if n not in ("sub1", "R_ring"):
                self.assertEqual(b[n].tube_mm, a[n].tube_mm, n)
                self.assertAlmostEqual(b[n].d_mm, a[n].d_mm, delta=0.06, msg=n)   # an open tube's air leaves the sounding volume
        self.assertEqual(tubed.voicing.version_hash, plain.voicing.version_hash)
        self.assertGreater(tubed.tube_plastic_cm3, 0.0)

    def test_an_unknown_hole_or_a_no_tube_hole_is_refused(self):
        with self.assertRaises(ValueError):
            presets.size_body(self.k, {"hole_tubes_mm": {"sub3": 8.0}}, self.P, 75.0)
        P = presets.params_for({"no_tube_holes": ["sub1"]}, self.P)
        with self.assertRaises(ValueError):
            presets.size_body(self.k, {"hole_tubes_mm": {"sub1": 8.0}}, P, 75.0)

    def test_the_key_is_known(self):
        presets.check_override_keys(["hole_tubes_mm", "sheet_passages"])

    def test_a_duct_sizes_its_hole_with_the_equivalent_tube_and_builds_none(self):
        """sheet_passages kind duct (2026-12-08): the hole is sized as with a tube of length / area_ratio; no tube is left."""
        P = presets.params_for({"no_tube_holes": []}, self.P)
        duct = presets.size_body(self.k, {"sheet_passages": {"R_thumb": dict(kind="duct", length_mm=19.5)}}, P, 75.0)
        same = presets.size_body(self.k, {"hole_tubes_mm": {"R_thumb": 9.75}}, P, 75.0)
        plain = presets.size_body(self.k, {}, P, 75.0)
        a, b = self.rows(duct), self.rows(same)
        self.assertAlmostEqual(a["R_thumb"].d_mm, b["R_thumb"].d_mm, places=9)
        self.assertEqual(a["R_thumb"].tube_mm, 0.0)
        self.assertAlmostEqual(a["R_thumb"].chimney_mm, b["R_thumb"].chimney_mm, places=9)
        self.assertAlmostEqual(duct.tube_plastic_cm3, plain.tube_plastic_cm3, places=6)
        self.assertAlmostEqual(duct.cavity_volume_for_mesh_cm3 - same.cavity_volume_for_mesh_cm3, plain.tube_plastic_cm3 - same.tube_plastic_cm3, places=6)
        with self.assertRaises(ValueError):                              # a duct and a tube on one hole
            presets.size_body(self.k, {"hole_tubes_mm": {"R_thumb": 9.0}, "sheet_passages": {"R_thumb": dict(kind="duct", length_mm=19.5)}}, P, 75.0)


if __name__ == "__main__":
    unittest.main()
