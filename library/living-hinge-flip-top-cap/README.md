# Living-hinge flip-top cap

**Teaches:** laying out a living hinge so the part prints flat and folds true. The base stands upright and the lid lies upside down beside it, both on the bed, with their mating faces in the hinge's plane. For that, the lid is as tall as the base is to its seat. The web's length comes from its thickness: π x thickness / 2 for a 180° fold with no inner radius. So the web keeps its volume when it folds into a half-disc, and the lid's rim lands exactly on the base's seat. Also shows:
- drawing both halves closed and turning the lid 180° about the fold axis to lay it open, so open and closed come from one set of features;
- an over-centre snap bead: the lid's bead rides over the crest of the collar's bead and sits under it, their facing flanks on one line so the shut lid has no play.

**Hinge fatigue is untested.** CAD shows the hinge only flat and folded.

![preview](preview.png)

![exploded](exploded-preview.png)

| Open, as printed | Closed |
| --- | --- |
| ![open](poses/open.png) | ![closed](poses/closed.png) |

Sections through the hinge. Status: `validated_cad` (builds, parameter walk and 20 frozen checks pass, every volume and box worked by hand, the open and closed poses checked at five size settings across the hinge thickness range). Not printed yet.

## Saved files

- `living-hinge-flip-top-cap.json` and `build.json`: the native model and its build script, open as printed.
- `poses/open.json` and `poses/closed.json`, each with its build script and a section view. The closed script leaves out the lid's 180° turn and swaps the flat web for the folded one.
- `subassemblies/`: `base`, `lid` and `hinge` as editable designs with their build scripts (the lid's open turn included); each carries the full parameter set.
- `generate.py` writes all the scripts.

## Parts

| Part | Body | Process | Notes |
| --- | --- | --- | --- |
| Base | `Base` | PP or PETG, printed with the lid and hinge as one part | 30 mm across, 13 mm tall; 20 mm neck socket; collar 25 mm across, 3 mm tall with a 0.4 mm bead; 4 mm orifice |
| Lid | `Lid` | (one part with the base) | 30 mm across, 10 mm tall; skirt bead 0.4 mm; plug 3.9 mm |
| Hinge | `Hinge` | (one part with the base) | Web 0.5 x 8 x 0.79 mm; folds to a 0.5 mm radius half-disc |

The three are separate bodies only so each pose can be checked for clashes.

## Location and retention (kept separate)

| Joint | Located by | Held by |
| --- | --- | --- |
| Lid on base, closed | Its rim on the base's seat ring; its skirt round the collar (0.5 mm), the hinge at the back | The skirt's bead under the collar's bead |
| Orifice | The lid's plug, 0.05 mm each side, 1.5 mm in | (the lid's snap) |
| Cap on bottle | The neck in the socket | A press fit (see Known limits) |

## Pose check

| Setting | Open: parts clash | Closed: parts clash | Web volume, open and closed | Closed lid lifted 0.1 mm | Lifted 0.4 mm (crests level) |
| --- | --- | --- | --- | --- | --- |
| Defaults (`hinge_t` 0.5) | none | none | 3.142 and 3.142 mm³ | beads overlap 1.62 mm³ | 4.51 mm³ |
| `hinge_t` 0.4 | none | none | 2.011 and 2.011 mm³ | 1.62 mm³ | 4.51 mm³ |
| `hinge_t` 0.8 | none | none | 8.042 and 8.042 mm³ | 1.62 mm³ | 4.51 mm³ |
| `seat_h` 8, `cap_d` 36, `neck_d` 16 | none | none | 3.142 and 3.142 mm³ | 2.00 mm³ | 5.57 mm³ |
| `seat_h` 14, `cap_d` 30, `neck_d` 22, `hinge_t` 0.8 | none | none | 8.042 and 8.042 mm³ | 1.62 mm³ | 4.51 mm³ |

The web keeps its volume through the fold at every thickness, so the fold lands with the lid's rim on the seat and nothing overlaps. Lifting the shut lid 0.1 mm makes the beads overlap, so the snap holds it with no play. With the crests level the overlap is the full 0.3 mm the skirt must stretch to pass, 4.51 mm³ worked by hand (0.05625 mm² turned at 12.75 mm).

## Parameters

| Name | Default | Range | Unit | Source |
| --- | --- | --- | --- | --- |
| `hinge_t` | 0.5 | 0.4 to 0.8 | mm | Web thickness; its length follows |
| `seat_h` | 10 | 8 to 14 | mm | Base height to the seat, and the lid's height |
| `cap_d` | 30 | 30 to 36 | mm | Outside diameter; the collar and skirt follow it |
| `neck_d` | 20 | 16 to 22 | mm | Socket for the bottle's neck |

## Print orientation

As modelled: base on its underside, lid on its top face, both on the bed. The web is a 0.8 mm bridge between the two hinge pads at the seat's height. Print it with the extrusion lines running across the fold (from base to lid), which is how a bridge prints anyway. Fold it once or twice by hand soon after printing.

## Checks

`python3 tools/check_entry.py --export library/living-hinge-flip-top-cap`: **PASS** with SolidCraft 0.67.1 on 2026-12-19. The build rebuilds, every parameter was walked to both ends of its range and back with no failing feature and every sketch at 0 dof, and 20 frozen checks pass (all three bodies at the defaults, at `seat_h` 14, all-max and all-min; the lid and web at `hinge_t` 0.4 and 0.8; base and lid at `seat_h` 8 and at `cap_d` 36 with `neck_d` 16). `inspect.interference` finds nothing between the parts open or closed.

Every volume and box is worked by hand (hand.py: the revolved sections by Pappus's rule, less the orifice, plus the plug and the hinge pads; the web as length x thickness x width) and matches the build.

| Part | Volume (mm³) | Box, open (mm) |
| --- | --- | --- |
| Base | 5080.509 | x and y -15 to 15, z 0 to 13 |
| Lid | 2659.789 | x -45.785 to -15.785, y -15 to 15, z 0 to 10 |
| Hinge | 3.142 | x -15.785 to -15, y -4 to 4, z 9.5 to 10 |

## Sources and assumptions

- A living hinge is a thin web folded in place, printed flat with its lines across the fold, in PP or PETG. The web's length for a 180° fold with no inner radius (π x thickness / 2) is worked out for this entry.
- Snap bead and clearances from [snap-fit-latch](../snap-fit-latch/) and [fit-test-coupon](../fit-test-coupon/). The base, lid, beads, plug and hinge were designed for this entry and are original.
- **Untested:** hinge fatigue (cycles to failure in PP or PETG), the snap's opening force, the plug's seal, and the fold itself.

## Known limits

- **Fatigue is untested.** PETG hinges last far fewer cycles than PP; expect to reprint.
- The fold is shown only flat and folded, not in between.
- The neck socket is a plain press fit. For a threaded bottle, replace it with the neck thread from [spline-profile-bottle-with-cap](../spline-profile-bottle-with-cap/) or [screw-top-jar](../screw-top-jar/).
- The lid must be as tall as the base is to its seat, so both print on the bed.
- Not printed yet.
