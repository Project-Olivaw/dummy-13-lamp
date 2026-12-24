"""CATHEDRAL: gothic war-priest. A rose window round the light, vaulted shoulders, organ pipes, a hammer that is a third foot."""
from forge import *

ARCH = [(-1, -1), (1, -1), (1, .15), (.8, .55), (.45, .9), (0, 1.25), (-.45, .9), (-.8, .55), (-1, .15)]
arch = lambda w, h: [(x * w, z * h) for x, z in ARCH]


def make(b):
    k = Kit("cathedral", "CATHEDRAL", "gothic war-priest", dict(main="red", accent="yellow", third="white", frame="white", heat="black", gold="yellow", shaft="black", gear="red", field="white"),
            dict(CR="accent", A07="accent", A13="third", A14="third", A10="third", A02="accent"),
            dict(chest=euler(rx=13), upR=euler(rx=-14, ry=30), elR=70, upL=euler(rx=6, ry=-34), elL=78, swL=16, hipL=euler(rx=-22, ry=-15), hipR=euler(rx=-20, ry=15), knL=34, knR=36, anL=euler(rz=16), anR=euler(rz=-16)))
    k.skip = (10,)
    # rose window: a ring of small rings, an outer hoop, finials. Flat behind, so it prints lying down
    y, t = -27, 5.6
    hoop = tubering((0, y, HEAD_Z), FRONT, 53, 48.4, t, 64)
    roses = [tubering(head(41.3, a, y), FRONT, 8.6, 5.6, t - 1.2, 16) for a in range(-96, 97, 24)]
    beads = [rod(head(41.3, a, y), FRONT, 2.1, t, 8, 1.2) for a in range(-84, 85, 24)]
    k.add("CR", hoop ^ hull([(x, yy, z) for x in (-80, 80) for yy in (-60, 0) for z in (HEAD_Z - 12, 260)]), *roses, *beads)
    k.add("CR", *[hull([head(33, a + d, yy) for d in (-3, 3) for yy in (y, y - t)] + [head(50, a + d, yy) for d in (-1.2, 1.2) for yy in (y, y - t)]) for a in range(-108, 109, 24)])
    for a, l, w in ((0, 34, 7), (24, 16, 5), (-24, 16, 5), (48, 21, 5.5), (-48, 21, 5.5), (72, 14, 4.5), (-72, 14, 4.5), (96, 10, 4), (-96, 10, 4)):
        r = head(1, a, 0) - [0, 0, HEAD_Z]; m = [0, y - t / 2, 0]
        k.add("CR", blade([head(51, a, 0) + m, head(51 + l * .42, a, 0) + m, head(51 + l * .5, a, 0) + m, head(51 + l, a, 0) + m], [w, w * .7, w * 1.5, 1], t, FRONT))
    # chest: a barrel of plate, a gorget that rises behind the neck, a window in the middle
    k.add("A22", k.hug(b, "A22", 4.5, (-30, -40, 64), (30, 4, 108)))
    k.add("A22", hull([(x, -16, z) for x, z in ((-27, 84), (27, 84), (-27, 105), (27, 105))] + [(x, yy, z) for x, yy, z in ((-22, -28, 88), (22, -28, 88), (-20, -26, 102), (20, -26, 102), (-14, -30, 90), (14, -30, 90))]))
    for z, w in ((79, 21), (70.5, 18)):
        k.add("A22", hull([(x, yy, zz) for x in (-w, w) for yy, zz in ((-16, z - 3.6), (-16, z + 3.6), (-26, z - 1.6), (-25, z + 3))]))
    ga = np.radians(np.linspace(-150, 150, 11)); gp = [(21 * np.sin(a), 1 + 19 * np.cos(a), 116 + 9 * np.cos(a)) for a in ga]
    k.add("A22", *[hull([(x * f, 1 + (yy - 1) * f, z) for x, yy, h in (p, q) for f, z in ((1, 104), (1.12, h), (1, h + 1.5), (.86, h), (.86, 104))]) for p, q in zip(gp, gp[1:])])
    k.add("A22", plate(arch(9.5, 11), (0, -27, 95), t=5, sink=6, bevel=1))
    k.trim("A22", "gold", plate(arch(7, 8.4), (0, -31.2, 95), t=8, sink=1.6, bevel=0))
    # organ pipes outside the joint box, held by a flying buttress
    k.add("A22", hull([(x, yy, z) for x in (16, 23) for yy in (2, 8) for z in (90, 104)] + [(x, yy, z) for x in (24, 28) for yy in (39, 43) for z in (84, 94)]), hull([(x, yy, z) for x in (25, 46) for yy in (40, 44) for z in (84, 91)]), both=True)
    for x, yy, z0, z1 in ((29.5, 41, 62, 150), (41.5, 43, 70, 134), (53, 43, 78, 119)):
        pipe = rod((x, yy, z0), UP, 5.8, z1 - z0, 8) + rod((x, yy, z0), DOWN, 5.8, 7, 8, 1.5) + rod((x, yy, z1 - 9), UP, 6.8, 9, 8)
        k.add("A22", pipe - rod((x, yy, z1 - 10), UP, 4, 20, 8), both=True)
        k.trim("A22", "gold", tubering((x, yy, z1 - 9), UP, 9, 4.9, 20, 16), both=True)
    k.add("A22", block((42, 40, 86), (53, 44, 91), .6), both=True)
    # shoulders: vaults, centred on the joint, so they turn in their own shape
    c = np.array([35.5, 0, 96]); vault = lambda r: Man.sphere(r, 20).scale((.96, 1, 1)).translate(tuple(c)); keep = hull([(x, yy, z) for x in (30.5, 90) for yy in (-50, 50) for z in (74, 150)])
    k.add("A16", (vault(33) ^ keep) - (Man.sphere(26, 16).translate(tuple(c)) ^ hull([(x, yy, z) for x in (0, 90) for yy in (-50, 50) for z in (60, 86)])))
    k.add("A16", (vault(34.4) - vault(30)) ^ hull([(x, yy, z) for x in (30.5, 90) for yy in (-50, 50) for z in (74, 82.5)]), (vault(34.4) - vault(30)) ^ hull([(x, yy, z) for x in (30.5, 36.5) for yy in (-50, 50) for z in (74, 150)]))
    k.trim("A16", "gold", hull([(x, yy, z) for x in (30, 90) for yy in (-50, 50) for z in (70, 82.4)]) - vault(31.4), hull([(x, yy, z) for x in (30, 36.4) for yy in (-50, 50) for z in (82.2, 150)]) - vault(31.4))
    k.add("A16", plate(arch(8.5, 10), (64.6, 0, 99), OUT, t=4.6, sink=6)); k.cut("A16", plate(arch(4, 6), (64.6, 0, 98.4), OUT, t=9, sink=-2.4, bevel=0))
    # arms: long gauntlets
    k.add("A23", k.hug(b, "A23", 3.6, (20, -30, 8), (52, 20, 40)), hull([(x, yy, z) for x, yy in ((21, -11), (44, -11), (47, 0), (44, 14), (21, 12)) for z in (7, 12)] + [(x, yy, 24) for x, yy in ((23, -9), (42, -9), (44, 1), (42, 13), (23, 11))]))
    k.trim("A23", "gold", hull([(x, yy, z) for x in (10, 60) for yy in (-30, 30) for z in (0, 12)]) - hull([(x, yy, z) for x, yy in ((22.6, -9.4), (42.4, -9.4), (45.2, 0), (42.4, 12.4), (22.6, 10.4)) for z in (0, 20)]))
    # tabard, tassets
    k.add("A13", hull([(x, yy, z) for x in (-8.5, 8.5) for yy, z in ((-14, 8), (-20.5, 7), (-22.5, -10), (-19.5, -10))]), hull([(x, yy, z) for x, z in ((-8.5, -9), (8.5, -9), (-10, -70), (10, -70), (0, -82)) for yy in (-22.5, -19.5)]))
    k.add("A13", plate(arch(6, 9), (0, -22, -48), t=1.6, sink=1.5, bevel=.5), plate([(-10, 0), (10, 0), (0, -11)], (0, -22, -69), t=1.2, sink=1, bevel=.4))
    k.trim("A13", "main", plate(arch(4.4, 7), (0, -22, -48), t=5, sink=.8, bevel=0))
    for i in range(3):
        z, x = 14 - i * 14, 31 + i * 2.4
        k.add("A03", hull([(x - 4, yy, z) for yy in (-15, 16)] + [(x + 2.6, yy, z) for yy in (-13, 14)] + [(x + 6, yy, z - 16) for yy in (-18, 19)] + [(x, yy, z - 16) for yy in (-18, 19)] + [(x + 7.4, 0, z - 18)]))
    # legs: thigh plate, a pointed knee, greaves that open like bells
    k.add("A18", k.hug(b, "A18", 3.4, (4, -30, -60), (38, 4, -20)), hull([(x, yy, z) for x, z in ((12, -24), (28, -24), (10, -54), (30, -54)) for yy in (-12, -19)] + [(20, -23, -30), (20, -23, -50)]))
    k.add("A07", plate(arch(10.5, 11), (20, -13, -76), t=5, sink=3, bevel=1.4), plate(arch(5.5, 6.6), (20, -17.4, -76), t=3, sink=1, bevel=1.2))
    bell = lambda g: hull([(20 + (x - 20) * s * g, yy * s * g, z) for s, z in ((.86, -86), (1, -112), (1.36, -139), (1.36, -145)) for x, yy in ((8, -8), (13, -16), (27, -16), (32, -8), (32, 8), (27, 15), (13, 15), (8, 8))])
    k.add("A12", bell(1.0), hull([(20 + dx, yy, z) for dx in (-3, 3) for yy, z in ((-12, -88), (-17, -90), (-26, -143), (-14, -143))]))
    k.trim("A12", "gold", hull([(x, yy, z) for x in (-20, 60) for yy in (-50, 50) for z in (-150, -136.5)]) - bell(.90))
    # boots: long, wide, heavy, on the floor
    k.add("A05", hull([(x, yy, FLOOR + z) for x, yy in ((2, -24), (42, -24), (45, -8), (45, 22), (38, 36), (8, 36), (2, 24)) for z in (0, 8)] + [(x, yy, FLOOR + 20) for x, yy in ((8, -18), (36, -18), (38, 16), (30, 26), (12, 26), (7, 14))]))
    k.add("A00", hull([(x, yy, FLOOR + z) for x, yy in ((1, -18), (43, -18), (44, -40), (34, -62), (12, -62), (2, -42)) for z in (0, 7)] + [(x, yy, FLOOR + 18) for x, yy in ((7, -20), (37, -20), (33, -38), (12, -38))]))
    k.trim("A00", "gold", hull([(x, yy, FLOOR + z) for x in (-10, 60) for yy, z in ((-80, -1), (-80, 30), (-47, -1), (-41, 30))]) - hull([(x, yy, FLOOR + z) for x, yy, z in ((5, -18, -9), (39, -18, -9), (40, -40, -9), (32, -57.5, -9), (14, -57.5, -9), (5, -41, -9), (5, -18, 5.5), (39, -18, 5.5), (40, -40, 5.5), (32, -57.5, 5.5), (14, -57.5, 5.5), (5, -41, 5.5), (9, -20, 15.6), (35, -20, 15.6), (31, -37, 15.6), (14, -37, 15.6))]))
    for x in (9, 18, 27, 36):
        k.add("A05", rod((x, 26, FLOOR + 12), (0, .6, .5), 2.4, 4, 8, 1.4, sink=3))
    k.hold("R", "hammer", up=(-.10, .03, 1), floor=True)
    k.hold("L", "aegis", up=(.05, .10, 1))
    k.air = .3
    return k
