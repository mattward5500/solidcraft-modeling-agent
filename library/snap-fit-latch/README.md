# Snap-fit latch

**Teaches:** designing a printed cantilever snap fit from its parts. One fully defined arm-and-hook profile carries the lead-in angle, retention angle, undercut and land as parameters. The slot clearance and axial play come from the fit-test-coupon, travel stops take the closing load instead of the hook, there is a release path behind the arm, and the arm prints lying down so its length runs along the layers.

![preview](preview.png)

## What it is for

This is the library's standard clip for joining two printed parts without hardware. The **Latch Base** has a cantilever arm with a hook at its tip and two travel stops. The **Lid** is a panel with a slot. Pushed down over the arm, the slot edge rides up the hook's lead-in face, bends the arm back, and the hook snaps over the lid's top face. The lid lands on the stops, so pressing harder loads the stops and not the hook.

Each job is a separate feature, so each can be tuned alone:

| Job | Feature | Driven by |
| --- | --- | --- |
| Lead-in | Hook's upper face | `lead_in_angle`, `hook_depth` |
| Retention | Hook's lower face against the lid top | `retention_angle`, `hook_depth`, `snap_gap` |
| Travel stop | Two pads under the lid | `stop_h` = `beam_len - snap_gap - lid_t` |
| Location | Slot round the arm | `slot_clear` |
| Release | Room behind the arm in the slot | `hook_depth + slot_clear` |

To reuse it in a box or enclosure, copy the arm-and-hook profile onto the wall that carries it, cut the slot or window in the mating wall, and set the stop height from the same `beam_len - snap_gap - lid_t` relation.

## Parameters

| Name | Default | Range | Unit | Drives | Source |
| --- | --- | --- | --- | --- | --- |
| `beam_len` | 16 | 10 to 30 | mm | Free arm length, base to retention face | Proposed default; check `insert_strain_pct` |
| `beam_t` | 2 | 1.2 to 3 | mm | Arm thickness in the bending direction | Proposed default; check `insert_strain_pct` |
| `beam_w` | 6 | 4 to 12 | mm | Arm width and latch base width | Proposed default |
| `root_r` | 0.8 | 0.5 to 1.5 | mm | Root fillet | Proposed default |
| `hook_depth` | 1 | 0.6 to 1.6 | mm | Hook undercut | Proposed default |
| `lead_in_angle` | 30 | 20 to 45 | deg | Lead-in face angle from the arm axis | Proposed default |
| `retention_angle` | 0 | 0 to 45 | deg | Retention face tilt from square: 0 locks, larger pulls apart | Proposed default |
| `hook_land` | 0.6 | 0.4 to 1.5 | mm | Flat land on the hook | Proposed default |
| `slot_clear` | 0.3 | 0.1 to 0.4 | mm | Clearance per side, arm to slot | Set it from the fit-test-coupon on the printer in use; 0.3 is a starting value |
| `snap_gap` | 0.2 | 0.1 to 0.5 | mm | Axial play, hook to lid, when latched | Proposed default |
| `lid_t` | 3 | 2 to 5 | mm | Lid panel thickness | Proposed default |
| `base_t` | 3 | 2 to 5 | mm | Base plate thickness | Proposed default |

Derived parameters (not edited directly):

- `z_ret = base_t + beam_len`, `z_land = z_ret + hook_depth*tan(retention_angle)`, `z_lead = z_land + hook_land`, `z_tip = z_lead + hook_depth/tan(lead_in_angle)`: the hook's profile heights
- `stop_h = beam_len - snap_gap - lid_t` and `z_lid = base_t + stop_h`: the lid lands `snap_gap` below the hook
- `plate_l`, `lid_w`, `stop_l` (4 mm) and `lid_wall` (3 mm)
- `engagement = hook_depth - slot_clear`: how far the hook overlaps the lid. 0.7 mm at the defaults
- `insert_deflection = hook_depth - slot_clear`: how far the arm bends at the hook as the lid goes on
- `insert_strain_pct = 150*beam_t*insert_deflection/beam_len^2`: peak root strain in percent, from the design-guide formula for a straight rectangular cantilever. 0.82 % at the defaults

Keep `insert_strain_pct` under the allowable strain for the material you print, from its maker's data or a design guide. This entry does not fix a value because it is printer- and material-agnostic.

## How it is built

`generate.py` writes `build.json`, so edit the generator rather than the script.

1. Add the parameters and the derived values above.
2. **Base Plate:** a centre rectangle `plate_l` by `base_t` on the YZ plane, extruded symmetric by `beam_w`. Every Latch Base feature is drawn on YZ and extruded the same way, so the part is a single prism.
3. **Travel Stops:** two `stop_l` by `stop_h` rectangles at the ends of the plate, joined.
4. **Arm And Hook:** one closed `sketch.line` polyline of seven points, every one an expression (root back, root front, retention face, land, lead-in face, tip), joined. Because the points are placed by parameters, the sketch is fully defined with no extra constraints.
5. **Arm Root Fillets:** `root_r` on the two edges where the arm meets the plate.
6. **Lid:** a `lid_w` by `plate_l` rectangle on a plane at `z_lid`, extruded `lid_t`.
7. **Slot:** a closed four-point polyline, `beam_w + 2*slot_clear` wide and running from `slot_clear` in front of the arm to `hook_depth + slot_clear` behind it, cut through the lid.
8. **Print faces:** the Latch Base on its side face, so the arm lies flat and bends along its layers; the Lid on its underside.
9. `inspect.interference` across both bodies reports 0 overlaps.

Every sketch ends at 0 degrees of freedom.

## Hardware and sources

No hardware. Sources:

- Cantilever deflection for a constant rectangular section, y = 0.67 ε L² / t, so ε = 1.5 t y / L²: Bayer MaterialScience, *Snap-Fit Joints for Plastics, A Design Guide*.
- Clearances: [fit-test-coupon](../fit-test-coupon/).

## Check results

`python3 tools/check_entry.py --export library/snap-fit-latch` passed with SolidCraft 0.67.1 on 2026-12-18. The walk took every parameter to its minimum, its maximum and back to its default. It found no feature errors, every sketch at 0 dof and every body closed. A 3MF export with `lay_on_print_faces` lays the Latch Base on its 6 mm side and the Lid flat.

| Check | Expected | Result |
| --- | --- | --- |
| Latch Base at defaults | 1215.629 mm³, ±3 x ±10.3 x 0..21.332 | Pass |
| Lid at defaults | 707.4 mm³, ±6.3 x ±10.3 x 15.8..18.8 | Pass |
| Latch Base, `retention_angle` = 30 deg | 1224.289 mm³, tip at 21.909 | Pass |
| Latch Base, `lead_in_angle` = 45 deg | 1204.648 mm³, tip at 20.6 | Pass |
| Latch Base, `beam_len` = 24 | 1695.629 mm³, tip at 29.332 | Pass |
| Lid, `beam_len` = 24 | 707.4 mm³, carried up to 23.8..26.8 | Pass |
| Latch Base, `slot_clear` = 0.4 | 1219.229 mm³, ±10.4 | Pass |
| Lid, `slot_clear` = 0.4 | 721.2 mm³, ±6.4 x ±10.4 | Pass |
| Interference | 0 | 0 |
| `engagement` / `insert_strain_pct` at defaults | 0.7 mm / 0.82 % | 0.7 mm / 0.8203 % |

Every expected volume is hand-computed from the formula in its `entry.json` note.

## Print test

Not printed yet. When printed, record the printer, material, orientation, the fit-test-coupon clearance used for `slot_clear`, insertion and release feel, and whether the arm cracked or took a set after repeated cycles.

## Known limits

- The latch is checked in its latched position only. The arm's bent shape during insertion is not modeled; `insert_deflection` and `insert_strain_pct` give it by formula.
- Strain is not limited by the ranges: thick, short arms with a deep hook reach about 6.8 % (`beam_t` 3, `beam_len` 10, `hook_depth` 1.6, `slot_clear` 0.1). Check `insert_strain_pct` after every change.
- Insertion and pull-off forces, creep and fatigue are not calculated or tested.
- `engagement` falls to 0.2 mm at `hook_depth` 0.6 with `slot_clear` 0.4, which will barely hold. Keep the hook at least a few tenths deeper than the clearance.
- The arm has a constant section. A tapered arm spreads the strain more evenly but is not modeled here.
