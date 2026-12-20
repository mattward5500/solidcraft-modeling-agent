# Tabbed corner with wedge key

**Teaches:** locating with tabs and pulling tight with a taper. Panel A stands upright. Panel B lies flat against A's inside face, and B's two tabs pass through slots in A and stand 18 mm out past its outside face. Each tab has a slot through it. A Wedge dropped into that slot bears on A's outside face and on the slot's sloped outer face, with a taper of 1 in 6. Driving the Wedge down pulls the tab outwards, about a sixth of the Wedge's travel. That pulls B's shoulder tight against A's inside face. This is the woodworker's tusk tenon, with no glue or screws.

The tab slot's inner face sits 0.5 mm inside A's outside face, so the Wedge can never bear on it, and its push always comes through as a pull.

![preview](preview.png)

| Exploded | Cutaway through the left tab: the Wedge goes in along −Z |
| --- | --- |
| ![exploded](exploded-preview.png) | ![cutaway](cutaway.png) |

Status: `validated_cad` (builds, parameter walk and 16 frozen checks pass, every volume and box worked by hand, fit checked driven, half-driven and loose). **Not printed: the fit log below is blank.**

## When to use it, and when not

**Use it** for flat-pack frames, boxes, shelves and stands that must go together and come apart by hand, without loose screws. It pulls the corner tight, and it can be retightened by tapping the Wedge further.

**Don't use it** where the tabs would stand out somewhere they'd catch, or where the joint is shaken a lot: a wedge held only by friction can work loose, so glue it or add a pin if so. Don't print the tabs standing up either, because they would break between layers.

## Assembly direction

1. Push Panel B's tabs through Panel A's slots, along −X, until B's shoulder meets A's inside face.
2. Drop a Wedge into each tab's slot, thin end first, and tap it down along −Z until it's tight.

To take the corner apart, tap the Wedges up from below and pull the tabs out.

## Parameters

| Name | Default | Range | Unit | Source |
| --- | --- | --- | --- | --- |
| `drive` | 1 | 0 to 1 | | 1 is home (bearing on both faces); 0 is raised 6 mm, 1 mm short of bearing |
| `tc`, `wc` | 0.3 | 0.2 to 0.5 | mm | Start from [fit-test-coupon](../fit-test-coupon/) |
| `ext` | 18 | 14 to 24 | mm | Leaves 7 mm or more of tab past the Wedge |
| `w0` | 5 | 4 to 6 | mm | Wedge thickness at the tab's mid-height |

## Fit check in CAD

`inspect.interference` finds nothing in any of these cases:
- **Driven home:** the Wedges touch both A's outside face and the slots' sloped faces, and B's shoulder touches A. That's the designed contact.
- **Half raised or fully raised:** the Wedges stand 0.5 and 1 mm off the sloped faces, 0.15 mm each side across.
- **Every parameter at its maximum, or at its minimum.**

There are two controls:
- A Wedge driven 1 mm past home clashes with its tab (6 mm³ each). That 1 mm of extra drive asks the tab to move 0.17 mm, and it's the pull that makes the corner tight.
- Panel B pushed 0.3 mm into A clashes (64 mm³), so the shoulder does seat on A's face.

A CAD check isn't proof of fit; the print is.

## Print record and fit log

Recorded in `entry.json` under `print_record`. Fill in the printer, material and each result (slid, seated, snapped or cracked) after printing.

| Field | Value |
| --- | --- |
| Printer | not recorded yet |
| Material | PETG (proposed), 0.4 mm nozzle, 0.2 mm layers |
| Panel A | On its outside face, slots printing as vertical holes |
| Panel B | On its underside, tabs flat, so each tab's length lies along the layers; the sloped slot face leans 9.5 degrees |
| Wedges | On a side face, so the taper prints in the layer plane |

| Variant | Result |
| --- | --- |
| `tc` 0.3, `wc` 0.3 (default) | untested, awaiting print |
| Wedge tapped home: corner tight | untested, awaiting print |
| Wedge 1 mm past home: tab holds | untested, awaiting print |
| Knocked out and refitted 5 times | untested, awaiting print |

## Checks

`python3 tools/check_entry.py --export library/tabbed-corner-with-wedge-key` must pass with SolidCraft 0.67.1. It rebuilds the model, walks every parameter to both ends of its range and back, and runs 16 frozen checks: all four parts driven home, half raised, and with every parameter at its maximum and at its minimum. Every volume and box is worked by hand in hand.py and matches the build.

| Part | Volume (mm³) | Box (mm) |
| --- | --- | --- |
| Panel A | 20670.120 | x 0 to 6, y −30 to 30, z 0 to 60 |
| Panel B | 24640.200 | x −18 to 66, y −30 to 30, z 10 to 16 |
| Wedge (two) | 660.000 each | 6.83 x 6 x 22, z 2 to 24 when driven |

## Saved files

- `tabbed-corner-with-wedge-key.json` and `build.json`: the native model and its build script.
- `tabbed-corner-with-wedge-key.3mf`: print-ready, made by `check_entry --export` and shipped in the release zip.
- `exploded-build.json`, `cutaway-build.json`: the exploded view, and the cutaway through the left tab with the Wedges partway up and an arrow along their drive.

## Sources

- [Prusa Knowledge Base, Modeling with 3D printing in mind](https://help.prusa3d.com/article/modeling-with-3d-printing-in-mind_164135): there's no universal clearance, so make test prints before calling a fit final. FFF prints are stronger in one direction than another, so the tabs print lying flat.
- Clearances from [fit-test-coupon](../fit-test-coupon/).
