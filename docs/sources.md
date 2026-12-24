# Sources

Looked up on 23 December 2026. "Extract" means the page itself refused us (error 403 or 429) and we read only what a search result showed.

## Rules and supply in Colombia

- RETIE, Resolution 40284 of 23 June 2026, Diario Oficial 53.539:
  [Book 3](https://www.minenergia.gov.co/documents/15921/Libro-3-Resolucion-40284-23-06-2026.pdf): table 3.5.a, page 26 (120 V single phase: live black or the phase colour, neutral white, earth bare or green); title 9, page 30 (voltage levels from NTC 1340); page 146 (high-sensitivity GFCI in wet places).
  [Book 2](https://www.minenergia.gov.co/documents/15920/Libro-2-Resolucion-40284-23-06-2026.pdf): 2.3.8.1 h (single-phase outlets are polarised with earth, narrow slot live) and j (single-phase plugs may connect only one way).
  The colour table is for wiring in buildings. Flat lamp cord often has no colours, so the guide relies on the meter.
- Outlet types A and B, blade widths 6.3 and 7.9 mm: [World Standards](https://www.worldstandards.eu/electricity/plugs-and-sockets/ab/)
- Ribbed or striped side of flat cord is neutral: [iFixit](https://www.ifixit.com/Guide/Electrical+Plug+Replacement/44824), [InspectAPedia](https://inspectapedia.com/electric/Electrical-Wall-Plug-Wire-ID-Connections.php)
- A GFCI still protects with a two-blade plug: [Argonne National Laboratory](https://www.aps.anl.gov/files/APS-Uploads/ASD/pdf/2016-GFCI-PowerTools.pdf)

## Which blade is live

- NEMA 5-15 plug and outlet faces, white (neutral) marked: [plug](https://commons.wikimedia.org/wiki/File:NEMA_5-15P.svg) and [outlet](https://commons.wikimedia.org/wiki/File:NEMA_5-15R.svg), Wikimedia Commons, looked at on 23 December 2026. Both are drawn with the earth **up**: neutral is left on the plug and right on the outlet. Turned round, earth **down**, live is **left** on the plug and right on the outlet.
- The same from [Wikipedia, NEMA connector](https://en.wikipedia.org/wiki/NEMA_connector): outlet with earth at the bottom has neutral upper left, live upper right; plugs run the other way round. It also says the neutral blade of a 5-15 plug is not always wider, because the earth pin already fixes the way it fits.
- RETIE Book 2, 2.3.8.1 j, above: a plug may be polarised **or** have an earth pole.
- NEMA's own drawing was not read. That is one more reason to use the meter, and it cannot show a mirror mistake: it only finds which wire belongs to which blade.

## Solder and shrink tube

- RETIE Book 3, 3.17.16, pages 89 and 90: d (solder and flux must suit the use), h (joints and free ends covered with insulation certified for the use), k (soldered joints are allowed; no hot spots; same insulation level as the wire; only in accessible places such as boxes).
- "Spliced or joined to be mechanically and electrically secure without solder and then soldered", and insulation equal to that of the wires, free ends included: [California Title 8, 2340.14(c)](https://www.dir.ca.gov/title8/2340_14.html). It carries the wording of NEC 110.14(B). **We did not read NTC 2050 or the NEC itself.**
- [NASA-STD-8739.4A](https://standards.nasa.gov/): 19.7 Western Union splice (three tight turns or more, ends trimmed flush, solder in every turn); 7.2.34 (one layer of tube is the rule, more layers may be added); 7.2.35 (stagger the joints); 7.2.36 (no joint where the cable flexes); 9.8.3 (no split, scorched or half-shrunk tube). Its lap splice (19.4) is not wrapped, so it does not hold before the solder: the guide does not use it.
- 10 mm past the metal and two layers are our choice, more than NASA asks (about 5 mm, one layer).
- Tube like the owner's, **not the owner's**: [CJS dual wall 3:1](https://www.cef.co.uk/), 1000 V, shrinks at 120 C, -55 to 125 C. Qualtek Q5, 600 V, from 100 C (extract). 4:1 dual wall kits at 600 V, 125 to 130 C (extracts). One 5:1 kit found stated no voltage at all.
- Hot-air gun for adhesive-lined tube, hair dryers often too cool: [Clever Creations](https://clevercreations.org/).
- Rosin core for electrical work, acid flux corrodes: Harris Products, product page.
- Glue grips poorly on silicone: inferred from adhesive makers' notes on silicone. No source for this exact pair.
- NEC 400.13 forbids splices in the run of a flexible cord. Here the joint is where cord meets socket leads, in the lamp's own closed box. Whether an inspector sees it that way was not settled.

## Parts

- Laptop cord PC003, 2.5 A, 250 V (300 V maximum), 625 W, 1.5 m, type B plug, 8 x 3 mm: [Homecenter 3108432](https://www.homecenter.com.co/homecenter-co/product/3108432/cable-plano-de-poder-2-pc003/3108432/). Wire size and copper not listed.

- Bulb, 7 W 120 V: [Lowe's listing](https://www.lowes.com/pd/-/5013366269), extract. The maker's page gave error 429. No statement about enclosed fixtures was found.
- Socket, 250 V 300 W, 0.75 mm2, 150 mm: [reseller listing](https://www.desertcart.sg/products/769303939-dicuno-gu10-ceramic-socket-lamp-holder-6-inch-long-wire.md), extract.
- WAGO 221-412, 450 V 32 A, 0.14 to 4 mm2 fine-stranded, strip 11 mm, 85 C: [WAGO](https://wago.com/gb/installation-terminal-blocks-and-connectors/compact-splicing-connector/p/221-412). Outside size not verified: [measure].
- Lamp cord MCOU3795680135: [MercadoLibre](https://www.mercadolibre.com.co/cable-con-interruptor-para-bombillo-o-lampara-110-220-negro/up/MCOU3795680135). 1.5 m, two-blade plug, closed inline switch, "110-220v", brand "A1". No current, wire size or copper stated, and the photos do not show whether one blade is wider.
- Rocker KCD11-101, 3 A 250 V, 6 A 125 V, front 15 x 10.5 mm, depth 10 mm: [Bigtronica](https://bigtronica.com/interruptores/suiches/balancin/suiche-balancin-mini-2pos-2pin-3a-rojo-5053212000202.html)
- Inline switch 189445: [Homecenter](https://www.homecenter.com.co/homecenter-co/product/189445/)
- Sleeve class 600 V, 200 C: [Synflex](https://www.synflex.com/en/system-seiten/product-1/glasfaserschlauch-hgs-sv6h-ul-1015), [Varglas](https://professionalplastics.com/VarglasSiliconeRubberSleevingGradeH200C)
- The two MercadoLibre cords: listing title, price and rating only, passed on from a separate search.

## The switch box

- Sizes of the rocker beyond front and depth: no maker's drawing found. Other shops disagree about the cut-out for a KCD11 (14 x 8.5 mm, 14.25 x 8.25 mm, 12 x 8 mm; extracts). That is why there is a gauge with 13.3 x 8.3, 13.7 x 8.7 and 14.2 x 9.0 mm.
- Hand soldering of switches: 30 W iron at most, 345 C, 2 to 3 seconds: [E-Switch](https://www.e-switch.com/wp-content/uploads/2025/05/Soldering_Guidelines-1.pdf). Another maker writes that quick-connect tabs are not meant for hand soldering at all (Wuerth Elektronik, rocker switch precautions; extract). This rocker's maker says nothing we could find. Hence: practise on a spare, and pull the tab after soldering.
- Switch in the live wire: the reason is our own explanation, that the socket is then dead when the switch is off. It holds only if the outlet itself is wired the right way round.
- NEC 400.13 asks for flexible cord in continuous lengths without splice or tap; we read this in articles about the code, not in the code. Factory inline cord switches are sold and certified as products. **We found no text that settles a home-made switch box in a cord.** Ours is not certified, and an inspector may well refuse it.
- Jacket window of 85 mm, 22 mm tubes, 45 cm from the lamp end, 10 mm of tube past the metal, two layers: our own choices.
- Clearances, from the 3D files with the assumed rocker, not measured on prints: 0.2 mm of play in each direction; a straight 0.6 mm wire finds no way in with the lid on; 6.4 mm of room for the tubes on each tab, beside a 1.2 mm rib.

## Heat

- PETG glass transition about 77 to 81 C, heat deflection about 62 to 78 C: [Ultimaker](https://um-support-files.ultimaker.com/materials/2.85mm/tds/PETG/Ultimaker-PETG-TDS-v1.00.pdf), [Polymaker](https://polymaker.com/wp-content/uploads/lana-downloads/PolyLite_PETG_TDS_EN_V5.4.pdf). ELEGOO's own sheet was not found.
- A comparable 7 W GU10 LED, 95 C allowed at the tc point: [Ledvance](https://ledvance.com/gtin/4058075433663). This is not the DEWENWILS bulb.
- PLA near 55 to 60 C: general knowledge, no source read.
- The 50 and 60 C limits in the guide are our own choice.

## Meter

- Continuity test, circuit off, OL for open: [Fluke](https://www.fluke.com/en-us/learn/blog/electrical/what-is-continuity), [Adafruit](https://learn.adafruit.com/multimeters/continuity.md)

## Our own numbers

- Backpack space 13 x 14 x 44 mm, sleeve run about 65 mm, socket leads needed 139 mm (live) and 131 mm (neutral) of their 150, one hand on the plate, feet level within 1.3 mm in the drawn pose: measured in the 3D files, not on printed parts.
- Weight estimate for the balance: plastic at 60 % fill plus an assumed 45 g for bulb and socket. [measure]
- 123 as the emergency number, and what to do in a fire or a shock: general knowledge, not looked up for this guide.

## Printing

- Drying: PETG Pro at 60 C for 8 hours before use, [ELEGOO's product page](https://us.elegoo.com/products/petg-pro-filament-20-kg). PLA at 55 plus or minus 5 C for 6 hours, [ELEGOO's drying guide](https://wiki.elegoo.com/filaments/fdm-filament-drying-and-storage-guide). Creality's Dry Box 2.0 is sold with a range of 45 to 65 C. Read through search results on 24 December 2026, not on the pages themselves.
- Rapid PETG (white): 250 C and bed 75 C are inside every range we found, [ELEGOO](https://us.elegoo.com/products/rapid-petg-filament-1-75mm-colored-1kg), [SimplyPrint](https://simplyprint.io/filaments/elegoo/rapid-petg) and [users of the spool](https://forum.bambulab.com/t/elegoo-rapid-petg-filament/48209), which do not agree with each other. Read through search results on 24 December 2026. No heat deflection temperature found: near the bulb it needs the same heat check [measure].
- Fit of the first lamp: the owner's report (legs and chest sanded, arms and ball joints fitted) and the settings inside the owner's five plate files. Clearances, areas over air and grip: calculated from the 3D files with our own scripts, not measured on prints.
