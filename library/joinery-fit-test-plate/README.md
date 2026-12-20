# Joinery fit-test plate

**Teaches:** choosing printed clearances by test, not by one number. Prusa's guidance is that there's no universal clearance: it depends on the printer, its calibration, the material, the part's size and orientation, and the shape of the fit. So this plate grades one gap per side across six columns, for the three kinds of fit in the printed joinery kit, and labels each column on the part itself. Print it once per printer, material and orientation, then read off the gap for each joint.

![preview](preview.png)

| Exploded | Cutaway through column 3: keys drawn up and back |
| --- | --- |
| ![exploded](exploded-preview.png) | ![cutaway](cutaway.png) |

Status: `validated_cad` (builds, parameter walk and 16 frozen checks pass, every volume and box worked by hand, each column measured in CAD). **Not printed: the fit log below is blank.**

## What's on the plate

| Row (notches on the left edge) | Opening | Test key (nominal) |
| --- | --- | --- |
| 1 notch: Round | Hole 6 + 2g mm, through 8 mm | Round Test Peg, 6 mm, 7 mm long under a 10 mm grip |
| 2 notches: Flat | Slot (4 + 2g) x (12 + 2g) mm, through 8 mm | Flat Test Tab, 4 x 12 mm, 7 mm long under a grip |
| 3 notches: Dovetail | Groove offset g square to every face of the key, open at the back edge | Dovetail Test Key, 8 mm wide at the top, 4 mm deep, 15 degree flanks, 16 mm long |

Columns are counted by notches in the front edge, 1 to 6 from the left:

| Column | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- |
| Gap per side, g (mm) | 0.05 | 0.1 | 0.15 | 0.2 | 0.3 | 0.45 |

The six gaps are parameters (`c1` to `c6`), so you can regrade the plate around the column that worked. Notches are used because SolidCraft has no text feature, and a label you can feel survives any slicer.

## When to use it, and when not

**Use it** before printing any joint in the kit on a new printer, material or orientation, and again after changing nozzle, slicer profile or flow calibration.

**Don't use it** to pick press fits or glue lines tighter than 0.05 mm per side, which it doesn't grade. And don't skip the joint's own fit log: a short test key and a long seam don't always agree, because a long part warps and stacks error.

## How to read it

1. Print the plate flat and the keys as listed below, in the material you'll use for the joint.
2. Try each key in each column of its row from the top face, by hand, without tools.
3. For each row, note the tightest column where the key slides or seats with no force and no wobble you can feel.
4. Enter that column's gap in each joint the row tests, converted as below, and fill in the joint's fit log.

| Row | Joint and parameter | Set it to |
| --- | --- | --- |
| Round | [round-peg-and-slotted-locator](../round-peg-and-slotted-locator/) `loc_c`, `slot_c` | 2g (both are measured across) |
| Round | [keyed-tapered-peg](../keyed-tapered-peg/) `tc` | 2g (diametral) |
| Round | [clevis-with-captive-printed-pin](../clevis-with-captive-printed-pin/) `pin_c` | g (radial) |
| Round | [sectioned-instrument-housing](../sectioned-instrument-housing/) `loc_c`, `slot_c` | 2g |
| Flat | [stepped-lap-seam](../stepped-lap-seam/) `sc` | g |
| Flat | [tabbed-corner-with-wedge-key](../tabbed-corner-with-wedge-key/) `tc`, `wc` | 2g (both are totals) |
| Flat | [replaceable-snap-clip](../replaceable-snap-clip/) `fit_c` | g |
| Flat | [split-shell-seam-with-captive-screws](../split-shell-seam-with-captive-screws/) `lip_c` | g |
| Flat | [bonded-scarf-splice](../bonded-scarf-splice/) `key_c` | g |
| Flat | [sectioned-instrument-housing](../sectioned-instrument-housing/) `sc` | g |
| Dovetail | [sliding-dovetail-with-removable-stop](../sliding-dovetail-with-removable-stop/) `dc` | g |
| Dovetail | [double-ended-spline-key](../double-ended-spline-key/) `kc` | g (`kc` is measured across the groove, within 5% of square to its 1 in 3 flanks) |
| Dovetail | [sectioned-instrument-housing](../sectioned-instrument-housing/) `dc` | g |

The scarf splice's `glue_gap` isn't on the plate: a glue line's gap is set by the adhesive's data sheet, not by how a key slides.

## Fit check in CAD

Keys lifted 1.4 mm off their grips, so only the fit is measured, `inspect.clearance` finds each key exactly its column's gap from the plate:

| Column | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- |
| Peg, tab and key to the plate (mm) | 0.05 | 0.1 | 0.15 | 0.2 | 0.3 | 0.45 |

Seated, the peg's and tab's grips rest on the top face and nothing interferes. The control shows the check can fail: with column 1 set to −0.05 mm, all three keys clash with the plate (6.5 to 14.6 mm³). A CAD check isn't proof of fit; the print is.

## Print record and fit log

Recorded in `entry.json` under `print_record`, one line per row and column (18 in all). Fill in the printer, material and each result (slid, seated, snapped or cracked) after printing.

| Field | Value |
| --- | --- |
| Printer | not recorded yet |
| Material | PETG (proposed), 0.4 mm nozzle, 0.2 mm layers |
| Test Plate | Flat on its bottom face. Test from the top face, because the first layer's flare (elephant foot) tightens the bottom edge of every opening |
| Round Test Peg | Standing on its grip, shaft up, as the kit's pegs print |
| Flat Test Tab | Standing on its grip, blade up |
| Dovetail Test Key | On its wide bottom face, grip up |

| Variant | Result |
| --- | --- |
| Round, columns 1 to 6 | untested, awaiting print |
| Flat, columns 1 to 6 | untested, awaiting print |
| Dovetail, columns 1 to 6 | untested, awaiting print |

## Parameters

| Name | Default | Range | Unit | Source |
| --- | --- | --- | --- | --- |
| `col` | 3 | 1 to 6 | | Column the keys are shown in |
| `key_out` | 0 | 0 to 1 | | Keys drawn out |
| `c1` to `c6` | 0.05, 0.1, 0.15, 0.2, 0.3, 0.45 | 0 to 0.6 | mm | The kit's clearance ranges run from 0.05 to 0.45 per side; Prusa suggests 0.3 mm or more for moving parts, so the plate straddles it |

## Checks

`python3 tools/check_entry.py --export library/joinery-fit-test-plate` must pass with SolidCraft 0.67.1. It rebuilds the model, walks every parameter to both ends of its range and back, and runs 16 frozen checks: all four parts at the defaults, over column 1 drawn out, with every gap at 0.6 mm and at 0. Every volume and box is worked by hand in `hand.py` and matches the build.

| Part | Volume (mm³) | Box (mm) |
| --- | --- | --- |
| Test Plate | 41056.274 | x 0 to 104, y 0 to 60, z 0 to 8 |
| Round Test Peg | 433.540 | 10 mm grip, 7 mm shaft |
| Flat Test Tab | 720.000 | 8 x 16 mm grip, 4 x 12 x 7 mm blade |
| Dovetail Test Key | 708.595 | 10.1 x 16 x 8 mm with its grip |

## Saved files

- `joinery-fit-test-plate.json` and `build.json`: the native model and its build script.
- `joinery-fit-test-plate.3mf`: print-ready, made by `check_entry --export` and shipped in the release zip.
- `exploded-build.json`, `cutaway-build.json`: the exploded view and the cutaway with the arrow along the keys' direction.
- `hand.py`: the hand calculation the checks are compared against.

## Sources

- [Prusa Knowledge Base, Modeling with 3D printing in mind](https://help.prusa3d.com/article/modeling-with-3d-printing-in-mind_164135): there's no universal clearance, as it depends on size, orientation, the interlocking shape, calibration, settings and material. Start movable parts at 0.3 mm or more, make test prints, and allow for the first layer's flare.
- Builds on [fit-test-coupon](../fit-test-coupon/), the library's general ladder of holes and slots. This plate adds the dovetail row, the edge labels and the map to each joint in the kit.
