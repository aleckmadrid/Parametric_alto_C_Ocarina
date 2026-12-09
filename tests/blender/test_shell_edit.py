"""Headless Blender tests of the shell-edit build (PROTOTYPE, ocarina_addon/shell_edit.py).

    blender -b --factory-startup --python tests/run_blender_tests.py -- TestShellEdit       (about 6 minutes)

The add-on makes the solid shell and the solid neck (the base), they are edited, and the add-on finishes the
body. Nobody sculpts in a background run: the edits are the programs of tools/shell_edit_trial.py. The
cavity-mode step is switched off here (it has its own tests), so `cavity_mode_computed` is left out of the
lists of failures.
"""
import json
import math
import pathlib
import sys
import unittest

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import bmesh  # noqa: E402
import bpy  # noqa: E402

from ocarina_addon import api, body as body_mod, checks_geo, kernel_bridge, meshutil, presets, report, shell_edit, voicing_geo  # noqa: E402
from tools import shell_edit_trial as trial  # noqa: E402

K = kernel_bridge.kernel()
P = kernel_bridge.load_params()
PRESET, V0 = "P4", 80.0
MM = 1e-3


def fresh_base():
    trial.reset_scene()
    base = shell_edit.build_base(PRESET, V0, params=P, verbose=False)
    return base, bpy.data.objects[base.object_names["shell"]], bpy.data.objects[base.object_names["neck"]]


def finish(shell, **kwargs):
    return shell_edit.finish(shell, params=P, cavity_mode_step=False, verbose=False, **kwargs)


def unexpected(body) -> list:
    return [c["name"] for c in checks_geo.unexpected_failures(body) if c["name"] != "cavity_mode_computed"]


def checks_of(body) -> dict:
    return {c["name"]: c for c in body.checks}


class TestShellEditBase(unittest.TestCase):
    """Step 1, and step 3 on a base that nobody edited: the body must be the one the one-step build makes."""

    @classmethod
    def setUpClass(cls):
        cls.one = api.build_body(PRESET, V0, params=P, cavity_mode_step=False, verbose=False)
        cls.base, cls.shell, cls.neck = fresh_base()
        cls.objects = {k: bpy.data.objects[n] for k, n in cls.base.object_names.items()}
        cls.state_before = cls.shell[shell_edit.BASE_PROPERTY]
        cls.body = finish(cls.shell)

    def test_the_base_is_two_solids_and_two_reference_objects(self):
        self.assertEqual(sorted(self.objects), ["chamber", "cuts", "neck", "shell"])
        for key in ("shell", "neck"):
            V, F = meshutil.arrays_from_mesh(self.objects[key].data)
            rep = meshutil.manifold_report(V, F)
            self.assertTrue(rep["manifold"] and rep["shells"] == 1, key)
            self.assertEqual(len(V) - len(F) // 2, 2, key)                       # a closed surface with no hole through it
            self.assertFalse(self.objects[key].hide_select, key)
        for key in ("chamber", "cuts"):
            self.assertTrue(self.objects[key].hide_select, key)
            self.assertEqual(self.objects[key].display_type, "WIRE", key)
        wall = P["hole_rules"]["wall_at_holes_mm"]
        self.assertAlmostEqual(meshutil.volume(*self.base.shell) / 1000.0,
                               meshutil.volume(*body_mod.plain_skin(self.base.cavity, wall)) / 1000.0, places=6)
        self.assertGreater(meshutil.volume(*self.base.shell), meshutil.volume(*self.base.air) + 40000.0)   # solid: not hollowed
        body_mod.check_chamber_inside(self.base.cavity, self.base.shell)        # does not raise

    def test_the_state_is_stored_on_the_shell(self):
        state = json.loads(self.state_before)
        self.assertEqual((state["body_id"], state["v0_cm3"], state["rating"], state["hole_key"]), ("P4-80", 80.0, "medium", "print"))
        self.assertEqual(state["preset"]["id"], "P4")
        self.assertEqual(state["voicing_hash"], K.sizing.size_body(V0, params=P).voicing.version_hash)
        self.assertEqual((state["neck"], state["chamber"], state["cuts"]), ("OCA_P4-80_neck", "OCA_P4-80_chamber", "OCA_P4-80_cuts"))
        self.assertIs(shell_edit.find_shell(self.neck), self.shell)
        self.assertIs(shell_edit.find_shell(self.shell), self.shell)
        self.assertIsNone(shell_edit.find_shell(self.objects["cuts"]))
        with self.assertRaises(ValueError):
            shell_edit.base_state(self.objects["cuts"])
        with self.assertRaises(ValueError):                                     # a stub has no shell to edit
            shell_edit.base_parts("S0", 25.0, params=P, verbose=False)

    def test_an_unedited_base_gives_the_one_step_body(self):
        a, b = self.body, self.one
        se = a.info["shell_edit"]
        self.assertEqual(se["rounds"], 1)
        self.assertTrue(se["has_neck"])
        self.assertEqual(a.voicing_hash, b.voicing_hash)
        self.assertEqual(a.body_id, "P4-80-edit")
        for ha, hb in zip(a.layout.holes, b.layout.holes):
            self.assertEqual(ha.name, hb.name)
            self.assertAlmostEqual(ha.d_mm, hb.d_mm, places=9, msg=ha.name)
            self.assertAlmostEqual(ha.wall_mm, hb.wall_mm, places=9, msg=ha.name)
            self.assertLess(float(np.linalg.norm(np.array(ha.centre) - np.array(hb.centre))), 1e-9, ha.name)
            self.assertLess(abs(se["holes"][ha.name]["added_mm"]), 1e-5, ha.name)
            self.assertLess(se["holes"][ha.name]["rim_relief_mm"], 1e-4, ha.name)
        self.assertAlmostEqual(meshutil.volume(*a.solid) / 1000.0, meshutil.volume(*b.solid) / 1000.0, places=4)
        self.assertAlmostEqual(a.air_capped_cm3, b.air_capped_cm3, places=5)
        self.assertEqual(unexpected(a), [])
        ca, cb = checks_of(a), checks_of(b)
        self.assertEqual(set(ca) - set(cb), {"shell_hole_walls", "shell_hole_rims", "windway_mouth_end"})
        for name in cb:
            self.assertEqual(ca[name]["status"], cb[name]["status"], name)
        for name in ("shell_hole_walls", "shell_hole_rims", "windway_mouth_end"):
            self.assertEqual(ca[name]["status"], "pass", name)
        self.assertIsNone(a.measurements["voicing"]["windway_mouth_blocked_after_mm"])
        self.assertIsNone(b.measurements["voicing"]["windway_mouth_blocked_after_mm"])
        self.assertNotIn("windway_mouth_end", cb)                                # a one-step body with an open pipe has no such line
        self.assertEqual(ca["wall_thickness"]["limit"], body_mod.SHELL_MIN_WALL_MM)
        self.assertEqual(cb["wall_thickness"]["limit"], 4.0)

    def test_the_wall_is_measured_on_every_preset(self):
        """On a base that nobody edited, every ray over every hole of every preset finds the shell, and finds it where
        the plain skin is. (A hole on the top line of the body sits on a line of the chamber's grid, and a ray that
        runs exactly through an edge of a mesh can slip between its triangles: such a ray is sent again from beside.)"""
        for pid in ("P1", "P2", "P3", "P4"):
            base = shell_edit.base_parts(pid, V0, params=P, verbose=False)
            envelope = meshutil.boolean(base.shell, base.neck, "UNION")[:2]
            over = body_mod.shell_over_holes(base.cavity, base.layout.holes, envelope, 4.0)
            self.assertEqual(len(over), 12, pid)
            for name, o in over.items():
                self.assertLess(abs(o["added_mm"]), 1e-4, f"{pid} {name}")
                self.assertAlmostEqual(o["wall_axis_mm"], 4.0, delta=0.02, msg=f"{pid} {name}")

    def test_the_base_is_hidden_and_kept(self):
        for key in ("shell", "neck", "chamber", "cuts"):
            self.assertTrue(self.objects[key].hide_viewport, key)
        self.assertEqual(self.shell[shell_edit.BASE_PROPERTY], self.state_before)
        result = bpy.data.objects["OCA_P4-80-edit"]
        self.assertEqual(result["oca_voicing_hash"], self.body.voicing_hash)
        self.assertIn("OCA_P4-80-edit_air", bpy.data.objects)


class TestShellEditSculpt(unittest.TestCase):
    """A base that was edited all over: a longer tail, a boss over one hole, a groove across another, relief,
    a thicker neck."""

    @classmethod
    def setUpClass(cls):
        cls.base, cls.shell, cls.neck = fresh_base()
        cls.edits = [edit(cls.base, cls.shell, cls.neck) for edit in trial.EDITS["sculpt"]]
        cls.outer = shell_edit.user_meshes(cls.shell)
        cls.body = finish(cls.shell)
        cls.se = cls.body.info["shell_edit"]
        cls.m = cls.body.measurements
        cls.checks = checks_of(cls.body)

    def test_it_finishes_with_no_unexpected_failure(self):
        self.assertEqual(unexpected(self.body), [])
        for name in ("topology", "booleans", "voicing_hash", "voicing_dimensions", "voicing_orientation", "voicing_keepouts",
                     "wall_thickness", "volume_capped_air", "volume_cavity_mesh", "hole_sizes_phase4_gate", "hole_axes",
                     "hole_spacing", "hole_to_voicing", "windway_floor_lip", "windway_mouth_end", "pocket_blend"):
            self.assertEqual(self.checks[name]["status"], "pass", name)
        self.assertEqual(self.body.voicing_hash, self.base.sizing.voicing.version_hash)        # the voicing is the base's
        self.assertLessEqual(self.se["rounds"], 4)

    def test_the_walls_were_measured_and_the_holes_sized_for_them(self):
        walls = {n: o["wall_mean_mm"] for n, o in self.se["holes"].items()}
        self.assertGreater(walls["R_ring"], 5.5)                                 # the 1.5 mm boss, plus relief
        self.assertTrue(all(3.5 < w < 6.5 for w in walls.values()), walls)
        old = {r.name: r.d_mm for r in body_mod.cut_rows(self.base.sizing, "print")}
        new = {h.name: h for h in self.body.layout.holes}
        self.assertGreater(new["R_ring"].d_mm, old["R_ring"] + 0.4)             # a deeper hole must be wider
        for n, h in new.items():
            self.assertAlmostEqual(h.wall_mm, walls[n], delta=body_mod.SHELL_DEPTH_TOL_MM, msg=n)
            self.assertAlmostEqual(self.se["holes"][n]["d_base_mm"], old[n], places=9)
        # measured again, on the chamber and the layout of the finished body
        again = body_mod.shell_over_holes(self.body.cavity, self.body.layout.holes, self.body.envelope, 4.0)
        for n, h in new.items():
            self.assertAlmostEqual(again[n]["wall_mean_mm"], h.wall_mm, delta=body_mod.SHELL_DEPTH_TOL_MM, msg=n)
        # the holes on the mesh are the kernel's, and the wall on each axis is the one that was measured before the cuts
        for r in self.m["holes"]:
            self.assertLess(abs(r["d_error_mm"]), 0.05, r["name"])
            self.assertLess(abs(r["chimney_error_mm"]), 0.05, r["name"])
            self.assertAlmostEqual(r["chimney_reference_mm"], self.se["holes"][r["name"]]["wall_axis_mm"] + r["tube_kernel_mm"], places=9)

    def test_the_scale_is_on_pitch_only_because_the_holes_changed(self):
        """The kernel's model with the diameters MEASURED on the finished body and the walls measured on the shell."""
        sz = self.body.sizing
        rows = sz.holes.solutions["print"]
        by = {r["name"]: r for r in self.m["holes"]}
        walls = body_mod.shell_over_holes(self.body.cavity, self.body.layout.holes, self.body.envelope, 4.0)
        d = [by[r.name]["d_measured_mm"] * MM for r in rows]
        ch = [(walls[r.name]["wall_mean_mm"] + r.tube_mm) * MM for r in rows]
        v0 = self.m["volume"]["capped_air_built_cm3"] * 1e-6
        f = K.holes.predict_scale(sz.X_w_mm * MM, v0, d, ch, rows[0].k_hole, sz.c_m_s)
        cents = [K.ocarina_kernel.cents(a, b) for a, b in zip(f, sz.f_targets_hz)]
        self.assertLess(max(abs(c) for c in cents), 2.0, cents)
        before = trial.scale_without_resizing(self.base, self.body)
        self.assertLess(min(before), -40.0, before)                             # with the base's holes: about 50 cents flat
        self.assertLess(abs(before[0]), 5.0)                                    # A4 (all closed) hardly moves

    def test_the_chamber_gave_way_to_the_deeper_holes(self):
        vol = self.m["volume"]
        self.assertLess(abs(vol["capped_air_measured_cm3"] / V0 - 1.0), 0.005)
        self.assertLess(abs(vol["capped_air_built_cm3"] / V0 - 1.0), 0.005)
        # the STL measure and the air mesh hold the same air (the cap box once charged P4's thumb hole: -0.13 %)
        self.assertLess(abs(vol["capped_air_measured_cm3"] / vol["capped_air_built_cm3"] - 1.0), 5e-4)
        self.assertLess(vol["cavity_mesh_cm3"], self.se["chamber_base_cm3"] - 0.1)
        self.assertAlmostEqual(self.se["chamber_base_cm3"], self.base.sizing.cavity_volume_for_mesh_cm3, places=9)
        self.assertLess(self.body.cavity.length_mm, self.base.cavity.length_mm)

    def test_the_outside_is_the_users(self):
        one_len = float(np.ptp(self.base.shell[0][:, 0]))
        self.assertGreater(float(np.ptp(self.body.solid[0][:, 0])), one_len + 20.0)             # the tail is 25 mm longer
        self.assertGreater(self.se["shell_cm3"], meshutil.volume(*self.base.shell) / 1000.0 + 5.0)
        self.assertGreater(meshutil.volume(*self.outer[1]), meshutil.volume(*self.base.neck) * 1.05)   # the thicker neck
        self.assertGreater(self.m["wall"]["shell_min_mm"], 3.0)

    def test_the_soft_checks_warn_and_never_fail(self):
        self.assertEqual(self.checks["shell_hole_walls"]["status"], "warn")
        self.assertIn("R_ring", self.checks["shell_hole_walls"]["message"])
        self.assertEqual(self.checks["shell_hole_rims"]["status"], "warn")
        self.assertIn("L_middle", self.checks["shell_hole_rims"]["message"])
        self.assertGreater(self.se["holes"]["L_middle"]["rim_relief_mm"], 0.8)                   # the groove crosses its rim
        self.assertEqual(self.se["pushed_above_pad_limit"], {})                                  # no hole grew past its pad limit
        self.assertNotIn("pushed above the finger-pad limit", self.checks["shell_hole_walls"]["message"])
        self.assertNotIn("shell_hole_walls", [c["name"] for c in checks_geo.unexpected_failures(self.body)])
        self.assertIn("shell_hole_walls", [c["name"] for c in checks_geo.warnings(self.body)])

    def test_the_report_has_the_edited_shell(self):
        text = report.body_report(self.body, 1.0, "Written by a test.")
        self.assertIn("## Edited shell (shell-edit build, prototype)", text)
        self.assertIn("| R_ring | 5.", text)
        self.assertIn("sizing rounds", text)

    def test_finishing_again_after_another_edit(self):
        """The base is kept: the user edits on and finishes again."""
        self.assertTrue(self.shell.hide_viewport)
        trial.boss(self.base, self.shell, self.neck, name="R_index", height_mm=1.0)
        again = finish(self.shell, run_checks=False)
        self.assertTrue(self.shell.hide_viewport)                                # hidden again after the second finish
        self.assertGreater(again.info["shell_edit"]["holes"]["R_index"]["wall_mean_mm"],
                           self.se["holes"]["R_index"]["wall_mean_mm"] + 0.5)
        self.assertEqual(len([o for o in bpy.data.objects if o.name.startswith("OCA_P4-80-edit")]), 3)   # body, air, cavity: once


class TestShellEditRemesh(unittest.TestCase):
    """The shell and the neck as a sculpting session leaves them: another mesh altogether (voxel remesh) and a
    displacement, both as modifiers that are still on the objects when the body is finished."""

    @classmethod
    def setUpClass(cls):
        cls.base, cls.shell, cls.neck = fresh_base()
        trial.sculpt_modifiers(cls.base, cls.shell, cls.neck)
        cls.body = finish(cls.shell)

    def test_it_finishes_from_another_mesh(self):
        se = self.body.info["shell_edit"]
        self.assertGreater(se["shell_triangles"], 3 * len(self.base.shell[1]))   # the modifiers were applied
        self.assertEqual(len(self.shell.modifiers), 2)                            # and are still on the object
        self.assertEqual(unexpected(self.body), [])
        vol = self.body.measurements["volume"]
        self.assertLess(abs(vol["capped_air_measured_cm3"] / V0 - 1.0), 0.005)
        self.assertLessEqual(se["rounds"], 5)
        walls = [o["wall_mean_mm"] for o in se["holes"].values()]
        self.assertTrue(all(3.7 < w < 5.0 for w in walls), walls)
        for r in self.body.measurements["holes"]:
            self.assertLess(abs(r["d_error_mm"]), 0.05, r["name"])


class TestShellEditTooFar(unittest.TestCase):
    """Edits that went too far are refused with the reason, or fail a named check."""

    def test_a_shell_that_is_not_a_closed_solid(self):
        base, shell, neck = fresh_base()
        bm = bmesh.new()
        bm.from_mesh(shell.data)
        bm.faces.ensure_lookup_table()
        bmesh.ops.delete(bm, geom=[bm.faces[100]], context="FACES")
        bm.to_mesh(shell.data)
        bm.free()
        with self.assertRaisesRegex(meshutil.GeometryError, "the shell is not a closed surface: 3 open edges"):
            finish(shell)

    def test_the_chamber_must_stay_inside(self):
        base, shell, neck = fresh_base()
        shell.location = (0.0, 6.0, 0.0)                                         # the object is moved, not its vertices
        with self.assertRaisesRegex(meshutil.GeometryError, "the chamber comes through the shell near"):
            finish(shell)

    def test_the_neck_must_touch_the_shell(self):
        base, shell, neck = fresh_base()
        neck.location = (0.0, -80.0, 0.0)
        with self.assertRaisesRegex(meshutil.GeometryError, "the neck does not touch the shell"):
            finish(shell)

    def test_an_object_that_is_not_a_base(self):
        trial.reset_scene()
        ob = bpy.data.objects.new("x", bpy.data.meshes.new("x"))
        with self.assertRaisesRegex(ValueError, "not the shell of a base"):
            shell_edit.finish(ob)

    def test_a_calibrated_finish_keeps_the_bases_voicing(self):
        # fitted constants (SYNTHETIC, with an invented eta_w for this base's hash, as if measured on the plain build of
        # P4) size the edited shell's holes for the wall measured at each one; loading them does not make the base stale,
        # because the voicing stays the base's
        base, shell, neck = fresh_base()
        h = base.state["voicing_hash"]
        ctx = presets.calibration_context(base.state["preset"])
        cal = K.calibration.load_calibration(ROOT / "calibration" / "synthetic-fitted-constants.toml")
        cal.voicings = {h: {"eta_w": 0.8, "voicing_context": ctx["voicing_context"]}}
        cal.psi[PRESET] = {hole["name"]: 1.05 for hole in P["fingering"]["holes"]}
        cal.layouts[PRESET] = ctx["layout"]
        body = finish(shell, calibration=cal)
        self.assertEqual(body.voicing_hash, h)
        self.assertEqual(body.params["hole_key"], "fitted")
        # Nobody edited this shell: its outside is the plain build's, so the plain build's constants match exactly.
        info = body.info["calibration_info"]
        self.assertEqual((info["eta_w"], info["eta_w_source"], info["eta_w_match"], info["psi_match"]),
                         (0.8, "measured", "exact", "exact"))
        ident = body.info["shell_edit"]["calibration_identity"]
        self.assertEqual((ident["voicing"], ident["layout"], ident["holes_moved"]), (None, None, []))
        self.assertLess(max(ident["voicing_moved_mm"], ident["layout_moved_mm"]), 0.01)
        self.assertTrue(all(r.psi == 1.05 for r in body.sizing.holes.solutions["fitted"]))
        self.assertTrue(body.info["synthetic"])
        self.assertEqual(unexpected(body), [])
        over = body.info["shell_edit"]["holes"]
        for r in body.sizing.holes.solutions["fitted"]:
            self.assertAlmostEqual(r.wall_mm, over[r.name]["wall_sized_mm"], delta=body_mod.SHELL_DEPTH_TOL_MM, msg=r.name)

    def test_the_calibration_identity_sees_edits_at_the_window_and_the_holes_only(self):
        base, shell, neck = fresh_base()
        V, N = trial.vertices(shell), trial.normals_of(shell)
        o = np.asarray(base.voicing.frame[0], float)

        def bump(at, height_mm, width_mm):
            d = np.linalg.norm(V - V[at], axis=1)
            trial.set_vertices(shell, V + (height_mm * np.exp(-(d / width_mm) ** 2))[:, None] * N)
            return shell_edit.calibration_identity(base.state, shell_edit.user_meshes(shell), P)

        pts = [trial.outer_point(h) for h in base.layout.holes] + [o]
        far = np.min([np.linalg.norm(V - p, axis=1) for p in pts], axis=0)
        remote = bump(int(np.argmax(far)), 1.0, 4.0)                            # relief far from every hole and the window
        self.assertGreater(far.max(), 20.0)
        self.assertEqual((remote["voicing"], remote["layout"]), (None, None))
        window = bump(int(np.argmin(np.linalg.norm(V - o, axis=1))), 0.5, 2.0)   # beside the window
        self.assertIsNotNone(window["voicing"])
        self.assertGreater(window["voicing_moved_mm"], 0.3)
        h = max(base.layout.holes, key=lambda h: np.linalg.norm(trial.outer_point(h) - o))
        rim = bump(int(np.argmin(np.linalg.norm(V - trial.outer_point(h), axis=1))), 0.5, 1.5)   # on the rim of the hole furthest away
        self.assertIsNone(rim["voicing"])
        self.assertIsNotNone(rim["layout"])
        self.assertIn(h.name, rim["holes_moved"])
        self.assertEqual(shell_edit.calibration_identity(base.state, shell_edit.user_meshes(shell), P), rim)   # the same edit again

    def test_an_unedited_bowl_base_is_not_its_plain_build(self):
        # P4-bowl's plain build has the uneven wall; its edit base has the even wall. So even an unedited base is another
        # outside at the window (the bowl is cut through it) and at the holes than the build its constants come from.
        base = shell_edit.base_parts("P4-bowl", V0, params=P, verbose=False)
        ident = shell_edit.calibration_identity(base.state, (base.shell, base.neck), P)
        self.assertIsNotNone(ident["voicing"])
        self.assertIsNotNone(ident["layout"])

    def test_a_carved_shell_fails_the_wall_check(self):
        base, shell, neck = fresh_base()
        V, N = trial.vertices(shell), trial.normals_of(shell)
        pts = [trial.outer_point(h) for h in base.layout.holes] + [np.asarray(base.voicing.frame[0], float)]
        far = np.min([np.linalg.norm(V - p, axis=1) for p in pts], axis=0)
        i = int(np.argmax(far))                                                  # the place furthest from every hole and the window
        self.assertGreater(far[i], 20.0)
        d = np.linalg.norm(V - V[i], axis=1)
        trial.set_vertices(shell, V - (3.1 * np.exp(-(d / 5.0) ** 2))[:, None] * N)        # 0.9 mm is left: under three printed walls
        body = finish(shell)
        self.assertEqual(unexpected(body), ["wall_thickness"])
        c = checks_of(body)["wall_thickness"]
        self.assertLess(c["value"], body_mod.SHELL_MIN_WALL_MM)
        self.assertIn("edited shell: at least 1.32 mm, three printed walls", c["message"])
        self.assertEqual(body.info["shell_edit"]["rounds"], 1)                   # no hole is near: nothing was sized again

    def test_a_neck_longer_than_the_pipe_fails_a_named_check(self):
        base, shell, neck = fresh_base()
        v, vs = base.sizing.voicing, base.voicing
        zc = voicing_geo.windway_centre_z(v)
        o, fx, fy, fz = voicing_geo.pitched_frame(vs.frame, zc, float(vs.info["stub_pitch_deg"]))
        R = np.stack([fx, fy, fz], axis=1)
        Q = (trial.vertices(neck) - o) @ R
        xw = Q[:, 0] + v.window_length_mm
        Q[:, 0] -= 6.0 * np.clip(-(xw + 0.5 * v.windway_length_mm) / (0.5 * v.windway_length_mm), 0.0, 1.0)
        trial.set_vertices(neck, Q @ R.T + o)
        body = finish(shell)
        self.assertEqual(sorted(unexpected(body)), ["topology", "windway_mouth_end"])
        c = checks_of(body)["windway_mouth_end"]
        self.assertIn("the pipe is CLOSED at the mouth end", c["message"])
        # the value is where the plastic begins: the pipe cutter reaches about 1 mm past the end of the pipe, no further
        self.assertGreater(c["value"], 0.5)
        self.assertLess(c["value"], 2.5)


def sharp_share(air, before, degrees: float = 15.0) -> float:
    """The share of the edges between two new triangles (further than 0.02 mm from the mesh before) that fold by more
    than degrees: a measure of teeth and steps on a cut surface."""
    from mathutils import Vector
    V, F = np.asarray(air[0], float), np.asarray(air[1])
    tree = meshutil.bvh(*before)
    new = np.array([tree.find_nearest(Vector(c))[3] > 0.02 for c in V[F].mean(axis=1)])
    n = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]])
    n /= np.maximum(np.linalg.norm(n, axis=1), 1e-18)[:, None]
    e = np.sort(np.stack([F[:, [0, 1]], F[:, [1, 2]], F[:, [2, 0]]], axis=1), axis=2).reshape(-1, 2)
    fid = np.repeat(np.arange(len(F)), 3)
    order = np.lexsort((e[:, 1], e[:, 0]))
    e, fid = e[order], fid[order]
    same = (e[1:] == e[:-1]).all(axis=1)
    a, b = fid[:-1][same], fid[1:][same]
    keep = new[a] & new[b]
    return float(((n[a] * n[b]).sum(axis=1)[keep] < np.cos(np.radians(degrees))).mean())


class TestThumbPatch(unittest.TestCase):
    """Thumb patches on the inside (thumb_patch_wall_mm): the chamber pushed out around the thumb holes until the patch
    wall is left, the loft elsewhere and the outside untouched."""

    @classmethod
    def setUpClass(cls):
        cls.preset = presets.get_preset("P4-bowl")
        cls.base = shell_edit.base_parts(cls.preset, V0, params=P, verbose=False)
        (skin, _), _ = shell_edit._uneven_of(cls.preset, cls.base, P)        # 6 mm on the thumb face
        cls.tree = meshutil.bvh(*skin)
        cls.thumbs = [h for h in cls.base.layout.holes if h.deck == "bottom"]
        cls.V, cls.depth = body_mod.thumb_pockets(cls.base.cavity, cls.base.layout.holes, cls.tree, 2.0, 10.0)

    def test_the_patch_wall_at_the_thumbs_and_the_loft_elsewhere(self):
        L, F = np.asarray(self.base.cavity.V, float), self.base.cavity.F
        N = meshutil.vertex_normals(L, F)
        d = np.min([np.linalg.norm(L - np.asarray(h.centre, float), axis=1) for h in self.thumbs], axis=0)
        moved = np.linalg.norm(self.V - L, axis=1)
        self.assertEqual(len(self.thumbs), 2)
        self.assertTrue(np.all(moved[d > 10.0 + body_mod.THUMB_PATCH_FADE_MM + 1e-6] == 0.0))
        for i in np.nonzero(d < 9.0)[0][::5]:                               # what is left to the outside
            hit = meshutil.ray_hits(self.tree, self.V[i] + N[i] * 1e-3, N[i], 60.0, limit=1)
            self.assertAlmostEqual(hit[0][0] + 1e-3, 2.0, delta=1e-3)
        for h in self.thumbs:
            self.assertAlmostEqual(self.depth[h.name], 4.0, delta=0.1)       # 6 mm thumb face, 2 mm patch
        self.assertGreater(meshutil.volume(self.V, F), meshutil.volume(L, F))   # the pockets are air the loft must give back

    def test_the_balance_walls_take_the_air_back_clear_of_holes_and_window(self):
        L, F, vs, v = np.asarray(self.base.cavity.V, float), self.base.cavity.F, self.base.voicing, self.base.sizing.voicing
        plain = meshutil.boolean((L, F), vs.pocket, "UNION")
        target = meshutil.volume(plain[0], plain[1]) / 1000.0              # what the plain loft holds
        Vb, rec = body_mod.balance_walls(self.base.cavity, self.V, vs, v, self.base.layout.holes, target,
                                         10.0 + body_mod.THUMB_PATCH_FADE_MM)
        air = meshutil.boolean((Vb, F), vs.pocket, "UNION")
        self.assertAlmostEqual(meshutil.volume(air[0], air[1]) / 1000.0, target, delta=1e-4)
        self.assertAlmostEqual(rec["cm3"], (meshutil.volume(self.V, F) - meshutil.volume(L, F)) / 1000.0, delta=1e-3)
        self.assertGreater(rec["mm"], 0.0)
        o, fx = np.asarray(vs.frame[0], float), np.asarray(vs.frame[1], float)
        keep = np.linalg.norm(L - (o - 0.5 * v.window_length_mm * fx), axis=1) < body_mod.BALANCE_WINDOW_CLEAR_MM
        for h in self.base.layout.holes:
            r = 10.0 + body_mod.THUMB_PATCH_FADE_MM if h.deck == "bottom" else 0.5 * h.d_mm + body_mod.BALANCE_HOLE_CLEAR_MM
            keep |= np.linalg.norm(L - np.asarray(h.centre, float), axis=1) < r
        self.assertTrue(np.array_equal(Vb[keep], self.V[keep]))            # the hole walls and the window are untouched

    def test_the_partitions_take_the_air_back_clear_of_the_labium(self):
        from ocarina_addon import partitions
        L, F, vs, v = np.asarray(self.base.cavity.V, float), self.base.cavity.F, self.base.voicing, self.base.sizing.voicing
        plain = meshutil.boolean((L, F), vs.pocket, "UNION")
        pocketed = meshutil.boolean((self.V, F), vs.pocket, "UNION")
        target = meshutil.volume(plain[0], plain[1])                        # the walls must take back what the pockets added
        air, rec = partitions.cut_to_target(pocketed[:2], self.base.layout.holes, vs.frame[0], -np.asarray(vs.frame[3], float),
                                            v.keepout_inside_mm, target)
        self.assertAlmostEqual(meshutil.volume(*air), target, delta=partitions.VOLUME_TOL_MM3)
        rep = meshutil.manifold_report(*air)
        self.assertTrue(rep["manifold"] and rep["shells"] == 1)
        self.assertEqual(sorted(rec["walls"]), ["L_thumb", "R_thumb"])
        for w in rec["walls"].values():
            self.assertGreaterEqual(w["to_labium_mm"], v.keepout_inside_mm)
            self.assertTrue(0.2 < w["blocked_share"] < 0.7)                # a partial wall: air passes over it
        self.assertGreater(rec["removed_cm3"], 3.0)
        self.assertEqual(rec["crossings"], 0)
        # smooth walls: the first field (until 2026-12-06) folded 3 to 4 % of the prefab walls' edges, in teeth at the side walls
        self.assertLess(sharp_share(air, pocketed[:2]), 0.01)

    def test_the_sheet_divides_the_chamber_under_the_finger_holes(self):
        from ocarina_addon import partitions
        F, vs, v = self.base.cavity.F, self.base.voicing, self.base.sizing.voicing
        pocketed = meshutil.boolean((self.V, F), vs.pocket, "UNION")[:2]
        air, rec = partitions.cut_sheet(pocketed, self.base.layout.holes, vs.frame[0], vs.frame[1], v.keepout_inside_mm)
        rep = meshutil.manifold_report(*air)
        self.assertTrue(rep["manifold"] and rep["shells"] == 1)             # one chamber: the air passes round the free edges
        self.assertEqual(rec["crossings"], 0)
        self.assertAlmostEqual(meshutil.volume(*pocketed) - meshutil.volume(*air), 1000.0 * rec["removed_cm3"], delta=1.0)
        self.assertGreater(rec["removed_cm3"], 1.0)
        self.assertAlmostEqual(meshutil.volume(*rec["solid"]) / 1000.0, rec["removed_cm3"], delta=0.05)   # the sheet's own solid
        self.assertAlmostEqual(rec["finger_side_share"], partitions.SHEET_FINGER_SHARE, delta=0.01)
        self.assertGreaterEqual(rec["to_labium_mm"], v.keepout_inside_mm)
        deck = {h.name: h.deck for h in self.base.layout.holes}
        sides = {n: h["side"] for n, h in rec["holes_over"].items() if h["share_of_bore"] > 0.5}
        over = sum(h["share_of_bore"] for n, h in rec["holes_over"].items() if deck[n] == "top")
        self.assertGreaterEqual(over, 2.0)                                  # the sheet lies under the finger holes (bores' worth)
        for n, side in sides.items():                                       # every hole opens on its own side of the sheet
            self.assertEqual(side, "thumb" if deck[n] == "bottom" else "finger")
        lo, hi = partitions.SHEET_PART_COVER                                # no thumb bore half behind the sheet (the first sheet's
        for n, h in rec["holes_over"].items():                              # edge crossed R_thumb's bore on the prefab)
            self.assertFalse(deck[n] == "bottom" and lo < h["share_of_bore"] < hi, n)
        self.assertTrue(rec["bays"] or rec["start_moved_for"])              # this body's sheet has to give way to a thumb bore
        self.assertLess(sharp_share(air, pocketed), 0.01)
        with self.assertRaisesRegex(ValueError, "keep-out"):
            partitions.cut_sheet(pocketed, self.base.layout.holes, vs.frame[0], vs.frame[1], 30.0)

    def test_a_ramped_underside_hangs_less(self):
        """thumb_partition_underside_deg: printed standing on the bulb, the walls' bed side is a ramp, not a shelf."""
        from mathutils import Vector
        from ocarina_addon import partitions
        L, F, vs, v = np.asarray(self.base.cavity.V, float), self.base.cavity.F, self.base.voicing, self.base.sizing.voicing
        pocketed = meshutil.boolean((self.V, F), vs.pocket, "UNION")[:2]
        target = meshutil.volume(*meshutil.boolean((L, F), vs.pocket, "UNION")[:2])
        tree = meshutil.bvh(*pocketed)

        def hanging(underside):                                             # wall surface under 45 degrees, bulb (-x) on the bed
            (V, G), rec = partitions.cut_to_target(pocketed, self.base.layout.holes, vs.frame[0], -np.asarray(vs.frame[3], float),
                                                   v.keepout_inside_mm, target, underside_deg=underside)
            self.assertAlmostEqual(meshutil.volume(V, G), target, delta=partitions.VOLUME_TOL_MM3)
            self.assertTrue(meshutil.manifold_report(V, G)["manifold"] and rec["crossings"] == 0)
            V, G = np.asarray(V, float), np.asarray(G)
            n = np.cross(V[G[:, 1]] - V[G[:, 0]], V[G[:, 2]] - V[G[:, 0]])  # out of the air: the plastic's normal is -n
            area = 0.5 * np.linalg.norm(n, axis=1)
            wall = np.array([tree.find_nearest(Vector(c))[3] > 0.02 for c in V[G].mean(axis=1)])
            return float(area[wall & (n[:, 0] > 2.0 * area * np.sin(np.radians(47.0)))].sum()), rec

        plain, rec0 = hanging(None)
        ramped, rec = hanging(45.0)
        self.assertEqual(rec["underside_deg"], 45.0)
        self.assertLess(ramped, 0.7 * plain)
        for n, w in rec["walls"].items():                                   # the ramp is plastic: for the same volume the wall is
            self.assertLess(w["top_z_mm"], rec0["walls"][n]["top_z_mm"])     # lower and blocks less (so the trial fixes the share)
            self.assertLess(w["blocked_share"], rec0["walls"][n]["blocked_share"])
        with self.assertRaisesRegex(ValueError, "underside"):
            partitions.cut_to_target(pocketed, self.base.layout.holes, vs.frame[0], -np.asarray(vs.frame[3], float),
                                     v.keepout_inside_mm, target, underside_deg=10.0)

    def test_the_printable_wall_blocks_its_fixed_share(self):
        """The trial "spencer-printable" (docs/14, hand-over decision 17): the ramped underside with
        thumb_partition_blocked_share. Each wall is solved to its share of the section; the volume is not balanced."""
        from ocarina_addon import partitions
        L, F, vs, v = np.asarray(self.base.cavity.V, float), self.base.cavity.F, self.base.voicing, self.base.sizing.voicing
        pocketed = meshutil.boolean((self.V, F), vs.pocket, "UNION")[:2]
        target = meshutil.volume(*meshutil.boolean((L, F), vs.pocket, "UNION")[:2])
        cut = lambda share: partitions.cut_to_target(pocketed, self.base.layout.holes, vs.frame[0], -np.asarray(vs.frame[3], float),
                                                     v.keepout_inside_mm, target, underside_deg=45.0, blocked_share=share)
        (V, G), rec = cut(0.20)
        self.assertTrue(meshutil.manifold_report(V, G)["manifold"] and rec["crossings"] == 0)
        self.assertIsNone(rec["beta"])                                       # no height shared by both walls
        self.assertEqual((rec["target_blocked_share"], rec["underside_deg"]), (0.20, 45.0))
        self.assertEqual(len(rec["walls"]), 2)
        for n, w in rec["walls"].items():
            self.assertGreaterEqual(w["blocked_share"], 0.20, n)
            self.assertLessEqual(w["blocked_share"], 0.21, n)
        self.assertLess(meshutil.volume(V, G), meshutil.volume(*pocketed))   # the walls took air and nothing gave it back
        with self.assertRaisesRegex(ValueError, "blocked share"):
            cut(1.0)

    def test_the_floor_follows_the_chamber_and_clears_a_named_thumb(self):
        """chamber_sheet_follow, _edge_gap_mm, _clear: the Ocarina of Time's floor (docs/14)."""
        from ocarina_addon import partitions
        F, vs, v = self.base.cavity.F, self.base.voicing, self.base.sizing.voicing
        pocketed = meshutil.boolean((self.V, F), vs.pocket, "UNION")[:2]
        air, rec = partitions.cut_sheet(pocketed, self.base.layout.holes, vs.frame[0], vs.frame[1], v.keepout_inside_mm, 0.8,
                                        start=-30.0, end=50.0, edge_gap=7.5, follow=True, finger_share=0.43, clear=("R_thumb",))
        rep = meshutil.manifold_report(*air)
        self.assertTrue(rep["manifold"] and rep["shells"] == 1 and rec["crossings"] == 0)
        self.assertAlmostEqual(meshutil.volume(*rec["solid"]) / 1000.0, rec["removed_cm3"], delta=0.05)
        self.assertAlmostEqual(rec["finger_side_share"], 0.43, delta=0.01)
        self.assertTrue(rec["follows_depth"] and rec["z_range_mm"][1] - rec["z_range_mm"][0] > 1.0)   # not flat
        self.assertIn("R_thumb", rec["bays"])                               # cleared though the floor would cover it whole
        self.assertEqual(rec["through_openings"], 1)                        # a hole through the floor, not a notch in its edge
        self.assertNotIn("R_thumb", rec["holes_over"])
        self.assertGreaterEqual(rec["holes_over"]["L_thumb"]["share_of_bore"], partitions.SHEET_PART_COVER[1])
        self.assertGreaterEqual(rec["to_labium_mm"], v.keepout_inside_mm)
        # chamber_sheet_lean_per_mm: the floor leans across the body and still divides the air as asked
        lean = partitions.cut_sheet(pocketed, self.base.layout.holes, vs.frame[0], vs.frame[1], v.keepout_inside_mm, 0.8, start=-30.0,
                                    end=50.0, edge_gap=7.5, follow=True, finger_share=0.43, clear=("R_thumb",), lean=-0.0078)[1]
        self.assertGreater(lean["z_range_mm"][1] - lean["z_range_mm"][0], rec["z_range_mm"][1] - rec["z_range_mm"][0] + 1.0)
        self.assertAlmostEqual(lean["finger_side_share"], 0.43, delta=0.01)
        self.assertEqual(lean["crossings"], 0)

    def test_a_pocket_leaves_the_window_bowl_its_plastic(self):
        from types import SimpleNamespace
        v = SimpleNamespace(bowl_under_mm=4.0, bowl_depth_mm=2.2, window_length_mm=9.0, bowl_centre_xw_mm=10.0,
                            bowl_half_length_mm=12.0, bowl_half_width_mm=14.5, bowl_rim_out_mm=1.5)
        keep = body_mod.bowl_plastic(SimpleNamespace(frame=((0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1))), v, 2.0)
        across = [keep(np.array([1.0, y, 3.0]), 9.0) for y in (0.0, 15.9, 17.0, 18.1, 30.0)]   # the rim ends 16.0 mm across
        self.assertEqual(across[:2] + across[3:], [6.2, 6.2, 2.0, 2.0])                     # the bowl's plastic; the patch wall
        self.assertTrue(2.0 < across[2] < 6.2)
        self.assertEqual([keep(np.array([1.0, y, 3.0]), 0.0) for y in (0.0, 17.0)], [2.0, 2.0])       # the hole keeps its wall
        self.assertLess(keep(np.array([1.0, 16.5, 3.0]), 0.2), across[2])                    # ... and grows from there
        self.assertTrue(2.0 < keep(np.array([1.0, 0.0, 3.0]), 1.0) < 6.2)                    # under the bowl too: no cliff
        V = body_mod.thumb_pockets(self.base.cavity, self.base.layout.holes, self.tree, 2.0, 10.0, keep=lambda p, clear: 1e3)[0]
        np.testing.assert_allclose(V, np.asarray(self.base.cavity.V, float))                # nothing to spare: no pocket

    def test_partition_rejects_a_thumb_rim_that_crosses_the_labium_keepout(self):
        from types import SimpleNamespace
        from ocarina_addon import partitions

        thumb = SimpleNamespace(name="L_thumb", deck="bottom", centre=(-8, 0, 0), d_mm=12)
        with self.assertRaisesRegex(ValueError, "no room for the partition beside L_thumb"):
            partitions.wall_centres([thumb], 0.0, 10.0, 3.0, 5.0)

    def test_the_limit(self):
        with self.assertRaisesRegex(ValueError, "thumb_patch_wall_mm needs"):   # under the 1.32 mm shell minimum
            api.build_body(dict(self.preset, thumb_patch_wall_mm=1.0), V0, params=P, run_checks=False, cavity_mode_step=False,
                           verbose=False)

    def test_trial_keys_that_cannot_be_built_together_are_refused(self):
        """2026-12-09: the balance with a sheet ended in a misleading message; ducts under another sizing were left out of it."""
        build = lambda preset, **kw: api.build_body(preset, V0, params=P, run_checks=False, cavity_mode_step=False, verbose=False, **kw)
        with self.assertRaisesRegex(ValueError, "thumb_patch_balance cannot be built together"):
            build(dict(self.preset, thumb_patch_balance=True, chamber_sheet_mm=0.8))
        with self.assertRaisesRegex(ValueError, "sheet_passages .*kernel's own sizing"):     # P4: no uneven wall, which would size first
            build(dict(presets.get_preset("P4"), chamber_sheet_mm=0.8, sheet_passages={"R_thumb": dict(kind="duct", length_mm=19.5)}),
                  sizing_fn=lambda L, walls=None: None)


class TestShellOverHolesFold(unittest.TestCase):
    """The plain skin (the chamber moved out along vertex normals) folds over an inside corner tighter than the wall;
    the wall at a hole is measured to the skin, not to the fold (P4-bowl-sculpt at 65 cm3 read 2.89 mm for 2.0)."""

    def test_the_wall_is_measured_past_the_fold(self):
        import types
        wall, s2 = 4.0, 4.0 * np.sqrt(2.0)
        c = np.array([0.0, np.sqrt(2.0)])                                   # a groove: 45 degree flanks on a 1 mm arc
        arc = [c + (np.cos(t), np.sin(t)) for t in np.radians(np.linspace(315.0, 225.0, 9))]
        groove = [(-10, -40), (10, -40), (10, 10), (5, 5)] + arc + [(-5, 5), (-10, 10)]
        outside = [(-10, -40), (10, -40), (10, 10 + s2), (5, 5 + s2), (0, s2), (-5, 5 + s2), (-10, 10 + s2)]   # its true offset

        def prism(profile):
            return meshutil.prism_from_rings([[(x, y, z) for x, y in profile] for z in np.linspace(-30.0, 30.0, 13)])
        cav = types.SimpleNamespace(**dict(zip("VF", prism(groove))))
        hole = types.SimpleNamespace(name="h", centre=(0.0, 0.0, 0.0), axis=(0.0, 1.0, 0.0), d_mm=3.0)
        self.assertGreater(meshutil.self_intersections(*body_mod.plain_skin(cav, wall)), 0)        # the skin does fold
        self.assertAlmostEqual(body_mod.shell_over_holes(cav, [hole], prism(outside), wall)["h"]["wall_mean_mm"], wall, delta=0.05)


class TestSpikeBesideThumbPocket(unittest.TestCase):
    """2026-12-09: a 0.16 mm spike of plastic beside the left thumb pocket of the cone-neck bodies. The ray that sets one loft
    point's pocket depth ran exactly through a shell vertex and missed, so that point was not pushed. The wall check probed
    6000 random faces and found the spike on one body only."""

    def test_a_ray_that_slips_through_a_shell_vertex_still_finds_the_shell(self):
        from mathutils import Vector

        class CrackedPlane:                     # the plane z = 5 as a BVH sees it; a ray starting on the z axis slips through
            def ray_cast(self, o, d, dist):
                t = (5.0 - o.z) / d.z
                if (abs(o.x) < 1e-9 and abs(o.y) < 1e-9) or not 0.0 < t <= dist:
                    return None, None, None, None
                return o + d * t, Vector((0.0, 0.0, -1.0)), 0, t
        self.assertAlmostEqual(body_mod._pocket_depth(CrackedPlane(), np.zeros(3), np.array([0.0, 0.0, 1.0]), 2.0), 3.0, delta=1e-6)

    def test_the_wall_probe_reaches_every_face(self):
        V, F = meshutil.cylinder((0.0, 0.0, 0.0), (0.0, 0.0, 1.0), 20.0, 0.0, 10.0, 30000, area_true=False)    # 120000 faces, all thick
        pV, pF = meshutil.box_local(30.0, 35.0, 0.0, 5.0, 0.0, 0.16)          # a plate: 4 of its 12 faces read 0.16 mm
        V, F = np.concatenate([V, pV]), np.concatenate([F, pF + len(V)])
        thin, at = checks_geo.thinnest_plastic(V, F, meshutil.bvh(V, F), np.arange(len(F)))
        self.assertGreater(len(F), 20 * 6000)                                 # a sample of 6000 faces would miss all four in 4 builds of 5
        self.assertAlmostEqual(thin, 0.16, delta=1e-3)
        self.assertTrue(30.0 < at[0] < 35.0)
        self.assertLess(thin, checks_geo.MIN_PLASTIC_MM)


class TestShellEditConeNeck(unittest.TestCase):
    """The low-poly cone neck and its collar (cone_neck.py) as the base's neck: leaned, never edited."""

    @classmethod
    def setUpClass(cls):
        trial.reset_scene()
        cls.plain_hash = shell_edit.base_parts(PRESET, V0, params=P, verbose=False).state["voicing_hash"]
        cls.base = shell_edit.build_base(PRESET, V0, params=P, verbose=False,
                                         cone_neck=dict(lean_deg=9.0, collar=dict(height_mm=15.0, thickness_mm=2.0)))
        cls.objects = {k: bpy.data.objects[n] for k, n in cls.base.object_names.items()}
        cls.body = finish(cls.objects["shell"])

    def test_the_neck_and_the_collar_are_separate_editable_cones(self):
        for key in ("neck", "collar"):
            ob = self.objects[key]
            self.assertEqual([m.type for m in ob.modifiers], ["SUBSURF"])
            self.assertEqual(len(ob.data.vertices) % 32, 0)
            self.assertEqual(shell_edit.find_shell(ob), self.objects["shell"])

    def test_the_lean_keeps_the_voicing(self):
        self.assertEqual(self.base.state["preset"]["port_yaw_deg"], 9.0)
        self.assertEqual(self.body.voicing_hash, self.plain_hash)

    def test_it_finishes_and_the_collar_is_a_part_of_its_own(self):
        self.assertEqual(unexpected(self.body), [])
        collar = self.body.info["collar"]
        self.assertTrue(collar["closed"])
        self.assertEqual(collar["pieces"], 1)
        self.assertGreater(collar["volume_cm3"], 0.5)
        piece = bpy.data.objects[self.body.object_names["collar"]]
        self.assertAlmostEqual(meshutil.volume(*meshutil.evaluated_arrays(piece)[:2]) / 1000.0, collar["volume_cm3"], places=3)


class TestChamberBypass(unittest.TestCase):
    """chamber_bypass (ocarina_addon/bypass.py, docs/15 step 2c, 2026-12-08) on a plain box of air: the bypass is closed
    except for its neck or mouth, and holds the air asked for. A few seconds; needs no base."""

    @classmethod
    def setUpClass(cls):
        from types import SimpleNamespace
        cls.air = meshutil.box_local(-40.0, 60.0, -20.0, 20.0, -15.0, 15.0)     # 60 cm³, the floor at z = -15
        cls.holes = [SimpleNamespace(name="R_thumb", centre=(0.0, 0.0, -15.0), axis=(0.0, 0.0, -1.0), d_mm=10.0, deck="bottom")]

    def shells(self, air):
        rep = meshutil.manifold_report(*air)
        self.assertTrue(rep["manifold"])
        return sorted(v / 1000.0 for v in meshutil.shell_volumes(*air))

    def test_the_face_bridges_a_dimple_and_keeps_a_slope(self):
        from ocarina_addon import bypass
        floor = np.zeros((400, 3))
        floor[180:210] = -4.0                                            # a dimple 9 mm long on a 0.3 mm grid: bridged
        self.assertTrue(np.allclose(bypass.face_of(floor, 0.3), 0.0, atol=1e-9))
        floor[:] = np.linspace(0.0, 12.0, 400)[:, None]                 # away from the mirrored ends
        self.assertTrue(np.allclose(bypass.face_of(floor, 0.3)[100:300], floor[100:300], atol=1e-6))

    def test_a_pocket_is_closed_but_for_its_neck_and_holds_its_air(self):
        from ocarina_addon import bypass
        spec = dict(hole="R_thumb", kind="pocket", air_cm3=1.9)
        air, rec = bypass.cut_bypass(self.air, self.holes, spec)
        self.assertEqual(len(self.shells(air)), 1)                      # open through the slot
        self.assertAlmostEqual(rec["device_air_cm3"], 1.9, delta=0.02)
        self.assertAlmostEqual(rec["length_mm"], 1900.0 / (14.0 * 10.0), delta=0.1)
        self.assertAlmostEqual(rec["neck_area_mm2"], 12.0, delta=0.6)   # 4 x 3 mm
        self.assertAlmostEqual(meshutil.volume(*rec["solid"]) / 1000.0, rec["removed_cm3"], delta=0.02)
        sealed, _ = bypass.cut_bypass(self.air, self.holes, spec, seal=True)
        small = self.shells(sealed)
        self.assertEqual(len(small), 2)                                 # the slot was its only way out
        self.assertAlmostEqual(small[0], 1.9, delta=0.04)
        from types import SimpleNamespace                               # a centre left on the loft, over a thumb pocket:
        above = [SimpleNamespace(**dict(vars(self.holes[0]), centre=(0.0, 0.0, -12.0)))]    # the frame starts on the floor
        self.assertAlmostEqual(bypass.cut_bypass(self.air, above, spec)[1]["centre_from_layout_mm"][2], -3.0, places=3)

    def test_a_trunk_is_open_only_at_its_mouth(self):
        from ocarina_addon import bypass
        spec = dict(hole="R_thumb", kind="trunk", length_mm=35.0, depth_mm=9.0)
        air, rec = bypass.cut_bypass(self.air, self.holes, spec)
        self.assertEqual(len(self.shells(air)), 1)
        w = 10.0 + 2 * bypass.BORE_GAP_MM                                # the hole's width, clear of its bore
        self.assertAlmostEqual(rec["inner_width_mm"], w)
        self.assertAlmostEqual(rec["device_air_cm3"], w * 9.0 * 35.0 / 1000.0, delta=0.03)
        self.assertAlmostEqual(rec["bypass_air_cm3"], w * 9.0 * 25.0 / 1000.0, delta=0.03)   # beyond the hole's far edge
        sealed, _ = bypass.cut_bypass(self.air, self.holes, spec, seal=True)
        small = self.shells(sealed)
        self.assertEqual(len(small), 2)                                 # a wall across the mouth shuts it
        self.assertAlmostEqual(small[0], w * 9.0 * (35.0 - 1.2) / 1000.0, delta=0.06)

    def test_no_room_and_bad_settings_are_refused(self):
        from ocarina_addon import bypass
        with self.assertRaisesRegex(ValueError, "no room"):              # toward the near end: 40 mm of chamber for 35 + walls
            bypass.cut_bypass(self.air, self.holes, dict(hole="R_thumb", kind="trunk", length_mm=50.0, direction_deg=180.0))
        with self.assertRaisesRegex(ValueError, "no hole"):
            bypass.cut_bypass(self.air, self.holes, dict(hole="L_thumb", kind="trunk"))
        with self.assertRaisesRegex(ValueError, "does not know"):
            bypass.spec_of(dict(hole="R_thumb", kind="pocket", length_mm=10.0))


class TestSheetPassage(unittest.TestCase):
    """sheet_passages (ocarina_addon/passages.py, docs/15 step 2b, 2026-12-08) on a plain box of air with a flat sheet:
    a duct is closed round its sides, open at both ends, and joins the sheet; a dip brings the sheet near the hole."""

    @classmethod
    def setUpClass(cls):
        from types import SimpleNamespace
        cls.box = meshutil.box_local(-40.0, 60.0, -20.0, 20.0, -15.0, 15.0)
        plate = meshutil.box_local(-41.0, 61.0, -21.0, 10.0, 0.0, 0.8)          # a sheet from the -y wall, free edge at y = 10
        cls.sheeted = meshutil.boolean(cls.box, plate, "DIFFERENCE")[:2]
        cls.hole = SimpleNamespace(name="R_thumb", centre=(0.0, -5.0, -15.0), axis=(0.0, 0.0, -1.0), d_mm=8.0, deck="bottom", tube_mm=0.0)

    def test_a_duct_is_closed_round_open_at_both_ends_and_joins_the_sheet(self):
        from ocarina_addon import passages
        specs = passages.specs_of({"R_thumb": dict(kind="duct", length_mm=16.5)})
        air, rec = passages.cut_passages(self.box, self.sheeted, [self.hole], specs)
        r = rec["R_thumb"]
        rin, rout = 0.5 * r["inner_d_mm"], 0.5 * r["outer_d_mm"]
        self.assertAlmostEqual(rin, 4.0 * math.sqrt(2.0))
        self.assertAlmostEqual(r["sheet_from_inner_end_mm"][1], 15.8, delta=0.01)
        self.assertAlmostEqual(r["beyond_sheet_mm"], 0.7, delta=0.01)
        rep = meshutil.manifold_report(*air)
        self.assertTrue(rep["manifold"] and rep["shells"] == 1)
        tree = meshutil.bvh(*air)
        c = np.array([0.0, -5.0, 0.0])
        for a in np.linspace(0.0, 2 * math.pi, 8, endpoint=False):         # closed round: wall faces at rin and rout everywhere,
            d = np.array([math.cos(a), math.sin(a), 0.0])                    # at the sheet's height too (the sheet given back inside)
            for z in (-7.0, 0.4, 1.2):                                       # the duct ends at z = 1.5
                hits = meshutil.ray_hits(tree, c + (0, 0, z), d, 3.0 * rout)
                self.assertAlmostEqual(hits[0][0], rin, delta=0.15)
                if z != 0.4:
                    self.assertAlmostEqual(hits[1][0], rout, delta=0.15)
            self.assertFalse(meshutil.inside(tree, c + (rout + 1.0) * d + (0, 0, 0.4)))   # joined: plastic from the wall into the sheet
        up = meshutil.ray_hits(tree, np.array([0.0, -5.0, -14.5]), (0.0, 0.0, 1.0), 40.0)
        self.assertAlmostEqual(up[0][0], 29.5, delta=0.05)                   # open at both ends: nothing between floor and roof
        self.assertTrue(meshutil.inside(tree, np.array([rout + 2.0, -5.0, -7.0])))       # the air round it, under the sheet
        with self.assertRaisesRegex(ValueError, "short of the sheet"):
            passages.cut_passages(self.box, self.sheeted, [self.hole], passages.specs_of({"R_thumb": dict(kind="duct", length_mm=15.5)}))
        step = meshutil.boolean(self.sheeted, meshutil.box_local(3.0, 61.0, -21.0, 10.0, 0.7, 2.0), "DIFFERENCE")[:2]
        with self.assertRaisesRegex(ValueError, "inside the sheet at its outer radius"):       # passes on its axis, not at x > 3
            passages.cut_passages(self.box, step, [self.hole], specs)

    def test_the_ring_is_read_past_a_cup_and_no_reading_is_refused(self):
        """verify-2b point 3 (2026-12-08): round a thumb pocket's cup the chamber wall stands inward of the hole's inner end,
        so a ring cast from just off the wall starts in plastic and reads nothing; that let a duct buried on one side pass."""
        from ocarina_addon import passages
        cup = meshutil.boolean(meshutil.cylinder((0.0, -5.0, -15.0), (0.0, 0.0, 1.0), 12.0, -1.0, 3.0, 64),
                               meshutil.cylinder((0.0, -5.0, -15.0), (0.0, 0.0, 1.0), 5.0, -2.0, 4.0, 64), "DIFFERENCE")[:2]
        box = meshutil.boolean(self.box, cup, "DIFFERENCE")[:2]                   # a rim 3 mm high from r 5 to 12 round the hole
        lean = meshutil.boolean(box, meshutil.box_local(-41.0, 61.0, -21.0, 10.0, 0.0, 0.8), "DIFFERENCE")[:2]
        lean = meshutil.boolean(lean, meshutil.box_local(3.0, 61.0, -21.0, 10.0, 0.7, 2.0), "DIFFERENCE")[:2]   # thicker at x > 3
        specs = passages.specs_of({"R_thumb": dict(kind="duct", length_mm=16.5)})
        with self.assertRaisesRegex(ValueError, "inside the sheet at its outer radius"):       # buried on one side, past the cup
            passages.cut_passages(box, lean, [self.hole], specs)
        r = passages.cut_passages(box, lean, [self.hole], passages.specs_of({"R_thumb": dict(kind="duct", length_mm=17.5)}))[1]["R_thumb"]
        self.assertAlmostEqual(r["beyond_sheet_all_round_mm"], 0.5, delta=0.05)               # the least value round the ring
        self.assertAlmostEqual(r["beyond_sheet_mm"], 1.7, delta=0.05)                         # on the axis
        strip = meshutil.boolean(box, meshutil.box_local(-2.0, 2.0, -7.0, -3.0, 0.0, 0.8), "DIFFERENCE")[:2]     # a floor only over the axis
        with self.assertRaisesRegex(ValueError, "could not be read round"):
            passages.cut_passages(box, strip, [self.hole], specs)

    def test_settings_are_checked(self):
        from ocarina_addon import passages
        with self.assertRaisesRegex(ValueError, "needs hole_tubes_mm"):
            passages.specs_of({"R_thumb": dict(kind="tube")})
        with self.assertRaisesRegex(ValueError, "does not know"):
            passages.specs_of({"R_thumb": dict(kind="near", length_mm=3.0)})
        self.assertEqual(passages.equivalent_tubes(passages.specs_of({"R_thumb": dict(kind="duct", length_mm=19.5)})), {"R_thumb": 9.75})
        # a duct may also dip the sheet (2026-12-08): the dip goes to cut_sheet, a plain duct adds none
        specs = passages.specs_of({"R_thumb": dict(kind="duct", length_mm=13.0, dip_mm=4.0), "L_thumb": dict(kind="duct", length_mm=20.0)})
        self.assertEqual(passages.dips_of(specs), (("R_thumb", 4.0),))
        with self.assertRaisesRegex(ValueError, "must be positive"):
            passages.specs_of({"R_thumb": dict(kind="duct", length_mm=13.0, dip_mm=0.0)})

    def test_a_dip_brings_the_sheet_near_the_hole(self):
        from ocarina_addon import partitions, passages
        hole = self.hole
        air, rec = partitions.cut_sheet(self.box, [hole], (0.0, -20.0, 0.0), (0.0, 1.0, 0.0), 1.0, 0.8, start=-30.0, end=50.0, edge=25.0,
                                        follow=True, dips=[("R_thumb", 4.0)])
        self.assertAlmostEqual(rec["dips"]["R_thumb"]["face_z_mm"], -15.0, delta=0.01)
        near = passages.cut_passages(self.box, air, [hole], passages.specs_of({"R_thumb": dict(kind="near")}))[1]["R_thumb"]
        self.assertAlmostEqual(near["gap_from_inner_end_mm"], 4.0, delta=0.4)
