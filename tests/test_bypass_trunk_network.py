"""tools/bypass_trunk_network.py on a synthetic box chamber (2026-12-08): needs no build in addon_out/, runs in seconds."""
import math
import sys
import unittest
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
try:
    import bypass_trunk_network as btn
except ImportError as exc:            # scikit-image (cellnet.py) or the study folder missing
    btn, WHY = None, str(exc)


@unittest.skipIf(btn is None, "bypass_trunk_network not importable")
class BoxWithTrunk(unittest.TestCase):
    H = 1.0
    C = 347_000.0

    def setUp(self):
        h = self.H
        self.cav = np.ones((60, 30, 24), bool)                     # a 60 x 30 x 24 mm box of air
        self.X = (np.stack(np.meshgrid(*[np.arange(n) for n in self.cav.shape], indexing="ij"), axis=-1) + 0.5) * h
        self.centre = np.array([20.0, 15.0, 0.0])                 # an 8 mm hole in the floor (z = 0)
        self.d = 8.0
        self.hole = np.argwhere((np.hypot(self.X[..., 0] - 20, self.X[..., 1] - 15) < 4) & (self.X[..., 2] < h))
        self.window = np.argwhere((np.hypot(self.X[..., 0] - 2, self.X[..., 1] - 15) < 3) & (self.X[..., 2] > 23))

    def net(self, cav):
        net = btn.cn.build_cells(cav, self.X[0, 0, 0], self.H, cell_mm=3.0)
        btn.cn.attach_opening(net, "window", self.window, radius_mm=4.0)
        btn.cn.attach_opening(net, "h", self.hole, radius_mm=4.0)
        return net

    def test_closed_trunk_drops_out_when_the_hole_opens(self):
        sh = btn.cut(self.cav, self.X, self.H, self.centre, self.d, dict(kind="trunk", length=30.0, roof="mouth"))
        # bookkeeping: the walls came out of the air, the trunk's air is the new chamber's, the trunk is 8 mm wide
        self.assertEqual(sh["cav"].sum() + sh["wall"].sum(), self.cav.sum())
        self.assertTrue((sh["air"] <= sh["cav"]).all())
        self.assertAlmostEqual(sh["geo"]["device_air_cm3"], 8 * 9 * 30 / 1000, delta=0.25)
        net = self.net(sh["cav"])
        byp = btn.cell_share(net, sh["bypass"]) >= 0.5
        main = btn.cell_share(net, sh["air"]) < 0.5
        self.assertTrue(byp.any() and main.any())
        btn.hold_volume(net, main, self.cav.sum() * self.H ** 3)
        self.assertAlmostEqual(net.V.sum(), self.cav.sum() * self.H ** 3, delta=1e-6)
        g_w, g_h = 4.0, btn.ok.conductance(math.pi * self.d ** 2 / 4, 2.0)
        p = {}
        for state, openings in (("closed", {"window": g_w}), ("open", {"window": g_w, "h": g_h})):
            _, modes = btn.cn.solve(net, openings, self.C, n_modes=1)
            p[state] = btn.ratio(net, modes[:, 0], byp, main)
        self.assertGreater(p["closed"], 0.95)                    # hole closed: the trunk sounds with the chamber
        self.assertLess(p["open"], 0.8 * p["closed"])             # hole open: its pressure falls

    def test_tuned_twin_of_the_same_body_changes_nothing(self):
        net = self.net(self.cav)
        body = {"holes": {"h": dict(G=btn.ok.conductance(50.0, 2.0), A=50.0, t=2.0)}}
        f = [btn.cn.solve(net, {"window": btn.cn.deembed(net, "window", 4.0)}, self.C, n_modes=1, dV_closed={"h": 100.0})[0][0],
             btn.solve_row(body, net, 4.0, ["h"], 1, self.C, n_modes=1)[0][0]]
        gw, g = btn.tune(body, net, ["h"], self.C, f)
        self.assertAlmostEqual(gw, 4.0, places=3)
        self.assertAlmostEqual(g["h"] / body["holes"]["h"]["G"], 1.0, places=3)


if __name__ == "__main__":
    unittest.main()
