"""The manual's text, part 2: the lamp head and boxes (D), the cord and its switch (E), wiring and tests (F)."""
CATALOG = {}
BLOCKS = [
    ("h", "D  Lamp head and both boxes, no electricity"),
    ("step", "D1", "Open one hole in the head", "", [(1, "housing")], "d1",
     "Open **one** of the two rear holes from about 4 to 7 mm, by hand, with a drill bit or a round file. Take off every sharp edge inside and out: this edge touches the sleeve for years.", 6.5),
    ("step", "D2", "Neck socket", "", [(1, "headneck")], "d2",
     "Push the stem into the slot under the head. It is a tight fit: press on a table, not in your palm. A user on the model's page printed this part at 98 % when it would not go in.", 6.5),
    ("step", "D3", "Joint box, dry", "", [(1, "box"), (1, "lid")], "d3",
     "Slide the lid on: its two tongues close the slots. It must sit flat. Take off any strings or sharp edges on the slots, bars and ribs. Then take the box away: it comes back when the hot work is over.", 7),
    ("step", "D4", "Head, dry", "", [(1, "socket"), (1, "bulb"), (1, "ring")], "d4",
     "Try the socket in its cradle, the bulb in the socket and the ring on the head. Nothing may be forced. Then take all three **out** again.", 5.5),
    ("step", "D5", "Box on the back", "", [], "d5",
     "Press the box's peg into the square hole. Try it empty. It should hold when you lift the figure by the box. If it does not, one long cable tie round box and chest holds it. Take it off again.", 6.5),

    ("step", "D6", "Which cut-out fits the rocker?", "", [(1, "gauge"), (1, "rocker")], "s1",
     "Drop the rocker into each slot, from above. The right one: it goes in without force, does not rattle, and the red part still clicks both ways. Count its dots. Two dots is what the box is drawn for. Another number, or a rim that does not enter the groove: change SIZE or RIM_T in switch_box.py before you print the box.", 7.5),
    ("step", "D7", "Switch box, dry", "", [(1, "sbox"), (1, "slid"), (1, "rocker")], "s2",
     "Rocker in, lid on. The lid sits flat, and its tongue holds the rocker's rim: push it, pull it, wiggle it. It must not come in, come out or rock loose. The 3D model leaves 0.2 mm of play. Then take it apart: the box comes back when the hot work is over.", 9.5),

    ("h", "E  The cord and its switch, before you touch the lamp"),
    ("step", "E1", "Check the meter", "nothing plugged in", [], "t-meter",
     "Black lead in COM, red lead in the socket marked with the ohm sign. Dial on **continuity**. Tips apart: OL or 1, no sound. Tips together: a beep. "
     "No beep? Use the lowest ohm range instead: a few ohms means connected, OL means open. Do this before every round of tests.", 5.5),
    ("step", "E2", "Look at the cord", "nothing plugged in", [(1, "cord")], "part-cord",
     "Look for the wire size printed on it: 18 AWG or 0.75 mm2, or thicker. Look for cuts and a cracked plug. Then hold the plug as in the picture below, **blades towards you, round pin down**: the live blade is on the **left**. The two blades may be the same width, so go by the pin.", 5),
    ("img", "plug", 0.88),
    ("step", "E3", "Cut the end off", "nothing plugged in", [(1, "cord")], "cut",
     "Tie a bag over the plug. Cut the cloverleaf end off with **15 cm of cord on it**: that piece is for practice, then throw it away. **From now on this is a cord with bare ends: plugged in, it can kill.**", 4.5),
    ("p", "Take the outer jacket off over 78 mm. Cut it lightly all round and bend it: it snaps without a cut in the wires below. If you nick a wire, cut back and start again. "
          "There are three wires inside. Usual colours are black, white and green, or brown, blue and green with yellow. **Do not trust colour alone.** But the three must look different from each other, or you cannot find the live wire in step E5: if two look the same, stop. Strip 5 mm from each for the test and spread them apart."),
    ("step", "E4", "Name the three wires", "plug in your hand", [(1, "cord")], "t-meter",
     "Take the bag off for the test. Do the six tests in the picture below, in this order. Write **LIVE**, **NEUTRAL** and **EARTH** on flags of tape as each wire beeps. Then put the bag back on.", 4.5),
    ("img", "t-cord", 0.92),
    ("warn", "**Three beeps, three silences.** One wire for each pin, and no pin joined to another. If a wire beeps with two pins, or a pin beeps with none, the cord is bad: do not use it. "
             "The picture shows the pins in a row, to keep the lines apart: the drawing in E2 shows the real places."),

    ("step", "E5", "Open the jacket, cut LIVE", "plug in its bag", [(1, "cord")], "part-cord",
     "Measure **45 cm** from the cut end and mark 85 mm of jacket from there towards the plug. Score a light ring at both marks and bend: the jacket snaps. Then one light line along the **flat** side, bend it open and peel it off. Inspect. Only then cut the wire with the colour you flagged LIVE, **in the middle**.", 6),
    ("img", "window", 0.92),
    ("p", "**Do this first on the 15 cm practice piece**, until you can do it without a mark on the wires. The blade never goes through the jacket: it only weakens it. Then look at neutral and earth all round, in good light, and bend them gently: a nick opens and shows copper. "
          "**The meter cannot find a nick.** A cut that shows no copper is still a nick. If you see one, cut the cord there and start again on the part towards the plug, or use a new cord. No tape, no tube over a nick."),
    ("step", "E6", "Rocker: test it, practise on a spare", "nothing plugged in", [(2, "rocker"), (4, "tube")], "s5",
     "Meter on both tabs: beep in one position, silent in the other. Mark the beep side ON. Now solder a **spare** rocker to the practice piece, tubes and all. Click it, pull it, meter it, try it in the gauge. Good? Do the real one.", 6.5),
    ("img", "tab", 0.90),
    ("p", "**The real one.** Two tubes, 22 mm long, on each live end first, pushed back to the jacket. Strip 8 mm, through the hole, fold it back flat: it holds by itself. A metal clip on the bare wire keeps the heat off the tubes. Iron on tab and wire together, **three seconds at most**, then let it cool before the second tab. "
          "The rocker's body is plastic and softens: too long, and the tab goes loose. It does not matter which live end goes to which tab. A joint that fails is cut out; if the live end is then too short, cut the whole window off and open a new one nearer the plug."),
    ("p", "**Look and pull:** no spike, no loose strand, tab firm in the body, the rocker still clicks. Then shrink: inner tube right **down to the body**, the outer one over it, ends **10 mm or more past the metal**. Short bursts, nozzle pointing away from the rocker, box on another table. No metal of the tab may be in sight."),
    ("step", "E7", "Prove the switch with the meter", "plug in your hand", [], "t-meter",
     "Bag off, for the test only. Do every line of the table below, each one with the rocker ON and with it OFF. One wrong answer: stop, cut the joint out, start again at E6.", 4.5),
    ("table", ["Probes on", "Rocker ON", "Rocker OFF"], [
        ["Live blade (left, pin down) and the LIVE wire at the cut end", "beep", "**silent**"],
        ["Neutral blade and the NEUTRAL wire", "beep", "beep"],
        ["Round pin and the EARTH wire", "beep", "beep"],
        ["Blade to blade", "silent", "silent"],
        ["Round pin to each blade", "silent", "silent"],
    ]),
    ("warn", "**A switch in the neutral looks like this:** live beeps in both positions, and neutral goes silent when OFF. The lamp would light and go out as if all were well, and stay live while dark. It means the wrong wire was cut. Do not use that cord."),
    ("step", "E8", "Lay the wiring in the switch box", "plug in its bag, all cold", [(1, "sbox"), (2, "tie")], "s3",
     "Turn the cord so that LIVE lies on the rocker's side. Rocker into its slot, cord into the two end slots, **one tab on each side of the rib**. Neutral and earth go behind the cross rib, in a loose loop. Then one nylon tie at each end, round the **jacket** and the bar under it.", 9),
    ("warn", "**The ties hold the jacket, not the wires.** At least 3 mm of jacket shows inside each bar. Tight enough that the cord does not slide, not so tight that it cuts in. If the tubes do not go in beside the rib, do not force them and do not cut the rib away: take a thinner tube size, or print the box with a smaller RIB_T, not under 0.8 mm."),
    ("step", "E9", "Close it, pull it, test it again", "nothing plugged in", [(1, "slid"), (2, "tie")], "s4",
     "No wire on the edge of the box. Lid on: tongue into the rocker's slot. One nylon tie in each groove. Pull the cord on both sides, about as hard as lifting a full one-litre bottle. Push and pull the rocker. Then the whole table of E7 again. Bag back on.", 7.5),

    ("h", "F  Wiring and tests at the lamp"),
    ("warn", "The plug is **in its bag, on the table**, where you can see it. The bulb is **out** of the socket until chapter G. The joint box is on another table until F7. The switch box is closed, and stays closed."),
    ("step", "F1", "Leads through the head", "unplugged", [(1, "socket"), (1, "sleeve")], "e2",
     "Slide **both** socket leads into one piece of sleeve. Pass the sleeve through the 7 mm hole from inside, and seat the socket in its cradle. At least 5 mm of sleeve stays inside the head, so no lead touches the edge of the hole.", 6.5),
    ("p", "**How long is the sleeve?** The leads are 150 mm. In our 3D pose the live lead uses about 139 mm of it and the neutral lead about 131 mm, joints included: **enough, with little to spare**. "
          "Before you cut anything, set the pose with the empty box on the back, lay a string along the way, and turn the head to its limits. The sleeve runs from inside the head to 10 mm inside the box. "
          "If the way from the socket to the top of the box is more than 65 mm, bring the head closer. Do not lengthen a lead with a third joint."),
    ("step", "F2", "Cut to length, and tubes on first", "unplugged", [(6, "tube")], "part-tube",
     "Is **600 V** on the kit? Cut **earth** to 20 mm. Cut 15 mm off the **LIVE** cord wire, and 15 mm off **one** socket lead: that lead is for neutral. Now the joints cannot face each other. Slide two tubes, 35 mm long, on **each socket lead**, back against the sleeve, away from the heat.", 6),
    ("img", "stagger", 0.92),
    ("p", "The inner tube is the smallest that slides over the wire's insulation and will shrink tight on it. The outer one is the smallest that slides over the inner. Shrink a trial pair on a scrap of the cord you cut off. "
          "If it is loose when fully shrunk, take a smaller size."),
    ("step", "F3", "Wrap, then solder", "unplugged, head 10 cm away", [(1, "cord"), (1, "socket")], "part-cord",
     "Off the figure, with a piece of cardboard between head and joint: there is about 10 cm of lead to work on. Strip 28 mm. Cross the wires, wrap each round the other, **three tight turns or more**. It must hold by itself. Then solder it: heat the wires, feed the solder to the wires.", 5.5),
    ("img", "splice", 0.92),
    ("p", "LIVE cord wire to the **longer** socket lead, NEUTRAL to the **shorter** one. A GU10 bulb works either way round, so the socket does not mind. EARTH is joined to nothing. "
          "Trim the wire tips flush before you solder, and be quick: too long, and the cord's insulation shrinks back."),
    ("step", "F4", "Check each bare joint", "unplugged", [], "t-meter",
     "**Look:** solder has flowed into every turn, the metal is smooth, and no strand or spike stands up. **Pull:** firmly, by hand. Nothing moves. **Meter, rocker ON:** left blade to one socket contact beeps, right blade to the other beeps, all else is silent. A bad joint is cut out now, not covered.", 5.5),
    ("warn", "**A round blob is a bad joint, even when the lamp lights.** A good joint is slim: you can still see the turns of wire under the solder, and it is hardly thicker than the insulation beside it. "
             "A blob with points can pierce the tube, and the tube may be too small to pass over it and still grip the wire behind it. It comes from putting the solder on the iron and carrying it to the wire. "
             "To mend it: plug out, cut the wires just behind the blob, strip, wrap and solder again. Hold the iron under the wires for two or three seconds, feed the solder to the **wires** from above, and stop as soon as it has run in. "
             "Is the lead now too short for the pose? Then use a new socket: you have six."),
    ("step", "F5", "Shrink two tubes, cap the earth", "unplugged", [(6, "tube")], "f5",
     "Let the joint cool. Centre the inner tube: at least **10 mm past the metal on each side**. Hot air from the middle to the ends, until a ring of glue shows. Let it cool, then the outer tube the same way. Earth: cut it flush, slide on a tube that passes the end by 10 mm, shrink, and pinch the tip shut with pliers while hot. Then a second one over it.", 6.5),
    ("warn", "**Shrink away from the head, the box and the cord's jacket.** Tubes of this kind need about 100 to 125 C; many hair dryers do not reach that evenly, and a lighter burns the tube and the wire. "
             "A tube that is split, scorched or pierced comes off, and the joint starts again. **Never one tube round both joints. Tape is not insulation here.**"),
    ("p", "**The tubes do not hold the lamp together.** Their glue grips poorly on the socket's silicone leads, and solder makes a stiff spot that breaks if it is bent again and again. So the two cable ties in F7 carry every pull, and the joints lie still in the box."),
    ("step", "F6", "Prove the whole lamp with the meter", "unplugged, bulb out", [], "part-socket",
     "The tests in the picture below, **with the rocker ON and OFF**. Touch the contacts **inside** the socket's holes. Do the last one on both contacts. Any other result: cut out the joint and start again at F2.", 4),
    ("img", "t-lamp", 0.92),
    ("table", ["If you find", "It means", "Do this"], [
        ["Blade to blade beeps", "short circuit: this is the BOOM, found for free", "do not plug in; look for a pierced tube or a stray strand"],
        ["Live blade beeps with neither contact", "rocker OFF, or a loose or cold joint", "rocker ON; then cut the joint out, new joint"],
        ["OFF silences the neutral, not the live", "the switch is in the neutral", "do not plug in; back to E4"],
        ["The round pin beeps with anything", "the earth wire touches something", "do not plug in; new cap"],
        ["The beep comes and goes when you move the cord", "a bad joint or a broken wire", "new joint; if it stays, new cord"],
    ]),
    ("step", "F7", "Lay the wiring in the box", "unplugged, all cold", [(1, "box"), (2, "tie")], "e3",
     "Now the box comes back. Cord into the lower slot, sleeve into the upper one. **One joint in each side channel**, live low, neutral a little higher. The capped earth stays in the middle. Then one nylon tie round the cord's **jacket** and its bar, and one round the sleeve and its bar.", 10),
    ("warn", "**Both ties are needed.** Tight enough that nothing slides, not so tight that they cut in. Cut the tails flush. The wires inside hang in loose loops: a pull from outside must stop at the tie. No joint may lie in a bend."),
    ("step", "F8", "Close the box", "unplugged", [(1, "lid"), (2, "tie")], "e4",
     "Tuck the wires in so the lid touches nothing. Lid on, one nylon tie in each groove. Now pull the cord, about as hard as lifting a full one-litre bottle, then the sleeve, more gently: nothing may slide. Do all the tests of F6 again.", 6.5),
    ("step", "F9", "Set the cord's way out", "unplugged", [(1, "ring"), (1, "bulb")], "e5",
     "Press the head on the neck and the box in the back. The cord hangs behind the legs, past no joint that could pinch it. Turn the head to both ends: the sleeve must stay slack. "
     "Only now push the bulb in, turn it until it stops, and twist the ring on. One last test, blade to blade, rocker ON and OFF: it must **not** beep.", 9),
    ("h", "Two other ways"),
    ("p", "**The MercadoLibre lamp cord, in place of the laptop cord and the switch box.** Two soldered joints in place of four. First look at the plug: **one blade must be wider**. If they are the same, do not use this cord for this lamp. The narrow blade is live. Nothing plugged in, meter on:"),
    ("table", ["Probes on", "Switch on", "Switch off"], [
        ["Narrow blade and one wire: mark it LIVE", "beep", "silent"],
        ["Wide blade and the other wire: mark it NEUTRAL", "beep", "beep"],
        ["Blade to blade", "silent", "silent"],
    ]),
    ("p", "If switching off silences only the wide blade, the switch is in the neutral: do not use that cord. It has a flat jacket and two wires, and the listing gives no wire size and no current: read the print on it. You skip E3 to E9, but its jacket still has to come off: before the table, take it off over 78 mm at the bare end, as in E3, and strip 5 mm from each wire. There is no earth wire to cap. In F6, use this table with the socket contacts in place of the wires. All else is the same."),
    ("p", "**Without solder at the lamp end: lever connectors.** Use two 2-way connectors, WAGO 221-412 or a certified equal, 450 V. Strip 11 mm, or the length printed on them. Lever up, wire to the stop, lever down, pull. No copper outside. "
          "One goes in each side channel [measure the fit]. No tubes on these two joints: the connector is the insulation. The earth wire still gets its cap; with no hot air, give it a third connector of its own. "
          "Leads, ties and all meter tests stay the same."),
]
