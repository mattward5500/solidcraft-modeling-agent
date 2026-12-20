# Adjustable friction hinge

**Teaches:** keeping a hinge's pivot and stops fixed while its width and spring stack change. Leaf A's two cheeks clasp Leaf B's 8 mm knuckle on a 4 mm shoulder screw. A stack of `nsp` disc springs sits on the shoulder under the screw's head; the Thumb Nut, with an M3 insert, runs on the screw's thread against the top cheek and draws the head up, so the springs press the cheeks onto the knuckle and the hinge holds any angle. The shoulder (20 mm) ends flush with the top cheek, so the knuckle stack is 20 mm less the springs' free height and the cheeks take up the difference. The stops are a web on Leaf A in the knuckle's band, whose faces are the planes Leaf B's faces reach at 45 degrees (closed) and 180 degrees (flat). Also shows:
- the web cut as an annulus less a wedge between those two planes;
- the gap where a leaf passes the other's knuckle (1 mm) sized from where the two leaves' faces cross at the closed stop (7.84 mm from the pivot).

![preview](preview.png)

![exploded](exploded-preview.png)

Status: `validated_cad` (builds, parameter walk and 36 frozen checks pass, every volume and box worked by hand, the swing checked with reference bodies for the screw and the springs across the full range). Not printed yet. **Holding torque is untested.**

## Saved files

- `adjustable-friction-hinge.json` and `build.json`: the native model and its build script, assembled.
- `exploded-build.json`: the Thumb Nut lifted 40 mm and Leaf B pulled 35 mm away.
- `poses/`: top views at the closed stop (45 deg), at 110 deg and at the flat stop (180 deg).
- `subassemblies/`: `leaf_a`, `leaf_b` and `nut` as build scripts; each carries the full parameter set.

## Subassemblies

| Subassembly | Parts | Interface |
| --- | --- | --- |
| `leaf_a` | Leaf A | Two cheeks, 14 mm, with 4.1 mm pivot holes; the stop web; two counterbored M3 holes |
| `leaf_b` | Leaf B | An 8 mm knuckle, 14 mm, with a 4.1 mm pivot hole; two counterbored M3 holes |
| `nut` | Thumb Nut | 14 x 9 mm, an M3 insert from below, a 1 mm recess for the shoulder |

## Parts

| Part | Body | Process | Notes |
| --- | --- | --- | --- |
| Leaf A | `Leaf A` | PETG, printed | 6 x 40 mm by `w`, two cheeks, the stop web |
| Leaf B | `Leaf B` | PETG, printed | 6 x 40 mm by `w`, the knuckle |
| Thumb Nut | `Thumb Nut` | PETG, printed | Turns on the M3 thread |

## Location and retention (kept separate)

| Joint | Located by | Held by |
| --- | --- | --- |
| Leaf B on Leaf A | The 4 mm shoulder through both cheeks and the knuckle (`pc`); the knuckle's ends on the cheeks' faces | The springs' force, set by the Thumb Nut |
| Angle | Friction on the knuckle's two faces | The stop web at 45 and 180 deg |
| Springs | On the shoulder, between the head and the bottom cheek | The head |
| Thumb Nut | On the screw's M3 thread, against the top cheek | The thread in its insert |

## Width and stack test: what follows and what stays

`w` sets the leaves' width; `nsp` sets the springs' free height (0.6 mm each), the knuckle stack (20 mm less that) and the cheeks. The pivot axis, the knuckle (8 mm), the stops (45 and 180 deg) and the leaves' section stay the same.

| `w` | `nsp` | Springs | Knuckle stack | Each cheek | Leaf A | Leaf B | Overlaps, 45 to 180 deg |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 24 | 2 | 1.2 mm | 18.8 mm | 5.4 mm | 6845.255 mm³ | 5567.557 mm³ | none |
| 30 (default) | 4 | 2.4 mm | 17.6 mm | 4.8 mm | 7827.864 mm³ | 6726.457 mm³ | none |
| 40 | 6 | 3.6 mm | 16.4 mm | 4.2 mm | 9583.073 mm³ | 8657.958 mm³ | none |

| Closed (45 deg) | 110 deg | Flat (180 deg) |
| --- | --- | --- |
| ![closed](poses/closed.png) | ![open](poses/open-110.png) | ![flat](poses/flat.png) |

Reference bodies were added for the screw's head, shoulder and thread and the spring stack, and `inspect.clearance` run at 45, 46, 50, 60, 90, 120, 150, 170, 179 and 180 deg (and at 45, 90 and 180 deg for both ends of the test): nothing overlaps anywhere in the swing. To see the swing's own clearance, Leaf B's knuckle (inside 7.5 mm) was cut away in that check, leaving the cheek faces aside: Leaf B touches the stop web at exactly 45 and 180 deg, is 0.34 mm clear at 50 deg and 0.13 mm at 179 deg, and keeps 0.5 mm from the cheeks in between. The Thumb Nut keeps 1 mm from Leaf B at every angle; the shoulder clears every pivot hole by `pc`/2.

## Parameters

| Name | Default | Range | Unit | Source |
| --- | --- | --- | --- | --- |
| `w` | 30 | 24 to 40 | mm | Width and stack test |
| `nsp` | 4 | 2 to 6 | | Width and stack test (1.2 to 3.6 mm of springs) |
| `ang` | 110 | 45 to 180 | deg | The stops |
| `pc` | 0.1 | 0.05 to 0.3 | mm | fit-test-coupon running fit |

## Print orientation

- **Leaf A** and **Leaf B:** flat on a plate face (the saved print face); the cheeks, knuckle and web then lie on their sides and need a little support under them. Standing each leaf on its bottom edge prints them round with flat friction faces, at the cost of a tall, thin print.
- **Thumb Nut:** recess down.

## Assembly sequence

1. Heat-set an M3 x 5.7 insert in the Thumb Nut from below, past the 1 mm recess.
2. Put `nsp` disc springs on the shoulder screw under its head, alternating (cone to cone).
3. Set Leaf B's knuckle between Leaf A's cheeks and push the screw up through all three.
4. Run the Thumb Nut onto the thread until it seats on the top cheek, then on until the hinge holds the angle you want.

## Hardware

| Part | Qty | Role |
| --- | --- | --- |
| `4x20-shoulder-screw-m3` | 1 | Pivot (new in the inventory) |
| `8x4.2x0.4-disc-spring` | `nsp` (4) | Friction stack (new in the inventory) |
| `m3x5.7-heat-set-insert` | 1 | In the Thumb Nut |

## Checks

`python3 tools/check_entry.py --export library/adjustable-friction-hinge`: **PASS** with SolidCraft 0.67.1 on 2026-12-20. The build rebuilds, every parameter was walked to both ends of its range and back with no failing feature and every sketch at 0 dof, and 36 frozen checks pass (all three parts at the defaults, at both ends and the middle of the width and stack test at 45, 110 and 180 deg, all-max and all-min). `inspect.interference` finds nothing between the parts.

Every volume and box is worked by hand (hand.py): each band along the pivot is a plate, a disc or an annulus; the stop wedge's share of the annulus is a triangle and a circular segment; Leaf B's box comes from its corners after the turn.

## Sources and assumptions

- Shoulder screw: [Zoro STR601M4X20](https://www.zoro.com/ampg-shoulder-screw-5g6g-thr-sz-45mm-thr-lg-20-mm-shoulder-lg-18-8-stainless-steel-str601m4x20/i/G6458238/), 4 mm x 20 mm shoulder (+0.25/-0 mm), M3 x 4.5 mm thread, socket head 6 x 3 mm.
- Disc spring: [Zoro M36300.084.0004](https://www.zoro.com/zoro-select-disc-springs-a-heavy-8x42x04mm-pk50-m363000840004/i/G2647368/), 8 x 4.2 x 0.4 mm, 0.6 mm free height, DIN 2093 A (the listing swaps its inner and outer diameters).
- M3 insert from hardware/INVENTORY.md; the pivot fit from fit-test-coupon.
- **Assumed:** 6 mm leaves 40 mm long, a 7 mm knuckle radius, an 8 mm knuckle, stops at 45 and 180 deg, and a 1 mm recess for the shoulder's rise (six springs at 0.15 mm each); the rest is original.

## Known limits

- **Untested:** holding torque (the springs' deflection and the printed faces' friction are not measured), wear of the faces, creep of the printed cheeks under the springs' load.
- The Thumb Nut engages 3.5 mm of the 4.5 mm thread at first, more as it is tightened.
- Not printed yet.
