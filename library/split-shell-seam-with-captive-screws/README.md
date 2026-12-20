# Split-shell seam with captive screws

**Teaches:** closing a split shell with the internals already in, and giving each job at the seam its own feature. Built on [screw-and-insert-bosses](../screw-and-insert-bosses/): the same M3 insert boss, clearance hole and counterbore.
- The **lip**, 1.4 x 4 mm inside the Base Shell's wall, locates the Top Shell to 0.2 mm each side before any screw reaches its insert. The screws only clamp.
- The **head seat** is worked out from the seam: `z_hs = seam_z + 16 mm − reach`. Move the seam and the counterbore gets deeper or shallower, but the same M3 x 16 still reaches 5 mm into the same insert.
- A printed **captive washer**, with a 2.5 mm bore under the M3 thread, is threaded onto each screw's tip from the seam side. It sits in a pocket 0.6 mm taller than it (more than the 0.5 mm thread pitch), so it never fights the insert's thread. Undone, each screw stays threaded through its washer, and the Top Shell lifts off with all four.
- **Driver access with the internals in:** a 2.5 mm hex blade reaches every seam screw down its counterbore, and a 2 mm blade reaches every Raspberry Pi screw from above the open Base Shell. Neither path crosses the board, its parts or a boss.

![preview](preview.png)

| Exploded | Cutaway on the front screws: the Top Shell going on along −Z, screws backed off and held by their washers |
| --- | --- |
| ![exploded](exploded-preview.png) | ![cutaway](cutaway.png) |

| Before: seam at 30 mm | After: seam at 40 mm |
| --- | --- |
| ![before](seam-test/before.png) | ![after](seam-test/after.png) |

The seam-test pictures are cut through the board's screws and have the Raspberry Pi 4, its parts envelope and its screws drawn in. These are context bodies, not parts of this entry.

Status: `validated_cad` (builds, parameter walk and 29 frozen checks pass, every volume and box worked by hand in hand.py, fit checked in 21 cases with the internals in). **Not printed: the fit log below is blank.**

## When to use it, and when not

**Use it** for a box you'll open for service, with a board or other parts already fixed inside: a controller case, an instrument housing, a battery box. Captive screws suit a shell opened at a bench or in the field, where a dropped screw is lost inside the product or on the floor.

**Don't use it** where the shell is never opened: a bonded seam or plain screws into printed pilots are less work. Don't use it either where the screws must come out often for other reasons: each removal recuts the washer's thread, which wears out. A box too tall for a 16 mm screw needs a longer screw, or the bosses moved closer to the roof. And this seam isn't sealed: add a gasket groove if water matters.

## Assembly direction

The Top Shell goes down onto the Base Shell along −Z, its inside wall sliding over the lip. Each screw goes down its counterbore along −Z into the insert under it. To open: undo the four screws until each turns freely (about 11 turns), then lift the Top Shell straight up. Its screws come with it.

## Subassemblies

| Subassembly | Parts | Interface |
| --- | --- | --- |
| `base` | Base Shell, four M3 inserts, four M2.5 inserts | Inserts melted in from above; the Raspberry Pi 4 screws to the standoffs |
| `top` | Top Shell, four captive washers, four M3 x 16 screws | One unit once built: the washers hold the screws in the Top Shell |

## Parts

| Part | Body | Process | Notes |
| --- | --- | --- | --- |
| Base Shell | `Base Shell` | PETG, printed | 122 x 74 mm, 3 mm wall, 2.5 mm floor, open at the seam; the lip rises 4 mm above it; four 9 mm seam bosses from the floor to the seam; four 7.2 x 6 mm board standoffs on the Pi 4's hole pattern |
| Top Shell | `Top Shell` | PETG, printed | 2.8 mm wall (the lip's 0.2 mm gap taken from it), 2.5 mm roof, four 9 mm bosses from the roof to the seam; each has a 6.1 mm counterbore down to the head seat, a 3.4 mm clearance hole and a 6.6 x 2.1 mm washer pocket at the seam |
| Captive washers | four | PETG, printed | 6 mm across, 1.5 mm thick (three thread pitches), 2.5 mm bore |
| M3 x 16 screws, inserts | see Hardware | bought | |

## Location and retention (kept separate)

| Joint | Located by | Held by |
| --- | --- | --- |
| Top Shell on the Base Shell | The lip, 0.2 mm each side (`lip_c`); the walls meet at the seam | Four M3 x 16 into M3 x 5.7 inserts, 5 mm of thread engaged |
| Screws in the Top Shell | Their 3.4 mm clearance holes and the counterbores | Gravity when closed; the captive washers when undone |
| Raspberry Pi 4 | Its four 2.7 mm holes over the standoffs | Four M2.5 x 6 into M2.5 x 4 inserts |

Screws are sized to each joint: M3 closes the shell, and M2.5 holds the board, whose 2.7 mm holes are made for it. `lip_c` stays at 0.2 mm or less, so the lip and not the screws sets the position: the 3.4 mm hole leaves each screw 0.2 mm each side.

## Seam test: what moves and what stays

`seam_z` 30 before, 40 after.

**Moves:** the seam plane and the lip, 10 mm up. The Base Shell's walls and seam bosses grow 10 mm, and the Top Shell's walls and bosses shrink 10 mm. The inserts, washers and screws rise 10 mm with the seam. Each counterbore gets 10 mm shallower (15 mm deep before, 5 mm after), because the head seat follows the seam.

**Stays the same:** the box's outside (122 x 74 x 56 mm); the bosses' X and Y; the screw (M3 x 16), its reach into the insert (5 mm, tip 1.2 mm above the hole's bottom) and the insert, washer and pocket; the lip's section and gap; the board standoffs and the board, which don't move. Frozen checks hold the screw, insert and washer volumes at 30, 40, 24 and 41 mm.

**Checked with the internals in** (`inspect.interference`, nothing unintended in any case):
- Seam at 24, 30, 40 and 41 mm: closed, with the board, parts envelope and board screws drawn in. A 2.89 mm cylinder (a 2.5 mm hex blade across its corners) stands on every seam screw's head and runs 30 mm past the top face without touching anything. As a control, a 6.2 mm tool in one counterbore hits the Top Shell at every seam height (1 to 17 mm³), so the check sees the bore.
- Board screws, seam at 24, 30 and 41 mm, Top Shell lifted off: a 2.31 mm cylinder (a 2 mm hex blade) over every board screw, up to 10 mm above the lip, touches nothing. The parts envelope is kept 3 mm off the screws, as the board's 6 mm pads are.
- Captive screws, at `sep` 0.1, 0.25, 0.5 and 1, and at seam 40 with `sep` 1: each screw still overlaps its washer's bore (3.24 mm³ while backing off, 1.75 mm³ once out of the insert). Out of the insert, each screw's tip stands 0.5 mm above it and still 1 mm, two thread pitches, inside its washer. Keep turning, two to four more turns, and it comes out of the washer: that's how to change a screw.
- Seam alignment: the Top Shell shifted 0.15 mm sideways clears the lip; shifted 0.25 mm, it hits the lip (13.6 mm³). So the lip holds it to `lip_c`.
- `lip_c` 0.1, and `lip_c` 0.3 with the seam at 41 mm: nothing touches.

A CAD check isn't proof of fit; the print is.

## Parameters

| Name | Default | Range | Unit | Source |
| --- | --- | --- | --- | --- |
| `seam_z` | 30 | 24 to 41 | mm | Proposed; at 41 the head is still 1 mm under the top face |
| `sep` | 0 | 0 to 1 | | Screws back off (0 to 0.25), then the Top Shell lifts 24 mm with them |
| `lip_c` | 0.2 | 0.1 to 0.3 | mm | Start from [fit-test-coupon](../fit-test-coupon/); above 0.2 the screws set the position |
| `reach` | 5 | 4.5 to 5.5 | mm | 1.5 d at least ([Fastener sizes](../../docs/modeling-standards.md#fastener-sizes)), capped by the 5.7 mm insert |
| `wfloat` | 0.6 | 0.5 to 1 | mm | At least one M3 pitch |
| `washer_id` | 2.5 | 2.3 to 2.7 | mm | Proposed, as screw-and-insert-bosses' printed pilot; tune with a test print |

Derived: `bx`, `by` (bosses 1 mm inside the lip), `ihd = max(5.7 + 0.5, reach + 0.5)` (insert hole depth), `pocket_h = 1.5 + wfloat`, `z_hs = seam_z + 16 − reach` (head seat), `back = reach + 0.5` (how far each screw backs off).

## Print orientation

- **Base Shell:** on its floor, lip up.
- **Top Shell:** on its top face, roof down. The counterbores open on the bed and the washer pockets face up. The 1.35 mm ledge at each head seat is a small bridge.
- **Captive washers:** flat, all four at once. Print them slowly, so the bore comes out round.

## Assembly order

1. Heat-set the four M3 inserts into the Base Shell's seam bosses, flush with the seam, and the four M2.5 inserts into the standoffs.
2. Screw the Raspberry Pi 4 to the standoffs with four M2.5 x 6, using a 2 mm hex key from above. Plug in its cables.
3. Drop an M3 x 16 into each of the Top Shell's counterbores from the top. Turn the Top Shell over, and thread a captive washer onto each screw's tip until the washer is in its pocket (about 3 turns). The screws now stay put.
4. Lower the Top Shell straight onto the Base Shell, over the lip, with cables tucked inside the lip.
5. Tighten the four screws through the counterbores with a 2.5 mm hex key, or a hex screwdriver whose blade is under 6.1 mm across. Each goes about 10 turns, and the washers stay in their pockets.

To open, undo the screws until they turn freely, and lift the Top Shell off.

## Hardware

| Part | Qty | Role |
| --- | --- | --- |
| `m3x16-socket-head-screw` | 4 | Close the seam |
| `m3x5.7-heat-set-insert` | 4 | Seam bosses, flush at the seam |
| `m2.5x6-socket-head-screw` | 4 | Raspberry Pi 4 to its standoffs |
| `m2.5x4-heat-set-insert` | 4 | Board standoffs |

Plus a Raspberry Pi 4 Model B (not part of this entry).

## Print record and fit log

Recorded in `entry.json` under `print_record`. Fill in the printer, material and each result (slid, seated, snapped or cracked) after printing.

| Field | Value |
| --- | --- |
| Printer | not recorded yet |
| Material | PETG (proposed), 0.4 mm nozzle, 0.2 mm layers |
| Base Shell orientation | On its floor, lip up |
| Top Shell orientation | On its top face (roof down) |
| Washer orientation | Flat |

| Variant | Result |
| --- | --- |
| `lip_c` 0.1 | untested, awaiting print |
| `lip_c` 0.2 (default) | untested, awaiting print |
| `lip_c` 0.3 | untested, awaiting print |
| `washer_id` 2.3 | untested, awaiting print |
| `washer_id` 2.5 (default) | untested, awaiting print |
| `washer_id` 2.7 | untested, awaiting print |
| Screw undone stays in the Top Shell | untested, awaiting print |
| Screw comes out of its washer when turned on purpose | untested, awaiting print |
| M3 inserts hold when tightened | untested, awaiting print |
| Raspberry Pi 4 screws driven with the board in | untested, awaiting print |

## Checks

`python3 tools/check_entry.py --export library/split-shell-seam-with-captive-screws` passes with SolidCraft 0.67.1. It rebuilds the model, walks every parameter to both ends of its range and back, and runs 29 frozen checks: every body at the defaults, at seam 40, 24 and 41 mm, backed off (`sep` 0.25), lifted (`sep` 1), and with `lip_c`, `reach`, `wfloat` and `washer_id` changed. `inspect.interference` finds nothing unintended. The intended overlaps are declared: inserts in their holes, and each screw through its washer.

| Part | Volume (mm³) | Box, seam at 30 mm (mm) |
| --- | --- | --- |
| Base Shell | 63863.859 (77808.549 at seam 40) | x −61 to 61, y −37 to 37, z 0 to 34 |
| Top Shell | 51242.582 (39204.478 at seam 40) | x −61 to 61, y −37 to 37, z 30 to 56 |
| M3 Insert (each) | 54.438 | front left: x −53.4 to −48.8, y −29.4 to −24.8, z 24.3 to 30 |
| M2.5 Insert (each) | 46.841 | rear right: x 16.7 to 21.3, y 22.2 to 26.8, z 4.5 to 8.5 |
| Captive Washer (each) | 35.048 | front right: x 48.1 to 54.1, y −30.1 to −24.1, z 30 to 31.5 |
| M3 Screw (each) | 176.589 (SolidCraft's ISO 4762 part) | front left: z 25 to 44 (tip 5 mm into the insert) |

## Saved files

- `split-shell-seam-with-captive-screws.json` and `build.json`: the native model and its build script, made by `generate.py`. `hand.py` works out every frozen check by hand.
- `split-shell-seam-with-captive-screws.3mf`: print-ready, made by `check_entry --export` and shipped in the release zip.
- `exploded-build.json`: the Top Shell lifted with its washers below and screws above, and the inserts lifted out.
- `cutaway-build.json`: the joint at `sep` 0.55 with arrows along the assembly direction. The picture is `solidcraft-cli snapshot cutaway-build.json --view front --section '{"plane":{"origin":[0,-27.1,0],"normal":[0,-1,0]}}'`, cut on the front screws' axes.
- `subassemblies/`: `base` and `top` as build scripts, each with the full parameter set.
- `seam-test/`: before (seam 30) and after (seam 40), with the internals drawn in and `inspect.interference` at the end.

## Sources

- [Prusa Knowledge Base, Modeling with 3D printing in mind](https://help.prusa3d.com/article/modeling-with-3d-printing-in-mind_164135): there's no universal clearance, so make test prints before calling a fit final. Start movable parts at 0.3 mm or more.
- Insert boss, counterbore and clearance hole from [screw-and-insert-bosses](../screw-and-insert-bosses/) (CNC Kitchen M3 Standard table; ISO 4762 head; ISO 273 3.4 mm). M2.5 insert from the [CNC Kitchen M2.5 Standard table](https://3djake.com/cnc-kitchen/threaded-inserts-m25-standard). Screws from [hardware/INVENTORY.md](../../hardware/INVENTORY.md).
- Raspberry Pi 4 Model B [mechanical drawing RP-008343-DS-1](https://datasheets.raspberrypi.com/rpi4/raspberry-pi-4-mechanical-drawing.pdf): board 85 x 56 mm, 2.7 mm holes 3.5 mm in at 58 x 49 mm, 6 mm pads round the holes, tallest connector 16 mm above the board (as [electronics-enclosure](../electronics-enclosure/)).
- **Assumed:** the board is 1.4 mm thick; the parts envelope runs 3 mm past every edge for connector overhang (the real overhangs are in electronics-enclosure); the captive washer's size and bore; the hex blades' sizes across corners, from the 2.5 and 2 mm sockets.

## Known limits

- The seam bosses stand free of the walls, to clear the lip. At a high seam they are 38 mm tall columns; add ribs to the walls below the seam if the shell will be dropped.
- The washer's thread is cut by the screw in plastic. It holds the screw, not a load, and wears each time a screw is taken out of it.
- The walls and the bosses both meet at the seam. If the print leaves the bosses proud, the walls won't close; check the seam with a light behind it on the first print.
- No port openings, vents or gasket: this entry is about the seam. Take those from electronics-enclosure.
- Not printed.
