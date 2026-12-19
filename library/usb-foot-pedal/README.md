# USB foot pedal (Hall effect)

**Teaches:** placing every fixed part that meets a swinging arm from the arm's own geometry at a named angle. The rest post sits under the arm's tail at `rest_angle`; the stop boss, the Hall sensor and the spring seat sit where the arm is at `stop_lo` (3°), the lowest stop the base allows. The stop screw then sets the travel without reprinting anything, and a swing check at rest, mid travel and stop shows the clearances and the magnet-to-sensor gap for each setting. Also shows:
- a moving part built flat and turned into place by a parameter angle, so its geometry and its pose stay separate;
- stub axles held in open keyhole slots by caps, so the pivot needs no long pin.

![preview](preview.png)

![exploded](exploded-preview.png)

Status: `validated_cad` (builds, parameter walk and 35 frozen checks pass, every volume and box worked by hand, swing checked at three angles in five cases). Not printed yet. **The sensor's response is untested**, and so are the spring force and the pivot's wear.

## Subassemblies

Each is saved as an editable design in `subassemblies/` (`<name>.json`) with its build script (`<name>.build.json`); every script carries the full parameter set.

| Subassembly | Parts | Interface |
| --- | --- | --- |
| `pivot` | Base, Pivot Cap L, Pivot Cap R | Floor, cheeks with keyhole slots, rest post, stop boss, spring seat, bracket pins, board block; caps over the slots |
| `pedal` | Pedal Arm, Magnet Carrier | Arm with stub axles and a spring post; carrier with the magnet, pinned and screwed under it. Built flat, turned up by `rest_angle` |
| `sensing` | Sensor Bracket, Board Cover | Bracket on two pins and one screw from under the floor; cover over the QT Py |

## Parts

| Part | Body | Process | Notes |
| --- | --- | --- | --- |
| Base | `Base` | PETG, printed | 5 mm floor, two cheeks with 8.3 mm keyhole slots, rest post, stop boss, spring seat, board block with the QT Py pocket and a USB-C opening |
| Pivot caps | `Pivot Cap L`, `Pivot Cap R` | PETG, printed | Plate over each cheek with a tongue down the slot, 0.3 mm over the axle |
| Pedal arm | `Pedal Arm` | PETG, printed | 200 x 70 x 8 mm plate with a 15 mm tail, two 8 mm stub axles, a spring post |
| Magnet carrier | `Magnet Carrier` | PETG, printed | Block with the magnet's pocket underneath, a pin and a counterbored screw hole |
| Sensor bracket | `Sensor Bracket` | PETG, printed | Foot and post; the A1324 lies flat in a pocket on top, branded face up, leads down a slot |
| Board cover | `Board Cover` | PETG, printed | Lid over the board block |
| A1324 (UA package), QT Py RP2040, 6 x 2 mm magnet, compression spring | (reference only) | bought | Spring assumed: 9 mm OD, 1 mm wire, 50 mm free |

## Location and retention (kept separate)

| Joint | Located by | Held by |
| --- | --- | --- |
| Arm on the base | Stub axles in the cheeks' keyhole slots (0.15 mm gap) | The pivot caps' tongues, 0.3 mm over the axles; two M3 x 10 per cap |
| Arm at rest | Its tail on the rest post | The spring |
| Arm at full press | The stop screw's head | Your foot |
| Magnet carrier on the arm | A 3 mm pin | One M3 x 8 up into an arm insert |
| Magnet | Its pocket | Glue |
| Sensor bracket on the floor | Two 3 mm pins | One M3 x 8 up through the floor into its insert |
| A1324 | Its pocket | Its leads, soldered |
| QT Py | Its pocket | The board cover: two M3 x 8 |

## Stop test: what stays fixed

`stop_angle` is the angle at full press. It only sets how far the stop screw's head stands above its boss (`stop_p`); nothing printed changes.

| Case | All seven parts | Stop screw stands out | Magnet to sensor at rest | at mid travel | at the stop |
| --- | --- | --- | --- | --- | --- |
| Before: `stop_angle` 3° | same box and volume as defaults | 0.5 mm | 7.342 mm | 4.367 mm | 1.491 mm |
| Defaults: 4.5° | | 2.3 mm | 7.342 mm | 4.734 mm | 2.217 mm |
| After: 6° | same box and volume as defaults | 4.0 mm | 7.342 mm | 5.103 mm | 2.934 mm |

At every angle in every case nothing interferes: the arm meets the stop head (gap 0) only at the stop, the carrier stays at least 1.236 mm above the sensor bracket (0.737 mm at all-min), the arm sits 0.3 mm under the pivot caps, and the tail lands on the rest post (gap 0) at rest. At 6° the stop screw still has its full 5.7 mm in the insert.

## Parameters

| Name | Default | Range | Unit | Source |
| --- | --- | --- | --- | --- |
| `arm_l`, `aw`, `at` | 200, 70, 8 | 160 to 240, 60 to 90, 8 to 10 | mm | Arm size; `at` is also the stub axles' diameter |
| `rest_angle` | 15 | 12 to 18 | deg | The rest post is placed for it |
| `stop_angle` | 4.5 | 3 to 6 | deg | Set by the stop screw; the stop test runs 3 to 6 |
| `sensor_gap` | 1.5 | 1 to 3 | mm | Magnet to sensor at the lowest stop |
| `ax_clear`, `pin_clear` | 0.15, 0.2 | see entry.json | mm | From [fit-test-coupon](../fit-test-coupon/) |

The spring, from the arm's underside to the seat's top, is 39.9 mm long at rest and 18.1 mm at the default stop (15.0 to 21.3 mm across the stop range, 46 mm at `rest_angle` 18°). An assumed 50 mm spring stays in preload at rest and above its 13 mm solid length at the stop.

## Print orientation

- **Base:** on its floor; the keyhole slots open upward.
- **Pivot caps:** upside down, tongue up.
- **Pedal arm:** upside down, on its top face; the stub axles lie along the bed.
- **Magnet carrier:** on its underside; the pin points up.
- **Sensor bracket:** on its foot. **Board cover:** flat.

## Assembly sequence

1. Heat-set the inserts: four in the cheek tops, one in the stop boss, two in the board block, one in the arm's underside, one under the sensor bracket.
2. Glue the magnet into the carrier, then pin and screw the carrier under the arm (M3 x 8).
3. Solder wires to the A1324, lay it in the bracket's pocket with the leads down the slot, and screw the bracket down from under the floor (M3 x 8).
4. Wire the sensor to the QT Py (5 V, ground, an analog input), drop the board into its pocket with USB-C at the back, and screw the cover on (two M3 x 8).
5. Turn the stop screw (M3 x 10) into its insert.
6. Set the spring on the base's seat post, lower the arm's axles into the slots with its post in the spring, and fit the caps (two M3 x 10 each).
7. Press the pedal and turn the stop screw until it stops the arm at the angle you want.

## Hardware

| Part | Qty | Role |
| --- | --- | --- |
| `6x2-disc-magnet` | 1 | In the carrier |
| `m3x10-socket-head-screw` | 5 | Four pivot cap screws, the stop screw |
| `m3x8-socket-head-screw` | 4 | Carrier, sensor bracket, two board cover |
| `m3x5.7-heat-set-insert` | 9 | Cheeks 4, stop boss, arm, sensor bracket, board block 2 |

## Checks

`python3 tools/check_entry.py --export library/usb-foot-pedal`: **PASS** with SolidCraft 0.67.1 on 2026-12-19. The build rebuilds, every parameter was walked to both ends of its range and back with no failing feature and every sketch at 0 dof, and 35 frozen checks pass (seven parts at defaults, all-max, all-min, and the stop test's before and after). `inspect.interference` finds nothing between the parts.

Every volume and box is worked by hand (hand.py) and matches the build; the arm's and carrier's boxes are worked from their corners turned by `rest_angle`.

| Part | Defaults (mm³) | Box (mm) |
| --- | --- | --- |
| Base | 147366.613 | x -65 to 210, y -45.5 to 45.5, z 0 to 40 |
| Pivot Cap L, R | 1064.726 each | x -12 to 12, z 34.3 to 44 |
| Pedal Arm | 121326.063 | x -15.524 to 194.22, y -43.5 to 43.5, z 22.254 to 85.628 |
| Magnet Carrier | 1467.825 | x 24.217 to 42.191, y -8 to 8, z 26.552 to 38.033 |
| Sensor Bracket | 2131.022 | x 18.482 to 42.482, y -8 to 8, z 5 to 20.084 |
| Board Cover | 3617.525 | x -62 to -28, y -18 to 18, z 12.8 to 15.8 |

**Swing check.** For this check only, reference bodies are added after the parameter changes: the magnet in its pocket (turned with the arm), the A1324 in its pocket, the stop screw set for `stop_angle`, and the QT Py. The arm, carrier and magnet are then turned from `rest_angle` to mid travel and to `stop_angle`. Results for the stop test are in the table above; all-max and all-min are clear too, with the magnet 4.425 mm and 0.992 mm from the sensor at the stop.

## Sources and assumptions

- OpenSimPedals (github.com/manoukianv/OpenSimPedals): cited for the idea of a printed pedal read by a microcontroller that shows up over USB as a joystick. Its page gives no mechanism geometry, and it senses with load cells, not a Hall sensor. No geometry or files were taken from it; this design is original.
- Allegro A1324 datasheet: UA package about 4.09 x 3.02 x 1.52 mm, Hall element 0.50 mm below the branded face, 5 mV/G, 5 V supply.
- Adafruit QT Py RP2040 (product 4900): 21.8 x 17.8 x 5.8 mm, USB-C.
- 6 x 2 mm magnet and M3 hardware from hardware/INVENTORY.md.
- **Assumed:** the compression spring (9 mm OD, 1 mm wire, 50 mm free, under 13 mm solid); the UA package's sizes as read from the datasheet's text, not checked on its drawing; the QT Py's USB-C height.

## Known limits

- **The sensor's response is untested.** The magnet moves about 5 to 6 mm toward the sensor over the travel; check the A1324's output over that range before relying on it.
- The spring force, the pivot's wear (printed axles in printed slots) and how hard the pedal is to press are untested.
- The pedal is held down by its own weight; it may slide on a hard floor without rubber feet.
- Not print tested.
