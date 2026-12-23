# Parts and shopping

Prices and links were seen on 23 December 2026, in Colombian pesos (COP). They are what the listings say.
**Nothing below was bought or checked in the hand.**

## Owned

| Part | From | Check |
| --- | --- | --- |
| Figure, armour and lamp parts at 250 % | five plate files, reported printed | the files hold **one hand only**; PETG by their settings |
| GU10 ceramic socket, silicone leads 150 mm | DiCUNO 6-pack, 250 V 300 W | lead thickness (listed 0.75 mm2) and what the supplied wire connector is |
| GU10 LED bulb, 7 W, 500 lm, 5000 K, dimmable | DEWENWILS 10-pack | 120 V, and any "not for enclosed fixtures" note on the box |
| PETG, red | ELEGOO 1 kg | for the joint box |
| Soldering iron and solder | owner | rosin-core electronics solder; never acid flux or plumber's solder |
| 5:1 shrink tube kit, adhesive-lined, dual wall, black | owner | **600 V printed on the tube, bag or listing**, and its shrink temperature. Not known yet. No 600 V: do not use it here |

## To buy (recommended route)

| Part | Quantity | Look for | Listing |
| --- | --- | --- | --- |
| Laptop power cord, three-pin plug to cloverleaf (C5), Halux PC003, 1.5 m, 2.5 A 250 V | 1 | copper; 18 AWG / 0.75 mm2 or thicker; three wires; flat 8 x 3 mm as listed. The listing states neither copper nor wire size | [Homecenter 3108432, 11,900](https://www.homecenter.com.co/homecenter-co/product/3108432/cable-plano-de-poder-2-pc003/3108432/) |
| Silicone-coated fibreglass sleeve, 6 mm inside | 15 cm, buy 50 cm | 600 V, 200 C | electrical or motor-winding shop |
| Nylon cable ties, 2.5 mm x 200 mm | 6, buy a bag | nylon, not metal | any hardware shop |
| Multimeter, if you have none | 1 | must beep on continuity | [Homecenter 656798, 47,900](https://www.homecenter.com.co/homecenter-co/product/656798/); its title does not say it beeps |
| Hot-air gun, if you have none | 1 | 120 C or more; many hair dryers are not hot enough for this tube | any hardware shop, or borrow |
| Power strip with switch | 1 | three-hole outlets, breaker or fuse inside. It is the lamp's switch | you may own one |

**Never cut the round earth pin off the plug, and never use a three-to-two adapter.** The outlet must have three holes.

## The other ways

**Want a switch on the cord?** A ready-made two-wire lamp cord with plug and inline switch, only if one blade is wider than the other:
[MercadoLibre, 9,900](https://www.mercadolibre.com.co/cable-con-interruptor-para-bombillo-o-lampara-110-220-negro/up/MCOU3795680135) or
[Mundi Luz, 13,037](https://articulo.mercadolibre.com.co/MCO-585318210-cable-para-lampara-con-interruptor-y-clavija-integrada-_JM).
Neither listing states wire size, copper, length or plug type in what we saw. Ask first: "La clavija es polarizada, con una pata mas
ancha que la otra? Que calibre es el cable, y es de cobre? El interruptor corta la fase?" If both blades are the same width, send it back.

**No solder?** Two 2-way lever connectors, WAGO 221-412 or a certified equal, 450 V, for flexible wire: one in each channel of the box.
None were seen at Homecenter; ask at an electrical shop.

**Do not put the inline switch 189445 (Halux) on the laptop cord:** it is made for flat two-wire cord.

## Not recommended here: the small rocker

[KCD11-101](https://bigtronica.com/interruptores/suiches/balancin/suiche-balancin-mini-2pos-2pin-3a-rojo-5053212000202.html),
550 COP, 3 A at 250 V, 6 A at 125 V. **Its rating is ample.** Its two bare blade terminals are the issue: they need insulated
crimp terminals, a closed box and strain relief. Good for a battery project.

## Printed here

| File | What | Print |
| --- | --- | --- |
| `cad/joint-box-peg-test.stl` | peg on a small block | first, to try the fit in the figure's back |
| `cad/joint-box-body.stl`, `cad/joint-box-lid.stl` | the joint box | PETG, 3 walls, body standing on its cord-slot end, support under the peg only |
| `cad/joint-box-body-round-cord.stl`, `cad/joint-box-lid-round-cord.stl` | the same box for a round cord up to 8 mm | only if the cord that arrives is round, not flat |

The box is not certified and PETG burns. It covers and anchors; the insulation is the two shrink tubes on each joint.
A bought closed plastic junction box tied to the back does the same job if you prefer a certified one.
