# Teardrop puck

**Teaches:** widening a tail without changing the shoulder station, the overall length or the height. The footprint is two circles and their outer tangent lines, so the outline is convex and a shoulder cannot gain an inflection.

![preview](preview.png)

## What it is for

Use it for any teardrop, pebble or tapered plan: a puck, a grip pad, a pointer, a mouse-pad-sized foot. Change `tail_width` and only the tail and the slope of the shoulders move.

## Parameters

| Name | Default | Range | Unit | Drives | Source |
| --- | --- | --- | --- | --- | --- |
| `L` | 100 | 80 to 130 | mm | Overall length | Study brief 2 |
| `W` | 55 | 40 to 70 | mm | Head diameter, which is the widest station | Study brief 2 |
| `tail_width` | 16 | 12 to 28 | mm | Tail diameter | Study brief 2 |
| `H` | 12 | 8 to 18 | mm | Height | Study brief 2 |
| `edge_r` | 2.5 | 0.5 to 4 | mm | Top edge round | Proposed default |

`D`, `sin_t` and `cos_t` are derived parameters (head-to-tail centre distance and the tangent lines' lean) and are not meant to be edited. Keep `edge_r` under `H` and under `tail_width / 2`.

The widest station is the head centre, 27.5 mm from the head's far point (0.275 L). It stays there because it depends only on `W`. The brief's sketch shows the widest point nearer 0.36 L; the nominal sizes win over sketch proportions, and a head circle keeps the outline convex.

## How it is built

`generate.py` writes `build.json`. Edit the generator, not the script.

1. Parameters, including the derived centre distance and lean angle.
2. **Footprint** sketch on XY: a head arc about the origin, a tail arc about (`D`, 0) and two tangent lines. Every point is an expression, so the sketch is at 0 dof and follows every parameter.
3. **Puck Body**: extrude by `H`.
4. **Top Edge Round**: one fillet of `edge_r` on the top edge, added only after the footprint reads cleanly. One pick takes the whole tangent chain.
5. Print face on the flat bottom.

## Hardware and sources

None.

## Check results

`python3 tools/check_entry.py --export library/teardrop-puck` passed with SolidCraft 0.67.1. Each parameter was walked to its min, its max and back with no feature error, 0 dof and a closed body.

Run from `python3 tools/shape_qa.py library/teardrop-puck --view top --view front --param tail_width="…"` and slab sections:

| Check | Expected | Measured | Result |
| --- | --- | --- | --- |
| Volume at defaults | 43878.023 mm³ (footprint area 3683.658 mm² × 12 mm minus the top round, by Pappus) | 43878.023 mm³ | Pass |
| Volume, `tail_width` 24 | 46263.326 mm³, same method | 46263.326 mm³ | Pass |
| Length, widest station, height, `tail_width` 16 and 24 | 100 mm, 55 mm wide at the head centre, 12 mm | Top silhouette -27.45 to 72.48 mm, peak 27.43 at the head centre for both, height 11.98 | Pass |
| Half-width at x = -20, 0, 15, 30, 45, 60, 68 mm, both tails | Tangent-line formula | Within 0.02 mm everywhere | Pass |
| Shoulder inflections | None (largest wrong-way bend of the top outline over a 2 mm span, in pixel noise) | 0.09 mm at both tails; a visible inflection would be several times that | Pass |

Surface QA is separate. Zebra images for both tails are in [qa/](qa/): the flat top is unbroken and the edge round runs unbroken round head, shoulders and tail. Curvature continuity at the arc-to-line joins is G1 only (tangent, with a curvature step); curvature combs were not run.

## Print test

Not printed. The flat bottom is the print face.

## Known limits

- The outline is the convex hull of two circles, so the shoulders are straight. A concave waist needs a spline outline and is not covered here.
- The tangent construction needs `L > W/2 + tail_width/2`. The ranges above keep it satisfied.
