# Dummy 13 Lamp

A desk lamp guide for a reader who has never wired mains. **Designed, nothing wired or tested yet.** Keep that sentence
true: when the lamp exists, replace `[measure]` marks with measurements, one at a time.

- **Electrical text is the product.** Every rating or rule has a source in `docs/sources.md`. Never invent one. Never write "safe" as a
  promise. The order "meter first, wall second" and "plug out in every wiring step" do not change.
- Main route: laptop cord PC003 with its C5 end cut off, the KCD11-101 rocker in `switch_box.py`'s printed box in the cord
  (only LIVE is cut), four soldered joints under two 600 V shrink tubes each, earth capped. Second: the MercadoLibre lamp cord, only if one blade is wider.
  Lever connectors are a note for the lamp end. Never remove the earth pin. No mains switch in the figure. Our boxes are not certified: say so.
- NEMA 5-15 plug, blades towards you, earth pin down: live is **left**. The outlet is the mirror image. Check every drawing against this.
- **Licences** (`LICENSES.md`): never commit a 3MF or STL of the figure or lamp, nor a picture from the model pages. The sword and pistol
  have no known licence: no renders. Pictures and text are CC BY-NC-SA 4.0.
- `hardware/cad/joint_box.py` and `switch_box.py` are our only parts. A tie bar's tunnel runs ACROSS the cord, or the tie cannot grip it. `docs/manual/pictures.sh` draws all pictures from the owner's plate files (`LAMP_PLATES`);
  `docs/manual/build.sh docs` makes the PDF. Do not use `build.sh` without `docs` here.
- Part names F.. (frame) and A.. (armour) are numbered by `docs/manual/tools/lamp_parts.py`; where each one goes is in `lamp_fig.py`.
- Files whose first line says "Olivaw makerkit file" are changed in `olivaw-makerkit`, not here.
- `cd video && pnpm verify` green before done. No emojis. English. They/them. Commits without AI attribution.
