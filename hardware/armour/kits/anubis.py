"""ANUBIS: guardian of the lamp. Tall jackal ears, striped headdress, broad collar, winged chest, pyramid soles."""
from forge import *


def make(b):
    k = Kit("anubis", "ANUBIS", "mythic Egypt, far future", dict(main="black", accent="yellow", third="ice blue", heat="black", gold="ice blue", shaft="black", gear="yellow"),
            dict(CR="accent", A22="accent", A16="accent", A13="accent", A23="accent", A00="accent", A07="third", A14="third", A10="third", A02="third"),
            dict(upR=euler(rx=-60, ry=16), elR=36, upL=euler(rx=10, ry=-28), elL=72, hipL=euler(rx=-34, ry=-11), hipR=euler(rx=-8, ry=11), knL=40, knR=30))
    # head: ears with a hollow front, bezel, cobra, falling headdress with stripes
    for s in (1,):
        A = [(13, -24, 203), (17, -22, 224), (20, -19, 246), (21, -16, 266), (20, -14, 280)]; W = [17, 18.5, 15, 8.5, 2.6]; D = [8.4, 7.6, 6.2, 4.4, 2.6]
        ear = loft([[(x + w / 2, y + d / 2, z), (x - w / 2, y + d / 2, z), (x + w / 2 + .6, y - d * .15, z), (x - w / 2 - .6, y - d * .15, z), (x + w * .25, y - d / 2, z), (x - w * .25, y - d / 2, z)] for (x, y, z), w, d in zip(A, W, D)])
        hollow = hull([(9.5, -40, 213), (19.5, -40, 213), (13, -40, 236), (24, -40, 236), (20.5, -40, 264), (9.5, -23.5, 213), (19.5, -23.5, 213), (13, -20.5, 236), (24, -20.5, 236), (20.5, -17.5, 263)])
        k.add("CR", ear - hollow, both=True)
    k.add("CR", tubering((0, -25, HEAD_Z), FRONT, 36, 30.2, 10.5, 12), tubering((0, -35, HEAD_Z), FRONT, 33.6, 23, 2.4, 12))
    k.add("CR", horn([head(33, 0, -36), (0, -44, 214), (0, -41, 224), (0, -47, 231)], [4.4, 4.6, 5.0, 2], 6, .8), hull([(-7, -41.5, 219), (7, -41.5, 219), (0, -40, 212), (0, -40, 229), (-5, -43, 224), (5, -43, 224), (0, -45, 220)]))
    side = [[head(31, 42, y) for y in (-33, -20)] + [head(41, 44, y) for y in (-31, -20)], [(37, -33, 180), (37, -8, 182), (45, -30, 180), (45, -6, 182)], [(41, -32, 155), (41, -2, 156), (50, -29, 155), (50, 0, 156)], [(37, -34, 133), (37, -8, 133), (45, -32, 133), (45, -8, 133)], [(33, -33, 122), (33, -16, 122), (39, -31, 122), (39, -16, 122)]]
    k.add("CR", loft([np.array(q) for q in side]) - loft([np.array(q) for q in side]).translate((-2.0, 2, 0)), both=True)
    for z in np.arange(128, 200, 8.4):
        k.add("CR", (loft([np.array(q) + [.9, 0, 0] for q in side]) ^ block((30, -40, z), (60, 20, z + 3.6), .1)) - loft([np.array(q) for q in side]).translate((-1.4, 0, 0)), both=True)
    k.add("CR", hull([head(30.5, 56, -34), head(30.5, 112, -34), (40, -33, 185), (43, -32, 158), head(30.5, 56, -26), head(30.5, 112, -26), (40, -24, 185), (43, -24, 158)]), both=True)
    # chest: three-step broad collar and open wings with a sun disc
    for r, t, z in ((25, 2.4, 0), (19.5, 4.4, 0), (14, 6.4, 0)):
        a = np.radians(np.linspace(180, 360, 11)); poly = [(r * np.cos(q), r * .98 * np.sin(q)) for q in a]
        k.add("A22", plate(poly, (0, -15.5, 108.5), (0, -1, .12), Z, t, 4, .7) ^ block((-26, -40, 60), (26, 0, 112), .1))
    for i in range(4):
        k.add("A22", ribbon([(4, -18.6 - i * .2, 77 - i * 2.2), (16, -18.2, 80.5 - i * 4), (26 - i * 2.4, -12.5, 88 - i * 7)], [5, 5.4, 3], 6, FRONT, .9), both=True)
    k.add("A22", rod((0, -16, 77), FRONT, 6.6, 7, 20, sink=2), rod((0, -23, 77), FRONT, 4.4, 1.4, 20))
    k.add("A22", hull([(x, y, z) for x in (16, 23) for y, z in ((6, 78), (16, 78), (6, 104), (16, 104))] + [(26, 14, 117), (28, 17, 117), (24, 16, 100)]), both=True)
    # shoulders: stepped, with a wing fan
    for i in range(3):
        k.add("A16", hull([(33, y, z) for y in (-14 + i, 14 - i) for z in (90 - i * 2, 106 + i * 2.2)] + [(45 + i * 3.2, y, z) for y in (-13 + i * 3, 13 - i * 3) for z in (87 + i * 3, 104 + i * 1.6)]))
    for i in range(3):
        k.add("A16", ribbon([(47, -8 + i * 8, 97), (52, -9 + i * 9, 84), (53 - i * 0, -10 + i * 10, 68 + abs(i - 1) * 6)], [8, 9, 5], 2.8, OUT, 1))
    # forearms: ringed cuffs
    for z, g in ((9, 3.2), (15.5, 2.2), (22, 3.2), (28.5, 2.2), (35, 3.2)):
        k.add("A23", k.hug(b, "A23", g, (10, -30, z - 2.4), (60, 30, z + 2.4)))
    k.add("A10", k.hug(b, "A10", 2.6, (10, -30, 58), (60, 30, 64)))
    # kilt
    k.add("A13", plate([(-7, 10), (7, 10), (10.5, -44), (0, -52), (-10.5, -44)], (0, -18, 3), (0, -1, .0), Z, 2.4, 2.6), *[plate([(-1.1, 0), (1.1, 0), (1.5, -42), (-1.5, -42)], (x, -20, 4), t=1.6) for x in (-5, 0, 5)], plate([(-9, 4), (9, 4), (8, -4), (-8, -4)], (0, -20, 9), t=2.6))
    for i, y in enumerate((-10, -2, 6, 14)):
        k.add("A03", ribbon([(29, y * .8, 12), (34.5, y, -8), (38, y * 1.25, -31 + abs(i - 1.5) * 4)], [7, 8.6, 9.6], 3.4, OUT, 1.0))
    k.add("A03", block((27, -11, 7), (34, 14, 14), 1.5))
    # legs
    k.add("A18", k.hug(b, "A18", 1.8, (14, -30, -64), (26, 0, -18)), k.hug(b, "A18", 2.6, (5, -30, -66), (40, 30, -61)))
    k.add("A12", k.hug(b, "A12", 3.2, (15, -30, -138), (25, 2, -80)), *[k.hug(b, "A12", 2.4, (5, -30, z - 2.4), (40, 30, z + 2.4)) for z in (-138, -131, -88)])
    k.add("A07", hull([(12, -11, -67), (28, -11, -67), (12, -11, -83), (28, -11, -83), (20, -22, -75)]))
    # feet: a stepped pyramid behind, a paw in front
    for i in range(4):
        g = i * 2.6; k.add("A05", block((4 + g, -24, FLOOR + i * 5), (40 - g, 30 - g * 1.5, FLOOR + i * 5 + 5.2), .5))
    k.add("A00", block((4, -40, FLOOR), (40, -18, FLOOR + 5.2), .5))
    for x in (9, 17.6, 26.4, 35):
        y = -52 if 10 < x < 30 else -47
        k.add("A00", hull([(x - 4.2, -24, FLOOR), (x + 4.2, -24, FLOOR), (x - 4, y + 5, FLOOR), (x + 4, y + 5, FLOOR), (x, y - 3, FLOOR + 1), (x - 3, -24, FLOOR + 15), (x + 3, -24, FLOOR + 15), (x - 2.6, y + 6, FLOOR + 10), (x + 2.6, y + 6, FLOOR + 10)]))
    k.hold("L", "ankh", up=(.06, .04, 1), floor=True)
    return k
