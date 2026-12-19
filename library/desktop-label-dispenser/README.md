# Desktop label dispenser

**Teaches:** designing a path for flexible material. The web's height (the roll's lowest point) and its centre line (X = 0) are the two fixed datums; the roll cradle, the guide rails, the sensor and the cheeks all hang from them, so a different label width moves only X positions and the feed path and the sensor's optical axis stay where they were.

![preview](preview.png)

![exploded](exploded-preview.png)

Status: `validated_cad` (builds, parameter walk, frozen checks, label-width before/after test and assembly-path test pass). Nothing is printed. Several sizes are **assumed** and marked below.

Built from original sketches. The sensor outline comes from Omron's published datasheet and the label stock limits from Zebra's published media specification; no third-party geometry is used.

## Parts

| Part | Body | Process | Notes |
| --- | --- | --- | --- |
| Base | `Base` | printed | Deck plate, two cheeks with open-top U slots for the cradle's journals, six insert holes |
| Roll cradle | `Roll Cradle` | printed | Spindle (core diameter less `core_fit`) with a fixed left flange and journal, insert hole in its right end |
| Flange cap | `Flange Cap` | printed | Right flange and journal; bore over the spindle's end; one M3 x 10 into the end insert |
| Feed guide | `Feed Guide` | printed | Two rails `guide_clear` from the web, a bridge over it at the rear, two screw feet |
| Peel plate | `Peel Plate` | printed | Flat top `peel_gap` under the web, nose of radius `peel_r`, sloped front face, two deep counterbores |
| Sensor bracket | `Sensor Bracket` | printed | Pocket for the sensor (open at the top and toward the web), two clamp inserts, two screw feet |
| Sensor clamp | `Sensor Clamp` | printed | Plate on the bracket with a hook in front of the sensor body's top shoulder |
| Slot sensor | `Ref Sensor` | bought, reference only | Omron EE-SX670: block and two arms from the datasheet outline |
| Label roll | `Ref Label Roll` | reference only | Annulus `roll_od` x 25.4 mm core x web width |
| Web | `Ref Web` | keep-out | 0.2 mm slab from just after the roll's lowest point to the peel nose; the proof of the feed path |

Editable subassemblies are in [subassemblies/](subassemblies/): `base`, `roll-cradle` (cradle, cap, roll) and `feed-path` (guide, peel plate, sensor bracket and clamp, sensor and web), each a `*.build.json` and the saved design, with the same parameters.

## Feed path

Z = 0 under the base, Y runs from the rear of the base to the front, X is across the web.

1. The web leaves the roll's lowest point horizontally at `web_z` (22 mm) and runs toward +Y.
2. At `sy` it passes between the sensor's arms; the slot floor is `edge_gap` outside the web's left edge, and the optical axis is `axis_in` = 4.8 - `edge_gap` - `liner_m` inside the label's edge.
3. It runs through the guide: rails `guide_clear` from each edge, bridge `guide_top_gap` above it.
4. It rides `peel_gap` above the peel plate's flat top to the nose; the liner turns down the sloped face and the label carries straight on.

## Alignment and retention (kept separate)

| Joint | Located by | Held by |
| --- | --- | --- |
| Cradle to base | Journals in U slots (`mount_clear` per side) | The roll's and cradle's weight; lifts straight out |
| Cap to spindle | Bore on the spindle's end (`mount_clear`) | One M3 x 10 into an insert in the spindle's end, 4.5 mm of thread in the insert |
| Sensor to bracket | Pocket walls, floor and back wall (`mount_clear`) | Clamp, two M3 x 8; the hook stops it sliding toward the web |
| Bracket, guide, peel plate to base | Outlines on the deck (no keys; the screw holes are the only location) | Two M3 x 8 each into inserts |

## Shared parameters

| Parameter | Drives |
| --- | --- |
| `lab_w`, `liner_m` | `web_w`: cheek X, flange X, sensor X, guide rail X, base width, peel plate width. Never Y or Z |
| `roll_od` | Spindle height and Y, sensor Y, guide and peel Y, base length |
| `edge_gap`, `liner_m` | The sensor's X, so the optical axis is 4.8 - `edge_gap` - `liner_m` inside the label |
| `guide_clear`, `peel_gap`, `peel_r` | Rails, peel plate top and nose |
| `core_fit`, `side_clear`, `mount_clear` | Spindle, flange spacing, journal slots, cap bore and sensor pocket |

## Parameters

| Name | Default | Range | Unit | Drives | Source |
| --- | --- | --- | --- | --- | --- |
| `lab_w` | 40 | 20 to 100 | mm | Label width: the cheeks, flanges, sensor X position, guide rails and base width follow it; nothing in Y or Z does | Zebra desktop range 15 to 108 mm (docs.zebra.com); checked 20 to 100 |
| `liner_m` | 1 | 0.5 to 2 | mm | Backing liner margin past each label edge | Assumed, varies by stock |
| `roll_od` | 76 | 60 to 100 | mm | Roll outside diameter: spindle height and Y, sensor Y and everything ahead of it | Assumed 3 in; Zebra maximum 127 mm |
| `core_fit` | 0.5 | 0.3 to 0.8 | mm | Core to spindle clearance (diameter) | From fit-test-coupon |
| `side_clear` | 1 | 0.5 to 2 | mm | Roll to flange clearance per side | Proposed |
| `guide_clear` | 0.6 | 0.3 to 1 | mm | Web to guide rail clearance per side | Proposed |
| `edge_gap` | 1 | 0.5 to 1.5 | mm | Web edge to sensor slot floor; sets how far the optical axis is inside the label (4.8 - edge_gap - liner_m) | Proposed |
| `peel_r` | 1 | 0.5 to 2 | mm | Peel nose radius | Assumed, not tested |
| `peel_gap` | 0.2 | 0.1 to 0.5 | mm | Web to peel plate top | Proposed |
| `mount_clear` | 0.3 | 0.15 to 0.5 | mm | Cap bore, journal slot and sensor pocket clearance | From fit-test-coupon |
| `wall` | 2.4 | 2 to 3.2 | mm | Wall thickness (sensor bracket back wall) | Proposed |

Bought-part sizes and layout constants are derived parameters in the build, each with its source in its comment.

## Print orientation and splits

- **Base:** deck down; the cheeks stand up (73 mm at the defaults, 85 mm at the largest case). The base is 92 x 161 mm at the defaults and 156 x 186 mm at the largest case, so it needs a bed of about 160 x 190 mm or more for wide labels. Journal slots print as open U shapes, no supports.
- **Roll cradle:** on its side along the spindle, flange down; or standing on its flange with the spindle up (47 mm tall): the layer lines then run across the spindle, weaker in bending. The side orientation needs support under the flange rim only.
- **Flange cap:** disk face down, boss up.
- **Feed guide:** upside down, bridge on the bed; the feet need supports. Printing it right way up bridges the web channel and is not recommended for wide labels.
- **Peel plate:** flat bottom down; the nose and sloped face need a little support or a 45 degree print. Keep the top face smooth.
- **Sensor bracket, sensor clamp:** flat bottom down; no supports.
- **Splits:** seven parts so each prints flat or nearly; the web path is fixed by the base, the peel plate and the guide, not by the cradle.

## Assembly sequence

1. Heat-set the nine M3 inserts: six in the base, two in the sensor bracket's top, one in the spindle's right end.
2. Screw the sensor bracket to the base (2 x M3 x 8 through its foot).
3. Drop the sensor into its pocket from above, tips toward the web; fit the clamp, 2 x M3 x 8.
4. Screw the peel plate (2 x M3 x 8) and the feed guide (2 x M3 x 8) to the base.
5. Outside the base: slide a roll onto the spindle from the right, slide the flange cap onto the spindle's end, fix it with the M3 x 10.
6. Lower the cradle with the roll into the cheek slots.
7. Thread the web under the roll, between the sensor's arms, through the guide, over the peel plate's top, and round the nose with the liner.

Steps 3 to 6 are the paths in `assembly_path_test.py`.

## Hardware and sources

| Part (inventory id) | Qty | Role | Dimensions used | How it is modelled here |
| --- | --- | --- | --- | --- |
| `m3x5.7-heat-set-insert` | 9 | Six in the base, two in the bracket, one in the spindle | hole 4.0 mm, wall at least 1.6 mm | Plain 4 mm holes, 7 mm deep |
| `m3x8-socket-head-screw` | 8 | Guide, peel plate, bracket, clamp | head 5.5 x 3.0 mm | `parts.insert`, seated in counterbores |
| `m3x10-socket-head-screw` | 1 | Flange cap | head 5.5 x 3.0 mm | `parts.insert` with a point and direction on the cap's axis |
| `omron-ee-sx670-slot-sensor` | 1 | Gap / edge sensor | outline below | Reference body |

Cited:

- Zebra ZD421 / ZD621 desktop printer user guide, General Media and Print Specifications: label width 15 to 108 mm (direct thermal), roll outside diameter at most 127 mm, core inside diameter 12.7 or 25.4 mm, media thickness 0.06 to 0.1905 mm. <https://docs.zebra.com/us/en/printers/desktop/zd421-and-zd621-desktop-printers-user-guide/media/general-media-and-print-specifications.html>
- Omron EE-SX47/67 datasheet, EE-SX670: slot width 5 mm, opaque sensing object 2 x 0.8 mm minimum, 940 nm infrared LED. The outline numbers (body block 8.4 x 19 mm, 13.8 mm arms, 13.4 mm over both arms, optical axis 9 mm from the tips, 6.4 mm depth) were read off the Dimensions page, which is a drawing, so they carry the reading error of a scaled PDF view. <https://www.fa.omron.co.jp/data_pdf/cat/ee-sx47_67_ds_e_13_4_csm483.pdf>

**Assumed, not cited:** liner margin (`liner_m`) 1 mm, roll as wide as the liner, default roll diameter 76 mm, peel nose radius 1 mm, every clearance not from the fit-test-coupon, the spindle, cheek and guide sizes, 8 mm base thickness and 14 mm web lift.

## Check results

`python3 tools/check_entry.py library/desktop-label-dispenser`, solidcraft 0.67.1, 2026-12-19. Frozen volumes and bounding boxes are in `entry.json`; those marked "Hand" were worked out from the dimensions before comparing (peel plate, flange cap, sensor clamp, roll cradle, reference roll, web) and match to 0.01 mm3. The base, sensor bracket and feed guide are regression values.

Label-width before/after test (`parameter_test.py`, results in `parameter-test-results.json`):

| Check | Expected | Measured | Result |
| --- | --- | --- | --- |
| Y and Z extents of guide, peel plate, bracket, clamp, sensor, web, label width 20, 40, 60, 100 mm | identical to the 40 mm case | identical | pass |
| Optical axis inside the label edge, liner 1, edge gap 1 | 4.8 - 1 - 1 = 2.8 mm | 2.8 mm in all four widths | pass |
| Same, liner 2 mm, edge gap 1.5 mm, 100 mm labels | 1.3 mm (at least 1 mm) | 1.3 mm | pass |
| Same, liner 0.5 mm, edge gap 0.5 mm, 20 mm labels | 3.8 mm | 3.8 mm | pass |
| Web to feed guide, every case | `guide_clear` = 0.6 mm | 0.6 mm | pass |
| Web to peel plate, every case | `peel_gap` = 0.2 mm | 0.2 mm | pass |
| Web to sensor slot floor | `edge_gap` (1, 1.5, 0.5 mm) | 1, 1.5, 0.5 mm | pass |
| Roll to cradle spindle, every case | (`core_fit`)/2 = 0.25 mm | 0.25 mm | pass |
| Roll to flange cap, to base | `side_clear` = 1 mm; at least 7 mm | 1 mm; 7 mm | pass |
| `inspect.interference` across all bodies, screws excluded, every case | 0 | 0 | pass |

Assembly paths (`assembly_path_test.py`, `assembly-path-results.json`): see the file; the result is listed under Known limits if any step fails.

## Print test

Not printed yet. When printed: printer, material, nozzle, layer height, orientation, whether the peel nose turns a real liner, and the sensor's response to the stock's gap.

## Known limits

- **The sensor is an on/off transmissive slot sensor for opaque objects.** Whether it tells a label's gap from the label depends on the stock's opacity; thermal label stock often needs a gap sensor with an adjustable threshold. This model places the sensor and keeps its axis inside the label; it does not prove it triggers. Bench test with the stock.
- The sensor outline numbers (especially its 6.4 mm depth) are read off a drawing, and its own mounting holes are not used.
- The peel nose radius and the web lift are assumptions; nothing says a 1 mm radius peels any given label.
- `liner_m` + `edge_gap` must stay at most 3.8 mm or the optical axis reaches the label's edge (range limits keep it at 1.3 mm or more).
- Roll cradle spans fixed sizes: the cheek height and the base length grow with `roll_od`; a 100 mm roll needs a base about 186 mm long.
- Cables, the sensor's connector and wire routing, and a cover are not modelled.
- The cheeks' open slots hold the cradle by gravity only: a very light roll can lift out when pulled hard.
- The roll is assumed as wide as the web; real rolls differ.
