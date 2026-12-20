# Keyed tapered peg

**Teaches:** giving each job in a peg joint to its own feature.
- The **taper** (7 mm to 5 mm over 10 mm) centres Part A as it goes in, and keeps a gap all round once it's seated.
- The **key**, a flat 2 mm off the peg's axis with a matching flat in the socket, lets the peg in one way only. Turned 180 degrees, it can't enter.
- The **shoulder**, a 12 x 1.5 mm collar, lands on Part B's top face and sets the depth. So the taper never wedges, and the plate's face never has to match Part B's.
- The **push-out hole**, 3.5 mm from Part B's underside into the socket's bottom, lets a rod push the peg out.

![preview](preview.png)

| Exploded | Cutaway: Part A goes in along −Z |
| --- | --- |
| ![exploded](exploded-preview.png) | ![cutaway](cutaway.png) |

Status: `validated_cad` (builds, parameter walk and 8 frozen checks pass, every volume and box worked by hand, fit checked as Part A goes in and with it turned the wrong way). **Not printed: the fit log below is blank.**

## When to use it, and when not

**Use it** where a part must go back one way round, in one place and at one depth: a removable module, a cover that carries a sensor, a part someone else will refit. The taper forgives a slightly off-centre start, which a straight peg won't.

**Don't use it** for a long seam: two of these on one part locate it twice, as two round holes would, so use [round-peg-and-slotted-locator](../round-peg-and-slotted-locator/)'s hole and slot instead. It doesn't hold either, so add retention. And don't print the peg lying down: the taper and the flat then print as stair-steps, and the key loses its edge.

## Assembly direction

Part A goes down into Part B along −Z, with its key flat towards +X, until the shoulder lands on Part B's top face. To take it out, lift Part A, or push a 3 mm rod up through the push-out hole.

## Parameters

| Name | Default | Range | Unit | Source |
| --- | --- | --- | --- | --- |
| `sep` | 0 | 0 to 1 | | Part A lifted along +Z |
| `d1`, `d2` | 7, 5 | 6 to 10, 4.5 to 6 | mm | Proposed; keep `d2` over 2 x `fa` |
| `tl` | 10 | 8 to 14 | mm | Proposed |
| `fa` | 2 | 1.5 to 2.2 | mm | Proposed |
| `tc` | 0.2 | 0.1 to 0.4 | mm | Start from [fit-test-coupon](../fit-test-coupon/) |

## Fit check in CAD

Seated and at 0.1, 0.25, 0.5 and 1 of the lift, `inspect.interference` finds nothing between the parts. They stay 0.1 mm apart on the taper (half of `tc`), and the shoulder touches Part B's face. With Part A turned 180 degrees, its key meets the socket's flat as soon as the peg starts in: a clash of 0.9 mm³ at 6 mm short of seated and 9.5 mm³ at 3 mm. A CAD check isn't proof of fit; the print is.

## Print record and fit log

Recorded in `entry.json` under `print_record`. Fill in the printer, material and each result (slid, seated, snapped or cracked) after printing.

| Field | Value |
| --- | --- |
| Printer | not recorded yet |
| Material | PETG (proposed), 0.4 mm nozzle, 0.2 mm layers |
| Part A orientation | On the plate's top face, peg standing up, so the taper and the flat print as smooth walls |
| Part B orientation | On its bottom face, socket opening upwards |

| Variant | Result |
| --- | --- |
| `tc` 0.1 | untested, awaiting print |
| `tc` 0.2 (default) | untested, awaiting print |
| `tc` 0.3 | untested, awaiting print |
| Turned 180 degrees (should not enter) | untested, awaiting print |
| Push-out with a 3 mm rod | untested, awaiting print |

## Checks

`python3 tools/check_entry.py --export library/keyed-tapered-peg` must pass with SolidCraft 0.67.1. It rebuilds the model, walks every parameter to both ends of its range and back, and runs 8 frozen checks: both parts seated, half lifted, and with every parameter at its maximum and at its minimum. Every volume and box is worked by hand in hand.py and matches the build. The key flats are circular segments, integrated down the taper.

| Part | Volume (mm³) | Box (mm) |
| --- | --- | --- |
| Part A | 5222.581 | x −20 to 20, y −15 to 15, z −10 to 5.5 |
| Part B | 18865.631 | x −20 to 20, y −15 to 15, z −16 to 0 |

## Saved files

- `keyed-tapered-peg.json` and `build.json`: the native model and its build script.
- `keyed-tapered-peg.3mf`: print-ready, made by `check_entry --export` and shipped in the release zip.
- `exploded-build.json`, `cutaway-build.json`: the exploded view, and the cutaway with Part A partway out and an arrow along its assembly direction.

## Sources

- [Prusa Knowledge Base, Modeling with 3D printing in mind](https://help.prusa3d.com/article/modeling-with-3d-printing-in-mind_164135): there's no universal clearance, so make test prints before calling a fit final. Start movable parts at 0.3 mm or more.
- Clearances from [fit-test-coupon](../fit-test-coupon/).
