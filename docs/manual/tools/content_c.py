"""The manual's text, part 3: first power (G), use, faults, sources."""
CATALOG = {}
BLOCKS = [
    ("h", "G  First power"),
    ("p", "Do this only when every test in chapter F has passed. Do it in daylight, with another adult near, and know where the breaker for this outlet is."),
    ("step", "G1", "Set the table", "strip switched off", [], "t-power",
     "Lamp on a bare, hard table, with no paper, curtain or bedding near. Power strip switched **off**, plugged into a GFCI outlet if there is one (bathrooms and kitchens often have them: test and reset buttons). "
     "Take the bag off the plug and plug the lamp into the strip. Dry hands, dry floor.", 6.5),
    ("step", "G2", "The first ten seconds", "nobody touches the lamp", [], "hero",
     "Stand back and switch on **at the strip**. The lamp lights: look, listen and smell for ten seconds. Then switch off at the strip, unplug, and feel the box and the cord. They must be as cool as the room.", 7),
    ("table", ["What happens", "What to do"], [
        ["Lights up, silent, no smell", "go on to G3"],
        ["Nothing", "strip off, **unplug**, then see the fault table"],
        ["The breaker or the GFCI trips", "unplug the lamp first. Do not switch the breaker on again with the lamp plugged in. Go back to F6"],
        ["Buzzing, crackling, smoke or a hot smell", "strip off or breaker off, **do not touch the lamp**, then unplug. Do not try again: have an electrician look at it"],
        ["Fire", "cut the power at the breaker. **Never water on it.** Dry-powder or CO2 extinguisher if it is small; if not, leave and call 123"],
        ["Someone gets a shock", "cut the power before you touch them, then call 123"],
    ]),
    ("step", "G3", "The first hour, with you in the room", "", [], "part-housing",
     "Light on, pointing down as it will be used. After 10, 30 and 60 minutes: strip off, unplug, and measure the red shell near the ring and near the top. An infrared or kitchen probe thermometer works. "
     "Without one: if you cannot keep a finger on it for five seconds, it is too hot.", 5),
    ("table", ["Shell temperature after one hour", "Meaning"], [
        ["below 50 C", "good; check again after a warm afternoon"],
        ["50 to 60 C", "too close: use a 3 or 4 W GU10 LED"],
        ["above 60 C, or soft, or it smells", "stop using it. Smaller LED, and vents in the head, before any new try"],
    ]),
    ("p", "**Why 60 C.** The limits are our own choice, with a margin. PETG softens at roughly 70 to 80 C (glass transition 77 to 81 C in two makers' data sheets [6]; ELEGOO's own was not found). "
          "PLA softens near 55 to 60 C, so if any head part is PLA, print it again in PETG. A comparable 7 W GU10 LED is allowed to reach **95 C** at its hottest body point [7], more than PETG can take. "
          "The bulb sits in a nearly closed printed cup, so **the head's real temperature is the biggest unknown in this lamp** [measure]. The maker of the lamp reports no heat trouble with an LED, printed in ASA, which resists more heat than PETG. "
          "Look on the bulb's box too: some LED bulbs say \"not for totally enclosed fixtures\"."),

    ("h", "Using the lamp, and faults"),
    ("table", ["Do", "Do not"], [
        ["**Pull the plug** before you change its pose or its bulb. Strip off is not enough", "Pose it by pulling the cord or the sleeve"],
        ["Switch off when you leave the room, until it has run many hours", "Cover the head, or point it at cloth from close by"],
        ["Look at cord, sleeve and lid ties once a month", "Use it in a bathroom, outdoors, or near a sink"],
        ["Replace the bulb only with a GU10 **LED** of 7 W or less, 120 V", "Fit a halogen, or a 12 V bulb"],
        ["Keep it from small children: it looks like a toy", "Use it on a dimmer before you have read the bulb's box"],
    ]),
    ("p", "**Will it stand?** By our weight estimate, the centre of mass falls between the feet in the pose on the cover, but the cord can still pull it over. If it tips, print a wide plastic base, or bend the knees more."),

    ("p", "**Faults.** Unplug first, every time. Then take the bulb out and use the meter."),
    ("table", ["Fault", "Likely cause", "Check"], [
        ["Does not light", "bulb not turned to its stop, strip off", "try the bulb in another lamp, then F6"],
        ["Flickers", "loose bulb, bad joint, or a dimmer", "seat the bulb; F6 while you move the cord"],
        ["Glows faintly with the strip off", "the strip cuts the neutral, or the outlet is wired backwards", "outlet tester, or an electrician"],
        ["Trips the GFCI", "current leaks: damp, or damaged insulation", "do not use it; look at the sleeve and hole edges"],
        ["Box warm", "bad joint", "open it, cut the joint out, new joint"],
        ["Head droops", "loose ball joint, or a soft head", "if the head is hot, stop: see G3"],
        ["Sleeve or lead scraped", "sharp hole edge, or a pose too tight", "replace the socket and sleeve, smooth the hole"],
    ]),
    ("warn", "**Call an electrician** when the meter does not do what this guide says and you do not know why. When a breaker or GFCI trips twice. When something smelled, sparked or got warm. "
          "When the outlet is loose, warm or has no round hole. When you want metal on the lamp. And before the first power-up, if you would simply like a second pair of eyes: it is ten minutes' work for them, with the lid open."),

    ("h", "Sources"),
    ("table", ["No.", "What", "Where"], [
        ["1", "RETIE, Resolution 40284 of 23 June 2026: Book 3, table 3.5.a (120 V: live black or phase colour, neutral white, earth bare or green) and title 9 (voltage levels); Book 2, 2.3.8.1 (narrow slot is live; single-phase plugs fit one way only); Book 3, 3.17.16 d, h, k (soldered joints are allowed, insulated as well as the wire, in a box)", "minenergia.gov.co"],
        ["2", "DEWENWILS GU10 7 W, 120 V: shop listings. The maker's page did not open", "lowes.com, item 5013366269"],
        ["3", "DiCUNO GU10 socket: shop listings, read through search results only", "docs/sources.md"],
        ["4", "Cord PC003: 2.5 A, 250 V, type B plug, 8 x 3 mm", "homecenter.com.co, 3108432"],
        ["5", "Adhesive-lined tube, 600 V, 125 C, shrinks at 100 to 125 C: Qualtek, 3M, CJS. **Not your kit**", "docs/sources.md"],
        ["6", "PETG data sheets, Ultimaker and Polymaker", "docs/sources.md"],
        ["7", "Ledvance 7 W GU10: 95 C at the tc point", "ledvance.com"],
        ["8", "Splice first, then solder, then insulate like the wire: the NEC rule as printed in California Title 8, 2340.14(c). Three turns, trimmed ends, tube over the insulation: NASA-STD-8739.4A, 9.8 and 19.7", "docs/sources.md"],
        ["9", "Which blade is live on a NEMA 5-15 plug", "docs/sources.md"],
    ]),
    ("p", "The figure: **Dummy 13 Version 1.0**, (c) 2024 Gabriel Rosiak (soozafone, Lucky 13 Toys), CC BY 4.0. The lamp: **Dummy 13 GU10 Lamp Remix** by SpaceKaseJase, CC BY-NC-SA 4.0, after "
          "**Dummy 13 Lamp mode** by Teseties. Parts are drawn here from those files, recoloured and posed by us. This guide and its pictures: CC BY-NC-SA 4.0. No endorsement by any of them is implied. "
          "The figure and lamp pictures come from ../pictures.sh and the owner's plate files; only the joint box comes from the STEP file named below."),
]
