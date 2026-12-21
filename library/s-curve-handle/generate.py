"""Writes build.json for s-curve-handle. Run: python3 generate.py"""
import json, os
here = os.path.dirname(os.path.abspath(__file__))
def c(cmd, **p): return {"command": cmd, "params": p}
P = [
 ("span", "125 mm", "End span: the straight distance between the path's two end points. Range 110 to 150 mm.", True),
 ("sweep_offset", "15 mm", "How far the S sweeps to each side of the span line, measured at the path's two crests. Range 10 to 25 mm.", True),
 ("grip_d", "12 mm", "Grip diameter: the circular section swept along the path. Range 10 to 14 mm.", True),
 ("lead_x", "span * 0.112", "Fixed share: second control point's distance along the span from each end; with the end point it fixes the end tangent along the span line.", False),
 ("bow_x", "span * 0.252", "Fixed share: third control point's distance along the span from each end.", False),
 ("bow_y", "sweep_offset * 169 / 72", "Derived: the inner control points' offset. The path's offset is 72/169 of it at its crests (t = 4/13 and 9/13), so the crests sit exactly at sweep_offset.", False),
]
cmds = [c("parameters.add", name=n, expression=e, comment=m, **({"favorite": True} if f else {})) for n, e, m, f in P]
cmds += [
 c("sketch.create", plane="XY", name="Handle Path"),
 c("sketch.spline.control_knots", points=[["0 * span", "0 * span"], ["lead_x", "0 * span"], ["bow_x", "bow_y"],
   ["span - bow_x", "-bow_y"], ["span - lead_x", "0 * span"], ["span", "0 * span"]],
   degree=3, knots=[0, 0, 0, 0, 1/3, 2/3, 1, 1, 1, 1]),
 c("sketch.finish"),
 c("sketch.create", plane="YZ", name="Grip Section"),
 c("sketch.circle.center", center=["0 * span", "0 * span"], diameter="grip_d"),
 c("sketch.finish"),
 c("solid.sweep", sketch="Grip Section", path_sketch="Handle Path", path=["s1"], name="Grip Sweep", body_name="Handle"),
 c("browser.visibility", visible=False, folder="sketches"),
]
json.dump({"commands": cmds}, open(os.path.join(here, "build.json"), "w"), indent=1)
