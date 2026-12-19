# Peristaltic dosing pump

**Teaches:** keeping a purchased-part interface fixed while a consumable changes size. The motor mount, the rotor and the cassette's pegs and screws are driven by the motor and `roll_r` alone; only the cassette's track radius and band follow the tube. A new tube size is a new cassette, and nothing else moves. Also shows:
- a cassette that lifts straight off: every rotor part, the rollers included, stays inside the radius of its lips;
- a track radius worked out from the roller radius plus the tube's two walls times a squeeze factor, and checked with a gauge body at the rollers' mid-height;
- a radial insert in a bored hub for the shaft screw.

![preview](preview.png)

![exploded](exploded-preview.png)

Status: `validated_cad` (builds, parameter walk and 22 frozen checks pass, every volume and box worked by hand, gap and lift-off checked). Not printed, and no flow, squeeze or wear claim is made.

## Subassemblies

Each is saved as an editable design in `subassemblies/` (`<name>.json`) with its build script (`<name>.build.json`); every script carries the full parameter set.

| Subassembly | Parts | Interface |
| --- | --- | --- |
| `pump-head` | Motor Mount, Rotor Base, Rotor Cap | The NEMA 17 under the plate; the rotor on its shaft; two peg holes and two inserts for the cassette, fixed by `roll_r` and `arm_l` |
| `cassette` | Cassette | Two pegs and two screw wells matching the pump head; the track at `r_t` for the tube in use |
| `driver-box` | Driver Box, Driver Lid | An UNO-format board with a stepper shield; the motor cable out through the far wall |

## Parts

| Part | Body | Process | Notes |
| --- | --- | --- | --- |
| Motor mount | `Motor Mount` | PETG, printed | Plate with the boss hole, four counterbored motor screws, two peg holes and two inserts for the cassette; two foot walls |
| Rotor base | `Rotor Base` | PETG, printed | Square hub with the shaft bore and a radial insert; disc with three axle inserts and spacers |
| Rotor cap | `Rotor Cap` | PETG, printed | Disc with three counterbored axle holes, spacers underneath and a clearance hole over the shaft's end |
| Cassette | `Cassette` | PETG, printed | Block with a U-shaped cavity open to -X: the band for the tube at `r_t` between two lips at `r_l`; two pegs, two screw wells |
| Driver box | `Driver Box` | PETG, printed | Tray with three insert standoffs and a plain support for the board, USB-B and DC jack notches, the motor cable hole, four lid ears |
| Driver lid | `Driver Lid` | PETG, printed | Plate on the four ears |
| NEMA 17 (Adafruit 324), six 623ZZ, tube, UNO-format board and stepper shield | (reference only) | bought | Two 623 make one 8 mm roller |

## The tube test: what stays fixed

| Case | Motor Mount, Rotor Base, Rotor Cap | Track radius `r_t` | Gap at the rollers (measured) | Lip to roller | Cassette lifts off |
| --- | --- | --- | --- | --- | --- |
| Before: tube A, Adafruit 3659, 2.5 x 4.7 (defaults) | same box and volume | 20.76 | 1.76 (2 x 1.1 x 0.8) | 0.56 radially | yes |
| After: tube B, RS PRO 667-8432, 0.8 x 4.0 | same box and volume | 21.56 | 2.56 (2 x 1.6 x 0.8) | 1.36 radially | yes |

The three pump-head parts have the same frozen box and volume with either tube (entry.json). The gap was measured from a 2 mm gauge disc at each roller's mid-height to the cassette: two rollers are in the arc and read exactly the gap; the third, in the straight arms, reads 8.2 (tube A) and 9.0 (tube B). The tube's band is as wide as the two bearings plus `band_clear` each side, 8.6 mm, so either tube flattened (about pi x OD / 2: 7.4 and 6.3 mm) stays inside it.

**Lift-off.** With the cassette moved up 3, 8, 15, 25 and 40 mm, nothing interferes, at defaults, with tube B, and with every parameter at its maximum or its minimum. The lips' radius `r_l` is `r_t` - `lip_d`, and `lip_d` (at most 1.4) stays below the smallest gap (1.54), so the lips always clear the rollers. Control: `lip_d` 2 with `squeeze_k` 0.7 puts the lips inside the rollers' radius, and lifting the cassette 8 mm hits two rollers (10.8 and 11.6 mm³).

## Location and retention (kept separate)

| Joint | Located by | Held by |
| --- | --- | --- |
| Motor on mount | Its 22 mm boss in the plate's 22.4 mm hole | Four M3 x 6 in counterbores into its own threads |
| Rotor on shaft | The 5.1 mm bore over the 5 mm shaft | One M3 x 8 through a radial insert in the hub, against the shaft |
| Rollers | The M3 x 16 axle through the two 623 bores | Between the disc's and the cap's spacers, `bearing_gap` each end, touching only the inner rings |
| Rotor cap | The three axles | The three M3 x 16 into the disc's inserts |
| Cassette on mount | Two 4 mm pegs in 4.4 mm holes | Two M3 x 10 in deep counterbores into inserts in the plate |
| Tube | The band between the lips | Squeezed by the rollers; its ends leave through the open end of the U (no clamps modelled) |
| Controller board | Three M3 x 6 and the plain support (as [arduino-uno-bumper](../arduino-uno-bumper/)) | Three M3 x 6 into the standoffs' inserts |
| Driver lid | The four ears | Four M3 x 8 into the ears' inserts |

## Parameters

| Name | Default | Range | Unit | Source |
| --- | --- | --- | --- | --- |
| `tube_od`, `tube_wall` | 4.7, 1.1 | 4 to 4.7, 1.1 to 1.6 | mm | Adafruit 3659; RS PRO 667-8432 is 4.0 and 1.6 |
| `squeeze_k` | 0.8 | 0.7 to 0.9 | | Proposed; flow and wear untested |
| `roll_r` | 14 | 12 to 18 | mm | Roller axle radius: sets the rotor, the mount and the cassette's outside |
| `arm_l`, `lip_d`, `band_clear`, `lip_top` | 15, 1.2, 0.3, 2 | see entry.json | mm | Cassette; `lip_d` below the smallest gap |
| `plate_t`, `foot_t`, `rotor_gap`, `hub_h`, `disc_t`, `top_t`, `bearing_gap`, `shaft_clear` | 6, 4, 1, 7, 7, 4, 0.3, 0.05 | see entry.json | mm | Pump head; the inserts and counterbores set the minimums |
| `stack_h` | 20 | 15 to 30 | mm | Room for the stepper shield: measure yours |
| Box clearances, wall, standoffs, notches, cable hole | | see entry.json | mm | As arduino-uno-bumper where it applies |

Derived: `gap` = 2 x `tube_wall` x `squeeze_k`; `r_t` = `roll_r` + 5 + `gap`; `r_l` = `r_t` - `lip_d`; the rotor's radius is `roll_r` + 3.9 and the cassette's outside, the mount and the cassette's pegs and screws come from `roll_r` and `arm_l` only.

## Print orientation

- **Motor mount:** on its feet; the plate bridges between them.
- **Rotor base:** on the disc's top face, hub up; the radial insert hole then lies across the layers.
- **Rotor cap:** on its top face.
- **Cassette:** upside down, on its top face; the pegs point up.
- **Driver box:** on its floor. **Driver lid:** flat.

## Assembly sequence

1. Heat-set the inserts: three in the rotor disc, one in the hub, two in the mount plate, three in the controller standoffs, four in the box ears.
2. Screw the motor under the plate with four M3 x 6.
3. Fit two 623 on each axle position between the disc and the cap, push the three M3 x 16 through the cap and the bearings into the disc.
4. Slide the rotor onto the shaft and tighten the M3 x 8 in the hub against the shaft (it stands about 2 mm proud of the hub).
5. Lay the tube in the cassette's band, round the track and out through both arms.
6. Lower the cassette over the rotor onto its pegs and fit the two M3 x 10. The rollers press the tube as it goes down; turn the rotor by hand if one is in the way.
7. Screw the controller to its standoffs, run the motor cable through the far wall, and close the box with four M3 x 8.

## Hardware

| Part | Qty | Role |
| --- | --- | --- |
| `623-ball-bearing` | 6 | Two per roller |
| `m3x16-socket-head-screw` | 3 | Roller axles (added to the inventory with this entry) |
| `m3x5.7-heat-set-insert` | 13 | Disc, hub, mount plate, controller standoffs, box ears |
| `m3x6-socket-head-screw` | 7 | Motor, controller board |
| `m3x8-socket-head-screw` | 5 | Shaft screw, box lid |
| `m3x10-socket-head-screw` | 2 | Cassette |

## Checks

`python3 tools/check_entry.py --export library/peristaltic-dosing-pump`: **PASS** with SolidCraft 0.67.1 on 2026-12-19. The build rebuilds, every parameter was walked to both ends of its range and back with no failing feature and every sketch at 0 dof, and 22 frozen checks pass (six parts at defaults, all-max and all-min, and the four pump-side parts with tube B). `inspect.interference` finds nothing between the parts.

Every volume and box is worked by hand (hand.py; the radial shaft-screw hole by a one-line integral) and matches the build.

| Part | Defaults (mm³) | Box (mm) |
| --- | --- | --- |
| Motor Mount | 35774.457 | x ±30, y ±30, z -36 to 6 |
| Rotor Base | 8444.825 | x ±17.9, y ±17.9, z 7 to 21.3 |
| Rotor Cap | 3611.046 | x ±17.9, y ±17.9, z 29.3 to 33.6 |
| Cassette | 29055.056 | x -15 to 28, y ±28, z 3 to 31.6 |
| Driver Box | 34522.153 | x 55 to 141.6, y ±38.3, z -36 to -4.9 |
| Driver Lid | 19791.73 | x 55 to 141.6, y ±38.3, z -4.9 to -1.9 |

**Fit.** With the motor (body, boss, shaft), the six bearings as three 10 x 8 mm rollers, the three axles, the UNO board (with its holes) and its USB-B and DC jack added after the parameter changes: no interference at defaults, with tube B, and at every maximum and minimum. Nearest: rollers on their spacers; axles 0.25 in the cap's holes; the shaft 0.05 in its bore; the lips 0.635 from the rollers' corners; the USB-B and jack through their notches; the lid 21 mm above the board.

## Sources and assumptions

- Adafruit 324 NEMA 17: 42 mm square, M3 on a 31 mm square, 5 x 24 mm shaft.
- SNR 623ZZ (RS 146-089): 3 x 10 x 4 mm.
- Adafruit 3659 silicone tubing: 2.5 mm ID, 4.7 mm OD. RS PRO 667-8432: 0.8 mm ID, 4 mm OD.
- M3 x 16 socket head (Zoro G5339582, DIN 912), added to hardware/inventory.json with this entry, as is the 623.
- Arduino UNO R3: board and holes as arduino-uno-bumper.
- MLAB PERISTALTIC01 was used only for which parts such a pump has. No geometry or files were taken from it.
- **Assumed:** motor body 34 mm with a 22 mm boss; spacers of 4.5 mm stay on the 623's inner ring; squeeze factor 0.8; the tube flattens to about pi x OD / 2; the stepper shield fits in 20 mm.

## Known limits

- Flow per turn, the squeeze the tube needs, pulsation and tube wear are untested.
- The tube's ends are not clamped; it may creep through the cassette. Add barbed fittings or collars at the open end if it does.
- The shaft screw presses on a round shaft; a shaft with a flat holds better.
- The stepper shield's height is not taken from a datasheet.
- Not print tested.
