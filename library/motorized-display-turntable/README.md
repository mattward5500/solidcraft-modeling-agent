# Motorized display turntable

**Teaches:** stacking an assembly so the part people resize sits on top of everything that must not move. The platter rests on the hub above the gears, so `platter_d` and `platter_t` change nothing in the gear mesh, the hub or the motor mount. Also shows:
- a printed involute gear pair drawn from computed points (gear.py), with backlash, checked through a full tooth pitch;
- a 608 carried in the turning part on a fixed stub axle, loaded only through its rings, as in [bearing-pillow-block](../bearing-pillow-block/).

![preview](preview.png)

![exploded](exploded-preview.png)

Status: `validated_cad` (builds, parameter walk and 25 frozen checks pass, every volume and box worked by hand, gear mesh checked at seven angles). Not printed yet.

## Subassemblies

Each is saved as an editable design in `subassemblies/` (`<name>.json`) with its build script (`<name>.build.json`); every script carries the full parameter set.

| Subassembly | Parts | Interface |
| --- | --- | --- |
| `drive` | Base, Motor Mount, Pinion | Base: floor, centre column with the stub axle, two motor posts. The motor hangs from the mount on the posts; the pinion is on its D shaft |
| `hub` | Hub | 70 tooth gear, the 608's pocket underneath, a riser, the spigot and drive pin on top |
| `platter` | Platter | Lifts off the hub: spigot pocket and drive pin hole underneath |

## Parts

| Part | Body | Process | Notes |
| --- | --- | --- | --- |
| Base | `Base` | PETG, printed | Floor, a 30 mm centre column with a 0.5 mm inner race spacer and an 8 mm stub axle, two 12 mm motor posts with a pin and an insert each |
| Motor mount | `Motor Mount` | PETG, printed | Plate with the pilot boss hole, four motor screw holes, two post screw holes and two pin holes |
| Pinion | `Pinion` | PETG or nylon, printed | 14 teeth, module 1.5; a 14 mm hub below the teeth; a D bore |
| Hub | `Hub` | PETG, printed | 70 teeth, module 1.5; the 608 pocket in its underside; a 30 mm riser; the spigot and drive pin |
| Platter | `Platter` | PETG, printed | Disc with the spigot pocket and the drive pin hole in its underside |
| NEMA 17 (Adafruit 324), 608 | (reference only) | bought | |

## Location and retention (kept separate)

| Joint | Located by | Held by |
| --- | --- | --- |
| Motor on the mount | The pilot boss in its hole | Four M3 x 8 into the motor |
| Mount on the base | A 3 mm pin on each post | An M3 x 10 into each post's insert |
| Pinion on the shaft | The D bore (it also takes the torque) | Its press fit (`shaft_clear` 0.05) |
| 608 in the hub | The pocket | A snug push fit (`brg_clear` 0.05) |
| Hub on the base | The 608's bore on the stub axle | Gravity, through the 608's inner ring on the spacer |
| Platter on the hub | The 20 mm spigot | Gravity; the drive pin turns it |

## Parameter test: what stays fixed

| Case | Base, Motor Mount, Pinion, Hub | Gear mesh (nearest gap) | Platter |
| --- | --- | --- | --- |
| Before: `platter_d` 100 | same box and volume as defaults | 0.094 mm | 100 mm across |
| Defaults: `platter_d` 160 | | 0.094 mm | |
| After: `platter_d` 250, `platter_t` 10 | same box and volume as defaults | 0.094 mm | 250 mm across, 10 thick |

entry.py asserts that the four drive parts are identical in both cases, and the fit check finds the same mesh gap in all of them. The mesh was also checked with the pinion turned through one tooth pitch in six steps and the hub and platter turned 14/70 as far: the gap stays 0.094 to 0.096 mm and nothing interferes.

## Parameters

| Name | Default | Range | Unit | Source |
| --- | --- | --- | --- | --- |
| `platter_d` | 160 | 100 to 250 | mm | The platter test runs 100 to 250 |
| `platter_t` | 6 | 6 to 10 | mm | 3 mm of skin over the spigot pocket at the least |
| `base_w` | 150 | 120 to 200 | mm | Floor size; the floor always reaches 6 mm past the motor |
| `floor_t`, `mp_t` | 4, 4 | 3 to 6, 4 to 6 | mm | Floor and mount plate; the drive's heights follow them |
| `brg_clear`, `axle_clear`, `shaft_clear` | 0.05 | 0 to 0.15 | mm | From [fit-test-coupon](../fit-test-coupon/): snug and press fits |
| `spig_clear`, `pin_clear` | 0.15, 0.2 | see entry.json | mm | From fit-test-coupon |

The gears are a fixed pair (`gm` 1.5, `z_hub` 70, `z_pin` 14, 0.1 mm backlash, 8 mm face). To change them, change the constants at the top of generate.py and rerun it; the centre distance `cd` follows.

## Print orientation

- **Base:** on its floor; the column, axle and posts stand up.
- **Motor mount:** flat.
- **Pinion:** on its hub's underside.
- **Hub:** on the gear's underside; the 608 pocket's ceiling bridges 22 mm; the riser, spigot and pin stand up.
- **Platter:** upside down, on its top face.

## Assembly sequence

1. Heat-set the two inserts in the base's posts.
2. Screw the motor to the mount: four M3 x 8 from the top, the pilot boss in its hole.
3. Press the pinion onto the motor's shaft until its top is level with the shaft's top.
4. Set the mount on the posts' pins, motor hanging below, and screw it down: two M3 x 10.
5. Press the 608 into the hub's pocket, then lower the hub onto the stub axle so the gears mesh.
6. Set the platter on the hub's spigot, turning it until the drive pin drops into its hole.

## Hardware

| Part | Qty | Role |
| --- | --- | --- |
| `608-ball-bearing` | 1 | Hub bearing |
| `m3x8-socket-head-screw` | 4 | Motor to mount |
| `m3x10-socket-head-screw` | 2 | Mount to posts |
| `m3x5.7-heat-set-insert` | 2 | Posts |

## Checks

`python3 tools/check_entry.py --export library/motorized-display-turntable`: **PASS** with SolidCraft 0.67.1 on 2026-12-19. The build rebuilds, every parameter was walked to both ends of its range and back with no failing feature and every sketch at 0 dof, and 25 frozen checks pass (five parts at defaults, all-max, all-min, and the before and after cases). `inspect.interference` finds nothing between the parts.

Every volume and box is worked by hand (hand.py) and matches the build. The gear outlines are polygons, so their areas are worked by the shoelace formula from the same points; the D bore is a circle less its segment.

| Part | Defaults (mm³) | Box (mm) |
| --- | --- | --- |
| Base | 146002.242 | x -75 to 90, y -75 to 75, z 0 to 62.5 |
| Motor Mount | 11013.140 | x 40 to 86, y -35 to 35, z 40 to 44 |
| Pinion | 3953.530 | x 51.213 to 74.787, y -12 to 12, z 45 to 64 |
| Hub | 68333.462 | x -54 to 54, y -53.967 to 53.967, z 56 to 68.5 |
| Platter | 119620.578 | x, y -80 to 80, z 66 to 72 |

**Fit.** For this check only, reference bodies are added after the parameter changes: the NEMA 17 (body, boss, D shaft), the 608, the four motor screws and the two post screws.

| Case | Interference | Nearest |
| --- | --- | --- |
| Defaults, all-max, all-min, both platter cases | none | gear mesh 0.094; shaft 0.05 in the pinion's bore (0 at `shaft_clear` 0); 608 on the spacer and in its pocket; screw heads on the plate; platter on the hub |

The platter's underside stays 2 mm above the shaft's top and the pinion.

## Sources and assumptions

- Adafruit 324 NEMA 17: 42 mm square, M3 holes on a 31 mm square, 5 mm x 24 mm shaft, as motorized-camera-slider.
- 608 bearing and M3 hardware from hardware/INVENTORY.md; the inner ring shoulder (11.2 mm) sets the spacer.
- Gears: standard involute spur gears, 20 degree pressure angle, addendum 1 module, dedendum 1.25 module.
- **Assumed:** motor body 34 mm long and pilot boss 22 mm, as motorized-camera-slider; a 0.5 mm flat on the shaft.

## Known limits

- Printed gear wear and noise, the pinion's grip on the shaft and how far a 250 mm platter sags are untested.
- The platter is held by gravity only: don't use it tipped or for anything that can be knocked off.
- The motor's driver and wiring are not modelled.
- Not print tested.
