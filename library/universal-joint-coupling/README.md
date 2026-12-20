# Universal joint coupling

**Teaches:** keeping a joint's centre and working angle fixed while the shafts change. A printed Spider, a 14 mm cube, carries four 4 x 12 mm dowel pins pressed 5 mm into it: two along X turn in the Input Yoke's ears, two along Y in the Output Yoke's ears. A printed clip over each ear covers the pin's end. Each yoke's hub grips its own shaft (`d1` in, `d2` out) with an M3 cup-point set screw in an M3 insert. Everything round the joint (the Spider, the ears, the bridges, the clips) is sized only from the pins and the working angle; only the hubs' bores follow the shafts. Also shows:
- the bridges set 14 mm from the centre because the other yoke's ear tips reach 14 sin 30 + 5 cos 30 = 11.3 mm at 30 degrees;
- the pins' depth in the Spider (5 mm) chosen so the crossing holes meet only at a corner;
- one hub diameter (22 mm) for every shaft from 4 to 10 mm, its wall at least an insert's length.

![preview](preview.png)

![exploded](exploded-preview.png)

Status: `validated_cad` (builds, parameter walk and 84 frozen checks pass, every volume and box worked by hand, the bends checked with reference pins in every direction up to 30 degrees). Not printed yet. **Speed fluctuation and wear are untested.**

## Saved files

- `universal-joint-coupling.json` and `build.json`: the native model and its build script, assembled.
- `exploded-build.json`: the yokes pulled 40 mm apart and each clip 15 mm out from its ear.
- `poses/`: straight, bent 20 deg about the input pins and bent 30 deg about the output pins (8 mm in, 5 mm out).
- `subassemblies/`: `input` (Input Yoke and its clips), `spider` (Spider) and `output` (Output Yoke and its clips) as build scripts; each carries the full parameter set.

## Subassemblies

| Subassembly | Parts | Interface |
| --- | --- | --- |
| `input` | Input Yoke, Input Clip 1, Input Clip 2 | A `d1` bore 14 mm deep with an M3 insert; ears at X ±7.5 to 14 with 4.2 mm pin holes |
| `spider` | Spider | Four 4 mm holes 5 mm deep, two along X and two along Y |
| `output` | Output Yoke, Output Clip 1, Output Clip 2 | A `d2` bore the same way; ears at Y ±7.5 to 14 |

## Parts

| Part | Body | Process | Notes |
| --- | --- | --- | --- |
| Input Yoke | `Input Yoke` | PETG or nylon, printed | 28 x 10 mm bridge, two 6.5 mm ears, 22 x 14 mm hub |
| Output Yoke | `Output Yoke` | PETG or nylon, printed | The same, turned 90 deg and facing the other way |
| Spider | `Spider` | PETG or nylon, printed | 14 mm cube |
| Clips (4) | `Input Clip 1`, `Input Clip 2`, `Output Clip 1`, `Output Clip 2` | PETG, printed | 1.2 mm U over each ear's outer face, 8 mm tall |

## Location and retention (kept separate)

| Joint | Located by | Held by |
| --- | --- | --- |
| Pins in the Spider | 4 mm holes, 5 mm deep (`pc`) | Press fit |
| Pins in the ears | 4.2 mm holes (`ec`); they turn there | The clips over the ears' outer faces |
| Clips | Their plates on the ears' outer faces, their arms along the ears' sides | The arms' grip |
| Each yoke on its shaft | Its bore (`sc`) | An M3 x 8 cup-point set screw in an M3 insert |

## Shaft test: what follows and what stays

`d1` and `d2` set the hubs' bores. The joint's centre (19 mm from each hub's inner end), the Spider, the ears, the bridges, the clips and the working angle stay the same.

| Shaft | Yoke | Set screw wall | Clash at 0, 20 and 30 deg |
| --- | --- | --- | --- |
| 4 mm | 8563.520 mm³ | 8.9 mm | none |
| 5 mm | 8467.314 mm³ | 8.4 mm | none |
| 8 mm (input default) | 8045.201 mm³ | 6.9 mm | none |
| 10 mm | 7653.455 mm³ | 5.9 mm | none |

| Straight | Bent 20 deg | Bent 30 deg |
| --- | --- | --- |
| ![straight](poses/straight.png) | ![20](poses/bent-20.png) | ![30](poses/bent-30.png) |

Reference bodies were added for the four pins and `inspect.clearance` run at bends of 0, 20 and 30 deg about each pin axis, both ways, and on the diagonals (14.1 and 21.2 deg about both), and at 30 deg about both at once, with 4, 5, 8 and 10 mm shafts. Nothing overlaps. The yokes and their clips keep 3.5 mm apart straight, 3.1 mm at 20 deg and 2.1 mm at 30 deg (Input Yoke to Output Clip); the Spider stays 0.5 mm from every ear; the pins clear their ear holes by `ec`/2. The same check found no clash up to 45 deg, so the 30 deg working angle has margin.

## Parameters

| Name | Default | Range | Unit | Source |
| --- | --- | --- | --- | --- |
| `d1` | 8 | 4 to 10 | mm | Shaft test |
| `d2` | 5 | 4 to 10 | mm | Shaft test |
| `ax` | 0 | -30 to 30 | deg | Working angle |
| `ay` | 0 | -30 to 30 | deg | Working angle |
| `sc` | 0.2 | 0.1 to 0.4 | mm | fit-test-coupon sliding fit |
| `ec` | 0.2 | 0.1 to 0.4 | mm | fit-test-coupon running fit |
| `pc` | 0 | -0.05 to 0.1 | mm | fit-test-coupon press fit |

## Print orientation

- **Yokes:** hub end down; the ears rise, their pin holes horizontal and their round ends over the holes.
- **Spider:** on a face; two of its holes print horizontal, check them with a pin.
- **Clips:** on their plate.

## Assembly sequence

1. Heat-set an M3 x 5.7 insert in each hub and run an M3 x 8 set screw into it.
2. Hold the Spider between the Input Yoke's ears and press two pins through the ears into it; the same for the Output Yoke along Y.
3. Push a clip over each ear's outer face.
4. Slide the shafts into the hubs and tighten the set screws onto them (on a flat, if the shaft has one).

## Hardware

| Part | Qty | Role |
| --- | --- | --- |
| `4x12-dowel-pin` | 4 | Cross pins |
| `m3x8-cup-point-set-screw` | 2 | One per hub (new in the inventory) |
| `m3x5.7-heat-set-insert` | 2 | One per hub |

## Checks

`python3 tools/check_entry.py --export library/universal-joint-coupling`: **PASS** with SolidCraft 0.67.1 on 2026-12-20. The build rebuilds, every parameter was walked to both ends of its range and back with no failing feature and every sketch at 0 dof, and 84 frozen checks pass (all seven parts at the defaults, at 5/5, 8/5 and 10/10 mm straight, bent 20 deg and bent 30 deg, all-max and all-min). `inspect.interference` finds nothing between the parts.

Every volume and box is worked by hand (hand.py): boxes and cylinders; the set screw hole's share of the bore and of the hub's round side by one-line integrals; the turned parts' boxes from their corners and cylinder rims.

## Sources and assumptions

- Dowel pins: 4 x 12 mm, DIN 6325 / ISO 8734A m6 ([Zoro DP5004012-100P1](https://www.zoro.com/zoro-select-standard-dowel-pin-4-mm-nominal-dia-12-mm-l-hardened-steel-100-pk-dp5004012-100p1/i/G3313414)), already in hardware/INVENTORY.md.
- Set screw: [Zoro M07840.030.0008](https://www.zoro.com/zoro-select-socket-set-screw-gr-m3-cup-8mm-l-pk100-m078400300008/i/G9899191), M3 x 8 mm, cup point, DIN 916.
- M3 insert from hardware/INVENTORY.md; fits from fit-test-coupon.
- **Assumed:** a 14 mm Spider, 6.5 mm ears 10 mm wide, 5 mm bridges 14 mm from the centre, 22 x 14 mm hubs, 1.2 mm clips held by their arms' grip; the rest is original.

## Known limits

- **Untested:** speed fluctuation (a single Cardan joint's output speed swings twice a turn between cos 30 and 1/cos 30, 0.87 to 1.15 times the input's, at 30 deg; two joints in phase cancel it), wear of the pins in printed ears, the clips' grip, the set screws' hold on a round shaft.
- Not printed yet.
