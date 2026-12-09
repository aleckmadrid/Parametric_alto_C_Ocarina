"""tools/ecan_tube_study.py (docs/15 step 1a, 2026-12-08): the passage walk on a synthetic tube of known length and bore.
Runs in about a second and needs no ECAN3 file; the real-mesh run (`ecan_tube_study.py 1a`) is by hand."""
import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "tools"))
import ecan_tube_study  # noqa: E402


class TestTubeStudy(unittest.TestCase):
    def test_synthetic_tube(self):
        ecan_tube_study.self_check()        # asserts length, bore, wall, distances to the sheet and the far wall

    def test_rule_is_read_from_the_addon(self):
        self.assertGreater(ecan_tube_study.rule_mm(), 0.0)


if __name__ == "__main__":
    unittest.main()
