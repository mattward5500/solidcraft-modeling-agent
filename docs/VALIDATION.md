# Validation checklist

Record model, revision, SolidCraft build, test cases, measurements and remaining uncertainties. Do not substitute a clean render for validation.

- **Native:** open the saved .sc and recompute. Check feature failures, sketch constraints, volume, body count and units. Make a change from the saved file, not only a regenerated script. Save and reopen the variation.
- **Intent:** vary one independent dimension at a time. Compare the bounds, protected silhouette, port outline, mount spacing, wall and clearance before/after. Check low/high values if releasing a supported range; the library exercises examples, not an exhaustive range.
- **Fit:** compare exact hardware CAD and measured physical parts. Check lid/tray insertion, screwdriver path, fastener engagement, cable access and bend space. Run interference checks with plugged cables and the final assembly when available. An assembly with no static overlap can still be impossible to assemble.
- **Exports:** compare native geometry to STEP, and check 3MF units, topology, orientation and part selection. Slice in the target slicer and inspect bridges, supports, paths and minimum wall. First print a local fit sample if the interface matters.
- **Evidence labels:** Planned / CAD verified / Sliced / Printed / Fit-tested. Report fixes or missing inputs rather than passing unrun tests.

The starter regression checks sketch geometry for zero degrees of freedom, native/script volume agreement, one closed shell per part, native save/reopen under one edit per part, expected resized dimensions, unchanged mounting/port geometry in SolidCraft's STEP output, and 3MF package structure. It does not establish airtightness, thermal performance, exact screw fit, slicer compatibility or physical assembly.
