# Armour kits

Eight optional looks for the same lamp. **Designed and sliced; none printed yet.** Pictures and fitting: chapter H of the [build guide](../../docs/manual/README.md).

![The eight kits, as modelled](../../docs/manual/img/line-up.png)

| Kit | Theme | The whole lamp by spool: grams with supports (time per plate) | Crown alone, no supports | Tips past: with kit / plain figure |
| --- | --- | --- | --- | --- |
| **CATHEDRAL** | gothic war-priest | yellow PLA 89 g (2h 8m + 2h 36m), red PETG 395 g (9h 36m + 8h 9m), white PLA 180 g (4h 16m + 3h 40m), black PETG 88 g (3h 13m), black PLA 13 g (22m) | 21 g | 13 / 7 degrees |
| **KITSUNE** | nine-tailed cyber fox | orange PLA 126 g (2h 33m + 2h 19m + 1h 36m), black PLA 278 g (9h 11m + 4h 24m), black PETG 88 g (3h 13m), white PLA 152 g (3h 4m + 3h 45m), yellow PLA 5 g (18m) | 27 g | 8 / 2 degrees |
| **RONIN** | cyberpunk samurai | ice blue PLA 72 g (3h 51m), red PETG 241 g (7h 47m + 3h 12m), black PLA 193 g (5h 48m + 2h 41m), black PETG 8 g (19m), white PLA 2 g (7m) | 31 g | 8 / 4 degrees |
| **DRAKE** | fantasy dragon knight | white PLA 123 g (5h 57m), ice blue PLA 195 g (9h 4m + 1h 5m), black PLA 147 g (5h 12m + 1h 14m), white PETG 88 g (3h 13m) | 31 g | 9 / 5 degrees |
| **HALCYON** | orbital science fiction | white PLA 278 g (6h 42m + 6h 37m), orange PLA 49 g (2h 26m), black PLA 136 g (4h 50m + 57m), white PETG 88 g (3h 13m) | 25 g | 10 / 6 degrees |
| **NAUTILUS** | deep-sea steampunk | yellow PLA 120 g (6h 27m), brown PLA 200 g (9h 42m + 9m), black PLA 163 g (4h 43m + 2h 25m), black PETG 88 g (3h 13m) | 31 g | 10 / 6 degrees |
| **SOLFLOR** | sunflower guardian | yellow PLA 78 g (4h 21m), orange PLA 192 g (10h 26m), brown PLA 90 g (4h 11m), black PETG 88 g (3h 13m), black PLA 124 g (4h 20m + 57m) | 32 g | 10 / 4 degrees |
| **ANUBIS** | mythic Egypt, far future | yellow PLA 168 g (9h 0m), black PLA 280 g (8h 52m + 4h 0m), ice blue PLA 32 g (1h 32m), black PETG 88 g (3h 13m) | 39 g | 9 / 5 degrees |

Grams and times are OrcaSlicer's with plain settings for an Ender-3 V3 KE, for **every** piece: frame, armour, head, boxes, hands and accessories. The tipping angle is
a calculation, not a measurement. CATHEDRAL and KITSUNE need only black, red, white, orange and yellow.

## One folder per colour

`plates.py` writes this for a printer with one colour at a time:

```text
print/CATHEDRAL/
  READ-ME.txt              grams and hours of every plate
  red-PETG/
    plate-1.stl            a full bed, laid out: open it in OrcaSlicer and slice
    plate-2.stl
    single-parts/          the same pieces one by one, named and turned: drag in, press Arrange
      chest.stl
      shoulder-left.stl
      ...
  yellow-PLA/  white-PLA/  black-PETG/  black-PLA/
```

Folders named PETG are PETG only: those pieces sit near the bulb or round the wiring. Red armour is PETG because the owner's red spool is. Feet and toes: 100 % infill.

## What is here

- `crowns/*.stl`: the eight head crowns, wholly ours, laid out for printing. Supports on. Hands and accessories: [hardware/hands](../hands/README.md).
- `kits/*.py`: the shapes of each kit. `forge.py` draws them, fuses them to the figure's armour, splits off the trims and keeps the joints free. `gear.py` draws the accessories.
  `kits.json` holds the numbers.
- `out/` and `print/`: made on your computer and not in git, because they contain the original parts. See [LICENSES.md](../../LICENSES.md).
- `guard.py`: runs one heavy job under a memory cap. Use it on a 16 GB Mac.

## Make the folders

You need your own copy of the figure and lamp plate files, about 3 GB of free memory, and OrcaSlicer. Run one kit at a time.

```sh
cd hardware/armour
uv run --with trimesh,numpy,scipy,networkx python -I ../../docs/manual/tools/lamp_parts.py "/folder/with/your/plate/files" /tmp/lamp-parts
python3 guard.py 6 120 uv run --python 3.12 --with trimesh,numpy,scipy,networkx,manifold3d python build.py /tmp/lamp-parts out cathedral
python3 guard.py 6 150 uv run --python 3.12 --with trimesh,numpy,scipy,networkx python plates.py /tmp/lamp-parts out cathedral
```

**Print one crown, one hand and one foot first**, and check that they fit.

## Rules of the design

- The crown slips over the original PETG ring and leaves 4 mm of air round the head. PLA colours never touch the head, the neck socket or the boxes.
- Every shape is cut back wherever it meets a neighbour in 29 poses (28 for CATHEDRAL: its shoulders stop the arms before 55 degrees sideways). What still touches in the
  worst pose is under 6 cubic millimetres. Tails and held things are checked in the pose of the picture only.
- A second colour is a separate piece, glued into a pocket with 0.12 mm of room on every side.
- Arms need to hang about 20 degrees out from the hips.
- To draw your own kit, copy a file in `kits/`, add its name to `KITS` in `build.py`, `plates.py`, `summary.py` and `lamp_armour.py`, and see the list of parts at the top of `forge.py`.
