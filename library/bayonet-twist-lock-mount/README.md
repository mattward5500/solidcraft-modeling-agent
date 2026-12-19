# Bayonet twist-lock mount

**Teaches:** rotary engagement. Lugs pass down through notches in a lip, then turn under it to hold axially. A ramp on each lug's leading top edge leads it under, stop blocks set the lock angle, and a detent holds the lock. Every angular feature (notches, stops, the detent dome and the flange's detent holes) is set from the lug frame, so the lug count and the diameter can change while the lock angle, the clamp gap and the detent position stay put. Also shows:
- one lug, notch and stop built on the +X axis and patterned `n` times with a count expression;
- an undercut groove opened from the mounting face, so the receiver is one printed part;
- a detent spring cut from the plate itself: a thin cantilever tongue with a dome on its end.

![preview](preview.png)

![exploded](exploded-preview.png)

Status: `validated_cad` (builds, parameter walk and 14 frozen checks pass, every volume and box worked by hand, the lock checked in seven poses in eight cases). Not printed yet. **Clamp force and the detent's holding torque are untested.**

## Subassemblies

Each is saved as an editable design in `subassemblies/` (`<name>.json`) with its build script (`<name>.build.json`); every script carries the full parameter set.

| Subassembly | Parts | Interface |
| --- | --- | --- |
| `receiver` | Receiver | Plate, lip with `n` notches, undercut groove with `n` stop blocks, detent tongue and dome, four inserts underneath |
| `adapter` | Adapter | Flange with two detent holes and two top inserts, spigot, `n` ramped lugs. Built with its lugs in the notches and turned by `lock_ang` |

## Parts

| Part | Body | Process | Notes |
| --- | --- | --- | --- |
| Receiver | `Receiver` | PETG, printed | 62.5 mm square, 7.1 mm thick at defaults; 3 mm lip round a 30 mm bore; groove 18.7 mm radius, open underneath |
| Adapter | `Adapter` | PETG, printed | 56.2 mm flange, 7 mm thick; 29.6 mm spigot; lugs 8 mm wide, 3 mm out, 3 mm high, ramp 3 mm long and 1 mm deep |

## Location and retention (kept separate)

| Joint | Located by | Held by |
| --- | --- | --- |
| Receiver on the panel | Its four screws | Four M3 x 8 from behind into its inserts |
| Adapter, radially | The spigot in the bore (`fit_c` gap) | (location only) |
| Adapter, axially | The flange on the plate's top face | The lugs under the lip, `clamp_gap` below it |
| Adapter, angle | The stops, against each lug's leading face | The detent dome in the flange's lock hole |

## Lug and diameter test: what stays fixed

The lug test changes `n` from 2 to 4; the diameter test changes `D` from 24 to 40 mm. In each case the built (locked) adapter is turned and lifted, and `inspect.interference` measures what overlaps the receiver.

| Pose | What it shows | 2 lugs | 3 lugs | 4 lugs | D 24 | D 40 |
| --- | --- | --- | --- | --- | --- | --- |
| Locked (as built) | Nothing clashes | 0 | 0 | 0 | 0 | 0 |
| Lifted by `clamp_gap` | The lugs' flats reach the lip exactly | 0 | 0 | 0 | 0 | 0 |
| Lifted 0.1 mm more | The lip holds the lugs | 3.03 mm³ | 4.55 mm³ | 6.06 mm³ | 4.17 mm³ | 4.49 mm³ |
| Turned 0.5° past the lock | The stops set the lock angle | 1.60 mm³ | 2.40 mm³ | 3.20 mm³ | 1.96 mm³ | 3.15 mm³ |
| Half way (`lock_ang` / 2) | Only the dome is pressed down | 1.1875 mm³ | 1.1875 | 1.1875 | 1.1875 | 1.1875 |
| Unlocked (turned back `lock_ang`) | The dome sits in the entry hole, the lugs in the notches | 0 | 0 | 0 | 0 | 0 |
| Unlocked, lifted 20 mm | The adapter comes straight out | 0 | 0 | 0 | 0 | 0 |

The half-way overlap is exactly the dome's cap above the plate, π x 0.6² x (3 x 1.25 - 0.6) / 3 = 1.1875 mm³, so nothing but the dome touches the flange while it turns. The same seven poses pass at all-max, all-min, and with four lugs on a 24 mm bore at a 40° lock, the tightest corner of the ranges. Above 40° that corner fails: the stops of one lug reach the next notch, so `lock_ang` stops at 40°.

## Parameters

| Name | Default | Range | Unit | Source |
| --- | --- | --- | --- | --- |
| `n` | 3 | 2 to 4 | (count) | The lug test runs 2 to 4 |
| `D` | 30 | 24 to 40 | mm | Bore; the diameter test runs 24 to 40 |
| `lock_ang` | 35 | 30 to 40 | deg | Set by the stops |
| `clamp_gap` | 0.1 | 0 to 0.3 | mm | Axial play when locked; 0 is line to line |
| `fit_c` | 0.2 | 0.15 to 0.3 | mm | Spigot to bore, from [fit-test-coupon](../fit-test-coupon/) |

## Print orientation

- **Receiver:** on its underside, the groove open to the bed. The lip overhangs the groove by 3.7 mm at defaults (3.8 at `D` 24): support it there unless your printer holds that overhang.
- **Adapter:** on its flange top, lugs up; the ramps print as plain steps in Z.

## Assembly sequence

1. Heat-set the four inserts in the receiver's underside and the two in the adapter's flange top.
2. Screw the receiver to the panel from behind (four M3 x 8 for a panel up to about 2 mm).
3. Fix what the adapter carries to its two top inserts.
4. Line the lugs up with the notches (the dome sits in the flange's entry hole), push down, and turn counterclockwise, seen from above, until the lugs stop and the dome clicks into the lock hole.

To release, turn it back until it stops in the notches, and lift.

## Hardware

| Part | Qty | Role |
| --- | --- | --- |
| `m3x5.7-heat-set-insert` | 6 | Receiver 4, adapter 2 |
| `m3x8-socket-head-screw` | 4 | Receiver to a panel up to about 2 mm thick |

The adapter's two top inserts take whatever it carries; pick their screws for that part.

## Checks

`python3 tools/check_entry.py --export library/bayonet-twist-lock-mount`: **PASS** with SolidCraft 0.67.1 on 2026-12-19. The build rebuilds, every parameter was walked to both ends of its range and back with no failing feature and every sketch at 0 dof, and 14 frozen checks pass (two parts at defaults, all-max, all-min, and the lug and diameter tests' before and after). `inspect.interference` finds nothing between the parts when locked.

Every volume and box is worked by hand (hand.py) and matches the build. The notches are worked as rectangles less the bore's chord segment, the stops as the strip between the bore radius and the groove's arc, and each lug as the strip outside the spigot's arc, its ramp a linear fall in height.

| Part | Defaults (mm³) | Box (mm) |
| --- | --- | --- |
| Receiver | 19914.285 | x and y -31.244 to 31.244, z 0 to 7.7 (the dome 0.6 above the plate) |
| Adapter | 21557.489 | x and y -28.112 to 28.112, z 1 to 14.1 |

## Sources and assumptions

- Bayonet mount (Wikipedia): a cylindrical male side with radial pegs, a female receptor with matching L-shaped slots, pushed in, turned, and held by a spring. Cited for the mechanism only; the geometry here is original.
- M3 heat-set inserts and screws from hardware/INVENTORY.md; spigot clearance from [fit-test-coupon](../fit-test-coupon/).
- **Assumed:** the lug, lip, ramp and stop sizes; the tongue (2 mm thick, 14 mm long, 6 mm wide) and dome (1.25 mm radius, 0.6 mm high); that a PETG tongue takes the dome's 0.6 mm travel without setting.

## Known limits

- **Clamp force and the detent's holding torque are untested.** With `clamp_gap` above 0 the lock has that much axial play; set it to 0 for a line-to-line lock and check that the lugs still turn under the lip on your printer.
- The stops take the turning load on printed faces only 3 mm wide.
- The lip is printed as an overhang over the groove; check its underside on a first print, since the lugs bear on it.
- Not print tested.
