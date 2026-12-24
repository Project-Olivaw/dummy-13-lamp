# Armour kits

Six optional looks for the same lamp. **Designed and sliced; none printed yet.** Pictures and fitting: chapter H of the [build guide](../../docs/manual/README.md).

![The six kits, as modelled](../../docs/manual/img/line-up.png)

| Kit | Theme | Plates: spool, grams with supports, time | Crown alone, no supports | Tips past: with kit / plain figure |
| --- | --- | --- | --- | --- |
| **RONIN** | cyberpunk samurai | ice blue 66 g (3h 33m), red 152 g (7h 35m), black 42 g (1h 58m) | 31 g | 8 / 5 degrees |
| **DRAKE** | fantasy dragon knight | white 100 g (5h 11m), ice blue 177 g (9h 12m) | 31 g | 11 / 6 degrees |
| **HALCYON** | orbital science fiction | white 148 g (7h 14m), white 89 g (4h 32m), orange 25 g (1h 14m) | 25 g | 10 / 6 degrees |
| **NAUTILUS** | deep-sea steampunk | yellow 107 g (5h 44m), brown 178 g (8h 58m), black 27 g (1h 22m) | 31 g | 11 / 6 degrees |
| **SOLFLOR** | sunflower guardian | brown 54 g (2h 45m), orange 173 g (9h 26m), yellow 73 g (4h 6m) | 32 g | 12 / 5 degrees |
| **ANUBIS** | mythic Egypt, far future | yellow 162 g (8h 45m), black 123 g (6h 10m), ice blue 14 g (43m) | 39 g | 9 / 5 degrees |

Grams and times are OrcaSlicer's with plain settings for an Ender-3 V3 KE. The tipping angle is a calculation, not a measurement.

## What is here

- `crowns/*.stl`: the six head crowns, wholly ours, laid out for printing. Supports on.
- `kits/*.py`: the shapes of each kit. `forge.py` draws them, fuses them to the figure's armour and keeps the joints free. `kits.json` holds the numbers.
- `out/`: the plates, made on your computer and not in git, because they contain the original armour. See [LICENSES.md](../../LICENSES.md).

## Make the plates

You need your own copy of the figure and lamp plate files, about 2 GB of free memory, and OrcaSlicer for the last step. Run one kit at a time.

```sh
cd hardware/armour
uv run --with trimesh,numpy,scipy,networkx python -I ../../docs/manual/tools/lamp_parts.py "/folder/with/your/plate/files" /tmp/lamp-parts
uv run --python 3.12 --with trimesh,numpy,scipy,networkx,manifold3d python build.py /tmp/lamp-parts out ronin
uv run --python 3.12 --with trimesh,numpy,scipy,networkx python plates.py out ronin
```

Then print `out/ronin/plate-*.stl`. **Print one crown and one foot first**, and check that they fit.

## Rules of the design

- The crown slips over the original PETG ring and leaves 4 mm of air round the head. PLA colours never touch the head, the neck socket or the boxes.
- Every shape is cut back wherever it meets a neighbour in 29 poses. What still touches in the worst pose is under 6 cubic millimetres.
- Arms need to hang about 20 degrees out from the hips.
- To draw your own kit, copy a file in `kits/`, add its name to `KITS` in `build.py`, and see the list of parts at the top of `forge.py`.
