"""DRAKE: dragon knight. Swept horns, folded wings, scales and three-clawed feet with a back talon."""
from forge import *


def scale(at, w, h, n=FRONT, t=2.6, up=Z):
    return plate([(-w / 2, h * .45), (w / 2, h * .45), (w / 2, -h * .1), (0, -h * .55), (-w / 2, -h * .1)], at, n, up, t, 3.5, 1.0)


def make(b):
    k = Kit("drake", "DRAKE", "fantasy dragon knight", dict(main="ice blue", accent="white", third="white", heat="white", gold="white", shaft="white", gear="ice blue"),
            dict(CR="accent", A07="accent", A16="accent", A00="accent", A14="accent", A10="frame", A20="frame", A02="frame"),
            dict(upR=euler(rx=-35, ry=38), elR=70, upL=euler(rx=8, ry=-40), elL=70, hipL=euler(rx=-44, ry=-16), hipR=euler(rx=-28, ry=16), knL=68, knR=62))
    k.add("CR", horn([head(33, 26, -29), (22, -20, 219), (33, -4, 236), (43, 18, 249), (47, 42, 254), (43, 62, 266)], [7.4, 7, 6, 4.8, 3.4, 1.5], 6), both=True)
    k.add("CR", horn([head(32, 56, -29), (44, -20, 199), (55, -4, 208), (62, 14, 221)], [6.4, 5.4, 3.8, 1.5], 5), both=True)
    k.add("CR", horn([head(32, 88, -29), (44, -23, 172), (55, -12, 172), (63, 2, 178)], [5.8, 4.8, 3.2, 1.4], 5), both=True)
    k.add("CR", horn([head(32, 122, -29), (37, -30, 149), (45, -26, 140), (49, -18, 134)], [5.2, 4, 2.6, 1.3], 5), both=True)
    k.add("CR", hull([head(30.5, -30, -34), head(30.5, 30, -34), head(38, -16, -36), head(38, 16, -36), head(44, 0, -40), head(30.5, 0, -42), head(37, 0, -26), head(30.5, -26, -26), head(30.5, 26, -26)]))
    k.add("CR", ribbon([head(34, 0, -38), (0, -30, 219), (0, -12, 228), (0, 8, 226)], [5, 6, 4, 2.4], 4, UP, 5))
    # chest: rows of scales, a keel, a ridged collar, and folded wings beside the joint box
    for z, xs in ((102, (-13, 0, 13)), (93, (-19, -6.5, 6.5, 19)), (84, (-13, 0, 13)), (75, (-6.5, 6.5)), (67, (0,))):
        for x in xs:
            k.add("A22", scale((x, -15.4 + abs(x) * .16, z), 12.4, 15, (x * .012, -1, .22)))
    k.add("A22", horn([(15, -8, 104), (21, -12, 112), (25, -14, 121)], [5, 3.6, 1.4], 5), both=True)
    root = np.array([22., 15.5, 98])
    w = [(0, 0), (12, 26), (26, 47), (43, 60), (41, 42), (47, 22), (38, 10), (39, -10), (28, -14), (25, -32), (13, -24), (4, -34), (-3, -14)]
    n = unit((.34, -.94, 0))
    k.add("A22", plate(w, root + (0, 5, 0), n, Z, 1.3, 1.3, .3), both=True)
    at, u, v, _ = frame(root + (0, 5, 0), n, Z); q = lambda a, c: at + u * a + v * c
    for tip in ((43, 60), (47, 22), (39, -10), (25, -32)):
        k.add("A22", horn([q(0, 2), q(tip[0] * .28 + 4, 20 if tip[1] > 0 else tip[1] * .1 + 4), q(*tip)], [4, 3, 1.6], 6), both=True)
    k.add("A22", horn([(14, 9, 96), (19, 14, 98), tuple(q(2, 2))], [5.5, 5, 4.5], 6), horn([(14, 9, 84), (19, 14, 86), tuple(q(1, -10))], [4.5, 4.2, 3.4], 6), both=True)
    # shoulders: a dome of three plates with horns
    for i, (g, z) in enumerate(((13, 107), (10, 98), (7, 89))):
        k.add("A16", hull([(32, -14, z - 2), (32, 14, z - 2), (43 + i * 2.5, -15, z - 7), (43 + i * 2.5, 15, z - 7), (49 + i * 2.5, 0, z - 9), (37, 0, z + 3), (42 + i * 2, -7, z), (42 + i * 2, 7, z)]))
    k.add("A16", horn([(40, 0, 104), (49, 0, 113), (55, 2, 126)], [6, 4.2, 1.5], 5), horn([(42, -8, 101), (52, -11, 106), (59, -12, 115)], [4.6, 3.2, 1.4], 5), horn([(42, 8, 101), (52, 11, 106), (59, 13, 115)], [4.6, 3.2, 1.4], 5))
    k.add("A03", *[scale((31.5 + i * 1.5, y, 6 - i * 11), 13, 17, (1, 0, .25), 2.6) for i in range(3) for y in ((-7, 6) if i % 2 == 0 else (-13, 0, 12))])
    k.add("A13", *[scale((0, -18 - i * .6, 9 - i * 10), 14 - i * 1.5, 16, (0, -1, .2), 2.4) for i in range(4)])
    for i in range(4):
        k.add("A18", *[scale((x, -12.5 + abs(x - 20) * .22, -22 - i * 12), 10.5, 15, ((x - 20) * .05, -1, .2), 2.4) for x in ((15, 25) if i % 2 else (20,))])
        k.add("A12", *[scale((x, -7.0 + abs(x - 20) * .25, -90 - i * 12), 10.5, 15, ((x - 20) * .06, -1, .2), 2.8) for x in ((15, 25) if i % 2 else (20,))])
    k.add("A12", horn([(20, 12, -92), (20, 20, -94), (20, 30, -86)], [5.5, 4.2, 1.4], 5))
    k.add("A07", horn([(20, -11, -76), (20, -19, -74), (20, -27, -65)], [7, 5, 1.6], 5), hull([(13, -11, -66), (27, -11, -66), (13, -11, -84), (27, -11, -84), (20, -17, -75)]))
    k.add("A23", *[scale((x, -8, z), 11, 14, (.25 * (x - 32) / 6, -1, .2), 2.4) for x, z in ((32, 34), (27, 24), (37, 24), (32, 14))])
    k.add("A23", horn([(37, 10, 45), (39, 19, 50), (41, 28, 60)], [5, 3.8, 1.4], 5), horn([(41, 0, 34), (48, 4, 38), (53, 9, 47)], [4, 3, 1.3], 5))
    # feet: three claws in front, one behind
    k.add("A05", hull([(4, -22, FLOOR), (38, -22, FLOOR), (8, 18, FLOOR), (32, 18, FLOOR), (8, -20, FLOOR + 9), (33, -20, FLOOR + 9), (12, 14, -156), (28, 14, -156)]))
    k.add("A05", horn([(20, 12, FLOOR + 7), (20, 24, FLOOR + 7), (20, 38, FLOOR + 2.5)], [8, 6.5, 2.4], 6), horn([(31, 0, FLOOR + 6), (42, 5, FLOOR + 6), (50, 14, FLOOR + 2.4)], [7, 5.2, 2.2], 6))
    for x, tx, ty in ((9, 4, -53), (20, 20, -60), (31, 42, -53)):
        k.add("A00", horn([(x, -22, FLOOR + 7), ((x + tx) / 2, -36, FLOOR + 9), (tx * .8 + x * .2, ty + 9, FLOOR + 7), (tx, ty, FLOOR + 2)], [6.6, 6.2, 4.6, 1.8], 6))
    k.hold("R", "frostglaive", up=(-.06, .04, 1), floor=True)
    return k
