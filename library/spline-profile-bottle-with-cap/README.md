# Spline-profile bottle with cap

**Teaches:** a bottle whose capacity is a parameter. The body is revolved from a spline side profile (shoulder, waist, base). Its inside is the same spline moved in by the wall, with its points at fixed shares of the inside height, so the inside volume is exactly linear in that height: V = `k_body` × height + `v_top`. The capacity parameter `cap_ml` sets the height from that line. The shoulder is a loft between the body's top circle and the neck, `continuity` g1 at both ends, so it meets both without a crease. The neck is a 28-400 finish at the cap sheet's sizes with a one-turn thread, and the cap's thread is the bottle's groove less a flank clearance. Z = 0 is the finish top, where the cap seats, and everything that mates is placed from it: changing the capacity moves only the base.

![preview](preview.png)

![exploded](exploded-preview.png)

Status: `validated_cad` (builds, parameter walk and 18 frozen checks pass; cap and contents worked by hand, the bottle by hand but for one reviewed constant; thread engagement checked at 15 settings). Not printed yet.

## Saved files

- `spline-profile-bottle-with-cap.json` and `build.json`: the native model and its build script.
- `subassemblies/`: `bottle` and `cap` as editable designs with their build scripts.
- `generate.py` writes the scripts; `hand.py` works the checks; `fit.py` runs the thread and neck test.

## Parts

| Part | Body | Process | Notes |
| --- | --- | --- | --- |
| Bottle | `Bottle` | PETG, printed | 70 mm across, 191.9 mm tall at 500 ml; 1.6 mm nominal wall, 2 mm base |
| Cap | `Cap` | PETG or PP, printed | 30.61 mm across, 11.3 mm tall (the sheet's 28-400 cap) |
| Contents | `Contents` | Reference body, hidden | The inside, brimful to the finish top: it measures the capacity |

## Capacity

The body's inside spline runs through radii 33.4, 29.4 and 32.4 mm at the top, middle and bottom of the inside height, so its volume of revolution scales with that height. `k_body` (2967.2536 mm³ per mm) and `v_top` (53262.605 mm³, the shoulder and neck inside) were measured once from the build at two heights. Integrating a natural cubic spline through the same three radii gives 2967.2526 mm³ per mm, within 0.00004%, so the build's spline is that spline.

| `cap_ml` | Contents (CAD) | Body length | Base at Z |
| --- | --- | --- | --- |
| 250 | 250.000 ml | 66.30 mm | -107.633 |
| 375 | 375.000 ml | 108.43 mm | -149.759 |
| 500 | 500.000 ml | 150.56 mm | -191.886 |
| 625 | 625.000 ml | 192.68 mm | -234.012 |
| 750 | 750.000 ml | 234.81 mm | -276.139 |

## Thread and neck test: what stays fixed

`fit.py` set `cap_ml` to 250, 375, 500, 625 and 750 and `c_f` to 0.2, 0.3 and 0.4 mm (15 settings). At each:

| Check | Result at all 15 settings |
| --- | --- |
| Cap seated on the finish top | No overlap |
| Cap lifted 0.95 × the axial flank gap (`c_f` / cos 30°) | No overlap |
| Cap lifted 1.05 × that gap | The cap's tooth meets the bottle's: the thread holds the cap, and the gap is the one set |
| Cap | Same volume at every capacity (2436.084 mm³ at `c_f` 0.3) |
| Bottle's top | Z = 0 |

## Parameters

| Name | Default | Range | Unit | Source |
| --- | --- | --- | --- | --- |
| `cap_ml` | 500 | 250 to 750 | ml | Brimful capacity |
| `c_f` | 0.3 | 0.2 to 0.4 | mm | Thread flank clearance, cap only ([screw-top-jar](../screw-top-jar/), [fit-test-coupon](../fit-test-coupon/)) |

The finish sizes are parameters marked "Fixed" with their sheet values: `fin_T` 27.38, `fin_E` 24.99, `fin_I` 21.69, `fin_S` 1.17, `fin_H` 11.33, `pitch` 4.233 (6 TPI), `cap_T` 27.81, `cap_E` 25.65, `cap_od` 30.61, `cap_h` 11.3, `cap_ih` 9.91 mm.

## Print orientation

- **Bottle:** on its base. The shoulder leaves the body vertical and reaches the neck vertical; its steepest overhang was not measured.
- **Cap:** on its top, skirt up.

## Checks

`python3 tools/check_entry.py --export library/spline-profile-bottle-with-cap`: **PASS** with SolidCraft 0.67.1 on 2026-12-19. The build rebuilds, both parameters were walked to both ends of their ranges and back with no failing feature and every sketch at 0 dof, and 18 frozen checks pass: the three bodies at the defaults, at 250 and 750 ml, at `c_f` 0.2 and 0.4 mm, and at 250 ml with 0.4 mm.

- **Cap**, worked by hand: Pappus on its half-section plus the tooth's part inside the bore, 2π∫r·w(r)dr over 0.6 turn (screw motion keeps Pappus exact).
- **Contents**: `cap_ml` × 1000 mm³, the parameter's own definition.
- **Bottle**: the outer body as the volume of revolution of a natural cubic spline through 35, 31 and 34 mm, the neck cylinder and the thread by Pappus, less the contents, plus the outer shoulder loft. The loft's 55604.199 mm³ is the one value taken from the build (at the defaults); at 250 and 750 ml the worked bottle still matches, which shows the shoulder and neck did not change.

| Part | 500 ml (mm³) | Box (mm) |
| --- | --- | --- |
| Bottle | 62288.292 | x and y -35 to 35, z -191.886 to 0 |
| Contents | 500000.032 | x and y -33.4 to 33.4, z -189.886 to 0 |
| Cap | 2436.084 | x and y -15.305 to 15.305, z -9.91 to 1.39 |

## Sources and assumptions

- 28-400 finish and cap: The Cary Company, spec sheet for cap 67BH28 ([PDF](https://www.thecarycompany.com/media/pdf/specs/67BH28.pdf)): bottle T 1.078, E 0.984, I min 0.854, S 0.046, H 0.446 in; cap OD 1.205, height 0.445, T 1.095, E 1.010, H 0.390 in; 6 threads per inch.
- **Assumed:** one turn of bottle thread (the 400 series' usual; the sheet doesn't state it); a symmetric 30° trapezoid tooth in place of the sheet's 10° and 45° profile; the shoulder's wall is the gap between two lofts and is about, not exactly, 1.6 mm.
- The body profile, shoulder and the cap's shape beyond the sheet's sizes were set for this entry and are original.

## Known limits

- No liner and no seal: the cap only seats on the finish top. Untested: sealing, the printed thread's strength, the shoulder's printability.
- The capacity is the CAD inside volume to the finish top, not a fill line.
- The thread profile is simplified, so a moulded 28-400 cap is not guaranteed to fit the printed neck.
