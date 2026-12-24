<a href="https://github.com/Project-Olivaw"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/brand/olivaw-lockup-project-dark.png">
  <img src="docs/brand/olivaw-lockup-project-light.png" alt="Project Olivaw" width="300">
</picture></a>

# Dummy 13 Lamp

**Status: one lamp is built and lights, on the second route: the bought lamp cord with its own switch. The main route, laptop cord and rocker box, has not been built. The lamp's meter readings and its temperature are not recorded yet. The eight armour kits, the hands and the accessories are designed, not printed.**

A desk lamp: a poseable Dummy 13 figure, printed at 250 %, with a GU10 LED spotlight for a head. This repository is the
build guide for somebody who prints well and has never wired anything to the wall, plus parts of our own: a small box
on the figure's back for the two joints at the lamp, a small box in the cord for the switch, eight armour kits, two hands and nine accessories.

![The lamp, as modelled](docs/manual/img/hero.png)

*A render of the 3D files, not a photograph. The colours are our choice.*

- **[Build guide, PDF](docs/manual/dummy-13-lamp-build-guide.pdf)**, or [as a web page](docs/manual/README.md)
- **[What to buy](hardware/bom.md)**, with links and what to check on arrival
- **[Sources](docs/sources.md)** for every rating and rule, and what could not be opened
- **[Tutorial video](video/README.md)**, as code: the clips are still to be filmed

## Eight optional armour kits

![CATHEDRAL and KITSUNE, as modelled](docs/manual/img/duo.png)

Change the clip-on armour, slip a crown over the head's ring, and put something in its hands. The wiring stays as it is. Each kit has wider, longer feet, and by
our calculation each can lean further than the plain figure before it falls. **Designed and sliced, none printed yet.**

| | | |
| :---: | :---: | :---: |
| <img src="docs/manual/img/stage-cathedral.png" width="260"> | <img src="docs/manual/img/stage-kitsune.png" width="260"> | <img src="docs/manual/img/stage-solflor.png" width="260"> |
| **CATHEDRAL**, gothic war-priest<br>red, yellow, white, black | **KITSUNE**, nine-tailed cyber fox<br>black, orange, white, yellow | **SOLFLOR**, autumn sunflower<br>orange, yellow, brown |
| <img src="docs/manual/img/stage-ronin.png" width="260"> | <img src="docs/manual/img/stage-drake.png" width="260"> | <img src="docs/manual/img/stage-halcyon.png" width="260"> |
| **RONIN**, cyberpunk samurai<br>red, ice blue, black | **DRAKE**, frost dragon<br>ice blue, white | **HALCYON**, orbital walker<br>white, orange |
| <img src="docs/manual/img/stage-nautilus.png" width="260"> | <img src="docs/manual/img/stage-anubis.png" width="260"> | |
| **NAUTILUS**, deep-sea diver<br>brown, yellow, black | **ANUBIS**, guardian of the lamp<br>black, yellow, ice blue | |

**Ready to print and wholly ours:** crowns, hands, accessories and cord boxes as OrcaSlicer files, settings inside: [hardware/print](hardware/print/PRINT.md). What may be called ours, and
the credit line for a post: [LICENSES.md](LICENSES.md).

**Hands and nine accessories**, all on one shaft size, so any of them fits any hand: [hardware/hands](hardware/hands/README.md).

![The accessories, as modelled](docs/manual/img/accessories.png)

**One colour at a time:** the scripts sort each lamp into one folder per colour, ready for OrcaSlicer. Grams, hours and commands:
[hardware/armour](hardware/armour/README.md). Fitting: chapter H of the [build guide](docs/manual/README.md).

## The wiring in four lines

1. Cut the other end off a **laptop power cord with a three-pin plug**, and name its wires with a multimeter.
2. Open the jacket for a short way, cut **only the live wire**, and solder it to a **small red rocker**. It lies in a printed box in the cord.
3. Make **two soldered joints** to the lamp socket, laid in the box on the figure's back. Cap the earth wire.
4. Prove with the meter, rocker ON and OFF, that there is no short and that the switch cuts the live wire, **before** the plug goes near the wall.

That is four soldered joints, each under **two adhesive-lined shrink tubes marked 600 V**, with the cord tied down on both sides.
The **plug comes out** before anybody touches bulb or pose. A bought lamp cord with a factory switch needs only two joints, and works
if one of its blades is wider than the other. Our two boxes are not certified products.

The lamp draws 7 W / 120 V = 0.06 A, so no part is near its current limit. What matters is no short, nothing live to
touch, and a cool head.

**Wall voltage can kill and can start a fire.** The guide lowers the risk and does not remove it. If a test fails, stop
and ask an electrician.

## Parts

| Owned | To buy |
| --- | --- |
| figure, armour and lamp prints | 15 cm of 6 mm insulating sleeve |
| laptop power cord PC003, and a lamp cord with a switch | 8 nylon cable ties |
| 5 rockers KCD11-101 | hot-air gun, if not owned |
| GU10 ceramic sockets with leads |  |
| GU10 LED bulbs, 7 W | |
| PETG, soldering iron, solder (must be rosin-core) | |
| 5:1 adhesive-lined shrink tube kit (must be marked 600 V) | |
| | to print: joint box, switch box, and a **second hand** (the plate has only one): [ours](hardware/hands/README.md) |

## Still unknown

- **How hot the head gets.** The bulb sits in a nearly closed PETG cup. The guide has a one-hour check with stop limits.
- Whether the two boxes fit: no print of them has been reported. Print the peg test and the switch-fit gauge first.
- The rocker's real rim, cut-out and tabs: the listing gives only its front and depth.
- Whether the shrink tube kit is rated 600 V, and what is inside the cord that arrives: copper, wire size, round or flat.

## Rebuild

```sh
uv run --python 3.12 --with cadquery python hardware/cad/joint_box.py      # the joint box
uv run --python 3.12 --with cadquery python hardware/cad/switch_box.py     # the switch box and its gauge
cd docs/manual
LAMP_PLATES="/folder/with/your/plate/files" ./pictures.sh                  # pictures: Blender and uv
LATEX_IMAGE=cv-latex-es ./build.sh docs                                    # PDF and web page: Docker
cd ../../video && pnpm install && pnpm verify                              # video
```

`./build.sh` without `docs` uses the kit's own renderer, which this project does not use.

## Credits

Figure: **Dummy 13 Version 1.0** by Gabriel Rosiak (soozafone), CC BY 4.0. Lamp: **Dummy 13 GU10 Lamp Remix** by
SpaceKaseJase, CC BY-NC-SA 4.0, after **Dummy 13 Lamp mode** by Teseties. Their files are not in this repository: get them
from their pages. Links, our own licence and an open point about monetised video: [LICENSES.md](LICENSES.md).
