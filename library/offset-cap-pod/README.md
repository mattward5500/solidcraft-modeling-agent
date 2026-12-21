# Offset-cap pod

**Teaches:** shifting the top of a lofted body sideways without denting the flanks or moving the base. Three section ellipses: a fixed base, a flat cap shifted along the short axis without turning, and one mid-height ellipse placed along the straight path from base to cap by a single `fullness` control. The flanks stay convex and lean in at every offset tested, and the side is one smooth face with no seams.

![preview](preview.png)

Status: `validated_cad` (builds, parameter walk and 6 frozen checks pass; the change test passes at 7 settings). Not printed.

## What it is for

Shape study 7 of the eight in `Organic-Shape-Studies/` (sketches and brief are modeling references, not CAD-validated; the nominal sizes below win over sketch proportions). Use it for any cap, boss, button top or knob that sits off-centre on a wider foot. Change `cap_offset_y` and the cap slides along +Y while the base, the height and the cap's size and orientation stay put.

## Parameters

| Name | Default | Range | Unit | Drives | Source |
| --- | --- | --- | --- | --- | --- |
| `base_l` | 80 | 60 to 100 | mm | Base ellipse length along X | Study brief 7 |
| `base_w` | 52 | 40 to 64 | mm | Base ellipse width along Y, the short axis | Study brief 7 |
| `top_l` | 48 | 30 to 60 | mm | Cap ellipse length along X | Study brief 7 |
| `top_w` | 28 | 16 to 36 | mm | Cap ellipse width along Y | Study brief 7 |
| `pod_h` | 24 | 16 to 32 | mm | Base to cap height | Study brief 7 |
| `cap_offset_y` | 4 | 0 to 10 | mm | Cap shift along +Y, no rotation (change test 4 to 8) | Study brief 7 |
| `fullness` | 0.8 | 0 to 1 | — | 0 straight flanks; 1 an upright foot rolling over into the cap | Proposed default |

Derived: `mid_t` = 0.5 - 0.25 `fullness`, how far the mid-height section has moved from the base section toward the cap section. Keep `cap_offset_y` at least 2 mm under (`base_w` - `top_w`)/2 (12 mm at the defaults): past that the +Y flank has nowhere to lean in.

## How it is built

`generate.py` writes `build.json`. Edit the generator, not the script.

1. **Base Section** on XY: an ellipse `base_l` x `base_w` on the origin, drawn with `axes` off so it is one closed curve.
2. **Cap Section** on XY at `pod_h`: an ellipse `top_l` x `top_w`, centre (0, `cap_offset_y`), major axis along X. The cap is only moved, never turned.
3. **Mid Section** on XY at `pod_h`/2: the ellipse found by moving every size and the centre `mid_t` of the way from the base ellipse to the cap ellipse. At `mid_t` 0.5 the loft is ruled (straight flanks). At 0.25 the profile through base, mid and cap leaves the base vertically. Between, the flanks are convex.
4. **Pod Loft** through the three sections, then the print face on the base. The cap and base stay flat and parallel because they are the loft's end sections.

The brief allows one intermediate section only if needed. It was needed: a two-section loft is either ruled (straight flanks, no pod) or, with `continuity` g1 at the base, splits the side into four faces joined by a 1.5° to 2.3° crease (measured with `inspect.continuity`). With three single-curve ellipses the side is one face.

## Change test and geometry checks

`qa.py` rebuilds at each setting, cuts 26 slabs 0.05 mm thick (at the base, every millimetre from 0.5 to 23.5 mm, and at the cap: all of them between the three loft stations except the ends), and reads each flank's extent (+X, -X, +Y, -Y) from each slab. Results in `qa/results.json`.

| Check | Expected | Measured | Result |
| --- | --- | --- | --- |
| Base, `cap_offset_y` 0, 4, 8, 10 and `fullness` 0, 1 | 80 x 52 at Z 0, centred | ±40.000, ±26.000 every time | Pass |
| Height and cap face | Flat at 24, parallel to base | Body box top 24.000 every time; the cap is the planar end section | Pass |
| Cap centre at `cap_offset_y` 4 → 8 | Y +4 → +8, X 0 | Top slab Y -10.07 to 18.04 → -6.09 to 22.02 (centres 3.98 and 7.96; the slab sits 0.05 mm under the cap, where the flank is still a hair wider), X ±24.07 | Pass |
| Overhang: does any flank lean outward going up? | No | Largest step outward between slabs: -0.0149 mm (+Y at offset 10), so every flank leans in at every height, every setting | Pass |
| Dents: second difference of each flank's extent, 1 mm slabs | ≤ 0 (convex) | -0.0028 to -0.29 mm everywhere for `fullness` > 0; exactly 0 at `fullness` 0 (ruled) | Pass |
| Change test, `cap_offset_y` 4 → 8 | Base and height fixed, no dent, no reversal | +Y flank 26.00 → 22.02 at the top, still convex (largest second difference -0.0058); -Y flank 26.00 → 6.09, convex | Pass |
| Volume, `fullness` 0 | 24π·656 = 49461.235 mm³ (ruled, by hand) | 49461.235 at offsets 4 and 8 | Pass |
| Volume, `cap_offset_y` 0 / 4 / 8 / 10 | Nearly constant (shear) | 56872.45 / 56875.57 / 56885.68 / 56893.94 mm³ | Pass |

## Surface checks (separate from geometry)

- **Seams.** The body has 3 faces: base, cap and one side face. Its only side edge is the side face's own closing seam, which `inspect.continuity` does not measure because it is not a join between two faces. Base and cap edges are sharp on purpose.
- **Curvature combs.** `inspect.curvature_comb` on the four flanks, 5 iso curves each way, 60 teeth: 0 sign changes along any comb at every setting (teeth under 0.0001 per mm ignored, which only matters at `fullness` 0 where the generators are straight). Largest curvature 0.060 to 0.087 per mm, at the cap end of the ±X flanks.
- **Zebra** (visual only), 20 stripes, `inspect.zebra` drawn through Mesa's llvmpipe software renderer, iso and front views at `cap_offset_y` 4 and 8, in [qa/](qa/). Stripes run as smooth bands round both flanks with no kink, pinch or ripple, and straight across the side face's closing seam.

![zebra offset 4](qa/zebra-offset4-iso.png)
![zebra offset 8](qa/zebra-offset8-iso.png)

## Hardware and sources

None. The form is original to this entry.

## Check results

`python3 tools/check_entry.py --export library/offset-cap-pod`: **PASS** with SolidCraft 0.67.1 on 2026-12-21. Every parameter walked to its min, its max and back, with no failing feature, every sketch at 0 dof and the body closed. Six frozen checks: the defaults, `cap_offset_y` 0 and 8, `fullness` 1 (reviewed build), and `fullness` 0 at offsets 4 and 8 (by hand).

## Print test

Not printed. Print on the base (print face set). Every flank leans in going up at every tested setting, so it needs no support.

## Known limits

- `cap_offset_y` past (`base_w` - `top_w`)/2 - 2 mm is outside the tested range; there the +Y flank stands vertical and then overhangs.
- The parameter walk moves one parameter at a time. Narrow bases with wide caps and a large offset together are not tested.
- Curvature continuity is not measured across the closing seam (see Surface checks); the zebra pictures show no break there.
