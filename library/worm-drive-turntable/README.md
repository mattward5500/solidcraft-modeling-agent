# Worm drive turntable

**Teaches:** making a worm pair parametric. The worm's thread is a trapezoid section coiled round its core; the wheel's teeth are one involute outline patterned in its sketch and swept up the axis with the worm's lead angle as twist. So `z_w`, the wheel's teeth, sets the ratio and the centre distance, and the worm, its bearing blocks, the coupler and the motor bracket move with it, while the platter, the rollers and every height stay where they are. Also shows:
- a lazy Susan that carries the platter on three rollers at its rim and leaves the centre bearing to locate it only;
- a worm in its own bearings, in split blocks, so the motor sits clear of the wheel;
- a lead angle (4.29°) chosen below the friction angle of printed plastic, so the platter should not drive the worm back. **Self-locking is untested.**

![preview](preview.png)

![exploded](exploded-preview.png)

| `z_w` 30 (30:1) | `z_w` 40 (40:1, default) | `z_w` 50 (50:1) |
| --- | --- | --- |
| ![z_w 30](wheel-size/z_w-30.png) | ![z_w 40](wheel-size/z_w-40.png) | ![z_w 50](wheel-size/z_w-50.png) |

Sections through the worm's axis, Z 27, from above.

Status: `validated_cad` (builds, parameter walk and 35 frozen checks pass, every volume and box worked by hand, the mesh checked through a full turn of the worm at 30, 40 and 50 teeth and at all-max and all-min clearances, every part clear of the bearings, rollers, screws and motor at all five cases). Not printed yet. **Self-locking, strength, wear and backlash at the platter are untested.**

## Saved files

- `worm-drive-turntable.json` and `build.json`: the native model and its build script, at `z_w` 40.
- `exploded-build.json`: the same build with the parts moved apart.
- `subassemblies/`: `base`, `worm` and `platter` as editable designs with their build scripts; every script carries the full parameter set.
- `wheel-size/`: the three wheel sizes in section.

## Subassemblies

| Subassembly | Parts | Interface |
| --- | --- | --- |
| `base` | Base | Floor; centre column and stub axle for the hub's 608; three roller posts with radial inserts and bosses; the worm blocks' lower halves with half seats and two inserts each; the motor bracket |
| `worm` | Worm, Block Cap 1, Block Cap 2, Coupler | Worm with 7.9 mm stubs, 0.5 mm spacers under the 608s' inner rings and a flat on the drive stub; caps with the other half of each seat; coupler with 8 mm and 5 mm D bores |
| `platter` | Wheel, Platter | Wheel with helical teeth, the 608 pocket, a 36 mm hub riser, a 20 mm spigot and three inserts; platter with the spigot pocket and three counterbored screw holes |

## Parts

| Part | Body | Process | Notes |
| --- | --- | --- | --- |
| Base | `Base` | PETG, printed | 170 x 194 mm at the defaults, 4 mm floor, bracket and posts to Z 49 |
| Wheel | `Wheel` | PETG or nylon, printed | `z_w` teeth, module 1.5, 10 mm face, 1.43° twist at 40 teeth |
| Platter | `Platter` | PETG, printed | `platter_d` across, 6 mm thick |
| Worm | `Worm` | PETG or nylon, printed | 23 mm across the thread, six turns, 76 mm long at the defaults |
| Block caps | `Block Cap 1`, `Block Cap 2` | PETG, printed | 36 x 9 x 15 mm, each with half a 608 seat |
| Coupler | `Coupler` | PETG, printed | 16 mm across, 33 mm long |

## Location and retention (kept separate)

| Joint | Located by | Held by |
| --- | --- | --- |
| Platter on the base | Its underside on the three rollers' tops; the wheel's 608 on the stub axle, radially | Gravity; the wheel's 608 floats 1 mm above the column, so it never takes the platter's weight |
| Wheel on the platter | The 20 mm spigot in the platter's pocket (0.15 mm gap) | Three M3 x 8 into the hub's inserts |
| Each roller | Its bore on its M3 x 16 axle, its inner ring on the post's boss | The screw's head |
| Worm | Its stubs in two 608s; the 608s in the split seats | The spacers against the inner rings and the seats' shoulders against the outer rings, both ends; the caps on four M3 x 16 |
| Coupler | Its D bores on the worm's flat and the motor's flat | Press fits |
| Motor | Its pilot boss in the bracket's 22.4 mm hole | Four M3 x 8 |

## Wheel size test: what follows and what stays

`z_w` changes the wheel's pitch radius (0.75 mm per tooth). The centre distance `a` = 10 mm + 0.75 mm x `z_w` moves the worm, both blocks, the coupler and the motor bracket along X. The blocks also move along Y (`y_blk`) to clear the wheel's tips by 1.5 mm, the worm grows to match, and the motor moves with the worm.

| `z_w` | Ratio | Centre distance | Blocks' inner faces at ±Y | Wheel twist | Worm to wheel gap through one worm turn |
| --- | --- | --- | --- | --- | --- |
| 30 | 30:1 | 32.5 mm | 20.63 mm | 1.91° | 0.093 to 0.094 mm |
| 40 | 40:1 | 40 mm | 24.04 mm | 1.43° | 0.093 to 0.095 mm |
| 50 | 50:1 | 47.5 mm | 27.01 mm | 1.15° | 0.093 to 0.095 mm |

The gaps were measured with `inspect.clearance` at eight steps through a full turn of the worm (45° each, the wheel turning 45°/`z_w` the other way). No step shows an overlap. At all-max clearances (`bl` 0.2 mm) the gap is 0.186 to 0.189 mm; at all-min (`bl` 0.05 mm) 0.046 to 0.047 mm. The platter, both caps and the coupler are the same parts at every `z_w`; only where they sit changes.

At rest, reference bodies were added for the three 608s, the three 623 rollers and their M3 x 16 axles, the four cap screws, the three platter screws, and the motor (body, pilot boss, D shaft, four screws). Nothing overlaps at the defaults, at 30 and 50 teeth, or at all-max and all-min. The rollers' tops meet the platter's underside and each 608 sits in its seat.

## Parameters

| Name | Default | Range | Unit | Source |
| --- | --- | --- | --- | --- |
| `z_w` | 40 | 30 to 50 | teeth | Wheel size test |
| `platter_d` | 200 | 170 to 260 | mm | It must reach past the rollers |
| `bl` | 0.1 | 0.05 to 0.2 | mm | Proposed; each of the worm and wheel thinned by this |
| `brg_clear` | 0.1 | 0.05 to 0.15 | mm | As bearing-pillow-block |
| `axle_clear` | 0.05 | 0 to 0.15 | mm | fit-test-coupon, snug fit |
| `shaft_clear` | 0.05 | 0 to 0.15 | mm | fit-test-coupon, press fit |
| `spig_clear` | 0.15 | 0.1 to 0.3 | mm | fit-test-coupon, sliding fit |

## Print orientation

- **Base:** floor down. The half seats open upward.
- **Wheel:** on its underside, hub up; the 608 pocket opens to the bed.
- **Platter:** underside down.
- **Worm:** standing on its plain stub. The thread's lower flanks overhang at 70° from vertical, so print with supports under the thread or accept rough lower flanks; the upper flanks carry the load in one direction only.
- **Block caps:** top face down, so each half seat opens upward. **Coupler:** on its worm end.

## Assembly sequence

1. Heat-set ten inserts: four in the lower blocks' tops, three radially in the roller posts, three in the wheel's hub top.
2. Fit each 623 on an M3 x 16 and screw it into its post until the inner ring meets the boss.
3. Press the 608 into the wheel's pocket and drop the wheel onto the stub axle.
4. Press the coupler onto the worm's drive stub, flat to flat. Slide a 608 onto each of the worm's stubs, lay the worm in the lower half seats, and screw the caps on (four M3 x 16).
5. Screw the motor to the bracket (four M3 x 8) with its shaft in the coupler, flat to flat.
6. Lower the platter onto the rollers with the spigot in its pocket, and screw it to the hub from above (three M3 x 8).

## Hardware

| Part | Qty | Role |
| --- | --- | --- |
| `608-ball-bearing` | 3 | Two for the worm, one in the wheel's hub |
| `623-ball-bearing` | 3 | Platter rollers |
| `m3x16-socket-head-screw` | 7 | Four block caps, three roller axles |
| `m3x8-socket-head-screw` | 7 | Four for the motor, three for the platter |
| `m3x5.7-heat-set-insert` | 10 | Four lower blocks, three roller posts, three wheel hub |

Plus a NEMA 17 stepper (not in the inventory).

## Checks

`python3 tools/check_entry.py --export library/worm-drive-turntable`: **PASS** with SolidCraft 0.67.1 on 2026-12-19. The build rebuilds, every parameter was walked to both ends of its range and back with no failing feature and every sketch at 0 dof, and 35 frozen checks pass (seven parts at defaults, all-max, all-min, and `z_w` 30 and 50). `inspect.interference` finds nothing between the parts.

Every volume and box is worked by hand (hand.py) and matches the build. The wheel's area is its root disc plus `z_w` teeth, each tooth's polygon less the segment between its chord and the root arc; a twisted sweep keeps that area at every height, so the volume is the area times the face width. Its box is worked from every outline point turned through the twist. The worm's thread is the trapezoid's area times its centroid's path round six turns (Pappus for a screw motion).

| Part | Defaults (mm³) | Box at defaults (mm) |
| --- | --- | --- |
| Base | 180743.377 | x -85 to 85, y -85 to 109.044, z 0 to 49 |
| Wheel | 44058.835 | x and y -31.461 to 31.461, z 22 to 52.5 |
| Platter | 187176.896 | x and y -100 to 100, z 50 to 56 |
| Worm | 14120.538 | x 28.5 to 51.5, y -31.044 to 45.044, z 15.5 to 38.5 |
| Each block cap | 2890.414 | Cap 1: x 22 to 58, y 24.044 to 33.044, z 27 to 42 |
| Coupler | 5640.586 | x 32 to 48, y 34.044 to 67.044, z 19 to 35 |

## Sources and assumptions

- NEMA 17: [Adafruit 324](https://www.adafruit.com/product/324) (42 mm square, M3 holes on a 31 mm square, 5 mm x 24 mm shaft); pilot boss 22 mm from the [Applied Motion HT17-275 drawing](https://www.mouser.com/datasheet/3/229/1/HT17_275_RevJ.PDF).
- 608 and 623 bearings, M3 socket head screws (ISO 4762) and M3 x 5.7 heat-set inserts from hardware/INVENTORY.md; the 608 seats as [bearing-pillow-block](../bearing-pillow-block/); clearances from [fit-test-coupon](../fit-test-coupon/).
- Worm geometry: axial module 1.5, 20° pressure angle, addendum 1 module, dedendum 1.25 module, single start, lead angle atan(module / pitch diameter); the wheel's transverse module equals the worm's axial module and its helix angle the lead angle.
- **Assumed:** motor body 34 mm long and a 0.5 mm flat on its shaft, as [motorized-display-turntable](../motorized-display-turntable/); a cylindrical helical wheel in place of a throated one.

## Known limits

- **Untested:** self-locking (4.29° lead angle against a friction angle of about 6 to 11° for printed plastic on plastic, friction 0.1 to 0.2, not measured), tooth strength and wear, backlash at the platter, roller load.
- The wheel is a helical spur gear, not a throated worm wheel, so the worm touches it at a point rather than along a line: lighter loads, faster wear.
- The worm is supported in 608s at both ends but nothing takes its thrust beyond the 608s' own axial capacity.
- Not printed yet.
