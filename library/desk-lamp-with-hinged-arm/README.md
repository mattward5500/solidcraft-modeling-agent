# Desk lamp with hinged arm

**Teaches:** a posed multi-part assembly with friction hinges. Three lap joints, each clamped by one M3 screw into a heat-set insert, carry the pose (`a1`, `a2`, `a3`) and the link lengths as parameters. The head is built hanging straight down and turned about its pivot, so one angle drives its tilt.

![preview](preview.png)
![exploded](exploded-preview.png)

Status: `validated_cad` (builds, parameter walk and frozen checks pass). Nothing is print tested, and no friction, tipping or thermal claim is made.

## Parts

| Part | Body | Process | Notes |
| --- | --- | --- | --- |
| Weighted base | `Base` | printed | Disc with an underside recess for the cover, a weight pocket above it, a hinge tab for arm 1 and a cable channel to the rim |
| Base cover | `Base Cover` | printed | Closes the pocket; four counterbored M3 holes |
| Arm 1 | `Arm 1` | printed | Layer 1, obround link with a cable channel |
| Arm 2 | `Arm 2` | printed | Layer 2, obround link with a cable channel |
| Lamp head | `Lamp Head` | printed | Cup with 8 mm back wall, six vents, a cable hole, a pocket for the LED star and a hinge tab |
| LED star | `LED Star` | bought, envelope only | Generic 20 mm star board, **assumed dimensions** |
| Hinge screws | 3 x M3 x 10 | bought | `m3x10-socket-head-screw` |
| Cover and LED screws | 6 x M3 x 6 | bought | `m3x6-socket-head-screw` |
| Inserts | 9 x M3 x 5.7 | bought | `m3x5.7-heat-set-insert`: 4 base, 3 hinges, 2 LED |

## Location and retention (kept separate)

| Joint | Located by | Held by |
| --- | --- | --- |
| Cover to base | Cover disc in its recess, `cover_clear` per side | Four M3 x 6 into inserts on the bolt circle |
| Arm 1 to base tab | The screw shank in the 3.4 mm bore, and the faces of the two layers | One M3 x 10 into an insert in the tab |
| Arm 2 to arm 1 | Same | One M3 x 10 into an insert in arm 1 |
| Head to arm 2 | Same | One M3 x 10 into an insert in the head tab |
| LED star to head | Star in its pocket (`led_pocket_clear`) | Two M3 x 6 into inserts in the head back wall |

Friction at each hinge comes from the screw closing the `hinge_gap` between layers. The model keeps the gap open (0.2 mm) so the faces do not touch in CAD. Whether that gives a useful friction is untested; a washer or a different gap may be needed.

## Shared parameters

- `arm_w`: link width, hinge boss diameter and head tab width.
- `arm_t`, `hinge_gap`: set the three X layers and so every screw and insert position (`x1`, `x1o`, `x2`, `x2o`).
- `link1_len`, `link2_len`, `a1`, `a2`: set the pivots `p2` and `p3`, and with them both links, the channels and the head tab.
- `a3`: tilts the head about `p3`.
- `insert_*`, `boss_wall`: every insert hole and insert body.
- `bolt_r` (from `pocket_d`): the four cover screws, the cover diameter and the recess.

## Parameter limits worth knowing

SolidCraft does not enforce ranges. The interference sweep found one coupling: keep `a3 - a2` at or below 90 deg. At 100 deg the head still cleared arm 2 with a 56 mm head; at 110 deg it clashed (110 mm3). `insert_len` is limited to 5.5 to 6 mm because the screw tips need that much hole.

## Print orientation and splits

- Base: bottom face down. The weight pocket ceiling is a 80 mm bridge, so it needs support or a long bridge. Accepted trade-off to keep the tab printed in one piece.
- Cover: print flipped, counterbored face up (the model's `print_face` is the outer face; flip it in the slicer).
- Arms: lie flat on the inner face (the one facing the hinge gap), counterbore and channel facing up.
- Head: open front face down, tab pointing up. The LED screws then run vertically.
- Split lines: base / cover on the pocket; each link is one part. Layer direction is across the 8 mm thickness of the links; no strength claim is made.

## Assembly sequence

1. Heat-set the nine inserts: four in the base, one in the tab, one in arm 1, one in the head tab, two in the head back wall.
2. Fix the LED star in the head with two M3 x 6.
3. Pull the LED wires through the cable hole and along the arm 2 channel.
4. Screw head to arm 2 (M3 x 10 into the head tab insert) and arm 2 to arm 1 (M3 x 10 into arm 1).
5. Screw arm 1 to the base tab (M3 x 10). Tighten each hinge until the pose holds.
6. Add the weights to the pocket, then fit the cover with four M3 x 6.

## Cable

Each link and the base have an open channel (`cable_w` by `cable_d`) on the outer face. There is no cover on the channels, so the cable is held with tape or a clip. Strain relief and the cable's bend radius at the hinges are not designed.

## Checks

Expected values are worked out by hand in `entry.json` and match the build.

| Check | Expected | Measured | Result |
| --- | --- | --- | --- |
| Arm 1 volume | 12895.6 mm3 | 12895.574 | pass |
| Arm 2 volume | 11864.4 mm3 | 11864.372 | pass |
| Base cover volume | 38822.3 mm3 | 38822.404 | pass |
| LED star volume | 473.56 mm3 | 473.601 | pass |
| Insert volume | 54.44 mm3 | 54.438 | pass |
| Base volume | 79990.4 mm3 by hand (channel edge curvature not worked) | 79991.165 | pass |
| Arm 1 bounding box | z 39 to 165.763 | same | pass |
| Interference, all bodies | 0 beyond the declared press fits | 0 | pass |
| Declared overlaps | 9 insert press fits (D1 4.6 in D3 4.0) | 9 | intended |
| Every parameter at min, max, default | no failing feature, every sketch 0 dof | passes | pass |
| Interference at 13 combined extreme poses and sizes | 0 | 0 except a3 - a2 of 110 deg or more | see limits |

Not checked: tipping. The head reaches about 150 mm from the base axis on a 55 mm radius base, so the pocket has to be filled with a counterweight sized to the head. No mass is claimed. Not checked: LED heat in PETG, hinge friction, or the strength of the 8 mm links.

## Sources and assumptions

- Inserts: CNC Kitchen M3 Standard table, https://3djake.com/cnc-kitchen/threaded-inserts-m3-standard (D1 4.6, D3 4.0, L 5.7, W 1.6).
- Screws: ISO 4762 and ISO 273 normal clearance from SolidCraft's hole tables.
- Clearances: from [fit-test-coupon](../fit-test-coupon/); proposed defaults until the coupon is printed.
- **LED star: not confirmed.** Diameter 20 mm, thickness 1.6 mm, hole pitch 12 mm and hole 3.4 mm are assumptions for a generic star board. No datasheet could be read in this session. Measure the module you buy, or replace these four parameters from its datasheet.
- Screw seating uses numeric pick points taken from the default pose. The rigid joints keep them seated when parameters change, but if the pose changes a lot, re-seat them with `parts.insert`.

## Reuse

[screw-and-insert-bosses](../screw-and-insert-bosses/) for the insert hole, counterbore and screw seating, [fit-test-coupon](../fit-test-coupon/) for clearances, [hinged-box-with-latch](../hinged-box-with-latch/) for the idea of a knuckle on its own layer, [lofted-freeform-shell](../lofted-freeform-shell/) and [speaker-driver-mount](../speaker-driver-mount/) for the datasheet-in-parameters habit.
