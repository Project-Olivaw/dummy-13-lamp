"""Shapes for the armour kits, and the step that fuses them to the figure's own clip-on armour.

Everything is drawn on the straight, standing figure (lamp_fig.REST): mm, +X the figure's left, -Y front, Z up,
hips at the origin, floor at z = -173.6, middle of the light at z = 172.9. A limb is drawn once, on the left.
A shape only ever ADDS to the outside of an original part. It is then cut back wherever it would touch
a neighbour in any of the poses in ROM, so clips and joints stay as they were.
"""
import os
import sys

import manifold3d as m3
import numpy as np
import trimesh

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "docs", "manual", "tools"))
from lamp_fig import LAMP, REST, euler, figure  # noqa: E402

CAD = os.path.join(HERE, "..", "cad")
Man = m3.Manifold
FLOOR, HEAD_Z = -173.6, 172.9
X, Y, Z = np.eye(3)
FRONT, BACK, OUT, UP, DOWN = -Y, Y, X, Z, -Z
PAIR = {"A00": "A01", "A03": "A08", "A05": "A06", "A07": "A09", "A10": "A11", "A12": "A15", "A16": "A17", "A18": "A19", "A23": "A24"}
# the frame part inside each armour part, and the way it travels when the armour goes on (seen from the armour)
INSERT = {"A22": ("F20", -Z), "A16": ("F02 F04", -X), "A10": ("F09", Z), "A23": ("F03", -Z), "A18": ("F19", Z), "A12": ("F14", -Z), "A07": ("F06", Y),
          "A05": ("F00", Z), "A00": ("A05", Y), "A20": ("F08 F26", -Y), "A13": ("F08 F26", Y), "A14": ("F12", -Z), "A03": ("F26 F18", -X)}
# Room for a home printer, inside the ORIGINAL armour (mm per side, against these parts, at these small shifts). The owner's first print, 24 December 2026,
# needed hard sanding at the chest and the legs, while arms and ball joints fitted: so those two are left alone. As designed the chest has 0.05 to 0.1 mm
# front to back. Placed by eye in lamp_fig.py, knee and abdomen sit a little off their frame, hence the shifts.
O3 = (0, 0, 0)
EASE = {"A22": (.2, "F20 A04", [O3]), "A04": (.2, "F20", [O3]), "A14": (.15, "F12", [(0, -.5, 0), (0, -.5, -2.4)]), "A18": (.35, "F19", [O3]), "A12": (.35, "F14", [O3]), "A07": (.15, "F06", [(-.3, .5, 0)])}
# CR, the crown, is the one part that is wholly ours: a sleeve that slips over the original ring from the front
BAND_IN, BAND_OUT = 31.95, 34.2
ORDER = ["CR", "A22", "A05", "A00", "A16", "A20", "A13", "A03", "A18", "A12", "A07", "A10", "A23", "A14"]      # who keeps the space


# ------------------------------------------------------------------------------------------------ shapes
def unit(v):
    v = np.asarray(v, float); return v / np.linalg.norm(v)


def hull(p):
    return Man.hull_points(np.asarray(p, float))


def union(s):
    return Man.batch_boolean(list(s), m3.OpType.Add)


def frame(at, n, up):
    n = unit(n); up = np.asarray(up, float); v = unit(up - n * (up @ n)); return np.asarray(at, float), np.cross(v, n), v, n


def moved(s, at, u, v, n):
    return s.transform(np.column_stack([u, v, n, at]))


def plate(poly, at, n=FRONT, up=Z, t=2.4, sink=2.0, bevel=0.8):
    """A flat plate of any outline, its edges chamfered. poly: (u, v), v along `up`, u to the figure's left when n is the front."""
    q = np.asarray(poly, float); w = np.roll(q, -1, 0)
    cs = m3.CrossSection([q if (q[:, 0] * w[:, 1] - w[:, 0] * q[:, 1]).sum() > 0 else q[::-1]])
    s = Man.extrude(cs, t + sink - bevel).translate((0, 0, -sink))
    if bevel:
        for k in (1, 2, 3):
            s += Man.extrude(cs.offset(-bevel * k / 3, m3.JoinType.Miter), bevel * k / 3 + .01).translate((0, 0, t - bevel - .01))
    return moved(s, *frame(at, n, up))


def ngon(r, n=6, turn=0.0, sx=1.0):
    a = np.linspace(0, 2 * np.pi, n, endpoint=False) + np.radians(turn); return np.column_stack([sx * r * np.cos(a), r * np.sin(a)])


def loft(sections):
    """Solid through convex sections, each a list of points: hulls of neighbours, joined."""
    return union(hull(np.vstack([a, b])) for a, b in zip(sections, sections[1:]))


def horn(path, radii, sides=6, flat=1.0, up=Z, turn=0.0):
    """A faceted horn along a path. radii: one per point. flat < 1 squeezes it across `up`."""
    p = [np.asarray(q, float) for q in path]; out = []
    for i, (q, r) in enumerate(zip(p, radii)):
        d = unit(p[min(i + 1, len(p) - 1)] - p[max(i - 1, 0)]); a = np.asarray(up, float)
        a = a if abs(unit(a) @ d) < .97 else (Y if abs(d[1]) < .9 else X)
        v = unit(a - d * (a @ d)); u = np.cross(v, d); g = ngon(r, sides, turn)
        out.append([q + u * x + v * y * flat for x, y in g])
    return loft(out)


def ribbon(path, widths, t=2.6, face=FRONT, ridge=0.0):
    """A leaf, lame or blade: a strip along a path, `widths` wide, t thick, facing `face`; `ridge` raises its middle line."""
    p = [np.asarray(q, float) for q in path]; out = []
    for i, (q, w) in enumerate(zip(p, widths)):
        d = unit(p[min(i + 1, len(p) - 1)] - p[max(i - 1, 0)]); f = np.asarray(face[i] if np.ndim(face) == 2 else face, float)
        n = unit(f - d * (f @ d)); u = np.cross(d, n); h = w / 2
        out.append([q + u * h, q - u * h, q + u * h - n * t, q - u * h - n * t] + ([q + n * ridge] if ridge else []))
    return loft(out)


def ball(at, r, n=12):
    return Man.sphere(r, n).translate(tuple(np.asarray(at, float)))


def rod(at, n, r, h, sides=24, r2=None, sink=0.0):
    a, u, v, w = frame(np.asarray(at, float) - unit(n) * sink, n, Z if abs(unit(n)[2]) < .9 else Y)
    return moved(Man.cylinder(h + sink, r, r if r2 is None else r2, sides), a, u, v, w)


def tubering(at, n, ro, ri, h, sides=32):
    return rod(at, n, ro, h, sides) - rod(np.asarray(at, float) - unit(n), n, ri, h + 2, sides)


def rivet(at, n, r=1.7, h=1.3):
    return rod(at, n, r, h, 10, r * .6, sink=2.0)


def block(lo, hi, bevel=1.2):
    lo, hi = np.minimum(lo, hi).astype(float), np.maximum(lo, hi).astype(float); p = []
    for i in range(3):
        a, b = lo + bevel, hi - bevel; a[i] -= bevel; b[i] += bevel
        p += [(x, y, z) for x in (a[0], b[0]) for y in (a[1], b[1]) for z in (a[2], b[2])]
    return hull(p)


def head(r, deg, y=-30.0):
    """A point around the light: deg from the top, positive to the figure's left."""
    a = np.radians(deg); return np.array([r * np.sin(a), y, HEAD_Z + r * np.cos(a)])


def octagon(af):
    """Eight sides, flats on the axes, af mm across the flats."""
    return ngon(af / 2 / np.cos(np.pi / 8), 8, 22.5)


def bar(poly, at, n, up, h):
    return plate(poly, at, n, up, t=h, sink=0, bevel=0)


def blade(path, widths, t=3.2, face=FRONT, flat=.45):
    """A blade with two bevelled edges, flat in the middle on both faces: prints lying down."""
    p = [np.asarray(q, float) for q in path]; out = []
    for i, (q, w) in enumerate(zip(p, widths)):
        d = unit(p[min(i + 1, len(p) - 1)] - p[max(i - 1, 0)]); n = unit(face - d * (np.asarray(face) @ d)); u = np.cross(d, n)
        out.append([q + u * w / 2 * a + n * b for a, b in ((1, .3), (1, -.3), (-1, .3), (-1, -.3), (flat, t / 2), (flat, -t / 2), (-flat, t / 2), (-flat, -t / 2))])
    return loft(out)


SHAFT, GRIP = 7.7, 8.0                      # mm across the flats: every accessory, and the hole in every hand


def hand():
    """Our own left hand, closed round a shaft. Origin: the wrist ball's centre; fingers down, back of the hand to +X, thumb in front."""
    C = np.array([0, 0, -24.0]); prism = lambda poly, y0, y1: hull([(C[0] + x, y, C[2] + z) for x, z in poly for y in (y0, y1)])
    fork = hull([(x, y, z) for x, z in ((-10.4, 2.2), (-10.4, -8), (-7, -13), (7, -13), (10.4, -8), (10.4, 2.2), (9.4, 3.4), (-9.4, 3.4)) for y in (-6.3, 6.3)])
    fork = fork - Man.sphere(7.25, 64) - rod((0, 0, 2.6), UP, 6.2, 8, 32, 12)
    palm = prism([(-6, 9), (9, 11), (11.5, 6), (11.5, -4), (6, -8), (-6, -8), (-9, 0)], -14.4, 6.3) + hull([(x, y, z) for x, z in ((-8, -10), (9, -10), (-6, -17), (11, -17)) for y in (-10, 6.3)])
    s = palm
    for i, (r, d) in enumerate(((1.0, 0), (1.04, .5), (1.02, .3), (.94, -.6))):
        y = -14.9 + i * 5.4; s += prism([(x * r, z * r + d * -.6) for x, z in ((11.8, 2), (12.6, -3), (9, -10.4), (2, -11.4), (-6, -10), (-10.4, -5), (-10.6, 1), (-8, 4), (4, 6))], y, y + 4.7)
    s += hull([(x, y, C[2] + z) for x, y, z in ((-9, -16.8, 8), (-9, -9, 8), (-5, -16.8, 10), (-12.4, -16.6, 3), (-12.4, -10, 3), (-12.6, -15.6, -5), (-12.6, -11, -5), (-8, -16.8, -6), (-8, -10, -6))])           # thumb
    s += hull([(x, y, z) for x, a in ((10.5, 1), (13.2, .72)) for y, z in ((-12.5 * a - 1, -13), (5.5 * a, -13), (5.5 * a, -20), (-4, -26 * (1 if a == 1 else .95)), (-12.5 * a - 1, -22))])                      # plate on the back
    s += fork
    s -= Man.sphere(7.25, 64) + rod((0, 0, 2.6), UP, 6.2, 8, 32, 12)
    s -= Man.cube((1.4, 40, 9)).translate((-.7, -20, -11.6))                # a slit, so the fork can open over the ball
    s -= bar(octagon(GRIP), C + [0, 30, 0], FRONT, Z, 60)
    for a in (1, -1):                                   # two thin ribs that a new shaft shaves to its own size
        s += hull([(a * 4.1, y, C[2] + z) for y in (-12, 4) for z in (-.8, .8)] + [(a * 3.82, y, C[2]) for y in (-11, 3)])
    return s


def mirror(s):
    return s.mirror((1, 0, 0))


# ------------------------------------------------------------------------------------------------ the figure
def to_man(mesh):
    s = Man(m3.Mesh(np.asarray(mesh.vertices, np.float32), np.asarray(mesh.faces, np.uint32)))
    assert s.status() == m3.Error.NoError, s.status(); return s


def apply(s, m):
    return s.transform(np.asarray(m, float)[:3, :4])


E = lambda **k: euler(**k)
# The poses every kit must allow. Arms hang at least 20 degrees out; feet stay within 25 degrees of their shin.
REST = dict(REST, hand="both")
ARMS = dict(REST, upL=E(ry=-20), upR=E(ry=20))
ROM = [ARMS, dict(LAMP, hand="both"),
       dict(ARMS, elL=95, elR=95, knL=95, knR=95, anL=E(rx=95), anR=E(rx=95)), dict(ARMS, elL=45, elR=45, knL=45, knR=45, anL=E(rx=45), anR=E(rx=45)),
       dict(ARMS, hipL=E(rx=-80), hipR=E(rx=-80), knL=80, knR=80, abdomen=E(rx=8)), dict(ARMS, hipL=E(rx=-40), hipR=E(rx=25), knR=25, anL=E(rx=-40), anR=E(rx=50)),
       dict(ARMS, hipL=E(ry=-22), hipR=E(ry=22), anL=E(ry=-22), anR=E(ry=22)),
       dict(REST, upL=E(rx=-85), upR=E(rx=-85)), dict(ARMS, upL=E(rx=-45, ry=-10), upR=E(rx=25, ry=20)), dict(ARMS, upL=E(rx=25, ry=-20), upR=E(rx=-45, ry=10)),
       dict(ARMS, shL=E(ry=-15), shR=E(ry=15), upL=E(ry=-55), upR=E(ry=55)), dict(ARMS, upL=E(ry=-38), upR=E(ry=38)),
       dict(ARMS, chest=E(rx=16), abdomen=E(rx=8)), dict(ARMS, chest=E(rx=-10)), dict(ARMS, chest=E(ry=10)), dict(ARMS, chest=E(ry=-10)),
       dict(ARMS, chest=E(rz=18)), dict(ARMS, chest=E(rz=-18)),
       dict(ARMS, neck=E(rx=12), head=E(rx=30)), dict(ARMS, neck=E(rx=16), head=E(rx=45)), dict(ARMS, head=E(rx=-18)), dict(ARMS, head=E(rz=28)), dict(ARMS, head=E(rz=-28)),
       dict(ARMS, neck=E(rx=8), head=E(rx=22, rz=25)), dict(ARMS, neck=E(rx=8), head=E(rx=22, rz=-25)),
       dict(ARMS, anL=E(rx=18), anR=E(rx=-18)), dict(ARMS, anL=E(rx=-18), anR=E(rx=18)), dict(ARMS, anL=E(ry=10), anR=E(ry=10)), dict(ARMS, anL=E(ry=-10), anR=E(ry=-10))]


def level(p):
    """Bends one knee until both ankles are at the same height, so both soles lie flat on the floor."""
    ks = np.linspace(0, 110, 111)
    for one in ("knL", "knR"):                      # whichever leg can reach
        g = np.array([(lambda q: q["ankleL"][2] - q["ankleR"][2])(figure(dict(p, **{one: k}))[1]) for k in ks]); i = np.where(np.diff(np.sign(g)))[0]
        if len(i):
            j = min(i, key=lambda n: abs(ks[n] - p[one])); return dict(p, **{one: float(ks[j] - g[j] * (ks[j + 1] - ks[j]) / (g[j + 1] - g[j]))})
    raise ValueError("no knee angle levels the feet")


def overlap(a, b, tol=0.0):
    (x0, y0, z0, x1, y1, z1), (a0, b0, c0, a1, b1, c1) = a.bounding_box(), b.bounding_box()
    return x0 < a1 + tol and a0 < x1 + tol and y0 < b1 + tol and b0 < y1 + tol and z0 < c1 + tol and c0 < z1 + tol


def corners(s):
    b = s.bounding_box(); return np.array([(x, y, z, 1) for x in (b[0], b[3]) for y in (b[1], b[4]) for z in (b[2], b[5])]).T


def near(box, c, m):
    """Whether the corners c, moved by m, can reach the box: cheap, before any solid is moved."""
    q = (m @ c)[:3]; return bool((q.min(1) < box[3:]).all() and (q.max(1) > box[:3]).all())


def grown(s, g=0.5):
    b = np.array(s.bounding_box()); c, e = (b[:3] + b[3:]) / 2, b[3:] - b[:3]
    return s.translate(tuple(-c)).scale(tuple(1 + 2 * g / e)).translate(tuple(c))


def fattened(s, g=0.3, tol=0.06):
    """The part with g mm of air on every side, inside its hollows too: pushed both ways along x, then y, then z. For the original parts only: on ours it cost gigabytes."""
    for v in np.eye(3) * g:
        s = (s.translate(tuple(v)) + s.translate(tuple(-v))).simplify(tol); s.num_tri()
    return s


def band():
    """The crown's sleeve: a lip in front so it cannot slide back, six ribs that grip the ring."""
    s = tubering((0, -24.6, HEAD_Z), FRONT, BAND_OUT, BAND_IN, 10.6, 72) + tubering((0, -35.1, HEAD_Z), FRONT, BAND_OUT, 29.6, 1.4, 72)
    for a in range(30, 390, 60):
        s += hull([head(r, a + d, y) for d, r in ((-1.6, 32.4), (1.6, 32.4), (0, 31.4)) for y in (-26, -35.2)])
    return s


class Base:
    """The owner's parts, read from outside the repository, and where each one is in every pose of ROM."""
    def __init__(self, parts):
        self.poses = [figure(p)[0] for p in ROM]
        self.rest = figure(REST)[0]
        self.raw = {n: to_man(trimesh.load(os.path.join(parts, n + ".stl"))) for n in self.rest if n[0] != "G"}
        for a, (g, frames, shifts) in EASE.items():
            for p in (a, PAIR[a]) if a in PAIR else (a,):
                s = apply(self.raw[p], self.rest[p]); v0 = s.volume()
                for f in frames.split():
                    f = f if p == a else FRAME_R[f]; tool = fattened(apply(self.raw[f], self.rest[f]).simplify(0.01), g, 0.01)
                    for t in shifts:
                        s = (s - tool.translate((t[0] * (1 if p == a else -1), t[1], t[2]))).simplify(0.01); s.num_tri()
                bits = sorted(s.decompose(), key=lambda b: -b.volume()); assert v0 - bits[0].volume() < .05 * v0, (p, v0, bits[0].volume())
                self.raw[p] = apply(bits[0], np.linalg.inv(self.rest[p]))
        self.raw["GL"] = hand(); self.raw["GR"] = mirror(hand())
        self.raw["BOX"] = union(to_man(trimesh.load(os.path.join(CAD, f))) for f in ("joint-box-body.stl", "joint-box-lid.stl"))
        for q in self.poses:
            q["BOX"] = q["BP"]
        self.rest["BOX"] = self.rest["BP"]
        self.raw["CR"] = apply(band(), np.linalg.inv(self.rest["HR"]))
        for q in self.poses + [self.rest]:
            q["CR"] = q["HR"]
        self.at_rest = {n: apply(s, self.rest[n]) for n, s in self.raw.items()}
        self.slim = {n: s.simplify(0.06) for n, s in self.at_rest.items()}      # for the many comparisons; prints use the full part
        self.fat = {n: fattened(s) for n, s in self.slim.items()}
        self.corner = {n: corners(s) for n, s in self.fat.items()}
        self.rel = [{n: q[n] @ np.linalg.inv(self.rest[n]) for n in q} for q in self.poses]

    def seen_from(self, i, part, other):
        return np.linalg.inv(self.rel[i][part]) @ self.rel[i][other]


class Kit:
    """name, colours, pose, and shapes added to parts. Parts are named as in lamp_fig.py."""
    def __init__(self, key, title, theme, colors, by_part=None, pose=None):
        self.key, self.title, self.theme, self.colors, self.by_part, self.pose = key, title, theme, colors, by_part or {}, level(dict(LAMP, hand="both", **(pose or {})))
        self.adds, self.cuts, self.trims, self.loose, self.gear, self.skip = {}, {}, {}, {}, [], (); self.air = 0.0

    def add(self, part, *shapes, both=False):
        self.adds.setdefault(part, []).extend(list(shapes) + ([mirror(s) for s in shapes] if both else []))

    def cut(self, part, *shapes, both=False):
        self.cuts.setdefault(part, []).extend(list(shapes) + ([mirror(s) for s in shapes] if both else []))

    def trim(self, part, color, *shapes, both=False):
        """What lies inside these shapes becomes a piece of its own, in another colour, glued into the pocket it leaves."""
        self.trims.setdefault((part, color), []).extend(list(shapes) + ([mirror(s) for s in shapes] if both else []))

    def attach(self, name, part, color, shape):
        """A separate piece that plugs into `part`."""
        self.loose[name] = (part, color, shape)

    def hold(self, side, what, up=UP, floor=False, turn=0, slide=0):
        """An accessory from gear.py in a hand. floor: slid down through the fist until it stands on the table."""
        self.gear.append(dict(side=side, what=what, up=list(map(float, unit(up))), floor=floor, turn=turn, slide=slide))

    def hug(self, base, part, grow, lo=(-999,) * 3, hi=(999,) * 3, by=None):
        """A layer that follows the part's own shape, `grow` mm proud, kept inside a box or inside the solid `by`."""
        h = grown(base.at_rest[part].hull(), grow)
        b = np.array(h.bounding_box()); lo, hi = np.maximum(lo, b[:3] - 1), np.minimum(hi, b[3:] + 1)
        h ^= hull([(x, y, z) for x in (lo[0], hi[0]) for y in (lo[1], hi[1]) for z in (lo[2], hi[2])])
        return h ^ by if by is not None else h

    def build(self, base, log=print):
        shapes = {}
        for p, a in self.adds.items():
            s = union(a)
            if p in self.cuts:
                s -= union(self.cuts[p])
            if p in PAIR:
                shapes[p], shapes[PAIR[p]] = s, mirror(s)
            else:
                shapes[p] = s
        order = [q for p in ORDER for q in ((p, PAIR[p]) if p in PAIR else (p,)) if q in shapes]
        right = {v: k for k, v in PAIR.items()}; done, rows = {}, []
        for p in order:
            s, l = shapes[p], right.get(p, p); v0 = s.volume()
            if p == "CR":                                   # the bulb's beam, and the housing sliding in from behind
                s -= rod((0, -34.9, HEAD_Z), FRONT, 24, 70, 64, 24 + 70 * np.tan(np.radians(24)))
                s -= rod((0, -35.2, HEAD_Z), BACK, BAND_IN, 90, 72)       # the original ring
                s -= rod((0, -24.5, HEAD_Z), BACK, 34, 90, 64)            # 4 mm of air all round the warm housing
                s -= hull([(x, y, z) for x in (-9, 9) for y in (-24, 12) for z in (120, 150)])      # the neck
            else:
                f, d = INSERT[l]
                for n in f.split():
                    n = n if p == l else FRAME_R.get(n, n)
                    d2 = d * ([-1, 1, 1] if p != l else [1, 1, 1]); g = base.fat[n]
                    b = np.array(s.bounding_box()); room = Man.cube(tuple(b[3:] - b[:3] + 1.4)).translate(tuple(b[:3] - .7))
                    for k in range(0, 60, 3):
                        c = g.translate(tuple(d2 * k)) ^ room
                        if c.num_tri():
                            s = (s - c).simplify(0.02); s.num_tri()
            seen, tools, box = {}, [], np.array(s.bounding_box())
                                      # every neighbour in every pose, each placing used once
            for i in range(len(ROM)):
                if i in self.skip:
                    continue
                for n in base.raw:
                    if n == p or p == "CR" and n in ("HR", "HD"):
                        continue
                    m = base.seen_from(i, p, n)
                    if any(np.allclose(m, o, atol=1e-4) for o in seen.setdefault(n, [])):
                        continue
                    seen[n].append(m)
                    tools += [apply(q, m) for q, c in [(base.fat[n], base.corner[n])] + ([done[n][1:3]] if n in done else []) if near(box, c, m)]
                    if self.air and n in done and near(box, done[n][2], m):         # real air between two of our own shapes
                        tools += [apply(done[n][1], m).translate(v) for v in ((self.air, 0, 0), (-self.air, 0, 0), (0, self.air, 0), (0, -self.air, 0))]
            lo, hi = np.array(s.bounding_box()[:3]) - .7, np.array(s.bounding_box()[3:]) + .7
            room = Man.cube(tuple(hi - lo)).translate(tuple(lo))                # only what is near the shape
            for g in tools:                                 # one at a time: all at once needed more than 30 GB of memory
                g = g ^ room
                if g.num_tri():
                    s = (s - g).simplify(0.02); s.num_tri()
            s = s.simplify(0.02)
            foot = {"A00": "A05", "A01": "A06"}.get(p)
            for v in ((0, -.4, 0), (0, .4, 0), (0, 0, .4), (.4, 0, 0), (-.4, 0, 0)) if foot in done else ():       # the toe must still click on
                s = (s - done[foot][3].translate(v)).simplify(0.02); s.num_tri()
            if p[:3] in ("A05", "A06", "A00", "A01"):
                s ^= hull([(x, y, z) for x in (-300, 300) for y in (-300, 300) for z in (FLOOR, 0)])
            whole = base.at_rest[p] + s
            bits = sorted(whole.decompose(), key=lambda b: -b.volume()); whole = bits[0]
            lost = sum(b.volume() for b in bits[1:])
            fat = union(grown(b, 0.4) for b in s.simplify(0.05).decompose()) if not s.is_empty() else base.fat[p]
            done[p] = (whole, fat, corners(fat), s)
            extra = whole.volume() - base.at_rest[p].volume()
            rows.append((p, extra / 1000, 100 * s.volume() / v0 if v0 else 0, lost / 1000))
            if p in self.adds:
                log("  %s  +%.1f cm3, %3.0f %% of the drawing kept, loose bits dropped %.2f cm3" % (p, extra / 1000, rows[-1][2], lost / 1000))
        self.solid = {p: w for p, (w, _, _, _) in done.items()}; self.extra = {}
        for (p, color), shapes_ in self.trims.items():
            for q in ((p, PAIR[p]) if p in PAIR else (p,)):
                t = [mirror(s) if q != p else s for s in shapes_]; own = done[q][3] - base.at_rest[q]
                inlay = sorted((own ^ union(t)).decompose(), key=lambda b: -b.volume()); inlay = [b for b in inlay if b.volume() > 120]          # slivers stay part of the host
                if not inlay:
                    log("  no trim left on " + q); continue
                self.extra["%s-%s" % (q, color)] = (q, color, union(inlay))
                left = self.solid[q]; zone = union(t)             # the simple shapes that define the trim, not its own curved copy: that cost gigabytes
                for b in inlay:
                    lo, hi = np.array(b.bounding_box()[:3]) - .3, np.array(b.bounding_box()[3:]) + .3; room = Man.cube(tuple(hi - lo)).translate(tuple(lo))
                    for v in np.vstack([np.zeros((1, 3)), np.eye(3), -np.eye(3)]) * .12:             # 0.12 mm of room for glue on every side
                        left = (left - (zone.translate(tuple(v)) ^ room)).simplify(0.01); left.num_tri()
                self.solid[q] = base.at_rest[q] + left
                bits = sorted(self.solid[q].decompose(), key=lambda b: -b.volume()); self.solid[q] = bits[0]
                if sum(b.volume() for b in bits[1:]) > 5:
                    log("  %s: the trim cut %.2f cm3 loose" % (q, sum(b.volume() for b in bits[1:]) / 1000))
        self.extra.update(self.loose)
        return self.solid


FRAME_R = {"F02": "F10", "F04": "F25", "F09": "F13", "F03": "F05", "F19": "F23", "F14": "F17", "F06": "F16", "F00": "F01", "A05": "A06", "F18": "F15"}


def to_mesh(s):
    m = s.to_mesh(); return trimesh.Trimesh(np.asarray(m.vert_properties)[:, :3], np.asarray(m.tri_verts), process=False)
