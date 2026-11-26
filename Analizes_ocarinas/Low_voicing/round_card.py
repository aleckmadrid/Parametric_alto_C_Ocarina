"""Round bowl run: the photo-matched views of several trials in one picture, for judging by eye (system Python, Pillow).

    python Analizes_ocarinas/Low_voicing/round_card.py OUT.png s3-xA1 s3-xB1 ... [--matte] [--photo] [--px 300]

One row per trial: the four glossy views (face, tail34, bulb34, low); --matte adds the four matte views after them; --photo puts
the owner's photo (four panels, reordered to match) in the first row. The photo is a third-party image kept on this disk only:
a card made with --photo must stay out of git.
"""
import pathlib
import sys

from PIL import Image, ImageDraw, ImageFont

HERE = pathlib.Path(__file__).resolve().parent
IMG = HERE / "images_s3"
PHOTO = HERE / "reference_photos" / "round_bowl_targets" / "target_3_blue_ceramic_round_bowl_four_views.png"
VIEWS = ("face", "tail34", "bulb34", "low")
# the photo's panels in the order of VIEWS: top left (straight, close), bottom left and top right (three-quarter), bottom right (low)
PHOTO_BOX = {"face": (0, 0, 627, 627), "tail34": (0, 627, 627, 1254), "bulb34": (627, 0, 1254, 627), "low": (627, 627, 1254, 1254)}


def font(size):
    for name in ("arialbd.ttf", "arial.ttf", "DejaVuSans.ttf"):
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            pass
    return ImageFont.load_default()


def main(argv):
    out = argv[0]
    px = int(argv[argv.index("--px") + 1]) if "--px" in argv else 300
    names = [a for a in argv[1:] if not a.startswith("--") and not (a.isdigit())]
    matte, photo = "--matte" in argv, "--photo" in argv
    kinds = ["rg"] + (["rv"] if matte else [])
    cols = len(VIEWS) * len(kinds)
    lab = 22
    rows = names[:]
    if photo:
        rows = ["PHOTO"] + rows
    W, H = cols * px, len(rows) * (px + lab)
    im = Image.new("RGB", (W, H), "white")
    dr = ImageDraw.Draw(im)
    f = font(15)
    ph = Image.open(PHOTO).convert("RGB") if photo else None
    for r, name in enumerate(rows):
        y = r * (px + lab)
        dr.text((4, y + 2), "the owner's photo (third-party, not for git)" if name == "PHOTO" else name, font=f, fill=(20, 40, 110))
        for k, kind in enumerate(kinds):
            for c, v in enumerate(VIEWS):
                x = (k * len(VIEWS) + c) * px
                if name == "PHOTO":
                    if kind != "rg":
                        continue
                    tile = ph.crop(PHOTO_BOX[v])
                else:
                    p = IMG / f"P4_{name}_{kind}_{v}.png"
                    if not p.exists():
                        continue
                    tile = Image.open(p).convert("RGB")
                im.paste(tile.resize((px, px), Image.LANCZOS), (x, y + lab))
    im.save(out)
    print("wrote", out, im.size)


if __name__ == "__main__":
    main(sys.argv[1:])
