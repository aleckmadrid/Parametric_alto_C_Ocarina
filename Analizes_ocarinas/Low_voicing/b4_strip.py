"""Round bowl, B4 refined: the same crop of one picture of several trials side by side (system Python, Pillow).

    python Analizes_ocarinas/Low_voicing/b4_strip.py OUT.png VIEW x0 y0 x1 y1 SCALE s3-yA1 s3-yB4 ...
        VIEW: rg_face, rg_tail34, rg_low, rv_face, rv_tail34, dish, section, thumbclose, ...
"""
import pathlib
import sys

from PIL import Image, ImageDraw

HERE = pathlib.Path(__file__).resolve().parent

if __name__ == "__main__":
    out, view = sys.argv[1], sys.argv[2]
    box = tuple(int(v) for v in sys.argv[3:7])
    scale = float(sys.argv[7])
    trials = sys.argv[8:]
    ims = [Image.open(HERE / "images_s3" / f"P4_{t}_{view}.png").convert("RGB").crop(box) for t in trials]
    w, h = ims[0].size
    W = Image.new("RGB", (len(ims) * (w + 8), h + 18), "white")
    d = ImageDraw.Draw(W)
    for i, (t, im) in enumerate(zip(trials, ims)):
        W.paste(im, (i * (w + 8), 18))
        d.text((i * (w + 8) + 4, 2), t, fill="black")
    W = W.resize((int(W.width * scale), int(W.height * scale)), Image.LANCZOS)
    W.save(out)
    print("wrote", out, W.size)
