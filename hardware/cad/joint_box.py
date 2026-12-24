"""The joint box: a closed box on the figure's back for the two mains joints. Original design.

It replaces the stock lamp backpack, which has an open switch hole, a push-on cover, no cord anchor
and a 13 x 14 x 44 mm cavity. It plugs into the same square hole in the chest armour, so the peg's
outside size (7.3 mm, 25 mm long, low on the box) follows that hole.
There is no metal in it: cable ties hold the cord, the sleeve and the lid.

The joints are soldered and shrunk before the box is near them, so both wire holes are slots, open
to the lid side: the finished wiring is laid in, and tongues on the lid close the slots. Two ribs
make a channel on each side, one joint in each, so the joints can never touch. A 2-way lever
connector (about 13 x 8.3 x 18.6 mm, [measure]) fits the same channels.

Axes: +x to the figure's front (the peg), z up, y sideways. mm.
Run: uv run --python 3.12 --with cadquery python joint_box.py
"""
import os

import cadquery as cq

W, D, H = 42.0, 25.0, 76.0            # outside: width y, depth x (without lid), height z
Z0 = -36.0                            # bottom, heights are measured from the middle of the inner space
WALL = 3.0
PEG, PEG_L, PEG_Z = 7.3, 25.0, -21.4  # low on the box: it sits 10 mm higher than the stock backpack, so the leads reach
RIB_Y, RIB_T, RIB_X, RIB_Z = 8.6, 1.6, 16.0, (-12.0, 25.0)   # ribs: middle, thickness, depth, from and to
HOLE_CORD = (9.0, 5.0)                # flat three-wire cord, listed 8 x 3 mm: y, x
HOLE_ROUND = (9.0, 8.2)               # the same slot for a round cord up to 8 mm
HOLE_SLEEVE = 7.5                     # one sleeve with both socket leads, top
TIE = (4.2, 1.5)                      # groove for the cable ties that hold the lid: width, depth
LID, LIP, GAP = 3.0, 3.0, 0.3
TIES_Z = (-30.0, 30.0)
BAR_Z = (-25.5, 32.0)
XC = -13.5                            # both wire slots, from the front face


def box(x, y, z, at):
    return cq.Workplane("XY").box(x, y, z).translate(at)


def bridge(z, w=7.0):
    """A saddle under the cord. Its tunnel runs ACROSS the cord, so a tie goes round cord and bar."""
    x0 = -WALL
    b = box(6.5, w, 9.0, (x0 - 2.75, 0, z)).cut(box(3.2, w + 2, 4.4, (x0 - 1.6, 0, z)))
    foot = cq.Workplane("XZ").polyline([(x0 + 0.5, z - 4.5), (x0 - 6.0, z - 4.5), (x0 + 0.5, z - 8.0)]).close().extrude(w / 2, both=True)
    return b.union(foot)                                      # the slope under it prints without support


def slot(size, z):
    """A rounded hole through the wall at height z, open to the lid side."""
    y, x = size
    hole = cq.Workplane("XY").circle(y / 2) if y == x else cq.Workplane("XY").slot2D(y, x, 90)
    return hole.extrude(12).translate((XC, 0, z - 6)).union(box(20, y, 12, (XC - 10, 0, z)))


def body(cord=HOLE_CORD):
    zc = Z0 + H / 2
    b = box(D, W, H, (-D / 2, 0, zc)).edges("|Z").chamfer(2.5).edges(">X or >Z").chamfer(1.0)
    b = b.cut(box(D, W - 2 * WALL, H - 2 * WALL, (-D / 2 - WALL, 0, zc)))
    peg = box(PEG_L + 1, PEG, PEG, (PEG_L / 2 - 0.5, 0, PEG_Z)).edges("|X").chamfer(1.2).faces(">X").chamfer(1.4)
    b = b.union(peg)
    for y in (-RIB_Y, RIB_Y):
        z0, z1 = RIB_Z
        rib = box(RIB_X + 1, RIB_T, z1 - z0, (-WALL + 1 - (RIB_X + 1) / 2, y, (z0 + z1) / 2))
        b = b.union(rib.edges("<X").fillet(0.7))              # wires cross these edges: no sharp corner
    for z in BAR_Z:
        b = b.union(bridge(z))
    b = b.cut(slot(cord, Z0)).cut(slot((HOLE_SLEEVE, HOLE_SLEEVE), Z0 + H))
    return grooves(b)


def grooves(b):
    for z in TIES_Z:
        ring = box(80, 80, TIE[0], (-D / 2, 0, z)).cut(box(D + LID - 2 * TIE[1], W - 2 * TIE[1], 10, ((-D - LID) / 2, 0, z)))
        b = b.cut(ring.cut(box(60, PEG + 1, PEG + 2, (30, 0, PEG_Z))))
    return b


def lid(cord=HOLE_CORD):
    zc = Z0 + H / 2
    p = box(LID, W, H, (-D - LID / 2, 0, zc)).edges("|Z and <X").chamfer(1.2)
    iw, ih = W - 2 * WALL - 2 * GAP, H - 2 * WALL - 2 * GAP
    lip = box(LIP, iw, ih, (-D + LIP / 2, 0, zc)).cut(box(LIP + 2, iw - 3.2, ih - 3.2, (-D + LIP / 2, 0, zc)))
    p = p.union(lip)
    t = WALL - 0.4
    for (y, x), z in ((cord, Z0 + WALL / 2), ((HOLE_SLEEVE, HOLE_SLEEVE), Z0 + H - WALL / 2)):
        length = D + XC - x / 2 + 0.4                         # stops just short of the wire
        p = p.union(box(length + 1, y - 0.6, t, (-D - 1 + (length + 1) / 2, 0, z)).edges(">X").chamfer(0.6))
    return grooves(p)


def peg_test():
    """Print this first: the peg on a small plate, to try in the hole of the chest."""
    p = box(3, 20, 20, (-1.5, 0, 0))
    return p.union(box(PEG_L + 1, PEG, PEG, (PEG_L / 2 - 0.5, 0, 0)).edges("|X").chamfer(1.2).faces(">X").chamfer(1.4))


if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    asm = cq.Assembly(name="joint-box")
    for name, part in (("body", body()), ("lid", lid()), ("peg-test", peg_test()),
                       ("body-round-cord", body(HOLE_ROUND)), ("lid-round-cord", lid(HOLE_ROUND))):
        s = part.val()
        assert part.solids().size() == 1 and s.isValid(), name
        cq.exporters.export(part, os.path.join(here, "joint-box-%s.stl" % name), tolerance=0.05, angularTolerance=0.2)
        bb = s.BoundingBox()
        print("%-15s %.1f x %.1f x %.1f mm, %.1f cm3" % (name, bb.xlen, bb.ylen, bb.zlen, s.Volume() / 1000))
        if name in ("body", "lid"):
            asm.add(part, name=name)
    for cord in (HOLE_CORD, HOLE_ROUND):
        both = body(cord).intersect(lid(cord))
        print("body and lid overlap: %.3f mm3" % (sum(s.Volume() for s in both.solids().vals()) if both.solids().size() else 0))
    asm.save(os.path.join(here, "joint-box.step"))
