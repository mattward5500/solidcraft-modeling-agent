# Clevis with captive printed pin

**Teaches:** a pin joint whose printed pin is the replaceable part, with insertion, retention and pivot clearance each worked out as numbers. The pin has a head on one side and a split tip with two barbs on the other. Pushed in, the barbs' ramps squeeze the two prongs together through the holes; past the far cheek they spring out and their square faces hold the pin in. Squeeze the barbs and push, and the pin comes out, so a worn or broken pin is a small reprint, not a new hinge.

- `insert_deflection`, `slot_w`, `insert_strain_pct` and `engagement` are derived parameters, so changing the pin, barbs or clearance shows at once how far the prongs bend, how hard that is on the plastic and how much the barbs hold.
- The link's eye sits `swing_c` (1 mm) over the clevis base, so the link turns through 180 deg without touching it.
- The pin prints on its side, on a 0.3 mm flat, so its length runs along the layers. A pin printed standing up breaks along a layer line.

![preview](preview.png)

| Exploded | Cutaway: the pin goes in along +X |
| --- | --- |
| ![exploded](exploded-preview.png) | ![cutaway](cutaway.png) |

![cutaway home](cutaway-home.png)

The second cutaway is a section through the pin axis, seen from above, with the pin home: the split runs from the near (left) cheek's inner face to the tip, and the barbs sit past the right-hand cheek.

Status: `validated_cad` (builds, parameter walk and 19 frozen checks pass, every volume and box worked by hand). **Not printed: every fit in the fit log is untested, awaiting print.**

## When to use it, and when not

**Use it** for a printed pivot that has to come apart: a hinge, a linkage, a kickstand, a door on a fixture. It suits light loads, pins of 4 to 8 mm and joints serviced by hand, and it makes the pin the part that wears.

**Don't use it** where the joint carries a real load or a shock, turns all day, or must not come apart by accident: use a steel shoulder screw or dowel there (`4x20-shoulder-screw-m3` and `4x12-dowel-pin` are in the hardware inventory). It is also a poor choice below a 4 mm pin, where the prongs get too thin to print well, and where nobody can reach the far side to squeeze the barbs.

## Saved files

- `clevis-with-captive-printed-pin.json` and `build.json`: the native model and its build script, at the defaults.
- `print-build.json`: the same build, then a 3MF with every part laid on its print face. Run it from this folder with `solidcraft run print-build.json --script-relative`; it writes `clevis-with-captive-printed-pin-print.3mf` (not in git). The release zip's `.3mf` is the assembled model.
- `exploded-build.json`: the clevis lifted off the Host Plate, the link above it, and the pin drawn out along its axis.
- `cutaway-build.json`: the cutaway, with the top half cut off, the pin drawn out in line with its holes and an arrow along its assembly direction.
- `subassemblies/`: `fixed`, `link` and `pin` as build scripts, each with the full parameter set.
- `tongue-test/`: before (`tongue_t` 6) and after (10), both with the link at 30 deg.
- `hand.py`: the hand calculation of every frozen check (`python3 hand.py tongue_t=10`).

## Assembly direction

The pin goes in along +X, head last, from the near cheek. Turn it first so its flat faces down and the barbs point along Y. The barbs' 30 deg ramps meet the near cheek's hole, squeeze the prongs together, and stay squeezed through the link's eye and the far cheek; past it they spring out 0.3 mm (`pin_play`) beyond the cheek's face. It comes out the same way back, with the barbs pinched.

## Layout

X runs along the pin axis, Y across, Z up from the Host Plate's top face. The pin axis is at Y 0, Z `zp` (11.8 mm at the defaults). The cheeks stand either side of X 0, `gap` apart (the link's thickness plus `side_c` each side). The pin's head is on the −X side.

## Subassemblies

| Subassembly | Parts | Interface |
| --- | --- | --- |
| `fixed` | Host Plate, Clevis | Clevis base on the Host Plate: two M3 x 8 down through counterbores into M3 x 5.7 inserts |
| `link` | Link | Between the cheeks on the pin; a second eye at its far end for the next joint |
| `pin` | Pin | Through both cheeks and the link's eye, head on the near cheek, barbs past the far cheek |

## Parts

| Part | Body | Process | Notes |
| --- | --- | --- | --- |
| Host Plate | `Host Plate` | printed | Stands in for the part the clevis mounts on: 24.6 x 42.6 x 10 mm with two 4.0 mm insert holes, 7 mm deep |
| Clevis | `Clevis` | printed | 14.6 x 32.6 x 5 mm base with two counterbored M3 holes; two 4 mm cheeks with rounded tops round 5.6 mm pin holes |
| Link | `Link` | printed | 6 mm thick, 11.6 mm wide, 30 mm eye to eye, a 5.6 mm hole in each eye |
| Pin | `Pin` | printed | 5 mm pin with a 9 mm x 2.5 mm head; split 1.57 mm wide from the near cheek's inner face to the tip; two barbs 0.7 mm high, 2 mm wide, 30 deg ramps; 0.3 mm flat along its underside |

## Location, retention and clearance (kept separate)

| Joint | Located by | Held by | Clearance |
| --- | --- | --- | --- |
| Clevis to Host Plate | Its base on the plate, the two screws | Two M3 x 8 into inserts | 3.4 mm clearance holes |
| Pin in the cheeks | The two cheek holes | Head on the near cheek, barbs past the far cheek | `pin_c` 0.3 mm radial; `pin_play` 0.3 mm axial |
| Link on the pin | The pin | The cheeks either side | `pin_c` 0.3 mm radial; `side_c` 0.3 mm each side; eye 1 mm over the base |

**Insertion.** Each barb's outer corner (2 mm wide, 3.2 mm from the axis) has to pass a 2.8 mm radius hole, so each prong bends in 0.58 mm (`insert_deflection`). The split is 1.57 mm wide, which leaves 0.2 mm between the prongs at full bend. Each prong is 1.72 mm thick and 10.9 mm long, so the root strain going in is about 1.27 % (`insert_strain_pct`, 1.5 t y / L²). Compare it with what your filament takes. A shorter prong (thin link, thin cheeks) raises it: `tongue_t` 4 with `cheek_t` 3 gives 2.4 %.

**Retention.** Home, each barb overlaps the far cheek by `engagement` = `barb_h` − `pin_c` = 0.4 mm. At the far ends of the ranges it gets small: `pin_c` 0.45 with `barb_h` 0.5 leaves 0.05 mm. Keep `barb_h` at least 0.3 mm over `pin_c`.

**Pivot clearance.** The link's eye clears the base by 1 mm at every angle, so it turns from −90 to 90 deg (and past that until the link's bar meets the base). `inspect.interference` finds nothing at −90, −45, 0, 30 and 90 deg.

**The split carries load.** It runs through the link's eye. At swing 0 the link pulls along Z, across both prongs, which share it. Swung to 90 deg the link pushes along Y, so one prong takes the load and can bend towards the other. That's a reason to keep this joint to light loads.

## Tongue test: what changes and what stays

`tongue_t` 6 before, 10 after.

| Before | After |
| --- | --- |
| ![before](tongue-test/t6.png) | ![after](tongue-test/t10.png) |

**Changes:** the cheeks move out 2 mm each, so the clevis base widens from 14.6 to 18.6 mm and the Host Plate with it. The pin's shank and its split get 4 mm longer, and the barbs move out with the far cheek. The prongs get longer too, so `insert_strain_pct` falls from 1.27 % to 0.68 %. The link gets thicker.

**Stays the same:** the pin diameter, every hole (5.6 mm), the barbs' shape, the split's width (1.57 mm), the head, the engagement (0.4 mm), the pin axis height (11.8 mm), the mounting screws' spacing (22.6 mm) and the link's outline seen along the pin. Frozen checks at `tongue_t` 10 hold the clevis, link and pin, and `inspect.interference` finds nothing there at 30 deg.

## Parameters

| Name | Default | Range | Unit | Source |
| --- | --- | --- | --- | --- |
| `pin_d` | 5 | 4 to 8 | mm | Proposed default |
| `pin_c` | 0.3 | 0.15 to 0.45 | mm | Prusa's starting gap for moving parts; set it from the fit-test plate |
| `tongue_t` | 6 | 4 to 12 | mm | Proposed default |
| `side_c` | 0.3 | 0.2 to 0.6 | mm | Prusa's starting gap |
| `cheek_t` | 4 | 3 to 6 | mm | Proposed default |
| `barb_h` | 0.7 | 0.5 to 0.9 | mm | Proposed default; check `engagement` and `insert_strain_pct` |
| `barb_w` | 2 | 1.5 to 3 | mm | Proposed default; wider barbs bend the prongs further |
| `lead_a` | 30 | 20 to 45 | deg | As snap-fit-latch |
| `pin_play` | 0.3 | 0.1 to 0.6 | mm | Proposed default |
| `pin_flat` | 0.3 | 0.2 to 0.5 | mm | Proposed default |
| `link_l` | 30 | 20 to 60 | mm | Proposed default |
| `swing` | 0 | −90 to 90 | deg | Checked at −90, −45, 0, 30, 90 |
| `pin_out` | 0 | 0 to 1 | | Pose for the insertion cutaway |

## Print record and fit log

Recorded in `entry.json` under `print_record`. Fill in the printer, material and each result (slid, seated, snapped or cracked) after printing.

| Field | Value |
| --- | --- |
| Printer | not recorded yet |
| Material | PETG or PLA (proposed), 0.4 mm nozzle, 0.2 mm layers |
| Pin | On its side, on the flat, so its length is in the layers. The split and barbs then stand straight up off the bed. |
| Clevis | On its base. The pin holes print as horizontal holes; note in the fit log if their tops sag. |
| Link | On one side face, so the eyes print as vertical holes. |
| Host Plate | On its bottom face. |

| Variant | Result |
| --- | --- |
| Pin in by hand, `pin_c` 0.3 (default): slides in and snaps? | untested, awaiting print |
| Barbs hold: pull the pin back by its head | untested, awaiting print |
| Pin out: squeeze the barbs and push, without cracking a prong | untested, awaiting print |
| Link swings −90 to 90 deg, `side_c` 0.3: free or binding? | untested, awaiting print |
| Pin in and out 10 times: any prong cracked? | untested, awaiting print |
| `pin_c` 0.2 and 0.4 variants: which runs free without rattle? | untested, awaiting print |

Set `pin_c` and `side_c` from the joinery fit-test plate on the same printer before printing this. One clearance does not suit every printer and filament, which is Prusa's point.

## Assembly order

1. Heat-set the two inserts in the Host Plate.
2. Screw the clevis base down with two M3 x 8 through its counterbores.
3. Stand the link between the cheeks with its eye on the pin holes.
4. Turn the pin so its flat faces down and the barbs point sideways (Y), as in the cutaway. Push it in from the near side (−X), split tip first, through the near cheek, the link and the far cheek, until the barbs snap out past the far cheek.
5. Swing the link through its travel.

To replace the pin: pinch the two barbs together where they stand out past the far cheek (fine pliers or fingers), push the tip back through the cheek, and pull the pin out by its head. Push a new one in.

## Hardware

| Part | Qty | Role |
| --- | --- | --- |
| `m3x8-socket-head-screw` | 2 | Clevis base to the Host Plate |
| `m3x5.7-heat-set-insert` | 2 | In the Host Plate |

M3 because the clevis base carries the joint's whole load into the part it mounts on. The pin itself is printed and needs no hardware.

## Checks

`python3 tools/check_entry.py --export library/clevis-with-captive-printed-pin` passes with SolidCraft 0.67.1 (2026-12-20). It rebuilds the model, walks every parameter to both ends of its range and back with no failing feature and every sketch at 0 dof, and runs 19 frozen checks: every body at the defaults; the link at −90 and 90 deg; clevis, link and pin at `tongue_t` 10, at `pin_d` 6, and at the large-pin and small-pin extremes; and the pin drawn out. Every volume and box was worked by hand in `hand.py` (cylinders, circular segments for the flat, the split strip and the barb polygons) and matches the build.

| Part | Volume (mm³) | Box at the defaults (mm) |
| --- | --- | --- |
| Host Plate | 10303.671 | x −12.3 to 12.3, y −21.3 to 21.3, z −10 to 0 |
| Clevis | 3153.318 | x −7.3 to 7.3, y −16.3 to 16.3, z 0 to 18.1 |
| Link | 2426.538 | x −3 to 3, y −5.8 to 5.8, z 6 to 47.6 |
| Pin | 355.038 | x −9.8 to 9.212, y −4.5 to 4.5, z 9.6 to 16.3 |

`inspect.interference` finds nothing at the defaults, at swing −90, −45, 30 and 90, at the large and small extremes, or with the pin drawn out. Partly drawn out (`pin_out` 0.12 and 0.5), the barbs overlap a cheek or the link: that is where the prongs bend, which a rigid model can't show.

## Sources and assumptions

- Print fit: [Prusa Knowledge Base, Modeling with 3D printing in mind](https://help.prusa3d.com/article/modeling-with-3d-printing-in-mind_164135): start at about 0.3 mm for parts that move, no single value fits every printer, print a test.
- Prong strain: strain = 1.5 t y / L² for a constant rectangular cantilever, from Bayer MaterialScience, *Snap-Fit Joints for Plastics, A Design Guide* (as [snap-fit-latch](../snap-fit-latch/)). A prong is a part-round section, so this is an estimate.
- M3 x 5.7 insert hole 4.0 mm (CNC Kitchen table) and M3 screw head and clearance (ISO 4762, ISO 273), from [hardware/INVENTORY.md](../../hardware/INVENTORY.md).
- **Assumed:** every printed size is original; the pin, head, barb and wall sizes are proposed defaults.

## Known limits

- The pin is plastic: it creeps under a steady load and wears in the link's eye. For a working joint use a steel pin.
- The split runs through the link's eye; a sideways load bends one prong towards the other.
- Insertion and removal strain is an estimate from a straight-beam formula; the real prong is part-round and the barbs stiffen its tip.
- The barbs' hold depends on `barb_h` − `pin_c`; a looser print holds less.
- The Host Plate is a stand-in. On a real part, keep at least 1.6 mm of wall round each insert (CNC Kitchen table) and the screws' spacing.
- Not print tested.
