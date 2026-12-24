"""Pictures of the switch box and its rocker. Run through ../pictures.sh."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from lamp_scene import CORD, LIVE, Shot, only
from lamp_switch import C, SHRINK, SOLDER, XT, Y_BODY, Y_TIP, box_ties, rocker, tabs_done, wiring

MID = (0, -30, 9)
FRONT = (.55, 1.25, 1.0)                     # the rocker's side
STEP = 24.0


def gauge():
    s = Shot("s1", (.5, 1.2, .9), (STEP, -12, 14), 118, (1500, 1100)); s.part("SG")
    rocker(s, lift=(STEP, 0, 30)); s.arrow((STEP + 11, -6, 40), (STEP + 11, -6, 22))
    s.label("three sizes: 1, 2 or 3 dots", (2 * STEP, 0, 4), 60, 230)
    s.label("the rib that will stand between the tabs", (2 * STEP, -28, 14), 60, -230); s.save()


def exploded():
    s = Shot("s2", FRONT, (0, -30, 26), 142, (1500, 1500)); s.part("SB", pale=True); s.part("SL", lift=(0, 0, 46))
    rocker(s, lift=(0, 0, 24)); s.arrow((12, -4, 34), (12, -4, 20)); s.arrow((-26, -4, 58), (-26, -4, 26))
    s.label("tongue: locks the rim from above", (5, -.5, 61), 330, 130); s.label("slot for the rocker", (6, -1, 10), 330, 240); s.label("slot for the cord", (31, C["YC"], 14), -260, 150)
    s.label("chamber: neutral and earth", (12, -52, 12), -330, -160); s.save()


def laid():
    s = Shot("s3", (0, .32, 1), (0, -30, 9), 118, (1600, 1200)); s.part("SB", pale=True); rocker(s); wiring(s, out=14); tabs_done(s)
    s.label("rocker", (0, 2, 9), 300, 60); s.label("LIVE, cut: one end to each tab", (-10.5, C["YC"] + 9, 11), 480, -160); s.label("rib between the tabs", (0, -30, 15), -470, -170)
    s.label("neutral and earth: whole, behind the rib", (10, -51, 11), -120, -190); s.label("tie round jacket and bar", (C["BAR_X"], C["YC"] + 5, 13), -190, 260); s.save()


def close():
    s = Shot("s4", FRONT, (0, -30, 20), 142, (1500, 1200)); s.part("SB", pale=True); s.part("SL", lift=(0, 0, 32)); rocker(s); wiring(s, out=12); tabs_done(s)
    s.arrow((0, 2, 42), (0, 2, 23)); s.save()


def bench():
    """Rocker and wires on the bench: one tab soldered and bare, the other under its tubes."""
    s = Shot("s5", (.5, -.75, 1.1), (0, -26, 9), 74, (1500, 1050)); rocker(s); z = C["ZC"]
    s.box((5.2, 21.5, 8.2), (XT, Y_BODY - 10.8, z), SHRINK, name="tabtube", bevel=1.8); s.tube([(XT, Y_BODY - 20, z), (XT, Y_BODY - 30, z), (XT + 8, Y_BODY - 40, z)], 1.4, LIVE, "w")
    s.tube([(-XT, Y_TIP - 3.5, z), (-XT, Y_TIP - 14, z), (-XT - 8, Y_TIP - 26, z)], 1.4, LIVE, "w")
    s.tube([(-XT, Y_TIP - 3.5, z), (-XT - .6, Y_TIP + .5, z), (-XT - .9, Y_TIP + 2.3, z), (-XT + 1.1, Y_TIP + 2.3, z), (-XT + 1.1, Y_TIP - .8, z)], .8, SOLDER, "hook")
    s.label("hooked through the hole, soldered", (-XT, Y_TIP + 1, z + 1), -300, -190); s.label("two tubes, down to the body", (XT + 1, Y_BODY - 11, z + 4), 330, -120); s.save()


def finished():
    s = Shot("s6", FRONT, (0, -30, 10), 118, (1500, 1000)); s.part("SB"); s.part("SL"); rocker(s); box_ties(s); z = C["Z_CORD"] + 1.5
    for q in (-1, 1):
        for k in (-1, 0, 1):
            s.tube([(q * 29, C["YC"] + 2.6 * k, z), (q * 46, C["YC"] + 2.6 * k, z)], 1.45, CORD, "cord", smooth=False)
    s.save()


def thumb(name, scale, view, draw, center=(0, 0, 0)):
    s = Shot(name, view, center, scale, (700, 600)); draw(s); s.save()


SHOTS = {
    "s1": gauge, "s2": exploded, "s3": laid, "s4": close, "s5": bench, "s6": finished,
    "part-rocker": lambda: thumb("part-rocker", 38, (.8, 1, .7), rocker, (0, -8, 8)),
    "part-sbox": lambda: thumb("part-sbox", 96, FRONT, lambda s: s.part("SB"), MID),
    "part-slid": lambda: thumb("part-slid", 96, (.55, 1.25, -1.0), lambda s: s.part("SL"), (0, -30, 18)),
    "part-gauge": lambda: thumb("part-gauge", 96, (.5, 1.2, .9), lambda s: s.part("SG"), (STEP, -12, 8)),
}

if __name__ == "__main__":
    want = only()
    for n, f in SHOTS.items():
        if not want or n in want:
            f()
