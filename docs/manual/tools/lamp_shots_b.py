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
CY = 7.6                                     # pocket centres in the joint box


def connector(s, y, M=E4, lift=(0, 0, 0)):
    """A 2-way lever connector, drawn plainly: clear housing, two orange levers. Entries face down."""
    x, d = -7.4, np.asarray(lift, float)
    s.box((8.6, 13, 18.6), np.array([x, y, 9.8]) + d, CLEAR, M, "conn", .8)
    for k in (-3.1, 3.1):
        s.box((2.2, 5.2, 13), np.array([x - 4.9, y + k, 10.5]) + d, ORANGE, M, "lever", .5)
        s.tube([np.array([x, y + k, .3]) + d, np.array([x, y + k, .7]) + d], 1.9, (.1, .1, .1), "entry", m=M)


def ties(s, M=E4, zs=(-24, 18), lift=0.0):
    for z in zs:
        x0, x1, y = -1.0, -27.2, 20.0
        s.tube([(x0, -y, z), (x0, y, z), (x1, y, z), (x1, -y, z), (x0, -y, z)], 1.5, TIE, "tie", smooth=False, m=M)
        s.box((4, 6, 5), (x1 - 1.0, 9, z), TIE, M, "tiehead", .6)


def wires(s, M=E4, cord_down=30, sleeve_up=30, head=None):
    """Everything that enters the box: the cord from below, the two leads in their sleeve from above."""
    s.twin([(-13.5, 0, -36 - cord_down), (-13.5, 0, -40), (-12.2, 0, -32), (-11.3, 0, -26), (-12, 0, -18)], 1.45, CORD, (0, 1, 0), m=M)
    for sg, col in ((1, LIVE), (-1, NEUTRAL)):
        s.tube([(-12, sg * 1.4, -18), (-11.5, sg * 2.6, -13), (-9, sg * 4.2, -7), (-7.4, sg * 4.5, -2), (-7.4, sg * 4.5, 1)], 1.35, col, "core", m=M)
        s.tube([(-13.2, sg * 1.3, 16), (-16, sg * 5, 11), (-17, sg * 10.2, 3), (-15.5, sg * 10.7, -8), (-11, sg * 10.7, -12), (-7.8, sg * 10.7, -7), (-7.4, sg * 10.7, 1)], 1.35, (.55, .56, .6), "lead", m=M)
    if head is None:
        s.tube([(-13.2, 0, 15), (-11.6, 0, 21.5), (-13.2, 0, 27), (-13.5, 0, 28 + sleeve_up)], 3.0, SLEEVE, "sleeve", m=M)
    for z, w in ((-26, 3.4), (21.5, 3.6)):                      # the two inner cable ties round their bars
        s.tube([(-5, 0, z - 3.4), (-14.8, 0, z - 3.2), (-14.8, 0, z + 3.2), (-5, 0, z + 3.4), (-5, 0, z - 3.4)], 1.1, TIE, "innertie", smooth=False, m=M)


# ---------------------------------------------------------------- the lamp in its pose
def lamp(s, lit=0.0, cord=True, pale=False, skip=()):
    Q, T = figure(LAMP)
    for n, m in Q.items():
        if n != "BP" and n not in skip:
            s.part(n, m, pale=pale)
    B, H = Q["BP"], Q["HD"]
    s.part("BOX", B); s.part("LID", B); ties(s, B)
    s.bulb(H, lit); s.socket(H)
    a, b = AT(H, (0, 6, 24)), AT(H, HOLE)
    up = AT(H, (0, 14, 36)); top = AT(B, (-13.5, 0, 24)); over = AT(B, (-14.5, 0, 38))
    s.tube([a, b, up, (up + over) / 2 + np.array([0, 3, 1]), over, top], 3.0, SLEEVE, "sleeve")
    floor = min((o.matrix_world @ v.co).z for o in s.s.objects if o.name[:3] in ("A05", "A06") for v in o.data.vertices)
    if cord:
        z = floor + 1.6
        p = [AT(B, (-13.5, 0, -30)), AT(B, (-13.5, 0, -52)), (6, 74, floor + 55), (14, 92, floor + 14), (34, 118, z), (95, 135, z), (150, 120, z)]
        s.twin(p, 1.5, CORD, (0, 1, 0)); s.box((44, 19, 13), (170, 118, floor + 6.5), (.05, .05, .055), name="switch", bevel=4)
        s.box((13, 9, 4), (172, 118, floor + 13.5), ORANGE, name="rocker", bevel=1.5)
        s.twin([(190, 117, z), (215, 112, z), (232, 88, z), (234, 62, z + 5)], 1.5, CORD, (1, 0, 0)); s.box((22, 26, 15), (234, 48, floor + 7.5), (.05, .05, .055), name="plug", bevel=4)
        for k, w in ((-6.3, 6.3), (6.3, 7.9)):
            s.box((1.5, 17, w), (234 + k, 28, floor + 7.5), (.7, .55, .25), name="blade")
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
    s = Shot("map", (1, -1.2, .42), (75, 40, 18), 520, (1700, 1450))
    Q, T, floor = lamp(s)
    H, B = Q["HD"], Q["BP"]
    s.label("A  torso", Q["A14"][:3, 3], 330, 60); s.label("B  legs, two", Q["A19"][:3, 3], -300, 60)
    s.label("C  arms, two", Q["A11"][:3, 3], -330, -40); s.label("D  lamp head: bulb, socket", AT(H, (0, 0, -20)), -300, -150)
    s.label("D  joint box: both mains joints", AT(B, (-28, 0, 0)), 470, -60); s.label("sleeve: no bare lead", AT(H, (6, 19, 34)), 380, -90)
    s.label("inline switch", (170, 118, floor + 14), 40, -190); s.label("plug: one wide blade", (234, 40, floor + 10), -40, 130)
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
    s = Shot("d3", (-1, -.62, .5), (-18, 0, -4), 150, (1500, 1150)); s.part("BOX"); s.part("LID", lift=(-46, 0, 0))
    connector(s, -CY); connector(s, CY)
    s.arrow((-58, 0, -4), (-31, 0, -4))
    s.label("sleeve comes in here", (-13.5, 0, 28), 60, -120); s.label("cord comes in here", (-13.5, -2, -36), 330, 60)
    s.label("bar: tie the cord to it", (-9, -5, -26), 430, 10); s.label("lever connectors, two", (-12, -CY, 9), 420, -90); s.label("peg into the back", (18, -3.6, -11.4), 170, 130); s.save()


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


def e3(name="e3", labels=True):
    s = Shot(name, (-1, -.34, .28), (-14, 0, -4), 128, (1400, 1400)); s.part("BOX", pale=True); connector(s, -CY); connector(s, CY); wires(s, sleeve_up=22, cord_down=22)
    if labels:
        s.label("sleeve, tied to its bar", (-14.8, 0, 22), 390, -110); s.label("live joint", (-13, CY, 14), -330, -130); s.label("neutral joint", (-13, -CY, 14), 370, 20)
        s.label("cord, tied to its bar", (-14.8, 0, -26), 390, 70); s.label("leads loop, not pulled tight", (-13, 10.7, -11), -330, 120)
    s.save()


def e4():
    s = Shot("e4", (-1, -.62, .5), (-16, 0, -4), 140, (1500, 1150)); s.part("BOX", pale=True); s.part("LID", lift=(-40, 0, 0)); connector(s, -CY); connector(s, CY); wires(s, sleeve_up=20, cord_down=20)
    s.arrow((-54, 0, -4), (-32, 0, -4)); s.save()


def e5():
    s = Shot("e5", (.8, 1.25, .5), (40, 40, 5), 470, (1500, 1450)); Q, T, floor = lamp(s)
    H, B = Q["HD"], Q["BP"]
    s.label("slack loop: the neck can turn", AT(H, (0, 18, 44)), 330, -120); s.label("two cable ties hold the lid", AT(B, (-28, 5, 18)), 420, 30)
    s.label("cord hangs free, no joint pinches it", AT(B, (-13.5, 0, -56)), 380, 120); s.save()


def cord_thumb(s):
    s.twin([(-40, 8, 0), (-20, 2, 0), (-8, 0, 0)], 1.5, CORD, (0, 1, 0)); s.box((32, 15, 10), (8, 0, 0), (.05, .05, .055), name="sw", bevel=3); s.box((9, 7, 3), (8, 0, 5.5), ORANGE, name="r", bevel=1)
    s.twin([(24, 0, 0), (36, -4, 0), (44, -14, 0)], 1.5, CORD, (1, 0, 0)); s.box((17, 18, 11), (44, -24, 0), (.05, .05, .055), name="plug", bevel=3)
    for k, w in ((-5, 5), (5, 7)):
        s.box((1.3, 14, w), (44 + k, -39, 0), (.7, .55, .25), name="bl")
    for k in (-1, 1):
        s.tube([(-40, 8 + k * 1.4, 0), (-47, 10 + k * 5, 0)], 1.3, CORD if k > 0 else NEUTRAL, "c"); s.tube([(-47, 10 + k * 5, 0), (-54, 11 + k * 7, 0)], .7, (.8, .4, .2), "cu")


V = (1, -1.35, .75)
SHOTS = {
    "map": head_map, "d1": d1, "d2": d2, "d3": d3, "d4": d4, "d5": d5, "e2": e2, "e3": e3, "e4": e4, "e5": e5,
    "hero": lambda: photo("hero", (1, -1.25, .42), (75, 25, 8), 500, (1800, 1500), False),
    "hero-dark": lambda: photo("hero-dark", (1, -1.05, .30), (40, -45, 0), 700, (1920, 1200), True),
    "part-housing": lambda: thumb("part-housing", 95, (1, 1.2, .6), lambda s: s.part("HD", HEAD)),
    "part-ring": lambda: thumb("part-ring", 85, V, lambda s: s.part("HR", HEAD)),
    "part-headneck": lambda: thumb("part-headneck", 42, V, lambda s: s.part("HN")),
    "part-box": lambda: thumb("part-box", 100, (-1, -.7, .5), lambda s: s.part("BOX"), (-2, 0, -4)),
    "part-lid": lambda: thumb("part-lid", 88, (1, -.9, .5), lambda s: s.part("LID"), (-25, 0, -4)),
    "part-bulb": lambda: thumb("part-bulb", 74, (1, -.5, .5), lambda s: s.bulb(HEAD), (0, -9, 0)),
    "part-socket": lambda: thumb("part-socket", 62, (1, -.9, .6), lambda s: (s.socket(HEAD), [s.tube([(0, 21, k * 4), (0, 32, k * 5), (8, 42, k * 9)] and [AT(HEAD, (k * 4, 0, 21)), AT(HEAD, (k * 5, 3, 31)), AT(HEAD, (k * 9, 0, 42))], 1.3, (.55, .56, .6), "l") for k in (-1, 1)]), (0, 26, 0)),
    "part-conn": lambda: thumb("part-conn", 34, (-1, -.8, -.35), lambda s: connector(s, 0), (-8, 0, 9.5)),
    "part-sleeve": lambda: thumb("part-sleeve", 70, V, lambda s: s.tube([(-28, 0, -6), (-10, 0, 3), (10, 0, -2), (28, 0, 7)], 3.2, SLEEVE)),
    "part-cord": lambda: thumb("part-cord", 125, (.35, -1, 1), cord_thumb, (0, -10, 0)),
    "part-tie": lambda: thumb("part-tie", 62, V, lambda s: (s.tube([(20 * np.cos(t), 20 * np.sin(t), 0) for t in np.linspace(0, 5.9, 24)] + [(24, -14, 0), (30, -26, 0)], 1.4, TIE), s.box((6, 6, 5), (19, -7, 0), TIE, bevel=.8))),
}

if __name__ == "__main__":
    want = only()
    for n, f in SHOTS.items():
        if not want or n in want:
            f()
