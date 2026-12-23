"""The manual's flat diagrams, drawn from scratch: lamp_diagrams.py <picture folder>."""
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Circle, FancyArrowPatch, FancyBboxPatch, Rectangle

HERE = os.path.dirname(os.path.abspath(__file__)); OUT = sys.argv[1]
for f in ("Bold", "Regular"):
    fm.fontManager.addfont(os.path.join(HERE, "..", "latex", "fonts", f"SourceSansPro-{f}.otf"))
plt.rcParams["font.family"] = "Source Sans Pro"
INK, ORANGE, RED, BLUE, GREY, PALE, GREEN = "#1F1D1A", "#C84005", "#C81E24", "#1F5FBF", "#8A8A8A", "#F1F0EE", "#2E7D4F"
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


def lever(a, x, y, c=ORANGE):
    box(a, x, y - 3.5, 13, 7, "#E3EEF2"); box(a, x + 1, y - 1.2, 11, 3.6, c, lw=1.2, r=.6, z=5)


def meter(a, x, y, text, color, note=""):
    box(a, x, y, 24, 30, "#F7C948"); box(a, x + 3, y + 17, 18, 10, "#DDE6D5", lw=1.5, r=.6, z=4); t(a, x + 12, y + 22, text, 17, color)
    a.add_patch(Circle((x + 12, y + 9), 5, fc="#333", ec=INK, zorder=4)); a.plot([x + 12, x + 15], [y + 9, y + 12.5], color="white", lw=2.5, zorder=5)
    if note: t(a, x + 14, y - 4, note, 18, color)


def probe(a, pts, c):
    x, y = zip(*pts); a.plot(x, y, color=c, lw=3, zorder=7.5); a.add_patch(Circle(pts[-1], 1.1, fc=c, ec="white", lw=1, zorder=9))


def save(n):
    plt.savefig(os.path.join(OUT, n + ".png"), dpi=170, facecolor="white"); plt.close()


def circuit():
    a = fig(180, 72); y1, y2 = 47, 21
    box(a, 3, 12, 20, 44, PALE); t(a, 13, 61, "wall outlet\n120 V, 60 Hz", 14)
    a.add_patch(Rectangle((11, y1 - 2.5), 2.2, 5, fc=INK, zorder=4)); a.add_patch(Rectangle((11, y2 - 4), 2.2, 8, fc=INK, zorder=4))
    wire(a, [(13, y1), (128, y1), (150, y1), (150, 40)], LIVE); wire(a, [(13, y2), (128, y2), (150, y2), (150, 27)], NEUT)
    switch(a, 48, y1, False, 20); t(a, 60, 63, "switch in\nthe LIVE wire", 15, ORANGE)
    box(a, 93, 10, 26, 48, "#FBE9E2", ORANGE, z=1.5); lever(a, 99.5, y1); lever(a, 99.5, y2); t(a, 106, 63, "joint box", 15, ORANGE)
    a.add_patch(Circle((150, 34), 7.5, fc="#FFF3C4", ec=INK, lw=2, zorder=5)); t(a, 150, 34, "LED\n7 W", 13)
    t(a, 35, y1 + 7, "live:\nnarrow blade", 13); t(a, 40, y2 - 6, "neutral: wide blade", 13, "#555"); t(a, 58, 34, "ready-made cord", 14, GREY)
    t(a, 168, 34, "socket\nleads in\na sleeve", 13, GREY); t(a, 90, 4, "7 W / 120 V = 0.06 A.  Lowest-rated part in the loop, the switch: 3 A or more.", 14)
    save("circuit")


def plug_ends():
    a = fig(180, 74)
    t(a, 30, 69, "outlet, seen from the front", 14); box(a, 12, 18, 36, 44, PALE)
    a.add_patch(Rectangle((20, 35), 3, 17, fc=INK, zorder=4)); a.add_patch(Rectangle((36, 38), 3, 12.6, fc=INK, zorder=4)); a.add_patch(Circle((30, 27), 3, fc=INK, zorder=4))
    t(a, 14, 12, "wide:\nneutral", 13, "#555"); t(a, 45, 12, "narrow:\nlive", 13); 
    t(a, 88, 69, "the plug you want", 14, GREEN); box(a, 72, 34, 32, 27, "#3a3a3a")
    a.add_patch(Rectangle((79, 17), 7.9, 17, fc="#D9B65C", ec=INK, lw=1.5)); a.add_patch(Rectangle((93, 17), 6.3, 17, fc="#D9B65C", ec=INK, lw=1.5))
    t(a, 83, 12, "7.9 mm", 13); t(a, 97, 12, "6.3 mm", 13); t(a, 89, 5, "one blade is wider: it fits one way", 13, GREEN)
    t(a, 148, 69, "send this back", 14, RED); box(a, 132, 34, 32, 27, "#8a8a8a")
    a.add_patch(Rectangle((139, 17), 6.3, 17, fc="#D9B65C", ec=INK, lw=1.5)); a.add_patch(Rectangle((152, 17), 6.3, 17, fc="#D9B65C", ec=INK, lw=1.5))
    t(a, 148, 12, "same width", 13); t(a, 148, 5, "fits both ways: the switch may\nend up in the neutral", 13, RED); save("plug")


def routes():
    a = fig(180, 84)
    def row(y, title, c):
        t(a, 4, y + 17, title, 14, c, ha="left"); plug(a, 14, y, 10, 17)
    row(58, "Route A: ready-made cord with its own switch.  Two joints, both inside the box.", GREEN)
    wire(a, [(24, 60.5), (145, 60.5)], LIVE, 4); wire(a, [(24, 55.5), (145, 55.5)], NEUT, 4); switch(a, 50, 60.5, False, 18); t(a, 59, 50, "closed, factory-made", 12, GREY)
    box(a, 112, 48, 23, 20, "#FBE9E2", ORANGE, z=1.5); lever(a, 117, 62.2); lever(a, 117, 53.8)
    row(18, "Route B: plug cord and the loose rocker.  Two joints and two open blades to cover and hold.", RED)
    wire(a, [(24, 20.5), (145, 20.5)], LIVE, 4); wire(a, [(24, 15.5), (145, 15.5)], NEUT, 4)
    box(a, 78, 23, 14, 9, "#3a3a3a"); a.add_patch(Rectangle((80, 16.5), 2, 7, fc="#D9B65C", ec=RED, lw=2, zorder=8)); a.add_patch(Rectangle((88, 16.5), 2, 7, fc="#D9B65C", ec=RED, lw=2, zorder=8))
    a.add_patch(Rectangle((82, 19), 6, 3, fc="white", zorder=7)); t(a, 85, 7, "bare blades, live:\nneed a closed box and strain relief", 12, RED)
    box(a, 112, 8, 23, 20, "white", RED, z=1.5); lever(a, 117, 22.2); lever(a, 117, 13.8)
    for y in (58, 18):
        a.add_patch(Circle((151, y), 7, fc="#FFF3C4", ec=INK, lw=2, zorder=5)); t(a, 151, y, "LED", 13)
    save("routes")


def strip():
    a = fig(150, 62)
    wire(a, [(6, 44), (52, 44)], LIVE, 12); a.plot([52, 70], [44, 44], color="#C77B3B", lw=8, zorder=3)
    a.annotate("", (52, 35), (70, 35), arrowprops=dict(arrowstyle="<->", color=BLUE, lw=2.5)); t(a, 61, 30, "11 mm", 22, BLUE); t(a, 34, 54, "strip, no nicks", 20)
    box(a, 96, 34, 40, 18, "#E3EEF2"); wire(a, [(76, 43), (98, 43)], LIVE, 12); a.plot([98, 116], [43, 43], color="#C77B3B", lw=8, zorder=4)
    box(a, 100, 47, 32, 5, ORANGE, r=1); t(a, 116, 58, "lever down: held", 20, ORANGE); t(a, 116, 28, "no copper outside", 20)
    t(a, 75, 12, "One wire per hole. Wire to the stop,\nlever down, then pull.\nNo tape, no twisted joints.", 21); save("strip")


def meter_check():
    a = fig(150, 56)
    meter(a, 18, 16, "O L", INK, "apart: open line"); probe(a, [(42, 24), (50, 20), (55, 32)], RED); probe(a, [(42, 20), (56, 14), (64, 30)], INK)
    meter(a, 88, 16, "0.3", GREEN, "together: beep"); probe(a, [(112, 24), (122, 20), (128, 32)], RED); probe(a, [(112, 20), (126, 12), (130, 32)], INK)
    t(a, 75, 52, "Dial on continuity. 0.3 is only an example.", 18); save("t-meter")


def cord_panel(a, x, y, on, ends, text, c, title):
    """ends: which two of n(arrow blade) w(ide blade) l(ive end) z(neutral end) the probes touch"""
    plug(a, x + 9, y, 9, 18); wire(a, [(x + 18, y + 5.5), (x + 74, y + 5.5)], LIVE, 4); wire(a, [(x + 18, y - 5.3), (x + 74, y - 5.3)], NEUT, 4)
    switch(a, x + 34, y + 5.5, on, 16); t(a, x + 42, y + 17, "ON" if on else "OFF", 13, ORANGE)
    for yy in (5.5, -5.3):
        a.plot([x + 74, x + 79], [y + yy] * 2, color="#C77B3B", lw=4, zorder=3)
    P = {"n": (x + 1, y + 5.5), "w": (x + 1, y - 5.3), "l": (x + 78, y + 5.5), "z": (x + 78, y - 5.3)}
    side = {"n": x - 2.6, "w": x - 1.2, "l": x + 85.4, "z": x + 85.4}  # leads run outside, over no other contact
    for e, col, d in zip(ends, (RED, BLUE), (0, 3)):
        px, py = P[e]; sx = side[e]
        probe(a, [(x + 42 + (-5 if px < x + 40 else 5), y - 17), (sx, y - 15 - d), (sx, py), (px, py)], col)
    box(a, x + 29, y - 22, 26, 9, "#DDE6D5", r=1, z=8); t(a, x + 42, y - 17.5, text, 14, c, z=9); t(a, x + 42, y + 24, title, 13)


def t_cord():
    a = fig(180, 156)
    cord_panel(a, 4, 122, True, "nl", "beep", GREEN, "1  narrow blade to live end, ON"); cord_panel(a, 94, 122, False, "nl", "O L, silent", INK, "2  the same, switch OFF")
    cord_panel(a, 4, 70, True, "wz", "beep", GREEN, "3  wide blade to neutral end, ON"); cord_panel(a, 94, 70, False, "wz", "still beeps", GREEN, "4  the same, OFF: still beeps")
    cord_panel(a, 49, 20.5 + 4, True, "nw", "O L, silent", INK, "5  blade to blade, ON: silent"); save("t-cord")


def lamp_panel(a, x, y, on, ends, text, c, title):
    cord_panel(a, x, y, on, ends, text, c, title)
    box(a, x + 60, y - 10, 11, 20, "#FBE9E2", ORANGE, z=5); box(a, x + 75, y - 10, 9, 20, "#F3F1EC", z=2.5)
    for yy in (5.5, -5.3):
        a.add_patch(Circle((x + 79.5, y + yy), 2.4, fc="#444", ec=INK, zorder=4))


def t_lamp():
    a = fig(180, 104)
    lamp_panel(a, 3, 72, True, "nw", "O L, silent", INK, "1  blade to blade, ON and OFF: silent"); lamp_panel(a, 93, 72, True, "nl", "beep", GREEN, "2  narrow blade to one contact, ON")
    lamp_panel(a, 3, 24, False, "nl", "O L, silent", INK, "3  the same contact, OFF: silent"); lamp_panel(a, 93, 24, False, "wz", "beep", GREEN, "4  wide blade to the other: always beeps"); save("t-lamp")


def first_power():
    a = fig(180, 74)
    box(a, 4, 24, 15, 28, PALE); t(a, 11.5, 60, "GFCI outlet,\nif any", 18); a.add_patch(Rectangle((9, 34), 1.6, 8, fc=INK)); a.add_patch(Rectangle((13, 35), 1.6, 6, fc=INK))
    a.plot([19, 34], [38, 38], color=INK, lw=5); box(a, 34, 31, 44, 14, "#EDEDED"); box(a, 37, 34, 8, 8, RED, r=.8, z=4); t(a, 60, 51, "power strip with a switch", 20, RED)
    for x in (52, 60, 68):
        a.add_patch(Rectangle((x, 35), 1.4, 6, fc=INK, zorder=4)); a.add_patch(Rectangle((x + 3, 35.6), 1.4, 4.8, fc=INK, zorder=4))
    a.plot([78, 100, 118], [38, 30, 26], color=INK, lw=4); box(a, 100, 26, 10, 7, "#3a3a3a", r=1); a.plot([128, 122, 118], [26, 24, 26], color=INK, lw=4)
    box(a, 122, 20, 48, 4, "#D8D4CC", r=.8); t(a, 146, 14, "bare, hard table", 18)
    a.add_patch(Circle((146, 52), 7, fc=RED, ec=INK, lw=2)); a.add_patch(Rectangle((142, 30), 8, 15, fc=RED, ec=INK, lw=2)); a.plot([143, 140], [30, 24], color=INK, lw=5); a.plot([149, 152], [30, 24], color=INK, lw=5)
    a.add_patch(FancyArrowPatch((26, 12), (40, 32), arrowstyle="-|>", mutation_scale=22, color=BLUE, lw=4, zorder=8)); t(a, 24, 8, "your hand goes here, and nowhere else", 20, BLUE, ha="left"); save("t-power")


for f in (circuit, plug_ends, routes, strip, meter_check, t_cord, t_lamp, first_power):
    f()
