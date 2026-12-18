# Modeling standards

Build editable mechanical and product designs in SolidCraft. Start with [modeling-workflow.md](modeling-workflow.md) and use [validation-checklist.md](validation-checklist.md) as the acceptance gate.

## Evidence and decisions

| Status | Meaning |
|---|---|
| Required | Explicit user requirement, approved drawing or contractual requirement. Record its source and revision. |
| Verified reference | Primary documentation was inspected. Record its scope. A verified source does not prove its guidance applies to a particular part. |
| Proposed default | Reversible project convention or preliminary value. Record the reason and whether it was accepted. |
| Unverified | Candidate reference, inferred detail, unresolved input, or a capability not yet shown to work in SolidCraft. |

Raise conflicts between controlled requirements before modeling the affected interface. Keep an assumption log with the affected feature, tentative value and units, evidence, impact and the decision needed. A critical unknown stays open at release.

## Conventions

- Dimensions in mm and angles in degrees unless the project says otherwise. Give units explicitly in expressions (`"12 mm"`, `"30 deg"`).
- One component for each part that is made, bought or moves separately. Name placements by role when one component is placed more than once.
- Put the origin on a stable functional datum or symmetry center, chosen so no sketch dimension reaches 0 anywhere in a parameter's range (a dimension driven to 0 can flip the geometry to the other side on the next change).
- Name user parameters by function in lower snake case, such as `pcb_mount_pitch_x`, `tray_wall` and `lid_gap_per_side`. Group them by subject (a `boss` group gives `boss.od`, `boss.height`). Put units, purpose, source and valid range in the comment. Use expressions for derived values. Say whether each gap is per side, total, axial or diametral. Mark driving parameters as favorites.
- Name every sketch and feature by what it is, such as `PCB Mount Layout` or `Connector Cutout`, and keep names unique across the timeline. Name bodies with `body_name`.
- Use sketches scoped to one purpose. Constrain with meaningful relations, then dimension the remaining degrees of freedom. Every driving sketch ends at 0 degrees of freedom.
- Positions that must follow a parameter come from sketch dimensions with expressions or from expression fields (`base: ["w/2 - 6", 0, "wall"]`). A plain number never follows a parameter.
- Sequence the timeline by dependency: parameters and layout, primary forms, interfaces and attachments, secondary cuts and patterns, then cosmetic finishing. Fillet outside edges before shelling, except edges of the removed face.
- Counts are unitless whole-number parameters. Write "whole number" and the range in the comment.
- Use the configuration table for named size variants instead of copying a design.
- Keep designs that live in git as plain `.json` (`file.save` with `format: "json"`, `cache: false`) next to the command script that rebuilds them.
- When a freeform model defines the appearance, keep it in the design as a hidden reference component, never as final geometry. Record which sections, silhouettes, surfaces and interfaces the parametric rebuild controls, and the measured deviation.
- Record cross-part links deliberately and keep them one way: a shared parameter source drives both parts, never each other.
- Keep the original design unchanged and stage significant changes in a separate file or branch. Record the revision, major parameter changes, linked designs and any intentionally broken links.
