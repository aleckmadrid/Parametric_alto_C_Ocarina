"""The Spencer OoT's finger holes laid over ours, and the hand shift and turn that bring ours onto them (a trial).

    .venv/bin/python Analizes_ocarinas/Spencer_OoT_12h/hand_overlay.py

Spencer: photo 03 of measure_output.md section 2 (X from the bulb end, Y toward the player, 165 mm body), scaled to
our body's outside length. Both are measured from the longest chord of the plan outline. Its distances ACROSS the body are apparent (the body is rolled in the photo).
Ours: P4-bowl-sculpt at 75 cm3, hole centres at the outer skin, plan view. The fit matches, per hand, the angle of the
pinky -> index line, and the middle of that line along and across the body (as shares of the body length).
Writes images/14_hand_overlay.svg and prints the preset overrides of the fit (values at the variant's reference volume).
"""
import math
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
import numpy as np  # noqa: E402

from ocarina_addon import cavity_math, holes_layout as hl, kernel_bridge, presets  # noqa: E402

V0, PRESET, SIDE_LIMIT = 75.0, "P4-bowl-sculpt", 0.60
SPENCER_MM = 165.0
SPENCER = {"L_index": (29.2, -2.2), "L_middle": (49.0, -3.2), "L_ring": (68.7, -8.1), "L_pinky": (82.2, -22.3),
           "R_index": (87.7, 20.5), "R_middle": (106.2, 9.2), "R_ring": (123.4, 5.0), "R_pinky": (141.8, 5.3),
           "sub1": (49.8, 7.1), "sub2": (105.6, 1.7)}
SPENCER_HALF = dict(s=[i / 10 for i in range(11)], player=[3.9, 21.7, 27.9, 33.1, 33.0, 30.1, 26.9, 23.0, 17.1, 9.6, 1.6],
                    far=[2.4, 18.0, 22.8, 24.0, 23.4, 24.4, 20.6, 19.1, 15.0, 9.4, 1.0])
HANDS = {"L": ("L_index", "L_pinky"), "R": ("R_index", "R_pinky")}      # bulb end, tail end of each hand line (names by place, 2026-12-09)
DECK_WALL_MM = 3.0


END_WALL_MM = 4.15       # outside length minus chamber length, halved (137.6 - 129.3 mm at 75 cm3)


def ours(overrides):
    """Hole centres at the outer skin as (mm from the bulb end, mm toward the player) in the frame Spencer's photo was
    measured in: the x axis is the longest chord of the plan outline. Also the layout, the template's scale, the outside
    length and the chamber's plan outline in that frame."""
    k, P = kernel_bridge.kernel(), kernel_bridge.load_params()
    raw = dict(presets.get_preset(PRESET), **overrides)
    scale = (V0 / raw["proportional_ref_cm3"]) ** (1.0 / 3.0)
    pre = presets.at_volume(raw, V0)
    sz = k.sizing.size_body(V0, pre.get("rating"), params=P)
    cav = cavity_math.Cavity.from_preset(pre)
    cav.scale = cav.scale_for_volume(sz.cavity_volume_for_mesh_cm3 * 1000.0)
    cav.snap_port_to_grid(129, 128)
    lay = hl.make_layout(cav, pre, sz.holes.solutions["print"])
    pts = np.array([cav.point(th, ph)[:2] for th in np.linspace(1e-3, math.pi - 1e-3, 90) for ph in np.linspace(0.0, 2 * math.pi, 48)])
    lo, hi = pts[pts[:, 0].argmin()], pts[pts[:, 0].argmax()]
    for _ in range(3):                                    # the longest chord: the farthest point from each end in turn
        hi = pts[np.linalg.norm(pts - lo, axis=1).argmax()]
        lo = pts[np.linalg.norm(pts - hi, axis=1).argmax()]
    u = (hi - lo) / np.linalg.norm(hi - lo)

    def frame(x, y):                                      # body +Y is away from the player
        d = np.array([x, y]) - lo
        return float(d @ u) + END_WALL_MM, -float(u[0] * d[1] - u[1] * d[0])
    holes = {h.name: frame(h.centre[0] + DECK_WALL_MM * h.axis[0], h.centre[1] + DECK_WALL_MM * h.axis[1])
             for h in lay.holes if h.deck == "top"}
    return holes, lay, scale, float(np.linalg.norm(hi - lo)) + 2 * END_WALL_MM, np.array([frame(*q) for q in pts])


def hand(P, name):
    """(tilt deg, + = the tail end of the line away from the player; middle along; middle across)."""
    (xa, ya), (xb, yb) = P[HANDS[name][0]], P[HANDS[name][1]]
    return math.degrees(math.atan2(ya - yb, xb - xa)), 0.5 * (xa + xb), 0.5 * (ya + yb)


def main():
    before, _, scale, length, plan = ours({})
    f = length / SPENCER_MM
    S = {n: (x * f, y * f) for n, (x, y) in SPENCER.items()}
    turn, shift = {"L": 0.0, "R": 0.0}, {"L": [0.0, 0.0], "R": [0.0, 0.0]}
    capped = set()                                        # hands that reached the sideways limit: no further across
    for _ in range(30):                                   # the deck is curved: rounds of plain correction
        now, lay, _, _, _ = ours(dict(hand_turn_deg=turn, hand_shift_mm=shift, side_limit=SIDE_LIMIT))
        for h in HANDS:
            (ts, xs, ys), (to, xo, yo) = hand(S, h), hand(now, h)
            if any(n.startswith(h + "_") for n, _, _ in lay.clamps):
                capped.add(h)
                shift[h][1] *= 0.9                        # back off until no hole of the hand is limited
                continue
            turn[h] += 0.7 * (ts - to)
            shift[h][0] += (xs - xo) / scale
            if h not in capped:
                shift[h][1] += -0.5 * (ys - yo) / scale   # w is toward the far side
    print("hands that reached the sideways limit (their place across is the nearest the deck allows):", sorted(capped) or "none")
    print(f"body length {length:.1f} mm; Spencer scaled x {f:.3f}")
    for h in HANDS:
        print(h, "hand line (tilt deg, middle along mm, middle across mm): Spencer", [round(v, 1) for v in hand(S, h)],
              "ours", [round(v, 1) for v in hand(before, h)], "fitted", [round(v, 1) for v in hand(now, h)])
    print("overrides:", f"hand_turn_deg='{{\"L\": {turn['L']:.1f}, \"R\": {turn['R']:.1f}}}'",
          f"hand_shift_mm='{{\"L\": [{shift['L'][0]:.1f}, {shift['L'][1]:.1f}], \"R\": [{shift['R'][0]:.1f}, {shift['R'][1]:.1f}]}}'",
          f"side_limit={SIDE_LIMIT}")
    for m in lay.messages:
        print("  layout:", m)
    print("per hole, distance left between the fitted hole and Spencer's (mm):",
          {n: round(math.dist(now[n], S[n]), 1) for n in S if n in now})

    # ---- the picture: 4 px per mm, the player at the bottom
    k, pad, mid = 4.0, 30.0, 45.0

    def xy(p):
        return f"{pad + k * p[0]:.1f},{pad + k * (mid + p[1]):.1f}"
    bins = np.linspace(plan[:, 0].min(), plan[:, 0].max(), 60)
    ix = np.digitize(plan[:, 0], bins)
    edge = [(bins[i - 1], plan[ix == i, 1].min()) for i in range(1, 61) if (ix == i).any()]
    edge += [(bins[i - 1], plan[ix == i, 1].max()) for i in range(60, 0, -1) if (ix == i).any()]
    sp = [(s * length, v * f) for s, v in zip(SPENCER_HALF["s"], SPENCER_HALF["player"])]
    sp += [(s * length, -v * f) for s, v in zip(reversed(SPENCER_HALF["s"]), reversed(SPENCER_HALF["far"]))]
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{2 * pad + k * length:.0f}" height="{2 * pad + k * 2 * mid + 60:.0f}" '
           f'font-family="Helvetica, Arial, sans-serif" font-size="12">', '<rect width="100%" height="100%" fill="white"/>',
           f'<polygon points="{" ".join(xy(p) for p in edge)}" fill="#f2f2f2" stroke="#888"/>',
           f'<polygon points="{" ".join(xy(p) for p in sp)}" fill="none" stroke="#c0392b" stroke-dasharray="6 4"/>']
    for P, colour, r, fill in ((before, "#7f8c8d", 5, "none"), (now, "#1f6fb2", 5, "#1f6fb2"), (S, "#c0392b", 7, "none")):
        for h, (a, b) in HANDS.items():
            out.append(f'<line x1="{xy(P[a]).split(",")[0]}" y1="{xy(P[a]).split(",")[1]}" x2="{xy(P[b]).split(",")[0]}" '
                       f'y2="{xy(P[b]).split(",")[1]}" stroke="{colour}" stroke-width="1"/>')
        for n, p in P.items():
            cx, cy = xy(p).split(",")
            out.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" fill-opacity="0.6" stroke="{colour}" stroke-width="1.5"/>')
    for n, p in S.items():
        cx, cy = xy(p).split(",")
        out.append(f'<text x="{float(cx) + 9:.1f}" y="{float(cy) - 8:.1f}" fill="#c0392b">{n}</text>')
    y = 2 * pad + k * 2 * mid
    lines = [f"Plan view of the finger deck, bulb end left, the player at the bottom.",
             f"Grey: our chamber at {V0:g} cm³ (outside {length:.1f} mm; the walls are 3 to 6 mm outside it).",
             f"Dashed red: the Spencer outline (photo 03, apparent) scaled x {f:.3f}. Red rings: Spencer holes.",
             "Grey rings: ours now. Blue: ours with each hand shifted and turned onto the Spencer hand line.",
             f"Turn L {turn['L']:+.1f}°, R {turn['R']:+.1f}° (in the template). Shift along / across at {V0:g} cm³ "
             f"(+ toward the tail / toward the player):",
             f"L {shift['L'][0] * scale:+.1f} / {-shift['L'][1] * scale:+.1f} mm, R {shift['R'][0] * scale:+.1f} / {-shift['R'][1] * scale:+.1f} mm. "
             f"Reached the sideways limit ({SIDE_LIMIT:g} of the half section): {', '.join(sorted(capped)) or 'none'}."]
    out += [f'<text x="{pad}" y="{y - 60 + 18 * i:.0f}">{line}</text>' for i, line in enumerate(lines)] + ["</svg>"]
    path = pathlib.Path(__file__).resolve().parent / "images" / "14_hand_overlay.svg"
    path.write_text("\n".join(out), encoding="utf-8")
    print("wrote", path)


if __name__ == "__main__":
    main()
