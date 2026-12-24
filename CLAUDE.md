# Dummy 13 Lamp

A desk lamp guide for a reader who has never wired mains. **One lamp is built and lights (owner, 23 December 2026) on the second route, the MercadoLibre cord; the PC003 and rocker route is not built; no meter reading or
temperature is recorded yet, and the armour kits are designed, not printed.** Keep that true: replace `[measure]` marks with measurements, one at a time.

- **Electrical text is the product.** Every rating or rule has a source in `docs/sources.md`. Never invent one. Never write "safe" as a
  promise. The order "meter first, wall second" and "plug out in every wiring step" do not change.
- Main route: laptop cord PC003 with its C5 end cut off, the KCD11-101 rocker in `switch_box.py`'s printed box in the cord
  (only LIVE is cut), four soldered joints under two 600 V shrink tubes each, earth capped. Second: the MercadoLibre lamp cord, only if one blade is wider.
  Lever connectors are a note for the lamp end. Never remove the earth pin. No mains switch in the figure. Our boxes are not certified: say so.
- NEMA 5-15 plug, blades towards you, earth pin down: live is **left**. The outlet is the mirror image. Check every drawing against this.
- **Licences** (`LICENSES.md`): never commit a 3MF or STL of the figure or lamp, nor a picture from the model pages. The sword and pistol
  have no known licence: no renders. Pictures and text are CC BY-NC-SA 4.0.
- `hardware/cad/joint_box.py` and `switch_box.py` are our boxes. A tie bar's tunnel runs ACROSS the cord, or the tie cannot grip it. `docs/manual/pictures.sh` draws all pictures from the owner's plate files (`LAMP_PLATES`); `pictures-armour.sh` draws the kits, one at a time;
  `docs/manual/build.sh docs` makes the PDF. Do not use `build.sh` without `docs` here.
- **Armour kits** (`hardware/armour/`): our shapes, drawn in `kits/*.py`, fused to the owner's armour parts by `build.py`, cut back wherever they touch
  a neighbour in the poses of `forge.ROM`. `out/` and `print/` hold other people's geometry: never commit them. Only `crowns/*.stl`, `hardware/hands/` and our boxes are wholly ours; `hardware/print/` has them as ready .3mf files (makerkit print kit), the only .3mf files that may be committed. Never call a whole lamp ours: "our remix", with the credit line of `LICENSES.md`. White PETG is ELEGOO **Rapid** PETG, with its own preset. The crown slips over
  the PETG ring; PLA colours stay off the head, ring, neck socket and boxes. Kit colours are the owner's spools (`hardware/bom.md`).
- **Two colours without a multicolour printer:** `Kit.trim` splits part of our shape off as a glued-in piece. `print/<KIT>/<colour-plastic>/` holds plates and single parts per spool
  (owner's wish, 24 December 2026: one colour at a time, straight into OrcaSlicer). The plates hold one hand, so every picture uses our own `hand()`; accessories share one 7.7 mm shaft.
- **Fit, from the owner's first print:** chest and legs needed hard sanding, arms and ball joints fitted. `forge.EASE` gives only those original parts more room; do not touch the arms,
  the frame or the scale. The frame keeps 0.28 mm layers, contour 0 and hole 0.025: that is what fitted. `hardware/armour/orca.py` holds the OrcaSlicer presets; `ORCA_BASE` is a .3mf from the owner's OrcaSlicer. `plates.py` splits any bed over `MAX_HOURS` (7), the owner's wish. Robots use the makerkit's print kit instead (`olivaw-makerkit/docs/print.md`).
- **Style, from the owner:** the first six kits looked too alike. A new kit needs its own silhouette, not only new trim.
- **Memory: the owner's Mac has 16 GB and has crashed on this build.** One kit, one slice, one render at a time, through `hardware/armour/guard.py`. Never subtract or join many near-identical solids
  in one manifold call: one at a time. Blender on the GPU uses memory that `ps` does not show: `LAMP_DEVICE=CPU` when it is short.
- Part names F.. (frame) and A.. (armour) are numbered by `docs/manual/tools/lamp_parts.py`; where each one goes is in `lamp_fig.py`.
- Files whose first line says "Olivaw makerkit file" are changed in `olivaw-makerkit`, not here.
- `cd video && pnpm verify` green before done. No emojis. English. They/them. Commits without AI attribution.
