# Human factors and ergonomic contact surfaces

Apply this reference whenever a product is intended to be handled, gripped, pressed, worn, or otherwise touched in normal use, assembly, or service. Treat comfort and safe contact geometry as functional requirements, not cosmetic styling.

## Required modeling rule

- Identify exposed human-contact interfaces before planning features: button caps, D-pads, triggers, knobs, switches, handles, grips, enclosure rims, wearable contact surfaces, and reachable seams.
- Do not leave abrupt, sharp 90-degree convex edges or corners on any intended high-touch surface. Default to a smooth fillet along the exposed contact perimeter; use a chamfer only where justified by the design, process or interface. A chamfer that leaves sharp transitions in the contact area is not sufficient.
- If the brief does not specify the edge treatment, choose a radius proportionate to the local contact area, component width, available cap height and thickness, user grip or finger posture, and intended manufacturing process. For small consumer-product button caps, a 0.5–1 mm top-edge fillet is a proposed starting range, not a universal ergonomic requirement. Use a smaller or larger appropriate radius, or redesign the transition if necessary; do not select a radius that consumes the usable press surface or weakens the part.
- Preserve the approved silhouette, control spacing, travel, switch actuation point, tactile identification, retention geometry, clearances, functional datums, sealing lands, minimum wall thickness and tool access. Do not blanket-fillet hidden mating, seating or retention edges. Treat any necessary accessible sharp edge as an exception requiring functional justification and protection or a revised design.
- Model edge treatments as native parameter-driven features (e.g. `button_top_radius`, `grip_edge_radius`); document their reason, units and valid range. Ensure the selected edges and feature order are robust across size changes. Verify the actual edge picks and resulting surfaces rather than assuming a successful command created the intended blend.
- For controls, consider reach, pressure distribution, comfortable hand/finger posture, actuation force/travel, separation from adjacent controls, tactile feedback, and inadvertent actuation. Select the actual switch and touch surface using the user scenario, supplier specifications, and prototype evidence. Do not infer suitability solely from appearance.
- For printed and manufactured parts, consider print orientation, layer steps, support scars, molding draft, deburring and actual finish. A mathematically rounded CAD edge is not proof of physical comfort.

## Validation before delivery

Apply V13 in [validation-checklist.md](validation-checklist.md). At nominal and parameter extremes, inspect the actual accessible contact perimeter and section profiles, record the intended and measured radius/chamfer and evidence of the rebuild, and confirm minimum wall thickness, neighboring clearances, retention and full motion/travel. If an edge treatment fails, correct it or explain the unresolved conflict; do not silently omit it. Restore nominal values and check again.

Record physical comfort, reach, force, fatigue and tactile feedback as NOT_RUN unless evaluated with a representative physical prototype or appropriate user testing. CAD validation does not establish physical ergonomic suitability or compliance with a human-factors standard.

## Reference sources (read relevant sections, not the entire handbook)

| Source | Relevant sections and use | Applicability |
| --- | --- | --- |
| [NASA Human Integration Design Handbook, Rev. 1](https://www.nasa.gov/wp-content/uploads/2023/03/human-integration-design-handbook-revision-1.pdf) | §9.12.2.1, sharp edges and corners; §10.4.2, control devices and push-button geometry, spacing, travel and contact. | Principles and illustrated examples; spacecraft and protective-equipment requirements are not universal consumer-product dimensions. |
| [FAA Human Factors Design Standard, HF-STD-001B](https://hf.tc.faa.gov/publications/2016-12-human-factors-design-standard/full_text.pdf) | §5.4.1.5.8, push button shape, feedback and separation; §5.10.5.1.4–5, exposed edges and corners. | Aerospace equipment criteria; use as design reference, not a blanket certification requirement or a universal fillet table. |
| [NIOSH/Cal-OSHA Easy Ergonomics: A Guide to Selecting Non-Powered Hand Tools (2004-164)](https://stacks.cdc.gov/view/cdc/5249/cdc_5249_DS1.pdf) | Tool selection, grip size and shape, avoiding contact pressure and awkward postures. | Useful for handheld objects, grips and handles; not a button-specific dimensional standard. |

For relevant examples in this repository, consult the catalog and the build recipes for `spring-loaded-push-button`, `detent-rotary-selector-knob`, `ergonomic-tool-handle`, or `asymmetric-ergonomic-mouse`. Inspect the current model before copying its approach: earlier library entries were not necessarily checked against this new ergonomic rule.
