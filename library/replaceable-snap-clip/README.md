# Replaceable snap clip

**Teaches:** making the snap fit its own, sacrificial part. Two printed shell walls meet at a seam, and each carries half of a rib on its inner face. A separate printed clip, an upside-down U, straddles the rib. Its legs bend out as it goes on and snap into a notch at the rib's foot on each side. To take it off, push a small flat screwdriver into the slot in each wall: the blade rides up the hook's ramp and bends the leg out of its notch. Only the clip ever bends, so when it wears or cracks you print a new clip and keep the shells.

- The clip's section is one closed profile with every point an expression, as in [snap-fit-latch](../snap-fit-latch/): bridge, two legs, two hooks with lead-in ramps, lands and square tops.
- The bridge rests on the rib's top. That is the stop, so pushing harder never loads the hooks.
- `insert_strain_pct` (1.5 t y / L²) is a derived parameter. The leg's free length is the rib's height less the hook, so `rib_h` is the main lever on strain.
- Each tool slot runs from the leg's inner face to the notch's end, exactly under the hook's ramp, so a blade pushed straight in meets the ramp and not the flat of the leg.

![preview](preview.png)

| Exploded | Cutaway: the clip goes on along −Z |
| --- | --- |
| ![exploded](exploded-preview.png) | ![cutaway](cutaway.png) |

![cutaway home](cutaway-home.png)

The second cutaway is a section through the middle of the clip, at the rib's foot, with the clip home: each hook sits in its notch under the notch's ceiling, and the tool slot opens through the wall under the hook's ramp.

Status: `validated_cad` (builds, parameter walk and 12 frozen checks pass, every volume and box worked by hand). **Not printed: every fit in the fit log is untested, awaiting print.**

## When to use it, and when not

**Use it** to close a printed seam that you open now and then: a battery or service cover, a housing split because it's too big for the bed, a lid that a screw would make fiddly. It is screwless, the seam holds with the clip on, and the shells never take the wear.

**Don't use it** where the seam carries a steady load or a shock, where it must seal, or where the outside must have no holes: the tool slots show. Use screws into heat-set inserts ([screw-and-insert-bosses](../screw-and-insert-bosses/)) or a bonded joint there. It is also a poor choice where you can't reach the outside of both walls to release it, and below a `rib_h` of about 12 mm, where the legs get short and their strain climbs (2.4 % at 12 mm).

## Assembly direction

The clip goes straight down onto the rib along −Z. Its hooks' 30 deg ramps meet the rib's top corners and push both legs out 0.8 mm (`hook_d`); the legs slide down the rib's faces with 0.3 mm (`fit_c`) to spare, and the hooks snap into the notches as the bridge lands on the rib's top. It comes off upwards once both hooks are released.

## Saved files

- `replaceable-snap-clip.json` and `build.json`: the native model and its build script, at the defaults.
- `print-build.json`: the same build, then a 3MF with every part laid on its print face. Run it from this folder with `solidcraft run print-build.json --script-relative`; it writes `replaceable-snap-clip-print.3mf` (not in git). The release zip's `.3mf` is the assembled model.
- `exploded-build.json`: the clip lifted off and the shells pulled apart across the seam.
- `cutaway-build.json`: the cutaway, half cut away along the seam, the clip partway down and an arrow along its assembly direction.
- `subassemblies/`: `shells` and `clip` as build scripts, each with the full parameter set.
- `rib-test/`: before (`rib_h` 16) and after (22) as build scripts and pictures.
- `hand.py`: the hand calculation of every frozen check (`python3 hand.py rib_h=22`).

## Layout

X runs along the seam, Y across it (Shell A at −Y, Shell B at +Y), Z up from the walls' inner faces. The seam is the plane Y 0. The rib is 12.6 mm long along the seam, 8 mm across (4 mm on each shell) and 16 mm tall. The clip is centred on it.

## Subassemblies

| Subassembly | Parts | Interface |
| --- | --- | --- |
| `shells` | Shell A, Shell B | Butt at the seam; each carries half the rib, its notch and its tool slot |
| `clip` | Clip | Over the rib, bridge on its top, a hook in each notch |

## Parts

| Part | Body | Process | Notes |
| --- | --- | --- | --- |
| Shell A, Shell B | `Shell A`, `Shell B` | printed | 30 x 25 mm of 3 mm wall standing in for a shell's edge; a 12.6 x 4 x 16 mm rib half at the seam; a 6.6 x 1.1 x 3.2 mm notch at the rib's foot; a 2.5 x 1.4 mm tool slot through the wall |
| Clip | `Clip` | printed | 6 mm wide; 11.8 mm across the legs, 17.9 mm tall; 1.6 mm legs, 2.5 mm bridge; hooks reach 1.1 mm with 30 deg ramps and 0.5 mm lands |

## Location, retention and release (kept separate)

| What | Done by | Numbers |
| --- | --- | --- |
| Clip located across the seam | The legs either side of the rib, the notches' ends along it | `fit_c` 0.3 mm each side |
| Clip pushed home | The bridge landing on the rib's top | Hooks then sit 0.2 mm (`snap_g`) under the notch ceilings |
| Clip held on | Each hook's square top under its notch's ceiling | 0.8 mm overlap (`hook_d`) |
| Seam held shut | Each rib half pressing on the leg outside it, the bridge in tension | Leg bending, no screws |
| Clip released | A flat blade through each tool slot riding the hook's ramp | Bends the leg out 0.8 mm, the same as going on |

**Strain.** Each leg bends out `hook_d` (0.8 mm) going on and coming off. It is 1.6 mm thick and 13 mm long from the bridge to the hook, so the root strain is about 1.14 % (`insert_strain_pct`). Compare it with what your filament takes. `rib_h` 12 raises it to 2.37 %, 24 drops it to 0.44 %; a 2.4 mm leg gives 1.71 % and a 1.2 mm hook 1.90 %.

**Why the clip is the sacrificial part.** Only the legs bend, every time. The shells' rib and notches never move. Print the clip in a tougher filament (PETG) if the shells are PLA, and keep spare clips.

## Rib test: what changes and what stays

`rib_h` 16 before, 22 after.

| Before | After |
| --- | --- |
| ![before](rib-test/before.png) | ![after](rib-test/after.png) |

**Changes:** the rib grows 6 mm taller; the clip's legs get 6 mm longer and its bridge moves up with the rib's top. `insert_strain_pct` falls from 1.14 % to 0.53 %.

**Stays the same:** the notches (6.6 x 1.1 x 3.2 mm), the hooks' shape and height, the tool slots, the walls, the clip's width and its fit to the rib. Frozen checks at `rib_h` 22 hold both shells and the clip, and `inspect.interference` finds nothing there.

## Fit check in CAD

`inspect.interference` finds nothing with the clip home, at the defaults, at `rib_h` 22 and 24, at every size's largest and smallest, or with the clip lifted clear (`clip_up` 1). Partway on (`clip_up` 0.1), the hooks overlap the rib: that is where the legs bend, which a rigid model can't show. A CAD check isn't proof of fit; the print is.

## Parameters

| Name | Default | Range | Unit | Source |
| --- | --- | --- | --- | --- |
| `rib_h` | 16 | 12 to 24 | mm | Proposed default; check `insert_strain_pct` |
| `rib_t` | 4 | 3 to 8 | mm | Proposed default |
| `leg_t` | 1.6 | 1.2 to 2.4 | mm | Proposed default; check `insert_strain_pct` |
| `clip_w` | 6 | 4 to 10 | mm | Proposed default |
| `hook_d` | 0.8 | 0.5 to 1.2 | mm | Proposed default; check `insert_strain_pct` |
| `lead_a` | 30 | 20 to 45 | deg | As snap-fit-latch |
| `fit_c` | 0.3 | 0.15 to 0.45 | mm | Prusa's starting gap for moving parts; set it from the fit-test plate |
| `snap_g` | 0.2 | 0.1 to 0.4 | mm | As snap-fit-latch |
| `bridge_t` | 2.5 | 1.5 to 4 | mm | Proposed default |
| `wall_t` | 3 | 2 to 4 | mm | Proposed default |
| `tool_w` | 2.5 | 2 to 4 | mm | A small flat screwdriver |
| `clip_up` | 0 | 0 to 1 | | Pose for the assembly check |

## Print record and fit log

Recorded in `entry.json` under `print_record`. Fill in the printer, material and each result (slid, seated, snapped or cracked) after printing.

| Field | Value |
| --- | --- |
| Printer | not recorded yet |
| Material | PETG (proposed) for the clip; PETG or PLA for the shells; 0.4 mm nozzle, 0.2 mm layers |
| Clip | On its side face, so the U lies flat and the legs' length is in the layers |
| Shells | On the wall's outer face. The rib stands up; the notch is a 1.1 mm overhang at its foot and the tool slot a vertical hole |

| Variant | Result |
| --- | --- |
| Clip pushed on by hand, `fit_c` 0.3 (default): slides down and snaps? | untested, awaiting print |
| Clip holds: pull it straight up by the bridge | untested, awaiting print |
| Seam held: pull the shells apart by hand | untested, awaiting print |
| Release: flat screwdriver through each tool slot lifts the clip off without cracking a leg | untested, awaiting print |
| Clip on and off 10 times: any leg cracked or hook rounded? | untested, awaiting print |
| `fit_c` 0.2 and 0.4 variants: which goes on cleanly without rattle? | untested, awaiting print |

Set `fit_c` from the joinery fit-test plate on the same printer before printing this. One clearance does not suit every printer and filament, which is Prusa's point.

## Assembly order

1. Butt the two shells together at the seam so the rib halves meet.
2. Hold the clip over the rib, bridge up, and push it straight down until both hooks snap in and the bridge sits on the rib.

To take the clip off: push a small flat screwdriver into the tool slot in one wall, straight in from outside, until that side of the clip lifts. Do the same on the other side, then lift the clip off. Fit a new clip if a leg has cracked or whitened.

## Hardware

None. The clip is printed and takes the place of screws at this seam.

## Checks

`python3 tools/check_entry.py --export library/replaceable-snap-clip` passes with SolidCraft 0.67.1 (2026-12-20). It rebuilds the model, walks every parameter to both ends of its range and back with no failing feature and every sketch at 0 dof, and runs 12 frozen checks: every body at the defaults, at `rib_h` 22, with every size at its largest (and `rib_h` 12), with every size at its smallest, and the clip lifted clear. Every volume and box was worked by hand in `hand.py` (boxes for the walls, rib, notch and slot; the clip's section as rectangles and trapezoids) and matches the build.

| Part | Volume (mm³) | Box at the defaults (mm) |
| --- | --- | --- |
| Shell A | 3022.630 | x −15 to 15, y −25 to 0, z −3 to 16 |
| Shell B | 3022.630 | x −15 to 15, y 0 to 25, z −3 to 16 |
| Clip | 491.855 | x −3 to 3, y −5.9 to 5.9, z 0.6 to 18.5 |

## Sources and assumptions

- Print fit: [Prusa Knowledge Base, Modeling with 3D printing in mind](https://help.prusa3d.com/article/modeling-with-3d-printing-in-mind_164135): start at about 0.3 mm for parts that move, no single value fits every printer, print a test.
- Leg strain: strain = 1.5 t y / L² for a constant rectangular cantilever, from Bayer MaterialScience, *Snap-Fit Joints for Plastics, A Design Guide* (as [snap-fit-latch](../snap-fit-latch/)).
- The hook, lead-in, land and stop follow [snap-fit-latch](../snap-fit-latch/).
- **Assumed:** every size is an original proposed default; the walls stand in for the shells' edges.

## Known limits

- The seam is held by the legs bending, so a hard pull opens it by up to the legs' bend before the hooks let go. Use two or more clips along a long seam.
- The tool slots are open holes in the walls; dust and water get in.
- Strain is an estimate from a straight-beam formula; the hooks stiffen the legs' ends.
- The notch is a small overhang when the shells print on their outer faces; check it in the fit log.
- Not print tested.
