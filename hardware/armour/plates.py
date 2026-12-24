"""Print plates for the kits: plates.py <output folder of build.py> [kit ...]

Turns every changed part to the side that needs the least support, lays the parts out by colour on a 220 x 220 mm bed
(plate-<colour>-<n>.stl), and slices each plate with OrcaSlicer, tree supports on, for grams and hours (plates.json).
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
    best = None
    for t in turns():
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


def main(out, want):
    out = pathlib.Path(out); work = pathlib.Path(tempfile.mkdtemp(prefix="armour-slice-")); jobs = []
    for n, p in (("machine", MACHINE), ("process", PROCESS), ("bare", dict(PROCESS, enable_support="0")), ("filament", FILAMENT)):
        (work / (n + ".json")).write_text(json.dumps(p))
    for key in want:
        d = out / key; K = json.loads((d / "kit.json").read_text()); by = {}
        for f in d.glob("plate-*.stl"):
            f.unlink()
        for n in K["parts"]:
            m = lay(trimesh.load(d / (n + ".stl"))); assert max(m.extents[:2]) < BED and m.extents[2] < HEIGHT, (key, n, m.extents)
            by.setdefault(K["by_part"].get(n, "main"), []).append((n, m))
        for c, parts in by.items():
            for i, p in enumerate(pack(parts), 1):
                f = d / f"plate-{c}-{i}.stl"; trimesh.util.concatenate([m for _, m in p]).export(f); jobs.append((key, c, f, [n for n, _ in p]))
        f = work / f"{key}-CR.stl"; m = lay(trimesh.load(d / "CR.stl")); m.export(f); os.makedirs(HERE / "crowns", exist_ok=True); m.export(HERE / "crowns" / f"{key}-crown.stl")
        jobs.append((key, "crown alone", f, ["CR"]))          # weighed without supports; wholly ours, so it is in the repository
    res = {}
    with ThreadPoolExecutor(1) as ex:
        for (key, c, f, names), r in zip(jobs, ex.map(lambda j: slice_one(pathlib.Path(shutil.copy(j[2], work / f"job-{j[0]}-{j[2].name}")), work, "bare.json" if j[1] == "crown alone" else "process.json"), jobs)):
            r.update(warnings=[] if c == "crown alone" else r.get("warnings")); res.setdefault(key, []).append(dict(r, colour=c, file=f.name, parts=names)); print(key, c, f.name, r, len(names), "parts", flush=True)
    for key, r in res.items():
        (out / key / "plates.json").write_text(json.dumps(r, indent=1))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2:] or ["ronin", "drake", "halcyon", "nautilus", "solflor", "anubis"])
