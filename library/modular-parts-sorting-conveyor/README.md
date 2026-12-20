# Modular parts sorting conveyor

**Teaches:** making a conveyor parametric in its length without touching the drive. One bed section is patterned by `n_s`; an Exit Module carries everything downstream (idler, diverter, both chutes) and moves with the last section; the belt's length follows from the roller centres. Also shows:
- tracking a flat belt with crowned rollers, 3 mm of side room and an idler pushed by one screw per side, which both tensions and steers it;
- a clamp-on Sensor Gate whose range along the bed keeps clear of the joints' lugs, so it can sit anywhere, over a joint included;
- checking a servo paddle at five points across its swing, with the belt, the servo and every screw drawn in.

![preview](preview.png)

![exploded](exploded-preview.png)

| Before: 3 sections, gate in the middle, diverter parked | After: 4 sections, gate over the first joint, diverter fully across |
| --- | --- |
| ![before](sort-test/before.png) | ![after](sort-test/after.png) |

The sort-test images have the belt, the NEMA 17 and the HS-311 drawn in for context; they are bought parts, not bodies of this entry.

Status: `validated_cad` (builds, parameter walk and 64 frozen checks pass, every volume and box worked by hand, fit checked with reference bodies in 16 cases). Not printed yet. **The belt's tracking, grip and the sorting itself are untested.**

## Saved files

- `modular-parts-sorting-conveyor.json` and `build.json`: the native model and its build script, at 3 sections.
- `exploded-build.json`: the modules pulled apart along the belt, rollers, diverter and gate lifted out.
- `subassemblies/`: `drive`, `bed`, `exit`, `diverter` and `gate` as build scripts; every script carries the full parameter set.
- `sort-test/`: before (3 sections) and after (4 sections, gate moved, diverter across), with the belt, motor and servo drawn in.

## Layout

X runs along the belt in the direction of travel from the first section's upstream end; Y across, +Y to the right looking downstream; Z up from the bed's top face (the belt's underside). The table is 40 mm below. The Drive Module sits upstream of X 0, the sections fill X 0 to 150 `n_s`, and the Exit Module follows.

## Subassemblies

| Subassembly | Parts | Interface |
| --- | --- | --- |
| `drive` | Drive Module, Drive Roller | 8 mm shaft in two 608s; NEMA 17 on the motor plate through a 5 to 8 mm coupler; two inserts a side at its downstream end for Bed Section 1's lugs |
| `bed` | Bed Section 1 to `n_s` (all the same part) | Lugs at the upstream end onto the part before, inserts at the downstream end for the part after |
| `exit` | Exit Module, Idler Roller, Side Chute, End Chute | Lugs onto the last section; idler shaft in slots with a tension screw each side; chutes on inserts |
| `diverter` | Servo Bracket, Paddle | Bracket on the right fence over the exit deck; HS-311 hangs in it; Paddle on the spline |
| `gate` | Sensor Gate | Rests on both fence tops, clamped by two set screws; break-beam pair in its uprights |

## Parts

| Part | Body | Process | Notes |
| --- | --- | --- | --- |
| Drive Module | `Drive Module` | PETG, printed | Base, two 8 mm side plates with 608 seats, a box standing off the right plate for the coupler with the motor plate at its end |
| Drive Roller | `Drive Roller` | PETG, printed | 30 mm, crowned 0.5 mm (29 mm at the ends), 64 mm long, 8.05 mm bore, one insert for a set screw |
| Bed Section | `Bed Section 1` to `n_s` | PETG, printed | 150 mm long, 4 mm bed 66 mm wide between 8 mm walls that stand on the table and rise 6 mm above the bed as fences; lugs and inserts |
| Exit Module | `Exit Module` | PETG, printed | 90 mm deck; right wall with its fence, left wall flush with the deck so parts fall off; idler slots, tension bosses, inserts for the chutes and bracket |
| Idler Roller | `Idler Roller` | PETG, printed | As the Drive Roller, with a 608 seat in each end and a 10 mm bore between |
| Side Chute | `Side Chute` | PETG, printed | 74 mm wide floor falling 35 mm over 80 mm off the left edge, two side walls, a tab on the left wall |
| End Chute | `End Chute` | PETG, printed | A back stop past the idler and a floor falling 33 mm over 80 mm |
| Servo Bracket | `Servo Bracket` | PETG, printed | Foot on the right fence, a post, a 7 mm plate with the servo opening and four tab inserts |
| Paddle | `Paddle` | PETG, printed | 12 mm hub on the spline, 70 mm blade 3 mm thick and 28 mm tall |
| Sensor Gate | `Sensor Gate` | PETG, printed | Bridge 40 mm over the bed, uprights with the sensor pockets, tops on the fences, cheeks each side of each fence |
| Belt, NEMA 17, shafts | (reference only) | bought | Belt cut and joined to length; shafts cut to 96 and 92 mm |

## Location and retention (kept separate)

| Joint | Located by | Held by |
| --- | --- | --- |
| Section to section | The lugs against the next wall's outer face; the walls' ends butt | Two M3 x 8 per lug into inserts |
| Drive shaft | Two 608s in seats (0.1 mm gap, `brg_c`) | The roller's set screw; the coupler |
| Drive Roller | On the shaft, centred | M3 x 8 cup-point set screw in an insert |
| Idler shaft | Its ends in the walls' slots (0.2 mm, `sl_c`) | Belt tension pulls it upstream against one M3 x 16 per side |
| NEMA 17 | Its boss in the motor plate's 22.4 mm hole | Four M3 x 8 from inside the box |
| HS-311 | Its case in the plate's opening (0.25 mm, `sv_c`) | Four M3 x 8 through the tabs into inserts |
| Paddle | On the 24 tooth spline (0.05 mm, `spl_c`) | The servo's M3 horn screw from below, in a counterbore |
| Servo Bracket | Its foot on the right fence | Two M3 x 8 into the fence's inserts |
| Sensor Gate | Its tops on both fences, its cheeks either side (0.3 mm, `gate_c`) | Two M3 x 8 cup-point set screws against the fences' outer faces |
| Chutes | Side Chute's tab on the left wall; End Chute on the walls' ends | Two M3 x 8; two M3 x 16 |

## Sort test: what changes and what stays

Before: `n_s` 3, `g_pos` 0.5, `swing` 0. After: `n_s` 4, `g_pos` 0.25, `swing` 1.

**Changes:** one more Bed Section; the Exit Module, Idler Roller, both chutes, the Servo Bracket and the Paddle move 150 mm downstream; the belt is 300 mm longer; the Sensor Gate moves from X 225 to X 161, over the joint between sections 1 and 2.

**Stays the same:** the Drive Module and Drive Roller (same volume and box at 2, 3, 4 and 6 sections in the frozen checks); every Bed Section is the same part; the exit-end parts keep their shape and only move.

**Belt length:** the loop's mid line is 2 x (roller centres) + π x 31.5 mm. The idler's 8 mm of travel changes it by 16 mm, so a belt joined to within ±8 mm of the figure can be tensioned.

| Sections | Roller centres (mm) | Belt, idler mid-slot (mm) | Range by the tension screws (mm) |
| --- | --- | --- | --- |
| 2 | 445 | 989.0 | 981.0 to 997.0 |
| 3 | 595 | 1289.0 | 1281.0 to 1297.0 |
| 4 | 745 | 1589.0 | 1581.0 to 1597.0 |
| 6 | 1045 | 2189.0 | 2181.0 to 2197.0 |

**Tracking geometry:**
- Both rollers are crowned 0.5 mm in radius, from 30 mm at the middle to 29 mm at the ends, and the crowns sit at the bed's top face, so the belt runs flat from roller to bed.
- Both roller axes are square to the belt: the drive seats are in one part, and both idler slots are in the Exit Module. With the belt drawn in, it touches only the bed, the deck and the crowns. Every wall, fence and plate stays 3 mm from its edges (the drive plates included).
- The joints locate the sections by lugs on screws in 3.4 mm holes, so each joint can yaw by up to about 0.3 degrees. The idler can be steered against that: setting one tension screw 1 mm further than the other turns the idler by 0.65 degrees (the screws are 88 mm apart), and the slots allow up to 8 mm.
- The Sensor Gate's inner cheeks are 0.7 mm outside the belt's edges and 0.5 mm above it. A belt that wanders runs under them and doesn't catch.

**Clearance through the diverter's full swing:** with the belt, the servo and every screw drawn in, `inspect.interference` finds nothing at `swing` 0, 0.25, 0.5, 0.75 and 1, before and after.
- The blade is 1.5 mm over the belt, and the hub is 3 mm from the bracket's foot and from the fence.
- At 45 degrees the tip is 4.5 mm inside the belt's left edge.
- The Paddle turns in a flat layer from 3 to 31 mm over the bed. Inside its 70 mm reach, nothing else is in that layer: the right fence (6 mm tall) is 7.5 mm from the parked blade, and the bracket's plate starts 3 mm above it. So the five positions bound the whole sweep.

**Fit cases** (all with the belt, both shafts, four 608s, the coupler, the motor and its screws, the servo with its screws, the break-beam pair and every screw and set screw as reference bodies): before at five swing positions; after with the idler fully slack and fully tight at three swing positions each; the gate at 0, 0.5 and 1 on four sections; every parameter at its minimum (2 sections) and its maximum (6 sections). All are clean. As a control, a belt 4 mm thick (`bt` 4) clashes with the Paddle (198 mm³), so the check sees the belt.

## Parameters

| Name | Default | Range | Unit | Source |
| --- | --- | --- | --- | --- |
| `n_s` | 3 | 2 to 6 | | Sort test runs 3 and 4 |
| `g_pos` | 0.5 | 0 to 1 | | Gate checked at 0, 0.25, 0.5 and 1 |
| `swing` | 0 | 0 to 1 | | 0 parked, 1 at 45 degrees; checked at five points |
| `tens` | 0.5 | 0 to 1 | | Idler checked slack, middle and tight |
| `brg_c` | 0.1 | 0 to 0.2 | mm | From [fit-test-coupon](../fit-test-coupon/) |
| `sl_c`, `gate_c` | 0.2, 0.3 | 0.1 to 0.4, 0.2 to 0.5 | mm | From [fit-test-coupon](../fit-test-coupon/) |
| `spl_c`, `sv_c` | 0.05, 0.25 | 0 to 0.1, 0.15 to 0.4 | mm | As [servo-parallel-jaw-gripper](../servo-parallel-jaw-gripper/) |

## Print orientation

- **Drive Module, Bed Sections, Exit Module:** on the walls' bottoms. The bed or deck bridges 66 mm at the top, and the upstream lugs overhang 12 mm, so print them with support under both. The bed's top face, which the belt rubs on, prints as a top surface.
- **Rollers:** on an end face.
- **Chutes:** on a side wall's outer face.
- **Servo Bracket:** on the plate's top face. **Paddle:** on the hub's top face. **Sensor Gate:** on the bridge's top face.

## Assembly order

1. Heat-set the inserts: 4 in the Drive Module, 4 in each Bed Section, 8 in the Exit Module, 4 in the Servo Bracket, 2 in the Sensor Gate. Press the Drive Roller's insert down until it is just short of the bore, so the set screw reaches the shaft.
2. Drive: press 608s into both side plates. Slide the 96 mm shaft through the left bearing, the Drive Roller and the right bearing, centre the roller and tighten its set screw. Fit the coupler on the shaft's right end. Screw the NEMA 17 to the motor plate with four M3 x 8 from inside the box, its shaft into the coupler, and tighten the coupler.
3. Bed: screw Bed Section 1's lugs to the Drive Module, then each section to the one before.
4. Exit: press 608s into the Idler Roller. Hold it between the Exit Module's walls and slide the 92 mm shaft through one slot, the roller and the other slot. Screw the Exit Module's lugs to the last section.
5. Belt: thread the belt over the bed, round the idler, back under the bed and round the drive roller, and join it in place. The bed is joined to both walls, so an endless belt can't be slipped on.
6. Tension: turn an M3 x 16 into each tension boss until it touches the shaft, then turn both equally until the belt is taut. Run the belt and steer it by turning one screw more.
7. Diverter: drop the HS-311 into the Servo Bracket, output down, with four M3 x 8 through its tabs. Centre the servo at its parked position, then fit the Paddle on the spline along the right edge with the horn screw from below. Screw the bracket's foot to the right fence with two M3 x 8.
8. Chutes: screw the Side Chute to the left wall with two M3 x 8, and the End Chute to the walls' ends with two M3 x 16. The End Chute's screws need a short-arm hex key, because the chute's floor is in the way of a long one.
9. Gate: press the break-beam emitter into one upright's pocket and the receiver into the other, facing across. Lead the cables over the bridge. Set the gate on the fences where you want it and tighten both set screws.

To add a section: unscrew the Exit Module's lugs, screw the new section to the last one and the Exit Module to it, and fit a belt 300 mm longer. The Drive Module, the diverter and the chutes don't change.

## Hardware

| Part | Qty | Role |
| --- | --- | --- |
| `608-ball-bearing` | 4 | Two for the drive shaft, two in the Idler Roller |
| `8mm-linear-shaft` | 2 | Cut to 96 mm (drive) and 92 mm (idler) |
| `5-8-flex-coupler` | 1 | NEMA 17 to the drive shaft |
| `hitec-hs-311-servo` | 1 | Diverter |
| `adafruit-2167-ir-break-beam` | 1 pair | Sensor Gate (new to the inventory with this entry) |
| `m3x8-socket-head-screw` | 28 | 16 joint (4 more per section), 4 motor, 4 servo tab, 2 bracket foot, 2 Side Chute |
| `m3x16-socket-head-screw` | 4 | 2 tension, 2 End Chute |
| `m3x8-cup-point-set-screw` | 3 | Drive Roller, 2 Sensor Gate |
| `m3x5.7-heat-set-insert` | 31 | 16 joint (4 more per section), 2 tension, 2 End Chute, 2 Side Chute, 2 bracket, 4 servo tab, 1 roller, 2 gate |

Every joint is M3. The NEMA 17's holes and the HS-311's tab holes take M3. The other joints carry the belt's pull or a set screw's push, so they use M3 too, which keeps the build to one insert size. Plus, not in the inventory: the belt and the NEMA 17. The HS-311's horn screw comes with the servo.

## Checks

`python3 tools/check_entry.py --export library/modular-parts-sorting-conveyor` must pass with SolidCraft 0.67.1. It rebuilds the model, walks every parameter to both ends of its range and back with no failing feature and every sketch at 0 dof, and runs 64 frozen checks: every body at the defaults, the sort test's after state, the after state with the belt slack, every parameter at its maximum (6 sections) and at its minimum (2 sections). `inspect.interference` finds nothing between parts.

Every volume and bounding box is worked by hand in hand.py and matches the build. The Drive Roller's set-screw hole, which cuts through the crown into the bore, is integrated numerically.

| Part | Volume (mm³) | Box at 3 sections (mm) |
| --- | --- | --- |
| Drive Module | 63355.138 | x −51 to 0, y −41 to 78.5, z −40 to 10 |
| Drive Roller | 40351.436 | x −45 to −15, y −32 to 32, z −30 to −0.031 |
| Bed Section | 152600.007 | Section 1: x −12 to 150, y −45 to 45, z −40 to 6 |
| Exit Module | 115837.829 | x 438 to 582, y −49 to 49, z −40 to 6 |
| Idler Roller | 34450.386 | x 550 to 580, y −32 to 32, z −30 to 0 |
| Side Chute | 34724.366 | x 464 to 538, y −121 to −41, z −39 to 19 |
| End Chute | 44332.574 | x 582 to 671, y −41 to 41, z −39 to 17 |
| Servo Bracket | 10059.291 | x 453 to 495, y 5.6 to 62.4, z 6 to 41 |
| Paddle | 6231.783 | x 459 to 535, y 18 to 30, z 3 to 31 (parked) |
| Sensor Gate | 29966.471 | x 215 to 235, y −48.3 to 48.3, z −1 to 46 |

## Sources and assumptions

- 608 bearing, 8 mm shaft, 5 to 8 mm coupler ([Adafruit 1176](https://www.adafruit.com/product/1176): 18 mm across, 25 mm long), M3 screws, set screws and inserts from hardware/INVENTORY.md.
- NEMA 17: [Adafruit 324](https://www.adafruit.com/product/324): 42 mm square, M3 holes on a 31 mm square, 5 mm shaft 24 mm long. The 22 mm boss and 34 mm body length are assumed, as in [motorized-camera-slider](../motorized-camera-slider/).
- HS-311: [Hitec drawing](https://hitecrcd.com/search/product_home/HS-311): case 40 x 20 x 36.5 mm, tabs 2.5 mm thick with their underside 26.5 mm over the base, holes 10.2 mm across and 33.9 / 13.9 mm from the output axis, 6 mm spline 12 mm over the tab top. The 13.6 x 2 mm output boss and the M3 horn screw are as in [servo-parallel-jaw-gripper](../servo-parallel-jaw-gripper/).
- IR break beam: [Adafruit 2167](https://www.adafruit.com/product/2167): housings 20 x 10 x 8 mm, about 25 cm sensing distance (the gate's beam crosses 62 mm), 3.3 to 5.5 V, open collector output.
- **Assumed:** the belt (60 mm wide, 1.5 mm thick flat PVC, joined in place), the 0.5 mm crown, the 45 degree swing and every printed part's size are original.

## Known limits

- Parts up to 32.5 mm tall pass under the Servo Bracket's plate; the gate's bridge leaves 38.5 mm.
- The drive roller is bare plastic. It may slip under load; a rubber sleeve or tape on it would add grip.
- The tension screws hold by their threads in the inserts. Vibration may turn them back, so add thread locker or a nut once the belt is set.
- The bed's friction under the belt, the motor's torque for a long belt, the paddle's timing against the gate and the chutes' slopes are untested.
- Not print tested.
