# Filament spool holder

**Teaches:** sizing a stand from the part it carries. The axle is the spool's bore less a running clearance, the axle height is half the flange plus a floor gap, and one U-shaped cut (a half-disc plus a rectangle) through both uprights at once makes cradles that stay aligned and let the axle lift out.

![preview](preview.png)

## What it is for

Holding one 1 kg filament spool beside a printer so it unwinds freely. The spool slides onto a printed tube axle and turns on it; the axle lies in U cradles at the top of two uprights on a base. Lift the axle out to change spools. Bore, width and flange diameter are parameters, so it fits most 1 kg spools.

## Dimensions from spool makers

| Dimension | Value | Source | Used for |
| --- | --- | --- | --- |
| Centre hole | 52.1 mm | 3DFuel support, "What are the sizes and weights of your spools", 1 kg spool | `bore_d` default |
| Outside width | 68 mm | Same 3DFuel page | `spool_w` default |
| Flange diameter | 200 mm | Same 3DFuel page | `flange_d` default |
| Centre hole range | roughly 52 to 58 mm, "52mm is a very common inner diameter" | Snapmaker blog, "3D Printer Filament: Filament Diameter and Spool Dimensions" | Range of `bore_d` |
| Outside width range | approximately 50 to 70 mm | Same Snapmaker page | Range of `spool_w` |
| Outer diameter | around 200 mm | Same Snapmaker page | Agrees with the 3DFuel default |

## Parameters

| Name | Default | Range | Unit | Drives | Source |
| --- | --- | --- | --- | --- | --- |
| `bore_d` | 52.1 | 52 to 58 | mm | Spool centre hole; the axle is this less `spool_clear` | 3DFuel 1 kg; Snapmaker range |
| `spool_w` | 68 | 50 to 70 | mm | Spool width; sets the upright spacing | 3DFuel 1 kg; Snapmaker range |
| `flange_d` | 200 | 190 to 210 | mm | Spool flange diameter; sets the axle height and base depth | 3DFuel and Snapmaker. The range is a proposed margin round 200 |
| `spool_clear` | 2 | 1 to 4 | mm | Diametral clearance of the bore on the axle | Proposed default: loose enough that the spool turns freely sitting on the axle's top |
| `cradle_clear` | 0.4 | 0.2 to 0.6 | mm | Diametral clearance of the axle in the cradles | From [fit-test-coupon](../fit-test-coupon/): a hole that slides freely |
| `gap` | 5 | 3 to 10 | mm | Gap between each spool face and an upright | Proposed default |
| `floor_gap` | 10 | 5 to 20 | mm | Gap under the flange | Proposed default |
| `up_t` | 6 | 5 to 10 | mm | Upright thickness | Proposed default |
| `base_t` | 5 | 4 to 8 | mm | Base thickness | Proposed default |
| `axle_wall` | 3 | 2 to 4 | mm | Axle tube wall | Proposed default: six 0.5 mm extrusion widths |
| `side` | 8 | 6 to 12 | mm | Upright material each side of the cradle | Proposed default |

Derived parameters: `axle_od = bore_d - spool_clear`, `axle_id = axle_od - 2*axle_wall`, `n_w = axle_od + cradle_clear` (cradle width), `axle_z = base_t + flange_d/2 + floor_gap` (axle centre height), `up_top = axle_z + n_w/2`, `up_w = n_w + 2*side`, `x_in = spool_w/2 + gap` (inner face of each upright), `axle_len = 2*(x_in + up_t + 3)`, `base_y = 0.6*flange_d` (base depth across the axle, a proposed proportion for stability).

## How it is built

`generate.py` writes `build.json`. The axle runs along X at height `axle_z`; the base's underside is Z = 0.

1. Eleven driving parameters and nine derived ones.
2. **Base Outline** on XY, extruded `base_t`. This makes the body Stand.
3. **Upright Right Profile** and **Upright Left Profile** on YZ at the two inner faces, each extruded `up_t` outward and joined to Stand.
4. **Cradle Outline** on YZ: a circle of `n_w` at the axle centre and a rectangle `n_w` wide from the centre up past the top. **Cradles** cuts both profiles symmetric through both uprights at once.
5. **Axle Section** on YZ at the axle's left end: two circles, `axle_od` and `axle_id`, extruded `axle_len`. This makes the body Axle.
6. Print faces: the base's underside for Stand, and one end of the tube for Axle, so the tube prints upright with no supports.
7. `inspect.interference` between Stand and Axle.

Every sketch ends at 0 degrees of freedom.

## Hardware and sources

None. No bought parts. The spool dimensions are in the table above.

## Check results

`python3 tools/check_entry.py --export library/filament-spool-holder`: **PASS** with SolidCraft 0.67.1 on 2026-12-18. The build rebuilds, every parameter was walked to both ends of its range and back with no failing feature and every sketch at 0 dof, and the six frozen checks below pass. Stand and Axle don't interfere at any of them.

Expected values are worked out by hand. Stand = base `2*(x_in + up_t) * base_y * base_t` plus two uprights `up_t * (up_w*(up_top - base_t) - (pi*n_w^2/8 + n_w^2/2))`, the cradle being a half-disc and a rectangle. Axle = `pi/4 * (axle_od^2 - axle_id^2) * axle_len`.

| Check | Stand expected | Axle expected | Measured | Result |
| --- | --- | --- | --- | --- |
| Defaults (3DFuel 1 kg spool) | 134610.23 mm³ | 42615.076 mm³ | same, with bounding boxes | pass |
| Every parameter at its maximum, `spool_clear` 1 | 302646.374 | 77258.047 | same | pass |
| Every parameter at its minimum, `spool_clear` 4 | 84064.658 | 20809.91 | same | pass |

**Spool turns freely across the bore range (the extra check).** For this check only, a reference spool is added to the saved design after the parameter changes: a ring with the spool's bore, `flange_d` outside and `spool_w` wide, on the axle. It is not part of the build. Each case was run twice: with the spool concentric on the axle, and dropped by `spool_clear/2` so its bore rests on the axle's top, as it does in use. `inspect.interference` and `inspect.clearance` were run between the spool, the axle and the stand.

| Case | Concentric | Resting on the axle |
| --- | --- | --- |
| Defaults, bore 52.1 | no interference; 1 mm round the axle, 5 mm to the uprights | no interference; line contact on the axle's top only, 5 mm to the uprights |
| Bore 52 (smallest) | same | same |
| Bore 58 (largest) | same | same |
| Bore 52, width 70, flange 210, `spool_clear` 1 | | no interference |
| Bore 58, width 50, flange 190, `spool_clear` 4, `gap` 3, `floor_gap` 5 | | no interference; 3 mm to the uprights and 3 mm above the base |
| Bore 52, width 70, flange 210, `spool_clear` 1, `gap` 3, `floor_gap` 5 | no interference; 0.5 mm round the axle, 3 mm to the uprights | |
| Bore 52.1 on default parameters, `spool_clear` 4, `floor_gap` 5 | | no interference; 3 mm above the base |
| Control: a 49 mm bore on the default 50.1 mm axle | 1 interference, so the check catches a bore smaller than the axle | |

The spool touches nothing but the axle's top in any case, so it can turn. Its flange stays at least `floor_gap - spool_clear/2` above the base and `gap` from the uprights.

## Print test

Not printed yet. When printed: printer, material, nozzle, layer height, the `cradle_clear` that lets the axle drop in and lift out, and how freely a full spool turns at the default `spool_clear`.

## Known limits

- The reference spool is a plain ring. A real spool has a core, ribs and sometimes a cardboard hub; check spools with an unusual hub, and cardboard spools, which can swell.
- The spool turns plastic on plastic. Not checked: friction or wear under a full 1 kg spool, or whether the tube creeps under that load over time.
- The axle is held only by gravity in the cradles. A sharp tug on the filament could lift it out.
- `base_y` (0.6 × the flange diameter) is a proposed proportion. Not checked: whether the stand tips when filament is pulled hard sideways.
- Ranges for `spool_w` and `bore_d` come from Snapmaker's general figures; spools outside them (wider 1 kg spools or 2 kg spools) are not covered.
