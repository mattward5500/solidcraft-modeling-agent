# Desktop air-quality monitor

**Teaches:** splitting a product so one bought module can be swapped without touching the exterior. The sensor module's three size parameters drive only the tray's cradle. The tray sits at a fixed depth set by the largest module in the range, the module's centreline and the vents do not depend on those parameters, and two air-path keep-out boxes make the interference check prove the air path is clear.

![preview](preview.png)

![exploded](exploded-preview.png)

Status: `validated_cad` (builds, parameter walk, frozen checks, swap test and assembly paths pass). Nothing is print tested and no airflow, sensor accuracy or thermal performance has been tested.

## Parts

| Part | Body | Process | Notes |
| --- | --- | --- | --- |
| Front shell | `Front Shell` | printed | Open at the back. Five slots in the bottom wall (air in) and five in the top wall (air out). Four rail-rib pairs and four stop blocks on the side walls. Two insert pads at the back rim. |
| Sensor tray | `Sensor Tray` | printed | Plate with four tongues. Cradle on the front face for the sensor module. Four standoffs with inserts on the back for the controller board. |
| Rear cover | `Rear Cover` | printed | Plate with a locating lip, notched round the pads. A notch open to its bottom edge for the USB cable. Two counterbored screw holes. |
| Sensor module | `Sensor Module (ref)` | bought | PMS5003 envelope by default (50 x 38 x 21 mm). The swap. |
| Controller board | `Controller Board (ref)`, `Board Components (ref)` | bought | Assumed envelope: 52 x 28 x 1.6 mm, 6 mm of tall parts. |
| USB plug and cable | `USB Plug (ref)`, `USB Cable (ref)` | bought | Assumed right-angle USB-C plug, 12 x 7 x 14 mm, 4.5 mm cable. |
| Air path keep-outs | `Air Path In (ref)`, `Air Path Out (ref)` | none | Boxes from each sensor port to the shell's inner floor and ceiling. Not parts: they exist so interference proves the path is clear. |

## Location and retention (kept separate)

| Joint | Located by | Held by |
| --- | --- | --- |
| Tray to shell | Four tongues between four rib pairs, `carrier_clear` per side; stop blocks at the front | The cover's lip and plate behind it (the tray cannot slide back: its tongues reach to the stop blocks, the cover keeps it there) |
| Sensor module to tray | Rails on both sides, `sm_clear` per side; rests under it | Lips over its front face; it slides in from the top, with the tray out of the shell |
| Controller board to tray | Four standoffs | Four M2.5 x 6 screws into four M2.5 x 4.0 inserts |
| Cover to shell | The lip in the opening, `cover_clear` per side | Two M3 x 8 into inserts in the pads |
| USB cable | Plug on the board's lower edge, cable through the notch, `usb_clear` per side | The board; the notch only guides the cable and gives it no strain relief (see limits) |

## Shared parameters

| Parameter | Drives |
| --- | --- |
| `in_w`, `in_h`, `in_d`, `wall` | Shell, cover, tray plate and tongue positions, pads, vent height |
| `sm_l`, `sm_w`, `sm_h` | **Only** the tray's cradle (rails, lips, rests), the sensor reference body and the air-path boxes |
| `sm_clear` | Cradle rails and rests |
| `carrier_clear` | Rib pairs on the shell and the tray's tongues |
| `cover_clear` | Cover lip and pad notches |
| `usb_clear` | The cover's cable notch |

Fixed spec constants (all derived parameters in the build, each with its source in its comment): the tray's front face is at `ty = wall + sm_h_max + front_gap`, with `sm_h_max` the largest module (25 mm), so a swap never moves the tray, the board, the cover or the cable. The module's centre is `zc = wall + in_h/2`, so its air-path centreline is on the shell's mid-height whatever its length.

## Parameters

| Name | Default | Range | Unit | Source |
| --- | --- | --- | --- | --- |
| `in_w` | 80 | 70 to 100 | mm | Proposed default |
| `in_h` | 100 | 90 to 120 | mm | Proposed default |
| `in_d` | 52 | 52 to 70 | mm | Proposed default |
| `wall` | 2.4 | 2 to 3.2 | mm | Proposed default |
| `sm_l` | 50 | 40 to 60 | mm | Plantower PMS5003 manual; range proposed |
| `sm_w` | 38 | 30 to 45 | mm | Plantower PMS5003 manual; range proposed |
| `sm_h` | 21 | 15 to 25 | mm | Plantower PMS5003 manual; range proposed |
| `sm_clear` | 0.5 | 0.3 to 1 | mm | Proposed default |
| `carrier_clear` | 0.3 | 0.15 to 0.5 | mm | From [fit-test-coupon](../fit-test-coupon/) |
| `cover_clear` | 0.3 | 0.15 to 0.5 | mm | From fit-test-coupon |
| `usb_clear` | 1 | 0.5 to 2 | mm | Proposed default |
| `vent_w` | 2.4 | 1.5 to 3 | mm | Proposed default |
| `vent_pitch` | 7 | 5 to 9 | mm | Proposed default |

## Before and after: swapping the sensor module

`python3 swap-test.py` rebuilds the model, changes only `sm_l`, `sm_w` and `sm_h`, and measures what must stay fixed and what may change.

| Quantity | Default (50 x 38 x 21) | Largest (60 x 45 x 25) | Smallest (40 x 30 x 15) | Must |
| --- | --- | --- | --- | --- |
| Front Shell volume, bbox | 67941.033, X ±42.4, Y 0 to 54.4, Z 0 to 104.8 | identical | identical | not change |
| Rear Cover volume, bbox | 45739.656, Y 50.4 to 59.4 | identical | identical | not change |
| Module centre Z, X | 52.4, 0 | 52.4, 0 | 52.4, 0 | not change |
| Tray front face Y | 29.4 | 29.4 | 29.4 | not change |
| Sensor Tray volume | 24202.608 | 26262.608 | 22076.608 | change (cradle) |
| Interference pairs, all bodies incl. both air-path boxes | 0 | 0 | 0 | be 0 |
| Inlet and outlet open area under the port | 161.9 of 476.0 mm² (34 %) | 250.4 of 735.0 (34 %) | 78.2 of 220.0 (36 %) | stay above 0 |

The open area is the port footprint (`port_w` x `sm_h - 4`) minus the wall left in the way, measured with a probe body run through the wall under each air path. It is a geometric number, not an airflow result.

## Print orientation and splits

- **Front shell:** on its front face (Y = 0), open back up. The vents are vertical slots in vertical walls; the pads and ribs stand up from the side walls.
- **Sensor tray:** on its back face, standoffs on the bed, cradle and lips up. The lips overhang 1.5 mm.
- **Rear cover:** on its outer face, lip up. The counterbores face the bed.
- **Splits:** the tray is separate so the module and board come out the back and the shell's exterior never changes.

## Assembly sequence

1. Heat-set the inserts: two M3 x 5.7 in the pads, four M2.5 x 4.0 in the standoffs.
2. Slide the sensor module into the tray's cradle from the top, until it rests on the rests.
3. Screw the controller board onto the standoffs with four M2.5 x 6. Plug in the right-angle USB-C plug.
4. Push the tray into the shell from the back, tongues in the rib pairs, until the tongues touch the stop blocks.
5. Lay the USB cable in the cover's notch and fit the cover with two M3 x 8.

To swap the module: remove the cover (the cable stays plugged in), pull the tray straight out the back, slide the module out the top of its cradle.

## Hardware

| Part | Qty | Role |
| --- | --- | --- |
| `m3x8-socket-head-screw` | 2 | Cover |
| `m3x5.7-heat-set-insert` | 2 | Cover pads |
| `m2.5x6-socket-head-screw` | 4 | Controller board |
| `m2.5x4-heat-set-insert` | 4 | Standoffs |

## Checks

`python3 tools/check_entry.py --export library/desktop-air-quality-monitor`: see the status line above for the result on 2026-12-19 with SolidCraft 0.67.1. Every parameter is walked to both ends of its range and back with no failing feature, every sketch at 0 dof and every body closed. Fifteen frozen checks (three parts at defaults, all-max, all-min, swap-max, swap-min) compare volume and bounding box.

Hand check at the defaults (the arithmetic is in entry.json): Front Shell 67941.03 mm³ (block 483454.98 less cavity 416000, two-wall vent slots 10 x 126.06, plus ribs 768, stops 130.56, pads 1024, less insert holes 175.93); Sensor Tray 24202.61; Rear Cover 45739.66. All three match the measured values.

`inspect.interference` across every body, with the screws, finds nothing at the defaults or in the swap cases. With every parameter at its maximum or minimum the printed parts and reference bodies still clear each other; only the screws interfere (8 pairs each), because `parts.insert` places them at the defaults' numbers and they do not follow the parameters. Re-place them after changing the shell's size.

| Assembly path | Interfering pairs |
| --- | --- |
| Cover 10 mm off, cable and tray in place | 0 |
| Cover 70 mm off; tray 0, 10, 25, 70 mm out along its rails | 0 each |
| Tray 70 mm out and the module 80 mm up out of its cradle | 0 |
| Control: tray 2 mm too far forward | 1 (shell and tray) |
| Control: module 1 mm wider each side | 1 (tray and module) |

The two controls show the check can fail.

## Sources and assumptions

- Plantower PMS5003 manual: 50 x 38 x 21 mm physical size ([DigiKey-hosted copy](https://www.digikey.jp/htmldatasheets/production/2903006/0/0/1/pms5003-series-manual.html)). That page lists no mounting holes, port positions or connector.
- AirGradient, [The AirGradient builds overview](https://www.airgradient.com/documentation/kb/kb-diy-the-airgradient-builds-overview): used only to see which boards, sensor modules and enclosure files each build has. No STL, dimension or geometry was taken from it, and none was fetched.
- **Assumed:** the sensor's air ports are centred on its two end faces, `sm_w - 10` mm wide; the controller board is 52 x 28 x 1.6 mm with holes 46 x 22 mm and 6 mm of tall parts; the plug and cable above. Replace them with your parts' drawings.
- **Assumed:** the enclosure size, vents and cradle are proposed defaults.

## Known limits

- The sensor's own mounting holes and port positions are unknown here: it is held by its edges, not by holes, and the ports are an assumption.
- The cover's cable notch guides the cable but gives no strain relief; a cable tie or clip is not modelled.
- No airflow, recirculation or heat from the board is tested. The vents' open area is geometry only.
- The board screws and cover screws are placed at the defaults' numbers: change parameters after the build, as the checks do.
- The module's bottom rests cover 3 mm of each side; a module whose ports are wider than `sm_w - 6` needs different rests.

## Subassemblies

`subassemblies/housing-build.json` (shell, cover, cover screws) and `subassemblies/sensor-tray-build.json` (tray, sensor, board, plug, cable, air paths, board screws) each rebuild alone from the same parameters. Run them with `solidcraft run <file> --save <name>.json`.

## Reuse

Copy the tray-and-cradle split for any product with a swappable module, the fixed-depth-from-the-largest-module rule, and the air-path keep-out boxes for any vented product.
