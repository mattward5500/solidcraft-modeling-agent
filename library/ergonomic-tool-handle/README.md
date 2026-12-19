# Ergonomic tool handle

**Teaches:** a grip whose section changes along its length, made as one sweep. An ellipse (depth `flat_k` of its width) is swept along the handle's axis with one spline rail through three named half-widths (neck, belly, end); `solid.sweep` scales the section with the rail's distance from the axis, so the grip swells to the belly and tapers to the back. The back edge is rounded. Every interface is measured from the front face (X = 0): the seat for a copper ferrule, a 1/4 in hex bit bore and a magnet pocket under it. Changing the grip's length moves only the back end; the ferrule seat stays where it is.

![preview](preview.png)

![exploded](exploded-preview.png)

Status: `validated_cad` (builds, parameter walk and 28 frozen checks pass; the handle is worked by hand where its section is round and its radii equal, and a reviewed build elsewhere, cross-checked within 0.07%). Not printed yet.

## Saved files

- `ergonomic-tool-handle.json` and `build.json`: the native model and its build script.
- `subassemblies/`: `grip` (the handle) and `ferrule` (ferrule, bit and magnet) as editable designs with their build scripts.
- `generate.py` writes the scripts; `hand.py` works the checks; `xcheck.py` cross-checks the spline cases; `fit.py` runs the length test.

## Parts

| Part | Body | Process | Notes |
| --- | --- | --- | --- |
| Handle | `Handle` | PETG, printed | 122 mm at the defaults, 30 x 25.6 mm at the belly |
| Ferrule | `Ferrule` | 1/2 in Type L copper tube, cut to 12 mm | 15.875 / 13.843 mm |
| Bit | `Bit` | 1/4 in hex bit, 25 mm | Drawn as a plain hex prism |
| Magnet | `Magnet` | 6 x 2 mm N52 disc | Under the bit |

## Location and retention (kept separate)

| Joint | Located by | Held by |
| --- | --- | --- |
| Ferrule | The 13.843 mm seat; its back on the grip's shoulder | Press fit, line to line (tune with the fit test coupon) |
| Bit | The hex bore (0.1 mm over the flats) and the bore's bottom | The magnet |
| Magnet | Its pocket (0.1 mm over) | Glue or press (assumed) |

## Length test: what stays fixed

`fit.py` set `grip_l` to 90, 100, 110, 120 and 130 mm, each with the section round (`flat_k` 1) and flattest (0.75):

| Check | Result at all 10 settings |
| --- | --- |
| Any two bodies overlap | None |
| Ferrule, bit and magnet to the handle | 0.0 mm: seated |
| Handle's front | X = 0 |
| Ferrule | X 0 to 12 mm, 569.134 mm³: unchanged |
| Handle's back | 12 mm + `grip_l` |

The frozen checks hold the same: the ferrule, bit and magnet have identical volumes and boxes at 90, 110 and 130 mm.

## Parameters

| Name | Default | Range | Unit | Source |
| --- | --- | --- | --- | --- |
| `grip_l` | 110 | 90 to 130 | mm | Shoulder to back end |
| `r_neck` | 10 | 9 to 12 | mm | Over the ferrule's 7.94 mm radius |
| `r_belly` | 15 | 12 to 17 | mm | Widest half-width |
| `r_end` | 12 | 10 to 14 | mm | Back end half-width |
| `belly_f` | 0.65 | 0.5 to 0.75 | | Belly position along the grip |
| `flat_k` | 0.85 | 0.75 to 1 | | Section depth as a share of its width |

## Print orientation

Standing on its back end (the flat inside the round), front up: the shoulder at the ferrule seat then faces up, and the hex bore prints vertical with no support.

## Assembly sequence

1. Press or glue the magnet into its pocket.
2. Cut 12 mm of 1/2 in Type L copper tube, deburr it and press it onto the seat until it meets the shoulder.
3. Push a 1/4 in hex bit into the bore.

## Hardware

| Part | Qty | Role |
| --- | --- | --- |
| `6x2-disc-magnet` | 1 | Holds the bit |

The ferrule (cut tube) and the bit are not inventory parts; their sizes are cited below.

## Checks

`python3 tools/check_entry.py --export library/ergonomic-tool-handle`: **PASS** with SolidCraft 0.67.1 on 2026-12-19. The build rebuilds, every parameter was walked to both ends of its range and back with no failing feature and every sketch at 0 dof, and 28 frozen checks pass: all four bodies at the defaults, at `grip_l` 90 and 130, with a fat round grip, and with a plain round grip (all radii 12 mm) at 90, 110 and 130 mm.

- **Worked by hand:** the ferrule, bit and magnet at every case, and the handle where its section is round and its three radii equal: a cylinder less the back round by Pappus (corner area r²(1 − π/4) at r(10 − 3π)/(12 − 3π) from the corner), plus the seat, less the hex bore and the magnet pocket. 41682.603, 50730.390 and 59778.177 mm³ at 90, 110 and 130 mm, matching the build.
- **Reviewed build:** the handle at the defaults (55090.722 mm³, 122 x 30.17 x 25.64 mm), at 90 and 130 mm, and with a 17 mm belly. `xcheck.py` integrates an ellipse over a natural cubic spline through the rail's three points and lands within 0.07% of each, with the same 15.09 mm peak half-width; the round on an elliptical edge is the part not worked exactly. These checks carry a 0.1% tolerance.

## Sources and assumptions

- Ferrule: 1/2 in Type L copper tube, OD 0.625 in (15.875 mm), ID 0.545 in (13.843 mm), wall 0.040 in: Copper Development Association, Copper Tube Handbook, [table 14.2b](https://copper.org/applications/plumbing/cth/technical-data/tables/cth_table2b.php).
- Bit: 1/4 in hexagon, 25 mm overall, for holders to DIN ISO 1173 D 6.3, for example Wera 05056174001 ([RS 266-5963](https://uk.rs-online.com/web/p/screwdriver-bits/2665963)).
- Magnet from hardware/INVENTORY.md; clearances from [fit-test-coupon](../fit-test-coupon/).
- The grip's outline and sizes were set for this entry and are original.

## Known limits

- Untested: how much torque the printed hex bore takes before it rounds out; grip comfort; how firmly the ferrule holds line to line.
- The sweep's section is scaled evenly from one rail, so the flatness is the same share all along; a grip that flattens more at the belly needs a second rail.
