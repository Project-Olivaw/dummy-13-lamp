"""The manual's text, last part: sources."""
CATALOG = {}
BLOCKS = [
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
        ["10", "Rocker KCD11-101, 3 A 250 V, 6 A 125 V. Its other sizes are not given, and other shops disagree about them. Three seconds at 345 C: E-Switch's advice for hand soldering switches, not this maker's", "bigtronica.com; docs/sources.md"],
        ["11", "NEC 400.13, flexible cord without splices: read in articles about the code, not in the code. No source found for a home-made switch box", "docs/sources.md"],
    ]),
    ("p", "The figure: **Dummy 13 Version 1.0**, (c) 2024 Gabriel Rosiak (soozafone, Lucky 13 Toys), CC BY 4.0. The lamp: **Dummy 13 GU10 Lamp Remix** by SpaceKaseJase, CC BY-NC-SA 4.0, after "
          "**Dummy 13 Lamp mode** by Teseties. Parts are drawn here from those files, recoloured and posed by us. This guide and its pictures: CC BY-NC-SA 4.0. No endorsement by any of them is implied. "
          "The figure and lamp pictures come from ../pictures.sh and the owner's plate files; the boxes, the crowns and the kits' added shapes are our own, in hardware."),
]
