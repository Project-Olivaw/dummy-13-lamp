"""Pictures of the lamp: head, joint box, wiring, the finished lamp. Run through ../pictures.sh."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy
import numpy as np
from lamp_fig import LAMP, REST, figure
from lamp_scene import (BLACK, BULB, CERAMIC, CLEAR, CORD, LIVE, METAL, NEUTRAL, ORANGE, PALE, SLEEVE, TIE, Shot, only)

E4 = np.eye(4)
AT = lambda M, p: (M @ np.append(np.asarray(p, float), 1))[:3]
P, PT = figure(REST)
HEAD = np.eye(4); HEAD[:3, :3] = np.array([[0, 1, 0], [0, 0, 1], [1, 0, 0]], float)     # lying as on the figure: light to the front (-Y)
BACK = (1, 1.15, .6)
HOLE = (0, 10.5, 28.3)                       # the dome's wire hole, in the head's axes
RED_SW = (.8, .05, .03)
CY = 13.7                                    # middle of the joint box's side channels
EARTH, SHRINK = (.12, .42, .16), (.045, .045, .05)


def connector(s, y, M=E4, lift=(0, 0, 0)):
    """A 2-way lever connector, drawn plainly: clear housing, two orange levers. Entries face down."""
    x, d = -7.4, np.asarray(lift, float)
    s.box((8.6, 13, 18.6), np.array([x, y, 9.8]) + d, CLEAR, M, "conn", .8)
    for k in (-3.1, 3.1):
        s.box((2.2, 5.2, 13), np.array([x - 4.9, y + k, 10.5]) + d, ORANGE, M, "lever", .5)
        s.tube([np.array([x, y + k, .3]) + d, np.array([x, y + k, .7]) + d], 1.9, (.1, .1, .1), "entry", m=M)


def ties(s, M=E4, zs=(-30, 30), lift=0.0):
    for z in zs:
        x0, x1, y = -1.0, -27.2, 20.0
        s.tube([(x0, -y, z), (x0, y, z), (x1, y, z), (x1, -y, z), (x0, -y, z)], 1.5, TIE, "tie", smooth=False, m=M)
        s.box((4, 6, 5), (x1 - 1.0, 9, z), TIE, M, "tiehead", .6)


def flat(s, pts, r=1.45, side=(0, 1, 0), m=None):
    """The flat three-wire cord, 8 x 3 mm: three wires side by side in one jacket."""
    side = np.asarray(side, float)
    for k in (-1, 0, 1):
        s.tube([np.asarray(p, float) + k * 1.8 * r * side for p in pts], r, CORD, "cord", m=m)


JOINTS = {1: -2.0, -1: 10.0}                  # height of each joint's middle: live low (+y), neutral high (-y)


def wires(s, M=E4, cord_down=30, sleeve_up=30, lift=(0, 0, 0), tied=True):
    """The finished wiring as it lies in the box: cord from below, both leads in their sleeve from above."""
    d = np.asarray(lift, float)
    tube = lambda pts, *a: s.tube([np.asarray(p, float) + d for p in pts], *a, m=M)
    flat(s, [np.array(p) + d for p in [(-13.5, 0, -37 - cord_down), (-13.5, 0, -41), (-13.2, 0, -35), (-11.6, 0, -26), (-12, 0, -21)]], m=M)
    lo, hi = JOINTS[1], JOINTS[-1]
    tube([(-12, 2.6, -21.5), (-12.5, 5.5, -19), (-12, 10, -22), (-10, 13, -25.5), (-8, CY, -23), (-8, CY, lo - 14)], 1.3, LIVE, "core")
    tube([(-12, -2.6, -21.5), (-12, -6, -17.5), (-10, -11.5, -15.5), (-8, -CY, -11), (-8, -CY, hi - 14)], 1.3, NEUTRAL, "core")
    tube([(-12, 0, -21.5), (-12, 0, -12)], 1.3, EARTH, "core"); tube([(-12, 0, -13.5), (-12, 0, 2)], 2.5, SHRINK, "cap"); tube([(-12, 0, 1.5), (-12, 0, 6)], 1.5, SHRINK, "cap")
    tube([(-13.4, 1.3, 29), (-14.5, 5.5, 28.5), (-12, 11.5, 26), (-9, CY, lo + 22), (-8, CY, lo + 14)], 1.3, (.55, .56, .6), "lead")
    tube([(-13.4, -1.3, 29), (-13, -7, 29), (-10, -12.5, 29.5), (-8, -CY, hi + 18.5), (-8, -CY, hi + 14)], 1.3, (.55, .56, .6), "lead")
    for sg, z in JOINTS.items():
        tube([(-8, sg * CY, z - 17.5), (-8, sg * CY, z + 17.5)], 3.3, SHRINK, "joint")
    tube([(-13.3, 0, 28), (-11.8, 0, 33.5), (-13.3, 0, 39), (-13.5, 0, 40 + sleeve_up)], 3.0, SLEEVE, "sleeve")
    for z in (-26, 33.5) if tied else ():                                       # the two inner cable ties round their bars
        tube([(-5, 0, z - 3.4), (-15, 0, z - 3.2), (-15, 0, z + 3.2), (-5, 0, z + 3.4), (-5, 0, z - 3.4)], 1.1, TIE, "innertie")


# ---------------------------------------------------------------- the lamp in its pose
def strip(s, at):
    """A power strip with its own switch, and the lamp's plug in it. Its own cord leaves out of the picture."""
    x, y, z = at
    s.box((46, 128, 24), (x, y, z + 12), (.82, .82, .8), name="strip", bevel=5)
    s.box((20, 14, 5), (x, y - 48, z + 25), RED_SW, name="stripswitch", bevel=1.5)
    for k in (-20, 16):
        for dx, w in ((-6.3, 7.9), (6.3, 6.3)):                # facing you with the earth hole down: wide on the left
            s.box((2, w, 1), (x + dx, y + k, z + 24.1), (.05, .05, .05), name="slot")
        s.lathe([(2.4, 0), (2.4, .7)], np.array([[1, 0, 0, x], [0, 1, 0, y + k - 11], [0, 0, 1, z + 24], [0, 0, 0, 1.0]]), (.05, .05, .05), name="earthhole", n=24)
    s.box((24, 27, 20), (x, y + 42, z + 34), (.05, .05, .055), name="plug", bevel=5)


def lamp(s, lit=0.0, cord=True, pale=False, skip=()):
    Q, T = figure(LAMP)
    for n, m in Q.items():
        if n != "BP" and n not in skip:
            s.part(n, m, pale=pale)
    B, H = Q["BP"], Q["HD"]
    s.part("BOX", B); s.part("LID", B); ties(s, B)
    s.bulb(H, lit); s.socket(H)
    a, b = AT(H, (0, 6, 24)), AT(H, HOLE)
    up = AT(H, (0, 14, 36)); top = AT(B, (-13.5, 0, 36)); over = AT(B, (-14.5, 0, 50))
    s.tube([a, b, up, (up + over) / 2 + np.array([0, 3, 1]), over, top], 3.0, SLEEVE, "sleeve")
    floor = min((o.matrix_world @ v.co).z for o in s.s.objects if o.name[:3] in ("A05", "A06") for v in o.data.vertices)
    if cord:
        z = floor + 1.6
        p = [AT(B, (-13.5, 0, -30)), AT(B, (-13.5, 0, -52)), (6, 74, floor + 55), (14, 92, floor + 14), (34, 116, z), (80, 128, z), (120, 112, z + 4), (146, 92, floor + 27), (160, 80, floor + 33)]
        flat(s, p); strip(s, (172, 58, floor))
    return Q, T, floor


def photo(name, view, center, scale, size, dark):
    s = Shot(name, view, center, scale, size, "photo")
    Q, T, floor = lamp(s, 14 if dark else 6)
    H = Q["HD"]
    bpy.ops.mesh.primitive_plane_add(size=9000, location=(0, 0, floor)); g = bpy.context.object
    if dark:
        s._dress(g, (.16, .16, .17), rough=.6)
    else:
        g.is_shadow_catcher = True; s.s.render.film_transparent = True
    w = s.s.world; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (1, 1, 1, 1)
    w.node_tree.nodes["Background"].inputs[1].default_value = .10 if dark else .5
    def area(loc, energy, size_, col=(1, 1, 1)):
        d = bpy.data.lights.new("a", "AREA"); d.energy = energy; d.size = size_; d.color = col
        o = bpy.data.objects.new("a", d); s.s.collection.objects.link(o); o.location = loc
        from mathutils import Vector
        o.rotation_euler = (Vector((0, 0, 60)) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    k = 1e6
    area((500, -300, 700), (1.6 if dark else 3.2) * k, 400); area((-600, 300, 500), (2.6 if dark else 1.4) * k, 300, (.75, .87, 1) if dark else (1, 1, 1))
    if dark:
        area((300, 700, 350), 3.2 * k, 250, (1, .75, .6))
    d = bpy.data.lights.new("beam", "SPOT"); d.energy = (7 if dark else 5) * k; d.spot_size = np.radians(62); d.spot_blend = .5; d.shadow_soft_size = 18; d.color = (1, .97, .9)
    o = bpy.data.objects.new("beam", d); s.s.collection.objects.link(o)
    from mathutils import Matrix
    M = H.copy(); M[:3, 3] = AT(H, (0, 0, -36)); o.matrix_world = Matrix(M.tolist())
    s.save(160)


def thumb(name, scale, view, draw, center=(0, 0, 0)):
    s = Shot(name, view, center, scale, (700, 600)); draw(s); s.save()


def head_map():
    Q, T, floor = None, None, None
    s = Shot("map", (1, -1.2, .42), (75, 25, 12), 520, (1700, 1450))
    Q, T, floor = lamp(s)
    H, B = Q["HD"], Q["BP"]
    s.label("A  torso", Q["A14"][:3, 3], 330, 60); s.label("B  legs, two", Q["A19"][:3, 3], -300, 60)
    s.label("C  arms, two", Q["A11"][:3, 3], -330, -40); s.label("D  lamp head: bulb, socket", AT(H, (0, 0, -20)), -300, -150)
    s.label("D  joint box: both mains joints", AT(B, (-28, 0, 0)), 470, -60); s.label("sleeve: no bare lead", AT(H, (6, 19, 34)), 380, -90)
    s.label("three-pin plug", (172, 100, floor + 44), 60, -200); s.label("the switch is on the strip", (172, 10, floor + 28), -60, 220)
    s.save()


def d1():
    s = Shot("d1", (.55, 1.3, .75), (0, 8, 0), 120, (1300, 1000)); s.part("HD", HEAD)
    p = AT(HEAD, (0, 10.6, 28.4)); q = AT(HEAD, (0, -10.6, 28.4))
    s.label("open this hole to 7 mm", p, -330, 330); s.label("leave this one: it is a vent", q, -60, -330); s.save()


def d2():
    M = np.eye(4); M[:3, :3] = P["HN"][:3, :3]; H = P["HD"]
    s = Shot("d2", (1, .9, -.12), P["HN"][:3, 3] + np.array([0, 4, 4]), 175, (1200, 1200)); s.part("HD", H, pale=True); s.part("HN", P["HN"], lift=(0, 0, -34))
    c = P["HN"][:3, 3]; s.arrow(c + np.array([0, 0, -16]), c + np.array([0, 0, 11])); s.save()


def d3():
    s = Shot("d3", (-1, -.62, .5), (-18, 0, 2), 165, (1500, 1200)); s.part("BOX"); s.part("LID", lift=(-46, 0, 0))
    s.arrow((-58, 0, 2), (-31, 0, 2))
    s.label("slot for the sleeve", (-20, 0, 40), 60, -110); s.label("slot for the cord", (-20, -2, -36), 360, 90)
    s.label("bars for the cable ties", (-9, -5, -26), 430, 10); s.label("two ribs, two channels", (-19, -8.6, 12), 440, -90); s.label("tongues close the slots", (-62, 0, 38), -40, -190); s.save()


def d4():
    H = HEAD
    ax = lambda z: AT(H, (0, 0, z)) - H[:3, 3]
    s = Shot("d4", (1, -.75, .5), ax(-42), 235, (1700, 900)); s.part("HD", H, pale=True)
    s.socket(H, ax(-62)); s.bulb(H, 0, ax(-88)); s.part("HR", H, lift=ax(-30.3 - 122))
    s.arrow(ax(-61), ax(-32)); s.label("ceramic socket", ax(-46), 40, -190); s.label("LED bulb: push, then turn", ax(-108), -60, -230); s.label("ring twists on", ax(-153), 30, 230); s.save()


def d5():
    old = ["F20", "A22", "A04", "F22", "A02", "F12", "A14"]
    s = Shot("d5", (.9, 1.2, .5), (0, 40, 82), 200, (1500, 1150))
    for n in old:
        s.part(n, P[n], pale=True)
    s.part("BOX", P["BP"], lift=(0, 44, 0)); s.part("LID", P["BP"], lift=(0, 44, 0))
    s.arrow((0, 46, 76), (0, 20, 76)); s.label("square hole in the back", (3, 15, 73), -330, 170); s.save()


def e2():
    H = P["HD"]
    s = Shot("e2", (.75, 1.25, .55), AT(H, (0, 0, 20)) + np.array([0, 16, 4]), 175, (1500, 1150)); s.part("HD", H, pale=True)
    a, b = AT(H, HOLE), AT(H, (0, 17, 40))
    s.tube([AT(H, (0, 6, 23)), a, b, AT(H, (-8, 26, 66))], 3.0, SLEEVE, "sleeve")
    for k in (-1, 1):
        s.tube([AT(H, (-7, 25 + k, 62)), AT(H, (-9, 27 + 2 * k, 74)), AT(H, (-14 - 2 * k, 30 + 6 * k, 88))], 1.3, (.55, .56, .6), "lead")
    s.label("sleeve starts inside the head", a, -330, -140); s.label("both leads in one sleeve", AT(H, (-4, 22, 56)), 120, -210); s.save()


def e3():
    s = Shot("e3", (-1, -.05, .16), (-14, 0, 2), 142, (1500, 1450)); s.part("BOX", pale=True); wires(s, sleeve_up=20, cord_down=20)
    s.label("sleeve, tied to its bar", (-15, 0, 34), 400, -90); s.label("live joint, own channel", (-11.3, CY, -2), -370, -90); s.label("neutral joint, own channel", (-11.3, -CY, 8), 390, 0)
    s.label("cord, tied to its bar", (-15, 0, -26), 400, 80); s.label("earth wire: capped, joined to nothing", (-14.5, 0, -4), -380, 250); s.save()


def e4():
    s = Shot("e4", (-1, -.62, .5), (-16, 0, 2), 155, (1500, 1200)); s.part("BOX", pale=True); s.part("LID", lift=(-40, 0, 0)); wires(s, sleeve_up=18, cord_down=18)
    s.arrow((-54, 0, 2), (-32, 0, 2)); s.save()


def e5():
    s = Shot("e5", (.8, 1.25, .5), (70, 45, 0), 520, (1600, 1450)); Q, T, floor = lamp(s)
    H, B = Q["HD"], Q["BP"]
    s.label("slack loop: the neck can turn", AT(H, (0, 18, 44)), 330, -120); s.label("two cable ties hold the lid", AT(B, (-28, 5, 18)), 420, 30)
    s.label("cord hangs free, no joint pinches it", AT(B, (-13.5, 0, -56)), 330, 60); s.save()


def f5():
    """The two shrunk joints and the capped earth on the bench, laid out straight."""
    s = Shot("f5", (.35, -1, 1.1), (0, 0, 0), 190, (1600, 800))
    s.tube([(-88, -9, 0), (-24, -9, 0)], 1.4, LIVE, "c", smooth=False); s.tube([(6, -9, 0), (88, -9, 0)], 1.4, (.55, .56, .6), "l", smooth=False)
    s.tube([(-88, 9, 0), (-10, 9, 0)], 1.4, NEUTRAL, "c", smooth=False); s.tube([(20, 9, 0), (88, 9, 0)], 1.4, (.55, .56, .6), "l", smooth=False)
    for y, x in ((-9, -10), (9, 4)):
        s.tube([(x - 17.5, y, 0), (x + 17.5, y, 0)], 3.4, SHRINK, "outer", smooth=False)
        for q in (-1, 1):
            s.tube([(x + q * 17.5, y, 0), (x + q * 18.6, y, 0)], 2.4, (.35, .35, .36), "glue", smooth=False)
    s.tube([(-88, 0, 0), (-66, 0, 0)], 1.4, EARTH, "e", smooth=False); s.tube([(-72, 0, 0), (-55, 0, 0)], 2.6, SHRINK, "cap", smooth=False); s.box((7, 5, 1.2), (-52, 0, 0), SHRINK, name="pinch")
    s.label("live", (-10, -9, 3), -80, 130); s.label("neutral, a little further on", (4, 9, 3), 190, -120); s.label("earth: capped and pinched shut", (-60, 0, 3), -40, -170); s.label("ring of glue", (8.4, -9, 2), 160, 130); s.save()


def plug3(s, x, y):
    """The three-pin plug, blades to -y, earth pin down (-z). Facing its blades (from -y): live left (-x), neutral right (+x)."""
    s.box((23, 22, 21), (x, y, -2), (.05, .05, .055), name="plug", bevel=5)
    for k, w in ((-6.3, 6.3), (6.3, 7.9)):
        s.box((1.5, 16, w), (x + k, y - 18, 2), (.7, .55, .25), name="blade")
    s.tube([(x, y - 10, -8.5), (x, y - 28, -8.5)], 2.4, (.7, .55, .25), "earthpin", smooth=False)


def cord_thumb(s):
    flat(s, [(-46, 18, 0), (-20, 22, 0), (8, 10, 0), (24, 0, 0), (26, -14, 0)], side=(.3, .95, 0)); plug3(s, 26, -24)
    for k, c in ((-1, LIVE), (0, EARTH), (1, NEUTRAL)):
        s.tube([(-45, 18 + k * 2.6, 0), (-52, 18 + k * 5, 0), (-60, 18 + k * 8, 0)], 1.25, c, "c"); s.tube([(-60, 18 + k * 8, 0), (-68, 18 + k * 9.5, 0)], .7, (.8, .4, .2), "cu")


V = (1, -1.35, .75)
SHOTS = {
    "map": head_map, "f5": f5, "d1": d1, "d2": d2, "d3": d3, "d4": d4, "d5": d5, "e2": e2, "e3": e3, "e4": e4, "e5": e5,
    "hero": lambda: photo("hero", (1, -1.25, .42), (75, 25, 8), 500, (1800, 1500), False),
    "hero-dark": lambda: photo("hero-dark", (1, -1.05, .30), (40, -45, 0), 700, (1920, 1200), True),
    "part-housing": lambda: thumb("part-housing", 95, (1, 1.2, .6), lambda s: s.part("HD", HEAD)),
    "part-ring": lambda: thumb("part-ring", 85, V, lambda s: s.part("HR", HEAD)),
    "part-headneck": lambda: thumb("part-headneck", 42, V, lambda s: s.part("HN")),
    "part-box": lambda: thumb("part-box", 112, (-1, -.7, .5), lambda s: s.part("BOX"), (-2, 0, 2)),
    "part-lid": lambda: thumb("part-lid", 100, (1, -.9, .5), lambda s: s.part("LID"), (-23, 0, 2)),
    "part-bulb": lambda: thumb("part-bulb", 74, (1, -.5, .5), lambda s: s.bulb(HEAD), (0, -9, 0)),
    "part-socket": lambda: thumb("part-socket", 62, (1, -.9, .6), lambda s: (s.socket(HEAD), [s.tube([(0, 21, k * 4), (0, 32, k * 5), (8, 42, k * 9)] and [AT(HEAD, (k * 4, 0, 21)), AT(HEAD, (k * 5, 3, 31)), AT(HEAD, (k * 9, 0, 42))], 1.3, (.55, .56, .6), "l") for k in (-1, 1)]), (0, 26, 0)),
    "part-conn": lambda: thumb("part-conn", 34, (-1, -.8, -.35), lambda s: connector(s, 0), (-8, 0, 9.5)),
    "part-sleeve": lambda: thumb("part-sleeve", 70, V, lambda s: s.tube([(-28, 0, -6), (-10, 0, 3), (10, 0, -2), (28, 0, 7)], 3.2, SLEEVE)),
    "part-tube": lambda: thumb("part-tube", 66, V, lambda s: [s.tube([(-17, y, 0), (17, y, 0)], q, SHRINK, smooth=False) for y, q in ((10, 5), (-8, 3.4))]),
    "part-cord": lambda: thumb("part-cord", 135, (.35, -1, .8), cord_thumb, (-8, 0, 0)),
    "part-tie": lambda: thumb("part-tie", 62, V, lambda s: (s.tube([(20 * np.cos(t), 20 * np.sin(t), 0) for t in np.linspace(0, 5.9, 24)] + [(24, -14, 0), (30, -26, 0)], 1.4, TIE), s.box((6, 6, 5), (19, -7, 0), TIE, bevel=.8))),
}

if __name__ == "__main__":
    want = only()
    for n, f in SHOTS.items():
        if not want or n in want:
            f()
