# Hand-operated iris

**Teaches:** one control moving several identical parts together while keeping the result centred. Six identical blades pivot on M3 screws standing up through the housing's base; a printed peg on each blade runs in a radial slot in a control ring. Turning the ring's lever swings all six at once, and their straight inner edges form a regular hexagon that stays centred because the six are one part at 60° steps. Every pose comes from one parameter: the blade angle and the ring angle are both worked out from the aperture with `acos` and `atan2` expressions. Also shows:
- alternate blades in two layers of three, so no blade meets another in its own layer, with an arc slot in each blade that the next blade's pivot screw runs in;
- travel stops as the two ends of the lever's window in the housing wall, set from the open and minimum apertures.

**Motion is checked at three poses only:** full open, midpoint and minimum opening, in CAD. Between them it was screened in a 2D layout at 21 poses, not in CAD.

![preview](preview.png)

![exploded](exploded-preview.png)

| Full open (`pose` 0) | Midpoint (`pose` 0.5) | Minimum opening (`pose` 1) |
| --- | --- | --- |
| ![full open](poses/full-open.png) | ![midpoint](poses/midpoint.png) | ![minimum](poses/minimum.png) |

Status: `validated_cad` (builds, parameter walk and 63 frozen checks pass, every volume and box worked by hand, the three poses checked for clashes, pin engagement, centring and stops at five size settings). Not printed yet.

## Saved files

- `hand-operated-iris.json` and `build.json`: the native model and its build script, at `pose` 0.
- `poses/full-open.json`, `poses/midpoint.json`, `poses/minimum.json`: the three checked poses as native models, each with its build script (`*.build.json`) and a top view.
- `subassemblies/`: `housing`, `blades` and `ring` as editable designs with their build scripts; every script carries the full parameter set.

## Subassemblies

| Subassembly | Parts | Interface |
| --- | --- | --- |
| `housing` | Housing, Cover | Base with the bore, six counterbored pivot screw holes and inserts; wall with a ledge for the ring and the lever window; cover ring on three screws |
| `blades` | Blade 1 to Blade 6 | One blade: outline, pivot hole, arc slot, peg. Blade 1 is built and posed, Blade 2 is a copy turned 60° and lifted 1.2 mm, and each is patterned three times |
| `ring` | Ring | Ring with six radial peg slots and the lever, turned by the pose's ring angle |

## Parts

| Part | Body | Process | Notes |
| --- | --- | --- | --- |
| Housing | `Housing` | PETG, printed | 111 mm across, 18.1 mm tall; 30 mm bore; 10 mm base |
| Cover | `Cover` | PETG, printed | Ring 84 to 111 mm across, 3 mm thick |
| Blades | `Blade 1` to `Blade 6` | PETG, printed; six identical | 1.2 mm thick, 48 x 14 mm, with a 3 mm peg 5.2 mm tall |
| Ring | `Ring` | PETG, printed | 60 to 94 mm across, 3 mm thick, lever to 62 mm radius |

## Location and retention (kept separate)

| Joint | Located by | Held by |
| --- | --- | --- |
| Each blade | Its pivot hole on its screw's shank (0.2 mm gap) and its peg in the ring's slot | The base under the lower blades, the lower blades under the upper ones, the ring 1 mm above |
| Ring | Its rim on the wall's ledge, its outer edge in the wall (0.5 mm gap) | The cover, 1.7 mm above |
| Ring's travel | The lever's sides against the window's two ends | (stops) |
| Cover | The wall's top | Three M3 x 8 into the wall's inserts |

## Pose check: what stays right

The `pose` parameter sets the opening: 0 full open, 0.5 half way in aperture, 1 the minimum opening. At each pose, reference bodies are added: the six pivot screws (heads in their counterbores, 3 mm shanks to their tips) and two discs across both blade layers, one 0.1 mm smaller and one 0.2 mm larger than the hexagon's inscribed circle. `inspect.interference` then checks everything.

| Pose | Blade angle | Ring turn | Hexagon across flats | Parts clash | Screws clash | Small disc touches | Large disc touches |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Full open (0) | 41.41° | 0° | 31 mm (the 30 mm bore limits it) | none | none | no blade | all 6 blades |
| Midpoint (0.5) | 58.07° | 5.14° | 19.5 mm | none | none | no blade | all 6 blades |
| Minimum (1) | 72.08° | 9.46° | 8 mm | none | none | no blade | all 6 blades |

The small disc touching nothing and the large one touching all six blades shows the opening is a centred hexagon at each pose. The same holds at every combination of `ap_max` 24 or 30 mm and `ap_min` 6 or 10 mm.

**Pin engagement:** the lower blades' M3 x 8 pivots end flush with the blade's top, through its full 1.2 mm; the upper blades' M3 x 10 pivots pass through the lower blades' arc slots and the upper blade's full 1.2 mm, ending 0.8 mm above it and 0.2 mm below the ring. Each peg reaches the ring's top (lower blades) or stands 1.2 mm above it (upper blades), under the cover.

**Stops:** at full open and at the minimum opening, the lever touches the window's end with no overlap; turned 0.5° further either way it overlaps the wall by 10.8 mm³. Changing `ap_min` from 6 to 10 mm moves the closing stop (ring travel 10.17° to 8.75°) and the blades' angle at the minimum opening; the open stop stays where it is.

## How the blades were sized

Each blade's edge sits `e` (4 mm) in front of its pivot, on a pivot circle of `Rp` (26 mm). Turning the blade by α puts the edge at a distance a = `Rp` cos α − `e` from the axis, so α = acos((a + `e`) / `Rp`). The blade outline was then drawn to cover, at every pose, the part of the bore outside the hexagon in its own 60° sector plus 8° of overlap, and checked in a 2D layout at 21 poses across the travel and at the four corners of the `ap_max` and `ap_min` ranges: no gap in the bore outside the hexagon, no blade meeting another in its own layer, no peg under a blade of the other layer. The pegs move only 0.4 mm radially over the travel, so the ring's slots are straight and radial.

## Parameters

| Name | Default | Range | Unit | Source |
| --- | --- | --- | --- | --- |
| `ap_max` | 30 | 24 to 30 | mm | Full-open aperture, the bore |
| `ap_min` | 8 | 6 to 10 | mm | Minimum opening across flats; the closing stop moves with it |
| `pose` | 0 | 0 to 1 | | 0, 0.5 and 1 are the checked poses |

## Print orientation

- **Housing:** on its underside; the counterbores open to the bed.
- **Blades:** flat, peg up.
- **Ring:** flat. **Cover:** flat.

## Assembly sequence

1. Heat-set six inserts in the base (from the top) and three in the wall's top.
2. Screw the pivot screws up from underneath into the inserts until their heads seat in the counterbores: M3 x 8 at 0°, 120° and 240°, M3 x 10 at 60°, 180° and 300°.
3. Drop Blades 1, 3 and 5 on the short screws, then Blades 2, 4 and 6 on the long ones, each passing through the arc slot of the blade below.
4. Set the lever at the window's open end and lower the ring so each peg enters its slot.
5. Screw the cover on (three M3 x 8).

## Hardware

| Part | Qty | Role |
| --- | --- | --- |
| `m3x8-socket-head-screw` | 6 | Lower blades' pivots, cover |
| `m3x10-socket-head-screw` | 3 | Upper blades' pivots |
| `m3x5.7-heat-set-insert` | 9 | Base 6, wall 3 |

## Checks

`python3 tools/check_entry.py --export library/hand-operated-iris`: **PASS** with SolidCraft 0.67.1 on 2026-12-19. The build rebuilds, every parameter was walked to both ends of its range and back with no failing feature and every sketch at 0 dof, and 63 frozen checks pass (nine parts at each of the three poses, all-max at the minimum opening, all-min full open, and `ap_min` 6 and 10 mm at the minimum opening). `inspect.interference` finds nothing between the parts.

Every volume and box is worked by hand (hand.py) and matches the build. Each blade's arc slot is cut off by the blade's back edge; its area is worked from ∫ r (θ₁ + asin(`w_top` / r)) dr. The blades' and ring's boxes are worked from their corners turned by the pose's angles.

| Part | Full open (mm³) | Box at full open (mm) |
| --- | --- | --- |
| Housing | 112098.821 | x and y -55.5 to 55.5, z 0 to 18.1 |
| Cover | 12323.651 | x and y -55.5 to 55.5, z 18.1 to 21.1 |
| Ring | 12544.685 | x -47 to 56.64, y -47 to 47, z 13.4 to 16.4 |
| Each blade | 775.977 | Blade 1: x 3.157 to 42.429, y -12.771 to 32.564, z 10 to 16.4 |

## Sources and assumptions

- M3 socket head screws (ISO 4762, head 5.5 x 3 mm) and M3 x 5.7 heat-set inserts from hardware/INVENTORY.md; pivot, peg and ring clearances from [fit-test-coupon](../fit-test-coupon/).
- The mechanism is a blade iris diaphragm: blades on fixed pivots, driven by a rotating ring. The blade outline, pivot circle, peg position and two-layer layout were designed for this entry (above) and are original.
- **Assumed:** 1.2 mm blades; that the printed blades slide on one another and on the base without binding.

## Known limits

- **Motion is checked at three poses only.** The 2D screen at 21 poses is not a CAD check.
- The ring turns only 9.5° from open to minimum, so the lever moves about 10 mm at its end; a fine-pitch iris for light work, not a quick shutter.
- Blades ride on screw threads; for a smoother pivot, ream the blade holes to size on the shanks.
- The hexagon's corners leave the opening slightly larger than its across-flats size (by 15% across corners).
- Not printed yet.
