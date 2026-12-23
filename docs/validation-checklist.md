# Validation checklist

Mark each check `PASS`, `FAIL`, `NOT_RUN` or `N/A` with a reason. A pass needs evidence against a defined criterion: expected value worked out before the build, measured value, tolerance. Record the design revision, SolidCraft version, execution route (bridged MCP, headless MCP or CLI), parameter set and units. A required check that failed or was not run stays open at the requested gate. A screenshot is for the user to look at; it is never the evidence for a check.

| ID | Check | Evidence in SolidCraft |
|---|---|---|
| V01 | Scope and provenance | Correct design file, components and placements, input revisions, open assumptions and expected exports. `inspect_design`. |
| V02 | Constraints and references | Every driving sketch at 0 degrees of freedom (`sketch.solve` or `document.inspect` sketches `dof`). Intended closed profiles and expressions active. |
| V03 | Rebuild and timeline | No feature with an `error`; each `warning` resolved or explained (`inspect_design`). Body and key feature counts match expected values. A `Boolean retry` warning means the volume must be checked. |
| V04 | Geometry integrity | Every body `closed`, volumes positive, no unexplained extra bodies. Use `inspect.section` or section snapshots to look at walls, joins, small features and cut extents. A cut or hole that changed no body has missed, even though it reported success. |
| V05 | Nominal dimensions | `measure` bounding boxes, `body_topology` cylinders for hole and boss radius and position, `inspect.holes` for depths. Compare with the hand-computed values in mm. |
| V06 | Parameter robustness | Walk each driving parameter to both ends of its range and back (`tools/check_entry.py`, or `check_parameters` and `inspect.parameter_variants` over MCP), including outer-shape parameters. The shell must reshape, not only scale, and internal parts must still fit. Compare positions as well as sizes after each change. Restore the defaults and check again. |
| V06a | Continuous organic form | Establish silhouette/section deviation limits and intended G0/G1/G2 seams before building. Examine ends, transitions and between stations against approved profiles; reject unintended flats, creases, bulges or ripples. Record zebra views in two orientations, curvature-comb/map results and `inspect.continuity` seam results where supported. Repeat at baseline, parameter extremes and restored baseline; mark unavailable checks NOT_RUN. See [organic-shells.md](organic-shells.md). |
| V07 | Interference and clearance | Full `inspect.interference {}` across all bodies. Declare intended overlaps (press fits, threads) with `exclude_pairs` and a reason. Measure minimum positive gaps. For moving parts, check at both end stops and across the travel. A result with `unchecked`, `budget_exceeded` or `truncated` is incomplete. |
| V08 | Assembly and service | Insertion order, cable envelope, driver and tool access, and removal for service. |
| V09 | Manufacturing and inspection | Process-specific features from [manufacturing.md](manufacturing.md). Print faces set for printed bodies (`body.print_faces` returns `all_set`). Supplier capability and inspection method for critical features. |
| V10 | Physical performance | Structural, thermal, acoustic, sealing or durability evidence against the required conditions. Record load cases, material data and test or simulation results. CAD checks do not cover this. |
| V11 | Export and reopen | The saved design reopens and rebuilds (`solidcraft-cli eval design.json`). Exported STEP matches the design's volume. Drawings match the released model. |
| V12 | Fully parametric construction | Every body, including the outer shell, is driven by named user parameters through fully constrained sketches and native features. No Form, mesh or imported bodies remain in final geometry. Report measured deviation of the rebuilt shell from any freeform reference. `N/A` only when the user explicitly asked for a quick freeform or shape-only model. |
| V13 | Human-contact edge treatment and usability | Identify accessible high-touch surfaces; inspect section profiles and actual exposed contact perimeter for unintended sharp edges. Record intended and measured fillet/chamfer geometry, feature rebuild at nominal and range limits, remaining wall thickness, clearances, and control travel. Preserve mating interfaces. Mark physical comfort/force/tactile testing NOT_RUN unless tested; N/A only with reason when no applicable contact interface exists. See [human-factors.md](human-factors.md). |

## Evidence record for each check

| Field | Record |
|---|---|
| Check and scenario | V-ID, design revision, parameter case or pose |
| Criterion | Expected value or band, units, source |
| Result | Measured value, command used, log or file |
| Status and action | Status, what happens next, owner of open issues |

Finish with the validated scope, cases tested, unresolved issues and the release decision. CAD measurements establish geometry under the sampled parameter values. Manufacturing and physical performance need their own evidence.
