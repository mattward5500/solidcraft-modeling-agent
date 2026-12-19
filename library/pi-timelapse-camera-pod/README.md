# Pi timelapse camera pod

**Teaches:** building an assembly on one datum part, so a master dimension holds when the rest changes. The tripod plate carries the camera carrier and the enclosure separately. The lens centreline depends only on `lens_z` and the carrier, so moving the Pi (`standoff_h`) changes the enclosure and the ribbon's path and nothing else. Each board sits on pins through its own holes and is trapped by posts on the part that closes over it, as in [raspberry-pi-4-case-with-fan](../raspberry-pi-4-case-with-fan/).

![preview](preview.png)

![exploded](exploded-preview.png)

Status: `validated_cad` (builds, parameter walk and 25 frozen checks pass, fit and ribbon path checked). Not printed yet.

## Subassemblies

Each one is saved as its own editable design in `subassemblies/` (`<name>.json`), with the script that builds it (`<name>.build.json`). Every script carries the full parameter set, so a part keeps its interfaces when it's edited alone.

| Subassembly | Parts | Interface to the rest |
| --- | --- | --- |
| `tripod-mount` | Tripod Plate | The datum. A captive 1/4-20 nut underneath, two inserts for the enclosure, two for the carrier |
| `enclosure` | Base, Lid | Two M3 x 8 down through the floor into the plate; a ribbon slot in its +X wall |
| `camera-carrier` | Camera Front, Camera Back | Two M3 x 8 through its foot into the plate; the lens axis at Y 0, Z `lens_z` |

## Parts

| Part | Body | Process | Notes |
| --- | --- | --- | --- |
| Tripod plate | `Tripod Plate` | PETG, printed | Hex pocket for the nut, opening upward under the enclosure; 6.6 mm hole for the tripod screw |
| Base | `Base` | printed | Pi Zero 2 W on four locating pins; mini HDMI and micro USB cutouts on -Y, micro SD on -X, the ribbon slot on +X |
| Lid | `Lid` | printed | Four clamp posts over the pins; four counterbored M3 x 10 into the corner bosses |
| Camera front | `Camera Front` | printed | Window plate with the lens opening, four standoffs with pins for the camera, two side walls with inserts, and a foot |
| Camera back | `Camera Back` | printed | Cover with two clamp posts over the camera's upper pins; two M3 x 8 into the side walls |
| Raspberry Pi Zero 2 W, Camera Module 3, ribbon | (reference only) | bought | Use a Zero camera ribbon (22 to 15 way) |

## Location and retention (kept separate)

| Joint | Located by | Held by |
| --- | --- | --- |
| Nut in the plate | The hex pocket, `nut_clear` per flat | The base's floor over the pocket |
| Enclosure on the plate | The plate's top and the two screw holes | Two M3 x 8 into plate inserts |
| Carrier on the plate | The plate's top and the two foot holes | Two M3 x 8 into plate inserts |
| Pi in the base | Four pins through its holes | Four lid posts `clamp_gap` above it, less than `pin_proud` |
| Camera in the carrier | Four pins through its 2.2 mm holes, on standoffs behind the window | Two back cover posts at the upper holes, and the back cover behind its ribbon connector |

## Parameter test: what stays fixed

| Case | Lens centreline (Y, Z) | Tripod Plate and Camera Front | Base and Lid | Ribbon |
| --- | --- | --- | --- | --- |
| Before: `standoff_h` 4 | 0, 40 | same box and volume as defaults | 2 mm lower | clear |
| Defaults: `standoff_h` 5 | 0, 40 | | | clear |
| After: `standoff_h` 8 | 0, 40 | same box and volume as defaults | 3 mm taller | clear |

The lens axis was measured from the reference lens body in each case. Tripod Plate and Camera Front have the same frozen box and volume at `standoff_h` 4, 5 and 8 (in entry.json). Only `lens_z` moves the lens: its range, 38 to 50, keeps the camera's bottom edge at least 3.5 mm above the Pi's camera connector at every `standoff_h`, so the ribbon can turn.

## Parameters

| Name | Default | Range | Unit | Source |
| --- | --- | --- | --- | --- |
| `lens_z` | 40 | 38 to 50 | mm | Master dimension: lens axis above the tripod face |
| `tp` | 8 | 7 to 10 | mm | Holds the 5.6 mm nut with 2.1 mm under it |
| `standoff_h` | 5 | 4 to 8 | mm | How high the Pi sits; at 4 the base screws' heads still clear the Pi by 1 mm |
| `ribbon_gap` | 4 | 3 to 8 | mm | Gap between the enclosure and the camera back, where the ribbon turns |
| `lens_hole_d` | 8 | 6.5 to 10 | mm | Lens window |
| `pin_clear`, `clamp_gap`, `pin_proud` | 0.2, 0.2, 1 | see entry.json | mm | Pins and posts, as raspberry-pi-4-case-with-fan; clearances from [fit-test-coupon](../fit-test-coupon/) |
| `cam_clear`, `block_clear`, `back_clear` | 0.3, 0.5, 0.3 | see entry.json | mm | Gaps round the camera board, its sensor block and its ribbon connector |
| `nut_x` | 0 | -5 to 5 | mm | Moves the tripod point along X; the base screw inserts at 15 mm set the range |
| Enclosure and carrier walls, lid, foot | | see entry.json | mm | Proposed defaults |

## Print orientation

- **Tripod plate:** on its underside.
- **Base:** on its floor.
- **Lid:** upside down, on its top face.
- **Camera front:** upright, on the foot and the bottoms of the walls. The camera pins print sideways (1.8 mm, short); print them slowly.
- **Camera back:** on its outer face.

## Assembly sequence

1. Heat-set the inserts: two in the plate for the enclosure and two for the foot, four in the base's corner bosses, two in the carrier's side walls.
2. Drop the 1/4-20 nut into the plate's pocket.
3. Screw the base to the plate with two M3 x 8 from inside; the floor now holds the nut.
4. Fit the ribbon to the Pi's camera connector and drop the Pi onto its pins, feeding the ribbon out through the +X slot.
5. Fit the lid: four M3 x 10.
6. Fit the ribbon to the camera, press the camera onto its pins in the front, and fit the back with two M3 x 8.
7. Screw the carrier's foot to the plate with two M3 x 8, folding the ribbon down and back between them.

## Hardware

| Part | Qty | Role |
| --- | --- | --- |
| `m3x5.7-heat-set-insert` | 10 | Four corner bosses, four in the plate, two in the side walls |
| `m3x10-socket-head-screw` | 4 | Lid to base |
| `m3x8-socket-head-screw` | 6 | Base to plate, foot to plate, back to side walls |
| `1-4-20-hex-nut` | 1 | Tripod nut (new in hardware/INVENTORY.md) |

## Checks

`python3 tools/check_entry.py --export library/pi-timelapse-camera-pod`: **PASS** with SolidCraft 0.67.1 on 2026-12-19. The build rebuilds, every parameter was walked to both ends of its range and back with no failing feature and every sketch at 0 dof, and 25 frozen checks pass (five parts at defaults, all-max, all-min, and the before and after cases). `inspect.interference` finds nothing between the parts.

Every bounding box, and the plate's, camera front's and camera back's volumes, are worked by hand (hand.py) and match the build. The base and lid volumes are frozen from the build, as in electronics-enclosure.

| Part | Defaults (mm³) | Box (mm) |
| --- | --- | --- |
| Tripod Plate | 33618.172 (hand) | x -40.571 to 69.066, y -19.8 to 19.8, z 0 to 8 |
| Base | 12058.840 (build) | x -40.571 to 40.571, y -18.5 to 18.5, z 8 to 21.9 |
| Lid | 14967.908 (build) | z 16.6 to 26.9 |
| Camera Front | 11395.664 (hand) | x 47.571 to 69.066, y -19.8 to 19.8, z 8 to 51.862 |
| Camera Back | 3172.415 (hand) | x 44.571 to 50.871, z 25.5 to 51.862 |

**Fit.** For this check only, reference bodies are added after the parameter changes: the Pi (outline with holes, mini HDMI, two micro USB, micro SD, camera connector), the camera (board with holes, sensor block, lens, ribbon connector), the ribbon (a 1 mm band, 16 mm wide, dropping from the camera's connector and running back into the Pi's) and the nut.

| Case | Interference | Nearest |
| --- | --- | --- |
| Defaults, `standoff_h` 4, `standoff_h` 8 | none | Pi on its standoffs, lid posts 0.2 above it; camera on its standoffs, back posts 0.2 behind it; ribbon 0.5 from the lid posts; sensor block 0.5 behind the window |
| Every parameter at its maximum | none | ribbon 0.25 from the lid posts |
| Every parameter at its minimum | none | lens 0.375 inside the window |
| Lid lifted 3 mm; camera back pulled back 3 mm | none | each lifts straight off its pins |
| Pi lifted 0.25 mm; camera pulled back 0.25 mm | lid and Pi, 3.56 mm³; back and camera, 1.18 mm³ | each board is held |
| Control: lens 1.2 mm larger radius | window and lens, 4.76 mm³ | the check catches a lens that doesn't fit |

While building, the first camera connector width (20 mm) hit the lower pins; the pads round the lower holes leave 16.25 mm, so the connector is taken as 17 mm, an assumption.

## Sources and assumptions

- Raspberry Pi Zero 2 W mechanical drawing RP-008358-DS-1: 65 x 30, holes 3.5 in at 58 x 23, mini HDMI centre 12.4, micro USB centres 41.4 and 54 from the left edge.
- Raspberry Pi Camera Module 3 product brief, physical specification: board 25 x 23.862 x 1.12, 2.2 mm holes with 4.75 mm pads, lens 5.75 mm, lens front 6.98 ahead of the board, 10.8 mm sensor block, 11.3 overall depth (so the connector is 3.2 deep), connector 5.71 tall. The brief says the board and holes are as Camera Module 2.
- 1/4-20 hex nut: Lawson Products 91105, 7/16 in across flats, 7/32 in thick, ANSI B18.2.2.
- The Adafruit Pi Timelapse Case guide was used only for which parts such a pod has and how they go together. No geometry or files were taken from it.
- **Scaled from the drawings:** the Zero's connector widths and overhangs, its micro SD and camera connector positions; the camera's hole pattern (21 x 12.5 mm, 2 mm in) and lens height (14.5 mm up).
- **Assumed:** the Zero's board thickness (1.4), hole diameter (2.75), corner radius (3) and connector heights; the camera's sensor block centred on the lens; its ribbon connector at the bottom edge, 17 mm wide.

## Known limits

- Check the scaled and assumed values against your own boards before printing, starting with the camera connector and the Zero's hole diameter.
- The ribbon's bend radius is not modelled; the drop is at least 3.5 mm.
- Weight and tipping on a tripod are not checked.
- Not print tested.
