"""Writes the two gripping hands and every accessory as STL files: hands.py. All of it is wholly ours.

hand-left.stl and hand-right.stl stay in the wrist's own axes, because the pictures use them; print/ has them turned.
accessories/<name>/<piece>.stl are turned for printing.
"""
import os
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parent / "armour"))
from forge import hand, mirror, to_mesh  # noqa: E402
from gear import GEAR  # noqa: E402
from plates import lay  # noqa: E402

for n, s in (("left", hand()), ("right", mirror(hand()))):
    m = to_mesh(s); assert m.is_watertight and len(s.decompose()) == 1
    m.export(HERE / ("hand-%s.stl" % n)); lay(m).export(HERE / ("hand-%s-to-print.stl" % n)); print(n, round(s.volume() / 1000, 1), "cm3")
for g, make in GEAR.items():
    d = HERE / "accessories" / g; os.makedirs(d, exist_ok=True)
    for n, _, s in make()[0]:
        m = lay(to_mesh(s)); assert m.is_watertight and max(m.extents[:2]) < 206 and all(b.bounds[0][2] < .05 for b in m.split()), (g, n);          # every loose bit lies on the bed
        m.export(d / (n + ".stl"))
    print(g, len(os.listdir(d)), "pieces")
