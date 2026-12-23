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

## Parts

- Bulb, 7 W 120 V: [Lowe's listing](https://www.lowes.com/pd/-/5013366269), extract. The maker's page gave error 429. No statement about enclosed fixtures was found.
- Socket, 250 V 300 W, 0.75 mm2, 150 mm: [reseller listing](https://www.desertcart.sg/products/769303939-dicuno-gu10-ceramic-socket-lamp-holder-6-inch-long-wire.md), extract.
- WAGO 221-412, 450 V 32 A, 0.14 to 4 mm2 fine-stranded, strip 11 mm, 85 C: [WAGO](https://wago.com/gb/installation-terminal-blocks-and-connectors/compact-splicing-connector/p/221-412). Outside size not verified: [measure].
- Rocker KCD11-101: [Bigtronica](https://bigtronica.com/interruptores/suiches/balancin/suiche-balancin-mini-2pos-2pin-3a-rojo-5053212000202.html)
- Inline switch 189445: [Homecenter](https://www.homecenter.com.co/homecenter-co/product/189445/)
- Sleeve class 600 V, 200 C: [Synflex](https://www.synflex.com/en/system-seiten/product-1/glasfaserschlauch-hgs-sv6h-ul-1015), [Varglas](https://professionalplastics.com/VarglasSiliconeRubberSleevingGradeH200C)
- The two MercadoLibre cords: listing title, price and rating only, passed on from a separate search.

## Heat

- PETG glass transition about 77 to 81 C, heat deflection about 62 to 78 C: [Ultimaker](https://um-support-files.ultimaker.com/materials/2.85mm/tds/PETG/Ultimaker-PETG-TDS-v1.00.pdf), [Polymaker](https://polymaker.com/wp-content/uploads/lana-downloads/PolyLite_PETG_TDS_EN_V5.4.pdf). ELEGOO's own sheet was not found.
- A comparable 7 W GU10 LED, 95 C allowed at the tc point: [Ledvance](https://ledvance.com/gtin/4058075433663). This is not the DEWENWILS bulb.
- PLA near 55 to 60 C: general knowledge, no source read.
- The 50 and 60 C limits in the guide are our own choice.

## Meter

- Continuity test, circuit off, OL for open: [Fluke](https://www.fluke.com/en-us/learn/blog/electrical/what-is-continuity), [Adafruit](https://learn.adafruit.com/multimeters/continuity.md)

## Our own numbers

- Backpack space 13 x 14 x 44 mm, sleeve run about 90 mm, one hand on the plate, feet level within 1.3 mm in the drawn pose: measured in the 3D files, not on printed parts.
- Weight estimate for the balance: plastic at 60 % fill plus an assumed 45 g for bulb and socket. [measure]
- 123 as the emergency number, and what to do in a fire or a shock: general knowledge, not looked up for this guide.
