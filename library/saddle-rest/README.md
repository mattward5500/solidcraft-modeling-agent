# Saddle rest

**Teaches:** deepening a lofted saddle without moving its ends, footprint or base. The three loft sections are one outline (flat base, upright sides, a soft arch) lowered by `saddle_depth` at the middle, so every point of the loft runs along one parabola from end to end. Connectors pin the arch at matching fractions on every section; without them the loft passes every station exactly but sags between them.

![preview](preview.png)

Status: `validated_cad` (builds, parameter walk and 7 frozen checks pass; the change test passes at 12 settings). Not printed.

## What it is for

Shape study 6 of the eight in `Organic-Shape-Studies/` (sketches and brief are modeling references, not CAD-validated; the nominal sizes below win over sketch proportions). Use it for any cradle, wrist or pen rest, phone or tool cradle, or any part whose top dips along its length while it arches across. Change `saddle_depth` and the middle sinks; the end sections, the footprint and the flat base stay put.

## Parameters

| Name | Default | Range | Unit | Drives | Source |
| --- | --- | --- | --- | --- | --- |
| `len` | 100 | 80 to 120 | mm | Footprint length, end face to end face | Study brief 6 |
| `wid` | 44 | 36 to 56 | mm | Footprint width | Study brief 6 |
| `end_h` | 22 | 18 to 28 | mm | Crown height at both ends | Proposed default |
| `arch_rise` | 8 | 4 to 12 | mm | Arch across the width: crown above shoulders, the same at every section | Proposed default |
| `saddle_depth` | 4 | 2 to 8 | mm | How far the middle section sits below the ends (change test 4 to 7) | Study brief 6 |

Derived: `shoulder_h` = `end_h` − `arch_rise` (shoulder height at the ends) and `waist_h` = `shoulder_h` − `saddle_depth` (at the middle). Keep `waist_h` at 4 mm or more; the parameter walk reaches 6 mm at worst.

The brief gives the footprint and the change test. The end height and the arch height are proposed defaults: the brief's sketch wasn't reachable from the build machine, so they were chosen to read as "high ends, shallow waist, soft arch".

## How it is built

`generate.py` writes `build.json`. Edit the generator, not the script.

1. Parameters.
2. **End Section A**, **Waist Section** and **End Section B** on YZ planes at X = −`len`/2, 0 and +`len`/2, each drawn in the same order: base line `l1`, side `l2` up to the shoulder, arch `s1`, side `l3` back down. The arch is one degree-4 Bezier (control-point spline, clamped knots) with control points (`wid`/2, shoulder), (`wid`/2, shoulder + 8/7 `arch_rise`), (0, same), (−`wid`/2, same), (−`wid`/2, shoulder). Its first and last legs are upright, so it leaves both sides tangent, and its crown is exactly 7/8 × 8/7 = 1 `arch_rise` above the shoulders. The waist section is the end section lowered by `saddle_depth`; nothing else changes.
3. **Saddle Loft** through the three sections, with three connectors pinning the arch at 0.25, 0.5 and 0.75 of its own parameter on every section, then the print face on the base. The base, both sides and both ends stay flat because their edges lie in one plane on every section.

Why the connectors: without them, the loft passed through every station exactly but, between stations, the arch's flanks sat up to 0.074 mm below the lowered end section at `saddle_depth` 7 (and the volume was 0.115 % low), while the crown stood 0.011 mm high: the loft was pairing points along the arch unevenly. Pinning the arch at matching fractions removes it (table below).

Hand values (`hand.py`): with three sections at equal spacing paired point for point, each point follows the parabola through its three places, so the drop at X is `saddle_depth` × (1 − (2X/`len`)²), with one low point at the middle and no other turning point. The arch's area is (40/49) `wid` `arch_rise` (Bernstein polynomials; `hand.py` checks it numerically).

## Change test and geometry checks

`qa.py` rebuilds at each setting (both ends of every range and the change test, 4 → 7), cuts 0.1 mm slabs across X at the three stations and at seven places between them, reads the front silhouette's top line, follows both shoulder edges and ten iso curves on the arch with curvature combs, and measures every seam and the volume. Results in [qa/results.json](qa/results.json).

| Check | Expected | Measured | Result |
| --- | --- | --- | --- |
| End sections, `saddle_depth` 4 → 7 | Fixed: crown 22, area 903.347 mm² (by hand) | Box top 22.000 both times; end slabs 902.73 mm² at 0.05 mm inside the end, where the hand value is 902.731 | Pass |
| Footprint and base, every setting | `len` × `wid` box, base flat at Z 0 | Box X ±50, Y ±22 (±40/±60, ±18/±28 at the range ends) every time; every slab's base at 0.000 and its width ±`wid`/2 | Pass |
| Middle section, 4 → 7 | Crown 18 → 15, area 727.347 → 595.347 mm² | 18.000 → 15.000, 727.35 → 595.35 mm² | Pass |
| Sections between stations, 4 → 7 | Crown and area on the parabola (hand.py) | Crown within +0.008 → +0.011 mm, area within −0.027 → −0.077 mm² (−0.01 %), at X −40, −30, −20, −10, 12.5, 25, 37.5 | Pass |
| Extra peaks along the top, every setting | None: one low point at the middle | Front silhouette top line: no interior peak, one dip at X 0.1, 17.98 → 14.97 mm | Pass |
| Shoulder lines, every setting | On the parabola, no reversal | Comb feet on both shoulder edges 0.0000 mm off the parabola; 0 curvature sign changes | Pass |
| Arch iso curves, every setting | No reversal along or across | 5 iso curves along the length and 5 across, 0 sign changes on all of them at all 12 settings | Pass |
| Volume, all 12 settings | `len` × end area − `wid` × (2/3) `saddle_depth` × `len` (hand.py) | 0.0004 % to 0.0086 % under (78599.932 against 78601.361 at the defaults, 69796.961 against 69801.361 at 7) | Pass |

## Surface checks (separate from geometry)

- **Seams.** `inspect.continuity` finds 12 edges. The base and end edges (10) are sharp on purpose. The two shoulder lines, where an upright side meets the arch, are tangent (G1, 0.000° between normals) with a curvature step of 0.206 per mm at depth 4 and 0.229 at depth 7: the flat side has no curvature and the arch does, so a step is expected there. A curvature-continuous shoulder would need a different arch end, not a station.
- **Curvature combs.** No sign change on any comb at any setting (see table). Along the length the arch's iso curves bend at most 0.0056 per mm (depth 7); across, 0.22 to 0.23 per mm near the shoulders.
- **Smallest surface radius.** 4.29 mm at the defaults, 4.10 at depth 7 (`inspect.minimum_radius`).
- **Zebra** (visual only), 16 stripes, `inspect.zebra` drawn through Mesa's llvmpipe software renderer, top and iso views at `saddle_depth` 4 and 7, in [qa/](qa/). The stripes run as smooth bands over the arch at both depths, bending once into the dip with no kink or ripple; they bunch and turn at the shoulder lines, where the curvature steps as described above. Front views without stripes are in [qa/front-depth4.png](qa/front-depth4.png) and [qa/front-depth7.png](qa/front-depth7.png).

![zebra depth 4](qa/zebra-depth4-iso.png)
![zebra depth 7](qa/zebra-depth7-iso.png)

## Hardware and sources

None. The form is original to this entry.

## Check results

`python3 tools/check_entry.py --export library/saddle-rest`: **PASS** with SolidCraft 0.67.1 on 2026-12-21. Every parameter walked to its min, its max and back, with no failing feature, every sketch at 0 dof and the body closed. Seven frozen checks, all by hand within the 0.02 % tolerance: the defaults, `saddle_depth` 7 and 2, `len` 120, `wid` 56, `end_h` 18 and `arch_rise` 12.

## Print test

Not printed. Print on the base (print face set). Every face points up or sideways (the sides are upright and the arch leans in above them), so it needs no support.

## Known limits

- The end faces are flat, cut square at the ends of the fixed footprint, as the brief's three-section loft gives. A rest whose ends roll over needs closing sections (see `docs/organic-shells.md`).
- The shoulders are tangent with a curvature step (see Surface checks).
- The parameter walk moves one parameter at a time. Combinations such as `end_h` 18 with `arch_rise` 12 and `saddle_depth` 8 leave no side wall and are not tested.
