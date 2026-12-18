# Manufacturing guidelines

Record the intended process, material and condition, production volume, supplier, exterior finish, datum scheme, critical dimensions, service conditions and inspection plan. Where the process is undecided, keep a concept model with editable process-dependent dimensions and label its release status.

## In SolidCraft

- **Plastic Rules** (`plastic.manage_rules`, `plastic.assign_rule`) hold wall thickness, draft and clearance per material and act as defaults for the plastic features. Set one per material used and record it in the design notes.
- **Print faces.** Mark each printed body's print face with `body.print_face`, check `body.print_faces` returns `all_set: true`, and export 3MF or STL with `lay_on_print_faces: true`, or use Send to Slicer.
- **Sheet metal** uses sheet metal rules with the shop's gauge, inside radius and K-factor, and exports flat patterns to DXF.
- **Fit coupon.** For FDM, size clearances from the measured results of library entry [fit-test-coupon](../library/fit-test-coupon/) printed on the target printer and material, not from a universal value.

## Process review

| Process | Apply during modeling | Obtain before release |
|---|---|---|
| Injection molding | Define pull direction, parting line, ejection and appearance surfaces. Core thick sections, use gradual wall transitions, and check draft on ribs and bosses. Evaluate undercuts, shutoffs, knit lines, and gate/ejector access. | Resin and shrink strategy, texture-specific draft, allowed wall sections and rib/boss proportions, gate locations, tooling actions and supplier DFM disposition. [Protolabs moldability toolkit](https://www.protolabs.com/resources/design-for-moldability-toolkit/) |
| CNC machining | Choose setups and workholding datums. Provide tool access and feasible internal corner radii. Check pocket depth relative to tool reach, slender walls, thread access, deburring and whether a mating square corner needs relief. | Stock and material condition, tooling and setup constraints, finish, coating allowances, thread callouts and tolerances the supplier can inspect. [Protolabs CNC milling guide](https://www.protolabs.com/services/cnc-machining/cnc-milling/design-guidelines/) |
| FFF / FDM printing | Establish machine, material, nozzle, orientation, supports and layer direction. Consider dimensional drift, bridges, support removal, layer anisotropy and print-in-place fusion. | Calibrate fit with a representative coupon at the intended orientation and settings. Measure hole fit, clearances, and strength as applicable. Use separate guidance for resin, powder or metal printing. [Prusa design guidance](https://help.prusa3d.com/article/modeling-with-3d-printing-in-mind_164135) |
| Sheet metal | Use a SolidCraft sheet metal rule matched to material and tooling. Design for bend access, flange size, bend relief and hole-to-bend distance. Verify folded geometry, flat pattern, grain direction where relevant, and assembly hardware access. | Shop-approved gauge, inside radius, bend allowance/deduction or K-factor, forming sequence, and flat-pattern/DXF requirements. [Protolabs sheet-metal guide](https://www.protolabs.com/services/sheet-metal-fabrication/design-guidelines/) |
| Mechanical assembly | Build from functional interfaces and installation sequence. Include coatings, gaskets, cable sweeps, tools, finish protection and service removal. | Controlled hardware specifications, inspection access, applicable torque and retention criteria, and evidence for required force or durability. [SPIROL insert selection](https://www.spirol.com/product/threaded-inserts-for-plastics/) |

## Tolerance and release

1. Identify the interface and how it is located. Use nominal dimensions and controlled datum references from the project.
2. Map contributors including process variation, coatings, thermal growth where relevant, and hardware tolerances. For a simple cylindrical clearance in a coaxial fit, minimum diametral gap is hole minimum minus shaft maximum. Positional error and misalignment require separate consideration. Evaluate worst-case fit unless the project approves a statistical method with suitable data.
3. Agree on the drawing standard and edition. Where ASME Y14.5 applies, use the controlled text for interpretation. The public catalog describes scope and edition. [ASME Y14 standards](https://www.asme.org/codes-standards/y14-standards)
4. Verify critical features against measurements or supplier review at the required release stage. A supplier's advertised limits are scoped to its process and options.

**Proposed default.** Keep prototype allowances adjustable and select values from the intended machine or supplier guidance. Carry each provisional value in the assumption log until a measured coupon, hardware specification or approved DFM review supports it.
