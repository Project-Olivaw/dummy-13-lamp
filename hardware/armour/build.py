"""Builds the armour kits: build.py <folder with the single parts, from lamp_parts.py> <output folder> [kit ...]

Writes ready-to-print STL files, each one an original armour part with our shapes fused on, plus kit.json for the
renders and report.json with the balance. The output holds other people's geometry: it stays out of this repository.
"""
import importlib
import json
import os
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np  # noqa: E402
from forge import PAIR, ROM, Base, apply, corners, figure, near, to_mesh  # noqa: E402

KITS = ["ronin", "drake", "halcyon", "nautilus", "solflor", "anubis"]
BATCH = 5
RHO, FILL, BULB = 1.27, .60, 45.0          # g/cm3 PETG; share of a part that is plastic; g for bulb and socket: assumed [measure]


def balance(solid, base, pose):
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
    c = (q["HD"] @ np.array([0, 0, -8, 1]))[:3]; g += BULB; p = (p + BULB * c) / g
    v = np.vstack(sole); z = v[:, 2].min(); f = v[v[:, 2] < z + 2.0][:, :2]; h = ConvexHull(f)
    d = -(h.equations[:, :2] @ p[:2] + h.equations[:, 2]); i = int(np.argmin(d)); n = h.equations[i, :2]
    return dict(mass=round(g), com=[round(x, 1) for x in p], margin=round(float(d.min()), 1), tip=round(float(np.degrees(np.arctan2(d.min(), p[2] - z))), 1),
                to="front" if n[1] < -.7 else "back" if n[1] > .7 else "side", height=round(float(p[2] - z)))


def check(parts, d, first):
    """What still overlaps in a batch of poses, the written parts against everything: (mm3, where)."""
    import trimesh
    from forge import to_man
    base = Base(parts); slim = {f[:-4]: apply(to_man(trimesh.load(os.path.join(d, f))), base.rest[f[:-4]]).simplify(0.06) for f in sorted(os.listdir(d)) if f[:-4] in base.rest}
    box = {n: np.array(s.bounding_box()) for n, s in slim.items()}; cor = {n: corners(slim.get(n, s)) for n, s in base.slim.items()}
    worst, where, seen = 0.0, None, {}
    for i in range(first, min(first + BATCH, len(ROM))):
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


def one(a):
    parts, out, key = a; lines = []
    base = Base(parts); kit = importlib.import_module("kits." + key).make(base); solid = kit.build(base, lines.append)
    d = os.path.join(out, key); os.makedirs(d, exist_ok=True)
    for f in os.listdir(d):
        os.remove(os.path.join(d, f)) if f.endswith(".stl") else None
    for n, s in solid.items():
        m = to_mesh(apply(s, np.linalg.inv(base.rest[n]))); assert m.is_watertight, (key, n); m.export(os.path.join(d, n + ".stl"))
    del kit.solid; worst, where = 0.0, None                         # in small batches, each in a process of its own: the memory goes back
    for i in range(0, len(ROM), BATCH):
        v, w = json.loads(subprocess.run([sys.executable, os.path.abspath(__file__), "--check", parts, d, str(i)], check=True, capture_output=True, text=True).stdout)
        if v > worst:
            worst, where = v, w
    lines.append("  worst new overlap %.1f mm3 %s" % (worst, where if worst else ""))
    r = dict(balance(solid, base, kit.pose), plain=balance({}, base, kit.pose), head=round(solid["CR"].volume() / 1000 * RHO, 1), overlap=round(worst, 1),
             added=round(sum(solid[n].volume() - base.at_rest[n].volume() for n in solid) / 1000 * RHO), size={n: [round(x) for x in to_mesh(s).extents] for n, s in solid.items()})
    json.dump(r, open(os.path.join(d, "report.json"), "w"), indent=1)
    json.dump(dict(key=key, title=kit.title, theme=kit.theme, colors=kit.colors, by_part=dict(kit.by_part, **{PAIR[k]: v for k, v in kit.by_part.items() if k in PAIR}), parts=sorted(solid), pose={k: np.asarray(v).tolist() for k, v in kit.pose.items()}), open(os.path.join(d, "kit.json"), "w"))
    lines.append("  " + json.dumps({k: v for k, v in r.items() if k != "size"}))
    return key, lines


if __name__ == "__main__":
    if sys.argv[1] == "--check":
        print(json.dumps(check(sys.argv[2], sys.argv[3], int(sys.argv[4])))); sys.exit()
    parts, out, want = sys.argv[1], sys.argv[2], sys.argv[3:] or KITS
    for k in want:                                          # one kit at a time, for the memory's sake
        key, lines = one((parts, out, k)); print(key); print("\n".join(lines), flush=True)
