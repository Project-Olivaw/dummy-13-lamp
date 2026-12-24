"""RONIN: cyberpunk samurai. Crescent blades, layered shoulder and hip lames, split-toe boots."""
from forge import *


def make(b):
    k = Kit("ronin", "RONIN", "cyberpunk samurai", dict(main="red", accent="ice blue", third="white", heat="red", gold="white", shaft="black", gear="ice blue"),
            dict(CR="accent", A07="accent", A13="accent", A00="accent", A02="accent", A14="frame", A10="frame", A18="frame", A20="frame"),
            dict(upR=euler(rx=-52, ry=22), elR=50, upL=euler(rx=12, ry=-30), elL=55, hipL=euler(rx=-34, ry=-15), hipR=euler(rx=-18, ry=13), knL=52, knR=44))
    # head: brow, two crescent blades, side guards and three layers of neck guard, all on the ring
    k.add("CR", plate([(-23, 0), (-17, 13), (-5, 17), (0, 22), (5, 17), (17, 13), (23, 0), (0, 5)], head(25, 0, -33.5), t=2.6, sink=2))
    k.add("CR", plate(ngon(6.5, 6, 30), head(39, 0, -36), t=2.6, sink=2))
    k.add("CR", ribbon([head(33, 14, -30), (21, -31, 217), (36, -29, 231), (47, -26, 250), (47, -23, 270), (41, -21, 284)], [15, 13, 12, 10.5, 7.5, 3], 3.2, FRONT, 1.6), both=True)
    k.add("CR", ribbon([(27, -31, 210), (43, -29, 215), (55, -27, 226), (61, -25, 240)], [8, 7, 5.5, 2.6], 3, FRONT, 1.2), both=True)
    k.add("CR", hull([head(30.5, 58, -34), head(30.5, 98, -34), head(41, 62, -32), head(43, 88, -32), head(30.5, 58, -29), head(30.5, 98, -29), head(45, 64, -27), head(47, 86, -27)]), both=True)
    for i, (r, a, b1, y) in enumerate(((38, 68, 110, -4), (41.5, 68, 106, 14))):
        c = [head(r + q, a + (b1 - a) * t, yy) for t in (0, 1) for q, yy in ((0, -30), (2.4, -30), (0 + i, y), (2.4 + i, y))]
        k.add("CR", hull([p for p in c]), both=True)
    # chest: chevron lames and a hexagon core
    for z, g in ((99, 1.5), (89, 2.6), (79, 1.6), (69, 2.4)):
        k.add("A22", k.hug(b, "A22", g, (-30, -30, z - 4.2), (30, 3, z + 4.2)))
    k.add("A22", plate([(0, -13), (15, 4), (15, 11), (0, -4), (-15, 11), (-15, 4)], (0, -17, 91), t=5.2, sink=5), plate(ngon(6, 6, 30), (0, -17, 93), t=7.4, sink=5))
    k.add("A22", horn([(17, 10, 104), (25, 15, 113), (30, 20, 126)], [5, 4, 1.6], 4), both=True)
    # shoulders: four falling lames
    for i in range(4):
        z, x = 106 - i * 11, 42.5 + i * 2.6
        k.add("A16", hull([(x - 5, y, z) for y in (-14, 14)] + [(x, y, z + 1) for y in (-13, 13)] + [(x + 5.5, y, z - 13) for y in (-16.5, 16.5)] + [(x + 2.2, y, z - 13) for y in (-16.5, 16.5)] + [(x + 6.5, 0, z - 14)]))
    k.add("A16", block((36, -7, 62), (47, 7, 104)), hull([(33, -12, 103), (33, 12, 103), (45, -14, 103), (45, 14, 103), (38, -8, 109), (38, 8, 109), (47, 0, 111)]))
    # hips: three hanging lames outside each thigh
    for i in range(3):
        z, x = 10 - i * 13, 30.5 + i * 2.2
        k.add("A03", hull([(x - 3, y, z) for y in (-12, 14)] + [(x + 1, y, z) for y in (-12, 14)] + [(x + 5, y, z - 15) for y in (-15, 17)] + [(x + 1.8, y, z - 15) for y in (-15, 17)]))
    k.add("A03", block((29, -5, -32), (36, 7, 8)))
    k.add("A13", plate([(-8, 9), (8, 9), (10, -5), (0, -26), (-10, -5)], (0, -18, 2), t=2.4, sink=3), plate([(0, 6), (5, 0), (0, -14), (-5, 0)], (0, -20, 0), t=2.4))
    # legs
    for x0, x1, g in ((9, 15, 1.4), (16.6, 23.4, 2.6), (25, 31, 1.4)):
        k.add("A18", k.hug(b, "A18", g, (x0, -30, -64), (x1, 0, -16)))
    for x0, x1, g, z in ((8, 13.4, 2.0, -88), (15, 25, 3.6, -80), (26.6, 32, 2.0, -88)):
        k.add("A12", k.hug(b, "A12", g, (x0, -30, -141), (x1, 2, z)))
    k.add("A12", ribbon([(33, 6, -84), (37, 14, -96), (38, 22, -92)], [16, 12, 2.6], 3, OUT))
    k.add("A07", hull([(14, -12, -66), (26, -12, -66), (13, -12, -80), (27, -12, -80), (20, -12, -62), (20, -12, -90), (20, -23, -70), (17, -19, -78), (23, -19, -78)]))
    # forearm: splints and a blade
    k.add("A23", k.hug(b, "A23", 2.4, (24, -30, 9), (41, -2, 36)), ribbon([(43, 0, 8), (47, 3, 26), (51, 9, 46), (53, 15, 60)], [12, 13, 10, 2.6], 3, OUT, 1.2))
    k.add("A10", k.hug(b, "A10", 2.0, (30, -30, 57), (60, 30, 66)))
    # split-toe boots
    k.add("A05", hull([(5, -24, FLOOR), (37, -24, FLOOR), (6, 24, FLOOR), (35, 24, FLOOR), (7, -24, FLOOR + 6), (35, -24, FLOOR + 6), (9, 21, FLOOR + 8), (32, 21, FLOOR + 8)]))
    k.add("A05", hull([(33, -14, FLOOR + 4), (33, 12, FLOOR + 4), (39, -8, FLOOR), (39, 10, FLOOR), (30, -4, -152), (30, 8, -152)]), hull([(12, 14, FLOOR), (28, 14, FLOOR), (15, 32, FLOOR), (25, 32, FLOOR), (15, 14, -150), (25, 14, -150), (20, 30, FLOOR + 9)]))
    for x0, x1, y in ((5.5, 15.5, -54), (17.5, 37, -50)):
        w = x1 - x0
        k.add("A00", hull([(x0, -20, FLOOR), (x1, -20, FLOOR), (x0 + 1, y + 5, FLOOR), (x1 - 1, y + 5, FLOOR), (x0 + w * .3, y, FLOOR), (x1 - w * .3, y, FLOOR), (x0 + 1, -24, FLOOR + 14), (x1 - 2, -24, FLOOR + 14), (x0 + 2, y + 9, FLOOR + 9), (x1 - 2, y + 9, FLOOR + 9)]))
    k.hold("R", "katana", up=(-.3, -.25, .92), slide=0)
    return k
