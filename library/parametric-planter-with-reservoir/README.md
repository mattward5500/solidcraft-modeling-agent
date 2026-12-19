# Parametric planter with reservoir

**Teaches:** a nested multi-part assembly built from revolved half-sections. The inner pot is the outer pot's inside surface less one named gap (`nest_gap`) at the same `taper`, so the two always nest. The wick sleeve and fill tower drop through holes in the inner pot floor and seat on collars. The tower and the float are built on the axis and moved out by a derived `fill_x`. The float is a sealed ring-cavity disc whose buoyancy is checked from a derived volume.

![preview](preview.png)
![exploded](exploded-preview.png)

Status: `validated_cad` (builds, every parameter walked to both ends, frozen checks pass, interference sweeps clean). Nothing is print tested. No water-tightness, buoyancy, wicking or print claim is made; see "Not checked".

## Parts

| Part | Body | Process | Notes |
| --- | --- | --- | --- |
| Outer pot | `Outer Pot` | printed | Tapered reservoir cup; overflow hole in the -Y wall |
| Inner pot | `Inner Pot` | printed | Planting pot with flange, flat floor, sleeve hole with collar recess, tower hole with guide ring |
| Wick sleeve | `Wick Sleeve` | printed | The wicking channel: bore `wick_d + 2*wick_clear`, seating collar |
| Fill tower | `Fill Tower` | printed | Filler tube from the water up past the rim, foot plate float stop, float window facing +X |
| Float | `Float` | printed | Sealed ring-cavity disc, long stem, flag |
| Wick | `Wick` | bought, envelope only | Cotton cord, **assumed 6 mm**, not in the hardware inventory |

## Location and retention (kept separate)

| Joint | Located by | Held by |
| --- | --- | --- |
| Inner pot to outer pot | Shared taper and `nest_gap` keep the cones coaxial; flange on the rim sets the height | Gravity and the soil load |
| Sleeve to inner pot | Sleeve hole (`plug_clear` per side) and the collar recess | Gravity on the collar |
| Tower to inner pot | Tower hole (`plug_clear`) through floor and guide ring (`guide_h`); the collar rests on the ring top | Gravity on the collar and the soil around it |
| Float to tower | Bore, `float_clear` per side; foot plate sets the lowest position | Captive, free to move |
| Wick to sleeve | Bore, `wick_clear` per side | The soil |

There are no fasteners, so nothing from the M3 and heat-set insert standard is used. A tipped planter can shed the sleeve, tower and float: they are loose parts.

## Shared parameters

- `taper`, `wall`, `nest_gap`: set both pots, so a change keeps the gap even.
- `pot_h`, `flange_t`, `win_rim`: set the window height, the float length and the tower length together.
- `float_r`, `float_clear`, `tube_wall`: set the float disc, the tower bore, the tower collar and `fill_x`.
- `res_h`, `floor_t`, `ip_floor`: set the inner floor, the full line, the overflow hole, the sleeve and the tower foot.
- `wick_d`, `wick_clear`, `sleeve_wall`, `collar_w`: set the sleeve, its collar, the floor hole and the recess.

## Parameters

Ranges are not enforced by SolidCraft. Derived checks to read after changing a parameter: `tower_room = fill_x - guide_ro - collar_r` (keep above 2 mm), `float_draft` (must stay below `float_h`) and `float_rise` (must stay positive).

| Name | Default | Range | Unit | Drives | Source |
| --- | --- | --- | --- | --- | --- |
| `pot_d` | 150 | 140 to 200 | mm | Outer pot outside diameter at the rim; sets every nested radius | Proposed default |
| `pot_h` | 120 | 100 to 200 | mm | Outer pot height; the fill tower and float lengthen with it | Proposed default |
| `taper` | 4 | 0 to 8 | deg | Wall draft shared by outer and inner pot | Proposed default |
| `wall` | 2.4 | 1.6 to 4 | mm | Outer pot wall thickness | Proposed default: six 0.4 mm perimeters |
| `floor_t` | 2.4 | 1.6 to 4 | mm | Outer pot floor thickness | Proposed default |
| `res_h` | 45 | 35 to 80 | mm | Reservoir depth: inner pot floor height above the outer floor | Proposed default |
| `ip_wall` | 2 | 1.6 to 3 | mm | Inner pot wall thickness | Proposed default |
| `ip_floor` | 3.2 | 2.8 to 5 | mm | Inner pot floor thickness; must exceed collar_t + 1.2 | Proposed default |
| `flange_t` | 3 | 2 to 5 | mm | Inner pot flange thickness | Proposed default |
| `rim_lip` | 6 | 4 to 12 | mm | Flange reach past the outer pot outside | Proposed default |
| `nest_gap` | 0.4 | 0.3 to 1 | mm | Radial gap between the nested pots | Set from fit-test-coupon sliding fit |
| `plug_clear` | 0.3 | 0.2 to 0.5 | mm | Radial clearance of sleeve and tower in the floor holes | Set from fit-test-coupon |
| `wick_d` | 6 | 4 to 10 | mm | Wick cord diameter | ASSUMPTION: measure the cord that is bought |
| `wick_clear` | 0.5 | 0.3 to 1 | mm | Radial clearance of the wick in the sleeve bore | Proposed default |
| `sleeve_wall` | 2 | 1.6 to 3 | mm | Wick sleeve wall thickness | Proposed default |
| `sleeve_foot` | 3 | 2 to 8 | mm | Gap from outer floor to the sleeve bottom | Proposed default |
| `sleeve_rise` | 8 | 4 to 20 | mm | Sleeve height above the inner pot floor | Proposed default |
| `collar_w` | 4 | 3 to 6 | mm | Width of the sleeve seating collar | Proposed default |
| `collar_t` | 1.6 | 1.2 to 2 | mm | Depth of the collar recess in the inner pot floor | Proposed default |
| `wick_rise` | 25 | 10 to 50 | mm | Wick height above the inner pot floor, buried in soil | Proposed default |
| `float_r` | 16 | 14 to 20 | mm | Float disc radius; sets the fill tower bore | Proposed default |
| `float_clear` | 0.6 | 0.4 to 1 | mm | Radial clearance of the float in the tower bore | Set from fit-test-coupon |
| `float_h` | 24 | 18 to 32 | mm | Float disc height | Proposed default |
| `shell_t` | 1.2 | 0.8 to 2 | mm | Wall of the float's sealed cavity | Proposed default: three 0.4 mm perimeters |
| `core_r` | 6.8 | 5 to 10 | mm | Solid core radius inside the cavity ring (limits the roof bridge) | Proposed default |
| `stem_d` | 4 | 3 to 6 | mm | Float stem diameter | Proposed default |
| `flag_r` | 8 | 6 to 12 | mm | Flag radius | Proposed default |
| `flag_h` | 12 | 10 to 16 | mm | Flag height (45 degree cone plus cylinder) | Proposed default |
| `petg_rho` | 1.27 | 1.2 to 1.35 | - | PETG density in g/cm3 for the buoyancy estimate | ASSUMPTION: typical PETG datasheet value, not measured |
| `tube_wall` | 2 | 1.6 to 3 | mm | Fill tower wall thickness | Proposed default |
| `lip_t` | 2.4 | 1.6 to 4 | mm | Tower foot stop plate thickness | Proposed default |
| `stop_w` | 6 | 4 to 8 | mm | Reach of the foot plate under the float edge | Proposed default |
| `foot_gap` | 5 | 3 to 10 | mm | Gap from outer floor to tower foot | Proposed default |
| `full_gap` | 8 | 6 to 15 | mm | Full water line below the inner pot floor; must exceed overflow_d + 3 | Proposed default |
| `tower_gap` | 1.5 | 1 to 4 | mm | Clearance from tower collar to the inner pot wall | Proposed default |
| `guide_h` | 12 | 8 to 20 | mm | Guide ring height | Proposed default |
| `guide_w` | 3 | 2.4 to 5 | mm | Guide ring and collar width | Proposed default |
| `win_w` | 10 | 6 to 14 | mm | Float window width | Proposed default |
| `win_rim` | 6 | 4 to 15 | mm | Window bottom edge above the flange top | Proposed default |
| `top_margin` | 5 | 3 to 10 | mm | Tower wall above the window | Proposed default |
| `overflow_d` | 5 | 3 to 8 | mm | Overflow hole diameter | Proposed default |

## How it is built

`generate.py` writes `build.json` and `exploded-build.json`; edit the generator, not the scripts.

1. Parameters, then each part is one closed half-section on the YZ plane (sketch x = radius, sketch y = height) revolved about Z. Every point is an expression, so every sketch is at 0 degrees of freedom.
2. **Outer Pot**: section, then the **Overflow Hole**, a cylinder cut through the -Y wall with its bottom 1 mm above the full line.
3. **Inner Pot**: section with the outside at the outer pot's inside less `nest_gap`, the flange on the rim; then the **Guide Ring** (joined), **Tower Hole**, **Sleeve Hole** and **Collar Recess**.
4. **Wick Sleeve**: tube with a flat seat and a 45 degree collar cone.
5. **Fill Tower** is built on the axis (tube, collar cone, foot plate, **Float Window** cut), then moved by `fill_x`. `fill_x` is the smaller of the position that clears the inner pot wall at the guide ring and the one that clears the outer pot wall at the tower foot.
6. **Float**: disc, stem and flag revolved, then the sealed **Float Cavity** is cut as a ring (`core_r` to `float_r - shell_t`), so the cavity roof bridges only about 9 mm. Moved by `fill_x`.
7. **Wick**: cylinder envelope.
8. Print faces and `inspect.interference` over all six bodies.

## Print orientation and splits

- Outer pot: base down. The 5 mm overflow hole is horizontal in a vertical wall and needs no support.
- Inner pot: floor underside down, flat. The flange is the only overhang, about `rim_lip + nest_gap + wall` wide (8.8 mm at defaults): print it with support or a brim and expect a rough underside, or shrink `rim_lip`.
- Wick sleeve: top end down, so the collar cone is a 45 degree overhang and the flat seat prints last.
- Fill tower: filler end down, collar cone overhanging at 45 degrees, foot plate bridging the bore last. About 152 mm tall at defaults: check the printer's height.
- Float: disc down, stem up. The flag underside is 45 degrees. A sealed cavity needs a slicer setting that prints all of its perimeters; a leaking float sinks.
- Splits: the sleeve and tower are separate from the inner pot so the pot prints flat and the long parts print upright.

## Assembly sequence

1. Thread the wick through the sleeve so about `wick_rise` stands above the sleeve top.
2. Drop the sleeve into the inner pot floor hole until the collar seats.
3. Drop the tower through its hole until the collar rests on the guide ring.
4. Lower the float into the tower from the top until it rests on the foot plate.
5. Lower the inner pot into the outer pot until the flange rests on the rim.
6. Add soil around the sleeve and tower. Fill water through the tower until it runs from the overflow hole.

## Hardware

None from [hardware/INVENTORY.md](../../hardware/INVENTORY.md). The wick is a cotton cord of **unconfirmed** diameter (6 mm assumed): measure it and set `wick_d`. It is not added to the inventory because no supplier part was chosen.

## Checks

Expected values are worked out by hand in `entry.json` (Pappus on each half-section, closed-form for the float, a numeric integral for the overflow hole) and match the build to 1e-6.

| Check | Expected | Measured | Result |
| --- | --- | --- | --- |
| Outer Pot volume, defaults | 157072.258 mm3 | 157072.262 | pass |
| Inner Pot volume | 127726.585 | 127726.585 | pass |
| Wick Sleeve volume | 3502.666 | 3502.666 | pass |
| Fill Tower volume | 35357.461 | 35357.461 | pass |
| Float volume (equals `float_vol`) | 10506.491 | 10506.491 | pass |
| Wick volume | 2041.407 | 2041.407 | pass |
| Same six volumes and bounding boxes at `taper` 0, `pot_d` 180, `pot_h` 160, `res_h` 60 | by hand | all within 1e-6 | pass |
| Same at `taper` 8, `pot_d` 190, `pot_h` 140, `res_h` 55, `wall` 3, `float_r` 20, `float_h` 28, `wick_d` 8 | by hand | all within 1e-6 | pass |
| Interference, all six bodies, defaults and those two cases | 0 | 0 | pass |
| Interference, each of 41 parameters at min and max alone (82 runs) | 0, no failing feature, 0 dof, bodies closed | 0 | pass |
| Overflow hole | 5 mm hole at height 42.9 mm in the -Y wall | 5.0 mm at z 42.9, y -62.03 | pass |
| Float draft at defaults | below `float_h` 24 | 16.59 mm | pass (estimate) |
| Float rise, empty to full | positive | 13.01 mm | pass (estimate) |
| Tower room at defaults | above 2 mm | 11.39 mm | pass |

The interference tool reports the sealed `Float Cavity` as a warning ("closed cavity, opens on no face"). That void is intended.

## Parameter limits worth knowing

- Keep `tower_room` above 2 mm. The sweep of single parameters is clean, but `pot_d` 140 with `float_r` 20 gives about -1.6 mm (worked by hand, from the derived formulas) and the collars would collide; `pot_d` 190 with `float_r` 20 builds clean.
- `float_r` below 14 mm: the float's draft exceeds its height (it sinks to the rim). `float_h` and the stem set the weight: re-read `float_draft` after changing them.
- `full_gap` must exceed `overflow_d` + 3 mm so the overflow hole sits below the inner pot floor.
- `ip_floor` must exceed `collar_t` + 1.2 mm.

## Float gauge limit (design finding)

A 16 mm radius float carrying a 95 mm stem sinks to about 16.6 mm (estimate) before it floats. So the flag stays at the bottom of the window until the water is about 26 mm deep and then rises through the remaining 13 mm to the full line at 39 mm. The gauge reads "low" below that, not a level. A bigger `float_r`, a shorter `pot_h` or a lower `petg_rho` improves it; a foam float would too. This follows from the assumed density and a perfectly sealed cavity.

## Not checked

Water-tightness of the printed walls and the float cavity, buoyancy, wicking rate, the strength of the long tower and stem, print success of the flange overhang, and any growth or UV claim. The clearances are proposals: replace `nest_gap`, `plug_clear`, `float_clear` and `wick_clear` from a printed [fit-test-coupon](../fit-test-coupon/).

## Sources and assumptions

- No datasheet applies; no electronics or manufactured part with published dimensions is used.
- ASSUMPTIONS: `wick_d` 6 mm cotton cord; `petg_rho` 1.27 g/cm3; wall thicknesses of 2.4 mm; all clearances.
- Related entries: [fit-test-coupon](../fit-test-coupon/) for clearances, [screw-top-jar](../screw-top-jar/) for the revolved half-section pattern, [box-with-lift-off-lid](../box-with-lift-off-lid/) for nested parts sized as offsets of one outline.
