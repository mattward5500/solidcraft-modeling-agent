# Desk fan

**Teaches:** a motor-driven multi-part assembly. A purchased DC motor sits in a printed housing, a hub carries the blades on its shaft, two grilles clamp a shroud ring, and a yoke base tilts the whole fan about one pivot. Every position and size is a named parameter, and one angle (`tilt_angle`) poses the fan.

![preview](preview.png)
![exploded](exploded-preview.png)

Status: `validated_cad` (it builds, every parameter walks to both ends of its range, interference is clean beyond declared overlaps, and the frozen checks pass). Nothing is print tested. No airflow, noise, balance, tipping or heat claim is made.

## Parts

| Part | Body | Process | Notes |
| --- | --- | --- | --- |
| Motor housing | `Motor Housing` | printed | Cup around the motor, front wall with a boss hole for the shaft, rear flange with three insert holes |
| Blade hub | `Hub` | printed | Collar with a shaft bore and a radial set screw, then a blade zone with `blade_n` pitched blades |
| Rear grille | `Rear Grille` | printed | Hub plate with a spigot, 12 spokes, 3 rings, the shroud ring, four screw lugs, two pivot pads |
| Front grille | `Front Grille` | printed | Lap lip, short ring, cage of 12 spokes and 3 rings, centre disc, four counterbored lugs |
| Base | `Base` | printed | Rounded plate, two yoke arms with counterbored pivot holes, switch pocket, cable channel |
| Motor | `Motor` | bought, envelope only | 130-size hobby DC motor, **assumed dimensions** |
| Heat-set inserts | 10 bodies | bought, envelopes | `Housing Insert 1-3`, `Lug Insert 1-4`, `Pivot Insert L/R`, `Set Screw Insert` |
| Screws | `Body1…Body5` | bought | SolidCraft ISO 4762 parts: `Body1` (3), `Body2` (4), `Body3`/`Body4` (pivots), `Body5` (set screw) |

## Location and retention (kept separate)

| Joint | Located by | Held by |
| --- | --- | --- |
| Motor in housing | Bore (`motor_clear` diametral), boss hole (`boss_clear`), front wall face | Friction in the bore, plus the rear grille spigot `motor_end_gap` behind it. A retaining foam strip or glue is not designed |
| Housing to rear grille | Spigot in the housing bore (`spig_clear` radial) and the flange face on the plate | Three M3 x 6 through the plate into inserts in the flange |
| Hub on shaft | Bore (`shaft_fit` diametral) and `hub_gap` to the housing face | One M3 x 8 set screw into an insert in the collar, tip 0.3 mm into a 2 mm shaft |
| Front grille to rear grille | Lap lip inside the rear ring (`lap_fit` radial), seam face | Four M3 x 6 through counterbored lugs into inserts in the rear lugs |
| Fan to base (tilt) | Pads between the yoke arms, `pivot_gap` each side | Two M3 x 8 through the arms into inserts in the pads. Screw preload sets the tilt friction (untested) |

## Shared parameters

- `blade_r` and `tip_gap` set the shroud (`shroud_ir`, `shroud_or`), both grilles' rings and spokes, the lugs, the pads, the yoke arm positions and the base width.
- `motor_d`, `motor_clear`, `housing_side` set the bore, the housing and the spigot; `pcd_h` sets the three housing screws, the flange and the hub plate.
- `shaft_d`, `shaft_fit`, `set_len` set the hub bore, the hub radius (`hub_r = set_len + 0.7 mm`) and the set screw seat.
- `blade_chord`, `blade_pitch`, `blade_t` set the blade zone (`x_ext`), which sets `hub_end`, the front grille position `x_fg`, `x_front` and the seam `x_split`.
- `tilt_max` and `x_pivot` set `clear_low` and `axis_h`, so the base is always tall enough for the tilted shroud. `tilt_angle` poses the fan.
- `insert_*`, `boss_wall` drive every insert hole, insert body and lug.

## Parameter limits worth knowing

SolidCraft does not enforce ranges. `blade_n` is a whole number, 3 to 7. `set_len` must stay 8 mm because the set screw is seated as an M3 x 8. `base_t` must exceed `sw_h + 6 mm`. `collar_l` must stay at least `bore_depth + 0.5 mm` (8 mm default, 7.5 mm bore). `lug_t` is derived (`front_len - 1 mm`) because a lug whose face lies in the ring's front plane breaks the counterbore reference at `front_len = 5 mm`.

## Print orientation and splits

- Motor housing: front wall face down (`print_face`), flange up. The flange is a 7.2 mm collar printed as an overhang ring, so a 45 degree chamfer or a brim may be needed.
- Rear grille: plate face down. The ring grows 64 mm upward; the lugs and pivot pads are horizontal stubs that need supports or a bridge. Spokes and rings are 2.4 mm wide, one layer set.
- Front grille: front face down, lap lip up. The cage prints first and is flat.
- Hub: nose face down. The pitched blades are 25 degree overhangs and need supports. A separate blade ring is the support-free alternative and is not built.
- Base: bottom down. The switch pocket and cable channel are closed tunnels on one side: print the pocket mouth facing the side wall or accept bridging.
- Split lines: motor housing / grille at the plate, grille / grille at the lap seam, fan / base at the pivot. Layer direction runs along the fan axis in the rings and across the lugs; no strength claim is made.

## Assembly sequence

1. Heat-set the ten inserts: three in the housing flange, four in the rear grille lugs, two in the pivot pads, one in the hub collar.
2. Slide the motor into the housing from the rear, shaft through the boss hole. Lead the motor wires out the rear.
3. Pass the wires through the cable passage in the hub plate, seat the spigot in the housing bore, and fit three M3 x 6 through the plate counterbores.
4. Press the hub on the shaft, 2 mm off the housing face, and tighten the M3 x 8 set screw.
5. Fit the front grille: lip into the rear ring, four M3 x 6.
6. Lower the fan between the yoke arms, fit the two M3 x 8 pivot screws and tighten for friction.
7. Route the wires down through the cable rise and the channel to the switch pocket. Wiring, supply and switch are not modelled.

## Checks

Expected values are in `entry.json`. Hand-worked means the number was calculated before reading the model. Measured means it is a regression value, not an independent proof.

| Check | Expected | Measured | Result |
| --- | --- | --- | --- |
| Motor volume | 8279.9 mm3 (by hand) | 8279.94 | pass |
| Motor housing volume | 11876.9 mm3 (by hand) | 11876.83 | pass |
| Base volume | 438163.5 mm3 (by hand) | 438163.24 | pass |
| Rear and front grille, hub volume | not worked by hand | 104868.83, 19898.52, 13346.49 | regression value |
| Hub with 3 blades | 10351.3 mm3 (from blade increment) | 10351.34 | pass |
| Rear grille lowest point at 20 deg tilt | -66.678 mm (3 mm above the base top) | -66.6781 | pass |
| Base axis height at `tilt_max` 30 deg | 95.0295 mm (by hand) | 95.0295 | pass |
| Blade tip to shroud ring | 3.7787 mm = 54 - sqrt(50^2 + 4.7^2) | 3.7787 | pass |
| Hub to housing face | 2.0 mm (`hub_gap`) | 2.0 | pass |
| Shaft to hub bore | 0.05 mm radial (`shaft_fit` / 2) | 0.05 | pass |
| Pad to yoke arm | 0.5 mm (`pivot_gap`) | 0.5 | pass |
| Interference, all 26 bodies | 0 beyond declared overlaps | 0 | pass |
| Declared overlaps | 10 insert press fits (D1 4.6 in D3 4.0) and the set screw tip in the shaft (0.3 mm) | 11 | intended |
| Interference at 11 combined extreme poses and sizes | 0 | 0 | pass |
| Every parameter at min, max, default | no failing feature, every sketch 0 dof | see the check run | pass |

The 11 combined cases were: front_len 5.5; blade_r 70 with tip_gap 8 at maximum tilt; blade_r 35 with tip_gap 3; 7 blades with a 24 mm chord at 40 deg pitch; tilt_max 30 at 30 deg; tilt_max 10 at 10 deg; a 24 x 30 mm motor with an 8 mm boss; pcd_h 36 with a 8 mm plate and 5 mm walls; x_pivot -8; x_pivot 6 at 20 deg tilt; a 3 mm shaft.

## Limits and open risks

- **Motor dimensions are assumptions.** The reachable manufacturer drawings printed numbers without readable labels. Measure the motor and set the six `motor_*`, `boss_*`, `shaft_*` parameters before printing.
- **Switch dimensions are assumptions** (`sw_w`, `sw_h`, `sw_depth`). Neither the motor nor the switch is in `hardware/INVENTORY.md` yet.
- Set screw `Body5` and the three `Body1` screws seat on numbers taken at the default pose, then follow their holes. The set screw is placed by point, not by a joint, and is moved with the tilt by a second move, so it does not follow `hub_r`. That is why `hub_r` depends only on `set_len`.
- Not checked: blade balance, airflow, noise, motor current or heat in PETG, tilt friction, the tilt of a real fan's centre of gravity (`x_pivot` is a default, not a balance result), tipping, strain relief and supply wiring.
- Flat 2 mm blade plates are a CAD stand-in for an aerodynamic blade. No performance is claimed.
