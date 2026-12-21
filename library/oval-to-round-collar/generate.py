"""Writes build.json for oval-to-round-collar. Edit this, not build.json.

A solid loft between two centred, axis-aligned sections: an ellipse (base_major x base_minor) on the XY plane and a circle (top_d) at
height H. Both start their curve at +X, so the loft pairs the major-axis end with the circle's +X point and turns nothing."""
import json, sys
c = []
def add(cmd, **p): c.append({"command": cmd, "params": p})
def par(n, e, cm, unitless=False, fav=False):
    add("parameters.add", name=n, expression=e, comment=cm, **({"unit": "none"} if unitless else {}), **({"favorite": True} if fav else {}))
par("base_major", "72 mm", "Oval base length along X (the major axis). Range 60 to 90 mm; keep it above base_minor.", fav=True)
par("base_minor", "43 mm", "Oval base width along Y (the minor axis). Range 30 to 55 mm.", fav=True)
par("top_d", "30 mm", "Diameter of the round top face. Range 20 to 40 mm.", fav=True)
par("H", "28 mm", "Collar height. Range 18 to 40 mm.", fav=True)
add("sketch.create", plane="XY", name="Base Oval")
add("sketch.ellipse", center=["base_minor*0", "base_minor*0"], major=["base_major/2", "base_minor*0"], minor_radius="base_minor/2")
add("sketch.finish")
add("sketch.create", plane="XY", name="Top Circle", offset="H")
add("sketch.circle.center", center=["0 mm", "0 mm"], radius="top_d/2")
add("sketch.finish")
add("solid.loft", sections=[{"sketch": "Base Oval"}, {"sketch": "Top Circle"}], name="Collar Loft", body_name="Collar")
add("body.print_face", body="Collar", point=[0, 0, 0])
json.dump({"commands": c}, open(sys.argv[1] if len(sys.argv) > 1 else "build.json", "w"), indent=1)
