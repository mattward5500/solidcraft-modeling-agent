# Stepped lap seam

**Teaches:** splitting a housing that's too long for the bed without a visible step. Half of Section A's wall carries on past the seam as an inner lip (the tongue). Section B's wall is thinned on the inside (the rebate) to take it. Each is half the wall less half the gap, so they overlap by `lap` with `sc` between them, and from outside the seam is only a line.

The outer size (60 x 40 mm) is set on its own, and the wall thickness `t` is measured inwards from it. So changing `t` moves only the inside faces, the tongue and the rebate, and the exterior profile never changes.

![preview](preview.png)

| Exploded | Cutaway: Section B slides on along −X |
| --- | --- |
| ![exploded](exploded-preview.png) | ![cutaway](cutaway.png) |

Status: `validated_cad` (builds, parameter walk and 8 frozen checks pass, every volume and box worked by hand, fit checked at three wall thicknesses). **Not printed: the fit log below is blank.**

## When to use it, and when not

**Use it** where a shell must be printed in sections and still look like one part: a long instrument housing, a handle, a speaker cabinet. The overlap also stops light and dust at the seam, and gives glue a wide face.

**Don't use it** on its own. The lap aligns the sections across the wall but not along the seam's face, so add pegs ([round-peg-and-slotted-locator](../round-peg-and-slotted-locator/)) and screws, a clip or glue. Below about a 1.6 mm wall, the tongue and skin are each under 0.8 mm (two lines of a 0.4 mm nozzle) and get fragile.

## Assembly direction

Section B slides onto Section A's tongue along −X until the two end faces meet. The tongue is 0.3 mm (`eg`) shorter than the rebate is deep, so the faces always meet first.

## Wall test: what changes and what stays

`t` 2.5 mm before, 4 mm after.

- **Changes:** the inside faces move in by 1.5 mm. The tongue and the skin over it grow from 1.15 to 1.9 mm thick.
- **Stays the same:** the outside is 60 x 40 mm on both sections at every thickness. The frozen checks hold both parts' boxes at y −30 to 30 and z 0 to 40 for `t` 1.6, 2.5 and 4. The lap length, the gap and the end gap don't change either.

## Parameters

| Name | Default | Range | Unit | Source |
| --- | --- | --- | --- | --- |
| `t` | 2.5 | 1.6 to 4 | mm | Wall test runs 2.5 and 4 |
| `sep` | 0 | 0 to 1 | | Section B pulled off along +X |
| `lap` | 8 | 4 to 15 | mm | Proposed |
| `sc` | 0.2 | 0.1 to 0.4 | mm | Start from [fit-test-coupon](../fit-test-coupon/) |
| `eg` | 0.3 | 0.2 to 0.6 | mm | Proposed, so the end faces meet first |

## Fit check in CAD

Seated at `t` 1.6, 2.5 and 4, `inspect.interference` finds nothing between the sections; the end faces touch. They also stay clear as Section B comes off (0.2 mm apart, the gap `sc`). As a control, Section B shifted 0.3 mm sideways clashes with the tongue (28.7 mm³). A CAD check isn't proof of fit; the print is.

## Print record and fit log

Recorded in `entry.json` under `print_record`. Fill in the printer, material and each result (slid, seated, snapped or cracked) after printing.

| Field | Value |
| --- | --- |
| Printer | not recorded yet |
| Material | PETG (proposed), 0.4 mm nozzle, 0.2 mm layers |
| Orientation | Each section standing on its far end face, the tongue or rebate up, so the lap's faces print as smooth walls |

| Variant | Result |
| --- | --- |
| `t` 2.5, `sc` 0.1 | untested, awaiting print |
| `t` 2.5, `sc` 0.2 (default) | untested, awaiting print |
| `t` 2.5, `sc` 0.3 | untested, awaiting print |
| `t` 1.6, `sc` 0.2 (thin skin over the tongue) | untested, awaiting print |
| `t` 4, `sc` 0.2 | untested, awaiting print |

## Checks

`python3 tools/check_entry.py --export library/stepped-lap-seam` must pass with SolidCraft 0.67.1. It rebuilds the model, walks every parameter to both ends of its range and back, and runs 8 frozen checks: both sections at the defaults, with a 4 mm wall, and with every parameter at its maximum and at its minimum. Every volume and box is worked by hand in hand.py and matches the build.

| Part | Volume at t 2.5 / 4 (mm³) | Box (mm) |
| --- | --- | --- |
| Section A | 25384.633 / 39369.028 | x −50 to 7.7, y −30 to 30, z 0 to 40 |
| Section B | 21747.680 / 33836.480 | x 0 to 50, y −30 to 30, z 0 to 40 |

## Saved files

- `stepped-lap-seam.json` and `build.json`: the native model and its build script.
- `stepped-lap-seam.3mf`: print-ready, made by `check_entry --export` and shipped in the release zip.
- `exploded-build.json`, `cutaway-build.json`: the exploded view, and the cutaway with Section B partway off and an arrow along its assembly direction.

## Sources

- [Prusa Knowledge Base, Modeling with 3D printing in mind](https://help.prusa3d.com/article/modeling-with-3d-printing-in-mind_164135): there's no universal clearance, so make test prints before calling a fit final. Start movable parts at 0.3 mm or more.
- Clearances from [fit-test-coupon](../fit-test-coupon/).
