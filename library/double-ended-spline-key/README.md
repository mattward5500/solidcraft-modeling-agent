# Double-ended spline key

**Teaches:** joining two panels edge to edge with a hidden key that can be replaced. Each panel has a dovetail groove along its edge, 3 mm wide at the edge and 7 mm wide 6 mm in. The Key's section is two dovetails back to back, a bow tie, and each half fills one groove 0.15 mm inside it:
- the Key's narrow neck holds the faces flush;
- its splayed ends lock into the undercut, so the panels can't pull apart.

Nothing shows on either face. The Key comes in four short segments that slide in from one end, and any of them can be slid out and replaced.

![preview](preview.png)

| Exploded | Cutaway: the Keys slide in along +X |
| --- | --- |
| ![exploded](exploded-preview.png) | ![cutaway](cutaway.png) |

Status: `validated_cad` (builds, parameter walk and 24 frozen checks pass, every volume and box worked by hand, fit checked along the slide and as the panels pull apart). **Not printed: the fit log below is blank.**

## When to use it, and when not

**Use it** to join panels that must sit flush and stay together but come apart for repair: a long tabletop or tray printed in pieces, a screen or a back panel, a flat-pack part.

**Don't use it** where the seam must have no play at all. With a gap, the panels can part by `kc` x 2 x `gd` / (`gw` − `gm`), which is 0.45 mm at the defaults, before the Keys hold. Glue the Keys in, or use a bonded scarf joint, if that matters. It also needs panels at least 10 mm thick, to leave 1.25 mm of skin over the widest groove.

## Assembly direction

Lay the panels edge to edge with their grooves lined up. Slide the Keys in from one end along +X, one after another, until the last is 0.5 mm inside the panels' ends. To replace one, slide them out the same way.

## Why four short segments

A Key printed lying down has its neck, the thinnest part, between two layers, and it would split there under pull. Each segment is 19.6 mm long and prints standing on its end, so the neck's pull lies along the layers.

## Parameters

| Name | Default | Range | Unit | Source |
| --- | --- | --- | --- | --- |
| `slide` | 0 | 0 to 1 | | The Keys' travel out along −X |
| `gd` | 6 | 4 to 7 | mm | Proposed |
| `gm` | 3 | 2.5 to 4 | mm | Proposed |
| `gw` | 7 | 5 to 7.5 | mm | Proposed; flanks spread 1 in 3 |
| `kc` | 0.15 | 0.1 to 0.3 | mm | Start from [fit-test-coupon](../fit-test-coupon/) |

## Fit check in CAD

`inspect.interference` finds nothing between the panels and the Keys in any of these cases, and the Keys stay 0.14 mm from the grooves (`kc` across the flank):
- with the Keys home;
- slid out by a quarter, a half and all the way;
- with every parameter at its maximum or at its minimum.

Pulled 0.4 mm apart, inside the 0.45 mm play, the panels still clear the Keys. Pulled 0.6 mm apart (the control), they clash with every Key (10.3 mm³ each), so the Keys hold them. A CAD check isn't proof of fit; the print is.

## Print record and fit log

Recorded in `entry.json` under `print_record`. Fill in the printer, material and each result (slid, seated, snapped or cracked) after printing.

| Field | Value |
| --- | --- |
| Printer | not recorded yet |
| Material | PETG (proposed), 0.4 mm nozzle, 0.2 mm layers |
| Panels | Standing on their outer edge, grooves opening upwards, so the dovetail flanks print as walls |
| Keys | Standing on an end face, so the neck's pull lies along the layers |

| Variant | Result |
| --- | --- |
| `kc` 0.10 | untested, awaiting print |
| `kc` 0.15 (default) | untested, awaiting print |
| `kc` 0.25 | untested, awaiting print |
| Panels pulled apart: play at the seam | untested, awaiting print |
| Key neck under pull | untested, awaiting print |

## Checks

`python3 tools/check_entry.py --export library/double-ended-spline-key` must pass with SolidCraft 0.67.1. It rebuilds the model, walks every parameter to both ends of its range and back, and runs 24 frozen checks: both panels and all four Keys at the defaults, with the Keys half out, and with every parameter at its maximum and at its minimum. Every volume and box is worked by hand in hand.py and matches the build.

| Part | Volume (mm³) | Box (mm) |
| --- | --- | --- |
| Panel A, Panel B | 29600.000 each | 80 x 40 x 10 |
| Key segment (four) | 1064.298 each | 19.56 x 11.7 x 6.6; Key 1 from x 0.5 |

## Saved files

- `double-ended-spline-key.json` and `build.json`: the native model and its build script.
- `double-ended-spline-key.3mf`: print-ready, made by `check_entry --export` and shipped in the release zip.
- `exploded-build.json`, `cutaway-build.json`: the exploded view, and the cutaway through the bow-tie section with the Keys partway out and an arrow along the slide.

## Sources

- [Prusa Knowledge Base, Modeling with 3D printing in mind](https://help.prusa3d.com/article/modeling-with-3d-printing-in-mind_164135): there's no universal clearance, so make test prints before calling a fit final. FFF prints are stronger in one direction than another, so orient parts for strength.
- Clearances from [fit-test-coupon](../fit-test-coupon/).
