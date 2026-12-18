# Box with lift-off lid

**Teaches:** deriving every mating outline from one wall section. The box, the lid and the lid's lip are all rounded rectangles offset from the same outer outline, so the clearance between lip and box stays even all round at any size, corner radius or fit.

![preview](preview.png)

## What it is for

The base pattern for any printed box, tray or case whose lid simply lifts off. The box is shelled open at the top. The lid is a flat plate that sits on the rim, flush with the outside, and a thin lip under it drops into the opening with `fit_gap` of clearance on each side. A 45 degree chamfer on the lip's leading edge guides it in.

Both parts keep the full `wall` thickness, because the lip sits inside the box opening rather than cutting a step into the box wall. The preview shows the lid seated.

## The section

Everything is measured inward from the outer outline (`box_l` by `box_w`, corner radius `corner_r`):

```
outside        0                       lid plate and box wall start here
box inner      wall                    radius corner_r - wall
lip outer      wall + fit_gap          radius corner_r - wall - fit_gap   (lip_out, lip_out_r)
lip inner      wall + fit_gap + lip_t  radius max(corner_r - lip_in, 0.5) (lip_in, lip_in_r)
```

An offset of a rounded rectangle by `d` is a rounded rectangle `2d` smaller with its radius `d` smaller. Changing the radius with the inset is what keeps the gap the same at the corners as on the straight sides. Copy this whenever one part must fit inside another.

## Parameters

| Name | Default | Range | Unit | Drives | Source |
| --- | --- | --- | --- | --- | --- |
| `box_l` | 80 | 40 to 200 | mm | Outside length of box and lid | Proposed default |
| `box_w` | 60 | 30 to 150 | mm | Outside width of box and lid | Proposed default |
| `box_h` | 40 | 20 to 120 | mm | Box height to the rim, lid not included | Proposed default |
| `wall` | 2 | 1.2 to 4 | mm | Box wall and floor thickness | Proposed default |
| `corner_r` | 6 | 5 to 20 | mm | Outside corner radius; every inner radius is an offset of it. Keep it below `box_w/2` | Proposed default |
| `lid_t` | 2.4 | 1.6 to 4 | mm | Lid plate thickness | Proposed default |
| `lip_h` | 6 | 3 to 12 | mm | Depth the lip reaches into the box | Proposed default |
| `lip_t` | 1.6 | 1.2 to 3 | mm | Lip wall thickness | Proposed default |
| `fit_gap` | 0.2 | 0.05 to 0.5 | mm | Clearance per side between lip and box wall | From [fit-test-coupon](../fit-test-coupon/): half the diametral clearance of the loosest slot that still holds |
| `lead_in` | 0.5 | 0.2 to 1 | mm | 45 degree chamfer on the lip's leading edge | Proposed default |

Derived parameters (not edited directly): `lip_out = wall + fit_gap`, `lip_in = lip_out + lip_t`, `lip_out_r = corner_r - lip_out`, `lip_in_r = max(corner_r - lip_in, 0.5 mm)`.

`fit_gap` is per side. The fit test coupon reports diametral (total) clearance, so halve it. Around 0.15 to 0.25 mm per side gives a lid that lifts off freely on most FDM printers; tighter gives a friction fit.

## How it is built

`generate.py` writes `build.json`; edit the generator, not the script.

1. Ten driving parameters and four derived ones.
2. **Box Outline:** a rounded rectangle on XY with its corners placed by expressions and its radius dimensioned (0 dof). Extruded `box_h`.
3. **Box Shell:** `solid.shell` opens the top face with walls and floor of `wall`. The shell makes the inner radius `corner_r - wall` by itself.
4. **Lid Outline** on a plane offset `box_h`, the same outline, extruded `lid_t` up as a new body, Lid.
5. **Lip Outer** at the same height, inset `lip_out` with radius `lip_out_r`, extruded `lip_h` down and joined to Lid.
6. **Lip Inner**, inset `lip_in` with radius `lip_in_r`, cut `lip_h` down from Lid to hollow the lip.
7. **Lip Lead-in:** `solid.chamfer` of `lead_in` on the lip's bottom outer edge; the tangent chain carries it all round.
8. Print faces: the box floor, and the lid's top face (the lid prints upside down, lip up, with no support).
9. `inspect.interference` across both bodies.

## Hardware and sources

No hardware. The clearance comes from [fit-test-coupon](../fit-test-coupon/).

## Check results

`python3 tools/check_entry.py --export library/box-with-lift-off-lid`: **PASS** with SolidCraft 0.67.1 on 2026-12-18. The build rebuilds, every parameter was walked to both ends of its range and back with no failing feature and every sketch at 0 dof, and the six frozen checks below pass.

Expected volumes are worked out by hand. A rounded rectangle has area `A(L, W, r) = L*W - (4 - pi)*r^2`. The lead-in removes a triangle of `lead_in^2/2` swept along the lip's outline, with Pappus' rule for the corners (centroid `lead_in/3` in from the face).

| Check | Expected | Measured | Result |
| --- | --- | --- | --- |
| Box volume, defaults | 4769.097 x 40 - 4242.266 x 38 = 29557.805 mm³ | 29557.805 mm³ | pass |
| Box bounding box, defaults | (-40, -30, 0) to (40, 30, 40) | same | pass |
| Lid volume, defaults | 11445.833 + 401.359 x 6 - 0.125 x 254.829 = 13822.136 mm³ | 13822.136 mm³ | pass |
| Lid bounding box, defaults | (-40, -30, 34) to (40, 30, 42.4) | same | pass |
| Box and Lid, `box_l` 150, `box_h` 80, `corner_r` 12 | 79078.725 and 24908.536 mm³ | same | pass |
| Box and Lid, `wall` 3, `fit_gap` 0.4, `lip_t` 2.4 (lip inner radius takes the 0.5 mm floor) | 43197.743 and 14883.473 mm³ | same | pass |
| Interference, defaults and four corner cases (thick wall with 0.05 mm gap, shortest box with deepest lip, smallest box with 14 mm corners, largest box) | none | none | pass |
| Gap tracks `fit_gap`: set it to -0.1 mm | overlap band starting 1.9 mm in from the outside, from the chamfer up to the rim | overlap box (±38.1, ±28.1, 34.4 to 40) | pass |
| Gap at `fit_gap` 0 | contact only, no overlap | no interference | pass |

The only contact at defaults is the lid plate resting on the rim, which `inspect.clearance` reports at 0 mm as expected.

## Print test

Not printed yet. When printed: printer, material, nozzle, layer height, orientation, measured fit, and the `fit_gap` that gave a free lift-off.

## Known limits

- `corner_r` must stay above `wall + 1 mm` and below `box_w/2`. Below `wall` the shell has no inner radius to make; at `box_w/2` the outline's sides vanish. The parameter walk changes one value at a time, so these combinations are not walked.
- `lip_h` must leave room above the floor: keep `lip_h < box_h - wall`.
- When `corner_r - lip_in` drops below 0.5 mm the lip's inner corners stay at 0.5 mm, so the lip is slightly thicker at the corners. Harmless, and shown in check 6.
- No grip feature. For a tight fit, add a thumb notch in the box rim or let the lid overhang.
- The lid prints top down. A large flat lid may warp; that is a printer setting, not a model one.
- Not checked: lid retention force, stacking load, or the fit on a real print.
