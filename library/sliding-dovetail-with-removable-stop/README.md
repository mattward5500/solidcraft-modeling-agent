# Sliding dovetail with removable stop

**Teaches:** designing a sliding joint by its whole path, not just where it ends. A Panel slides into a Base along a dovetail groove, from the open end to the blind end. The Panel's section, swept along that travel, is an envelope that must clear the Base and meet only the Stop. So the check covers the space the Panel needs to get in, not only its seated pose. Also shows:
- a tongue that follows the groove's flanks a set gap (`dc`) inside, with the Panel's plate floating 0.3 mm over the Base so only the flanks bear;
- a removable Stop located by its own pocket and held by one M3 x 10. Its counterbore is `dd` − 1 mm deep, so the screw always reaches 5 mm into the insert.

![preview](preview.png)

| Exploded | Cutaway: the Panel slides in along +X |
| --- | --- |
| ![exploded](exploded-preview.png) | ![cutaway](cutaway.png) |

![slide-in envelope](envelope.png)

The envelope image shows the Panel's sweep from fully out to seated, as one body (`envelope-build.json`).

Status: `validated_cad` (builds, parameter walk and 12 frozen checks pass, every volume and box worked by hand, fit checked along the whole slide and against the envelope). **Not printed: the fit log below is blank.**

## When to use it, and when not

**Use it** for a service panel, a battery door, a sensor sled or a sliding lid: anything that should come out one way and stay put otherwise. The dovetail takes load across and up and down, so the Stop only has to hold the Panel along the slide.

**Don't use it** where the Panel must come out without a tool (use a snap clip instead), or where there's no room at the open end for the Panel's full length to slide clear. The envelope shows that room. Long dovetails in PLA or PETG can bind if the groove prints slightly bowed, so keep slides under about 100 mm or open up `dc`.

## Assembly direction

1. Heat-set the insert in the Stop's pocket.
2. With the Stop out, slide the Panel in along +X from the open end until its tongue reaches the blind end.
3. Drop the Stop into its pocket and fit the M3 x 10.

To take the Panel out, remove the screw, lift the Stop out (it stands 2 mm proud), and slide the Panel out along −X.

## Parameters

| Name | Default | Range | Unit | Source |
| --- | --- | --- | --- | --- |
| `slide`, `stop_out` | 0 | 0 to 1 | | The Panel's travel and the Stop's lift |
| `ang` | 15 | 10 to 20 | deg | Proposed |
| `dd` | 6 | 4 to 8 | mm | Proposed |
| `dc` | 0.2 | 0.1 to 0.4 | mm | Start from [fit-test-coupon](../fit-test-coupon/); Prusa suggests at least 0.3 for moving parts, so test |
| `sc` | 0.2 | 0.1 to 0.4 | mm | Start from [fit-test-coupon](../fit-test-coupon/) |

## Fit check in CAD

With the M3 screw drawn in, `inspect.interference` finds nothing between the parts in any of these cases:
- seated with the Stop in;
- with the Stop out and the Panel at 0.1, 0.25, 0.5, 0.75 and fully out;
- with every parameter at its maximum or at its minimum.

The Panel's flanks stay 0.19 mm from the groove's (`dc` across a 15 degree flank). The envelope clears the Base by the same 0.19 mm along its whole length.

There are two controls. With the Stop in, the envelope meets it (432 mm³). With the Stop in and the Panel moved out just 1.5 mm, the Panel clashes with it (88 mm³). So the Stop does its job, and the envelope sees it. A CAD check isn't proof of fit; the print is.

## Print record and fit log

Recorded in `entry.json` under `print_record`. Fill in the printer, material and each result (slid, seated, snapped or cracked) after printing.

| Field | Value |
| --- | --- |
| Printer | not recorded yet |
| Material | PETG (proposed), 0.4 mm nozzle, 0.2 mm layers |
| Base | On its bottom face, groove opening upwards; the flanks lean 15 degrees from vertical, well inside the overhang Prusa says prints cleanly |
| Panel | On the plate's top face, tongue upwards; its flanks also lean 15 degrees |
| Stop | On its upstream face |

| Variant | Result |
| --- | --- |
| `dc` 0.2 (default) | untested, awaiting print |
| `dc` 0.3 | untested, awaiting print |
| `dc` 0.4 | untested, awaiting print |
| Stop in: Panel held | untested, awaiting print |
| Stop out: Panel slides out | untested, awaiting print |

## Hardware

| Part | Qty | Role |
| --- | --- | --- |
| `m3x10-socket-head-screw` | 1 | Holds the Stop |
| `m3x5.7-heat-set-insert` | 1 | In the Base, under the Stop |

M3 because the Stop takes only the Panel's push along the slide, and M3 keeps the kit to one insert size.

## Checks

`python3 tools/check_entry.py --export library/sliding-dovetail-with-removable-stop` must pass with SolidCraft 0.67.1. It rebuilds the model, walks every parameter to both ends of its range and back, and runs 12 frozen checks: all three parts at the defaults, with the Panel half out, and with every parameter at its maximum and at its minimum. Every volume and box is worked by hand in hand.py and matches the build.

| Part | Volume (mm³) | Box (mm) |
| --- | --- | --- |
| Base | 66526.856 | x 0 to 80, y −25 to 25, z −18 to 0 |
| Panel | 17497.750 | x 9.3 to 74.7, y −25 to 25, z −5.8 to 4.3 |
| Stop | 581.232 | x 1 to 9, y −4.8 to 4.8, z −8 to 2 |

## Saved files

- `sliding-dovetail-with-removable-stop.json` and `build.json`: the native model and its build script.
- `sliding-dovetail-with-removable-stop.3mf`: print-ready, made by `check_entry --export` and shipped in the release zip.
- `exploded-build.json`, `cutaway-build.json`, `envelope-build.json`: the exploded view, the cutaway with the arrow along the slide, and the slide-in envelope.

## Sources

- [Prusa Knowledge Base, Modeling with 3D printing in mind](https://help.prusa3d.com/article/modeling-with-3d-printing-in-mind_164135): there's no universal clearance, so start movable parts at 0.3 mm or more and test. Overhangs between 45 and 60 degrees print cleanly, depending on the nozzle and settings.
- Clearances from [fit-test-coupon](../fit-test-coupon/); the screw and insert from hardware/INVENTORY.md.
