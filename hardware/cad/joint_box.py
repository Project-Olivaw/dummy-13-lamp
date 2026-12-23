"""The joint box: a closed box on the figure's back for the two mains joints. Original design.

It replaces the stock lamp backpack, which has an open switch hole, a push-on cover, no cord anchor
and a 13 x 14 x 44 mm cavity. It plugs into the same square hole in the chest armour, so the peg's
outside size (7.3 mm, 25 mm long, 11.4 mm below the box's middle) follows that hole.
There is no metal in it: cable ties hold the cord, the sleeve and the lid.

Axes: +x to the figure's front (the peg), z up, y sideways. mm.
Run: uv run --python 3.12 --with cadquery python joint_box.py
"""
import os

import cadquery as cq

W, D, H = 42.0, 25.0, 64.0            # outside: width y, depth x (without lid), height z
Z0 = -36.0                            # bottom, on the stock backpack's height axis (its peg is at z = -11.4)
WALL = 3.0
PEG, PEG_L, PEG_Z = 7.3, 25.0, -11.4
CONN = (13.6, 9.0, 19.5)              # pocket for one 2-way lever connector: y, x, z. [measure] the real ones
HOLE_CORD = (9.0, 5.0)                # flat two-core cord, bottom
HOLE_SLEEVE = 7.5                     # one sleeve with both socket leads, top
TIE = (4.2, 1.5)                      # groove for the cable ties that hold the lid: width, depth
LID, LIP, GAP = 3.0, 3.0, 0.3
TIES_Z = (-24.0, 18.0)
XC = -13.5                            # both wire holes, from the front face


def box(x, y, z, at):
    return cq.Workplane("XY").box(x, y, z).translate(at)


def bridge(z, w=9.0):
    """A bar standing off the front wall: a cable tie goes round it and round the cord."""
    x0 = -WALL
    b = box(6.0, w + 6, 5.0, (x0 - 3.0, 0, z))
    return b.cut(box(3.2, w, 6.0, (x0 - 1.6, 0, z)))


def body():
    zc = Z0 + H / 2
    b = box(D, W, H, (-D / 2, 0, zc)).edges("|Z").chamfer(2.5).edges(">X or >Z").chamfer(1.0)
    b = b.cut(box(D, W - 2 * WALL, H - 2 * WALL, (-D / 2 - WALL, 0, zc)))
    peg = box(PEG_L + 1, PEG, PEG, (PEG_L / 2 - 0.5, 0, PEG_Z)).edges("|X").chamfer(1.2).faces(">X").chamfer(1.4)
    b = b.union(peg)
    # two pockets, wire entries facing down
    pz = 0.0
    for y in (-CONN[0] - 1.6, 0.0, CONN[0] + 1.6):
        b = b.union(box(7.0, 1.6, 15.0, (-WALL - 3.5, y, pz + 8.0)))
    b = b.union(box(7.0, 2 * CONN[0] + 4.8, 1.6, (-WALL - 3.5, 0, pz + CONN[2] + 0.8)).cut(box(20, 7.0, 4, (-WALL, 0, pz + CONN[2] + 1.0))))
    b = b.union(bridge(-26.0)).union(bridge(22.0 - 0.5))
    b = b.cut(cq.Workplane("XY").slot2D(HOLE_CORD[0], HOLE_CORD[1], 90).extrude(12).translate((XC, 0, Z0 - 4)))
    b = b.cut(cq.Workplane("XY").circle(HOLE_SLEEVE / 2).extrude(12).translate((XC, 0, Z0 + H - 8)))
    return grooves(b)


def grooves(b):
    for z in TIES_Z:
        ring = box(80, 80, TIE[0], (-D / 2, 0, z)).cut(box(D + LID - 2 * TIE[1], W - 2 * TIE[1], 10, ((-D - LID) / 2, 0, z)))
        b = b.cut(ring.cut(box(60, PEG + 1, PEG + 2, (30, 0, PEG_Z))))
    return b


def lid():
    zc = Z0 + H / 2
    p = box(LID, W, H, (-D - LID / 2, 0, zc)).edges("|Z and <X").chamfer(1.2)
    iw, ih = W - 2 * WALL - 2 * GAP, H - 2 * WALL - 2 * GAP
    lip = box(LIP, iw, ih, (-D + LIP / 2, 0, zc)).cut(box(LIP + 2, iw - 3.2, ih - 3.2, (-D + LIP / 2, 0, zc)))
    return grooves(p.union(lip))


def peg_test():
    """Print this first: the peg on a small plate, to try in the hole of the chest."""
    p = box(3, 20, 20, (-1.5, 0, 0))
    return p.union(box(PEG_L + 1, PEG, PEG, (PEG_L / 2 - 0.5, 0, 0)).edges("|X").chamfer(1.2).faces(">X").chamfer(1.4))


if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    asm = cq.Assembly(name="joint-box")
    for name, part in (("body", body()), ("lid", lid()), ("peg-test", peg_test())):
        s = part.val()
        assert part.solids().size() == 1 and s.isValid(), name
        cq.exporters.export(part, os.path.join(here, "joint-box-%s.stl" % name), tolerance=0.05, angularTolerance=0.2)
        bb = s.BoundingBox()
        print("%-9s %.1f x %.1f x %.1f mm, %.1f cm3" % (name, bb.xlen, bb.ylen, bb.zlen, s.Volume() / 1000))
        if name != "peg-test":
            asm.add(part, name=name)
    both = body().intersect(lid())
    print("body and lid overlap: %.3f mm3" % (sum(s.Volume() for s in both.solids().vals()) if both.solids().size() else 0))
    asm.save(os.path.join(here, "joint-box.step"))
