# Desk cable grommet

**Teaches:** a two-part round fitting from one revolved half-section. The sleeve's outside diameter is the desk hole less a fit clearance, a counterbore in the flange seats a separate cap flush with the top, and the cap's cable slot is a stadium cut from the cap's centre out past its rim.

![preview](preview.png)

## What it is for

Lining a cable hole in a desk top. The sleeve drops into the hole and its flange rests on the desk; the cap drops into the flange, flush with it, and the slot lets cables out from the middle. Turn the cap to point the slot where the cables go, or lift it out to pass a large plug. Sized for the two common grommet holes, 60 mm and 80 mm.

## Dimensions from grommet makers

| Dimension | Value | Source | Used for |
| --- | --- | --- | --- |
| Desk hole | 60 mm and 80 mm | Hafele selection 5.33, two-piece round grommet with rotating top (631.26.301/901 and 631.26.302/902) | Range of `hole_d` |
| Flange diameter | 70 mm on a 60 mm hole, 88 mm on an 80 mm hole | Same Hafele page | `flange_lap` 5 and 4 mm, so the default 5 and the range 4 to 6 |
| Flange diameter | 68 mm on a 60 mm hole | Tameson OCS 49.80.018 cable grommet | Lower end of `flange_lap` (4 mm) |
| Cap opening | 22 mm | Hafele drawing, beside the open-cap view | Default `slot_w`. The drawing doesn't label what this dimension is; it is taken as the cable opening |
| Desk thickness | 19 to 64 mm | Hafele grommet panel thickness range | Range of `desk_t` (sleeve length) |
| Grommet depth | 19 mm (flexible), 24 mm (round) | CableOrganizer Economical Desk Grommets drawing | 19 mm default `desk_t` |
| Rim thickness | 3 mm overall | Same CableOrganizer drawing | Starting point for `flange_t` and `cap_t` |

Neither maker gives a tolerance on the hole. `hole_clear` covers the difference between the nominal hole and the one you drilled.

## Parameters

| Name | Default | Range | Unit | Drives | Source |
| --- | --- | --- | --- | --- | --- |
| `hole_d` | 60 | 60 to 80 | mm | Desk hole diameter | Hafele, 60 and 80 mm holes |
| `hole_clear` | 0.5 | 0.2 to 1.5 | mm | Diametral clearance of the sleeve in the hole | Proposed default. Measure the hole: a hole saw cuts slightly oversize |
| `desk_t` | 19 | 19 to 64 | mm | Sleeve length, the thickest desk top it lines | Hafele panel range; CableOrganizer's 19 mm depth |
| `cap_clear` | 0.4 | 0.1 to 0.6 | mm | Diametral clearance of the cap in the counterbore | From [fit-test-coupon](../fit-test-coupon/): a hole that slides freely. The range is the coupon's ladder |
| `slot_w` | 22 | 10 to 30 | mm | Cable slot width | Hafele's 22 mm cap opening. Set it to the widest plug that must pass |
| `flange_lap` | 5 | 4 to 6 | mm | Flange overlap on the desk past the hole | Hafele and Tameson flange sizes |
| `flange_t` | 4 | 3 to 6 | mm | Flange thickness above the desk | Proposed default: CableOrganizer's 3 mm rim plus a 1 mm ledge under the cap |
| `cap_t` | 3 | 2 to 3 | mm | Cap thickness and counterbore depth | Proposed default, CableOrganizer's 3 mm. Max is the smallest `flange_t`, so a ledge is always left |
| `wall` | 2.5 | 2 to 4 | mm | Sleeve wall | Proposed default: five 0.5 mm extrusion widths |
| `ledge` | 2 | 1.5 to 3 | mm | Width of the ledge the cap rests on | Proposed default |

Derived parameters (not edited directly): `r_out = (hole_d - hole_clear)/2`, `r_in = r_out - wall`, `r_flange = hole_d/2 + flange_lap`, `r_seat = r_in + ledge` (the counterbore), `z_seat = flange_t - cap_t` (the ledge height), `cap_r = r_seat - cap_clear/2`.

Why these defaults: the 60 mm hole is the more common size, 19 mm is the usual desk top, and the 22 mm slot passes a bundle of cords or a USB plug. A 0.5 mm clearance lets the sleeve drop into a hole-saw hole without forcing it; a sleeve that has to be tapped in may split the desk's laminate.

## How it is built

`generate.py` writes `build.json`; edit the generator, not the script. The desk's top face is the plane Z = 0 and the hole's axis is Z.

1. Ten driving parameters and six derived ones.
2. **Sleeve Section** on YZ: one closed eight-point polyline, the half-section of the tube, flange and counterbore. **Sleeve** revolves it 360 degrees about Z. This makes the body Sleeve.
3. **Cap Outline** on XY at `z_seat`: a circle of `cap_r`, extruded `cap_t` up to the flange top. This makes the body Cap.
4. **Cable Slot Outline**: a slot `slot_w` wide from the cap's centre to past its rim. **Cable Slot** cuts it from the Cap only.
5. Print faces: the flange top for Sleeve and the cap's top, so both print with their visible faces on the bed.
6. `inspect.interference` between the two bodies.

Every sketch ends at 0 degrees of freedom.

## Hardware and sources

None. No bought parts. The grommet dimensions are in the table above.

## Check results

`python3 tools/check_entry.py --export library/desk-cable-grommet`: **PASS** with SolidCraft 0.67.1 on 2026-12-18. The build rebuilds, every parameter was walked to both ends of its range and back with no failing feature and every sketch at 0 dof, and the eight frozen checks below pass.

Expected values are worked out by hand. With `ro`, `ri`, `rf`, `rs`, `zs` as the derived parameters above, Sleeve = `pi*((ro^2 - ri^2)*desk_t + (rf^2 - ri^2)*zs + (rf^2 - rs^2)*cap_t)`. With `R = cap_r` and `h = slot_w/2`, Cap = `cap_t*(pi*R^2 - pi*h^2/2 - (h*sqrt(R^2 - h^2) + R^2*asin(h/R)))`: the disc less the slot's round end at the centre and its straight part out to the rim.

| Check | Sleeve expected | Cap expected | Measured | Result |
| --- | --- | --- | --- | --- |
| Defaults | 13503.351 mm³ | 5512.952 mm³ | same, with bounding boxes | pass |
| `hole_d` 80, `desk_t` 64, `slot_w` 30, `wall` 4, `ledge` 3, `flange_lap` 6, `flange_t` 6 | 74409.015 | 9566.052 | same | pass |
| `hole_d` 80, `hole_clear` 1.5, `cap_clear` 0.1, `slot_w` 10, `cap_t` 2, `flange_t` 3 | 16748.812 | 8559.883 | same | pass |
| `hole_clear` 0.2, `cap_clear` 0.6, `wall` 2, `ledge` 1.5, `flange_lap` 4 | 10835.07 | 5536.97 | same | pass |

**Cap fits the sleeve at both hole sizes (the extra check).** For this check only, a reference desk top is added to the saved design after the parameter changes: a 200 mm square slab `desk_t` thick below Z = 0, with a round hole at the nominal 60 or 80 mm. It is not part of the build. `inspect.interference` and `inspect.clearance` were run on all three pairs.

| Case | Cap and sleeve | Sleeve and desk |
| --- | --- | --- |
| 60 mm hole, defaults | no interference; contact only, the cap on its ledge | no interference; contact only, the flange on the desk |
| 80 mm hole | same | same |
| 60 mm hole, `desk_t` 64 | same | same |
| 80 mm hole, `desk_t` 64, `hole_clear` 0.2, `cap_clear` 0.1 (tightest fits) | same | same |
| The three corner cases above | no interference | |
| Control: `cap_clear` -0.2, outside the range | 1 interference, so the check catches an oversize cap | |
| Control: 80 mm hole, `hole_clear` -0.5 | | 1 interference, so the check catches an oversize sleeve |

The cap's radial gap in its counterbore is `cap_clear/2` (0.2 mm at the default), measured from the bounding boxes: cap radius 29.05 mm in a 29.25 mm counterbore.

## Print test

Not printed yet. When printed: printer, material, nozzle, layer height, the `hole_clear` that drops into your drilled hole, the `cap_clear` that lifts out and turns freely, and whether the 2 mm ledge prints cleanly.

## Known limits

- The sleeve prints flange down, so the ledge under the cap is a flat ring overhanging `ledge` (2 mm) inward from the counterbore wall. Not checked: how cleanly that prints without supports.
- The cap only turns and lifts out. It has no stop, detent or closing shutter like the Hafele rotating top, and nothing holds it in if the desk is turned over.
- The sleeve has no barbs or clips: it relies on a close fit and the flange. A loose hole may need tape or a dab of glue.
- `hole_d` between 60 and 80 builds and checks clean, but only 60 and 80 mm are sourced sizes.
- Hafele's 22 mm opening is not labelled on its drawing; it is taken as the cable opening. Check that your plugs pass before printing many.
- Not checked: strength of the cap's thin ring beside a wide slot (`slot_w` 30 on a 60 mm hole leaves about 15 mm each side), or creep of the flange under load.
