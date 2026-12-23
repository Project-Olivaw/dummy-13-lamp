/** What this video is about: names, links, thumbnail words, the parts card, the YouTube text. */
import { Project } from "./kit/types";
import { hasPic, picOr } from "./manual";

const PARTS: [pic: string, qty: string, name: string][] = [
  ["part-cord", "1", "cord with switch"],
  ["part-socket", "1", "GU10 socket"],
  ["part-bulb", "1", "LED bulb, 7 W"],
  ["part-conn", "2", "lever connector"],
  ["part-sleeve", "1", "insulating sleeve"],
  ["part-box", "1", "printed joint box"],
];

export const PROJECT: Project = {
  slug: "dummy-13-lamp",
  name: "Dummy 13 Lamp",
  titleLines: ["Dummy", "13 Lamp"],
  kicker: "Meter first, wall second",
  author: "Juan Manuel Young Hoyos",
  handle: "@Youngermaster",
  org: "Project Olivaw",
  repo: "github.com/Project-Olivaw/dummy-13-lamp",
  links: [
    { what: "Build guide, parts list, joint box", url: "github.com/Project-Olivaw/dummy-13-lamp" },
    { what: "Lamp by SpaceKaseJase, CC BY-NC-SA 4.0", url: "printables.com/model/1147982" },
    { what: "Dummy 13 by Gabriel Rosiak, CC BY 4.0", url: "printables.com/model/981111" },
  ],
  hero: picOr("hero-cut"),
  map: "",
  thumb: { lines: ["WILL IT", "GO", "BOOM?"], badge: "Dummy 13" },
  parts: {
    items: PARTS.filter(([pic]) => hasPic(pic)),
    footer: "Plus the printed Dummy 13 at 250 %, nylon ties and a multimeter · full list in the guide",
  },
  youtube: {
    titles: [
      "I had never wired a lamp: the Dummy 13 desk lamp, with every test before the plug",
      "Dummy 13 GU10 lamp: printing, assembly and wiring for beginners",
      "Dummy 13 GU10 LED desk lamp build guide (250 %, PETG, inline switch, lever connectors, multimeter tests)",
    ],
    about:
      "A 3D printed Dummy 13 figure at 250 % that holds a GU10 LED spotlight, wired by somebody who had never wired anything to the wall. " +
      "Two joints, one ready-made cord, and a multimeter that finds a short circuit before the wall does. " +
      "Figure: Dummy 13 Version 1.0 by Gabriel Rosiak (soozafone), CC BY 4.0. Lamp: Dummy 13 GU10 Lamp Remix by SpaceKaseJase, CC BY-NC-SA 4.0, after Dummy 13 Lamp mode by Teseties. This video: CC BY-NC-SA 4.0. " +
      "Wall voltage can kill. This is one person's build, not professional advice: if you are not sure, ask an electrician.",
    partsLine:
      "Parts: Dummy 13 at 250 % in PETG, lamp head, GU10 ceramic socket, GU10 LED bulb of 7 W or less (never a halogen), lamp cord with a polarised plug and inline switch, two 2-way lever connectors, insulating sleeve, nylon cable ties, multimeter.",
    tags: "Dummy 13, GU10, LED lamp, desk lamp, 3D printing, PETG, articulated figure, lamp wiring, beginner electrical, multimeter, continuity test",
  },
};
