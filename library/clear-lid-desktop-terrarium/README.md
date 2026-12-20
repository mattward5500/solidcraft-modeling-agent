# Clear-lid desktop terrarium

**Teaches:** building an enclosure around off-the-shelf panels, and making it parametric in width without touching the modules that matter. The panels are bought 1/8 in clear acrylic. Eight printed corners hold them in slots sized to the sheet's thickest tolerance. Under them, a printed base holds a Wet Bay and an Electronics Bay that are the same parts at every width; one Spacer between them takes up the width. Also shows:
- keeping water and wiring apart: the Reservoir and the electronics each have their own bay, and the pump's wires run in a groove along the base's back, outside both bays;
- a removable Misting Module that hooks over the back panel and keeps its pump outside the enclosure;
- checking a drawer's whole slide against the tubes and wires drawn in.

![preview](preview.png)

![exploded](exploded-preview.png)

| Before: 330 mm wide | After: 420 mm wide, Reservoir out |
| --- | --- |
| ![before](width-test/before.png) | ![after](width-test/after.png) |

The preview has no panels; the width-test images have the panels, the lid, the pump, both tubes and the wire run drawn in for context. They are bought parts, not bodies of this entry. The renderer draws the clear panels grey.

Status: `validated_cad` (builds, parameter walk and 70 frozen checks pass, every volume and box worked by hand, fit checked with reference bodies in 13 cases). Not printed yet. **Whether the pump makes a mist, and whether the enclosure seals, are untested.**

## Saved files

- `clear-lid-desktop-terrarium.json` and `build.json`: the native model and its build script, at 330 mm wide.
- `exploded-build.json`: the bays pulled apart, both drawers out, the corners and the Misting Module lifted.
- `subassemblies/`: `base`, `wet`, `electronics`, `frame` and `mister` as build scripts; every script carries the full parameter set.
- `width-test/`: before (330 mm, suction tube in the Reservoir) and after (420 mm, Reservoir out, tube pulled back), with the bought parts drawn in.

## Layout

X runs across from the base's left face, Y from its front face to the back (200 mm), Z up from the bench. The base is 70 mm tall; the floor panel lies on it, and the upright panels stand on the floor panel, 250 mm tall. The Wet Bay fills X 0 to 120, the Electronics Bay the last 120 mm, and the Spacer the rest.

## Subassemblies

| Subassembly | Parts | Interface |
| --- | --- | --- |
| `base` | Wet Bay, Electronics Bay, Spacer | Spacer to the bays: two M3 x 10 at each end through its tabs into inserts in the bays' inner walls; the floor panel lies on top |
| `wet` | Reservoir | Slides into the Wet Bay from the front |
| `electronics` | Electronics Tray | Slides into the Electronics Bay from the front; Arduino Uno on its standoffs |
| `frame` | Four Bottom Corners, four Top Corners | Bottom Corners screwed through the floor panel into the bays; Top Corners on the panels' top edges; panels and lid bought |
| `mister` | Misting Module | Hooks over the back panel's top edge; pump on its shelf |

## Parts

| Part | Body | Process | Notes |
| --- | --- | --- | --- |
| Wet Bay | `Wet Bay` | PETG, printed | 120 x 200 x 70 mm frame: 8 mm side walls, 3 mm floor, 4 mm deck, back wall over the wiring groove; 104 x 187 x 63 mm cavity open at the front; 7 mm suction tube port in the back wall |
| Electronics Bay | `Electronics Bay` | PETG, printed | The same frame, with an 8 mm wire hole from the groove instead of the tube port |
| Spacer | `Spacer` | PETG, printed | W − 240 mm wide: deck, 8 mm front wall, back wall over the groove, four screw tabs; open underneath |
| Reservoir | `Reservoir` | PETG, printed | 103 x 186.5 x 49 mm closed box, 2.5 mm walls, 10 mm port near the back, front handle; about 0.78 L inside |
| Electronics Tray | `Electronics Tray` | PETG, printed | 103 mm wide floor 180 mm long with 15 mm rails, a front face that closes the bay, a handle, four Uno standoffs (three with inserts) |
| Bottom Corners | four | PETG, printed | 20 mm cube with two 3.806 mm panel slots through it and a counterbored M3 hole |
| Top Corners | four | PETG, printed | 20 x 20 x 24 mm with two slots 15 mm deep from below, and 2 mm lips round the lid seat |
| Misting Module | `Misting Module` | PETG, printed | 70 mm wide hook over the back panel (inner lip, bridge, outer plate) with a shelf for the pump behind; outlet tube hole through the bridge |
| Panels, lid, Arduino Uno, tubing | (reference only) | bought | Cut sizes below |

| Panel | At 330 mm | At 420 mm | Formula |
| --- | --- | --- | --- |
| Front and back | 310 x 250 | 400 x 250 | (W − 20) x 250 |
| Sides (two) | 180 x 250 | 180 x 250 | 180 x 250 |
| Floor | 330 x 200 | 420 x 200 | W x 200, four 3.5 mm holes |
| Lid | 325 x 195 | 415 x 195 | (W − 5) x 195 |

All are cut from 12 x 24 in sheets (304.8 x 609.6 mm). Up to W 450, every cut fits inside one sheet.

## Location and retention (kept separate)

| Joint | Located by | Held by |
| --- | --- | --- |
| Spacer to bays | Its ends against the bays' inner walls; deck and base faces flush | Two M3 x 10 at each end into inserts |
| Floor panel | Its edges flush with the base's faces | The Bottom Corners' screws through its corner holes |
| Upright panels | Slots in the Bottom and Top Corners, 3.806 mm wide for a panel 3.556 mm at most (`slot_c` 0.25); standing on the floor panel | Aquarium silicone at every joint (seal and hold) |
| Bottom Corners | Their slots on the panels | One M3 x 16 each through the floor panel into an insert in a bay's side wall |
| Top Corners | Their slots on the panels; they rest on the panels' top edges | Gravity and the lid |
| Lid | Inside the Top Corners' lips, 0.5 mm each side (`lid_c`) | Gravity; lift off to reach in |
| Reservoir, Tray | The bay's floor and walls, 0.5 mm each side (`rc`, `tc`) | Slide; the Tray's face closes its bay |
| Misting Module | Its hook over the back panel's top edge, the same 3.806 mm gap as the slots | Gravity; lift off |
| Pump | Its flange on the shelf, motor through the shelf | Two M3 x 8 into inserts |

## Width test: what changes and what stays

`W` 330 before, 420 after.

**Changes:** the Spacer (90 to 180 mm wide), the front, back, floor and lid panels, and the wire run in the groove. The Electronics Bay and Tray and the right-hand corners move 90 mm right.

**Stays the same:** the Wet Bay, Electronics Bay, Reservoir, Electronics Tray, all eight corners and the Misting Module are the same parts with the same volumes at 280, 330, 420 and 450 mm (frozen checks). A Reservoir or Tray from one width fits any other. The side panels don't change either.

**The Reservoir slides out without disturbing the wiring:**
- The pump's wires never enter the Wet Bay. They run down the back, along the groove outside both bays' back walls, and into the Electronics Bay through its own hole. With the wires drawn in, they stay more than 5 mm from the Reservoir at every position, and the Wet Bay's back wall stands between them.
- The only thing that reaches into the Reservoir is the suction tube. It comes through the Wet Bay's back wall above the Reservoir, 5.5 mm clear of its top, and dips into the port. Pull the tube back until its end is out of the port, and the Reservoir slides out under it.
- At 330 and 420 mm, with the tube pulled back, `inspect.interference` finds nothing at `res_out` 0, 0.25, 0.5, 0.75 and 1 (in place to fully out), or with the Tray out too. The Reservoir rides the bay's floor with 0.5 mm to each wall.
- As a control, leaving the tube in the port and sliding the Reservoir out 5.6 mm (`res_out` 0.03) clashes the tube with the Reservoir's top (34 mm³), so the check sees the tube.

**Other fit results** (panels at their thickest, centred in their slots; all 13 cases clean):
- Every panel sits in its slots with 0.125 mm each side at the thickest, more at nominal.
- The lid clears the Misting Module's bridge by 1 mm and its outlet tube by 2.5 mm.
- The outlet tube passes through the bridge with 0.2 mm to spare, and the suction tube through the back wall with 1 mm.
- The wire bundle clears the groove's walls by 3 mm and its hole into the Electronics Bay by 1.2 mm.

## Parameters

| Name | Default | Range | Unit | Source |
| --- | --- | --- | --- | --- |
| `W` | 330 | 280 to 450 | mm | Width test runs 330 and 420; at 450 the front panel is 430 mm, inside a 24 in sheet |
| `res_out`, `tray_out` | 0 | 0 to 1 | | Checked in place, part way and fully out |
| `rc`, `tc` | 0.5 | 0.3 to 1 | mm | From [fit-test-coupon](../fit-test-coupon/) |
| `slot_c` | 0.25 | 0.1 to 0.5 | mm | Over the sheet's thickest, 3.556 mm (McMaster-Carr 8560K257) |
| `lid_c` | 0.5 | 0.3 to 1 | mm | Assumed panel cutting tolerance |

## Print orientation

- **Bays and Spacer:** on the deck's top face, so the face the floor panel lies on prints flat. The bays' floors bridge the cavity, so print them with support.
- **Reservoir:** on its bottom; the top over the hollow bridges 98 mm, so print it with support or a slower bridge. Use enough walls to hold water.
- **Electronics Tray:** on its floor. **Corners:** on their bottom faces. **Misting Module:** on its left side face, where it is one flat profile.

## Assembly order

1. Heat-set the inserts: 2 in each bay's outer wall top (corner screws), 2 in each bay's inner wall (Spacer), 3 in the Tray's standoffs, 2 in the Misting Module's shelf.
2. Base: screw the Spacer between the bays with two M3 x 10 at each end, from underneath.
3. Cut the panels to the sizes above and drill the floor panel's four 3.5 mm holes, 4 mm in from each corner. Lay it on the base.
4. Stand the Bottom Corners on the floor panel and screw each down with an M3 x 16 through the floor panel into the bay.
5. Slide the four upright panels into the Bottom Corners' slots, and fit the Top Corners over their top edges. Seal every panel joint and the floor's edges inside with aquarium silicone, and let it cure.
6. Electronics: screw the Arduino Uno to the Tray's standoffs with three M3 x 6, USB towards the back, and slide the Tray in.
7. Pump: screw it to the Misting Module's shelf with two M3 x 8, motor down through the shelf. Fit the nozzle on the outlet tube and pass it through the bridge's hole. Hook the module over the back panel at the left.
8. Run the suction tube down the back, through the Wet Bay's port and into the Reservoir's port. Run the pump's wires down the back into the groove, along to the Electronics Bay's hole, and to the Tray.
9. Fill the Reservoir through its port, slide it in, and put the lid on.

To take the Reservoir out: pull the suction tube back until its end leaves the port, then slide the Reservoir out by its handle. No wire moves.

## Hardware

| Part | Qty | Role |
| --- | --- | --- |
| `adafruit-3910-peristaltic-pump` | 1 | Misting pump (new to the inventory with this entry) |
| `m3x16-socket-head-screw` | 4 | Bottom Corners into the bays |
| `m3x10-socket-head-screw` | 4 | Spacer to the bays |
| `m3x8-socket-head-screw` | 2 | Pump flange |
| `m3x6-socket-head-screw` | 3 | Arduino Uno |
| `m3x5.7-heat-set-insert` | 13 | 4 corner, 4 Spacer, 3 Uno, 2 pump |

Every joint is M3: the Uno's holes are 3.2 mm and the pump's 3.7 mm, both made for M3, and the base and corner joints carry the enclosure's weight, so M3 there too keeps one insert size. Plus, not in the inventory: the acrylic sheets, an Arduino Uno R3, a pump driver, tubing and a nozzle, and aquarium silicone.

## Checks

`python3 tools/check_entry.py --export library/clear-lid-desktop-terrarium` must pass with SolidCraft 0.67.1. It rebuilds the model, walks every parameter to both ends of its range and back with no failing feature and every sketch at 0 dof, and runs 70 frozen checks: every body at the defaults, at 420 mm with the Reservoir out, at 420 mm with the Tray out, every parameter at its maximum (450 mm) and at its minimum (280 mm). `inspect.interference` finds nothing between parts.

Every volume and bounding box is worked by hand in hand.py and matches the build.

| Part | Volume (mm³) | Box at 330 mm (mm) |
| --- | --- | --- |
| Wet Bay | 441948.976 | x 0 to 120, y 0 to 200, z 0 to 70 |
| Electronics Bay | 442298.478 | x 210 to 330, y 0 to 200, z 0 to 70 |
| Spacer | 223942.099 | x 120 to 210, y 0 to 200, z 0 to 70 |
| Reservoir | 162941.150 | x 8.5 to 111.5, y −10 to 186.5, z 3 to 52 |
| Electronics Tray | 82991.084 | x 218.5 to 321.5, y −10 to 180, z 3 to 65.5 |
| Bottom Corner | 6104.065 | 20 x 20 x 20, z 73.175 to 93.175 |
| Top Corner | 8762.200 | 20 x 20 x 28, z 308.175 to 336.175 |
| Misting Module | 54798.219 | x 25 to 95, y 187.194 to 245, z 243.175 to 331.175 |

## Sources and assumptions

- Panels: [McMaster-Carr 8560K257](https://www.mcmaster.com/product/8560K257) clear cast acrylic sheet, 1/8 in thick (−0.025 to +0.015 in), 12 x 24 in (each ±1/4 in).
- Pump: [Adafruit 3910](https://www.adafruit.com/product/3910): 27.8 mm motor, 66.8 mm overall, 3.7 mm holes 50 mm apart, tubing 3.5 mm bore and 5 mm outside, up to 100 mL/min, 5 to 6 V at 500 mA. The flange (60 x 30 x 3 mm) and head (34 x 30 x 22 mm) sizes are assumed.
- Arduino Uno R3: [datasheet A000066](https://docs.arduino.cc/resources/datasheets/A000066-datasheet.pdf) mounting holes and 68.58 x 53.34 mm board; the USB and jack positions as in [arduino-uno-bumper](../arduino-uno-bumper/).
- M3 screws and inserts from hardware/INVENTORY.md.
- **Assumed:** the panels' cut sizes and every printed part's size are original; aquarium silicone at the joints; a misting nozzle on the outlet tube.

## Known limits

- A peristaltic pump gives a steady, low-pressure flow. At a fine nozzle it may spray or drip rather than mist; a misting pump with the same two-hole flange would fit the shelf. Untested.
- The enclosure is only watertight once the panel joints are siliconed; the printed corners don't seal.
- The 9 mm gap round the lid is the only ventilation. Cover part of it if the enclosure dries out too fast.
- The Reservoir is a printed box; check it for leaks before using it under the electronics.
- The pump needs a driver (a transistor or MOSFET board) on the Tray, which this entry doesn't model.
- Not print tested.
