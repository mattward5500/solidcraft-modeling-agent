# GT2 belt pulley tensioner

**Teaches:** sizing a tensioner slot from the belt's geometry instead of by eye. The open belt length over the two pitch circles comes from the centre distance; a real belt adds some slack; the idler takes that slack up by pushing the slack span in, and the slot runs from where the belt can be fitted to past the deflection for the longest belt within tolerance. All of it is expressions of `C` and `slack`, so the slot covers the tension range at every centre distance. Also shows:
- shafts carried at both ends in 608s, with the pulley and a washer each side clamped between the inner rings;
- D shafts printed lying on their flat, keying the pulleys;
- parts built at the origin, given their print faces there, then moved, so the print faces hold at every parameter value.

![preview](preview.png)

![exploded](exploded-preview.png)

| `C` 80 mm, `slack` 2.5 mm (default) | `C` 100 mm, `slack` 3 mm |
| --- | --- |
| ![C 80](centre-distance/C-80.png) | ![C 100](centre-distance/C-100.png) |

Sections through the belt's plane, from above, with the belt as a reference band along its exact path and the idler where that path puts it.

Status: `validated_cad` (builds, parameter walk and 44 frozen checks pass, every volume and box worked by hand, the belt path, the slot's ends and the tension range checked at 60, 80 and 100 mm centres). Not printed yet. **Belt tension, tooth skip and motion under load are untested.**

## Saved files

- `gt2-belt-pulley-tensioner.json` and `build.json`: the native model and its build script, at the defaults.
- `exploded-build.json`: the same build with the parts moved apart along Z.
- `subassemblies/`: `frame`, `drive`, `driven` and `idler` as editable designs with their build scripts; every script carries the full parameter set.
- `centre-distance/`: the two test cases in section.

## Subassemblies

| Subassembly | Parts | Interface |
| --- | --- | --- |
| `frame` | Back Plate, Front Plate | Two 608 seats in each plate; the back plate's idler pocket and clamp slot along the slack span's normal, and four posts with inserts; the front plate's four counterbored screw holes |
| `drive` | Drive Shaft, Drive Pulley, two washers | 20 tooth pulley on a D shaft at X 0; the shaft's stub leaves the front plate for the drive in |
| `driven` | Driven Shaft, Driven Pulley, two washers | 40 tooth pulley on a D shaft at X = `C`; the stub is the drive out |
| `idler` | Idler Block | Block, 0.5 mm collar and 8 mm post for the idler 608; an insert from below for the clamp screw |

## Parts

| Part | Body | Process | Notes |
| --- | --- | --- | --- |
| Back plate | `Back Plate` | PETG, printed | 111.3 x 60.3 mm at the defaults, 9 mm thick, posts to Z 20 |
| Front plate | `Front Plate` | PETG, printed | Same outline, 9 mm thick |
| Shafts | `Drive Shaft`, `Driven Shaft` | PETG or nylon, printed; identical | 7.9 mm D profile, 39 mm long, flat 3.5 mm from the axis |
| Drive pulley | `Drive Pulley` | PETG, printed | 20 teeth, 12.22 mm outside, 15.73 mm flanges, 9 mm long |
| Driven pulley | `Driven Pulley` | PETG, printed | 40 teeth, 24.96 mm outside, 28.46 mm flanges |
| Washers | four | PETG, printed | 11 mm outside, 8.4 mm bore, 1 mm |
| Idler block | `Idler Block` | PETG, printed | 14 mm square, 7 mm block, post to Z 18 |

## Location and retention (kept separate)

| Joint | Located by | Held by |
| --- | --- | --- |
| Each shaft | Its two 608s (0.05 mm gap in the bores) | The pulley and washers between the inner rings; each outer ring against its plate's shoulder |
| Each pulley | Its D bore on the shaft's flat | Press fit (0.05 mm), and the washers |
| 608s in the plates | 22.1 mm seats, 7 mm deep | Press fit; the shoulders stop them |
| Idler block | Its sides in the pocket (0.2 mm gaps), along the span's normal | One M3 x 8 from outside, through the slot, into its insert |
| Idler 608 | Its bore on the post; its inner ring on the collar | The front plate, 2 mm above it (the post is 7 mm long) |
| Front plate | The posts' tops and the plates' outline | Four M3 x 10 into the posts' inserts |

## Centre distance test: what follows and what stays

`C` moves the driven set and the plates' +X edge; `slack` sets how much longer than the open belt the belt is. The belt length is derived: `belt_len` = `L0` + `slack`, with `L0` the open belt length over the pitch circles. The idler's deflection comes from a point-contact estimate in the build; the fit check solves the exact path (tangents and arcs round both pulleys and the idler) for the belt's length and for 1 mm either side.

| Case | Belt | Exact idler deflection: -1 mm, nominal, +1 mm | Slot travel | Teeth of the two spans apart at +1 mm |
| --- | --- | --- | --- | --- |
| `C` 80, `slack` 2.5 (default) | 223.0 mm | 7.64, 9.84, 11.63 mm | -1 to 13.44 mm | 5.49 mm |
| `C` 100, `slack` 3 | 263.4 mm | 9.90, 12.11, 13.98 mm | -1 to 15.77 mm | 3.14 mm |
| `C` 60, `slack` 1.5 (all-min) | 182.2 mm | 3.81, 6.55, 8.42 mm | -1 to 10.23 mm | 8.65 mm |

Every exact deflection sits inside the slot, and the inner end is 1.5 mm past the estimate for a belt 1 mm long. At the outer end, -1 mm, the idler stands clear of the straight span so the belt goes on. At each test case the belt band, the five 608s and all the screws were added as reference bodies: nothing overlaps. With the idler block moved to each end of its slot, it stops against the pocket's ends and its clamp screw stays 0.2 mm inside the slot. The pulleys, shafts, washers and idler block are the same parts in every case; only their positions change.

To use a belt you can buy: set `C`, read `belt_len`, pick the next belt up, and set `slack` to the difference (keep it within 1.5 to 3 mm, or change `C`).

## Parameters

| Name | Default | Range | Unit | Source |
| --- | --- | --- | --- | --- |
| `C` | 80 | 60 to 100 | mm | Centre distance test |
| `slack` | 2.5 | 1.5 to 3 | mm | Test cases; above 3 mm at 100 mm the spans' teeth get close |
| `axle_clear` | 0.05 | 0 to 0.15 | mm | fit-test-coupon, snug fit |
| `bore_clear` | 0.05 | 0 to 0.15 | mm | fit-test-coupon, press fit |
| `brg_clear` | 0.1 | 0.05 to 0.15 | mm | As bearing-pillow-block |
| `slide_clear` | 0.2 | 0.1 to 0.3 | mm | fit-test-coupon, sliding fit |
| `washer_clear` | 0.2 | 0.1 to 0.3 | mm | fit-test-coupon, free fit |

## Print orientation

- **Back plate:** outer face down; the seats, the pocket and the posts face up.
- **Front plate:** inner face down, so the seats open to the bed.
- **Shafts:** lying on their flat.
- **Pulleys:** on the back flange. The front flange overhangs the teeth by about 2.5 mm.
- **Washers:** flat. **Idler block:** on its underside, post up.

## Assembly sequence

1. Heat-set four inserts in the posts and one in the idler block's underside.
2. Press the four shaft 608s into the plates' seats from the inner faces.
3. Press each pulley onto its shaft so its back face is 8 mm from the shaft's back end, flat to flat.
4. Fit a washer on each shaft, put the shafts in the back plate's 608s, then fit the front washers.
5. Put the idler 608 on the block's post and drop the block into the pocket at its outer end; start the clamp screw (M3 x 8) from outside.
6. Loop the belt over both pulleys and the idler, slide the idler in until the belt is taut, and tighten the clamp.
7. Lower the front plate over the shafts' stubs and screw it to the posts (four M3 x 10).

## Hardware

| Part | Qty | Role |
| --- | --- | --- |
| `608-ball-bearing` | 5 | Two per shaft, one for the idler |
| `m3x8-socket-head-screw` | 1 | Idler clamp |
| `m3x10-socket-head-screw` | 4 | Front plate to the posts |
| `m3x5.7-heat-set-insert` | 5 | Four in the posts, one in the idler block |

Plus a GT2 closed loop belt, 6 mm wide, `belt_len` long (not in the inventory).

## Checks

`python3 tools/check_entry.py --export library/gt2-belt-pulley-tensioner`: **PASS** with SolidCraft 0.67.1 on 2026-12-19. The build rebuilds, every parameter was walked to both ends of its range and back with no failing feature and every sketch at 0 dof, and 44 frozen checks pass (eleven parts at defaults, all-max, all-min and `C` 100 mm with `slack` 3 mm). `inspect.interference` finds nothing between the parts.

Every volume and box is worked by hand (hand.py) and matches the build. Each pulley's teeth are its outside circle less `z` grooves, each the lens where a 0.555 mm circle meets it; the idler block's box is worked from its corners turned by the span's tilt.

| Part | Defaults (mm³) | Box at defaults (mm) |
| --- | --- | --- |
| Back Plate | 54238.451 | x -14.05 to 97.232, y -35.095 to 25.232, z 0 to 20 |
| Front Plate | 53673.261 | x -14.05 to 97.232, y -35.095 to 25.232, z 20 to 29 |
| Each shaft | 1868.293 | Drive: x -3.95 to 3.5, y -3.95 to 3.95, z 2 to 41 |
| Drive Pulley | 662.122 | x and y -7.866 to 7.866, z 10 to 19 |
| Driven Pulley | 4051.308 | x 65.768 to 94.232, y -14.232 to 14.232, z 10 to 19 |
| Each washer | 39.615 | 11 mm across, 1 mm |
| Idler Block | 1680.952 | x 31.601 to 46.67, y -18.364 to -3.294, z 3.5 to 18 |

## Sources and assumptions

- GT2 belt: [naylamp GT2 belt sheet](https://naylampmechatronics.com/img/cms/000117/000117%20gt2-belt-B.pdf): 2 mm pitch, 6 mm wide, 1.38 mm high, 0.75 mm teeth.
- 608 bearings, M3 socket head screws (ISO 4762) and M3 x 5.7 heat-set inserts from hardware/INVENTORY.md; the 608 seats as [bearing-pillow-block](../bearing-pillow-block/); clearances from [fit-test-coupon](../fit-test-coupon/).
- Open belt length L0 = 2 Ls + r1 (π - 2β) + r2 (π + 2β), with β = asin((r2 - r1)/C) and Ls = √(C² - (r2 - r1)²): the standard open belt formula, checked against an exact path of tangents and arcs.
- **Assumed:** the pitch line 0.254 mm outside the pulleys' outside diameter (the usual GT2 figure, not on the naylamp sheet); round grooves of 0.555 mm radius and 0.75 mm deep, as common printed GT2 pulleys; belt length tolerance and stretch of 1 mm each way.

## Known limits

- **Untested:** belt tension and how it holds, the printed grooves' fit on a real belt, tooth skip under load, the D shafts' strength and the shafts' stiffness.
- The groove is a simple round profile, not the GT2 profile; it is a reference for layout, and a pulley for real loads should be bought or cut with the proper profile.
- The idler sits on the back of the slack span, so the drive turns one way best: the drive pulley should pull the span without the idler.
- The idler block is set by hand and clamped; there is no spring to hold the tension as the belt stretches.
