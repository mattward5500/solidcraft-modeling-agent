# A3 desktop pen plotter

**Teaches:** making a machine parametric in one size while its interfaces stay put. The drawing width `Wd` sets the X extrusion, X rail, X belt and both cross beams, and moves the right-hand Y axis, the Right Carriage, the X idler parts and the right corner brackets as rigid copies. The left Y axis, both Y motor mounts, the X Motor Mount and every part of the pen head are built from the left side and the pen's axis, so they never change. Also shows:
- reusing a validated axis whole: each Y axis is [motorized-camera-slider](../motorized-camera-slider/)'s motor mount, idler mount, cap and carriage clamp, unchanged, and the X axis is the same slider turned over at the motor;
- building every moving or right-hand part at one reference pose (`Wd` = `w0`, pen at the paper's front left corner), setting its print face there, then moving it by parameter expressions;
- a pen lift sized by `asin`: the pen rests on the paper by its own weight, and a servo-driven pin under the holder's collar lifts it by `lift_h`;
- checking all four corners of travel at both ends of the width range, with the pen up and down.

![preview](preview.png)

![exploded](exploded-preview.png)

The exploded preview has the extrusions and rails drawn in for context. They are bought parts, not bodies of this entry.

| Before: `Wd` 300 mm | After: `Wd` 450 mm |
| --- | --- |
| ![Wd 300](width-test/Wd-300.png) | ![Wd 450](width-test/Wd-450.png) |

Seen from above at `pos_x` 1, with the extrusions, rails, blocks, motors, pulleys, 608s, belts, servo and pen drawn in from the fit check.

Status: `validated_cad` (builds, parameter walk and 133 frozen checks pass, every volume and box worked by hand, all four travel corners clear at 300, 420 and 450 mm with the pen up and down). Not printed yet. **Drawing accuracy, belt tension, gantry racking and pen pressure are untested.**

## Saved files

- `a3-desktop-pen-plotter.json` and `build.json`: the native model and its build script, at the defaults.
- `exploded-build.json`: the same build with the parts lifted off the frame and the extrusions and rails drawn in.
- `subassemblies/`: `frame`, `y-left`, `y-right`, `gantry-left`, `gantry-right` and `pen-head` as build scripts; every script carries the full parameter set.
- `width-test/`: the two width cases with the bought parts drawn in, as build scripts and pictures.

## Layout

World X runs along the drawing width, Y along its depth (+Y to the rear), Z up. The pen's axis at `pos_x` = `pos_y` = 0 is X = Y = 0, the paper's front left corner. Z = 0 is the top face of the Y extrusions; the table, and the paper on it, is at Z −61.75.

| Level | What sits there |
| --- | --- |
| Z −61.75 | Table and paper; the Y mounts' feet; the drag chain's lower run |
| Z −20 to 0 | The two Y extrusions and the two cross beams, with the corner brackets |
| Z 0 to 21 | Y rails, Y blocks, Left and Right Carriages |
| Z 21 to 41 | X extrusion on the carriages; X belt at Z 31 along its front face |
| Z 41 to 62 | X rail, X block, Pen Carriage plate |
| Z 23 to 37 | Pen Holder's collar, the Lift Arm and the servo, in front of the X belt |

## Subassemblies

| Subassembly | Parts | Interface |
| --- | --- | --- |
| `frame` | Four corner brackets, Chain Anchor | Brackets: one M3 x 8 into a slot nut on each leg, Y extrusion's inner face and cross beam's inner face. Anchor: two M3 x 8 up into the left Y extrusion's bottom slot; the drag chain's Fixed Mount on its wall |
| `y-left`, `y-right` | Motor Mount, Idler Mount, Idler Cap (each side) | As motorized-camera-slider: two M3 x 10 into slot nuts in the Y extrusion's bottom slot at each end; NEMA 17 under the plate; 608 between pedestal and cap |
| `gantry-left` | Left Carriage, X Motor Mount | Carriage on the left MGN12H block (four M3 x 8); X extrusion on it (two M3 x 10 up into slot nuts); X Motor Mount on four M3 x 8 into its inserts; X motor standing on the plate, shaft down; drag chain's Moving Mount on the chain wall |
| `gantry-right` | Right Carriage, X Idler Mount, X Idler Cap | Carriage on the right block; X extrusion's other end; X Idler Mount on two M3 x 8 into inserts; 608 under the cap |
| `pen-head` | Pen Carriage, Pen Holder, Lift Arm | Carriage on the X block (four M3 x 8); X belt in its clamp; Pen Holder sliding in the guide; HS-311 through the wall on four M3 x 8; Lift Arm on the spline |

## Parts

| Part | Body | Process | Notes |
| --- | --- | --- | --- |
| Y motor mounts | `Left Motor Mount`, `Right Motor Mount` | PETG, printed | motorized-camera-slider's motor mount, unchanged; the right one is its mirror image |
| Y idler mounts and caps | `Left Idler Mount`, `Right Idler Mount`, `Left Idler Cap`, `Right Idler Cap` | PETG, printed | motorized-camera-slider's idler end, unchanged; the right mount is a mirror image, the caps are identical |
| Corner brackets | four | PETG, printed | extrusion-corner-bracket's 25 mm L with 4 mm legs and two gussets, standing on edge in the frame's inside corners |
| Chain Anchor | `Chain Anchor` | PETG, printed | 90 x 30 x 4 mm arm under the left Y extrusion, 34 mm wall down to 0.5 mm over the table |
| Left Carriage | `Left Carriage` | PETG, printed | 8 mm plate on the Y block, a base under the X Motor Mount, a support under the X extrusion's end, the Y belt clamp |
| X Motor Mount | `X Motor Mount` | PETG, printed | 47 x 50 mm box, 3 mm walls open towards the belt, 4 mm motor plate on top, 4 mm base; its rear wall runs on outward as the chain wall |
| Right Carriage | `Right Carriage` | PETG, printed | The Left Carriage mirrored, with a base under the X Idler Mount |
| X Idler Mount and Cap | `X Idler Mount`, `X Idler Cap` | PETG, printed | motorized-camera-slider's idler pedestal, axle, pillars and cap on a 4 mm base; the cap is the Y caps' twin |
| Pen Carriage | `Pen Carriage` | PETG, printed | 60 x 117 mm plate, X belt clamp, 22 mm pen guide, two ribs and a 7 mm servo wall |
| Pen Holder | `Pen Holder` | PETG, printed | 26 x 8 mm collar, 14 mm tube 50 mm tall, 11 mm bore, a radial insert in the collar |
| Lift Arm | `Lift Arm` | PETG, printed | 12 mm hub on the servo spline, 20 mm arm, 5 mm pin 20.5 mm long under the collar |
| Three 2020 extrusions and two cross beams, three MGN12 rails and MGN12H blocks, three NEMA 17s (Adafruit 324), three GT2 20 tooth pulleys (Adafruit 1251), 6 mm GT2 belt, drag chain (printed from cable-drag-chain) | (reference only) | bought or printed elsewhere | Lengths below |

### Cut lengths

| Item | `Wd` 300 | `Wd` 420 | `Wd` 450 | Formula |
| --- | --- | --- | --- | --- |
| Y extrusions and Y rails (two of each) | 442.8 | 442.8 | 442.8 | `l_y` = 297 + 55 + 25.8 + 65 |
| X extrusion and X rail | 351.6 | 471.6 | 501.6 | `l_x` = `Wd` + 51.6 |
| Cross beams (two) | 389.6 | 509.6 | 539.6 | `l_c` = `Wd` + 89.6 |
| X belt loop on its pitch line | 850 | 1090 | 1150 | two strands between pulley and 608 plus half of each wrap |
| Y belt loop (two) | 1022 | 1022 | 1022 | the same |
| X rail screws | 14 | 19 | 20 | (`l_x` − 20) / 25 + 1, rounded down |

Cut each belt about 100 mm over its loop for folding into the clamp. The belt loops are worked from the geometry, not measured.

## Location and retention (kept separate)

| Joint | Located by | Held by |
| --- | --- | --- |
| Rails on extrusions | The top slot | M3 x 8 into slot nuts every 25 mm |
| Y mounts on Y extrusions | Their saddles under the bottom face, flush with each end | Two M3 x 10 each into slot nuts |
| Cross beams | The brackets' legs on the inner faces | One M3 x 8 per leg into a slot nut |
| Left and Right Carriages on the Y blocks | The blocks' four holes | Four M3 x 8 in counterbores |
| X extrusion on the carriages | Its bottom face on the carriages' supports; its ends 25.8 mm past the pen's travel | Two M3 x 10 per carriage up into slot nuts |
| X Motor Mount, X Idler Mount | Their bases on the carriages' tops | Four and two M3 x 8 into the carriages' inserts |
| Motors | Their 22 mm bosses in 22.4 mm holes | Four M3 x 8 into each motor's threads |
| 608 idlers | Printed axles, `axle_clear` | Between pedestal and cap, `bearing_gap` each side |
| Pen Carriage on the X block | The block's four holes | Four M3 x 8 in counterbores |
| Belts | Each carriage's clamp channel on its inner strand | Both ends folded in the channel and tied (not modelled) |
| HS-311 | Its case through the wall's opening, `sv_c` round it | Four M3 x 8 through its tabs into the wall's inserts |
| Lift Arm | Its socket on the spline, `spl_c` | The servo's horn screw in the counterbore |
| Pen Holder | Its tube in the guide, `guide_c` | Gravity: it rests on the pen, the pen on the paper |
| Pen | The holder's 11 mm bore | One M3 x 8 into the collar's insert, its tip on the pen |
| Drag chain | Its mounts' end faces on the anchor's wall and the chain wall | Two M3 x 8 each into the mounts' inserts |

## Width test: what moves and what stays fixed

`Wd` 300 mm before, 450 mm after (420 at the defaults), with the bought parts drawn in.

**Updates with `Wd`:** the X extrusion and rail (351.6 to 501.6 mm), the X belt (loop 850 to 1150 mm), both cross beams (389.6 to 539.6 mm) and the X rail's screw count (14 to 20).

**Moves without changing:** the right Y axis (Right Motor Mount, Right Idler Mount, Right Idler Cap), the Right Carriage, the X Idler Mount and Cap, and the two right corner brackets. Each keeps its volume, and its box moves by exactly `Wd` − 420 in X (frozen checks at 300, 420 and 450 mm).

**Stays fixed:** the left Y axis, the Left Carriage and the X Motor Mount (the X motor's interface), the two left corner brackets, the Chain Anchor, and the pen interface: Pen Carriage, Pen Holder and Lift Arm keep their volumes and boxes relative to the pen's axis. The Y extrusions, Y rails and Y belts don't change: the drawing depth is A3's 297 mm, fixed.

### All four corners of travel

Checked at `Wd` 300, 420 and 450 mm, with `pos_x` and `pos_y` each at 0 and 1 and the pen down and up: 24 cases. Reference bodies are added for the bought parts (above), the pen, the servo with its tab screws, the X motor's screw heads, and the drag chain's two mounts and runs as envelopes. `inspect.interference` finds nothing between any two parts or between a part and a bought part in any case. The nearest gaps, the same at every width:

| Corner | Closest approach |
| --- | --- |
| Front left (`pos_x` 0, `pos_y` 0) | Pen Carriage 2.8 mm from the X Motor Mount and 3.8 from the X motor; 5 mm from the Left Carriage; pen 5 mm behind the front cross beam; servo 12 mm over it |
| Front right (1, 0) | Pen Carriage rib 1.2 mm over the X Idler Cap, 4.85 from the 608, 5 from the Right Carriage |
| Rear left (0, 1) and rear right (1, 1) | Left and Right Carriages 5.39 mm from their Y motor mounts; pen 20.8 mm in front of the rear cross beam |
| Every corner | Pen Carriage 5 mm from the X belt's outer strand, Pen Holder 4 to 11.7 mm from it; pen 15.7 mm from the front left bracket and 39.8 from the Y extrusions; drag chain 9.99 mm from the left idler mount and 12.3 from the Y belt |

With the pen lifted (`pen_up` 1) the Lift Arm's pin bears on the collar (contact, by design); down, the pin is 2 mm under it and the pen rests on the paper.

**Control:** a belt 0.3 mm thicker each side clashes with all three clamps (36 mm³ each), so the check catches a belt that doesn't fit its channel.

## Pen lift

The servo's axis is 9.5 mm to the left of the pen's axis, at Z 21.97. At `a_d` = −10° the Lift Arm's pin is 2 mm under the collar and the pen rests on the paper. The arm turns up to `a_u` = asin((`z_cd` + `lift_h` − `pin_d`/2 − `z_ax`) / `r_a`) = 13.08°, a 23.1° swing, and lifts the holder 6 mm; the collar then sits 2 mm under the guide. The pin's centre stays 10.2 to 10.5 mm from the pen's axis, so it stays under the collar (13 mm) and clear of the tube (7 mm).

## Parameters

| Name | Default | Range | Unit | Source |
| --- | --- | --- | --- | --- |
| `Wd` | 420 | 300 to 450 | mm | A3 long side (ISO 216); the width test |
| `pos_x`, `pos_y` | 0.5, 0.5 | 0 to 1 | | Pen position; corners at 0 and 1 |
| `pen_up` | 0 | 0 to 1 | | 0 down, 1 lifted 6 mm |
| `belt_clear` | 0.2 | 0.1 to 0.4 | mm | From [fit-test-coupon](../fit-test-coupon/), as motorized-camera-slider |
| `guide_c` | 0.3 | 0.2 to 0.5 | mm | fit-test-coupon sliding fit |
| `bearing_gap`, `axle_clear` | 0.3, 0.05 | 0.2 to 0.5, 0 to 0.15 | mm | As motorized-camera-slider |
| `spl_c`, `sv_c` | 0.05, 0.25 | 0 to 0.1, 0.15 to 0.4 | mm | As servo-parallel-jaw-gripper |
| `cb_depth` | 3.3 | 3.3 to 4 | mm | As motorized-camera-slider |

Fixed constants and derived values are listed with their sources in the build script.

## Print orientation

- **Y motor and idler mounts:** on their feet, as motorized-camera-slider. **Caps:** on their top faces.
- **Corner brackets:** on the leg that lies against the Y extrusion; the other leg and both gussets stand up.
- **Chain Anchor:** upside down, on the arm's top face; the wall stands up.
- **Left and Right Carriages:** upside down, on their top faces; the belt clamps stand up.
- **X Motor Mount:** on its rear face (the chain wall's face); base, walls and motor plate stand up. The motor holes print as horizontal holes.
- **X Idler Mount:** on its base; the axle prints vertical.
- **Pen Carriage:** upside down, on the plate's top face; guide, ribs, wall and clamp stand up.
- **Pen Holder:** on the collar.
- **Lift Arm:** on the hub's spline face; the pin stands up.

## Assembly order

1. Heat-set the inserts: two in each idler cap's pillars (Y and X), four in the Left Carriage, two in the Right Carriage, four in the Pen Carriage's servo wall, one in the Pen Holder's collar.
2. Screw the MGN12 rails to the Y extrusions' and X extrusion's top slots, M3 x 8 into slot nuts every 25 mm, the blocks on them.
3. Build each Y axis as motorized-camera-slider: motor on the motor mount with its pulley, mount on the rear end; 608 on the idler axle, cap on, idler mount on the front end. The mounts' feet are the plotter's feet.
4. Join the cross beams between the Y extrusions' inner faces with the four corner brackets, 5 mm behind the idler mounts and in front of the motor mounts.
5. Screw the Chain Anchor under the left Y extrusion at mid travel, and the drag chain's Fixed Mount to its wall.
6. Screw the Left and Right Carriages to the Y blocks.
7. Lay the X extrusion on the carriages' supports and screw it down from below, two M3 x 10 each side.
8. Screw the X motor to the X Motor Mount's plate from inside the box (shaft down, pulley hub up), then the mount to the Left Carriage. Screw the drag chain's Moving Mount to the chain wall.
9. Put the 608 on the X Idler Mount's axle, fit its cap, and screw the mount to the Right Carriage.
10. Screw the Pen Carriage to the X block. Fit the HS-311 through the wall and screw its tabs on; press the Lift Arm onto the spline with the arm level, then turn it to −10° and fit the horn screw.
11. Push the Pen Holder's tube up through the guide from below, put the pen in from the top until its tip touches the paper, and tighten the collar screw.
12. Run each belt from its carriage's clamp round the pulley and the 608 and back; fold both ends into the clamp channel and tie them. Square the gantry by setting both Y carriages to the same distance from their rear mounts before tightening the second Y belt.
13. Run the motor and servo leads in the drag chain from the anchor to the X Motor Mount; take the servo lead from there to the Pen Carriage in a loose loop.

## Hardware

| Part | Qty | Role |
| --- | --- | --- |
| `m3x8-socket-head-screw` | 108 | 53 rail screws at `Wd` 420 (17 per Y rail, 19 on the X rail), 12 carriage, 12 motor, 6 idler cap, 8 bracket, 4 Chain Anchor, 2 chain wall, 4 X Motor Mount base, 2 X Idler Mount base, 4 servo tab, 1 pen clamp |
| `m3x10-socket-head-screw` | 12 | Eight Y mount slot screws, four X extrusion screws |
| `m3-slot-nut-2020` | 75 | 53 under the rails, 8 under the Y mounts, 8 for the brackets, 2 for the Chain Anchor, 4 in the X extrusion |
| `m3x5.7-heat-set-insert` | 17 | See assembly step 1 |
| `608-ball-bearing` | 3 | Idlers |
| `hitec-hs-311-servo` | 1 | Pen lift |

Every joint is M3: the NEMA 17s' threads, the MGN12H blocks' holes, the 2020 slot nuts and the HS-311's 4.5 mm tab holes set it, so no joint here is a place for M2 or M2.5. Plus, not in the inventory: the extrusions, rails and blocks, three NEMA 17s and GT2 20 tooth pulleys, about 3.5 m of 6 mm GT2 belt, the drag chain (about 13 links at pitch 25 from cable-drag-chain), the servo's horn screw (supplied with it) and a pen.

## Checks

`python3 tools/check_entry.py --export library/a3-desktop-pen-plotter`: **PASS** with SolidCraft 0.67.1 on 2026-12-20. The build rebuilds, every parameter was walked to both ends of its range and back with no failing feature and every sketch at 0 dof, and 133 frozen checks pass: the 19 parts at the defaults, at `Wd` 300 and 450, at the front left and rear right corners with the pen lifted, with every parameter at its maximum (front right corner) and at its minimum (rear left corner). `inspect.interference` finds nothing between parts at the defaults.

Every volume and bounding box is worked by hand (hand.py) and matches the build.

| Part | Defaults (mm³) | Box at the defaults (mm) |
| --- | --- | --- |
| Left Motor Mount, Right Motor Mount | 34312.524 | x −100.166 to −42.8 (right: 462.8 to 520.166), y 347.8 to 427.8, z −61.75 to −20 |
| Left Idler Mount, Right Idler Mount | 39373.161 | x −97.8 to −42.8 (462.8 to 517.8), y −106 to −35, z −61.75 to −4.7 |
| Left Idler Cap, Right Idler Cap, X Idler Cap | 2818.813 | |
| Corner brackets | 4930.366 | 25 x 25 x 20 |
| Chain Anchor | 15720.733 | x −136.8 to −46.8, y 203.134 to 233.134, z −61.25 to −20 |
| Left Carriage | 40791.896 | x −79.8 to 4.2, y 156.134 to 233.5, z −15 to 21 |
| X Motor Mount | 26933.103 | x −136.8 to −32.8, y 156.134 to 206.134, z 21 to 55.25 |
| Right Carriage | 38784.283 | x 415.8 to 494.8, y 160.5 to 233.5, z −15 to 21 |
| X Idler Mount | 8710.310 | x 446.8 to 494.8, y 160.5 to 192.5, z 21 to 36.3 |
| Pen Carriage | 85460.725 | x 180 to 240, y 106.5 to 223.5, z 7.973 to 62 |
| Pen Holder | 5866.247 | x 197 to 223, y 135.5 to 161.5, z 23 to 73 |
| Lift Arm | 2223.515 | x 194.5 to 223.353, y 126 to 154.5, z 14.127 to 27.973 |

## Sources and assumptions

- Axes: [motorized-camera-slider](../motorized-camera-slider/), with its HIWIN MGN12H and MGN12 figures (H 13, H1 3, W 27, B 20, C 20, L 47.6; rail 12 x 8, 25 mm pitch, 10 mm end distance) and its assumptions; the belt-path reasoning from [gt2-belt-pulley-tensioner](../gt2-belt-pulley-tensioner/).
- NEMA 17: [Adafruit 324](https://www.adafruit.com/product/324), 42 mm square, M3 on a 31 mm square, 5 x 24 mm shaft. GT2 20 tooth pulley: [Adafruit 1251](https://www.adafruit.com/product/1251), 16 mm outer edge, 16 mm long, 5 mm bore, 6 mm belt.
- GT2 belt: 2 mm pitch, 6 mm wide, 1.38 mm thick, from the naylamp GT2 sheet as gt2-belt-pulley-tensioner; [ServoCity 6 mm GT2 belt, 5 m](https://www.servocity.com/2mm-pitch-gt2-timing-belt-6mm-width-5-meter-cut-length/).
- 2020 extrusion: [MISUMI HFS5-2020, 5 series, 6 mm slot](https://cz.misumi-ec.com/vona2/detail/110302684010); slot, slot nut and screw-length rules from [extrusion-corner-bracket](../extrusion-corner-bracket/); the M3 slot nut from hardware/INVENTORY.md.
- HS-311: [Hitec's product page](https://hitecrcd.com/search/product_home/HS-311), as [servo-parallel-jaw-gripper](../servo-parallel-jaw-gripper/): case 40 x 20 x 36.5 mm; tabs 2.5 mm thick, their underside 26.5 mm over the base; 4.5 mm holes 10.2 mm apart, 33.9 and 13.9 mm from the output axis; spline top 12 mm over the tab top; 6 mm, 24 tooth spline.
- Drag chain: [cable-drag-chain](../cable-drag-chain/) at `cw` 20, pitch 25, `bend_r` 50: 30 mm wide, 17 mm high, mounts' inserts 8.8 and 11.5 mm either side, 24 mm from pivot to end face.
- Paper: ISO 216 A3, 420 x 297 mm.
- **Assumed:** a 34 mm motor body with a 22 mm boss and the pulley's tooth band 11.25 mm from its hub end (as motorized-camera-slider); a 10 mm pen 140 mm long; the servo's output boss 13.6 mm across and 2 mm tall (scaled, as servo-parallel-jaw-gripper). The frame's 5 mm end clearances, the 8 mm X motor gap, the pen's 55 mm offset in front of the X extrusion, the corner brackets' placement and the Chain Anchor are original.
- Published plotters were used only for which parts such a machine has. No geometry or files were taken from any of them.

## Known limits

- Two independent Y motors: the gantry must be squared at assembly and the firmware must drive both together; a skipped step racks it.
- No belt tensioners: tension each belt by sliding its idler mount along the slot before tightening it, as motorized-camera-slider.
- Pen pressure is the Pen Holder's and pen's weight only, an estimated 15 to 20 g; a heavy pen or rough paper may need a spring, which is not modelled.
- The servo lead runs loose from the X Motor Mount to the Pen Carriage; only the Y run is in the drag chain.
- The drag chain's sag and the gantry's stiffness, belt stretch, backlash and drawing accuracy are not checked. Not print tested.
- The X Motor Mount prints on its side, so its motor holes are horizontal holes; ream the 22.4 mm boss hole if it prints small.
