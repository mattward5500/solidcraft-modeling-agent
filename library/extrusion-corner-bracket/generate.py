"""Writes build.json for extrusion-corner-bracket. Edit this, not build.json.

An L bracket that joins two 20 x 20 mm aluminium extrusions (Misumi 5 series: 6 mm slot) at a right
angle: one leg on the top face of a horizontal beam, the other on the side face of a post. Each leg
has screws_n M3 clearance holes on the face's slot centreline, for M3 socket head screws into M3
slot nuts. Two side gussets stiffen the corner.

World layout: the beam runs along +X with its top face at Z = 0; the post stands on +Z with its
side face at X = 0; both faces are 20 mm wide, centred on Y = 0, which is their slot's centreline.
"""
import json, sys
c = []
def add(cmd, **p): c.append({"command": cmd, "params": p})

P = [
 ("leg_l", "25 mm", "Length of each leg from the outside corner. Range 25 to 40 mm; 25 mm still fits two screws per leg at the thickest t.", True),
 ("screws_n", "1", "M3 screws in each leg, on the slot centreline. Range 1 to 2.", True),
 ("t", "4 mm", "Leg thickness. Range 3 to 5 mm: with an M3 x 8 screw the tip then sits 3 to 5 mm into the 6 mm deep slot.", True),
 ("gusset_t", "3 mm", "Thickness of each side gusset, at the two edges of the 20 mm face. Range 2 to 4 mm.", False),
]
for n, e, cm, f in P: add("parameters.add", name=n, expression=e, comment=cm, favorite=f, **({"unit": ""} if n == "screws_n" else {}))
D = [
 ("face_w", "20 mm", "Derived: width of the extrusion face, Misumi 5 series 20 x 20 frame."),
 ("head_d", "5.5 mm", "Derived: M3 socket head diameter (hardware inventory, ISO 4762)."),
 ("head_h", "3 mm", "Derived: M3 socket head height (hardware inventory, ISO 4762)."),
 ("e1", "t + head_h + head_d/2 + 0.5 mm", "Derived: closest a hole centre comes to the inside corner, so a head clears the other leg's face and its screw head."),
 ("sp", "(leg_l - e1)/screws_n", "Derived: spacing of the holes along each leg; the first sits half a spacing past e1."),
 ("x1", "e1 + sp/2", "Derived: distance of the first hole from the outside corner."),
]
for n, e, cm in D: add("parameters.add", name=n, expression=e, comment=cm)

# L profile on XZ (sketch x = world X, sketch y = -world Z), extruded symmetric along Y to the face width.
add("sketch.create", plane="XZ", name="Bracket Profile")
add("sketch.line", closed=True, points=[
    ["0 mm", "0 mm"], ["leg_l", "0 mm"], ["leg_l", "-t"], ["t", "-t"], ["t", "-leg_l"], ["0 mm", "-leg_l"]])
add("sketch.finish")
add("solid.extrude", sketch="Bracket Profile", distance="face_w", direction="symmetric", name="Bracket", body_name="Corner Bracket")
# side gussets: a triangle from the inside corner to the leg ends, at each edge of the face
for side, off in (("Right", "face_w/2 - gusset_t"), ("Left", "-face_w/2")):
    add("sketch.create", plane="XZ", name=f"Gusset {side} Profile", offset=off)
    add("sketch.line", closed=True, points=[["t", "-t"], ["leg_l", "-t"], ["t", "-leg_l"]])
    add("sketch.finish")
    add("solid.extrude", sketch=f"Gusset {side} Profile", distance="gusset_t", operation="join", targets=["Corner Bracket"], name=f"Gusset {side}")
# M3 clearance holes (ISO 273 normal, 3.4 mm) on the slot centreline Y = 0, patterned along each leg
add("solid.hole", position=["x1", "0 mm", "t"], clearance="M3", fit="normal", type="simple", name="Beam Hole", targets=["Corner Bracket"])
add("solid.pattern.rectangular", features=["Beam Hole"], dir1=[1, 0, 0], count1="screws_n", spacing1="sp", name="Beam Holes")
add("solid.hole", position=["t", "0 mm", "x1"], clearance="M3", fit="normal", type="simple", name="Post Hole", targets=["Corner Bracket"])
add("solid.pattern.rectangular", features=["Post Hole"], dir1=[0, 0, 1], count1="screws_n", spacing1="sp", name="Post Holes")
# M3 x 8 socket head screws in the first hole of each leg (defaults: x1 = 17.625)
add("parts.insert", family="socket_head_cap_screw", size="M3", length=8, at=[[19.325, 0, 4]], name="M3 Screw Beam")
add("parts.insert", family="socket_head_cap_screw", size="M3", length=8, at=[[4, 0, 19.325]], name="M3 Screw Post")
# printed on the outside of the beam leg: both legs and gussets stand up from it, no supports
add("body.print_face", body="Corner Bracket", point=[12, 5, 0])
add("inspect.interference")
json.dump({"commands": c}, open(sys.argv[1] if len(sys.argv) > 1 else "build.json", "w"), indent=1)
