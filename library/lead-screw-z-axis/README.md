# Lead screw Z axis

**Teaches:** making a linear axis parametric in its travel. A NEMA 17 under the Bottom Mount turns a TR8x8 lead screw through a 5 to 8 mm flexible coupler; the screw's top runs in a 608 in the Top Block; a Carriage on four LM8UU bearings rides two 8 mm rods and is driven by a small Delrin anti-backlash nut hung under its bridge. `travel` sets the rods, the screw and the Top Block's height. The rod spacing (60 mm), the nut's place on the carriage and the motor interface stay fixed. `pos` (0 to 1) puts the carriage anywhere between its end stops, each 2 mm short of a block. Also shows:
- two linear bearings per rod in a housing deep enough for payload inserts in front;
- the nut's flange screwed up into the bridge from below, its screws reachable with the carriage at the bottom.

![preview](preview.png)

![exploded](exploded-preview.png)

Status: `validated_cad` (builds, parameter walk and 21 frozen checks pass, every volume and box worked by hand, the fit checked with reference bodies for every bought part at both end stops at 100, 150 and 300 mm). Not printed yet. **Backlash and wobble are untested.**

## Saved files

- `lead-screw-z-axis.json` and `build.json`: the native model and its build script, assembled.
- `exploded-build.json`: the Top Block lifted 40 mm and the Carriage pulled 60 mm forward.
- `subassemblies/`: `bottom` (Bottom Mount), `carriage` (Carriage) and `top` (Top Block) as build scripts; each carries the full parameter set.

## Subassemblies

| Subassembly | Parts | Interface |
| --- | --- | --- |
| `bottom` | Bottom Mount | NEMA 17 face and pilot underneath; two rod sockets 60 mm apart; four counterbored M3 mounting holes |
| `carriage` | Carriage | Four LM8UU bores on the 60 mm rod spacing; the nut flange's two M3 holes 16 mm apart; four M3 payload inserts in front |
| `top` | Top Block | Two rod sockets from below; a 608 seat for the screw's top; two M3 inserts in front for mounting |

## Parts

| Part | Body | Process | Notes |
| --- | --- | --- | --- |
| Bottom Mount | `Bottom Mount` | PETG, printed | 82 x 50 x 6 mm plate, two 16 mm towers to 40 mm |
| Carriage | `Carriage` | PETG, printed | 82 x 32 x 50 mm, two bearing housings and an 8 mm bridge |
| Top Block | `Top Block` | PETG, printed | 82 x 32 x 16 mm |

## Location and retention (kept separate)

| Joint | Located by | Held by |
| --- | --- | --- |
| Motor on the Bottom Mount | Its 22 mm pilot in the 22.4 mm hole | Four M3 x 10 into the motor's threads |
| Screw on the motor | The coupler's two bores | The coupler's set screws |
| Screw's top | The 608 seated in the Top Block (22.1 x 7 mm counterbore) | The 608's fit; the screw's plain end in its bore (assumed) |
| Rods | 12 mm deep sockets in the towers and the Top Block | Press fit (`rod_c` 0) |
| LM8UU in the Carriage | 15.05 mm bores, 50 mm long, two bearings each | A drop of glue (`lm_c` 0.05) |
| Nut on the Carriage | Its 22 mm flange under the bridge, the body through a 10 mm hole | Two M3 x 8 up through the bridge into the flange's threaded holes |

## Travel test: what follows and what stays

`travel` sets the rods (`travel` + 78 mm), the screw (`travel` + 76 mm) and the Top Block's height. The rod spacing, the nut's place in the carriage and the motor, the pilot and the coupler stay the same at every length, so only bought lengths change.

| `travel` | Rods | Screw | Top Block at | Carriage at `pos` 0 | Carriage at `pos` 1 | Carriage to each block |
| --- | --- | --- | --- | --- | --- | --- |
| 100 | 178 mm | 176 mm | 194 mm | 42 to 92 mm | 142 to 192 mm | 2 mm |
| 150 (default) | 228 mm | 226 mm | 244 mm | 42 to 92 mm | 192 to 242 mm | 2 mm |
| 300 | 378 mm | 376 mm | 394 mm | 42 to 92 mm | 342 to 392 mm | 2 mm |

Every part's volume is the same at every travel (Bottom Mount 37732.607 mm³, Carriage 59759.858 mm³, Top Block 36119.534 mm³): only places change.

Reference bodies were added for the motor, its pilot, shaft and screws, the coupler, the lead screw, the 608, the nut's flange and body, the rods, the four LM8UU and the nut's screws, and `inspect.clearance` run at both end stops at 100, 150 and 300 mm and at all-max and all-min. No printed part overlaps another; the carriage stops 2 mm from each block; each LM8UU sits `lm_c`/2 from its bore. The only overlaps are threads (motor screws in the motor, nut screws in the flange), the pilot on its shaft, and the rods pressed in at `rod_c` −0.05, all intended.

## Parameters

| Name | Default | Range | Unit | Source |
| --- | --- | --- | --- | --- |
| `travel` | 150 | 100 to 300 | mm | Travel test runs 100, 150 and 300 mm |
| `pos` | 0.5 | 0 to 1 | | Carriage between its lower (0) and upper (1) end stops |
| `lm_c` | 0.05 | 0 to 0.15 | mm | fit-test-coupon: 0 a press, 0.05 to 0.15 a glued slip fit |
| `rod_c` | 0 | −0.05 to 0.1 | mm | fit-test-coupon press fit; set from a printed coupon |

## Print orientation

- **Bottom Mount:** plate down; the towers rise, the sockets open upward.
- **Carriage:** bridge face down, so the bearing bores print vertical and round.
- **Top Block:** top face down; the 608 seat opens to the bed, the rod sockets upward.

## Assembly sequence

1. Heat-set four M3 x 5.7 inserts in the Carriage's front and two in the Top Block's front.
2. Fix the motor under the Bottom Mount with four M3 x 10; put the coupler on its shaft.
3. Glue two LM8UU into each Carriage bore; screw the nut's flange up under the bridge with two M3 x 8.
4. Press the rods into the Bottom Mount's towers and slide the Carriage on.
5. Thread the screw through the nut, into the coupler, and tighten the coupler.
6. Press the 608 into the Top Block and lower the block onto the rods and the screw's top.

## Hardware

| Part | Qty | Role |
| --- | --- | --- |
| `t8x8-lead-screw-delrin-nut` | 1 | Lead screw (`travel` + 76 mm) and its anti-backlash nut (new in the inventory) |
| `lm8uu-linear-bearing` | 4 | Two per rod in the Carriage (new in the inventory) |
| `8mm-linear-shaft` | 2 | Guide rods, `travel` + 78 mm (new in the inventory) |
| `5-8-flex-coupler` | 1 | Motor shaft to lead screw (new in the inventory) |
| `608-ball-bearing` | 1 | Lead screw's top, in the Top Block |
| `m3x10-socket-head-screw` | 4 | Motor to the Bottom Mount |
| `m3x8-socket-head-screw` | 2 | Nut flange under the Carriage's bridge |
| `m3x5.7-heat-set-insert` | 6 | Four for the payload, two for mounting the Top Block |

Plus a NEMA 17 stepper (Adafruit 324 or similar) and four M3 screws of your own to mount the Bottom Mount.

## Checks

`python3 tools/check_entry.py --export library/lead-screw-z-axis`: **PASS** with SolidCraft 0.67.1 on 2026-12-20. The build rebuilds, every parameter was walked to both ends of its range and back with no failing feature and every sketch at 0 dof, and 21 frozen checks pass (all three parts at the defaults, at both end stops at 100 and 300 mm, all-max and all-min). `inspect.interference` finds nothing between the parts.

Every volume and box is worked by hand (hand.py): each part's blocks less its bores, sockets, seat, inserts and holes; its height from `travel` and `pos`.

## Sources and assumptions

- Lead screw and nut: [ZYLtech T8x8 lead screw with small Delrin anti-backlash nut](https://www.zyltech.com/8mm-t8x8-lead-screw-trapezoidal-acme-w-small-delrin-anti-backlash-nut-kit-custom-length-up-to-1000mm): four start, 2 mm pitch, 8 mm lead; the nut's flange 22 mm across with M3 threaded holes 16 mm apart; 4 to 8 N preload.
- LM8UU: [Adafruit 1181](https://www.adafruit.com/product/1181), 24 mm long, 15 mm outside, 8 mm bore.
- Rods: [PBC Linear NIM08-0300-SL](https://pbclinear.com/products/NIM08-0300-SL), 8 mm carbon steel, cut to length.
- Coupler: [Adafruit 1176](https://www.adafruit.com/product/1176), 25 mm long, 18 mm across, 5 and 8 mm bores.
- NEMA 17: [Adafruit 324](https://www.adafruit.com/product/324) (42 mm square, M3 holes on a 31 mm square, 5 x 24 mm shaft); the 22 mm pilot from the [Applied Motion HT17-275 drawing](https://www.mouser.com/datasheet/3/229/1/HT17_275_RevJ.PDF).
- 608, M3 screws and inserts from hardware/INVENTORY.md; the 608 seat as bearing-pillow-block; fits from fit-test-coupon.
- **Assumed:** the nut's flange is 4 mm thick and its body, spring and rear nut fit a 14 x 28 mm envelope (ZYLtech gives only the flange's diameter and holes); the screw's plain 8 mm top runs in the 608's bore; a 48 mm motor body as the clearance envelope; the blocks' own dimensions are original.

## Known limits

- **Untested:** backlash (the nut's preload is the maker's figure, not measured), wobble (screw straightness, coupler alignment), the carriage's stiffness, speed and load.
- The rods and screw are cut to length per `travel`; order them to the lengths in the travel table.
- Not printed yet.
