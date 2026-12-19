# Arduino UNO R3 bumper

**Teaches:** placing a board from its maker's drawing. Hole positions come from the drawing's own dimensions, connector openings are sized from the drawing plus a clearance that covers what it doesn't dimension, and a screw is left out where its head would land on a part.

![preview](preview.png)

## What it is for

Protecting the underside and edges of an Arduino UNO R3 (SKU A000066) on a bench. The board sits on four standoffs inside a low wall and is held by three M3 screws into heat-set inserts. The USB-B and DC jack run out through open-topped notches in the end wall, so the board drops straight in. It is a starting point for a UNO enclosure: add a lid or mounting tabs to the same tray.

## Dimensions from Arduino

| Dimension | Value | Source | Used for |
| --- | --- | --- | --- |
| Mounting holes | 4 × Ø3.20 mm (126 mil) | Arduino UNO R3 datasheet A000066, section 5.4 Board Outline & Mounting Holes | Hole size; M3 screws pass |
| USB-side hole | 15.24 mm (600 mil) from the USB edge, 2.54 mm (100 mil) from the header edge | Same drawing | `hx_tl`, `hy_tl` |
| Far-end holes | 66.04 mm (2600 mil) from the USB edge; 17.78 and 45.72 mm (700, 1800 mil) from the header edge | Same drawing | `hx_r`, `hy_r1`, `hy_r2` |
| Jack-side hole, Y | 50.80 mm (2000 mil) from the header edge | Same drawing | `hy_bl` |
| Board size | 68.6 × 53.4 mm | Arduino store, UNO Rev3 tech specs | `board_l`, `board_w`, the pocket |

The drawing's view is marked Scale 1:1. Four values are not dimensioned on it, so they are scaled from that view against its 66.04 and 50.80 mm dimensions, about 0.3 mm uncertain:

| Scaled dimension | Value | Used for |
| --- | --- | --- |
| Jack-side hole, X | 14.0 mm from the USB edge; 13.97 mm (550 mil) used | `hx_bl` |
| USB-B body | 9.3 to 21.6 mm from the header edge, 6.8 mm past the board edge | `usb_y0`, `usb_y1`; the reference USB in the fit check |
| DC jack body | 41.8 to 51.0 mm from the header edge, 1.8 mm past the board edge | `jack_y0`, `jack_y1`; the reference jack |

`conn_clear` (1 mm by default) covers that uncertainty round both connectors.

## Parameters

| Name | Default | Range | Unit | Drives | Source |
| --- | --- | --- | --- | --- | --- |
| `pcb_t` | 1.6 | 1.4 to 1.8 | mm | Board thickness; sets the board top and the wall height | Proposed default: Arduino gives no board thickness |
| `board_clear` | 0.5 | 0.3 to 1 | mm | Gap all round the board inside the wall | From [fit-test-coupon](../fit-test-coupon/) |
| `conn_clear` | 1 | 0.6 to 1.5 | mm | Gap round the USB-B and DC jack in the notches, and below them | Proposed default: covers the scaling |
| `wall` | 2 | 1.6 to 3 | mm | Wall thickness | Proposed default |
| `floor_t` | 2 | 2 to 3 | mm | Floor thickness | Proposed default |
| `standoff_h` | 4 | 4 to 8 | mm | Standoff height, room for through-hole leads under the board | Proposed default: Arduino gives no lead length |
| `lip` | 1.5 | 0.5 to 3 | mm | Wall height above the board's top face | Proposed default |

Derived parameters: the board size and seven hole and connector positions above, `zs = floor_t + standoff_h` (board underside), `zb = zs + pcb_t` (board top), `ht = zb + lip` (wall top), `standoff_d = 8` (the 4.6 mm insert plus 1.6 mm each side), `insert_hole_d = 4`. `floor_t + standoff_h` is at least 6 mm across the ranges, more than the 5.7 mm insert.

## How it is built

`generate.py` writes `build.json`. The board's corner at the USB end, on the edge away from the digital header, is X = 0, Y = 0; the floor's underside is Z = 0.

1. Seven driving parameters and eighteen derived ones.
2. **Outer Outline** on XY, extruded `ht`. This makes the body Bumper. **Pocket Outline** at `floor_t` cuts the inside out down to the floor.
3. **Standoff Outlines**: four `standoff_d` circles at the holes, joined `standoff_h` up from the floor. Where a standoff runs into the wall it merges with it.
4. **Insert Hole USB**, **Insert Hole Far 1** and **Insert Hole Far 2**: 4 mm holes down through three standoffs and the floor. The standoff by the DC jack has none.
5. **Connector Notches** on YZ outside the end wall: two rectangles, each connector's width plus `conn_clear` a side, from `conn_clear` below the board top up past the wall, cut through the wall.
6. Three M3x8 screws from the library's ISO screws on the insert holes. They are shown seated on the standoffs; in use the board sits under the heads.
7. Print face: the floor's underside. `inspect.interference` between the Bumper and the screws.

Every sketch ends at 0 degrees of freedom.

## Hardware

| Part | Qty | Role |
| --- | --- | --- |
| `m3x5.7-heat-set-insert` | 3 | In the standoffs at the USB-side hole and the two far-end holes |
| `m3x8-socket-head-screw` | 3 | Through the board into the inserts: 1.6 mm of board, 6.4 mm of thread |

No screw goes in the hole beside the DC jack. That hole's centre is about 1.2 mm from the jack's body on Arduino's drawing, so a 5.5 mm socket head would sit on the jack; the fit check below shows it. The standoff there still supports the board.

## Check results

`python3 tools/check_entry.py --export library/arduino-uno-bumper`: **PASS** with SolidCraft 0.67.1 on 2026-12-19. The build rebuilds, every parameter was walked to both ends of its range and back with no failing feature and every sketch at 0 dof, and the three frozen checks pass.

Expected values are worked out by hand: the outer block less the pocket, plus four standoffs less the parts already inside the wall, less three insert holes and the two notches' share of the wall.

| Check | Bumper expected | Measured | Result |
| --- | --- | --- | --- |
| Defaults | 12629.625 mm³ | same, with bounding box | pass |
| Every parameter at its maximum | 25035.792 | same | pass |
| Every parameter at its minimum | 11135.2 | same | pass |

**Board, USB-B and DC jack fit (the extra check).** For this check only, reference bodies are added to the saved design after the parameter changes: the board as a 68.6 × 53.4 mm slab `pcb_t` thick on the standoffs, the USB-B and DC jack as boxes at their scaled positions rising 11 mm above the board (the height only has to pass the wall top), and M3 socket heads (5.5 × 3 mm) on the board top at the three screw holes. `inspect.interference` and `inspect.clearance` were run between them and the Bumper.

| Case | Interference | Nearest gaps |
| --- | --- | --- |
| Defaults | none | board rests on the standoffs; USB-B and jack 1.0 mm from the notches; heads 0.3 mm from the wall |
| Every parameter at its maximum | none | connectors 1.5 mm; heads 0.8 mm |
| Every parameter at its minimum | none | connectors 0.6 mm; heads 0.1 mm |
| `conn_clear` 0.6, `lip` 3, `wall` 3 | none | connectors 0.6 mm |
| Connectors 0.5 mm wider each side than scaled | none | connectors 0.5 mm |
| Control: USB-B 1.5 mm wider each side | 1, Bumper and USB-B | the check catches a connector wider than its notch |
| Control: DC jack 1.5 mm wider each side | 1, Bumper and jack | same for the jack |
| Control: a head on the jack-side hole | 1, head and jack | why that hole takes no screw |

The board drops in with `board_clear` all round and sits on the standoffs. Both connectors clear their notches even if they are 0.5 mm wider each side than scaled.

## Print test

Not printed yet. When printed: printer, material, the `board_clear` that lets the board drop in, whether the connectors clear their notches with a real cable plugged in, and whether the heads clear the headers.

## Known limits

- The connector positions and the jack-side hole's X are scaled from Arduino's 1:1 drawing, not dimensioned on it. Arduino's CAD files (on its UNO R3 page) would settle them; they couldn't be read here.
- Board thickness, lead length under the board and connector heights are not given by Arduino. `pcb_t` and `standoff_h` are proposed defaults; check the leads clear the floor before tightening.
- The pocket is a plain rectangle; the board's chamfered corners at the far end sit inside it with more clearance.
- Components on the board top near the screw holes (headers) are not modelled. The heads stand 0.1 to 0.8 mm from the wall and have not been checked against the headers.
- The board is held by three screws; the jack-side corner rests on its standoff with no screw.
- UNO R3 only. The UNO R4 and other UNO-shaped boards have other connectors and are not covered.
