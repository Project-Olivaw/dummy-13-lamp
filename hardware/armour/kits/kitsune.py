"""KITSUNE: a nine-tailed fox in ninja plate. Eight printed tails weigh against the head; the lamp's own cord is the ninth."""
from forge import *

BETA = np.radians(38); HUB = np.array([0, 34.0, -4]); V = np.array([0, np.sin(BETA), np.cos(BETA)]); N = np.array([0, -np.cos(BETA), np.sin(BETA)])
fan = lambda r, deg, off=0.0: HUB + r * (np.sin(np.radians(deg)) * X + np.cos(np.radians(deg)) * V) + off * (np.cos(np.radians(deg)) * X - np.sin(np.radians(deg)) * V)
TAILS = ((21, 142), (47, 134), (73, 116), (99, 94))


def tail(deg, l):
    """One tail for the figure's left, and the region of its white tip: a zigzag, like fur, that also locks the glue joint."""
    s = [0, .16, .36, .58, .78, 1]; o = [0, -5, -7, -1, 10, 27]; w = [8, 17, 24, 23, 15, 1.2]; k = l / 130
    p = [fan(21 + t * l, deg, q * k) for t, q in zip(s, o)]
    t = blade(p, [q * (.55 + .45 * k) for q in w], 3.6, N, .5) + hull([fan(r, deg, q) + N * e for r in (17, 30) for q in (-3, 3) for e in (-1.8, 1.8)])
    z = [(-70, 6), (-12, -5), (-5, 7), (2, -6), (9, 6), (17, -5), (80, 6)]
    region = union(hull([fan(21 + (.60 * l + dz), deg, q) + N * e for (q, dz) in (a, b_) for e in (-9, 9)] + [fan(21 + l * 1.4, deg, q) + N * e for q in (a[0], b_[0] + .01) for e in (-9, 9)]) for a, b_ in zip(z, z[1:]))
    return t, region


def make(b):
    k = Kit("kitsune", "KITSUNE", "nine-tailed cyber fox", dict(main="black", accent="orange", third="white", frame="white", heat="black", gold="yellow", shaft="black", gear="orange"),
            dict(CR="accent", A07="accent", A02="accent", A10="third", A00="accent", A14="accent"),
            dict(chest=euler(rx=18, rz=8), head=euler(rx=30, rz=-10), upR=euler(rx=-62, ry=26), elR=34, upL=euler(rx=20, ry=-34), elL=76, swL=18, hipL=euler(rx=-58, ry=-20), hipR=euler(rx=-6, ry=17), knL=78, knR=40, anL=euler(rz=18), anR=euler(rz=-14)))
    # head: two great ears, a brow, fur on the cheeks
    for g in (1, -1):
        e = lambda r, a, y: head(r, g * a, y)
        k.add("CR", hull([e(31, 6, -34), e(31, 50, -34), e(31, 6, -25), e(31, 50, -25), e(43, 6, -35), e(41, 54, -34), e(40, 30, -14)] + [e(62, 13, -31), e(60, 42, -30), e(58, 28, -12)]))
        k.add("CR", hull([e(56, 10, -32), e(54, 45, -31), e(54, 28, -10), e(74, 20, -28), e(72, 37, -27), e(98, 30, -20)]))
        k.trim("CR", "main", hull([e(39.5, 14, -70), e(39.5, 44, -70), e(84, 29.5, -70), e(39.5, 14, -31.6), e(39.5, 44, -31), e(84, 29.5, -23)]))
        for a, r, d, w in ((78, 60, 6, 15), (100, 66, 10, 16), (122, 54, 13, 13)):
            k.add("CR", blade([e(30, a, -30), e(41, a + 1, -29), e((r + 38) / 2, a + d * .5, -26), e(r, a + d + 6, -20)], [w, w, w * .7, 1.2], 5, FRONT))
        k.trim("CR", "third", *[hull([e(r_, a + q, y) for r_, q in ((39, -9.5), (39, 10.5), (90, 6), (90, 24)) for y in (-60, -28.2 if r_ < 60 else -19)]) for a in (100,)])
        k.add("CR", plate([(-3, 0), (3, 0), (5, 9), (0, 13), (-5, 9)], head(33, g * 0, -34), t=2.4, sink=2) if g == 1 else plate(ngon(3, 6, 30), head(50, 0, -30), t=2, sink=5))
    # chest: folded black plates, a collar of fur, an orange heart
    k.add("A22", hull([(x, y, z) for x, y, z in ((-25, -12, 106), (25, -12, 106), (-27, -14, 92), (27, -14, 92), (0, -32, 88), (0, -24, 104), (-10, -22, 74), (10, -22, 74), (-20, -8, 72), (20, -8, 72))]))
    k.add("A22", hull([(x, y, z) for x, y, z in ((-17, -16, 76), (17, -16, 76), (0, -25, 74), (-15, -8, 60), (15, -8, 60), (0, -20, 60))]))
    k.trim("A22", "accent", *[hull([(g * x, y, z + q) for x, z in ((1.2, 81), (30, 101)) for q in (0, 4.6) for y in (-50, -14)]) - hull([(x, y, z) for x, y, z in ((-23, -10, 106), (23, -10, 106), (-24, -12, 92), (24, -12, 92), (0, -29.6, 88), (0, -22, 104), (-9, -19.6, 74), (9, -19.6, 74), (-18, -6, 72), (18, -6, 72))]) for g in (1, -1)])
    for a, l, w in ((38, 17, 11), (66, 21, 13), (96, 20, 13), (126, 16, 12)):
        t = np.radians(a); d = np.array([np.sin(t), -np.cos(t), 0]); q = np.array([0, 0, 106])
        k.add("A22", blade([q + d * 15, q + d * 21 + UP * 5, q + d * (19 + l * .5) + UP * 11, q + d * (18 + l) + UP * 12], [w, w, w * .7, 1.2], 4, unit(UP - d * .3)), both=True)
    # shoulders: swept binders
    k.add("A16", hull([(x, y, z) for x, y, z in ((32, -13, 108), (32, 13, 108), (46, -16, 106), (46, 15, 108), (49, -15, 88), (49, 14, 88), (36, -13, 86), (36, 13, 86))]))
    k.add("A16", hull([(x, y, z) for x, y, z in ((44, -16, 107), (44, 14, 109), (50, -15, 90), (50, 12, 90), (70, -7, 114), (70, 12, 116), (68, -6, 104), (68, 10, 104), (84, 14, 132))]))
    k.trim("A16", "accent", hull([(x, y, z) for x, z in ((66, 140), (72, 96), (100, 96), (100, 150)) for y in (-40, 40)]), plate([(-9, -2), (9, -2), (9, 2.4), (-9, 2.4)], (47, 0, 94), OUT, t=20, sink=.2, bevel=0))
    # sleeves that open to the hand
    slv = lambda g: hull([(32.5 + (x - 32.5) * g * s, 1 + (y - 1) * g * s, z) for s, z in ((.82, 50), (1.0, 32), (1.42, 7)) for x, y in ((24, -9), (41, -9), (43.5, 1), (41, 12), (24, 11))])
    k.add("A23", slv(1.0), blade([(42, 6, 14), (47, 14, 24), (49, 24, 40), (48, 30, 56)], [13, 13, 9, 1.2], 4, OUT), blade([(43, -2, 12), (50, 4, 24), (53, 11, 42)], [11, 11, 1.2], 4, OUT))
    k.trim("A23", "accent", hull([(x, y, z) for x in (0, 70) for y in (-40, 40) for z in (0, 12.5)]) - slv(.88))
    # hips: long skirt plates
    k.add("A03", hull([(29, -12, 13), (29, 14, 13), (33, -13, 8), (33, 15, 8), (40, -17, -30), (40, 8, -44), (36, -17, -30), (36, 8, -44), (41, -8, -46), (37, -8, -46)]), blade([(33, 10, 8), (42, 16, -14), (50, 24, -34)], [16, 15, 1.4], 4, OUT))
    k.trim("A03", "accent", hull([(x, y, z) for x in (37.4, 60) for y, z in ((-30, -26), (20, -40), (-30, -70), (20, -70))]))
    k.add("A13", plate([(-9, 9), (9, 9), (7, -8), (0, -30), (-7, -8)], (0, -17, 2), t=4, sink=3, bevel=1.2)); k.trim("A13", "accent", plate([(0, 5), (4.6, -3), (0, -21), (-4.6, -3)], (0, -17, 2), t=9, sink=-2, bevel=0))
    # legs: sharp thighs, calves with a hock, so the leg reads as a fox's
    k.add("A18", hull([(x, y, z) for x, y, z in ((9, -12, -20), (31, -12, -20), (20, -21, -26), (8, -13, -46), (32, -13, -46), (20, -20, -56), (13, -12, -62), (27, -12, -62))]))
    k.trim("A18", "third", plate([(-2.2, 14), (2.2, 14), (2.2, -14), (-2.2, -14)], (20, -17.6, -40), t=12, sink=0, bevel=0))
    k.add("A07", hull([(13, -11, -66), (27, -11, -66), (20, -13, -56), (20, -24, -72), (13, -11, -84), (27, -11, -84), (20, -16, -91)]))
    k.add("A12", hull([(x, y, z) for x, y, z in ((9, -10, -86), (31, -10, -86), (20, -18, -90), (8, 8, -88), (32, 8, -88), (12, 20, -94), (28, 20, -94), (13, -13, -140), (27, -13, -140), (20, -16, -138), (13, 10, -128), (27, 10, -128))]))
    k.add("A12", blade([(20, 14, -100), (20, 25, -92), (20, 36, -76), (20, 40, -62)], [18, 17, 11, 1.4], 6, X)); k.trim("A12", "accent", hull([(x, y, z) for x in (0, 40) for y, z in ((27.5, -120), (27.5, -40), (80, -120), (80, -40))]))
    k.add("A12", *[hull([(20 + g * q, y, z) for q in (10, 13.6) for y, z in ((-6, -92), (4, -92), (-9, -126), (-3, -130))]) for g in (1, -1)])
    # paws: three toes and a heel spur
    k.add("A05", hull([(x, y, FLOOR + z) for x, y in ((5, -22), (37, -22), (39, 4), (32, 24), (11, 24), (5, 6)) for z in (0, 5)] + [(x, y, FLOOR + 17) for x, y in ((11, -17), (30, -17), (30, 12), (12, 12))]), blade([(20, 14, FLOOR + 5.5), (20, 30, FLOOR + 4), (20, 47, FLOOR + 2)], [16, 13, 2], 4, UP), hull([(x, y, FLOOR + z) for x, y, z in ((14, 16, 0), (26, 16, 0), (14, 16, 9), (26, 16, 9), (18, 44, 0), (22, 44, 0), (20, 40, 4))]))
    for x0, x1, y in ((2, 14, -52), (14.8, 28.4, -60), (29.2, 42, -52)):
        c = (x0 + x1) / 2
        k.add("A00", hull([(x0 + 2, -18, FLOOR), (x1 - 2, -18, FLOOR), (x0, y + 16, FLOOR), (x1, y + 16, FLOOR), (c, y, FLOOR), (x0 + 3, -20, FLOOR + 15), (x1 - 3, -20, FLOOR + 15), (x0 + 1, y + 17, FLOOR + 12), (x1 - 1, y + 17, FLOOR + 12), (c, y + 5, FLOOR + 8)]))
        k.trim("A00", "third", hull([(x, y_, FLOOR + z) for x in (x0 - 1, x1 + 1) for y_, z in ((y + 9, -1), (y + 13, 30), (y - 20, -1), (y - 20, 30))]) - hull([(x, y_, FLOOR + z) for x in (c - 1.6, c + 1.6) for y_ in (-20, y + 7) for z in (2, 5)]))
    # the fan: a hub on the waist, eight tails that plug in
    hub = hull([fan(25, a) + N * e for a in range(-112, 113, 14) for e in (-5.4, 5.4)] + [fan(9, 180) + N * e for e in (-5.4, 5.4)])
    k.add("A20", hub, hull([(x, y, z) for x in (-17, 17) for y, z in ((20, -14), (20, 16), (27, -14), (27, 14))] + [HUB + X * x + V * v - N * 0 for x in (-14, 14) for v in (-8, 12)]))
    k.trim("A20", "accent", *[plate(ngon(8, 6, 30), HUB + V * 4 - N * 4.4, -N, V, t=9, sink=0, bevel=0)]); k.add("A20", plate(ngon(9.5, 6, 30), HUB + V * 4 - N * 5, -N, V, t=2.4, sink=2))
    for i, (deg, l) in enumerate(TAILS):
        for g, side in ((1, "L"), (-1, "R")):
            t, region = tail(deg, l); hole = hull([fan(r, deg, q) + N * e for r in (15.6, 40) for q in (-3.12, 3.12) for e in (-1.92, 1.92)])
            if g < 0:
                t, region, hole = mirror(t), mirror(region), mirror(hole)
            k.cut("A20", hole); n = "%s%d" % (side, i + 1)
            k.attach("tail-%s" % n, "A20", "accent", t - region); k.attach("tip-%s" % n, "A20", "third", (t ^ region))
    k.hold("L", "foxlight", up=(.03, .05, 1), floor=True)
    k.air = .3
    return k
