# Benchtop electronics dock (bent aluminium)

**Teaches:** two datums in one assembly. The chassis is built from its inner width `cw` about the centre line; everything the board touches (its standoffs, the sled's bars, the rear panel's port cut-outs and panel screws) is built from the board's centre line and rear edge. Changing `cw` moves the walls, the side bosses and the wall holes, and nothing that is set from the board, so the ports stay where they are on the board and the sled still slides out. Also shows:
- a bent shell made as one contour flange from an open chain on its outside, with a sheet metal rule for thickness, inside radius and K-factor, its flat pattern checked by hand and exported to DXF;
- printed panels notched and a sled narrowed so they keep off the inside of every bend;
- a board sled screwed to the rear panel, so both come out of the back together.

![preview](preview.png)

![exploded](exploded-preview.png)

Status: `validated_cad` (builds, parameter walk and 20 frozen checks pass, every volume and box worked by hand, slide-out checked at four distances in five cases, flat pattern matches the hand figure). Not built or printed yet.

## Subassemblies

Each is saved as an editable design in `subassemblies/` (`<name>.json`) with its build script (`<name>.build.json`); every script carries the full parameter set.

| Subassembly | Parts | Interface |
| --- | --- | --- |
| `chassis` | Chassis, Faceplate | The bent shell with its four wall holes; the faceplate held in its front by one screw through each wall |
| `sled` | Sled, Rear Panel | The board carrier with standoffs and two bars; the rear panel screwed to the bars, with the port cut-outs. Held in the chassis by one screw through each wall |

## Parts

| Part | Body | Process | Notes |
| --- | --- | --- | --- |
| Chassis | `Chassis` | 5052-H32 aluminium, 0.080 in (2.032 mm), laser cut and bent | Floor, two 45 mm walls, a 12 mm inward lip on each; four 90° bends at 2.286 mm inside radius; flat blank 212.99 x 140 mm at defaults (`chassis-flat-pattern.dxf`, with bend lines and notes) |
| Faceplate | `Faceplate` | PETG, printed | 4 mm plate between the walls, corner notches clear of the bends, two side bosses with inserts, two 5.2 mm LED holes (assumed layout) |
| Sled | `Sled` | PETG, printed | 3 mm plate, four 8 mm standoffs at the UNO's holes (three with inserts), two 9 x 10 x 10 mm bars at the back with inserts facing the rear panel |
| Rear panel | `Rear Panel` | PETG, printed | 5 mm plate, corner notches, side bosses with inserts, USB-B and DC jack cut-outs, two counterbored holes into the sled's bars |
| Arduino UNO R3 | (reference only) | bought | 68.6 x 53.4 mm; connector heights assumed 11 mm |

## Location and retention (kept separate)

| Joint | Located by | Held by |
| --- | --- | --- |
| Faceplate in the chassis | The walls (`side_clear` each side), the floor and the lips | One M3 x 8 through each wall into a side boss insert |
| Rear panel in the chassis | The walls, the floor and the lips | One M3 x 8 through each wall into a side boss insert |
| Sled on the rear panel | Its bars against the panel's inner face, the floor | Two M3 x 10 through the panel into the bars' inserts |
| Board on the sled | Its holes over the standoffs | Three M3 x 8 into the standoff inserts (the jack-side standoff is a plain support) |

## Width test: what stays fixed

`cw` is the chassis's inner width. The test changes it from 90 to 150 mm with everything else at its default. For this check only, reference bodies are added after the parameter change: the board as a 1.6 mm slab on the standoffs, and the USB-B and DC jack as boxes 11 mm high at their scaled positions, 6.8 and 1.8 mm past the board's rear edge. The sled, rear panel and references are then slid out of the back by 0, 20 and 60 mm and by the full depth.

| Case | USB-B to cut-out | DC jack to cut-out | Board to rear panel | Board to sled bars | Slide out at 0, 20, 60 mm, full depth |
| --- | --- | --- | --- | --- | --- |
| Before: `cw` 90 | 1.0 mm | 1.0 mm | 1.0 mm | on the standoffs | no interference at any distance |
| Defaults: 110 | 1.0 mm | 1.0 mm | 1.0 mm | on the standoffs | no interference at any distance |
| After: `cw` 150 | 1.0 mm | 1.0 mm | 1.0 mm | on the standoffs | no interference at any distance |

The gaps are `conn_clear` at every width (0.6 and 1.5 mm at all-min and all-max), and all-max and all-min slide out clear too. Only the widths of the floor, faceplate, sled plate and rear panel, and the side bosses' X, change. The sled stays on the floor as it slides (gap 0) and passes under the lips with `top_clear` above the panel.

## Bend rules

| Rule | Value used | Source |
| --- | --- | --- |
| Material and thickness | 5052-H32, 0.080 in (2.032 mm) | SendCutSend stocks 0.080 in |
| Inside bend radius | 2.286 mm (0.090 in) | Protolabs' 0.090 in option; above SendCutSend's minimum of about 1 x thickness for 5052 |
| K-factor | 0.4 | OSH Cut: about 0.4 for soft metals like aluminium |
| Flange length | Lips 12 mm outside, at least 8.13 mm | Protolabs: at least 4 x thickness |
| Holes near a bend | Wall holes 14 mm and 19 mm from the bend zones on the flat at defaults; 9 mm at `H` 40 | Protolabs: features within 4 x thickness (8.13 mm) of a bend may deform |
| Holes near an edge | 6.8 mm (front) and 7.8 mm (back) from the edge | Protolabs: at least 0.125 in (3.2 mm) in sheet over 0.036 in |

The flat blank is the straight lengths plus four bend allowances of π/2 x (2.286 + 0.4 x 2.032) = 4.868 mm each: 212.99 x 140 mm at defaults, which the build's flat pattern matches. Ask your shop for its own inside radius and K-factor for 0.080 in 5052 and change the rule before ordering.

## Parameters

| Name | Default | Range | Unit | Source |
| --- | --- | --- | --- | --- |
| `cw` | 110 | 90 to 160 | mm | Inner width; the width test runs 90 to 150 |
| `dk` | 140 | 130 to 180 | mm | Depth, front edge to back edge |
| `H` | 45 | 40 to 60 | mm | Height over the floor and lips |
| `side_clear` | 0.5 | 0.3 to 1 | mm | Assumed to cover the bend angle tolerance; check on your first bent chassis |
| `conn_clear` | 1 | 0.6 to 1.5 | mm | As [arduino-uno-bumper](../arduino-uno-bumper/) |

The range stops at 90 mm; below about 79 mm the sled's bars would run past its edges.

## Print orientation

- **Faceplate:** front face down; the bosses point up.
- **Sled:** on its underside.
- **Rear panel:** outside face down; the counterbores print on the bed side and the bosses point up.

## Assembly sequence

1. Heat-set the inserts: two in the faceplate's side bosses, two in the rear panel's, three in the sled's standoffs, two in the sled's bars.
2. Screw the UNO to the sled (three M3 x 8).
3. Screw the rear panel to the sled's bars (two M3 x 10 from outside, heads in the counterbores), the USB-B and DC jack in their cut-outs.
4. Slide the faceplate into the front of the chassis and fit its two wall screws (M3 x 8).
5. Slide the sled and rear panel in from the back, under the lips, and fit the two rear wall screws (M3 x 8).

To get at the board, take out the two rear wall screws and slide the sled out of the back.

## Hardware

| Part | Qty | Role |
| --- | --- | --- |
| `m3x8-socket-head-screw` | 7 | Four through the walls, three through the board |
| `m3x10-socket-head-screw` | 2 | Rear panel to the sled's bars |
| `m3x5.7-heat-set-insert` | 9 | Faceplate 2, rear panel 2, standoffs 3, sled bars 2 |

## Checks

`python3 tools/check_entry.py --export library/benchtop-electronics-dock`: **PASS** with SolidCraft 0.67.1 on 2026-12-19. The build rebuilds, every parameter was walked to both ends of its range and back with no failing feature and every sketch at 0 dof, and 20 frozen checks pass (four parts at defaults, all-max, all-min, and the width test's before and after). `inspect.interference` finds nothing between the parts.

Every volume and box is worked by hand (hand.py) and matches the build. The chassis's section is the straight lengths times the thickness plus four quarter annuli between the inside radius and the inside radius plus thickness.

| Part | Defaults (mm³) | Box (mm) |
| --- | --- | --- |
| Chassis | 60880.903 | x -57.032 to 57.032, y 0 to 140, z 0 to 45 |
| Faceplate | 18649.513 | x -54.5 to 54.5, y 0 to 13, z 2.032 to 42.468 |
| Sled | 25171.862 | x -52.214 to 52.214, y 61.4 to 135, z 2.032 to 15.032 |
| Rear Panel | 21332.604 | x -54.5 to 54.5, y 126 to 140, z 2.032 to 42.468 |

## Sources and assumptions

- AlClosure by 0xPIT (github.com/0xPIT/AlClosure), via Hackaday (26 Dec 2021): cited as a layout reference for an aluminium enclosure with front and rear panels around a board. Its sides are machined, not bent; no geometry or files were taken from it; this design is original.
- SendCutSend, 5052-H32 aluminium: 0.080 in (2.03 mm) stock; minimum inside bend radius "as low as 1x material thickness in many cases (depending on temper)".
- Protolabs sheet metal design guidelines: flange length, features near a bend, hole-to-edge distance, inside radius options.
- OSH Cut, aluminium 5052-H32: K-factor about 0.4 for aluminium.
- UNO R3 hole positions, board size and connector positions as [arduino-uno-bumper](../arduino-uno-bumper/) (Arduino A000066 datasheet section 5.4, Arduino store tech specs).
- M3 screws and heat-set inserts from hardware/INVENTORY.md.
- **Assumed:** the USB-B and DC jack height (11 mm above the board) and their length on the board; board thickness 1.6 mm; `side_clear` covering the bend angle tolerance; the faceplate's LED holes.

## Known limits

- Not built or printed. The bend radius and K-factor are a shop's typical figures, not your shop's; the flat blank changes with them.
- The wall screws' heads stand 3 mm out from the walls.
- The chassis has an open top between the lips and no lid; add one or a cover plate if the board needs closing in.
- The faceplate's front is a placeholder: lay out your own controls and keep holes 8.13 mm off the bends if you cut them in the aluminium instead.
