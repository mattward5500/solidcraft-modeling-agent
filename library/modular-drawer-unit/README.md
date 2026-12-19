# Modular drawer unit

**Teaches:** a multi-part sliding assembly built from a few shared parameters. The drawer is the bay less named clearances, one groove-on-rail slide gives both alignment and travel, the pull-out stop is a ramped bump the drawer back wall snaps past, and every other fit is a diametral clearance from [fit-test-coupon](../fit-test-coupon/).

![preview](preview.png)

![exploded preview](preview-exploded.png)

## What it is for

A stackable three-drawer unit for small parts, printed in FDM (PETG or PLA). Units stack on printed keys. Everything is driven from the frame width and depth, the drawer height and the clearance parameters, so one script makes a unit for any bin size in range. CAD-checked only: no unit has been printed yet.

## Parts

| Part | Qty | Printed | Print orientation, and why |
| --- | --- | --- | --- |
| Frame | 1 | yes | On its back face (Y = `unit_d`). Rails and stop bumps run along the build direction, shelves are vertical walls, nothing needs support. |
| Drawer 1 to 3 | 3 | yes | On the floor. The 4.4 mm groove in each side is a horizontal slot that bridges. |
| Handle 1 to 3 | 3 | yes | Bar face down, posts up, so the insert holes are vertical and need no support. |
| Key Left, Key Right | 2 | yes | Standing on the bottom end, so the layers lie in the plane the key is loaded in. |
| M3 x 10 socket head screw | 6 | bought | Two per handle. |
| M3 x 5.7 heat-set insert | 6 | bought | Two per handle, in the post ends. |

Split lines: there are none inside a part. Each part is printed whole and the assembly splits at the drawer front (handle) and at the unit joint (keys).

## How each part is located, and how it is held

| Joint | Located by (alignment) | Held by (retention) |
| --- | --- | --- |
| Drawer in frame | Rail in groove: across X by the groove's width and the 0.5 mm side gap, in Z by the groove flanks (`slide_clear` split either side of the rail) | Push-in: the rail's front end meets the groove's front land at Y = `front_t`. Pull-out: the ramped stop bump under the bay ceiling meets the drawer back wall at `pull_max`. |
| Handle on drawer | The two posts land flat on the drawer front; the posts' own screws sit in the M3 clearance holes | Two M3 x 10 screws from the inside of the front panel into the heat-set inserts |
| Unit on unit | Two keys in two sockets top and bottom (`key_clear` diametral) | Gravity and key friction only. Nothing locks a stack; that is a known limit. |

## Shared parameters

- `unit_w` and `wall` set `bay_w`, then `drawer_w`, rail position and the handle room.
- `drawer_h`, `gap_z` and `shelf_t` set the level pitch `pitch_z`, which places every bay, drawer, rail, bump and handle (all three levels come from one expression).
- `slide_clear`, `rail_h` and `side_clear` set `groove_d` and `groove_h` on all three drawers at once.
- `stop_y`, `ramp_l` and `bump_flat` set `bump_rear`, which sets `pull_max`.
- `key_x`, `key_l`, `key_w` and `key_clear` set the four sockets and both keys.
- `pull` and `explode` move every drawer, handle and key together; they are display offsets, not dimensions.

## Parameters

| Name | Default | Range | Unit | Drives | Source |
| --- | --- | --- | --- | --- | --- |
| `unit_w` | 140 | 120 to 200 | mm | Frame width; sets bay_w and drawer_w | Proposed default: a unit that holds small parts and fits a desk shelf |
| `unit_d` | 160 | 130 to 220 | mm | Frame depth; sets drawer_len and the rail length | Proposed default |
| `drawer_h` | 32 | 24 to 48 | mm | Drawer height; sets the bay height and the frame height | Proposed default |
| `wall` | 4 | 3 to 6 | mm | Side and back wall thickness | Proposed default: about eight 0.5 mm extrusion widths |
| `cap_t` | 7 | 6 to 10 | mm | Top and bottom plate thickness, which hold the key sockets | Proposed default: key socket depth key_h + 0.5 plus a 2.5 mm floor |
| `shelf_t` | 3 | 2.4 to 5 | mm | Thickness of the two shelves | Proposed default |
| `gap_z` | 1 | 0.6 to 1.6 | mm | Vertical gap above and below a drawer | Proposed default; must stay below bump_h so the stop bump overlaps the drawer back wall |
| `side_clear` | 0.5 | 0.3 to 1 | mm | Gap between a drawer side and the frame wall | Proposed default |
| `back_gap` | 1 | 0.5 to 2 | mm | Gap behind a drawer | Proposed default |
| `slide_clear` | 0.4 | 0.2 to 0.6 | mm | Diametral clearance of the rail in the groove | Set from fit-test-coupon: a slot the tab slides freely in. Proposed default until the coupon is printed |
| `rail_h` | 2.5 | 2 to 3.5 | mm | Rail projection from the wall | Proposed default |
| `rail_w` | 4 | 3 to 6 | mm | Rail height | Proposed default |
| `drawer_wall` | 5 | 4.5 to 8 | mm | Drawer wall thickness | Proposed default: leaves 2.1 mm of wall behind the groove |
| `floor_t` | 3 | 2.4 to 5 | mm | Drawer floor thickness | Proposed default |
| `front_t` | 7 | 6 to 10 | mm | Drawer front panel thickness; also where the rails stop the drawer | Proposed default: leaves 3.7 mm of panel behind the screw counterbore |
| `stop_y` | 40 | 30 to 70 | mm | Position of the pull-out stop bump, so the drawer travel | Proposed default: about 100 mm of travel at the default depth |
| `bump_h` | 1.5 | 1.2 to 2 | mm | Bump height under the ceiling | Proposed default: 0.5 mm overlap with the drawer back wall at gap_z 1 mm |
| `bump_w` | 30 | 20 to 60 | mm | Bump width | Proposed default |
| `ramp_l` | 6 | 4 to 10 | mm | Bump insertion ramp length | Proposed default: about a 14 degree ramp |
| `bump_flat` | 3 | 2 to 6 | mm | Bump flat length | Proposed default |
| `handle_pitch` | 40 | 30 to 70 | mm | Distance between handle screws | Proposed default |
| `post_d` | 11 | 9 to 14 | mm | Handle post diameter | Proposed default: 3.5 mm of wall round the 4.0 mm insert hole, over the maker's 1.6 mm minimum |
| `bar_h` | 10 | 8 to 14 | mm | Handle bar height | Proposed default |
| `bar_t` | 8 | 6 to 12 | mm | Handle bar thickness | Proposed default |
| `handle_reach` | 24 | 20 to 35 | mm | Handle standoff from the drawer front | Proposed default: 16 mm finger gap |
| `bar_end` | 6 | 4 to 10 | mm | Handle bar overhang past the posts | Proposed default |
| `insert_d` | 4.6 | 4.6 to 5.6 | mm | Heat-set insert outside diameter | CNC Kitchen Threaded Inserts M3 Standard (M3 x 5.7), outer diameter D1 4.6 mm |
| `insert_len` | 5.7 | 5.7 to 5.7 | mm | Heat-set insert length | CNC Kitchen M3 x 5.7 table, length L 5.7 mm; fixed by the part |
| `insert_bore_d` | 3 | 3 to 3 | mm | Heat-set insert bore | M3 nominal thread diameter; fixed by the part |
| `insert_hole_d` | 4 | 3.8 to 4.4 | mm | Insert hole in the handle posts | CNC Kitchen M3 x 5.7 table, hole diameter D3 4.0 mm |
| `key_l` | 20 | 14 to 30 | mm | Stacking key length | Proposed default |
| `key_w` | 8 | 6 to 12 | mm | Stacking key width | Proposed default |
| `key_h` | 4 | 3 to 5 | mm | Depth a key stands into each unit | Proposed default |
| `key_lead` | 0.8 | 0.4 to 1.5 | mm | Key lead-in chamfer | Proposed default |
| `key_clear` | 0.4 | 0.2 to 0.6 | mm | Diametral clearance of a key in its socket | Set from fit-test-coupon: a slot the tab slides freely in. Proposed default until the coupon is printed |
| `key_x` | 45 | 30 to 55 | mm | Key distance from the centre line | Proposed default |
| `pull` | 0 | 0 to 100 | mm | How far the drawers are pulled out | Display offset, not a dimension; 100 mm is just under pull_max (101 mm at the defaults) |
| `explode` | 0 | 0 to 60 | mm | Exploded-view spread | Display offset for the exploded view, not a dimension |

Derived: `bay_w = unit_w - 2*wall`, `bay_h = drawer_h + 2*gap_z`, `pitch_z = bay_h + shelf_t`, `unit_h = 2*cap_t + 3*bay_h + 2*shelf_t`, `drawer_w = bay_w - 2*side_clear`, `drawer_len = unit_d - wall - back_gap`, `groove_d = rail_h - side_clear + slide_clear`, `groove_h = rail_w + slide_clear`, `bump_rear = stop_y + ramp_l + bump_flat`, `pull_max = drawer_len - drawer_wall - bump_rear`, `drawer_off = pull + explode`, `handle_y = pull + 2*explode`, `handle_l = handle_pitch + post_d + 2*bar_end`, `socket_l = key_l + key_clear`, `socket_w = key_w + key_clear`, `socket_d = key_h + 0.5`.

Combinations to keep valid (the check walks one parameter at a time, plus all at minimum and all at maximum): `drawer_wall` at least `groove_d + 1.6`, `bump_h` above `gap_z`, `cap_t` at least `key_h + 3`, `pull` at most `pull_max`.

## How it is built

`generate.py` writes `build.json`. X is across the unit, centred on 0; Y runs from the front (0) to the back (`unit_d`); Z is up from the bottom.

1. 38 driving parameters and 19 derived ones.
2. **Frame**: a U-shaped wall profile (open at the front) extruded between the caps, then the bottom cap, two shelves and the top cap as full-footprint plates. All plates are joined to one body.
3. **Rails Left / Right**: three rectangles each (one per bay) on a YZ sketch at each wall, extruded `rail_h` inward, from Y = `front_t` back into the back wall.
4. **Stop Bumps**: three ramp-and-flat polygons on a YZ sketch, one per bay ceiling, extruded `bump_w` symmetric about X = 0.
5. **Key Sockets Bottom / Top**: four rectangles cut `socket_d` into the caps.
6. For each of three drawers: **Outline** extruded `drawer_h`; **Cavity** cut down to `floor_t`; a **Groove** each side, cut from `front_t` through the open rear; two **Screw Holes**, `solid.hole` with `clearance: "M3"` and `head: "ISO 4762"`, counterbored from the inside of the front panel.
7. For each of three handles: **Bar**, **Posts** joined, and two **Insert Holes** cut into the post ends. Six **Insert** bodies are plain 4.6 mm envelopes with a 3 mm bore, from the maker's table. Six **M3 Screw** parts (`parts.insert`, `flip`) are seated on the counterbore walls, so they follow the holes.
8. **Key Left / Right**: an octagonal X-by-Z section (lead-in chamfers `key_lead` on the long edges) extruded `key_l` along Y.
9. Print faces on every printed body, then `inspect.interference` with the six insert-in-handle pairs declared.

Every sketch ends at 0 degrees of freedom.

## Assembly sequence

1. Heat-set the six inserts into the handle posts.
2. Slide each drawer into its bay from the front, back wall first. The groove's open end takes the rail. The back wall meets the ramp of the stop bump: press straight in, the frame ceiling flexes `bump_h - gap_z` (0.5 mm at the defaults) and the wall snaps past. **Not tested on a print**: a stiff or brittle print may need a lower `bump_h` or a longer `ramp_l`.
3. Fit each handle from the front. From the inside of the drawer, drive two M3 x 10 screws through the front panel into the inserts (head into the counterbore, 5.7 mm of insert engaged, 0.4 mm of hole left under the screw tip).
4. To stack: press the two keys into the top sockets of the lower unit, then lower the next unit on them.

To remove a drawer, pull it to the stop and lift it past the bump with a firm pull. Removal force depends on `bump_h` and the print; it is not checked.

## Hardware and sources

| Part (inventory id) | Qty | Role | Dimensions used | How it is modelled here |
| --- | --- | --- | --- | --- |
| `m3x10-socket-head-screw` | 6 | Handle screws | Head 5.5 x 3.0 mm, shank 10 mm (ISO 4762); M3 clearance 3.4 mm (ISO 273 normal) | SolidCraft standard part, seated on the counterbored holes |
| `m3x5.7-heat-set-insert` | 6 | Handle inserts | D1 4.6, hole D3 4.0, length 5.7, minimum wall 1.6 mm (CNC Kitchen M3 x 5.7 table) | Plain 4.6 mm x 5.7 mm envelope with a 3 mm bore, in a 4.0 mm hole 6.7 mm deep |

The M3 x 10 screws and M3 x 5.7 inserts are already in the hardware inventory; no new part was added. Nothing else is bought. Everything else on the page is `Proposed default` until a unit is printed.

Assumptions, marked: all clearances (`slide_clear`, `key_clear`, `side_clear`, `gap_z`, `back_gap`), the stop bump geometry, the wall and plate thicknesses and the handle shape are proposed defaults, not measured. PETG or PLA is assumed; no strength, creep or wear has been tested.

## Check results

`python3 tools/check_entry.py --export library/modular-drawer-unit`: **PASS** with SolidCraft 0.67.1 on 2026-12-19. The build rebuilds, every parameter was walked to both ends of its range and back with no failing feature, every sketch at 0 dof and every body closed, and the frozen checks (default, all-minimum, all-maximum, drawers pulled 60 mm) pass.

Hand formulas for the frozen checks (all in mm and mm³), with `b = bay_w`, `d = unit_d`, `w = wall`:

- Frame = `unit_w*d*unit_h - 3*b*(d - w)*bay_h + 6*rail_h*(d - w - front_t)*rail_w + 3*bump_w*bump_h*(ramp_l/2 + bump_flat) - 4*(key_l + key_clear)*(key_w + key_clear)*socket_d`
- Drawer = `drawer_w*drawer_len*drawer_h - (drawer_w - 2*drawer_wall)*(drawer_len - drawer_wall - front_t)*(drawer_h - floor_t) - 2*groove_d*(drawer_len - front_t)*groove_h - 2*(pi/4*3.4^2*(front_t - 3.3) + pi/4*6.1^2*3.3)`
- Handle = `handle_l*bar_h*bar_t + 2*pi/4*post_d^2*(handle_reach - bar_t) - 2*pi/4*insert_hole_d^2*(insert_len + 1)`
- Key = `key_l*(key_w*2*key_h - 2*key_lead^2)`

| Check | Expected | Measured | Result |
| --- | --- | --- | --- |
| Frame volume at defaults | 639081.52 mm³ | 639081.52 mm³ | Pass |
| Drawer 1 volume at defaults | 144587.171 mm³ | 144587.171 mm³ | Pass |
| Handle 1 volume at defaults | 7912.672 mm³ | 7912.672 mm³ | Pass |
| Key volume at defaults | 1254.4 mm³ | 1254.4 mm³ | Pass |
| Frame, Drawer 1, Handle 1, Key at every parameter at its maximum | 1919946.48, 466015.616, 24384.76, 3465.0 mm³ | same | Pass |
| Frame, Drawer 1, Handle 1, Key at every parameter at its minimum | 350314.64, 80990.57, 3868.894, 499.52 mm³ | same | Pass |
| Frame bounding box at defaults | 140 x 160 x 122 mm | 140 x 160 x 122 mm | Pass |
| `pull_max` at defaults | 101 mm | stop engages between 100.9 and 103 mm | Pass |
| Interference at defaults (53 candidate pairs) | none except the six insert-in-handle pairs | those six only, 23.1 mm³ each | Pass |
| Insert-in-handle overlap | `pi/4*(4.6^2 - 4.0^2)*5.7` = 23.1 mm³ | 23.1 mm³ | Pass, intended: heat-set press fit |
| Interference at pull 50 mm and 100.9 mm | none | none | Pass |
| Interference at pull 103 mm (2 mm past the stop) | one overlap per drawer: `bump_w*2*(bump_h - gap_z)` = 30 mm³ | 30.0 mm³ each, Frame with Drawer 1, 2 and 3 | Pass, shows the stop engages |
| Interference at explode 60 mm, and at pull 100 with explode 60 | none | none | Pass |
| Rail-to-groove clearance (pull 60) | `slide_clear/2` = 0.2 mm | 0.2 mm | Pass |
| Stop gap at pull 100.9 | 0.1 mm | 0.1 mm | Pass |
| Screw tip to insert-hole bottom | 6.7 - 6.3 = 0.4 mm | 0.4 mm | Pass |
| Closed drawer position | front face flush with the frame front | drawer front at Y = 0, rail front end touching the groove land | Pass |

## Print test

Not printed yet. When printed: printer, material, nozzle, layer height, orientation, measured slide and key fits, drawer push and pull force, and stop snap-past force.

## Known limits

- Not printed. Fit clearances are proposed defaults; print [fit-test-coupon](../fit-test-coupon/) first and set `slide_clear` and `key_clear` from it.
- The stop bump is rigid in CAD. Whether a printed frame ceiling flexes enough to let the drawer back wall past, and how many cycles it lasts, is untested.
- With the drawer pulled to the stop, 47 mm of rail is engaged in the groove at the defaults. A loaded drawer will tilt and sag at that point; no load was analysed.
- Stacked units are held by gravity and key friction only.
- Each rail's walls and the 2.1 mm of drawer wall behind the groove are thin at the defaults; layer direction there is across the load.
- The drawer is an open tray: no divider, label slot or front lip is modelled.
