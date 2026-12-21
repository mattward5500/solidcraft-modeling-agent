# Soft dial

**Teaches:** raising a domed top while the base diameter and the maximum diameter stay fixed. The crown is in the revolved profile (a tangent corner arc running into one convex Bezier shoulder), not in a large edge fillet, so the shoulder cannot pinch.

![preview](preview.png)

## What it is for

Use it for any knob, cap, button or dome that must keep a registration base: a volume dial, a lid cap, a foot. Change `crown_height` and only the shoulder and crown move.

## Parameters

| Name | Default | Range | Unit | Drives | Source |
| --- | --- | --- | --- | --- | --- |
| `base_d` | 48 | 36 to 52 | mm | Flat base registration diameter | Study brief 3 |
| `max_od` | 56 | 52 to 70 | mm | Maximum diameter, reached at the top of the base corner | Study brief 3 |
| `crown_height` | 19 | 14 to 26 | mm | Overall height | Study brief 3 |
| `crown_flat` | 8 | 3 to 14 | mm | Radius where the dome meets the horizontal at the centre | Proposed default |
| `shoulder_pull` | 0.5 | 0.3 to 0.8 | — | How far the shoulder rises before turning in | Proposed default |

`rc` = (`max_od` - `base_d`) / 2 is the base corner radius (4 mm at the defaults) and is derived. Keep `max_od` above `base_d`.

## How it is built

`generate.py` writes `build.json`. Edit the generator, not the script.

1. Parameters.
2. **Dial Profile** on the YZ plane, with every point an expression, at 0 dof: the base line, a quarter arc of radius `rc` that is tangent to the base and to the vertical at `max_od`, one cubic control-point spline, and the axis line.
3. The spline's four control points are (`max_od`/2, `rc`), (`max_od`/2, `rc` + `shoulder_pull` × (`crown_height` - `rc`)), (`crown_flat`, `crown_height`) and (0, `crown_height`). The first segment is vertical and the last horizontal, so the profile is tangent-continuous at the arc and at the crown, and the control polygon turns one way, so the shoulder has no inflection.
4. **Dial Revolve** 360 degrees about Z, then the print face on the flat base.

## Hardware and sources

None.

## Check results

`python3 tools/check_entry.py --export library/soft-dial` passed with SolidCraft 0.67.1. Each parameter was walked to its min, its max and back with no feature error, 0 dof and a closed body.

From `python3 tools/shape_qa.py library/soft-dial --view front --view top --slice z=… --param crown_height="…"`:

| Check | Expected | Measured | Result |
| --- | --- | --- | --- |
| Volume, `crown_height` 19 / 23 / 14 | 30630.065 / 36326.820 / 23509.122 mm³ (π ∫ r(z)² dz, integrated by hand) | Same to 8 digits | Pass |
| Height | 19, 23, 14, 26 mm | 18.99, 22.99, 13.99, 25.98 | Pass |
| Maximum diameter, all four heights | 56 mm | 55.9 to 56.1 (silhouette pixels) | Pass |
| Base diameter | 48 mm | The base line is 24 mm in the sketch at 0 dof; the slab at z = 0.1 mm measures r = 25.09 against 25.09 predicted from the corner arc | Pass |
| Radius at z = 2, 4.5, 8, 12, 16, near the crown, `crown_height` 19 and 23 | Corner-arc and Bezier formulas | Within 0.2 mm (the 0.1 mm slab adds up to 0.1 mm) | Pass |
| Shoulder pinch (largest wrong-way bend of the front silhouette over a 2 mm span) | None | -0.02 to +0.03 mm at the four heights, which is pixel noise | Pass |
| Single crown | 1 silhouette peak | 1 at all four heights | Pass |

Surface QA is separate. Zebra images for 19 and 23 mm are in [qa/](qa/): the stripes close smoothly round the crown, run down the shoulder without a break and bend into the corner arc. The straight line down the middle of the iso view is the revolve seam. Curvature combs were not run, and the axis section was checked by slab, not by a section screenshot.

## Print test

Not printed. The flat base is the print face.

## Known limits

- At `crown_height` 26 with `crown_flat` 8 the crown reads slightly tented; raise `crown_flat` for a rounder top.
- The corner arc is as large as the gap between `max_od` and `base_d`. A larger gap gives a bigger base round; a gap of 0 removes it, and the spline then starts straight above the base.
