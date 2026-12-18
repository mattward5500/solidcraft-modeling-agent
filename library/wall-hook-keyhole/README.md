# Wall hook with keyhole mount

**Teaches:** a keyhole for a screw head, sized from the screw's standard head, and a load path from the arm through a gusset into the back plate. Plate, gusset, arm and tip are one side profile extruded to the hook's width, so the part prints on its side with the arm's bending stress along the layers.

![preview](preview.png)

## What it is for

Hanging a bag, headphones, a cable loop or a tool on a wall or panel from one screw. Drive an M3 socket head screw into the wall and leave it standing proud by about `lip_t`. Push the hook's keyhole entry over the head and let it drop: the shank slides up the slot and the head is trapped in the channel behind the lip. Lift and pull to take it off.

## The keyhole

Cut from the back face, which lies on the wall:

```
depth 0 to lip_t                     shank slot, slot_w wide, from the entry up to z_top
depth lip_t to lip_t + head_h + gap  head channel, channel_w wide, from the entry up to z_top
depth 0 to key_depth                 round entry, entry_d, at z_entry = z_top - travel
```

`channel_w = 5.5 mm head + head_clear`, `entry_d = channel_w + 1 mm`, `slot_w = 3 mm shank + shank_clear`. Making the entry 1 mm wider than the channel keeps the entry and channel from meeting on a tangent, and lets the head drop in without hunting. Both slots are `sketch.slot.center_to_center` with expression centres, so they are fully defined and round at the top end, where the screw comes to rest centred.

## Parameters

| Name | Default | Range | Unit | Drives | Source |
| --- | --- | --- | --- | --- | --- |
| `hook_w` | 20 | 16 to 30 | mm | Hook width, the extrusion length of the whole profile | Proposed default |
| `plate_h` | 50 | 40 to 80 | mm | Back plate height | Proposed default |
| `back_t` | 8 | 8 to 12 | mm | Back plate thickness; holds the keyhole | Proposed default: keyhole depth plus at least 1 mm of front skin at every range end |
| `reach` | 30 | 20 to 50 | mm | Arm reach from the plate's front face | Proposed default |
| `arm_t` | 6 | 4 to 7 | mm | Arm thickness | Proposed default |
| `tip_h` | 14 | 10 to 20 | mm | Tip height above the arm's underside | Proposed default |
| `tip_t` | 4 | 3 to 6 | mm | Tip thickness | Proposed default |
| `rib_h` | 12 | 8 to 20 | mm | Gusset height under the arm | Proposed default |
| `root_r` | 2 | 1 to 3 | mm | Fillet at the arm's top root | Proposed default |
| `lip_t` | 2 | 1.5 to 3 | mm | Plastic between the wall and the screw head | Proposed default |
| `head_clear` | 0.6 | 0.3 to 1 | mm | Diametral clearance of the head channel over the head | From [fit-test-coupon](../fit-test-coupon/) |
| `shank_clear` | 0.4 | 0.2 to 0.8 | mm | Diametral clearance of the shank slot over the shank | From [fit-test-coupon](../fit-test-coupon/) |
| `head_gap` | 0.5 | 0.3 to 1 | mm | Head channel depth beyond the head height | Proposed default |
| `travel` | 8 | 6 to 12 | mm | Drop from the entry to the slot's top end | Proposed default |
| `key_margin` | 8 | 6 to 15 | mm | Plate top to the slot's top end | Proposed default |

Fixed values from the screw (ISO 4762 M3, [hardware/INVENTORY.md](../../hardware/INVENTORY.md)): `head_d = 5.5 mm`, `head_h = 3 mm`, `shank_d = 3 mm`. Derived: `channel_w`, `entry_d`, `slot_w` as above, `key_depth = lip_t + head_h + head_gap`, `z_top = plate_h - key_margin`, `z_entry = z_top - travel`, `gusset_l = 0.6*(reach - tip_t)`.

Why these defaults: a 30 mm reach and 14 mm tip take a bag strap or a headphone band; a 20 mm wide, 8 mm thick plate leaves 2.5 mm of front skin over the keyhole. Clearances are diametral, as the fit test coupon reports them.

## How it is built

`generate.py` writes `build.json`; edit the generator, not the script.

1. Fifteen driving parameters, three fixed screw values and seven derived ones.
2. **Hook Side Profile** on YZ: one closed polyline of ten expression points (back plate, gusset, arm, tip), extruded `hook_w` symmetric along X as Wall Hook.
3. **Arm Root Fillet:** `root_r` on the concave edge where the arm's top meets the plate.
4. **Keyhole Entry:** a circle on XZ (sketch y is world -Z), cut `key_depth` from the back face.
5. **Shank Slot:** a slot from the entry's centre to `z_top`, cut `lip_t` from the back face.
6. **Head Channel:** the same slot `channel_w` wide, on XZ offset `lip_t`, cut `head_h + head_gap` deeper.
7. **M3 Screw:** an M3 x 10 ISO 4762 socket head cap screw from SolidCraft's standard parts, seated on the shank slot's round end at the lip's inner face, so it shows where the screw ends up and follows the keyhole when parameters change.
8. Print face: the side face at x = -`hook_w`/2.
9. `inspect.interference` across the hook and the screw.

## Hardware and sources

| Part (inventory id) | Qty | Role | Dimensions used | How it is modelled here |
| --- | --- | --- | --- | --- |
| `m3x10-socket-head-screw` | 1 | Wall screw the hook hangs on | Head 5.5 mm diameter, 3.0 mm high, shank 3 mm | SolidCraft standard part, `parts.insert` socket_head_cap_screw M3 x 10, seated on the shank slot end |

Drive the screw into an M3 heat-set insert (`m3x5.7-heat-set-insert`, see [screw-and-insert-bosses](../screw-and-insert-bosses/)) or a tapped hole in the panel, and stop with the head's underside about `lip_t` + 0.25 mm off the surface. With 10 mm of screw that leaves about 7.7 mm in the wall at the default lip.

## Check results

`python3 tools/check_entry.py --export library/wall-hook-keyhole`: **PASS** with SolidCraft 0.67.1 on 2026-12-18. The build rebuilds, every parameter was walked to both ends of its range and back with no failing feature and every sketch at 0 dof, and the three frozen checks below pass.

Expected volumes are worked out by hand. The side profile's area comes from the shoelace formula over its ten corners, plus `root_r^2*(1 - pi/4)` for the concave root fillet. The keyhole removes the entry cylinder `pi*(E/2)^2*key_depth`, the shank slot `lip_t*[s*travel + pi*s^2/8 - S(E/2, s/2)]` and the head channel `(head_h + head_gap)*[c*travel + pi*c^2/8 - S(E/2, c/2)]`. Each slot's lower round end is already inside the entry, and `S(r, a) = a*sqrt(r^2 - a^2) + r^2*asin(a/r)` is the part of its straight section that is.

| Check | Expected | Measured | Result |
| --- | --- | --- | --- |
| Hook volume, defaults | 706.4584 x 20 - (217.756 + 40.297 + 156.960) = 13714.157 mm³ | 13714.157 mm³ | pass |
| Hook bounding box, defaults | (-10, 0, 0) to (10, 38, 50) | same | pass |
| Hook, `reach` 45, `hook_w` 28, `plate_h` 70 | 27877.824 mm³, (-14, 0, 0) to (14, 53, 70) | same | pass |
| Hook, `lip_t` 3, `head_clear` 1, `travel` 12, `back_t` 10 | 15484.700 mm³, (-10, 0, 0) to (10, 40, 50) | same | pass |
| Interference, defaults and six corner cases (shortest plate with the largest margin, shortest plate with the longest travel, deepest lip, tightest clearances, shallowest channel in the thickest plate, shortest and stiffest arm) | none | none, nothing unchecked | pass |
| Screw follows the keyhole | head underside at `lip_t` and centre at `z_top` (2 and 42 at defaults, 3 at `lip_t` 3, 25 with `plate_h` 40 and `key_margin` 15) | same | pass |

## Print test

Not printed yet. When printed: printer, material, nozzle, layer height, orientation (on its side), the `head_clear` and `shank_clear` that slide freely, and how the hook holds a known load.

## Known limits

- Load capacity is not checked. The gusset and root fillet are there because the arm's root carries the bending moment, but no load case, material data or test backs a rating.
- The screw must stand proud of the wall by about `lip_t`. Set too far out, the hook rocks; too close, the head will not enter the channel.
- `key_margin + travel + entry_d/2` must stay below `plate_h`. At the shortest plate with the longest travel and the largest margin together the entry would break out of the bottom; the walk changes one value at a time, so that combination is not walked.
- `tip_h` must stay above `arm_t`, and `gusset_l` is 0.6 of the arm's free length so it always ends before the tip.
- Printed on its side, the head channel's top is a 3.5 mm bridge. Fine on most printers; check it on yours.
- Not checked: the fit on a real print, creep under a hanging load, or wall anchor strength.
