# SolidCraft modeling instructions

- Read docs/WORKFLOW.md, docs/STANDARDS.md and docs/VALIDATION.md before modeling. CLAUDE.md points here.
- Treat the user's sketch/brief as authoritative for silhouette, proportions and signature details. Reference designs teach mechanical patterns, not styling. Show clashes and ask before changing protected external geometry.
- Use the exact board/sensor/connector revision where possible. Separate verified dimensions from placeholders. Check mated plugs, insertion direction, wire routing/bend space, strain relief, and tool access. Do not place a fabricated brand-specific reference as if it were verified.
- Build in a clean native SolidCraft design. Use named parameters, constrained profiles and separate features for interfaces. Imported STEP may be a purchased-part reference, not the editable master for manufactured geometry.
- Read the installed CLI's `skill solidcraft-modeling` and `skill solidcraft-modeling reference.md` before authoring commands. Inspect command schemas with `solidcraft-cli commands --id <command>`. Never invent command names or feature references.
- Derive build scripts, open the native save, check feature/constraint health, test parameter edits with independent measurements, and issue clear physical-test caveats. Without CAD tooling, deliver only the plan, never claim a model was built.
