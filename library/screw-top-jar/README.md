# Screw-top jar

**Teaches:** a printable thread built as a trapezoid tooth section swept up a helix with `solid.coil`, and a mating thread derived from the same section moved out by one named clearance.

![preview](preview.png)

## What it is for

The base pattern for any printed jar, canister or capsule closed by a thread. The jar has a narrowed neck carrying an external thread. The lid is a plate with a skirt whose bore carries the internal thread. The neck steps in by `neck_step`, so the lid's outside matches the jar body's and sits flush. The preview shows the lid seated on the rim.

The thread is a custom trapezoid form defined by its parameters, not a standard series. Its 45 degree default flanks print upright with no support, and its coarse pitch tolerates FDM tolerances.

## The thread section

Jar tooth, in radius and height: root at `r_neck`, crest at `r_crest = r_neck + thread_depth`, a flat of `crest_w` at the crest, flanks at `flank_angle` from the plane square to the axis. The root extends `root_ovl` (0.2 mm, fixed) into the neck wall so the join is a solid overlap.

The lid tooth is the jar's groove less `thread_clr` on every surface: its bore sits `thread_clr` outside the jar crest, its tip sits `thread_clr` outside the jar root, and each flank is moved `thread_clr` along its normal, which is `thread_clr / cos(flank_angle)` axially. Its helix starts half a pitch above the jar's, so the tooth sits mid-groove. `thread_clr` appears only in lid geometry: change it and reprint the lid alone.

## Parameters

| Name | Default | Range | Unit | Drives | Source |
| --- | --- | --- | --- | --- | --- |
| `jar_d` | 70 | 40 to 120 | mm | Outside diameter of jar body and lid | Proposed default |
| `body_h` | 70 | 30 to 150 | mm | Height of the jar body from base to shoulder | Proposed default |
| `wall` | 2 | 1.6 to 3 | mm | Jar side and neck wall thickness | Proposed default |
| `floor_t` | 2 | 1.2 to 3 | mm | Jar floor thickness | Proposed default |
| `neck_step` | 3 | 2.4 to 6 | mm | Radial step from body outside to the jar thread crest; holds the lid wall plus thread_clr so the lid sits flush | Proposed default |
| `thread_pitch` | 5 | 4.5 to 8 | mm | Axial distance between thread turns, single start | Proposed default |
| `thread_depth` | 1.5 | 1 to 1.8 | mm | Radial height of the jar thread tooth, root to crest | Proposed default |
| `flank_angle` | 45 | 30 to 45 | deg | Flank angle from the plane square to the axis (half the included angle) | Proposed default: 45 deg flanks print upright without support (30 deg is the ISO metric half-angle) |
| `crest_w` | 0.6 | 0.4 to 1 | mm | Axial width of the flat on the jar tooth crest | Proposed default |
| `thread_turns` | 2 | 1.5 to 4 | - | Turns of the jar thread; the lid gets half a turn less | Proposed default |
| `thread_clr` | 0.3 | 0.1 to 0.5 | mm | Clearance square to every thread surface between jar and lid; changes the lid only | Set from fit-test-coupon: half its diametral slip-fit clearance plus about 0.1 mm |
| `thread_margin` | 1.5 | 1 to 4 | mm | Plain neck below and above the jar thread | Proposed default |
| `shoulder_gap` | 1 | 0.5 to 3 | mm | Gap between the lid skirt and the jar shoulder when the lid is seated | Proposed default |
| `lid_t` | 2 | 1.6 to 4 | mm | Lid top plate thickness | Proposed default |

Derived parameters (not edited directly): `r_body`, `r_crest`, `r_neck`, `r_neck_in`, `r_body_in`, `r_lid_bore`, `jar_root_w`, `lid_tip_hw`, `lid_root_hw`, `thread_z0`, `neck_top`, `seat_gap`, `lid_z`. `root_ovl` is a fixed constant.

`thread_clr` is square to every thread surface. The fit test coupon reports diametral clearance: start from half of it plus about 0.1 mm, then adjust after a test print.

## How it is built

`generate.py` writes `build.json`; edit the generator, not the script.

1. Fourteen driving parameters and derived ones.
2. **Jar Section:** closed half-section on YZ (sketch x is radius, sketch y is height), every point an expression (0 dof). Revolved 360 degrees into Jar. The inner shoulder runs at 45 degrees so it prints without support.
3. **Jar Tooth:** the trapezoid section on YZ, swept by `solid.coil` (`pitch = thread_pitch`, `revolutions = thread_turns`) and joined to Jar.
4. **Lid Section** revolved into Lid: top plate on the rim and a skirt whose bore is `r_lid_bore`.
5. **Lid Tooth:** the derived section, coiled for `thread_turns - 0.5` turns and joined to Lid.
6. Print faces: the jar floor and the lid's top face (the lid prints upside down, skirt up).
7. `inspect.interference` across both bodies.

## Hardware and sources

No hardware. The thread form is original. The clearance comes from [fit-test-coupon](../fit-test-coupon/).

## Check results

`python3 tools/check_entry.py --export library/screw-top-jar`: **PASS** with SolidCraft 0.67.1 on 2026-12-18. The build rebuilds, every parameter was walked to both ends of its range and back with no failing feature, every sketch at 0 dof and every body closed, and the six frozen checks pass.

Expected values are worked out outside the build: each body is a revolved half-section (Pappus, `2*pi*centroid radius*area`) plus the tooth section swept by screw motion, which Pappus also covers exactly, times the turn count.

| Check | Expected | Result |
| --- | --- | --- |
| Jar volume and bounding box, defaults | 48025.134 mm³, (-35, -35, 0) to (35, 35, 87) | pass |
| Lid volume and bounding box, defaults | 18139.671 mm³, (-35, -35, 71) to (35, 35, 89.212) | pass |
| Jar and Lid, `jar_d` 100, `body_h` 40, `thread_pitch` 6, `thread_clr` 0.4 | 57100.41 and 32612.179 mm³ | pass |
| Jar and Lid, `flank_angle` 30, `thread_turns` 3, `neck_step` 4 | 50415.178 and 25206.445 mm³ | pass |
| Interference, defaults | none (jar and lid, 1 pair intersected) | pass |

Interference was checked only at the defaults. Hand arithmetic for the tooth widths at the parameter extremes shows the jar groove stays open (at least 0.4 mm) across each single-parameter range, but closes at the combination `thread_depth` 1.8, `crest_w` 1, `thread_pitch` 4.5, which is outside what the walk covers.

## Print test

Not printed yet. When printed: printer, material, nozzle, layer height, orientation, measured fit, and the `thread_clr` that gave a lid that turns freely without wobble.

## Known limits

- Parameters are walked one at a time. Keep the jar groove (`thread_pitch - jar_root_w`) wide enough for the lid tooth: the combination above fails.
- `thread_turns` may be fractional, but the jar thread has a hard start and end with no run-out, so a lid can stop a few degrees short of fully seated.
- The lid's modelled position is seated on the rim with `seat_gap` of axial play, not rotated through the thread: the check does not simulate turning the lid.
- No seal, gasket groove or grip knurling. Add a gasket land for liquids.
- Not checked: torque, leak-tightness, or fit on a real print.
