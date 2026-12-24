"""Pictures of the armour kits. Run through ../pictures-armour.sh, after hardware/armour/build.py has written ARMOUR_OUT.
Shot names: kit-<name> (white), kit-<name>-back, stage-<name> (dark), parts-<name>, duo, line-up, accessories."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy
import numpy as np
from lamp_fig import REST, figure
from lamp_scene import PARTS, ROOT, Shot, only
from lamp_shots_b import AT, HOLE, SLEEVE, flat, ties
from mathutils import Matrix, Vector

OUT = os.environ["ARMOUR_OUT"]
HANDS = os.path.join(ROOT, "hardware", "hands")
KITS = ["cathedral", "kitsune", "ronin", "drake", "halcyon", "nautilus", "solflor", "anubis"]
SAMPLES = int(os.environ.get("SAMPLES", "128"))
load = lambda k: json.load(open(os.path.join(OUT, k, "kit.json")))


# the owner's spools, as light sees them. PETG: red, black, white. The rest is PLA and stays away from the bulb.
SPOOL = {"red": (.70, .018, .02), "black": (.02, .02, .023), "white": (.80, .80, .78), "ice blue": (.27, .56, .76), "yellow": (.95, .56, .02), "orange": (1.0, .16, .008), "brown": (.13, .05, .02)}
MATTE = ("ice blue", "yellow")


def spool(K, n):
    if n in ("HD", "BOX", "LID"):
        return K["colors"]["heat"]
    if n == "HR":
        return "white" if K["key"] in ("drake", "halcyon") else "black"
    if n == "HN":
        return K["colors"]["heat"]
    use = n if n in K["colors"] else K["by_part"].get(n, "frame" if n[0] in "FG" else "main")
    return K["colors"].get(use, "black")


def stl(s, K, n, m, lift=(0, 0, 0), col=None, use=None):
    f = os.path.join(OUT, K["key"], n + ".stl")
    bpy.ops.wm.stl_import(filepath=f if use or n in K["parts"] else os.path.join(HANDS, "hand-left.stl" if n == "GL" else "hand-right.stl") if n in ("GL", "GR") else os.path.join(PARTS, n + ".stl"))
    o = bpy.context.object; o.name = n; m = np.array(m, float).copy(); m[:3, 3] += lift; o.matrix_world = Matrix(m.tolist())
    c = "grey" if col else spool(K, use or n); s._dress(o, col or SPOOL[c], rough=.62 if c in MATTE else .36)
    if s.mode == "photo" and n[0] != "F" and s.name != "line-up":          # soft edges cost memory: only where they show
        b = o.modifiers.new("b", "BEVEL"); b.width = .35; b.segments = 2; b.limit_method = "ANGLE"; b.angle_limit = np.radians(28)
        o.data.materials[0].node_tree.nodes["Principled BSDF"].inputs["Coat Weight"].default_value = 0 if c in MATTE else .25
    return o


def add(s, K, Q, lift=lambda n, host: (0, 0, 0)):
    """The glued-in trims, the plugged-in pieces and what the hands hold."""
    for n, e in K.get("extras", {}).items():
        stl(s, K, n, Q[e["host"]], lift(n, e["host"]), use=e["color"])
    for h in K.get("held", []):
        stl(s, K, h["file"], Q[h["host"]] @ np.array(h["m"]), use=h["color"])


def lamp(s, K, at=(0, 0, 0), turn=0.0, lit=8.0, cord=True):
    Q, _ = figure({k: np.array(v) if isinstance(v, list) else v for k, v in K["pose"].items()}); Q["CR"] = Q["HR"]
    c, d = np.cos(np.radians(turn)), np.sin(np.radians(turn)); W = np.array([[c, -d, 0, 0], [d, c, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1.0]])
    Q = {n: W @ m for n, m in Q.items()}; have = set(bpy.data.objects); obj = [stl(s, K, n, m) for n, m in Q.items() if n != "BP"]; add(s, K, Q)
    low = min((o.matrix_world @ v.co).z for o in obj if o.name[:3] in ("A00", "A01", "A05", "A06") for v in o.data.vertices)
    H, B = Q["HD"], Q["BP"]
    for n in ("BOX", "LID"):
        s.part(n, B, color=SPOOL[spool(K, n)])
    n0 = len(bpy.data.objects); ties(s, B)
    for o in bpy.data.objects:
        if o.name.startswith("tie") and o not in have:
            s._dress(o, SPOOL["black"])
    s.bulb(H, lit); s.socket(H)
    b = AT(H, HOLE); over = AT(B, (-14.5, 0, 50)); up = AT(H, (0, 14, 36))
    s.tube([AT(H, (0, 6, 24)), b, up, (up + over) / 2 + np.array([0, 3, 1]), over, AT(B, (-13.5, 0, 36))], 3.0, SLEEVE, "sleeve")
    if cord:
        e = lambda x, y, z: (W @ np.array([x, y, 0, 1]))[:3] * [1, 1, 0] + [0, 0, low + z]
        flat(s, [AT(B, (-13.5, 0, -30)), AT(B, (-13.5, 0, -52)), e(4, 78, 60), e(10, 104, 12), e(30, 130, 1.6), e(80, 170, 1.6), e(160, 300, 1.6)])
    t = Matrix.Translation(Vector(at) - Vector((0, 0, low)))
    for o in bpy.data.objects:
        if o not in have and o.type in ("MESH", "CURVE"):
            o.matrix_world = t @ o.matrix_world
    bpy.context.view_layer.update(); return np.array(t @ Matrix(H.tolist()))


def studio(s, beams, dark=None, k=1.0):
    """beams: head matrices. dark: a backdrop colour, or None for white paper with a shadow."""
    w = s.s.world; w.use_nodes = True; bg = w.node_tree.nodes["Background"].inputs
    bpy.ops.mesh.primitive_plane_add(size=9000); g = bpy.context.object
    def area(loc, energy, size, col=(1, 1, 1)):
        d = bpy.data.lights.new("a", "AREA"); d.energy = energy * 1e6; d.size = size; d.color = col
        o = bpy.data.objects.new("a", d); s.s.collection.objects.link(o); o.location = loc
        o.rotation_euler = (Vector((0, 0, 180)) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    if dark is None:
        g.is_shadow_catcher = True; s.s.render.film_transparent = True; bg[0].default_value = (1, 1, 1, 1); bg[1].default_value = .55
        area((500, -500, 800), 3.6, 420); area((-600, 100, 600), 1.6, 300); area((200, 700, 600), 1.6, 300)
    else:
        s._dress(g, tuple((.10 * c + .012) * .7 for c in dark), rough=.42); bg[0].default_value = (*[.5 * c + .02 for c in dark], 1); bg[1].default_value = .10
        area((420, -620, 760), 6.0 * k, 420); area((-620, 160, 520), 4.2 * k, 220, tuple(.55 + .45 * c / max(dark) for c in dark)); area((420, 620, 520), 4.0 * k, 220, (1, .86, .72)); area((-100, 800, 700), 1.4, 300)
    for H in beams:
        d = bpy.data.lights.new("beam", "SPOT"); d.energy = (3.2 if dark else 3) * 1e6; d.spot_size = np.radians(56); d.spot_blend = .6; d.shadow_soft_size = 16; d.color = (1, .97, .9)
        o = bpy.data.objects.new("beam", d); s.s.collection.objects.link(o); M = H.copy(); M[:3, 3] = AT(H, (0, 0, -36)); o.matrix_world = Matrix(M.tolist())


def single(name, key, view, dark, size=(1300, 1700), scale=480, cz=212):
    K = load(key); r = np.array([-view[1], view[0], 0]) / np.hypot(*view[:2])      # the picture's right hand: the figure leans, so follow it
    s = Shot(name, view, tuple(np.array([0, 0, cz]) + r * (42 if view[1] > 0 else -42) * (1 if not dark else .8)), scale, size, "line" if os.environ.get("QUICK") else "photo"); H = lamp(s, K); s.mode == "photo" and studio(s, [H], SPOOL[K["colors"]["accent" if key in ("halcyon", "anubis", "solflor", "nautilus", "kitsune") else "main"]] if dark else None); s.save(SAMPLES)


def lineup(name="line-up", keys=("ronin", "drake", "nautilus", "cathedral", "kitsune", "anubis", "solflor", "halcyon"), size=(2600, 960), scale=2110, step=246, dark=(.05, .07, .12), cz=196, k_=2.2):
    s = Shot(name, (0.10, -1, .16), (45 if len(keys) > 2 else 0, 0, cz), scale, size, "line" if os.environ.get("QUICK") else "photo"); B = []; mid = (len(keys) - 1) / 2
    for i, k in enumerate(keys):
        B.append(lamp(s, load(k), ((i - mid) * step, 26 * abs(i - mid) * (step < 260), 0), turn=(i - mid) * 5, cord=False))
    s.mode == "photo" and studio(s, B, dark, k_); s.save(SAMPLES)


def rack():
    """Every accessory standing in a row, and the two hands."""
    import glob
    s = Shot("accessories", (.12, -1, .12), (0, 0, 158), 1010, (2200, 860), "line" if os.environ.get("QUICK") else "photo")
    order = (("cathedral", "hammer"), ("cathedral", "aegis"), ("kitsune", "foxlight"), ("ronin", "katana"), ("drake", "frostglaive"), ("halcyon", "flag"), ("nautilus", "trident"), ("solflor", "sprout"), ("anubis", "ankh")); x = -462
    for k, g in order:
        K = load(k); H = [h for h in K["held"] if h["file"].startswith("held-" + g + "-")]; o = [stl(s, K, h["file"], np.eye(4), use=h["color"]) for h in H]
        lo = min(v.co.z for q in o for v in q.data.vertices); x0 = min(v.co.x for q in o for v in q.data.vertices); x1 = max(v.co.x for q in o for v in q.data.vertices)
        for q in o:
            q.location = (x - x0, 0, -lo)
        x += x1 - x0 + 34
    for n, dx in (("GR", 14), ("GL", 58)):
        o = stl(s, load("cathedral"), n, np.eye(4)); o.location = (x + dx, 0, 38.5)
    s.mode == "photo" and studio(s, [], (.05, .07, .12), 2.0); s.save(SAMPLES)


def kitparts(key):
    """The changed pieces, lifted off the plain figure."""
    K = load(key); s = Shot("parts-" + key, (1, -1.5, .35), (0, -10, 6), 630, (1150, 1500)); Q, _ = figure(REST); Q["CR"] = Q["HR"]
    L = {"CR": (0, -70, 26), "A22": (0, -46, 8), "A13": (0, -48, -8), "A20": (0, 46, 0), "A14": (0, 0, 0)}
    side = {"A16": (64, 0, 26), "A10": (64, 0, 4), "A23": (64, 0, -20), "A03": (50, 0, -4), "A18": (46, -10, -22), "A07": (46, -48, -28), "A12": (46, 0, -48), "A05": (46, 6, -92), "A00": (46, -48, -92)}
    right = {"A17": "A16", "A11": "A10", "A24": "A23", "A08": "A03", "A19": "A18", "A09": "A07", "A15": "A12", "A06": "A05", "A01": "A00"}
    lifts = {}
    for n, m in Q.items():
        if n in K["parts"]:
            l = L.get(n) or side.get(n) or np.array(side[right[n]]) * [-1, 1, 1]
            stl(s, K, n, m, l); lifts[n] = np.array(l, float)
        elif n != "BP":
            stl(s, K, n, m, col=(.62, .62, .62))
    out = lambda n, host: lifts.get(host, np.zeros(3)) + (np.array([0, 34, 0]) if host == "A20" and n != "A20-accent" else np.zeros(3) if host in ("CR", "A20") else np.array([0, -16, 0]) if host in ("A22", "A13", "A00", "A01") else lifts.get(host, np.zeros(3)) * [.42, 0, 0])
    add(s, dict(K, held=[]), Q, out)
    s.save()


SHOTS = {}
for k_ in KITS:
    SHOTS["kit-" + k_] = lambda k=k_: single("kit-" + k, k, (.62, -1, .26), False)
    SHOTS["kit-%s-back" % k_] = lambda k=k_: single("kit-%s-back" % k, k, (.8, 1, .3), False, scale=570 if k in ("cathedral", "solflor") else 480)
    SHOTS["stage-" + k_] = lambda k=k_: single("stage-" + k, k, (.55, -1, .14), True, scale=510)
    SHOTS["parts-" + k_] = lambda k=k_: kitparts(k)
SHOTS["line-up"] = lineup
SHOTS["duo"] = lambda: lineup("duo", ("cathedral", "kitsune"), (2000, 1300), 660, 300, (.09, .05, .04), 170, 1.5)
SHOTS["accessories"] = rack

if __name__ == "__main__":
    want = only()
    for n, f in SHOTS.items():
        if not want or n in want:
            f()
