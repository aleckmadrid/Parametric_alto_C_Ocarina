"""Plain-Python tests of the committed stage reports (addon_checks/stage2.md, stage3-*.md).

They check that the reports the stage commands wrote agree with docs/04-testing-phase.md and with the
kernel. They read files only; run a stage command again to refresh the reports
(ocarina_addon/headless.py -- stage2 | stage3). A missing report skips its tests.
"""
import pathlib
import re
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from ocarina_addon import kernel_bridge, report  # noqa: E402

CHECKS = ROOT / "addon_checks"
K = kernel_bridge.kernel()
P = kernel_bridge.load_params()


def numbers(text: str) -> list:
    return [float(x) for x in re.findall(r"-?\d+(?:\.\d+)?", text)]


def table_after(text: str, heading: str) -> list:
    """Rows (lists of cells) of the first Markdown table after a heading."""
    part = text.split(heading, 1)[1] if heading else text
    rows, started = [], False
    for line in part.splitlines():
        if line.startswith("|"):
            started = True
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if not set(cells[0]) <= set("-: "):
                rows.append(cells)
        elif started:
            break
    return rows[1:]                                   # without the header row


def thinnest_plastic(text: str) -> list:
    """The thinnest plastic of every body of a stage report (the wall check prints it), in mm."""
    return [float(x) for x in re.findall(r"tubes: ([0-9.]+) mm \(it must be at least 0\.4 mm", text)]


def read(name: str) -> str:
    path = CHECKS / name
    if not path.is_file():
        raise unittest.SkipTest(f"{path} is missing: run the stage command")
    return path.read_text(encoding="utf-8")


class TestStage2Report(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.text = read("stage2.md")
        cls.doc04 = (ROOT / "docs" / "04-testing-phase.md").read_text(encoding="utf-8")

    def test_the_bodies_of_doc_04(self):
        ids = [r[0] for r in table_after(self.text, "## Bodies")]
        self.assertEqual(ids, ["P0-65", "P0-80", "P0-95", "P1-80", "P2-80", "P4-80", "P0-80-b", "P0-80-c"])
        self.assertNotIn("P0-125", self.text)               # dropped with the ladder change of 2026-11-17
        self.assertNotIn("| P3", self.text)                 # stashed since 2026-11-17 (docs/08)

    def test_sizes_agree_with_doc_04(self):
        """The regenerated table against "Generated sizes at each step" of doc 04, cell by cell."""
        doc = {numbers(r[0])[0]: r for r in table_after(self.doc04, "## Generated sizes at each step")}
        rep = {numbers(r[0])[0]: r for r in table_after(self.text, "## Sizes against doc 04")}
        self.assertEqual(sorted(rep), [65.0, 80.0, 95.0])
        for v0, row in rep.items():
            want = doc[v0]
            self.assertEqual(row[1].split()[0], want[1].split()[0], f"{v0}: window shape")
            (l1, w1, a1), (l2, w2, a2) = numbers(row[1]), numbers(want[1])
            self.assertAlmostEqual(l1, l2, delta=0.005, msg=f"{v0}: window length")
            self.assertAlmostEqual(w1, w2, delta=0.05, msg=f"{v0}: window width")
            self.assertAlmostEqual(a1, a2, delta=1.0, msg=f"{v0}: window area (doc 04 rounds 46.5 to 47)")
            for col, name, tol in ((2, "windway", 0.05), (3, "sub2", 0.05), (4, "D6 thumb", 0.05), (5, "E6 thumb", 0.05),
                                   (6, "P0 length", 0.5), (7, "area ratio", 0.0005)):
                got_all, exp_all = numbers(row[col]), numbers(want[col])
                self.assertTrue(exp_all, f"{v0} cm3: {name}: doc 04 has no number")
                self.assertEqual(len(got_all), len(exp_all), f"{v0} cm3: {name}: {row[col]!r} against {want[col]!r}")   # zip() alone passed a blank cell
                for got, exp in zip(got_all, exp_all):
                    self.assertAlmostEqual(got, exp, delta=tol, msg=f"{v0} cm3: {name}")

    def test_three_separate_blocks_and_no_unexpected_failure(self):
        for heading in ("## Unexpected failures", "## Expected failures", "## Warnings"):
            self.assertEqual(self.text.count(heading + "\n"), 1, heading)
        block = self.text.split("## Unexpected failures")[1].split("## Expected failures")[0]
        self.assertEqual(block.strip(), "None.")
        self.assertIn("8 of 8 bodies have no unexpected failure", self.text)
        expected = self.text.split("## Expected failures")[1].split("## Warnings")[0]
        self.assertIn("hole_limits[print]", expected)
        self.assertNotIn("ergo_", expected)
        warnings = self.text.split("## Warnings")[1].split("## Sizes against doc 04")[0]
        self.assertIn("P1-80 `ergo_hand_span`", warnings)
        self.assertIn("taped test body, not a hand layout", warnings)
        self.assertNotIn("hole_limits", warnings)

    def test_subhole_naming_is_stated_and_used(self):
        self.assertIn(report.SUBHOLE_NAMING, self.text)
        tables = "\n".join(line for line in self.text.split("## Per body")[1].splitlines() if line.startswith("| sub"))
        self.assertIn("| sub1 |", tables)
        self.assertNotIn("| sub_L", tables)
        self.assertNotIn("| sub_R", tables)

    def test_hole_tables_are_the_kernel_numbers(self):
        """Every hole of every Stage 2 body: print d (k 0.8), nominal d (k 1.0), tube and chimney as the kernel sizes them."""
        for body, v0 in (("P0-65", 65.0), ("P1-80", 80.0), ("P0-95", 95.0)):
            section = self.text.split(f"### {body}\n")[1].split("\n### ")[0]
            rows = {r[0]: r for r in table_after(section, "") if r[0] in [h["name"] for h in P["fingering"]["holes"]]}
            sz = K.sizing.size_body(v0, params=P)
            self.assertEqual(len(rows), 12, body)
            for p, n in zip(sz.holes.solutions["print"], sz.holes.solutions["nominal"]):
                r = rows[p.name]
                self.assertAlmostEqual(numbers(r[2])[0], n.d_plain_mm, delta=0.006, msg=f"{body} {p.name}: plain wall d")
                self.assertAlmostEqual(numbers(r[3])[0], p.tube_mm, delta=0.051, msg=f"{body} {p.name}: tube")
                self.assertAlmostEqual(numbers(r[4])[0], p.chimney_mm, delta=0.051, msg=f"{body} {p.name}: chimney")
                self.assertAlmostEqual(numbers(r[5])[0], p.d_mm, delta=0.006, msg=f"{body} {p.name}: print d")
                self.assertAlmostEqual(numbers(r[6])[0], n.d_mm, delta=0.006, msg=f"{body} {p.name}: nominal d")
                self.assertAlmostEqual(numbers(r[7])[0], p.d_mm, delta=0.05, msg=f"{body} {p.name}: d on the STL (Phase 4 gate)")
            self.assertIn(f"Voicing hash `{sz.voicing.version_hash}`", section)

    def test_the_build_of_the_rules_on_every_body(self):
        """Rule version 3 (owner's choice of 2026-11-19): every Stage 2 body has the ellipse cut with the roof cut
        square, the pipe at +8 degrees, the cone neck, the 3 mm mouth end and the pocket blend."""
        self.assertEqual(self.text.count("Build (in the hash): ellipse cut, 3 mm per side, shelf 0°; windway +8° against the body; cone neck, its outer flank along the pipe; pocket blend 12 mm."), 8)
        self.assertEqual(self.text.count("inlet height 3.00 mm"), 8)
        self.assertNotIn("Build: plain", self.text)
        # the neck stands behind the window: it must stay outside the 45 degree flare from the window rim
        self.assertEqual(self.text.count("0 points of the surface inside the 45° flare from the window rim"), 8)
        self.assertNotIn("nothing stands above the outer face", self.text)

    def test_the_pocket_blend_ends_on_the_chamber_wall_and_leaves_no_sliver(self):
        """The first build with the blend on every body left 0.06 mm of plastic on P2-80: the skirt had a fixed reach
        and did not meet the wall of a curved chamber. It now ends where it meets the wall."""
        self.assertEqual(self.text.count("| `pocket_blend` | pass |"), 8)
        thin = thinnest_plastic(self.text)
        self.assertEqual(len(thin), 8)
        self.assertGreaterEqual(min(thin), 1.15)            # the roof of the cone neck over the pipe: 1.2 mm by rule (owner, 2026-11-17)

    def test_the_left_subhole_slide_is_11_mm(self):
        """Owner decisions of 2026-11-18 (10 mm) and 2026-12-09 (11 mm, decision 29 a: the B5 hole beside it is larger)."""
        for body in ("P1-80", "P2-80", "P4-80"):
            section = self.text.split(f"### {body}\n")[1].split("\n### ")[0]
            self.assertIn("sub1 slides 11.00 mm from L_middle", section, body)

    def test_the_copies(self):
        self.assertIn("`P0-80-b` has the same triangles as `P0-80`", self.text)
        self.assertIn("`P0-80-c` has the same triangles as `P0-80`", self.text)


class TestStage3Report(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.text = read("stage3-synthetic-fitted-constants.md")

    def test_marked_synthetic(self):
        self.assertIn("**SYNTHETIC CONSTANTS.**", self.text.split("\n")[2])
        self.assertIn("Do not print these bodies", self.text)

    def test_bodies_and_kept_tubes(self):
        ids = [r[0] for r in table_after(self.text, "## Bodies")]
        self.assertEqual(ids, ["P0-65-r2", "P0-80-r2", "P0-95-r2", "P1-80-r2", "P2-80-r2", "P4-80-r2", "P0-88-r2"])
        self.assertEqual(self.text.count("(kept)"), 6 * 12)              # every hole of the six printed bodies
        self.assertNotIn("(CHANGED)", self.text)
        section = self.text.split("### P0-65-r2\n")[1].split("\n### ")[0]
        rows = {r[0]: r for r in table_after(section, "")}
        round1 = K.sizing.size_body(65.0, params=P)
        for h, tube in zip(round1.holes.solutions["print"], round1.holes.tubes_mm):
            self.assertAlmostEqual(numbers(rows[h.name][3])[0], tube, delta=0.051, msg=h.name)
            self.assertAlmostEqual(numbers(rows[h.name][7])[0], h.d_mm, delta=0.006, msg=f"{h.name}: round 1 print d")
        self.assertEqual([t for t in round1.holes.tubes_mm if t > 0], [])          # [0.5, 5.0] under the 3.0 mm floor, until 2026-12-06

    def test_blocks_and_verdict(self):
        for heading in ("## Unexpected failures", "## Expected failures", "## Warnings", "### Round-hole verdict (doc 04, Gate 2)"):
            self.assertEqual(self.text.count(heading + "\n"), 1, heading)
        # Open problem 19 closed (2026-11-18): with the 10 mm slide no round-2 body failed the edge gap, even with the
        # synthetic constants (k_hole 1.18, invented). Reopened by the left-hand rename and closed again on 2026-12-09
        # (decision 29 a): the 11 mm slide on the hand bodies, the 2026-11-18 places on P0.
        self.assertIn("7 of 7 bodies have no unexpected failure", self.text)
        self.assertNotIn("Why `hole_spacing` fails here", self.text)
        self.assertEqual(self.text.count("| `pocket_blend` | pass |"), 7)
        self.assertIn("The printed volume is kept (the default)", self.text)
        self.assertIn("never printed", self.text)


if __name__ == "__main__":
    unittest.main()
