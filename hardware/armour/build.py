"""Builds the armour kits: build.py <folder with the single parts, from lamp_parts.py> <output folder> [kit ...]

Writes ready-to-print STL files, each one an original armour part with our shapes fused on, plus kit.json for the
renders and report.json with the balance. The output holds other people's geometry: it stays out of this repository.
"""
import importlib
import json
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np  # noqa: E402
from forge import EASE, PAIR, ROM, Base, apply, corners, figure, near, to_mesh, unit  # noqa: E402
from gear import GEAR  # noqa: E402

KITS = ["cathedral", "kitsune", "ronin", "drake", "halcyon", "nautilus", "solflor", "anubis"]
BATCH = 5
RHO, FILL, BULB = 1.27, .60, 45.0          # g/cm3 PETG; share of a part that is plastic; g for bulb and socket: assumed [measure]


def aim(kit, solid, base):
    """Turns each wrist so that its shaft points where the kit wants it, and slides floor-standing things down to the table."""
    out = []
    _, pts = figure(kit.pose)
    for g in kit.gear:
        s = g["side"]; A = pts["fore" + s]; u = np.array(g["up"]); d = A @ [0, 0, -1.0]; f = unit(d - u * (d @ u)); R = np.column_stack([np.cross(u, f), -u, -f])
        kit.pose["wr" + s] = A.T @ R; g["bend"] = round(float(np.degrees(np.arccos(np.clip(d @ f, -1, 1)))), 1)
    q, _ = figure(kit.pose); low = min(apply(apply(solid[n], np.linalg.inv(base.rest[n])) if n in solid else base.raw[n], q[n]).bounding_box()[2] for n in ("A00", "A01", "A05", "A06"))
    for g in kit.gear:
        pieces, lo = GEAR[g["what"]](); W = q["G" + g["side"]]; c = (W @ [0, 0, -24, 1])[2]; slide = (low - c) / g["up"][2] - lo if g["floor"] else g["slide"]
        a = np.radians(g["turn"]); T = np.eye(4); T[:3, :3] = np.array([[1, 0, 0], [0, 0, -1], [0, 1, 0]]) @ np.array([[np.cos(a), -np.sin(a), 0], [np.sin(a), np.cos(a), 0], [0, 0, 1]]); T[:3, 3] = [0, -slide, -24]
        g["slide"] = round(slide, 1); out.append((g, pieces, T))
    return out


def balance(solid, base, pose, extra={}, gear=(), stand=False):
    """Centre of mass and how far (mm, degrees) it is inside the outline of the soles, in the kit's own pose."""
    from scipy.spatial import ConvexHull
    q, pts = figure(pose); q["BOX"], q["CR"] = q["BP"], q["HR"]; g = p = 0; sole = []
    for n, raw in base.raw.items():
        if n == "BP" or n == "CR" and not solid:
            continue
        s = apply(solid[n], np.linalg.inv(base.rest[n])) if n in solid else raw
        m = to_mesh(apply(s, q[n])); w = abs(s.volume()) / 1000 * RHO * FILL; g += w; p = p + w * (m.center_mass if m.is_volume else m.vertices.mean(0))
        if n in ("A00", "A01", "A05", "A06"):
            sole.append(m.vertices)
    for host, _, s in extra.values():
        m = to_mesh(apply(s, q[host] @ np.linalg.inv(base.rest[host]))); w = s.volume() / 1000 * RHO * FILL; g += w; p = p + w * m.center_mass
        if host in ("A00", "A01", "A05", "A06"):
            sole.append(m.vertices)
    for a, pieces, T in gear:
        for n, _, s in pieces:
            m = to_mesh(apply(s, q["G" + a["side"]] @ T)); w = s.volume() / 1000 * RHO * FILL; g += w; p = p + w * m.center_mass
            if stand and n == "foot":
                sole.append(m.vertices)
    c = (q["HD"] @ np.array([0, 0, -8, 1]))[:3]; g += BULB; p = (p + BULB * c) / g
    v = np.vstack(sole); z = v[:, 2].min(); f = v[v[:, 2] < z + 2.0][:, :2]; h = ConvexHull(f)
    d = -(h.equations[:, :2] @ p[:2] + h.equations[:, 2]); i = int(np.argmin(d)); n = h.equations[i, :2]
    return dict(mass=round(g), com=[round(x, 1) for x in p], margin=round(float(d.min()), 1), tip=round(float(np.degrees(np.arctan2(d.min(), p[2] - z))), 1),
                to="front" if n[1] < -.7 else "back" if n[1] > .7 else "side", height=round(float(p[2] - z)))


def check(parts, d, first):
    """What still overlaps in a batch of poses, the written parts against everything: (mm3, where)."""
    import trimesh
    from forge import to_man
    skip = json.load(open(os.path.join(d, "kit.json"))).get("skip", []); base = Base(parts); slim = {f[:-4]: apply(to_man(trimesh.load(os.path.join(d, f))), base.rest[f[:-4]]).simplify(0.06) for f in sorted(os.listdir(d)) if f[:-4] in base.rest}
    box = {n: np.array(s.bounding_box()) for n, s in slim.items()}; cor = {n: corners(slim.get(n, s)) for n, s in base.slim.items()}
    worst, where, seen = 0.0, None, {}
    for i in range(first, min(first + BATCH, len(ROM))):
        if i in skip:
            continue
        for n, s in slim.items():
            for o in base.raw:
                m = base.seen_from(i, n, o)
                if o == n or {o, n} == {"CR", "HR"} or any(np.allclose(m, q, atol=1e-4) for q in seen.setdefault((n, o), [])):
                    continue
                seen[n, o].append(m)
                if near(box[n], cor[o], m):
                    v = (s ^ apply(slim.get(o, base.slim[o]), m)).volume()
                    if v > worst:                                  # the originals touch each other too: count only what we added
                        v -= (base.slim[n] ^ apply(base.slim[o], m)).volume()
                        if v > worst:
                            worst, where = v, (n, o, i)
    return worst, where


def clash(kit, solid, base, gear):
    """Tails and held things against everything else in the kit's own pose: mm3, pairs over 2 only."""
    q, _ = figure(kit.pose); q["BOX"], q["CR"] = q["BP"], q["HR"]; res = {}
    world = {n: apply(solid[n] if n in solid else base.at_rest[n], q[n] @ np.linalg.inv(base.rest[n])) for n in base.raw if n != "BP"}
    items = {n: (h, apply(s, q[h] @ np.linalg.inv(base.rest[h]))) for n, (h, _, s) in kit.loose.items()}
    for g, pieces, T in gear:
        items.update({g["what"] + "-" + n: ("G" + g["side"] if n == "shaft" else None, apply(s, q["G" + g["side"]] @ T)) for n, _, s in pieces})
    for n, (h, s) in items.items():
        for o, w in world.items():
            if o != h and (v := (s ^ w).volume()) > 2:
                res[n + "/" + o] = round(v)
        for o, (h2, w) in items.items():
            if o > n and n.split("-")[0] != o.split("-")[0] and {n.split("-")[0], o.split("-")[0]} != {"tail", "tip"} and (v := (s ^ w).volume()) > 2:
                res[n + "/" + o] = round(v)
    return res


def one(a):
    parts, out, key = a; lines = []
    base = Base(parts); kit = importlib.import_module("kits." + key).make(base); solid = kit.build(base, lines.append)
    d = os.path.join(out, key); os.makedirs(d, exist_ok=True); gear = aim(kit, solid, base); hits = clash(kit, solid, base, gear)
    lines.append("  held: %s; own-pose clashes: %s" % ([(g["what"], "bend", g["bend"], "slide", g["slide"]) for g, _, _ in gear], hits))
    for f in os.listdir(d):
        os.remove(os.path.join(d, f)) if f.endswith(".stl") else None
    for n, s in solid.items():
        m = to_mesh(apply(s, np.linalg.inv(base.rest[n]))); assert m.is_watertight, (key, n); m.export(os.path.join(d, n + ".stl"))
    for n in sorted({q for a in EASE for q in (a, PAIR.get(a, a))} - set(solid)):          # originals this kit does not change, with their extra room
        to_mesh(base.raw[n]).export(os.path.join(d, "fit-" + n + ".stl"))
    extras = {}
    for n, (host, col, s) in kit.extra.items():
        to_mesh(apply(s, np.linalg.inv(base.rest[host]))).export(os.path.join(d, n + ".stl")); extras[n] = dict(host=host, color=col)
    held = []
    for g, pieces, T in gear:
        for n, col, s in pieces:
            f = "held-%s-%s" % (g["what"], n); m = to_mesh(s); assert m.is_watertight, f; m.export(os.path.join(d, f + ".stl")); held.append(dict(file=f, host="G" + g["side"], color=col, m=T.tolist()))
    json.dump(dict(key=key, title=kit.title, theme=kit.theme, colors=kit.colors, by_part=dict(kit.by_part, **{PAIR[k]: v for k, v in kit.by_part.items() if k in PAIR}), parts=sorted(solid), extras=extras, held=held, skip=list(kit.skip), pose={k: np.asarray(v).tolist() for k, v in kit.pose.items()}), open(os.path.join(d, "kit.json"), "w"))
    del kit.solid; worst, where = 0.0, None                         # in small batches, each in a process of its own: the memory goes back
    run = lambda i: json.loads(subprocess.run([sys.executable, os.path.abspath(__file__), "--check", parts, d, str(i)], check=True, capture_output=True, text=True).stdout)
    with ThreadPoolExecutor(3) as ex:                                # about 0.4 GB each
        found = list(ex.map(run, range(0, len(ROM), BATCH)))
    for v, w in found:
        if v > worst:
            worst, where = v, w
    lines.append("  worst new overlap %.1f mm3 %s" % (worst, where if worst else ""))
    r = dict(balance(solid, base, kit.pose, kit.extra, gear), staff=balance(solid, base, kit.pose, kit.extra, gear, True)["tip"] if any(g["floor"] for g in kit.gear) else None, bend={g["what"]: g["bend"] for g in kit.gear}, plain=balance({}, base, kit.pose), head=round(solid["CR"].volume() / 1000 * RHO, 1), overlap=round(worst, 1),
             added=round(sum(solid[n].volume() - base.at_rest[n].volume() for n in solid) / 1000 * RHO), clashes=hits, size={n: [round(x) for x in to_mesh(s).extents] for n, s in solid.items()})
    json.dump(r, open(os.path.join(d, "report.json"), "w"), indent=1)
    lines.append("  " + json.dumps({k: v for k, v in r.items() if k != "size"}))
    return key, lines


if __name__ == "__main__":
    if sys.argv[1] == "--check":
        print(json.dumps(check(sys.argv[2], sys.argv[3], int(sys.argv[4])))); sys.exit()
    parts, out, want = sys.argv[1], sys.argv[2], sys.argv[3:] or KITS
    for k in want:                                          # one kit at a time, for the memory's sake
        key, lines = one((parts, out, k)); print(key); print("\n".join(lines), flush=True)
