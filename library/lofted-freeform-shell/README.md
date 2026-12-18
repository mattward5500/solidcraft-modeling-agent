# Lofted freeform shell

**Teaches:** rebuilding a freeform silhouette from parameter-driven section sketches and a loft. Width, depth, height, bulge and lean all reshape the form instead of just scaling it, and the shell gives a printable wall.

![preview](preview.png)

## What it is for

Use it as the starting point for any organic product body: a speaker, lamp, vase, handheld or soap-bar enclosure. When a user gives you a freeform or sculpted reference, measure its sections at a few heights and set the section widths, depth ratio, heights and lean to match. Then compare the rebuilt shell against the reference and report the deviation.

## Parameters

| Name | Default | Range | Unit | Drives | Source |
| --- | --- | --- | --- | --- | --- |
| `height` | 120 | 80 to 180 | mm | Overall height | Proposed default |
| `base_w` | 70 | 50 to 100 | mm | Foot section width | Proposed default |
| `belly_w` | 90 | 60 to 120 | mm | Widest section width | Proposed default |
| `shoulder_w` | 80 | 50 to 110 | mm | Shoulder section width | Proposed default |
| `top_w` | 50 | 30 to 80 | mm | Top opening width | Proposed default |
| `depth_ratio` | 0.75 | 0.55 to 0.95 | — | Depth of every section as a share of its width | Proposed default |
| `belly_frac` | 0.35 | 0.2 to 0.45 | — | Belly height as a share of `height` | Proposed default |
| `shoulder_frac` | 0.75 | 0.6 to 0.85 | — | Shoulder height as a share of `height` | Proposed default |
| `lean` | 6 | 0 to 15 | mm | Top offset along +Y; the belly and shoulder lean in proportion | Proposed default |
| `foot_shift` | 0 | -10 to 10 | mm | Foot offset along Y | Proposed default |
| `wall` | 2.4 | 1.6 to 4 | mm | Shell wall | Proposed default |

Unitless parameters are created with `unit: "none"`. Without it, SolidCraft reads `0.75` as a length and refuses `w/2*depth_ratio` as an area.

## How it is built

`generate.py` writes `build.json`. Edit the generator, not the script.

1. Create the parameters.
2. Make four section sketches on XY planes: the foot at 0, then the belly at `height*belly_frac`, the shoulder at `height*shoulder_frac` and the top at `height`. Each holds one `sketch.ellipse`. Its centre is `[0, y]`, the end of its major axis is `[w/2, y]`, and its `minor_radius` is `w/2*depth_ratio`. All three are expressions, so each sketch is at 0 dof. The foot uses `foot_shift` for y, because a bare 0 would leave its centre free.
3. **Body Loft**: `solid.loft` through the four sections, in order.
4. **Shell Wall**: `solid.shell` removes the top face and keeps an inside wall of `wall`. The foot stays closed.
5. Set the print face on the foot.

## Hardware and sources

None.

## Check results

`python3 tools/check_entry.py --export library/lofted-freeform-shell` passed with SolidCraft 0.67.1 on 2026-12-18. The walk took every parameter to its min, its max and back to default. It found no feature errors, 0 dof on every sketch, and a closed body at every step.

| Check | Expected | Result |
| --- | --- | --- |
| Shell at defaults | 69926.249 mm³, z 0..120 (from the reviewed build) | Pass |
| All widths 70 mm, no lean | 59385.956 mm³, ±35 x ±26.25 x 0..120. This is hand-computed as an elliptic cylinder minus its inward offset (Steiner formula). | Pass |

## Print test

Not printed yet. Print it standing on its foot. The top rim needs no support.

## Known limits

- A loft through four sections bulges slightly past the widest section: 0.44 mm in X at the defaults. Measure the result, not the sketches.
- Because every section is an ellipse with the same depth ratio, flats, creases and sharp shoulders need other section shapes, or rails.
- Combining a very narrow top with a thick wall can make the shell fail. The walk only moves one parameter at a time.
