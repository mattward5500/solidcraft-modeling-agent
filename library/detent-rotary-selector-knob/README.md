# Detent rotary selector knob

**Teaches:** indexing a detent from one parameter. The notch under the nub and the tick under the pointer are each one feature, patterned `npos` times about the axis from that start. So any position count keeps the detent and the marks lined up. The click comes from a curved flexure arm: an arc 50° long, rather than a short upright, so it takes the notch's 0.6 mm depth at a low strain.

The knob is [knob-on-shaft](../knob-on-shaft/)'s (D-bore with the flat key joined back in, grip flutes half a pitch off the pointer, pointer groove over the flat), set on a skirt with one V-notch per position. A detent plate, clamped to the panel under the control's nut, carries the arm and its V-nub. Ticks on the plate mark the positions.

![preview](preview.png)

![exploded](exploded-preview.png)

| Position 0 | Position 3 of 12 |
| --- | --- |
| ![position 0](poses/position-0.png) | ![position 3](poses/position-3.png) |
| ![position 0, section](poses/position-0-section.png) | ![position 3, section](poses/position-3-section.png) |

Top views, and sections through the skirt and the arm. Status: `validated_cad` (builds, parameter walk and 13 frozen checks pass, every volume and box worked by hand, the detent and the marks checked at 6, 12 and 24 positions). Not printed yet.

## Saved files

- `detent-rotary-selector-knob.json` and `build.json`: the native model and its build script, at position 0.
- `poses/position-0.json` and `poses/position-3.json`: two checked positions as native models, each with its build script, a top view and a section.
- `subassemblies/`: `knob` and `plate` as editable designs with their build scripts; each carries the full parameter set.
- `generate.py` writes all the scripts.

## Parts

| Part | Body | Process | Notes |
| --- | --- | --- | --- |
| Knob | `Knob` | PETG, printed | 24 mm across, 20 mm tall; skirt 20 mm across, 4 mm tall, with `npos` 0.6 mm V-notches |
| Detent Plate | `Detent Plate` | PETG, printed | 37 mm across, 1.6 mm thick; post, arc arm (1.2 x 3 mm, 50°) and V-nub |

## Location and retention (kept separate)

| Joint | Located by | Held by |
| --- | --- | --- |
| Knob on the shaft | The D-bore on the shaft's flat | A snug push fit (0.2 mm clearance) |
| Detent plate on the panel | Its 7.2 mm hole on the control's bushing | The control's nut; two M3 screws stop it turning |
| Each position | The nub in a notch | The arm's spring |

## Detent check: what stays lined up

At each case a 0.4 mm probe is added on the pointer's line, 13.7 mm out, dipping 0.35 mm into the plate. If a tick lies under the pointer, the probe touches nothing. `inspect.interference` then checks everything.

| `npos` | Positions checked | Nub seated: clash | Probe under the pointer | Turned half a step |
| --- | --- | --- | --- | --- |
| 6 | 0, 1, 3, 5 | none | in a tick | nub overlaps the land by 0.99 mm³ |
| 12 | 0, 1, 3, 5 | none | in a tick | 0.99 mm³ |
| 24 | 0, 1, 3, 5 | none | in a tick | 0.99 mm³ |

The same holds with `arm_ang` 40° and 60°. Seated, the nub's tip stops 0.02 mm short of the notch's root, so it touches nothing. Half a step on, it overlaps the land by the 0.58 mm the arm must flex, at every count. Each step turns the knob clockwise by 360° / `npos`.

## Parameters

| Name | Default | Range | Unit | Source |
| --- | --- | --- | --- | --- |
| `npos` | 12 | 6 to 24 | | Positions round the turn; notches and ticks follow |
| `pos` | 0 | 0 to 5 | | Which position the knob is at |
| `arm_ang` | 50 | 40 to 60 | deg | Flexure arm's sweep; longer is softer |

The knob's shaft, flutes and pointer are knob-on-shaft's defaults, held fixed here. Change them in `generate.py` to suit your control.

## Print orientation

- **Knob:** upside down on its top face, the skirt and bore opening up.
- **Detent Plate:** on its underside; the arm is 1 mm above the plate, a 50° arc bridge from the post.

## Assembly sequence

1. Fit the detent plate over the control's bushing with the nub at the bottom (-Y), screw it to the panel (two M3), and tighten the control's nut on it.
2. Turn the control's shaft to its first position and push the knob on, pointer to the first tick. The nub drops into the notch.

## Hardware

| Part | Qty | Role |
| --- | --- | --- |
| `m3x8-socket-head-screw` | 2 | Hold the plate to the panel so it can't turn; tap the panel or use nuts behind it (not included) |

## Checks

`python3 tools/check_entry.py --export library/detent-rotary-selector-knob`: **PASS** with SolidCraft 0.67.1 on 2026-12-19. The build rebuilds, every parameter was walked to both ends of its range and back with no failing feature and every sketch at 0 dof, and 13 frozen checks pass (both parts at the defaults, at 6 and 24 positions, all-max and all-min; the knob at position 5 of 12 and of 24; the plate at `arm_ang` 40°). `inspect.interference` finds nothing between the parts.

Every volume and box is worked by hand (hand.py: each body's outline layer by layer, the notches and ticks patterned, the knob turned by the position) and matches the build.

| Part | Volume (mm³) | Box (mm) |
| --- | --- | --- |
| Knob | 6996.144 | x and y -12 to 12, z 2.1 to 22.1 |
| Detent Plate | 1672.707 | x and y -18.5 to 18.5, z 0 to 5.6 |

## Sources and assumptions

- Knob body, D-bore, flutes and pointer from [knob-on-shaft](../knob-on-shaft/), with its proposed 6 mm shaft and 1.5 mm flat: measure yours.
- **Assumed:** the control has an M7 threaded bushing (7.2 mm hole); match it to yours.
- Clearances from [fit-test-coupon](../fit-test-coupon/). The skirt, notches, plate, arm, nub and ticks were designed for this entry and are original.
- **Untested:** the click's torque and feel, the arm's flex (0.58 mm at each click) and fatigue in PETG, and wear on the notches.

## Known limits

- The detent is checked seated and half a step on; between them the arm flexes, which CAD does not show.
- There are no end stops: the knob turns all the way round. For a switch with fewer positions than the turn, the control's own stops limit it.
- Not printed yet.
