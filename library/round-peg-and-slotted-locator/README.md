# Round peg and slotted locator

**Teaches:** locating two printed parts exactly once. Part A has two round pegs. Part B has a round hole for the first peg, which sets its position in X and Y, and a slot for the second, which only stops it turning. Two round holes would fix the position twice, so any printed error in the pegs' spacing would make them bind. The slot runs along the line between the pegs and lets the second peg sit up to `slot_ext` (1 mm) either side of its nominal place.

![preview](preview.png)

| Exploded | Cutaway: Part B comes off along +Z |
| --- | --- |
| ![exploded](exploded-preview.png) | ![cutaway](cutaway.png) |

Status: `validated_cad` (builds, parameter walk and 8 frozen checks pass, every volume and box worked by hand, fit checked across the slot's range). **Not printed: the fit log below is blank.**

## When to use it, and when not

**Use it** wherever two printed parts must line up at a seam and come apart again: a housing split because it's too big for the bed, a lid, a sensor mount that has to go back in the same place. It's also the right pattern for any two-pin location, printed or not.

**Don't use it** to hold the parts together. It only locates, so add screws, a clip or glue. If the parts must not come apart, a bonded joint with registration does both jobs. If they're likely to be put together the wrong way round, use a keyed peg: two pegs on the same line are symmetric, so the part can go on turned 180 degrees.

## Assembly direction

Part B goes straight down onto Part A along +Z. The pegs' 0.6 mm lead-ins find the hole and slot. The seam faces meet before the pegs bottom out, because the hole and slot are 0.5 mm deeper than the pegs.

## Parameters

| Name | Default | Range | Unit | Source |
| --- | --- | --- | --- | --- |
| `pitch` | 40 | 20 to 40 | mm | Proposed |
| `pitch_err` | 0 | −0.5 to 0.5 | mm | A stand-in for printed spacing error; the fit was checked to ±1 mm at the default slot |
| `sep` | 0 | 0 to 1 | | Part B lifted along +Z |
| `peg_d`, `peg_l` | 6, 6 | 4 to 10 | mm | Proposed |
| `loc_c`, `slot_c` | 0.15 | 0.1 to 0.4 | mm | Start from [fit-test-coupon](../fit-test-coupon/) |
| `slot_ext` | 1 | 0.5 to 2 | mm | Covers 1 mm of spacing error over 40 mm |

The parameters are written for one printer. Per Prusa's guidance, there is no universal clearance. Print [fit-test-coupon](../fit-test-coupon/), or the variants in the fit log, before trusting `loc_c`.

## Fit check in CAD

With Part B seated, `inspect.interference` finds nothing with the second peg anywhere from −1 to +1 mm off its place, and nothing as Part B lifts off (sep 0.25, 0.5 and 1 with the peg 1 mm off). The control case, a peg 1.2 mm off, is past the slot's reach and clashes (3.2 mm³). A CAD check isn't proof of fit; the print is.

## Print record and fit log

Recorded in `entry.json` under `print_record`. Fill in the printer, material and each result (slid, seated, snapped or cracked) after printing.

| Field | Value |
| --- | --- |
| Printer | not recorded yet |
| Material | PETG (proposed), 0.4 mm nozzle, 0.2 mm layers |
| Part A orientation | On its bottom face, pegs standing up so they print round |
| Part B orientation | On its seam face, so the hole and slot print as vertical holes; use elephant foot compensation or a 0.3 mm chamfer at their mouths |

| Variant | Result |
| --- | --- |
| `loc_c` 0.10 | untested, awaiting print |
| `loc_c` 0.15 (default) | untested, awaiting print |
| `loc_c` 0.25 | untested, awaiting print |
| Slot with `pitch_err` +1 mm | untested, awaiting print |
| Slot with `pitch_err` −1 mm | untested, awaiting print |

## Checks

`python3 tools/check_entry.py --export library/round-peg-and-slotted-locator` must pass with SolidCraft 0.67.1. It rebuilds the model and walks every parameter to both ends of its range and back. It also runs 8 frozen checks: both parts at the defaults, with the peg 1 mm off and Part B half lifted, and with every parameter at its maximum and at its minimum. Every volume and box is worked by hand in hand.py and matches the build.

| Part | Volume (mm³) | Box (mm) |
| --- | --- | --- |
| Part A | 14732.959 | x −30 to 30, y −10 to 10, z −12 to 6 |
| Part B | 13933.876 | x −30 to 30, y −10 to 10, z 0 to 12 |

## Saved files

- `round-peg-and-slotted-locator.json` and `build.json`: the native model and its build script.
- `round-peg-and-slotted-locator.3mf`: print-ready, made by `check_entry --export` and shipped in the release zip.
- `exploded-build.json`, `cutaway-build.json`: the exploded view, and the cutaway with Part B partway off and an arrow along its assembly direction.

## Sources

- [Prusa Knowledge Base, Modeling with 3D printing in mind](https://help.prusa3d.com/article/modeling-with-3d-printing-in-mind_164135): there's no universal clearance, because it depends on size, orientation, geometry, calibration, settings and material. Start movable parts at 0.3 mm or more, and make test prints before calling a fit final.
- Clearances from [fit-test-coupon](../fit-test-coupon/).
