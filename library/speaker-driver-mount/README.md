# Speaker driver mount

**Teaches:** mounting a purchased driver from its datasheet. The cutout, bolt circle, flange recess and screw positions are all parameters. The bosses and hole depths are derived from the flange thickness, and a driver envelope body is checked for interference.

![preview](preview.png)

The preview shows the driver envelope sitting flush in its recess, so the baffle's cutout and bosses are hidden behind it. Hide the `Driver Envelope` body to see them.

## What it is for

Use it as the starting point for any enclosure that holds a round driver in a square-flanged frame. It also works for fans and other round parts that sit flush in a recess. Replace the datasheet parameters with your driver's.

## Parameters

| Name | Default | Range | Unit | Drives | Source |
| --- | --- | --- | --- | --- | --- |
| `drv_flange` | 69.85 | 68 to 100 | mm | Square flange side | Dayton Audio DMA70-4 listing: 2.75 in |
| `drv_cutout` | 63.75 | 45 to 66 | mm | Baffle cutout | Same listing: 2.51 in |
| `drv_depth` | 38.35 | 25 to 60 | mm | Driver depth behind the front face | Same listing: shown as 1.51 in |
| `drv_bolt_circle` | 83.82 | 76 to 86 | mm | Mounting hole circle | Same listing: 3.3, with no unit given. Inches is an assumption. |
| `drv_flange_t` | 3 | 2 to 3.5 | mm | Flange thickness, which sets the recess depth | Not on the listing: proposed default, measure your driver |
| `pocket_gap` | 0.3 | 0.1 to 0.6 | mm | Clearance around the flange | Proposed; take it from the fit test coupon |
| `basket_gap` | 0.5 | 0.3 to 1.5 | mm | Keep-out between the driver and the cutout | Proposed |
| `baffle_t` | 5 | 4.5 to 8 | mm | Baffle thickness | Proposed |
| `baffle_margin` | 8 | 5 to 15 | mm | Baffle beyond the recess | Proposed |
| `insert_hole_d` | 4.0 | 3.8 to 4.4 | mm | Insert hole D3 | CNC Kitchen M3 x 5.7 table |
| `insert_len` | 5.7 | 3 to 6 | mm | Insert length | Same table |
| `boss_wall` | 2 | 1.6 to 3 | mm | Wall around each insert hole | The maker's minimum is 1.6 mm |

Derived parameters: `hole_off`, `baffle_w`, `floor_t`, `insert_depth`, `boss_h`, `boss_od`.

The ranges are limited to combinations the model handles. `drv_cutout` must stay inside the recess, the holes must clear the cutout and stay on the recess floor, and the floor under the recess must stay at least 1 mm thick.

## How it is built

`generate.py` writes `build.json`.

1. Create the parameters.
2. **Baffle** is a `baffle_w` square, extruded `baffle_t`.
3. **Flange Recess** is a square cut `drv_flange_t` deep from the front face.
4. **Driver Cutout** is a circle cut through the remaining floor.
5. **Insert Bosses** are four circles on the 45 degree diagonals at `hole_off`, joined behind the baffle, with `boss_h` chosen so 1 mm of material stays under each insert hole.
6. **Insert Hole 1 to 4** are drilled from the recess floor, `insert_len + 0.5 mm` deep.
7. **Driver Envelope** is the flange square plus a basket cylinder (`drv_cutout - 2*basket_gap` across) to `drv_depth`. It is a separate body used for checking only.
8. The print face is set on the baffle, and `inspect.interference` runs.

## Hardware and sources

| Part (inventory id) | Qty | Role | Dimensions used | How it is modelled here |
| --- | --- | --- | --- | --- |
| `m3x5.7-heat-set-insert` | 4 | Take the driver's M3 mounting screws | D3 4.0, L 5.7 | A hole in each boss. The insert itself isn't drawn. |

The driver is the Dayton Audio DMA70-4 ([Parts Express listing 295-584](https://www.parts-express.com/Dayton-Audio-DMA70-4-2-1-2-Dual-Magnet-Aluminum-Cone-Full-Range-Driver-4-Ohm-295-584)). Its spec sheet had no readable mechanical drawing. The flange thickness is not published, and the bolt circle's unit is unstated. Both are marked as assumptions. Check them against the real driver before printing.

## Check results

`python3 tools/check_entry.py --export library/speaker-driver-mount` passed with SolidCraft 0.67.1 on 2026-12-18. Every parameter was walked to its minimum and maximum with no feature errors, 0 dof on every sketch and closed bodies. `inspect.interference` reports 0 overlaps between the baffle and the driver envelope.

| Check | Expected | Result |
| --- | --- | --- |
| Baffle at defaults | 16828.467 mm³, ±43.225, z -5.2..5 | Pass |
| Driver Envelope at defaults | 123958.864 mm³ | Pass |
| Baffle, flange thickness 3.5 mm | 16043.35 mm³, z -5.7..5 | Pass |
| Baffle, margin 12 and bolt circle 78 | 24064.467 mm³, ±47.225 | Pass |

The expected values were computed by hand from the formulas in `entry.json` before the build. They matched on the first run.

## Print test

Not printed yet. Print the baffle front face down.

## Known limits

- The flange thickness, the bolt circle's unit and the driver's mounting hole size are not confirmed.
- Real drivers have a round or shaped flange. This model uses a square recess.
- There is no gasket land and no wiring or terminal clearance. Add them for a finished enclosure.
