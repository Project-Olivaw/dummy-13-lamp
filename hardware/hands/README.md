# Hands and accessories

The figure's frame plate holds one hand, a pointing one. These are our own: a closed left and right fist that snap on the wrist balls, and nine things to
hold. All drawn by us, all in this folder. **Designed and sliced; none printed yet.**

![The accessories, as modelled](../../docs/manual/img/accessories.png)

| Accessory | Made for | Stands on the table |
| --- | --- | --- |
| `hammer` | CATHEDRAL | yes |
| `aegis`, a shield | CATHEDRAL | no |
| `foxlight`, a ring staff with a flame | KITSUNE | yes |
| `katana` | RONIN | no |
| `frostglaive` | DRAKE | yes |
| `flag` | HALCYON | yes |
| `trident` | NAUTILUS | yes |
| `sprout`, a crook with a bud | SOLFLOR | yes |
| `ankh` | ANUBIS | yes |

- **One shaft for all:** eight sides, 7.7 mm across. The hole in the fist is 8.0 mm, with two thin ribs that the first shaft shaves to size. Any accessory fits
  either hand of any kit, in eight directions.
- **Put it together:** push the bare shaft through the fist, then press on the head and the foot. Long shafts are two halves inside a collar. One drop of glue in each
  joint, never in the fist.
- **A staff that stands is a third foot.** Slide it down through the fist until it touches the table, in any pose.
- **Print** one hand and one short shaft first. If the wrist fork cracks, print the hand in PETG. If the shaft is loose or stuck, scale the shaft in X and Y by 1 %.
- Nothing here goes near the bulb, so PLA is fine. OrcaSlicer preset: Olivaw Armour 0.20mm PLA, always at 100 % scale apart from the shaft trick above.

`uv run --python 3.12 --with trimesh,numpy,scipy,networkx,manifold3d python hands.py` writes the files again.
