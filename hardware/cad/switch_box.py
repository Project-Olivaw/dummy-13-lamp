"""The switch box: a closed box in the cord for one KCD11-101 rocker. Original design. Not certified.

Only the LIVE wire is cut. Neutral and earth pass through whole, in their own chamber. The wiring is
soldered, shrunk and tested in open air and then laid in, so every opening is a slot open to the lid
side: one for the cord at each end, one for the rocker in the front. The rocker's rim drops into a
groove, and the lid's tongue closes the same groove from above: it can move neither in nor out, also
if its own snap wings do not hold. There is no metal: cable ties hold the jacket and the lid.

Axes: x along the cord, y = 0 at the front face (the rocker looks to +y), z up to the lid. mm.
Run: uv run --python 3.12 --with cadquery python switch_box.py
"""
import os

import cadquery as cq

# The rocker. The listing gives only the front and the depth; all others are to be read off the real one.
RIM = (15.0, 10.5)                    # front rim, x and z (listing picture) [measure]
RIM_T = 2.0                           # thickness of the rim, front to back [measure]
GAUGE = ((13.3, 8.3), (13.7, 8.7), (14.2, 9.0))   # cut-outs on the gauge, x and z, marked with 1, 2, 3 dots
SIZE = 2                              # the number of dots at the gauge slot that fits the rocker best
CUT = GAUGE[SIZE - 1]
BODY_D = 10.0                         # from the back of the rim to the back of the body (listing) [measure]
TAB_L, TAB_PITCH = 7.0, 7.6           # tab length, and distance between the middles of the two tabs [measure]

# The cord
CORD = (8.0, 3.0)                     # flat three-wire cord as listed [measure]
CORD_ROUND = 8.0                      # the thickest round cord the other lid takes

# The box
L, H = 63.0, 19.0                     # outside, without the lid; the depth D follows from the rocker
WALL, FLOOR, LID = 3.0, 3.0, 3.0
LIP_T, LIP_OVER, PANEL = 1.2, 0.7, 1.5    # in front of the rim, how far it covers the rim, wall behind the rim
GROOVE = RIM_T + 0.3
FRONT = LIP_T + GROOVE + PANEL        # thickness of the front wall
ZC = FLOOR + RIM[1] / 2 + 0.2         # middle of the rocker
YC = -(LIP_T + GROOVE + BODY_D + TAB_L + 17.5)   # middle of the cord: room for the tubes and one bend
D = 23.0 - YC
BAR_X, BAR_L, BAR_W, BAR_T, TUNNEL = 22.8, 9.0, 7.0, 2.4, 3.2
Z_CORD = FLOOR + TUNNEL + BAR_T       # the cord lies on the bars
SLOT_W = CORD[0] + 0.7
RIB_T, RIB_Z = 1.2, 15.0
RIB_Y = (-LIP_T - GROOVE - BODY_D - 0.6, YC - 4.0)   # between the tabs, from just behind the body to the cross rib
CROSS = (24.0, 1.6)                   # cross rib: length x, thickness y; behind it neutral and earth
TIE, TIES_X = (4.2, 1.5), (-13.0, 13.0)
GAP = 0.3


def box(x0, x1, y0, y1, z0, z1):
    return cq.Workplane("XY").box(x1 - x0, y1 - y0, z1 - z0, centered=False).translate((x0, y0, z0))


def rocker_slot(cut, x=0.0, top=H):
    """The U-shaped opening: front window, groove for the rim, cut-out in the panel. Open at the top."""
    w, z0 = RIM[0] / 2 + 0.2, ZC - RIM[1] / 2 - 0.15
    y1, y2 = -LIP_T, -LIP_T - GROOVE
    s = box(x - w, x + w, y1, 1, z0 + LIP_OVER + 0.15, top + 1).union(box(x - w, x + w, y2, y1, z0, top + 1))
    return s.union(box(x - cut[0] / 2, x + cut[0] / 2, -FRONT - 1, y2, ZC - cut[1] / 2, top + 1))


def bar(x):
    """A saddle under the cord. The tunnel runs ACROSS the cord, so a tie goes round cord and bar."""
    b = box(x - BAR_L / 2, x + BAR_L / 2, YC - BAR_W / 2, YC + BAR_W / 2, FLOOR - 0.5, Z_CORD)
    return b.cut(box(x - 2.2, x + 2.2, YC - 9, YC + 9, FLOOR, FLOOR + TUNNEL))


def tie_grooves(p):
    for x in TIES_X:
        ring = box(x - TIE[0] / 2, x + TIE[0] / 2, -D - 9, 9, -9, H + LID + 9)
        p = p.cut(ring.cut(box(x - 9, x + 9, -D + TIE[1], -TIE[1], TIE[1], H + LID - TIE[1])))
    return p


def shell(z0, z1):
    b = box(-L / 2, L / 2, -D, 0, z0, z1)
    return b.edges("|Z and <Y").chamfer(12.0).edges("|Z and >Y").chamfer(4.0)


def body(cut=CUT):
    b = shell(0, H).faces("<Z").edges().chamfer(1.0)
    b = b.cut(box(-L / 2 + WALL, L / 2 - WALL, -D + WALL, -FRONT, FLOOR, H + 1).edges("|Z and <Y").chamfer(11.0))
    for x in (-BAR_X, BAR_X):
        b = b.union(bar(x))
    b = b.union(box(-RIB_T / 2, RIB_T / 2, RIB_Y[1], RIB_Y[0], FLOOR - 0.5, RIB_Z))
    b = b.union(box(-CROSS[0] / 2, CROSS[0] / 2, RIB_Y[1] - CROSS[1], RIB_Y[1], FLOOR - 0.5, RIB_Z).edges("|Z").fillet(0.7))
    b = b.cut(rocker_slot(cut))
    for x in (-L / 2 - 1, L / 2 - WALL - 1):
        b = b.cut(box(x, x + WALL + 2, YC - SLOT_W / 2, YC + SLOT_W / 2, Z_CORD - 0.2, H + 1).edges("|X and <Z").fillet(1.3))
    return tie_grooves(b)


def rocker_tongue(cut, x=0.0, top=H):
    """Hangs from the lid into the U-shaped opening and stops just above rim and body."""
    w, y1, y2, rim_top = RIM[0] / 2 - 0.05, -LIP_T, -LIP_T - GROOVE, ZC + RIM[1] / 2
    p = box(x - w, x + w, y1, 0, rim_top - LIP_OVER, top + 0.5).union(box(x - w, x + w, y2 + 0.1, y1, rim_top + 0.2, top + 0.5))
    return p.union(box(x - cut[0] / 2 + 0.15, x + cut[0] / 2 - 0.15, -FRONT, y2 + 0.1, ZC + cut[1] / 2 + 0.05, top + 0.5))


def lid(cut=CUT, cord_top=Z_CORD + CORD[1]):
    p = shell(H, H + LID).faces(">Z").edges().chamfer(1.0)
    outer = box(-L / 2 + WALL + GAP, L / 2 - WALL - GAP, -D + WALL + GAP, -FRONT - GAP, H - 3, H + 0.5).edges("|Z and <Y").chamfer(11.0)
    inner = box(-L / 2 + WALL + 2, L / 2 - WALL - 2, -D + WALL + 2, -FRONT - 2, H - 4, H).edges("|Z and <Y").chamfer(10.2)
    lip = outer.cut(inner).cut(box(-L, L, YC - SLOT_W / 2 - 0.3, YC + SLOT_W / 2 + 0.3, H - 4, H))
    p = p.union(lip).union(rocker_tongue(cut))
    for x in (-L / 2, L / 2 - WALL):
        p = p.union(box(x + 0.2, x + WALL - 0.2, YC - SLOT_W / 2 + 0.15, YC + SLOT_W / 2 - 0.15, cord_top + 0.3, H + 0.5))
    return tie_grooves(p)


def gauge():
    """Print this first: three cut-outs with the real groove and the real rib behind them."""
    step, n = 24.0, len(GAUGE)
    y0 = RIB_Y[0] - 16
    p = box(-step / 2, step * (n - 0.5), y0, 0, 0, FLOOR).union(box(-step / 2, step * (n - 0.5), -FRONT, 0, 0, H))
    for i, cut in enumerate(GAUGE):
        x = i * step
        p = p.cut(rocker_slot(cut, x)).union(box(x - RIB_T / 2, x + RIB_T / 2, y0, RIB_Y[0], FLOOR - 0.5, RIB_Z))
        for k in range(i + 1):
            p = p.cut(cq.Workplane("XY").circle(0.9).extrude(1.0).translate((x + 7 + (k - 1) * 2.6, y0 + 4, FLOOR - 0.8)))
    return p


if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    asm = cq.Assembly(name="switch-box")
    room = TAB_PITCH - RIB_T
    print("room for the tubes on one tab, between rib and wall side: %.1f mm" % room)
    assert room > 5.0, "the tabs are too close together for this rib and two tubes"
    parts = {"body": body(), "lid": lid(), "lid-round-cord": lid(cord_top=Z_CORD + CORD_ROUND), "fit-gauge": gauge()}
    for name, part in parts.items():
        s = part.val()
        assert part.solids().size() == 1 and s.isValid(), (name, part.solids().size())
        cq.exporters.export(part, os.path.join(here, "switch-box-%s.stl" % name), tolerance=0.05, angularTolerance=0.2)
        bb = s.BoundingBox()
        print("%-15s %.1f x %.1f x %.1f mm, %.1f cm3" % (name, bb.xlen, bb.ylen, bb.zlen, s.Volume() / 1000))
        if name in ("body", "lid"):
            asm.add(part, name=name)
    for name in ("lid", "lid-round-cord"):
        both = parts["body"].intersect(parts[name])
        print("body and %s overlap: %.3f mm3" % (name, sum(s.Volume() for s in both.solids().vals()) if both.solids().size() else 0))
    asm.save(os.path.join(here, "switch-box.step"))
