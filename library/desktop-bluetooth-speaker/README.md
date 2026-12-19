# Desktop Bluetooth speaker

**Teaches:** stacking a round product from revolved parts. Each part is one closed half-section revolved about the axis. Every joint is a spigot ring that locates the part above, plus three radial M3 screws into inserts that hold it. The driver mount from [speaker-driver-mount](../speaker-driver-mount/) sits in the top face, with the driver dimensions nobody has confirmed kept as parameters.

![preview](preview.png)

![exploded](exploded-preview.png)

Status: `validated_cad` (builds, parameter walk and frozen checks pass, driver and amp fit checked). Nothing is print tested and no acoustic claim is made.

## Parts

| Part | Body | Process | Notes |
| --- | --- | --- | --- |
| Base | `Base` | PETG, printed | Tapered foot (`d_foot` to `D`), closed floor, collar and spigot at the rim; four amp standoffs with inserts; pot hole at the front, USB-C opening at the back |
| Grille frame | `Grille Frame` | PETG, printed | Straight tube with a band `fabric_t` deep that the fabric mesh wraps into flush |
| Top connector ring | `Top Connector Ring` | PETG, printed | Band at the outside, a ledge, and a spigot down into the grille frame |
| Top | `Top` | PETG, printed | Tapered cap (`D` to `d_top`); its face is the baffle, with the driver's flush flange recess, cutout and four insert bosses; spigot down into the ring |
| Dayton DMA70-4 | (reference only) | bought | 2.5 in full-range driver facing up |
| Dayton KABM-30M | (reference only) | bought | 1 x 30 W Bluetooth amp board, volume pot with knob included |
| USB-C power board | (not modelled) | bought | Must ask the supply for 12 V or more; the KABM-30M takes 12 to 16 V |
| Fabric mesh | (not modelled) | bought | Wrapped round the grille frame's band and glued at its ends |

## Location and retention (kept separate)

| Joint | Located by | Held by |
| --- | --- | --- |
| Grille frame on the base | The base's spigot ring inside the grille frame, `joint_clear` radially; the frame rests on the base's rim | Three radial M3 x 8 through the frame wall into inserts in the spigot |
| Ring on the grille frame | The ring's spigot inside the grille frame; the ring band rests on the frame's rim | Three radial M3 x 8 through the frame wall into the ring's spigot |
| Top on the ring | The top's spigot inside the ring band; the top rests on the band | Three radial M3 x 8 through the band into the top's spigot |
| Driver in the top | Its square flange in the flush recess, `pocket_gap` per side | Four M3 x 8 through the flange into inserts in the bosses |
| Amp board on the base | Its four holes on the standoffs | Four M3 x 6 into the standoff inserts |
| Fabric | The band's two steps | Glue at the overlap |

## Shared parameters

| Parameter | Drives |
| --- | --- |
| `D` | Every part's outside, every spigot and the joint screws' radius |
| `wall`, `joint_clear` | Every wall, and with them the spigot rings that fit inside them |
| `H`, `base_h`, `top_h`, `ring_h` | The split heights: base rim `zb = base_h`, top `zt = H - top_h`, grille top `zg = zt - ring_h` |
| `drv_bolt_circle`, `drv_flange_t` | The top's recess depth, insert bosses and holes (unconfirmed driver values) |

## Parameters

| Name | Default | Range | Unit | Source |
| --- | --- | --- | --- | --- |
| `D` | 127 | 115 to 140 | mm | Brief: about 5 in |
| `H` | 254 | 230 to 280 | mm | Brief: about 10 in |
| `d_foot` | 118 | 110 to 127 | mm | Proposed default |
| `d_top` | 110 | 100 to 120 | mm | Proposed default |
| `base_h` | 45 | 40 to 60 | mm | Proposed: the amp board (12.7 mm) on 6 mm standoffs |
| `top_h` | 40 | 30 to 50 | mm | Proposed default |
| `ring_h` | 15 | 14 to 20 | mm | Proposed; at least the 10 mm spigot, the 3 mm ledge and 1 mm |
| `wall` | 3 | 2.4 to 4 | mm | Proposed for PETG |
| `joint_clear` | 0.3 | 0.15 to 0.5 | mm | From [fit-test-coupon](../fit-test-coupon/) |
| `fabric_t` | 0.8 | 0.5 to 1.2 | mm | Proposed; measure your fabric |
| `drv_bolt_circle` | 83.82 | 76 to 86 | mm | **Unconfirmed**: 3.3 on the listing with no unit, read as inches |
| `drv_flange_t` | 3 | 2 to 3.5 | mm | **Unconfirmed**: not on the listing; measure |
| `pocket_gap` | 0.3 | 0.1 to 0.6 | mm | speaker-driver-mount default |
| `baffle_t` | 5 | 4.5 to 8 | mm | speaker-driver-mount default |

## Print orientation and splits

- **Splits:** three horizontal joints, at the base rim (`zb`), the grille top (`zg`) and the ring top (`zt`). They keep every part within a common print bed and put the fabric on its own part.
- **Base:** on its floor. The spigot and collar print straight up.
- **Grille frame:** standing upright; a plain tube needs no supports.
- **Top connector ring:** upright on its band; the spigot hangs below the ledge, so print it upside down (spigot up).
- **Top:** on its face (the baffle) upside down, so the spigot prints up and the tapered wall leans in at a gentle angle. The driver recess then faces the bed: print it the right way up instead if the recess's floor matters.

## Assembly sequence

1. Heat-set all 17 inserts: three in each spigot (base, ring, top), four in the amp standoffs and four in the driver bosses.
2. Fit the pot through the base's front hole and the USB-C power board behind the back opening. Screw the KABM-30M to the standoffs with four M3 x 6 and wire it up.
3. Wrap the fabric mesh into the grille frame's band and glue the overlap.
4. Lower the grille frame onto the base's spigot, line up the holes and fit three M3 x 8.
5. Run the speaker wires up through the frame. Lower the ring into the frame and fit three M3 x 8.
6. Screw the DMA70-4 into the top with four M3 x 8. Lower the top into the ring and fit three M3 x 8.

## Hardware

| Part | Qty | Role |
| --- | --- | --- |
| `m3x5.7-heat-set-insert` | 17 | Nine in the spigots, four in the amp standoffs, four in the driver bosses |
| `m3x6-socket-head-screw` | 4 | Amp board into the standoff inserts |
| `m3x8-socket-head-screw` | 13 | Nine radial joint screws (3 mm wall, 0.3 mm gap, 4.7 mm of thread in the insert), four driver screws |

The joint screw heads stand 3 mm proud of the outside; they sit outside the fabric band.

## Checks

`python3 tools/check_entry.py --export library/desktop-bluetooth-speaker`: **PASS** with SolidCraft 0.67.1 on 2026-12-19. The build rebuilds, every parameter was walked to both ends of its range and back with no failing feature and every sketch at 0 dof, and twelve frozen checks (four parts at defaults, all-max and all-min) pass. `inspect.interference` finds nothing between the parts.

Expected values are worked out by hand. Each part is its half-section revolved (Pappus: 2π times the section's first moment about the axis). Then the radial holes, and the pot hole and USB-C opening through the tapered base wall, are taken off by integrating the material along each line inside the hole. The amp standoffs and the driver mount (recess, cutout, bosses and their insert holes) are added or taken off as prisms.

| Part | Defaults | All max, all min |
| --- | --- | --- |
| Base | 126002.875 mm³ | in entry.json |
| Grille Frame | 139848.045 | |
| Top Connector Ring | 54280.179 | |
| Top | 102820.624 | |

**Driver, amp and pot fit.** For this check only, reference bodies are added after the parameter changes: the DMA70-4's flange (69.85 mm square, `drv_flange_t` thick) in its recess and its basket (the cutout less 1 mm, 38.35 mm deep) below it, the KABM-30M as a 95.25 x 31.75 mm block 12.7 mm tall on the standoffs, and a 7 mm pot bushing in its hole.

| Case | Interference | Nearest |
| --- | --- | --- |
| Defaults | none | flange in its recess, basket 0.5 mm inside the cutout, amp board on the standoffs, bushing 0.2 mm in its hole, spigots `joint_clear` inside the parts above |
| Every parameter at its maximum | none | same |
| Every parameter at its minimum (ring 14 mm) | none | same |
| Grille frame, ring and top lifted 6 mm off the base; ring and top lifted 11 mm; top lifted 11 mm | none between the parts | each part lifts straight off its spigot |
| Control: basket 0.6 mm larger radius | 1, top and basket | the check catches a driver that doesn't pass the cutout |
| Control: ring 12 mm | 1, ring and top | why the ring's range starts at 14 mm |

## Sources and assumptions

- Dayton Audio DMA70-4, Parts Express 295-584 listing: 2.75 in square flange, 2.51 in cutout, depth, and a "3.3" bolt circle, as recorded in speaker-driver-mount.
- Dayton Audio KABM-30M, Parts Express 325-530 listing: 3.75 x 1.25 x 0.5 in, mounting holes 3.53 x 1.03 in centre to centre (89.66 x 26.16 mm), 3.5 mm holes; 12 to 16 VDC on a 2.1 x 5.5 mm jack; a 10K volume control with knob included.
- Inserts and screws from hardware/INVENTORY.md; joint clearance from fit-test-coupon.
- **Unconfirmed:** the DMA70-4's flange thickness and bolt circle. Measure them and set `drv_flange_t` and `drv_bolt_circle`.
- **Assumed:** the pot's panel hole (7.4 mm, for an M7 bushing) and the USB-C opening (10 x 4.5 mm). Check them against your pot and USB-C power board.
- **Changed from the brief:** the outer surface is a revolved profile (tapered foot, straight body, tapered top) rather than a free loft, so each part's volume can be checked by hand. A free loft can replace the base's and top's outer surfaces later.

## Known limits

- The enclosure is sealed only if the joints are; no gasket is modelled. No port or acoustic tuning is claimed.
- The USB-C power board isn't modelled, only its opening; mount it behind the opening with glue or a bracket of your own.
- The joint screw heads stand proud by 3 mm.
- Not checked: the driver wiring path through the ring and top, the amp's heat, or the bass response of this volume.
