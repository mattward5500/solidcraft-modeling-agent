# Flexure microscope stage

**Teaches:** making the optical axis the datum, so the housing and the electronics can change without moving anything on it. X = Y = 0 on the axis and Z = 0 at the sample surface. The stage, the optics and the LED are placed from there; the stand hangs below the stage frame and the electronics box sits beside the stand, so `stand_h`, `stand_w` and the box's parameters change those parts and nothing on the axis. Also shows:
- a two-level flexure XY stage cut from one printed plate, where the push pad length sets each screw's travel;
- location kept apart from retention at every joint (pins, a pocket and a bore locate; screws hold), as in [raspberry-pi-4-case-with-fan](../raspberry-pi-4-case-with-fan/).

![preview](preview.png)

![exploded](exploded-preview.png)

Status: `validated_cad` (builds, parameter walk and 45 frozen checks pass, every volume and box worked by hand, camera, Pi, LED, slide and push screws checked for fit). Not printed yet. **Flexure stiffness, fatigue and the force the push screws need are untested**, and so is the optics.

## Subassemblies

Each is saved as an editable design in `subassemblies/` (`<name>.json`) with its build script (`<name>.build.json`); every script carries the full parameter set.

| Subassembly | Parts | Interface |
| --- | --- | --- |
| `xy-stage` | Stage, Sample Table | Outer frame on the stand's legs (four M3 x 10); table on the platform (two pins, two M3 x 8) |
| `optics` | Optics Bridge, Optics Tube, Camera Cover | Bridge under the outer frame (four M3 x 10); tube in the bridge's bore at its focus, held by an M3 x 8 clamp screw |
| `illumination` | LED Arm | Two M3 x 10 into the outer frame's +Y face; LED on the axis |
| `stand` | Stand | Four legs under the outer frame's corners |
| `electronics` | Electronics Box, Electronics Lid | Free-standing beside the stand; camera ribbon through the lid's slot |

## Parts

| Part | Body | Process | Notes |
| --- | --- | --- | --- |
| Stage | `Stage` | PETG, printed | Outer frame (12 mm deep), X frame on four leaf flexures, platform on four more, two push pads, the Y screw's boss, a hole for the optics tube |
| Sample table | `Sample Table` | PETG, printed | 7 mm plate on the platform with a 2 mm skin over the lens and a 14 mm light aperture; a 75 x 25 mm slide clears the frames |
| Optics bridge | `Optics Bridge` | PETG, printed | Bar under the stage with posts to the outer frame, the tube's bore and the focus clamp insert |
| Optics tube | `Optics Tube` | PETG, printed | Camera plate with the board pocket and holder pocket, the tube, a 5 mm light channel, and the lens seat at its top |
| Camera cover | `Camera Cover` | PETG, printed | Plate, four pillars with inserts, two posts that hold the board in its pocket |
| LED arm | `LED Arm` | PETG, printed | Foot and column on the outer frame's +Y face, a beam over the axis with the LED's bore |
| Stand | `Stand` | PETG, printed | Floor plate and four corner legs |
| Electronics box and lid | `Electronics Box`, `Electronics Lid` | PETG, printed | Pi 4 on pins, held by the lid's posts; two port windows; ribbon slot over the camera connector |
| Raspberry Pi Camera Module v2, Raspberry Pi 4, 5 mm LED, camera ribbon | (reference only) | bought | The camera's lens is unscrewed and fitted reversed in the tube's seat |

## Location and retention (kept separate)

| Joint | Located by | Held by |
| --- | --- | --- |
| Sample table on platform | Two 3 mm pins in holes | Two M3 x 8 up through counterbores into the table's inserts |
| Stage on stand | Leg tops under the frame corners | Four M3 x 10 down through counterbores into leg inserts |
| Bridge on stage | Posts under the frame's ±Y sides | Four M3 x 10 down through counterbores into post inserts |
| Tube in bridge | The bore (0.15 mm sliding gap) | M3 x 8 clamp screw in an insert on the bridge's +X side |
| Camera board | Its edges in the plate's pocket (0.15 mm gap) | The cover's two posts, 0.2 mm under the board, on the upper holes' pads |
| Lens | The seat at the tube's top | Friction (a drop of glue if loose) |
| LED | The bore, flange on the counterbore | Its leads, and friction |
| LED arm | Its foot against the frame's +Y face | Two M3 x 10 into inserts |
| Pi 4 | Four pins in its holes | The lid's four posts; four M3 x 10 into lug inserts |

## How the stage moves

- The X frame hangs from the outer frame on four leaf flexures along Y (two each side), so it moves in X only.
- The platform hangs from the X frame on four leaf flexures along X, so it moves in Y relative to the X frame.
- The X push screw (outer frame, +X) pushes the X frame towards -X; the Y push screw (in a boss on the X frame, so it rides with it) pushes the platform towards +Y. The flexures push back.
- Each screw stands `scr10 - ins_len` = 4.3 mm past its insert when seated. The pad sits 4.3 - `act_travel` from the screw's tip, so the screw meets the pad after 1.3 mm and has `act_travel` (3 mm) to go. The fit check puts both screws at the moment they meet their pads: tip on the pad, head `act_travel` above its seat.
- The tube's hole in the platform and its pocket in the table are `tube_od + 2·√2·act_travel + 2 mm` across, so the tube stays 1 mm clear when both screws are fully in.
- The Y screw is reached through a key hole in the outer frame's -Y wall, `act_travel + 5 mm` across, because the screw moves with the X frame.

## Parameter test: what stays fixed

| Case | Stage, Sample Table, Optics Bridge, Optics Tube, Camera Cover, LED Arm | Stand | Electronics |
| --- | --- | --- | --- |
| Before: defaults | | floor 160 x 160 at Z -90 | beside the stand, 20 mm away |
| Housing after: `stand_h` 120, `stand_w` 200 | same box and volume as defaults | floor 200 x 200 at Z -120 | moves with the stand |
| Electronics after: `box_margin` 6, `top_clear` 10, `box_gap` 50 | same box and volume as defaults | same | bigger box, 50 mm away |

Six parts carry the optical axis, and all six have the same frozen box and volume in both after cases (entry.py asserts it). Their boxes are centred on X = 0, and the tube, lens seat, light aperture and LED bore are all drawn at X = Y = 0, so the axis cannot move. The fit check finds the lens, LED, camera board and slide where they were in both cases.

## Parameters

| Name | Default | Range | Unit | Source |
| --- | --- | --- | --- | --- |
| `pl_w` | 40 | 40 to 56 | mm | Platform and table size; at 40 the table screws still clear the tube's hole at the largest tube and travel |
| `flex_t` | 0.8 | 0.6 to 1.2 | mm | Leaf flexure thickness: 2 to 3 perimeters of a 0.4 mm nozzle. Stiffness untested |
| `flex_l` | 10 | 8 to 14 | mm | Flexure length and every gap the frames move in |
| `act_travel` | 3 | 2 to 4 | mm | Push screw travel; sets the pads and the tube's hole |
| `stage_t`, `ring_w`, `frame_w`, `frame_h`, `flex_in` | 6, 6, 10, 12, 4 | see entry.json | mm | Plate, ring and frame sizes; `ring_w` 6 holds the Y screw's 5.7 mm insert |
| `tube_l` | 36 | 36 to 50 | mm | Camera board to lens seat: assumed optics, set by the lens. Under 36 the camera plate can reach the bridge |
| `focus` | 1.5 | 0 to 3 | mm | How far the tube is lowered from the top of its focus range |
| `tube_od`, `tube_gap` | 16, 1 | see entry.json | mm | Tube size and its gap under the table's skin |
| `led_z` | 25 | 15 to 40 | mm | LED tip above the sample |
| `stand_h` | 90 | 85 to 130 | mm | Sample height above the table; at 85 the camera cover still clears the floor by 17 mm at the longest tube |
| `stand_w` | 160 | 150 to 200 | mm | Floor size; never smaller than the outer frame |
| `box_gap`, `box_margin`, `top_clear` | 20, 3, 3 | see entry.json | mm | Electronics box place and size |
| `slide_clear`, `lens_clear`, `pin_clear`, `pocket_clear`, `clamp_gap` | 0.15, 0.1, 0.2, 0.15, 0.2 | see entry.json | mm | Clearances from [fit-test-coupon](../fit-test-coupon/) |

## Print orientation

- **Stage:** upside down, on its top face. Every flexure, frame and pad starts on the bed, and the pads and the Y boss stand up from it. No supports.
- **Sample table:** upside down, on its top face; the pins point up.
- **Optics bridge:** on its underside; the posts point up.
- **Optics tube:** on the camera plate's underside; the tube stands up. The board pocket's ceiling bridges 25 mm.
- **Camera cover:** on its underside.
- **LED arm:** on the back of its column, so the beam stands up as a wall and the LED bore runs sideways.
- **Stand, electronics box:** on their undersides. **Lid:** upside down.

## Assembly sequence

1. Heat-set the inserts: four in the stand's legs, four in the bridge's posts and one in its clamp boss, four in the stage (the X screw's from outside through its counterbore, the Y screw's through the key hole, the LED arm's two in the +Y face), two in the table, four in the cover's pillars, four in the box's lugs.
2. Screw the bridge under the stage: four M3 x 10 from the top.
3. Screw the stage onto the stand: four M3 x 10 from the top.
4. Fit the table onto the platform's pins and screw it on from below: two M3 x 8.
5. Unscrew the camera's lens and press it, reversed, into the tube's seat. Fit the ribbon to the camera, lay the board in the plate's pocket and screw the cover on: four M3 x 8 from the top of the plate.
6. Slide the tube up through the bridge's bore until it sits `focus` below its top position, and nip the clamp screw (M3 x 8).
7. Fit the LED in the arm and screw the arm to the frame's +Y face: two M3 x 10.
8. Turn the two push screws (M3 x 10) into their inserts until each just meets its pad.
9. Drop the Pi 4 onto its pins in the box, feed the ribbon in through the lid's slot to the camera connector, and screw the lid on: four M3 x 10.

## Hardware

| Part | Qty | Role |
| --- | --- | --- |
| `m3x10-socket-head-screw` | 16 | Two push screws, four stand, four bridge, two LED arm, four lid |
| `m3x8-socket-head-screw` | 7 | Focus clamp, four camera cover, two sample table |
| `m3x5.7-heat-set-insert` | 23 | Stage 4, legs 4, bridge 5, table 2, cover pillars 4, box lugs 4 |

## Checks

`python3 tools/check_entry.py --export library/flexure-microscope-stage`: **PASS** with SolidCraft 0.67.1 on 2026-12-19. The build rebuilds, every parameter was walked to both ends of its range and back with no failing feature and every sketch at 0 dof, and 45 frozen checks pass (nine parts at defaults, all-max, all-min, and the two after cases). `inspect.interference` finds nothing between the parts in any of them.

Every volume and box is worked by hand (hand.py) and matches the build in all five cases. The one curved overlap, where the clamp screw's hole meets the tube's bore, is integrated numerically; each lug's overlap with the box outline is worked in closed form.

| Part | Defaults (mm³) | Box (mm) |
| --- | --- | --- |
| Stage | 64015.505 | x, y -56 to 56, z -19 to -7 |
| Sample Table | 8024.046 | x, y -20 to 20, z -10 to 0 |
| Optics Bridge | 25733.203 | x -14.85 to 14.85, y -56 to 56, z -29 to -19 |
| Optics Tube | 12046.519 | x -20.8 to 20.8, y -16.8 to 11.662, z -41.62 to -4.5 |
| Camera Cover | 4095.671 | z -48.32 to -41.62 |
| LED Arm | 15794.382 | x -22 to 22, y -10 to 62, z -19 to 34.6 |
| Stand | 129800.354 | x, y -80 to 80, z -90 to -19 |
| Electronics Box | 37282.625 | x -54.1 to 54.6, y -179.2 to -100, z -90 to -62.6 |
| Electronics Lid | 28239.820 | z -81.4 to -58.6 |

**Fit.** For this check only, reference bodies are added after the parameter changes: the camera board (with holes), its lens holder and ribbon connector, the reversed lens in its seat, the LED, the Pi 4 board (with holes) and its two connector groups, both push screws where they meet their pads, and a 75 x 25 x 1 mm slide on the table, shifted by the full travel.

| Case | Interference | Nearest |
| --- | --- | --- |
| Defaults, both after cases | none | push screws on their pads, heads 0.3 clear in their counterbores; camera board on its pocket's ceiling, 0.15 from its edges; cover posts 0.2 under it; holder 0.2 in its pocket; LED 0.1 in its bore; Pi 0.2 under the lid's posts |
| Every parameter at its maximum | none | as above, with the larger clearances |
| Every parameter at its minimum | none | cover posts touch the board (`clamp_gap` 0) |

The tube stays 5.243 mm from the platform at defaults and 6.657 mm at the largest tube and travel, 2.5 mm under the table's skin, and 0.15 mm in the bridge's bore.

## Sources and assumptions

- OpenFlexure Microscope low-cost build and its bill of materials (build.openflexure.org): used only as a parts and assembly reference: a flexure stage moved by M3 screws, the Raspberry Pi Camera Module v2's own lens reversed as the optics, a Raspberry Pi 4, and a 5 mm LED in place of the illumination board. No geometry, STL, 3MF or STEP was taken from it; this design is original and much simpler (no Z flexure, no motors).
- Raspberry Pi Camera Module 3 product brief, as in pi-timelapse-camera-pod: board 25 x 23.862 x 1.12 mm, holes on 21 x 12.5 mm, connector 3.2 mm deep. The brief says the board and holes are as Camera Module 2.
- Raspberry Pi 4 Model B mechanical drawing RP-008343-DS-1, as raspberry-pi-4-case-with-fan: 85 x 56 mm, holes 2.7 mm on 58 x 49 mm, connector heights; camera connector 45 mm from the left edge.
- M3 x 5.7 insert and M3 screws from hardware/INVENTORY.md; M3 clearance 3.4 mm (ISO 273).
- **Assumed:** the camera's lens holder (8.5 mm square, 4.5 mm tall); the lens (6 mm across, in a 3 mm seat); `tube_l` 36 mm and the 4.5 mm from the lens's top to the sample that the defaults give; the LED (5.8 x 1 mm flange, 8.6 mm below it); the Pi 4 board thickness (1.4 mm); its camera connector 11.5 mm from the bottom edge (scaled).

## Known limits

- **Flexure stiffness, fatigue and the push force are untested.** At 0.8 mm the flexures may be too stiff or too soft for an M3 screw by hand; print a stage at two `flex_t` values first.
- The optics are not checked: `tube_l` and the lens-to-sample distance depend on the lens and must be set by test. There is no fine Z focus, only the sliding tube and its clamp.
- Push screws only push; the flexures alone bring the stage back. There are no hard stops past `act_travel`.
- The camera ribbon's bend and length are not modelled.
- Not print tested.
