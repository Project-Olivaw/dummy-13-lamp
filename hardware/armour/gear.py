"""Things for the hands: all wholly ours. Every one has the same 8-sided shaft, so any of them fits any hand.

Drawn upright: the shaft runs along Z through the origin, the fist is at z = 0, the front is -Y. mm.
A piece is (name, colour key, solid, slides). Heads and feet are separate pieces: they press on the shaft after it is through the fist.
FOOT is how far below the fist the longest shaft reaches: the pose slides it down until it stands on the table.
"""
from forge import *

HOLE = SHAFT + .25
LOW, JOINT = -206, -92          # the foot; where the two halves of a long shaft meet, inside a collar: each fits a 220 mm bed


def shaft(lo, hi):
    return bar(octagon(SHAFT), (0, 0, lo), UP, BACK, hi - lo)


def pole(lo, hi):
    """A long shaft in two halves and the collar that joins them."""
    c = hull([(x, y, JOINT + z) for r, z in ((6.2, -15), (7.6, -11), (7.6, 11), (6.2, 15)) for x, y in ngon(r, 8, 22.5)])
    return [("shaft-low", "shaft", shaft(lo + 2, JOINT - .1)), ("shaft-high", "shaft", shaft(JOINT + .1, hi)), ("joint", "gold", bored(c, -999, 999))]


def bored(s, lo, hi):
    """A blind or open 8-sided hole for the shaft."""
    return s - bar(octagon(HOLE), (0, 0, lo), UP, BACK, hi - lo)


def foot(z, r=11, h=9):
    """A wide foot for the table."""
    return bored(hull([(x, y, z + q) for x, y in ngon(r, 8, 22.5) for q in (0, 2.4)] + [(x, y, z + h) for x, y in ngon(6.6, 8, 22.5)]), z + 2, z + 99)


def both(s):
    return s + mirror(s)


def hammer():
    """VERDICT, for CATHEDRAL: head up, its butt on the table."""
    lo, c = LOW, 46
    core = block((-25, -14, c - 14), (25, 14, c + 14), 3) + both(hull([(24, y, c + z) for y, z in ngon(12, 8, 22.5)] + [(29, y, c + z) for y, z in ngon(12, 8, 22.5)]))
    core += both(hull([(28, y, c + z) for y, z in ngon(17, 8, 22.5)] + [(37, y, c + z) for y, z in ngon(17, 8, 22.5)] + [(40, y, c + z) for y, z in ngon(14, 8, 22.5)]))
    arch = [(-9, -14), (9, -14), (9, 1), (6, 8), (0, 14), (-6, 8), (-9, 1)]
    for n in (FRONT, BACK):
        core -= plate([(x * .72, z * .72) for x, z in arch], (0, -14.4 * (1 if n is FRONT else -1), c - 1), n, t=.6, sink=2.6, bevel=0)
    core = bored(core, -99, c + 9)
    pane = [("pane%d" % i, "gold", plate([(x * .72 * .97, z * .72 * .97) for x, z in arch], (0, -14.4 * g, c - 1), n, t=1.2, sink=2.3, bevel=.6)) for i, (g, n) in enumerate(((1, FRONT), (-1, BACK)))]
    spike = hull([(x, y, c + 13.6) for x, y in ngon(9, 8, 22.5)] + [(x, y, c + 17) for x, y in ngon(9, 8, 22.5)] + [(x, y, c + 21) for x, y in ngon(5, 8, 22.5)]) + hull([(x, y, c + 20) for x, y in ngon(4.4, 8, 22.5)] + [(x, y, c + 33) for x, y in ngon(1.2, 8, 22.5)])
    collar = bored(hull([(x, y, c - 23) for x, y in ngon(6.6, 8, 22.5)] + [(x, y, c - 14.2) for x, y in ngon(11, 8, 22.5)] + [(x, y, c - 17) for x, y in ngon(11, 8, 22.5)]), -99, 99)
    return [*pole(lo, c + 9), ("head", "gear", core), *pane, ("spike", "gold", spike), ("collar", "gold", collar), ("foot", "gold", foot(lo, 13, 14))], lo


def foxlight():
    """FOXFIRE, for KITSUNE: a monk's ring staff with a flame in the ring."""
    lo, c = LOW, 60
    ring = tubering((0, 2.6, c), FRONT, 23, 17.5, 5.2, 48) - hull([(x, y, z) for x in (-5, 5) for y in (-9, 9) for z in (c + 12, c + 40)])
    for g in (1, -1):
        ring += blade([(g * 5, 0, c + 19.6), (g * 9, 0, c + 27), (g * 7, 0, c + 36)], [7, 5.5, 1.4], 5.2, FRONT)
        for a in (62, 100, 138):
            t = np.radians(a); ring += hull([(g * (22 * np.sin(t)) + x, y, c + 22 * np.cos(t) + z) for x in (-2, 2) for y in (-2.6, 2.6) for z in (-2, 2)] + [(g * 31 * np.sin(t), y, c + 31 * np.cos(t) - 2) for y in (-1.2, 1.2)])
    ring += hull([(x, y, c - 34) for x, y in ngon(6.4, 8, 22.5)] + [(x, y, c - 18) for x, y in ngon(6.4, 8, 22.5)])
    ring = bored(ring, -99, c - 20)
    flame = blade([(0, 0, c - 18.4), (1, 0, c - 8), (-2, 0, c + 1), (1.5, 0, c + 10)], [7, 17, 11, 1.2], 4.4, FRONT) + blade([(-4, 0, c - 12), (-8, 0, c - 5), (-7, 0, c + 3)], [6, 6, 1], 4.4, FRONT) + blade([(4, 0, c - 12), (9, 0, c - 6), (8, 0, c + 1)], [6, 6, 1], 4.4, FRONT)
    ring -= grown(hull([(x, y, z) for x in (-3, 3) for y in (-1.2, 1.2) for z in (c - 21, c - 15)]), .1); flame += hull([(x, y, z) for x in (-3, 3) for y in (-1.2, 1.2) for z in (c - 20.6, c - 15)])
    return [*pole(lo, c - 20.4), ("ring", "gear", ring), ("flame", "gold", flame), ("foot", "gear", foot(lo, 12))], lo


def katana():
    """For RONIN: held in the fist, edge up."""
    guard = bored(hull([(x, y, z) for x, y in ngon(12, 8, 22.5) for z in (18, 20.4)] + [(x, y, 22) for x, y in ngon(9, 8, 22.5)]), -99, 99)
    b = blade([(0, 0, 23), (0, 1, 55), (0, 5, 95), (0, 13, 133), (0, 20, 151)], [12, 12, 11.5, 10, 1.4], 4.4, OUT)
    b += hull([(x, y, z) for x, y in ngon(6.6, 8, 22.5) for z in (22.2, 30)] + [(x, y, 37) for x in (-2, 2) for y in (-5.5, 5.5)])
    cap = bored(hull([(x, y, z) for x, y in ngon(6.6, 8, 22.5) for z in (-27, -20)] + [(x, y, -30) for x, y in ngon(4, 8, 22.5)]), -26, 99)
    return [("shaft", "shaft", shaft(-26, 29)), ("guard", "gold", guard), ("blade", "gear", bored(b, -99, 29.4)), ("cap", "gold", cap)], -30


def frostglaive():
    """For DRAKE: a blade of ice shards on a pole."""
    lo = LOW; b = hull([(x, y, z) for x, y in ngon(6.8, 8, 22.5) for z in (22, 36)] + [(x, y, 42) for x in (-7, 7) for y in (-2, 2)])
    b += blade([(0, 0, 36), (-3, 0, 60), (2, 0, 88), (12, 0, 112)], [15, 22, 17, 1.4], 5, FRONT)
    for p, w in (([(4, 0, 40), (17, 0, 52), (27, 0, 70)], [12, 11, 1.2]), ([(-5, 0, 38), (-17, 0, 44), (-24, 0, 38)], [12, 10, 1.2]), ([(-8, 0, 52), (-18, 0, 66), (-20, 0, 80)], [11, 8, 1.2])):
        b += blade(p, w, 4.4, FRONT)
    return [*pole(lo, 33), ("blade", "gear", bored(b, -99, 33.4)), ("foot", "gear", foot(lo, 11, 14))], lo


def flag():
    """For HALCYON: a flag that always flies, as on the Moon, where there is no wind."""
    lo, z0, z1 = LOW, 24, 68; xs = np.linspace(4, 78, 13); w = lambda x: 3.2 * np.sin((x - 4) / 12.5)
    cloth = union(hull([(x, w(x) + t, z) for x in (a, b) for t in (-1.1, 1.1) for z in (z0 - (x - 4) * .02, z1 - (x - 4) * .03)]) for a, b in zip(xs, xs[1:]))
    cloth += hull([(x, y, z) for x, y in ngon(6.2, 8, 22.5) for z in (z0, z1)])
    tip = bored(hull([(x, y, 69) for x, y in ngon(6.6, 8, 22.5)] + [(x, y, 74) for x, y in ngon(6.6, 8, 22.5)] + [(0, 0, 84)]), -99, 74)
    return [*pole(lo, 73.6), ("flag", "gear", bored(cloth, -99, 99)), ("tip", "shaft", tip), ("foot", "gear", foot(lo, 13))], lo


def trident():
    """For NAUTILUS: a diver's trident."""
    lo = LOW; t = hull([(x, y, z) for x, y in ngon(6.8, 8, 22.5) for z in (24, 38)]) + blade([(0, 0, 34), (0, 0, 62), (0, 0, 72), (0, 0, 90)], [9, 7, 15, 1.2], 5.4, FRONT)
    for g in (1, -1):
        t += blade([(0, 0, 40), (g * 12, 0, 42), (g * 20, 0, 52), (g * 20, 0, 64)], [9, 8.5, 7.5, 7], 5.4, FRONT) + blade([(g * 20, 0, 60), (g * 20, 0, 66), (g * 20, 0, 82)], [7, 13, 1.2], 5.4, FRONT)
    return [*pole(lo, 35), ("trident", "gear", bored(t, -99, 35.4)), ("foot", "gear", foot(lo, 13, 12))], lo


def sprout():
    """For SOLFLOR: a crook that is still growing, with one bud."""
    lo = LOW; p = [(0, 0, 34), (0, 0, 52), (4, 0, 68), (15, 0, 78), (27, 0, 73), (30, 0, 60), (22, 0, 54)]
    c = hull([(x, y, z) for x, y in ngon(6.6, 8, 22.5) for z in (24, 38)]) + blade(p, [9, 9, 8.5, 8, 7.5, 6.5, 4], 6, FRONT)
    c += blade([(-2, 0, 44), (-14, 0, 54), (-24, 0, 55)], [6, 12, 1.2], 4, FRONT) + blade([(1, 0, 62), (-7, 0, 74), (-6, 0, 88)], [6, 11, 1.2], 4, FRONT)
    c -= hull([(21 + x, y, 53 + z) for x in (-3.1, 3.1) for y in (-1.6, 1.6) for z in (-9, 1)])
    bud = union(blade([(21, 0, 50), (21 + 15 * np.sin(a), 0, 50 - 15 * np.cos(a))], [8, 1.4], 5, FRONT) for a in np.radians((-100, -60, -20, 20, 60, 100))) + rod((21, 3.4, 50), FRONT, 6, 6.8, 10) + hull([(21 + x, y, 53 + z) for x in (-2.9, 2.9) for y in (-1.45, 1.45) for z in (-6, .8)])
    return [*pole(lo, 33), ("crook", "gear", bored(c, -99, 33.4)), ("bud", "gold", bud), ("foot", "gear", foot(lo, 13))], lo


def ankh():
    """For ANUBIS: a tall staff with a looped cross."""
    lo = LOW; t = np.linspace(0, 2 * np.pi, 21); loop = [(13 * np.sin(a) * (1 - .22 * np.cos(a)) if abs(np.sin(a)) > 1e-9 else 0, 0, 66 - 17 * np.cos(a)) for a in t]
    a = blade(loop, [7] * 21, 5.6, FRONT) + hull([(x, y, z) for x, y in ngon(6.6, 8, 22.5) for z in (18, 40)] + [(x, y, 48) for x in (-4, 4) for y in (-2.6, 2.6)])
    for g in (1, -1):
        a += blade([(0, 0, 47), (g * 12, 0, 47), (g * 22, 0, 47)], [7, 8, 11], 5.6, FRONT)
    ball_ = Man.sphere(8.2, 10).translate((0, 0, 66)).scale((1, .55, 1))
    pin = hull([(x, y, z) for x in (-1.6, 1.6) for y in (-1.6, 1.6) for z in (50, 60)])
    a -= grown(pin, .12)
    return [*pole(lo, 41), ("ankh", "gear", bored(a, -99, 41.4)), ("sun", "gold", ball_ + pin), ("foot", "gear", foot(lo, 13, 12))], lo


def aegis():
    """BULWARK, for CATHEDRAL's other hand: a tall window of a shield, two eyes on its back for a short shaft."""
    w = [(-30, -52), (30, -52), (33, -10), (33, 22), (24, 44), (0, 62), (-24, 44), (-33, 22), (-33, -10)]
    f = lambda k, d=0: [(x * k, (z - d) * k + d) for x, z in w]
    s = plate(f(1), (0, -20, 0), t=3.4, sink=0, bevel=1.2)
    rim = plate(f(1), (0, -23.2, 0), t=2.4, sink=0, bevel=.8) - plate(f(.84), (0, -22, 0), t=9, sink=2, bevel=0)
    rose = tubering((0, -23.2, 14), FRONT, 15, 12, 2.6, 32) + union(tubering((9.6 * np.sin(a), -23.2, 14 + 9.6 * np.cos(a)), FRONT, 4.6, 2.6, 2.2, 14) for a in np.arange(8) * np.pi / 4) + rod((0, -23.2, 14), FRONT, 5.4, 2.6, 8)
    rose += union(plate([(0, q), (17, q + 11), (17, q + 6), (0, q - 5.5), (-17, q + 6), (-17, q + 11)], (0, -23.2, 0), t=2.4, sink=0, bevel=.7) for q in (-15, -25, -35))
    for z in (-24, 24):
        e = hull([(x, y, z + q) for x, y in ngon(7, 8, 22.5) for q in (-5, 5)] + [(x, -20.2, z + q) for x in (-7, 7) for q in (-7, 7)]); s += bored(e, -99, 99)
    return [("shaft", "shaft", shaft(-31, 31)), ("shield", "field", s), ("rim", "gold", rim), ("rose", "gold", rose)], -31


GEAR = dict(aegis=aegis, hammer=hammer, foxlight=foxlight, katana=katana, frostglaive=frostglaive, flag=flag, trident=trident, sprout=sprout, ankh=ankh)
