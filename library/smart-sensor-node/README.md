# Smart sensor node

**Teaches:** building an enclosure round bought parts that have no mounting holes. The ESP32-DevKitC is located by its own header bodies and pins, the battery holder by a frame, and every joint keeps location apart from retention. The assembly paths are checked as well as the final positions.

![preview](preview.png)

![exploded](exploded-preview.png)

The exploded view looks from the wall side: the pocket and heel screw hole are on the enclosure's back, and the pin slots on the carrier's back.

Status: `validated_cad` (builds, parameter walk and frozen checks pass, fit and assembly paths checked). Nothing is print tested.

## Parts

| Part | Body | Process | Notes |
| --- | --- | --- | --- |
| Wall plate | `Wall Plate` | printed | Two keyholes (from [wall-hook-keyhole](../wall-hook-keyhole/)) and a tongue with an insert in its underside |
| Enclosure | `Enclosure` | printed | Open at the bottom; pocket for the tongue in its thick back wall; heel with a counterbored screw hole; sensor window in the front; six vent slots in each side; two rail pairs for the carrier; two door screw pads with inserts |
| Board carrier | `Board Carrier` | printed | Plate with a narrow foot; two pin slots open at the top; board rails with lips; a stop under the board |
| Battery door | `Battery Door` | printed | Bottom cover with a locating lip, notched round the pads; a frame for the 2 x AA holder; two counterbored screw holes |
| ESP32-DevKitC V4 | (reference only) | bought | Espressif dev board, checked as reference bodies |
| 2 x AA holder | (reference only) | bought | Adafruit 4194, checked as a reference body |

## Location and retention (kept separate)

| Joint | Located by | Held by |
| --- | --- | --- |
| Wall plate to wall | Two keyholes on two screws | The screw heads behind the keyhole lips, under the plate's weight |
| Enclosure to wall plate | The tongue in the pocket, `mount_clear` per side; the tongue rests on the heel | One M3 x 8 up through the heel into the insert in the tongue's underside |
| Carrier to enclosure | Its edges in two rail pairs on the side walls, `carrier_clear` per side | Gravity and the door under its foot; the enclosure's top above it |
| DevKitC to carrier | Header bodies on the plate, pins in the slots, PCB between the rails, `board_clear` per side | Its weight on the stop; the rail lips stop it falling forward |
| Holder to door | The frame, `holder_clear` per side | Gravity, and the carrier and enclosure round it once closed |
| Door to enclosure | The lip in the opening, `door_clear` per side | Two M3 x 8 into the inserts in the pads |

## Shared parameters

| Parameter | Drives |
| --- | --- |
| `in_w`, `in_d`, `in_h`, `en_wall` | Enclosure, wall plate size, carrier width and height, door, rail and pad positions |
| `tongue_w`, `tongue_h`, `mount_clear` | The tongue on the wall plate and the pocket in the enclosure together |
| `carrier_clear` | The enclosure's rail ribs and the carrier's edges |
| `door_clear` | The door lip, its pad notches, and the carrier's foot width |
| `board_clear` | Carrier pin slots and board rails |

## Parameters

| Name | Default | Range | Unit | Source |
| --- | --- | --- | --- | --- |
| `in_w` | 80 | 80 to 110 | mm | Proposed: the holder frame (61.4 mm) plus the door pads |
| `in_d` | 48 | 48 to 70 | mm | Proposed: pin room, carrier and the holder frame (35.2 mm) |
| `in_h` | 100 | 100 to 140 | mm | Proposed: holder, board (54.4 mm) and window |
| `en_wall` | 2.4 | 2 to 3.2 | mm | Proposed default |
| `mount_clear` | 0.3 | 0.15 to 0.5 | mm | From [fit-test-coupon](../fit-test-coupon/) |
| `tongue_w` | 30 | 20 to 40 | mm | Proposed default |
| `tongue_h` | 30 | 20 to 40 | mm | Proposed default |
| `carrier_clear` | 0.3 | 0.15 to 0.5 | mm | From fit-test-coupon |
| `board_clear` | 0.4 | 0.2 to 0.8 | mm | Proposed default |
| `door_clear` | 0.3 | 0.15 to 0.5 | mm | From fit-test-coupon |
| `holder_clear` | 0.5 | 0.3 to 1 | mm | Proposed default |
| `win_w`, `win_h` | 14 | 10 to 25 | mm | Proposed default |
| `vent_w` | 2 | 1.5 to 3 | mm | Proposed default |
| `vent_l` | 24 | 16 to 30 | mm | Proposed default |
| `head_clear` | 0.6 | 0.3 to 1 | mm | wall-hook-keyhole; fit-test-coupon |
| `shank_clear` | 0.4 | 0.2 to 0.8 | mm | wall-hook-keyhole; fit-test-coupon |

The bought parts' sizes and the layout constants are derived parameters in the build, each with its source in its comment.

## Print orientation and splits

- **Wall plate:** on its back (the wall side), keyholes down; the head channels bridge over the shank slots as in wall-hook-keyhole.
- **Enclosure:** on its front face, open bottom up. The window is a hole in the bed face; the vent slots and the pocket run vertically. The rail ribs and pads stand up from the front wall.
- **Board carrier:** on its back face, rails and lips up. The lips overhang 1.5 mm; print them with a small bridge or turn the carrier onto its side.
- **Battery door:** on its underside, lip and frame up.
- **Splits:** the enclosure is one part; the wall plate splits it from the wall so the node lifts off without unscrewing the wall screws.

## Assembly sequence

1. Heat-set the inserts: one in the tongue's underside, one in each door pad.
2. Screw two M3 x 10 into wall plugs, standing 2.5 mm proud. Hang the wall plate on them through the keyholes and push it down.
3. Slide the DevKitC down onto the carrier from the top, pins in the slots, until the board sits on the stop.
4. Push the carrier up into the enclosure's rails from the bottom.
5. Put the 2 x AA holder in the door's frame, connect it to the board, and fit the door with two M3 x 8 from below.
6. Push the enclosure straight back onto the tongue, then fit the M3 x 8 up through the heel into the tongue.

To change the batteries: take out the two door screws and drop the door; the carrier stays up on its rails' friction only, so hold it.

## Hardware

| Part | Qty | Role |
| --- | --- | --- |
| `m3x5.7-heat-set-insert` | 3 | Tongue underside, two door pads |
| `m3x8-socket-head-screw` | 3 | Heel screw, two door screws |
| `m3x10-socket-head-screw` | 2 | Wall screws for the keyholes, in plugs suited to the wall (plugs are not in the inventory) |

## Checks

`python3 tools/check_entry.py --export library/smart-sensor-node`: **PASS** with SolidCraft 0.67.1 on 2026-12-19. The build rebuilds, every parameter was walked to both ends of its range and back with no failing feature and every sketch at 0 dof, and twelve frozen checks (four parts at defaults, all-max and all-min) pass. `inspect.interference` finds nothing between any parts or screws.

Expected values are worked out by hand, feature by feature: blocks less cavities, pockets, holes, window and vent slots (each a stadium times the wall), plus ribs, pads, rails, lips, stop, lip ring and frame ring. The keyholes are the entry circle joined with each slot, layer by layer.

| Part | Defaults | All max, all min |
| --- | --- | --- |
| Wall Plate | 75756.455 mm³ | in entry.json |
| Enclosure | 138855.832 | |
| Board Carrier | 20130.416 | |
| Battery Door | 24108.481 | |

**Board, battery and assembly paths (the fit check).** For this check only, reference bodies are added after the parameter changes: the DevKitC's board (27.9 x 48.2 x 1.6 mm), its two header bodies and its two pin rows (25.4 mm apart), and the 58.2 x 32 x 13.6 mm holder. Parts are then moved along their assembly paths with `solid.move`.

| Case | Interference | Notes |
| --- | --- | --- |
| Assembled, defaults | none | header bodies on the carrier, PCB between the rails (0.4 mm), pins 0.64 mm in their slots and 1.4 mm clear of the back wall, carrier 0.3 mm in its rails, holder in its frame |
| Assembled, every parameter at its maximum | none | |
| Assembled, every parameter at its minimum | none | carrier 0.15 mm in its rails |
| Enclosure 4 and 20 mm off the wall plate | none with the wall plate | it pushes straight on |
| Carrier 50 and 101 mm below its place, door off | none | it slides up the rails with the board on it |
| Board 30 mm above its place on the carrier | none | it slides down the open slots |
| Door 4 mm down | none | the lip leaves the opening |
| Control: board 1 mm wider each side | 1, carrier and board | the rails locate the board |
| Control: holder 1.2 mm longer each side | 1, door and holder | the frame locates the holder |

## Sources and assumptions

- Espressif, ESP32-DevKitC V4 Getting Started Guide, Board Dimensions image: 48.2 mm along the headers, 54.4 mm overall with the module, 27.9 mm wide.
- Scaled from that image: header rows 25.4 mm apart.
- Adafruit 4194, 2 x AA Open Battery Holder with JST PH Connector: 58.2 x 32 x 13.6 mm.
- Keyhole from wall-hook-keyhole; M3 head (ISO 4762) and insert sizes from hardware/INVENTORY.md; clearances from fit-test-coupon.
- **Assumed** (Espressif doesn't give them): 1.6 mm board, 2.5 mm header bodies, 6 mm pins below them, 3 mm above the board's front for solder joints and pin ends. Measure your board.
- **Assumed:** the enclosure size, window and vents are proposed defaults.

## Known limits

- The sensor window is a plain opening; no sensor or its mount is modelled behind it.
- The board's module end (up to 54.4 mm) and the components on its front are not modelled; the board rails' lips sit 3 mm above the board face.
- The carrier is held up by the door: with the door off it can slide down.
- The DevKitC's USB port faces down toward the battery; it is not reachable with the node closed.
- Not checked: battery wiring, the heat from the board, how well the vents ventilate, or whether the wall plugs suit the wall.

## Reuse

Copy the header-mounted board carrier for any pin-header board with no holes, and the tongue, pocket and heel screw for any box that hangs on a wall plate.
