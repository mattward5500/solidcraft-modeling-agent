# Four axis desktop robot arm

**Teaches:** building an assembly from whole library entries without copying them. Four entries are brought in with `importer.py`, which prefixes every parameter, sketch, feature and body they define, so each keeps working from its own parameters and one entry can appear twice. Each is then placed by a fixed move, and the four joints are moves driven by angle parameters. Also shows:
- joints applied distal first, each about its axis at the zero pose, so every joint carries everything beyond it;
- gear trains that stay in mesh in every pose: each planet spins about its pin and orbits with the carrier, each sun turns by 1 + z_r/z_s, and the worm turns 40 times as far as the platter;
- reach poses checked with envelopes for the three motors and two servos riding in their joint groups, a table under the base, and a clearance check across every pair of joint groups. **Strength, backlash and the motion itself are untested.**

![preview](preview.png)

![exploded](exploded-preview.png)

| Home | Reach | Pick | Fold |
| --- | --- | --- | --- |
| ![home](poses/home.png) | ![reach](poses/reach.png) | ![pick](poses/pick.png) | ![fold](poses/fold.png) |

Home: every joint at 0. Reach: J1 -90, J2 45, J3 -60, J4 90. Pick: J2 45, J3 22, the jaws 1.25 mm over the table. Fold: J2 -30, J3 60, J4 -90.

Status: `validated_cad` (builds, joint walk and 32 frozen checks pass, every arm part's volume and box worked by hand and matched at five poses, the meshes checked at three poses, 44 reach poses checked for clashes). Not printed yet. **Strength, stiffness, backlash at every joint, holding torque and repeatability are untested.**

## The joints

| Joint | Parameter | Range | Drive | Ratio to the motor |
| --- | --- | --- | --- | --- |
| J1, base yaw | `j1` | -90 to 90° | NEMA 17 on the worm drive turntable | 40:1 (worm, single start) |
| J2, shoulder | `j2` | -30 to 45° from vertical, positive forward | NEMA 17 on the shoulder gearbox | 4.33:1 (planetary, `sg_z_s` 18) |
| J3, elbow | `j3` | -60 to 60° from horizontal, positive down | NEMA 17 on the elbow gearbox, riding on the upper arm, through the GT2 belt | 8.67:1 (planetary 4.33 x belt 20:40) |
| J4, wrist roll | `j4` | -90 to 90° | Hitec HS-311 | Direct |

The elbow gearbox rides on the upper arm, so J2 alone does not turn the elbow: the forearm keeps its angle to the upper arm. Each module's own parameters stay live under its prefix (`tt_`, `sg_`, `eg_`, `ua_`, `gr_`): changing `sg_z_s` changes the shoulder's gears and the joint moves turn them by the new ratio.

## Saved files

- `four-axis-desktop-robot-arm.json` and `build.json`: the native model and its build script, at the home pose.
- `exploded-build.json`: the same build with the subassemblies moved apart.
- `generate.py` and `importer.py`: write the three scripts from the four entries' own build scripts. Edit these, not the scripts.
- `subassemblies/`: `base`, `shoulder`, `upper-arm`, `elbow`, `forearm`, `gripper` and `covers` as build scripts at the home pose; every script carries the full parameter set, and each builds on its own.
- `poses/`: the four poses above.

## Subassemblies

| Subassembly | Parts | Interface |
| --- | --- | --- |
| `base` | worm-drive-turntable (`Turntable ...`), with four screw holes added to the platter | The platter carries the Shoulder Tower |
| `shoulder` | nema17-planetary-gearbox (`Shoulder ...`), four inserts added in its motor face; Shoulder Tower, two Cable Clips, Shoulder Hub | Tower on the platter (four M3 x 10); gearbox on the tower; hub on the output stub and on the upper arm's back plate |
| `upper-arm` | gt2-belt-pulley-tensioner (`Upper Arm ...`) at C 84.5 mm, with four hub inserts and two cover inserts in its back plate and two in its front plate | Drive axis on the shoulder axis, driven axis at the elbow, 84.5 mm above |
| `elbow` | nema17-planetary-gearbox (`Elbow ...`), four inserts added in its motor face; Elbow Mount, Elbow Coupler | Mount on the front plate (two M3 x 8); gearbox on the mount; coupler from its stub to the 20T shaft |
| `forearm` | Forearm, Forearm Duct | Forearm on the 40T shaft's D end; wrist servo through its window |
| `gripper` | servo-parallel-jaw-gripper (`Gripper ...`), its wrist holes opened to inserts; Wrist Bracket | Bracket on the wrist servo's spline; palm on its ears (two M3 x 8) |
| `covers` | Upper Arm Cover | On the back plate's edge (two M3 x 8) |

## Parts

The modules' parts are as their own entries. The arm adds these:

| Part | Body | Process | Notes |
| --- | --- | --- | --- |
| Shoulder Tower | `Shoulder Tower` | PETG, printed | 90 x 54 mm flange, 80 x 6 mm upright plate to 40 mm above the shoulder axis, 43 mm motor window, two gussets |
| Cable Clips | `Cable Clip 1`, `Cable Clip 2` | PETG, printed | 17 x 8 x 6 mm bridges over a 6 x 4 mm channel |
| Shoulder Hub | `Shoulder Hub` | PETG, printed | 40 mm across, 11 mm long, 8 mm D bore |
| Elbow Coupler | `Elbow Coupler` | PETG, printed | 16 mm across, 23.5 mm long, two 8 mm D bores at right angles |
| Elbow Mount | `Elbow Mount` | PETG, printed | 80 x 84 x 6 mm plate with the motor window, a 58.5 mm beam and a foot on the front plate |
| Forearm | `Forearm` | PETG, printed | Hub and 100 mm bar, 11.5 mm thick, wrist servo plate 32 x 74 x 6.5 mm |
| Forearm Duct | `Forearm Duct` | PETG, printed | 61 mm channel, 1.5 mm walls, two screw bosses |
| Wrist Bracket | `Wrist Bracket` | PETG, printed | 104 x 20 x 6 mm back plate, 11 mm spline hub, two ears |
| Upper Arm Cover | `Upper Arm Cover` | PETG, printed | 115 mm channel over the belt's open edge with a 2 x 5 mm cable groove |

Plus the modules' 45 parts: 55 bodies in all.

## Location and retention (kept separate)

| Joint | Located by | Held by |
| --- | --- | --- |
| Shoulder Tower on the platter | Its flange on the platter's top, four screw holes | Four M3 x 10 up through the platter into the flange's inserts |
| Shoulder gearbox on the tower | Its motor face on the plate, the motor through the window | Four M3 x 10 through the plate into inserts in the housing's motor face |
| Shoulder Hub | Its D bore on the output stub (0.05 mm gap, press fit); its face on the back plate | Four M3 x 10 into the back plate's inserts |
| Elbow Mount | Its foot on the front plate's outer face | Two M3 x 8 into the front plate's inserts |
| Elbow gearbox | Its motor face on the mount plate | Four M3 x 10 into inserts in its motor face |
| Elbow Coupler | Its D bores on the gearbox stub and the 20T shaft, flats at right angles | Press fits |
| Forearm | Its D bore on the 40T shaft's front end | Press fit |
| Wrist servo | Its case through the window (0.25 mm each side), its tabs on the plate | Four M3 x 8 into the plate's inserts |
| Wrist Bracket | Its 6.1 mm socket on the spline | The servo's horn screw through the counterbored hole |
| Gripper | Its palm on the bracket's ears | Two M3 x 8 up through the ears into the palm's inserts |
| Cover, duct, clips | Their faces on the plate edge, the bar face and the tower plate | M3 x 8, M3 x 10 and M3 x 6 into inserts |

## Pose test: what moves and what stays

`j1` to `j4` change no part's shape: every arm part keeps its volume at every pose, and only where the parts sit changes. A clearance check (1 mm) ran across every pair of joint groups (base, platter and shoulder, upper arm, forearm, wrist and gripper), with envelopes for the turntable, shoulder and elbow motors (42.3 mm square, 48 mm long), the wrist servo (case, tabs and output boss), the gripper servo, and an 800 mm table under the base.

- **Each joint alone** at both ends of its range, the others at zero: clear.
- **The grid** of J1 0 and 90, J2 -30, 0 and 45, J3 -60, 0 and 60, J4 0 and 90 (36 poses): 28 clear. The 8 others all have J3 at 60 with J2 at 45 or J4 at 90, and put the gripper into the platter, the base or the table. No arm part touches another arm part in any pose.
- **J4 at -90** in four more poses: the same result as at 90.
- **Pick:** J2 45 and J3 22 puts the jaws 1.25 mm over the table, about 185 mm out from the turntable's axis.

So the joint ranges are each clear on their own, and the controller should keep J3 under about 22° whenever J2 is at 45°, and keep the gripper flat (J4 near 0) with J3 past 45°. Moving parts sit 0.5 mm apart at their closest: forearm to front plate and to the cover, Shoulder Hub to the output cover 1 mm.

The gear meshes were checked at the home pose and two mixed poses (J1 37, J2 23, J3 -41, J4 13 and J1 -71, J2 -17, J3 52): the planets sit 0.092 to 0.097 mm from their suns and rings and the worm 0.093 to 0.095 mm from its wheel, as in their own entries, with no overlap.

## Parameters

| Name | Default | Range | Unit | Source |
| --- | --- | --- | --- | --- |
| `j1` | 0 | -90 to 90 | deg | Range chosen to keep the cable run from the base to the tower to a half turn either way; every angle is clear of the base |
| `j2` | 0 | -30 to 45 | deg | Reach-pose checks: clear across the range with the other joints at zero and at the grid's corners listed in the README |
| `j3` | 0 | -60 to 60 | deg | Reach-pose checks: the Elbow Mount's foot clears the forearm to 66 deg down; 60 deg leaves margin |
| `j4` | 0 | -90 to 90 | deg | HS-311 travel: Hitec gives 40 deg each side for a 400 us pulse change, ServoCity 202 deg maximum; 90 deg each side needs the wider pulse range |

The modules' parameters are their entries', under their prefixes; the upper arm's `ua_C` is set to 84.5 mm and `ua_slack` to 2.52 mm for the 232 mm belt.

## Print orientation

- **Modules:** as their own entries.
- **Shoulder Tower:** flange down. The gussets and plate stand on it.
- **Cable Clips:** on their outer face, the channel up.
- **Shoulder Hub:** on its back face. **Elbow Coupler:** on its shaft end.
- **Elbow Mount:** on the plate's motor-side face, the beam and foot standing up.
- **Forearm:** on its upper-arm face, the bar and servo plate flat.
- **Forearm Duct:** on its back, the channel up. **Wrist Bracket:** on its ears' top face. **Upper Arm Cover:** on its outer face.

## Assembly sequence

1. Build the four modules as their entries say, with the extra inserts: four in each gearbox housing's motor face, four and two in the upper arm's back plate (hub face and edge), two in its front plate, two in the gripper palm's wrist holes from below.
2. Heat-set the arm's inserts: four in the tower's flange, two short ones in the tower plate (clips), four in the forearm's servo plate and two in its bar (duct).
3. Screw the tower to the platter from below (four M3 x 10), then the shoulder gearbox, motor through the window, to the tower (four M3 x 10). Clip the cables (two M3 x 6).
4. Press the Shoulder Hub onto the shoulder stub, flat to flat, and screw the upper arm's back plate to it (four M3 x 10).
5. Screw the Elbow Mount to the front plate (two M3 x 8), the elbow gearbox to the mount (four M3 x 10), and press the Elbow Coupler onto its stub and the 20T shaft.
6. Press the Forearm onto the 40T shaft, flat up. Fit the wrist servo through the window and screw its tabs (four M3 x 8), then the duct (two M3 x 10).
7. Centre the wrist servo, press the Wrist Bracket onto its spline and fit the horn screw. Screw the gripper's palm to the ears (two M3 x 8).
8. Screw the cover onto the back plate's edge (two M3 x 8), with the elbow and wrist cables in its groove.

## Hardware

| Part | Qty | Role |
| --- | --- | --- |
| `608-ball-bearing` | 10 | Three in the turntable, one in each gearbox's cover, five in the upper arm |
| `623-ball-bearing` | 3 | Turntable rollers |
| `m3x16-socket-head-screw` | 7 | Turntable: four block caps, three roller axles |
| `m3x8-socket-head-screw` | 26 | Arm: two Elbow Mount foot, two Upper Arm Cover, four wrist servo tabs, two gripper palm to Wrist Bracket; the rest as each module's entry |
| `m3x5.7-heat-set-insert` | 58 | Arm: four tower flange, four in each gearbox housing's motor face, four back plate (hub) and two in its edge (cover), two front plate, four Forearm (servo) and two (duct), two gripper palm; the rest as each module's entry |
| `m3x6-socket-head-screw` | 10 | Arm: two Cable Clips; the rest as each module's entry |
| `m3x10-socket-head-screw` | 33 | Arm: four tower to platter, four shoulder housing to tower, four Shoulder Hub to back plate, four elbow housing to Elbow Mount, two Forearm Duct; the rest as each module's entry |
| `hitec-hs-311-servo` | 2 | Gripper (as servo-parallel-jaw-gripper) and wrist roll (J4) |
| `m3x3.4-heat-set-insert-short` | 6 | Arm: Cable Clips into the tower plate; the rest as each module's entry |

Plus, not in the inventory: three NEMA 17 steppers (Adafruit 324), one 2 mm pitch GT2 belt 6 mm wide and 232 mm long (116 teeth), and the wrist servo's horn screw (supplied with the servo).

## Checks

`python3 tools/check_entry.py --export library/four-axis-desktop-robot-arm`: see the pull request. 32 frozen checks: the ten arm parts and eleven module parts at home, and arm parts at four more poses (reach, fold, J1 J2 J4 at their maximum, every joint at its minimum). `inspect.interference` in the build checks the arm's own parts against every body and finds nothing.

Every arm part's volume is worked by hand (hand.py: its sketches less its holes and D bores) and its box from its corner points and cylinders turned through the joints; both match the build at every pose. The module parts' figures are their own entries' less the holes the arm adds, their boxes carried through the placing move; the upper arm's come from the tensioner's hand calculation at C 84.5 mm.

## Sources and assumptions

- NEMA 17 (three): [Adafruit 324](https://www.adafruit.com/product/324), 42 mm square, M3 holes on a 31 mm square, 5 mm shaft; pilot boss from the [Applied Motion HT17-275 drawing](https://www.mouser.com/datasheet/3/229/1/HT17_275_RevJ.PDF).
- Hitec HS-311 (two): [Hitec product page](https://hitecrcd.com/search/product_home/HS-311), case 40 x 20 x 36.5 mm, tabs 2.5 mm thick 26.5 mm above the base, 24 tooth 6 mm spline; travel from [ServoCity](https://www.servocity.com/hs-311/).
- GT2 belt: [ServoCity 2 mm pitch GT2, 6 mm wide, 232 mm, 116 teeth](https://uk.robotshop.com/products/servocity-2mm-pitch-gt2-timing-belt-6mm-width-232mm-pitch-length-116-tooth), or [Gates 232-2MGT-06](https://www.zoro.com/gates-timing-belt-232-2mgt-06-232-2mgt-06/i/G516065200); profile as [gt2-belt-pulley-tensioner](../gt2-belt-pulley-tensioner/).
- 608 and 623 bearings, M3 socket head screws (ISO 4762) and heat-set inserts from hardware/INVENTORY.md; fits from [fit-test-coupon](../fit-test-coupon/).
- The modules and their own sources: [worm-drive-turntable](../worm-drive-turntable/), [nema17-planetary-gearbox](../nema17-planetary-gearbox/), [gt2-belt-pulley-tensioner](../gt2-belt-pulley-tensioner/), [servo-parallel-jaw-gripper](../servo-parallel-jaw-gripper/).
- **Assumed:** a 48 mm NEMA 17 body as the motors' clearance envelope (Adafruit 324's length is not on its page); the HS-311's output boss 13.6 mm across and 2 mm tall; an M3 horn screw.

## Known limits

- **Untested:** strength and stiffness of every printed part; backlash at each joint (worm, two planetary stages and the belt add up at the gripper); whether the steppers hold the arm against its weight unpowered; repeatability; belt tension over time; the wrist servo past 40° each side, Hitec's figure for a 400 µs pulse change.
- The joint ranges are each clear alone, but some corners reach the turntable or the table (above); the controller has to keep out of them.
- Cables are routed by clip, groove and duct only; no slip ring, so J1 is held to a half turn each way.
- Not printed yet.
