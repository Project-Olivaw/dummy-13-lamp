# Dummy 13 Lamp: assembly manual

**Juan Manuel Young Hoyos** · [@Youngermaster](https://github.com/Youngermaster) · Project Olivaw

[The lamp](https://www.printables.com/model/1147982-dummy-13-gu10-lamp-remix) · [The figure](https://www.printables.com/model/981111-dummy-13-version-10) · [Project Olivaw](https://github.com/Project-Olivaw)

PDF version: [dummy-13-lamp-build-guide.pdf](dummy-13-lamp-build-guide.pdf)

<p align="center"><img src="img/hero.png" width="640"></p>

A desk lamp made of a Dummy 13 figure at 250 %, a GU10 spotlight head, a printed box for the two joints at the lamp, and a printed box in the cord for a red rocker switch. Written for a maker who prints well and has never wired anything to the wall. 57 printed pieces from the plates used here, 5 of ours (two boxes with lids and a left hand), and one laptop power cord with its end cut off. One lamp has been built and lights, with the bought lamp cord; the laptop cord and rocker box have not been built. Its meter readings, its temperature after an hour and its long-term behaviour are not recorded yet. Every picture is a drawing, not a photograph. Eight optional armour kits and nine accessories for its hands change its look: they are designed, and none has been printed yet.

## Read this first

> **Warning.** **One lamp has been built, with the bought lamp cord (the second route), and it lights. The main route, laptop cord and rocker box, has not been built yet.** The lamp's meter readings and its temperature are not written down yet, and one lamp proves little. Wall voltage can kill and can start a fire. This guide lowers the risk; it does not remove it. If a check fails, or a step is not clear, stop and ask an electrician.

The electrical part is short: one laptop power cord with its end cut off, one red rocker switch in a small box in the cord, one ceramic socket. That makes **four soldered joints**, each under two shrink tubes: two at the switch, two at the lamp. You prove every connection with a multimeter **before** the plug goes near the wall. A short circuit shows up on the meter as a beep, with no bang.

| Rule | Why |
| --- | --- |
| 1. The plug is in your own hand, or in sight on the table, during all work | Plugged in means live: up to the switch when it is off, up to the socket when it is on |
| 2. LED only, 7 W or less. Never a halogen | A halogen GU10 of 35 or 50 W would soften the printed head |
| 3. Every joint is wrapped, soldered, under two shrink tubes, and inside a closed box | No tape, no twist without solder, no copper in sight |
| 4. The red rocker switches the light. To touch bulb, pose or boxes, **pull the plug** | The rocker cuts one wire only, and if an outlet is wired backwards that is the wrong one: then the lamp stays live with the light off |
| 5. Cord and leads are tied down on both sides of every joint | A pull on the cord must not reach a joint or a switch tab |
| 6. No metal is added: no screws, no metal base, no metal ties | Metal that a fault can touch would need the earth wire connected |
| 7. Meter first, wall second | Every test in chapters E and F passes before chapter G |

<p align="center"><img src="img/map.png" width="43%"></p>

**Coloured** parts are the ones you add in that step, **pale** parts are already there, and a blue arrow shows the way a part goes on. Left and right are the figure's own. Black frame and red armour are our choice of colours.

## The circuit

<p align="center"><img src="img/circuit.png" width="96%"></p>

Current leaves by the live wire, passes the rocker and the lamp, and returns by the neutral. Neutral and earth run through the switch box without a cut. A 7 W lamp at 120 V draws 7 / 120 = **0.06 A** (call it 0.1 A, because LED supplies draw a little more than their watts suggest). The lowest-rated part, the cord, is listed for 2.5 A. So the wire will not overheat from the lamp's own current: the dangers are a **short circuit**, a **touchable live part** and a **hot head**.

| Part | Rating found | Source |
| --- | --- | --- |
| Wall supply in Colombia | 120 V, 60 Hz, outlets type A and B | NTC 1340 levels adopted by RETIE [1] |
| DEWENWILS bulb | 7 W, 120 V, 500 lm | shop listings [2]; read the box |
| DiCUNO socket | 250 V, 300 W; silicone leads 0.75 mm2, 150 mm | shop listings [3] |
| Laptop cord PC003 | 2.5 A, 250 V, 1.5 m, three-pin plug; wire size not stated | Homecenter page [4]; check in E2 |
| Rocker KCD11-101 | 3 A at 250 V, 6 A at 125 V: about 50 times what the lamp needs | Bigtronica page [10] |
| Shrink tube, adhesive-lined | **your kit: look for 600 V**. Similar tubes: 600 V, 125 C | maker data sheets [5]; check in F2 |

The numbers in square brackets are listed on the last page. **[measure]** marks a number that nobody has checked on the real part yet.

## Which cord, and where is the switch

<p align="center"><img src="img/routes.png" width="96%"></p>

| You own both cords | Main: laptop cord and red rocker | Second: the MercadoLibre lamp cord |
| --- | --- | --- |
| Plug | two blades and a round earth pin: fits one way | two blades: only good if **one is wider**. The photos do not show it: look |
| Switch | your rocker, in our printed box | on the cord, closed at the factory |
| Joints you make | **4**, soldered | **2**, soldered |
| Rating | cord 2.5 A, rocker 3 A | not stated: no current, wire size or copper in the listing |
| Choose it if | you have a three-hole outlet and patience for the switch box | you want the least work, and it passes the table after F9 |

**Be honest with yourself here.** Fewer joints means fewer chances for a mistake. If the lamp cord has one wider blade and passes its test, it is the easier lamp, and the rocker is the nicer one. **If its two blades are the same width, do not use it for this lamp**: it fits both ways, so its switch can end up in the neutral.

**Our switch box is not certified.** Factory cord switches are tested and certified as a whole; this one is a printed box with a good switch in it. The American code (NEC 400.13) wants flexible cord in one length without splices, and we found no text that clearly allows or forbids a home-made switch box in a cord [11]. If that worries you, use the lamp cord, or have an electrician look at the box while it is open.

**No switch box at all?** Leave out chapter E from step E5 on, and switch the light with a power strip that has its own switch.

**The earth wire is not used, for this lamp as drawn.** Earth protects you when metal you can touch becomes live. Here the shell is plastic, the socket is ceramic with no earth terminal, and nothing metal can be touched with the bulb in place. So the earth wire is cut short, capped, and left in the box. It is there for later: if somebody adds a metal base, an electrician can connect it.

> **Warning.** **Never cut the round pin off, and never use a three-to-two adapter.** The pin is what makes the plug fit only one way, so live stays live. If your outlet has no round hole, use one that has.

## What you own, and what to buy

> **You own:** the Homecenter laptop cord (PC003), the MercadoLibre lamp cord, 5 red rockers from Bigtronica, GU10 sockets, GU10 LED bulbs, red PETG, the printed plates, a soldering iron, solder, and a 5:1 adhesive-lined shrink tube kit.

| Check on what you own | It must be | If not |
| --- | --- | --- |
| Shrink tube: the tube, its bag or its listing | **600 V** | do not use it here: buy tube that says so |
| Solder | **rosin-core, for electronics** | never plumber's solder or acid flux: they corrode the wire |
| Laptop cord: the print on the jacket | 18 AWG or 0.75 mm2, or thicker; **copper** | a wire that is silver all through or breaks when bent is not copper: use another cord |
| Rocker: rim, body and tabs, with a caliper | rim 15 x 10.5 mm, body 10 mm deep [measure] | change the numbers at the top of hardware/cad/switch_box.py |

| Buy | Look for | Seen on 23 December 2026 |
| --- | --- | --- |
| 15 cm of insulating sleeve | silicone-coated fibreglass, 6 mm inside, 600 V, 200 C | electrical or motor-winding shop |
| A bag of nylon cable ties, 8 needed | 2.5 mm wide, 20 cm long. Not metal | any hardware shop |
| Hot-air gun, if you have none | 120 C and more, better with a narrow nozzle. A borrowed one will do | any hardware shop |
| Multimeter, if you have none | **beeps on continuity** | Homecenter 656798, 47,900 COP; its title does not say it beeps |
| Power strip with a switch, if you have one | three-hole outlets, breaker or fuse. Only for the first power-up | you may own one |

**No solder at the lamp end?** Two 2-way lever connectors (WAGO 221-412 or a certified equal) can replace the two joints there, not the two at the rocker. See the page after F9.

## Parts of the figure

All of these are on the plates 250-male-frame, 250-basic-male-armor and Red-parts-lamp. Lay them out and tick them off.

| <img src="img/part-chest-f.png" width="150"> | <img src="img/part-chest-in.png" width="150"> | <img src="img/part-chest.png" width="150"> | <img src="img/part-belly-f.png" width="150"> |
| :---: | :---: | :---: | :---: |
| **1 x** chest frame | **1 x** inner chest block | **1 x** chest armour | **1 x** abdomen frame |

| <img src="img/part-belly.png" width="150"> | <img src="img/part-hipbar.png" width="150"> | <img src="img/part-waist-f.png" width="150"> | <img src="img/part-waist-clip.png" width="150"> |
| :---: | :---: | :---: | :---: |
| **1 x** abdomen armour | **1 x** hip bar | **1 x** waist frame | **1 x** crotch clip |

| <img src="img/part-waist.png" width="150"> | <img src="img/part-neck-f.png" width="150"> | <img src="img/part-neck.png" width="150"> | <img src="img/part-swivel.png" width="150"> |
| :---: | :---: | :---: | :---: |
| **1 x** waist armour | **1 x** neck | **1 x** neck armour | **4 x** hip or arm swivel |

| <img src="img/part-thigh-f.png" width="150"> | <img src="img/part-thigh.png" width="150"> | <img src="img/part-shin-f.png" width="150"> | <img src="img/part-shin.png" width="150"> |
| :---: | :---: | :---: | :---: |
| **2 x** thigh frame | **2 x** thigh armour | **2 x** shin frame | **2 x** shin armour |

| <img src="img/part-double.png" width="150"> | <img src="img/part-knee.png" width="150"> | <img src="img/part-hipcap.png" width="150"> | <img src="img/part-foot.png" width="150"> |
| :---: | :---: | :---: | :---: |
| **4 x** knee or elbow clamp | **2 x** knee cap | **2 x** hip cap | **2 x** foot |

| <img src="img/part-toe.png" width="150"> | <img src="img/part-ankle.png" width="150"> | <img src="img/part-uarm-f.png" width="150"> | <img src="img/part-uarm.png" width="150"> |
| :---: | :---: | :---: | :---: |
| **2 x** toe | **2 x** ankle | **2 x** upper-arm frame | **2 x** upper-arm armour |

| <img src="img/part-farm-f.png" width="150"> | <img src="img/part-farm.png" width="150"> | <img src="img/part-link.png" width="150"> | <img src="img/part-shcap.png" width="150"> |
| :---: | :---: | :---: | :---: |
| **2 x** forearm frame | **2 x** forearm armour | **2 x** shoulder link | **2 x** shoulder cap |

| <img src="img/part-hand.png" width="150"> | <img src="img/part-hand-l.png" width="150"> |
| :---: | :---: |
| **1 x** hand, pointing | **1 x** our gripping hand |


> **Warning.** **The frame plate holds only one hand**, the pointing one. Count yours. For the empty wrist, print ours: hardware/hands/hand-left-to-print.stl, a closed fist that can also hold things (chapter H). The plates also hold a head and a head clamp: the lamp does not use them. The sword and pistol on the other plates are optional and not covered here.

## Parts of the lamp

| <img src="img/part-housing.png" width="150"> | <img src="img/part-ring.png" width="150"> | <img src="img/part-headneck.png" width="150"> | <img src="img/part-box.png" width="150"> |
| :---: | :---: | :---: | :---: |
| **1 x** lamp head | **1 x** ring | **1 x** head neck socket | **1 x** joint box |

| <img src="img/part-lid.png" width="150"> | <img src="img/part-socket.png" width="150"> | <img src="img/part-bulb.png" width="150"> | <img src="img/part-sbox.png" width="150"> |
| :---: | :---: | :---: | :---: |
| **1 x** joint box lid | **1 x** GU10 socket | **1 x** GU10 LED, 7 W | **1 x** switch box |

| <img src="img/part-slid.png" width="150"> | <img src="img/part-gauge.png" width="150"> | <img src="img/part-rocker.png" width="150"> | <img src="img/part-cord.png" width="150"> |
| :---: | :---: | :---: | :---: |
| **1 x** switch box lid | **1 x** switch-fit gauge | **2 x** red rocker, KCD11-101 | **1 x** laptop cord, end cut off |

| <img src="img/part-tube.png" width="150"> | <img src="img/part-sleeve.png" width="150"> | <img src="img/part-tie.png" width="150"> |
| :---: | :---: | :---: |
| **10 x** adhesive-lined shrink tube | **1 x** insulating sleeve | **8 x** nylon cable tie |


The **joint box** is ours and is not printed yet: PETG, 3 walls, standing on its cord-slot end, support only under the peg. Print **joint-box-peg-test** first: a small block with the same peg. If it does not press into the figure's back, change the peg size in hardware/cad/joint_box.py, not the figure. The box is drawn for the **flat** cord in the listing. If yours is round, up to 8 mm, print the two files that end in **round-cord**.

The **switch box** is ours too, and not printed yet: PETG, 3 walls, body floor down, lid flat side down, no support. Print **switch-box-fit-gauge** first. The second rocker is for practice: you own five. For a round cord there is **switch-box-lid-round-cord**; the body is the same.

## A  Torso

The figure is Gabriel Rosiak's design. The words and pictures here are ours; the **official guide** on the Printables page shows 26 steps with photographs, and wins if we differ. Joints are tight. Warm a stubborn socket for a few seconds with a hair dryer, and press straight, without twisting.

### A1  Chest

**You need:** 1 x chest frame, 1 x inner chest block, 1 x chest armour

<p align="center"><img src="img/a1.png" width="640"></p>

Push the inner block up from below, then the chest armour down from above. The square hole faces the back: the joint box plugs into it later.

### A2  Abdomen

**You need:** 1 x abdomen frame, 1 x abdomen armour

<p align="center"><img src="img/a2.png" width="640"></p>

Slide the abdomen armour down over the ball until it stops.

### A3  Waist

**You need:** 1 x hip bar, 1 x waist frame, 1 x crotch clip, 1 x waist armour

<p align="center"><img src="img/a3.png" width="640"></p>

Clip the waist frame on the middle ball of the hip bar. The crotch clip goes on from the front, the waist armour from the back.

### A4  Stack the torso

**You need:** 1 x neck, 1 x neck armour

<p align="center"><img src="img/a4.png" width="640"></p>

Clip the neck armour on the neck. Then press abdomen on waist, chest on abdomen, neck on chest. The figure's own head stays in the box.

## B  Legs, two

### B1  Thigh  (make 2)

**You need:** 1 x hip or arm swivel, 1 x thigh frame, 1 x thigh armour

<p align="center"><img src="img/b1.png" width="640"></p>

Slide the swivel's disc sideways into the top of the thigh. Then push the armour up from below: it locks the disc in.

### B2  Shin  (make 2)

**You need:** 1 x shin frame, 1 x shin armour

<p align="center"><img src="img/b2.png" width="640"></p>

Slide the shin armour down over the frame. The calf goes to the back.

### B3  Knee  (make 2)

**You need:** 1 x knee or elbow clamp, 1 x knee cap

<p align="center"><img src="img/b3.png" width="640"></p>

Press the clamp on both pins from behind, one pin at a time. The knee cap clips on from the front.

### B4  Foot  (make 2)

**You need:** 1 x foot, 1 x toe, 1 x ankle

<p align="center"><img src="img/b4.png" width="640"></p>

Clip the toe on the front and the ankle on top. Then press the ankle on the ball of the shin.

### B5  Legs on  (both sides)

**You need:** 2 x hip cap

<p align="center"><img src="img/b5.png" width="640"></p>

Press each leg on its hip ball, then the hip cap from the outside. The knee caps face forward.

## C  Arms, two

### C1  Upper arm  (make 2)

**You need:** 1 x hip or arm swivel, 1 x upper-arm frame, 1 x upper-arm armour

<p align="center"><img src="img/c1.png" width="640"></p>

The same idea as the thigh: the disc sideways in, the armour up from below.

### C2  Forearm  (make 2)

**You need:** 1 x forearm frame, 1 x forearm armour

<p align="center"><img src="img/c2.png" width="640"></p>

Slide the armour down over the frame. The tall guard goes to the back of the elbow.

### C3  Elbow and hand  (make 2)

**You need:** 1 x knee or elbow clamp, 1 x hand, pointing

<p align="center"><img src="img/c3.png" width="640"></p>

Press the clamp on both pins from the back. Press the hand on the wrist ball: the pointing one on the right, ours on the left.

### C4  Arms on  (both sides)

**You need:** 2 x shoulder link, 2 x shoulder cap

<p align="center"><img src="img/c4.png" width="640"></p>

Press a shoulder link on the chest ball, then the arm on the link, then the cap from the outside.

## D  Lamp head and both boxes, no electricity

### D1  Open one hole in the head

**You need:** 1 x lamp head

<p align="center"><img src="img/d1.png" width="640"></p>

Open **one** of the two rear holes from about 4 to 7 mm, by hand, with a drill bit or a round file. Take off every sharp edge inside and out: this edge touches the sleeve for years.

### D2  Neck socket

**You need:** 1 x head neck socket

<p align="center"><img src="img/d2.png" width="640"></p>

Push the stem into the slot under the head. It is a tight fit: press on a table, not in your palm. A user on the model's page printed this part at 98 % when it would not go in.

### D3  Joint box, dry

**You need:** 1 x joint box, 1 x joint box lid

<p align="center"><img src="img/d3.png" width="640"></p>

Slide the lid on: its two tongues close the slots. It must sit flat. Take off any strings or sharp edges on the slots, bars and ribs. Then take the box away: it comes back when the hot work is over.

### D4  Head, dry

**You need:** 1 x GU10 socket, 1 x GU10 LED, 7 W, 1 x ring

<p align="center"><img src="img/d4.png" width="640"></p>

Try the socket in its cradle, the bulb in the socket and the ring on the head. Nothing may be forced. Then take all three **out** again.

### D5  Box on the back

<p align="center"><img src="img/d5.png" width="640"></p>

Press the box's peg into the square hole. Try it empty. It should hold when you lift the figure by the box. If it does not, one long cable tie round box and chest holds it. Take it off again.

### D6  Which cut-out fits the rocker?

**You need:** 1 x switch-fit gauge, 1 x red rocker, KCD11-101

<p align="center"><img src="img/s1.png" width="640"></p>

Drop the rocker into each slot, from above. The right one: it goes in without force, does not rattle, and the red part still clicks both ways. Count its dots. Two dots is what the box is drawn for. Another number, or a rim that does not enter the groove: change SIZE or RIM_T in switch_box.py before you print the box.

### D7  Switch box, dry

**You need:** 1 x switch box, 1 x switch box lid, 1 x red rocker, KCD11-101

<p align="center"><img src="img/s2.png" width="640"></p>

Rocker in, lid on. The lid sits flat, and its tongue holds the rocker's rim: push it, pull it, wiggle it. It must not come in, come out or rock loose. The 3D model leaves 0.2 mm of play. Then take it apart: the box comes back when the hot work is over.

## E  The cord and its switch, before you touch the lamp

### E1  Check the meter  (nothing plugged in)

<p align="center"><img src="img/t-meter.png" width="640"></p>

Black lead in COM, red lead in the socket marked with the ohm sign. Dial on **continuity**. Tips apart: OL or 1, no sound. Tips together: a beep. No beep? Use the lowest ohm range instead: a few ohms means connected, OL means open. Do this before every round of tests.

### E2  Look at the cord  (nothing plugged in)

**You need:** 1 x laptop cord, end cut off

<p align="center"><img src="img/part-cord.png" width="640"></p>

Look for the wire size printed on it: 18 AWG or 0.75 mm2, or thicker. Look for cuts and a cracked plug. Then hold the plug as in the picture below, **blades towards you, round pin down**: the live blade is on the **left**. The two blades may be the same width, so go by the pin.

<p align="center"><img src="img/plug.png" width="88%"></p>

### E3  Cut the end off  (nothing plugged in)

**You need:** 1 x laptop cord, end cut off

<p align="center"><img src="img/cut.png" width="640"></p>

Tie a bag over the plug. Cut the cloverleaf end off with **15 cm of cord on it**: that piece is for practice, then throw it away. **From now on this is a cord with bare ends: plugged in, it can kill.**

Take the outer jacket off over 78 mm. Cut it lightly all round and bend it: it snaps without a cut in the wires below. If you nick a wire, cut back and start again. There are three wires inside. Usual colours are black, white and green, or brown, blue and green with yellow. **Do not trust colour alone.** But the three must look different from each other, or you cannot find the live wire in step E5: if two look the same, stop. Strip 5 mm from each for the test and spread them apart.

### E4  Name the three wires  (plug in your hand)

**You need:** 1 x laptop cord, end cut off

<p align="center"><img src="img/t-meter.png" width="640"></p>

Take the bag off for the test. Do the six tests in the picture below, in this order. Write **LIVE**, **NEUTRAL** and **EARTH** on flags of tape as each wire beeps. Then put the bag back on.

<p align="center"><img src="img/t-cord.png" width="92%"></p>

> **Warning.** **Three beeps, three silences.** One wire for each pin, and no pin joined to another. If a wire beeps with two pins, or a pin beeps with none, the cord is bad: do not use it. The picture shows the pins in a row, to keep the lines apart: the drawing in E2 shows the real places.

### E5  Open the jacket, cut LIVE  (plug in its bag)

**You need:** 1 x laptop cord, end cut off

<p align="center"><img src="img/part-cord.png" width="640"></p>

Measure **45 cm** from the cut end and mark 85 mm of jacket from there towards the plug. Score a light ring at both marks and bend: the jacket snaps. Then one light line along the **flat** side, bend it open and peel it off. Inspect. Only then cut the wire with the colour you flagged LIVE, **in the middle**.

<p align="center"><img src="img/window.png" width="92%"></p>

**Do this first on the 15 cm practice piece**, until you can do it without a mark on the wires. The blade never goes through the jacket: it only weakens it. Then look at neutral and earth all round, in good light, and bend them gently: a nick opens and shows copper. **The meter cannot find a nick.** A cut that shows no copper is still a nick. If you see one, cut the cord there and start again on the part towards the plug, or use a new cord. No tape, no tube over a nick.

### E6  Rocker: test it, practise on a spare  (nothing plugged in)

**You need:** 2 x red rocker, KCD11-101, 4 x adhesive-lined shrink tube

<p align="center"><img src="img/s5.png" width="640"></p>

Meter on both tabs: beep in one position, silent in the other. Mark the beep side ON. Now solder a **spare** rocker to the practice piece, tubes and all. Click it, pull it, meter it, try it in the gauge. Good? Do the real one.

<p align="center"><img src="img/tab.png" width="90%"></p>

**The real one.** Two tubes, 22 mm long, on each live end first, pushed back to the jacket. Strip 8 mm, through the hole, fold it back flat: it holds by itself. A metal clip on the bare wire keeps the heat off the tubes. Iron on tab and wire together, **three seconds at most**, then let it cool before the second tab. The rocker's body is plastic and softens: too long, and the tab goes loose. It does not matter which live end goes to which tab. A joint that fails is cut out; if the live end is then too short, cut the whole window off and open a new one nearer the plug.

**Look and pull:** no spike, no loose strand, tab firm in the body, the rocker still clicks. Then shrink: inner tube right **down to the body**, the outer one over it, ends **10 mm or more past the metal**. Short bursts, nozzle pointing away from the rocker, box on another table. No metal of the tab may be in sight.

### E7  Prove the switch with the meter  (plug in your hand)

<p align="center"><img src="img/t-meter.png" width="640"></p>

Bag off, for the test only. Do every line of the table below, each one with the rocker ON and with it OFF. One wrong answer: stop, cut the joint out, start again at E6.

| Probes on | Rocker ON | Rocker OFF |
| --- | --- | --- |
| Live blade (left, pin down) and the LIVE wire at the cut end | beep | **silent** |
| Neutral blade and the NEUTRAL wire | beep | beep |
| Round pin and the EARTH wire | beep | beep |
| Blade to blade | silent | silent |
| Round pin to each blade | silent | silent |

> **Warning.** **A switch in the neutral looks like this:** live beeps in both positions, and neutral goes silent when OFF. The lamp would light and go out as if all were well, and stay live while dark. It means the wrong wire was cut. Do not use that cord.

### E8  Lay the wiring in the switch box  (plug in its bag, all cold)

**You need:** 1 x switch box, 2 x nylon cable tie

<p align="center"><img src="img/s3.png" width="640"></p>

Turn the cord so that LIVE lies on the rocker's side. Rocker into its slot, cord into the two end slots, **one tab on each side of the rib**. Neutral and earth go behind the cross rib, in a loose loop. Then one nylon tie at each end, round the **jacket** and the bar under it.

> **Warning.** **The ties hold the jacket, not the wires.** At least 3 mm of jacket shows inside each bar. Tight enough that the cord does not slide, not so tight that it cuts in. If the tubes do not go in beside the rib, do not force them and do not cut the rib away: take a thinner tube size, or print the box with a smaller RIB_T, not under 0.8 mm.

### E9  Close it, pull it, test it again  (nothing plugged in)

**You need:** 1 x switch box lid, 2 x nylon cable tie

<p align="center"><img src="img/s4.png" width="640"></p>

No wire on the edge of the box. Lid on: tongue into the rocker's slot. One nylon tie in each groove. Pull the cord on both sides, about as hard as lifting a full one-litre bottle. Push and pull the rocker. Then the whole table of E7 again. Bag back on.

## F  Wiring and tests at the lamp

> **Warning.** The plug is **in its bag, on the table**, where you can see it. The bulb is **out** of the socket until chapter G. The joint box is on another table until F7. The switch box is closed, and stays closed.

### F1  Leads through the head  (unplugged)

**You need:** 1 x GU10 socket, 1 x insulating sleeve

<p align="center"><img src="img/e2.png" width="640"></p>

Slide **both** socket leads into one piece of sleeve. Pass the sleeve through the 7 mm hole from inside, and seat the socket in its cradle. At least 5 mm of sleeve stays inside the head, so no lead touches the edge of the hole.

**How long is the sleeve?** The leads are 150 mm. In our 3D pose the live lead uses about 139 mm of it and the neutral lead about 131 mm, joints included: **enough, with little to spare**. Before you cut anything, set the pose with the empty box on the back, lay a string along the way, and turn the head to its limits. The sleeve runs from inside the head to 10 mm inside the box. If the way from the socket to the top of the box is more than 65 mm, bring the head closer. Do not lengthen a lead with a third joint.

### F2  Cut to length, and tubes on first  (unplugged)

**You need:** 6 x adhesive-lined shrink tube

<p align="center"><img src="img/part-tube.png" width="640"></p>

Is **600 V** on the kit? Cut **earth** to 20 mm. Cut 15 mm off the **LIVE** cord wire, and 15 mm off **one** socket lead: that lead is for neutral. Now the joints cannot face each other. Slide two tubes, 35 mm long, on **each socket lead**, back against the sleeve, away from the heat.

<p align="center"><img src="img/stagger.png" width="92%"></p>

The inner tube is the smallest that slides over the wire's insulation and will shrink tight on it. The outer one is the smallest that slides over the inner. Shrink a trial pair on a scrap of the cord you cut off. If it is loose when fully shrunk, take a smaller size.

### F3  Wrap, then solder  (unplugged, head 10 cm away)

**You need:** 1 x laptop cord, end cut off, 1 x GU10 socket

<p align="center"><img src="img/part-cord.png" width="640"></p>

Off the figure, with a piece of cardboard between head and joint: there is about 10 cm of lead to work on. Strip 28 mm. Cross the wires, wrap each round the other, **three tight turns or more**. It must hold by itself. Then solder it: heat the wires, feed the solder to the wires.

<p align="center"><img src="img/splice.png" width="92%"></p>

LIVE cord wire to the **longer** socket lead, NEUTRAL to the **shorter** one. A GU10 bulb works either way round, so the socket does not mind. EARTH is joined to nothing. Trim the wire tips flush before you solder, and be quick: too long, and the cord's insulation shrinks back.

### F4  Check each bare joint  (unplugged)

<p align="center"><img src="img/t-meter.png" width="640"></p>

**Look:** solder has flowed into every turn, the metal is smooth, and no strand or spike stands up. **Pull:** firmly, by hand. Nothing moves. **Meter, rocker ON:** left blade to one socket contact beeps, right blade to the other beeps, all else is silent. A bad joint is cut out now, not covered.

> **Warning.** **A round blob is a bad joint, even when the lamp lights.** A good joint is slim: you can still see the turns of wire under the solder, and it is hardly thicker than the insulation beside it. A blob with points can pierce the tube, and the tube may be too small to pass over it and still grip the wire behind it. It comes from putting the solder on the iron and carrying it to the wire. To mend it: plug out, cut the wires just behind the blob, strip, wrap and solder again. Hold the iron under the wires for two or three seconds, feed the solder to the **wires** from above, and stop as soon as it has run in. Is the lead now too short for the pose? Then use a new socket: you have six.

### F5  Shrink two tubes, cap the earth  (unplugged)

**You need:** 6 x adhesive-lined shrink tube

<p align="center"><img src="img/f5.png" width="640"></p>

Let the joint cool. Centre the inner tube: at least **10 mm past the metal on each side**. Hot air from the middle to the ends, until a ring of glue shows. Let it cool, then the outer tube the same way. Earth: cut it flush, slide on a tube that passes the end by 10 mm, shrink, and pinch the tip shut with pliers while hot. Then a second one over it.

> **Warning.** **Shrink away from the head, the box and the cord's jacket.** Tubes of this kind need about 100 to 125 C; many hair dryers do not reach that evenly, and a lighter burns the tube and the wire. A tube that is split, scorched or pierced comes off, and the joint starts again. **Never one tube round both joints. Tape is not insulation here.**

**The tubes do not hold the lamp together.** Their glue grips poorly on the socket's silicone leads, and solder makes a stiff spot that breaks if it is bent again and again. So the two cable ties in F7 carry every pull, and the joints lie still in the box.

### F6  Prove the whole lamp with the meter  (unplugged, bulb out)

<p align="center"><img src="img/part-socket.png" width="640"></p>

The tests in the picture below, **with the rocker ON and OFF**. Touch the contacts **inside** the socket's holes. Do the last one on both contacts. Any other result: cut out the joint and start again at F2.

<p align="center"><img src="img/t-lamp.png" width="92%"></p>

| If you find | It means | Do this |
| --- | --- | --- |
| Blade to blade beeps | short circuit: this is the BOOM, found for free | do not plug in; look for a pierced tube or a stray strand |
| Live blade beeps with neither contact | rocker OFF, or a loose or cold joint | rocker ON; then cut the joint out, new joint |
| OFF silences the neutral, not the live | the switch is in the neutral | do not plug in; back to E4 |
| The round pin beeps with anything | the earth wire touches something | do not plug in; new cap |
| The beep comes and goes when you move the cord | a bad joint or a broken wire | new joint; if it stays, new cord |

### F7  Lay the wiring in the box  (unplugged, all cold)

**You need:** 1 x joint box, 2 x nylon cable tie

<p align="center"><img src="img/e3.png" width="640"></p>

Now the box comes back. Cord into the lower slot, sleeve into the upper one. **One joint in each side channel**, live low, neutral a little higher. The capped earth stays in the middle. Then one nylon tie round the cord's **jacket** and its bar, and one round the sleeve and its bar.

> **Warning.** **Both ties are needed.** Tight enough that nothing slides, not so tight that they cut in. Cut the tails flush. The wires inside hang in loose loops: a pull from outside must stop at the tie. No joint may lie in a bend.

### F8  Close the box  (unplugged)

**You need:** 1 x joint box lid, 2 x nylon cable tie

<p align="center"><img src="img/e4.png" width="640"></p>

Tuck the wires in so the lid touches nothing. Lid on, one nylon tie in each groove. Now pull the cord, about as hard as lifting a full one-litre bottle, then the sleeve, more gently: nothing may slide. Do all the tests of F6 again.

### F9  Set the cord's way out  (unplugged)

**You need:** 1 x ring, 1 x GU10 LED, 7 W

<p align="center"><img src="img/e5.png" width="640"></p>

Press the head on the neck and the box in the back. The cord hangs behind the legs, past no joint that could pinch it. Turn the head to both ends: the sleeve must stay slack. Only now push the bulb in, turn it until it stops, and twist the ring on. One last test, blade to blade, rocker ON and OFF: it must **not** beep.

## Two other ways

**The MercadoLibre lamp cord, in place of the laptop cord and the switch box.** Two soldered joints in place of four. First look at the plug: **one blade must be wider**. If they are the same, do not use this cord for this lamp. The narrow blade is live. Nothing plugged in, meter on:

| Probes on | Switch on | Switch off |
| --- | --- | --- |
| Narrow blade and one wire: mark it LIVE | beep | silent |
| Wide blade and the other wire: mark it NEUTRAL | beep | beep |
| Blade to blade | silent | silent |

If switching off silences only the wide blade, the switch is in the neutral: do not use that cord. It has a flat jacket and two wires, and the listing gives no wire size and no current: read the print on it. You skip E3 to E9, but its jacket still has to come off: before the table, take it off over 78 mm at the bare end, as in E3, and strip 5 mm from each wire. There is no earth wire to cap. In F6, use this table with the socket contacts in place of the wires. All else is the same.

**Without solder at the lamp end: lever connectors.** Use two 2-way connectors, WAGO 221-412 or a certified equal, 450 V. Strip 11 mm, or the length printed on them. Lever up, wire to the stop, lever down, pull. No copper outside. One goes in each side channel [measure the fit]. No tubes on these two joints: the connector is the insulation. The earth wire still gets its cap; with no hot air, give it a third connector of its own. Leads, ties and all meter tests stay the same.

## G  First power

Do this only when every test in chapters E and F has passed. Do it in daylight, with another adult near, and know where the breaker for this outlet is.

### G1  Set the table  (rocker OFF, strip off)

<p align="center"><img src="img/t-power.png" width="640"></p>

Lamp on a bare, hard table, with no paper, curtain or bedding near. **Rocker OFF first.** If you have a power strip with a switch, use it this once: switched off, in a GFCI outlet if there is one (bathrooms and kitchens often have them: test and reset buttons). Take the bag off and plug the lamp in. Dry hands, dry floor.

### G2  The first ten seconds  (nobody touches the lamp)

<p align="center"><img src="img/hero.png" width="640"></p>

Strip on, rocker still OFF: for ten seconds **nothing** may happen. Strip off, **plug out**, rocker ON, plug in. Stand back and switch on at the strip: the lamp lights. Look, listen and smell for ten seconds. Strip off, plug out, and feel both boxes and the cord. They must be as cool as the room.

**No strip?** Rocker OFF, plug in, wait ten seconds, then press the rocker with one finger on the red part, the other hand in your pocket. After this first time the rocker is the light switch, every day.

| What happens | What to do |
| --- | --- |
| Lights up with the rocker ON only, silent, no smell | go on to G3 |
| Lights up with the rocker OFF | strip off, **unplug**. The rocker is bypassed: back to E7 |
| Nothing | strip off, **unplug**, then see the fault table |
| The breaker or the GFCI trips | unplug the lamp first. Do not switch the breaker on again with the lamp plugged in. Go back to E7 and F6 |
| Buzzing, crackling, smoke or a hot smell | strip off or breaker off, **do not touch the lamp or the rocker**, then unplug. Do not try again: have an electrician look at it |
| Fire | cut the power at the breaker. **Never water on it.** Dry-powder or CO2 extinguisher if it is small; if not, leave and call 123 |
| Someone gets a shock | cut the power before you touch them, then call 123 |

### G3  The first hour, with you in the room

<p align="center"><img src="img/part-housing.png" width="640"></p>

Light on, pointing down as it will be used. After 10, 30 and 60 minutes: rocker off, unplug, feel the switch box, and measure the red shell near the ring and near the top. An infrared or kitchen probe thermometer works. Without one: if you cannot keep a finger on it for five seconds, it is too hot.

| Shell temperature after one hour | Meaning |
| --- | --- |
| below 50 C | good; check again after a warm afternoon |
| 50 to 60 C | too close: use a 3 or 4 W GU10 LED |
| above 60 C, or soft, or it smells | stop using it. Smaller LED, and vents in the head, before any new try |

**Why 60 C.** The limits are our own choice, with a margin. PETG softens at roughly 70 to 80 C (glass transition 77 to 81 C in two makers' data sheets [6]; ELEGOO's own was not found). PLA softens near 55 to 60 C, so if any head part is PLA, print it again in PETG. A comparable 7 W GU10 LED is allowed to reach **95 C** at its hottest body point [7], more than PETG can take. The bulb sits in a nearly closed printed cup, so **the head's real temperature is the biggest unknown in this lamp** [measure]. The maker of the lamp reports no heat trouble with an LED, printed in ASA, which resists more heat than PETG. Look on the bulb's box too: some LED bulbs say "not for totally enclosed fixtures".

## Using the lamp, and faults

| Do | Do not |
| --- | --- |
| **Pull the plug** before you change its pose or its bulb. Rocker OFF is not enough | Pose it by pulling the cord, the sleeve or the switch box |
| Switch off when you leave the room, until it has run many hours | Cover the head, or point it at cloth from close by |
| Look at cord, sleeve, both boxes and their ties once a month | Leave the switch box where a foot, a chair or a drink can reach it |
| Unplug it when you go away for days | Use it in a bathroom, outdoors, or near a sink |
| Replace the bulb only with a GU10 **LED** of 7 W or less, 120 V | Fit a halogen, or a 12 V bulb |
| Keep it from small children: it looks like a toy | Use it on a dimmer before you have read the bulb's box |

**Will it stand?** By our weight estimate, the centre of mass falls between the feet in the pose on the cover, but the cord can still pull it over. If it tips, print a wide plastic base, or bend the knees more.

**Faults.** Unplug first, every time. Then take the bulb out and use the meter.

| Fault | Likely cause | Check |
| --- | --- | --- |
| Does not light | rocker OFF, bulb not turned to its stop | try the bulb in another lamp, then F6 |
| Flickers | loose bulb, bad joint, or a dimmer | seat the bulb; F6 while you move the cord |
| Glows faintly with the rocker OFF | the outlet is wired backwards, or the switch is in the neutral | E7; then an outlet tester, or an electrician |
| Rocker loose, stiff, warm or crackling | tab loosened by the iron, or a bad joint | do not use it; new rocker, new joints: you own spares |
| Rocker slides in or out of its box | wrong cut-out or rim size | unplug; measure, print the box again |
| Trips the GFCI | current leaks: damp, or damaged insulation | do not use it; look at the sleeve and hole edges |
| Joint box or switch box warm | bad joint | open it, cut the joint out, new joint |
| Head droops | loose ball joint, or a soft head | if the head is hot, stop: see G3 |
| Sleeve or lead scraped | sharp hole edge, or a pose too tight | replace the socket and sleeve, smooth the hole |

> **Warning.** **Call an electrician** when the meter does not do what this guide says and you do not know why. When a breaker or GFCI trips twice. When something smelled, sparked or got warm. When the outlet is loose, warm or has no round hole. When you want metal on the lamp. And before the first power-up, if you would simply like a second pair of eyes: it is ten minutes' work for them, with the lid open.

## H  Armour kits, optional

Eight looks for the same lamp. The skeleton, the head, the wiring and both boxes keep their shape: you change clip-on armour, and you slip a crown over the head's ring. **All eight are designed and sliced; none has been printed yet.** Print one crown, one hand and one foot first.

<p align="center"><img src="img/duo.png" width="80%"></p>

**CATHEDRAL and KITSUNE** are the newest and the boldest: white frame, and trims in a second colour that you print apart and glue into their pockets.

<p align="center"><img src="img/line-up.png" width="100%"></p>

## Which kit

| Kit | The whole lamp, supports included | Crown | Tips past |
| --- | --- | --- | --- |
| **CATHEDRAL**, gothic war-priest | yellow PLA 86 g, red PETG 469 g, white PLA 181 g, black PETG 91 g, black PLA 13 g | 21 g | 13 degrees; 7 plain; 17 with the staff down |
| **KITSUNE**, nine-tailed cyber fox | orange PLA 136 g, black PLA 296 g, black PETG 91 g, white PLA 153 g, yellow PLA 5 g | 27 g | 8 degrees; 2 plain |
| **RONIN**, cyberpunk samurai | ice blue PLA 83 g, red PETG 265 g, black PLA 192 g, black PETG 8 g, white PLA 2 g | 31 g | 8 degrees; 4 plain |
| **DRAKE**, fantasy dragon knight | white PLA 141 g, ice blue PLA 202 g, black PLA 149 g, white PETG 92 g | 31 g | 9 degrees; 5 plain; 17 with the staff down |
| **HALCYON**, orbital science fiction | white PLA 326 g, orange PLA 47 g, black PLA 137 g, white PETG 92 g | 25 g | 10 degrees; 6 plain |
| **NAUTILUS**, deep-sea steampunk | yellow PLA 138 g, brown PLA 242 g, black PLA 166 g, black PETG 91 g | 31 g | 10 degrees; 6 plain; 16 with the staff down |
| **SOLFLOR**, sunflower guardian | yellow PLA 82 g, orange PLA 192 g, brown PLA 124 g, black PETG 91 g, black PLA 127 g | 32 g | 10 degrees; 4 plain; 16 with the staff down |
| **ANUBIS**, mythic Egypt, far future | yellow PLA 167 g, black PLA 315 g, ice blue PLA 33 g, black PETG 91 g | 39 g | 9 degrees; 5 plain |

**Tips past** is how far the table may lean before the lamp falls, in the pose of its picture, with what it holds. **Plain** is the same pose without the kit. It is a calculation: parts 60 % full, 45 g for bulb and socket, no pull from the cord [measure]. **Print the feet solid** (100 % infill): weight at the floor is the cheapest balance there is.

## Printing: one folder per colour

For a printer with one colour at a time. The scripts in hardware/armour sort each lamp into print/KIT/colour-plastic. In every colour folder, the numbered **.3mf** files are full beds with the settings inside: open one in OrcaSlicer, slice, print. **single-parts** has the same pieces one by one, already turned. Load one spool, print one folder, change the spool.

**Print in this order:** the bed called frame, then the small bed called try-the-fit: the inner chest and one thigh. Clip them on the frame. Only when they go on by hand, print the rest. A bed that would take longer than 7 hours is split in two or more, so a failed print costs less.

| Setting | Armour, hands, accessories | Frame |
| --- | --- | --- |
| Preset | Olivaw Armour 0.20mm, PLA or PETG | Olivaw Frame 0.28mm |
| Walls, infill | 3 walls, 12 %. Feet and toes 100 % | 3 walls, 25 % |
| Supports | tree, **auto**, 30 degrees | none |
| Size corrections | contour 0, hole 0.025, first layer 0.15 mm | the same |
| Scale | always 100 % | always 100 % |

**Why the first lamp needed sanding.** Its arms and ball joints fitted; its legs and chest did not. Three causes, found in the files. The armour plate was sliced with supports set to **tree (manual)**, which makes none until you paint them, so 367 square millimetres inside each shin and 219 inside the inner chest hung over air, against 41 to 143 in the arm pieces. The chest is drawn with only 0.05 to 0.1 mm of play, front to back. And the leg shells hold the frame over two to three times the area of an arm piece. So the kits' parts lie another way, with support where it is needed, and chest, abdomen, thighs, shins and knees have extra room inside: about 0.25 mm of play in the chest. Arms and ball joints are as they were. It is a calculation until the first print [measure].

**Never scale a part to make it fit:** it changes every ball and socket too. If a clip is still tight, sand only the shiny spots. If all clips are tight, the printer lays down too much plastic: run OrcaSlicer's flow calibration.

> **Warning.** **Dry the spool, above all PETG.** ELEGOO asks for 60 C for 8 hours for PETG Pro, and lists 55 C for 6 hours for its PLA; go by the label on your spool if it differs. Wet filament makes strings and blobs, and they fill the clips. It was not the main cause here.

Folders named PETG are PETG only: near the bulb, or round the wiring. Red armour is PETG too, because the red spool is. The frame joints are known to fit in PETG; in PLA they are stiffer and not tried yet. For a white frame there is a second file, frame-instead-of-PLA, for white PETG, with the settings of ELEGOO Rapid PETG: 250 C, bed 75 C. That frame has not been tried: print one joint first.

The folders are made from **your own copy** of the figure, on your computer. They are not in the repository, because most pieces contain an original part. The crowns, the hands, the accessories and the cord boxes are wholly ours: they are there as ready files, in hardware/print. Grams and times are OrcaSlicer's, with these presets.

## Fitting a kit

**Plug out first.** Then change one part at a time, so the figure never falls apart in your hands: pull the old piece off, press the new one on, the same way round. Feet and shins first, chest last. The chest needs the head and the joint box off the figure, with the wiring still closed: lay both on the table beside it, and do not hang them by the sleeve. Last, slide the crown over the ring from the front until its lip touches. It should hold when you shake the head gently, light downwards. If it is loose, one drop of glue; if it is tight, scrape its six small ribs.

**Trims.** Glue them in before you clip the armour on. Try each one dry: it has 0.12 mm of room. **Tails:** glue each white tip to its orange tail, flat on the table, then press the tails into the hub. Longest at the top. If the waist piece lifts, one drop of glue on its clip. The cord hangs between the two top tails.

**What still moves.** Each shape was cut back wherever it touched a neighbour in 29 poses: knees and elbows to 95 degrees, sitting, arms forward to 85 and sideways to 55, head down to 61 and 28 to each side. Arms no longer hang flat against the hips: keep them 20 degrees out. CATHEDRAL's shoulders stop the arms at about 38 degrees sideways. The tails and the held things were checked in the pose of the picture only.

> **Warning.** **Heat decides the plastic.** Head, ring, neck socket and both boxes are PETG, always. Yellow, orange, brown and ice blue are PLA here, which softens near 55 to 60 C, so they are only for the body and the crown. The crown touches the ring, not the bulb, and leaves 4 mm of air round the head. Do the one-hour check of G3 again **with the crown on**. Above 45 C where crown and ring meet (our own limit), take it off and print it in PETG: red, black or white. Never cover the light or the back of the head.

## Hands and accessories

The figure's frame plate has only one hand, so these are our own: a left and a right fist that snap on the wrist balls. They hold **one shaft size, eight sides, 7.7 mm**: every accessory fits every hand, in eight directions.

<p align="center"><img src="img/accessories.png" width="100%"></p>

Push the bare shaft through the fist, then press on the head and the foot. Long shafts are two halves inside a collar, so they fit the bed. One drop of glue in each joint, never in the fist. **A staff with a foot is a third leg:** slide it down through the fist until it stands on the table. Files: hardware/hands. Designed, not printed yet: try one hand and one shaft first.

## CATHEDRAL

A gothic war-priest: a rose window round the light, vaulted shoulders with gold rims, six organ pipes, greaves like bells. The hammer stands on the table as a third foot. 19 armour pieces, 10 sets of trims and plug-in pieces. **Every spool it needs was on the shelf on 24 December 2026.**

<p align="center"><img src="img/stage-cathedral.png" width="40%"></p>

| <img src="img/kit-cathedral.png" width="260"> | <img src="img/kit-cathedral-back.png" width="260"> | <img src="img/parts-cathedral.png" width="260"> |
| :---: | :---: | :---: |
| **front** | **back** | **what changes** |

| Folder | Plates | Plastic | Time per plate |
| --- | --- | --- | --- |
| yellow-PLA | 2 | 86 g | 2h 24m, 2h 48m |
| red-PETG | 7 | 469 g | 1h 53m, 6h 4m, 3h 51m, 3h 50m, 3h 46m, 4h 38m, 4h 49m |
| white-PLA | 3 | 181 g | 3h 11m, 55m, 3h 52m |
| black-PETG | 1 | 91 g | 5h 36m |
| black-PLA | 1 | 13 g | 26m |

## KITSUNE

A nine-tailed fox in ninja plate. Eight printed tails weigh against the head, and the lamp's own cord is the ninth. White, zigzag tail tips lock into the orange. 20 armour pieces, 33 sets of trims and plug-in pieces. **Every spool it needs was on the shelf on 24 December 2026.**

<p align="center"><img src="img/stage-kitsune.png" width="40%"></p>

| <img src="img/kit-kitsune.png" width="260"> | <img src="img/kit-kitsune-back.png" width="260"> | <img src="img/parts-kitsune.png" width="260"> |
| :---: | :---: | :---: |
| **front** | **back** | **what changes** |

| Folder | Plates | Plastic | Time per plate |
| --- | --- | --- | --- |
| orange-PLA | 3 | 136 g | 3h 1m, 2h 41m, 1h 49m |
| black-PLA | 4 | 296 g | 1h 19m, 3h 54m, 5h 23m, 5h 30m |
| black-PETG | 1 | 91 g | 5h 36m |
| white-PLA | 3 | 153 g | 3h 11m, 55m, 2h 20m |
| yellow-PLA | 1 | 5 g | 24m |

## RONIN

Two crescent blades over the light, falling plates on shoulders and hips, split-toe boots, and a katana. 21 armour pieces.

<p align="center"><img src="img/stage-ronin.png" width="40%"></p>

| <img src="img/kit-ronin.png" width="260"> | <img src="img/kit-ronin-back.png" width="260"> | <img src="img/parts-ronin.png" width="260"> |
| :---: | :---: | :---: |
| **front** | **back** | **what changes** |

| Folder | Plates | Plastic | Time per plate |
| --- | --- | --- | --- |
| ice-blue-PLA | 1 | 83 g | 5h 0m |
| red-PETG | 4 | 265 g | 37m, 5h 14m, 5h 39m, 6h 22m |
| black-PLA | 4 | 192 g | 3h 11m, 55m, 55m, 3h 40m |
| black-PETG | 1 | 8 g | 28m |
| white-PLA | 1 | 2 g | 8m |

## DRAKE

A frost dragon: swept horns, scales, folded wings beside the joint box, claws, and a glaive of ice. 19 armour pieces.

<p align="center"><img src="img/stage-drake.png" width="40%"></p>

| <img src="img/kit-drake.png" width="260"> | <img src="img/kit-drake-back.png" width="260"> | <img src="img/parts-drake.png" width="260"> |
| :---: | :---: | :---: |
| **front** | **back** | **what changes** |

| Folder | Plates | Plastic | Time per plate |
| --- | --- | --- | --- |
| white-PLA | 2 | 141 g | 4h 50m, 2h 45m |
| ice-blue-PLA | 3 | 202 g | 1h 15m, 5h 35m, 4h 35m |
| black-PLA | 3 | 149 g | 3h 11m, 55m, 2h 7m |
| white-PETG | 1 | 92 g | 4h 10m |

## HALCYON

An orbital walker: a sun visor over the light, twin thrusters, moon boots, and a flag that flies without wind. 19 armour pieces.

<p align="center"><img src="img/stage-halcyon.png" width="40%"></p>

| <img src="img/kit-halcyon.png" width="260"> | <img src="img/kit-halcyon-back.png" width="260"> | <img src="img/parts-halcyon.png" width="260"> |
| :---: | :---: | :---: |
| **front** | **back** | **what changes** |

| Folder | Plates | Plastic | Time per plate |
| --- | --- | --- | --- |
| white-PLA | 4 | 326 g | 1h 30m, 4h 31m, 5h 47m, 4h 4m |
| orange-PLA | 1 | 47 g | 2h 48m |
| black-PLA | 3 | 137 g | 3h 11m, 55m, 1h 27m |
| white-PETG | 1 | 92 g | 4h 10m |

## NAUTILUS

A deep-sea diver: a bolted porthole round the light, side windows, air tanks, lead-boot shapes, and a trident. 22 armour pieces.

<p align="center"><img src="img/stage-nautilus.png" width="40%"></p>

| <img src="img/kit-nautilus.png" width="260"> | <img src="img/kit-nautilus-back.png" width="260"> | <img src="img/parts-nautilus.png" width="260"> |
| :---: | :---: | :---: |
| **front** | **back** | **what changes** |

| Folder | Plates | Plastic | Time per plate |
| --- | --- | --- | --- |
| yellow-PLA | 2 | 138 g | 4h 28m, 3h 20m |
| brown-PLA | 3 | 242 g | 2h 1m, 5h 33m, 5h 24m |
| black-PLA | 3 | 166 g | 3h 11m, 55m, 3h 15m |
| black-PETG | 1 | 91 g | 5h 36m |

## SOLFLOR

An autumn sunflower: 28 petals round the light, leaf armour, feet that grow into roots, and a crook with a bud. 21 armour pieces.

<p align="center"><img src="img/stage-solflor.png" width="40%"></p>

| <img src="img/kit-solflor.png" width="260"> | <img src="img/kit-solflor-back.png" width="260"> | <img src="img/parts-solflor.png" width="260"> |
| :---: | :---: | :---: |
| **front** | **back** | **what changes** |

| Folder | Plates | Plastic | Time per plate |
| --- | --- | --- | --- |
| yellow-PLA | 1 | 82 g | 5h 39m |
| orange-PLA | 3 | 192 g | 1h 41m, 4h 58m, 5h 59m |
| brown-PLA | 1 | 124 g | 5h 35m |
| black-PETG | 1 | 91 g | 5h 36m |
| black-PLA | 3 | 127 g | 3h 11m, 55m, 55m |

## ANUBIS

A guardian from Egypt: tall ears, a striped headdress, a broad collar, a kilt, and an ankh on a staff. 21 armour pieces.

<p align="center"><img src="img/stage-anubis.png" width="40%"></p>

| <img src="img/kit-anubis.png" width="260"> | <img src="img/kit-anubis-back.png" width="260"> | <img src="img/parts-anubis.png" width="260"> |
| :---: | :---: | :---: |
| **front** | **back** | **what changes** |

| Folder | Plates | Plastic | Time per plate |
| --- | --- | --- | --- |
| yellow-PLA | 2 | 167 g | 5h 43m, 4h 32m |
| black-PLA | 5 | 315 g | 3h 11m, 55m, 1h 34m, 4h 7m, 4h 34m |
| ice-blue-PLA | 1 | 33 g | 2h 4m |
| black-PETG | 1 | 91 g | 5h 36m |

## Sources

| No. | What | Where |
| --- | --- | --- |
| 1 | RETIE, Resolution 40284 of 23 June 2026: Book 3, table 3.5.a (120 V: live black or phase colour, neutral white, earth bare or green) and title 9 (voltage levels); Book 2, 2.3.8.1 (narrow slot is live; single-phase plugs fit one way only); Book 3, 3.17.16 d, h, k (soldered joints are allowed, insulated as well as the wire, in a box) | minenergia.gov.co |
| 2 | DEWENWILS GU10 7 W, 120 V: shop listings. The maker's page did not open | lowes.com, item 5013366269 |
| 3 | DiCUNO GU10 socket: shop listings, read through search results only | docs/sources.md |
| 4 | Cord PC003: 2.5 A, 250 V, type B plug, 8 x 3 mm | homecenter.com.co, 3108432 |
| 5 | Adhesive-lined tube, 600 V, 125 C, shrinks at 100 to 125 C: Qualtek, 3M, CJS. **Not your kit** | docs/sources.md |
| 6 | PETG data sheets, Ultimaker and Polymaker | docs/sources.md |
| 7 | Ledvance 7 W GU10: 95 C at the tc point | ledvance.com |
| 8 | Splice first, then solder, then insulate like the wire: the NEC rule as printed in California Title 8, 2340.14(c). Three turns, trimmed ends, tube over the insulation: NASA-STD-8739.4A, 9.8 and 19.7 | docs/sources.md |
| 9 | Which blade is live on a NEMA 5-15 plug | docs/sources.md |
| 10 | Rocker KCD11-101, 3 A 250 V, 6 A 125 V. Its other sizes are not given, and other shops disagree about them. Three seconds at 345 C: E-Switch's advice for hand soldering switches, not this maker's | bigtronica.com; docs/sources.md |
| 11 | NEC 400.13, flexible cord without splices: read in articles about the code, not in the code. No source found for a home-made switch box | docs/sources.md |

The figure: **Dummy 13 Version 1.0**, (c) 2024 Gabriel Rosiak (soozafone, Lucky 13 Toys), CC BY 4.0. The lamp: **Dummy 13 GU10 Lamp Remix** by SpaceKaseJase, CC BY-NC-SA 4.0, after **Dummy 13 Lamp mode** by Teseties. Parts are drawn here from those files, recoloured and posed by us. This guide and its pictures: CC BY-NC-SA 4.0. No endorsement by any of them is implied. The figure and lamp pictures come from ../pictures.sh and the owner's plate files; the boxes, the crowns and the kits' added shapes are our own, in hardware.

## About this manual

The pictures are drawn from `hardware/cad/joint-box.step` by the scripts in [`tools/`](tools/); the text lives in `tools/content_a.py` and `tools/content_b.py` and `tools/content_c.py` and `tools/content_d.py` and `tools/content_e.py`. To rebuild everything after a CAD change, run `./build.sh` in this folder.
