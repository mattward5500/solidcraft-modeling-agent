# Crown wedge

**Teaches:** moving one broad crest along a lofted body without creating a second hump. The side profile and plan outline are drawn first as functions of named controls, then every arch section takes its crown and width from them.

![preview](preview.png)

## What it is for

Use it for any hump or crown: a mouse palm, a handheld grip, a sculpted lid. Change `crest_x` and the crest slides while the base outline, the end heights and the peak height stay put.

## Parameters

| Name | Default | Range | Unit | Drives | Source |
| --- | --- | --- | --- | --- | --- |
| `L` | 120 | 90 to 150 | mm | Overall length | Study brief 1 |
| `W` | 56 | 40 to 80 | mm | Base outline width | Study brief 1 |
| `crest_h` | 24 | 16 to 32 | mm | Crest height | Study brief 1 |
| `end_h` | 8 | 4 to 12 | mm | Profile height at both ends | Study brief 1 |
| `crest_x` | 55.2 | 50.4 to 64.8 | mm | Crest position from the tail (0.42 L to 0.54 L at L = 120) | Study brief 1 |
| `rise` | 0.12 | 0 to 0.5 | — | Profile slope at the tail end | Proposed default |
| `fall` | 0.35 | 0 to 0.6 | — | Profile slope at the nose end | Proposed default |
| `arch_n` | 2.4 | 2 to 3.5 | — | Arch squareness (2 is an ellipse) | Proposed default |
| `plan_n` | 2.8 | 2 to 4 | — | Plan outline squareness (2 is an ellipse) | Proposed default |
| `tip_w` | 0.5 | 0.3 to 1 | mm | Half-width of the pinpoint section closing each end | Proposed default |

Keep `rise * crest_x` and `fall * (L - crest_x)` at or under 3 * (`crest_h` - `end_h`). Inside that limit each side of the profile is monotone, so there is exactly one crest. The sketch proportions in `Organic-Shape-Studies/` are intent only; the nominal sizes above win.

## How it is built

`generate.py` writes `build.json`. Edit the generator, not the script.

1. **Side profile `z(x)`.** Two cubic Hermite pieces, one each side of `crest_x`, with zero slope at the crest. Each piece is monotone, so a second hump cannot appear.
2. **Plan outline `h(x)`.** A superellipse half-width, `W/2 * (1 - |s|^plan_n)^(1/plan_n)`, fixed by `L` and `W` and independent of the crest.
3. **Stations.** 25 YZ sketches, close together near the ends where the plan curves fastest and about 8 mm apart in the middle. Each station has a derived crown `z_i` and half-width `h_i` parameter. The end sections are pinpoints of half-width `tip_w`, so both ends close and no flat cut is left.
4. **Sections.** Each is one fit-point spline through nine points of a superellipse arch of exponent `arch_n`, closed by a base line, fixed at 0 dof.
5. **Wedge Loft** through the 25 sections, then the print face is set on the base.

The brief proposed three arch sections. Three cannot hold the plan outline round at both ends, so the study uses a section per station. The count does not change the method.

## Hardware and sources

None.

## Check results

`python3 tools/check_entry.py --export library/crown-wedge` passed with SolidCraft 0.67.1. Each parameter was walked to its min, its max and back to the default with no feature error, 0 dof on every sketch and a closed body.

Geometry and rebuild checks, from `python3 tools/shape_qa.py library/crown-wedge --view front --view top --param crest_x="…"`:

| Check | Expected | Measured | Result |
| --- | --- | --- | --- |
| Side silhouette peaks, `crest_x` 50.4, 55.2 and 64.8 mm | 1 | 1 at every value | Pass |
| Peak height, same three values | 24 mm | 24.0 mm (23.96 to 24.04) | Pass |
| Top silhouette, same three values | ±28 mm wide, 120 mm long, unchanged | identical (27.95 mm, one peak) | Pass |
| Crest centre travel, `crest_x` 50.4 to 64.8 | +14.4 mm | +12.7 mm. The 0.1 mm plateau centre lags the commanded crest on the steeper tail side | Pass, one crest, moves the right way |
| Slices between stations (x = -50, -37, -20, -5, 10, 25, 38, 50 mm), three `crest_x` values | crown from the `z(x)` formula | within 0.06 mm everywhere | Pass |
| Same slices, half-width | `h(x)` | within 0.1 mm, 0.3 mm in the 20 mm nearest each tip | Pass |
| Flat 8 mm crown, elliptic arches and plan | 33161.871 mm³ | 33017 mm³ (-0.4%) | Pass |

Surface QA is separate. Zebra at 16 stripes, in iso and front views, for `crest_x` at 0.42, 0.46 and 0.54 L is in [qa/](qa/). The stripes flow across the crest and along both flanks. The only disturbance is a tight swirl in the last 1 mm of each pinpoint end, where the cap is under 1.1 mm wide. No second crest, ripple or pinch shows between the stations. Curvature combs were not run.

## Print test

Not printed. The base is the print face and the body needs no support.

## Known limits

- The pinpoint ends leave a cap of 1.0 mm (twice `tip_w`) that is 8 mm tall at the defaults. It is not filleted.
- Crest position is tracked by the loft between stations, so the crest centre can differ from `crest_x` by about 2 mm.
- Combining a high `rise` or `fall` with a low `crest_h` breaks the slope limit above and brings back an overshoot hump. The walk moves one parameter at a time.
