"""Writes build.json for lofted-freeform-shell. Edit this, not build.json."""
import json, sys
c = []
def add(cmd, **p): c.append({"command": cmd, "params": p})
P = [
 ("height", "120 mm", "Overall height. Range 80 to 180 mm.", True),
 ("base_w", "70 mm", "Width of the foot section. Range 50 to 100 mm.", True),
 ("belly_w", "90 mm", "Width at the widest section. Range 60 to 120 mm.", True),
 ("shoulder_w", "80 mm", "Width at the shoulder section. Range 50 to 110 mm.", True),
 ("top_w", "50 mm", "Width of the top opening section. Range 30 to 80 mm.", True),
 ("depth_ratio", "0.75", "Depth of every section as a share of its width (sections are ellipses, width along X). Range 0.55 to 0.95.", True),
 ("belly_frac", "0.35", "Height of the belly section as a share of height. Range 0.2 to 0.45.", False),
 ("shoulder_frac", "0.75", "Height of the shoulder section as a share of height. Range 0.6 to 0.85.", False),
 ("lean", "6 mm", "How far the top section leans back along +Y; the shoulder leans in proportion. Range 0 to 15 mm.", True),
 ("foot_shift", "0 mm", "Shift of the foot section along Y, to lean the base the other way. Range -10 to 10 mm.", False),
 ("wall", "2.4 mm", "Shell wall thickness. Range 1.6 to 4 mm.", True),
]
for n, e, cm, f in P:
    extra = {} if "mm" in e else {"unit": "none"}
    add("parameters.add", name=n, expression=e, comment=cm, favorite=f, **extra)
SECTIONS = [  # name, z expression, width, y offset
 ("Foot Section", None, "base_w", "foot_shift"),
 ("Belly Section", "height*belly_frac", "belly_w", "lean*belly_frac"),
 ("Shoulder Section", "height*shoulder_frac", "shoulder_w", "lean*shoulder_frac"),
 ("Top Section", "height", "top_w", "lean"),
]
for name, z, w, y in SECTIONS:
    if z: add("sketch.create", plane="XY", name=name, offset=z)
    else: add("sketch.create", plane="XY", name=name)
    add("sketch.ellipse", center=[0, y], major=[f"{w}/2", y], minor_radius=f"{w}/2*depth_ratio")
    add("sketch.finish")
add("solid.loft", sections=[{"sketch": s[0]} for s in SECTIONS], name="Body Loft", body_name="Shell")
add("solid.shell", faces=[[0, 6, 120]], thickness="wall", direction="inside", name="Shell Wall", body="Shell")
add("body.print_face", body="Shell", point=[0, 0, 0])
json.dump({"commands": c}, open(sys.argv[1] if len(sys.argv) > 1 else "build.json", "w"), indent=1)
