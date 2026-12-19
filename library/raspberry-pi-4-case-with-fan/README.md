# Raspberry Pi 4 case with fan

**Teaches:** keeping location and retention apart in an electronics case. Pins on the standoffs locate the board through its own mounting holes, and posts under the lid trap it, so the board needs no screws. A pocket in the lid locates the fan and a screwed-on guard traps it; a flange under the lid traps the light pipe. Built on [electronics-enclosure](../electronics-enclosure/): the same board constants, cavity, corner bosses and connector cutouts.

![preview](preview.png)

![exploded](exploded-preview.png)

Status: `validated_cad` (builds, parameter walk and frozen checks pass, board, fan and light pipe fit checked). Not printed yet.

## Parts

| Part | Body | Process | Notes |
| --- | --- | --- | --- |
| Base | `Base` | PETG or PLA, printed | electronics-enclosure's base, with `post_od` standoffs carrying locating pins instead of M2.5 inserts; connector cutouts and floor vents |
| Lid | `Lid` | printed | Four clamp posts with pin bores, a fan pocket and a 28 mm air opening over the SoC, four guard insert bosses, a light pipe bore, four counterbored lid screw holes |
| Fan guard | `Fan Guard` | printed | A wall round the fan, a grille plate of six slots and two crossing flange arms with an M3 screw at each end |
| Light pipe | `Light Pipe` | clear PETG, printed | A 5 mm rod from just above the LEDs to 0.5 mm above the lid, with a flange under the lid |
| Raspberry Pi 4 Model B | (reference only) | bought | |
| Adafruit 3368 fan | (reference only) | bought | 30 x 30 x 8 mm, 5 V, 0.2 A; blows down onto the SoC |

## Location and retention (kept separate)

| Joint | Located by | Held by |
| --- | --- | --- |
| Board on the base | Four pins through its 2.7 mm holes (`pin_clear` radially), resting on the standoffs | Four lid posts that stop `clamp_gap` above the board; the pins stand `pin_proud` above it, more than `clamp_gap`, so the board can't leave them |
| Lid on the base | The corner bosses and the base rim; the post bores drop over the pin tips | Four M3 x 10 into inserts in the base's corner bosses |
| Fan in the lid | The square pocket, `fan_clear` per side | The guard, `fan_clamp` above the fan's top |
| Guard on the lid | Its wall round the fan | Four M3 x 8 into inserts in the lid |
| Light pipe | Its lid bore, `pipe_clear` radially | Its flange under the lid above, the board below |

## Shared parameters

| Parameter | Drives |
| --- | --- |
| `post_od`, `pin_clear` | The standoffs and the clamp posts, the pins and their bores |
| `clamp_gap`, `pin_proud` | Where the posts stop and how far the pins reach into them |
| `fan_clear`, `guard_wall` | The lid pocket, the guard pocket and wall, and the guard screw positions |
| `lid_t` | The lid, the guard and the light pipe's length; the guard bosses grow under the lid if it gets thinner |
| `standoff_h`, `top_clear` | The board height, the rim and so every part above it |

## Parameters

| Name | Default | Range | Unit | Source |
| --- | --- | --- | --- | --- |
| `wall`, `floor_t`, `board_gap`, `standoff_h`, `top_clear`, `port_clear`, `plug_margin`, `lid_t`, `boss_clear`, `tip_gap`, `vent_*` | as electronics-enclosure | as electronics-enclosure | | electronics-enclosure defaults |
| `boss_wall` | 2 | 1.6 to 2.5 | mm | Insert maker's minimum wall 1.6 mm |
| `post_od` | 5.5 | 5 to 6 | mm | Inside the 6 mm pad round each hole on the Pi 4 drawing |
| `pin_clear` | 0.2 | 0.1 to 0.3 | mm | From [fit-test-coupon](../fit-test-coupon/) |
| `pin_proud` | 1.5 | 1 to 2 | mm | Proposed |
| `clamp_gap` | 0.2 | 0 to 0.5 | mm | Proposed: captive, not squeezed |
| `fan_clear` | 0.2 | 0.1 to 0.5 | mm | From fit-test-coupon |
| `pocket_d` | 2 | 1.5 to 2.5 | mm | Proposed |
| `fan_open_d` | 28 | 24 to 29 | mm | Proposed: just inside the 30 mm frame |
| `fan_clamp` | 0.2 | 0.1 to 0.4 | mm | Proposed |
| `guard_wall` | 2 | 1.6 to 3 | mm | Proposed |
| `guard_flange_t` | 3 | 2.5 to 4 | mm | Proposed: an M3 x 8 then has 5 mm in a 5.7 mm insert |
| `guard_top_t` | 2 | 1.6 to 3 | mm | Proposed |
| `slot_w` | 2 | 1.5 to 2.5 | mm | Proposed; under 2.5 mm against fingers |
| `pipe_d` | 5 | 4 to 5 | mm | Proposed: covers both LEDs; above 5 the flange reaches the nearest clamp post |
| `pipe_clear` | 0.15 | 0.1 to 0.3 | mm | From fit-test-coupon |
| `pipe_gap` | 1 | 0.5 to 2 | mm | Proposed: above the LEDs |

The board, connector, fan and hardware values are fixed constants in `generate.py`, each with its source.

## Print orientation

- **Base:** on its floor, as electronics-enclosure.
- **Lid:** upside down, on its top face. The posts and bosses then print straight up, and the fan pocket is a shallow step on the bed side.
- **Fan guard:** on its flange. The grille plate bridges the 30.4 mm pocket between its slots; slow the bridge speed or flip the guard and support the flange arms.
- **Light pipe:** standing on its lower end, in clear or natural PETG. The flange is a 0.75 mm overhang.

## Assembly sequence

1. Heat-set the four corner inserts in the base and the four guard inserts in the lid (from the lid's top).
2. Drop the Pi onto the four pins; its connectors line up with the cutouts.
3. Push the light pipe up through its lid bore from below, flange against the lid.
4. Holding the pipe, lower the lid onto the base so the post bores go over the pin tips. Fit four M3 x 10.
5. Set the fan in the lid pocket, label down so it blows onto the SoC, and run its lead down through the air opening to GPIO pins 4 (5 V) and 6 (ground).
6. Fit the guard over the fan with four M3 x 8.

## Hardware

| Part | Qty | Role |
| --- | --- | --- |
| `m3x5.7-heat-set-insert` | 8 | Four in the base's corner bosses, four in the lid for the guard |
| `m3x10-socket-head-screw` | 4 | Lid to base |
| `m3x8-socket-head-screw` | 4 | Guard to lid |

No M2.5 hardware: the board sits on pins.

## Checks

`python3 tools/check_entry.py --export library/raspberry-pi-4-case-with-fan`: **PASS** with SolidCraft 0.67.1 on 2026-12-19. The build rebuilds, every parameter was walked to both ends of its range and back with no failing feature and every sketch at 0 dof, and twelve frozen checks (four parts at defaults, all-max and all-min) pass. `inspect.interference` finds nothing between the parts.

Every bounding box, and the fan guard's and light pipe's volumes, are worked by hand and match the build. The base and lid volumes are frozen from the build, as in electronics-enclosure: their connector cutouts run through rounded corner bosses, and the counterbores come from SolidCraft's ISO 4762 table.

| Part | Defaults (mm³) | Box (mm) |
| --- | --- | --- |
| Base | 29469.365 (build) | x -49.844 to 54, y -33 to 33, z 0 to 26.4 |
| Lid | 31727.610 (build) | x -49.844 to 54, y -33 to 33, z 8.6 to 31.4 |
| Fan Guard | 3792.717 (hand) | x -37.2 to 10.7, y -19.45 to 28.45, z 31.4 to 39.6 |
| Light Pipe | 462.109 (hand) | x -43.25 to -36.75, y -21.4 to -14.9, z 9.4 to 31.9 |

**Fit.** For this check only, reference bodies are added after the parameter changes: the board's outline with its four 2.7 mm holes, its edge connectors (as electronics-enclosure), the 40-pin header (50.8 x 5.08 x 8.5), the display and camera connectors (scaled, 5.5 tall) and the 30 x 30 x 8 fan in its pocket.

| Case | Interference | Nearest |
| --- | --- | --- |
| Defaults | none | board on the standoffs, posts 0.2 above it, fan 0.2 inside the guard, posts 0.65 from the USB-C connector and 0.85 from the header, pipe 1 mm above the board |
| Every parameter at its maximum | none | posts 0.4 from the USB-C connector, 0.6 from the header |
| Every parameter at its minimum (clamp gap 0) | none | posts touch the board, pipe 0.5 above it |
| Lid, guard, fan and pipe lifted 3 mm together | none | lifts straight off the pins |
| Board lifted 0.25 mm | lid and board, 3.6 mm³ | the posts stop the board: it is held |
| Control: fan 0.3 mm larger per side | guard and lid with the fan | the check catches a fan that doesn't fit |

While building, the first layout put the guard screws at the corners; this check found a corner boss under the lid hitting the light pipe's flange, so the screws moved to the middle of each side. At the maximum guard size a square flange also overlapped the pipe, which is why the flange is two crossing arms.

## Sources and assumptions

- Raspberry Pi 4 Model B mechanical drawing RP-008343-DS-1: everything electronics-enclosure uses, plus the 40-pin header 29 mm from the first hole along X at Z = 8.5, the SoC centre 3.5 + 25.75 mm from the left edge and 32.5 mm up (the fan sits over it), and the 6 mm pads round the holes.
- Scaled from the same drawing (about +/-0.2 mm): connector widths and depths (as electronics-enclosure), the display connector (about x 1.2 to 5.4, y 16.8 to 39 mm) and camera connector, and two small parts at the board's left edge about 0.7 mm in at 8.1 and 11.6 mm up.
- Adafruit 3368 Miniature 5V Cooling Fan for Raspberry Pi: 30 x 30 x 8 mm, 5 V, 0.2 A, 80 mm leads.
- Inserts and screws from hardware/INVENTORY.md; clearances from fit-test-coupon.
- **Assumed:** the two parts at the left edge are the power and activity LEDs (the drawing doesn't label them); the board is 1.4 mm thick; the header body is the standard 50.8 x 5.08 mm.

## Known limits

- Airflow is not modelled. The fan blows in through the lid; air leaves through the floor vents and the connector cutouts. The lid vents of electronics-enclosure are gone, because the fan sits where they were.
- The fan lead's path through the air opening to the header is not modelled.
- Check the LED positions on your board before printing; move the pipe with `led_bx` and `led_by` in `generate.py`.
- The guard grille is a 30 mm bridge; see Print orientation.
- Not print tested.
