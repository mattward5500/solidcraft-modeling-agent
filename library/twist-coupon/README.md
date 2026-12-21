# Twist coupon

**Teaches:** twisting the end of a lofted bar without pinching the middle or swapping corners. Every section is the same rounded rectangle (four lines and four corner arcs) drawn in the same order, the end section is turned by `cap_twist` through rotated point expressions, and one middle section is clocked by half the angle at the average size. The twist then runs evenly from base to end and the section never shrinks below the straight taper.

![preview](preview.png)

Status: `validated_cad` (builds, parameter walk and 4 frozen checks pass; the change test passes at 0, 10, 20 and 30°). Not printed.

## What it is for

Shape study 8 of the eight in `Organic-Shape-Studies/` (sketches and brief are modeling references, not CAD-validated; the nominal sizes below win over sketch proportions). Use it for any twisted handle, blade, vane, strap or ribbon whose ends are fixed shapes: turn the end, keep the base, and the corners carry through.

## Parameters

| Name | Default | Range | Unit | Drives | Source |
| --- | --- | --- | --- | --- | --- |
| `coupon_l` | 68 | 50 to 90 | mm | Length, base to end, along Z | Study brief 8 |
| `base_w` | 48 | 36 to 60 | mm | Base width along X | Study brief 8 |
| `base_d` | 18 | 12 to 24 | mm | Base depth along Y | Study brief 8 |
| `base_r` | 4 | 2 to 6 | mm | Base corner radius (keep under `base_d`/2) | Proposed default |
| `end_w` | 36 | 24 to 48 | mm | End width before the twist | Study brief 8 |
| `end_d` | 12 | 8 to 18 | mm | End depth before the twist | Study brief 8 |
| `end_r` | 3 | 1.5 to 5 | mm | End corner radius (keep under `end_d`/2) | Proposed default |
| `cap_twist` | 10 | 0 to 30 | deg | End clocking, counterclockwise seen from the end (change test 10 to 20) | Study brief 8 |

The brief gives no corner radii; 4 and 3 mm are proposed.

## How it is built

`generate.py` writes `build.json`. Edit the generator, not the script.

1. **Base Section** on XY: bottom line, corner arc, right line, corner arc, top, arc, left, arc, every point an expression of `base_w`, `base_d`, `base_r`, centred on the origin. Arcs are three-point arcs through the 45° point, so each is tangent to its two lines.
2. **End Section** on XY at `coupon_l`: the same eight curves in the same order at `end_w`, `end_d`, `end_r`, every point turned by `cap_twist` as (x cos a - y sin a, x sin a + y cos a). Because the order and the start corner match, the loft pairs corner with corner.
3. **Mid Section** at `coupon_l`/2: the average width, depth and radius, turned by `cap_twist`/2.
4. **Coupon Loft** through the three, then the print face on the base.

The brief makes the middle section optional. It was measured both ways (`build(mid=False)` in `generate.py` gives the two-section version). Without it the loft is ruled, and twisting a ruled loft shrinks its middle: at 20° the section 34 mm up is 601.3 mm² instead of the straight taper's 619.5 mm² (-2.9%, -6.5% at 30°), and the twist there is 8.7° instead of 10°. With the clocked middle section the area there is 619.485 mm² at every angle and the twist is within 0.04° of even at 20°.

## Change test and geometry checks

`qa.py` rebuilds at `cap_twist` 0, 10, 20 and 30°, cuts 19 slabs 0.1 mm thick (at the base, every 4 mm from 2 to 66 mm, and at the end, so all but the ends lie between stations), and reads each slab's area and centre, and its orientation, width and depth from the second moments of its outline seen from +Z (`inspect.silhouette`, 500 rows). Results in `qa/results.json`.

| Check | Expected | Measured | Result |
| --- | --- | --- | --- |
| Base orientation and size, every angle | 0°, 48 x 18 | 0.000 to 0.004°, 47.95 to 47.99 x 18.00 (outline pixels) | Pass |
| Section centres, every slab, every angle | On the axis | 0.0000 mm off | Pass |
| Length | 68 | Box Z 0 to 68.000 | Pass |
| End clocking, 10 → 20° | 10°, 20° | 9.985°, 19.975° | Pass |
| Twist runs one way | Every step positive | 0.146 to 0.148°/mm at 10°, 0.292 to 0.299°/mm at 20°, 0.435 to 0.457°/mm at 30°; largest departure from an even twist 0.011°, 0.038°, 0.098° | Pass |
| No corner swap | Orientation continuous, end corners land on end corners | Orientation climbs smoothly to the end angle; width and depth along the turning axes fall steadily from 48 x 18 to 36 x 12 at every angle | Pass |
| No hourglass pinch | Area falls steadily, never under the straight taper | Area falls at every step at every angle (849.9 → 424.5 mm²); 619.485 mm² at 34 mm for 0, 10, 20 and 30° | Pass |
| Volume, 0° | 68 (636 - (4 - π) 37/3) = 42528.082 mm³ (by hand) | 42528.082 | Pass |
| Volume, 10 / 20 / 30° | Close to the untwisted value | 42526.75 / 42521.78 / 42510.33 mm³ (-0.04% at 30°) | Pass |

## Surface checks (separate from geometry)

- **Seams.** The side is 8 faces, one per section curve. `inspect.continuity` on every side seam at every angle: gap 0, normal angle 0.000° (tangent, G1). The curvature jump is 0.33 to 0.34 per mm, the expected step where a straight side meets a 3 to 4 mm corner arc, so these are intentional G1 seams, not creases. Base and end edges are sharp on purpose.
- **Curvature combs.** On the four broad faces, 5 iso curves each way: largest curvature 0.0003 per mm and no sign change. The broad faces are close to ruled in both directions, so the combs say little here; the slab checks above carry the verdict.
- **Zebra** (visual only), 20 stripes, `inspect.zebra` drawn through Mesa's llvmpipe software renderer, iso and right views at 10° and 20°, in [qa/](qa/). Stripes sweep across each broad face in smooth arcs with no kink at the middle section, and pass the corner faces without a break.

![zebra 10](qa/zebra-twist10-iso.png)
![zebra 20](qa/zebra-twist20-iso.png)

## Hardware and sources

None. The form is original to this entry.

## Check results

`python3 tools/check_entry.py --export library/twist-coupon`: **PASS** with SolidCraft 0.67.1 on 2026-12-21. Every parameter walked to its min, its max and back, with no failing feature, every sketch at 0 dof and the body closed. Four frozen checks: 10° (defaults), 20° and 30° (volumes from the reviewed build, Y extents of the turned end by hand), and 0° (volume by hand).

## Print test

Not printed. Print on the base (print face set). The sections shrink toward the end, but the corners swing round the axis as they rise: at 10° the body's box reaches 9.06 mm in Y, 0.06 mm past the base's half depth, so the corners lean very slightly outward low down. The overhang angle was not measured.

## Known limits

- Twists past 30° are untested. The middle section keeps the twist even, but a large twist on a long thin bar will need more clocked sections.
- Corner radii must stay under half the depth at each section, or a straight side shrinks to nothing and the sections stop matching.
- The parameter walk moves one parameter at a time; extreme combinations (a thin, wide end with a large twist) are not tested.
