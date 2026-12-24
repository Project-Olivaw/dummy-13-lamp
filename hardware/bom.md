# Parts and shopping

Prices and links were seen on 23 December 2026, in Colombian pesos (COP). They are what the listings say.
**What is owned was bought by the owner; nothing has been measured or wired yet.**

## Owned

| Part | From | Check |
| --- | --- | --- |
| Figure, armour and lamp parts at 250 % | five plate files, reported printed | the files hold **one hand only**: print `hardware/hands/hand-left-to-print.stl` for the other; PETG by their settings |
| GU10 ceramic socket, silicone leads 150 mm | DiCUNO 6-pack, 250 V 300 W | lead thickness (listed 0.75 mm2) and what the supplied wire connector is |
| GU10 LED bulb, 7 W, 500 lm, 5000 K, dimmable | DEWENWILS 10-pack | 120 V, and any "not for enclosed fixtures" note on the box |
| Laptop power cord PC003, three-pin plug to C5, 1.5 m, 2.5 A 250 V | [Homecenter 3108432, 11,900](https://www.homecenter.com.co/homecenter-co/product/3108432/cable-plano-de-poder-2-pc003/3108432/) | **main cord.** Copper; 18 AWG / 0.75 mm2 or thicker; three wires in three colours; flat 8 x 3 mm as listed. The listing states neither copper nor wire size |
| 5 rockers KCD11-101, 3 A 250 V, 6 A 125 V | [Bigtronica, 550 each](https://bigtronica.com/interruptores/suiches/balancin/suiche-balancin-mini-2pos-2pin-3a-rojo-5053212000202.html) | one for the lamp, one to practise on. Listing: front 15 x 10.5 mm, depth 10 mm. Measure: rim thickness, body, tab length and distance |
| Lamp cord with inline switch, 1.5 m, two blades, brand "A1" | [MercadoLibre, 9,900](https://www.mercadolibre.com.co/cable-con-interruptor-para-bombillo-o-lampara-110-220-negro/up/MCOU3795680135) | **second route.** Usable only if one blade is wider. Current, wire size and copper are not stated |
| Multimeter | AstroAI, 2000 counts | must beep on continuity: touch the probes together |
| Soldering iron and solder | owner | rosin-core electronics solder; never acid flux or plumber's solder |
| 5:1 shrink tube kit, adhesive-lined, dual wall, black | owner | **600 V printed on the tube, bag or listing**, and its shrink temperature. Not known yet. No 600 V: do not use it here |

## Filament

Owned or on its way, all ELEGOO 1.75 mm, as of 24 December 2026. **Only PETG goes near the bulb:** lamp head, ring, neck socket and both boxes.
PLA softens near 55 to 60 C and is for the body, its armour and the kits' crowns.

| Material | Colours | Amount | Used for |
| --- | --- | --- | --- |
| PETG | black, red | 2 kg, 1 kg | lamp head, ring, neck socket, both boxes; the frame |
| Rapid PETG | white | 4 kg, delivered 24 December | the same, in white |
| PLA+ | black, white, orange | 2 kg each | frame and armour |
| Matte PLA | sunshine yellow, ice blue | 1 kg each, ice blue due 31 December | armour and crowns |
| PLA | brown | 1 kg, due 30 December | armour |
| TPU 95A | black | 1 kg | not needed here |

Which kit uses which spool, and how much: [the armour kits](armour/README.md).

## To buy

| Part | Quantity | Look for | Listing |
| --- | --- | --- | --- |
| Silicone-coated fibreglass sleeve, 6 mm inside | 15 cm, buy 50 cm | 600 V, 200 C | electrical or motor-winding shop |
| Nylon cable ties, 2.5 mm x 200 mm | 8, buy a bag | nylon, not metal | any hardware shop |
| Hot-air gun, if you have none | 1 | 120 C or more; many hair dryers are not hot enough for this tube | any hardware shop, or borrow |
| Power strip with switch | 1 | if you have one: three-hole outlets, breaker or fuse inside. For the first power-up only | you may own one |

**Never cut the round earth pin off the plug, and never use a three-to-two adapter.** The outlet must have three holes.

## The other ways

**Fewest joints:** the owned MercadoLibre lamp cord, as it is: two soldered joints in place of four. Only if one blade is wider than the other and
its meter table in the guide passes. If both blades are the same width, do not use it for this lamp.

**No solder at the lamp end?** Two 2-way lever connectors, WAGO 221-412 or a certified equal, 450 V, for flexible wire: one in each channel of the
joint box. None were seen at Homecenter; ask at an electrical shop.

**No switch box?** Leave it out, and switch the light with a power strip that has its own switch.

**Do not put the inline switch 189445 (Halux) on the laptop cord:** it is made for flat two-wire cord.

## Printed here

| File | What | Print |
| --- | --- | --- |
| `cad/joint-box-peg-test.stl` | peg on a small block | first, to try the fit in the figure's back |
| `cad/joint-box-body.stl`, `cad/joint-box-lid.stl` | the joint box | PETG, 3 walls, body standing on its cord-slot end, support under the peg only |
| `cad/switch-box-fit-gauge.stl` | three cut-outs for the rocker, marked with 1, 2 and 3 dots | before the switch box: it tells which number to set as `SIZE` in `switch_box.py` (now size 2) |
| `cad/switch-box-body.stl`, `cad/switch-box-lid.stl` | the switch box, 63 x 61 x 22 mm | PETG, 3 walls, floor down, lid flat side down, no support |
| `cad/switch-box-lid-round-cord.stl` | its lid for a round cord up to 8 mm; the body is the same | only if the cord is round |
| `cad/joint-box-body-round-cord.stl`, `cad/joint-box-lid-round-cord.stl` | the same box for a round cord up to 8 mm | only if the cord that arrives is round, not flat |

**A joint box body printed before the switch box existed must be printed again.** In the old one the tunnels of the two tie bars ran along the
cord, so a cable tie could not go squarely round cord and bar. Lid and peg test did not change.

The boxes are not certified and PETG burns. They cover and anchor; the insulation is the two shrink tubes on each joint.
A bought closed plastic junction box tied to the back does the same job if you prefer a certified one.
