# Desk-edge headphone hanger

**Teaches:** driving a clamp from the thing it grips. The jaw opening is the desk thickness plus a slide-on gap, and the screw length sets how big that gap can be, because the screw has to cross it before it bears on the desk.

![preview](preview.png)

## What it is for

Hanging a pair of over-ear headphones under the edge of a desk. The hanger slides onto the desk edge, and an M3 screw running in a heat-set insert in the lower jaw is turned up against the desk's underside by a printed thumb knob. The headband rests on an open seat below the desk, with a lip at its end. Desk thickness is a parameter, so one print fits one desk; reprint for another.

## Dimensions from sources

| Dimension | Value | Source | Used for |
| --- | --- | --- | --- |
| Desk top thickness | 3.4 cm | IKEA LAGKAPTEN table top product page | `desk_t` default |
| Worktop thickness | 3.8 cm | IKEA KARLBY worktop product page | Top of the `desk_t` range (40 mm leaves 2 mm margin) |
| Panel thickness | 19 to 64 mm | Hafele selection catalogue 5.33, desk grommets (also cited in [desk-cable-grommet](../desk-cable-grommet/)) | Bottom of the `desk_t` range, 19 mm |
| Insert hole, boss wall | 4.0 mm, 1.6 mm | `m3x5.7-heat-set-insert` in hardware/INVENTORY.md | Insert hole in the lower jaw |
| Screw length, head | 10 mm, 5.5 × 3 mm | `m3x10-socket-head-screw` (ISO 4762) in hardware/INVENTORY.md | Screw reach; knob pocket |

No headband width was found in a published source, so the seat size is a proposed default (see Known limits).

## Parameters

| Name | Default | Range | Unit | Drives | Source |
| --- | --- | --- | --- | --- | --- |
| `desk_t` | 34 | 19 to 40 | mm | Desk top thickness, sets the jaw opening | IKEA LAGKAPTEN; range from Hafele 19 mm and IKEA KARLBY 38 mm |
| `clamp_gap` | 3 | 1.5 to 3.5 | mm | Gap between desk underside and lower jaw, closed by the screw | Proposed default. Must stay under the 4 mm the screw stands above the jaw |
| `edge_c` | 0.5 | 0.2 to 1 | mm | Gap between desk edge and the clamp's back | Proposed default |
| `jaw_l` | 30 | 20 to 40 | mm | Jaw reach over and under the desk | Proposed default |
| `jaw_t` | 4 | 3 to 6 | mm | Upper jaw thickness | Proposed default |
| `wall` | 4 | 3 to 6 | mm | Back, seat and lip wall | Proposed default |
| `width` | 30 | 20 to 40 | mm | Width along the desk edge | Proposed default |
| `drop` | 20 | 10 to 40 | mm | Drop from the lower jaw to the seat | Proposed default |
| `seat` | 35 | 25 to 45 | mm | Seat depth the headband rests on | Proposed default; no published headband width found |
| `hook_lip` | 10 | 6 to 15 | mm | Lip height at the seat's end | Proposed default |
| `knob_d` | 14 | 12 to 20 | mm | Thumb knob diameter | Proposed default: over twice the 5.5 mm screw head |

Derived parameters: `bt = 6` (lower jaw thickness, 0.3 mm more than the 5.7 mm insert), `zj = -desk_t - clamp_gap` (lower jaw top), `z0 = zj - bt` (lower jaw underside), `zs = z0 - drop` (seat top), `xb = edge_c + wall`, `xs = -jaw_l/2` (screw axis), `insert_hole_d = 4`, `head_d = 5.5`, `head_h = 3`, `knob_h = 6`, `pocket_d = head_d + 0.2`.

## How it is built

`generate.py` writes `build.json`. The desk top is at Z = 0 and its edge at X = 0, with the desk at X < 0.

1. Eleven driving parameters and eleven derived ones.
2. **Hanger Profile** on XZ: one closed 14-point polyline for the upper jaw, the back, the lower jaw, the seat and the lip. Extruded `width` symmetric. This makes the body Hanger.
3. **Insert Hole**: a 4 mm hole through the lower jaw at `xs`.
4. An M3x10 socket head screw from the library's ISO screws, inserted on the hole's rim so it follows parameter changes. It is shown fully driven: its tip stands 4 mm above the jaw.
5. **Knob** on XY under the lower jaw: a `knob_d` disc `knob_h` thick. **Head Pocket** cuts a `pocket_d` × 3 mm pocket for the screw head. This makes the body Knob.
6. Print faces: one side face of the profile for Hanger, so it prints flat on its side with no supports and its layers run along the C rather than across the jaws; the knob's flat face for Knob.
7. `inspect.interference` between Hanger, Knob and the screw.

Every sketch ends at 0 degrees of freedom.

## Hardware

| Part | Qty | Role |
| --- | --- | --- |
| `m3x5.7-heat-set-insert` | 1 | In the lower jaw; the clamp screw runs in it |
| `m3x10-socket-head-screw` | 1 | Clamp screw; tip bears on the desk underside, knob on its head |

## Check results

`python3 tools/check_entry.py --export library/desk-edge-headphone-hanger`: **PASS** with SolidCraft 0.67.1 on 2026-12-18. The build rebuilds, every parameter was walked to both ends of its range and back with no failing feature and every sketch at 0 dof, and the six frozen checks pass.

Expected values are worked out by hand. Hanger = shoelace area of the profile × `width` − π·2²·6 (insert hole). Knob = π·(`knob_d`/2)²·6 − π·(5.7/2)²·3.

| Check | Hanger expected | Knob expected | Measured | Result |
| --- | --- | --- | --- | --- |
| Defaults (34 mm desk) | 23474.602 mm³ | 847.075 mm³ | same, with bounding boxes | pass |
| Every parameter at its maximum | 59804.602 | 1808.403 | same | pass |
| Every parameter at its minimum | 8150.602 | 602.031 | same | pass |

**Clamp closes on the thinnest and thickest desk (the extra check).** For this check only, a reference desk top (X from −200 to 0, Z from −`desk_t` to 0) is added to the saved design after the parameter changes; it is not part of the build. `inspect.interference` and `inspect.clearance` were run between the desk, the Hanger, the Knob and the screw. The screw is modelled fully driven, so its overlap with the desk is how far it can travel past the desk's underside: that is the clamp's reserve, `4 - clamp_gap`.

| Case | Hanger and desk | Screw reach past the desk underside |
| --- | --- | --- |
| Defaults, 34 mm desk | no interference; upper jaw rests on the desk top | 1.0 mm |
| `desk_t` 19 | no interference | 1.0 mm |
| `desk_t` 40 | no interference | 1.0 mm |
| `desk_t` 19, `clamp_gap` 1.5 | no interference | 2.5 mm |
| `desk_t` 40, `clamp_gap` 3.5 | no interference | 0.5 mm |
| `desk_t` 19, `clamp_gap` 3.5, `edge_c` 0.2, `jaw_l` 40 | no interference | 0.5 mm |
| Control: desk 1 mm thinner than `desk_t` | no interference | 0 mm, the screw just reaches |
| Control: `clamp_gap` 4.5 (outside its range) | no interference | −0.5 mm, the screw can't reach, so the check catches a gap the screw can't close |
| Control: desk 3.5 mm thicker than `desk_t` | 1 interference, so the check catches a desk the jaws can't take | 4.5 mm |

At every `desk_t` and `clamp_gap` in range, the jaws slide on with no interference and the screw can still be turned at least 0.5 mm past the desk's underside, so the clamp closes. The knob sits on the lower jaw's underside when fully driven and never touches the desk.

## Print test

Not printed yet. When printed: printer, material, layer orientation, how hard the knob can be turned before the jaws flex, and whether the default seat holds a real headband.

## Known limits

- One print fits one desk thickness, within `desk_t - (4 - clamp_gap)` to `desk_t`. Reprint for another desk.
- The screw's reserve is small: 0.5 mm at the largest `clamp_gap`. A thinner desk than set, or a soft desk edge, can use it up. A longer screw (M3x12 is not in the inventory) would need a new hardware entry.
- The knob is a printed disc over the screw head. It is pressed or glued on; not checked: how much torque it carries before it slips.
- The jaws are a cantilevered C. Not checked: how much the jaws open under the clamp load or under a heavy headset, or creep over time.
- The seat and lip sizes are proposed defaults. No published headband width was found, so a very wide or padded headband may not fit the default 35 mm seat.
- The screw tip bears directly on the desk's underside and may mark it. A pad is not modelled.
