# Dummy 13 Lamp: assembly manual

**Juan Manuel Young Hoyos** · [@Youngermaster](https://github.com/Youngermaster) · Project Olivaw

[The lamp](https://www.printables.com/model/1147982-dummy-13-gu10-lamp-remix) · [The figure](https://www.printables.com/model/981111-dummy-13-version-10) · [Project Olivaw](https://github.com/Project-Olivaw)

PDF version: [dummy-13-lamp-build-guide.pdf](dummy-13-lamp-build-guide.pdf)

<p align="center"><img src="img/hero.png" width="640"></p>

A desk lamp made of a Dummy 13 figure at 250 %, a GU10 spotlight head and a small printed box for the two mains joints. Written for a maker who prints well and has never wired anything to the wall. 57 printed pieces from the plates used here, 2 of ours, and one laptop power cord with its end cut off. Nothing has been wired or tested yet: every picture is a drawing, not a photograph.

## Read this first

> **Warning.** **Nothing in this guide has been wired, powered or tested yet.** It is a design with its sources. Wall voltage can kill and can start a fire. This guide lowers the risk; it does not remove it. If a check fails, or a step is not clear, stop and ask an electrician.

The electrical part is short: one laptop power cord with its end cut off, one ceramic socket, **two soldered joints**, each under two shrink tubes. You prove every connection with a multimeter **before** the plug goes near the wall. A short circuit shows up on the meter as a beep, with no bang.

| Rule | Why |
| --- | --- |
| 1. The plug is in your own hand, or in sight on the table, during all work | This cord has no switch: plugged in means live, up to the socket |
| 2. LED only, 7 W or less. Never a halogen | A halogen GU10 of 35 or 50 W would soften the printed head |
| 3. Every joint is wrapped, soldered, under two shrink tubes, and inside the closed box | No tape, no twist without solder, no copper in sight |
| 4. The power strip switches the light. To touch the lamp, **pull the plug** | A strip's switch may cut only one wire, and outlets do get wired backwards |
| 5. Cord and leads are tied down on both sides of the joints | A pull on the cord must not reach a joint |
| 6. No metal is added: no screws, no metal base, no metal ties | Metal that a fault can touch would need the earth wire connected |
| 7. Meter first, wall second | Every test in chapter F passes before chapter G |

<p align="center"><img src="img/map.png" width="54%"></p>

**Coloured** parts are the ones you add in that step, **pale** parts are already there, and a blue arrow shows the way a part goes on. Left and right are the figure's own. Black frame and red armour are our choice of colours.

## The circuit

<p align="center"><img src="img/circuit.png" width="96%"></p>

Current leaves by the live wire, passes the power strip's switch and the lamp, and returns by the neutral. A 7 W lamp at 120 V draws 7 / 120 = **0.06 A** (call it 0.1 A, because LED supplies draw a little more than their watts suggest). The lowest-rated part, the cord, is listed for 2.5 A. So the wire will not overheat from the lamp's own current: the dangers are a **short circuit**, a **touchable live part** and a **hot head**.

| Part | Rating found | Source |
| --- | --- | --- |
| Wall supply in Colombia | 120 V, 60 Hz, outlets type A and B | NTC 1340 levels adopted by RETIE [1] |
| DEWENWILS bulb | 7 W, 120 V, 500 lm | shop listings [2]; read the box |
| DiCUNO socket | 250 V, 300 W; silicone leads 0.75 mm2, 150 mm | shop listings [3] |
| Laptop cord PC003 | 2.5 A, 250 V, 1.5 m, three-pin plug; wire size not stated | Homecenter page [4]; check in E2 |
| Shrink tube, adhesive-lined | **your kit: look for 600 V**. Similar tubes: 600 V, 125 C | maker data sheets [5]; check in F2 |

The numbers in square brackets are listed on the last page. **[measure]** marks a number that nobody has checked on the real part yet.

## Which cord, and where is the switch

<p align="center"><img src="img/routes.png" width="96%"></p>

|  | Main: cut laptop cord | Other way: ready-made lamp cord |
| --- | --- | --- |
| Plug | two blades and a round earth pin: fits one way | two blades: only good if **one is wider** |
| Switch | none on the cord: use the strip's | on the cord, closed at the factory |
| Wires | three; earth is capped and not used | two |
| Joints you make | 2, soldered | 2, soldered |
| Choose it if | you have a three-hole outlet and a power strip | you want the switch in your hand |

**The honest drawback of the laptop cord** is that switch. You reach for the power strip each time, and while the strip is on, the cord and socket are live. So the rule is simple: strip off for dark, **plug out for hands**. A new bulb or a new pose means plug out. If you want a switch on the cord, buy the ready-made lamp cord: the page after F9 says how to test it.

**Do not add a switch to the laptop cord.** The inline switch sold at Homecenter (Halux 189445) is made for flat two-wire cord, not for this one. The small panel rocker is strong enough (3 A at 250 V), but its two bare blades would be live, and the figure has no closed place for them. Keep it for a battery project.

**The earth wire is not used, for this lamp as drawn.** Earth protects you when metal you can touch becomes live. Here the shell is plastic, the socket is ceramic with no earth terminal, and nothing metal can be touched with the bulb in place. So the earth wire is cut short, capped, and left in the box. It is there for later: if somebody adds a metal base, an electrician can connect it.

> **Warning.** **Never cut the round pin off, and never use a three-to-two adapter.** The pin is what makes the plug fit only one way, so live stays live. If your outlet has no round hole, use one that has.

## What to buy

| Buy | Look for | Seen on 23 December 2026 |
| --- | --- | --- |
| 1 laptop power cord, three-pin plug to cloverleaf (C5) | Halux PC003; **copper**, wire size printed on it; listed flat, 8 x 3 mm | Homecenter 3108432, 11,900 COP |
| 15 cm of insulating sleeve | silicone-coated fibreglass, 6 mm inside, 600 V, 200 C | electrical or motor-winding shop |
| 6 nylon cable ties | 2.5 mm wide, 20 cm long. Not metal | any hardware shop |
| Hot-air gun, if you have none | 120 C and more, better with a narrow nozzle. A borrowed one will do | any hardware shop |
| Multimeter, if you have none | **beeps on continuity** | Homecenter 656798, 47,900 COP; its title does not say it beeps |
| Power strip with a switch | three-hole outlets, breaker or fuse | you may own one |

> Already owned: GU10 sockets, GU10 LED bulbs, PETG, the printed plates, a soldering iron, solder, and a 5:1 adhesive-lined shrink tube kit. Two things to check: the solder must be **rosin-core, for electronics**, never plumber's solder or acid flux, which corrode the wire. The tube, its bag or its listing must say **600 V**. If it does not, do not use it here: buy tube that does.

**No soldering iron, or no hot-air gun?** Two 2-way lever connectors (WAGO 221-412 or a certified equal) replace the solder and the tubes. See the page after F9.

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

| <img src="img/part-lid.png" width="150"> | <img src="img/part-socket.png" width="150"> | <img src="img/part-bulb.png" width="150"> | <img src="img/part-cord.png" width="150"> |
| :---: | :---: | :---: | :---: |
| **1 x** joint box lid | **1 x** GU10 socket | **1 x** GU10 LED, 7 W | **1 x** laptop cord, end cut off |

| <img src="img/part-tube.png" width="150"> | <img src="img/part-sleeve.png" width="150"> | <img src="img/part-tie.png" width="150"> |
| :---: | :---: | :---: |
| **6 x** adhesive-lined shrink tube | **1 x** insulating sleeve | **4 x** nylon cable tie |


The **joint box** is ours and is not printed yet: PETG, 3 walls, standing on its cord-slot end, support only under the peg. Print **joint-box-peg-test** first: a small block with the same peg. If it does not press into the figure's back, change the peg size in hardware/cad/joint_box.py, not the figure. The box is drawn for the **flat** cord in the listing. If yours is round, up to 8 mm, print the two files that end in **round-cord**.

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

## E  The cord, before you touch the lamp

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

Tie a bag over the plug. Cut the cloverleaf end off, close to it. Cut its stump flush and throw it away. **From now on this is a cord with bare ends: plugged in, it can kill.**

Take the outer jacket off over 78 mm. Cut it lightly all round and bend it: it snaps without a cut in the wires below. If you nick a wire, cut back and start again. There are three wires inside. Usual colours are black, white and green, or brown, blue and green with yellow. **Do not trust colour alone.** Strip 5 mm from each for the test and spread them apart.

### E4  Name the three wires  (plug in your hand)

**You need:** 1 x laptop cord, end cut off

<p align="center"><img src="img/t-meter.png" width="640"></p>

Take the bag off for the test. Do the six tests in the picture below, in this order. Write **LIVE**, **NEUTRAL** and **EARTH** on flags of tape as each wire beeps. Then put the bag back on.

<p align="center"><img src="img/t-cord.png" width="92%"></p>

> **Warning.** **Three beeps, three silences.** One wire for each pin, and no pin joined to another. If a wire beeps with two pins, or a pin beeps with none, the cord is bad: do not use it. The picture shows the pins in a row, to keep the lines apart: the drawing in E2 shows the real places.

## F  Wiring and tests

> **Warning.** The plug is **in its bag, on the table**, where you can see it. The bulb is **out** of the socket until chapter G. The joint box is on another table until F7.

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

**Look:** solder has flowed into every turn, the metal is smooth, and no strand or spike stands up. **Pull:** firmly, by hand. Nothing moves. **Meter:** left blade to one socket contact beeps, right blade to the other beeps, all else is silent. A bad joint is cut out now, not covered.

### F5  Shrink two tubes, cap the earth  (unplugged)

**You need:** 6 x adhesive-lined shrink tube

<p align="center"><img src="img/f5.png" width="640"></p>

Let the joint cool. Centre the inner tube: at least **10 mm past the metal on each side**. Hot air from the middle to the ends, until a ring of glue shows. Let it cool, then the outer tube the same way. Earth: cut it flush, slide on a tube that passes the end by 10 mm, shrink, and pinch the tip shut with pliers while hot. Then a second one over it.

> **Warning.** **Shrink away from the head, the box and the cord's jacket.** Tubes of this kind need about 100 to 125 C; many hair dryers do not reach that evenly, and a lighter burns the tube and the wire. A tube that is split, scorched or pierced comes off, and the joint starts again. **Never one tube round both joints. Tape is not insulation here.**

**The tubes do not hold the lamp together.** Their glue grips poorly on the socket's silicone leads, and solder makes a stiff spot that breaks if it is bent again and again. So the two cable ties in F7 carry every pull, and the joints lie still in the box.

### F6  Prove the whole lamp with the meter  (unplugged, bulb out)

<p align="center"><img src="img/part-socket.png" width="640"></p>

Six tests, in the picture below. Touch the contacts **inside** the socket's holes. Do the last one on both contacts. Any other result: cut out the joint and start again at F2.

<p align="center"><img src="img/t-lamp.png" width="92%"></p>

| If you find | It means | Do this |
| --- | --- | --- |
| Blade to blade beeps | short circuit: this is the BOOM, found for free | do not plug in; look for a pierced tube or a stray strand |
| A blade beeps with neither contact | a loose or cold joint | cut it out, new joint |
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

Tuck the wires in so the lid touches nothing. Lid on, one nylon tie in each groove. Now pull the cord, about as hard as lifting a full one-litre bottle, then the sleeve, more gently: nothing may slide. Do the six tests of F6 again.

### F9  Set the cord's way out  (unplugged)

**You need:** 1 x ring, 1 x GU10 LED, 7 W

<p align="center"><img src="img/e5.png" width="640"></p>

Press the head on the neck and the box in the back. The cord hangs behind the legs, past no joint that could pinch it. Turn the head to both ends: the sleeve must stay slack. Only now push the bulb in, turn it until it stops, and twist the ring on. One last test, blade to blade: it must **not** beep.

## Two other ways

**A ready-made lamp cord with a switch, in place of the laptop cord.** One blade must be wider, or it goes back. The narrow blade is live. With the meter:

| Probes on | Switch on | Switch off |
| --- | --- | --- |
| Narrow blade and one wire: mark it LIVE | beep | silent |
| Wide blade and the other wire: mark it NEUTRAL | beep | beep |
| Blade to blade | silent | silent |

If switching off silences only the wide blade, the switch is in the neutral: do not use that cord. There is no earth wire to cap. In F6, use this table with the socket contacts in place of the wires. All else is the same.

**Without solder: lever connectors.** Use two 2-way connectors, WAGO 221-412 or a certified equal, 450 V. Strip 11 mm, or the length printed on them. Lever up, wire to the stop, lever down, pull. No copper outside. One goes in each side channel [measure the fit]. No tubes on these two joints: the connector is the insulation. The earth wire still gets its cap; with no hot air, give it a third connector of its own. Leads, ties and all meter tests stay the same.

## G  First power

Do this only when every test in chapter F has passed. Do it in daylight, with another adult near, and know where the breaker for this outlet is.

### G1  Set the table  (strip switched off)

<p align="center"><img src="img/t-power.png" width="640"></p>

Lamp on a bare, hard table, with no paper, curtain or bedding near. Power strip switched **off**, plugged into a GFCI outlet if there is one (bathrooms and kitchens often have them: test and reset buttons). Take the bag off the plug and plug the lamp into the strip. Dry hands, dry floor.

### G2  The first ten seconds  (nobody touches the lamp)

<p align="center"><img src="img/hero.png" width="640"></p>

Stand back and switch on **at the strip**. The lamp lights: look, listen and smell for ten seconds. Then switch off at the strip, unplug, and feel the box and the cord. They must be as cool as the room.

| What happens | What to do |
| --- | --- |
| Lights up, silent, no smell | go on to G3 |
| Nothing | strip off, **unplug**, then see the fault table |
| The breaker or the GFCI trips | unplug the lamp first. Do not switch the breaker on again with the lamp plugged in. Go back to F6 |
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
| **Pull the plug** before you change its pose or its bulb. Strip off is not enough | Pose it by pulling the cord or the sleeve |
| Switch off when you leave the room, until it has run many hours | Cover the head, or point it at cloth from close by |
| Look at cord, sleeve and lid ties once a month | Use it in a bathroom, outdoors, or near a sink |
| Replace the bulb only with a GU10 **LED** of 7 W or less, 120 V | Fit a halogen, or a 12 V bulb |
| Keep it from small children: it looks like a toy | Use it on a dimmer before you have read the bulb's box |

**Will it stand?** By our weight estimate, the centre of mass falls between the feet in the pose on the cover, but the cord can still pull it over. If it tips, print a wide plastic base, or bend the knees more.

**Faults.** Unplug first, every time. Then take the bulb out and use the meter.

| Fault | Likely cause | Check |
| --- | --- | --- |
| Does not light | bulb not turned to its stop, strip off | try the bulb in another lamp, then F6 |
| Flickers | loose bulb, bad joint, or a dimmer | seat the bulb; F6 while you move the cord |
| Glows faintly with the strip off | the strip cuts the neutral, or the outlet is wired backwards | outlet tester, or an electrician |
| Trips the GFCI | current leaks: damp, or damaged insulation | do not use it; look at the sleeve and hole edges |
| Box warm | bad joint | open it, cut the joint out, new joint |
| Head droops | loose ball joint, or a soft head | if the head is hot, stop: see G3 |
| Sleeve or lead scraped | sharp hole edge, or a pose too tight | replace the socket and sleeve, smooth the hole |

> **Warning.** **Call an electrician** when the meter does not do what this guide says and you do not know why. When a breaker or GFCI trips twice. When something smelled, sparked or got warm. When the outlet is loose, warm or has no round hole. When you want metal on the lamp. And before the first power-up, if you would simply like a second pair of eyes: it is ten minutes' work for them, with the lid open.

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

The figure: **Dummy 13 Version 1.0**, (c) 2024 Gabriel Rosiak (soozafone, Lucky 13 Toys), CC BY 4.0. The lamp: **Dummy 13 GU10 Lamp Remix** by SpaceKaseJase, CC BY-NC-SA 4.0, after **Dummy 13 Lamp mode** by Teseties. Parts are drawn here from those files, recoloured and posed by us. This guide and its pictures: CC BY-NC-SA 4.0. No endorsement by any of them is implied. The figure and lamp pictures come from ../pictures.sh and the owner's plate files; only the joint box comes from the STEP file named below.

## About this manual

The pictures are drawn from `hardware/cad/joint-box.step` by the scripts in [`tools/`](tools/); the text lives in `tools/content_a.py` and `tools/content_b.py` and `tools/content_c.py`. To rebuild everything after a CAD change, run `./build.sh` in this folder.
