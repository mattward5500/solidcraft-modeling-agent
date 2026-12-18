# Gridfinity-compatible bin and baseplate

**Teaches:** building a standard mating profile as a stack of 45 degree tapered and straight extrudes on one rounded-rectangle outline, then repeating it over a grid with a feature pattern whose counts are parameters. The bin's feet, the bin's stacking lip and the baseplate's sockets are three versions of the same profile, so they stay compatible at any grid size.

![preview](preview.png)

## What it is for

The starting point for any Gridfinity-compatible organizer part: bins, tool holders, drawer inserts and baseplates. The bin is sized in grid units (42 mm) and height units (7 mm), has a stepped foot under every cell, four magnet pockets per cell and a stacking lip on top, so another bin sits on it the way it sits in the baseplate. The baseplate is the plain open frame of the specification. The preview shows a 2 x 1 x 3 bin seated in a 3 x 2 baseplate.

Gridfinity is an open system published under the MIT licence; this entry follows its published dimensions and was modelled from scratch.

## The profiles

All three profiles are measured from the 42 mm cell outline (corner radius 4 mm). A 45 degree taper on a rounded rectangle changes its corner radius by the same amount as its inset, which is what keeps the clearance even at the corners.

```
bin foot, from the bottom      0.8 chamfer   1.8 straight   2.15 chamfer   = 4.75  (35.6 r0.8 -> 41.5 r3.75)
baseplate socket, from bottom  0.7 chamfer   1.8 straight   2.15 chamfer   = 4.65  (36.3 r1.15 -> 42 r4)
stacking lip, from the top     1.9 chamfer   1.8 straight   0.7 chamfer    = 4.4   (41.5 r3.75 -> 36.3 r1.15)
```

The bin's outline is the cell less `bin_gap` per side (41.5 mm, radius 3.75 mm at the spec 0.25 mm). Seated, the bin's straight wall clears the socket by 0.25 mm per side and its chamfers by 0.35 mm, and both bottoms rest on the bench. Bin height is `7 * height_u` plus the 4.4 mm lip: a 1 x 1 x 3 bin is 25.4 mm, as in the specification.

## Parameters

| Name | Default | Range | Unit | Drives | Source |
| --- | --- | --- | --- | --- | --- |
| `grid_x` | 2 | 1 to 4 | units | Bin size along X in 42 mm grid units | Gridfinity spec: 42 mm pitch |
| `grid_y` | 1 | 1 to 4 | units | Bin size along Y in grid units | Gridfinity spec |
| `height_u` | 3 | 2 to 10 | units | Bin height in 7 mm units, lip not included | Gridfinity spec: 7 mm height unit |
| `plate_x` | 3 | 2 to 6 | units | Baseplate size along X, starting at the bin's first cell | Gridfinity spec |
| `plate_y` | 2 | 2 to 6 | units | Baseplate size along Y | Gridfinity spec |
| `bin_gap` | 0.25 | 0.1 to 0.5 | mm | Clearance per side between the bin outline and its cell; bin corner radius is 4 mm minus it | Gridfinity spec (41.5 mm bin in a 42 mm cell); tune from [fit-test-coupon](../fit-test-coupon/) |
| `magnet_d` | 6.5 | 6.1 to 7 | mm | Magnet pocket diameter | 6 x 2 mm magnet plus 0.5 mm |
| `magnet_depth` | 2.4 | 2.1 to 3 | mm | Magnet pocket depth | 2 mm magnet plus about two layers |

Counts are unitless parameters (`unit: ""`), so `height_u*gf_unit_h` stays a length.

Fixed specification constants, kept as named parameters so expressions read clearly but not meant to be changed: `gf_pitch` 42 mm, `gf_unit_h` 7 mm, `gf_cell_r` 4 mm, the step heights `gf_c1` 0.8, `gf_s1` 1.8, `gf_c2` 2.15, `gf_p1` 0.7, `gf_l2` 1.9 mm, and `gf_mag_off` 13 mm (magnet pockets 26 mm apart, 8 mm in from the cell edge). Derived: `cell0_x`, `cell0_y`, `base_h`, `plate_h`, `lip_h`, `lip_w`, `bin_r`, `foot_in`, `bin_top`, `pocket_r`.

## How it is built

`generate.py` writes `build.json`; edit the generator, not the script.

1. Eight driving parameters, nine spec constants and ten derived values.
2. **Foot** on the first cell (centred at `cell0_x`, `cell0_y` so the bin is centred on the origin): three rounded rectangles on offset XY planes, extruded 0.8 with a +45 degree taper, 1.8 straight, and 2.15 with a +45 degree taper, joined into Bin.
3. **Magnet Pockets:** four circles 13 mm off the cell centre, cut `magnet_depth` up into the foot.
4. **Foot Grid:** `solid.pattern.rectangular` of those four features, `grid_x` by `grid_y` at 42 mm. The feet are 0.5 mm apart, so the pattern leaves one body per foot.
5. **Bin Body:** the full bin outline from the top of the feet to the lip edge, joined with `all_bodies_touched`, which merges every foot into one Bin.
6. **Stacking lip:** three cuts down from the top, -45 degree taper, straight, -45 degree taper. The first cutter starts 0.5 mm above and outside the outline, so it meets the outline along an edge and never shares a face with it.
7. **Pocket:** the lip's inner outline cut straight down to a 7 mm floor.
8. **Baseplate:** the plate outline from the bin's first cell corner, extruded 4.65 mm, then the socket profile cut on the first cell the same way and repeated `plate_x` by `plate_y` with a feature pattern.
9. Print faces on both bottoms, and `inspect.interference`.

## Hardware and sources

| Part | Quantity | Role |
| --- | --- | --- |
| [`6x2-disc-magnet`](../../hardware/INVENTORY.md) (JC Magnetics JCN52-DSC6-2) | 8 at defaults (4 per cell) | Optional, pressed or glued into the pockets, for a magnetic baseplate |

- Gridfinity specification (MIT): <https://gridfinity.xyz/specification/>
- Gridfinity Specification drawings by grizzie17 (MIT): <https://www.printables.com/model/417152-gridfinity-specification>
- Step heights cross-checked against the spec constants in gridfinity-rebuilt-openscad (MIT), `src/core/standard.scad`. Numbers only; no geometry or feature sequence copied.

## Check results

`python3 tools/check_entry.py --export library/gridfinity-bin-and-baseplate`: **PASS** with SolidCraft 0.67.1 on 2026-12-18. The build rebuilds, every parameter was walked to both ends of its range and back with no failing feature and every sketch at 0 dof, and the five frozen checks below pass.

Expected volumes are worked out by hand. A rounded rectangle has area `A(L, W, r) = L*W - (4 - pi)*r^2`; a 45 degree taper that grows from `(L, W, r)` over height `d` has volume `T = ∫ A(L+2s, W+2s, r+s) ds` from 0 to `d`.

| Check | Expected | Measured | Result |
| --- | --- | --- | --- |
| Bin volume, defaults (2 x 1 x 3) | 2 x (6864.574 - 318.557) + 71308.139 - 6128.593 - 5403.154 - 2044.838 - 39776.167 = 31047.420 mm³ | 31047.420 mm³ | pass |
| Bin bounding box, defaults | (-41.75, -20.75, 0) to (41.75, 20.75, 25.4) | same | pass |
| Baseplate volume, defaults (3 x 2) | 49151.734 - 6 x 6911.132 = 7684.944 mm³ | 7684.944 mm³ | pass |
| Baseplate bounding box, defaults | (-42, -21, 0) to (84, 63, 4.65) | same | pass |
| Bin and Baseplate, 3 x 2 x 6 bin in a 4 x 3 plate | 102295.886 and 15433.753 mm³ | same | pass |
| Bin, 1 x 1 x 2, `bin_gap` 0.5, 7 x 3 mm pockets | 13748.015 mm³, (±20.5, ±20.5, 0 to 18.4) | same | pass |
| Interference at defaults, `bin_gap` 0.1, `grid_x` 4 (bin overhangs the plate), `height_u` 10 | none | none | pass |
| Gap tracks `bin_gap`: set it to -0.1 mm | overlap on the straight band, z 0.7 to 2.6 | overlap box (±39.95, ±18.95, 0.7 to 2.6) | pass |

## Print test

Not printed yet. When printed: printer, material, nozzle, layer height, how freely the bin drops into the baseplate and lifts out, how a second bin seats on the lip, and the magnet fit.

## Known limits

- The bin's wall below the lip is the full lip width, 2.6 mm, with no overhang under the lip. Simpler and support-free, but heavier than bins that thin the wall to about 1 mm and add a lip support.
- No dividers, label tab, scoop or screw holes. Add them as features after the pocket.
- The baseplate is the plain open frame. A magnetic or weighted baseplate needs its own pockets under the sockets, not modelled here.
- The baseplate starts at the bin's first cell, so `plate_x` and `plate_y` below `grid_x` and `grid_y` leave the bin overhanging the plate (allowed, and checked for interference).
- Counts must be whole numbers of at least 1; `height_u` must be at least 2 or the pocket has no depth.
- The lip's top edge is sharp, as in the specification's plain profile.
- Not checked: fit on a real print, magnet retention, stacking load.
