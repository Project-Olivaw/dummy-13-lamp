"""NAUTILUS: deep-sea diver. Bolted porthole, side windows, riveted plates and lead boots."""
from forge import *


def make(b):
    k = Kit("nautilus", "NAUTILUS", "deep-sea steampunk", dict(main="brown", accent="yellow", third="yellow", heat="black", gold="yellow", shaft="brown", gear="yellow"),
            dict(CR="accent", A16="accent", A07="accent", A13="accent", A23="accent", A14="frame", A10="frame", A00="accent", A20="frame"),
            dict(upR=euler(rx=-28, ry=34), elR=62, upL=euler(rx=14, ry=-34), elL=62, hipL=euler(rx=-26, ry=-13), hipR=euler(rx=-26, ry=13), knL=48, knR=48))
    # head: flange, ten bolts, hinge, clamps, side windows, top window, carrying handle
    k.add("CR", tubering((0, -26, HEAD_Z), FRONT, 41, 30.2, 5, 40), tubering((0, -31, HEAD_Z), FRONT, 37, 23, 6.5, 40))
    for i in range(10):
        p = head(37.8, i * 36 + 18, -31); k.add("CR", rod(p, FRONT, 3.0, 4.2, 6, sink=3), rod(p + [0, -4.2, 0], FRONT, 1.7, 1.8, 10, 1.2))
    k.add("CR", block((-47, -37, 162), (-37, -25, 184), 1.6), *[rod((-46, -31, z), UP, 4.4, 7.5, 12) for z in (159, 169, 179)])
    for a in (62, 118):
        p = head(42, a, -31); k.add("CR", ribbon([head(36, a, -31), head(43, a, -31), head(50, a, -33)], [7, 6, 4.5], 5, FRONT), ribbon([head(47, a, -36) + [0, 0, 7], head(47, a, -36) - [0, 0, 7]], [5, 5], 3.4, FRONT))
    side = np.array([42., 4, HEAD_Z + 3])
    k.add("CR", tubering(side - [2, 0, 0], OUT, 14, 9.4, 4.4, 24), tubering(side + [2, 0, 0], OUT, 12.4, 8.4, 3.5, 24), *[rivet(side + [3, 11 * np.cos(t), 11 * np.sin(t)], OUT, 1.5) for t in np.arange(8) * np.pi / 4 + .39], both=True)
    k.add("CR", *[ribbon([head(38.5, a, -28), side + [0, -8, dz], side + [0, -4, dz]], [9, 8, 8], 4, OUT) for a, dz in ((72, 9), (102, -9))], both=True)
    k.add("CR", *[rod(side + [1, y, -10], UP, 1.3, 20, 8) for y in (-4, 4)], both=True)
    k.add("CR", horn([head(38, -24, -28), (-17, -14, 220), (-9, -6, 228), (9, -6, 228), (17, -14, 220), head(38, 24, -28)], [3.4, 2.8, 2.8, 2.8, 2.8, 3.4], 8))
    # corselet: collar flange with bolts, riveted breastplate, two gauges, air tanks
    k.add("A22", k.hug(b, "A22", 2.4, (-30, -30, 62), (30, 4, 107)))
    k.add("A22", hull([(24 * np.cos(t), 17 * np.sin(t) - 3, z) for t in np.arange(16) * np.pi / 8 for z in (102, 106)]))
    k.add("A22", *[rod((21.4 * np.cos(t), 14.6 * np.sin(t) - 3, 106), UP, 2.3, 2.6, 6, sink=2) for t in np.radians((-160, -130, -100, -80, -50, -20))])
    k.add("A22", *[rivet((x, -19.0, z), FRONT) for x in (-16, -8, 0, 8, 16) for z in (98.5,)], *[rivet((s * 17, -18.6, z), FRONT) for s in (-1, 1) for z in (90, 82, 74)])
    k.add("A22", rod((7, -17, 85), FRONT, 8, 6, 20, sink=3) - rod((7, -21.6, 85), FRONT, 6.2, 5, 20), rod((-9, -17, 88), FRONT, 5.6, 5, 16, sink=3) - rod((-9, -20.8, 88), FRONT, 4, 5, 16), rod((-9, -17, 74), FRONT, 4.2, 8, 6, sink=3))
    k.add("A22", ribbon([(7, -22, 84), (10.4, -22, 88.6)], [1.6, 1.2], 2.6, FRONT))
    k.add("A22", horn([(17, 9, 90), (22, 15, 90), (31, 22, 90)], [5.5, 5, 5], 8), rod((32, 25, 70), UP, 9, 36, 16), ball((32, 25, 106), 9, 16), ball((32, 25, 70), 9, 16), rod((32, 25, 112), UP, 3, 7, 8), tubering((32, 25, 76), UP, 10.2, 8, 4, 16), tubering((32, 25, 98), UP, 10.2, 8, 4, 16), both=True)
    # arms
    k.add("A16", ball((36, 0, 95), 16.5, 16) ^ block((33, -20, 84), (60, 20, 120), .1), *[tubering((x, 0, 95), OUT, r, r - 4, 2.6, 20) ^ block((30, -30, 84), (60, 30, 130), .1) for x, r in ((37.5, 17.6), (45, 14.4))])
    k.add("A16", *[rivet(np.array([36, 0, 95]) + 16.3 * unit(d), d, 1.8) for d in ((1, 0, .2), (.8, -.8, .7), (.8, .8, .7), (.8, 0, 1.1))])
    k.add("A23", hull([(32.5 + r * np.cos(t), 1 + r * np.sin(t), z) for t in np.arange(12) * np.pi / 6 for r, z in ((14.5, 6), (12, 20))]), *[k.hug(b, "A23", 2.2, (20, -30, z), (50, 30, z + 5)) for z in (24, 33)])
    k.add("A23", *[rivet((32.5 + 13.4 * np.cos(t), 1 + 13.4 * np.sin(t), 12), (np.cos(t), np.sin(t), .2), 1.6) for t in np.arange(12) * np.pi / 6 + .26])
    k.add("A10", k.hug(b, "A10", 2.4, (20, -30, 56), (60, 30, 61)), k.hug(b, "A10", 2.4, (20, -30, 66), (60, 30, 71)))
    # weight belt
    k.add("A13", block((-9, -25, -3), (9, -16, 11), 2), rivet((-5.5, -25, 4), FRONT, 2), rivet((5.5, -25, 4), FRONT, 2))
    k.add("A20", *[block((s * 24 - 7, y - 6, 3), (s * 24 + 7, y + 6, 17), 2) for s in (-1, 1) for y in (-3, 14)])
    k.add("A03", hull([(33, 11 * np.cos(t), -3 + 13 * np.sin(t)) for t in np.arange(8) * np.pi / 4] + [(29, 13 * np.cos(t), -3 + 15 * np.sin(t)) for t in np.arange(8) * np.pi / 4]), *[rivet((33, 8 * np.cos(t), -3 + 9.5 * np.sin(t)), OUT) for t in np.arange(6) * np.pi / 3])
    # legs: strapped gaiters
    for z in (-26, -40, -54):
        k.add("A18", k.hug(b, "A18", 2.2, (5, -30, z - 3.5), (40, 30, z + 3.5)), block((16, -20, z - 4.6), (24, -12, z + 4.6), 1))
    k.add("A12", k.hug(b, "A12", 3.4, (5, -30, -141), (40, 30, -128)))
    for z in (-90, -103, -116):
        k.add("A12", k.hug(b, "A12", 2.2, (5, -30, z - 3.5), (40, 30, z + 3.5)), block((28, -9, z - 4.6), (36, -1, z + 4.6), 1))
    k.add("A07", rod((20, -10, -75), FRONT, 9.5, 5, 16, 8, sink=1), *[rivet((20 + 6 * np.cos(t), -15, -75 + 6 * np.sin(t)), FRONT, 1.4, 1.2) for t in np.arange(6) * np.pi / 3], rod((20, -14, -75), FRONT, 2.6, 4, 6))
    # lead boots
    o = [(4, -23), (39, -23), (43, -10), (43, 16), (35, 32), (9, 32), (4, 20)]
    k.add("A05", hull([(x, y, FLOOR + z) for x, y in o for z in (0, 8)]), hull([(7, 26, FLOOR + 8), (35, 26, FLOOR + 8), (38, 10, FLOOR + 8), (38, -8, FLOOR + 8), (11, 17, -150), (29, 17, -150), (32, 4, -150)]))
    k.add("A05", *[rivet((43, y, FLOOR + 4.2), OUT, 1.8) for y in (-6, 3, 12)], *[rivet((x, 32, FLOOR + 4.2), BACK, 1.8) for x in (13, 22, 31)])
    t = np.radians(np.linspace(180, 360, 9)); toe = [(21.5 + 17.5 * np.cos(q), -30 + 25 * np.sin(q)) for q in t]
    k.add("A00", hull([(x, y, FLOOR + z) for x, y in toe + [(4, -18), (39, -18)] for z in (0, 8)]), hull([(21.5 + (x - 21.5) * .88, -30 + (y + 30) * .88, FLOOR + 7) for x, y in toe] + [(7, -20, FLOOR + 8), (36, -20, FLOOR + 8)] + [(21.5 + (x - 21.5) * .6, -30 + (y + 30) * .5, FLOOR + 19) for x, y in toe]))
    k.add("A00", *[rivet((21.5 + 17.5 * np.cos(q), -30 + 25 * np.sin(q), FLOOR + 4.2), (np.cos(q) * 1.3, np.sin(q), 0), 1.8) for q in np.radians((205, 235, 270, 305, 335))])
    k.hold("R", "trident", up=(-.06, .04, 1), floor=True)
    return k
