"""Writes build.json for soft-dial. Edit this, not build.json.

One half-profile on the YZ plane, revolved about Z. The crown is in the profile, not in an edge fillet: a base corner arc (radius
(max_od - base_d)/2, tangent to the flat base and to the vertical at the maximum diameter) runs into one cubic Bezier shoulder whose
first control segment is vertical and whose last is horizontal, so the profile is G1 throughout and the control polygon is convex,
which keeps the shoulder from pinching as crown_height changes."""
import json, sys
c = []
def add(cmd, **p): c.append({"command": cmd, "params": p})
def par(n, e, cm, unitless=False, fav=False):
    add("parameters.add", name=n, expression=e, comment=cm, **({"unit": "none"} if unitless else {}), **({"favorite": True} if fav else {}))
par("base_d", "48 mm", "Base registration diameter, fixed. Range 36 to 52 mm.", fav=True)
par("max_od", "56 mm", "Maximum outside diameter, reached just above the base corner. Range 52 to 70 mm; keep it above base_d.", fav=True)
par("crown_height", "19 mm", "Overall height from the flat base to the crown. Range 14 to 26 mm.", fav=True)
par("crown_flat", "8 mm", "Radius at which the dome meets the horizontal at the crown centre. Range 3 to 14 mm.")
par("shoulder_pull", "0.5", "How far the shoulder rises before it turns in, as a share of the height above the base corner. Range 0.3 to 0.8.", unitless=True)
par("rc", "(max_od - base_d)/2", "Derived: base corner radius.")
add("sketch.create", plane="YZ", name="Dial Profile")
add("sketch.line", points=[["0 mm", "0 mm"], ["base_d/2", "0 mm"]])
add("sketch.arc.three_point", start=["base_d/2", "0 mm"], through=["base_d/2 + rc*sin(45 deg)", "rc - rc*cos(45 deg)"], end=["max_od/2", "rc"])
# shoulder: cubic Bezier from the end of the corner arc, vertical start, horizontal finish on the axis side
add("sketch.spline.control_point", points=[["max_od/2", "rc"], ["max_od/2", "rc + shoulder_pull*(crown_height - rc)"], ["crown_flat", "crown_height"], ["0 mm", "crown_height"]], degree=3)
add("sketch.line", points=[["0 mm", "crown_height"], ["0 mm", "0 mm"]])
add("sketch.finish")
add("solid.revolve", sketch="Dial Profile", axis="Z", angle="360 deg", name="Dial Revolve", body_name="Dial")
add("body.print_face", body="Dial", point=[0, 0, 0])
json.dump({"commands": c}, open(sys.argv[1] if len(sys.argv) > 1 else "build.json", "w"), indent=1)
