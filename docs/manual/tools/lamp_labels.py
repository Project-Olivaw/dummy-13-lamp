"""Draws the arrows, labels and tags on the raw renders: lamp_labels.py <raw folder> <picture folder>."""
import glob
import json
import math
import os
import sys

from PIL import Image, ImageChops, ImageDraw, ImageFont

FONT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "latex", "fonts", "SourceSansPro-Bold.otf")
BLUE, INK, ORANGE = (31, 95, 191), (31, 29, 26), (249, 91, 22)
PAD = 40


def arrow(d, a, b, w):
    ang = math.atan2(b[1] - a[1], b[0] - a[0]); h = w * 3.4
    for col, k in (((255, 255, 255), 1.9), (BLUE, 1.0)):
        e = (b[0] - h * 0.8 * math.cos(ang), b[1] - h * 0.8 * math.sin(ang))
        d.line([tuple(a), e], fill=col, width=int(w * k))
        g = (k - 1) * w * 0.5
        tip = (b[0] + g * math.cos(ang), b[1] + g * math.sin(ang))
        d.polygon([tip] + [(tip[0] - (h + 2 * g) * math.cos(ang + s * 0.48), tip[1] - (h + 2 * g) * math.sin(ang + s * 0.48)) for s in (1, -1)], fill=col)


def draw(src, dst):
    im = Image.open(src).convert("RGBA")
    if os.path.basename(src).startswith("hero"):               # photographs keep their frame
        bg = Image.new("RGBA", im.size, "white"); bg.alpha_composite(im); bg.convert("RGB").save(dst, optimize=True)
        if im.getextrema()[3][0] < 255:                              # a cut-out for the video's cards
            im.crop(im.getchannel("A").point(lambda a: 255 * (a > 90)).getbbox()).save(dst[:-4] + "-cut.png", optimize=True)
        return
    S = 2
    bg = Image.new("RGBA", (im.width + 2 * PAD, im.height + 2 * PAD), "white"); bg.alpha_composite(im, (PAD, PAD))
    im = bg.resize((bg.width * S, bg.height * S), Image.LANCZOS); d = ImageDraw.Draw(im)
    fs = max(26, int(im.width / S * 0.024)) * S; font = ImageFont.truetype(FONT, fs)
    marks = json.load(open(src[:-4] + ".json"))
    P = lambda p: ((p[0] + PAD) * S, (p[1] + PAD) * S)
    for m in marks:
        if "arrow" in m:
            arrow(d, P(m["arrow"][0]), P(m["arrow"][1]), 7 * S)
    for m in marks:
        if "label" in m:
            x, y = P(m["at"]); lx, ly = x + m["d"][0] * S, y + m["d"][1] * S
            w2 = d.textlength(m["label"], font=font) / 2 + fs * 0.45; h = fs * 1.3
            lx = min(max(lx, w2 + 6), im.width - w2 - 6); ly = min(max(ly, h / 2 + 6), im.height - h / 2 - 6)
            d.line([(x, y), (lx, ly)], fill=INK, width=2 * S); d.ellipse([x - 4 * S, y - 4 * S, x + 4 * S, y + 4 * S], fill=INK)
            d.rounded_rectangle([lx - w2, ly - h / 2, lx + w2, ly + h / 2], h / 2, fill="white", outline=INK, width=2 * S)
            d.text((lx, ly), m["label"], fill=INK, font=font, anchor="mm")
        if "tag" in m:
            x, y = P(m["at"]); r = fs * 0.95
            d.rounded_rectangle([x - r, y - r, x + r, y + r], r * 0.3, fill=ORANGE)
            d.text((x, y), m["tag"], fill="white", font=ImageFont.truetype(FONT, int(fs * 1.4)), anchor="mm")
    im = im.resize((im.width // S, im.height // S), Image.LANCZOS).convert("RGB")
    bb = ImageChops.difference(im, Image.new("RGB", im.size, "white")).getbbox()
    if bb:
        im = im.crop((max(0, bb[0] - 14), max(0, bb[1] - 14), min(im.width, bb[2] + 14), min(im.height, bb[3] + 14)))
    im.save(dst, optimize=True)


raw, out = sys.argv[1:3]
os.makedirs(out, exist_ok=True)
for f in sorted(glob.glob(os.path.join(raw, "*.png"))):
    draw(f, os.path.join(out, os.path.basename(f)))
