"""Raw armour renders -> the manual's pictures: white behind, small enough for git.  python armour_pics.py <raw folder> <img folder>"""
import pathlib
import sys

from PIL import Image

raw, out = map(pathlib.Path, sys.argv[1:3])
WIDTH = {"line-up": 1900, "duo": 1500, "accessories": 1700, "stage": 760, "kit": 760, "parts": 760}
for f in sorted(raw.glob("*.png")):
    kind = f.stem if f.stem in WIDTH else f.stem.split("-")[0]
    if kind not in WIDTH:
        continue
    im = Image.open(f).convert("RGBA")
    page = Image.new("RGBA", im.size, "white")
    page.alpha_composite(im)
    im = page.convert("RGB").resize((WIDTH[kind], round(im.height * WIDTH[kind] / im.width)), Image.LANCZOS)
    if kind in ("kit", "parts"):
        im = im.quantize(256, dither=Image.Dither.FLOYDSTEINBERG)
    im.save(out / f.name, optimize=True)
