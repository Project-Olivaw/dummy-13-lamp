"""HALCYON: orbital walker. Sun visor, ear pods, thrusters and wide moon boots."""
from forge import *


def nozzle(at, d, r):
    return rod(at, d, r * .72, 7, 12, r, sink=4) - rod(np.asarray(at, float) + unit(d) * 1.5, d, r * .5, 7, 12, r * .8)


def make(b):
    k = Kit("halcyon", "HALCYON", "orbital science fiction", dict(main="white", accent="orange", third="ice blue", heat="white", gold="white", shaft="white", gear="orange"),
            dict(A07="accent", A13="accent", A03="accent", A02="accent", A10="accent", A14="frame"),
            dict(upR=euler(rx=-70, ry=10), elR=28, upL=euler(rx=14, ry=-30), elL=72, hipL=euler(rx=-28, ry=-13), hipR=euler(rx=-22, ry=13), knL=44, knR=46))
    # head: a faceted visor in front of the ring, ear pods, an aerial, a crest
    n = 9; A = np.linspace(-92, 92, n)
    for a0, a1 in zip(A, A[1:]):
        reach = lambda a: -40 - 20 * np.cos(np.radians(a)) ** 2
        k.add("CR", hull([head(r, a, y) for a in (a0, a1) for r, y in ((30.5, -26), (36.5, -26), (33.5, -36), (38, -34), (37.5 + .10 * -reach(a), reach(a)), (39.7 + .10 * -reach(a), reach(a)))]))
    k.add("CR", hull([head(36, -13, -24), head(36, 13, -24), head(42, -9, -26), head(42, 9, -26), head(44, -7, -50), head(44, 7, -50), head(41, -11, -52), head(41, 11, -52)]))
    k.add("CR", block((-4, -26, 212), (4, 14, 219), 2), hull([(-3, 4, 217), (3, 4, 217), (-3, 15, 217), (3, 15, 217), (-1.4, 15, 229), (1.4, 15, 229), (-1.4, 19, 229), (1.4, 19, 229)]))
    pod = head(37, 90, -14)
    k.add("CR", rod(pod - [2, 0, 0], OUT, 12, 5.5, 8), rod(pod + [3, 0, 0], OUT, 9, 4, 8, 7), block((32, -31, 164), (41, -12, 182), 2), both=True)
    k.add("CR", ribbon([(43, -12, 176), (45, 2, 196), (46, 14, 224), (46, 20, 244)], [9, 7, 5, 3], 3.2, OUT, .8))
    # chest: life support
    k.add("A22", k.hug(b, "A22", 3.0, (-30, -30, 86), (30, 2, 106)), k.hug(b, "A22", 2.0, (-30, -30, 63), (30, 2, 82)))
    k.add("A22", hull([(x, y, z) for x, z in ((-15, 78), (15, 78), (-17, 98), (17, 98)) for y in (-14, -21)] + [(x, -25.5, z) for x, z in ((-12, 81), (12, 81), (-13, 95), (13, 95))]))
    k.cut("A22", *[block((-9, -40, z), (3, -23.8, z + 1.8), .1) for z in (83.5, 87.2, 90.9)], tubering((8, -40, 88.5), BACK, 4.4, 3, 16.6))
    k.add("A22", hull([(x, y, z) for x in (8, 21) for y in (-12, 8) for z in (100, 108)] + [(x, y, 114) for x in (12, 20) for y in (-8, 4)]), both=True)
    # twin thrusters outside the joint box
    k.add("A22", horn([(17, 9, 92), (22, 15, 94), (30, 21, 95)], [5.5, 5, 5], 6), rod((32, 24, 82), UP, 8.5, 26, 8), rod((32, 24, 108), UP, 8.5, 7, 8, 4), nozzle((32, 24, 82), DOWN, 8), both=True)
    k.add("A22", hull([(38, 20, 88), (38, 28, 88), (38, 20, 106), (38, 28, 106), (52, 27, 118), (52, 30, 118), (52, 27, 106), (52, 30, 106)]), both=True)
    # arms
    dome = [(34, y, z) for y, z in ((-13, 108), (13, 108), (-15, 88), (15, 88))] + [(47, y, z) for y, z in ((-12, 107), (12, 107), (-15, 95), (15, 95), (-12, 84), (12, 84))] + [(52, y, z) for y, z in ((-6, 102), (6, 102), (-8, 95), (8, 95), (-6, 88), (6, 88))] + [(40, -8, 112), (40, 8, 112)]
    k.add("A16", hull(dome)); k.cut("A16", block((30, -20, 90.6), (60, 20, 92.4), .1), block((50.6, -2, 86), (60, 2, 104), .1))
    k.add("A23", k.hug(b, "A23", 3.4, (20, -30, 8), (50, 4, 20)), hull([(26, -8, 22), (38, -8, 22), (26, -8, 42), (38, -8, 42), (28, -15, 25), (36, -15, 25), (28, -12, 41), (36, -12, 41)]), k.hug(b, "A23", 2.6, (38, -12, 8), (50, 12, 38)))
    # legs: side tanks, calf thrusters
    k.add("A18", k.hug(b, "A18", 2.4, (8, -30, -60), (32, 0, -44)), k.hug(b, "A18", 2.4, (8, -30, -40), (32, 0, -18)), rod((33, 0, -58), UP, 6.5, 32, 8, sink=0), rod((33, 0, -26), UP, 6.5, 5, 8, 3.5), rod((33, 0, -63), UP, 3.5, 5, 8, 6.5))
    k.add("A12", k.hug(b, "A12", 3.2, (8, -30, -136), (32, 4, -116)), k.hug(b, "A12", 3.2, (8, -30, -112), (32, 4, -84)), hull([(x, y, z) for x in (11, 29) for y, z in ((10, -84), (18, -88), (19, -108), (10, -112))]), nozzle((15, 14, -110), DOWN, 5), nozzle((25, 14, -110), DOWN, 5))
    k.add("A07", hull([(13, -11, -66), (27, -11, -66), (12, -11, -84), (28, -11, -84), (16, -19, -69), (24, -19, -69), (16, -19, -81), (24, -19, -81)]))
    k.add("A13", plate(ngon(9, 8, 22.5), (0, -18, 3), t=3, sink=3), plate(ngon(5.5, 8, 22.5), (0, -21, 3), t=2.2))
    k.add("A03", rod((30, 1, 0), OUT, 11, 6, 8, 8.5, sink=3))
    # moon boots: three stacked soles
    for i, (g, z0, z1) in enumerate(((0, 0, 6), (-2.6, 6, 8), (-.6, 8, 15))):
        o = [(6, -23), (36, -23), (41, -12), (41, 14), (33, 28), (10, 28), (4, 14), (4, -12)]; c = np.array([22, 0.])
        k.add("A05", hull([(*(c + (np.array(p) - c) * (1 + g / 20)), FLOOR + z) for p in o for z in (z0, z1 + .01)]))
        o = [(5, -18), (38, -18), (40, -36), (32, -50), (13, -50), (5, -36)]; c = np.array([22, -28.])
        k.add("A00", hull([(*(c + (np.array(p) - c) * (1 + g / 20)), FLOOR + z) for p in o for z in (z0, z1 + .01)]))
    k.add("A05", hull([(8, 24, FLOOR + 13), (34, 24, FLOOR + 13), (38, 8, FLOOR + 13), (38, -8, FLOOR + 13), (30, 14, -150), (12, 14, -150), (32, 6, -152)]))
    k.add("A00", hull([(7, -22, FLOOR + 14), (36, -22, FLOOR + 14), (11, -45, FLOOR + 14), (31, -45, FLOOR + 14), (12, -24, FLOOR + 24), (30, -24, FLOOR + 24), (15, -36, FLOOR + 21), (27, -36, FLOOR + 21)]))
    k.hold("L", "flag", up=(.06, .04, 1), floor=True)
    return k
