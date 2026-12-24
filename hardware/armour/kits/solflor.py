"""SOLFLOR: sunflower guardian. A crown of petals, leaf armour, vines and root feet."""
from forge import *


def leaf(a, b, w, face, bow=3.0, t=2.4, ridge=1.1):
    """A leaf from a to b, `w` wide, bowed towards its face."""
    a, b, f = np.asarray(a, float), np.asarray(b, float), unit(face); s = np.array([0, .2, .45, .7, .88, 1.0])
    return ribbon([a + (b - a) * q + f * bow * np.sin(np.pi * q) for q in s], [w * .45, w * .85, w, w * .78, w * .42, 2.2], t, f, ridge)


def vine(c, r, z0, z1, turns, th=2.2, start=0.0, n=11):
    q = np.linspace(0, 1, int(n * turns) + 1); r = np.broadcast_to(r, 2)
    return horn([(c[0] + r[0] * np.cos(start + 2 * np.pi * turns * s), c[1] + r[1] * np.sin(start + 2 * np.pi * turns * s), z0 + (z1 - z0) * s) for s in q], [th] * len(q), 6)


def make(b):
    k = Kit("solflor", "SOLFLOR", "sunflower guardian", dict(main="orange", accent="yellow", third="brown", heat="black", gold="yellow", shaft="brown", gear="orange"),
            dict(CR="accent", A07="accent", A13="accent", A05="third", A00="third", A14="third", A10="third", A20="third", A02="third"),
            dict(upR=euler(rx=-40, ry=44), elR=40, upL=euler(rx=-8, ry=-44), elL=46, hipL=euler(rx=-22, ry=-11), hipR=euler(rx=-30, ry=12), knL=40, knR=50))
    n = 14
    for i in range(n):                                       # shorter petals below, where the chest is
        for row, (r0, l, w, y0, y1, off) in enumerate(((30.5, 34, 14.5, -27, -33, 0), (31.5, 28, 13, -32, -47, .5))):
            a = (i + off) * 360 / n; low = max(0, -np.cos(np.radians(a))); L = l * (1 - .5 * low ** 2)
            f = head(1, a, 0) - [0, 0, HEAD_Z]; face = FRONT * 1.0 + (-.25 if row else .1) * f
            k.add("CR", leaf(head(r0, a, y0), head(r0 + L, a, y1), w, face, 3.5 if row else 2, 2.0, 1.1))
    k.add("CR", tubering((0, -25.5, HEAD_Z), FRONT, 34.4, 30.2, 9, 42))
    k.add("CR", *[ball(head(32.4, i * 360 / 28, -35.2), 2.5, 8) for i in range(28)])
    # chest: leaves folded over each other, a bud in the middle
    for x, z0, z1, w, y in ((0, 82, 60, 17, -17), (-12, 92, 66, 16, -16.5), (12, 92, 66, 16, -16.5), (0, 104, 76, 19, -19.5), (-14, 107, 82, 17, -17.5), (14, 107, 82, 17, -17.5)):
        k.add("A22", leaf((x * .8, y + 2, z0), (x * 1.15, y - 2, z1), w, (x * .025, -1, .1), 2.6, 4.2))
    k.add("A22", *[leaf((s * 15, 2 + y, 104), (s * (27 if y else 25), y * 1.8, 122), 12, (s * -.4, -.6 if y < 6 else .4, .7), 1.5, 2.6) for s in (-1, 1) for y in (-9, 5)])
    k.add("A22", ball((0, -21, 100), 5.4, 10), *[leaf((s * 17, 10, 96), (s * 46, 26, 124), 20, (0, -1, .3), 4, 2.8) for s in (-1, 1)], *[leaf((s * 17, 10, 84), (s * 44, 28, 82), 17, (0, -1, .3), 4, 2.8) for s in (-1, 1)])
    # shoulders and hips: three leaves each
    k.add("A16", leaf((33, 0, 106), (60, 0, 84), 25, (.6, 0, 1), 5, 3.2), leaf((35, -7, 104), (53, -20, 86), 17, (.5, -.7, .8), 4, 3.2), leaf((35, 7, 104), (53, 20, 86), 17, (.5, .7, .8), 4, 3.2), ball((37, 0, 107), 5, 10))
    k.add("A16", hull([(32, -9, 100), (32, 9, 100), (45, -9, 97), (45, 9, 97), (36, -6, 106), (36, 6, 106)]))
    k.add("A03", leaf((29, 1, 13), (39, 1, -34), 19, OUT, 3, 4), leaf((28, -7, 11), (36, -17, -24), 15, (1, -.5, 0), 3, 4), leaf((28, 9, 11), (36, 19, -24), 15, (1, .5, 0), 3, 4))
    k.add("A13", ball((0, -20, 4), 6, 10), *[leaf((0, -18.5, 4), (12.5 * np.sin(t), -20, 4 + 12.5 * np.cos(t)), 7.5, FRONT, 1.5, 2.6) for t in np.arange(8) * np.pi / 4])
    # limbs: bark ridges, vines, small leaves
    k.add("A18", vine((20, 0), (13, 14.5), -66, -18, 1.5, 2.6, 2.6), leaf((26, -12, -30), (36, -18, -44), 11, (.8, -1, .3), 2, 3), leaf((12, -13, -50), (9, -20, -66), 10, (-.3, -1, .3), 2, 3))
    k.add("A12", vine((20, 1), (12, 11), -140, -84, 1.7, 2.8, .4), vine((20, 1), (12, 11), -140, -100, 1.0, 2.4, 3.4), leaf((29, -3, -98), (42, -5, -84), 12, (.6, -1, .4), 2, 3))
    k.add("A07", hull([(14, -11, -67), (26, -11, -67), (14, -11, -83), (26, -11, -83), (20, -17, -75)]), *[leaf((20, -13, -75), (20 + 13 * np.sin(t), -17, -75 + 13 * np.cos(t)), 8, FRONT, 2, 2.6) for t in np.arange(6) * np.pi / 3], ball((20, -17, -75), 4.6, 10))
    k.add("A23", *[leaf((x, y, 12), (x * 1.12 - 3.9, y * 1.35, 33), 9, (x - 32.5, y - 1, 1), 2.0, 4) for x, y in ((38, -6), (30, -7), (27, 6))], leaf((39, 6, 36), (48, 16, 60), 14, (1, .3, 0), 3, 3), leaf((40, -4, 20), (50, -8, 34), 11, (1, -.4, 0), 2, 3))
    k.add("A10", leaf((40, -5, 76), (45, -10, 58), 12, (1, -.6, .1), 2, 4), leaf((40, 5, 74), (45, 10, 57), 11, (1, .6, .1), 2, 4))
    # feet: roots
    k.add("A05", hull([(5, -22, FLOOR), (36, -22, FLOOR), (6, 18, FLOOR), (34, 18, FLOOR), (9, -18, FLOOR + 10), (32, -18, FLOOR + 10), (12, 13, -151), (28, 13, -151)]))
    for p in ([(20, 12, -156), (18, 24, FLOOR + 7), (12, 36, FLOOR + 4), (14, 47, FLOOR + 2)], [(28, 10, -156), (36, 20, FLOOR + 7), (45, 26, FLOOR + 4), (49, 35, FLOOR + 2)], [(29, 0, -156), (40, 3, FLOOR + 7), (50, 0, FLOOR + 4), (59, 4, FLOOR + 2)], [(29, -10, -158), (38, -15, FLOOR + 6), (47, -17, FLOOR + 4), (54, -25, FLOOR + 2)]):
        k.add("A05", horn(p, [6.5, 5.6, 4.2, 2], 6))
    for p in ([(10, -22, FLOOR + 8), (8, -36, FLOOR + 7), (5, -46, FLOOR + 4), (8, -57, FLOOR + 2)], [(20, -22, FLOOR + 9), (21, -38, FLOOR + 8), (17, -52, FLOOR + 5), (20, -64, FLOOR + 2)], [(30, -22, FLOOR + 8), (34, -36, FLOOR + 7), (41, -44, FLOOR + 4), (42, -55, FLOOR + 2)]):
        k.add("A00", horn(p, [7, 6, 4.4, 2], 6))
    k.hold("R", "sprout", up=(-.06, .04, 1), floor=True)
    return k
