"""Writes build.json for teardrop-puck. Edit this, not build.json.

The footprint is two circles joined by their outer tangent lines, so the outline is convex (no inflection can appear on a shoulder):
a head circle of diameter W at the origin, a tail circle of diameter tail_width centred so the tail's far point sits at x = L - W/2,
and two tangent lines. Every point is an expression of the named parameters. The top edge is rounded once, after the footprint reads cleanly."""
import json, sys
c = []
def add(cmd, **p): c.append({"command": cmd, "params": p})
def par(n, e, cm, unitless=False, fav=False):
    add("parameters.add", name=n, expression=e, comment=cm, **({"unit": "none"} if unitless else {}), **({"favorite": True} if fav else {}))
par("L", "100 mm", "Overall length from the head's far point to the tail's far point. Range 80 to 130 mm.", fav=True)
par("W", "55 mm", "Head diameter, which is also the widest station. Range 40 to 70 mm.", fav=True)
par("tail_width", "16 mm", "Tail diameter, the width of the tail end. Range 12 to 28 mm.", fav=True)
par("H", "12 mm", "Puck height. Range 8 to 18 mm.", fav=True)
par("edge_r", "2.5 mm", "Radius of the one round on the top edge. Range 0.5 to 4 mm; keep it under H and under tail_width/2.", fav=False)
par("D", "L - W/2 - tail_width/2", "Derived: distance from the head centre to the tail centre.")
par("sin_t", "(W/2 - tail_width/2)/D", "Derived: sine of the tangent line's lean angle.", unitless=True)
par("cos_t", "sqrt(1 - sin_t^2)", "Derived: cosine of the tangent line's lean angle.", unitless=True)
add("sketch.create", plane="XY", name="Footprint")
T1 = ["W/2*sin_t", "W/2*cos_t"]; T1m = ["W/2*sin_t", "-W/2*cos_t"]
T2 = ["D + tail_width/2*sin_t", "tail_width/2*cos_t"]; T2m = ["D + tail_width/2*sin_t", "-tail_width/2*cos_t"]
add("sketch.arc.three_point", start=T1m, through=["-W/2", "0 mm"], end=T1)
add("sketch.line", points=[T1, T2])
add("sketch.arc.three_point", start=T2, through=["D + tail_width/2", "0 mm"], end=T2m)
add("sketch.line", points=[T2m, T1m])
add("sketch.finish")
add("solid.extrude", sketch="Footprint", distance="H", name="Puck Body", body_name="Puck")
add("solid.fillet", edges=[[-27.5, 0, 12]], radius="edge_r", name="Top Edge Round")
add("body.print_face", body="Puck", point=[0, 0, 0])
json.dump({"commands": c}, open(sys.argv[1] if len(sys.argv) > 1 else "build.json", "w"), indent=1)
