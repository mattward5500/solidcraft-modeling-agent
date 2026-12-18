# DIN rail mount clip

**Teaches:** a snap-on clip from one extruded cross-section. One side has a fixed hook; the other has a short latch lip in the middle of a beam that a relief slot frees from the plate, so the beam bends like one held at both ends and its snap strain can be worked out by hand.

![preview](preview.png)

## What it is for

Mounting a small circuit board on 35 mm top-hat DIN rail in a control cabinet. The board screws to two M3 heat-set inserts on bosses; the clip hooks under one rail flange and snaps under the other. It fits both common rail depths, 7.5 mm (1 mm flanges) and 15 mm (1.5 mm flanges), set by `rail_t`. The board's hole spacing along the rail is `hole_s`.

To fit it, hook the fixed side (-Y) under one flange and press the other side down: the flange edge pushes the latch lip's chamfer outward until the lip springs under the flange. To remove it, lever the latch beam outward with a small screwdriver at the lip.

## Dimensions from the standard and rail makers

| Dimension | Value | Source | Used for |
| --- | --- | --- | --- |
| Rail width over the flanges | 35 mm (±0.3) | IEC 60715:2017 Figure 2, mounting rail TH 35 (sample pages published by iTeh Standards); also 35 on the Weidmüller TS35X7.5, Phoenix Contact NS 35/7,5 and NS 35/15 drawings | `rail_w`, the hook positions |
| Width inside the flanges | 27 mm | Phoenix Contact NS 35/7,5 PERF (1207640) drawing. Not labelled on the drawing; taken as the distance between the rail's sides, so each flange is 4 mm wide | Lip reach: the lips stop at least 1.5 mm short of the sides |
| Flange thickness, 7.5 mm rail | 1 mm | Weidmüller TS35X7.5 datasheet ("material thickness 1 mm"), Wieland TS35 datasheet, Phoenix NS 35/7,5 drawing | `rail_t` default and minimum |
| Flange thickness, 15 mm rail | 1.5 mm | Phoenix Contact NS 35/15 UNPERF (1201714) drawing. Not labelled on the drawing; taken as the material thickness | `rail_t` maximum |
| Rail depth | 7.5 mm and 15 mm | Weidmüller TS35X7.5, Phoenix NS 35/7,5 and NS 35/15 | The reference rails in the extra check |
| Board hole spacing | 73.7 mm | Adafruit Perma-Proto half-sized breadboard PCB (product 1609), "Mounting Holes Distance: 73.7mm" | `hole_s` default |
| Board thickness | 1.6 mm (0.063 in) | Pololu listing for the same Perma-Proto half-size board (item 2766) | Screw length: an M3 x 8 through a 1.6 mm board leaves 6.4 mm in the 5.7 mm insert |
| Insert hole, insert wall | 4.0 mm, 1.6 mm minimum | `m3x5.7-heat-set-insert` in [hardware/inventory.json](../../hardware/INVENTORY.md) (CNC Kitchen table) | `insert_hole_d`, `boss_od` = 4 + 2 × 2 mm |
| Screw | M3 x 8 socket head | `m3x8-socket-head-screw` in the inventory, ISO 4762 | `insert_depth` 8.5 mm, so a screw seated on the boss never bottoms |

Adafruit doesn't state the Perma-Proto's mounting hole diameter. Check that an M3 screw passes your board's holes; for another board, set `hole_s` from its drawing.

## Parameters

| Name | Default | Range | Unit | Drives | Source |
| --- | --- | --- | --- | --- | --- |
| `hole_s` | 73.7 | 40 to 100 | mm | Board hole spacing along the rail, and the clip's length | Adafruit Perma-Proto half-size. 40 mm keeps the worst-case snap strain under 2 % (see below); 100 mm is a proposed upper limit |
| `rail_t` | 1 | 1 to 1.5 | mm | Rail flange thickness, the gap between plate and lips | 1 mm on 7.5 mm rail, 1.5 mm on 15 mm rail (table above) |
| `fit_clear` | 0.3 | 0.1 to 0.6 | mm | Total clearance round the flange, across and through it | From [fit-test-coupon](../fit-test-coupon/): a slot that slides freely. The range is the coupon's ladder |
| `lip` | 1 | 0.6 to 1.5 | mm | Latch lip reach under the flange, which is the beam's snap deflection | Proposed default, a quarter of the 4 mm flange |
| `boss_h` | 8 | 7 to 12 | mm | Boss height; the board's underside clearance | Proposed default. The minimum keeps a 1 mm floor under the 8.5 mm insert hole at the thinnest plate |
| `plate_t` | 3 | 2.5 to 4 | mm | Plate thickness | Proposed default |
| `hook_t` | 2 | 1.6 to 2.5 | mm | Hook walls and the latch beam's thickness | Proposed default. 1.6 mm is the insert maker's minimum wall, used as a floor |
| `lip_t` | 2 | 1.5 to 3 | mm | Lip thickness under the flange | Proposed default |
| `latch_w` | 10 | 6 to 16 | mm | Latch lip length along the rail | Proposed default |
| `slot_w` | 1.5 | 1 to 2 | mm | Relief slot width | Proposed default: three 0.5 mm extrusion widths |

Derived parameters: `w2 = 17.5` (half the rail width), `yi = w2 + fit_clear/2` and `yo = yi + hook_t` (hook wall faces), `zp = fit_clear/2` (plate underside), `zt = -rail_t - fit_clear/2` (lip tops), `zb = zt - lip_t`, `lip_f = lip + 1` (fixed hook reach), `boss_od = 8`, `insert_depth = 8.5`, `clip_l = hole_s + boss_od + 12`, `arm_l = clip_l - 12` (the latch beam's free length).

**Snap strain.** The latch beam is the strip of plate and hook wall outside the relief slot, `hook_t` thick and `arm_l` long, held at both ends, with the lip in the middle. Pushing on moves the middle `lip` outward. For a beam fixed at both ends with a central load, the peak strain is `12 * lip * hook_t / arm_l^2`: 0.36 % at the defaults and 1.95 % at the worst corner (`hole_s` 40, `lip` 1.5, `hook_t` 2.5). No allowable strain is cited here for any printing plastic; see Known limits.

## How it is built

`generate.py` writes `build.json`. The rail runs along X with its flange tops at Z = 0 and its flanges at |Y| 13.5 to 17.5.

1. Ten driving parameters and fifteen derived ones.
2. **Clip Section** on YZ: one closed eight-point polyline, the plate and the fixed hook on -Y. **Clip Plate** extrudes it symmetric `clip_l` along X. This makes the body Clip.
3. **Latch Section** on YZ: the wall on +Y and the lip, whose underside is a chamfer from the lip tip down to the wall so the flange edge can push it outward. **Latch** extrudes it symmetric `latch_w` and joins it.
4. **Relief Slot Outline** on XY at the plate underside: a rectangle `arm_l` by `slot_w` just inside the latch wall. **Relief Slot** cuts it through the plate, which frees the beam.
5. **Boss Profiles** on the plate top: two circles `hole_s` apart on Y = 0, extruded `boss_h`. **Insert Hole** (4 mm, 8.5 mm deep) is patterned to the second boss.
6. Two M3 x 8 socket head screws seated on the boss tops. Their joints follow the holes when `hole_s` changes.
7. Print face: the lips' undersides. The clip prints upright on its hooks; the plate bridges 35 mm between them and the latch beam bends in the plane of the layers.
8. `inspect.interference` between the clip and the screws.

Every sketch ends at 0 degrees of freedom.

## Hardware and sources

| Part (inventory id) | Qty | Role | Dimensions used | How it is modelled here |
| --- | --- | --- | --- | --- |
| `m3x5.7-heat-set-insert` | 2 | One per boss; the board screws into these | Hole 4.0 mm, minimum wall 1.6 mm, length 5.7 mm | Not as a body: the 4 mm hole only |
| `m3x8-socket-head-screw` | 2 | Through the board into the inserts | M3 x 8, ISO 4762 | SolidCraft standard part, seated on the boss tops |

## Check results

`python3 tools/check_entry.py --export library/din-rail-mount-clip`: **PASS** with SolidCraft 0.67.1 on 2026-12-18. The build rebuilds, every parameter was walked to both ends of its range and back with no failing feature and every sketch at 0 dof, and the four frozen checks below pass. The clip and screws don't interfere at any of them.

Expected volumes are worked out by hand: the area of Clip Section (by the shoelace formula on its points) times `clip_l`, plus the Latch Section area less the part inside the plate times `latch_w`, less the relief slot `slot_w * plate_t * arm_l`, plus two bosses `pi * 4^2 * boss_h`, less two insert holes `pi * 2^2 * 8.5`.

| Check | Expected | Measured | Result |
| --- | --- | --- | --- |
| Defaults | 12369.029 mm³, X ±46.85, Y ±19.65, Z -3.15 to 11.15 | same | pass |
| `hole_s` 40, `fit_clear` 0.1, `lip` 1.5, `lip_t` 3, `hook_t` 2.5 | 8792.369 mm³, X ±30, Y ±20.05, Z -4.05 to 11.05 | same | pass |
| `hole_s` 100, `rail_t` 1.5, `fit_clear` 0.6, `lip` 0.6, `boss_h` 12, `plate_t` 4, `latch_w` 16, `slot_w` 2 | 20722.343 mm³, X ±60, Y ±19.8, Z -3.8 to 16.3 | same | pass |
| `rail_t` 1.5, `plate_t` 2.5, `lip_t` 1.5, `hook_t` 1.6, `latch_w` 6, `slot_w` 1, `boss_h` 7 | 10138.237 mm³, X ±46.85, Y ±19.25, Z -3.15 to 9.65 | same | pass |

**Clip on both rail depths (the extra check).** For this check only, a reference rail is added to the saved design after the parameter changes: the hat profile, 35 mm over 1 or 1.5 mm flanges, sides at |Y| 13.5, 7.5 or 15 mm deep, 200 mm long. It is not part of the build. `inspect.interference` and `inspect.clearance` were run between Clip and the rail.

| Case | Rail | Result |
| --- | --- | --- |
| Defaults | 35 x 7.5 x 1 | no interference; nearest gap 0.15 mm (`fit_clear/2`) at the hook walls |
| `rail_t` 1.5 | 35 x 15 x 1.5 | no interference |
| `rail_t` 1 | 35 x 15 x 1 | no interference |
| `hole_s` 40, `fit_clear` 0.1, `lip` 1.5, `lip_t` 3, `hook_t` 2.5 | 35 x 7.5 x 1 | no interference |
| `hole_s` 100, `rail_t` 1.5, `fit_clear` 0.1, `lip` 1.5, `lip_t` 3, `plate_t` 2.5 | 35 x 15 x 1.5 | no interference; nearest gap 0.05 mm |
| `rail_t` 1.5, `fit_clear` 0.6, `lip` 0.6, `lip_t` 1.5, `latch_w` 16, `slot_w` 2 | 35 x 15 x 1.5 | no interference |
| `fit_clear` 0.6, `lip` 0.6, `boss_h` 12, `plate_t` 4, `latch_w` 6, `slot_w` 1 | 35 x 7.5 x 1 | no interference |
| Control: `fit_clear` -0.2, outside the range | 35 x 7.5 x 1 | 1 interference, so the check catches a clip that is too tight |
| Control: clip left at `rail_t` 1 on 1.5 mm flanges | 35 x 15 x 1.5 | 1 interference, so `rail_t` must match the rail |

The snap itself is checked by hand, not in the model: the lip tip sits `lip` inside the flange edge, so the beam must move `lip` to pass, and the strain is in the Parameters section.

## Print test

Not printed yet. When printed: printer, material, nozzle, layer height, the `fit_clear` that lets the clip slide along the rail without rattling, whether the 35 mm bridge under the plate prints cleanly, and how many snap-on and remove cycles the latch survives.

## Known limits

- No allowable strain for a printing plastic is cited here, so the snap is not proven. 1.95 % at the worst corner may be too much for PLA, which is brittle; PETG or ABS is the safer choice. Test the default first.
- The plate prints as a 35 mm bridge between the hooks. Not checked: how cleanly that bridge prints on a given printer.
- The 27 mm inside-flange width and the 1.5 mm flange of the 15 mm rail come from unlabelled numbers on maker drawings, taken as the dimensions described above.
- The board is not modelled. The screws are drawn seated on the boss tops; with a 1.6 mm board they sit 1.6 mm higher and still reach 6.4 mm into the inserts.
- `hole_s` puts both holes along the rail. A board whose holes run across the rail needs two clips.
- Not checked: holding force along the rail (the clip can slide), behaviour on perforated rail, and the 15 mm rail's actual flange thickness on other makers' rail.
