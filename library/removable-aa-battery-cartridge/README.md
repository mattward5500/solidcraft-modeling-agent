# Removable AA battery cartridge

**Teaches:** a service module that goes in only one way and comes out without opening the product. The cartridge carries an off-the-shelf enclosed 2 x AA holder and slides into a bay built into the product. Its two rails differ in width and height, so every wrong orientation is blocked at the mouth. A hook on a cantilever tongue catches the bay's lip just inside the mouth, and the tongue runs on out of the mouth as a fingertip pad: press it and pull. Everything at the mouth is set from the mouth, so the cartridge's depth can change without moving the insertion axis or the latch. Also shows:
- a latch tongue cut from a solid block, with a void under it and slots beside it;
- a holder pocket sized from the maker's drawing, with room for its switch tab and its leads.

The rest of the handheld product is left out: the bay is the interface it builds in.

![preview](preview.png)

![exploded](exploded-preview.png)

Status: `validated_cad` (builds, parameter walk and 10 frozen checks pass, every volume and box worked by hand, insertion, latch, release and three wrong orientations checked in five cases). Not printed yet. **Latch force and the tongue's life are untested.**

## Subassemblies

Each is saved as an editable design in `subassemblies/` (`<name>.json`) with its build script (`<name>.build.json`); every script carries the full parameter set.

| Subassembly | Parts | Interface |
| --- | --- | --- |
| `cartridge` | Cartridge | Tray with the holder pocket, snap ledges, lead bay and rear lead slot; two keyed rails; latch tongue, hook and pad |
| `bay` | Bay | Tunnel with two keyed grooves, the lip and latch window in its ceiling, an end wall (the stop) with a lead hole, four insert bosses underneath |

## Parts

| Part | Body | Process | Notes |
| --- | --- | --- | --- |
| Cartridge | `Cartridge` | PETG, printed | 110 x 38.5 x 22 mm at defaults, rails 2 mm out each side; pad 10 mm out of the front |
| Bay | `Bay` | PETG, printed | 112.5 x 47.7 mm, 34.3 mm tall with its bosses |
| 2 x AA holder, MPD SBH-321AS | (reference only) | bought | 68.5 x 33.5 x 18.5 mm with cover and slide switch; 150 mm #26 AWG leads |

## Location and retention (kept separate)

| Joint | Located by | Held by |
| --- | --- | --- |
| Holder in the cartridge | The pocket (0.5 mm all round) and its floor | Two snap ledges 0.8 mm over its top edges |
| Cartridge in the bay, across and up | The rails in their keyed grooves (`rail_c` all round) and the bay's floor | (location only) |
| Cartridge in the bay, along | The bay's end wall | The hook behind the lip, 0.2 mm clear when home |
| Bay in the product | Its four bosses | Four M3 screws into its inserts |

## Depth test: what stays fixed

`cd` is the cartridge's depth along the insertion axis. The test changes it from 100 to 130 mm. For the check, reference bodies are added: the holder as its drawn envelope in the pocket, its switch tab, a 6 x 4 mm lead bundle leaving its back end, and a fingertip box over the pad. The cartridge is then moved and `inspect.interference` measures what overlaps.

| Pose | What it shows | cd 100 | cd 110 | cd 130 |
| --- | --- | --- | --- | --- |
| Home | Nothing clashes; holder, switch tab and leads clear inside | 0 | 0 | 0 |
| Pulled 0.3 mm | The hook meets the lip: it's latched | 0.96 mm³ | 0.96 | 0.96 |
| Pushed in, 3 mm from home | Only the hook's ramp rides the lip, pressing the tongue | 17.28 mm³ | 17.28 | 17.28 |
| Hook pressed flush, pulled 1, 20 and 60 mm and fully out | It slides out freely | 0 | 0 | 0 |
| Turned end for end, 20 mm in | Blocked | 357 mm³ | 357 | 357 |
| Upside down, 20 mm in | Blocked | 116 mm³ | 116 | 116 |
| Both, 20 mm in | Blocked | 286 mm³ | 286 | 286 |

The latch and ramp overlaps are the same at every depth, because the hook, lip and window are set from the mouth. Only the lead bay (11.5 to 41.5 mm), the rails, the walls and the bay's end stop and back bosses change length. The wrong-way checks were run again with the hook pressed flush, and the rails alone still block every wrong orientation (340, 116 and 262 mm³). The holder's switch tab and leads stay clear at every depth, and the fingertip box over the pad never touches the bay. All-max and all-min give the same results.

**Release check:** pressing the tongue is checked by cutting the hook flush with the cartridge's top, which the tongue reaches when pressed 1.5 mm into its 2 mm void. The tongue's bending itself is not simulated.

## Parameters

| Name | Default | Range | Unit | Source |
| --- | --- | --- | --- | --- |
| `cd` | 110 | 100 to 130 | mm | Depth; below 100 mm the lead bay is under 11.5 mm |
| `rail_c` | 0.3 | 0.2 to 0.5 | mm | From [fit-test-coupon](../fit-test-coupon/) |

## Print orientation

- **Cartridge:** on its underside. The rails print along the bed.
- **Bay:** upside down, on its top. The bosses face up; the floor bridges the 39 mm tunnel, so check that bridge on your printer, or print the bay on its side.

## Assembly sequence

1. Heat-set the four inserts in the bay's bosses and screw the bay into the product (four M3 screws, length to suit the product's wall).
2. Thread the holder's leads through the cartridge's rear slot, coil the slack in the lead bay, and press the holder into its pocket, switch end first, until the snap ledges click over it.
3. Slide the cartridge into the bay, the wider rail on the right, until the hook clicks up behind the lip.

To remove it, press the pad down and pull it out by the pad.

## Hardware

| Part | Qty | Role |
| --- | --- | --- |
| `m3x5.7-heat-set-insert` | 4 | Bay bosses |

The screws into the bay depend on the product's wall; pick M3 socket heads that leave about 5 mm in the insert.

## Checks

`python3 tools/check_entry.py --export library/removable-aa-battery-cartridge`: **PASS** with SolidCraft 0.67.1 on 2026-12-19. The build rebuilds, every parameter was walked to both ends of its range and back with no failing feature and every sketch at 0 dof, and 10 frozen checks pass (two parts at defaults, all-max, all-min, and the depth test's before and after). `inspect.interference` finds nothing between the parts at home.

Every volume and box is worked by hand (hand.py) and matches the build.

| Part | Defaults (mm³) | Box (mm) |
| --- | --- | --- |
| Cartridge | 30418.4 | x -10 to 110, y -21.25 to 21.25, z 0 to 23.5 |
| Bay | 49537.132 | x 0 to 112.5, y -23.85 to 23.85, z -9.5 to 24.8 |

## Sources and assumptions

- MPD SBH-321AS drawing (memoryprotectiondevices.com), 2 cell AA holder with cover and switch: holder 68.5 x 33.5 mm, 18.5 mm thick with its cover; leads UL 1007 #26 AWG, 150 mm; the leads leave one end near a corner and the slide switch tab is at the other end.
- **Scaled from that drawing**, about 0.5 mm uncertain: the switch tab (about 2.5 mm out) and where the leads leave (about 8.5 mm from one long edge). Measure your holder.
- M3 heat-set inserts from hardware/INVENTORY.md; rail clearance from [fit-test-coupon](../fit-test-coupon/).
- **Assumed:** the lead slot (6 x 4 mm) and a lead bay of at least 11.5 mm take the two leads, or a small plug on them; the rail, latch and snap ledge sizes.

## Known limits

- **Latch force, the tongue's life and the snap ledges' hold are untested.**
- The leads still need disconnecting to swap cartridges: put a small plug on them, behind the bay's lead hole. That plug isn't modelled.
- To change the batteries, unsnap the holder from the cartridge; the snap ledges hold it by its top edges, so the holder's cover can't slide off in the pocket.
- Not printed yet.
