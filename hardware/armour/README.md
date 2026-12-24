# Armour kits

Eight optional looks for the same lamp. **Designed and sliced; none printed yet.** Pictures and fitting: chapter H of the [build guide](../../docs/manual/README.md).

![The eight kits, as modelled](../../docs/manual/img/line-up.png)

| Kit | Theme | The whole lamp by spool: grams with supports (time per plate) | Crown alone, no supports | Tips past: with kit / plain figure |
| --- | --- | --- | --- | --- |
| **CATHEDRAL** | gothic war-priest | yellow PLA 86 g (2h 24m + 2h 48m), red PETG 469 g (1h 53m + 6h 4m + 3h 51m + 3h 50m + 3h 46m + 4h 38m + 4h 49m), white PLA 181 g (3h 11m + 55m + 3h 52m), black PETG 91 g (5h 36m), black PLA 13 g (26m) | 21 g | 13 / 7 degrees |
| **KITSUNE** | nine-tailed cyber fox | orange PLA 136 g (3h 1m + 2h 41m + 1h 49m), black PLA 296 g (1h 19m + 3h 54m + 5h 23m + 5h 30m), black PETG 91 g (5h 36m), white PLA 153 g (3h 11m + 55m + 2h 20m), yellow PLA 5 g (24m) | 27 g | 8 / 2 degrees |
| **RONIN** | cyberpunk samurai | ice blue PLA 83 g (5h 0m), red PETG 265 g (37m + 5h 14m + 5h 39m + 6h 22m), black PLA 192 g (3h 11m + 55m + 55m + 3h 40m), black PETG 8 g (28m), white PLA 2 g (8m) | 31 g | 8 / 4 degrees |
| **DRAKE** | fantasy dragon knight | white PLA 141 g (4h 50m + 2h 45m), ice blue PLA 202 g (1h 15m + 5h 35m + 4h 35m), black PLA 149 g (3h 11m + 55m + 2h 7m), white PETG 92 g (4h 10m) | 31 g | 9 / 5 degrees |
| **HALCYON** | orbital science fiction | white PLA 326 g (1h 30m + 4h 31m + 5h 47m + 4h 4m), orange PLA 47 g (2h 48m), black PLA 137 g (3h 11m + 55m + 1h 27m), white PETG 92 g (4h 10m) | 25 g | 10 / 6 degrees |
| **NAUTILUS** | deep-sea steampunk | yellow PLA 138 g (4h 28m + 3h 20m), brown PLA 242 g (2h 1m + 5h 33m + 5h 24m), black PLA 166 g (3h 11m + 55m + 3h 15m), black PETG 91 g (5h 36m) | 31 g | 10 / 6 degrees |
| **SOLFLOR** | sunflower guardian | yellow PLA 82 g (5h 39m), orange PLA 192 g (1h 41m + 4h 58m + 5h 59m), brown PLA 124 g (5h 35m), black PETG 91 g (5h 36m), black PLA 127 g (3h 11m + 55m + 55m) | 32 g | 10 / 4 degrees |
| **ANUBIS** | mythic Egypt, far future | yellow PLA 167 g (5h 43m + 4h 32m), black PLA 315 g (3h 11m + 55m + 1h 34m + 4h 7m + 4h 34m), ice blue PLA 33 g (2h 4m), black PETG 91 g (5h 36m) | 39 g | 9 / 5 degrees |

Grams and times are OrcaSlicer's with the presets below, for an Ender-3 V3 KE, for **every** piece: frame, armour, head, boxes, hands and accessories. The tipping angle is
a calculation, not a measurement. CATHEDRAL and KITSUNE need only black, red, white, orange and yellow.

## One folder per colour

`plates.py` writes this for a printer with one colour at a time:

```text
print/CATHEDRAL/
  READ-ME.txt              grams and hours of every plate
  white-PLA/
    1-frame.3mf            a full bed with its settings inside: open it in OrcaSlicer, slice, print
    2-frame.3mf  3-armour.3mf
    single-parts/          the same pieces one by one, named and turned
  red-PETG/
    1-try-the-fit.3mf      the inner chest and a thigh: print and clip these before the rest
    2-armour.3mf ... 7-armour.3mf
    single-parts/
      chest.stl
      shoulder-left.stl
      ...
  yellow-PLA/  black-PETG/  black-PLA/
  white-PETG/              frame-instead-of-PLA-N.3mf: the same white frame, for white PETG. Print one of the two
```

No bed takes longer than 7 hours (`MAX_HOURS` in `plates.py`) unless it holds a single long piece: a failed print then costs less.
Folders named PETG are PETG only: those pieces sit near the bulb or round the wiring. Red armour is PETG because the owner's red spool is. Feet and toes: 100 % infill.

## Presets, and why the first lamp needed sanding

`orca.py` adds three process presets (Olivaw Armour 0.20mm PLA, the same for PETG, Olivaw Frame 0.28mm) and three filament presets to OrcaSlicer. Close the app, then:

```sh
python3 orca.py install "/a/project/saved/by/your/OrcaSlicer.3mf"
```

The owner's first lamp fitted at the arms and ball joints, and needed hard sanding at the legs and chest. From its files:

- Supports were set to tree (manual), which makes none. 367 square millimetres of fitting surface in each shin and 219 in the inner chest hung over air; in the arm pieces it was 41 to 143.
- The chest is drawn with 0.05 to 0.1 mm of play, front to back. The arms have 0.3.

So the presets use automatic tree supports, `plates.py` turns each piece so its fitting surfaces need almost none, and `forge.EASE` gives chest, abdomen, thighs, shins and knees more room inside.
Frame, arms and all size corrections stay as they were, because those fitted. **Never scale a piece.** All this is calculated: the first print will tell.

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
ORCA_BASE="/a/project/saved/by/your/OrcaSlicer.3mf" python3 guard.py 6 170 uv run --python 3.12 --with trimesh,numpy,scipy,networkx,manifold3d python plates.py /tmp/lamp-parts out cathedral
```

Without `ORCA_BASE` the beds are plain STL files, sliced with plain settings.

**Print the frame and the try-the-fit bed first**, then one crown and one hand.

## Rules of the design

- The crown slips over the original PETG ring and leaves 4 mm of air round the head. PLA colours never touch the head, the neck socket or the boxes.
- Every shape is cut back wherever it meets a neighbour in 29 poses (28 for CATHEDRAL: its shoulders stop the arms before 55 degrees sideways). What still touches in the
  worst pose is under 6 cubic millimetres. Tails and held things are checked in the pose of the picture only.
- A second colour is a separate piece, glued into a pocket with 0.12 mm of room on every side.
- Arms need to hang about 20 degrees out from the hips.
- To draw your own kit, copy a file in `kits/`, add its name to `KITS` in `build.py`, `plates.py`, `summary.py` and `lamp_armour.py`, and see the list of parts at the top of `forge.py`.
