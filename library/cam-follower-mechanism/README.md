# Cam and follower mechanism

**Teaches:** placing a follower from its cam's *support function*: the height of the cam's highest point at the shaft angle. One printed shaft on two 608 bearings turns two cams half a turn apart. Cam A is an eccentric disc (a smooth rise and fall); Cam B is a tangent cam (a base circle and a nose circle joined by straight flanks: a dwell, then a rise and fall). Each lifts a flat-faced follower that slides in a D-shaped guide in a bridge, and a compression spring round each stem pushes it back onto its cam. One parameter, `ang`, poses everything:

- Cam A, a disc of radius `Ra` whose centre is `ecc` below the axis at `ang` 0: follower face at `Hs + Ra - ecc*cos(ang)`;
- Cam B, the hull of the base circle `Rb` and a nose circle `rn` at `d_n` from the axis: follower face at `Hs + max(Rb, rn + d_n*cos(ang))`.

Also shows: a tangent cam drawn as two arcs and two flanks from expressions; D-flats that key the cams and the crank to the shaft and stop the followers turning; bearing seats from [bearing-pillow-block](../bearing-pillow-block/); springs checked between their solid height and free length at both ends of the travel.

![preview](preview.png)

![exploded](exploded-preview.png)

| `ang` 0 | `ang` 90 | `ang` 180 | `ang` 270 |
| --- | --- | --- | --- |
| ![0](poses/shaft-0.png) | ![90](poses/shaft-90.png) | ![180](poses/shaft-180.png) | ![270](poses/shaft-270.png) |

(Pose pictures are seen from the collar end with the frame, bridge, left bearing and Spacer A hidden.)

Status: `validated_cad` (builds, parameter walk and 112 frozen checks pass, every volume and box worked by hand, 36 poses checked for clashes and follower contact). Not printed yet.

## Saved files

- `cam-follower-mechanism.json` and `build.json`: the native model and its build script, at `ang` 0.
- `poses/shaft-0.json`, `shaft-90`, `shaft-180`, `shaft-270`: the model at four shaft angles, each with its build script (which ends in `inspect.interference`) and a picture.
- `subassemblies/`: `frame`, `camshaft` and `followers` as editable designs with their build scripts; every script carries the full parameter set.
- `generate.py` writes all the scripts; edit it, not them.

## Subassemblies

| Subassembly | Parts | Interface |
| --- | --- | --- |
| `frame` | Frame, Bridge, Bearing Left, Bearing Right | Base and two cheeks with the bearing seats flush in their inner faces; the bridge across the cheek tops carries the two D-shaped follower guides |
| `camshaft` | Shaft, Cam A, Cam B, Spacer A, Spacer B, Crank | Everything that turns, built at `ang` 0 and turned by `ang` about the shaft axis |
| `followers` | Follower A, Follower B, Spring A, Spring B | Each follower built at its cam's support function; each spring between the foot and the bridge |

## Parts

| Part | Body | Process | Notes |
| --- | --- | --- | --- |
| Frame | `Frame` | PETG, printed | 70 x 50 mm base, cheeks 10 x 34 mm to 67.9 mm, 608 seats at 30 mm |
| Bridge | `Bridge` | PETG, printed | 70 x 12 x 8 mm; two D-guides, two M3 counterbores |
| Shaft | `Shaft` | PETG, printed | 8 mm, 80 mm long with an 18 mm collar; D-flat at 3.5 mm under the cams and the crank |
| Cam A | `Cam A` | PETG, printed | Eccentric disc, radius `Rb + lift/2`, offset `lift/2`, on an 11 mm hub |
| Cam B | `Cam B` | PETG, printed | Tangent cam: 12 mm base circle, 5 mm nose circle at `Rb + lift - rn` |
| Spacers | `Spacer A`, `Spacer B` | PETG, printed | 11 mm rings, cam face to bearing inner ring |
| Crank | `Crank` | PETG, printed | 18 mm throw, 8 mm handle |
| Followers | `Follower A`, `Follower B` | PETG, printed | 10 x 34 mm flat face, 3.5 mm D-stem 35.4 mm long |
| Springs | `Spring A`, `Spring B` | Lee Spring LC 026BC 09S | Drawn as 5.33 / 4.01 mm tubes |
| Bearings | `Bearing Left`, `Bearing Right` | 608 | Drawn as 22 / 8 x 7 mm envelopes |

## Location and retention (kept separate)

| Joint | Located by | Held by |
| --- | --- | --- |
| Bearings | Their seats, flush with the cheeks' inner faces | Press fit (22.1 mm seat, 0.1 mm over) |
| Shaft | The bearings' bores | Its collar outside the left cheek and the crank outside the right, 0.5 mm end play each side |
| Cams | Their D-bores on the shaft's D-flat; their hubs meet at the middle | The spacers against the bearings' inner rings |
| Followers | Their D-stems in the bridge's D-guides (0.1 mm all round) | Their springs against the bridge, their faces on the cams |
| Bridge | The cheek tops | Two M3 x 10 into heat-set inserts |
| Crank | Its D-bore on the shaft's end flat | Press fit (assumed) |

## Pose check: what stays right

`fit.py` set `lift` to 4, 8 and 10 mm and `ang` to every 30° from 0 to 330°, 36 poses, and at each ran `inspect.interference` across every body and `inspect.clearance` between each follower and its cam:

| Check | Result at all 36 poses |
| --- | --- |
| Any two bodies overlap | None |
| Follower face to its cam | Touching: 0 to 0.0098 mm, the clearance tool's tessellation |
| Widest contact offset across the face | Cam A 5 mm, Cam B 14.7 mm at the poses (15.5 mm for the whole flank at 10 mm lift), inside the 17 mm half-face |
| Spring length | 13.4 to 23.4 mm: over the 10.57 mm solid height, under the 25.4 mm free length (2 mm preload on the base circle) |

**Changing the lift:** from 4 to 10 mm, the cams and the followers' heights change; the frame, bridge, bearings, spacers and shaft stay exactly as they were (same frozen volumes and boxes), because the shaft height, the bridge and the follower faces are sized for 10 mm. The springs see 2 mm (preload) to 12 mm compression at 10 mm lift: 2.3 N to 14.1 N at 1.173 N/mm, worked from the datasheet, not measured.

## Parameters

| Name | Default | Range | Unit | Source |
| --- | --- | --- | --- | --- |
| `lift` | 8 | 4 to 10 | mm | Follower lift of both cams |
| `ang` | 0 | 0 to 360 | deg | Shaft angle; 0 puts Follower A lowest and Follower B highest |
| `cam_t` | 6 | 5 to 8 | mm | Cam thickness; follower faces are 4 mm wider |

Fixed values (base circle 12 mm, nose 5 mm, shaft height 30 mm, spring length 23.4 mm on the base circle and the rest) are parameters marked "Fixed" in the design.

## Print orientation

- **Frame:** on its base; the bearing seats print as horizontal holes.
- **Bridge:** on its underside.
- **Shaft:** standing on its collar.
- **Cams:** on each disc's outer face, hub up. This is why the spacers are separate parts.
- **Spacers, crank:** flat. **Followers:** on the face, stem up.

## Assembly sequence

1. Heat-set the two inserts in the cheek tops. Press a 608 into each seat from the inside, flush.
2. Hold Spacer A, Cam A, Cam B and Spacer B in line between the cheeks, with both cams' D-flats up, Cam A's offset down and Cam B's nose up.
3. Push the shaft in from the left, flat up, through the left bearing, the spacers and cams, and the right bearing, until the collar is 0.5 mm off the cheek.
4. Press the crank onto the right end, handle down.
5. Slip a spring over each follower's stem and push the stems up through the bridge's guides from below, then set the bridge on the cheeks with the faces on the cams and screw it down (two M3 x 10).

## Hardware

| Part | Qty | Role |
| --- | --- | --- |
| `608-ball-bearing` | 2 | Shaft bearings |
| `compression-spring-5.33x25.4` | 2 | Follower return springs (added to the inventory with this entry) |
| `m3x10-socket-head-screw` | 2 | Bridge to cheeks: 4.8 mm through the bridge, 5.2 mm into the insert |
| `m3x5.7-heat-set-insert` | 2 | Cheek tops |

## Checks

`python3 tools/check_entry.py --export library/cam-follower-mechanism`: **PASS** with SolidCraft 0.67.1 on 2026-12-19. The build rebuilds, every parameter was walked to both ends of its range and back with no failing feature and every sketch at 0 dof, and 112 frozen checks pass: all 14 bodies at `ang` 0, 45, 90 and 180, at `lift` 4 and 10 mm, at 10 mm and 30°, and at `cam_t` 8 mm and 270°.

Every volume and box is worked by hand from the parameters (`hand.py`), and all match the build. Cam B's profile area is the hull of two circles, r₁²(π − β) + r₂²β + (r₁ + r₂)t, with β = acos((r₁ − r₂)/d) and t the flank length; D-profiles are a circle less the segment past the flat, r²acos(f/r) − f√(r² − f²). Boxes of turned parts come from their circles' centres turned by `ang`.

| Part | At the defaults (mm³) | Box at the defaults (mm) |
| --- | --- | --- |
| Frame | 53690.568 | x -35 to 35, y -25 to 25, z 0 to 67.9 |
| Bridge | 6293.755 | x -35 to 35, y -6 to 6, z 67.9 to 75.9 |
| Cam A | 5185.016 | x -22 to 0, y -16 to 16, z 10 to 42 |
| Cam B | 3652.160 | x 0 to 22, y -12 to 12, z 18 to 50 |
| Follower A | 1141.428 | x -24 to -14, y -17 to 17, z 42 to 79.9 |
| Follower B | 1141.428 | x 14 to 24, y -17 to 17, z 50 to 87.9 |

## Sources and assumptions

- Lee Spring LC 026BC 09S ([product page](https://www.leespring.com/product/compression-spring-lc026bc09s-stainless-steel)): OD 5.33 mm, ID 4.01 mm, rod 3.81 mm, free length 25.4 mm, solid height 10.57 mm, rate 1.173 N/mm, stainless (ASTM A313).
- 608 bearing (8 x 22 x 7 mm) and its seat from hardware/INVENTORY.md and [bearing-pillow-block](../bearing-pillow-block/); M3 screws and inserts from hardware/INVENTORY.md; stem and bore clearances from [fit-test-coupon](../fit-test-coupon/).
- The cam forms (eccentric disc; tangent cam) are textbook forms. Sizes, layout and follower faces were set for this entry and are original.
- **Assumed:** the crank stays on its D-flat by its fit; the printed 8 mm shaft runs in the 608 bores; the cams stay on the D-flat without a set screw (the spacers and hubs locate them along the shaft).

## Known limits

- Motion is checked at 36 poses in CAD, not continuously. Between poses the support functions are exact, so the follower heights are right at every angle, but no clash check ran between them.
- Untested: spring force on the cams, wear of the printed cam and follower faces, friction in the guides, and the printed shaft's stiffness.
- The followers' faces are flat, so Cam B's flank meets its follower along a line where it turns level; the pressure there was not worked out.
