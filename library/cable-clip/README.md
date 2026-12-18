# Cable clip

**Teaches:** a flexing snap-on ring drawn as one side profile and extruded along the cable. The bore is the bundle diameter plus a fit clearance, the mouth is narrower than the bundle by a squeeze parameter, and the clip prints on its side so the arms bend along the layer lines.

![preview](preview.png)

## What it is for

Holding a bundle of cables against a desk, a wall panel or the inside of an enclosure. The bundle is pushed into the mouth, spreads the two arms and snaps into the bore. One M3 socket head screw through the side tab holds the clip down, into an M3 heat-set insert or a tapped hole in whatever it mounts on.

## Parameters

| Name | Default | Range | Unit | Drives | Source |
| --- | --- | --- | --- | --- | --- |
| `bundle_d` | 8 | 3 to 20 | mm | Diameter of the bundle the clip holds | Measure the bundle. 8 mm is a proposed default, a few USB or power leads |
| `fit_clear` | 0.4 | 0 to 1.5 | mm | Diametral clearance between bundle and bore | From [fit-test-coupon](../fit-test-coupon/): the diametral clearance of a hole that slides freely |
| `mouth_squeeze` | 1.5 | 0.5 to 2 | mm | How much narrower the mouth is than the bundle | Proposed default. More squeeze holds harder and strains the arms more |
| `clip_wall` | 2 | 1.2 to 2.5 | mm | Ring wall thickness | Proposed default |
| `clip_w` | 10 | 8 to 25 | mm | Clip width along the cable | Proposed default. 8 mm still clears the 5.5 mm screw head |
| `base_t` | 3 | 3 to 5 | mm | Foot and tab thickness, and the floor under the bore | Proposed default |
| `tab_l` | 9 | 8 to 14 | mm | Screw tab length beyond the ring | Proposed default. 8 mm keeps the screw head clear of the ring |

Derived parameters (not edited directly): `bore_d = bundle_d + fit_clear`, `ring_od = bore_d + 2*clip_wall`, `ring_r = ring_od/2`, `mouth_w = bundle_d - mouth_squeeze`, `z_c = base_t + bore_d/2` (ring centre height, so the bore's bottom sits on the foot), `hole_y = ring_r + tab_l/2`.

Why these defaults: 8 mm covers the usual desk bundle of two to four leads, and a 2 mm PLA or PETG ring with 1.5 mm of squeeze snaps on by hand without cracking in most hobby prints. `fit_clear` is diametral (total), as the fit test coupon reports it.

## How it is built

`generate.py` writes `build.json`; edit the generator, not the script.

1. Seven driving parameters and six derived ones.
2. **Foot Profile** on YZ: a closed polyline with every point an expression (0 dof), extruded `clip_w` symmetric along X. This makes the body Cable Clip.
3. **Ring Profile:** a circle of `ring_od` at `z_c`, extruded and joined.
4. **Bore Profile:** a circle of `bore_d` at `z_c`, cut 2 mm wider than the clip so no end face is left coplanar.
5. **Mouth Profile:** a rectangle `mouth_w` wide from the ring's centre height up past its top, cut the same way. The ring's round outside guides the bundle in and spreads the arms, so the mouth needs no separate lead-in.
6. **Screw Hole:** `solid.hole` with `clearance: "M3"` and `fit: "normal"` (3.4 mm, ISO 273) through the tab at `hole_y`.
7. **M3 Screw:** an M3 x 8 ISO 4762 socket head cap screw from SolidCraft's standard parts, seated on the hole's rim, so it follows the hole when the ring grows.
8. Print face: the clip's end face at x = -`clip_w`/2. The part prints on its side with the C-ring in the layers.
9. `inspect.interference` across the clip and the screw.

## Hardware and sources

| Part (inventory id) | Qty | Role | Dimensions used | How it is modelled here |
| --- | --- | --- | --- | --- |
| `m3x8-socket-head-screw` | 1 | Holds the clip down through the tab | Head 5.5 mm diameter, 3.0 mm high; 3.4 mm normal clearance hole | SolidCraft standard part, `parts.insert` socket_head_cap_screw M3 x 8, seated on the hole rim |

The screw goes into an M3 heat-set insert (`m3x5.7-heat-set-insert`, see [screw-and-insert-bosses](../screw-and-insert-bosses/)) or a tapped M3 hole in the mounting surface. With a 3 mm tab, an 8 mm screw leaves 5 mm of thread below the clip, which fills the 5.7 mm insert.

## Check results

`python3 tools/check_entry.py --export library/cable-clip`: **PASS** with SolidCraft 0.67.1 on 2026-12-18. The build rebuilds, every parameter was walked to both ends of its range and back with no failing feature and every sketch at 0 dof, and the three frozen checks below pass.

Expected values are worked out by hand from the profile. With `ri = bore_d/2`, `ro = ring_r` and `a = mouth_w/2`, the profile area is the foot rectangle `(2*ro + tab_l)*base_t`, plus the ring disc `pi*ro^2`, less the part of the disc inside the foot (a circular segment, `ro^2*acos(d/ro) - d*sqrt(ro^2 - d^2)` with `d = ri`), less the bore `pi*ri^2`, less the mouth's strip through the ring `S(ro) - S(ri)` with `S(r) = a*sqrt(r^2 - a^2) + r^2*asin(a/r)`. Volume is that area times `clip_w`, less the 3.4 mm hole through the tab. The top of the bounding box is `z_c + sqrt(ro^2 - a^2)`, where the mouth cuts the ring.

| Check | Expected | Measured | Result |
| --- | --- | --- | --- |
| Clip volume, defaults | 102.8125 x 10 - 27.237 = 1000.888 mm³ | 1000.888 mm³ | pass |
| Clip bounding box, defaults | (-5, -6.2, 0) to (5, 15.2, 12.48) | same | pass |
| Clip, `bundle_d` 16, `clip_w` 16 | 2432.336 mm³, (-8, -10.2, 0) to (8, 19.2, 18.375) | same | pass |
| Clip, `bundle_d` 4, `clip_wall` 1.6, `mouth_squeeze` 1 | 652.341 mm³, (-5, -3.8, 0) to (5, 12.8, 8.691) | same | pass |
| Screw hole is the M3 normal clearance | 3.4 mm, so the default volume above holds | matches | pass |
| Interference, defaults and four corner cases (`bundle_d` 20, `bundle_d` 3, `tab_l` 8 with `base_t` 5, `clip_wall` 2.5 with `bundle_d` 3 and `mouth_squeeze` 2) | none | none, nothing unchecked | pass |
| Screw follows the hole | screw centre at `hole_y` (10.7 at defaults, 16.7 at `bundle_d` 20, 8.2 at `bundle_d` 3) | 10.7, 16.7, 8.2 | pass |

## Print test

Not printed yet. When printed: printer, material, nozzle, layer height, orientation (on its side), the `fit_clear` and `mouth_squeeze` that snap on by hand and hold, and whether the arms crack after repeated use.

## Known limits

- `clip_wall` must stay below `base_t`, or the ring pokes through the bottom of the foot. The parameter walk changes one value at a time, so that combination is not walked.
- `mouth_squeeze` must stay below `bundle_d`. At the smallest bundle (3 mm) and largest squeeze (2 mm) the mouth is 1 mm wide, which a real bundle will not pass without a much thinner wall.
- The screw is placed by its joint to the hole. With a tab under 8 mm the head starts to overlap the ring.
- The arms are not checked for strain or creep. A bundle that is much larger than `bundle_d` will crack the ring; PETG forgives more than PLA.
- Not checked: holding force, how many times it can be snapped on and off, or the fit on a real print.
