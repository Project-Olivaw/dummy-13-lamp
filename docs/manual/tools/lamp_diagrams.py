"""The manual's flat diagrams, drawn from scratch: lamp_diagrams.py <picture folder>."""
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Circle, FancyArrowPatch, FancyBboxPatch, Polygon, Rectangle

HERE = os.path.dirname(os.path.abspath(__file__)); OUT = sys.argv[1]
for f in ("Bold", "Regular"):
    fm.fontManager.addfont(os.path.join(HERE, "..", "latex", "fonts", f"SourceSansPro-{f}.otf"))
plt.rcParams["font.family"] = "Source Sans Pro"
INK, ORANGE, RED, BLUE, GREY, PALE, GREEN = "#1F1D1A", "#C84005", "#C81E24", "#1F5FBF", "#8A8A8A", "#F1F0EE", "#2E7D4F"
SLV = "#F2541B"
LIVE, NEUT = INK, "#9A9A9A"


def fig(w, h):
    f, a = plt.subplots(figsize=(w / 14, h / 14)); a.set_xlim(0, w); a.set_ylim(0, h); a.axis("off"); a.set_aspect("equal")
    f.subplots_adjust(0, 0, 1, 1); return a


def box(a, x, y, w, h, fc="white", ec=INK, lw=2, r=1.2, z=2):
    a.add_patch(FancyBboxPatch((x + r, y + r), w - 2 * r, h - 2 * r, boxstyle=f"round,pad={r}", fc=fc, ec=ec, lw=lw, zorder=z))


def t(a, x, y, s, size=15, c=INK, w="bold", ha="center", va="center", z=6):
    a.text(x, y, s, fontsize=size, color=c, weight=w, ha=ha, va=va, zorder=z, linespacing=1.15)


def wire(a, pts, c, lw=5, z=3):
    x, y = zip(*pts)
    if c == NEUT:
        a.plot(x, y, color=INK, lw=lw + 2, zorder=z, solid_capstyle="butt", solid_joinstyle="round"); c = "white"
    a.plot(x, y, color=c, lw=lw, zorder=z + .1, solid_capstyle="butt", solid_joinstyle="round")


def switch(a, x, y, on, w=16):
    box(a, x, y - 5, w, 13, PALE)
    if not on:  # an open switch must show a gap: hide the wire that was drawn straight through
        a.add_patch(Rectangle((x + 3, y - 1.2), w - 6, 2.4, fc=PALE, ec="none", zorder=5))
    for k in (3, w - 3):
        a.add_patch(Circle((x + k, y), .9, fc=ORANGE, ec=INK, lw=1.5, zorder=7))
    a.plot([x + 3, x + w - 3], [y, y if on else y + 5.5], color=ORANGE, lw=5, zorder=6)


def plug(a, x, y, w=13, h=22):
    """blades to the left: narrow on top (live), wide below (neutral)"""
    box(a, x, y - h / 2, w, h, "#3a3a3a")
    a.add_patch(Rectangle((x - 9, y + 4), 9, 3, fc="#D9B65C", ec=INK, lw=1.5, zorder=3)); a.add_patch(Rectangle((x - 9, y - 7.6), 9, 4.6, fc="#D9B65C", ec=INK, lw=1.5, zorder=3))


def meter(a, x, y, text, color, note=""):
    box(a, x, y, 24, 30, "#F7C948"); box(a, x + 3, y + 17, 18, 10, "#DDE6D5", lw=1.5, r=.6, z=4); t(a, x + 12, y + 22, text, 17, color)
    a.add_patch(Circle((x + 12, y + 9), 5, fc="#333", ec=INK, zorder=4)); a.plot([x + 12, x + 15], [y + 9, y + 12.5], color="white", lw=2.5, zorder=5)
    if note: t(a, x + 14, y - 4, note, 18, color)


def probe(a, pts, c):
    x, y = zip(*pts); a.plot(x, y, color=c, lw=3, zorder=7.5); a.add_patch(Circle(pts[-1], 1.1, fc=c, ec="white", lw=1, zorder=9))


def save(n):
    plt.savefig(os.path.join(OUT, n + ".png"), dpi=170, facecolor="white"); plt.close()


def plug3(a, x, y, w=10):
    """Side view of the three-pin plug, tips to the left: live, neutral, earth from top to bottom."""
    box(a, x, y - 11, w, 22, "#3a3a3a")
    for dy, h in ((6, 2.6), (0, 3.2)):
        a.add_patch(Rectangle((x - 9, y + dy - h / 2), 9, h, fc="#D9B65C", ec=INK, lw=1.5, zorder=3))
    a.add_patch(FancyBboxPatch((x - 10.5, y - 7), 11, 2, boxstyle="round,pad=.5", fc="#D9B65C", ec=INK, lw=1.5, zorder=1.8))


def cap(a, x, y):
    a.plot([x, x + 5], [y, y], color=INK, lw=13, zorder=6, solid_capstyle="round")


def joint(a, x, y, w=11):
    a.plot([x, x + w], [y, y], color="#111111", lw=15, zorder=6, solid_capstyle="butt")


def circuit():
    a = fig(190, 80); y1, y2, y3 = 56, 38, 24
    box(a, 3, 16, 17, 50, PALE); t(a, 11.5, 72, "wall outlet\n120 V, 60 Hz", 14)
    for y, h in ((y1, 4.5), (y2, 7)):
        a.add_patch(Rectangle((10, y - h / 2), 2, h, fc=INK, zorder=4))
    a.add_patch(Circle((11, y3), 1.8, fc=INK, zorder=4))
    wire(a, [(12, y1), (160, y1), (160, 53)], LIVE); wire(a, [(12, y2), (160, y2), (160, 41)], NEUT); wire(a, [(12, y3), (119, y3)], GREEN)
    box(a, 47, 16, 40, 50, "#EDEDED", ORANGE, z=1.5); t(a, 67, 72, "switch box", 15, ORANGE); joint(a, 49, y1, 6); joint(a, 79, y1, 6); switch(a, 57, y1, False, 20)
    t(a, 33, 61, "live", 14); t(a, 33, 43, "neutral", 14, "#555"); t(a, 33, 29, "earth", 14, GREEN); t(a, 33, 72, "laptop cord", 14, GREY); t(a, 67, 31, "both pass whole", 13, GREY)
    box(a, 107, 15, 30, 51, "#FBE9E2", ORANGE, z=1.5); joint(a, 119, y1); joint(a, 112, y2); cap(a, 119, y3); t(a, 122, 72, "joint box", 15, ORANGE)
    a.add_patch(Circle((160, 47), 7.5, fc="#FFF3C4", ec=INK, lw=2, zorder=5)); t(a, 160, 47, "LED\n7 W", 13)
    t(a, 179, 47, "socket\nleads in\na sleeve", 13, GREY); t(a, 156, 24, "earth: capped,\njoined to nothing", 13, GREEN)
    t(a, 95, 7, "7 W / 120 V = 0.06 A.  Four soldered joints, all in the live or neutral, all in a closed box.", 15)
    save("circuit")


def face(a, x, y, plug, cut=False):
    """Outlet or plug seen from the front with the earth DOWN. NEMA 5-15: outlet neutral left, live right; plug mirrored."""
    c, fc = ("#D9B65C", "#3a3a3a") if plug else (INK, PALE)
    box(a, x, y, 38, 42, fc, z=2)
    for left in (True, False):
        neutral = left != plug
        h = 13 if neutral else 10.4
        a.add_patch(Rectangle((x + (10 if left else 25), y + 26 - h / 2), 3, h, fc=c, ec=INK, lw=1.5, zorder=4))
    if cut:
        a.plot([x + 13, x + 25], [y + 5, y + 15], color=RED, lw=5, zorder=6); a.plot([x + 13, x + 25], [y + 15, y + 5], color=RED, lw=5, zorder=6)
    else:
        a.add_patch(Circle((x + 19, y + 10), 3, fc=c, ec=INK, lw=1.5, zorder=4))


def plug_ends():
    a = fig(180, 80)
    face(a, 14, 20, False); t(a, 33, 72, "outlet, facing you,\nround hole down", 14); t(a, 25, 14, "neutral", 14, "#555"); t(a, 42, 14, "live", 14)
    face(a, 72, 20, True); t(a, 91, 72, "plug, blades facing you,\nround pin down", 14, GREEN); t(a, 82, 14, "LIVE", 15); t(a, 100, 14, "neutral", 14, "#555"); t(a, 91, 6, "pin down: Live is on the Left", 15, GREEN)
    face(a, 130, 20, True, True); t(a, 149, 72, "never cut the pin off,\nnever use an adapter", 14, RED); t(a, 149, 11, "no round hole at the wall:\nuse another outlet", 14, RED); save("plug")


def routes():
    a = fig(180, 92)
    t(a, 4, 86, "Main: the laptop cord, with your red rocker in a printed switch box.", 15, GREEN, ha="left")
    plug3(a, 14, 68, 10); wire(a, [(24, 74), (145, 74)], LIVE, 4); wire(a, [(24, 68), (145, 68)], NEUT, 4); wire(a, [(24, 62), (112, 62)], GREEN, 4)
    box(a, 44, 56, 38, 25, "#EDEDED", ORANGE, z=1.5); switch(a, 53, 74, False, 20); joint(a, 46, 74, 6); joint(a, 74, 74, 6)
    box(a, 102, 57, 28, 23, "#FBE9E2", ORANGE, z=1.5); joint(a, 114, 74, 10); joint(a, 107, 68, 10); cap(a, 112, 62); t(a, 90, 51, "4 soldered joints. The plug fits one way only.", 15)
    t(a, 4, 40, "Second: the bought lamp cord, only if one blade is wider.", 15, BLUE, ha="left")
    plug(a, 14, 24, 10, 17); wire(a, [(24, 27), (145, 27)], LIVE, 4); wire(a, [(24, 21), (145, 21)], NEUT, 4); switch(a, 53, 27, False, 20)
    box(a, 102, 13, 28, 21, "#FBE9E2", ORANGE, z=1.5); joint(a, 114, 27, 10); joint(a, 107, 21, 10); t(a, 63, 14, "closed at the factory", 13, GREY); t(a, 90, 5, "2 soldered joints. Same width blades: do not use it.", 15)
    for y in (71, 24):
        a.add_patch(Circle((151, y), 7, fc="#FFF3C4", ec=INK, lw=2, zorder=5)); t(a, 151, y, "LED", 13)
    save("routes")


CU = "#C77B3B"


def core(a, x0, x1, y, c, lw=16):
    a.plot([x0, x1], [y, y], color=c, lw=lw, zorder=3, solid_capstyle="butt")


def coil(a, x0, n, y, step=2.0):
    for k in range(n):
        a.plot([x0 + k * step, x0 + k * step + 1.4], [y - 2.6, y + 2.6], color=CU, lw=5, zorder=5, solid_capstyle="round")


def splice():
    a = fig(180, 128); lead = "#8C9099"
    t(a, 45, 123, "1  tubes on first, then strip 28 mm", 15); y = 104
    core(a, 4, 14, y, INK); core(a, 14, 32, y, CU, 7); core(a, 58, 88, y, lead); core(a, 40, 58, y, CU, 7)
    a.add_patch(Rectangle((61, y - 3.2), 11, 6.4, fc="#777", ec=INK, lw=1.5, zorder=5)); a.add_patch(Rectangle((74, y - 4), 11, 8, fc="#555", ec=INK, lw=1.5, zorder=5)); t(a, 70, y - 10, "two tubes on the socket lead", 13, GREY); t(a, 12, y - 10, "cord wire", 13, GREY)
    t(a, 135, 123, "2  cross in the middle and wrap", 15)
    core(a, 96, 122, y, INK); core(a, 150, 176, y, lead); a.plot([122, 150], [y, y], color=CU, lw=6, zorder=3); coil(a, 126, 4, y); coil(a, 139, 4, y); t(a, 136, y - 10, "3 or more tight turns each way", 13, GREY)
    t(a, 45, 82, "3  pull, then solder", 15); y = 63
    core(a, 4, 32, y, INK); core(a, 58, 88, y, lead); a.add_patch(FancyBboxPatch((33, y - 2.4), 24, 4.8, boxstyle="round,pad=.6", fc="#C9CDD2", ec=INK, lw=1.5, zorder=5)); t(a, 45, y - 10, "shiny, smooth, no spike", 13, GREY)
    t(a, 135, 82, "4  two tubes, one over the other", 15)
    core(a, 96, 176, y, INK); a.plot([150, 176], [y, y], color=lead, lw=16, zorder=3.1, solid_capstyle="butt")
    a.add_patch(Rectangle((112, y - 5.6), 48, 11.2, fc="#D8DADC", ec=INK, lw=1.8, zorder=4)); a.add_patch(Rectangle((115, y - 4.2), 42, 8.4, fc="#8E9296", ec=INK, lw=1.5, zorder=5)); a.add_patch(Rectangle((129, y - 2.4), 14, 4.8, fc="#E6E8EA", ec=INK, lw=1.2, zorder=6))
    for x0, x1 in ((115, 129), (143, 157)):
        a.annotate("", (x0, y - 9.5), (x1, y - 9.5), arrowprops=dict(arrowstyle="<->", color=BLUE, lw=2.2))
    t(a, 136, y - 14.5, "10 mm or more past the metal, each side", 13, BLUE)
    t(a, 90, 38, "Never like this", 15, RED); y = 24
    a.add_patch(Rectangle((14, y - 7), 50, 14, fc="#D8DADC", ec=RED, lw=2.5, zorder=2)); core(a, 4, 74, y + 3, INK, 9); core(a, 4, 74, y - 3, "#B9BCC0", 9)
    for dy in (3, -3):
        a.plot([32, 46], [y + dy, y + dy], color=CU, lw=8, zorder=5)
    t(a, 39, 9, "one tube round both bare joints", 13, RED)
    core(a, 100, 126, y, INK); core(a, 146, 172, y, lead); a.plot([126, 146], [y, y], color=CU, lw=6, zorder=3); a.add_patch(Polygon([(134, y + 1), (137, y + 10), (139, y + 1)], fc="#C9CDD2", ec=RED, lw=2, zorder=6))
    t(a, 136, 9, "a spike, tape, or a twist with no solder", 13, RED); save("splice")


def stagger():
    a = fig(180, 70); lead = "#8C9099"
    box(a, 4, 22, 36, 26, "#3a3a3a", z=2); t(a, 22, 35, "jacket", 15, "white")
    core(a, 40, 78, 44, INK, 12); core(a, 40, 56, 35, "#fff", 12); wire(a, [(40, 35), (58, 35)], GREEN, 11); core(a, 40, 98, 26, INK, 14); core(a, 40, 98, 26, "white", 10)
    core(a, 78, 156, 44, lead, 12); core(a, 98, 156, 26, lead, 12)
    for x, y in ((62, 44), (88, 26)):
        a.plot([x, x + 34], [y, y], color="#111", lw=20, zorder=5, solid_capstyle="butt"); a.plot([x + 12, x + 22], [y, y], color=CU, lw=5, zorder=6, solid_capstyle="butt")
    a.plot([52, 64], [35, 35], color="#111", lw=17, zorder=5, solid_capstyle="round"); box(a, 156, 20, 18, 30, SLV, z=2); t(a, 165, 35, "sleeve", 13, "white")
    t(a, 79, 54, "live joint", 14); t(a, 105, 15.5, "neutral joint", 14); t(a, 80, 35, "earth: cap", 13, GREEN); t(a, 90, 64, "The bare parts (copper colour) never lie side by side", 15)
    t(a, 90, 6, "Live cord wire: 15 mm shorter.  Neutral socket lead: 15 mm shorter.  Earth: 20 mm.", 14); save("stagger")


def cord_cut():
    a = fig(180, 62)
    plug3(a, 16, 34, 12); core(a, 28, 122, 34, "#2b2b2b", 26); box(a, 122, 22, 30, 24, "#3a3a3a"); t(a, 137, 34, "C5 end", 14, "white")
    a.plot([112, 112], [20, 48], color=RED, lw=4, ls=(0, (2, 1)), zorder=6); t(a, 92, 53, "1  cut here, 15 cm from the end", 15, RED); t(a, 137, 16, "2  this piece is for practice,\nthen throw it away", 13, RED)
    t(a, 20, 53, "bag over the plug", 15, ORANGE); box(a, 1.5, 19, 32, 30, "none", ORANGE, lw=3, z=7); t(a, 70, 12, "3  bag on until chapter G", 14, ORANGE); save("cut")


def meter_check():
    a = fig(150, 56)
    meter(a, 18, 16, "O L", INK, "apart: open line"); probe(a, [(42, 24), (50, 20), (55, 32)], RED); probe(a, [(42, 20), (56, 14), (64, 30)], INK)
    meter(a, 88, 16, "0.3", GREEN, "together: beep"); probe(a, [(112, 24), (122, 20), (128, 32)], RED); probe(a, [(112, 20), (126, 12), (130, 32)], INK)
    t(a, 75, 52, "Dial on continuity. 0.3 is only an example.", 18); save("t-meter")


def cord_panel(a, x, y, ends, text, c, title, lamp=False, on=True):
    """Contacts: L N E at the plug (left), l n e at the far end (right). Leads run outside, over no other contact."""
    plug3(a, x + 12, y, 8); Y = {"l": y + 6, "n": y, "e": y - 6}
    for k, col in (("l", LIVE), ("n", NEUT), ("e", GREEN)):
        far = x + 72 if not (lamp and k == "e") else x + 58
        wire(a, [(x + 20, Y[k]), (far, Y[k])], col, 4)
        if not lamp: a.plot([x + 72, x + 77], [Y[k]] * 2, color=CU, lw=4, zorder=3)
    if lamp:
        box(a, x + 25, y - 10, 19, 24, "#EDEDED", ORANGE, z=1.5); switch(a, x + 27, Y["l"], on, 15)
        box(a, x + 48, y - 10, 15, 20, "#FBE9E2", ORANGE, z=1.5); joint(a, x + 53, Y["l"], 7); joint(a, x + 50, Y["n"], 7); a.plot([x + 56, x + 58], [Y["e"]] * 2, color=INK, lw=11, zorder=6, solid_capstyle="round")
        box(a, x + 71, y - 5, 10, 16, "#F3F1EC", z=2.5)
        for k in "ln": a.add_patch(Circle((x + 76, Y[k]), 2, fc="#444", ec=INK, zorder=4))
    side = {"L": x - 1.5, "N": x + .2, "E": x - 1.5, "l": x + 84, "n": x + 84, "e": x + 84}
    for i, (e, col, d) in enumerate(zip(ends, (RED, BLUE), (0, 3))):
        left = e.isupper(); px = x + (4 if e != "E" else 2.5) if left else x + 76; py = Y[e.lower()]; sx = side[e] - (1.8 * i if left else 0)
        probe(a, [(x + 42 + (-5 if left else 5), y - 18), (sx, y - 16 - d), (sx, py), (px, py)], col)
    box(a, x + 28, y - 23, 28, 9, "#DDE6D5", r=1, z=8); t(a, x + 42, y - 18.5, text, 14, c, z=9); t(a, x + 42, y + 17, title, 13.5)


def window():
    """The jacket opened in the middle of the cord, and the one cut."""
    a = fig(180, 84); y = 50
    for x, w in ((4, 40), (136, 40)):
        box(a, x, y - 11, w, 22, "#3a3a3a", z=4); t(a, x + w / 2, y, "jacket", 15, "white")
    core(a, 42, 88, y + 6, INK, 13); core(a, 92, 138, y + 6, INK, 13); wire(a, [(42, y), (138, y)], GREEN, 11); core(a, 42, 138, y - 6, INK, 14); core(a, 42, 138, y - 6, "white", 10)
    a.plot([90, 90], [y + 1.8, y + 17], color=RED, lw=4, ls=(0, (2, 1)), zorder=7); t(a, 90, 73, "cut LIVE only, in the middle", 16, RED)
    a.annotate("", (44, 33), (136, 33), arrowprops=dict(arrowstyle="<->", color=BLUE, lw=2.5)); t(a, 90, 28, "85 mm without jacket", 16, BLUE)
    t(a, 62, y + 13, "live", 14); t(a, 118, y + 13, "live", 14); t(a, 4, 17, "to the plug: about 80 cm", 14, GREY, ha="left"); t(a, 176, 17, "to the cut end: 45 cm", 14, GREY, ha="right")
    t(a, 90, 8, "Neutral and earth stay whole. One nick in either: that piece of cord is finished.", 15, RED); save("window")


def tab():
    """One switch tab, from the side: hook, solder, two tubes."""
    a = fig(180, 128)
    def sw(x, y):
        box(a, x, y - 13, 20, 26, "#2b2b2b", r=1.5, z=5); a.add_patch(Rectangle((x - 3.5, y - 15), 3.8, 30, fc="#2b2b2b", ec=INK, zorder=5)); box(a, x - 8, y - 11, 5.5, 22, RED, r=1.2, z=4)
        a.add_patch(Rectangle((x + 20, y - 4), 17, 8, fc="#D9B65C", ec=INK, lw=1.5, zorder=3)); a.add_patch(Circle((x + 31, y), 2, fc="white", ec=INK, lw=1.5, zorder=4))
    t(a, 45, 123, "1  two tubes on the wire, strip 8 mm", 15); sw(12, 103); core(a, 64, 86, 103, INK); a.plot([56, 64], [103, 103], color=CU, lw=7)
    a.add_patch(Rectangle((68, 98.5), 15, 9, fc="#555", ec=INK, lw=1.5, zorder=5)); t(a, 76, 93, "22 mm long", 13, GREY)
    t(a, 135, 123, "2  through the hole, folded flat", 15); sw(102, 103); core(a, 144, 176, 103, INK); a.plot([133, 144], [101.6, 103], color=CU, lw=6, zorder=6); a.plot([133, 141], [104.4, 104.4], color=CU, lw=6, zorder=6)
    t(a, 45, 82, "3  solder: 3 seconds, then stop", 15); sw(12, 62); core(a, 56, 86, 62, INK); a.add_patch(FancyBboxPatch((41, 59.5), 12, 5, boxstyle="round,pad=.6", fc="#C9CDD2", ec=INK, lw=1.5, zorder=6)); t(a, 45, 45, "smooth, no spike, body not soft", 13, GREY)
    t(a, 135, 82, "4  tubes down to the body", 15); sw(102, 62); core(a, 146, 176, 62, INK)
    a.add_patch(Rectangle((122.2, 55.5), 41, 13, fc="#D8DADC", ec=INK, lw=1.8, zorder=6)); a.add_patch(Rectangle((122.2, 57), 39, 10, fc="#8E9296", ec=INK, lw=1.5, zorder=7)); a.add_patch(Rectangle((122.2, 58.4), 21.5, 7.2, fc="#E6E8EA", ec=INK, lw=1.2, zorder=8))
    a.annotate("", (144, 52), (161, 52), arrowprops=dict(arrowstyle="<->", color=BLUE, lw=2.2)); t(a, 139, 46, "10 mm or more past the metal", 13, BLUE)
    t(a, 90, 34, "Never like this", 15, RED)
    sw(12, 17); core(a, 58, 86, 17, INK); a.plot([43, 58], [17, 17], color=CU, lw=6, zorder=6); a.add_patch(Rectangle((50, 10.5), 26, 13, fc="#D8DADC", ec=RED, lw=2.5, zorder=7)); t(a, 64, 4, "tab in sight beside the body", 13, RED)
    sw(102, 17); a.add_patch(Rectangle((122.2, 8), 34, 18, fc="#D8DADC", ec=RED, lw=2.5, zorder=6)); core(a, 150, 176, 21, INK, 9); core(a, 150, 176, 13, INK, 9); t(a, 143, 4, "one tube round both tabs", 13, RED); save("tab")


def t_cord():
    a = fig(184, 146)
    cord_panel(a, 5, 122, "Ll", "beep", GREEN, "1  live blade to one wire: mark it LIVE"); cord_panel(a, 97, 122, "Nn", "beep", GREEN, "2  neutral blade: mark NEUTRAL")
    cord_panel(a, 5, 74, "Ee", "beep", GREEN, "3  round pin: mark EARTH"); cord_panel(a, 97, 74, "LN", "O L, silent", INK, "4  blade to blade")
    cord_panel(a, 5, 26, "EL", "O L, silent", INK, "5  round pin to live blade"); cord_panel(a, 97, 26, "EN", "O L, silent", INK, "6  round pin to neutral blade"); save("t-cord")


def t_lamp():
    a = fig(184, 146); q = "O L, silent"
    cord_panel(a, 5, 122, "LN", q, INK, "1  blade to blade: silent, ON and OFF", True); cord_panel(a, 97, 122, "Ll", "beep", GREEN, "2  live blade to one contact, rocker ON", True)
    cord_panel(a, 5, 74, "Ll", q, INK, "3  the same two places, rocker OFF", True, False); cord_panel(a, 97, 74, "Nn", "beep", GREEN, "4  neutral blade to the other: beep, ON and OFF", True)
    cord_panel(a, 5, 26, "EL", q, INK, "5  round pin to each blade: ON and OFF", True); cord_panel(a, 97, 26, "El", q, INK, "6  round pin to each contact: ON and OFF", True); save("t-lamp")


def first_power():
    a = fig(180, 74)
    box(a, 4, 24, 15, 28, PALE); t(a, 11.5, 60, "GFCI outlet,\nif any", 18); a.add_patch(Rectangle((9, 38), 1.6, 8, fc=INK)); a.add_patch(Rectangle((13, 39), 1.6, 6, fc=INK)); a.add_patch(Circle((11.8, 32), 1.3, fc=INK))
    a.plot([19, 32], [38, 38], color=INK, lw=5); box(a, 32, 31, 32, 14, "#EDEDED"); box(a, 35, 34, 8, 8, RED, r=.8, z=4); t(a, 48, 51, "power strip,\nif you have one", 17, RED)
    for x in (49, 57):
        a.add_patch(Rectangle((x, 36), 1.4, 6, fc=INK, zorder=4)); a.add_patch(Rectangle((x + 3, 36.6), 1.4, 4.8, fc=INK, zorder=4)); a.add_patch(Circle((x + 2.2, 34), .9, fc=INK, zorder=4))
    a.plot([64, 82, 92], [38, 28, 26], color=INK, lw=4); box(a, 92, 22, 17, 8, "#3a3a3a", r=1); box(a, 98, 24, 6, 4, RED, r=.6, z=5); t(a, 100, 36, "switch box", 17, ORANGE); a.plot([109, 122, 134], [26, 24, 26], color=INK, lw=4)
    box(a, 86, 18, 86, 4, "#D8D4CC", r=.8); t(a, 146, 12, "bare, hard table", 18)
    a.add_patch(Circle((152, 52), 7, fc=RED, ec=INK, lw=2)); a.add_patch(Rectangle((148, 30), 8, 15, fc=RED, ec=INK, lw=2)); a.plot([149, 146], [30, 22], color=INK, lw=5); a.plot([155, 158], [30, 22], color=INK, lw=5)
    a.add_patch(FancyArrowPatch((26, 12), (38, 32), arrowstyle="-|>", mutation_scale=22, color=BLUE, lw=4, zorder=8)); t(a, 6, 8, "first time: your hand goes here", 20, BLUE, ha="left"); save("t-power")


for f in (circuit, plug_ends, routes, splice, stagger, cord_cut, window, tab, meter_check, t_cord, t_lamp, first_power):
    f()
