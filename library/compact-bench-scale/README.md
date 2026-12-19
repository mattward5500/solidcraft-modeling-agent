# Compact bench scale

**Teaches:** routing force through a sensor instead of around it. The platform touches only the load cell, the cell touches only the base's pedestal, and every other gap (shell wall, stop posts, tray, board) is a named clearance, so the platform can be resized without moving the mounting pattern or letting it rub the shell.

![preview](preview.png)

![exploded](exploded-preview.png)

Status: `validated_cad` (builds, parameter walk, frozen checks and the platform-resize before/after test pass). Nothing is printed and **nothing is weighed**: no accuracy, capacity, overload or creep claim is made. Several sizes are **assumed** and marked below.

Built from original sketches. The load cell and board sizes come from Adafruit's published pages and drawings; the Adafruit pet food scale guide was read only as a mechanism reference (bar cell fixed at one end, load surface on the other) and no geometry is copied.

## Parts

| Part | Body | Process | Notes |
| --- | --- | --- | --- |
| Base | `Base` | printed | Floor, shell wall, pedestal with a locating pocket for the cell's fixed end, four stop posts, tray pocket, two insert holes, cable slot |
| Platform | `Platform` | printed | Plate that floats `rim_gap` inside the shell; boss on the cell's free end with a locating pocket; two counterbored M4 holes |
| Electronics tray | `Electronics Tray` | printed | Plate in the base's pocket; two standoffs with M2.5 insert holes for the NAU7802; two M3 holes |
| Bar load cell | `Ref Load Cell` | bought, reference only | Adafruit 4543: 75 x 12.7 x 12.7 bar with its four M4 holes; sensing cut-outs and wires not modelled |
| NAU7802 board | `Ref NAU7802 Board`, `Ref NAU7802 Keepout` | bought, reference only | Board plate with two holes plus a keep-out block up to the 4.5 mm overall height |
| Screws | `Body1`..`Body4` (components Fixed End Screws, Platform Screws, Tray Screws, Board Screws) | bought | M4 x 16 (4), M3 x 6 (2), M2.5 x 6 (2) from `parts.insert` |

Editable subassemblies are in [subassemblies/](subassemblies/): `base`, `platform` and `electronics-tray` (tray, board, keep-out), each a `*.build.json` and the saved design, with the same parameters. [exploded-build.json](exploded-build.json) rebuilds the exploded view.

## Force path

Z = 0 under the base, X along the cell, cell centre at X = 0, Y = 0.

1. The weighed object rests on the platform (top at Z 37.7, flush with the shell's rim).
2. The platform's boss sits on the free end of the cell (X 17.5 to 39.8) and is held by two M4 screws from above.
3. The cell's fixed end sits on the pedestal (X -39.8 to -17.5) and is held by two M4 screws from below.
4. Nothing else carries load: the platform is `rim_gap` from the wall on all four sides, `stop_gap` above the four stop posts, and 14.7 mm above the board's keep-out.

Under its free end the cell's underside is 4.5 mm above the floor, room for it to bend; the cited drawing gives no deflection figure.

## Alignment and retention (kept separate)

| Joint | Located by | Held by |
| --- | --- | --- |
| Cell to base | Pocket in the pedestal, `loc_clear` per side, 1.5 mm deep | Two M4 x 16 from underneath, heads in counterbores, 8 mm of thread in the cell |
| Platform to cell | Pocket in the boss, `loc_clear` per side, 1.5 mm deep | Two M4 x 16 from above, heads in counterbores, 8 mm of thread in the cell |
| Tray to base | Pocket in the floor, `tray_clear` per side, 1 mm deep | Two M3 x 6 into M3 x 5.7 inserts (3.5 mm of the screw in the insert) |
| Board to tray | Two standoffs (board's own holes) | Two M2.5 x 6 into M2.5 x 4 inserts |
| Overload | Four stop posts at fixed X, Y (30, 24), `stop_gap` under the platform | Not retained: the platform is never loaded against them in normal use |

## Shared parameters

| Parameter | Drives |
| --- | --- |
| `plat_w`, `plat_d` | Platform plate, shell inside and outside size, base size. Never the cell, the pedestal, the boss, the screws, the tray, the board or the stop posts |
| `rim_gap` | Shell inside = platform + 2 x `rim_gap` |
| `plat_t` | Platform plate thickness; the top stays put and the boss gets shorter or longer (`plat_top_h` = 14 mm is fixed), so the screw seats do not move |
| `stop_gap` | Stop post height (the platform's underside less `stop_gap`) |
| `loc_clear`, `tray_clear` | The two cell pockets and the tray pocket |
| `wall`, `cab_w`, `cab_h` | Shell wall thickness and the cable slot |

## Parameters

| Name | Default | Range | Unit | Drives | Source |
| --- | --- | --- | --- | --- | --- |
| `plat_w` | 100 | 90 to 140 | mm | Platform width (X) and the shell | Proposed; minimum from the 75 mm cell and its pads |
| `plat_d` | 100 | 90 to 140 | mm | Platform depth (Y) and the shell | Proposed; minimum from the tray beside the cell |
| `plat_t` | 6 | 4 to 8 | mm | Platform plate thickness | Proposed |
| `rim_gap` | 2 | 1 to 4 | mm | Platform to shell wall, per side | Proposed |
| `stop_gap` | 0.8 | 0.4 to 1.5 | mm | Platform to stop posts | Proposed: set from a bench test, no deflection limit is cited |
| `wall` | 2.4 | 2 to 3.2 | mm | Shell wall | Proposed |
| `loc_clear` | 0.3 | 0.15 to 0.5 | mm | Cell pockets, per side | From fit-test-coupon |
| `tray_clear` | 0.3 | 0.15 to 0.5 | mm | Tray pocket, per side | From fit-test-coupon |
| `cab_w`, `cab_h` | 12, 7 | 8 to 16, 5 to 10 | mm | Cable slot | Proposed |

Bought-part sizes and layout constants are derived or fixed parameters in the build, each with its source in its comment.

## Print orientation and splits

- **Base:** floor down. The counterbores for the fixed-end screws are in the underside (4.5 mm deep, 3.5 mm roof above them: a bridge, no supports needed at normal settings). The stop posts and shell print as standing walls. 109 x 109 mm at the defaults, 150 x 150 mm at the largest platform, so the largest size needs a bed of about 150 mm.
- **Platform:** weighing face down on the bed, boss up. The boss pocket then opens upward, so it needs no support, and the weighing surface is the smooth bed face.
- **Electronics tray:** plate down, standoffs up; no supports.
- **Splits:** three printed parts so each prints flat and no part is both a sensor mount and a weighing surface; the cell is the only bridge between the weighing surface and the base.

## Assembly sequence

1. Heat-set two M3 inserts in the base floor (tray pocket) and two M2.5 inserts in the tray's standoffs.
2. Lay the cell on the pedestal (its pocket locates it), turn the base over and drive the two M4 x 16 screws up from underneath.
3. Screw the tray into the base (2 x M3 x 6), then the NAU7802 onto its standoffs (2 x M2.5 x 6). Run the cell's wires and the cable out through the slot.
4. Lower the platform over the cell's free end (the boss pocket locates it) and drive two M4 x 16 from above.
5. Check by hand that the platform moves down by about `stop_gap` before it stops on the posts and does not touch the shell.

## Checks

| Check | Expected | Measured | Result |
| --- | --- | --- | --- |
| Timeline errors, sketches at 0 degrees of freedom, closed bodies, at the defaults and at both ends of every parameter (`tools/check_entry.py`) | none | none | pass |
| `inspect.interference` across all bodies at the defaults | none | none | pass |
| Frozen volumes and extents (Platform at two sizes, Base, Tray, Load cell, Board; hand-worked in `entry.json`) | within 0.02 percent | within 0.001 percent | pass |
| Platform to Base closest distance, defaults | `stop_gap` = 0.8 | 0.8 | pass |
| Platform to load cell, base to load cell | 0 (the seats) | 0 | pass |
| Platform to board keep-out | `gap_tray` = 14.7 | 14.7 | pass |

### Platform resize: before and after

[parameter_test.py](parameter_test.py) rebuilds the design for each case and measures. In every case the load cell, both pairs of screws, the tray, the board and its keep-out keep exactly the same extents as the first case, the platform and its screws do not interfere (the holes have 0.25 mm per side, so a moved hole would intersect), and the gap from the platform's edge to the wall is `rim_gap` on all four sides. Results: [parameter-test-results.json](parameter-test-results.json).

| Case | Rim gap (mm) | Platform to base (mm) | Platform to board keep-out (mm) | Platform to tray (mm) | Mounting pattern | Interference |
| --- | --- | --- | --- | --- | --- | --- |
| before (100 x 100 platform) | 2.0 | 0.8 | 14.7 | 14.851 | unchanged | none |
| 90 x 90 | 2.0 | 0.8 | 14.7 | 14.851 | unchanged | none |
| 140 x 140 | 2.0 | 0.8 | 14.7 | 14.851 | unchanged | none |
| 140 x 90 | 2.0 | 0.8 | 14.7 | 14.851 | unchanged | none |
| 90 x 140 | 2.0 | 0.8 | 14.7 | 14.851 | unchanged | none |
| 140 x 140, 8 mm plate, rim gap 1, stop gap 1.5 | 1.0 | 1.0 | 12.7 | 14.851 | unchanged | none |
| 90 x 90, 4 mm plate, rim gap 4, stop gap 0.4 | 4.0 | 0.4 | 15.004 | 14.851 | unchanged | none |

## Known limits and open risks

- **Assumed sizes:** mounting hole positions 5.5 mm from the cell's ends (derived from the 75 / 44 / 10 dimensions, not read off); M4 modelled as a plain 4 mm hole; NAU7802 hole drill size (2.7 mm) and board thickness (1.6 mm); the keep-out is a block, not the real component layout; `stop_gap`; M4 head size from ISO 4762, not the supplier's page.
- **Cell data conflict:** Adafruit's page says 20 kg, the drawing's spec list says 1 to 10 kg. Pick the capacity from the load you will weigh and measure the cell yourself before relying on either.
- **Load direction:** the cell's loading direction is marked on its side; this model assumes the free end is loaded from above. Check the mark on the cell you have.
- **Wires and sensing cut-outs:** the cell's wires (exit side not cited in the drawing) and its sensing cut-outs are not modelled; the pedestal and the boss do not touch the sensing region (X -17.5 to 17.5), which was read from the drawing's 44 mm dimension and should be checked against the part.
- **Upward overload:** only downward stops are modelled. A lift on the platform loads the cell in the other direction; add stops before weighing hanging loads.
- **Not measured:** accuracy, capacity, deflection, creep, temperature drift, overload survival and calibration. These need a physical test with known weights. The printed base and platform will creep; expect to re-zero.
- **Screw positions** in the build are numbers worked out from the defaults (`parts.insert` takes points), so they stay where they were when the platform is resized; this is the point of the test, but a change to the cell's pattern parameters would need them moved by hand.
