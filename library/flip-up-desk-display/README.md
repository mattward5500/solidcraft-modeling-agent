# Flip-up desk display

**Teaches:** routing a flat cable across a hinge without pinching or stretching it. The hinge axis lies in the ribbon's own plane, the hinge is split into two lap hinges with the ribbon crossing the axis between them, and the ribbon drops straight down at the axis into a connector placed under it. Its length then changes only by the small bend at the axis (2.2 mm over the whole swing), and every part stays at least `slot_clear` from it at every angle. Also shows:
- a stop at each end of the swing with no extra parts: the carrier's back rests on the lid when closed, and a tail on each hinge tab lands on the lid when upright;
- the display held by its outline, resting on two ledges under its panel's rim, and clamped by a bezel over its glass, so none of its unconfirmed mounting threads are used.

![preview](preview.png)

![exploded](exploded-preview.png)

The preview is at the default swing, 75 deg; the exploded preview is upright (90 deg).

Status: `validated_cad` (builds, parameter walk and 18 frozen checks pass, every volume and box worked by hand, ribbon and swing checked). Not printed yet.

## Subassemblies

Each is saved as an editable design in `subassemblies/` (`<name>.json`) with its build script (`<name>.build.json`); every script carries the full parameter set.

| Subassembly | Parts | Interface |
| --- | --- | --- |
| `carrier` | Carrier, Bezel | The display in its pocket under the bezel; two hinge tabs with inserts on the axis; the ribbon slot in the end wall at Z = 0 |
| `base` | Base Tray, Base Lid | The Pi 4 on four standoffs; two cheeks on the axis; the ribbon slot in the lid at Y = 0, over the Pi's DSI connector |

## Parts

| Part | Body | Process | Notes |
| --- | --- | --- | --- |
| Carrier | `Carrier` | PETG, printed | Pocket for the display, two side ledges, four bezel bosses, the ribbon slot in its end wall, two hinge tabs with stop tails |
| Bezel | `Bezel` | PETG, printed | Plate over the display's rim with a window 2 mm beyond the viewing area |
| Base tray | `Base Tray` | PETG, printed | Floor, walls, four corner blocks with inserts, four Pi standoffs with M2.5 inserts, USB-C cutout, rear notch for USB and Ethernet |
| Base lid | `Base Lid` | PETG, printed | Plate with two hinge cheeks, the ribbon slot and four counterbored screw holes |
| Raspberry Pi Touch Display 2 (5 inch), Raspberry Pi 4 Model B, 15-way FFC, display power lead | (reference only) | bought | The FFC is the 15-way to 15-way one for a Pi 4 |

## How the ribbon crosses the hinge

The hinge axis is the datum: X along it, Y = 0 and Z = 0 on it. Inside the carrier the ribbon lies flat on the display panel's back in the plane Z = 0 (the panel's back is 0.1 mm above it), so the ribbon itself crosses the axis. From the display's connector it runs along the display's own rear channel to the top edge, out through a slot in the carrier's end wall, across the axis between the two hinges, and straight down through a slot in the lid into the Pi's DSI connector. The Pi's left edge is placed so that connector sits directly under the axis.

- Closed (swing 0), the ribbon turns 90 deg at the axis; upright (90), it runs straight. The bend never exceeds 90 deg, and the carrier's end wall stays `bend_r` + 1.5 mm from the axis, so the bend has room for `bend_r`.
- The route from the DSI connector to the display's frame is 44.6 mm closed and 46.7 mm upright. Fit the ribbon so it is just slack upright; closed, the 2.2 mm it gains bows into the open space above the Pi's DSI connector.
- From connector to connector the route is about 145 mm (46.7 mm here plus about 97 mm along the display's channel). The length of the cable in the box is not published: check yours.
- The display's power lead (GPIO pins 2 and 6 to its J1) also crosses here, through the same slots. It is not modelled.

## Location and retention (kept separate)

| Joint | Located by | Held by |
| --- | --- | --- |
| Display in carrier | Its outline in the pocket, `disp_clear` per side; its panel's rim on two ledges | The bezel over its glass rim |
| Bezel to carrier | The four screws in the boss inserts | Four M3 x 8 |
| Carrier to base | The two M3 x 10 shanks on the axis, tab and cheek side by side | The screws clamping each tab to its cheek across `hinge_gap` (friction, untested) |
| Pi 4 in tray | Its four holes on the standoffs' screws | Four M2.5 x 6 into M2.5 x 4.0 inserts (as [electronics-enclosure](../electronics-enclosure/)) |
| Lid to tray | The four screws | Four M3 x 6 into the corner blocks' inserts |

## Swing test: the ribbon and the pinch points

Run with the display, the Pi (board with holes, ports, header, DSI connector) and the ribbon added as reference bodies after the parameter changes, at every 15 deg from closed to upright. The ribbon is drawn as a 0.3 mm band, 16 mm wide, with a `bend_r` bend at the axis.

| Swing | Interference | Ribbon to carrier, lid | Ribbon to bezel, tray | Carrier to lid |
| --- | --- | --- | --- | --- |
| 0 (closed) | none | 0.75, 0.75 | 3.1, 4.85 | 0 (resting on it) |
| 15, 30, 45, 60, 75 | none | 0.75, 0.75 | 3.1, 4.85 | 0.2 (the hinge gap) |
| 90 (upright) | none | 0.75, 0.75 | 3.1, 4.85 | 0 (tails on the lid) |
| Every parameter at its maximum, 0 to 90 | none | 1.5, 1.5 | 3.1, 4.85 | 0, then 0.4, then 0 |
| Every parameter at its minimum, 0 to 90 | none | 0.5, 0.5 | 3.1, 4.85 | 0, then 0.1, then 0 |
| Control: a 12.5 mm bend at swing 0 | carrier and ribbon, 7.2 mm³ | | | |

The ribbon's nearest part is always the slot it passes through, at `slot_clear`, at every angle: no two faces ever close on it. Carrier and base meet only at the two stops and the hinge faces, all outside the ribbon's 17.5 mm band. The control, a bend larger than the end wall leaves room for, shows the check catches it.

## Parameters

| Name | Default | Range | Unit | Source |
| --- | --- | --- | --- | --- |
| `swing` | 75 | 0 to 90 | deg | The two stops |
| `bend_r` | 5 | 4 to 8 | mm | Proposed: no bend radius is published for the Pi's FFC |
| `slot_clear` | 0.75 | 0.5 to 1.5 | mm | Gap round the ribbon in both slots |
| `disp_clear`, `ledge_clear`, `floor_gap` | 0.3, 0.5, 0.5 | see entry.json | mm | Round the display; `disp_clear` from [fit-test-coupon](../fit-test-coupon/) |
| `knuckle_r`, `tab_t`, `cheek_t`, `hinge_gap` | 5, 7, 4, 0.2 | see entry.json | mm | Hinge; the tab holds the M3 x 5.7 insert |
| `standoff_h` | 6 | 5.5 to 8 | mm | Holds the M2.5 insert and the screw's tip gap |
| `plug_margin`, `port_clear`, `top_clear` | 1.5, 0.5, 0.5 | see entry.json | mm | As electronics-enclosure |
| Walls, floors, bezel, bosses, lid | | see entry.json | mm | Proposed defaults |

Derived: the carrier's back (`z_cb`) is the display's depth below the ribbon plane, and the lid's top is set to it, so the carrier rests on the lid closed; the tails reach `-z_cb` from the axis, so they land on the lid at 90 deg. The Pi's height follows from the lid and its 16 mm USB stack.

## Print orientation

- **Carrier:** on its back. The ledges and bosses stand up from the bed; the hinge tabs print as vertical plates.
- **Bezel:** face down.
- **Base tray:** on its floor.
- **Base lid:** on its underside; the cheeks stand up.

## Assembly sequence

1. Heat-set the inserts: four in the bezel bosses, two in the hinge tabs, four M3 in the tray's corner blocks and four M2.5 in its standoffs.
2. Fit the FFC to the display's connector, lay it along the display's rear channel and out past its top edge.
3. Drop the display into the carrier, feeding the ribbon through the end wall slot, and screw the bezel down with four M3 x 8.
4. Screw the Pi to its standoffs with four M2.5 x 6.
5. Feed the ribbon down through the lid's slot into the Pi's DSI connector, with the power lead from GPIO pins 2 and 6 alongside it, and screw the lid down with four M3 x 6.
6. Hang the carrier's tabs inside the cheeks and fit the two M3 x 10. Tighten them until the carrier holds its angle.

## Hardware

| Part | Qty | Role |
| --- | --- | --- |
| `m3x5.7-heat-set-insert` | 10 | Bezel bosses, hinge tabs, tray blocks |
| `m2.5x4-heat-set-insert` | 4 | Pi standoffs |
| `m3x10-socket-head-screw` | 2 | Hinge screws |
| `m3x8-socket-head-screw` | 4 | Bezel |
| `m3x6-socket-head-screw` | 4 | Lid |
| `m2.5x6-socket-head-screw` | 4 | Pi |

## Checks

`python3 tools/check_entry.py --export library/flip-up-desk-display`: **PASS** with SolidCraft 0.67.1 on 2026-12-19. The build rebuilds, every parameter was walked to both ends of its range and back with no failing feature and every sketch at 0 dof, and 18 frozen checks pass (four parts at defaults, all-max and all-min, and the carrier, bezel and lid closed and upright). `inspect.interference` finds nothing between the parts.

Every volume and box is worked by hand (hand.py), including the carrier's box turned by the swing, and matches the build.

| Part | Defaults (mm³) | Box (mm) |
| --- | --- | --- |
| Carrier | 83569.714 | x ±53.83, y -53.882 to 8.497, z -13.687 to 150.849 |
| Bezel | 20600.378 | x ±53.83, y -37.055 to 3.872, z 7.12 to 151.496 |
| Base Tray | 42890.057 | x ±52.63, y -87 to 7, z -45.07 to -19.17 |
| Base Lid | 50242.321 | x ±52.63, y -87 to 7, z -19.17 to 5 |

## Sources and assumptions

- Raspberry Pi Touch Display 2, 5 inch, product brief RP-010430-MM: the drawing gives the outline, viewing area, depths, rear frame and cable channel. Its note says the dimensions are approximate and for reference only.
- Raspberry Pi documentation, Touch Display 2: the 15-way to 15-way FFC for a Pi 4; power from GPIO pins 2 and 6.
- Raspberry Pi 4 Model B product brief RP-008344-DS: board, holes and ports; the DSI connector's position along the left edge (20.5 mm dimensioned, the rest scaled).
- Molex Premo-Flex FFC tech guide 987652-1121: 0.27 mm insulated thickness for 1.00 mm pitch Flexible cable.
- The Adafruit Articulated Pi Display V2 Mount guide was used only for which parts such a mount has. No geometry or files were taken from it.
- **Assumed:** ribbon 16 mm wide and 0.3 mm thick; DSI connector 5.5 mm tall; viewing area centred on the outline (as drawn); the ribbon leaves the display's connector along its rear channel towards the top edge, so the hinge is on the display's top edge and the picture is turned 180 deg in software; board 1.4 mm thick.

## Known limits

- The display's own mounting brackets and standoffs are not used; it is held by its outline and glass.
- The hinge's friction comes from the two screws closing `hinge_gap`; whether it holds the display at every angle is untested.
- The bend radius is a proposal, not a cable maker's figure. The ribbon is checked as an ideal bend; its real shape near the axis will differ.
- Closed, the carrier reaches about 68 mm past the base's back edge, resting on the lid.
- Tipping, hinge wear and the ribbon's flex life are not checked.
- Not print tested.
