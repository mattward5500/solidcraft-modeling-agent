# Knob on shaft

**Teaches:** a D-bore made as a round bore with a flat key joined back in, so no sketch arc meets a line at a tangent at any clearance; a feature pattern whose count is a parameter, offset half a pitch so the pointer always lands between flutes; and a configuration row that suppresses the key for a knurled shaft.

![preview](preview.png)

## What it is for

Replacing a lost or broken knob on a potentiometer, rotary encoder or switch with a D-shaft. It pushes on, clears the panel nut, and has a pointer groove on top over the shaft's flat. For a knurled (splined) shaft, activate the **Knurled shaft** row, which leaves a round bore, and set `bore_clear` to the tightest fit from the fit test coupon so the knurls bite.

## Parameters

| Name | Default | Range | Unit | Drives | Source |
| --- | --- | --- | --- | --- | --- |
| `shaft_d` | 6 | 4 to 8 | mm | Shaft diameter | Proposed default: 6 mm is common on hobby potentiometers and encoders. **Measure your shaft** |
| `flat_depth` | 1.5 | 0.5 to 2.5 | mm | Shaft diameter minus its across-flat size | Proposed default: a 6 mm shaft with a 4.5 mm flat. **Measure your shaft** |
| `bore_clear` | 0.2 | 0.1 to 0.6 | mm | Bore clearance on the diameter and across the flat | Snug push fit from [fit-test-coupon](../fit-test-coupon/) |
| `engage` | 8 | 6 to 10 | mm | Shaft length inside the knob above the recess | Proposed default: measure the shaft above the nut and leave a gap |
| `nut_clear_d` | 14 | 10 to 18 | mm | Recess diameter over the panel nut | Proposed default: clears a 7/16 in or M7 nut with a washer |
| `nut_clear_h` | 3 | 1 to 6 | mm | Recess depth over the panel nut | Proposed default |
| `knob_d` | 24 | 20 to 40 | mm | Knob diameter | Proposed default |
| `knob_h` | 16 | 14 to 25 | mm | Knob height | Proposed default |
| `flutes` | 12 | 8 to 16 | count | Number of grip flutes (a whole number) | Proposed default |
| `flute_d` | 3 | 2 to 4 | mm | Flute diameter, centred on the rim | Proposed default |
| `ptr_w` | 1.5 | 1 to 2.5 | mm | Pointer groove width | Proposed default |
| `ptr_l` | 6 | 3 to 8 | mm | Pointer groove length | Proposed default |
| `ptr_d` | 1 | 0.6 to 2 | mm | Pointer groove depth | Proposed default |
| `ptr_edge` | 2 | 1.5 to 3 | mm | Pointer groove's outer end to the rim | Proposed default |

Derived: `bore_r = (shaft_d + bore_clear)/2`, `flat_y = bore_r - flat_depth` (the flat's distance from the axis, toward +Y and the pointer), `bore_top = nut_clear_h + engage`, `flute_a = 90 deg + 180 deg/flutes`.

Why these defaults: a 24 mm by 16 mm knob is a comfortable size for a front panel, 12 flutes give grip without sharp edges, and a 0.2 mm clearance is a snug push fit on most printers. The shaft defaults are only a starting point, since shafts differ: measure the diameter and the across-flat size with calipers.

## How it is built

`generate.py` writes `build.json`; edit the generator, not the script.

1. Fourteen driving parameters (`flutes` has no unit) and four derived ones.
2. **Knob Body:** a circle on XY, extruded `knob_h`.
3. **Grip Flute:** a circle centred on the rim at `flute_a`, cut through, then **Grip Flutes** patterns it `flutes` times about Z.
4. **Shaft Bore:** a round bore of radius `bore_r` cut up to `bore_top`.
5. **Flat Key:** a rectangle from `flat_y` to past the bore, wider than the bore, joined back in. It runs into solid knob on three sides, so it only adds the segment beyond the flat, and no line ever has to meet the bore's arc at a tangent.
6. **Nut Recess:** cut after the key, so the key stops at the recess.
7. **Pointer:** a groove cut down from the top along +Y, over the flat.
8. Configuration: a **Knurled shaft** row that suppresses Flat Key. The design is saved with the Default row active.
9. Print face: the top, so the bore and recess open upward and need no support.
10. `inspect.interference`.

## Hardware and sources

None. The shaft size comes from your part: measure it or read its datasheet.

## Check results

`python3 tools/check_entry.py --export library/knob-on-shaft`: **PASS** with SolidCraft 0.67.1 on 2026-12-18. The build rebuilds, every parameter was walked to both ends of its range and back with no failing feature and every sketch at 0 dof, and the three frozen checks below pass.

Expected volumes are worked out by hand: the cylinder, less `flutes` circle-circle overlaps of radius `flute_d/2` centred on the rim, all times `knob_h`; less the D-bore area (`pi*bore_r^2` minus the segment beyond the flat, `bore_r^2*acos(f/bore_r) - f*sqrt(bore_r^2 - f^2)`) times `engage`; less the recess cylinder; less the pointer `ptr_w*ptr_l*ptr_d`.

| Check | Expected | Measured | Result |
| --- | --- | --- | --- |
| Volume, defaults | 5910.395 mm³ (flute overlap 3.4405, D-bore area 24.5554) | 5910.395 mm³ | pass |
| Bounding box, defaults | (-12, -12, 0) to (12, 12, 16) | same | pass |
| Large knob on a 1/4 in shaft: `knob_d` 36, `knob_h` 22, `flutes` 16, `flute_d` 4, `shaft_d` 6.35, `flat_depth` 1, `engage` 10 | 19458.502 mm³, (-18, -18, 0) to (18, 18, 22) | same | pass |
| Flat past the axis: `shaft_d` 4, `flat_depth` 2.5, `bore_clear` 0.6, `nut_clear_d` 10, `nut_clear_h` 6, `knob_h` 18, `flutes` 8 | 7108.211 mm³, (-12, -12, 0) to (12, 12, 18) | same | pass |
| Knurled shaft row, defaults | 5865.313 mm³ (round bore) | 5865.313 mm³ | pass |
| Interference with a reference D-shaft (`shaft_d`, `flat_depth`, ending 0.5 mm short of the bore's end), added for the check and not saved: defaults, tightest clearance, smallest shaft with the deepest flat, largest shaft with the shallowest flat, large 1/4 in knob | none | none, nothing unchecked | pass |
| Interference with a round reference shaft on the Knurled shaft row, at the default and tightest clearances | none | none | pass |
| The same check finds a real clash: a round shaft in the D-bore | 1 interference | 1 interference | pass |

## Print test

Not printed yet. When printed: printer, material, nozzle, layer height, orientation (top down), the `bore_clear` that pushes on snugly, and whether the knob slips on the shaft.

## Known limits

- The shaft defaults are proposed, not taken from a datasheet. Measure your shaft before printing.
- Flute and pointer clearances hold at every single-parameter range end from the defaults. Combining the smallest knob with the most, largest flutes can make neighbouring flutes overlap, and the pointer groove can reach a flute; the hand formula then no longer applies.
- At the smallest knob with the largest recess, the wall between the recess and the flutes gets thin (about 1 mm).
- The knurled row relies on the knurls biting into the bore. Grip on a real knurled shaft is not checked; a split-shaft knob would need a slot this model doesn't have.
- No set screw. A knob that has to take high torque would need an M3 heat-set insert and set screw, which this model doesn't include.
- Not checked: the fit on a real shaft, torque before slipping, or wear.
