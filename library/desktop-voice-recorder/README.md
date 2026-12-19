# Desktop voice recorder

**Teaches:** building a product around a driver that can change size. The controls hang from the bottom edge and the speaker from the top edge, so changing `spk_d` reshapes only the grille, the speaker ring and the clamp ring. A reference body for the mic wiring proves the cable path stays clear. Every joint keeps location apart from retention.

![front](front-preview.png)

![back](preview.png)

![exploded](exploded-preview.png)

Status: `validated_cad` (builds, parameter walk and frozen checks pass, before/after speaker test and assembly-path test pass). Nothing is print tested. A lot of the electronics sizes are **assumed** and marked below.

Built from original sketches. The [Adafruit Voicebox FX guide](https://learn.adafruit.com/voicebox-fx) is the parts and assembly reference only (Feather, I2S amp, I2S mic, mini oval speaker, 18650 cell, M3 case screws); none of its geometry or 3MF files are used.

## Parts

| Part | Body | Process | Notes |
| --- | --- | --- | --- |
| Faceplate | `Faceplate` | printed | Front plate with the skirt as the whole side wall. Seven-slot speaker grille, 3 mm mic opening, two knob holes, a fader slot, two button holes. Behind the plate: speaker ring, mic ring, four corner posts with insert holes |
| Electronics carrier | `Electronics Carrier` | printed | Plate on the posts. Front: speaker clamp ring, mic pillar. Back: standoffs and pegs for the Feather and the amp, mic wiring slot, two insert pads |
| Battery holder (back cover) | `Battery Holder` | printed | Plate flush with the skirt. Hold-down posts with peg cups, two end walls and two saddles for the 18650, four access holes, two counterbored screw holes |
| Speaker | `Ref Speaker` | bought, reference only | Adafruit 3923 oval, 30 x 20 x 5 mm |
| Mic board | `Ref Mic` | bought, reference only | ICS-43434 breakout, size assumed |
| Feather | `Ref Feather` | bought, reference only | Feather RP2350, outline assumed |
| I2S amp | `Ref Amp` | bought, reference only | Adafruit 3006, 19.4 x 17.8 mm board |
| 18650 cell | `Ref Battery` | bought, reference only | Adafruit 1781, 69 x 18 mm |
| Mic wiring | `Ref Mic Wiring` | keep-out | Box from the mic board down through the slot and along the carrier's back to the Feather |

Editable subassemblies are in [subassemblies/](subassemblies/): each has a `*.build.json` and the saved design for the faceplate, the carrier (with its screws), the holder (with its screws), and the bought-part references. They share the same parameters.

## Location and retention (kept separate)

| Joint | Located by | Held by |
| --- | --- | --- |
| Speaker to faceplate | Stadium ring, `spk_gap` per side | Carrier clamp ring, stopping `clamp_gap` above the speaker rim |
| Mic board to faceplate | Rectangular ring, `board_clear` per side; opening over the port | Carrier pillar, `clamp_gap` above the board |
| Carrier to faceplate | Outline in the skirt, `car_clear` per side | Four M3 x 6 from the back into inserts in the corner posts |
| Feather and amp to carrier | Pegs through their holes (`peg_clear`) on standoffs | Holder posts, each with a cup for the peg tip, `clamp_gap` above the board (smaller than `peg_proud`) |
| 18650 cell | Saddles and end walls, `bat_clear` round it | The holder plate and the carrier's back |
| Holder to carrier | Outline in the skirt, `hold_clear` per side | Two M3 x 6 into inserts in the pads |

## Shared parameters

| Parameter | Drives |
| --- | --- |
| `W`, `L`, `wall` | Skirt, carrier and holder outlines, post, pad and screw positions |
| `spk_d`, `spk_l`, `spk_gap` | Speaker pocket ring, grille slots (seven, spread over `spk_d`), carrier clamp ring, speaker reference body. Nothing else |
| `car_clear`, `hold_clear` | Carrier and holder outlines in the skirt |
| `peg_clear`, `clamp_gap` | Pegs, hold-down post length, clamp ring and pillar length |
| Fixed to the bottom edge | Knob, fader and button positions (`ctrl_y1`, `ctrl_y2`, `ctrl_dx`, `btn_dx`) |
| Fixed to the top edge | Speaker top (`spk_top`), mic (`mic_x`, `mic_top`) and the wiring slot (`wire_x`) |

## Parameters

| Name | Default | Range | Unit | Source |
| --- | --- | --- | --- | --- |
| `W` | 90 | 90 to 110 | mm | Proposed: the 70 mm cell, end walls and pads |
| `L` | 140 | 140 to 170 | mm | Proposed |
| `wall` | 2.4 | 2 to 3.2 | mm | Proposed |
| `face_t` | 3 | 2.4 to 4 | mm | Proposed |
| `spk_d` | 20 | 18 to 40 | mm | Adafruit 3923 is 20 wide; range reaches round speakers |
| `spk_l` | 30 | 30 to 45 | mm | Adafruit 3923 |
| `spk_gap`, `car_clear`, `hold_clear`, `peg_clear` | 0.3 | 0.15 to 0.5 (`peg_clear` 0.2 to 0.5) | mm | From [fit-test-coupon](../fit-test-coupon/) |
| `board_clear` | 0.3 | 0.2 to 0.6 | mm | Proposed |
| `clamp_gap` | 0.3 | 0.2 to 0.5 | mm | Proposed; below `peg_proud` (0.8) |
| `bat_clear` | 0.6 | 0.4 to 1 | mm | Proposed |
| `wire_w` | 5 | 4 to 8 | mm | Proposed |

Bought-part sizes and layout constants are derived parameters in the build, each with its source in its comment.

## Print orientation and splits

- **Faceplate:** front face down (Z = 0 on the bed). The grille and holes are in the bed face; the skirt, rings and posts stand up. Keep the bed face clean.
- **Electronics carrier:** features stand out of both faces (clamp ring and pillar on the front, pegs, standoffs and pads on the back), so no face is flat on the bed. Print it back face down with supports under the plate round the pegs, or front face down with supports under the plate round the clamp ring. The pegs are 2.2 mm and short, so the back-down choice is the likelier one. This is an open risk to settle with a test print.
- **Battery holder:** plate down (its back on the bed), posts, saddles and end walls up.
- **Splits:** three parts so each prints flat with no supports; the skirt is part of the faceplate so there is no seam on the sides.

## Assembly sequence

1. Heat-set the six M3 inserts: four in the posts, two in the carrier pads.
2. Press the speaker into its ring, face down, and set the mic board in its ring with the port over the opening.
3. Mount the knobs, fader and buttons in their holes from behind (their parts are not modelled).
4. Lower the carrier onto the posts. Pass the mic wires up through the slot. Fix it with four M3 x 6.
5. Set the Feather and the amp on their pegs and connect the wiring.
6. Lay the 18650 between the carrier's back and the saddle area, then lower the holder and fix it with two M3 x 6 into the pads.
7. To service: take out the two holder screws, lift the holder; the four carrier screws can also be turned through the access holes with the holder on.

## Hardware

| Part | Qty | Role |
| --- | --- | --- |
| `m3x5.7-heat-set-insert` | 6 | Four posts, two carrier pads |
| `m3x6-socket-head-screw` | 6 | Four carrier screws, two holder screws |

## Checks

`python3 tools/check_entry.py --export library/desktop-voice-recorder`: **PASS** with SolidCraft 0.67.1 on 2026-12-19. It rebuilds, every parameter walks to both ends of its range and back with no failing feature, every sketch at 0 dof, and sixteen frozen checks (four bodies at defaults, all max, all min, and a round 40 mm speaker) pass. Expected values: the faceplate bounding box is W x L x depth with depth = 3 + 14 + 5 + 20 + 5 = 47 mm, and the speaker volume is (pi*(d/2)^2 + d*(len - d)) * 5 mm, 2570.8 mm3 at defaults and 6483.2 mm3 for a round 40 mm. The part volumes are from the reviewed build.

`inspect.interference` finds nothing between any parts, reference bodies or screws at the defaults. In the walk the printed parts and reference bodies stay clear at every range end; the screws are placed by number and do not follow `W`, `L`, `wall` or `face_t`, so recheck them after changing those.

### Before/after speaker test

`python3 parameter_test.py` (results in [parameter-test-results.json](parameter-test-results.json)).

| Case | Control and insert holes | Mic wiring to speaker | To Faceplate | To carrier slot wall | Result |
| --- | --- | --- | --- | --- | --- |
| Before: oval 30 x 20 | 9 holes | 19.1 mm | 1.6 mm | 0.5 mm | pass |
| Round 30 | unchanged | 18.8 | 1.6 | 0.5 | pass |
| Round 40 | unchanged | 15.9 | 1.6 | 0.5 | pass |
| Largest oval 45 x 40 | unchanged | 15.0 | 1.6 | 0.5 | pass |
| Smallest 30 x 18 | unchanged | 19.1 | 1.6 | 0.5 | pass |

Expected: every hole's centre and diameter identical to the before case, every gap positive, no interference. The gap to the Feather (2.6 mm) and the holder (2.8 mm) is the same in every case.

### Assembly paths

`python3 assembly_path_test.py` (results in [assembly-path-results.json](assembly-path-results.json)). The screws are components that `solid.move` does not carry, so they are taken out first and pairs with them are ignored.

| Case | Interference | Notes |
| --- | --- | --- |
| Holder up 1 and 40 mm | none | it lifts straight off, cell with it |
| Holder up 40, carrier and boards up 1 and 40 | none | carrier lifts off the posts and pegs clear the cups |
| Everything up, speaker and mic up 20 | none | they come straight out of their rings |
| Control: speaker up 1 mm with the carrier on | 1 | the clamp ring holds it |
| Control: carrier up 1 mm with the holder on | 3 | the hold-down posts hold the boards |

## Sources and assumptions

- Adafruit 3923 oval speaker 30 x 20 x 5 mm; 3006 amp 19.4 x 17.8 x 3.0 mm; 1781 cell 69 x 18 mm; the Voicebox FX guide's parts list.
- **Assumed (UNCONFIRMED):** the Feather's 2.0 x 0.9 in outline and its mounting holes 1.8 x 0.7 in apart, 2.5 mm; the amp's hole spacing 14 mm; the mic board 15 x 13 mm; board thickness 1.6 mm; control body depth 12 mm; pot bushing 7 mm; button cap 6 mm; fader slot 28 x 3.5 mm. Measure your parts and change the matching parameters.
- The amp's 3 mm height includes its parts; only the bare board is modelled, and the hold-down posts sit at the holes.
- M3 screw and insert sizes from `hardware/INVENTORY.md`; clearances from fit-test-coupon.

## Known limits

- Knobs, the fader, buttons, switch, USB port and the Feather's headers are not modelled; the pots' depth behind the faceplate is an assumed 12 mm.
- The USB-C port of the Feather has no opening yet: add one in the skirt once the board position is confirmed.
- The cell is held by saddles and end walls but not strapped; no battery wiring path or protection board is modelled.
- Speaker grille open area and acoustics are not tested. No thermal, structural or print result is claimed.
