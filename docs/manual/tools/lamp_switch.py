"""The rocker, and the switch box's wiring, drawn plainly. Sizes are read from hardware/cad/switch_box.py."""
import os
import re

import numpy as np
from lamp_scene import CAD, CORD, LIVE, METAL, NEUTRAL, TIE

SRC = open(os.path.join(CAD, "switch_box.py")).read()       # read, not imported: Blender has no cadquery
C = {}
for name in ("GAUGE", "SIZE", "RIM", "RIM_T", "CUT", "BODY_D", "TAB_L", "TAB_PITCH", "CORD", "FLOOR", "LIP_T", "GROOVE", "ZC", "YC", "BAR_X", "BAR_T", "TUNNEL", "Z_CORD", "D", "H", "LID"):
    m = re.search(r"^(?:[A-Z_]+, )*%s(?:, [A-Z_]+)* = (.*?)(?:  +#.*)?$" % name, SRC, re.M)
    names = m.group(0).split(" = ")[0].split(", "); v = eval(m.group(1), dict(C))
    C.update(zip(names, v) if len(names) > 1 else {name: v})
E4, REDS, BLK = np.eye(4), (.8, .04, .03), (.05, .05, .055)
EARTH, SHRINK, SOLDER, CU = (.12, .42, .16), (.045, .045, .05), (.75, .77, .8), (.8, .4, .2)
Y_RIM = -C["LIP_T"] - C["GROOVE"] + .15                      # back of the rim
Y_BODY = Y_RIM - C["BODY_D"]                                 # back of the body
Y_TIP = Y_BODY - C["TAB_L"]
XT = C["TAB_PITCH"] / 2


def rocker(s, M=E4, lift=(0, 0, 0)):
    d, z = np.asarray(lift, float), C["ZC"]
    (rx, rz), (cx, cz), t = C["RIM"], C["CUT"], C["RIM_T"]
    b = lambda size, at, col, n, bev=0: s.box(size, np.array(at, float) + d, col, M, n, bev)
    b((rx, t, rz), (0, Y_RIM + t / 2, z), BLK, "rim", .4); b((cx - .4, C["BODY_D"], cz - .4), (0, Y_RIM - C["BODY_D"] / 2, z), BLK, "rbody")
    b((rx - 2.4, 3.4, rz - 2.6), (0, Y_RIM + t + .7, z), REDS, "paddle", .9); b((.8, .3, 3.6), (-3.2, Y_RIM + t + 2.45, z), (.95, .95, .95), "mark")
    for k in (-1, 1):
        for zz in (-1.7, 1.7):                               # a tab with its hole, as four strips
            b((.8, C["TAB_L"], 1.2), (k * XT, Y_BODY - C["TAB_L"] / 2, z + zz), METAL, "tab")
        for y, w in ((Y_BODY - 1.9, 3.8), (Y_TIP + .7, 1.4)):
            b((.8, w, 4.6), (k * XT, y, z), METAL, "tab")


def tabs_done(s, M=E4, lift=(0, 0, 0)):
    """The two tubes on each tab, from the body to 10 mm past the metal."""
    d, z = np.asarray(lift, float), C["ZC"]
    for k in (-1, 1):
        s.box((5.2, 21.5, 8.2), np.array([k * XT, Y_BODY - 10.8, z]) + d, SHRINK, M, "tabtube", 1.8)


def box_ties(s, M=E4):
    top = C["H"] + C["LID"]
    for x in (-13, 13):
        s.tube([(x, .3, -.3), (x, .3, top + .3), (x, -C["D"] - .3, top + .3), (x, -C["D"] - .3, -.3), (x, .3, -.3)], 1.3, TIE, "tie", smooth=False, m=M)
        s.box((5, 4, 6), (x, -C["D"] - 2, 12), TIE, M, "tiehead", .6)


def wiring(s, M=E4, lift=(0, 0, 0), out=26, tied=True):
    """The finished wiring as it lies in the box. LIVE goes to the tabs; neutral and earth pass behind the cross rib, whole."""
    d, z, y = np.asarray(lift, float), C["Z_CORD"] + 1.5, C["YC"]
    tube = lambda pts, *a: s.tube([np.asarray(p, float) + d for p in pts], *a, m=M)
    for q in (-1, 1):
        for k in (-1, 0, 1):
            tube([(q * 16, y + 2.6 * k, z), (q * 24, y + 2.6 * k, z), (q * (34 + out), y + 2.6 * k, z)], 1.45, CORD, "cord")
        tube([(q * 16, y + 2.6, z), (q * 12, y + 5.5, z), (q * 10.5, y + 9, z), (q * 8.5, y + 7, z - .5), (q * 6.5, y + 1.5, z - .5), (q * 4.2, y - .5, z - .5), (q * XT, y + 4, C["ZC"]), (q * XT, Y_BODY - 21, C["ZC"])], 1.3, LIVE, "live")
        if tied:
            x = q * C["BAR_X"]
            s.tube([np.array(p) + d for p in [(x, y - 5.2, 4.2), (x, y + 5.2, 4.2), (x, y + 5.2, z + 2.6), (x, y - 5.2, z + 2.6), (x, y - 5.2, 4.2)]], 1.1, TIE, "innertie", smooth=False, m=M)
    for col, r, x1, zz in ((NEUTRAL, -53.8, 25.5, z), (EARTH, -48.8, 21.5, z)):
        y0 = y - 2.6 if col is NEUTRAL else y
        half = [(16, y0, zz), (15, y - 5.5 if col is EARTH else y - 6.5, zz), (x1 - 3, r + 5.4, zz), (x1 - 1, r + 2, zz), (x1 - 6, r, zz), (8, r - .4, zz)]
        tube(half + [(-a, b, c) for a, b, c in half[::-1]], 1.3, col, "whole")
