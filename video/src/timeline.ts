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
  ["D3", "The printed box: the two side channels, the slots, then the lid slid on", "I designed this little box. Both joints at the lamp live in here."],
  ["D5", "The box's peg pressed into the square hole, the figure lifted by the box", ""],
  ["D6", "The gauge: the rocker dropped into slots 1, 2 and 3, then the dots of the one that fits", "Three sizes, because no shop agrees on this switch. This one fits."],
  ["D7", "Rocker into the switch box, lid on, then pushed, pulled and wiggled", "And a second box, for the switch. It must not move at all."],
  ["E1", "Close-up of the meter: dial to continuity, tips apart, tips together, let the beep be heard", "This beep is the whole trick. Connected, it beeps. Not connected, silence."],
  ["E2", "The three-pin plug, blades to the camera, round pin down. A finger on the left blade. Then the print on the cord", "It is a laptop cord. Round pin down, blades towards me: live is on the left."],
  ["E3", "Cord unplugged, a bag tied over the plug. The cloverleaf end cut off with 15 cm of cord, kept for practice", "I cut the end off. From now on, plugged in, this could kill. So the plug lives in a bag."],
  ["E4", "Plug in shot the whole time. Probe on each pin, find its wire, write LIVE, NEUTRAL, EARTH on tape flags", "Three pins, three wires. The meter tells me which is which. Not the colour."],
  ["E5", "Practice piece first. Then two light rings and one line, the jacket peeled off, neutral and earth turned in the light. One cut, in LIVE only", "Only the live wire is cut. And I look for nicks, because the meter cannot find one."],
  ["E6", "Meter on the bare rocker: click, beep, click, silence. Then the hook, three seconds of iron, two tubes down to the body", "Three seconds, not more. The switch is plastic. So the first one is a spare."],
  ["E7", "Probe on the live blade and the live wire, the thumb on the rocker: on, off, on, off, with the beep", "On, beep. Off, silence. So the switch cuts the live wire, and I can prove it."],
  ["E8", "Top view: the wiring laid in, a tab on each side of the rib, neutral and earth behind it, a tie on each jacket", "A wall between the two tabs, and the wires I did not cut behind another wall."],
  ["E9", "Lid on, two ties, the cord pulled on both sides, the rocker pushed and pulled, all tests again", ""],
  ["F1", "Both socket leads into one sleeve, the sleeve through the head from inside", "Two wires, one sleeve, all the way from the head into the box."],
  ["F2", "The 600 V mark on the tube. Wires cut to different lengths, two tubes slid onto each socket lead", "Tubes on first. Everybody forgets this once."],
  ["F3", "Close-up: strip, cross, three tight turns each way, a pull with no solder yet, then the iron", "Wrap it, so it holds by itself. Then solder. Rosin core, never acid."],
  ["F4", "Bare joint turned in the light, a firm pull, then the meter. Plug in its bag in shot", "No spikes, no loose strands. It gets tested before I cover it."],
  ["F5", "Head and box far away. Hot air on the inner tube, cool, then the outer one. Then the earth cap, pinched shut", "Two tubes on each joint, never one round both. The earth wire gets its own cap."],
  ["F6", "Plug in shot, out of the wall. Bulb out. Blade to blade: silence. Then each blade to its contact, then the round pin", "Blade to blade: silence. No short. If this beeped, I would have found my explosion for free."],
  ["F7", "Top view of the open box: wiring laid in, one joint in each channel, a tie on the cord and one on the sleeve", "One joint on each side, a wall between them. And a tie at each end, so a pull never reaches them."],
  ["F8", "Lid on, two ties, then the cord pulled hard, then all the tests again", "Close it, pull it, and test it all again."],
  ["F9", "Head on, box on, head turned both ways with the sleeve slack, bulb in, ring on", ""],
  ["G1", "Wide: lamp alone on a bare table, rocker off, plugged into a strip that is off. The breaker panel in a short cut", "Bare table. Rocker off, strip off. My hand goes on the strip, not on the lamp."],
  ["G2", "Wide, uncut, real sound: strip on with the rocker off, nothing happens. Unplug, rocker on, plug in, strip on: the lamp lights. Ten seconds, strip off, unplug", "Three, two, one."],
  ["G3", "Time lapse of the first hour, with the thermometer on the head at 10, 30 and 60 minutes. Show the real numbers", "One hour, with me in the room. This is how warm the head gets."],
];

const CHAPTER: Record<string, [name: string, makes: string]> = {
  A: ["Torso", "chest, waist, neck"],
  B: ["Legs", "two of each step"],
  C: ["Arms", "and no head"],
  D: ["Lamp parts", "fitted dry, no electricity"],
  E: ["Cord and switch", "the plug stays in its bag"],
  F: ["Wiring", "two more joints, then the meter"],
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
    E2: [card("plug", "Cord and switch", "picture", "Round pin down: live is left", "plug", 10, "The outlet is the mirror image. And that round pin stays on.")],
    E4: [
      card("cord-tests", "Cord and switch", "pairs", "Six tests on the cord", "", 14, "Pause here if you are building along. Six tests, nothing plugged in.", {
        pairs: {
          left: "Probe on",
          right: "Meter",
          rows: [
            ["Live, its wire", "beep", C.green],
            ["Neutral, its wire", "beep", C.green],
            ["Round pin, its wire", "beep", C.green],
            ["Blade to blade", "silent", C.red],
            ["Pin to blades", "silent, both", C.red],
          ],
          note: "Plug out of the wall. Pin is the round one. One wire for each pin, and no pin joined to another.",
        },
      }),
    ],
    E5: [card("window", "Cord and switch", "picture", "One cut, in one wire", "window", 9, "Neutral and earth pass through whole.")],
    E7: [
      card("switch-tests", "Cord and switch", "pairs", "Does it cut the live wire?", "", 14, "Every line with the switch on, and again with it off.", {
        pairs: {
          left: "Probe on",
          right: "Meter",
          rows: [
            ["Live, ON", "beep", C.green],
            ["Live, OFF", "silent", C.red],
            ["Neutral, ON or OFF", "beep", C.green],
            ["Blade to blade", "silent, always", C.red],
            ["Pin to blades", "silent, always", C.red],
          ],
          note: "Plug out of the wall. If OFF silences the neutral instead, the wrong wire was cut.",
        },
      }),
    ],
    F3: [card("splice", "Wiring", "picture", "Wrap, solder, two tubes", "splice", 12, "At least ten millimetres of tube past the metal, on each side.")],
    F6: [
      card("results", "Wiring", "pairs", "What the meter must say", "", 14, "All of them, or it does not go near the wall.", {
        pairs: {
          left: "Probe on",
          right: "Meter",
          rows: [
            ["Blade to blade", "silent, always", C.red],
            ["Live, contact, ON", "beep", C.green],
            ["Live, contact, OFF", "silent", C.red],
            ["Neutral, contact", "beep, always", C.green],
            ["Pin to contacts", "silent, both", C.red],
          ],
          note: "Plug out, bulb out. Pin is the round one. The contacts are inside the lamp socket.",
        },
      }),
    ],
  },
});

export const TIMELINE: Seg[] = [
  slot({ id: "hook", chapter: "Intro", secs: 11, film: "The finished lamp in a dark room. A finger presses the red rocker on the cord and the figure lights the desk", say: "I print robots. But I had never wired anything to the wall, and I was sure it would go boom." }),
  card("title", "Intro", "title", "Dummy 13 Lamp", "Meter first, wall second", 5),
  slot({ id: "warning", chapter: "Intro", secs: 9, title: "Before you copy this", film: "To camera, with the unplugged plug in your hand", say: "Wall voltage can kill. The plug stays in my hand until the last chapter. If a test fails, I stop, and so should you." }),
  card("loop", "How a lamp works", "loop", "One loop", "", 24, "A lamp is one loop. Live out, neutral back, and a switch in the live wire. To touch the lamp, pull the plug. A short circuit is a second path, and a meter finds it with the plug out."),
  card("parts", "What you need", "parts", "What you need", "", 9, "One laptop cord, one red switch, and four joints to solder."),
  card("rocker", "What you need", "picture", "Two cords, one choice", "routes", 13, "My red switch goes in a box in the cord: four joints. The bought cord needs only two, but only if one blade is wider."),
  slot({ id: "figure", chapter: "What you need", secs: 9, title: "The printed parts", film: "Top view: all the printed parts laid out, black frame and red armour. Credit on screen: Gabriel Rosiak, SpaceKaseJase", say: "The figure is Dummy 13, by Gabriel Rosiak. The lamp head is by SpaceKaseJase. Links below." }),
  ...builds,
  slot({ id: "fail", chapter: "First power", secs: 11, title: "What went wrong", film: "Whatever really went wrong, uncut: a tight joint, a test that failed, a lamp that fell over. Then the cause", say: "It did not all work the first time. This is what it was." }),
  slot({ id: "beauty", chapter: "First power", secs: 12, title: "", film: "Three poses in the dark, unplugged between each: reading, leaning, pointing", say: "Unplug, new pose, plug in." }),
  card("end", "First power", "end", "Build your own", "", 10, "The guide, with every test, is on GitHub. LED only, never a halogen."),
];
