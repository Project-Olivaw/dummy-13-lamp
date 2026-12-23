# Dummy 13 Lamp: assembly manual

**Juan Manuel Young Hoyos** · [@Youngermaster](https://github.com/Youngermaster) · Project Olivaw

[The lamp](https://www.printables.com/model/1147982-dummy-13-gu10-lamp-remix) · [The figure](https://www.printables.com/model/981111-dummy-13-version-10) · [Project Olivaw](https://github.com/Project-Olivaw)

PDF version: [dummy-13-lamp-build-guide.pdf](dummy-13-lamp-build-guide.pdf)

<p align="center"><img src="img/hero.png" width="640"></p>

A desk lamp made of a Dummy 13 figure at 250 %, a GU10 spotlight head and a small printed box for the two mains joints. Written for a maker who prints well and has never wired anything to the wall. 57 printed pieces from the plates used here, 2 of ours, and one ready-made cord. Nothing has been wired or tested yet: every picture is a drawing, not a photograph.

## Read this first

> **Warning.** **Nothing in this guide has been wired, powered or tested yet.** It is a design with its sources. Wall voltage can kill and can start a fire. This guide lowers the risk; it does not remove it. If a check fails, or a step is not clear, stop and ask an electrician.

The electrical part is short: one ready-made cord, one ceramic socket, **two joints**. You prove every connection with a multimeter **before** the plug goes near the wall. A short circuit shows up on the meter as a beep, with no bang.

| Rule | Why |
| --- | --- |
| 1. The plug is in your own hand, or in sight on the table, during all work | A switch that is off still leaves the cord live up to the switch |
| 2. LED only, 7 W or less. Never a halogen | A halogen GU10 of 35 or 50 W would soften the printed head |
| 3. Every joint is a closed connector inside the closed box | No tape joints, no twisted joints, no copper in sight |
| 4. The switch breaks the live wire | Then the socket is dead when the switch is off |
| 5. Cord and leads are tied down on both sides of the joints | A pull on the cord must not reach a joint |
| 6. No metal is added: no screws, no metal base, no metal ties | Metal that a fault can touch would need an earth wire |
| 7. Meter first, wall second | Every test in chapter F passes before chapter G |

<p align="center"><img src="img/map.png" width="54%"></p>

**Coloured** parts are the ones you add in that step, **pale** parts are already there, and a blue arrow shows the way a part goes on. Left and right are the figure's own. Black frame and red armour are our choice of colours.

## The circuit

<p align="center"><img src="img/circuit.png" width="96%"></p>

Current leaves by the live wire, passes the switch and the lamp, and returns by the neutral. A 7 W lamp at 120 V draws 7 / 120 = **0.06 A** (call it 0.1 A, because LED supplies draw a little more than their watts suggest). Every part here is rated for at least 3 A. So the wire will not overheat from the lamp's own current: the dangers are a **short circuit**, a **touchable live part** and a **hot head**.

| Part | Rating found | Source |
| --- | --- | --- |
| Wall supply in Colombia | 120 V, 60 Hz, outlets type A and B | NTC 1340 levels adopted by RETIE [1] |
| DEWENWILS bulb | 7 W, 120 V, 500 lm | shop listings [2]; read the box |
| DiCUNO socket | 250 V, 300 W; silicone leads 0.75 mm2, 150 mm | shop listings [3] |
| Lever connector, 221-412 type | 450 V, 32 A, 85 C; fine wire 0.14 to 4 mm2 | WAGO data sheet [4] |
| Rocker KCD11-101 | 3 A at 250 V, 6 A at 125 V | Bigtronica page [5] |
| Ready-made cord | listed for 110 to 220 V; wire size not stated | check on arrival, step E2 |

The numbers in square brackets are listed on the last page. **[measure]** marks a number that nobody has checked on the real part yet.

## Which way to wire it

<p align="center"><img src="img/routes.png" width="96%"></p>

|  | A: ready-made cord with switch | B: plug cord and the loose rocker |
| --- | --- | --- |
| Mains connections you make | 2, in closed connectors | 2, plus the 2 blades of the rocker |
| The switch | closed at the factory | open blades that you must cover, enclose and hold |
| Current rating | far above 0.06 A | also far above 0.06 A |
| Meter can prove it | yes | yes, but not that a finger cannot reach a blade |
| Verdict | **recommended** | not for a first mains project |

**The small rocker is not too weak.** Its 3 A is about fifty times what this lamp needs. The problem is its two bare blades. They need crimped, insulated push-on terminals, a closed box, and strain relief on each side. The lamp's original backpack is made for a small rocker, but we measured it: the space inside is 13 x 14 x 44 mm, two lever connectors do not fit next to a switch, there is nothing to tie the cord to, and the leads leave it through two bare holes. So this guide puts no mains switch in the figure. Keep the rocker for a battery project.

**No earth wire is needed, for this lamp as drawn.** Earth protects you when metal you can touch becomes live. Here the shell is plastic, the socket is ceramic and has no earth terminal, and nothing metal can be touched with the bulb in place. If you add a metal base, metal screws or a metal shade, that reason is gone: ask an electrician first.

## What to buy

| Buy | Look for | Seen on 23 December 2026 |
| --- | --- | --- |
| 1 lamp cord with plug and inline switch | **one blade wider than the other**; copper wire, 18 AWG or 0.75 mm2 or thicker; bare ends at the lamp side | MercadoLibre: 9,900 and 13,037 COP. Not checked in the hand |
| 2 lever connectors, 2-way | WAGO 221-412 or a certified equal, for flexible wire | not found at Homecenter in our search; try an electrical shop |
| 15 cm of insulating sleeve | silicone-coated fibreglass, 6 mm inside, 600 V, 200 C | electrical or motor-winding shop |
| 6 nylon cable ties | 2.5 mm wide, 20 cm long. Not metal | any hardware shop |
| Multimeter, if you have none | **beeps on continuity** | Homecenter 656798, 47,900 COP; its title does not say it beeps |
| Power strip with a switch | with a breaker or fuse | you may own one |

**If no cord with one wide blade can be found**, buy the pieces at Homecenter: polarised plug 15 A (310560, 2,900 COP), flat cord 2 x 16 AWG (732363, 10 m, 44,300 COP) and an inline switch for flat cord, 6 A 120 V (189445, 12,900 COP). That switch has weak reviews (2.2 of 5, nine reviews; one buyer calls it hard to connect), and these add four more connections, so have an electrician make up that cord. Links are in hardware/bom.md.

> Already owned: GU10 sockets, GU10 LED bulbs, PETG, and the printed plates. The sockets come with a wire connector of their own: we could not find out what kind. Use it only if it is a closed connector with a printed voltage of 125 V or more, and it fits the box.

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

| <img src="img/part-hand.png" width="150"> |
| :---: |
| **1 x** hand |


> **Warning.** **The frame plate holds only one hand**, the pointing one. Count yours. If there is one, print a second hand from the official files at 250 %. The plates also hold a head and a head clamp: the lamp does not use them. The sword and pistol on the other plates are optional and not covered here.

## Parts of the lamp

| <img src="img/part-housing.png" width="150"> | <img src="img/part-ring.png" width="150"> | <img src="img/part-headneck.png" width="150"> | <img src="img/part-box.png" width="150"> |
| :---: | :---: | :---: | :---: |
| **1 x** lamp head | **1 x** ring | **1 x** head neck socket | **1 x** joint box |

| <img src="img/part-lid.png" width="150"> | <img src="img/part-socket.png" width="150"> | <img src="img/part-bulb.png" width="150"> | <img src="img/part-conn.png" width="150"> |
| :---: | :---: | :---: | :---: |
| **1 x** joint box lid | **1 x** GU10 socket | **1 x** GU10 LED, 7 W | **2 x** 2-way lever connector |

| <img src="img/part-sleeve.png" width="150"> | <img src="img/part-cord.png" width="150"> | <img src="img/part-tie.png" width="150"> |
| :---: | :---: | :---: |
| **1 x** insulating sleeve | **1 x** cord with switch | **6 x** nylon cable tie |


The **joint box** is ours and is not printed yet: PETG, 3 walls, standing on its cord-hole end, support only under the peg. Print **joint-box-peg-test** first: a small block with the same peg. If it does not press into the figure's back, change the peg size in hardware/cad/joint_box.py, not the figure.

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

**You need:** 1 x knee or elbow clamp, 1 x hand

<p align="center"><img src="img/c3.png" width="640"></p>

Press the clamp on both pins from the back. Press the hand on the wrist ball.

### C4  Arms on  (both sides)

**You need:** 2 x shoulder link, 2 x shoulder cap

<p align="center"><img src="img/c4.png" width="640"></p>

Press a shoulder link on the chest ball, then the arm on the link, then the cap from the outside.

## D  Lamp head and joint box, no electricity

### D1  Open one hole in the head

**You need:** 1 x lamp head

<p align="center"><img src="img/d1.png" width="640"></p>

Open **one** of the two rear holes from about 4 to 7 mm, by hand, with a drill bit or a round file. Take off every sharp edge inside and out: this edge touches the sleeve for years.

### D2  Neck socket

**You need:** 1 x head neck socket

<p align="center"><img src="img/d2.png" width="640"></p>

Push the stem into the slot under the head. It is a tight fit: press on a table, not in your palm. A user on the model's page printed this part at 98 % when it would not go in.

### D3  Joint box, dry

**You need:** 1 x joint box, 1 x joint box lid, 2 x 2-way lever connector

<p align="center"><img src="img/d3.png" width="640"></p>

Try the two empty connectors in their pockets and close the lid. If the lid does not sit flat, the connectors are bigger than we drew them [measure]: stop and change the box, do not force it.

### D4  Head, dry

**You need:** 1 x GU10 socket, 1 x GU10 LED, 7 W, 1 x ring

<p align="center"><img src="img/d4.png" width="640"></p>

Try the socket in its cradle, the bulb in the socket and the ring on the head. Nothing may be forced. Then take all three **out** again.

### D5  Box on the back

<p align="center"><img src="img/d5.png" width="640"></p>

Press the box's peg into the square hole. It should hold when you lift the figure by the box. If it does not, one long cable tie round box and chest holds it.

## E  The cord, before you touch the lamp

### E1  Check the meter  (nothing plugged in)

<p align="center"><img src="img/t-meter.png" width="640"></p>

Black lead in COM, red lead in the socket marked with the ohm sign. Dial on **continuity**. Tips apart: OL or 1, no sound. Tips together: a beep. No beep? Use the lowest ohm range instead: a few ohms means connected, OL means open. Do this before every round of tests.

### E2  Look at the cord  (nothing plugged in)

**You need:** 1 x cord with switch

<p align="center"><img src="img/part-cord.png" width="640"></p>

Compare the two blades. **Same width: do not use this cord.** Then look for the wire size printed on it (18 AWG or 0.75 mm2, or thicker), and for cuts, a loose switch or a cracked plug. On most flat cord the **ribbed or striped wire is neutral** and the smooth one is live. That is a custom, not a proof: the meter decides in E3.

<p align="center"><img src="img/plug.png" width="80%"></p>

### E3  Prove the cord with the meter  (nothing plugged in)

**You need:** 1 x cord with switch

<p align="center"><img src="img/part-cord.png" width="640"></p>

Strip 11 mm at the two bare ends and keep them apart. Do the five tests in the picture below. Then write **LIVE** on a flag of tape on the wire that beeps with the narrow blade.

<p align="center"><img src="img/t-cord.png" width="92%"></p>

> **Warning.** **If switching off silences the wide blade instead, the switch is in the neutral.** If both go silent, the switch breaks both wires: that is fine. If blade to blade beeps, the cord is shorted. In the first and the last case do not use the cord. In Colombia the narrow slot is the live one, but outlets do get wired backwards: an electrician, or a cheap outlet tester, tells you about yours.

## F  Wiring and tests

> **Warning.** The plug is **out of the wall**, on the table, where you can see it. The bulb is **out** of the socket until chapter G.

### F1  Leads through the head  (unplugged)

**You need:** 1 x GU10 socket, 1 x insulating sleeve

<p align="center"><img src="img/e2.png" width="640"></p>

Slide **both** socket leads into one piece of sleeve. Pass the sleeve through the 7 mm hole from inside, and seat the socket in its cradle. At least 5 mm of sleeve stays inside the head, so no lead touches the edge of the hole.

**How long is the sleeve?** The leads are 150 mm. In our pose the sleeve runs about 90 mm from hole to box. That leaves about 50 mm of lead for the box, which is just enough. Before you cut anything, set the pose, lay a string along the way, and turn the head to its limits. If the string goes tight, choose a pose with the head closer to the box. Do not lengthen a lead with a joint outside the box.

### F2  Strip and try one connector  (unplugged)

**You need:** 2 x 2-way lever connector

<p align="center"><img src="img/strip.png" width="640"></p>

Strip each socket lead 11 mm, or the length printed on your connector. Lever up, wire to the stop, lever down, then pull firmly. It must not move, and no copper may show.

### F3  Two joints in the box  (unplugged)

**You need:** 1 x joint box, 2 x 2-way lever connector, 2 x nylon cable tie

<p align="center"><img src="img/e3.png" width="640"></p>

Sleeve in through the top, cord in through the bottom. **LIVE cord wire and one socket lead** in one connector, **neutral cord wire and the other lead** in the second. A GU10 bulb works either way round, so either lead will do. Push the connectors into their pockets, then tie the sleeve and the cord to their bars with one nylon tie each.

> **Warning.** Pull each tie tight enough that the cord does not slide, but not so tight that it cuts into the insulation. Cut the tails flush. The leads inside the box hang in a loose loop: a pull on the outside must reach the tie, never the connector.

### F4  Prove the whole lamp with the meter  (unplugged, bulb out)

<p align="center"><img src="img/part-socket.png" width="640"></p>

Four tests, in the picture below, with the lid still open. Touch the contacts **inside** the socket's holes. Any other result means unplugged, open the connectors, and start again at F2.

<p align="center"><img src="img/t-lamp.png" width="100%"></p>

| If you find | It means | Do this |
| --- | --- | --- |
| Blade to blade beeps | short circuit: this is the BOOM, found for free | do not plug in; look for a stray strand |
| Narrow blade never beeps | loose wire, or the switch is off | switch on; redo the live joint |
| Wide blade falls silent when off | the switch is in the neutral | go back to E3; do not use this cord |
| The beep comes and goes when you move the cord | a bad joint or a broken wire | redo the joint; if it stays, replace the cord |

### F5  Close the box  (unplugged)

**You need:** 1 x joint box lid, 2 x nylon cable tie

<p align="center"><img src="img/e4.png" width="640"></p>

Tuck the leads in so the lid touches nothing. Lid on, one nylon tie in each groove. Now pull the cord, about as hard as lifting a full one-litre bottle: nothing may slide. Do the four tests of F4 again.

### F6  Set the cord's way out  (unplugged)

**You need:** 1 x ring, 1 x GU10 LED, 7 W

<p align="center"><img src="img/e5.png" width="640"></p>

Press the head on the neck and the box in the back. The cord hangs behind the legs, past no joint that could pinch it. Turn the head to both ends: the sleeve must stay slack. Only now push the bulb in, turn it until it stops, and twist the ring on. One last test, blade to blade with the switch on: it must **not** beep.

## G  First power

Do this only when every test in chapter F has passed. Do it in daylight, with another adult near, and know where the breaker for this outlet is.

### G1  Set the table  (strip switched off)

<p align="center"><img src="img/t-power.png" width="640"></p>

Lamp on a bare, hard table, with no paper, curtain or bedding near. Power strip switched **off**, plugged into a GFCI outlet if there is one (bathrooms and kitchens often have them: test and reset buttons). Lamp switch **on**. Plug the lamp into the strip. Dry hands, dry floor.

### G2  The first ten seconds  (nobody touches the lamp)

<p align="center"><img src="img/hero.png" width="640"></p>

Stand back and switch on **at the strip**. The lamp lights: look, listen and smell for ten seconds. Then switch off at the strip, unplug, and feel the box, the cord and the connectors through the box. They must be as cool as the room.

| What happens | What to do |
| --- | --- |
| Lights up, silent, no smell | go on to G3 |
| Nothing | strip off, **unplug**, then see the fault table |
| The breaker or the GFCI trips | unplug the lamp first. Do not switch the breaker on again with the lamp plugged in. Go back to F4 |
| Buzzing, crackling, smoke or a hot smell | strip off or breaker off, **do not touch the lamp**, then unplug. Do not try again: have an electrician look at it |
| Fire | cut the power at the breaker. **Never water on it.** Dry-powder or CO2 extinguisher if it is small; if not, leave and call 123 |
| Someone gets a shock | cut the power before you touch them, then call 123 |

### G3  The first hour, with you in the room

<p align="center"><img src="img/part-housing.png" width="640"></p>

Light on, pointing down as it will be used. After 10, 30 and 60 minutes: strip off, unplug, and measure the red shell near the ring and near the top. An infrared or kitchen probe thermometer works. Without one: if you cannot keep a finger on it for five seconds, it is too hot.

| Shell temperature after one hour | Meaning |
| --- | --- |
| below 50 C | good; check again after a warm afternoon |
| 50 to 60 C | too close: use a 3 or 4 W GU10 LED |
| above 60 C, or soft, or it smells | stop using it. Smaller LED, and vents in the head, before any new try |

**Why 60 C.** The limits are our own choice, with a margin. PETG softens at roughly 70 to 80 C (glass transition 77 to 81 C in two makers' data sheets [6]; ELEGOO's own was not found). PLA softens near 55 to 60 C, so if any head part is PLA, print it again in PETG. A comparable 7 W GU10 LED is allowed to reach **95 C** at its hottest body point [7], more than PETG can take. The bulb sits in a nearly closed printed cup, so **the head's real temperature is the biggest unknown in this lamp** [measure]. The maker of the lamp reports no heat trouble with an LED, printed in ASA, which resists more heat than PETG. Look on the bulb's box too: some LED bulbs say "not for totally enclosed fixtures".

## Using the lamp, and faults

| Do | Do not |
| --- | --- |
| Unplug before you change its pose or its bulb | Pose it by pulling the cord or the sleeve |
| Switch off when you leave the room, until it has run many hours | Cover the head, or point it at cloth from close by |
| Look at cord, sleeve and lid ties once a month | Use it in a bathroom, outdoors, or near a sink |
| Replace the bulb only with a GU10 **LED** of 7 W or less, 120 V | Fit a halogen, or a 12 V bulb |
| Keep it from small children: it looks like a toy | Use it on a dimmer before you have read the bulb's box |

**Will it stand?** By our weight estimate, the centre of mass falls between the feet in the pose on the cover, but the cord can still pull it over. If it tips, print a wide plastic base, or bend the knees more.

**Faults.** Unplug first, every time. Then take the bulb out and use the meter.

| Fault | Likely cause | Check |
| --- | --- | --- |
| Does not light | bulb not turned to its stop, lamp switch off, strip off | try the bulb in another lamp, then F4 |
| Flickers | loose bulb, loose joint, or a dimmer | seat the bulb; pull-test both joints |
| Glows faintly when off | the switch is in the neutral, or the outlet is wired backwards | E3; then an outlet tester |
| Trips the GFCI | current leaks: damp, or damaged insulation | do not use it; look at the sleeve and hole edges |
| Box or connector warm | bad joint | open it, strip fresh copper, new joint |
| Head droops | loose ball joint, or a soft head | if the head is hot, stop: see G3 |
| Sleeve or lead scraped | sharp hole edge, or a pose too tight | replace the socket and sleeve, smooth the hole |

> **Warning.** **Call an electrician** when the meter does not do what this guide says and you do not know why. When a breaker or GFCI trips twice. When something smelled, sparked or got warm. When the outlet is loose, warm or takes only two equal blades. When you want metal on the lamp. And before the first power-up, if you would simply like a second pair of eyes: it is ten minutes' work for them, with the lid open.

## Sources

| No. | What | Where |
| --- | --- | --- |
| 1 | RETIE, Resolution 40284 of 23 June 2026: Book 3, table 3.5.a (120 V: live black or phase colour, neutral white, earth bare or green) and title 9 (voltage levels); Book 2, 2.3.8.1 (narrow slot is live; single-phase plugs fit one way only) | minenergia.gov.co |
| 2 | DEWENWILS GU10 7 W, 120 V: shop listings. The maker's page did not open | lowes.com, item 5013366269 |
| 3 | DiCUNO GU10 socket: shop listings, read through search results only | docs/sources.md |
| 4 | WAGO 221-412 data sheet: 450 V, 32 A, strip 11 mm | wago.com |
| 5 | KCD11-101 rocker, ref. SWC-0020 | bigtronica.com |
| 6 | PETG data sheets, Ultimaker and Polymaker | docs/sources.md |
| 7 | Ledvance 7 W GU10: 95 C at the tc point | ledvance.com |

The figure: **Dummy 13 Version 1.0**, (c) 2024 Gabriel Rosiak (soozafone, Lucky 13 Toys), CC BY 4.0. The lamp: **Dummy 13 GU10 Lamp Remix** by SpaceKaseJase, CC BY-NC-SA 4.0, after **Dummy 13 Lamp mode** by Teseties. Parts are drawn here from those files, recoloured and posed by us. This guide and its pictures: CC BY-NC-SA 4.0. No endorsement by any of them is implied. The figure and lamp pictures come from ../pictures.sh and the owner's plate files; only the joint box comes from the STEP file named below.

## About this manual

The pictures are drawn from `hardware/cad/joint-box.step` by the scripts in [`tools/`](tools/); the text lives in `tools/content_a.py` and `tools/content_b.py` and `tools/content_c.py`. To rebuild everything after a CAD change, run `./build.sh` in this folder.
