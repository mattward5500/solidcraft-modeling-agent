# Asymmetric ergonomic mouse

**Teaches:** driving a freeform shell from sections whose points are parameter expressions, so a palm crest, a heel and a thumb scoop can each be shaped on their own while everything inside stays put. The silhouette is drawn first, as two named curves (the side crest and the top egg outline), and every section reads its crown height and half-widths from them. The shell is lofted through those sections, which close into a pinpoint at the nose and tail, and hollowed by a second loft. It splits into a top shell, two buttons and a base, sized round cited internals. Also shows:
- a side profile and a top outline written as expressions of named controls (`palm_peak_x`, `palm_peak_z`, `heel_full_z`, `heel_full_w`, `palm_width`, `shoulder`), so moving the crest reshapes the heel and palm between fixed section stations rather than moving the sections;
- bosses, button webs and switch posts drawn tall, then trimmed to the inside skin by intersecting them with the inner loft, so they follow any shape;
- surface quality measured (minimum radius, curvature combs, continuity, control net) rather than judged by eye.

![preview](preview.png)

| Exploded | Cutaway: the top and buttons come down onto the base along −Z |
| --- | --- |
| ![exploded](exploded-preview.png) | ![cutaway](cutaway.png) |

Status: `validated_cad` (builds, parameter walk and frozen checks pass; the fixed-internals test passes at four shapes). **Not printed: the fit log below is blank.**

## When to use it, and when not

**Use it** as the pattern for any hand-held shell that has to fit fixed electronics: a remote, a controller, a handheld meter. Put the shape parameters only in the sections they should move, and keep every internal on fixed constants.

**Don't use it** as a finished mouse without checking the assumed sizes below against the real parts. It has no cable exit or battery: the XIAO's USB-C port faces the back, inside the shell. The nose and tail close into the desk as one continuous curve (a superellipse in plan, a lower exponent in profile) down to a pinpoint tip, with no flat end caps; see the closing stations in `generate.py`.

## Internals

| Part | What's cited | What's assumed |
| --- | --- | --- |
| PixArt PMW3360 with LM19-LSI lens | Lens reference plane to the desk: 2.2 min, 2.4 typical, 2.6 max mm (datasheet v1.30, Table 3). The model puts it at 2.4 | The lens envelope (21.5 x 16.5 mm) and the 7.4 mm stack from the lens plane to the PCB's underside |
| Omron D2F-01F switches (2) | Body 12.8 x 6.5 x 5.8 mm, operating position 5.5 ±0.3 mm, pretravel 0.5 max, 0.74 N | The plunger top, 7.3 mm above the PCB |
| Alps EC10E encoder | 12 pulses, 3.6 mm hollow shaft | The 12 x 8 x 9 mm envelope and the 6.5 mm axis height |
| Seeed XIAO nRF52840 | 21 x 17.8 mm | 3.5 mm height with its parts |

The assumed sizes are fixed constants in `generate.py`, each marked. Check them against the makers' drawings before printing. All four parts are in hardware/INVENTORY.md with their sources.

## Shape test: what changes and what stays

The test moves the hump and deepens the scoop, then checks that the wheel axis, the sensor opening and the PCB mounts haven't moved and nothing clashes. Each shape is a full rebuild, measured with `inspect.holes`, `inspect.classify_points`, `inspect.measure` and `inspect.interference`.

| Shape | Hump | Scoop | Mouse height | Clashes | Holes, wheel, opening |
| --- | --- | --- | --- | --- | --- |
| Default | 38 mm at −8, crown 1.5 to the thumb | 2.5 mm at −4 | 38.1 mm | none | reference |
| Big hump, deep scoop | 44 mm at −24, crown 8 | 7 mm at +8 | 44.0 mm | none | identical |
| Low hump, shallow scoop | 34 mm at 0, crown 0 | 1 mm at −16 | 34.7 mm | none | identical |
| Hump forward, scoop back | 44 mm at 0 | 7 mm at −16 | 44.7 mm | none | identical |

At every shape:
- `inspect.holes` gives the same seven holes in the base: the PCB inserts at (−30, 0) and (42, ±13) at z 9.8, the wheel bracket bore at (24, 8, 17.9), and the three shell screws.
- The scroll wheel's box is x 12 to 36, z 5.9 to 29.9, so its axis is at (24, 17.9).
- Points just inside the sensor opening's corners read outside the base, and points just past its edges read inside, so the opening is 22.5 x 17.5 mm at the origin.
- The wheel stands 2.2 to 2.7 mm proud of the left button and 3.1 to 3.5 mm of the right one.

The buttons are not quite untouched: a loft's surface depends on all its sections, so moving the palm sections moves the button skin by up to 0.4 mm in height. The switch posts and button bosses follow it, because they're trimmed to the inside skin.

## Surface and wall, measured

The radius, crease and wall rows were measured on the first version, whose ends were flat caps, and have not been re-measured since: treat them as unchecked. The wall is drawn 2.4 mm along every section and the cavity stops where the outer skin is thinner than 12.8 mm.

| Measure | Default | Big hump, deep scoop | Low hump, shallow scoop | Hump forward, scoop back |
| --- | --- | --- | --- | --- |
| Smallest radius on the outer skin (`inspect.minimum_radius`) | not re-measured | not re-measured | not re-measured | not re-measured |
| Smallest radius along the curvature combs (6 iso curves each way) | not re-measured | not re-measured | not re-measured | not re-measured |
| Nose and tail tip creases (`inspect.continuity`) | not re-measured | not re-measured | not re-measured | not re-measured |
| Thinnest wall, sampled (see below) | not re-measured | not re-measured | not re-measured | not re-measured |

- The outer skin is one bicubic B-spline face through all of its sections (22 stations along the silhouette curves, densest at the two ends), so it has no seams of its own. `inspect.control_net_check` finds no control points out of place beyond its 0.2 mm print tolerance.
- The nose and tail close to a pinpoint (see the renders; the crease angles were not re-measured on this version, and the version before it ended in flat caps with 30° to 52° creases). Every other sharp edge is a cut: the button gaps, the base split and the bosses.
- The wall is sampled along 17 rays in each of 13 sections, 0.2 mm apart along each ray, from inside the cavity. Each run of material is corrected to square to the skin using the neighbouring rays. `inspect.thickness` could only reach a few points on these faces, so the sampled figures are the ones to rely on, to within about 0.2 mm. The wall is drawn 2.4 mm along each section, and comes out thinner where the skin leans.
- No zebra picture is shipped: this build's renderer can't draw surface analysis colours. A zebra check would be visual only anyway; the numbers above are the measured ones.

## Assembly direction

1. Heat-set the eight M2 inserts: three in the PCB bosses, three in the top shell's screw bosses (from below), and two in the button bosses under the top shell.
2. Fit the PCB with the sensor, switches, encoder and XIAO, and screw it to the base's bosses with three M2 x 4.
3. Put the scroll wheel's 3.5 mm shaft into the encoder and its 3 mm stub into the base bracket.
4. Lay each button's tab under its boss in the top shell and fit an M2 x 4 up through the tab.
5. Lower the top shell and buttons onto the base along −Z, then fit the three M2 x 6 from below.

## Parameters

| Name | Default | Range | Unit | What it drives |
| --- | --- | --- | --- | --- |
| `palm_peak_z` | 38 | 34 to 44 | mm | Crown height at the palm crest |
| `palm_peak_x` | −8 | −24 to 0 | mm | Where the crest sits along the mouse |
| `heel_full_z` | 2.2 | 1.8 to 3 | | How full the rear of the side profile is (2 is a plain ellipse) |
| `heel_full_w` | 2.0 | 1.8 to 3 | | How full the rear of the top outline is (2 is a plain ellipse) |
| `palm_width` | 70 | 66 to 72 | mm | Full width across the palm, at x = −11 |
| `shoulder` | 0.62 | 0.6 to 0.75 | | Shoulder fullness of each section |
| `hump_y` | 1.5 | 0 to 8 | mm | How far the crown leans to the thumb |
| `scoop_d` | 2.5 | 1 to 7 | mm | Thumb scoop depth |
| `scoop_x` | −4 | −16 to 8 | mm | Where the scoop sits |
| `bgap` | 0.5 | 0.3 to 0.8 | mm | Gap round each button; pick it from the [joinery fit-test plate](../joinery-fit-test-plate/)'s flat row |
| `open` | 0 | 0 to 1 | | Top and buttons lifted off |

## Print record and fit log

Recorded in `entry.json` under `print_record`. Fill in the printer, material and each result (slid, seated, snapped or cracked) after printing.

| Field | Value |
| --- | --- |
| Printer | not recorded yet |
| Material | PETG (proposed), 0.4 mm nozzle, 0.2 mm layers |
| Top Shell | On its flat lower rim, dome up, with tree supports inside: `inspect.overhang.report` measures 3574 mm² of inside roof and boss undersides past 45 degrees |
| Buttons | Standing on their lower edge, so the post, web and tab feet sit on the bed; 867 mm² of each inside roof is past 45 degrees and needs support |
| Base | Flat on its underside |
| Scroll Wheel | On its stub-side face, shaft up, with a small support under the 3 mm stub |

| Variant | Result |
| --- | --- |
| Buttons click at `bgap` 0.5 without rubbing the top shell | untested, awaiting print |
| Button posts meet the D2F plungers | untested, awaiting print |
| Top shell seats on the base and the three M2 screws pull it down | untested, awaiting print |
| Wheel turns in the bracket and drives the encoder | untested, awaiting print |
| Sensor tracks with the lens at 2.4 mm | untested, awaiting print |
| `palm_peak_z` 44, `scoop_d` 7 build: all of the above | untested, awaiting print |

## Hardware

| Part | Qty | Role |
| --- | --- | --- |
| `pixart-pmw3360-lm19-lsi` | 1 | Sensor and lens, through the base opening |
| `omron-d2f-01f` | 2 | Button switches |
| `alps-ec10e-encoder` | 1 | Scroll wheel encoder |
| `seeed-xiao-nrf52840` | 1 | Controller |
| `m2x4-socket-head-screw` | 5 | Three hold the PCB, two hold the button tabs |
| `m2x6-socket-head-screw` | 3 | Base to top shell, from below |
| `m2x3-heat-set-insert` | 8 | PCB, button and shell bosses |

M2 throughout, because the loads are a fingertip's and the bosses sit in a 2.4 mm wall. The base's counterbores keep the M2 x 6 heads flush and leave 1.9 mm under them.

## Checks

`python3 tools/check_entry.py --export library/asymmetric-ergonomic-mouse` must pass with SolidCraft 0.67.1. It rebuilds the model, walks every parameter to both ends of its range and back, and runs the frozen checks at the defaults, the two extreme shapes and with the top lifted off. The wheel and the reference parts are worked by hand. The lofted parts (top shell, buttons, base) have no closed-form volume, so their checks freeze a reviewed build to 0.1%; the shape test above covers what must not move.

## Saved files

- `asymmetric-ergonomic-mouse.json` and `build.json`: the native model and its build script.
- `asymmetric-ergonomic-mouse.3mf`: print-ready, made by `check_entry --export` and shipped in the release zip. The reference parts are in the model for fit, not for printing.
- `exploded-build.json`, `cutaway-build.json`: the exploded view, and the cutaway with the arrow along the assembly direction.

## Sources

- PixArt PMW3360DM-T2QU datasheet v1.30, Table 3 (a [copy](https://payda.krakow.pl/mpattachment/file/download/id/395)): lens reference plane to tracking surface 2.2 to 2.6 mm, 2.4 typical.
- [Omron D2F datasheet](https://www.farnell.com/datasheets/659393.pdf): body size, operating position, travel and force.
- [Alps Alpine EC10E1220505](https://hken.rs-online.com/web/p/mechanical-rotary-encoders/1726281): 12 pulses, 3.6 mm hollow shaft.
- [Seeed Studio XIAO nRF52840](https://wiki.seeedstudio.com/XIAO_BLE/): 21 x 17.8 mm.
- [Prusa Knowledge Base, Modeling with 3D printing in mind](https://help.prusa3d.com/article/modeling-with-3d-printing-in-mind_164135): there's no universal clearance, so test the button gap; overhangs past 45 to 60 degrees need support.
- The shape is original. A vertical-grip mouse was only a cue that hand posture drives the form; nothing was copied.

## Silhouette

The side profile is one crest at `palm_peak_x` that falls through a fixed front ramp into a rounded nose, and rises from the heel as a superellipse (`heel_full_z`). The top outline is one egg, widest at x = −11, with no waist (`heel_full_w`, `palm_width`). Both close to a point at each end. The front stays fixed because the wheel, switches and PCB sit under it: the crown is 29.5 mm at the wheel (x = 28), so the wheel top (29.9 mm) is about flush with the skin. Limits of the controls were tested one at a time and in the four shapes above. At every control at its limit there are no clashes and the seven base holes are identical; the one exception is all four new controls pushed to their narrowest at once, which leaves a 0.02 mm³ sliver touching the right switch.
