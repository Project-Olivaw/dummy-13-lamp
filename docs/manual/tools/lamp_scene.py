"""Blender helpers for the manual's pictures: load a part, dress it, draw arrows and labels.
Runs inside Blender's Python (see ../pictures.sh). Labels and arrows are written to a JSON file
next to each picture and drawn on top by lamp_labels.py, which has the brand's typeface."""
import json
import os
import sys

import bpy
import numpy as np
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Matrix, Vector

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
CAD = os.path.join(ROOT, "hardware", "cad")
PARTS, RAW = os.environ["LAMP_PARTS"], os.environ["LAMP_RAW"]
RED, BLACK, PALE = (0.73, 0.02, 0.025), (0.022, 0.022, 0.026), (0.62, 0.62, 0.62)
CERAMIC, BULB, GLASS = (0.86, 0.85, 0.82), (0.75, 0.76, 0.78), (1.0, 0.93, 0.75)
CORD, LIVE, NEUTRAL, SLEEVE = (0.03, 0.03, 0.035), (0.03, 0.03, 0.035), (0.8, 0.8, 0.78), (0.95, 0.17, 0.02)
CLEAR, ORANGE, TIE, METAL = (0.75, 0.85, 0.9), (0.95, 0.17, 0.02), (0.85, 0.75, 0.1), (0.75, 0.6, 0.25)
OWN = {"BOX": "joint-box-body", "LID": "joint-box-lid", "PEG": "joint-box-peg-test",
       "SB": "switch-box-body", "SL": "switch-box-lid", "SG": "switch-box-fit-gauge",
       "GL": "../hands/hand-left", "GR": "../hands/hand-right"}


def default_color(n):
    if n in ("SB", "SL", "SG"):
        return (0.07, 0.07, 0.08)
    if n in ("GL", "GR"):
        return BLACK
    if n in OWN or n in ("HD", "BP"):
        return RED
    return RED if n[0] == "A" else BLACK


class Shot:
    def __init__(self, name, view, center, scale, size=(1500, 1050), mode="line"):
        bpy.ops.wm.read_factory_settings(use_empty=True)
        self.name, self.mode, self.marks = name, mode, []
        s = self.s = bpy.context.scene
        s.world = bpy.data.worlds.new("w")
        s.render.resolution_x, s.render.resolution_y = size
        cd = bpy.data.cameras.new("cam"); cd.type = "ORTHO"; cd.ortho_scale = scale; cd.clip_end = 9000
        self.cam = bpy.data.objects.new("cam", cd); s.collection.objects.link(self.cam); s.camera = self.cam
        d = Vector(view).normalized()
        self.cam.location = Vector(center) + d * 2500
        self.cam.rotation_euler = (-d).to_track_quat("-Z", "Y").to_euler()
        s.view_settings.view_transform = "Standard"
        if mode == "line":
            s.render.engine = "BLENDER_WORKBENCH"; s.display.render_aa = "16"
            sh = s.display.shading
            sh.light, sh.color_type, sh.show_cavity, sh.cavity_type = "STUDIO", "OBJECT", True, "BOTH"
            sh.show_object_outline, sh.object_outline_color = True, (0.05, 0.05, 0.05)
            sh.show_shadows = False
            s.world.color = (1, 1, 1); s.render.film_transparent = True

    def _dress(self, o, color, glow=0.0, rough=0.45, alpha=1.0):
        o.color = (*color, alpha)
        if self.mode != "line":
            m = bpy.data.materials.new(o.name); m.use_nodes = True
            b = m.node_tree.nodes["Principled BSDF"]
            b.inputs["Base Color"].default_value = (*color, 1); b.inputs["Roughness"].default_value = rough
            if glow:
                b.inputs["Emission Color"].default_value = (*color, 1); b.inputs["Emission Strength"].default_value = glow
            o.data.materials.clear(); o.data.materials.append(m)
        return o

    def part(self, n, m=None, color=None, pale=False, lift=(0, 0, 0)):
        path = os.path.join(CAD, OWN[n] + ".stl") if n in OWN else os.path.join(PARTS, n + ".stl")
        bpy.ops.wm.stl_import(filepath=path)
        o = bpy.context.object; o.name = n
        m = (np.eye(4) if m is None else np.array(m, float)).copy()
        m[:3, 3] += np.asarray(lift, float)
        o.matrix_world = Matrix(m.tolist())
        return self._dress(o, PALE if pale else (color or default_color(n)))

    def lathe(self, profile, m, color, glow=0.0, n=64, name="lathe"):
        """profile: (radius, z) from one end to the other."""
        a = np.linspace(0, 2 * np.pi, n, endpoint=False)
        v = [(r * np.cos(t), r * np.sin(t), z) for r, z in profile for t in a]
        f = [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(len(profile) - 1) for j in range(n)]
        f += [tuple(range(n))[::-1], tuple((len(profile) - 1) * n + j for j in range(n))]
        return self.mesh(v, f, m, color, glow, name)

    def mesh(self, v, f, m, color, glow=0.0, name="mesh"):
        me = bpy.data.meshes.new(name); me.from_pydata(v, [], f); me.update()
        o = bpy.data.objects.new(name, me); self.s.collection.objects.link(o)
        o.matrix_world = Matrix(np.array(m, float).tolist())
        bpy.ops.object.select_all(action="DESELECT")
        bpy.context.view_layer.objects.active = o; o.select_set(True)
        bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="SELECT")
        bpy.ops.mesh.normals_make_consistent(inside=False); bpy.ops.object.mode_set(mode="OBJECT")
        return self._dress(o, color, glow)

    def box(self, size, at, color, m=None, name="box", bevel=0.0):
        x, y, z = np.asarray(size, float) / 2
        v = [(a * x, b * y, c * z) for a in (-1, 1) for b in (-1, 1) for c in (-1, 1)]
        f = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
        t = np.eye(4); t[:3, 3] = at
        o = self.mesh(v, f, (np.eye(4) if m is None else m) @ t, color, 0, name)
        if bevel:
            b = o.modifiers.new("b", "BEVEL"); b.width = bevel; b.segments = 3
        return o

    def tube(self, pts, r, color, name="tube", smooth=True, m=None):
        pts = [np.asarray(p, float) for p in pts]
        if m is not None:
            pts = [(m @ np.append(p, 1))[:3] for p in pts]
        if smooth and len(pts) > 2:                       # Catmull-Rom through the points
            q = [2 * pts[0] - pts[1]] + pts + [2 * pts[-1] - pts[-2]]; out = []
            for a, b, c, d in zip(q, q[1:], q[2:], q[3:]):
                for t in np.linspace(0, 1, 14, endpoint=False):
                    out.append(0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
            pts = out + [pts[-1]]
        cu = bpy.data.curves.new(name, "CURVE"); cu.dimensions = "3D"
        cu.bevel_depth = r; cu.bevel_resolution = 5; cu.use_fill_caps = True
        sp = cu.splines.new("POLY"); sp.points.add(len(pts) - 1)
        for p, co in zip(sp.points, pts):
            p.co = (*co, 1)
        o = bpy.data.objects.new(name, cu); self.s.collection.objects.link(o)
        return self._dress(o, color)

    def twin(self, pts, r, color, side=(1, 0, 0), name="cord", m=None):
        """A flat two-core cord: two touching round cores."""
        s = np.asarray(side, float) * r * 0.95
        for k, sg in (("a", 1), ("b", -1)):
            self.tube([np.asarray(p, float) + sg * s for p in pts], r, color, name + k, m=m)

    # --- the bought parts, drawn plainly in the head's own axes (light leaves at -z) --------------
    def bulb(self, H, glow=0.0, lift=(0, 0, 0)):
        M = np.array(H, float).copy(); M[:3, 3] += lift
        self.lathe([(24.6, -31.5), (25, -30), (24, -24), (19, -8), (14, 3), (13, 6), (13, 9)], M, BULB, name="bulb")
        self.lathe([(21.5, -31.9), (21.5, -31.4)], M, GLASS, glow, name="lens")
        for x in (-5, 5):
            t = np.eye(4); t[0, 3] = x
            self.lathe([(1.4, 9), (1.4, 13), (2.4, 13), (2.4, 15)], M @ t, METAL, name="pin", n=20)

    def socket(self, H, lift=(0, 0, 0)):
        M = np.array(H, float).copy(); M[:3, 3] += lift
        self.box((27, 10.2, 11.5), (0, 0, 16), CERAMIC, M, "socket", 1.2)
        for x in (-5, 5):
            t = np.eye(4); t[0, 3] = x
            self.lathe([(2.6, 10.1), (2.6, 10.3)], M @ t, (0.1, 0.1, 0.1), name="hole", n=24)
        return M

    # --- marks -----------------------------------------------------------------------------------
    def px(self, p):
        bpy.context.view_layer.update()
        c = world_to_camera_view(self.s, self.cam, Vector([float(x) for x in p]))
        return [c.x * self.s.render.resolution_x, (1 - c.y) * self.s.render.resolution_y]

    def arrow(self, a, b):
        self.marks.append({"arrow": [self.px(a), self.px(b)]})

    def label(self, text, p, dx, dy):
        self.marks.append({"label": text, "at": self.px(p), "d": [dx, dy]})

    def tag(self, text, p):
        self.marks.append({"tag": text, "at": self.px(p)})

    def save(self, samples=96):
        f = os.path.join(RAW, self.name + ".png")
        self.s.render.filepath = f
        if self.mode == "photo":
            self.s.render.engine = "CYCLES"; self.s.cycles.samples = samples; self.s.cycles.use_denoising = True
            try:
                if os.environ.get("LAMP_DEVICE") == "CPU":
                    self.s.render.threads_mode, self.s.render.threads, self.s.cycles.denoising_use_gpu = "FIXED", 6, False
                    raise RuntimeError("asked for")
                p = bpy.context.preferences.addons["cycles"].preferences; p.compute_device_type = "METAL"; p.get_devices()
                for d in p.devices:
                    d.use = True
                self.s.cycles.device = os.environ.get("LAMP_DEVICE", "GPU")          # CPU: slower, several GB less memory
            except Exception as e:
                print("CPU render:", e)
        bpy.ops.render.render(write_still=True)
        with open(f[:-4] + ".json", "w") as h:
            json.dump(self.marks, h)


def only():
    """Shot names after -- on the command line, or everything."""
    return set(sys.argv[sys.argv.index("--") + 1:]) if "--" in sys.argv else set()
