# Cable drag chain

**Teaches:** making a chain link parametric so its neighbours always fit and the chain can't bend tighter than its cables allow. Each link has two outer side plates at its back (a pivot hole and an arc slot) and two inner ones at its front (a snap pin with a lead-in, and a stop peg). The next link's back plates spring over this link's front plates until the pins snap home. Each peg rides in the next link's slot; the slot's two ends are the straight stop and the bend stop, and its sweep is `th_s` = 2 asin(`pitch` / 2 `bend_r`), the turn per link that puts the pivots on a circle of `bend_r`. So the minimum bend radius holds whatever `n_links` or `cw` is. Also shows:
- one link patterned by an expression count for the straight chain, and the moving end mount moved by `n_links` x `pitch`;
- pose scripts that turn each link to its angle and move it onto the last link's pivot: a U-bend and a curl with every joint at its stop.

![preview](preview.png)

![exploded](exploded-preview.png)

| U-bend (12 links, half turn in 7 steps of 25.7°) | Every joint at its bend stop (8 links, 29° each) |
| --- | --- |
| ![u-bend](poses/u-bend.png) | ![end-stop](poses/end-stop.png) |

Status: `validated_cad` (builds, parameter walk and 20 frozen checks pass, every volume and box worked by hand, the straight, U-bend and stop poses clear at the defaults and the extremes). Not printed yet. **Snap-in, pin wear and sag are untested.**

## Saved files

- `cable-drag-chain.json` and `build.json`: the native model and its build script, the straight chain at `n_links` 8.
- `exploded-build.json`: the same with the two mounts pulled 25 mm off.
- `poses/`: `u-bend.build.json` and `end-stop.build.json`, each with its picture.
- `subassemblies/`: `link` (one link) and `mounts` (both end mounts); each carries the full parameter set.

## Subassemblies

| Subassembly | Parts | Interface |
| --- | --- | --- |
| `link` | Link 1 (every link is the same part) | Back plates with a 4.3 mm pivot hole and an arc slot; front plates with a 4 mm snap pin and a 3 mm stop peg |
| `mounts` | Fixed Mount, Moving Mount | Fixed: a link's front half on a block; Moving: a link's back half on a block; each with two M3 inserts in its end face |

## Parts

| Part | Body | Process | Notes |
| --- | --- | --- | --- |
| Link | `Link 1` to `Link n` | PETG or nylon, printed | `pitch` long pivot to pivot, `cw` + 10 mm wide, 17 mm high; 4265.425 mm³ at the defaults |
| Fixed Mount | `Fixed Mount` | PETG, printed | Front half of a link on a 10 mm block |
| Moving Mount | `Moving Mount` | PETG, printed | Back half of a link on a 10 mm block |

## Location and retention (kept separate)

| Joint | Located by | Held by |
| --- | --- | --- |
| Link to link | The pin in the hole (0.15 mm radial gap at the defaults), the plates side by side (`side_c` gap) | The back plates' spring over the pin's lead-in: snap fit |
| Turn of each joint | The peg against the slot's ends: straight one way, `th_s` the other | The same peg and slot |
| Fixed Mount to the machine | Its end face | Two M3 screws from the machine into its inserts |
| Moving Mount to the carriage | Its end face | Two M3 screws into its inserts |
| Cables | The channel, `cw` x 12 mm | The bars (cable ties through the links if they need holding) |

## Chain test: what follows and what stays

`n_links` and `cw` change the chain's length and the channel's width. The stop angle (28.96° at `pitch` 25 and `bend_r` 50), so the minimum bend radius, stays put.

| Case | Links | Bundle | Stop angle | Closest gap between neighbours | Overlaps |
| --- | --- | --- | --- | --- | --- |
| Defaults, straight | 8 | 20 mm | 28.96° | 0.15 mm (pins and pegs) | none |
| Defaults, U-bend | 12 | 20 mm | 28.96° (bent 25.7° a joint) | 0.15 mm | none |
| Defaults, every joint at its stop | 8 | 20 mm | 28.96° | 0.15 mm | none |
| All-min, straight | 4 | 10 mm | 31.9° (`pitch` 22, `bend_r` 40) | 0.1 mm | none |
| All-max, straight | 16 | 40 mm | 18.4° (`pitch` 32, `bend_r` 100) | 0.2 mm | none |
| End-stop curl at `cw` 40 | 8 | 40 mm | 28.96° | 0.15 mm | none |
| End-stop curl at all-min clearances | 8 | 20 mm | 31.9° (`pitch` 22, `bend_r` 40) | 0.1 mm | none |
| U-bend at `cw` 10 | 12 | 10 mm | 28.96° | 0.15 mm | none |

Every pair of bodies was checked with `inspect.clearance`. Only neighbours come within 0.5 mm, and only at the pins in their holes and the pegs in their slots, half the diametral `pin_c`. The plates of neighbouring links never come closer than `side_c` side to side, and at the stop the peg sits in the slot's end with the same 0.15 mm gap, so each joint can turn about 1.6° past `th_s` before the peg bears.

## Parameters

| Name | Default | Range | Unit | Source |
| --- | --- | --- | --- | --- |
| `n_links` | 8 | 4 to 16 | links | Chain test runs 4, 8 and 16 |
| `cw` | 20 | 10 to 40 | mm | Chain test runs 10, 20 and 40 mm |
| `pitch` | 25 | 22 to 32 | mm | Proposed; the back and front plates of neighbouring links need 2 x 8.5 mm + 3 mm + clearance, so 22 mm is the least |
| `bend_r` | 50 | 40 to 100 | mm | Proposed; sets the stop angle, 29 degrees per link at the defaults |
| `side_c` | 0.2 | 0.1 to 0.3 | mm | fit-test-coupon sliding fit |
| `pin_c` | 0.3 | 0.2 to 0.4 | mm | fit-test-coupon running fit |

## Print orientation

- **Links:** on the bottom bar's face; the side plates stand up, the pins and pegs print as short horizontal cylinders, the holes and slots as horizontal holes through 2.5 mm plates.
- **Mounts:** on their bottom faces, the same way.

## Assembly sequence

1. Heat-set two inserts in each mount's end face.
2. Push each link's back plates over the last link's front plates (or the Fixed Mount's) until the pins snap into the holes, with each peg in its slot.
3. Push the Moving Mount's back plates over the last link's front plates.
4. Lay the cables in, screw the Fixed Mount to the machine and the Moving Mount to the carriage (M3, from the machine's side).

## Hardware

| Part | Qty | Role |
| --- | --- | --- |
| `m3x5.7-heat-set-insert` | 4 | Two in each mount's end face |

Plus four M3 screws, of a length for the machine's parts.

## Checks

`python3 tools/check_entry.py --export library/cable-drag-chain`: **PASS** with SolidCraft 0.67.1 on 2026-12-20. The build rebuilds, every parameter was walked to both ends of its range and back with no failing feature and every sketch at 0 dof, and 20 frozen checks pass (the first and last links and both mounts at the defaults, at 4 links with a 10 mm bundle, at 16 links with a 40 mm bundle, all-max and all-min). `inspect.interference` finds nothing between the parts.

Every volume and box is worked by hand (hand.py): each side plate is a strip and a half disc; the joint fills the side gap; each bar less where it overlaps the plates; each pin a cylinder and a cone frustum; less two pivot holes and two arc slots (sweep x radius x width plus a circle of the slot's width).

## Sources and assumptions

- Layout: the common energy-chain arrangement of links on pins with stops each way; this link's dimensions are original.
- Stop angle for pivots on a circle of radius R at pitch p: 2 asin(p / 2R).
- M3 x 5.7 inserts from hardware/INVENTORY.md; side and pin gaps from [fit-test-coupon](../fit-test-coupon/).
- **Assumed:** 2.5 mm plates and bars, 4 mm pins with a 0.6 mm lead-in, 3 mm pegs 5.5 mm from the pivot, 12 mm channel height.

## Known limits

- **Untested:** whether the back plates spring over the pins without cracking (PETG or nylon flexes better than PLA), how well the pins hold under pull, wear at pins and pegs, sag over an unsupported span, and the cables' own minimum bend radius (keep `bend_r` at or above it).
- `pitch` below 22 mm makes neighbouring back plates meet.
- Not printed yet.
