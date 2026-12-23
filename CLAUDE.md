# Dummy 13 Lamp

A desk lamp guide for a reader who has never wired mains. **Designed, nothing wired or tested yet.** Keep that sentence
true: when the lamp exists, replace `[measure]` marks with measurements, one at a time.

- **Electrical text is the product.** Every rating or rule has a source in `docs/sources.md`. Never invent one. Never write "safe" as a
  promise. The order "meter first, wall second" and "plug out in every wiring step" do not change.
- Main route: laptop cord PC003 with its C5 end cut off, two soldered joints under two 600 V shrink tubes each, earth capped, switched at a power strip.
  Alternatives: ready-made polarised lamp cord with switch; lever connectors. Never remove the earth pin. No mains switch in the figure.
- NEMA 5-15 plug, blades towards you, earth pin down: live is **left**. The outlet is the mirror image. Check every drawing against this.
- **Licences** (`LICENSES.md`): never commit a 3MF or STL of the figure or lamp, nor a picture from the model pages. The sword and pistol
  have no known licence: no renders. Pictures and text are CC BY-NC-SA 4.0.
- `hardware/cad/joint_box.py` is our only part. `docs/manual/pictures.sh` draws all pictures from the owner's plate files (`LAMP_PLATES`);
  `docs/manual/build.sh docs` makes the PDF. Do not use `build.sh` without `docs` here.
- Part names F.. (frame) and A.. (armour) are numbered by `docs/manual/tools/lamp_parts.py`; where each one goes is in `lamp_fig.py`.
- Files whose first line says "Olivaw makerkit file" are changed in `olivaw-makerkit`, not here.
- `cd video && pnpm verify` green before done. No emojis. English. They/them. Commits without AI attribution.
