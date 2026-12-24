"""Print folders for the kits: plates.py <single parts folder> <output folder of build.py> [kit ...]

Turns every piece of a lamp to the side that needs the least support and sorts them for a one-colour printer:
print/<KIT>/<colour-plastic>/single-parts/*.stl, and full beds of 220 x 220 mm. With ORCA_BASE set to a .3mf saved by your own OrcaSlicer, a bed is a ready
project with the presets of orca.py inside (1-frame.3mf, 2-armour.3mf ...); without it, a plain plate-<n>.stl. Every bed is sliced for grams and hours
(plates.json). print/ holds other people's geometry: it is not in git.
"""
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import orca
import trimesh
from forge import FRAME_R, INSERT, PAIR, REST, figure
from scipy.spatial import cKDTree

ORCA = "/Applications/OrcaSlicer.app/Contents/MacOS/OrcaSlicer"
HERE = pathlib.Path(__file__).resolve().parent
MAX_HOURS = 7.0                              # a shorter bed loses less when it fails
BED, HEIGHT, GAP, VER = 206.0, 235.0, 12.0, "2.5.4.0"
MACHINE = {"type": "machine", "name": "plain KE", "from": "user", "printer_technology": "FFF", "gcode_flavor": "klipper", "printable_area": ["0x0", "220x0", "220x220", "0x220"],
           "printable_height": "240", "machine_max_acceleration_x": ["8000"], "machine_max_acceleration_y": ["8000"], "machine_max_acceleration_extruding": ["8000"], "machine_max_acceleration_travel": ["8000"], "machine_max_speed_x": ["500"], "machine_max_speed_y": ["500"], "nozzle_diameter": ["0.4"], "printer_settings_id": "plain KE", "version": VER}
PROCESS = {"type": "process", "name": "plain", "print_settings_id": "plain", "from": "user", "layer_height": "0.2", "initial_layer_print_height": "0.2", "enable_support": "1", "support_type": "tree(auto)",
           "support_threshold_angle": "35", "skirt_loops": "0", "brim_type": "outer_only", "brim_width": "3", "wall_loops": "3", "sparse_infill_density": "12%", "top_shell_layers": "4", "bottom_shell_layers": "4", "version": VER,
           "outer_wall_speed": "120", "inner_wall_speed": "180", "sparse_infill_speed": "200", "internal_solid_infill_speed": "180", "top_surface_speed": "100", "gap_infill_speed": "80", "support_speed": "150", "travel_speed": "300",
           "bridge_speed": "40", "initial_layer_speed": "40", "initial_layer_infill_speed": "60", "default_acceleration": "5000", "outer_wall_acceleration": "3000", "travel_acceleration": "6000"}      # calm speeds for an Ender-3 V3 KE
FILAMENT = {"type": "filament", "name": "plain petg", "from": "user", "filament_type": ["PETG"], "filament_settings_id": ["plain petg"], "filament_diameter": ["1.75"], "filament_density": ["1.27"], "filament_max_volumetric_speed": ["12"], "version": VER}


def turns():
    r = trimesh.transformations.rotation_matrix
    base = [np.eye(4)] + [r(np.radians(a), x) for x, a in (((1, 0, 0), 180), ((1, 0, 0), 90), ((1, 0, 0), -90), ((0, 1, 0), 90), ((0, 1, 0), -90))]
    tilt = [r(np.radians(a), x) for x in ((1, 0, 0), (0, 1, 0)) for a in (-30, 30)]
    return base + [t @ b for b in base for t in tilt]


def mating(code, m, parts, rest):
    """Which faces of an armour part touch the frame: supports there would spoil the fit."""
    left = {v: k for k, v in PAIR.items()}.get(code, code); f = {"A04": "F20"}.get(code) or (INSERT[left][0] if left in INSERT and code[0] == "A" else "")
    if not f:
        return None
    f = [n if left == code else FRAME_R.get(n, n) for n in f.split() if n[0] == "F"]
    if not f:
        return None
    p = np.vstack([trimesh.transform_points(trimesh.sample.sample_surface(trimesh.load(parts / (n + ".stl")), 20000, seed=1)[0], np.linalg.inv(rest[code]) @ rest[n]) for n in f])
    return cKDTree(p).query(m.triangles_center)[0] < 1.2


def lay(m, touch=None):
    """The turn with the least face area hanging over air, counted against the area on the bed. Faces that touch the frame count four times."""
    best = None; own = []                                       # the part's own large flat faces, laid on the bed
    n, a = np.round(m.face_normals, 2), m.area_faces; u, k = np.unique(n, axis=0, return_inverse=True); w = np.bincount(k.ravel(), a)
    for i in np.argsort(-w)[:8]:
        if w[i] > 25:
            own.append(trimesh.geometry.align_vectors(m.face_normals[np.argmax(np.where(k.ravel() == i, a, 0))], (0, 0, -1)))
    for t in own + turns():
        n = m.face_normals @ t[:3, :3].T; z = (m.triangles_center @ t[:3, :3].T)[:, 2]; low = (m.vertices @ t[:3, :3].T)[:, 2].min()
        bed = m.area_faces[(n[:, 2] < -.99) & (z < low + .15)].sum(); air = (n[:, 2] < -.72) & (z > low + .3); hang = m.area_faces[air].sum() + (3 * m.area_faces[air & touch].sum() if touch is not None else 0); tall = np.ptp((m.vertices @ t[:3, :3].T)[:, 2])
        c = hang - .9 * min(bed, 900) + tall * 2 + (4000 if bed < 40 else 0)
        if best is None or c < best[0]:
            best = (c, t)
    m = m.copy(); m.apply_transform(best[1])
    w, d = m.extents[:2]
    if d > w:
        m.apply_transform(trimesh.transformations.rotation_matrix(np.pi / 2, (0, 0, 1)))
    m.apply_translation(-m.bounds[0]); return m


def pack(parts, gap=GAP):
    """Rows, deepest first. Returns plates of (name, mesh)."""
    plates, x, y, row = [[]], 0, 0, 0
    for n, m in sorted(parts, key=lambda p: -p[1].extents[1]):
        w, d = m.extents[:2]
        if x + w > BED:
            x, y, row = 0, y + row + gap, 0
        if y + d > BED:
            plates.append([]); x = y = row = 0
        m = m.copy(); m.apply_translation((x, y, 0)); plates[-1].append((n, m)); x += w + gap; row = max(row, d)
    return plates


def slice_one(stl, work, process="process.json"):
    out = work / stl.stem; out.mkdir(parents=True, exist_ok=True); log = out / "orca.log"
    cmd = [ORCA, "--debug", "3", "--logfile", str(log), "--datadir", str(work / ("data-" + stl.stem)), "--load-settings", "machine.json;" + process, "--load-filaments", "filament.json", "--slice", "0", "--outputdir", str(out), str(stl)]
    os.makedirs(work / ("data-" + stl.stem) / "system", exist_ok=True)
    for _ in range(2):                                          # the command line hangs now and then: one more try
        try:
            r = subprocess.run(cmd, cwd=work, capture_output=True, text=True, timeout=500); break
        except subprocess.TimeoutExpired:
            r = None
    g = next(iter(out.glob("*.gcode")), None)
    if r is None or r.returncode or g is None:
        return dict(sliced=False)
    code = g.read_text(errors="ignore"); text = (log.read_text(errors="ignore") if log.exists() else "") + r.stdout
    warn = sorted({w for w in ("floating regions", "floating cantilever", "empty layers", "outside") if w in text})
    a = re.search(r"filament used \[g\] *= *([\d.]+)", code); t = re.search(r"total estimated time: *([^\n;]+)", code) or re.search(r"estimated printing time \(normal mode\) *= *([^\n]+)", code)
    return dict(sliced=True, grams=round(float(a.group(1))), time=re.sub(r" ?\d+s$", "", t.group(1).strip()) if t else "", warnings=warn)


NAMES = {"A22": "chest", "A20": "waist-back", "A13": "waist-front", "A14": "abdomen", "A02": "neck-armour", "A04": "chest-inner", "HD": "head-housing", "HR": "head-ring", "HN": "head-neck-socket", "CR": "crown",
         "BOX": "joint-box", "LID": "joint-box-lid", "SB": "switch-box", "SL": "switch-box-lid", "GL": "hand-left", "GR": "hand-right",
         "F26": "hip-bar", "F08": "waist-frame", "F12": "abdomen-frame", "F20": "chest-frame", "F22": "neck-frame"}
PAIRS = {"shoulder": "A16 A17", "upper-arm": "A10 A11", "forearm": "A23 A24", "hip-cap": "A03 A08", "thigh": "A18 A19", "knee": "A07 A09", "shin": "A12 A15", "foot": "A05 A06", "toe": "A00 A01",
         "shoulder-frame": "F04 F25", "upper-arm-swivel": "F02 F10", "upper-arm-frame": "F09 F13", "elbow": "F21 F24", "forearm-frame": "F03 F05", "hip-frame": "F18 F15", "thigh-frame": "F19 F23", "knee-frame": "F06 F16",
         "shin-frame": "F14 F17", "ankle": "F00 F01"}
NAMES.update({c: "%s-%s" % (n, s) for n, p in PAIRS.items() for c, s in zip(p.split(), ("left", "right"))})
HOT = ("HD", "HR", "HN", "BOX", "LID")                       # near the bulb or round the joints: PETG, always
CAD = HERE.parent / "cad"; HANDS = HERE.parent / "hands"


def spool(K, n, use=None):
    """The folder a part belongs in: colour and plastic. Red is PETG on the owner's shelf; the other body colours are PLA."""
    c = K["colors"]
    if n in HOT:
        return ("white" if K["key"] in ("drake", "halcyon") else "black") + "-PETG" if n == "HR" else c["heat"] + "-PETG"
    use = use or K["by_part"].get(n, "frame" if n[0] in "FG" else "main"); col = c.get(use, "black")
    return col.replace(" ", "-") + ("-PETG" if col == "red" else "-PLA")


def everything(K, d, parts):
    """Every piece of one lamp: (code, readable name, spool, file, is it ours to change)."""
    out = [("CR", "crown", spool(K, "CR"), d / "CR.stl")]
    for n in NAMES:
        if n in ("CR", "SB", "SL"):
            continue
        fit = d / ("fit-" + n + ".stl")                     # an original part with extra room inside
        f = d / (n + ".stl") if n in K["parts"] else fit if fit.exists() else CAD / "joint-box-body.stl" if n == "BOX" else CAD / "joint-box-lid.stl" if n == "LID" else HANDS / (NAMES[n] + ".stl") if n[0] == "G" else parts / (n + ".stl")
        out.append((n, NAMES[n], spool(K, n), f))
    for n, e in K["extras"].items():
        out.append((n, NAMES[e["host"]] + "-trim" if "-" in n and n.split("-")[0] == e["host"] else n, spool(K, n, e["color"]), d / (n + ".stl")))
    for h in K["held"]:
        out.append((h["file"], h["file"][5:], spool(K, h["file"], h["color"]), d / (h["file"] + ".stl")))
    return out


COLOUR = {"black": "#222222", "red": "#C8191E", "white": "#F5F5F5", "orange": "#FF6A13", "yellow": "#F7C52D", "ice": "#9FD3EA", "brown": "#6B432A"}


def preset(sp, frame):
    """Process and filament preset for a folder like yellow-PLA."""
    petg = sp.endswith("PETG"); matte = sp.split("-")[0] in ("yellow", "ice")
    return "Olivaw Frame 0.28mm" if frame else "Olivaw Armour 0.20mm " + ("PETG" if petg else "PLA"), "Olivaw Rapid PETG" if sp == "white-PETG" else "PETG" if petg else "Olivaw Matte PLA" if matte else "Olivaw PLA+"


TRY = ("A04", "A18")                                        # the inner chest and one thigh: the pieces that needed sanding on the first lamp


def hours(t):
    return sum(float(v) * {"d": 24, "h": 1, "m": 1 / 60, "s": 0}[u] for v, u in re.findall(r"(\d+)([dhms])", t))


def split(p, n):
    """n groups of about the same plastic, biggest piece first."""
    g = [[] for _ in range(n)]
    for q in sorted(p, key=lambda q: -abs(q[1].volume)):
        min(g, key=lambda b: sum(abs(m.volume) for _, m in b)).append(q)
    return [b for b in g if b]


def beds(items, gap=GAP, cuts={}):
    """The frame alone, then a small bed to try the fit, then everything else: (file name, frame?, [(name, mesh)]). cuts: armour bed -> into how many."""
    kind = lambda c: "frame" if c[0] == "F" else "try-the-fit" if c in TRY else "armour"; out = []
    for k in ("frame", "try-the-fit", "armour"):
        some = [(n, m) for c, n, m in items if kind(c) == k]
        if some and k == "armour" and cuts:
            out += [(k, p) for b in split(some, cuts["armour"]) for p in pack(b, gap)]
        elif some:
            out += [(k, p) for p in pack(some, GAP if k == "frame" else gap)]
    return [("%d-%s" % (i, k), k == "frame", p) for i, (k, p) in enumerate(out, 1)]


def main(parts, out, want):
    out, parts = pathlib.Path(out), pathlib.Path(parts); work = pathlib.Path(tempfile.mkdtemp(prefix="armour-slice-")); root = HERE.parents[1] / "print"; base = os.environ.get("ORCA_BASE"); rest = figure(REST)[0]
    for n, p in (("machine", MACHINE), ("process", PROCESS), ("bare", dict(PROCESS, enable_support="0")), ("filament", FILAMENT)):
        (work / (n + ".json")).write_text(json.dumps(p))
    for key in want:
        d = out / key; K = json.loads((d / "kit.json").read_text()); by, jobs, res = {}, [], []
        dest = root / K["title"]
        if dest.exists():                                    # only ever holds what this script wrote
            shutil.rmtree(dest)
        for code, name, sp, f in everything(K, d, parts):
            whole = trimesh.load(f); bits = whole.split(only_watertight=False) if name.endswith("-trim") else [whole]      # a trim can be several loose pieces
            for i, b in enumerate(bits, 1):
                one = name if len(bits) == 1 else "%s-%d" % (name, i)
                if code[0] == "F":                           # the frame lies as its author laid it: its joints are known to fit that way
                    m = b.copy(); m.apply_translation(-m.bounds[0])
                else:
                    m = lay(b, mating(code, b, parts, rest))
                assert max(m.extents[:2]) < BED and m.extents[2] < HEIGHT, (key, one, m.extents)
                g = dest / sp / "single-parts"; g.mkdir(parents=True, exist_ok=True); assert not (g / (one + ".stl")).exists(), one
                m.export(g / (one + ".stl")); by.setdefault(sp, []).append((code, one, m))
                if code == "CR":
                    os.makedirs(HERE / "crowns", exist_ok=True); m.export(HERE / "crowns" / f"{key}-crown.stl")          # wholly ours, so it is in the repository
                    c = work / f"{key}-CR.stl"; m.export(c); jobs.append(("crown alone", c, ["CR"], None))
        def sheet(sp, items, gap, cuts):
            jobs = []
            label = {n: c for c, n, _ in items}
            for i, (title, frame, p) in enumerate(beds(items, gap, cuts), 1):
                mid = (np.array([220, 220]) - np.max([m.bounds[1][:2] for _, m in p], axis=0)) / 2
                for _, m in p:
                    m.apply_translation((*mid, 0))
                names = [label[n] for n, _ in p]
                if base:
                    sheets = [(sp, title)] + ([(sp.replace("PLA", "PETG"), "frame-instead-of-PLA-%d" % i)] if frame and sp == "white-PLA" else [])
                    for to, t in sheets:
                        f = dest / to / (t + ".3mf"); f.parent.mkdir(parents=True, exist_ok=True); process, plastic = preset(to, frame)
                        orca.project(f, [(n, m, {"sparse_infill_density": "100%"} if label[n] in ("A00", "A01", "A05", "A06") else {}) for n, m in p], orca.settings(base, process, plastic, COLOUR[to.split("-")[0]]))
                        if to == sp:
                            jobs.append((sp, f, names, process))
                else:
                    f = dest / sp / f"plate-{i}.stl"; trimesh.util.concatenate([m for _, m in p]).export(f); jobs.append((sp, f, names, None))
            return jobs

        def cut(j):
            sp, f, _, process = j
            if process:
                r = orca.slice_project(f, work / key); b = r.pop("back", {}); w = orca.PROCESS[process]
                for k, v in w.items():                       # what OrcaSlicer really used must be what the preset says
                    assert not b or set(b.get(k, "missing").split(",")) == {v}, (f.name, k, v, b.get(k))
                return r
            c = shutil.copy(f, work / f"{key}-{sp.replace(' ', '-')}-{f.stem}-job.stl"); return slice_one(pathlib.Path(c), work, "bare.json" if sp == "crown alone" else "process.json")
        def spoolful(sp):
            """One colour. Supports of neighbours sometimes meet: then once more, with more air between the pieces."""
            gap, cuts = GAP, {}
            for _ in range(7):
                for f in (dest / sp).glob("[0-9]*.3mf"):
                    f.unlink()
                js = sheet(sp, by[sp], gap, cuts); rs = [cut(j) for j in js]
                long = [hours(r["time"]) for j, r in zip(js, rs) if r["sliced"] and "armour" in j[1].name]
                if any("conflict" in r.get("log", "") for r in rs):
                    gap += 6
                elif base and any(h > MAX_HOURS and len(j[2]) > 1 for h, j in zip(long, [j for j in js if "armour" in j[1].name])):
                    cuts = {"armour": max(cuts.get("armour", 1) + 1, int(np.ceil(sum(long) / (MAX_HOURS - .8))))}
                else:
                    break
            return list(zip(js, rs))
        with ThreadPoolExecutor(2) as ex:
            for part in [[(jobs[0], cut(jobs[0]))]] + list(ex.map(spoolful, by)):
                for (sp, f, names, _), r in part:
                    r["warnings"] = [] if sp == "crown alone" else r.get("warnings", [])
                    res.append(dict(r, spool=sp, file=f.name, parts=names)); print(key, sp, f.name, r, len(names), "parts", flush=True)
        (d / "plates.json").write_text(json.dumps(res, indent=1))
        rows = {}
        for r in res:
            if r["spool"] != "crown alone":
                rows.setdefault(r["spool"], []).append("  %s: %s g, %s, %d parts" % (r["file"], r.get("grams"), r.get("time"), len(r["parts"])))
        (dest / "READ-ME.txt").write_text(NOTE % (K["title"], K["theme"], "\n\n".join(s + "\n" + "\n".join(v) for s, v in sorted(rows.items()))))


NOTE = """%s, %s

One folder per spool. Open a numbered .3mf in OrcaSlicer, choose your own printer if it asks, slice, print: the settings are inside.
single-parts holds the same pieces one by one, already turned. For those, pick the preset yourself:
  frame pieces: Olivaw Frame 0.28mm, no supports.   all others: Olivaw Armour 0.20mm PLA or PETG, tree supports.   feet and toes: 100 %% infill.
Never scale a piece: the joints only fit at 100 %%.
PETG folders are PETG only: those parts sit near the bulb or hold the wiring. frame-instead-of-PLA-N.3mf, if there, is the same white frame for white PETG: print one of the two.
Private use: most pieces contain other people's designs (see LICENSES.md).

%s
"""


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3:] or ["cathedral", "kitsune", "ronin", "drake", "halcyon", "nautilus", "solflor", "anubis"])
