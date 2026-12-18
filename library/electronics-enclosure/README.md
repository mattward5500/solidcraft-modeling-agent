# Electronics enclosure

**Teaches:** driving a whole enclosure from a block of fixed board constants: the cavity, lid bosses, standoffs and port cutouts are all derived from the Raspberry Pi 4 Model B's mechanical drawing, so another board needs only a new constants block.

![preview](preview.png)

A two-part printed case. The base holds the board on four M2.5 heat-set standoffs; the lid takes four M3 x 10 screws into heat-set inserts in corner bosses. Every edge connector has a cutout, and the floor and lid have vent slots.

## Source of the board data

Official Raspberry Pi 4 Model B mechanical drawing (RP-008343-DS-1): https://datasheets.raspberrypi.com/rpi4/raspberry-pi-4-mechanical-drawing.pdf

- **Printed on the drawing and used as is:** board 85 x 56 mm, corner radius 3 mm, mounting holes 3.5 mm in from the edges at 58 x 49 mm pitch (2.7 mm diameter), connector positions along the edge (USB-C 11.2, micro HDMI 26.0 and 39.5, USB 9 and 27, Ethernet 45.75 mm) and heights above the board (Z = 3.2, 3.0, 6.0, 16.0, 13.5 mm).
- **Scaled from the drawing's outlines (about +/-0.2 mm):** each connector's face width, overhang past the board edge and total depth. The audio jack is printed as 7.5 mm from the camera connector centreline; 54.0 mm from the board's left edge comes from scaling its distance to the neighbouring mounting hole.
- **Not on the drawing:** the board's thickness (1.4 mm is the standard Pi value and an assumption here) and anything about plug mouldings. `plug_margin` covers the plug mouldings; measure your cables and your own board with calipers before printing.

## Parameters

Board constants (`pcb_*`, `hole_*`, `<port>_*`) are fixed and not in this table; change them only to fit a different board. The driving parameters:

| Name | Default | Range | Unit | Drives | Source |
| --- | --- | --- | --- | --- | --- |
| `wall` | 2 | 1.6 to 3 | mm | Side wall thickness. Range 1.6 to 3 mm. | Proposed default |
| `floor_t` | 2 | 1.6 to 3 | mm | Base floor thickness. Range 1.6 to 3 mm. | Proposed default |
| `board_gap` | 1 | 0.5 to 2 | mm | Least gap from the board's -Y and +Y edges to the inside walls; grows when a -Y connector overhangs further. Range 0.5 to 2 mm. | Proposed default; size plug_margin from your cables and fits from the fit-test-coupon |
| `standoff_h` | 5 | 4 to 8 | mm | Standoff height: room under the board for its underside parts. | Proposed default |
| `top_clear` | 2 | 1 to 5 | mm | Space between the tallest connector and the lid. | Proposed default |
| `port_clear` | 0.5 | 0.2 to 1 | mm | Least gap between a connector's front and the inside wall, so the board drops straight in. Range 0.2 to 1 mm. | Proposed default; size plug_margin from your cables and fits from the fit-test-coupon |
| `plug_margin` | 1.5 | 0.5 to 3 | mm | Room per side round each connector face in its cutout, for the mating plug's moulding. Measure your cables. Range 0.5 to 3 mm. | Proposed default; size plug_margin from your cables and fits from the fit-test-coupon |
| `lid_t` | 5 | 4.5 to 7 | mm | Lid thickness; holds the 3.3 mm counterbores. Range 4.5 to 7 mm. | Proposed default |
| `boss_wall` | 2 | 1.6 to 2.5 | mm | Wall round each M3 insert in the lid bosses; the maker's minimum is 1.6 mm. Range 1.6 to 2.5 mm. | Proposed default |
| `boss_clear` | 0.5 | 0.3 to 1.5 | mm | Least gap between a lid boss and the board's corner. Range 0.3 to 1.5 mm. | Proposed default; size plug_margin from your cables and fits from the fit-test-coupon |
| `standoff_wall` | 1.6 | 1.6 to 2.2 | mm | Wall round each M2.5 insert in the standoffs; the maker's minimum is 1.6 mm. Range 1.6 to 2.2 mm. | Proposed default |
| `tip_gap` | 0.5 | 0.3 to 1.5 | mm | Space below each screw tip. Range 0.3 to 1.5 mm. | Proposed default |
| `vent_count` | 7 | 3 to 9 | count | Vent slots in the floor and the lid (each). | Proposed default |
| `vent_w` | 2 | 1.5 to 2.5 | mm | Vent slot width; keep under 2.5 mm against fingers and tools. Range 1.5 to 2.5 mm. | Proposed default |
| `vent_pitch` | 5 | 4 to 6 | mm | Vent slot pitch. | Proposed default |
| `vent_len` | 30 | 15 to 34 | mm | Vent slot length, across the board. | Proposed default |

## How it is built

1. Board constants and driving parameters, then the derived ones: the cavity half-width grows until every connector on the -Y edge clears the wall by `port_clear`; the +X cavity end clears the Ethernet and USB faces; the corner bosses sit where they clear the board's rounded corners by `boss_clear`.
2. Base: outline block, cavity, four lid bosses (concentric with the outside corners), four standoffs on the drawing's hole pattern, M2.5 and M3 insert holes sized from the maker's tables.
3. Connector cutouts: one per connector, centred on its face and `plug_margin` larger per side.
4. Floor vents and lid vents (rectangular pattern).
5. Lid plate with four M3 counterbored screw holes.
6. A drawing-based board envelope (with its connectors) and insert envelopes, so interference and fit are measured, not assumed.
7. SolidCraft `parts.insert` screws seated on their holes, print faces set, interference run with the insert press fits declared.

## Hardware and sources

| Part (inventory id) | Qty | Role | Dimensions used | How it is modelled here |
| --- | --- | --- | --- | --- |
| `m3x5.7-heat-set-insert` | 4 | Lid boss inserts | D1 4.6, L 5.7, hole D3 4.0, wall 1.6 | Plain envelope with a 3 mm bore |
| `m3x10-socket-head-screw` | 4 | Lid screws | ISO 4762 M3 x 10 | `parts.insert` standard part |
| `m2.5x4-heat-set-insert` | 4 | Board standoff inserts | D1 4.6, L 4.0, hole D3 4.0, wall 1.6 | Plain envelope with a 2.5 mm bore |
| `m2.5x6-socket-head-screw` | 4 | Board screws | ISO 4762 M2.5 x 6 | `parts.insert` standard part |

## Check results

`python3 tools/check_entry.py --export library/electronics-enclosure`: PASS, SolidCraft 0.67.1, 2026-12-18. That run rebuilds from `build.json`, walks every driving parameter to its minimum, maximum and default with no failing feature, every sketch at 0 degrees of freedom and every body closed, and reopens the exported design.

| Check | Expected (worked by hand, see entry.json) | Measured | Result |
| --- | --- | --- | --- |
| Base (defaults) | x -49.844 to 54, y -33 to 33, z 0 to 26.4 | same within 0.002 mm | PASS |
| Lid (defaults) | x -49.844 to 54, y -33 to 33, z 26.4 to 31.4 | same within 0.002 mm | PASS |
| Board Envelope (defaults) | x -42.5 to 45.5, y -30.5 to 28, z 7 to 24.4 | same within 0.002 mm | PASS |
| Base (wall = 3 mm) | x -49.09 to 54, y -34 to 34, z 0 to 26.4 | same within 0.002 mm | PASS |
| Base (standoff_h = 8 mm) | x -49.844 to 54, y -33 to 33, z 0 to 29.4 | same within 0.002 mm | PASS |
| Lid (standoff_h = 8 mm) | x -49.844 to 54, y -33 to 33, z 29.4 to 34.4 | same within 0.002 mm | PASS |
| Interference, all 19 bodies | 0 unintended; the 8 declared press fits (4 x M2.5, 4 x M3 insert melting into its hole) | 0 unintended, 8 declared | PASS |
| Insert press-fit volume | pi/4 x (4.6^2 - 4.0^2) x 4.0 = 16.21 mm3 per M2.5 insert | 16.21 mm3 | PASS |

The volumes in entry.json are frozen from the build as regression values; only the bounding boxes were worked by hand.

## Print test

Not printed yet. Print the base first, and drop your Pi in before printing the lid. Record printer, material, nozzle, layer height, orientation and the measured fit here.

## Known limits

- The cutout sizes depend on scaled connector widths (+/-0.2 mm) and on `plug_margin`; neither has been tested with a real board or cables.
- Board thickness is assumed. Parts on the underside of the board are assumed to fit in `standoff_h`; check against your board (the drawing is a top view).
- Thermal performance is not tested. Vents are a rough guess, and a Pi 4 under load may need a heatsink or fan.
- The camera, display and GPIO header areas are not cut out; the header sits under the lid with `top_clear` of room.
- Heat-set insert dimensions are the maker's table, not supplier CAD; print and fit one insert first, using clearances from the fit-test-coupon.
- Printed in the base's orientation (floor down) and the lid's (plate down); check each against your slicer.
