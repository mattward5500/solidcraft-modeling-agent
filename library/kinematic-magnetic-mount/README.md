# Kinematic magnetic mount

**Teaches:** making an exactly constrained (kinematic) mount parametric. Three steel balls in the Top Plate sit in three radial 90° V-grooves in the Base Plate, 120° apart: each ball touches its groove's two flanks, so six contacts fix the six degrees of freedom once and the top drops back to the same place every time. A ball sits r√2 above a 90° groove's root, so each ball's seat height, its pocket depth and the plates' gap all follow from the groove depth and `gap`; `plate_d` moves the ball circle out without changing any of them. Also shows:
- three magnet pairs between the grooves, pulling the plates square across a set gap;
- the seat checked with sphere reference bodies for the balls.

![preview](preview.png)

![exploded](exploded-preview.png)

Status: `validated_cad` (builds, parameter walk and 10 frozen checks pass, every volume and box worked by hand, the balls and magnets checked seated at all five cases). Not printed yet. **Repeatability and holding force are untested.**

## Saved files

- `kinematic-magnetic-mount.json` and `build.json`: the native model and its build script.
- `exploded-build.json`: the same build with the Top Plate lifted 30 mm.
- `subassemblies/`: `base` and `top` as build scripts; each carries the full parameter set.

## Subassemblies

| Subassembly | Parts | Interface |
| --- | --- | --- |
| `base` | Base Plate | Three V-grooves, three magnet pockets, three counterbored M3 mounting holes |
| `top` | Top Plate (with three balls and three magnets) | Three ball pockets and three magnet pockets underneath, three M3 inserts on top for the payload |

## Parts

| Part | Body | Process | Notes |
| --- | --- | --- | --- |
| Base Plate | `Base Plate` | PETG, printed | `plate_d` across, 8 mm thick; grooves 3.5 mm deep, 7 mm wide at the face, 14 mm long |
| Top Plate | `Top Plate` | PETG, printed | `plate_d` across, 8 mm thick; ball pockets 8.1 mm across, 4.66 mm deep at the defaults |

## Location and retention (kept separate)

| Joint | Located by | Held by |
| --- | --- | --- |
| Top Plate on the Base Plate | Each ball on its groove's two flanks (six contacts) | Three magnet pairs across `gap` and gravity |
| Each ball in the Top Plate | Its 8.1 mm pocket, its top on the pocket's floor | Glue (the pocket holds 0.66 mm past the ball's equator at the defaults) |
| Each magnet | Its 6.2 mm pocket, flush with the face | Glue |
| Base Plate on a surface | Three counterbored holes | Three M3 screws into the surface (not supplied) |

## Plate size test: what follows and what stays

`plate_d` sets the ball circle (`plate_d`/2 - 12 mm) and the mounting circle (half of it). The groove section, the ball seat (2.16 mm above the base's face), the ball pockets and the magnets' gap stay the same.

| `plate_d` | Ball circle radius | Base Plate (mm³) | Top Plate (mm³) | Gap between magnets | Balls on their grooves |
| --- | --- | --- | --- | --- | --- |
| 60 | 18 mm | 21504.373 | 21473.376 | 1.5 mm | touching, no overlap |
| 80 (default) | 28 mm | 39097.292 | 39066.295 | 1.5 mm | touching, no overlap |
| 120 | 48 mm | 89362.774 | 89331.777 | 1.5 mm | touching, no overlap |

Checked with `inspect.clearance` on reference bodies: three 8 mm spheres at their seated centres and six 6 x 2 mm magnet discs. At each size, and at all-max (`gap` 2 mm) and all-min (`gap` 1 mm), every ball touches the Base Plate and the floor of its pocket with no overlap, every magnet sits flush, and each magnet pair and the two plates are exactly `gap` apart.

## Parameters

| Name | Default | Range | Unit | Source |
| --- | --- | --- | --- | --- |
| `plate_d` | 80.0 | 60.0 to 120.0 | mm | Plate size test runs 60, 80 and 120 mm |
| `gap` | 1.5 | 1.0 to 2.0 | mm | Proposed: 1.5 mm keeps the balls 0.66 mm past their pockets' rims while the magnets still pull across a small gap |
| `ball_clear` | 0.1 | 0.05 to 0.2 | mm | fit-test-coupon slip fit, the balls glued |
| `mag_clear` | 0.2 | 0.1 to 0.3 | mm | As gridfinity-bin-and-baseplate's magnet pockets, the magnets glued |

## Print orientation

- **Base Plate:** underside down; the grooves open upward and their 45° flanks print without support.
- **Top Plate:** underside (mating face) down; the ball and magnet pockets open to the bed, the inserts' holes face up.

## Assembly sequence

1. Heat-set three M3 x 5.7 inserts into the Top Plate's top.
2. Glue three magnets flush into each plate, all with the same pole facing out of the Base Plate and the opposite pole out of the Top Plate, so each pair attracts.
3. Glue a ball into each pocket of the Top Plate, pressed to the pocket's floor.
4. Screw the Base Plate to its surface (three M3), then set the Top Plate on: it drops into place.

## Hardware

| Part | Qty | Role |
| --- | --- | --- |
| `8mm-steel-ball` | 3 | Kinematic contacts (new in the inventory) |
| `6x2-disc-magnet` | 6 | Three in each mating face |
| `m3x5.7-heat-set-insert` | 3 | Payload mounting in the Top Plate |

Plus three M3 screws, of a length for the surface, to mount the Base Plate.

## Checks

`python3 tools/check_entry.py --export library/kinematic-magnetic-mount`: **PASS** with SolidCraft 0.67.1 on 2026-12-20. The build rebuilds, every parameter was walked to both ends of its range and back with no failing feature and every sketch at 0 dof, and 10 frozen checks pass (both plates at the defaults, `plate_d` 60 and 120, all-max and all-min). `inspect.interference` finds nothing between the parts.

Every volume and box is worked by hand (hand.py): each plate is its disc less three grooves (a 90° groove's section is its depth squared, times its length), three ball pockets of `ball_d` - (`gap` + r - (r√2 - 3.5 mm)) depth, three magnet pockets and three screw or insert holes.

## Sources and assumptions

- 8 mm ball: [McMaster-Carr 9292K45](https://www.mcmaster.com/9292K45/), wear-resistant 52100 alloy steel, 8 mm -0.0025 to 0.0025 mm, Rockwell C60.
- Magnets: [JC Magnetics JCN52-DSC6-2](https://www.jc-magnetics.com/6mmx2mm-magnet-disc-N52), 6 x 2 mm N52, about 1.66 lbf to a steel plate in contact.
- Maxwell kinematic coupling: three balls in three V-grooves on radii 120° apart. A ball of radius r in a groove of included angle 2a sits r/sin(a) above the root.
- M3 socket head screws (ISO 4762), M3 x 5.7 inserts and clearances from hardware/INVENTORY.md and [fit-test-coupon](../fit-test-coupon/).
- **Assumed:** groove depth 3.5 mm, groove length 14 mm, 12 mm edge inset, 8 mm plates; balls and magnets glued.

## Known limits

- **Untested:** repeatability, holding force (the 1.66 lbf figure is for one magnet on steel in contact, not magnet to magnet across 1 to 2 mm), and wear of printed groove flanks under steel balls. For repeated use, steel dowel pins or rods glued along each groove would last longer than printed flanks.
- Not printed yet.
