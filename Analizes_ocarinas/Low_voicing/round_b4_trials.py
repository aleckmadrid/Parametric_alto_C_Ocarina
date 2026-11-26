"""Round bowl, B4 refined (2026-11-25; group `b4`, trials s3-y*): the owner picked s3-xB4 from the round bowl run:

    "From the run the one that hold more closely accurate is the P4-s3-xb4 work a plan to refine this approach in a subsequent run"
    "What looks right, the voicing hole does not get some sharp edges to the sides, the  wide flow of the bowl that allows a
     seamless transition onto the shell, the round shape although it could be more elipsed but only if the height of the blend
     can be compromise if not a the more round look is acceptable since I also clarified that it should collide with the thumb
     holes"
    "the outer dish keep it 1mm or 2 mm await from the thumb holes, in the images it doesn't get to close"

One change at a time from s3-xB4 (stages B to G), combined only in stage H. Prompt: low_voicing_round_B4.md; log: Round_b4_log.md.
Runner on top of round_bowl_trials.py (same hooks, pictures and records):

    bash Analizes_ocarinas/Low_voicing/round_b4_run.sh s3-yA1 ...           (3 at a time, then night_views.py and round_views.py)
    blender -b --factory-startup --python Analizes_ocarinas/Low_voicing/round_b4_test_cut.py -- s3-yA1     (a cutter alone)

Every trial: the round window (soft length, tip radius 1.0, hash 5f3adc096c76: a NEW VOICING HASH against the rule of
2026-11-17), and the window's walls rounded into the bowl above about 2.5 mm (a window shape the hash does not see), as s3-xB4.
Other marks are written into each trial's description.
"""
from __future__ import annotations

import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import round_bowl_trials as rb  # noqa: E402  (the round bowl run's trials, hooks and helpers)

nt, s3, body, SK = rb.nt, rb.s3, rb.body, rb.SK
ub, soft = rb.ub, rb.soft
HOLES = rb.HOLES

# s3-xB4, exactly (round_bowl_trials.py line 153)
B4 = dict(a=13.0, xc=11.0, b=13.0, lip=2.5, lip_out=9.0, rim_round=5.0, q=1.5, D=2.2)
MKW = "walls rounded into the bowl above 2.5 mm (hash-blind)"


def addy(name, stage, what, over, par=None):
    """A trial of this run: always the round window (soft length, tip radius 1.0), group `b4`."""
    s3.TRIALS[name] = ("b4", f"[{stage}] {what}", over, dict(nt.LONG57, **soft(), **(par or {})), nt.P4)


def b4(eps=0.3, **more):
    """s3-xB4's cutter with one or more settings changed: the same dict as ub(**B4) (morning_trials: TF, DENSE, SOFT), but any key
    may be overridden (ub() refuses the keys of DENSE)."""
    m = rb.mt
    return m.bowl(eps=eps, **{**m.TF, **m.DENSE, **m.SOFT, **B4, **more})


# ---------------------------------------------------------------- stage A: the reference
addy("s3-yA1", "A", "REFERENCE: s3-xB4 built again, unchanged (one cutter, round 26 x 26 mm, flow 2.5 mm down and 9 out, rim rounded 5 mm, q 1.5, D 2.2)",
     body(night_skin=SK, night_cut=b4()))

addy("s3-yA2", "A", "REFERENCE AGAIN: s3-yA1 rebuilt after every edit to night_dish.py of this run (all new options off): its record must equal s3-yA1's",
     body(night_skin=SK, night_cut=b4()))

# ---------------------------------------------------------------- stage B: the same shape, cleaner (judged by whether the fault goes
# and nothing else moves)
addy("s3-yB1", "B", "s3-xB4 with the bowl's grid 0.2 mm (0.3): the stepped rim at the neck's foot", body(night_skin=SK, night_cut=b4(grid=0.2)))
addy("s3-yB2", "B", "s3-xB4 with the bowl's grid 0.15 mm (0.3)", body(night_skin=SK, night_cut=b4(grid=0.15)))
addy("s3-yB3", "B", "s3-xB4 with the bowl's top 1 mm above the window's upper edge (2 mm; far rim kept at xw 24: 25 x 26 mm)",
     body(night_skin=SK, night_cut=b4(a=12.5, xc=11.5)))

SK3 = dict(refine=[30.0, 24.0, 24.0])          # the skin split a third time within 24 mm of the window (edges halved again)
addy("s3-yB4", "B", "s3-xB4 with the bowl held just under the outside above the window's upper edge (top_follow: at most 0.05 mm under it, "
     "the outside smoothed 0.6 mm there): the raised lip at the upper edge and the notch at its corners",
     body(night_skin=SK, night_cut=b4(top_follow=True)))
addy("s3-yB5", "B", "s3-xB4 with the skin split a third time within 24 mm of the window: the stepped rim at the neck's foot (the trim line on the skin's facets)",
     body(night_skin=SK3, night_cut=b4()))
addy("s3-yB6", "B", "s3-xB4 with the flow run along the hole edge's own normals (rays 'normal', smoothed 6 passes) in place of the stadium's: the notch",
     body(night_skin=SK, night_cut=b4(rays="normal")))
addy("s3-yB7", "B", "s3-xB4 with the stadium's segment from the window's widest point (ray_x 4.4 to 12; 2.5 to 12): the notch",
     body(night_skin=SK, night_cut=b4(ray_x=(4.4, 12.0))))
addy("s3-yB8", "B", "s3-xB4 with the rule's window cut kept whole up to the outer face (keep_ramp): the ramp's wedge",
     body(night_skin=SK, night_cut=b4(keep_ramp=True)))
# (first try, lip_cap 0.8 all round, refused by the cutter test: at the upper edge the flow came within 0.6 mm of the outline)
addy("s3-yB9", "B", "s3-xB4 with the flow allowed up to 85 % of the way to the outline toward the ramp's tip (55 % from 90 deg off the jet): longer at the tip: the ramp's wedge",
     body(night_skin=SK, night_cut=b4(lip_cap_tip=0.85)))
addy("s3-yB10", "B", "s3-xB4 with the round-over smoothed along the ring within 60 deg of the jet (20 passes, nothing at its ends): the ramp's wedge",
     body(night_skin=SK, night_cut=b4(flow_smooth=20)))
addy("s3-yB11", "B", "s3-xB4 with the round-over and the flare above the kept walls sampled more densely (m_l 64, m_f 14; 48, 8): the notch",
     body(night_skin=SK, night_cut=b4(m_l=64, m_f=14)))

addy("s3-yB12", "B", "s3-xB4 with the round-over starting 2.5 mm below the hole's edge in HEIGHT (lip_z; s3-xB4: 2.5 mm of arc down the wall, which put the start at 2.6 to 3.9 mm and jumped at the upper corners): the notch",
     body(night_skin=SK, night_cut=b4(lip_z=2.5)))
addy("s3-yB13", "B", "s3-xB4 with the round-over's start smoothed along the ring (30 passes): the notch",
     body(night_skin=SK, night_cut=b4(fs_smooth=30)))

addy("s3-yB14", "B", "s3-xB4 with the wall's direction at the round-over's start taken over +-0.4 mm of the wall (t1_fd; one 0.1 mm segment): the streaks at the hole's upper corners",
     body(night_skin=SK, night_cut=b4(t1_fd=0.4)))
addy("s3-yB15", "B", "s3-xB4 with the bowl's slope where the round-over meets it taken over +-0.45 mm (t2_du; 0.15, under the 0.3 mm cell): the streaks",
     body(night_skin=SK, night_cut=b4(t2_du=0.45)))
addy("s3-yB16", "B", "s3-xB4 with both (t1_fd 0.4, t2_du 0.45): the streaks at the hole's upper corners",
     body(night_skin=SK, night_cut=b4(t1_fd=0.4, t2_du=0.45)))

addy("s3-yB17", "B", "s3-xB4 with the add-on's rings subdivided to 0.15 mm at the outer face (0.25): more rays, closer along the rim: the stepped rim at the upper corners",
     body(night_skin=SK, night_cut=dict(b4(), subdivide=0.15)))

# ---------------------------------------------------------------- stage C: the rim 1 to 2 mm from the thumb holes. The owner: "the outer dish
# keep it 1mm or 2 mm await from the thumb holes"; the outline settled the same day: centred on the window and symmetric across it,
# the sides fixed by the LEFT thumb hole, slightly shorter than s3-xB4 (the far rim stepped in from xw 24). Outline gaps solved by
# b4_fit_side.py for 1.25 mm from the left hole's edge (s3-xB4's dish ended 0.24 mm inside its outline: 3.16 -> 3.40 measured).
addy("s3-yC1", "C", "s3-xB4 with the sides 1.25 mm (outline) from the left thumb hole: 29.8 x 26 mm (b 14.92), far rim at xw 24",
     body(night_skin=SK, night_cut=b4(b=14.92)))
addy("s3-yC2", "C", "s3-yC1 shorter: far rim at xw 22 (a 12, xc 10), sides refitted (b 15.07): 30.1 x 24 mm",
     body(night_skin=SK, night_cut=b4(a=12.0, xc=10.0, b=15.07)))
addy("s3-yC3", "C", "s3-yC1 shorter: far rim at xw 20 (a 11, xc 9), sides refitted (b 15.32): 30.6 x 22 mm",
     body(night_skin=SK, night_cut=b4(a=11.0, xc=9.0, b=15.32)))
addy("s3-yC4", "C", "s3-yC1 shorter: far rim at xw 19 (a 10.5, xc 8.5), sides refitted (b 15.50): 31.0 x 21 mm",
     body(night_skin=SK, night_cut=b4(a=10.5, xc=8.5, b=15.50)))
addy("s3-yC6", "C", "s3-yC1 shorter: far rim at xw 21 (a 11.5, xc 9.5), sides refitted (b 15.19): 30.4 x 23 mm",
     body(night_skin=SK, night_cut=b4(a=11.5, xc=9.5, b=15.19)))
addy("s3-yC5", "C", "OFF THE MAIN LINE (comparison): far rim at xw 22, the outline 1.25 mm from BOTH thumb holes: shifted 4.78 mm toward the tail, 39.8 x 24 mm (b 19.89)",
     body(night_skin=SK, night_cut=b4(a=12.0, xc=10.0, b=19.89, shift=4.78)))

# ---------------------------------------------------------------- stage D: the rim's roll, on s3-xB4's outline
addy("s3-yD1", "D", "s3-xB4 with the rim rounded over 3 mm (5)", body(night_skin=SK, night_cut=b4(rim_round=3.0)))
addy("s3-yD2", "D", "s3-xB4 with the rim rounded over 7 mm (5)", body(night_skin=SK, night_cut=b4(rim_round=7.0)))
addy("s3-yD3", "D", "s3-xB4 with the rim profile q 1.2 (1.5)", body(night_skin=SK, night_cut=b4(q=1.2)))
addy("s3-yD4", "D", "s3-xB4 with the rim profile q 2.0 (1.5)", body(night_skin=SK, night_cut=b4(q=2.0)))
addy("s3-yD5", "D", "s3-xB4 with the ray cutter's QUINTIC SHOULDER as the rim (rim_prof quintic): the depth falls to nothing at the outline with no jump of slope or curvature, then the cutter rises 0.03 d^2 over the outside",
     body(night_skin=SK, night_cut=b4(rim_prof="quintic")))

addy("s3-yD6", "D", "s3-yD5 (quintic shoulder) ending 3 mm beyond the outline (rim_out 3: the span of s3-xB4's rim curve, 8 mm in all) in place of on it: a longer, softer roll",
     body(night_skin=SK, night_cut=b4(rim_prof="quintic", rim_out=3.0)))
addy("s3-yD7", "D", "s3-yD5 (quintic shoulder) ending 1.5 mm beyond the outline (rim_out 1.5)",
     body(night_skin=SK, night_cut=b4(rim_prof="quintic", rim_out=1.5)))

# ---------------------------------------------------------------- stage E: depth, the rule's 4 mm under the bowl kept (except yE6)
addy("s3-yE1", "E", "s3-xB4 set 2.6 mm deep (2.2), 4 mm under the bowl", body(night_skin=SK, night_cut=b4(D=2.6)))
addy("s3-yE2", "E", "s3-xB4 set 3.0 mm deep (2.2), 4 mm under the bowl", body(night_skin=SK, night_cut=b4(D=3.0)))
addy("s3-yE3", "E", "s3-xB4 with a flatter floor, p 2.5 (2.0)", body(night_skin=SK, night_cut=b4(p=2.5)))
addy("s3-yE4", "E", "s3-xB4 with a flatter floor, p 3.0 (2.0)", body(night_skin=SK, night_cut=b4(p=3.0)))
PAD = dict(h=1.0, w=7.0, off=-0.5, a=13.0, b=13.0, xc=11.0, neck_fade=1.0, holes=HOLES, hole_clear=1.0, hole_span=3.0)
addy("s3-yE5", "E", "s3-xB4 on a LOCAL PAD (untested with this cutter): the thumb face 1 mm thicker under the bowl's rim, 7 mm wide, fading toward the neck and within 1 to 4 mm of the thumb holes (thickness field, thumb face only)",
     body(night_skin=dict(refine=nt.REF26, pad=PAD), night_cut=b4()))
addy("s3-yE6", "E", "NAMED TEST OF THE 4 mm RULE, for the look only: s3-xB4 set 3.0 mm deep with 3.4 mm of plastic under the bowl (rule 4 mm)",
     body(night_skin=SK, night_cut=b4(D=3.0, under=3.4)))

# ---------------------------------------------------------------- stage F: the flow (the owner: "the  wide flow of the bowl that allows a
# seamless transition onto the shell"; do not shorten it)
addy("s3-yF1", "F", "s3-xB4 with the flow starting 2.0 mm down the wall (2.5; never below 2.6 mm)", body(night_skin=SK, night_cut=b4(lip=2.0)))
addy("s3-yF2", "F", "s3-xB4 with the flow starting 3.0 mm down the wall (2.5; never below 2.6 mm)", body(night_skin=SK, night_cut=b4(lip=3.0)))
addy("s3-yF3", "F", "s3-xB4 with the flow starting 3.4 mm down the wall (2.5; never below 2.6 mm)", body(night_skin=SK, night_cut=b4(lip=3.4)))
addy("s3-yF4", "F", "s3-xB4 with the flow out 7 mm (9): INERT, the flow is capped at 55 % of the way to the outline everywhere on this outline", body(night_skin=SK, night_cut=b4(lip_out=7.0)))
addy("s3-yF5", "F", "s3-xB4 with the flow out 11 mm (9): INERT, as s3-yF4", body(night_skin=SK, night_cut=b4(lip_out=11.0)))
addy("s3-yF6", "F", "s3-xB4 with the flow allowed 65 % of the way to the outline (55 %): a longer flow all round", body(night_skin=SK, night_cut=b4(lip_cap=0.65)))

# ---------------------------------------------------------------- stage G: a rim that stands proud on the far side (untested pairing)
CRG = dict(a=13.0, b=13.0, xc=11.0, shift=0.0, neck_fade=1.0, holes=HOLES, hole_clear=1.0, hole_span=3.0)
addy("s3-yG1", "G", "s3-xB4 with a PROUD FAR RIM: s3-xG8's crest (0.35 mm high, 4.5 mm wide, its top 1 mm outside the rim, faded toward the neck and within 1 to 4 mm of the thumb holes; thickness field, thumb face only)",
     body(night_skin=dict(refine=nt.REF26, crest=dict(CRG, h=0.35, w=4.5, off=1.0)), night_cut=b4()))
addy("s3-yG2", "G", "s3-xB4 with the crest's top on the rim (s3-xG7's: 0.5 mm high, 4 mm wide): the bowl's own rim rises",
     body(night_skin=dict(refine=nt.REF26, crest=dict(CRG, h=0.5, w=4.0, off=0.0)), night_cut=b4()))

# ---------------------------------------------------------------- stage H: together. The cleaner shape of stage B (top_follow, t1_fd 0.4,
# flow_smooth 20), the quintic shoulder run on 1.5 mm past the outline (stage D), the sides refitted 1 to 2 mm from the left thumb
# hole (stage C; b from cutter previews, b4_preview_gap.py), at each step of the far rim the owner is to choose from.
HB = dict(top_follow=True, t1_fd=0.4, flow_smooth=20, rim_prof="quintic", rim_out=1.5)


def hb(**more):
    return b4(**{**HB, **more})


addy("s3-yH1", "H", "TOGETHER, far rim at xw 24: the upper edge followed (top_follow), the wall's direction smoothed (t1_fd 0.4), the flow smoothed at the tip, the QUINTIC SHOULDER run on 1.5 mm, sides refitted 1 to 2 mm from the left thumb hole",
     body(night_skin=SK, night_cut=hb(b=14.38)))
addy("s3-yH2", "H", "s3-yH1 with the far rim at xw 22 (a 12, xc 10), sides refitted",
     body(night_skin=SK, night_cut=hb(a=12.0, xc=10.0, b=14.53)))
addy("s3-yH3", "H", "s3-yH1 with the far rim at xw 21 (a 11.5, xc 9.5), sides refitted",
     body(night_skin=SK, night_cut=hb(a=11.5, xc=9.5, b=14.65)))

addy("s3-yH4", "H", "s3-yH2 with the LONGER FLOW (lip_cap 0.65: the flow up to 65 % of the room to the outline; 55 %)",
     body(night_skin=SK, night_cut=hb(a=12.0, xc=10.0, b=14.53, lip_cap=0.65)))
addy("s3-yH6", "H", "s3-yH2 set 2.6 mm deep (2.2), the rule's 4 mm under the bowl kept",
     body(night_skin=SK, night_cut=hb(a=12.0, xc=10.0, b=14.53, D=2.6)))

CRH = dict(a=12.0, b=14.53, xc=10.0, shift=0.0, neck_fade=1.0, holes=HOLES, hole_clear=1.5, hole_span=3.0)
addy("s3-yH5", "H", "s3-yH2 with a PROUD FAR RIM: s3-xG8's crest (0.35 mm high, 4.5 mm wide) with its top 1.5 mm outside the outline (where this dish ends), faded toward the neck and within 1.5 to 4.5 mm of the thumb holes",
     body(night_skin=dict(refine=nt.REF26, crest=dict(CRH, h=0.35, w=4.5, off=1.5)), night_cut=hb(a=12.0, xc=10.0, b=14.53)))
addy("s3-yH7", "H", "s3-yH2 with the flow run along the hole edge's own normals (rays 'normal', s3-yB6) as well as t1_fd",
     body(night_skin=SK, night_cut=hb(a=12.0, xc=10.0, b=14.53, rays="normal")))

addy("s3-yH8", "H", "s3-yH2 with the quintic shoulder ending ON the outline (rim_out 0, as s3-yD5): a rolled band at the rim instead of no rim line; sides refitted",
     body(night_skin=SK, night_cut=hb(a=12.0, xc=10.0, b=15.60, rim_out=0.0)))

addy("s3-yH9", "H", "s3-yH8 (the rolled band at the rim) with the flow along the hole edge's normals (as s3-yH7)",
     body(night_skin=SK, night_cut=hb(a=12.0, xc=10.0, b=15.60, rim_out=0.0, rays="normal")))
addy("s3-yH10", "H", "s3-yH1 (far rim at xw 24) with the flow along the hole edge's normals (as s3-yH7)",
     body(night_skin=SK, night_cut=hb(b=14.38, rays="normal")))

# ---------------------------------------------------------------- later stages: below

s3.lv.TRIALS = {k: v[1:] for k, v in s3.TRIALS.items()}

if __name__ == "__main__":
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    s3.main(argv)
    sys.stdout.flush()
