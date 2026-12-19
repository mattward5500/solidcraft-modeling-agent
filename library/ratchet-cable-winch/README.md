# Ratchet cable winch

**Teaches:** a ratchet wheel and pawl that fit at any tooth count. The wheel is a disc with one tooth gap cut from expressions and the cut patterned `N` times (`solid.pattern.circular` of the cut feature, count from a parameter). The pawl is built from the same tooth: its end lies on the locking face from just above the root to the tip, and its underside runs a clearance over the back flank of the tooth before and then level. Its pivot sits above the top of the locking face, so a load on the face turns the pawl further in (self-engaging). Pressing the pawl's lever swings it 20° clear of the tip circle: the release.

The printed spool (two flanges, a 20 mm drum and the ratchet wheel in one part) is keyed on a printed shaft in two 608 bearings and wound by a crank. A Lee Spring LC 026BC 09S under the lever holds the pawl in.

![preview](preview.png)

![exploded](exploded-preview.png)

| Held (`rel` 0) | Released (`rel` 1) |
| --- | --- |
| ![held](poses/held.png) | ![released](poses/released.png) |

(Pose pictures are seen from the crank end with the frame, crank, right bearing and right washer hidden.)

Status: `validated_cad` (builds, parameter walk and 81 frozen checks pass, every volume and box worked by hand, held and released poses checked at all 39 settings of `N` 12 to 24 and `tooth_h` 3, 4 and 5 mm). Not printed yet.

## Saved files

- `ratchet-cable-winch.json` and `build.json`: the native model and its build script, held.
- `poses/held.json` and `poses/released.json`, each with its build script (ending in `inspect.interference`) and a picture.
- `subassemblies/`: `frame`, `spool` and `pawl` as editable designs with their build scripts; every script carries the full parameter set.
- `generate.py` writes the scripts; `hand.py` works every check by hand; `fit.py` runs the pawl check below.

## Subassemblies

| Subassembly | Parts | Interface |
| --- | --- | --- |
| `frame` | Frame, Bearing Left, Bearing Right | Base and two cheeks with flush 608 seats; the pivot boss and its insert, and the spring ledge, on the right cheek |
| `spool` | Shaft, Spool, Washer Left, Washer Right, Crank | Everything that turns, built held and turned by `wheel_ang` |
| `pawl` | Pawl | Built held, turned about its pivot by `rel` |

## Parts

| Part | Body | Process | Notes |
| --- | --- | --- | --- |
| Frame | `Frame` | PETG, printed | 60 x 66 mm base, cheeks to 72.8 mm (N 18), 608 seats at 33 mm |
| Spool | `Spool` | PETG, printed | Flanges 44 mm, drum 20 mm x 26 mm, ratchet 50 mm tip, 6 mm thick |
| Shaft | `Shaft` | PETG, printed | 8 mm with D-flats under the spool and the crank; 18 mm collar |
| Washers | `Washer Left`, `Washer Right` | PETG, printed | 11 mm x 1 mm, spool to bearing inner rings |
| Crank | `Crank` | PETG, printed | 20 mm throw, 8 mm handle |
| Pawl | `Pawl` | PETG, printed | 45 mm long, 8 mm high, 6 mm thick; lever 25 mm past the pivot; spring pin under the lever |
| Bearings | `Bearing Left`, `Bearing Right` | 608 | Drawn as 22 / 8 x 7 mm envelopes |

## Location and retention (kept separate)

| Joint | Located by | Held by |
| --- | --- | --- |
| Shaft | The bearings' bores | Its collar and the crank, 0.5 mm end play each side |
| Spool | Its D-bore on the shaft's D-flat | The washers against the bearings' inner rings |
| Pawl | Its 3.4 mm hole on the pivot screw's shank, its face on the 1 mm boss | The screw's head; the spring keeps it in the teeth |
| Spring | The pin under the lever | Its preload against the ledge |

## Pawl check: what stays right at every tooth count

`fit.py` set `N` to every count from 12 to 24 and `tooth_h` to 3, 4 and 5 mm (39 settings). At each:

| Check | Result at all 39 settings |
| --- | --- |
| Held: pawl against the frame and spool | No overlap; pawl to spool 0.0 mm (on the locking face) |
| Held, wheel turned back 1° (unwinding) | The locking face overlaps the pawl, 6.2 to 10.7 mm³: it holds |
| Pivot above the locking face's tip | 0.95 mm (N 12) to 3.45 mm (N 24): the face's push turns the pawl in |
| Released: pawl against the frame and spool | No overlap |
| Released: pawl to a disc on the tip circle | 1.68 mm (N 12, 5 mm teeth) to 4.47 mm (N 24, 3 mm teeth): the wheel turns freely both ways |
| Spring length | 23.4 mm held, 19.5 mm released: between 10.57 mm solid and 25.4 mm free |

Turning the wheel forward (winding) also overlaps the pawl in this rigid model: that is the back flank lifting the pawl against its spring, which is how a ratchet clicks. Changing `N` moves the pawl's underside and pivot (and the pivot boss and spring ledge with them); the bearings, shaft, washers, crank and the frame's base and seats stay as they were.

## Parameters

| Name | Default | Range | Unit | Source |
| --- | --- | --- | --- | --- |
| `N` | 18 | 12 to 24 | | Tooth count |
| `tooth_h` | 4 | 3 to 5 | mm | Tooth height |
| `rel` | 0 | 0 to 1 | | 0 held, 1 released |
| `wheel_ang` | 0 | -5 to 5 | deg | Spool turned from held, + winds |

Fixed values (tip circle 25 mm, flanges 22 mm, drum 10 mm, pivot 20 mm from the face, lever 25 mm, release 20° and the rest) are parameters marked "Fixed" in the design.

## Print orientation

- **Frame:** on its base. **Spool:** on the left flange, ratchet up. **Shaft:** standing on its collar.
- **Pawl:** flat on its side, the spring pin printing sideways (horizontal pin, 3.5 mm).
- **Washers, crank:** flat.

## Assembly sequence

1. Heat-set the pivot insert in the right cheek through the boss. Press a 608 flush into each seat from the inside.
2. Hold a washer, the spool (flat up, ratchet to the right) and the other washer in line between the cheeks.
3. Push the shaft in from the left, flat up, until the collar is 0.5 mm off the cheek, and press the crank onto the right end.
4. Fit the spring on the pawl's pin, set the spring's lower end on the ledge, press the lever down, and screw the pawl to the boss (M3 x 16) with its end in a tooth.
5. Tie the cord round the drum and wind.

## Hardware

| Part | Qty | Role |
| --- | --- | --- |
| `608-ball-bearing` | 2 | Shaft bearings |
| `compression-spring-5.33x25.4` | 1 | Pawl spring |
| `m3x16-socket-head-screw` | 1 | Pawl pivot: 6 mm pawl, 1 mm boss, 9 mm into the cheek's insert hole |
| `m3x5.7-heat-set-insert` | 1 | Pivot screw |

## Checks

`python3 tools/check_entry.py --export library/ratchet-cable-winch`: **PASS** with SolidCraft 0.67.1 on 2026-12-19. The build rebuilds, every parameter was walked to both ends of its range and back with no failing feature and every sketch at 0 dof, and 81 frozen checks pass: all nine bodies held at N 18, 12 and 24, at N 12 with 3 mm teeth and N 24 with 5 mm teeth, released at N 18 and at N 12 with 5 mm teeth, wound 4°, and turned back 5° and released at N 16.

Every volume and box is worked by hand (`hand.py`) and matches the build. The ratchet's area is N triangles of centre, tip and next root, N·Rt·Rr·sin(360°/N)/2; the pawl's area is the shoelace area of its five corners; boxes of turned parts come from their corners and circles turned by `wheel_ang` or about the pivot by `rel`.

| Part | Held, N 18 (mm³) | Box (mm) |
| --- | --- | --- |
| Frame | 103199.822 | x -30 to 30, y -28 to 38, z 0 to 72.792 |
| Spool | 24982.231 | x -19 to 19, y -24.62 to 24.62, z 8 to 58 |
| Pawl | 2217.562 | x 13 to 19, y 0 to 45, z 51.792 to 64.792 |
| Shaft | 4073.640 | x -33.5 to 36.5, y -9 to 9, z 24 to 42 |
| Crank | 3815.044 | x 30.5 to 56.5, y -8 to 8, z 5 to 41 |

## Sources and assumptions

- Lee Spring LC 026BC 09S ([product page](https://www.leespring.com/product/compression-spring-lc026bc09s-stainless-steel)), in hardware/INVENTORY.md: OD 5.33 mm, ID 4.01 mm, free 25.4 mm, solid 10.57 mm, 1.173 N/mm.
- 608 bearing and seat from hardware/INVENTORY.md and [bearing-pillow-block](../bearing-pillow-block/); M3 x 16 screw and M3 x 5.7 insert from hardware/INVENTORY.md; clearances from [fit-test-coupon](../fit-test-coupon/). The shaft, washers and crank follow [cam-follower-mechanism](../cam-follower-mechanism/).
- Ratchet and pawl are a textbook form. The sizes, the pawl's outline and the release were set for this entry and are original.
- **Assumed:** the spool and crank stay on the printed D-flats by their fit; cord up to 4 mm.

## Known limits

- Untested: how much load the printed teeth, pawl and pivot hold; the spring force at the lever (about 2.3 N held, 6.8 N pressed, from the datasheet rate); wear.
- Checked held and released only, not through the click as the pawl rides over each tooth while winding.
- The pivot boss and spring ledge move with `N`, so a frame printed for one tooth count fits only that count.
- No cord or fairlead is modelled.
