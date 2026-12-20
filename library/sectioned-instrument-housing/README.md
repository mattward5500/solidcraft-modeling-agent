# Sectioned instrument housing

**Teaches:** building a long part from joints that are each placed from the face they serve, so one length parameter can change and every joint still works. This is the proof build for the printed joinery kit. The housing prints as two sections:
- Section A's tongue slides into Section B's rebate at a [stepped lap seam](../stepped-lap-seam/);
- a round peg and a slotted peg locate the two sections ([round peg and slotted locator](../round-peg-and-slotted-locator/));
- a dovetail service panel slides out of Section B's closed end ([sliding dovetail with removable stop](../sliding-dovetail-with-removable-stop/)), held by one M3 screw through a tab.

The seam and pegs are placed from the middle (`L/2`), and the panel and its groove from the end (`L`). So changing `L` moves each joint with its own reference.

![preview](preview.png)

| Exploded | Cutaway: Section B and the panel come off along +X |
| --- | --- |
| ![exploded](exploded-preview.png) | ![cutaway](cutaway.png) |

![panel removal envelope](envelope.png)

The envelope image shows the panel's section and tab swept from seated to clear of the end, as one body (`envelope-build.json`).

Status: `validated_cad` (builds, parameter walk and 12 frozen checks pass, every volume and box worked by hand, the length test passes at 240, 300 and 400 mm). **Not printed: the fit log below is blank.**

## When to use it, and when not

**Use it** for anything longer than your printer's bed or build height: a sensor bar, a handle, a long instrument case. Split it at a stepped seam with one round and one slotted peg, and put service access in one section so you never have to split the seam to reach inside.

**Don't use it** where the seam must be watertight or carry bending load. The seam is a locating joint, not a structural one: glue it, or add screws through the lap, for that. If the part fits your printer in one piece, print it in one piece.

## Length test: what changes and what stays

The test changes `L`, then checks three things: the mating parts still align, the panel still comes out, and the outline stays intact. These are CAD checks: `inspect.interference` and `inspect.clearance`, with the screw and the panel's sweep drawn as reference bodies, run at each length. A CAD rebuild isn't proof of fit; the print is.

| Check | L 240 | L 300 | L 400 |
| --- | --- | --- | --- |
| Seated, with the screw drawn in: interference | none | none | none |
| Section B lifting off (`sep` 0.4): interference | none | none | none |
| Panel half out, screw out: interference | none | none | none |
| Panel's swept envelope against both sections | none | none | none |
| Outline: one box, 80 x 60 mm, 0 to `L` | yes | yes | yes |
| Seam at `L/2`, panel flush with the top and the end | yes | yes | yes |

The controls show the checks can fail:
- With Section B moved just 0.1 mm sideways, inside the seam's 0.2 mm gap, the round peg clashes (0.37 mm³). So the pegs, not the seam, set the alignment.
- With Section B moved 0.3 mm sideways, the seam clashes too (49.8 mm³).
- With the screw in and the panel slid 2 mm, the screw head clashes with the panel (29.4 mm³).
- With the screw out, the panel can lift 0.77 mm before its flanks bear (`dc` / sin 15 degrees). Lifted 1 mm, it clashes (36.5 mm³). With the screw in, its 0.2 mm clearance hole limits that to 0.2 mm at the end.

The two other builds are in `length-test/` (`L-240.build.json`, `L-400.build.json`, with pictures).

| L 240 | L 400 |
| --- | --- |
| ![240](length-test/L-240.png) | ![400](length-test/L-400.png) |

## Assembly direction

1. Heat-set the M3 insert in Section B's end plate, in the tab pocket.
2. Push Section B onto Section A along −X: the tongue goes into the rebate, the round peg into its hole and the other peg into its slot.
3. Slide the Service Panel in along −X from Section B's end until its tab drops into the pocket.
4. Fit the M3 x 10 through the tab into the insert.

To open the housing for service, take out the screw and slide the panel out along +X. The seam doesn't need to come apart.

## Parameters

| Name | Default | Range | Unit | Source |
| --- | --- | --- | --- | --- |
| `L` | 300 | 240 to 400 | mm | Length test runs 240, 300 and 400 |
| `sep`, `slide` | 0 | 0 to 1 | | Section B's and the panel's travel |
| `sc` | 0.2 | 0.1 to 0.4 | mm | [stepped-lap-seam](../stepped-lap-seam/); [fit-test-coupon](../fit-test-coupon/) |
| `eg` | 0.3 | 0.2 to 0.6 | mm | [stepped-lap-seam](../stepped-lap-seam/) |
| `loc_c`, `slot_c` | 0.15 | 0.1 to 0.4 | mm | [round-peg-and-slotted-locator](../round-peg-and-slotted-locator/); [fit-test-coupon](../fit-test-coupon/) |
| `dc` | 0.2 | 0.1 to 0.4 | mm | [sliding-dovetail-with-removable-stop](../sliding-dovetail-with-removable-stop/); Prusa suggests at least 0.3 for moving parts, so test |

The 80 x 60 mm section and 3 mm walls are assumed: a size for a small instrument board. At `L` 400 each section stands 200 mm tall, which fits a 220 mm build height.

## Print record and fit log

Recorded in `entry.json` under `print_record`. Fill in the printer, material and each result (slid, seated, snapped or cracked) after printing.

| Field | Value |
| --- | --- |
| Printer | not recorded yet |
| Material | PETG (proposed), 0.4 mm nozzle, 0.2 mm layers |
| Section A | Standing on its closed end, tongue and pegs up; the peg bosses' backs are 45 degrees so they print without support |
| Section B | Standing on its closed end, rebate and peg holes up; the dovetail flanks print as vertical walls and the deck bridges 32 mm over the service opening |
| Service Panel | On its top face, tab up; the flanks lean 15 degrees out |

| Variant | Result |
| --- | --- |
| Seam: tongue into rebate at `sc` 0.2 | untested, awaiting print |
| Round peg into its hole at `loc_c` 0.15 | untested, awaiting print |
| Slotted peg into its slot at `slot_c` 0.15 | untested, awaiting print |
| Panel slides in and out at `dc` 0.2 | untested, awaiting print |
| Screw in: panel held | untested, awaiting print |
| L 240 build: all of the above | untested, awaiting print |
| L 400 build: all of the above | untested, awaiting print |

## Hardware

| Part | Qty | Role |
| --- | --- | --- |
| `m3x10-socket-head-screw` | 1 | Holds the panel's tab |
| `m3x5.7-heat-set-insert` | 1 | In Section B's end plate |

M3 because the screw only stops the panel sliding along X; the dovetail takes every other load. The counterbore keeps the head 0.5 mm inside the end face, and the screw reaches 5.2 mm into the insert.

## Checks

`python3 tools/check_entry.py --export library/sectioned-instrument-housing` must pass with SolidCraft 0.67.1. It rebuilds the model, walks every parameter to both ends of its range and back, and runs 12 frozen checks: all three parts at the defaults, at 240 mm with Section B off and the panel half out, at 400 mm with every gap at its maximum, and at 260 mm with every gap at its minimum. Every volume and box is worked by hand in hand.py and matches the build.

| Part | Volume (mm³) | Box (mm) |
| --- | --- | --- |
| Section A | 191145.007 | x 0 to 163.7, y −40 to 40, z 0 to 60 |
| Section B | 189629.445 | x 150 to 300, y −40 to 40, z 0 to 60 |
| Service Panel | 17275.258 | x 200 to 300, y −20.9 to 20.9, z 44 to 60 |

The print faces are marked with Section B and the panel moved so Section B's end sits at x = 0, then moved back. So the marked points stay on the right faces at any length.

## Saved files

- `sectioned-instrument-housing.json` and `build.json`: the native model and its build script.
- `sectioned-instrument-housing.3mf`: print-ready, made by `check_entry --export` and shipped in the release zip.
- `exploded-build.json`, `cutaway-build.json`, `envelope-build.json`: the exploded view, the cutaway with the arrow along the assembly direction, and the panel's removal envelope.
- `length-test/`: the 240 mm and 400 mm builds and their pictures.
- `hand.py`: the hand calculation the checks are compared against.

## Sources

- [Prusa Knowledge Base, Modeling with 3D printing in mind](https://help.prusa3d.com/article/modeling-with-3d-printing-in-mind_164135): there's no universal clearance, so start movable parts at 0.3 mm or more and test. Overhangs between 45 and 60 degrees print cleanly, depending on the nozzle and settings.
- Joints from [round-peg-and-slotted-locator](../round-peg-and-slotted-locator/), [stepped-lap-seam](../stepped-lap-seam/) and [sliding-dovetail-with-removable-stop](../sliding-dovetail-with-removable-stop/); clearances from [fit-test-coupon](../fit-test-coupon/); the screw and insert from hardware/INVENTORY.md.
