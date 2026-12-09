"""Fingering chart (Taiwanese, 21 notes) on the prefab's own outline, seen from the finger side (2026-12-09).
Reads the build in addon_out/, writes one SVG. Run: .venv/bin/python tools/fingering_chart.py docs/generated/fingering-chart-taiwanese.svg
Since the left-hand rename (2026-12-09) the holes are drawn by name; the script stops if the left row is not, by place,
index, middle, ring, pinky from the bulb end."""
import json, sys, numpy as np, trimesh
from scipy import ndimage
from skimage import measure
D = "addon_out/P4-bowl-sculpt-grip-75-cone-neck-lean/P4-bowl-sculpt-grip-75-cone-neck-lean"
out = sys.argv[1]
m = trimesh.load(D + ".stl")
P = m.triangles[:, :, :2].reshape(-1, 2)                       # view from +Z: x right, y up (away from the player)
# sample along triangle edges too, so thin long facets leave no gaps
T = m.triangles[:, :, :2]; P = np.vstack([P] + [(T[:, i] * a + T[:, (i + 1) % 3] * (1 - a)) for i in range(3) for a in (0.25, 0.5, 0.75)])
g = 0.25; lo = P.min(0) - 3; n = np.ceil((P.max(0) + 3 - lo) / g).astype(int)
img = np.zeros(n[::-1], bool); ij = ((P - lo) / g).astype(int); img[ij[:, 1], ij[:, 0]] = True
img = ndimage.binary_fill_holes(ndimage.binary_closing(img, iterations=6))
c = max(measure.find_contours(img.astype(float), 0.5), key=len)
c = measure.approximate_polygon(c, 0.6)[:, ::-1] * g + lo      # mm, (x, y)
NECK_Y, NECK_K = -14.0, 0.62                                  # the neck is drawn shorter (same cone and tip): the chart is about the holes
c[:, 1] = np.where(c[:, 1] < NECK_Y, NECK_Y + (c[:, 1] - NECK_Y) * NECK_K, c[:, 1])
holes = {h["name"]: h for h in json.load(open(D + ".json"))["measurements"]["holes"]}
print("bbox", P.min(0), P.max(0), "outline pts", len(c))
for k, h in holes.items(): print(k, h["deck"], np.round(h["centre"], 1), round(h["d_kernel_mm"], 1))
left = sorted([k for k in holes if k.startswith("L_") and holes[k]["deck"] == "top"], key=lambda k: holes[k]["centre"][0])
print("left row by place:", left)
assert left == ["L_index", "L_middle", "L_ring", "L_pinky"], left
ORDER = ["sub1", "sub2", "R_pinky", "R_ring", "R_middle", "R_index", "L_ring", "L_middle", "L_index", "L_thumb", "R_thumb", "L_pinky"]   # Taiwanese
nat = lambda i: set(ORDER[:i])
# Sharps as on the Nintendo/Otsuka, Aketagawa and STL charts: the low three use the subholes, the rest are the note above with R_ring closed.
NOTES = [("A", nat(0)), ("A♯ B♭", {"sub2"}), ("B", nat(1)), ("C", nat(2)), ("C♯ D♭", {"sub1", "R_pinky"}), ("D", nat(3)),
         ("D♯ E♭", {"sub1", "R_pinky", "R_ring"}), ("E", nat(4)), ("F", nat(5)), ("F♯ G♭", nat(6) - {"R_ring"}), ("G", nat(6)),
         ("G♯ A♭", nat(7) - {"R_ring"}), ("A", nat(7)), ("A♯ B♭", nat(8) - {"R_ring"}), ("B", nat(8)), ("C", nat(9)),
         ("C♯ D♭", nat(10) - {"R_ring"}), ("D", nat(10)), ("D♯ E♭", nat(11) - {"R_ring"}), ("E", nat(11)), ("F", nat(12))]
x0, y0 = c.min(0); x1, y1 = c.max(0); W, Hh = x1 - x0, y1 - y0
sc = 2.0; cw, ch = W * sc + 30, Hh * sc + 84; cols = 7
def xy(p, ox, oy): return ox + (p[0] - x0) * sc, oy + (y1 - p[1]) * sc
def ylow(x):                                                    # lower edge of the outline at x (mm)
    ys = [a[1] + (b[1] - a[1]) * (x - a[0]) / (b[0] - a[0]) for a, b in zip(c, np.roll(c, -1, 0)) if (a[0] - x) * (b[0] - x) < 0]
    return min(ys)
S = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {cols*cw+40:.0f} {3*ch+150:.0f}" font-family="Helvetica, Arial, sans-serif">',
     f'<rect width="100%" height="100%" fill="#fff"/>',
     f'<text x="{(cols*cw+40)/2:.0f}" y="44" text-anchor="middle" font-size="30" fill="#111">12-hole alto C fingering chart (Taiwanese)</text>',
     f'<text x="{(cols*cw+40)/2:.0f}" y="70" text-anchor="middle" font-size="15" fill="#555">Seen from above, mouthpiece toward you. The two dots outside the outline are the thumb holes on the back.</text>']
for i, (note, opened) in enumerate(NOTES):
    r, q = divmod(i, 7); ox = 20 + q * cw + 13; oy = 96 + r * ch + 34
    S.append(f'<rect x="{ox-13:.1f}" y="{oy-34:.1f}" width="{cw:.1f}" height="{ch:.1f}" fill="none" stroke="#111" stroke-width="1.2"/>')
    S.append(f'<text x="{ox-13+cw/2:.1f}" y="{oy-10:.1f}" text-anchor="middle" font-size="22" fill="#111">{note}</text>')
    S.append('<path d="M' + " L".join(f"{a:.1f} {b:.1f}" for a, b in (xy(p, ox, oy) for p in c)) + ' Z" fill="#fff" stroke="#111" stroke-width="1.6" stroke-linejoin="round"/>')
    for k, h in holes.items():
        p = np.array(h["centre"][:2]); rad = 5.2 if k.startswith("sub") else 9.5
        if k.startswith("sub"):                                 # drawn larger than life: push a subhole clear of its neighbour
            q = min((np.array(o["centre"][:2]) for n, o in holes.items() if n != k and o["deck"] == "top"), key=lambda q: np.hypot(*(p - q)))
            p = q + (p - q) / np.hypot(*(p - q)) * max(np.hypot(*(p - q)), (9.5 + 5.2 + 8) / sc)
        if h["deck"] != "top":                                  # thumbs: outside the outline, beside the neck, as on the STL chart
            p[0] += -9 if k == "L_thumb" else 4
            p[1] = ylow(p[0]) - (15 if k == "L_thumb" else 8.5)
        a, b = xy(p, ox, oy)
        S.append(f'<circle cx="{a:.1f}" cy="{b:.1f}" r="{rad:.1f}" fill="{"#fff" if k in opened else "#111"}" stroke="#111" stroke-width="2"/>')
S.append(f'<circle cx="40" cy="{3*ch+124:.0f}" r="7" fill="#111"/><text x="54" y="{3*ch+129:.0f}" font-size="15" fill="#111">closed</text>'
         f'<circle cx="130" cy="{3*ch+124:.0f}" r="7" fill="#fff" stroke="#111" stroke-width="1.6"/><text x="144" y="{3*ch+129:.0f}" font-size="15" fill="#111">open</text>'
         f'<text x="220" y="{3*ch+129:.0f}" font-size="15" fill="#555">Outline and hole places: prefab P4-bowl-sculpt-grip-75-cone-neck-lean. Not printed or measured.</text></svg>')
open(out, "w").write("\n".join(S))
