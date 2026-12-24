"""The manual's text, part 1: what this is, the rules, what to buy, the parts, the figure (A to C)."""
CATALOG = {k: (label, "part-" + k) for k, label in {
    "chest": "chest armour", "chest-in": "inner chest block", "chest-f": "chest frame", "belly": "abdomen armour", "belly-f": "abdomen frame",
    "waist": "waist armour", "waist-clip": "crotch clip", "waist-f": "waist frame", "hipbar": "hip bar", "neck-f": "neck", "neck": "neck armour",
    "swivel": "hip or arm swivel", "thigh-f": "thigh frame", "thigh": "thigh armour", "shin-f": "shin frame", "shin": "shin armour",
    "double": "knee or elbow clamp", "knee": "knee cap", "foot": "foot", "toe": "toe", "ankle": "ankle", "hipcap": "hip cap",
    "uarm-f": "upper-arm frame", "uarm": "upper-arm armour", "farm-f": "forearm frame", "farm": "forearm armour", "hand": "hand, pointing", "hand-l": "our gripping hand",
    "link": "shoulder link", "shcap": "shoulder cap", "housing": "lamp head", "ring": "ring", "headneck": "head neck socket", "box": "joint box",
    "lid": "joint box lid", "bulb": "GU10 LED, 7 W", "socket": "GU10 socket", "sleeve": "insulating sleeve",
    "cord": "laptop cord, end cut off", "tube": "adhesive-lined shrink tube", "tie": "nylon cable tie",
    "rocker": "red rocker, KCD11-101", "sbox": "switch box", "slid": "switch box lid", "gauge": "switch-fit gauge"}.items()}

BLOCKS = [
    ("h", "Read this first"),
    ("warn", "**One lamp has been built, with the bought lamp cord (the second route), and it lights. The main route, laptop cord and rocker box, has not been built yet.** The lamp's meter readings and its temperature are not written down yet, and one lamp proves little. Wall voltage can kill and can "
             "start a fire. This guide lowers the risk; it does not remove it. If a check fails, or a step is not clear, stop and ask an electrician."),
    ("p", "The electrical part is short: one laptop power cord with its end cut off, one red rocker switch in a small box in the cord, one ceramic socket. That makes **four soldered joints**, each under two shrink tubes: two at the switch, two at the lamp. You prove every connection with a multimeter "
          "**before** the plug goes near the wall. A short circuit shows up on the meter as a beep, with no bang."),
    ("table", ["Rule", "Why"], [
        ["1. The plug is in your own hand, or in sight on the table, during all work", "Plugged in means live: up to the switch when it is off, up to the socket when it is on"],
        ["2. LED only, 7 W or less. Never a halogen", "A halogen GU10 of 35 or 50 W would soften the printed head"],
        ["3. Every joint is wrapped, soldered, under two shrink tubes, and inside a closed box", "No tape, no twist without solder, no copper in sight"],
        ["4. The red rocker switches the light. To touch bulb, pose or boxes, **pull the plug**", "The rocker cuts one wire only, and if an outlet is wired backwards that is the wrong one: then the lamp stays live with the light off"],
        ["5. Cord and leads are tied down on both sides of every joint", "A pull on the cord must not reach a joint or a switch tab"],
        ["6. No metal is added: no screws, no metal base, no metal ties", "Metal that a fault can touch would need the earth wire connected"],
        ["7. Meter first, wall second", "Every test in chapters E and F passes before chapter G"],
    ]),
    ("img", "map", 0.43),
    ("p", "**Coloured** parts are the ones you add in that step, **pale** parts are already there, and a blue arrow shows the way a part goes on. "
          "Left and right are the figure's own. Black frame and red armour are our choice of colours."),

    ("h", "The circuit"),
    ("img", "circuit", 0.96),
    ("p", "Current leaves by the live wire, passes the rocker and the lamp, and returns by the neutral. Neutral and earth run through the switch box without a cut. A 7 W lamp at 120 V draws "
          "7 / 120 = **0.06 A** (call it 0.1 A, because LED supplies draw a little more than their watts suggest). The lowest-rated part, the cord, is "
          "listed for 2.5 A. So the wire will not overheat from the lamp's own current: the dangers are a **short circuit**, a **touchable live part** and a **hot head**."),
    ("table", ["Part", "Rating found", "Source"], [
        ["Wall supply in Colombia", "120 V, 60 Hz, outlets type A and B", "NTC 1340 levels adopted by RETIE [1]"],
        ["DEWENWILS bulb", "7 W, 120 V, 500 lm", "shop listings [2]; read the box"],
        ["DiCUNO socket", "250 V, 300 W; silicone leads 0.75 mm2, 150 mm", "shop listings [3]"],
        ["Laptop cord PC003", "2.5 A, 250 V, 1.5 m, three-pin plug; wire size not stated", "Homecenter page [4]; check in E2"],
        ["Rocker KCD11-101", "3 A at 250 V, 6 A at 125 V: about 50 times what the lamp needs", "Bigtronica page [10]"],
        ["Shrink tube, adhesive-lined", "**your kit: look for 600 V**. Similar tubes: 600 V, 125 C", "maker data sheets [5]; check in F2"],
    ]),
    ("p", "The numbers in square brackets are listed on the last page. **[measure]** marks a number that nobody has checked on the real part yet."),

    ("h", "Which cord, and where is the switch"),
    ("img", "routes", 0.96),
    ("table", ["You own both cords", "Main: laptop cord and red rocker", "Second: the MercadoLibre lamp cord"], [
        ["Plug", "two blades and a round earth pin: fits one way", "two blades: only good if **one is wider**. The photos do not show it: look"],
        ["Switch", "your rocker, in our printed box", "on the cord, closed at the factory"],
        ["Joints you make", "**4**, soldered", "**2**, soldered"],
        ["Rating", "cord 2.5 A, rocker 3 A", "not stated: no current, wire size or copper in the listing"],
        ["Choose it if", "you have a three-hole outlet and patience for the switch box", "you want the least work, and it passes the table after F9"],
    ]),
    ("p", "**Be honest with yourself here.** Fewer joints means fewer chances for a mistake. If the lamp cord has one wider blade and passes its test, it is the easier lamp, and the rocker is the nicer one. "
          "**If its two blades are the same width, do not use it for this lamp**: it fits both ways, so its switch can end up in the neutral."),
    ("p", "**Our switch box is not certified.** Factory cord switches are tested and certified as a whole; this one is a printed box with a good switch in it. The American code (NEC 400.13) wants flexible cord in one length without splices, "
          "and we found no text that clearly allows or forbids a home-made switch box in a cord [11]. If that worries you, use the lamp cord, or have an electrician look at the box while it is open."),
    ("p", "**No switch box at all?** Leave out chapter E from step E5 on, and switch the light with a power strip that has its own switch."),
    ("p", "**The earth wire is not used, for this lamp as drawn.** Earth protects you when metal you can touch becomes live. Here the shell is plastic, the socket is ceramic with no earth "
          "terminal, and nothing metal can be touched with the bulb in place. So the earth wire is cut short, capped, and left in the box. It is there for later: if somebody adds a metal base, an electrician can connect it."),
    ("warn", "**Never cut the round pin off, and never use a three-to-two adapter.** The pin is what makes the plug fit only one way, so live stays live. If your outlet has no round hole, use one that has."),

    ("h", "What you own, and what to buy"),
    ("good", "**You own:** the Homecenter laptop cord (PC003), the MercadoLibre lamp cord, 5 red rockers from Bigtronica, GU10 sockets, GU10 LED bulbs, red PETG, the printed plates, a soldering iron, solder, "
             "and a 5:1 adhesive-lined shrink tube kit."),
    ("table", ["Check on what you own", "It must be", "If not"], [
        ["Shrink tube: the tube, its bag or its listing", "**600 V**", "do not use it here: buy tube that says so"],
        ["Solder", "**rosin-core, for electronics**", "never plumber's solder or acid flux: they corrode the wire"],
        ["Laptop cord: the print on the jacket", "18 AWG or 0.75 mm2, or thicker; **copper**", "a wire that is silver all through or breaks when bent is not copper: use another cord"],
        ["Rocker: rim, body and tabs, with a caliper", "rim 15 x 10.5 mm, body 10 mm deep [measure]", "change the numbers at the top of hardware/cad/switch_box.py"],
    ]),
    ("table", ["Buy", "Look for", "Seen on 23 December 2026"], [
        ["15 cm of insulating sleeve", "silicone-coated fibreglass, 6 mm inside, 600 V, 200 C", "electrical or motor-winding shop"],
        ["A bag of nylon cable ties, 8 needed", "2.5 mm wide, 20 cm long. Not metal", "any hardware shop"],
        ["Hot-air gun, if you have none", "120 C and more, better with a narrow nozzle. A borrowed one will do", "any hardware shop"],
        ["Multimeter, if you have none", "**beeps on continuity**", "Homecenter 656798, 47,900 COP; its title does not say it beeps"],
        ["Power strip with a switch, if you have one", "three-hole outlets, breaker or fuse. Only for the first power-up", "you may own one"],
    ]),
    ("p", "**No solder at the lamp end?** Two 2-way lever connectors (WAGO 221-412 or a certified equal) can replace the two joints there, not the two at the rocker. See the page after F9."),
    ("h", "Parts of the figure"),
    ("p", "All of these are on the plates 250-male-frame, 250-basic-male-armor and Red-parts-lamp. Lay them out and tick them off."),
    ("parts", [(1, "chest-f"), (1, "chest-in"), (1, "chest"), (1, "belly-f"), (1, "belly"), (1, "hipbar"), (1, "waist-f"), (1, "waist-clip"),
               (1, "waist"), (1, "neck-f"), (1, "neck"), (4, "swivel"), (2, "thigh-f"), (2, "thigh"), (2, "shin-f"), (2, "shin"),
               (4, "double"), (2, "knee"), (2, "hipcap"), (2, "foot"), (2, "toe"), (2, "ankle"), (2, "uarm-f"), (2, "uarm"),
               (2, "farm-f"), (2, "farm"), (2, "link"), (2, "shcap"), (1, "hand"), (1, "hand-l")]),
    ("warn", "**The frame plate holds only one hand**, the pointing one. Count yours. For the empty wrist, print ours: hardware/hands/hand-left-to-print.stl, a closed fist that can also hold things (chapter H). "
             "The plates also hold a head and a head clamp: the lamp does not use them. The sword and pistol on the other plates are optional and not covered here."),
    ("h", "Parts of the lamp"),
    ("parts", [(1, "housing"), (1, "ring"), (1, "headneck"), (1, "box"), (1, "lid"), (1, "socket"), (1, "bulb"),
               (1, "sbox"), (1, "slid"), (1, "gauge"), (2, "rocker"), (1, "cord"), (10, "tube"), (1, "sleeve"), (8, "tie")]),
    ("p", "The **joint box** is ours and is not printed yet: PETG, 3 walls, standing on its cord-slot end, support only under the peg. Print **joint-box-peg-test** first: "
          "a small block with the same peg. If it does not press into the figure's back, change the peg size in hardware/cad/joint_box.py, not the figure. "
          "The box is drawn for the **flat** cord in the listing. If yours is round, up to 8 mm, print the two files that end in **round-cord**."),
    ("p", "The **switch box** is ours too, and not printed yet: PETG, 3 walls, body floor down, lid flat side down, no support. Print **switch-box-fit-gauge** first. The second rocker is for practice: you own five. "
          "For a round cord there is **switch-box-lid-round-cord**; the body is the same."),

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
    ("step", "C3", "Elbow and hand", "make 2", [(1, "double"), (1, "hand")], "c3", "Press the clamp on both pins from the back. Press the hand on the wrist ball: the pointing one on the right, ours on the left.", 8.5),
    ("step", "C4", "Arms on", "both sides", [(2, "link"), (2, "shcap")], "c4", "Press a shoulder link on the chest ball, then the arm on the link, then the cap from the outside.", 8),
]
