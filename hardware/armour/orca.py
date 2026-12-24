"""OrcaSlicer presets and ready projects for the lamp, for a Creality Ender-3 V3 KE.

    orca.py install <a .3mf saved by your OrcaSlicer>      adds the presets below to OrcaSlicer. Close the app first. Nothing of yours is changed.

The .3mf gives the printer's full settings, so ball joints keep the size compensation they were first printed with. plates.py uses the same file
through the variable ORCA_BASE. Only what is listed here is different.
"""
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys
import time
import zipfile

ORCA = "/Applications/OrcaSlicer.app/Contents/MacOS/OrcaSlicer"
USER = pathlib.Path.home() / "Library/Application Support/OrcaSlicer/user/default"
PARENT = "0.20mm Standard @Creality Ender3V3KE"
CALM = {"outer_wall_speed": "120", "inner_wall_speed": "200", "top_surface_speed": "120", "initial_layer_speed": "40", "initial_layer_infill_speed": "60", "overhang_2_4_speed": "40", "overhang_3_4_speed": "25",
        "overhang_4_4_speed": "10", "bridge_speed": "35", "outer_wall_acceleration": "2500", "elefant_foot_compensation": "0.15", "wall_loops": "3", "top_shell_layers": "5", "xy_contour_compensation": "0", "xy_hole_compensation": "0.025"}
SUPPORT = {"enable_support": "1", "support_type": "tree(auto)", "support_style": "default", "support_threshold_angle": "30", "support_interface_top_layers": "3", "support_interface_spacing": "0.2", "support_object_xy_distance": "0.5"}
PROCESS = {
    "Olivaw Armour 0.20mm PLA": dict(CALM, **SUPPORT, layer_height="0.2", sparse_infill_density="12%", sparse_infill_pattern="gyroid", support_top_z_distance="0.2", brim_type="auto_brim"),
    "Olivaw Armour 0.20mm PETG": dict(CALM, **SUPPORT, layer_height="0.2", sparse_infill_density="12%", sparse_infill_pattern="gyroid", support_top_z_distance="0.24", brim_type="auto_brim"),
    # the frame's balls and sockets fitted at 0.28 mm: only stronger walls and a cleaner first layer change
    "Olivaw Frame 0.28mm": dict(CALM, layer_height="0.28", enable_support="0", sparse_infill_density="25%", sparse_infill_pattern="gyroid", brim_type="no_brim"),
}
PLA = {"nozzle_temperature": "220", "nozzle_temperature_initial_layer": "220", "hot_plate_temp": "60", "hot_plate_temp_initial_layer": "60", "textured_plate_temp": "60", "textured_plate_temp_initial_layer": "60",
       "filament_max_volumetric_speed": "12", "filament_flow_ratio": "0.98", "enable_pressure_advance": "1", "pressure_advance": "0.04", "fan_min_speed": "100", "fan_max_speed": "100", "overhang_fan_speed": "100",
       "close_fan_the_first_x_layers": "1", "slow_down_layer_time": "8"}
FILAMENT = {"Olivaw PLA+": ("Elegoo PLA+ @System", PLA), "Olivaw Matte PLA": ("Elegoo PLA Matte @System", dict(PLA, nozzle_temperature="215", nozzle_temperature_initial_layer="215"))}
RAPID = {"nozzle_temperature": "250", "nozzle_temperature_initial_layer": "250", "hot_plate_temp": "75", "hot_plate_temp_initial_layer": "75", "textured_plate_temp": "75", "textured_plate_temp_initial_layer": "75",
         "filament_max_volumetric_speed": "12", "filament_flow_ratio": "0.98", "enable_pressure_advance": "1", "pressure_advance": "0.052", "fan_min_speed": "30", "fan_max_speed": "80", "slow_down_layer_time": "12"}
FILAMENT["Olivaw Rapid PETG"] = ("Elegoo Rapid PETG @System", RAPID)      # the white spool; the same numbers as olivaw-makerkit/kit/print/presets.toml
PLA_ONLY = {"filament_type": "PLA", "filament_density": "1.24", "nozzle_temperature_range_low": "190", "nozzle_temperature_range_high": "240", "filament_ids": ""}


def like(old, v):
    return [v] * max(1, len(old)) if isinstance(old, list) else v


def settings(base, process, plastic, colour="#FFFFFF"):
    """The base project's settings with our process, and with PLA instead of its filament where needed."""
    d = json.loads(zipfile.ZipFile(base).read("Metadata/project_settings.config"))
    new = dict(PROCESS[process]); fil = d["filament_settings_id"][0]
    if plastic != "PETG":
        fil = plastic; new.update(FILAMENT[plastic][1]); new.update({"filament_ids": ""} if "PETG" in plastic else PLA_ONLY)
    for k, v in new.items():
        assert k in d, k; d[k] = like(d[k], v)
    d["print_settings_id"], d["filament_settings_id"], d["filament_colour"] = process, [fil], [colour]
    own = lambda q: ";".join(sorted(q))
    d["inherits_group"] = [PARENT, "" if plastic == "PETG" else FILAMENT[plastic][0], d["inherits_group"][-1]]
    d["different_settings_to_system"] = [own(PROCESS[process]), "" if plastic == "PETG" else own(FILAMENT[plastic][1]), d["different_settings_to_system"][-1]]
    return d


def project(path, parts, conf):
    """Writes a .3mf with one object per part: (name, mesh placed on the bed, settings of its own)."""
    obj, item, cfg, inst, asm = [], [], [], [], []
    for i, (name, m, own) in enumerate(parts):
        a, b = 2 * i + 1, 2 * i + 2; lo, hi = m.bounds; c = (lo + hi) / 2; v = m.vertices - c
        obj.append('<object id="%d" type="model"><mesh><vertices>%s</vertices><triangles>%s</triangles></mesh></object><object id="%d" type="model"><components><component objectid="%d" transform="1 0 0 0 1 0 0 0 1 0 0 0"/></components></object>' % (
            a, "".join('<vertex x="%.5f" y="%.5f" z="%.5f"/>' % tuple(p) for p in v), "".join('<triangle v1="%d" v2="%d" v3="%d"/>' % tuple(t) for t in m.faces), b, a))
        item.append('<item objectid="%d" transform="1 0 0 0 1 0 0 0 1 %.5f %.5f %.5f" printable="1"/>' % (b, *c))
        cfg.append('<object id="%d"><metadata key="name" value="%s"/><metadata key="extruder" value="1"/>%s<part id="%d" subtype="normal_part"><metadata key="name" value="%s"/><metadata key="matrix" value="1 0 0 0 0 1 0 0 0 0 1 0 0 0 0 1"/></part></object>' % (
            b, name, "".join('<metadata key="%s" value="%s"/>' % kv for kv in own.items()), a, name))
        inst.append('<model_instance><metadata key="object_id" value="%d"/><metadata key="instance_id" value="0"/><metadata key="identify_id" value="%d"/></model_instance>' % (b, 100 + i))
        asm.append('<assemble_item object_id="%d" instance_id="0" transform="1 0 0 0 1 0 0 0 1 %.5f %.5f %.5f" offset="0 0 0"/>' % (b, *c))
    head = '<?xml version="1.0" encoding="UTF-8"?>\n'
    files = {
        "[Content_Types].xml": head + '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/></Types>',
        "_rels/.rels": head + '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Target="/3D/3dmodel.model" Id="rel-1" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>',
        "3D/3dmodel.model": head + '<model unit="millimeter" xml:lang="en-US" xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02" xmlns:BambuStudio="http://schemas.bambulab.com/package/2021">'
        '<metadata name="Application">BambuStudio-02.08.01.55</metadata><metadata name="OrcaSlicer">2.5.4</metadata><metadata name="BambuStudio:3mfVersion">1</metadata><resources>%s</resources><build>%s</build></model>' % ("".join(obj), "".join(item)),
        "Metadata/project_settings.config": json.dumps(conf, indent=1),
        "Metadata/model_settings.config": head + '<config>%s<plate><metadata key="plater_id" value="1"/><metadata key="plater_name" value=""/><metadata key="locked" value="false"/>%s</plate><assemble>%s</assemble></config>' % ("".join(cfg), "".join(inst), "".join(asm))}
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        for n, t in files.items():
            z.writestr(n, t)


def slice_project(path, work):
    """Slices the project exactly as saved. Grams, time, warnings, and settings read back from the G-code."""
    out = pathlib.Path(work) / ("g-" + path.parent.name + "-" + path.stem); shutil.rmtree(out, ignore_errors=True); out.mkdir(parents=True); data = out / "data"; (data / "system").mkdir(parents=True, exist_ok=True); r = None
    for _ in range(2):                                          # the command line hangs now and then: one more try
        try:
            r = subprocess.run([ORCA, "--debug", "5", "--datadir", str(data), "--slice", "0", "--outputdir", str(out), str(path)], cwd=out, capture_output=True, text=True, timeout=300); break
        except subprocess.TimeoutExpired:
            r = None
    g = next(iter(out.glob("*.gcode")), None); said = (r.stdout + r.stderr if r else "timeout") + "".join(p.read_text(errors="ignore") for p in out.glob("*.log"))
    if r is None or r.returncode or g is None:
        return dict(sliced=False, log=" ".join(re.findall(r"(?:conflicts found|slicing warnings:)[^\n]*", said))[:300])
    code = g.read_text(errors="ignore"); back = dict(re.findall(r"^; (\w+) = (.*)$", code, re.M)); t = re.search(r"estimated printing time \(normal mode\) *= *([^\n;]+)", code)
    return dict(sliced=True, grams=round(float(re.search(r"filament used \[g\] *= *([\d.]+)", code).group(1))), time=re.sub(r" ?\d+s$", "", t.group(1).strip()) if t else "",
                warnings=sorted(set(re.findall(r"found slicing warnings: *([^\n]*)", said))), back=back)


def install(base):
    if subprocess.run(["pgrep", "-x", "OrcaSlicer"], capture_output=True).returncode == 0:
        sys.exit("Close OrcaSlicer first: it writes its presets when it quits.")
    d = json.loads(zipfile.ZipFile(base).read("Metadata/project_settings.config")); now = int(time.time())
    for folder, presets in (("process", {n: (PARENT, v, "print_settings_id") for n, v in PROCESS.items()}), ("filament", {n: (p, v, "filament_settings_id") for n, (p, v) in FILAMENT.items()})):
        (USER / folder).mkdir(parents=True, exist_ok=True)
        for n, (parent, v, sid) in presets.items():
            j = {"from": "User", "inherits": parent, "name": n, sid: [n] if folder == "filament" else n, "version": "2.3.2.60" if folder == "process" else "2.4.0.32", **{k: like(d[k], x) for k, x in v.items()}}
            if folder == "process":
                j.update(print_extruder_id=["1"], print_extruder_variant=["Direct Drive Standard"])
            (USER / folder / (n + ".json")).write_text(json.dumps(j, indent=4, sort_keys=True)); (USER / folder / (n + ".info")).write_text("sync_info = \nuser_id = \nsetting_id = \nbase_id = \nupdated_time = %d\n" % now); print(folder, n)


if __name__ == "__main__":
    install(sys.argv[2]) if sys.argv[1:2] == ["install"] and len(sys.argv) == 3 else sys.exit(__doc__)
