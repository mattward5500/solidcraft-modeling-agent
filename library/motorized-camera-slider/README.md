# Motorized camera slider

**Teaches:** choosing a datum so a length parameter leaves an interface alone. The motor end of the extrusion is X = 0, so changing `travel` lengthens the extrusion, rail and belt and moves only the idler end; the motor mount stays identical. Also shows:
- a belt clamp on the carriage that sits outside the rail block;
- a static flanged idler built from a 608;
- the [extrusion-corner-bracket](../extrusion-corner-bracket/) slot-nut interface reused for the end mounts.

![preview](preview.png)

![exploded](exploded-preview.png)

The exploded preview is drawn at 200 mm travel, with the extrusion and rail drawn in for context; they are bought parts, not bodies of this entry.

Status: `validated_cad` (builds, parameter walk and 20 frozen checks pass, every volume and box worked by hand, carriage travel checked). Not printed yet.

## Subassemblies

Each is saved as an editable design in `subassemblies/` (`<name>.json`) with its build script (`<name>.build.json`); every script carries the full parameter set.

| Subassembly | Parts | Interface |
| --- | --- | --- |
| `carriage` | Carriage | Four M3 x 8 into the MGN12H block; belt clamp on the inner strand; captive 1/4-20 nut |
| `motor-end` | Motor Mount | Two M3 x 10 into slot nuts in the extrusion's bottom slot, from X = 0; the NEMA 17 under its plate |
| `idler-end` | Idler Mount, Idler Cap | Two M3 x 10 into slot nuts, from the extrusion's far end; the 608 between the pedestal and the cap |

## Parts

| Part | Body | Process | Notes |
| --- | --- | --- | --- |
| Carriage | `Carriage` | PETG, printed | Plate on the block, counterbored screws, belt clamp with a channel, nut pocket underneath |
| Motor mount | `Motor Mount` | PETG, printed | Plate with the boss hole and four screw holes, a saddle under the extrusion, two foot walls |
| Idler mount | `Idler Mount` | PETG, printed | Plate, saddle, feet, a 28 mm pedestal (the lower belt flange), an inner race spacer, the printed 8 mm axle, and two pillars with inserts |
| Idler cap | `Idler Cap` | PETG, printed | The upper flange with its spacer and the axle's top in its bore |
| 2020 extrusion, MGN12 rail and MGN12H block, NEMA 17 (Adafruit 324), GT2 20 tooth pulley (Adafruit 1251), 6 mm GT2 belt | (reference only) | bought | Cut the extrusion and rail to `ext_l` |

## Location and retention (kept separate)

| Joint | Located by | Held by |
| --- | --- | --- |
| Rail on extrusion | The top slot (screws on its centreline) | M3 x 8 every 25 mm into slot nuts |
| Mounts on extrusion | The saddle under the bottom face; X = 0 or `ext_l` at the extrusion's end | Two M3 x 10 each into slot nuts |
| Carriage on block | The block's four holes | Four M3 x 8 in counterbores |
| Motor | Its 22 mm boss in the plate's hole | Four M3 x 8 into its own threads |
| 608 | The printed axle, `axle_clear` | Between the pedestal and the cap, `bearing_gap` each side; spacers touch only the inner ring |
| Idler cap | The axle's top in its bore | Two M3 x 8 into pillar inserts |
| Belt | The clamp channel on the inner strand | Both ends folded in the channel and tied (not modelled) |

## Parameter test: changing the travel

| Case | Motor Mount | Carriage at the motor end | Carriage at the idler end |
| --- | --- | --- | --- |
| Before: travel 200 | same box and volume as defaults | 5.385 mm from the motor mount, 17.5 from the motor | 5.385 from the idler mount, 13.8 from the cap |
| Defaults: travel 400 | | same | same |
| After: travel 800 | same box and volume as defaults | same | same |

The carriage-end distances come from `inspect.clearance` with `carriage_pos` 0 and 1 at each travel; nothing interferes in any case. The motor mount's frozen box and volume are identical at 200, 400 and 800 mm (entry.json).

## Parameters

| Name | Default | Range | Unit | Source |
| --- | --- | --- | --- | --- |
| `travel` | 400 | 200 to 800 | mm | The extrusion and rail are `travel` + 2 x `x0` (= `travel` + 51.6) |
| `carriage_pos` | 0.5 | 0 to 1 | | Where the carriage is drawn |
| `carr_l`, `carr_t`, `carr_hw`, `clamp_l` | 60, 8, 20, 30 | see entry.json | mm | Proposed; `carr_t` 8 holds the 5.6 mm nut |
| `belt_clear`, `axle_clear`, `nut_clear` | 0.2, 0.05, 0.15 | see entry.json | mm | From [fit-test-coupon](../fit-test-coupon/) |
| `bearing_gap` | 0.3 | 0.2 to 0.5 | mm | Keeps the flanges off the 608's outer ring |
| `plate_t`, `leg_l`, `foot_t`, `motor_gap`, `idler_gap`, `cap_t`, `cb_depth` | | see entry.json | mm | Proposed defaults |

## Print orientation

- **Carriage:** upside down, on its top face; the clamp stands up and the nut pocket opens upward.
- **Motor mount, idler mount:** on their feet. The plate bridges between the feet; the idler axle prints vertical.
- **Idler cap:** on its top face.

## Assembly sequence

1. Heat-set the two inserts in the idler pillars.
2. Screw the rail to the extrusion's top slot with M3 x 8 into slot nuts, the block on it.
3. Screw the motor to the motor plate, fit the pulley, and screw the motor mount to the bottom slot at the motor end, flush with the extrusion's end.
4. Drop the 608 onto the idler axle, fit the cap with two M3 x 8, and screw the idler mount to the far end.
5. Drop the 1/4-20 nut into the carriage's pocket and screw the carriage to the block (the block now holds the nut).
6. Run the belt from the carriage round the pulley and the idler and back, fold both ends into the clamp channel and tie them.

## Hardware

| Part | Qty | Role |
| --- | --- | --- |
| `m3x8-socket-head-screw` | 28 | Four carriage, four motor, two cap, 18 rail screws at 400 mm travel |
| `m3x10-socket-head-screw` | 4 | Mount slot screws |
| `m3-slot-nut-2020` | 22 | 18 under the rail, four under the mounts |
| `m3x5.7-heat-set-insert` | 2 | Cap pillars |
| `608-ball-bearing` | 1 | Idler |
| `1-4-20-hex-nut` | 1 | Camera nut |

Rail screws: (`ext_l` - 20 mm) / 25 mm + 1, rounded down, from the rail's 25 mm pitch and 10 mm end distance.

## Checks

`python3 tools/check_entry.py --export library/motorized-camera-slider`: **PASS** with SolidCraft 0.67.1 on 2026-12-19. The build rebuilds, every parameter was walked to both ends of its range and back with no failing feature and every sketch at 0 dof, and 20 frozen checks pass (four parts at defaults, all-max, all-min, and the 200 and 800 mm travel cases). `inspect.interference` finds nothing between the parts.

Every volume and bounding box is worked by hand (hand.py) and matches the build.

| Part | Defaults (mm³) | Box (mm) |
| --- | --- | --- |
| Carriage | 22607.904 | x 195.8 to 255.8, y ±20, z -15 to 21 |
| Motor Mount | 34312.524 | x -50 to 30, y -12 to 45.366, z -61.75 to -20 |
| Idler Mount | 39373.161 | x 421.6 to 492.6, y -12 to 43, z -61.75 to -4.7 |
| Idler Cap | 2818.813 | x 454.6 to 490.6, y 13 to 41, z -6.5 to -3.2 |

**Fit.** For this check only, reference bodies are added after the parameter changes:
- the extrusion, rail and block;
- the motor body, boss and shaft;
- the pulley, the 608 and the nut;
- both belt strands: the inner one straight along the clamp line, the outer one from the pulley's far side to the idler's.

| Case | Interference | Nearest |
| --- | --- | --- |
| Defaults, `carriage_pos` 0 and 1, travel 200 and 800 at both ends | none | carriage on its block; belt 0.2 inside the clamp channel; nut 0.15 in its pocket; motor boss 0.2 in its hole; 608 between its flanges; belt strands 0.8 from the idler flanges |
| Every parameter at its maximum or minimum, carriage at both ends | none | carriage 5.385 from either mount |
| Control: belt 0.3 mm thicker each side | carriage and belt, 36 mm³ | the check catches a belt that doesn't fit its channel |

## Sources and assumptions

- HIWIN MGN12H and MGN12 (Lily Bearing listing): H 13, H1 3, W 27, B 20, C 20, L 47.6, M3 x 3.5; rail 12 x 8, 25 mm pitch, 10 mm end distance.
- Adafruit 324 NEMA 17: 42 mm square, M3 on a 31 mm square, 5 x 24 mm shaft.
- Adafruit 1251 GT2 20 tooth pulley: 16 mm outer edge, 16 mm long, 5 mm bore, 6 mm belt.
- 608, M3 slot nut and 1/4-20 nut from hardware/INVENTORY.md; slot and slot-nut rules from extrusion-corner-bracket.
- The Adafruit CircuitPython Motorized Camera Slider guide was used only for which parts such a slider has and how the belt runs. No geometry or files were taken from it. It used a 15 mm supported rail; this entry uses an MGN12 on the extrusion.
- **Assumed:** motor body 34 mm long with a 22 mm boss; the pulley's tooth band 11.25 mm above its lower end; GT2 belt 1.38 mm thick.

## Known limits

- No belt tensioner: tension by sliding a mount along the slot before tightening it.
- The belt clamp is a plain channel; the belt ends must be folded and tied.
- Carriage stiffness, belt stretch and the motor's torque against a camera's weight are not checked.
- The motor hangs under its plate; the mounts' feet carry the slider 2 mm clear of it.
- Not print tested.
