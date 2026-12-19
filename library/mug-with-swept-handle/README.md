# Mug with swept handle

**Teaches:** a swept handle blended into a revolved body so the blend still rebuilds when the body's diameter changes. The body is revolved from a half-section (rounded foot, straight wall, full-round lip). The handle is an ellipse swept along a path in the mid-plane: a short straight run out of the wall, a spline loop, and a straight run back in, the runs tangent to the spline so the section starts square to the wall. The handle is joined to the body and both joints are filleted.

The trick that keeps the blend alive: the model is built with the handle's side of the wall at X = 0 and the body's axis at X = -R (the revolve's axis origin is an expression). The handle, its path and both blend edges never move when `dia` changes; only the far side of the body does. Each blend edge is picked at the top of its joint on the mid-plane, (0, 0, `z_up` + `hh`) and (0, 0, `z_lo` + `hh`), a point that lies exactly on the joint's edge at every diameter. A final move of +R puts the mug's axis on Z.

![preview](preview.png)

Status: `validated_cad` (builds, parameter walk and 12 frozen checks pass, the blend rebuilt at 33 diameter and radius settings, the body worked by hand at all 33). Not printed yet.

## Saved files

- `mug-with-swept-handle.json` and `build.json`: the native model and its build script.
- `generate.py` writes the script; `hand.py` works the body and contents by hand; `fit.py` runs the diameter test.
- One printed part, so there are no subassemblies. `Contents`, a hidden reference body, is the inside to the top of the wall.

## Parts

| Part | Body | Process | Notes |
| --- | --- | --- | --- |
| Mug | `Mug` | PETG, printed | 82 mm across, 96.75 mm tall, 3.5 mm wall, 6 mm base; the handle reaches 40.5 mm past the body |
| Contents | `Contents` | Reference, hidden | 391.4 ml at 82 mm, 276.0 ml at 70 mm, 539.2 ml at 95 mm (to the top of the wall) |

## Diameter test: the blend still rebuilds

`fit.py` set `dia` from 70 to 95 mm in 2.5 mm steps and `r_blend` to 2, 3 and 4 mm (33 settings). At each:

| Check | Result at all 33 settings |
| --- | --- |
| Failing features | None; one closed `Mug` body |
| Blend's own material (Mug less the Mug with `Blend` suppressed) | 50.4 mm³ (2 mm) to 221.4 mm³ (4 mm): the blend is there |
| Body alone (the handle's join suppressed too) | Matches its hand value exactly |
| What the handle adds | 8930 to 9099 mm³, the same within 0.1% at every diameter for a given blend radius |
| Handle's reach past the body | 40.5 mm |

## Parameters

| Name | Default | Range | Unit | Source |
| --- | --- | --- | --- | --- |
| `dia` | 82 | 70 to 95 | mm | Body outside diameter |
| `r_blend` | 3 | 2 to 4 | mm | Blend radius at both joints |

Fixed: height 95 mm, wall 3.5 mm, base 6 mm, foot round 4 mm, inside round 6 mm, joints at 27 and 77 mm, handle section 12 x 9 mm, loop reach 30 mm past 6 mm straight runs, path ends 2 mm into the wall.

## Print orientation

On its base. The handle's loop overhangs; print it with support under the loop, or tilt the mug (untested).

## Checks

`python3 tools/check_entry.py --export library/mug-with-swept-handle`: **PASS** with SolidCraft 0.67.1 on 2026-12-19. The build rebuilds, both parameters were walked to both ends of their ranges and back with no failing feature and every sketch at 0 dof, and 12 frozen checks pass: the mug and its contents at the defaults, at 70 and 95 mm, at blend 2 and 4 mm, and at 70 mm with a 4 mm blend.

- **Contents**, worked by hand: Pappus, a cylinder of the inside radius over H − base less the inside corner round (corner area r²(1 − π/4) at r(10 − 3π)/(12 − 3π) from the corner).
- **Mug**: a reviewed build (the swept handle and its blends), with a 0.1% tolerance. `fit.py` checks what can be worked: with the handle suppressed, the body (outside cylinder less the foot round, plus the lip's half-disc by Pappus, less the contents) matches by hand at all 33 settings.

| Part | At the defaults (mm³) | Box (mm) |
| --- | --- | --- |
| Mug | 119581.871 | x -41 to 81.5, y -41 to 41, z 0 to 96.75 |
| Body alone (fit.py) | 110583.038 | |
| Contents | 391434.694 | x and y -37.5 to 37.5, z 6 to 95 |

## Sources and assumptions

No hardware and no supplier dimensions. The section, path, sizes and blend were set for this entry and are original.

## Known limits

- Untested: whether the printed handle carries a full mug, heat, and food safety. The blends are checked for rebuilding and size in CAD only.
- The handle's ends are buried 2 mm in the 3.5 mm wall; with a much thinner wall they would reach the inside.
- The handle is fixed in size: changing the height or the handle's span needs the blend picks moved with it.
