# Oval-to-round collar

**Teaches:** widening an oval base without twisting the transition or moving the round top. Two centred, axis-aligned sections that start at the same angle, lofted once, give an untwisted skin whose every section is an ellipse that can be checked in closed form.

![preview](preview.png)

## What it is for

Use it for any oval-to-round transition: a duct adapter, a stand neck, a funnel foot, a lamp socket collar. Change `base_major` and only the base length and the flare move.

## Parameters

| Name | Default | Range | Unit | Drives | Source |
| --- | --- | --- | --- | --- | --- |
| `base_major` | 72 | 60 to 90 | mm | Oval length along X | Study brief 4 |
| `base_minor` | 43 | 30 to 55 | mm | Oval width along Y | Study brief 4 |
| `top_d` | 30 | 20 to 40 | mm | Round top diameter | Study brief 4 |
| `H` | 28 | 18 to 40 | mm | Height | Study brief 4 |

Keep `base_major` above `base_minor`, so X stays the major axis.

## How it is built

`generate.py` writes `build.json`. Edit the generator, not the script.

1. Parameters.
2. **Base Oval** on XY: an ellipse centred on the axis, its major end at (`base_major`/2, 0) and its minor radius `base_minor`/2. The centre and major end are expressions (`base_minor*0`), because a bare 0 leaves the ellipse's centre free and the sketch at 2 dof. With them it is at 0 dof.
3. **Top Circle** at height `H`: a circle of diameter `top_d` on the same axis.
4. **Collar Loft**: a solid loft through the two sections. Both curves start at +X, so the loft pairs the oval's major end with the circle's +X point and no connectors are needed. A middle section was not needed either.
5. Print face on the oval base.

## Hardware and sources

None.

## Check results

`python3 tools/check_entry.py --export library/oval-to-round-collar` passed with SolidCraft 0.67.1. Each parameter was walked to its min, its max and back with no feature error, 0 dof and a closed body.

From `python3 tools/shape_qa.py library/oval-to-round-collar --view front --view top --view left --slice z=…`:

| Check | Expected | Measured | Result |
| --- | --- | --- | --- |
| Volume, `base_major` 72 / 84 / 60 | π H [ab/3 + r(a+b)/6 + r²/3] = 41937.120 / 47039.067 / 36835.174 mm³ | Same to 7 digits | Pass |
| Section area at z = 1, 5, 10, 14, 19, 23, 27 mm, `base_major` 72 and 84 | π A B, with A and B the linearly blended semi-axes | Equal to 0.1 mm² everywhere. A twisted or pinched section would not match | Pass |
| Section half-widths at the same heights | A = a(1-t) + r t, B = b(1-t) + r t | X within 0.1 mm, Y within 0.03 mm (the 0.2 mm slab adds the difference) | Pass |
| Top circle and minor axis during the edit | Ø30, ±21.5 mm | Side (left) silhouette ±21.48 mm and height 27.98 mm identical at `base_major` 60, 72, 84, 90; the top face stays Ø30 by construction | Pass |
| Base length | 72, 84, 60, 90 mm | 71.99, 83.98, 59.97, 89.94 mm in the front silhouette | Pass |
| Silhouettes | One peak, no wrong-way bend | 1 peak and under 0.08 mm of bend (pixel noise) in front, side and top | Pass |

Surface QA is separate. Zebra images for 72 and 84 mm are in [qa/](qa/): the stripes run radially up the flank with no break, kink or reversal, which is the ruled surface between the two sections. The base and top edges are intended sharp creases (flat faces meet the skin there), so the stripes are not expected to continue across them. Curvature combs were not run.

## Print test

Not printed. The oval base is the print face and the flank needs no support at the default 28 mm height; check overhang before raising `base_major` far above `top_d`.

## Known limits

- Only the two end sections shape the transition, so the skin is ruled. A rounded or S-shaped neck needs a middle section or a guide curve.
- The base edge crease is sharp; a base round is not part of this study.
- A section area that matches the formula proves an ellipse of the right size, which is no twist for these two symmetric sections. It does not prove the pairing for sections that are not 180° symmetric.
