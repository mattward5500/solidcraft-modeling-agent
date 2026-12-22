# Organic shells and lofts

Read this page, plus one relevant library model, for any rounded, lofted or freeform product whose silhouette matters: a mouse, a hand grip, a sculpted enclosure, a diffuser. Open the SolidCraft references only for the step you need.

## Classify the geometry, not the product

Organic surfacing is not a count of curves or fillets. Use it where the intended shape changes section, slope or curvature continuously in three dimensions, or where controlled highlight flow across sculpted transitions is important. A curved planar outline extruded at a constant depth with ordinary edge fillets can remain conventional solid modeling.

- Use native solid features for mechanical interfaces, bosses, ribs, holes, connector openings and straightforward constant-section geometry.
- Use controlled lofts, sweeps, revolved profiles or surface patches for the parts that actually require variable cross-section or smoothly blended curvature.
- Most products are hybrid. A handheld controller may need variable-thickness grip lobes and a flowing waist built from constrained profiles and guide curves; its display recess, controls, board mounts and connector opening should stay datum-driven mechanical features. If its body is constant-depth with simple rounds, prefer the simpler solid strategy.
- Record the selected construction strategy per region before building. Never loft an entire product simply because the sketch has a curved silhouette.

## One continuous shape

A sculpted closed shell should read as one coherent form. Do not leave an unintended flat termination at its front, back or sides. Close each end of a loft so the skin curves round and meets itself, as the nose and tail of a real mouse do. A flat face is allowed only where the design calls for one, such as the desk face of a base, and that is a chosen cut, not the end of a loft.

How to close an end in SolidCraft:
- Run the last full section into several closing sections that shrink to the tip, spaced by a superellipse so the plan view reads round. Let the height fall off more slowly than the width so the profile reads round too.
- Prefer a supported tangent-point/dome or smooth closing patch. If the native tool requires a small terminal section, size and blend it to the intended curvature; do not prescribe an arbitrary cap dimension or rely on a fillet to fix poor section spacing.
- Space the closing sections so none sit closer than the spline can follow. Sections a fraction of a millimetre apart wiggle the skin.
- Stop an inner (cavity) loft where the outer skin is thinner than twice the wall plus a margin, so the wall never goes thin or breaks through at a tip.

A flat end cap, a kink or crease where the end meets the skin, or a bulge counts as a failed check. Measure the crease with `inspect.continuity`.

## Silhouette first, then sections

Design the silhouette before any surface, then build sections that follow it. Don't scale one section to change one feature.

1. **Draw the profiles first.** Draw the side profile and the top outline as curves, each a function of named controls. For a mouse, draw one dominant palm crest and a continuous taper into the heel in the side view, and shape the heel width and the thumb waist independently in the top view. Name the controls (for example `palm_peak_x`, `palm_peak_z`, `heel_full_z`, `heel_full_w`, `palm_width`). Don't scale the whole shell to change one feature.
2. **Make each section obey the profiles.** At each station, take the crown height from the side curve and the left and right extents from the top outline, and control the shoulder with its own parameter instead of stacking scaled ellipses. Use low-degree curves with zero slope at a smooth intended crest; for a single-crest mouse profile, reject an unintended second bump. Add a station only where it controls a named feature, and keep stations denser where the curve turns fastest, such as the ends. Leave an end by carrying the last station's slope on, then closing with a superellipse factor, so the end is tangent and not a step.
3. **Don't ask one loft to solve every feature.** Build the clean outer skin first, with no seams, openings or splits. Add the button seams, the wheel opening and the split lines only after the skin passes. If a rail scales sections, check what it also does to the other direction. If a local feature such as the thumb scoop or heel return distorts the main form, fade it out by its own weight and give it its own transition, rather than switching it off at a station.
4. **Make the silhouette a pass/fail check.** Compare orthographic top and side views with the approved profiles, and look between the loft stations, not only at them. Reject a second rear bump, a local dip followed by a swell, a kink where the front ramp meets the nose, or width that drifts outside the outline. Run a curvature comb and zebra stripes where the build supports them, to catch pinching and ripples, and rerun everything after each parameter edit. A continuous stripe across a seam doesn't prove the overall silhouette is right.

Fixed internals set limits on the silhouette (a wheel top, a switch top, a PCB corner). Draw those limits on the profile first and fit the curve through them, because a fluid curve that ignores them clashes with the parts or leaves a step where it has to dodge them.

## Surface quality gate: loft and continuity

Apply the following before committing to a shell. These are geometric design principles derived from the linked vendor guidance, not assumptions that one CAD app's loft options exist in another.

- **Choose the form operation from the design intent.** Constant cross-section along a path: sweep; rotational symmetry: revolve; varying section: loft; local transition with two sets of boundaries: surface patch/blend where supported. Do not use a stack of scaled ellipses to approximate every freeform shape.
- **Design the curves first.** Use low-degree splines with the fewest controls that preserve the intent. Check their curvature combs for unintended spikes, sign changes and oscillations before lofting. Set tangent directions and, where available, curvature constraints at intended smooth joins. Match profile seam locations, landmarks and traversal direction to prevent twist.
- **Guide deliberately.** Add a rail only for a defined silhouette, crown or shoulder. Check that it meets every section and extends from the first to the final station; avoid a kink within a rail. Test the unrailed result first, then compare with each guide. A centerline is a different constraint (sections follow a path); do not treat it as an intersecting perimeter rail.
- **Choose required continuity at every transition.** G0 means position only; G1 matches tangent direction; G2 also matches curvature. Use G2 for uninterrupted highlight flow on visible sculpted joins where the tool can achieve it, G1 where sufficient, and G0 for deliberate breaks. For a rounded tip use a supported tangent-point/dome or smooth closing patch if available, rather than forcing a near-zero section and hoping a fillet repairs it. Confirm actual native capabilities before choosing the construction.
- **Inspect in stages.** Save top and side outlines and representative transverse sections; look between stations for pinching, unwanted bulges, unexpected crests or flats. Use zebra reflections in at least two orientations and multiple views, plus curvature combs/maps and seam continuity measurements where supported. Broken stripe alignment suggests a positional-only join; aligned stripes with an angular change suggest tangency without curvature continuity; smooth stripes are consistent with curvature continuity. A smooth-looking seam alone is not proof that the shape matches the brief.
- **Prove the edit.** Before modeling, define target outline/section deviations and seam continuity by design intent; run the checks at defaults, named shape-parameter endpoints, and selected interacting extremes. Check the mating interfaces and minimum wall thickness separately. Restore defaults and repeat. Save the measured results and comparison views. Any unavailable inspection is NOT_RUN; never report G2 or successful validation from an attractive render alone.

For the mouse or handheld controller, the primary pass criterion is the approved flowing silhouette, with independent grip/crown/waist controls and fixed screen, board and connector interfaces. Reject a rail or local shape change that adds a swell beyond the profile, even if it rebuilds successfully.

## Build

1. **Capture design intent.** From the sketch or reference geometry, identify the top outline, side profile and defining sections. Record what can change and what must stay fixed. Flag missing views and inferred dimensions. Treat imported STEP, meshes and sculpted forms as reference geometry, not editable feature history.
2. **Drive the form with a few named parameters.** Put sections where the shape changes. Constrain key widths, heights, offsets and spline endpoints or tangents. Use as few sections and spline control points as the form allows. Keep asymmetry where the design calls for it.
3. **Build the skin before the details.** Start with the simplest solid or surface loft that keeps the silhouette. Order the sections and align matching points; use loft connectors if the mapping twists. Add a rail only to control a specific feature, and constrain it to meet each section. If one loft distorts a local feature, try a separate surface patch rather than adding sections everywhere. Use G1 (matching tangent) or G2 (matching curvature) where the visible join calls for it, and don't smooth away intentional seams or creases.
4. **Build interfaces independently.** Locate boards, switches, sensor openings and fasteners from stable datums, never from transient loft edges. Hollow the solid (a smaller loft cut where `solid.shell` refuses lofted faces), then add split lines, mounts and openings. Inspect tight radii for thin walls and failed offsets. Check assembly access and component clearance.

## Prove the model can change

Name the shape parameters (for a mouse, `hump_h` and `scoop_d`) and keep the wheel, sensor and PCB mounts on fixed references. Rebuild at the baseline and at the limits of each parameter. At each shape:
- compare the top and side silhouettes, and check the ends are closed with no flat cap;
- run a zebra or curvature check on the skin;
- section the body for wall thickness and clearances;
- confirm the fixed interfaces did not move.

Save the native model, the build script, the parameter ranges tested and before and after views. Report visual, CAD and physical checks separately, and don't claim print fit from a CAD check.

## References

- Autodesk official guidance (geometric principles, not SolidCraft commands): [Surface loft](https://help.autodesk.com/cloudhelp/ENU/Fusion-Patch/files/SFC-LOFT.htm), [solid loft](https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/GUID-EC6CECCD-55C1-4B08-95E4-5B1EEDE78D07.htm), [surface continuity / zebra](https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/GUID-3F8BA6D3-5DF2-49FA-BE7D-8CCEF718C795.htm), [edge and sketch curvature combs](https://help.autodesk.com/cloudhelp/ENU/Fusion-Model/files/GUID-DAAFFB13-712B-443D-B8E7-EE305BCE7F33.htm).

- SolidCraft: the [modeling reference](https://github.com/tangency-labs/solidcraft/blob/main/skills/solidcraft-modeling/reference.md) for loft sections, rails and connectors, and the [feature and inspection guide](https://docs.solidcraft.io/guide/features.html) for zebra, curvature, section and interference checks. Confirm the command options in the installed version.
- Real assembly precedent: the [Ploopy Mouse CAD and PCB files](https://github.com/ploopyco/mouse) and its [assembly wiki](https://github.com/ploopyco/mouse/wiki). Study the component layout and assembly order. Don't treat STEP as feature history, and don't bundle third-party files with the library.
- Library models to start from: `asymmetric-ergonomic-mouse`, `lofted-freeform-shell`.
