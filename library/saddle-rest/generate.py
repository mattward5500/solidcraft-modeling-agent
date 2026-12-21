"""Writes build.json for saddle-rest. Run: python3 generate.py"""
import json, os, math
here = os.path.dirname(os.path.abspath(__file__))
def c(cmd, **p): return {"command": cmd, "params": p}
P = [
 ("len", "100 mm", "Footprint length, end face to end face. Range 80 to 120 mm.", True),
 ("wid", "44 mm", "Footprint width. Range 36 to 56 mm.", True),
 ("end_h", "22 mm", "Crown height at both ends: the top of the arch on the end faces. Range 18 to 28 mm.", True),
 ("arch_rise", "8 mm", "Soft arch across the width: how far the crown stands above the shoulders, the same at every section. Range 4 to 12 mm.", True),
 ("saddle_depth", "4 mm", "How far the middle section sits below the ends. Range 2 to 8 mm.", True),
 ("shoulder_h", "end_h - arch_rise", "Derived: shoulder (side wall) height at the ends.", False),
 ("waist_h", "end_h - arch_rise - saddle_depth", "Derived: shoulder height at the middle section.", False),
]
cmds = [c("parameters.add", name=n, expression=e, comment=m, **({"favorite": True} if f else {})) for n, e, m, f in P]
def section(name, x_expr, h):
    """flat base, two upright sides to the shoulders and a soft arch across the top: one degree-4 Bezier whose first and last
    legs are upright, so it leaves both sides tangent, and whose inner control points sit 8/7 arch_rise up so the crown is
    exactly arch_rise above the shoulders. Drawn in the same order on every section (l1 base, l2 side, s1 arch, l3 side)."""
    return [c("sketch.create", plane="YZ", offset=x_expr, name=name),
            c("sketch.line", points=[["-wid / 2", "0 * wid"], ["wid / 2", "0 * wid"]]),
            c("sketch.line", points=[["wid / 2", "0 * wid"], ["wid / 2", h]]),
            c("sketch.spline.control_knots", points=[["wid / 2", h], ["wid / 2", f"{h} + arch_rise * 8 / 7"], ["0 * wid", f"{h} + arch_rise * 8 / 7"],
                                                     ["-wid / 2", f"{h} + arch_rise * 8 / 7"], ["-wid / 2", h]],
              degree=4, knots=[0, 0, 0, 0, 0, 1, 1, 1, 1, 1]),
            c("sketch.line", points=[["-wid / 2", h], ["-wid / 2", "0 * wid"]]),
            c("sketch.finish")]
cmds += section("End Section A", "-len / 2", "shoulder_h") + section("Waist Section", "0 * len", "waist_h") + section("End Section B", "len / 2", "shoulder_h")
# connectors pin the arch's quarter points and crown to the same fraction of the arch on every section; without them the loft
# pairs the arch's points unevenly and the flanks sag up to 0.07 mm below the ideal between stations (see README)
pins = [[{"curve": "s1", "at": f}] * 3 for f in (0.25, 0.5, 0.75)]
cmds += [c("solid.loft", sections=[{"sketch": "End Section A"}, {"sketch": "Waist Section"}, {"sketch": "End Section B"}], connectors=pins,
           name="Saddle Loft", body_name="Saddle"),
         c("browser.visibility", visible=False, folder="sketches"),
         c("body.print_face", body="Saddle", point=[0, 0, 0])]
json.dump({"commands": cmds}, open(os.path.join(here, "build.json"), "w"), indent=1)
