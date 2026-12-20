# Geneva indexing drive

**Teaches:** deriving a mechanism's geometry from two parameters. With `nn` stations and centre distance `C`, the crank radius is `C sin(180/nn)`, so the Drive Wheel's pin meets each slot at right angles and enters and leaves it tangentially; the slot's mouth is at `C cos(180/nn)`; and when locked, the Drive Wheel's locking disc and the Geneva Wheel's concave arc share one centre. `crank` turns the Drive Wheel and an expression (atan2 while the pin is in a slot, a constant while locked, switched with `max` and `min`) turns the Geneva Wheel to match. Also shows:
- the locking disc's relief cut as the Geneva Wheel's own circle plus clearance, centred on the pin's line;
- printed wheels hung on 8 mm stubs through two 608s each, so each prints flat side down, clamped by a hub and an M2 screw into an insert in the stub's end.

![preview](preview.png)

![exploded](exploded-preview.png)

Status: `validated_cad` (builds, parameter walk and 72 frozen checks pass, every volume and box worked by hand, the fit checked with reference bodies for the pin, the bearings and the screws). Not printed yet. **Wear and backlash are untested.**

## Saved files

- `geneva-indexing-drive.json` and `build.json`: the native model and its build script, assembled.
- `exploded-build.json`: the Crank Arm and Output Collar lifted 45 mm, the Crank Knob 70 mm, and both wheels pulled out 130 mm and down 40 mm.
- `poses/`: top views at the defaults (Frame and hubs shown as outlines) at entry, mid-index and locked.
- `subassemblies/`: `frame` (Frame), `drive` (Drive Wheel, Crank Arm, Crank Knob) and `geneva` (Geneva Wheel, Output Collar) as build scripts; each carries the full parameter set.

## Subassemblies

| Subassembly | Parts | Interface |
| --- | --- | --- |
| `frame` | Frame | Two 608 seats `C` apart under a 16 mm plate; four legs with M3 inserts underneath |
| `drive` | Drive Wheel, Crank Arm, Crank Knob | 8 mm stub with a D flat through two 608s; the pin at radius `C sin(180/nn)` |
| `geneva` | Geneva Wheel, Output Collar | 8 mm stub with a D flat through two 608s; the output is the Output Collar |

## Parts

| Part | Body | Process | Notes |
| --- | --- | --- | --- |
| Frame | `Frame` | PETG, printed | Plate 16 mm thick on four 10 x 10 x 20 mm legs |
| Drive Wheel | `Drive Wheel` | PETG, printed | 6 mm crank plate, 6.5 mm locking disc, boss and stub |
| Geneva Wheel | `Geneva Wheel` | PETG, printed | 6 mm wheel with `nn` slots and `nn` concave arcs, boss and stub |
| Crank Arm | `Crank Arm` | PETG, printed | 18 mm hub and a 12 mm bar to the knob at 30 mm |
| Crank Knob | `Crank Knob` | PETG, printed | 12 x 12 mm, turns on the M3 x 16 |
| Output Collar | `Output Collar` | PETG, printed | 24 mm |

## Location and retention (kept separate)

| Joint | Located by | Held by |
| --- | --- | --- |
| Bearings in the Frame | Two 608s back to back in a 22.1 x 14 mm seat | The seat's 2 mm lip above, each wheel's boss below |
| Each wheel | Its stub in the two 608 bores (`stub_c`); its boss on the lower inner ring | The hub above, pulled down onto the upper inner ring by the M2 screw |
| Crank Arm and Output Collar | Their D bores on the stubs' flats | M2 x 6 into an M2 insert in each stub's end |
| Pin | Its 4 mm hole through the crank plate (`pin_c`) | Press fit |
| Crank Knob | The M3 x 16 as its axle | The screw into an M3 insert in the Crank Arm |

## Station and centre test: what follows and what stays

`nn` and `C` set the crank radius, the slots, the locking arcs, both wheels' sizes and the Frame. The pin, the bearings, the stubs, the hubs and the Frame's height stay the same. Each pair was checked at three poses only: entry (`crank` = -(90 - 180/`nn`)), mid-index (0) and locked (180).

| `nn` | `C` | Crank radius | Slot mouth | Index / dwell (crank deg) | Pin in its slot | Locking arc | Overlaps |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 4 | 50 | 35.36 mm | 35.36 mm | 90 / 270 | 0.15 mm each side | 0.3 mm | none at the three poses |
| 4 (default) | 60 | 42.43 mm | 42.43 mm | 90 / 270 | 0.15 mm each side | 0.3 mm | none at the three poses |
| 5 | 65 | 38.21 mm | 52.59 mm | 108 / 252 | 0.15 mm each side | 0.3 mm | none at the three poses |
| 6 | 80 | 40.00 mm | 69.28 mm | 120 / 240 | 0.15 mm each side | 0.3 mm | none at the three poses |

| Entry | Mid-index | Locked |
| --- | --- | --- |
| ![entry](poses/entry.png) | ![mid-index](poses/mid-index.png) | ![locked](poses/locked.png) |

At entry the pin's centre sits on the slot's centre line at the mouth, and its path is along the slot (the crank radius is at right angles to the slot), so it enters without a jolt. Reference bodies were added for the pin, the four 608s, both M2 x 6 and the knob's M3 x 16, and `inspect.clearance` run between every pair: no printed part overlaps another or the hardware, the pin clears the slot walls by `slot_c`/2 and the locking disc clears the concave arc and the relief by `lk_c`. While designing, a further 19 crank angles (4 and 6 stations) were swept with the same result; those are not frozen checks.

## Parameters

| Name | Default | Range | Unit | Source |
| --- | --- | --- | --- | --- |
| `nn` | 4 | 4 to 6 | | Station and centre test |
| `C` | 60 | 50 to 80 | mm | Station and centre test; below 50 mm the 6-station wheel meets the Drive Wheel's boss |
| `crank` | 180 | -180 to 180 | deg | Poses: 0 mid-index, -(90 - 180/`nn`) entry, 180 locked |
| `slot_c` | 0.3 | 0.2 to 0.6 | mm | fit-test-coupon sliding fit |
| `lk_c` | 0.3 | 0.2 to 0.6 | mm | fit-test-coupon sliding fit |
| `pin_c` | 0 | -0.05 to 0.1 | mm | fit-test-coupon press fit |
| `stub_c` | 0 | -0.05 to 0.1 | mm | fit-test-coupon press fit |

## Print orientation

- **Frame:** top face down; the legs and the bearing seats open upward.
- **Drive Wheel** and **Geneva Wheel:** flat underside down; the boss and stub rise from it.
- **Crank Arm** and **Output Collar:** top face down, so the D bores print upright.
- **Crank Knob:** on its end.

## Assembly sequence

1. Heat-set an M2 x 3 insert in each stub's end, four M3 x 5.7 inserts in the Frame's legs and one in the Crank Arm.
2. Press the 4 x 12 dowel pin into the Drive Wheel's crank plate.
3. Press two 608s into each seat from underneath.
4. Push each wheel's stub up through its two bearings, the Geneva Wheel first, turned so a concave arc faces the Drive Wheel.
5. Put the Output Collar and the Crank Arm on the stubs' flats and fix each with an M2 x 6.
6. Fix the Crank Knob to the arm with the M3 x 16.

## Hardware

| Part | Qty | Role |
| --- | --- | --- |
| `608-ball-bearing` | 4 | Two per wheel |
| `4x12-dowel-pin` | 1 | Drive pin (new in the inventory) |
| `m2x3-heat-set-insert` | 2 | In each stub's end |
| `m2x6-socket-head-screw` | 2 | Crank Arm and Output Collar |
| `m3x5.7-heat-set-insert` | 5 | Four in the legs, one for the knob |
| `m3x16-socket-head-screw` | 1 | Knob's axle |

## Checks

`python3 tools/check_entry.py --export library/geneva-indexing-drive`: **PASS** with SolidCraft 0.67.1 on 2026-12-20. The build rebuilds, every parameter was walked to both ends of its range and back with no failing feature and every sketch at 0 dof, and 72 frozen checks pass (all six parts at the defaults, at 4, 5 and 6 stations at entry, mid-index and locked, all-max and all-min). `inspect.interference` finds nothing between the parts.

Every volume and box is worked by hand (hand.py): the Geneva Wheel as its disc less `nn` slots (a half circle and the strip up to the rim) and `nn` locking lenses (circle-circle intersection), its box from the outer arcs and tip corners after the turn; the Drive Wheel as its crank plate and locking disc less the relief lens; the stubs less their D flats (circular segments).

## Sources and assumptions

- Dowel pin: [Zoro DP5004012-100P1](https://www.zoro.com/zoro-select-standard-dowel-pin-4-mm-nominal-dia-12-mm-l-hardened-steel-100-pk-dp5004012-100p1/i/G3313414), 4 x 12 mm, DIN 6325 / ISO 8734A m6 (+0.004 to +0.012 mm), hardened steel.
- 608 (inner ring 11.2 mm, housing shoulder 20 mm at most), M2 and M3 screws and inserts from hardware/INVENTORY.md; fits from fit-test-coupon.
- External Geneva geometry from first principles: crank radius `C sin(180/nn)`, slot mouth `C cos(180/nn)`, indexing over 180 - 360/`nn` degrees of crank turn.
- **Assumed:** 6 mm wheels and crank plate, a 16 mm Frame plate, 3 mm between the pin and the locking disc and beyond the pin to the crank plate's edge; the hubs' and Frame's other dimensions are original.

## Known limits

- **Untested:** wear of the pin, the slots and the locking arcs; backlash at the locking arcs (`lk_c`); the printed stubs' strength in torsion; the M2 inserts in 8 mm stubs (1.4 mm wall at the flat, the insert's minimum 1.3 mm).
- The frozen pose checks are at three poses only for each station count.
- Not printed yet.
