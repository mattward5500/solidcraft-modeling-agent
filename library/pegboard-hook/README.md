# Pegboard hook

**Teaches:** a pegboard interface built from the board's published grid. Pin diameter is the 1/4 in hole less a fit clearance, the pins are patterned down the 1 in pitch with a parameter count, and the round pins are cut flat to the part's width so a three-dimensional hook prints on its side with no supports.

![preview](preview.png)

## What it is for

Hanging tools, cables and supplies on standard 1/4 in pegboard. The top pin goes through a hole and turns down behind the board; the pins below it are straight pegs that fill their holes and stop the hook rocking. The arm comes out from the bottom of the plate at a slight upward angle, so whatever hangs on it slides back toward the board.

## Dimensions from the pegboard makers

| Dimension | Value | Source | Used for |
| --- | --- | --- | --- |
| Hole diameter | 1/4 in (6.35 mm), round | Wall Control pegboard listing on Zoro: "Round 1/4 in Holes, 1 in Hole Spacing" | Pin diameter = 6.35 mm - `pin_clear` |
| Hole spacing | 1 in (25.4 mm) on centre | Same listing | Spacing of the pin column |
| Board thickness | 1/4 in (6.35 mm) or 3/16 in (4.76 mm) hardboard | DPI hardboard pegboard listings (Do it Best item 112639 for 1/4 in, DPI 100061 for 3/16 in) | Range of `board_t`, and where the hook turns down |

The makers give the hole only as a nominal 1/4 in, with no tolerance. `pin_clear` covers the difference between that nominal size, your board and your printer.

## Parameters

| Name | Default | Range | Unit | Drives | Source |
| --- | --- | --- | --- | --- | --- |
| `pin_clear` | 0.4 | 0.1 to 0.6 | mm | Diametral clearance of each pin in its hole | From [fit-test-coupon](../fit-test-coupon/): the clearance of a hole that slides freely. The range is the coupon's ladder |
| `board_t` | 6.35 | 4.76 to 6.35 | mm | Board thickness | The two hardboard thicknesses sold (table above) |
| `pins_n` | 2 | 1 to 3 | | Pins in a column, 1 in apart | Proposed default. Two pins stop the hook rocking |
| `reach` | 50 | 25 to 100 | mm | Arm length out from the plate | Proposed default |
| `angle` | 15 | 0 to 45 | deg | Arm angle above horizontal | Proposed default |
| `hook_w` | 5 | 4 to 5.5 | mm | Width of the whole hook; the pins are cut flat to it | Proposed default. Must stay below the smallest pin diameter, 5.75 mm at `pin_clear` 0.6 |
| `arm_t` | 6 | 4 to 8 | mm | Arm thickness, square to the arm | Proposed default |
| `plate_t` | 4 | 3 to 6 | mm | Back plate thickness | Proposed default |
| `plate_edge` | 3 | 2 to 6 | mm | Plate above the top pin and below the bottom pin | Proposed default |
| `hook_drop` | 8 | 6 to 12 | mm | How far the top pin turns down behind the board, from its centre | Proposed default. The board needs this much space behind it |
| `back_clear` | 0.5 | 0.3 to 1.5 | mm | Gap between the turned-down hook and the back of the board | Proposed default |

Derived parameters (not edited directly): `hole_d = 6.35 mm` and `pitch = 25.4 mm` (the board's grid), `pin_d = hole_d - pin_clear`, `pin_r = pin_d/2`, `y_leg = -(board_t + back_clear + pin_r)` (the turned-down leg's axis), `z_top = pin_r + plate_edge`, `z_bot = -((pins_n - 1)*pitch + pin_r + plate_edge)`.

Why these defaults: 0.4 mm is the middle of the fit test coupon's ladder and slides into a 1/4 in hole on most printers. A 5 mm wide hook with a 6 x 5 mm arm holds hand tools; for heavier items, print two hooks side by side rather than widening one, because the pins can't grow past the hole.

## How it is built

`generate.py` writes `build.json`; edit the generator, not the script. The board's front face is the plane Y = 0, the top pin's axis is at Z = 0, and the hook's width runs along X.

1. Eleven driving parameters and seven derived ones.
2. **Plate Profile** on YZ: a rectangle from `z_bot` to `z_top`, `plate_t` thick, extruded `hook_w` symmetric along X. This makes the body Pegboard Hook.
3. **Arm Profile** on YZ: a four-point polyline whose points use `sin(angle)` and `cos(angle)`, so the arm leaves the plate's bottom front edge at `angle` and is `arm_t` thick square to its length. Extruded and joined.
4. **Pin Profile** on XZ at the board's back face: a circle of `pin_d`, extruded `board_t` forward to the plate. **Pin Column** patterns it down the grid, `pins_n` copies at `pitch`.
5. **Hook Shank** carries the top pin on behind the board, and **Hook Leg** (on XY) turns it down `hook_drop`.
6. **Pin Flat Right / Left:** two cuts outside `±hook_w/2`, so every round pin is flat on both sides, level with the plate and arm.
7. Print face: the side face at X = -`hook_w`/2. Every part of the hook reaches it, so the hook prints on its side with no supports.
8. `inspect.interference` (one body).

Every sketch ends at 0 degrees of freedom.

## Hardware and sources

None. No bought parts. The pegboard dimensions are in the table above.

## Check results

`python3 tools/check_entry.py --export library/pegboard-hook`: **PASS** with SolidCraft 0.67.1 on 2026-12-18. The build rebuilds, every parameter was walked to both ends of its range and back with no failing feature and every sketch at 0 dof, and the four frozen checks below pass.

Expected values are worked out by hand. With `r = pin_r`, `h = hook_w/2` and `A = 2*(h*sqrt(r^2 - h^2) + r^2*asin(h/r))`, the area of a round pin cut to the hook's width, the volume is the plate `plate_t*(z_top - z_bot)*hook_w`, plus the arm polygon's area times `hook_w`, plus the pins `pins_n*A*board_t`, plus the shank `A*(back_clear + r)` and the leg `A*(hook_drop + r)`, less their shared corner `4*h*r^2 - 4*h^3/3` (half a Steinmetz solid cut to the hook's width).

| Check | Expected | Measured | Result |
| --- | --- | --- | --- |
| Hook, defaults | 2853.709 mm³, (-2.5, -12.8, -31.375) to (2.5, 52.296, 5.975) | same | pass |
| `pin_clear` 0.1, `board_t` 4.76, `pins_n` 3 | 3457.987 mm³, (-2.5, -11.51, -56.925) to (2.5, 52.296, 6.125) | same | pass |
| `pin_clear` 0.6, `pins_n` 1, `hook_w` 4 | 1745.423 mm³, (-2, -12.6, -8) to (2, 52.296, 12.862) | same | pass |
| `angle` 45, `arm_t` 8, `pins_n` 1 | 2546.456 mm³, (-2.5, -12.8, -8) to (2.5, 39.355, 35.037) | same | pass |
| Also matched by hand, not frozen: `pin_clear` 0.6; `angle` 0; `reach` 100 with `plate_edge` 2; `pin_clear` 0.1 with `hook_w` 5.5, `back_clear` 0.3, `hook_drop` 12 | 2818.088, 2877.825, 4313.709, 3283.847 mm³ | same | pass |

**Pins clear the holes (the extra check).** For this check only, a reference pegboard is added to the saved design after the parameter changes: a board `board_t` thick behind the plane Y = 0, with 6.35 mm holes on a 25.4 mm grid. It is not part of the build.

| Case | Interference between hook and board |
| --- | --- |
| Defaults | none (the plate rests on the board's face: contact only) |
| `pin_clear` 0.1, the tightest step of the fit test coupon | none |
| `pin_clear` 0.6, the loosest step | none |
| `pin_clear` 0.1, `board_t` 4.76, `pins_n` 3 | none |
| `pin_clear` 0.6, `pins_n` 1, `hook_w` 4 | none |
| `pin_clear` 0.1, `hook_w` 5.5, `back_clear` 0.3, `hook_drop` 12 | none |
| `angle` 0; `angle` 45 with `arm_t` 8; `reach` 100 | none |
| Control: `pin_clear` -0.2, a 6.55 mm pin, outside the range | 1 interference, so the check does catch an oversize pin |

## Print test

Not printed yet. When printed: printer, material, nozzle, layer height, orientation (on its side), the `pin_clear` that goes into your board without wobbling, whether the hook can be fitted and taken off, and the load it holds.

## Known limits

- Not checked: whether the hook can be worked into its hole. The top pin has to go in leg first and then swing down; with a tight `pin_clear` on 1/4 in board that may bind at the elbow. Try `pin_clear` 0.6 or the thinner board first if it does.
- The board needs at least `hook_drop` + `pin_r` (about 11 mm at the defaults) of space behind it. Pegboard screwed flat to a wall has none, so only the straight pegs would work there.
- Metal pegboard (often 20 gauge steel, under 1 mm thick) is outside the `board_t` range; the hook would sit loose.
- The pins are cut to 5 mm flats, so they bear on only part of the hole's wall. Not checked: load capacity, creep of the arm, or how the pins wear the board.
- `hook_w` must stay below `pin_d`. At `pin_clear` 0.6 the pin is 5.75 mm, so the 5.5 mm maximum still leaves a small round on each side.
