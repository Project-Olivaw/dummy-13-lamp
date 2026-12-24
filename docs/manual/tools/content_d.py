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
    ("p", "For a printer with one colour at a time. The scripts in hardware/armour sort each lamp into print/KIT/colour-plastic. In every colour folder, the numbered **.3mf** files are full beds with the settings inside: open one in OrcaSlicer, slice, print. **single-parts** has the same pieces one by one, already turned. Load one spool, print one folder, change the spool."),
    ("p", "**Print in this order:** the bed called frame, then the small bed called try-the-fit: the inner chest and one thigh. Clip them on the frame. Only when they go on by hand, print the rest. A bed that would take longer than 7 hours is split in two or more, so a failed print costs less."),
    ("table", ["Setting", "Armour, hands, accessories", "Frame"], [["Preset", "Olivaw Armour 0.20mm, PLA or PETG", "Olivaw Frame 0.28mm"], ["Walls, infill", "3 walls, 12 %. Feet and toes 100 %", "3 walls, 25 %"], ["Supports", "tree, **auto**, 30 degrees", "none"], ["Size corrections", "contour 0, hole 0.025, first layer 0.15 mm", "the same"], ["Scale", "always 100 %", "always 100 %"]]),
    ("p", "**Why the first lamp needed sanding.** Its arms and ball joints fitted; its legs and chest did not. Three causes, found in the files. The armour plate was sliced with supports set to **tree (manual)**, which makes none until you paint them, so 367 square millimetres inside each shin and 219 inside the inner chest hung over air, against 41 to 143 in the arm pieces. The chest is drawn with only 0.05 to 0.1 mm of play, front to back. And the leg shells hold the frame over two to three times the area of an arm piece. So the kits' parts lie another way, with support where it is needed, and chest, abdomen, thighs, shins and knees have extra room inside: about 0.25 mm of play in the chest. Arms and ball joints are as they were. It is a calculation until the first print [measure]."),
    ("p", "**Never scale a part to make it fit:** it changes every ball and socket too. If a clip is still tight, sand only the shiny spots. If all clips are tight, the printer lays down too much plastic: run OrcaSlicer's flow calibration."),
    ("warn", "**Dry the spool, above all PETG.** ELEGOO asks for 60 C for 8 hours for PETG Pro, and lists 55 C for 6 hours for its PLA; go by the label on your spool if it differs. Wet filament makes strings and blobs, and they fill the clips. It was not the main cause here."),
    ("p", "Folders named PETG are PETG only: near the bulb, or round the wiring. Red armour is PETG too, because the red spool is. The frame joints are known to fit in PETG; in PLA they are stiffer and not tried yet. For a white frame there is a second file, frame-instead-of-PLA, for white PETG, with the settings of ELEGOO Rapid PETG: 250 C, bed 75 C. That frame has not been tried: print one joint first."),
    ("p", "The folders are made from **your own copy** of the figure, on your computer. They are not in the repository, because most pieces contain an original part. The crowns, the hands, the accessories and the cord boxes are wholly ours: they are there as ready files, in hardware/print. Grams and times are OrcaSlicer's, with these presets."),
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
