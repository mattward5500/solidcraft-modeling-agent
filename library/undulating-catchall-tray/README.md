# Undulating catchall tray

**Teaches:** driving a nonplanar rim from independent node heights. The rim rises to three high points and dips to three low points, and each of the six heights is its own parameter. Raising one high point moves no other high or low point and leaves the footprint as it was. Also shows:
- a wall that leaves a flat, upright foot band with curvature continuity (G2), made by standing the wall curve's first three control points on one vertical line;
- joining a closed loop of lofted cuts without a crease: two half-lofts meet at node sections, each with `continuity: ["g2", "g2"]`;
- reporting surface quality by measurement: node heights, the number of highs and lows along the rim edges, seam continuity orders and ball thickness, all from SolidCraft's analysis commands.

![preview](preview.png)

![exploded](exploded-preview.png)

| Before: high point 1 at 40 mm | After: high point 1 at 52 mm |
| --- | --- |
| ![before](lobe-test/before.png) | ![after](lobe-test/after.png) |

Status: `validated_cad` (builds, parameter walk and 11 frozen checks pass; the tray is worked by hand wherever its rim is flat, matching the build to 0.002 mm³ in three cases). Not printed yet.

## Saved files

- `undulating-catchall-tray.json` and `build.json`: the native model and its build script.
- `exploded-build.json`: the three bumpers pulled 25 mm below their seats.
- `subassemblies/`: `tray` (the printed body) and `feet` (the three bumpers) as build scripts; each carries the full parameter set.
- `lobe-test/`: before (defaults) and after (`hi_1` 52 mm) build scripts and images.
- `generate.py` writes the scripts (edit it, not them); `hand.py` works the flat-rim checks.

## How the rim is driven

The six nodes sit at fixed angles, anticlockwise from +X seen from above: `hi_1` at 90° (+Y), `lo_1` 150°, `hi_2` 210°, `lo_2` 270° (the front, −Y), `hi_3` 330°, `lo_3` 30°.

1. **Wall Profile** (sketch on the XZ half-plane, 0 dof): the flat bottom, the upright foot band from z 0 to `foot_h`, then a cubic control-point spline through five points. The first three stand on the line x = `foot_r`, `rise` apart, so the spline leaves the band tangent and with zero curvature. Its middle point (`bowl_r`, `bowl_z`) sets the flare, and its end (`top_r`, 60) sits above the highest rim.
2. **Bowl**: revolved about Z. **Foot Edge Round** rounds the bottom edge (`edge_r`). **Shell** hollows it inward by `wall`, open at the top.
3. **Rim Section 090 … 435**: 24 upright sketches, one every 15° on a plane through the Z axis. Each is a rectangle from `r_in` to `r_out` across and from the rim height up to `z_cap`. A section at a node takes that node's height. A section a fraction s of the way between two nodes takes `a × (1 − S) + b × S`, with S = 6s⁵ − 15s⁴ + 10s³ (smootherstep). S has zero slope and zero curvature at both nodes, so every high and low point is a flat top or bottom, and a node's height reaches only the sections within 60° of it.
4. **Rim Cut 1** (90° to 270°) and **Rim Cut 2** (270° to 450°): `solid.loft` cuts through those sections, each with `continuity: ["g2", "g2"]`. They meet at the `hi_1` and `lo_2` sections and leave them square to the section planes, so the rim's top runs on across the joins with no step in slope or curvature.
5. **Bumper Seats** / **Bumper Seat Cut**: three 8.4 × 0.8 mm seats in the bottom, at r = `foot_r` − 9 and 90°, 210°, 330°.
6. **Bumper 1 to 3**: the bought bumpers as 7.92 × 2.16 mm cylinders, 0.8 mm into their seats.

Each section's bottom edge is level, so the rim's top is level across the wall at every angle and a node's height is the same on the outer and inner rim edges.

A 3D equation curve would describe the rim in one feature, but SolidCraft 0.67.1 reports a 3D sketch's curve points as free (hundreds of degrees of freedom), so the rim is carried by planar sections instead, each at 0 dof.

## Parts

| Part | Body | Process | Notes |
| --- | --- | --- | --- |
| Tray | `Tray` | PETG or PLA, printed | 150 × 152 × 40 mm at the defaults, 2.4 mm wall |
| Bumpers | `Bumper 1`, `Bumper 2`, `Bumper 3` | 3M Bumpon SJ5302, bought | Clear polyurethane, adhesive; drawn as their envelope |

## Location and retention (kept separate)

| Joint | Located by | Held by |
| --- | --- | --- |
| Bumper to tray | Its 8.4 mm seat, 0.24 mm round a 7.92 mm bumper | The bumper's own adhesive |

No screws: nothing comes apart in service, so there is no joint for a screw or an insert. The bumpers keep the tray from sliding and from marking the desk.

## Lobe test: what moves and what stays

`hi_1` 40 mm before, 52 mm after; everything else at its default. Measured with `inspect.curvature_comb` along every rim edge (600 points an edge, about 1800 round each rim), `model.faces` and `document.inspect`:

| | Before | After |
| --- | --- | --- |
| `hi_1` (90°) | 40.000 | **52.000** |
| `lo_1` (150°) | 17.999 | 17.994 |
| `hi_2` (210°) | 34.000 | 34.000 |
| `lo_2` (270°) | 20.000 | 20.000 |
| `hi_3` (330°) | 30.000 | 30.000 |
| `lo_3` (30°) | 16.000 | 15.999 |
| Bottom face (the footprint) | 10040.781 mm², radius 57 | 10040.781 mm², radius 57 |
| Box, −X, −Y and +X sides | −76.365, −67.052, 73.200 | −76.363, −67.052, 73.198 |
| Bumpers | 106.413 mm³ each, in their seats | unchanged |

**Moves:** the rim from 30° to 150°, the sections that carry `hi_1`, and the wall between them. The tray's +Y side grows from 84.8 to 93.0 mm, because the wall flares outward as it rises.

**Stays:** every other node's height, on the outer and inner rim edges. The differences of up to 0.006 mm come from reading each edge at its nearest sample point; each node's section sits at exactly its height. The footprint (bottom face area and radius), the foot band and the bumpers are the same.

The other nodes do not move, but beside a raised lobe the rim dips a little past its low point (next section). The ±X sides of the box move by 0.002 mm for the same reason.

## Rim and surface checks (measured)

| Check | How | Defaults | `hi_1` 52 |
| --- | --- | --- | --- |
| Rim ripple | Highs and lows along each rim edge, from curvature comb points (about 1800 a rim) | Exactly 3 highs and 3 lows on both rim edges, each within 1.5° of its node | The same |
| Overshoot past a node | Lowest or highest rim point against the node's height | Up to 0.013 mm (`lo_3`: 15.988 at 28.5°) | Up to 0.053 mm (`lo_3`: 15.949 at 27.5°, beside the raised lobe) |
| Rim joins (90° and 270°) | `inspect.continuity` on the two short edges across the rim's top | G2, curvature jump 0 | G2 |
| Wall to foot band | `inspect.continuity`, outer and inner seams | G2, curvature jump 0 outside, 3e-6 /mm inside | G2 |
| Tightest rim curve | `inspect.curvature_comb` minimum radius per rim edge | 31.3 mm | 31.1 mm |
| Floor and wall (the trough) | `inspect.thickness`, ball method, seats suppressed, 0.6 mm edge margin | 2.4 mm at every sampled point away from the rim | The same |
| Rim lip | The same, near the rim | Thinnest 1.51 mm, 0.75 mm below the rim's outer edge | 1.40 mm, near the low point at 150° |
| Under the bumper seats | `inspect.thickness`, ball method | 1.6 mm (2.4 floor less 0.8 seat), by design | 1.6 mm |

The thickness analysis samples points spread over every face (32 to 96 points a run), so it can miss a smaller spot between samples. The lip thins because the rim's top is level while the wall slopes outward: the outer rim edge is a wedge at the wall's own angle. Ray thickness reads lower there still (the ray leaves through the rim's top), so the ball method is the one reported.

Zebra stripes (`inspect.zebra`) are visual only and are not used as evidence; the continuity orders above are what the stripes would show.

## Parameters

| Name | Default | Range | Unit | Source |
| --- | --- | --- | --- | --- |
| `hi_1`, `hi_2`, `hi_3` | 40, 34, 30 | 24 to 52 | mm | Lobe test runs 40 and 52 on `hi_1` |
| `lo_1`, `lo_2`, `lo_3` | 18, 20, 16 | 15 to 26 | mm | Proposed defaults |
| `foot_r` | 58 | 52 to 64 | mm | Footprint radius |
| `foot_h` | 4 | 4 to 6 | mm | Kept above the wall, so the shell keeps an inside band face (at 2 mm with a 2.4 mm wall the shell refuses) |
| `rise` | 10 | 6 to 14 | mm | How gradually the wall leaves the band |
| `bowl_r`, `bowl_z` | 80, 30 | 76 to 86, 26 to 34 | mm | The wall's flare |
| `top_r` | 98 | 94 to 104 | mm | The wall curve's end, at z 60 |
| `wall` | 2.4 | 2 to 3.2 | mm | Six 0.4 mm perimeters |
| `edge_r` | 1 | 0.5 to 1.5 | mm | Foot edge round |
| `pad_d`, `pad_depth` | 8.4, 0.8 | 8.2 to 8.8, 0.5 to 1 | mm | SJ5302 7.92 mm plus clearance |

Fixed: `z_top` 60 mm (the wall curve's end, above any rim), `pad_od` 7.92 and `pad_t` 2.16 mm (SJ5302). Derived: `pad_pcd` = `foot_r` − 9, `r_in` = `foot_r` − 25, `r_out` = `top_r` + 15, `z_cap` = `z_top` + 10.

## Print orientation

On its flat bottom, with no support. The wall leans out most at the rim; if you raise `bowl_r` or lower `bowl_z`, check the slope against your printer's overhang limit.

## Assembly order

1. Print the tray on its bottom.
2. Clean the three seats and press a Bumpon SJ5302 into each, adhesive side into the seat.

## Hardware

| Part | Qty | Role |
| --- | --- | --- |
| `3m-bumpon-sj5302` | 3 | Clear stick-on bumpers in the foot's seats (new to the inventory with this entry) |

## Checks

`python3 tools/check_entry.py --export library/undulating-catchall-tray` passed with SolidCraft 0.67.1 on 2026-12-20. It rebuilds the model, walks every parameter to both ends of its range and back with no failing feature and every sketch at 0 dof, and runs 11 frozen checks. `inspect.interference` finds nothing between the tray and the bumpers.

| Case | Body | Volume (mm³) | How it was worked |
| --- | --- | --- | --- |
| Defaults | Tray | 53161.233 | Reviewed build |
| Defaults | Bumper 1 to 3 | 106.413 each | Hand: π × 3.96² × 2.16 |
| `hi_1` 52 (lobe test, after) | Tray | 56300.586 | Reviewed build (top of box 52.000) |
| `lo_2` 15 | Tray | 51969.479 | Reviewed build |
| Every parameter at its maximum | Tray | 105061.471 | Reviewed build |
| Every parameter at its minimum | Tray | 33097.092 | Reviewed build |
| Flat rim at 25 mm | Tray | 51044.167 | Hand (`hand.py`): build 51044.168 |
| Flat rim at 26 mm, other parameters at their maximum | Tray | 74937.623 | Hand: build 74937.624 |
| Flat rim at 24 mm, other parameters at their minimum | Tray | 38485.095 | Hand: build 38485.095 |

With all six heights equal, every section has the same height and the rim cut is a plane, so the tray is the revolved shell cut flat. `hand.py` works its volume as 2π∫x dA over the half-profile (Pappus), with the wall curve (a clamped cubic B-spline, knots 0,0,0,0,0.5,1,1,1,1) sampled 40000 times and offset inward by the wall, less the three seats. Its radius at the rim matches the build's box to 0.0001 mm. That confirms the wall, shell and seats; the lobed cases rest on the same construction and the reviewed build.

## Print test

Not printed yet.

## Known limits

- The rim's top is level across the wall, so the outer rim edge is as sharp as the wall is sloped: the lip is about 1.4 to 1.5 mm thick 0.75 mm below the edge. A rounded rim would need a fillet on edges that move with every height, which fixed edge picks would not follow, so it is left square.
- Between nodes the rim follows the loft's interpolation of the 15° sections, not the smootherstep exactly: it dips or rises up to 0.053 mm past a node beside a raised lobe. More sections would tighten that.
- The node angles are fixed; only their heights are driven. Three lobes only.
- Revolving the wall keeps the footprint exact, but the plan shape bulges out only where the rim is high, because the wall flares as it rises.
- The bumpers are drawn as cylinders; the real ones are domed.
