"""The manual's text, part 1: what this is, the rules, what to buy, the parts, the figure (A to C)."""
CATALOG = {k: (label, "part-" + k) for k, label in {
    "chest": "chest armour", "chest-in": "inner chest block", "chest-f": "chest frame", "belly": "abdomen armour", "belly-f": "abdomen frame",
    "waist": "waist armour", "waist-clip": "crotch clip", "waist-f": "waist frame", "hipbar": "hip bar", "neck-f": "neck", "neck": "neck armour",
    "swivel": "hip or arm swivel", "thigh-f": "thigh frame", "thigh": "thigh armour", "shin-f": "shin frame", "shin": "shin armour",
    "double": "knee or elbow clamp", "knee": "knee cap", "foot": "foot", "toe": "toe", "ankle": "ankle", "hipcap": "hip cap",
    "uarm-f": "upper-arm frame", "uarm": "upper-arm armour", "farm-f": "forearm frame", "farm": "forearm armour", "hand": "hand",
    "link": "shoulder link", "shcap": "shoulder cap", "housing": "lamp head", "ring": "ring", "headneck": "head neck socket", "box": "joint box",
    "lid": "joint box lid", "bulb": "GU10 LED, 7 W", "socket": "GU10 socket", "conn": "2-way lever connector", "sleeve": "insulating sleeve",
    "cord": "laptop cord, end cut off", "tube": "adhesive-lined shrink tube", "tie": "nylon cable tie"}.items()}

BLOCKS = [
    ("h", "Read this first"),
    ("warn", "**Nothing in this guide has been wired, powered or tested yet.** It is a design with its sources. Wall voltage can kill and can "
             "start a fire. This guide lowers the risk; it does not remove it. If a check fails, or a step is not clear, stop and ask an electrician."),
    ("p", "The electrical part is short: one laptop power cord with its end cut off, one ceramic socket, **two soldered joints**, each under two shrink tubes. You prove every connection with a multimeter "
          "**before** the plug goes near the wall. A short circuit shows up on the meter as a beep, with no bang."),
    ("table", ["Rule", "Why"], [
        ["1. The plug is in your own hand, or in sight on the table, during all work", "This cord has no switch: plugged in means live, up to the socket"],
        ["2. LED only, 7 W or less. Never a halogen", "A halogen GU10 of 35 or 50 W would soften the printed head"],
        ["3. Every joint is wrapped, soldered, under two shrink tubes, and inside the closed box", "No tape, no twist without solder, no copper in sight"],
        ["4. The power strip switches the light. To touch the lamp, **pull the plug**", "A strip's switch may cut only one wire, and outlets do get wired backwards"],
        ["5. Cord and leads are tied down on both sides of the joints", "A pull on the cord must not reach a joint"],
        ["6. No metal is added: no screws, no metal base, no metal ties", "Metal that a fault can touch would need the earth wire connected"],
        ["7. Meter first, wall second", "Every test in chapter F passes before chapter G"],
    ]),
    ("img", "map", 0.54),
    ("p", "**Coloured** parts are the ones you add in that step, **pale** parts are already there, and a blue arrow shows the way a part goes on. "
          "Left and right are the figure's own. Black frame and red armour are our choice of colours."),

    ("h", "The circuit"),
    ("img", "circuit", 0.96),
    ("p", "Current leaves by the live wire, passes the power strip's switch and the lamp, and returns by the neutral. A 7 W lamp at 120 V draws "
          "7 / 120 = **0.06 A** (call it 0.1 A, because LED supplies draw a little more than their watts suggest). The lowest-rated part, the cord, is "
          "listed for 2.5 A. So the wire will not overheat from the lamp's own current: the dangers are a **short circuit**, a **touchable live part** and a **hot head**."),
    ("table", ["Part", "Rating found", "Source"], [
        ["Wall supply in Colombia", "120 V, 60 Hz, outlets type A and B", "NTC 1340 levels adopted by RETIE [1]"],
        ["DEWENWILS bulb", "7 W, 120 V, 500 lm", "shop listings [2]; read the box"],
        ["DiCUNO socket", "250 V, 300 W; silicone leads 0.75 mm2, 150 mm", "shop listings [3]"],
        ["Laptop cord PC003", "2.5 A, 250 V, 1.5 m, three-pin plug; wire size not stated", "Homecenter page [4]; check in E2"],
        ["Shrink tube, adhesive-lined", "**your kit: look for 600 V**. Similar tubes: 600 V, 125 C", "maker data sheets [5]; check in F2"],
    ]),
    ("p", "The numbers in square brackets are listed on the last page. **[measure]** marks a number that nobody has checked on the real part yet."),

    ("h", "Which cord, and where is the switch"),
    ("img", "routes", 0.96),
    ("table", ["", "Main: cut laptop cord", "Other way: ready-made lamp cord"], [
        ["Plug", "two blades and a round earth pin: fits one way", "two blades: only good if **one is wider**"],
        ["Switch", "none on the cord: use the strip's", "on the cord, closed at the factory"],
        ["Wires", "three; earth is capped and not used", "two"],
        ["Joints you make", "2, soldered", "2, soldered"],
        ["Choose it if", "you have a three-hole outlet and a power strip", "you want the switch in your hand"],
    ]),
    ("p", "**The honest drawback of the laptop cord** is that switch. You reach for the power strip each time, and while the strip is on, the cord and socket are live. "
          "So the rule is simple: strip off for dark, **plug out for hands**. A new bulb or a new pose means plug out. If you want a switch on the cord, buy the ready-made lamp cord: the page after F9 says how to test it."),
    ("p", "**Do not add a switch to the laptop cord.** The inline switch sold at Homecenter (Halux 189445) is made for flat two-wire cord, not for this one. The small panel rocker is strong enough "
          "(3 A at 250 V), but its two bare blades would be live, and the figure has no closed place for them. Keep it for a battery project."),
    ("p", "**The earth wire is not used, for this lamp as drawn.** Earth protects you when metal you can touch becomes live. Here the shell is plastic, the socket is ceramic with no earth "
          "terminal, and nothing metal can be touched with the bulb in place. So the earth wire is cut short, capped, and left in the box. It is there for later: if somebody adds a metal base, an electrician can connect it."),
    ("warn", "**Never cut the round pin off, and never use a three-to-two adapter.** The pin is what makes the plug fit only one way, so live stays live. If your outlet has no round hole, use one that has."),

    ("h", "What to buy"),
    ("table", ["Buy", "Look for", "Seen on 23 December 2026"], [
        ["1 laptop power cord, three-pin plug to cloverleaf (C5)", "Halux PC003; **copper**, wire size printed on it; listed flat, 8 x 3 mm", "Homecenter 3108432, 11,900 COP"],
        ["15 cm of insulating sleeve", "silicone-coated fibreglass, 6 mm inside, 600 V, 200 C", "electrical or motor-winding shop"],
        ["6 nylon cable ties", "2.5 mm wide, 20 cm long. Not metal", "any hardware shop"],
        ["Hot-air gun, if you have none", "120 C and more, better with a narrow nozzle. A borrowed one will do", "any hardware shop"],
        ["Multimeter, if you have none", "**beeps on continuity**", "Homecenter 656798, 47,900 COP; its title does not say it beeps"],
        ["Power strip with a switch", "three-hole outlets, breaker or fuse", "you may own one"],
    ]),
    ("good", "Already owned: GU10 sockets, GU10 LED bulbs, PETG, the printed plates, a soldering iron, solder, and a 5:1 adhesive-lined shrink tube kit. "
             "Two things to check: the solder must be **rosin-core, for electronics**, never plumber's solder or acid flux, which corrode the wire. The tube, its bag or its listing must say **600 V**. If it does not, do not use it here: buy tube that does."),
    ("p", "**No soldering iron, or no hot-air gun?** Two 2-way lever connectors (WAGO 221-412 or a certified equal) replace the solder and the tubes. See the page after F9."),
    ("h", "Parts of the figure"),
    ("p", "All of these are on the plates 250-male-frame, 250-basic-male-armor and Red-parts-lamp. Lay them out and tick them off."),
    ("parts", [(1, "chest-f"), (1, "chest-in"), (1, "chest"), (1, "belly-f"), (1, "belly"), (1, "hipbar"), (1, "waist-f"), (1, "waist-clip"),
               (1, "waist"), (1, "neck-f"), (1, "neck"), (4, "swivel"), (2, "thigh-f"), (2, "thigh"), (2, "shin-f"), (2, "shin"),
               (4, "double"), (2, "knee"), (2, "hipcap"), (2, "foot"), (2, "toe"), (2, "ankle"), (2, "uarm-f"), (2, "uarm"),
               (2, "farm-f"), (2, "farm"), (2, "link"), (2, "shcap"), (1, "hand")]),
    ("warn", "**The frame plate holds only one hand**, the pointing one. Count yours. If there is one, print a second hand from the official files at 250 %. "
             "The plates also hold a head and a head clamp: the lamp does not use them. The sword and pistol on the other plates are optional and not covered here."),
    ("h", "Parts of the lamp"),
    ("parts", [(1, "housing"), (1, "ring"), (1, "headneck"), (1, "box"), (1, "lid"), (1, "socket"), (1, "bulb"), (1, "cord"), (6, "tube"), (1, "sleeve"), (4, "tie")]),
    ("p", "The **joint box** is ours and is not printed yet: PETG, 3 walls, standing on its cord-slot end, support only under the peg. Print **joint-box-peg-test** first: "
          "a small block with the same peg. If it does not press into the figure's back, change the peg size in hardware/cad/joint_box.py, not the figure. "
          "The box is drawn for the **flat** cord in the listing. If yours is round, up to 8 mm, print the two files that end in **round-cord**."),

    ("h", "A  Torso"),
    ("p", "The figure is Gabriel Rosiak's design. The words and pictures here are ours; the **official guide** on the Printables page shows 26 steps with photographs, "
          "and wins if we differ. Joints are tight. Warm a stubborn socket for a few seconds with a hair dryer, and press straight, without twisting."),
    ("step", "A1", "Chest", "", [(1, "chest-f"), (1, "chest-in"), (1, "chest")], "a1",
     "Push the inner block up from below, then the chest armour down from above. The square hole faces the back: the joint box plugs into it later.", 8.5),
    ("step", "A2", "Abdomen", "", [(1, "belly-f"), (1, "belly")], "a2", "Slide the abdomen armour down over the ball until it stops.", 6.5),
    ("step", "A3", "Waist", "", [(1, "hipbar"), (1, "waist-f"), (1, "waist-clip"), (1, "waist")], "a3",
     "Clip the waist frame on the middle ball of the hip bar. The crotch clip goes on from the front, the waist armour from the back.", 6.5),
    ("step", "A4", "Stack the torso", "", [(1, "neck-f"), (1, "neck")], "a4",
     "Clip the neck armour on the neck. Then press abdomen on waist, chest on abdomen, neck on chest. The figure's own head stays in the box.", 10),

    ("h", "B  Legs, two"),
    ("step", "B1", "Thigh", "make 2", [(1, "swivel"), (1, "thigh-f"), (1, "thigh")], "b1", "Slide the swivel's disc sideways into the top of the thigh. Then push the armour up from below: it locks the disc in.", 9),
    ("step", "B2", "Shin", "make 2", [(1, "shin-f"), (1, "shin")], "b2", "Slide the shin armour down over the frame. The calf goes to the back.", 8.5),
    ("step", "B3", "Knee", "make 2", [(1, "double"), (1, "knee")], "b3", "Press the clamp on both pins from behind, one pin at a time. The knee cap clips on from the front.", 9),
    ("step", "B4", "Foot", "make 2", [(1, "foot"), (1, "toe"), (1, "ankle")], "b4", "Clip the toe on the front and the ankle on top. Then press the ankle on the ball of the shin.", 6.5),
    ("step", "B5", "Legs on", "both sides", [(2, "hipcap")], "b5", "Press each leg on its hip ball, then the hip cap from the outside. The knee caps face forward.", 10),

    ("h", "C  Arms, two"),
    ("step", "C1", "Upper arm", "make 2", [(1, "swivel"), (1, "uarm-f"), (1, "uarm")], "c1", "The same idea as the thigh: the disc sideways in, the armour up from below.", 7.5),
    ("step", "C2", "Forearm", "make 2", [(1, "farm-f"), (1, "farm")], "c2", "Slide the armour down over the frame. The tall guard goes to the back of the elbow.", 7.5),
    ("step", "C3", "Elbow and hand", "make 2", [(1, "double"), (1, "hand")], "c3", "Press the clamp on both pins from the back. Press the hand on the wrist ball.", 8.5),
    ("step", "C4", "Arms on", "both sides", [(2, "link"), (2, "shcap")], "c4", "Press a shoulder link on the chest ball, then the arm on the link, then the cap from the outside.", 8),
]
