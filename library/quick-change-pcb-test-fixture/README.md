# Quick-change PCB test fixture

**Teaches:** aligning electrical contacts across removable assemblies. The base, the clamp and the probes' heights never change when a board changes: everything that depends on the board (the pocket size and depth, where the probes sit) is in two swappable parts with fixed outsides, a **board nest** and a **probe plate**, driven by the same pad parameters as the board's pads. The probe plate rests on stop pads whose height is derived from the probe's free tip and the chosen compression, so a thicker or thinner board never changes how hard the probes press.

![preview](preview.png)

![exploded](exploded-preview.png)

Status: `validated_cad` (builds, the parameter walk and 28 frozen checks pass, the before/after swap test and the assembly-path test pass). Not printed yet. Physical contact, probe retention and wear are untested.

The mechanism follows the idea in Adafruit's [How to Build a Testing Fixture](https://learn.adafruit.com/how-to-build-a-testing-fixture/solder-pogo-pins) (pogo pins pushed into holes of a jig board, standoffs, the board under test screwed down). Nothing is copied from it: the geometry here is modelled from scratch from the probe's listing dimensions.

## Subassemblies

Each one is saved as its own editable design in `subassemblies/` (`<name>.json`), with the script that builds it (`<name>.build.json`). Every script carries the full parameter set.

| Subassembly | Parts | Role | Swaps with the board? |
| --- | --- | --- | --- |
| `base-and-clamp` | Base, Clamp, four M3 x 10 screws | The fixed datum: nest pocket, two pegs, four stop pads with inserts; the clamp frame | No. Never changes with the board |
| `board-nest` | Nest, Ref Board, Ref Pad A to D | A block that drops into the base pocket; its own pocket takes the board | Yes: pocket size, depth and the board's pads |
| `probe-plate` | Probe Plate, Ref Probe A to D | A plate on the pegs; four holes put the probes over the pads | Yes: the four probe positions |

## Parts

| Part | Body | Process | Notes |
| --- | --- | --- | --- |
| Base | `Base` | PETG, printed | 92 x 72 x 8 plate, pocket 50.4 x 40.4 x 4 for the nest, two thumb notches, two 4 mm pegs, four 8 mm stop pads with 4 mm insert holes |
| Nest | `Nest` | printed | 50 x 40 x 5, same outside for every board; board pocket (board plus `board_clear` per side) of depth `pcb_t`, so the board's face is flush with the nest's top, 1 mm above the base |
| Probe plate | `Probe Plate` | printed | 86 x 66 x 5, rests on the stop pads; four 1.05 mm probe holes, two 4.4 mm peg holes, four 3.4 mm screw holes |
| Clamp | `Clamp` | printed | 86 x 66 x 4.5 frame, 52 x 42 window over the probes' tails, four counterbored screw holes |
| Spring probes (P75-B1) | `Ref Probe A` to `D` | bought | Reference bodies at the working compression; 1 mm barrel, 0.7 mm head. Not printed |
| Board under test and pads | `Ref Board`, `Ref Pad A` to `D` | bought / reference | Reference only |

## Alignment and retention (kept separate)

| Joint | Aligned by | Held by |
| --- | --- | --- |
| Nest in the base | The pocket walls, `nest_clear` per side, and the pocket floor | Gravity and the plate above it; two thumb notches lift it out |
| Board in the nest | The nest pocket, `board_clear` per side; the board is centred in it | The probes' spring force presses it onto the pocket floor |
| Probe plate on the base | Two 4 mm pegs in 4.4 mm holes (`peg_clear` per side), resting on four stop pads | Four M3 x 10 screws, through the clamp and the plate into inserts in the stop pads |
| Probes in the plate | 1.05 mm holes (`probe_clear` over the barrel) | Friction and the probes' solder wires (bench test) |

## Shared parameters

The board's pads and the probes use the same eight parameters (`pad_a_x` to `pad_d_y`, from the board's centre), so a probe's X, Y is its pad's X, Y by construction. The board is centred in its pocket and the nest is centred in the base, so the board's centre is the world origin. `z_pad` (the pad tops) is derived from `nest_up` and `cu_t`; the plate's underside is `z_stop = z_pad - c_nom + tip_out`, where `tip_out = b_below + head_free` is how far a free plunger sticks out below the plate. The stop pads, pegs, clamp and screw seats are all measured from `z_stop`.

Position error budget (a derived parameter, `pos_err`): a probe can sit off its pad's centre by the nest in the pocket (`nest_clear`), the board in the nest (`board_clear`), the plate on the pegs (`peg_clear`) and the probe in its hole (`probe_clear`/2). It lands on the pad when `pad_d/2 - head_d/2 - pos_err >= 0`. At the defaults: 1.25 - 0.35 - 0.725 = 0.175 mm.

Travel budget: the probe's compression `c_nom` (1.5 mm of its derived 3 mm stroke) must stay between `c_lo + pcb_tol` (0.65 mm) and `stroke - 0.5 mm - pcb_tol` (2.35 mm) so the board's thickness tolerance cannot bottom the probe out or lose contact.

## Parameters

Fixed layout constants and derived values are parameters in the build too, each with its source in its comment.

| Name | Default | Range | Unit | Drives | Source |
| --- | --- | --- | --- | --- | --- |
| `board_l` | 40 | 30 to 44 | mm | Board length (X). | Proposed board A: a generic 40 x 28 x 1.6 mm module |
| `board_w` | 28 | 20 to 32 | mm | Board width (Y). | Proposed board A |
| `pcb_t` | 1.6 | 0.8 to 2.4 | mm | Board thickness. | Proposed: 1.6 mm is the common FR-4 thickness |
| `pad_a_x` | -13 | -13 to -3 | mm | Pad A X from the board's centre, which is also probe A's X. | Proposed pad pattern |
| `pad_a_y` | 8 | 3 to 8 | mm | Pad A Y from the board's centre, also probe A's Y. | Proposed pad pattern |
| `pad_b_x` | 13 | 3 to 13 | mm | Pad B X from the board's centre, which is also probe B's X. | Proposed pad pattern |
| `pad_b_y` | 8 | 3 to 8 | mm | Pad B Y from the board's centre, also probe B's Y. | Proposed pad pattern |
| `pad_c_x` | -13 | -13 to -3 | mm | Pad C X from the board's centre, which is also probe C's X. | Proposed pad pattern |
| `pad_c_y` | -8 | -8 to -3 | mm | Pad C Y from the board's centre, also probe C's Y. | Proposed pad pattern |
| `pad_d_x` | 13 | 3 to 13 | mm | Pad D X from the board's centre, which is also probe D's X. | Proposed pad pattern |
| `pad_d_y` | -8 | -8 to -3 | mm | Pad D Y from the board's centre, also probe D's Y. | Proposed pad pattern |
| `pad_d` | 2.5 | 2 to 4 | mm | Test pad diameter. | Proposed; sized from the error budget |
| `c_nom` | 1.5 | 0.8 to 2.2 | mm | Probe compression at the pads. | Proposed: the middle of the 3 mm stroke |
| `pcb_tol` | 0.15 | 0 to 0.3 | mm | Board thickness tolerance. | Assumed: typical FR-4 +-10 percent |
| `b_below` | 1 | 0.5 to 2 | mm | Barrel end below the plate's underside. | Proposed default |
| `nest_clear` | 0.2 | 0.1 to 0.4 | mm | Clearance per side, nest in the base pocket. Take it from the fit-test-coupon. | Set from fit-test-coupon |
| `board_clear` | 0.3 | 0.15 to 0.6 | mm | Clearance per side, board in the nest pocket. | Proposed default |
| `peg_clear` | 0.2 | 0.1 to 0.4 | mm | Clearance per side, peg in the probe plate's hole. Take it from the fit-test-coupon. | Set from fit-test-coupon |
| `probe_clear` | 0.05 | 0 to 0.15 | mm | Probe hole diameter over the barrel. | Set from fit-test-coupon |

## Print orientation and splits

- **Base:** on its underside. The stop pads and pegs stand up; the insert holes open upward.
- **Nest:** on its underside, pocket up.
- **Probe plate:** flat on its underside. The 1.05 mm holes are vertical: print them at a fine layer height and ream or test-fit a probe first (`probe_clear`).
- **Clamp:** flat on its underside. The counterbores open upward.
- **Splits:** the nest and the probe plate are separate from the base and from each other so a second board only needs a second nest and plate. Everything else stays as printed.

## Assembly sequence

1. Heat-set an M3 insert into each stop pad.
2. Lower the nest into the base pocket (a second board: a second nest).
3. Put the board in the nest pocket, face up.
4. Fit the probes in the probe plate from above and solder their wires (barrel ends stand above the plate).
5. Lower the probe plate onto the two pegs until it sits on the stop pads: the probes land on the pads.
6. Lay the clamp on the plate and fit four M3 x 10.

To swap the board: remove the screws, the clamp and the plate (straight up off the pegs), lift the nest by its thumb notches, then reverse the steps with the second nest and plate.

## Hardware

| Part (inventory id) | Qty | Role | Dimensions used | How it is modelled here |
| --- | --- | --- | --- | --- |
| `m3x5.7-heat-set-insert` | 4 | One in each stop pad | 4 mm hole, 5.7 mm long | 4 mm x 6.5 mm hole, no insert body |
| `m3x10-socket-head-screw` | 4 | Clamp to stop pads | 5.5 x 3 mm head, 10 mm | `parts.insert`, seated in each counterbore; 4.0 mm of thread engage the insert |
| `p75-b1-pogo-pin` | 4 | Spring probes | 1 mm barrel, 0.7 mm head, 16 mm free, 13 mm compressed | Reference bodies; barrel length 12.5 mm is an assumption |

Supplier CAD for the inventory parts is not in this repo (see [hardware/INVENTORY.md](../../hardware/INVENTORY.md)).

## Sources and assumptions

- Cited: Adafruit product 2430 (P75-B1 pogo pin): 1.0 mm body, 0.7 mm head, 16 mm long, 13 mm compressed. The 3 mm stroke is derived from those two lengths; the page does not state it.
- Assumed: the probe barrel's length (12.5 mm, so the free plunger is 3.5 mm), copper height 0.035 mm, board sizes and pad positions (proposals), single-sided boards, every clearance other than those from [fit-test-coupon](../fit-test-coupon/).
- Unconfirmed until a bench test: contact force at 1.5 mm compression, probe retention in the printed hole, plate wear, contact resistance.

## Checks

`python3 tools/check_entry.py --export library/quick-change-pcb-test-fixture`: **PASS** with SolidCraft 0.67.1 on 2026-12-19. The build rebuilds, all 19 user parameters were walked to both ends of their ranges and back with no failing feature and every sketch at 0 dof, and 28 frozen checks pass (the base, clamp, nest, probe plate, one probe, the board and one pad, at the defaults, for board B, with 2.2 mm compression and with the loosest fits). `inspect.interference` finds nothing between any bodies, screws included. Expected values are worked out by hand: blocks less pockets, holes and notches plus pads and pegs, with the plate and stop height derived from `z_stop = 1.035 - c_nom + 4.5`.

**Before and after, the second nest** (`parameter_test.py`, results in `parameter-test-results.json`): board A (40 x 28 x 1.6 mm) against board B (30 x 20 x 1.0 mm, pad D moved), board C (44 x 32 x 2.4 mm, pads scattered) and four more cases. In every case the base and clamp keep their volume and bounding box, the nest and plate keep their outsides and the plate its volume; every probe's X, Y equals its pad's (measured from the bodies) and its hole's centre to 0.001 mm, and its tip is on the pad's face.

| Check | Expected | Measured | Result |
| --- | --- | --- | --- |
| Compression, boards A, B, C and the fit cases | 1.5 mm, inside 0.65 to 2.35 mm | 1.5 mm | PASS |
| Compression at `c_nom` 0.8 and 2.2 mm | 0.8 and 2.2 mm, inside the band | 0.8 and 2.2 mm | PASS |
| Pad margin, defaults | 1.25 - 0.35 - 0.725 = 0.175 mm | 0.175 mm | PASS |
| Pad margin, loosest fits with 4 mm pads | 2.0 - 0.35 - 1.475 = 0.175 mm | 0.175 mm | PASS |
| Pad margin, tightest fits with 2 mm pads | 1.0 - 0.35 - 0.35 = 0.3 mm | 0.3 mm | PASS |
| Probe holes: web to other holes and the plate edge | at least 1 mm | 10.85 mm at the least | PASS |
| Base, clamp: volume and bounding box, boards A, B and C | unchanged | unchanged | PASS |
| Interference, every case | none | none | PASS |

**Assembly paths** (`assembly_path_test.py`, results in `assembly-path-results.json`): the parts are moved in 10 mm steps with `inspect.interference` at every step.

| Path | Result |
| --- | --- |
| Clamp and screws straight up 60 mm | no interference at any step |
| Probe plate and probes straight up 60 mm off the pegs (clamp off) | no interference at any step |
| Nest and board straight up 60 mm out of the pocket (clamp and plate off) | no interference at any step |
| Board B nest lowered 60 mm into the pocket | no interference at any step |
| Board B plate lowered 60 mm onto the pegs (clamp off) | no interference at any step |

Open the `Base`, `Nest`, `Probe Plate` and `Clamp` bodies in a slicer: each has its print face set.

## Print test

Not printed yet. When printed: printer, material, nozzle, layer height, orientation, the `nest_clear` and `peg_clear` from a fit-test coupon, the probe retention (pull test), and the measured contact of each probe on a real board. Bench tests still needed: contact force at 1.5 mm, probe wear, contact resistance, and whether a board repeatably lands inside the `pad_d` budget.

## Known limits

- CAD only. No claim is made about contact force, contact resistance, probe retention, plate wear or the plate's stiffness under four spring forces.
- The probe barrel length (12.5 mm) is an assumption; if the real barrel is longer or shorter, `barrel_len` changes the free tip and the stop height follows.
- Boards must be single sided: there is no relief under the board. A board with bottom-side parts needs a pocket floor cut away, which this entry does not model.
- The probe count (four) is fixed in the build; a board with more pads needs more probe holes and bodies added.
- Pad positions are limited to their own quadrant (3 mm or more from the centre lines) so the pads stay apart; the board's size range is 30 x 20 to 44 x 32 mm and 0.8 to 2.4 mm thick.
- The nest's two thumb notches lift it out only when the plate and clamp are off. The nest is not retained by anything but gravity and the plate, so do not tilt the fixture while a board is in it.
