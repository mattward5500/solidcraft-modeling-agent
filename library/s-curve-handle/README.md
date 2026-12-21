# S-curve handle

**Teaches:** deepening an S-shaped sweep while its end points, end tangents and grip thickness stay fixed. The path is a six-point cubic B-spline whose two inner control points carry all of the sideways offset, so the whole S scales sideways as one: its crests land exactly on `sweep_offset`, they stay at the same place along the span, and the curvature keeps the same sign pattern at every setting.

![preview](preview.png)

Status: `validated_cad` (builds, parameter walk and 5 frozen checks pass; the change test passes at 8 settings). Not printed.

## What it is for

Shape study 5 of the eight in `Organic-Shape-Studies/` (sketches and brief are modeling references, not CAD-validated; the nominal sizes below win over sketch proportions). Use it for any bent bar, pull handle, grab rail or tube whose bend has to change without moving its mounts. Change `sweep_offset` and the S swings further to each side; the end faces, the grip diameter and the place of each crest along the span stay put.

## Parameters

| Name | Default | Range | Unit | Drives | Source |
| --- | --- | --- | --- | --- | --- |
| `span` | 125 | 110 to 150 | mm | Straight distance between the path's end points | Study brief 5 |
| `sweep_offset` | 15 | 10 to 25 | mm | How far the S swings to each side of the span line, at its crests (change test 15 to 22) | Study brief 5 |
| `grip_d` | 12 | 10 to 14 | mm | Diameter of the circular grip | Study brief 5 |

Derived, not meant to be edited: `lead_x` = 0.112 `span` and `bow_x` = 0.252 `span` (the control points' places along the span), `bow_y` = `sweep_offset` × 169/72 (the inner control points' offset).

Keep the path's tightest bend wider than the grip's radius. It is 16.36 mm at the defaults and shrinks as `sweep_offset` grows or `span` shrinks (11.16 mm at 22, 9.82 at 25, 12.67 at `span` 110). Short spans with large offsets together are not tested: `python3 hand.py span sweep_offset grip_d` gives the bend radius for any combination.

## How it is built

`generate.py` writes `build.json`. Edit the generator, not the script.

1. Parameters.
2. **Handle Path** on XY: one control-point spline, degree 3, clamped knots 0, 0, 0, 0, 1/3, 2/3, 1, 1, 1, 1, through six control points: (0, 0), (`lead_x`, 0), (`bow_x`, `bow_y`), (`span` − `bow_x`, −`bow_y`), (`span` − `lead_x`, 0), (`span`, 0). The first two and last two points sit on the span line, so the path leaves and arrives along X whatever the offset. The middle two are point-symmetric about the path's centre.
3. **Grip Section** on YZ: a circle of `grip_d` on the origin, square to the path's start.
4. **Grip Sweep**: the circle swept along the path, square to it all the way. The end faces are the sweep's own flat ends, square to X at both end points.

Why the crests are exact: only the inner control points move with `sweep_offset`, so the path's offset is `bow_y` × (N₂(t) − N₃(t)) and its shape along X never changes. N₂ − N₃ peaks at t = 4/13 with the value 72/169 (by hand from the knot vector; `hand.py` confirms it numerically), so `bow_y` = 169/72 × `sweep_offset` puts the crest exactly at `sweep_offset`, 0.2733 `span` from the start, at every setting. Scaling one direction of a planar curve cannot change where its curvature changes sign, so the bend pattern is fixed by construction; the change test then measures it.

## Change test and geometry checks

`qa.py` rebuilds at each setting (both ends of every range and the change test, 15 → 22), cuts 0.1 mm slabs across X at both ends and at five places between, reads the top silhouette, runs a 600-tooth curvature comb on the path, measures the surface's smallest radius and every seam, and compares the volume with `hand.py`. Results in [qa/results.json](qa/results.json).

| Check | Expected | Measured | Result |
| --- | --- | --- | --- |
| End points and end faces, every setting | Disc of `grip_d` centred on (0, 0) and (`span`, 0), square to X | End slabs centred at Y 0.000, 12.000 to 12.001 wide, Z ±6.000 (±5, ±7 for `grip_d` 10, 14); box starts at X 0 and ends at `span` exactly | Pass |
| Grip thickness held along the path | Z ±`grip_d`/2 at every slab | ±6.000 at all 5 slabs between the ends, every setting | Pass |
| Crest and trough, `sweep_offset` 15 → 22 | ±15 → ±22 at X 34.165 and 90.835 (path, by hand) | Box Y ±21.000 → ±28.000 (crest + `grip_d`/2); top silhouette has one crest and one trough, at X 33.8 → 34.1 and 91.4 → 90.9 (the silhouette's crest is flat within one 0.06 mm pixel, so its X is only good to about ±1.5 mm) | Pass |
| Bend reversals | 3 curvature sign changes (the S's centre plus one near each end, where the path turns out of the span line), the same at every setting | 3 at all 8 settings (comb on the path; hand.py: 3) | Pass |
| Tightest bend of the path, 15 → 22 | 16.36 → 11.16 mm (hand.py) | 16.364 → 11.158 mm (comb) | Pass |
| Inside of the tightest bend, 15 → 22 → 25 | Path radius − 6 mm: 10.36 → 5.16 → 3.82, above 0 (no fold, no pinch) | Surface's smallest radius 6.000 (the grip itself, smaller than the bend's 10.36) → 5.157 → 3.818 mm | Pass |
| Slabs between the ends, 15 → 22 | Point-symmetric about X 62.5 | Y centres ±8.577 → ±12.535 at X 18.75 and 106.25, ±14.614 → ±21.357 at 37.5 and 87.5, 0.000 at 62.5 | Pass |
| Volume, all 8 settings | π `grip_d`²/4 × path length (hand.py, Pappus) | Matches to 0.001 mm³ every time (15946.329 at the defaults, 17738.484 at 22) | Pass |

## Surface checks (separate from geometry)

- **Seams.** `inspect.continuity` finds two edges, the circular rims of the end faces, both sharp on purpose. The swept face's own closing seam is not a join between two faces and is skipped.
- **Curvature comb.** On the path (600 teeth): one smooth comb with 3 sign changes at every setting and no ripple. The path is one cubic B-spline with simple knots, so its curvature is continuous (G2).
- **Zebra** (visual only), 16 stripes, `inspect.zebra` drawn through Mesa's llvmpipe software renderer, top and iso views at `sweep_offset` 15 and 22, in [qa/](qa/). The stripes run as smooth bands along the whole grip with no kink, pinch or ripple, at both settings.

![zebra offset 15](qa/zebra-offset15-iso.png)
![zebra offset 22](qa/zebra-offset22-iso.png)
![zebra offset 22, top](qa/zebra-offset22-top.png)

## Hardware and sources

None. The form is original to this entry.

## Check results

`python3 tools/check_entry.py --export library/s-curve-handle`: **PASS** with SolidCraft 0.67.1 on 2026-12-21. Every parameter walked to its min, its max and back, with no failing feature, every sketch at 0 dof and the body closed. Five frozen checks, all by hand: the defaults, `sweep_offset` 22 and 10, `span` 150 and `grip_d` 14.

## Print test

Not printed. As modelled it has no flat face to print on: split it along its mid-plane (Z 0), or print it on end with supports.

## Known limits

- The end tangents run along the span line, so the S turns out of the line near each end: that is two of the three bend reversals. An S whose ends leave at an angle needs other control points.
- The ends are flat discs, where the handle would meet its mounts. Mounts, end caps and blends are not part of this study.
- The sketch in `Organic-Shape-Studies/` was not read for this entry (it wasn't reachable from the build machine); the path follows the written brief's sizes, which win over sketch proportions.
- The parameter walk moves one parameter at a time. Combinations such as `span` 110 with `sweep_offset` 25 are not tested.
