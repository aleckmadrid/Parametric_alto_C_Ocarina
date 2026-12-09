"""tools/ecan_fingering_kernel.py: holes sized for the Taiwanese order play in tune; the old orders differ only on the left hand."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import ecan_fingering_kernel as efk


class TestEcanFingeringKernel(unittest.TestCase):
    def test_self_check(self):
        efk.self_check()

    def test_sized_holes_play_in_tune(self):
        V0, holes = efk.load("oot")
        areas = efk.sized(V0, holes, efk.TAIWANESE, 0.8)
        cut = {n: (areas[n], holes[n][1]) for n in holes}
        self.assertLess(max(abs(c) for c in efk.scale(V0, cut, efk.TAIWANESE, 0.8)), 1e-6)

    def test_historical_orders_agree_up_to_g5_and_at_f6(self):
        V0, holes = efk.load("oot")
        b = efk.scale(V0, holes, efk.TAIWANESE, 0.8)
        for order in efk.HISTORICAL.values():
            self.assertEqual(sorted(order), sorted(efk.TAIWANESE))
            a = efk.scale(V0, holes, order, 0.8)
            self.assertEqual(a[:7], b[:7])
            self.assertAlmostEqual(a[-1], b[-1], places=9)

    def test_a_longer_passage_asks_for_a_larger_hole(self):
        V0, holes = efk.load("oot")
        plain = efk.sized(V0, holes, efk.TAIWANESE, 0.8)["R_thumb"]
        self.assertGreater(efk.sized(V0, holes, efk.TAIWANESE, 0.8, dict(R_thumb=5e-3))["R_thumb"], plain)


if __name__ == "__main__":
    unittest.main()
