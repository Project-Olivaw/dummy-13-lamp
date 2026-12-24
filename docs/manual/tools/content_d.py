"""The manual's text, part 4: the optional armour kits (H). Numbers come from hardware/armour/kits.json."""
import json
import os

KITS = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "hardware", "armour", "kits.json")))
CATALOG = {}
SAY = {
    "ronin": "Two crescent blades over the light, falling plates on shoulders and hips, split-toe boots.",
    "drake": "A frost dragon: swept horns, scales, folded wings beside the joint box, three claws in front and one behind.",
    "halcyon": "An orbital walker: a sun visor over the light, twin thrusters, moon boots with stacked soles.",
    "nautilus": "A deep-sea diver: a bolted porthole round the light, side windows, air tanks, strapped legs, lead-boot shapes.",
    "solflor": "An autumn sunflower: 28 petals round the light, leaf armour, vines, and feet that grow into roots.",
    "anubis": "A guardian from Egypt: tall ears, a striped headdress, a broad collar, a kilt, stepped soles.",
}


def spools(k):
    seen = []
    for p in k["plates"]:
        if p["spool"] not in seen:
            seen.append(p["spool"])
    return seen


def grams(k, s):
    return sum(p["grams"] for p in k["plates"] if p["spool"] == s)


BLOCKS = [
    ("h", "H  Armour kits, optional"),
    ("p", "Six looks for the same lamp. The frame, the head, the wiring and both boxes stay as they are: you change clip-on armour, and you slip a crown over the head's ring. **All six are designed and sliced; none has been printed yet.** Print one crown and one foot first."),
    ("img", "line-up", 1.0),
    ("p", "Up to six lamps can be made from one six-pack of sockets, or one lamp can change its look."),
    ("table", ["Kit", "Spools and grams, supports included", "Crown", "Tips forward past"],
     [["**%s**, %s" % (k["title"], k["theme"]), ", ".join("%s %d g" % (s, grams(k, s)) for s in spools(k)), "%d g" % k["crown_g"], "%.0f degrees; %.0f without the kit" % (k["tip"], k["tip_plain"])] for k in KITS.values()]),
    ("p", "**Tips forward past** is how far the table may lean before the lamp falls, in the pose of its picture. It is a calculation: parts 60 % full, 45 g for bulb and socket, no pull from the cord [measure]. Every kit has longer, wider feet. **Print the feet solid** (100 % infill): weight at the floor is the cheapest balance there is."),
    ("h", "Printing and fitting a kit"),
    ("p", "0.4 mm nozzle, 0.2 mm layers, 3 walls, 12 % infill, **tree supports on**, 3 mm brim. To print the feet solid, set 100 % infill for the foot and toe pieces only. DRAKE's wings and the crowns stay light: do not raise their infill. The plates are laid out for a 220 x 220 mm bed. Grams and times are OrcaSlicer's, with plain settings, not your profile."),
    ("p", "The plates are made from **your own copy** of the figure: each piece is an original armour part with our shape fused on, so its clip is the one you already know. The commands are in hardware/armour. Only the crowns are wholly ours, and they are in the repository, ready to print."),
    ("p", "**Plug out first.** Then change one part at a time, so the figure never falls apart in your hands: pull the old piece off, press the new one on, the same way round. Feet and shins first, chest last. The chest needs the head and the joint box off the figure, with the wiring still closed: lay both on the table beside it, and do not hang them by the sleeve. "
          "Last, slide the crown over the ring from the front until its lip touches. It should hold when you shake the head gently, light downwards. If it is loose, one drop of glue; if it is tight, scrape its six small ribs."),
    ("p", "**What still moves.** Each shape was cut back wherever it touched a neighbour in 29 poses: knees and elbows to 95 degrees, sitting, arms forward to 85 and sideways to 55, head down to 61 and 28 to each side. Arms no longer hang flat against the hips: keep them 20 degrees out."),
    ("p", "**Paint, if you like.** The spools give the main colours. Small raised parts take paint well: rivets, claws, the sun disc, the vents. Keep paint off the clips, the joints, the ring and the head."),
    ("warn", "**Heat decides the plastic.** Head, ring, neck socket and both boxes are PETG, always. Yellow, orange, brown and ice blue are PLA here, which softens near 55 to 60 C, so they are only for the body and the crown. The crown touches the ring, not the bulb, and leaves 4 mm of air round the head. "
             "Do the one-hour check of G3 again **with the crown on**. Above 45 C where crown and ring meet (our own limit), take it off and print it in PETG: red, black or white. Never cover the light or the back of the head."),
]
for key, k in KITS.items():
    BLOCKS += [("h", k["title"]), ("p", "%s %d changed pieces." % (SAY[key], k["pieces"])),
               ("img", "stage-" + key, 0.42),
               ("imgs", [("kit-" + key, "front"), ("kit-%s-back" % key, "back"), ("parts-" + key, "what changes")], 3),
               ("p", "**As they are, from the figure's own files:** " + "; ".join("%s in %s" % (", ".join(v), s) for s, v in k["plain"].items()) + "; frame in black. Lamp head and both boxes in %s **PETG**." % k["heat"]),
               ("table", ["Plate", "Spool", "Plastic", "Time"], [[p["file"][:-4], p["spool"], "%d g" % p["grams"], p["time"]] for p in k["plates"]])]
