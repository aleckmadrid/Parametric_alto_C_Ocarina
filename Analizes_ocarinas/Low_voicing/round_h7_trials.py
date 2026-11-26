"""Round bowl, the left thumb hole moved (2026-11-25; group `h7`, trials s3-z*): the owner chose s3-yH7 from B4 refined:

    "s3-yH7 (xw 22)"   "Keep yH7's flow"   "Keep it level"
    "keep it centered, you can try moving the left thumb hole farther, prepare a plan for an extra round of testing and iteration,
     in this case full testing to incorporate with the main and keeping to the standards and researched theory"

The bowl is s3-yH7's (round_b4_trials.py) in every trial; only the left thumb hole moves toward the bulb (template deck
coordinates, `night_thumbs = {"L_thumb": (ds, dw)}`, ds + toward the tail), and in stage C the half-width b follows it.
Prompt: low_voicing_round_H7.md (Part 1); log: Round_h7_log.md. Runner on top of round_b4_trials.py (same hooks and records):

    bash Analizes_ocarinas/Low_voicing/round_h7_run.sh s3-zA1 ...           (3 at a time, then night_views.py and round_views.py)
    blender -b --factory-startup --python Analizes_ocarinas/Low_voicing/round_h7_test_cut.py -- s3-zA1     (a cutter alone)

Every trial: the round window (soft length, tip radius 1.0, hash 5f3adc096c76: a NEW VOICING HASH against the rule of
2026-11-17). Every trial with a bowl: the window's walls rounded into the bowl above about 2.5 mm (hash-blind). Every trial
with ds != 0: the LEFT THUMB HOLE MOVED, an ergonomic change.
"""
from __future__ import annotations

import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import round_b4_trials as rb4  # noqa: E402  (B4 refined: s3-yH7's cutter, hooks and helpers)
import machine_compat  # noqa: E402  (Blender 5.2 and exFAT on the Mac; changes no geometry)

machine_compat.install(rb4.s3)
nt, s3, body, SK, soft, hb = rb4.nt, rb4.s3, rb4.body, rb4.SK, rb4.soft, rb4.hb

H7 = dict(a=12.0, xc=10.0, b=14.53, rays="normal")          # s3-yH7, exactly (round_b4_trials.py)
MV = "LEFT THUMB HOLE MOVED {ds:g} mm toward the bulb (an ergonomic change)"


def addz(name, stage, what, over):
    """A trial of this run: always the round window (soft length, tip radius 1.0), group `h7`."""
    s3.TRIALS[name] = ("h7", f"[{stage}] {what}", over, dict(nt.LONG57, **soft()), nt.P4)


def thumb(ds):
    return {"L_thumb": (float(ds), 0.0)}


# ---------------------------------------------------------------- stage A: the reference (never build under the name s3-yH7)
addz("s3-zA1", "A", "REFERENCE: s3-yH7 built again, unchanged (far rim xw 22, b 14.53, quintic rim, rays along the hole's normals)",
     body(night_skin=SK, night_cut=hb(**H7)))

# ---------------------------------------------------------------- stage R: bare references for the moved hole (s3-oS1's settings, no
# bowl): round_hole_gap.py measures each moved trial against the bare body with the same move
for ds, tag in ((-2.0, "2"), (-4.0, "4"), (-5.5, "55")):
    addz(f"s3-zR{tag}", "R", f"BARE REFERENCE (s3-oS1: round window, no bowl) with the {MV.format(ds=-ds)}",
         body(night_skin=SK, night_thumbs=thumb(ds)))

# ---------------------------------------------------------------- stage B: the hole moved, the bowl as s3-yH7
for ds, tag in ((-2.0, "2"), (-4.0, "4"), (-5.5, "55")):
    addz(f"s3-zB{tag}", "B", f"s3-yH7's bowl unchanged, with the {MV.format(ds=-ds)}",
         body(night_skin=SK, night_cut=hb(**H7), night_thumbs=thumb(ds)))

# ---------------------------------------------------------------- stage C: the hole moved, the bowl widened with it (b refitted so the
# dish stays 1.5 mm from the moved left hole; everything else s3-yH7's). Added after stage R is measured: b from b4_fit_side.py
# --ref s3-zR<step> for an OUTLINE gap of 1.82 mm (on s3-yH7 the dish reaches 0.32 mm past its outline toward the left hole:
# outline 1.78, measured 1.46): b 16.50 / 18.55 / 20.11. The cutter previews (b4_preview_gap.py --ref, which read 0.06 mm low on
# s3-zA1) gave 1.53 / 1.64 / 1.76 mm: the dish reaches less far past a wider outline. Corrected on the previews (about 1 mm of gap
# per mm of b) to 1.48 / 1.51 / 1.40 mm. The bowl stays centred and symmetric: the right side widens by the same amount.
for ds, tag, b in ((-2.0, "2", 16.59), (-4.0, "4", 18.75), (-5.5, "55", 20.45)):
    addz(f"s3-zC{tag}", "C", f"s3-yH7's bowl widened with the hole (b {b:.2f}; 14.53), with the {MV.format(ds=-ds)}",
         body(night_skin=SK, night_cut=hb(**dict(H7, b=b)), night_thumbs=thumb(ds)))
# built and measured against s3-zR<step>: left gaps 1.61 / 1.71 / 1.60 mm (preview + 0.13 / 0.20 / 0.20). s3-zC4 is 0.21 mm over
# 1.5, outside the 0.2 mm the prompt allows: built again as s3-zC4b with b corrected 1:1 (s3-zC4 is kept as built).
addz("s3-zC4b", "C", f"s3-zC4 refitted: s3-yH7's bowl widened with the hole (b 18.96; 14.53; s3-zC4 had 18.75 and came 1.71 mm from the hole), "
     f"with the {MV.format(ds=4.0)}",
     body(night_skin=SK, night_cut=hb(**dict(H7, b=18.96)), night_thumbs=thumb(-4.0)))

s3.lv.TRIALS = {k: v[1:] for k, v in s3.TRIALS.items()}

if __name__ == "__main__":
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    s3.main(argv)
    sys.stdout.flush()
