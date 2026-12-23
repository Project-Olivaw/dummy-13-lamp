<a href="https://github.com/Project-Olivaw"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/brand/olivaw-lockup-project-dark.png">
  <img src="docs/brand/olivaw-lockup-project-light.png" alt="Project Olivaw" width="300">
</picture></a>

# Dummy 13 Lamp

**Status: designed. Nothing has been wired, powered or tested yet.**

A desk lamp: a poseable Dummy 13 figure, printed at 250 %, with a GU10 LED spotlight for a head. This repository is the
build guide for somebody who prints well and has never wired anything to the wall, plus one part of our own: a small box
on the figure's back that holds the two mains joints.

![The lamp, as modelled](docs/manual/img/hero.png)

*A render of the 3D files, not a photograph. The colours are our choice.*

- **[Build guide, PDF](docs/manual/dummy-13-lamp-build-guide.pdf)**, or [as a web page](docs/manual/README.md)
- **[What to buy](hardware/bom.md)**, with links and what to check on arrival
- **[Sources](docs/sources.md)** for every rating and rule, and what could not be opened
- **[Tutorial video](video/README.md)**, as code: the clips are still to be filmed

## The wiring in four lines

1. Buy a **laptop power cord with a three-pin plug**, cut its other end off, and name the wires with a multimeter.
2. Make **two soldered joints**: wrapped, soldered, each under **two adhesive-lined shrink tubes marked 600 V**. Cap the earth wire.
3. Lay them in the closed box, one in each channel, with cord and leads tied down on each side.
4. Prove with the meter that there is no short **before** the plug goes near the wall.

The cord has no switch: the light is switched at a power strip, and the **plug comes out** before anybody touches the lamp.
A ready-made lamp cord with a switch, or lever connectors in place of solder, also work: the guide has both.

The lamp draws 7 W / 120 V = 0.06 A, so no part is near its current limit. What matters is no short, nothing live to
touch, and a cool head.

**Wall voltage can kill and can start a fire.** The guide lowers the risk and does not remove it. If a test fails, stop
and ask an electrician.

## Parts

| Owned | To buy |
| --- | --- |
| figure, armour and lamp prints | laptop power cord, three-pin plug to C5 |
| GU10 ceramic sockets with leads | 15 cm of 6 mm insulating sleeve |
| GU10 LED bulbs, 7 W | 6 nylon cable ties |
| PETG, soldering iron, solder (must be rosin-core) | hot-air gun, if not owned |
| 5:1 adhesive-lined shrink tube kit (must be marked 600 V) | power strip with a switch, three-hole outlets, if not owned |
| | multimeter that beeps, if not owned |
| | to print: our joint box, and a **second hand** (the plate has only one) |

## Still unknown

- **How hot the head gets.** The bulb sits in a nearly closed PETG cup. The guide has a one-hour check with stop limits.
- Whether the joint box fits: it has never been printed. Print the peg test first.
- Whether the shrink tube kit is rated 600 V, and what is inside the cord that arrives: copper, wire size, round or flat.

## Rebuild

```sh
uv run --python 3.12 --with cadquery python hardware/cad/joint_box.py      # the joint box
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
