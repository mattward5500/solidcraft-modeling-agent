# NEMA 17 planetary gearbox

**Teaches:** making a gear ratio a real parameter. Each gear is one tooth drawn from involute expressions of its module and tooth count, extruded and patterned that many times, so `z_s` (the sun's teeth) drives the planets' teeth, the planet orbit and the carrier's pin circle, while the ring, the motor flange and the output cover stay exactly as they are. Also shows:
- the conditions for three equally spaced planets: `z_s + z_r` divisible by 3, `z_r - z_s` even, and the sun turned half a tooth when the planets have an odd number of teeth, so a tooth or a gap faces each planet as its mesh needs;
- checking every mesh through a tooth pitch, each gear turned by its own ratio;
- an output bearing seated as [bearing-pillow-block](../bearing-pillow-block/) does: outer ring against a shoulder, inner ring on a spacer.

![preview](preview.png)

![exploded](exploded-preview.png)

| `z_s` 18 (4.33:1, default) | `z_s` 24 (3.5:1) | `z_s` 30 (3:1) |
| --- | --- | --- |
| ![z_s 18](ratios/z_s-18.png) | ![z_s 24](ratios/z_s-24.png) | ![z_s 30](ratios/z_s-30.png) |

Sections through the gears at Z 12, from above.

Status: `validated_cad` (builds, parameter walk and 50 frozen checks pass, every volume and box worked by hand, meshes checked through a tooth pitch at all three ratios and at all-max and all-min clearances). Not printed yet. **Strength, backlash at the output and motion under load are untested.**

## Saved files

- `nema17-planetary-gearbox.json` and `build.json`: the native model and its build script, at `z_s` 18.
- `exploded-build.json`: the same build with the parts moved apart along Z.
- `subassemblies/`: `flange`, `gear-train` and `output` as editable designs with their build scripts; every script carries the full parameter set.
- `ratios/`: the three ratios in section.

## Subassemblies

| Subassembly | Parts | Interface |
| --- | --- | --- |
| `flange` | Ring Housing | Underside takes the motor: pilot recess, shaft hole, four counterbored M3 holes. Inside: the 60 tooth ring. Top: four insert holes for the cover |
| `gear-train` | Sun, Planet 1 to Planet 3 | Sun on the motor's D shaft; each planet's bore on a pin. Planet 1 is built, then patterned three times about the motor axis |
| `output` | Carrier, Planet Pin 1 to 3, Output Cover | Carrier plate with three pin holes, a shaft tip pocket, the inner ring spacer and the 8 mm output stub; cover with the 608 seat and four counterbored screw holes |

## Parts

| Part | Body | Process | Notes |
| --- | --- | --- | --- |
| Ring housing | `Ring Housing` | PETG or nylon, printed | 68.5 mm square, 24.5 mm tall; 6 mm floor; 60 tooth ring, module 1 |
| Sun | `Sun` | PETG or nylon, printed | `z_s` teeth (18, 24 or 30), 12 mm face, D bore |
| Planets | `Planet 1` to `Planet 3` | PETG or nylon, printed; three identical | `z_p` = (60 - `z_s`)/2 teeth (21, 18 or 15), 12 mm face, 5.3 mm bore |
| Planet pins | `Planet Pin 1` to `3` | PETG, printed | 5 mm x 16 mm, pressed 4 mm into the carrier |
| Carrier | `Carrier` | PETG or nylon, printed | 55 mm plate, 5 mm thick; 8 mm output stub to Z 45.5 with a 0.5 mm flat |
| Output cover | `Output Cover` | PETG, printed | 68.5 mm square, 9 mm thick; 608 seat |

## Location and retention (kept separate)

| Joint | Located by | Held by |
| --- | --- | --- |
| Housing on the motor | The motor's 22 mm pilot boss in a 22.4 mm recess | Four M3 x 6 from inside the housing into the motor's threads |
| Sun on the shaft | The D bore on the motor's D shaft | Press fit (0.05 mm) |
| Each planet | Its bore on its pin (0.15 mm running gap); its teeth between the sun and the ring | The floor 0.5 mm below, the carrier 0.5 mm above |
| Planet pins in the carrier | 4 mm deep holes | Press fit (`pin_fit` 0) |
| Carrier | Its stub in the 608's bore | The spacer under the 608's inner ring; the outer ring against the cover's shoulder |
| 608 in the cover | The seat (22.1 mm, 7 mm deep) | Press fit; the shoulder stops it |
| Cover on the housing | The housing's top face and outline | Four M3 x 10 into the housing's corner inserts |

## Ratio test: what stays fixed

`z_s` sets the ratio 1 + `z_r`/`z_s`, with the ring held, the sun driving and the carrier as the output. The planets take `z_p` = (`z_r` - `z_s`)/2 teeth and orbit at `a_c` = module x (`z_s` + `z_p`)/2.

| `z_s` | `z_p` | Ratio | Planet orbit | Sun to planet gap | Planet to ring gap | Ring Housing, Output Cover |
| --- | --- | --- | --- | --- | --- | --- |
| 18 | 21 | 4.33:1 | 19.5 mm | 0.096 to 0.097 mm | 0.092 to 0.094 mm | Default |
| 24 | 18 | 3.5:1 | 21 mm | 0.096 to 0.097 mm | 0.092 to 0.094 mm | Identical volume and box |
| 30 | 15 | 3:1 | 22.5 mm | 0.094 to 0.097 mm | 0.084 to 0.093 mm | Identical volume and box |

The gaps are the nearest distances measured with `inspect.clearance` at four steps through one ring tooth pitch (6°): in the carrier's frame the housing turns by 1.5° a step, each planet by 60/`z_p` times that about its own pin and the sun by 60/`z_s` times that the other way. No step at any ratio shows an overlap. At all-max clearances (`bl` 0.2 mm) the gaps are 0.176 to 0.192 mm; at all-min (`bl` 0.05 mm) 0.045 to 0.051 mm, still with no overlap.

At phase 0 reference bodies are added (the motor body, pilot boss and D shaft, the 608, the four M3 x 6 motor screws and the four M3 x 10 cover screws) and every part is checked against them and against each other: nothing overlaps. The motor screw heads sit 0.5 mm under the floor's top, beneath the planets.

## Parameters

| Name | Default | Range | Unit | Source |
| --- | --- | --- | --- | --- |
| `z_s` | 18 | 18 to 30, steps of 6 | teeth | Ratio test |
| `bl` | 0.1 | 0.05 to 0.2 | mm | Proposed; each gear's teeth thinned by this |
| `planet_clear` | 0.15 | 0.1 to 0.3 | mm | fit-test-coupon, running fit |
| `pin_fit` | 0 | 0 to 0.1 | mm | fit-test-coupon, press fit |
| `shaft_clear` | 0.05 | 0 to 0.15 | mm | fit-test-coupon, press fit |
| `pilot_clear` | 0.2 | 0.1 to 0.3 | mm | fit-test-coupon, locating fit |
| `brg_clear` | 0.1 | 0.05 to 0.15 | mm | As bearing-pillow-block |
| `axle_clear` | 0.05 | 0 to 0.15 | mm | fit-test-coupon, snug fit |
| `wall` | 3 | 3 to 6 | mm | Housing wall outside the ring's root |

Other values of `z_s` don't give three equally spaced planets with a 60 tooth ring; 12 would give 24 tooth planets around a 12 tooth sun, which needs an undercut this outline doesn't model.

## Print orientation

- **Ring housing:** motor face down. The ring's teeth stand vertical. The floor bridges the 22.4 mm pilot recess over the 8 mm shaft hole.
- **Sun, planets:** flat. **Planet pins:** standing on end.
- **Carrier:** plate face down, stub up; the pin holes and the shaft tip pocket open to the bed.
- **Output cover:** bearing seat face down, so the seat is a round vertical pocket that holds its size.

## Assembly sequence

1. Heat-set four inserts in the housing's corners.
2. Screw the housing to the motor face with four M3 x 6 from inside, pilot boss in its recess.
3. Press the sun onto the D shaft until it stands 0.5 mm above the floor (6.5 mm above the motor face).
4. Press the three planet pins into the carrier; press the 608 into the cover's seat from below.
5. Put the three planets on the pins, then lower the carrier so the planets mesh with the sun and the ring (turn the carrier slightly to find the mesh).
6. Lower the cover so the 608 goes over the output stub, and screw it down (four M3 x 10).

## Hardware

| Part | Qty | Role |
| --- | --- | --- |
| `608-ball-bearing` | 1 | Output bearing in the cover |
| `m3x6-socket-head-screw` | 4 | Housing to the motor |
| `m3x10-socket-head-screw` | 4 | Output cover to the housing |
| `m3x5.7-heat-set-insert` | 4 | In the housing's corners |

Plus a NEMA 17 stepper (not in the inventory; dimensions below).

## Checks

`python3 tools/check_entry.py --export library/nema17-planetary-gearbox`: **PASS** with SolidCraft 0.67.1 on 2026-12-19. The build rebuilds, every parameter was walked to both ends of its range and back with no failing feature and every sketch at 0 dof, and 50 frozen checks pass (ten parts at defaults, all-max, all-min, and `z_s` 24 and 30). `inspect.interference` finds nothing between the parts.

Every volume and box is worked by hand (hand.py) and matches the build. Each gear's area is its root disc plus `z` teeth, each tooth's outline polygon (the same points the build draws) less the part of it inside the root circle; the ring's spaces are worked the same way and taken out of the housing.

| Part | Defaults (mm³) | Box at defaults (mm) |
| --- | --- | --- |
| Ring Housing | 60379.372 | x and y -34.25 to 34.25, z 0 to 24.5 |
| Sun | 2686.325 | x -9.894 to 9.894, y -10 to 10, z 6.5 to 18.5 |
| Each planet | 3739.025 | Planet 1: x 8 to 30.912, y -11.486 to 11.486, z 6.5 to 18.5 |
| Carrier | 12552.657 | x and y -27.5 to 27.5, z 19 to 45.5 |
| Each planet pin | 314.159 | Pin 1: x 17 to 22, y -2.5 to 2.5, z 7 to 23 |
| Output Cover | 38570.403 | x and y -34.25 to 34.25, z 24.5 to 33.5 |

## Sources and assumptions

- NEMA 17: [Adafruit 324](https://www.adafruit.com/product/324) (42 mm square, M3 holes on a 31 mm square, 5 mm x 24 mm shaft), as [motorized-display-turntable](../motorized-display-turntable/); [Applied Motion HT17-275 drawing](https://www.mouser.com/datasheet/3/229/1/HT17_275_RevJ.PDF) for the 22 mm pilot boss 2 ±0.2 mm high and 31 ±0.1 mm hole spacing. The HT17-275's own holes are 4-40, so the M3 thread is from Adafruit 324.
- 608 bearing, M3 socket head screws (ISO 4762) and M3 x 5.7 heat-set inserts from hardware/INVENTORY.md; the 608 seat as [bearing-pillow-block](../bearing-pillow-block/); clearances from [fit-test-coupon](../fit-test-coupon/).
- Gears: standard involute spur gears, 20° pressure angle, addendum 1 module, dedendum 1.25 module. The ring's spaces are the conjugate outline (1.25 module outward, 1 module inward). Equally spaced planets need (`z_s` + `z_r`)/3 to be a whole number.
- **Assumed:** motor body 34 mm long; a 0.5 mm flat on the motor shaft; motor threads at least 4 mm deep (the M3 x 6 go 3.5 mm in).

## Known limits

- **Untested:** strength and wear of printed module 1 teeth and the 5 mm printed pins, output backlash, efficiency, torque rating and noise. The sun's press fit on the D shaft is untested.
- One stage only; for more reduction, stack a second stage on the carrier.
- The planets float between the floor and the carrier with 0.5 mm each side; there are no thrust washers.
- The sun sits on the motor's shaft with no bearing of its own; side load on the output is carried by the single 608.
