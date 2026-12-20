# Modular benchtop instrument rack

**Teaches:** making a modular stack parametric in its count. One rail, one duct rail and one tray are patterned by `n_b`, so every bay is the same part and any tray fits any bay; only the posts' height and the top brackets follow the count. Also shows:
- giving a removable module its own way out: the power module sits on the bottom bay's ledges behind the trays' stops and slides out of the back, under the cable channel and between the rear posts, with every tray in place;
- building a shared cable channel from one storey on each left rail, so the channel grows with the bays;
- [extrusion-corner-bracket](../extrusion-corner-bracket/)'s L and gussets reused for a frame's eight corners.

![preview](preview.png)

![exploded](exploded-preview.png)

The exploded preview has the posts and cross beams drawn in for context; they are bought parts, not bodies of this entry.

| Before: 3 bays | After: 5 bays, power module out |
| --- | --- |
| ![3 bays](bay-test/bays-3.png) | ![5 bays](bay-test/bays-5.png) |

Status: `validated_cad` (builds, parameter walk and 113 frozen checks pass, every volume and box worked by hand, trays and the module's way out checked at 3 and 5 bays). Not printed yet. **Load on the trays, the frame's stiffness and the supply's heat are untested.**

## Saved files

- `modular-benchtop-instrument-rack.json` and `build.json`: the native model and its build script, at 3 bays.
- `exploded-build.json`: trays pulled forward, the module and lid out of the back, posts and beams drawn in.
- `subassemblies/`: `frame`, `bays`, `trays` and `power-module` as build scripts; every script carries the full parameter set.
- `bay-test/`: 3 bays, and 5 bays with the module out, with the posts and beams drawn in.

## Layout

X runs across the rack from its left outer face (230 mm wide over the posts), Y from the posts' front faces to the rear (296 mm deep), Z up from the bench. Bay `k` (from 1 at the bottom) fills Z 20 + 60 (`k` − 1) to 20 + 60 `k`; its ledges' tops are 10 mm above its floor line. The front zone, Y 0 to 200, holds the trays. Behind the stops, Y 205.5 to 296, the bottom bay holds the power module and the bays above hold the cable channel at the left.

## Subassemblies

| Subassembly | Parts | Interface |
| --- | --- | --- |
| `frame` | Eight corner brackets | Lying flat in the inside corners between the posts and the four cross beams, at the bench and at the top; one M3 x 8 into a slot nut on each leg |
| `bays` | Left Rail 1, Left Rails 2 to `n_b` (with a channel storey), Right Rails 1 to `n_b` | Four M3 x 6 each into slot nuts in the front and rear posts' inner faces |
| `trays` | Tray 1 to `n_b` (all the same part) | Floor on the two ledges; panel against the rails' front ends |
| `power-module` | Power Module, Module Lid | On the bottom ledges behind the stops; two rear tabs on M3 x 8 into the rear posts; lid on four M3 x 8 into inserts |

## Parts

| Part | Body | Process | Notes |
| --- | --- | --- | --- |
| Rails | `Left Rail 1`, `Right Rail 1` to `n_b` | PETG, printed | 6 mm plate 40 mm tall and 296 long, 8 x 4 mm ledge, 5 x 6 mm stop at Y 200.5 |
| Duct rails | `Left Rail 2` to `n_b` | PETG, printed | The rail with its ledge stopping 20 mm short of the rear, and one 60 mm storey of the channel: the plate carried up, a 2.5 mm back and a 2.5 mm wall |
| Trays | `Tray 1` to `n_b` | PETG, printed | 177 x 200 mm, 3 mm floor, 2.5 mm walls 40 mm tall, 30 mm cable notch at the left rear, 188 x 58 x 4 mm panel with a 50 x 10 mm finger pull |
| Power Module | `Power Module` | PETG, printed | 177 x 90 x 45 mm box, 2.5 mm walls, four 8 mm corner posts with inserts, a rib for the supply, a 30 mm cable notch in front, a 16.3 mm gland hole at the rear, two 28 x 20 x 4 mm rear tabs |
| Module Lid | `Module Lid` | PETG, printed | 3 mm plate, two hold-downs 1 mm over the supply, a cable entry under the channel |
| Corner brackets | eight | PETG, printed | extrusion-corner-bracket's 25 mm L, 4 mm legs, two gussets |
| Four 2020 posts, four 2020 cross beams, Mean Well LRS-50 | (reference only) | bought | Lengths below |

| Item | 3 bays | 5 bays | Formula |
| --- | --- | --- | --- |
| Posts (four) | 220 | 340 | 60 `n_b` + 40 |
| Cross beams (four) | 190 | 190 | 230 − 2 x 20 |
| Rails, trays | 6 and 3 | 10 and 5 | 2 `n_b` and `n_b` |

## Location and retention (kept separate)

| Joint | Located by | Held by |
| --- | --- | --- |
| Cross beams | The brackets' legs on a post's inner face and the beam's inner face | One M3 x 8 per leg into a slot nut |
| Rails | Their plates on the posts' inner faces, at their bay's height | Four M3 x 6 in counterbores into slot nuts |
| Trays | Floor on the ledges, sides 0.5 mm (`tc`) inside the plates | Gravity; the panel stops on the rails' front ends, the stops are 0.5 mm behind |
| Power module | Bottom ledges and 0.5 mm (`mc`) to the plates; front on the stops | Two M3 x 8 through the rear tabs into the rear posts |
| Supply | The rib at its left, the corner posts at its right, the walls front and back | The lid's two hold-downs, 1 mm over it |
| Lid | Its outline on the walls | Four M3 x 8 into the corner posts' inserts |
| Mains lead | M16 cable gland in the rear wall | The gland's seal and lock nut |

## Bay test: what changes and what stays

`n_b` 3 before, 5 after.

**Changes:** the posts (220 to 340 mm), the number of rails (6 to 10) and trays (3 to 5), the channel's height (two storeys to four), and the top four brackets, which move up by 120 mm.

**Stays the same:** every rail, duct rail and tray is the same part with the same volume at any `n_b` (frozen checks at 2, 3, 5 and 6 bays); the power module, its lid and the bottom brackets don't move.

**Every tray fits:** with reference bodies for the posts, beams, supply and gland, `inspect.interference` finds nothing at 3 and 5 bays. Each tray clears its rails by 0.5 mm each side, the trays above and below by 2 mm (panels), the posts and beams by 1 mm. With all five trays pulled out 100 mm, nothing clashes either.

**The module comes out with every tray in place:** at 3 and 5 bays, with `mod_out` 0, 0.5 and 1 (in place, half out, fully clear), nothing clashes. On its way out the lid passes 2 mm under the second bay's rails and the channel's lowest storey, the module rides the bottom ledges with 0.5 mm to each plate, and the rear tabs are behind the posts. Its path is a straight slide of a fixed shape between fixed parts, so the clearances at the three positions hold all the way.

## Parameters

| Name | Default | Range | Unit | Source |
| --- | --- | --- | --- | --- |
| `n_b` | 3 | 2 to 6 | | Bay test runs 3 and 5 |
| `mod_out` | 0 | 0 to 1 | | Removal checked at 0, 0.5 and 1 |
| `tc`, `mc` | 0.5, 0.5 | 0.3 to 1 | mm | From [fit-test-coupon](../fit-test-coupon/) |
| `cb_depth` | 3.3 | 3.3 to 4 | mm | As [motorized-camera-slider](../motorized-camera-slider/) |

## Print orientation

- **Rails and duct rails:** on the plate's outer face (against the post); ledge, stop and channel walls stand up.
- **Trays:** on the panel's front face; floor, walls and rear wall stand up.
- **Power Module:** on its floor, tabs on the bed. **Lid:** on its top face.
- **Corner brackets:** on a leg's outer face, as extrusion-corner-bracket.

## Assembly order

1. Heat-set the four lid inserts in the Power Module's corner posts.
2. Join the four posts with the bottom cross beams (front and rear) and four corner brackets.
3. Screw the rails to the posts' inner faces, bottom bay first: Left Rail 1 and Right Rail 1, then a duct rail and a rail for each bay above. The channel storeys stack into one channel at the rear left.
4. Join the top cross beams with the other four brackets.
5. Put the LRS-50 in the Power Module against its rib, pass the mains lead through the M16 gland in the rear wall, wire it, and screw the lid on. Lead the low-voltage cables out through the lid's cable entry.
6. Slide the Power Module in from the back on the bottom ledges until it stops, and screw its tabs to the rear posts.
7. Run each bay's cables down the channel to the lid's entry, then slide the trays in from the front.

To take the power module out: unscrew the two tab screws and slide it out of the back. No tray has to move.

## Hardware

| Part | Qty | Role |
| --- | --- | --- |
| `m3x6-socket-head-screw` | 24 | Four per rail at 3 bays (40 at 5) |
| `m3x8-socket-head-screw` | 22 | 16 bracket, 2 module tab, 4 lid |
| `m3-slot-nut-2020` | 42 | 24 rail (40 at 5), 16 bracket, 2 module tab |
| `m3x5.7-heat-set-insert` | 4 | Lid posts |
| `m16-cable-gland-skintop-st-m`, `m16-gland-lock-nut` | 1 each | Mains lead |

Every joint is M3, because the 2020 slot nuts are M3; the lid's four screws are M3 to share the one insert size. Plus, not in the inventory: four 2020 posts, four 190 mm cross beams, a Mean Well LRS-50, and its wiring.

## Checks

`python3 tools/check_entry.py --export library/modular-benchtop-instrument-rack`: **PASS** with SolidCraft 0.67.1 on 2026-12-20. The build rebuilds, every parameter was walked to both ends of its range and back with no failing feature and every sketch at 0 dof, and 113 frozen checks pass: every body at 3 bays, 5 bays, 5 bays with the module out, every parameter at its maximum (6 bays) and at its minimum (2 bays). `inspect.interference` finds nothing between parts.

Every volume and bounding box is worked by hand (hand.py) and matches the build.

| Part | Volume (mm³) | Box at 3 bays (mm) |
| --- | --- | --- |
| Rail (Left Rail 1, every Right Rail) | 80268.179 | Right Rail 1: x 196 to 210, y 0 to 296, z 20 to 60 |
| Duct rail (Left Rail 2 and up) | 89153.179 | Left Rail 2: x 20 to 56, y 0 to 296, z 80 to 140 |
| Tray | 198701.000 | Tray 1: x 21 to 209, y −4 to 200, z 21 to 79 |
| Power Module | 108918.960 | x 2 to 228, y 206 to 300, z 30 to 75 |
| Module Lid | 49698.300 | x 26.5 to 203.5, y 206 to 296, z 63.5 to 78 |
| Corner bracket | 4930.366 | 25 x 25 x 20 |

## Sources and assumptions

- 2020 extrusion: [MISUMI HFS5-2020, 5 series, 6 mm slot](https://cz.misumi-ec.com/vona2/detail/110302684010); slot, slot nut and screw-length rules and the corner bracket from [extrusion-corner-bracket](../extrusion-corner-bracket/).
- Mean Well LRS-50: case 99 x 82 x 30 mm, from the [LRS-50 data sheet](https://www.meanwellaustralia.com.au/sites/default/files/2025-05/MEAN%20WELL%20LRS-50%20DATA%20SHEET.pdf).
- M16 cable gland (16.3 mm hole, 19 mm hex, 34 mm long) and lock nut (22 mm hex), M3 screws, inserts and slot nuts from hardware/INVENTORY.md.
- **Assumed:** the bay pitch, rack width, tray size and every printed part's size are original; the gland nut 5 mm thick, as the inventory assumes.

## Known limits

- The trays ride on 8 mm ledges; a heavy instrument may sag the rails between the posts (276 mm span). Not load tested.
- The frame is held square only by its eight corner brackets and the rails; a tall rack (5 or 6 bays) may need a diagonal brace or a back panel.
- The Power Module has no vents. An LRS-50 at full load loses a few watts as heat in a closed box; add vent slots to the lid before running it near full load.
- Mains wiring inside the module is the builder's to do safely: earth the supply's FG terminal and fuse the lead.
- The supply's own M3 mounting holes are not used; it is located by the rib, posts and hold-downs.
- Not print tested.
