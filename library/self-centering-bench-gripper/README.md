# Self-centering bench gripper

**Teaches:** keeping two moving parts synchronised and centred by driving both from one gear. The pinion's axis is the datum (X = Y = 0). Rack A runs at +Y and rack B, which is rack A turned half a turn about Z, at -Y. Turning the pinion moves them by equal and opposite amounts, so the pad faces always sit at X = -`opening`/2 and +`opening`/2. Also shows:
- an involute pinion and rack drawn as parametric polylines from the standard basic rack, with the pinion's drawn angle following `opening` so every parameter case is drawn in mesh;
- backlash checked as the nearest distance between the pinion and each rack at many openings, with a control that proves the check catches a clash;
- replaceable jaw pads located by a pocket over a post and held by one screw.

![preview](preview.png)

![exploded](exploded-preview.png)

Status: `validated_cad` (builds, parameter walk and 38 frozen checks pass, every volume and box worked by hand, gear mesh checked at nine openings). Not printed yet.

## How it works

The knob under the housing turns the pinion through a hex on its lower shaft. Turning it clockwise (seen from above) moves rack A to +X and rack B to -X, opening the pads; anticlockwise closes them. One turn of the pinion moves each rack by its pitch circumference, 94.25 mm, so the whole 10 to 70 mm range takes about 115 degrees of knob turn. The end walls stop the racks at openings of about 3.4 mm and 72 mm.

## Subassemblies

Each is saved as an editable design in `subassemblies/` (`<name>.json`) with its build script (`<name>.build.json`); every script carries the full parameter set.

| Subassembly | Parts | Interface |
| --- | --- | --- |
| `housing` | Base, Cover | Cover on the walls with four M3 x 10 into corner inserts; floor and cover bores carry the pinion's shafts |
| `drive` | Pinion, Knob | Knob on the pinion's 8.5 mm hex, seated on the shaft's shoulder, one M3 x 8 into an insert in the hex end |
| `jaw-a` | Rack A, Pad A | Rack on the floor between the pinion and the +Y wall; pad on the rack's post |
| `jaw-b` | Rack B, Pad B | Rack A's parts turned half a turn |

## Parts

| Part | Body | Process | Notes |
| --- | --- | --- | --- |
| Base | `Base` | PETG, printed | Floor with the lower shaft bore, side walls, end walls (the travel stops), two feet under the ends, four corner inserts |
| Cover | `Cover` | PETG, printed | Plate over the racks and pinion, two post slots, the upper shaft bore, four screw holes |
| Pinion | `Pinion` | PETG, printed | 20 tooth module 1.5 gear, 10 mm shafts above and below, 8.5 mm hex at the bottom with an insert |
| Knob | `Knob` | PETG, printed | 64 mm disc with a hex socket and a counterbored screw hole |
| Rack A, Rack B | `Rack A`, `Rack B` | PETG, printed | 13 teeth each, with a post rising through the cover and an insert in its top |
| Pad A, Pad B | `Pad A`, `Pad B` | PETG or TPU, printed | Jaw pads with a pocket over the post and a counterbored screw from the top |

## Location and retention (kept separate)

| Joint | Located by | Held by |
| --- | --- | --- |
| Racks | The floor, the side wall behind (`side_clear`), the pinion in front, the post in its cover slot (`slot_clear`) | The cover above (`vgap`) |
| Pinion | Its shafts in the floor and cover bores (`shaft_clear`) | Between the floor and the cover |
| Cover | The walls' tops | Four M3 x 10 into corner inserts |
| Knob | The pinion's hex (`hex_clear`) and the shaft's shoulder | One M3 x 8 into the insert in the hex end |
| Pads | A 2 mm pocket over the post (`post_clear`) | One M3 x 8 from the top into the post's insert |

## Parameter test: changing the opening

| Case | Pad faces | Base, Cover | Pinion to each rack | Interference |
| --- | --- | --- | --- | --- |
| Before: opening 10 | X = -5 and +5 (pads 10.0 apart) | same box and volume as defaults | 0.141 mm | none |
| Defaults: opening 40 | X = -20 and +20 (40.0 apart) | | 0.1417 mm | none |
| After: opening 70 | X = -35 and +35 (70.0 apart) | same box and volume as defaults | 0.141 mm | none |

The pad boxes and the unchanged Base and Cover are frozen checks in entry.json; the pinion-to-rack and pad-to-pad distances come from `inspect.clearance`. The gear stays engaged through the whole range: at either end of it, rack A's teeth still run from X = -14.48 to +16.78 mm, wider than the ±9.49 mm where the pinion's tip circle crosses the rack's tip line. The nearest pinion-to-rack distance stays between 0.141 and 0.1417 mm at openings of 10, 17.3, 25, 33.33, 40, 47.1, 55, 62.9 and 70 mm. That distance is the 0.3 mm backlash split over both flanks and measured along the line of action: 0.15 x cos 20° = 0.141.

## Parameters

| Name | Default | Range | Unit | Source |
| --- | --- | --- | --- | --- |
| `opening` | 40 | 10 to 70 | mm | The housing is sized for 70 (`open_max`) |
| `gear_bl` | 0.3 | 0.2 to 0.5 | mm | Backlash per mesh; set with [fit-test-coupon](../fit-test-coupon/) |
| `face_w`, `rack_back` | 8, 8 | see entry.json | mm | Proposed |
| `side_clear`, `vgap`, `slot_clear`, `post_clear`, `shaft_clear`, `hex_clear` | 0.3, 0.3, 0.3, 0.15, 0.2, 0.15 | see entry.json | mm | From [fit-test-coupon](../fit-test-coupon/) |
| `wall_t`, `end_t`, `base_t`, `cover_t`, `foot_t` | 8, 8, 4, 4, 6 | see entry.json | mm | Proposed; 8 mm walls hold the corner inserts |
| `pad_t`, `pad_w`, `pad_h`, `pad_gap` | 10, 60, 20, 0.5 | see entry.json | mm | Proposed |
| `knob_d`, `knob_h` | 64, 14 | see entry.json | mm | Proposed; 64 mm reaches past the housing's sides |

Fixed in the script: module 1.5 (`gm`), pressure angle 20° (`galpha`) and 20 teeth. The module and pressure angle are parameters and the gear and racks follow them; the tooth count is a generator constant, because it sets how many points the outline has (change it in `generate.py` and regenerate).

## Print orientation

- **Base:** on its feet.
- **Cover:** upside down, on its top.
- **Pinion:** on its hex end; the gear's underside needs support.
- **Knob:** on its underside.
- **Racks:** on their undersides, so the teeth are vertical walls.
- **Pads:** on their tops; the pocket opens upward. TPU pads grip better and can be swapped without touching the racks.

## Assembly sequence

1. Heat-set the four corner inserts in the base, one insert in each rack's post and one in the pinion's hex end.
2. Drop the pinion into the base, hex first, through the floor bore.
3. Set both racks on the floor with their posts the same distance from the centre, and mesh them with the pinion.
4. Lower the cover over the posts and the pinion's upper shaft and screw it down with four M3 x 10.
5. Fit the knob on the hex from below and screw it on with an M3 x 8.
6. Set each pad on its post and screw it down with an M3 x 8.

## Hardware

| Part | Qty | Role |
| --- | --- | --- |
| `m3x10-socket-head-screw` | 4 | Cover to the wall corners |
| `m3x8-socket-head-screw` | 3 | One per pad, one for the knob |
| `m3x5.7-heat-set-insert` | 7 | Four wall corners, two posts, the pinion's hex end |

## Checks

`python3 tools/check_entry.py --export library/self-centering-bench-gripper`: **PASS** with SolidCraft 0.67.1 on 2026-12-19. The build rebuilds, every parameter was walked to both ends of its range and back with no failing feature and every sketch at 0 dof, and 38 frozen checks pass (all eight parts at defaults, all-max and all-min, and seven parts at openings 10 and 70). `inspect.interference` finds nothing between the parts.

Every volume and bounding box is worked by hand (hand.py: the pinion's and racks' areas from the same outline points by the shoelace formula) and matches the build.

| Part | Defaults (mm³) | Box (mm) |
| --- | --- | --- |
| Base | 63596.306 | x ±55.781, y ±33.175, z -20.5 to 8.3 |
| Cover | 26171.897 | x ±55.781, y ±33.175, z 8.3 to 12.3 |
| Pinion | 6506.509 | x, y ±16.476, z -12.5 to 11.8 |
| Knob | 44351.404 | x, y ±32, z -18.5 to -4.5 |
| Rack A | 5100.278 | x -29.48 to 31.781, y 13.5 to 24.875, z 0 to 14.8 |
| Rack B | 5100.278 | x -31.781 to 29.48, y -24.875 to -13.5, z 0 to 14.8 |
| Pad A | 11396.612 | x 20 to 30, y ±30, z 12.8 to 32.8 |
| Pad B | 11396.612 | x -30 to -20, y ±30, z 12.8 to 32.8 |

**Fit.** `inspect.interference` and `inspect.clearance` were run on the parts themselves.

| Case | Interference | Nearest |
| --- | --- | --- |
| Defaults and openings 10, 17.3, 25, 33.33, 40, 47.1, 55, 62.9, 70 | none | pinion to each rack 0.141 to 0.1417; racks 0.3 under the cover; knob 0.5 under the floor; pads 0.5 over the cover; pads `opening` apart |
| Every parameter at its maximum | none | pinion to each rack 0.2351 (`gear_bl` 0.5) |
| Every parameter at its minimum, and `gear_bl` 0.2 at opening 41.1 | none | pinion to each rack 0.094 to 0.095 |
| Control: `gear_bl` -0.3 mm | pinion and each rack, 5.65 mm³ | the check catches teeth that are too thick to mesh |

## Sources and assumptions

- Standard basic rack, 20° full depth: addendum 1.0 m, dedendum 1.25 m, tooth half the pitch on the reference line; 20 teeth as the count that avoids undercut without profile shift (University of Cambridge gear notes).
- DIN 867 basic rack: 20° pressure angle, clearance 0.25 m (Engineers Edge summary).
- M3 screws and inserts from hardware/INVENTORY.md; M3 clearance 3.4 mm (ISO 273 normal).
- The Adafruit Rack and Pinion Bot guide was used only as a mechanism reference for a printed pinion driving printed racks. No geometry or files were taken from it.
- **Assumed:** module 1.5 for printed teeth; each involute flank drawn as five straight segments through points on the true involute; the root drawn as a radial line from the base circle, not the standard's 0.38 m fillet; backlash 0.3 mm per mesh untested.

## Known limits

- The jaws have no lock: the gripper holds by the friction of the mesh and the knob. Clamping force has not been checked.
- The pads are flat; a V-groove for round stock is not modelled.
- The pinion's root is a radial line, so its teeth are slightly weaker at the root than a generated gear's.
- Tooth strength, wear and the mesh's smoothness are not checked.
- Not print tested.
