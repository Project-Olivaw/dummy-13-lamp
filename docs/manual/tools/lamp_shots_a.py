"""Pictures of the figure: parts, torso, legs, arms. Run through ../pictures.sh."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from lamp_fig import REST, figure
from lamp_scene import Shot, only

P, PT = figure(REST)
V = (1, -1.35, 0.75)
pos = lambda n: P[n][:3, 3]


def shot(name, old=(), new=(), view=V, scale=150, size=(1500, 1050), labels=(), at=None):
    """new: (part names, lift). The pictures share the figure's own geometry: nothing is placed twice."""
    pts = [pos(n) for n in old] + [pos(n) + np.array(l, float) for ns, l in new for n in ns]
    c = np.mean([np.min(pts, 0), np.max(pts, 0)], 0) if at is None else at
    s = Shot(name, view, c, scale, size)
    for n in old:
        s.part(n, P[n], pale=True)
    for ns, l in new:
        for n in ns:
            s.part(n, P[n], lift=l)
        m = np.mean([pos(n) for n in ns], 0); l = np.array(l, float)
        s.arrow(m + l * 0.72, m + l * 0.2)
    for t, p, dx, dy in labels:
        s.label(t, p, dx, dy)
    s.save()


def thumb(name, part, scale=90, view=V, down=0):
    s = Shot(name, view, pos(part) - [0, 0, down], scale, (700, 600))
    s.part(part, P[part])
    s.save()


THUMBS = {"chest": ("A22", 78), "chest-in": ("A04", 70), "chest-f": ("F20", 85, (.5, -1.35, .5)), "belly": ("A14", 65), "belly-f": ("F12", 62),
          "waist": ("A20", 80, (1, 1.35, .75)), "waist-clip": ("A13", 58), "waist-f": ("F08", 58), "hipbar": ("F26", 75), "neck-f": ("F22", 58),
          "neck": ("A02", 32), "swivel": ("F18", 46), "thigh-f": ("F19", 82), "thigh": ("A18", 84), "shin-f": ("F14", 105), "shin": ("A12", 88),
          "double": ("F06", 54), "knee": ("A07", 36), "foot": ("A05", 62), "toe": ("A00", 36), "ankle": ("F00", 40), "hipcap": ("A03", 50, (-1, -1, .6)),
          "uarm-f": ("F09", 62), "uarm": ("A10", 48), "farm-f": ("F03", 70), "farm": ("A23", 74), "hand": ("F11", 66, (-1, -1.35, .5)),
          "hand-l": ("GL", 66, (-1, -1.1, .5), 16), "link": ("F04", 46), "shcap": ("A16", 40, (-1, -1, .8))}
SHOTS = {"part-" + k: (lambda k=k, a=a: thumb("part-" + k, *a)) for k, a in THUMBS.items()}
off = lambda n, *d: pos(n) + np.array(d, float)
SHOTS.update({
    # --- A torso
    "a1": lambda: shot("a1", ["F20"], [(["A04"], (0, 0, -62)), (["A22"], (0, 0, 72))], scale=250, size=(1300, 1250),
                       labels=[("square hole goes to the back", off("F20", 0, 0, -9), 420, 40)]),
    "a2": lambda: shot("a2", ["F12"], [(["A14"], (0, 0, 66))], scale=170, size=(1300, 1100)),
    "a3": lambda: shot("a3", ["F26"], [(["F08"], (0, 0, 48)), (["A13"], (0, -52, 0)), (["A20"], (0, 62, 0))], view=(1, -.55, .5), scale=205, size=(1500, 1150)),
    "a4": lambda: shot("a4", ["F26", "F08", "A13", "A20"], [(["F12", "A14"], (0, 0, 34)), (["F20", "A22", "A04"], (0, 0, 80)), (["F22", "A02"], (0, 0, 112))], scale=370, size=(1000, 1500)),
    # --- B legs (the figure's left leg)
    "b1": lambda: shot("b1", ["F19"], [(["F18"], (0, -44, 0)), (["A18"], (0, 0, -78))], view=(1, -1.1, .5), scale=235, size=(1150, 1400),
                       labels=[("disc slides in sideways", off("F18", 0, -44, -11), -120, 190)]),
    "b2": lambda: shot("b2", ["F14"], [(["A12"], (0, 0, 92))], view=(1, 1.1, .5), scale=240, size=(1100, 1400), labels=[("calf at the back", off("A12", 4, 9, 98), 300, -60)]),
    "b3": lambda: shot("b3", ["F18", "F19", "A18", "F14", "A12"], [(["F06"], (0, 42, 0)), (["A07"], (0, -44, 0))], view=(1, -.5, .35), scale=250, size=(1100, 1500), at=off("F06", 0, 0, 4)),
    "b4": lambda: shot("b4", ["A05"], [(["A00"], (0, -40, 0)), (["F00"], (0, 0, 44))], view=(1, -1.1, .7), scale=165, size=(1400, 1100)),
    "b5": lambda: shot("b5", ["F26", "F08", "A13", "A20", "F12", "A14", "F20", "A22", "A04", "F22", "A02"],
                       [(["F18", "F19", "A18", "F06", "A07", "F14", "A12", "F00", "A05", "A00"], (0, 0, -46)), (["A03"], (56, 0, 0))], view=(1, -1.5, .4), scale=470, size=(1000, 1500)),
    # --- C arms
    "c1": lambda: shot("c1", ["F09"], [(["F02"], (0, -40, 0)), (["A10"], (0, 0, -56))], view=(1, -1.1, .5), scale=190, size=(1150, 1300)),
    "c2": lambda: shot("c2", ["F03"], [(["A23"], (0, 0, 66))], view=(1, 1.1, .5), scale=180, size=(1050, 1300),
                       labels=[("guard at the back of the elbow", off("A23", 0, 9, 82), 180, -170)]),
    "c3": lambda: shot("c3", ["F10", "F13", "A11", "F05", "A24"], [(["F24"], (0, 46, 0)), (["F11"], (0, 0, -42))], view=(-1, .6, .35), scale=230, size=(1100, 1400)),
    "c4": lambda: shot("c4", ["F20", "A22", "A04", "F22", "A02", "F02", "F09", "A10", "F21", "F03", "A23"],
                       [(["F04"], (26, 0, 34)), (["A16"], (52, 0, 0))], view=(1, -1.3, .5), scale=250, size=(1300, 1300), at=off("F04", -6, 0, -32)),
})

if __name__ == "__main__":
    want = only()
    for n, f in SHOTS.items():
        if not want or n in want:
            f()
