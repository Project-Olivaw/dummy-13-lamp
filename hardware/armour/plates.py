"""Print folders for the kits: plates.py <single parts folder> <output folder of build.py> [kit ...]

Turns every piece of a lamp to the side that needs the least support and sorts them for a one-colour printer:
print/<KIT>/<colour-plastic>/single-parts/*.stl, and plate-<n>.stl laid out for a 220 x 220 mm bed. Each plate is sliced
with OrcaSlicer, tree supports on, for grams and hours (plates.json). print/ holds other people's geometry: it is not in git.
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
import trimesh

ORCA = "/Applications/OrcaSlicer.app/Contents/MacOS/OrcaSlicer"
HERE = pathlib.Path(__file__).resolve().parent
BED, HEIGHT, GAP, VER = 206.0, 235.0, 9.0, "2.5.4.0"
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


def lay(m):
    """The turn with the least face area hanging over air, counted against the area on the bed."""
    best = None; own = []                                       # the part's own large flat faces, laid on the bed
    n, a = np.round(m.face_normals, 2), m.area_faces; u, k = np.unique(n, axis=0, return_inverse=True); w = np.bincount(k.ravel(), a)
    for i in np.argsort(-w)[:8]:
        if w[i] > 25:
            own.append(trimesh.geometry.align_vectors(m.face_normals[np.argmax(np.where(k.ravel() == i, a, 0))], (0, 0, -1)))
    for t in own + turns():
        n = m.face_normals @ t[:3, :3].T; z = (m.triangles_center @ t[:3, :3].T)[:, 2]; low = (m.vertices @ t[:3, :3].T)[:, 2].min()
        bed = m.area_faces[(n[:, 2] < -.99) & (z < low + .15)].sum(); hang = m.area_faces[(n[:, 2] < -.72) & (z > low + .3)].sum(); tall = np.ptp((m.vertices @ t[:3, :3].T)[:, 2])
        c = hang - .9 * min(bed, 900) + tall * 2 + (4000 if bed < 40 else 0)
        if best is None or c < best[0]:
            best = (c, t)
    m = m.copy(); m.apply_transform(best[1])
    w, d = m.extents[:2]
    if d > w:
        m.apply_transform(trimesh.transformations.rotation_matrix(np.pi / 2, (0, 0, 1)))
    m.apply_translation(-m.bounds[0]); return m


def pack(parts):
    """Rows, deepest first. Returns plates of (name, mesh)."""
    plates, x, y, row = [[]], 0, 0, 0
    for n, m in sorted(parts, key=lambda p: -p[1].extents[1]):
        w, d = m.extents[:2]
        if x + w > BED:
            x, y, row = 0, y + row + GAP, 0
        if y + d > BED:
            plates.append([]); x = y = row = 0
        m = m.copy(); m.apply_translation((x, y, 0)); plates[-1].append((n, m)); x += w + GAP; row = max(row, d)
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
        f = d / (n + ".stl") if n in K["parts"] else CAD / "joint-box-body.stl" if n == "BOX" else CAD / "joint-box-lid.stl" if n == "LID" else HANDS / (NAMES[n] + ".stl") if n[0] == "G" else parts / (n + ".stl")
        out.append((n, NAMES[n], spool(K, n), f))
    for n, e in K["extras"].items():
        out.append((n, NAMES[e["host"]] + "-trim" if "-" in n and n.split("-")[0] == e["host"] else n, spool(K, n, e["color"]), d / (n + ".stl")))
    for h in K["held"]:
        out.append((h["file"], h["file"][5:], spool(K, h["file"], h["color"]), d / (h["file"] + ".stl")))
    return out


def main(parts, out, want):
    out, parts = pathlib.Path(out), pathlib.Path(parts); work = pathlib.Path(tempfile.mkdtemp(prefix="armour-slice-")); root = HERE.parents[1] / "print"
    for n, p in (("machine", MACHINE), ("process", PROCESS), ("bare", dict(PROCESS, enable_support="0")), ("filament", FILAMENT)):
        (work / (n + ".json")).write_text(json.dumps(p))
    for key in want:
        d = out / key; K = json.loads((d / "kit.json").read_text()); by, jobs, res = {}, [], []
        dest = root / K["title"]
        if dest.exists():                                    # only ever holds what this script wrote
            shutil.rmtree(dest)
        todo = []
        for code, name, sp, f in everything(K, d, parts):
            whole = trimesh.load(f); bits = whole.split(only_watertight=False) if name.endswith("-trim") else [whole]      # a trim can be several loose pieces
            todo += [(code, name if len(bits) == 1 else "%s-%d" % (name, i), sp, b) for i, b in enumerate(bits, 1)]
        for code, name, sp, m in todo:
            m = lay(m); assert max(m.extents[:2]) < BED and m.extents[2] < HEIGHT, (key, name, m.extents)
            g = dest / sp / "single-parts"; g.mkdir(parents=True, exist_ok=True); assert not (g / (name + ".stl")).exists(), name
            m.export(g / (name + ".stl")); by.setdefault(sp, []).append((code, name, m))
            if code == "CR":
                os.makedirs(HERE / "crowns", exist_ok=True); m.export(HERE / "crowns" / f"{key}-crown.stl")          # wholly ours, so it is in the repository
                c = work / f"{key}-CR.stl"; m.export(c); jobs.append(("crown alone", c, ["CR"], "bare.json"))
        for sp, items in by.items():
            label = {n: c for c, n, _ in items}
            for i, p in enumerate(pack([(n, m) for _, n, m in items]), 1):
                f = dest / sp / f"plate-{i}.stl"; trimesh.util.concatenate([m for _, m in p]).export(f); jobs.append((sp, f, [label[n] for n, _ in p], "process.json"))
        copies = [pathlib.Path(shutil.copy(j[1], work / f"{key}-{j[0].replace(' ', '-')}-{j[1].stem}-job.stl")) for j in jobs]
        with ThreadPoolExecutor(2) as ex:
            for (sp, f, names, _), r in zip(jobs, ex.map(lambda q: slice_one(q[0], work, q[1][3]), zip(copies, jobs))):
                r["warnings"] = [] if sp == "crown alone" else r.get("warnings", [])
                res.append(dict(r, spool=sp, file=f.name, parts=names)); print(key, sp, f.name, {k: v for k, v in r.items()}, len(names), "parts", flush=True)
        (d / "plates.json").write_text(json.dumps(res, indent=1))
        rows = {}
        for r in res:
            if r["spool"] != "crown alone":
                rows.setdefault(r["spool"], []).append("  %s: %s g, %s, %d parts" % (r["file"], r.get("grams"), r.get("time"), len(r["parts"])))
        (dest / "READ-ME.txt").write_text("%s, %s\n\nOne folder per spool. Open a plate-N.stl in OrcaSlicer, or drag in single parts and press Arrange.\nEverything is already turned for printing. 0.2 mm layers, 3 walls, 12 %% infill, tree supports, 3 mm brim.\nFeet and toes: 100 %% infill. PETG folders are PETG only: those parts sit near the bulb or hold the wiring.\nPrivate use: most pieces contain other people's designs (see LICENSES.md).\n\n%s\n"
                                          % (K["title"], K["theme"], "\n\n".join(s + "\n" + "\n".join(v) for s, v in sorted(rows.items()))))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3:] or ["cathedral", "kitsune", "ronin", "drake", "halcyon", "nautilus", "solflor", "anubis"])
