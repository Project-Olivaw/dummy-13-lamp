"""Collects the numbers the guide and the README use into kits.json: summary.py <output folder of build.py>. No geometry."""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__)); OUT = sys.argv[1]; res = {}
# the figure's armour pieces a kit may leave as they are; the head, ring, neck socket and boxes are PETG, always
PLAIN = {"A02": "neck armour", "A03": "hip caps", "A04": "inner chest block", "A10": "upper-arm armour", "A13": "crotch clip", "A14": "abdomen armour", "A20": "waist armour"}
for k in ("cathedral", "kitsune", "ronin", "drake", "halcyon", "nautilus", "solflor", "anubis"):
    j = lambda f: json.load(open(os.path.join(OUT, k, f)))
    K, r, p = j("kit.json"), j("report.json"), j("plates.json")
    assert all(x["sliced"] for x in p), (k, "a plate did not slice")
    plates = [x for x in p if x["spool"] != "crown alone"]; name = lambda c: K["colors"].get(c, "black")
    left = {}
    for n, label in PLAIN.items():
        if n not in K["parts"]:
            left.setdefault(name(K["by_part"].get(n, "main")), []).append(label)
    res[k] = dict(plain=left, heat=K["colors"]["heat"], title=K["title"], theme=K["theme"], colors=K["colors"], pieces=len(K["parts"]), crown_g=next(x["grams"] for x in p if x["spool"] == "crown alone"),
                  plates=[dict(spool=x["spool"].replace("-", " "), file=x["file"], grams=x["grams"], time=x["time"], parts=x["parts"], warnings=x["warnings"]) for x in plates],
                  held=sorted({h["file"].split("-")[1] for h in K["held"]}), trims=len(K["extras"]), mass=r["mass"], staff=r["staff"], bend=r["bend"], tip=r["tip"], tip_plain=r["plain"]["tip"], to=r["to"], overlap_mm3=r["overlap"])
json.dump(res, open(os.path.join(HERE, "kits.json"), "w"), indent=1); print({k: (v["crown_g"], sum(p["grams"] for p in v["plates"]), v["tip"], v["tip_plain"]) for k, v in res.items()})
