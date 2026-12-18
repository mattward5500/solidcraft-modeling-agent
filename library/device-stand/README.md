# Device stand

**Teaches:** driving a slanted support from an angle parameter with `sin`, `cos` and `tan` in sketch expressions, so the slot, the support and the base all follow the lean. The whole stand is one side profile extruded to its width, so it prints on its side with the back support's bending stress along the layers.

![preview](preview.png)

## What it is for

Holding a phone or small tablet on a desk, leaning back at `lean` from horizontal. The device's bottom edge sits in a slot between a front lip and a slanted back support, and its back rests on the support. A rear leg ties the top of the support to the base, a triangular window between them saves plastic, and a tail behind the leg resists tipping back. A notch through the lip and floor lets a cable out the front.

## Parameters

| Name | Default | Range | Unit | Drives | Source |
| --- | --- | --- | --- | --- | --- |
| `lean` | 65 | 50 to 75 | deg | Device lean from horizontal | Proposed default: a common desk viewing angle |
| `device_t` | 12 | 6 to 20 | mm | Device thickness, case included | Proposed default: a phone in a case. Measure yours |
| `slot_clear` | 1 | 0.4 to 3 | mm | Gap across the slot over `device_t` | Start from the slip fit on [fit-test-coupon](../fit-test-coupon/); loose on purpose so the device drops in |
| `back_h` | 70 | 50 to 120 | mm | Back support top height above the table | Proposed default |
| `stand_w` | 70 | 50 to 120 | mm | Stand width, the extrusion length of the profile | Proposed default: narrower than a phone held landscape |
| `wall` | 4 | 3 to 6 | mm | Lip, back support and rear leg thickness | Proposed default: ten 0.4 mm perimeters |
| `base_t` | 4 | 3 to 6 | mm | Floor thickness | Proposed default |
| `lip_h` | 10 | 6 to 20 | mm | Front lip height above the floor | Proposed default: above `device_t*cos(lean)` at the defaults |
| `tail` | 15 | 5 to 40 | mm | Base length behind the rear leg | Proposed default |
| `notch_w` | 14 | 8 to 20 | mm | Cable notch width | Proposed default: a USB-C cable with room to spare |

Derived: `slot_w = device_t + slot_clear`, `y0 = wall + slot_w/sin(lean)` (support front face at the floor), `sup_l = (back_h - base_t)/sin(lean)`, `y_top = y0 + sup_l*cos(lean)`, `y_leg = y_top + wall*sin(lean)` and `z_leg = back_h - wall*cos(lean)` (the support's top back corner, where the rear leg rises), `y_back = y0 + wall/sin(lean)` (support back face at the floor), `win_h = (y_leg - wall - y_back)*tan(lean)`.

Why these defaults: 65 degrees is upright enough to read and type beside, 12 mm takes most phones in a case, and a 70 mm back reaches a phone's middle so it doesn't rock. For a tablet, raise `device_t`, `back_h`, `stand_w` and `tail` together (the second frozen check is one such set).

## How it is built

`generate.py` writes `build.json`; edit the generator, not the script.

1. Ten driving parameters and eight derived ones.
2. **Stand Side Profile** on YZ: one closed polyline of ten expression points (front lip, slot floor, back support, rear leg, tail), extruded `stand_w` symmetric along X as Device Stand.
3. **Window:** a triangle on YZ bounded by the support's back face, the rear leg's front face and the floor top, cut through.
4. **Cable Notch:** a rectangle on XY, `notch_w` wide, from in front of the lip back to the support's front face, cut up through the floor and lip.
5. Print face: the side face at x = -`stand_w`/2.
6. `inspect.interference`.

## Hardware and sources

None. The stand stands free.

## Check results

`python3 tools/check_entry.py --export library/device-stand`: **PASS** with SolidCraft 0.67.1 on 2026-12-18. The build rebuilds, every parameter was walked to both ends of its range and back with no failing feature and every sketch at 0 dof, and the three frozen checks below pass.

Expected volumes are worked out by hand: the side profile's area by the shoelace formula over its ten corners, less the window `0.5*a^2*tan(lean)` with `a = y_leg - wall - y_back`, all times `stand_w`, less the notch `notch_w*[wall*(base_t + lip_h) + (y0 - wall)*base_t]`.

| Check | Expected | Measured | Result |
| --- | --- | --- | --- |
| Volume, defaults | (1562.801 - 724.176) x 70 - 14 x 113.376 = 57116.502 mm³ | 57116.502 mm³ | pass |
| Bounding box, defaults | (-35, 0, 0) to (35, 67.745, 70) | same | pass |
| Tablet: `device_t` 20, `slot_clear` 2, `back_h` 110, `stand_w` 110, `tail` 35, `lip_h` 16 | 150805.249 mm³, (-55, 0, 0) to (55, 116.328, 110) | same | pass |
| Steepest: `lean` 75, `back_h` 55, `wall` 5, `base_t` 5, `notch_w` 20 | 50408.528 mm³, (-35, 0, 0) to (35, 51.686, 55) | same | pass |
| Corner cases with no failing feature and volume matching the hand calculation: steepest lean with the shortest, thickest stand and the thickest device; shallowest lean with the largest stand; shallowest lean with the thinnest walls and device | 58982.128, 214372.526, 49434.336 mm³ | same | pass |
| Interference | none | none (one body), nothing unchecked | pass |

The device is not modelled as a body. It clears the lip at every setting: the lip's top back corner sits `slot_w + lip_h*cos(lean)` from the support's front face, always more than `device_t`.

## Print test

Not printed yet. When printed: printer, material, nozzle, layer height, orientation (on its side), the `slot_clear` that lets your device drop in, and whether it tips with your device.

## Known limits

- Tipping is not checked. A tall tablet leaning at a shallow angle puts its weight behind the rear leg; lengthen `tail` until it sits steady.
- Keep `lip_h` above `device_t*cos(lean)` or the device's front bottom corner rides over the lip. This holds at every single-parameter range end from the defaults, but not for a 20 mm device at 50 degrees with the lowest lip.
- At 75 degrees with the shortest back, the window shrinks to a few millimetres wide. It stays valid across the ranges, but the leg and support then nearly merge.
- The cable notch passes a cable lying flat, such as a device charging in landscape or with a right-angle plug. A straight plug in the bottom port of an upright phone needs the device raised off the floor, which this model doesn't do.
- Sharp inside corners at the window and the slot. No fillets were added.
- Not checked: the fit of a real device, grip on a desk, or strength under a press on the screen.
