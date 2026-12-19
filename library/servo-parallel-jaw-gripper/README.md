# Servo parallel-jaw gripper

**Teaches:** keeping a jaw parallel by mounting it on a parallelogram four-bar, and driving two mirrored parallelograms from one servo. Each side has two equal 30 mm links on pivots 20 mm apart, and the jaw is pinned across their far ends, so it moves without turning. A Hitec HS-311 servo turns the Driver Gear, whose arm is the right side's first link; an equal Idler Gear meshes with it and turns the left side the other way. Every pose comes from one parameter: the link angle is `asin` of the jaw gap. Also shows:
- motion limits as printed posts placed from the same expressions: each one touches its link's side at its limit, so the limit is a touch, not a guess;
- a servo hung in a pocket from below, so the palm prints flat on its underside;
- the left gear turned half a tooth from the right gear's mirror image, so the pair meshes.

This differs from [self-centering-bench-gripper](../self-centering-bench-gripper/), whose jaws slide on racks: here the jaws swing on links, so they also move 4.7 mm along the fingers between open and closed. It is the robot arm's end effector.

**Motion is checked in CAD at three poses and the two stop limits only.** The gear pair was also screened in 2D every 0.05° from -20° to +50°.

![preview](preview.png)

![exploded](exploded-preview.png)

| Full open (`pose` 0) | Midpoint (`pose` 0.5) | Closed limit (`pose` 1) |
| --- | --- | --- |
| ![open](poses/open.png) | ![midpoint](poses/midpoint.png) | ![closed](poses/closed.png) |

Status: `validated_cad` (builds, parameter walk and 30 frozen checks pass, every volume and box worked by hand, the three poses checked for clashes and parallel faces at five size settings, the stops checked at and past both limits). Not printed yet.

## Saved files

- `servo-parallel-jaw-gripper.json` and `build.json`: the native model and its build script, at `pose` 0.
- `poses/open.json`, `poses/midpoint.json`, `poses/closed.json`: the three checked poses as native models, each with its build script and a top view.
- `subassemblies/`: `palm`, `drive`, `links` and `jaws` as editable designs with their build scripts; every script carries the full parameter set.
- `generate.py` writes all the scripts; `gear.py` computes the gear outlines.

## Subassemblies

| Subassembly | Parts | Interface |
| --- | --- | --- |
| `palm` | Palm | Servo pocket from below, four tab inserts underneath, three pivot inserts on top, four stop posts, two wrist holes |
| `drive` | Driver Gear, Idler Gear | Equal module 1 gears, 24 teeth; each carries its side's first link. The Driver Gear has the spline socket and hub; the Idler Gear turns on a pivot screw |
| `links` | Right Link, Left Link | Each side's second link, on a pivot screw 20 mm outside the gear |
| `jaws` | Right Jaw, Left Jaw | A plate pinned to both links' far ends, and a finger with the gripping face |

## Parts

| Part | Body | Process | Notes |
| --- | --- | --- | --- |
| Palm | `Palm` | PETG, printed | 104 x 34 x 14 mm; servo pocket 40.5 x 20.5 x 8 mm from below |
| Driver Gear | `Driver Gear` | PETG, printed | 26 mm gear, 5 mm thick, 30 mm arm; an 11 mm hub under it with the spline socket |
| Idler Gear | `Idler Gear` | PETG, printed | The same gear turned half a tooth, 30 mm arm |
| Links | `Right Link`, `Left Link` | PETG, printed | 30 mm pivot to pivot, 8 mm wide, 5 mm thick |
| Jaws | `Right Jaw`, `Left Jaw` | PETG, printed | Plate 30 x 12 x 4 mm; finger 6 mm thick, 35 mm long, 9.5 mm tall |

## Location and retention (kept separate)

| Joint | Located by | Held by |
| --- | --- | --- |
| Servo | Its case in the pocket (0.25 mm each side), its tabs against the palm's underside | Four M3 x 8 up through the tab holes into heat-set inserts |
| Driver Gear | Its socket on the spline (0.05 mm radial gap) | The servo's horn screw through the counterbored hole on the axis |
| Idler Gear, links | Their 3.4 mm holes on the M3 x 10 pivot screws' shanks | The screw heads above, the palm 0.5 mm below |
| Jaws | Their 3.4 mm holes on the M3 x 8 pin screws' shanks | The screw heads above; the screws are tight in short inserts in the arms and links |
| Travel | The gears' arms against the closed stops, the outer links against the open stops | (stops) |

## Pose check: what stays right

The `pose` parameter sets the gap: 0 full open, 0.5 half way in gap, 1 the closed limit. At each pose, reference bodies are added: the HS-311 envelope (case, tabs with their holes, output boss and spline), its four tab screws, the three pivot screws, the four jaw pin screws, and two plates between the fingers, one 0.1 mm narrower than the gap and one 0.2 mm wider. `inspect.interference` then checks everything.

| Pose | Link angle | Servo turn from open | Gap | Parts and screws clash | Narrow plate touches | Wide plate overlaps each jaw |
| --- | --- | --- | --- | --- | --- | --- |
| Full open (0) | 34.52° | 0° | 50 mm | none | nothing | 33.25 mm³ |
| Midpoint (0.5) | 10.56° | 23.96° | 27 mm | none | nothing | 33.25 mm³ |
| Closed limit (1) | -11.54° | 46.06° | 4 mm | none | nothing | 33.25 mm³ |

33.25 mm³ is exactly 0.1 mm times the finger's 35 x 9.5 mm face, so each face lies flat at half the gap from the centre: the faces are parallel and the gap is what the parameter says. The same holds at every pose with `gap_open` 40 or 56 mm, `gap_closed` 2 or 10 mm and `fl` 25 or 50 mm (four combinations), the overlap following the finger length.

**Motion limits:**
- **Stops:** at full open each outer link touches its open stop, and at the closed limit each gear's arm touches its closed stop, with no overlap; turned 0.5° further, each overlaps its post by 0.69 mm³. Checked at the defaults and at `gap_open` 40 and 56 mm with `gap_closed` 2 and 10 mm.
- **Servo travel:** the servo turns 46.1° between the stops at the defaults, and 54.3° at the widest setting (`gap_open` 56, `gap_closed` 3). Centred on the servo's neutral, that is ±27.2° at most, inside Hitec's 40° each side for a 400 µs pulse change and ServoCity's 96° with an average radio.
- **Inner pins:** the bosses at the two gears' arm ends clear each other by `gap_closed` - 2 mm, so `gap_closed` stops at 3 mm (1 mm clear). Below that the arms collide past the stop.
- **Gears:** the pair shows no overlap anywhere from -20° to +50° (2D screen every 0.05°), well past the travel.
- **Toggle:** the links stay between -12.5° and 41.8°, far from 90°, where a parallelogram can flip.

## How it was sized

Each jaw's face sits `fx` (4 mm) inside its inner pin, and the inner pin swings on a 30 mm link about a pivot 12 mm from the centre, so half the gap is 12 + 30 sin φ - 4, and φ = asin((gap / 2 - 8) / 30). The gears' pitch radius (12 mm) sets the inner pivots, and the outer links' pivots are 20 mm further out, clear of the gear's 13 mm tip circle by 2 mm. The closed stops had to go on the gears' inner sides: a post between the two links would be swept by the gear's arm as it opens.

## Parameters

| Name | Default | Range | Unit | Source |
| --- | --- | --- | --- | --- |
| `gap_open` | 50 | 40 to 56 | mm | Gap at full open; the open stops move with it |
| `gap_closed` | 4 | 3 to 10 | mm | Gap at the closed limit; the closed stops move with it |
| `fl` | 35 | 25 to 50 | mm | Finger length past the jaw plate |
| `pose` | 0 | 0 to 1 | | 0, 0.5 and 1 are the checked poses |

Changing `gap_open`, `gap_closed` or `fl` leaves the servo pocket, its inserts, the spline hole, the pivots and the wrist holes where they are: only the stop posts and the jaws move.

## Print orientation

- **Palm:** on its underside; the pocket's ceiling is a 20.5 mm bridge.
- **Driver Gear:** upside down on its top face (the hub points up). **Idler Gear, links:** flat on their undersides.
- **Jaws:** upside down on the plate's top face, which the finger shares.

## Assembly sequence

1. Heat-set three inserts in the palm's top (Idler Gear and link pivots), four in its underside (servo tabs), and the four short inserts in the gears' arms and the links' far ends.
2. Centre the servo, slide it up into the pocket and screw its tabs on (four M3 x 8).
3. Press the Driver Gear onto the spline with its arm half way between the stops, and fit the horn screw.
4. Drop the Idler Gear on its pivot, meshed so the two arms mirror each other, and screw its M3 x 10 in. Fit the two links the same way.
5. Lay each jaw on its gear's arm and link and screw in its two M3 x 8 pins.

## Hardware

| Part | Qty | Role |
| --- | --- | --- |
| `hitec-hs-311-servo` | 1 | Drives the Driver Gear |
| `m3x10-socket-head-screw` | 3 | Pivots for the Idler Gear and the two links |
| `m3x8-socket-head-screw` | 8 | Four jaw pins, four servo tab screws |
| `m3x5.7-heat-set-insert` | 7 | Palm: three pivots, four servo screws |
| `m3x3.4-heat-set-insert-short` | 4 | Jaw pins in the gears' arms and the links |

## Checks

`python3 tools/check_entry.py --export library/servo-parallel-jaw-gripper`: **PASS** with SolidCraft 0.67.1 on 2026-12-19. The build rebuilds, every parameter was walked to both ends of its range and back with no failing feature and every sketch at 0 dof, and 30 frozen checks pass (every part at full open, the moving parts at the closed limit and the midpoint, all-max at both limits, all-min at full open, and `gap_closed` 3 mm at the closed limit). `inspect.interference` finds nothing between the parts.

Every volume and box is worked by hand (hand.py: each body's outline layer by layer, with the gears' outlines from gear.py, turned or moved by the pose's link angle) and matches the build.

| Part | Full open (mm³) | Box at full open (mm) |
| --- | --- | --- |
| Palm | 41351.963 | x -52 to 52, y -14 to 20, z -14 to 5.5 |
| Driver Gear | 3324.906 | x -0.98 to 34, y -12.98 to 29.718, z -4 to 5.5 |
| Idler Gear | 3056.124 | x -34 to 0.995, y -12.995 to 29.718, z 0.5 to 5.5 |
| Each link | 1537.913 | Right: x 27 to 54, y -5 to 29.718, z 0.5 to 5.5 |
| Each jaw | 3362.366 | Right: x 25 to 55, y 18.718 to 65.718, z 0.5 to 10 |

## Sources and assumptions

- Hitec HS-311 dimension drawing and spec table on [Hitec's product page](https://hitecrcd.com/search/product_home/HS-311): case 40 x 20 x 36.5 mm; tabs 52.8 mm long and 2.5 mm thick, their underside 26.5 mm above the base; 4.5 mm holes 10.2 mm apart across the case, 33.9 mm and 13.9 mm either side of the output axis along it; horn seat 12.0 mm over the tab top; 24 tooth, 6 mm spline; 3.0 to 3.7 kgf cm; 43 g. Travel from [ServoCity's HS-311 page](https://www.servocity.com/hs-311/) (202° maximum, about 96° with an average radio) and Hitec's 40° one side for 400 µs.
- M3 socket head screws (ISO 4762, head 5.5 x 3 mm) and the M3 x 5.7 and M3 x 3.4 heat-set inserts from hardware/INVENTORY.md.
- Gears: 20° involute, module 1, 24 teeth, 0.1 mm backlash, from gear.py, the generator in [motorized-display-turntable](../motorized-display-turntable/).
- The mechanism is a parallelogram four-bar per jaw, coupled by equal spur gears. The link lengths, pivot spacing, jaw shape, stops and palm were designed for this entry and are original.
- **Unconfirmed:** the output boss (13.6 mm across, 2 mm tall) is scaled from the drawing's side view; the horn screw's size is not on the drawing, so the counterbored hole is drawn for an M3 head; the spline's 24 teeth are not modelled, so the 6.1 mm socket needs the servo's own horn, or the spline pressed into it, to drive.
- **Untested:** grip force, backlash, gear and pivot wear, and the motion, which is checked in CAD at three poses and the stop limits only.

## Known limits

- **Motion is checked at three poses and the two stops only.** The gear screen is 2D.
- The jaws swing on an arc, so they move 4.7 mm along the fingers between open and closed.
- Worked from the 3.7 kgf cm stall torque, shared by the two sides over 30 mm links, the grip is at most about 0.6 kgf at each face, less through friction. Not measured.
- The spline socket is a plain bore (see Unconfirmed above).
- Not printed yet.
