# Bearing pillow block

**Teaches:** a bearing seat made as one counterbored hole. The counterbore is the bearing's outer ring plus a press-fit clearance and exactly as deep as the bearing is wide; the through hole is a shoulder sized between the inner ring's outside diameter and the datasheet's housing shoulder maximum. The library's 608 bearing envelope is placed in the seat so an interference check proves it fits.

![preview](preview.png)

## What it is for

Supporting an 8 mm shaft on a 608 ball bearing (the common "skateboard" bearing): a printed axle mount, a spool holder, a pulley or a small linear stage. The bearing presses into the housing from the open face until it stops on the shoulder. Two M3 x 10 socket head screws hold the block down through its feet into M3 heat-set inserts in the part it mounts on.

## Dimensions from the bearing datasheet

Every bearing dimension comes from the NTN-SNR 608 product page, [eshop.ntn-snr.com/en/product/608-SNR/608](https://eshop.ntn-snr.com/en/product/608-SNR/608). The 8 x 22 x 7 mm boundary dimensions are the ISO 15 sizes for a 608, so any maker's 608 fits.

| Symbol | Value | Used for |
| --- | --- | --- |
| d (bore) | 8 mm | The shaft; not cut in this part |
| D (outside diameter) | 22 mm | Bearing bore = D + `bore_clear` |
| B (width) | 7 mm | Bearing bore depth, so the outer ring sits flush with the open face |
| d1 (inner ring outside diameter) | 11.2 mm | Lower limit of `shoulder_d`: the shoulder must clear the spinning inner ring |
| Da max (housing shoulder diameter) | 20 mm | Upper limit of `shoulder_d`: the shoulder must still cover the outer ring |
| rs min (ring chamfer) | 0.3 mm | Why the bore needs no corner relief: the ring's own chamfer clears a sharp printed corner |

## Parameters

| Name | Default | Range | Unit | Drives | Source |
| --- | --- | --- | --- | --- | --- |
| `bore_clear` | 0.1 | 0 to 0.3 | mm | Diametral clearance of the bore over the 22 mm outer ring | From [fit-test-coupon](../fit-test-coupon/): the tightest hole the pin still goes into by hand. 0.1 mm is the coupon's tightest step |
| `shoulder_d` | 16 | 12 to 20 | mm | Hole through the shoulder behind the bearing | Between the datasheet's d1 (11.2 mm, with clearance) and Da max (20 mm). 16 mm is midway |
| `shoulder_t` | 1.5 | 1 to 3 | mm | Shoulder thickness | Proposed default |
| `wall` | 4 | 3 to 6 | mm | Housing wall around the bore | Proposed default |
| `base_t` | 4 | 3 to 4.3 | mm | Foot thickness under the screw heads | From the M3 x 10 screw and the 5.7 mm insert in the inventory: 10 - 5.7 = 4.3 mm at most for full thread engagement |
| `tab_l` | 8 | 7 to 12 | mm | Screw foot length beyond the housing | Proposed default. 7 mm keeps the 5.5 mm screw head clear of the housing |

Derived parameters (not edited directly): `brg_od = 22 mm` and `brg_w = 7 mm` (the datasheet's D and B), `bore_d = brg_od + bore_clear`, `hous_od = bore_d + 2*wall`, `hous_r = hous_od/2` (also the axis height, so the square lower half stands on the base plane), `block_l = brg_w + shoulder_t`, `screw_y = hous_r + tab_l/2`.

Why these defaults: a 4 mm wall is ten printed perimeters at 0.4 mm and does not split when the bearing is pressed in. `bore_clear` is diametral (total), as the fit test coupon reports it; 0.1 mm is a starting point only, because printed holes come out undersize by an amount that depends on the printer.

## How it is built

`generate.py` writes `build.json`; edit the generator, not the script.

1. Six driving parameters and seven derived ones.
2. **Housing Profile** on YZ: a closed polyline (the square lower half and both feet) with every point an expression, 0 dof, extruded `block_l` symmetric along X. This makes the body Pillow Block.
3. **Crown Profile:** a circle of `hous_od` on the axis, extruded and joined, so the top is round.
4. **Bearing Seat:** one `solid.hole` from the +X face, type counterbore. The counterbore is `bore_d` wide and `brg_w` deep (the bearing seat); the through hole is `shoulder_d` (the shoulder).
5. **Screw Hole Left / Right:** `solid.hole` with `clearance: "M3"`, `fit: "normal"` (3.4 mm, ISO 273) through each foot at `screw_y`.
6. **M3 Screw:** two M3 x 10 ISO 4762 socket head cap screws from SolidCraft's standard parts, seated on the hole rims.
7. **608 Bearing:** SolidCraft's standard 608 deep groove ball bearing envelope, picked on the bearing seat's rim and flipped into the hole, so it follows the seat and sits on the shoulder.
8. Print face: the shoulder face (-X). The block prints standing on its back, so the bearing bore is a vertical round pocket and keeps its size.
9. `inspect.interference` across the block, the screws and the bearing.

## Hardware and sources

| Part (inventory id) | Qty | Role | Dimensions used | How it is modelled here |
| --- | --- | --- | --- | --- |
| `608-ball-bearing` (new in this change) | 1 | Pressed into the bore; carries an 8 mm shaft | d 8, D 22, B 7, d1 11.2, Da max 20 mm (table above) | SolidCraft standard part, `parts.insert` bearing 608, seated in the counterbore |
| `m3x10-socket-head-screw` | 2 | Hold the block down through the feet | Head 5.5 mm diameter, 3.0 mm high; 3.4 mm normal clearance hole | SolidCraft standard part, `parts.insert` socket_head_cap_screw M3 x 10, seated on the hole rims |
| `m3x5.7-heat-set-insert` | 2 | In the mounting part, under each foot | 4.0 mm hole, 5.7 mm long | Not modelled here: the insert goes in the part this block mounts on. See [screw-and-insert-bosses](../screw-and-insert-bosses/) for the hole and boss |

## Check results

`python3 tools/check_entry.py --export library/bearing-pillow-block`: **PASS** with SolidCraft 0.67.1 on 2026-12-18. The build rebuilds, every parameter was walked to both ends of its range and back with no failing feature and every sketch at 0 dof, and the three frozen checks below pass.

Expected values are worked out by hand. With `r = (22 + bore_clear)/2 + wall` and `L = 7 + shoulder_t`, the profile area is the square lower half `2*r*r`, plus the half disc on top `pi*r^2/2`, plus both feet `2*tab_l*base_t`. Volume is that area times `L`, less the bearing bore `pi*((22 + bore_clear)/2)^2*7`, less the shoulder hole `pi*(shoulder_d/2)^2*shoulder_t`, less the two 3.4 mm screw holes `2*pi*1.7^2*base_t`.

| Check | Expected | Measured | Result |
| --- | --- | --- | --- |
| Block volume, defaults (r = 15.05, L = 8.5) | 4359.351 mm³ | 4359.351 mm³ | pass |
| Block bounding box, defaults | (-4.25, -23.05, 0) to (4.25, 23.05, 30.1) | same | pass |
| `bore_clear` 0.3, `wall` 6, `shoulder_t` 3 | 7732.701 mm³, (-5, -25.15, 0) to (5, 25.15, 34.3) | same | pass |
| `bore_clear` 0, `shoulder_d` 20, `wall` 3, `base_t` 3, `tab_l` 12 | 3374.304 mm³, (-4.25, -26, 0) to (4.25, 26, 28) | same | pass |
| Bearing envelope vs housing, defaults and the corner cases above plus `shoulder_d` 12 with `shoulder_t` 1 and `bore_clear` 0, and `base_t` 4.3 with `tab_l` 7 | no interference | none, nothing unchecked | pass |
| Bearing seated on the shoulder and flush with the open face | bearing from x = -L/2 + `shoulder_t` to x = L/2, on the axis | -2.75 to 4.25 at defaults; -2 to 5 at `shoulder_t` 3; centred on z = r in every case | pass |
| Screws clear the housing | no interference | none | pass |

## Print test

Not printed yet. When printed: printer, material, nozzle, layer height, orientation (standing on the shoulder face), the `bore_clear` that holds the bearing without cracking the housing, and whether the bearing spins freely once pressed in.

## Known limits

- `shoulder_d` keeps the shoulder off the inner ring only through its range (12 mm minimum against the 11.2 mm d1). The bearing is modelled as a solid envelope, so the interference check cannot see the inner ring rubbing the shoulder below that.
- Only a 608 fits. The bearing size is not a parameter, because the shoulder limits come from the 608 datasheet.
- A press fit in a printed part relaxes over time, above all in PLA when warm. Not checked: holding force, creep, radial load capacity or the bearing's running fit after pressing.
- The heat-set inserts belong to the part the block mounts on, so this model does not check their wall or depth.
- With `tab_l` under 7 mm the screw head starts to touch the housing.
