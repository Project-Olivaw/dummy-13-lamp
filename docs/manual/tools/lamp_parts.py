"""Splits the owner's plate files into single parts for the pictures: lamp_parts.py <plates folder> <output folder>.

The plates are other people's designs (see LICENSES.md), so they are read from outside this
repository and nothing of them is written into it except the rendered pictures.
"""
import os
import re
import sys
import xml.etree.ElementTree as ET
import zipfile

import numpy as np
import trimesh

NS = "{http://schemas.microsoft.com/3dmanufacturing/core/2015/02}"
LAMP = {"dummy-13-lamp-backpack": "BP", "dummy-13-lamp-head-neck-socket": "HN", "dummy-13-lamp-head-ring": "HR",
        "dummy-13-lamp-gu10-socket-housing": "HD", "dummy-13-lamp-backpack-wire-hole-cover": "HC"}
FIGURE = {"250-male-frame": "F", "250-basic-male-armor": "A"}


def meshes(path):
    with zipfile.ZipFile(path) as z:
        for n in z.namelist():
            if not n.startswith("3D/Objects/"):
                continue
            m = ET.fromstring(z.read(n)).find(".//" + NS + "mesh")
            v = np.array([[float(a.get(k)) for k in "xyz"] for a in m.find(NS + "vertices")])
            t = np.array([[int(a.get(k)) for k in ("v1", "v2", "v3")] for a in m.find(NS + "triangles")])
            yield re.sub(r"\.stl_\d+$", "", os.path.basename(n)[:-6]), trimesh.Trimesh(v, t, process=True)


def main(plates, out):
    os.makedirs(out, exist_ok=True)
    n = 0
    for f in sorted(os.listdir(plates)):
        if not f.endswith(".3mf"):
            continue
        for name, mesh in meshes(os.path.join(plates, f)):
            if name in LAMP:
                mesh.export(os.path.join(out, LAMP[name] + ".stl")); n += 1
            elif name in FIGURE:
                parts = sorted(mesh.split(only_watertight=False), key=lambda b: (round(b.bounds[0][0]), b.bounds[0][1]))
                for i, p in enumerate(parts):
                    p.apply_translation(-p.bounds.mean(0)); p.export(os.path.join(out, "%s%02d.stl" % (FIGURE[name], i))); n += 1
            else:
                print("left out (licence not known):", name)
    assert n == 57, "expected 27 frame, 25 armour and 5 lamp parts, got %d" % n


main(*sys.argv[1:3])
