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

## To buy (recommended route)

| Part | Quantity | Look for | Listing |
| --- | --- | --- | --- |
| Lamp cord with moulded plug and inline switch | 1 | one blade wider than the other, copper, 18 AWG / 0.75 mm2 or thicker, bare ends | [MercadoLibre, 9,900](https://www.mercadolibre.com.co/cable-con-interruptor-para-bombillo-o-lampara-110-220-negro/up/MCOU3795680135) or [Mundi Luz, 13,037](https://articulo.mercadolibre.com.co/MCO-585318210-cable-para-lampara-con-interruptor-y-clavija-integrada-_JM) |
| Lever connector, 2-way, WAGO 221-412 or certified equal | 2, buy a few spare | 450 V marking, takes flexible wire | none seen at Homecenter; electrical shop |
| Silicone-coated fibreglass sleeve, 6 mm inside | 15 cm, buy 50 cm | 600 V, 200 C | electrical or motor-winding shop |
| Nylon cable ties, 2.5 mm x 200 mm | 6, buy a bag | nylon, not metal | any hardware shop |
| Multimeter, if you have none | 1 | must beep on continuity | [Homecenter 656798, 47,900](https://www.homecenter.com.co/homecenter-co/product/656798/); its title does not say it beeps |
| Power strip with switch | 1 | breaker or fuse inside | you may own one |

**Ask the seller of the cord before buying:** "La clavija es polarizada, con una pata mas ancha que la otra? Que calibre
es el cable, y es de cobre? El interruptor corta la fase?"

Neither listing states wire size, copper, length or plug type in what we saw. If both blades are the same width, send it back.

## If no polarised cord can be found

| Part | Homecenter code | Seen |
| --- | --- | --- |
| Polarised flat plug, Exe, 15 A 150 V, black | 310560 | 2,900 |
| Flat duplex cord 2 x 16 AWG, 10 m, white | 732363 | 44,300 |
| Inline switch for flat cord, Halux, 6 A 120 V, black | [189445](https://www.homecenter.com.co/homecenter-co/product/189445/) (white: 189446) | 12,900 |

The switch is rated far above this lamp's 0.06 A and is listed as RETIE certified, but its reviews are weak: 2.2 of 5 from nine
buyers, six of them one star, one calling it hard to connect and unsafe. This route adds four connections. Have an electrician
make up the cord.

## Not recommended here: the small rocker

[KCD11-101](https://bigtronica.com/interruptores/suiches/balancin/suiche-balancin-mini-2pos-2pin-3a-rojo-5053212000202.html),
550 COP, 3 A at 250 V, 6 A at 125 V. **Its rating is ample.** Its two bare blade terminals are the issue: they need insulated
crimp terminals, a closed box and strain relief. Good for a battery project.

## Printed here

| File | What | Print |
| --- | --- | --- |
| `cad/joint-box-peg-test.stl` | peg on a small block | first, to try the fit in the figure's back |
| `cad/joint-box-body.stl`, `cad/joint-box-lid.stl` | the joint box | PETG, 3 walls, body standing on its cord-hole end, support under the peg only |

The box is not certified and PETG burns. It covers and anchors; the insulation is done by the connectors' own rated housings.
A bought closed plastic junction box tied to the back does the same job if you prefer a certified one.
