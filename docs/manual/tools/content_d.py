"""The manual's text, part 4: the optional armour kits (H). Numbers come from hardware/armour/kits.json."""
import json
import os

KITS = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "hardware", "armour", "kits.json")))
CATALOG = {}
SAY = {
    "cathedral": "A gothic war-priest: a rose window round the light, vaulted shoulders with gold rims, six organ pipes, greaves like bells. The hammer stands on the table as a third foot.",
    "kitsune": "A nine-tailed fox in ninja plate. Eight printed tails weigh against the head, and the lamp's own cord is the ninth. White, zigzag tail tips lock into the orange.",
    "ronin": "Two crescent blades over the light, falling plates on shoulders and hips, split-toe boots, and a katana.",
    "drake": "A frost dragon: swept horns, scales, folded wings beside the joint box, claws, and a glaive of ice.",
    "halcyon": "An orbital walker: a sun visor over the light, twin thrusters, moon boots, and a flag that flies without wind.",
    "nautilus": "A deep-sea diver: a bolted porthole round the light, side windows, air tanks, lead-boot shapes, and a trident.",
    "solflor": "An autumn sunflower: 28 petals round the light, leaf armour, feet that grow into roots, and a crook with a bud.",
    "anubis": "A guardian from Egypt: tall ears, a striped headdress, a broad collar, a kilt, and an ankh on a staff.",
}
NOW = ("cathedral", "kitsune")          # only spools the owner had on the bench on 24 December 2026


def spools(k):
    return list(dict.fromkeys(p["spool"] for p in k["plates"]))


def grams(k, s):
    return sum(p["grams"] for p in k["plates"] if p["spool"] == s)


BLOCKS = [
    ("h", "H  Armour kits, optional"),
    ("p", "Eight looks for the same lamp. The skeleton, the head, the wiring and both boxes keep their shape: you change clip-on armour, and you slip a crown over the head's ring. **All eight are designed and sliced; none has been printed yet.** Print one crown, one hand and one foot first."),
    ("img", "duo", 0.80),
    ("p", "**CATHEDRAL and KITSUNE** are the newest and the boldest: white frame, and trims in a second colour that you print apart and glue into their pockets."),
    ("img", "line-up", 1.0),
    ("h", "Which kit"),
    ("table", ["Kit", "The whole lamp, supports included", "Crown", "Tips past"],
     [["**%s**, %s" % (k["title"], k["theme"]), ", ".join("%s %d g" % (s, grams(k, s)) for s in spools(k)), "%d g" % k["crown_g"], "%.0f degrees; %.0f plain%s" % (k["tip"], k["tip_plain"], "; %.0f with the staff down" % k["staff"] if k["staff"] and k["staff"] > k["tip"] + .5 else "")] for k in KITS.values()]),
    ("p", "**Tips past** is how far the table may lean before the lamp falls, in the pose of its picture, with what it holds. **Plain** is the same pose without the kit. It is a calculation: parts 60 % full, 45 g for bulb and socket, no pull from the cord [measure]. **Print the feet solid** (100 % infill): weight at the floor is the cheapest balance there is."),
    ("h", "Printing: one folder per colour"),
    ("p", "For a printer with one colour at a time. The scripts in hardware/armour sort each lamp into print/KIT/colour-plastic. In every colour folder, **plate-1.stl**, plate-2.stl and so on are full beds, laid out for 220 x 220 mm. **single-parts** has the same pieces one by one, with readable names and already turned: drag them into OrcaSlicer and press Arrange. Load one spool, print one folder, change the spool."),
    ("table", ["Setting", "Value"], [["Layers, nozzle", "0.2 mm, 0.4 mm"], ["Walls, infill", "3 walls, 12 %. Feet and toes 100 %. Leave wings, tails and crowns light"], ["Supports, brim", "tree supports on, 3 mm brim"], ["Folders named PETG", "PETG only: near the bulb, or round the wiring. Red armour is PETG too, because the red spool is"]]),
    ("p", "The folders are made from **your own copy** of the figure, on your computer. They are not in the repository, because most pieces contain an original part. The crowns, the hands and the accessories are wholly ours, and they are there, ready to print. Grams and times are OrcaSlicer's, with plain settings, not your profile."),
    ("h", "Fitting a kit"),
    ("p", "**Plug out first.** Then change one part at a time, so the figure never falls apart in your hands: pull the old piece off, press the new one on, the same way round. Feet and shins first, chest last. The chest needs the head and the joint box off the figure, with the wiring still closed: lay both on the table beside it, and do not hang them by the sleeve. "
          "Last, slide the crown over the ring from the front until its lip touches. It should hold when you shake the head gently, light downwards. If it is loose, one drop of glue; if it is tight, scrape its six small ribs."),
    ("p", "**Trims.** Glue them in before you clip the armour on. Try each one dry: it has 0.12 mm of room. **Tails:** glue each white tip to its orange tail, flat on the table, then press the tails into the hub. Longest at the top. If the waist piece lifts, one drop of glue on its clip. The cord hangs between the two top tails."),
    ("p", "**What still moves.** Each shape was cut back wherever it touched a neighbour in 29 poses: knees and elbows to 95 degrees, sitting, arms forward to 85 and sideways to 55, head down to 61 and 28 to each side. Arms no longer hang flat against the hips: keep them 20 degrees out. CATHEDRAL's shoulders stop the arms at about 38 degrees sideways. The tails and the held things were checked in the pose of the picture only."),
    ("warn", "**Heat decides the plastic.** Head, ring, neck socket and both boxes are PETG, always. Yellow, orange, brown and ice blue are PLA here, which softens near 55 to 60 C, so they are only for the body and the crown. The crown touches the ring, not the bulb, and leaves 4 mm of air round the head. "
             "Do the one-hour check of G3 again **with the crown on**. Above 45 C where crown and ring meet (our own limit), take it off and print it in PETG: red, black or white. Never cover the light or the back of the head."),
    ("h", "Hands and accessories"),
    ("p", "The figure's frame plate has only one hand, so these are our own: a left and a right fist that snap on the wrist balls. They hold **one shaft size, eight sides, 7.7 mm**: every accessory fits every hand, in eight directions."),
    ("img", "accessories", 1.0),
    ("p", "Push the bare shaft through the fist, then press on the head and the foot. Long shafts are two halves inside a collar, so they fit the bed. One drop of glue in each joint, never in the fist. **A staff with a foot is a third leg:** slide it down through the fist until it stands on the table. Files: hardware/hands. Designed, not printed yet: try one hand and one shaft first."),
]
for key, k in KITS.items():
    BLOCKS += [("h", k["title"]), ("p", "%s %d armour pieces%s.%s" % (SAY[key], k["pieces"], ", %d sets of trims and plug-in pieces" % k["trims"] if k["trims"] else "", " **Every spool it needs was on the shelf on 24 December 2026.**" if key in NOW else "")),
               ("img", "stage-" + key, 0.40),
               ("imgs", [("kit-" + key, "front"), ("kit-%s-back" % key, "back"), ("parts-" + key, "what changes")], 3),
               ("table", ["Folder", "Plates", "Plastic", "Time per plate"], [[s.replace(" ", "-"), str(sum(p["spool"] == s for p in k["plates"])), "%d g" % grams(k, s), ", ".join(p["time"] for p in k["plates"] if p["spool"] == s)] for s in spools(k)])]
