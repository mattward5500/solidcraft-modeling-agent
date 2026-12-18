# Parametric modeling and DFM standards

## CAD structure

- Put controlling dimensions in named, unit-bearing parameters (e.g. case_w, wall, port_center_x). Name physical interfaces independently of styling dimensions unless the brief requires them to move together. Link counterpart parts through a shared source of dimensions or an explicitly controlled dependency. These examples share a Python parameter source; editing one standalone .sc does not update the other automatically.
- Anchor stable features to origins, datum planes and sketches instead of incidental edge/face indices. Use fully constrained sketch geometry and named features. Prefer late cosmetic fillets; do not use rounding as a substitute for correct joints or load paths.
- Model distinct fabricated pieces separately. Keep assemblies and reference geometry out of per-part print exports. STEP carries shape, not the original editable feature tree. Preserve the .sc file as the master.

## Assembly design

- Provide locating features where useful: rails/pegs, anti-rotation keys, tongue-and-groove, or mechanical fixtures. Distinguish nominal size from per-side clearance. Measure real parts, test fit with a coupon using the chosen material and printer, and revise before promising fit.
- Account for component insertion/extraction, tallest seated components, solder/jumper height, port openings, mated connector grip envelope, bend radius and service loops. Provide routing and restraints so closing a lid doesn't pinch wires. Protect wiring from sharp edges and screw tips. Ensure switches and removable batteries are accessible.
- Size bosses for the specific hardware and material. When practical, link to real fastener CAD (manufacturer/part number, head, drive, length, diameter, thread and pitch). A circular pilot is not a modeled thread. Confirm actual engagement, access, edge distances and support. Confirm insert manufacturer dimensions separately.
- Locate vents around an actual thermal/airflow requirement and assess how they affect wall strength and ingress. Do not assume a decorative slot solves cooling. Document connectors and ventilation not yet verified.

## Manufacturing

- State process, printer bed, nozzle, layer height, orientation and material as assumptions or actual values. Consider layer direction at loaded joints, overhangs, bridge lengths, first-layer distortion, tool access, support removal and post-processing.
- Check wall thickness against the process, account for shrinkage where observed, and confirm holes and slide fits with measured samples. For a plate machined rather than printed, account for interior cutter radii and drill/tool access; rectangular connector openings are nominal until the process is chosen.
