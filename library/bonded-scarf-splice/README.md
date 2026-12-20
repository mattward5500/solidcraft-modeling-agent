# Bonded scarf splice

**Teaches:** a permanent splice for a printed shell too long for the bed, with the glue faces, the glue line and the registration each doing one job.
- The **scarf:** every wall's end is cut on a 1 in 4 slope through its 4 mm thickness, so each glue face is about four times the wall's section, and the outside shows one fine line. Section A keeps the inside of each wall and Section B the outside, so A's end slides into B like a tapered spigot. Both feather edges stop at a 0.6 mm land, because a print can't hold an edge that runs out to nothing.
- The **glue line:** Section A is held back from flush by `delta = glue_gap · √(k² + 1)` along X. That leaves a glue line exactly `glue_gap` (0.15 mm) thick on every sloped face, measured square to it, at any slope. It also leaves a 0.62 mm channel at the outer and inner steps, where squeezed-out glue collects (the glue relief).
- The **registration,** kept off the glue faces: two keys on Section A, on its floor and ceiling, ride on Section B's floor and ceiling (height), run between rails with 0.1 mm each side (width) and land on stop blocks (depth). The stops, not the glue, hold the glue line while it cures. The sloped faces never touch.

![preview](preview.png)

| Exploded | Cutaway on the centre line: Section A going in along +X, keys towards the stops |
| --- | --- |
| ![exploded](exploded-preview.png) | ![cutaway](cutaway.png) |

| Before: slope 1 in 4 | After: slope 1 in 6 |
| --- | --- |
| ![before](scarf-test/before.png) | ![after](scarf-test/after.png) |

Status: `validated_cad` (builds, parameter walk and 14 frozen checks pass, every volume and box worked by hand in hand.py, the glue line measured in 13 cases). **Not printed or glued: the fit log below is blank.**

## When to use it, and when not

**Use it** for a long shell that will never come apart: a light bar, a cable duct, a long instrument housing, a handle or a fairing printed in pieces. The scarf hides the seam and spreads the load over a long glue face.

**Don't use it** for anything you'll need to open: use [split-shell-seam-with-captive-screws](../split-shell-seam-with-captive-screws/) instead. Don't use it on walls under about 3 mm: the slope between the two lands gets too short to help. And don't use it with a glue whose data sheet wants a bond line far from 0.1 to 0.2 mm, such as thin CA, which wants parts touching: set `glue_gap` to the glue, or choose another glue.

## Assembly direction

Section A goes into Section B along +X, keys first, until the keys land on the stops. Apply glue to both sections' sloped faces first. To check the fit, slide it together dry: nothing should touch but the keys.

## Subassemblies

| Subassembly | Parts | Interface |
| --- | --- | --- |
| `section-a` | Section A, with its two keys | Its sloped wall ends and the keys go into Section B |
| `section-b` | Section B, with its four rails and two stop blocks | Takes Section A's slopes and keys |

Each section is one printed part. They are separate so each can be printed and checked on its own.

## Parts

| Part | Body | Process | Notes |
| --- | --- | --- | --- |
| Section A | `Section A` | PETG, printed | 60 x 40 mm box section, 4 mm walls, 100 mm to the outer seam line; its walls' ends slope over 11.2 mm to a 0.6 mm land inside; two 8 x 4 mm keys reach 10 mm past its tip |
| Section B | `Section B` | PETG, printed | The same section, 100 mm long; its walls' ends slope from a 0.6 mm land outside; two pairs of 3 mm rails and two stop blocks inside, behind the slope |

## Location and glue (kept separate)

| Direction | Located by | Glue line |
| --- | --- | --- |
| Height (Z) | The keys riding on Section B's floor and ceiling | 0.15 mm on the top and bottom slopes |
| Width (Y) | The keys between the rails, 0.1 mm each side | 0.15 mm on the side slopes; still 0.05 mm at least if the keys go to one side |
| Depth (X) | The keys' ends on the stop blocks | 0.62 mm channels at both steps |

## Scarf test: what moves and what stays

`k` 4 before, 6 after.

**Moves:** the sloped faces, which run 16.8 mm instead of 11.2 mm; the inner seam line, from 11.2 to 16.8 mm; Section A's tip and keys, and Section B's rails and stops, which follow it; and Section A's hold-back `delta`, from 0.62 to 0.91 mm. Section A gains 2109 mm³ and Section B loses 2000 mm³.

**Stays the same:** the shell's outside (60 x 40 mm, from −100 to +100 mm); the outer seam line at X = 0; both lands; the walls; the keys', rails' and stops' sections; and the glue line, 0.15 mm square to the slopes.

**Checked** (nothing unintended in any case):
- `inspect.measure` between Section A's and Section B's sloped faces, on the top wall and on a side wall: 0.15 mm at `k` 3, 4, 6 and 8, and 0.1 and 0.2 mm when `glue_gap` is set to them. Between a key and its rail: `key_c` (0.05, 0.1 and 0.15 mm).
- `inspect.interference` at every case above, and with Section A pulled back (`sep` 0.1, 0.5 and 1): no overlap.
- As a control, pushing Section A 0.1 mm past the stop makes the keys overlap the stops (6.4 mm³, at `k` 4 and 6), and nothing else. So the stops carry the push, and the slopes stay clear.

A CAD check isn't proof of fit; the print is, and a glued test piece is proof of the glue.

## Parameters

| Name | Default | Range | Unit | Source |
| --- | --- | --- | --- | --- |
| `k` | 4 | 3 to 8 | | Slope 1 in k; proposed |
| `glue_gap` | 0.15 | 0.1 to 0.2 | mm | 3M DP420's data sheet tests bond lines of 0.13 to 0.20 mm |
| `key_c` | 0.1 | 0.05 to 0.15 | mm | Proposed; keep at or under `glue_gap`; start from [fit-test-coupon](../fit-test-coupon/) |
| `sep` | 0 | 0 to 1 | | Section A pulled back along −X |

Derived: `S = k·(t − 2·land)` (the slope's length), `delta = glue_gap·√(k² + 1)` (Section A's hold-back), `xs = S − delta + 10 mm` (the stop face).

## Print orientation

- **Section A:** standing on its far end, scarf and keys up. Each wall's slope prints as a steep outside chamfer, and the keys stand straight.
- **Section B:** standing on its far end, scarf up. The slopes print as a steep inside chamfer, and the rails and stops grow off the walls.

Both slopes are 14 degrees off vertical at `k` 4, so neither needs support.

## Assembly order

1. Slide the sections together dry. The keys should reach the stops with no force, and the seam should show an even gap.
2. Clean both sloped faces with isopropyl alcohol, scuff them with fine abrasive and clean them again (DP420's preparation for plastics).
3. Mix a two-part epoxy such as DP420 and spread a thin coat on both sections' slopes. It has about 20 minutes of work life at 23 °C.
4. Push Section A in along +X until its keys land on the stops. Hold the two ends together with a strap or clamp along X while it cures. Wipe the outer channel flush.
5. Leave it to cure as the glue's data sheet says before loading it.

## Hardware

None: the splice is printed and glued. The glue is bought (see Sources).

## Print record and fit log

Recorded in `entry.json` under `print_record`. Fill in the printer, material and each result (slid, seated, snapped or cracked) after printing and gluing.

| Field | Value |
| --- | --- |
| Printer | not recorded yet |
| Material | PETG (proposed), 0.4 mm nozzle, 0.2 mm layers |
| Section A orientation | Standing on its far end, scarf up |
| Section B orientation | Standing on its far end, scarf up |
| Glue | not recorded yet (DP420 or similar proposed) |

| Variant | Result |
| --- | --- |
| Dry fit, `key_c` 0.05 | untested, awaiting print |
| Dry fit, `key_c` 0.1 (default) | untested, awaiting print |
| Dry fit, `key_c` 0.15 | untested, awaiting print |
| Keys reach the stops before the slopes touch | untested, awaiting print |
| Glue line even all round (outer seam) | untested, awaiting print |
| Glued, `k` 4: bent by hand to failure | untested, awaiting print |
| Glued, `k` 6: bent by hand to failure | untested, awaiting print |

## Checks

`python3 tools/check_entry.py --export library/bonded-scarf-splice` passes with SolidCraft 0.67.1. It rebuilds the model, walks every parameter to both ends of its range and back, and runs 14 frozen checks: both sections at the defaults, at `k` 3, 6 and 8, at `glue_gap` 0.1 and 0.2, at `key_c` 0.15 and pulled apart.

| Part | Volume (mm³) | Box at the defaults (mm) |
| --- | --- | --- |
| Section A | 79713.697 (81822.772 at `k` 6) | x −100 to 20.582, y −30 to 30, z 0 to 40 |
| Section B | 70419.444 (68419.5 at `k` 6) | x 0 to 100, y −30 to 30, z 0 to 40 |

The slope's volume is the integral of the shrinking rectangle, `(a0 − 2s/k)(b0 − 2s/k)`, over its length; hand.py works out every frozen check.

## Saved files

- `bonded-scarf-splice.json` and `build.json`: the native model and its build script, made by `generate.py`.
- `bonded-scarf-splice.3mf`: print-ready, made by `check_entry --export` and shipped in the release zip.
- `exploded-build.json`: Section A pulled 60 mm back.
- `cutaway-build.json`: Section A half out, with an arrow along its assembly direction. The picture is `solidcraft-cli snapshot cutaway-build.json --view front --section '{"plane":{"origin":[0,0,0],"normal":[0,-1,0]}}'`, cut on the centre line.
- `subassemblies/`: `section-a` and `section-b` as build scripts, each with the full parameter set.
- `scarf-test/`: before (`k` 4) and after (`k` 6), each ending with `inspect.interference`.

## Sources

- [Prusa Knowledge Base, Modeling with 3D printing in mind](https://help.prusa3d.com/article/modeling-with-3d-printing-in-mind_164135): there's no universal clearance, so make test prints before calling a fit final. Start movable parts at 0.3 mm or more.
- [3M Scotch-Weld Epoxy Adhesive DP420 technical data sheet](https://multimedia.3m.com/mws/media/1235389O/dp420-technical-data-sheet.pdf): overlap shear tests use bond lines of 0.005 to 0.008 in (0.13 to 0.20 mm); 20 minutes of work life at 23 °C; plastics prepared with an isopropyl alcohol wipe, or alcohol, abrading and alcohol again. It names no recommended bond line, so 0.15 mm is taken from its test range.
- **Assumed:** the 0.6 mm land (one and a half 0.4 mm extrusion widths); the shell's size and wall; that a gap-filling two-part epoxy is used.

## Known limits

- The glue faces' strength depends on the glue, the plastic and the print's layers. This entry checks geometry only: glue a test piece and break it.
- The keys and rails stand inside the shell and take 4 mm of its height at the splice.
- The outer channel shows as a fine line at the seam once filled; sand and paint over it for an unbroken surface.
- The splice is for a straight box section. A curved or tapered shell needs the same slope built along its own surface.
- Not printed or glued.
