"""The manual's text, part 2: the lamp head and box (D), the cord on its own (E), wiring and tests (F)."""
CATALOG = {}
BLOCKS = [
    ("h", "D  Lamp head and joint box, no electricity"),
    ("step", "D1", "Open one hole in the head", "", [(1, "housing")], "d1",
     "Open **one** of the two rear holes from about 4 to 7 mm, by hand, with a drill bit or a round file. Take off every sharp edge inside and out: this edge touches the sleeve for years.", 6.5),
    ("step", "D2", "Neck socket", "", [(1, "headneck")], "d2",
     "Push the stem into the slot under the head. It is a tight fit: press on a table, not in your palm. A user on the model's page printed this part at 98 % when it would not go in.", 6.5),
    ("step", "D3", "Joint box, dry", "", [(1, "box"), (1, "lid"), (2, "conn")], "d3",
     "Try the two empty connectors in their pockets and close the lid. If the lid does not sit flat, the connectors are bigger than we drew them [measure]: stop and change the box, do not force it.", 7),
    ("step", "D4", "Head, dry", "", [(1, "socket"), (1, "bulb"), (1, "ring")], "d4",
     "Try the socket in its cradle, the bulb in the socket and the ring on the head. Nothing may be forced. Then take all three **out** again.", 5.5),
    ("step", "D5", "Box on the back", "", [], "d5",
     "Press the box's peg into the square hole. It should hold when you lift the figure by the box. If it does not, one long cable tie round box and chest holds it.", 6.5),

    ("h", "E  The cord, before you touch the lamp"),
    ("step", "E1", "Check the meter", "nothing plugged in", [], "t-meter",
     "Black lead in COM, red lead in the socket marked with the ohm sign. Dial on **continuity**. Tips apart: OL or 1, no sound. Tips together: a beep. "
     "No beep? Use the lowest ohm range instead: a few ohms means connected, OL means open. Do this before every round of tests.", 5.5),
    ("step", "E2", "Look at the cord", "nothing plugged in", [(1, "cord")], "part-cord",
     "Compare the two blades. **Same width: do not use this cord.** Then look for the wire size printed on it (18 AWG or 0.75 mm2, or thicker), and for cuts, a loose switch or a cracked plug. "
     "On most flat cord the **ribbed or striped wire is neutral** and the smooth one is live. That is a custom, not a proof: the meter decides in E3.", 5),
    ("img", "plug", 0.80),
    ("step", "E3", "Prove the cord with the meter", "nothing plugged in", [(1, "cord")], "part-cord",
     "Strip 11 mm at the two bare ends and keep them apart. Do the five tests in the picture below. Then write **LIVE** on a flag of tape on the wire that beeps with the narrow blade.", 4.5),
    ("img", "t-cord", 0.92),
    ("warn", "**If switching off silences the wide blade instead, the switch is in the neutral.** If both go silent, the switch breaks both wires: that is fine. If blade to blade beeps, the cord is shorted. "
             "In the first and the last case do not use the cord. In Colombia the narrow slot is the live one, but outlets do get wired backwards: an electrician, or a cheap outlet tester, tells you about yours."),

    ("h", "F  Wiring and tests"),
    ("warn", "The plug is **out of the wall**, on the table, where you can see it. The bulb is **out** of the socket until chapter G."),
    ("step", "F1", "Leads through the head", "unplugged", [(1, "socket"), (1, "sleeve")], "e2",
     "Slide **both** socket leads into one piece of sleeve. Pass the sleeve through the 7 mm hole from inside, and seat the socket in its cradle. At least 5 mm of sleeve stays inside the head, so no lead touches the edge of the hole.", 6.5),
    ("p", "**How long is the sleeve?** The leads are 150 mm. In our pose the sleeve runs about 90 mm from hole to box. That leaves about 50 mm of lead for the box, which is just enough. "
          "Before you cut anything, set the pose, lay a string along the way, and turn the head to its limits. If the string goes tight, choose a pose with the head closer to the box. "
          "Do not lengthen a lead with a joint outside the box."),
    ("step", "F2", "Strip and try one connector", "unplugged", [(2, "conn")], "strip",
     "Strip each socket lead 11 mm, or the length printed on your connector. Lever up, wire to the stop, lever down, then pull firmly. It must not move, and no copper may show.", 6),
    ("step", "F3", "Two joints in the box", "unplugged", [(1, "box"), (2, "conn"), (2, "tie")], "e3",
     "Sleeve in through the top, cord in through the bottom. **LIVE cord wire and one socket lead** in one connector, **neutral cord wire and the other lead** in the second. "
     "A GU10 bulb works either way round, so either lead will do. Push the connectors into their pockets, then tie the sleeve and the cord to their bars with one nylon tie each.", 10.5),
    ("warn", "Pull each tie tight enough that the cord does not slide, but not so tight that it cuts into the insulation. Cut the tails flush. "
             "The leads inside the box hang in a loose loop: a pull on the outside must reach the tie, never the connector."),
    ("step", "F4", "Prove the whole lamp with the meter", "unplugged, bulb out", [], "part-socket",
     "Four tests, in the picture below, with the lid still open. Touch the contacts **inside** the socket's holes. Any other result means unplugged, open the connectors, and start again at F2.", 4),
    ("img", "t-lamp", 1.0),
    ("table", ["If you find", "It means", "Do this"], [
        ["Blade to blade beeps", "short circuit: this is the BOOM, found for free", "do not plug in; look for a stray strand"],
        ["Narrow blade never beeps", "loose wire, or the switch is off", "switch on; redo the live joint"],
        ["Wide blade falls silent when off", "the switch is in the neutral", "go back to E3; do not use this cord"],
        ["The beep comes and goes when you move the cord", "a bad joint or a broken wire", "redo the joint; if it stays, replace the cord"],
    ]),
    ("step", "F5", "Close the box", "unplugged", [(1, "lid"), (2, "tie")], "e4",
     "Tuck the leads in so the lid touches nothing. Lid on, one nylon tie in each groove. Now pull the cord, about as hard as lifting a full one-litre bottle: nothing may slide. Do the four tests of F4 again.", 6.5),
    ("step", "F6", "Set the cord's way out", "unplugged", [(1, "ring"), (1, "bulb")], "e5",
     "Press the head on the neck and the box in the back. The cord hangs behind the legs, past no joint that could pinch it. Turn the head to both ends: the sleeve must stay slack. "
     "Only now push the bulb in, turn it until it stops, and twist the ring on. One last test, blade to blade with the switch on: it must **not** beep.", 9),
]
