/**
 * The whole video as data. A `slot` is a piece of your footage: it shows a placeholder until
 * footage/<id>.mp4 exists. A `card` is drawn in code. Build chapters follow the guide's step ids.
 *
 * Nothing is filmed yet and nothing is wired yet: every slot is a placeholder. If the real build
 * goes differently, change the words here before publishing.
 */
import { C } from "./kit/theme";
import { Seg, Step, card, slot, stepSegments } from "./kit/types";
import { hasPic, manualStep } from "./manual";

/** One build step in the video: the guide's step id, what to film, what to say. */
type Beat = [id: string, film: string, say: string];

const BEATS: Beat[] = [
  ["A1", "Top view: inner block up from below, chest armour down from above, the square hole turned to the camera", "The chest first. The square hole at the back matters later."],
  ["A3", "The hip bar, then the waist frame, the clip from the front and the armour from the back", ""],
  ["A4", "Waist, abdomen, chest and neck pressed together one after the other", "Everything is ball joints. Press straight, and it clicks."],
  ["B1", "Swivel slid into the thigh, armour pushed up from below", "The armour locks the joint in. No screws, no glue."],
  ["B3", "Knee clamp on two pins, then the cap", ""],
  ["B5", "Both legs onto the hips, then it stands for the first time", "And it stands."],
  ["C3", "Elbow clamp, then the hand", ""],
  ["C4", "Shoulder link, arm, cap. Then wave with the arm", "Arms on. The head stays in the box, because the lamp is the head."],
  ["D1", "Close-up: one rear hole opened with a drill bit turned by hand, edge smoothed, a finger over it", "One hole gets bigger, for the sleeve. No sharp edge may touch a wire."],
  ["D3", "The printed box, two empty connectors pushed into their pockets, lid on", "This little box is the one part I designed. Both mains joints live in here."],
  ["D5", "The box's peg pressed into the square hole, the figure lifted by the box", ""],
  ["E1", "Close-up of the meter: dial to continuity, tips apart, tips together, let the beep be heard", "This beep is the whole trick. Connected, it beeps. Not connected, silence."],
  ["E2", "The plug next to a ruler: wide blade, narrow blade. Then the print on the cord", "One blade is wider, so it only goes in one way. If yours are the same, send it back."],
  ["E3", "Plug lying on the table in shot the whole time. Probe on the narrow blade and one end, switch on, off, on", "Switch on, beep. Switch off, silence. So the switch cuts the live wire. I mark it."],
  ["F1", "Both socket leads into one sleeve, the sleeve through the head from inside", "Two wires, one sleeve, all the way from the head into the box."],
  ["F2", "Close-up: strip 11 mm, lever up, wire in, lever down, a firm pull. No copper showing", "Lever up, wire in, lever down. Then pull it like you mean it."],
  ["F3", "Top view of the open box: live to one lead, neutral to the other, connectors in their pockets, a tie on the cord and one on the sleeve", "Two joints. That is all the wiring there is. And a tie on each side, so a pull never reaches them."],
  ["F4", "Plug in shot, out of the wall. Bulb out. Blade to blade: silence. Then each blade to its contact", "Blade to blade: silence. No short. If this beeped, I would have found my explosion for free."],
  ["F5", "Lid on, two ties, then the cord pulled hard, then the four tests again", "Close it, pull it, and test it all again."],
  ["F6", "Head on, box on, head turned both ways with the sleeve slack, bulb in, ring on", ""],
  ["G1", "Wide: lamp alone on a bare table, power strip switched off, plugged in. The breaker panel in a short cut", "Bare table. Power strip off. My hand goes on the strip, not on the lamp."],
  ["G2", "Wide, uncut, real sound: the strip's switch, the lamp lights, ten seconds of nothing, strip off, unplug", "Three, two, one."],
  ["G3", "Time lapse of the first hour, with the thermometer on the head at 10, 30 and 60 minutes. Show the real numbers", "One hour, with me in the room. This is how warm the head gets."],
];

const CHAPTER: Record<string, [name: string, makes: string]> = {
  A: ["Torso", "chest, waist, neck"],
  B: ["Legs", "two of each step"],
  C: ["Arms", "and no head"],
  D: ["Lamp parts", "fitted dry, no electricity"],
  E: ["Test the cord", "the plug stays on the table"],
  F: ["Wiring", "two joints, then the meter"],
  G: ["First power", "nobody touches the lamp"],
};

const steps: Step[] = BEATS.map(([id]) => {
  const m = manualStep(id);
  return { id, title: m?.title ?? id, tag: m?.tag ?? "", need: m?.need ?? [], img: m && hasPic(m.img) ? m.img : "", text: "" };
});

const builds = stepSegments(steps, {
  shots: Object.fromEntries(BEATS.map(([id, film, say]) => [id, [film, say] as [string, string]])),
  chapters: CHAPTER,
  after: {
    E2: [card("plug", "Test the cord", "picture", "One blade is wider", "plug", 9, "The wide one is neutral. The narrow one is live.")],
    E3: [
      card("cord-tests", "Test the cord", "pairs", "Five tests on the cord", "", 14, "Pause here if you are building along. Five tests, nothing plugged in.", {
        pairs: {
          left: "Probe on",
          right: "Meter",
          rows: [
            ["Narrow, switch on", "beep", C.green],
            ["Narrow, switch off", "silent", C.orange],
            ["Wide, switch on", "beep", C.green],
            ["Wide, switch off", "still beeps", C.green],
            ["Blade to blade", "silent", C.red],
          ],
          note: "Plug out of the wall. Narrow and wide blade: each to its own bare end of the cord.",
        },
      }),
    ],
    F4: [
      card("results", "Wiring", "pairs", "What the meter must say", "", 14, "All four, or it does not go near the wall.", {
        pairs: {
          left: "Probe on",
          right: "Meter",
          rows: [
            ["Blade to blade", "silent, always", C.red],
            ["Narrow, switch on", "beep", C.green],
            ["Narrow, switch off", "silent", C.orange],
            ["Wide blade", "beep, always", C.green],
          ],
          note: "Plug out, bulb out. Narrow and wide blade: each to its own contact inside the lamp socket.",
        },
      }),
    ],
  },
});

export const TIMELINE: Seg[] = [
  slot({ id: "hook", chapter: "Intro", secs: 11, film: "The finished lamp in a dark room. A hand clicks the inline switch and the figure lights the desk", say: "I print robots. But I had never wired anything to the wall, and I was sure it would go boom." }),
  card("title", "Intro", "title", "Dummy 13 Lamp", "Meter first, wall second", 5),
  slot({ id: "warning", chapter: "Intro", secs: 9, title: "Before you copy this", film: "To camera, with the unplugged plug in your hand", say: "Wall voltage can kill. The plug stays in my hand until the last chapter. If a test fails, I stop, and so should you." }),
  card("loop", "How a lamp works", "loop", "One loop", "", 24, "A lamp is one loop. Live out, neutral back, and a switch in the live wire. A short circuit is a second path, and a meter finds it with the plug out."),
  card("parts", "What you need", "parts", "What you need", "", 9, "One ready-made cord, and two joints to make."),
  card("rocker", "What you need", "picture", "Why not the little rocker", "routes", 12, "This little switch is strong enough. But it has two bare blades that go live. The cord with a closed switch has none."),
  slot({ id: "figure", chapter: "What you need", secs: 9, title: "The printed parts", film: "Top view: all the printed parts laid out, black frame and red armour. Credit on screen: Gabriel Rosiak, SpaceKaseJase", say: "The figure is Dummy 13, by Gabriel Rosiak. The lamp head is by SpaceKaseJase. Links below." }),
  ...builds,
  slot({ id: "fail", chapter: "First power", secs: 11, title: "What went wrong", film: "Whatever really went wrong, uncut: a tight joint, a test that failed, a lamp that fell over. Then the cause", say: "It did not all work the first time. This is what it was." }),
  slot({ id: "beauty", chapter: "First power", secs: 12, title: "", film: "Three poses in the dark, unplugged between each: reading, leaning, pointing", say: "Unplug, new pose, plug in." }),
  card("end", "First power", "end", "Build your own", "", 10, "The guide, with every test, is on GitHub. LED only, never a halogen."),
];
