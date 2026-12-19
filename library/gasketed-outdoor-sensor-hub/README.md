# Gasketed outdoor sensor hub

**Teaches:** keeping a seal's section when the housing is resized. The gasket channel and its two lands are offsets from the cavity wall, with the channel's depth and width taken from a face-seal gland table for the cord. The lands are the lid's compression stops, so the cord is squeezed by the same 0.888 mm (25.2%) at any size. Also shows:
- lid screws in ears outside the seal line, so no screw hole opens into the sealed space;
- a lid lip that locates the lid inside the cavity, separate from the screws that hold it;
- a cable gland placed from the floor, so resizing moves it with its wall and leaves its height alone;
- a removable sensor tray on floor pillars, kept clear of the gland's lock nut.

![preview](preview.png)

![exploded](exploded-preview.png)

Status: `validated_cad` (builds, parameter walk and 15 frozen checks pass, every volume and box worked by hand, gasket squeeze checked at five sizes). Not printed yet. **No weather resistance is claimed:** the seal, the gland's fit in a printed wall and the lid's flatness have not been tested.

## Subassemblies

Each is saved as an editable design in `subassemblies/` (`<name>.json`) with its build script (`<name>.build.json`); every script carries the full parameter set.

| Subassembly | Parts | Interface |
| --- | --- | --- |
| `box` | Box | Rim with the gasket channel and lands; four ears with inserts; 16.3 mm gland hole; four tray pillars with inserts |
| `lid` | Lid | Plate on the rim's lands, lip inside the cavity, four ears with M3 clearance holes |
| `tray` | Tray | Plate on the four pillars with M3 clearance holes; four M2.5 insert bosses for the sensor board |

## Parts

| Part | Body | Process | Notes |
| --- | --- | --- | --- |
| Box | `Box` | ASA or PETG, printed | 3 mm walls with a rim flange (`rim_h`) carrying the gasket channel; ears, gland hole and pillars |
| Lid | `Lid` | ASA or PETG, printed | Flat plate the size of the rim, a 2 mm lip ring and four ears |
| Tray | `Tray` | PETG, printed | Plate inset 2 mm from the walls, stopping `gland_keep` short of the gland wall |
| Gasket | (reference only) | bought | 0.139 in silicone cord, cut to the channel's centre-line (357.8 mm at the defaults) and joined |
| Cable gland and lock nut | (reference only) | bought | LAPP SKINTOP ST-M 16 x 1.5 and GMP-GL-M 16 x 1.5 |

## Location and retention (kept separate)

| Joint | Located by | Held by |
| --- | --- | --- |
| Lid on box | The lip inside the cavity (`lip_clear`) | Four M3 x 10 through the ears into inserts in the box's ears |
| Gasket | The channel (0.711 mm each side of the cord) | Squeezed 0.888 mm when the lid bears on the lands |
| Gland | Its 16.3 mm hole in the 3 mm wall | The lock nut inside, on the gland's 8 mm thread |
| Tray | The four pillars | Four M3 x 8 into the pillars' inserts |
| Sensor board | Four M2.5 insert bosses at `bp_x` x `bp_y` | Four M2.5 x 6 |

## Parameter test: resizing the housing

| Case | Cavity | Channel and lands | Squeeze (lid's overlap with the cord's envelope) | Interference otherwise |
| --- | --- | --- | --- | --- |
| Before | 80 x 60 x 45 | 4.953 wide, 2.642 deep, 2 mm lands | 933.577 mm³ = ring area x 0.888 mm | none |
| Defaults | 100 x 70 x 50 | same | 1121.655 mm³ = ring area x 0.888 mm | none |
| After | 160 x 120 x 90 | same | 1811.276 mm³ = ring area x 0.888 mm | none |

For this check only, a reference body is added after the parameter changes: the cord's square envelope (3.53 x 3.53 mm) on the channel's floor, along its centre-line. In every case `inspect.interference` finds it overlapping the lid by exactly the ring's area times 0.888 mm (worked by hand in cases.py), so the squeeze is the same 0.888 mm at every size. The lid touches the rim's lands (`inspect.clearance` 0 mm) and nothing else, so the lands are what stops it. The Box, Lid and Tray at both sizes are frozen checks in entry.json.

## Parameters

| Name | Default | Range | Unit | Source |
| --- | --- | --- | --- | --- |
| `in_l`, `in_w`, `in_h` | 100, 70, 50 | 80 to 160, 60 to 120, 45 to 90 | mm | Proposed; 45 mm keeps the gland's hex below the rim flange |
| `floor_t` | 3 | 3 to 5 | mm | Proposed |
| `land` | 2 | 2 to 3 | mm | Proposed; above the inserts' 1.6 mm minimum wall |
| `rim_h`, `lid_t`, `lip_h` | 8, 4, 3 | see entry.json | mm | Proposed |
| `lip_clear` | 0.3 | 0.2 to 0.5 | mm | From [fit-test-coupon](../fit-test-coupon/) |
| `tray_z`, `tray_t` | 8, 3 | see entry.json | mm | Proposed |
| `bp_x`, `bp_y` | 40, 25 | 20 to 50, 15 to 30 | mm | Proposed: set to your sensor board's mounting holes |

Fixed in the script: wall 3 mm (`wall_t`, so the gland's 8 mm thread takes the wall and its lock nut), cavity corner radius 6 mm, cord 3.53 mm, channel 2.642 x 4.953 mm, gland hole 16.3 mm at 16 mm above the floor, and the tray stopping 18 mm short of the gland wall.

## Print orientation

- **Box:** on its underside; the rim flange's underside is a short overhang.
- **Lid:** on its top, lip up. The face that bears on the lands is then the print's last layer, so check it for flatness before relying on the seal.
- **Tray:** on its underside, bosses up.

## Assembly sequence

1. Heat-set the four inserts in the box's ears, four in the pillars and four M2.5 inserts in the tray's bosses.
2. Fit the gland through the +X wall and tighten its lock nut inside; pass the cable through.
3. Screw the sensor board to the tray (four M2.5 x 6), connect it, and screw the tray to the pillars (four M3 x 8).
4. Press the cord into the channel all round, butting or bonding its ends, with no twist.
5. Set the lid on so its lip drops inside the cavity and tighten the four M3 x 10 evenly until the lid bears on the lands.

## Hardware

| Part | Qty | Role |
| --- | --- | --- |
| `m3x10-socket-head-screw` | 4 | Lid to box ears |
| `m3x8-socket-head-screw` | 4 | Tray to pillars |
| `m3x5.7-heat-set-insert` | 8 | Box ears and pillars |
| `m2.5x6-socket-head-screw` | 4 | Sensor board |
| `m2.5x4-heat-set-insert` | 4 | Tray bosses |
| `m16-cable-gland-skintop-st-m` | 1 | Cable entry (new in the inventory) |
| `m16-gland-lock-nut` | 1 | Inside the gland wall (new in the inventory) |
| `0.139in-silicone-cord` | 1 | Gasket (new in the inventory) |

## Checks

`python3 tools/check_entry.py --export library/gasketed-outdoor-sensor-hub`: **PASS** with SolidCraft 0.67.1 on 2026-12-19. The build rebuilds, every parameter was walked to both ends of its range and back with no failing feature and every sketch at 0 dof, and 15 frozen checks pass (the three parts at defaults, all-max, all-min, and the 80 x 60 x 45 and 160 x 120 x 90 cavities). `inspect.interference` finds nothing between the parts.

Every volume and bounding box is worked by hand (hand.py: rounded rectangles as L x W - (4 - π) r²) and matches the build.

| Part | Defaults (mm³) | Box (mm) |
| --- | --- | --- |
| Box | 91834.672 | x ±58.953, y ±53.953, z 0 to 53 |
| Lid | 44394.765 | x ±58.953, y ±53.953, z 50 to 57 |
| Tray | 16510.165 | x -48 to 32, y ±33, z 11 to 19 |

**Fit.** For this check only, reference bodies are added after the parameter changes: the cord's square envelope on the channel floor, the lock nut as a 25.4 mm (across corners) x 5 mm cylinder inside the gland wall, and the gland's 19 mm hex as a 21.94 mm cylinder 26 mm long outside it.

| Case | Interference | Nearest |
| --- | --- | --- |
| Defaults, before and after sizes, all-max, all-min | the cord's envelope and the lid only, by ring area x 0.888 mm | lid on the lands 0; cord on the channel floor 0; nut and gland on the wall 0; tray and lid more than 5 mm from the nut |
| Control: channel 3.03 mm wide (0.5 mm narrower than the cord) | the cord's envelope and the box, 464.707 mm³ | the check catches a channel too narrow for the cord |

## Sources and assumptions

- LAPP SKINTOP ST-M 16 x 1.5 (53111210): clamping range 4 to 10 mm, SW 19 mm, overall length 34.0 mm, thread length 8 mm.
- LAPP T21 installation table: 16.3 mm for M16 x 1.5.
- LAPP SKINTOP GMP-GL-M 16 x 1.5 lock nut (53119110): SW 22 mm.
- Apple Rubber static gland table, 0.139 in cross-section: axial gland depth 0.100 to 0.108 in (the middle, 0.104 in, used), groove width 0.195 in without backup rings.
- U.S. Plastic 101663: 0.139 in silicone round cord, 70A.
- M3 and M2.5 screws and inserts from hardware/INVENTORY.md; M3 clearance 3.4 mm (ISO 273 normal).
- The Hash Define Electronics IP65 automotive enclosure was used only as a reference for which parts a gasketed printed enclosure has. No geometry or files were taken from it.
- **Assumed:** the lock nut is 5 mm thick (LAPP does not list it); the gland and nut are checked as cylinders across their hex corners; the board hole pattern is a proposal.

## Known limits

- No weather resistance is claimed. Printed walls can leak through layer lines, and the seal needs a flat lid face; test it before relying on it outdoors.
- The cord's joint is not modelled; a butt-bonded joint or a moulded O-ring of the right length replaces it.
- No mounting to a wall or pole is modelled.
- The gland's sealing against the printed wall (it normally uses its own O-ring on a flat face) has not been checked.
- Not print tested.
