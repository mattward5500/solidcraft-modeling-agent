"""Writes build.json for desk-edge-headphone-hanger. Edit this, not build.json.

A C-clamp that slides onto the front edge of a desk top, with a J hook hanging below for a pair of
headphones. An M3 x 10 socket head screw, turned by a printed knob glued over its head, runs up
through an M3 heat-set insert in the lower jaw and clamps the desk. The desk's front edge is the
plane X = 0 (desk at X < 0), its top is Z = 0 and its underside Z = -desk_t. The clamp's side
profile is drawn on XZ (sketch x = world X, sketch y = -world Z) and extruded across Y.
The screw and knob are shown fully driven, the knob against the lower jaw.
"""
import json, sys
c = []
def add(cmd, **p): c.append({"command": cmd, "params": p})

P = [
 ("desk_t", "34 mm", "Desk top thickness; the clamp is made for it. Default: IKEA LAGKAPTEN table top, 3.4 cm. Range 19 to 40 mm.", True),
 ("clamp_gap", "3 mm", "Gap between the lower jaw and the desk's underside, which the screw closes. The screw reaches 4 mm past the jaw, so 4 - clamp_gap is left in reserve for a thinner desk. Range 1.5 to 3.5 mm.", True),
 ("edge_c", "0.5 mm", "Clearance between the clamp's back and the desk's front edge. Range 0.2 to 1 mm.", False),
 ("jaw_l", "30 mm", "How far the jaws reach onto the desk. Range 20 to 40 mm.", False),
 ("jaw_t", "4 mm", "Upper jaw thickness. Range 3 to 6 mm.", False),
 ("wall", "4 mm", "Back and hook wall thickness. Range 3 to 6 mm.", False),
 ("width", "30 mm", "Clamp width along the desk edge, and the hook's. Range 20 to 40 mm.", True),
 ("drop", "20 mm", "How far the hook's seat hangs below the lower jaw. Range 10 to 40 mm.", False),
 ("seat", "35 mm", "Inside width of the hook, the room for the headband. Range 25 to 45 mm.", True),
 ("hook_lip", "10 mm", "Height of the lip at the hook's tip. Range 6 to 15 mm.", False),
 ("knob_d", "14 mm", "Thumb knob diameter. Range 12 to 20 mm.", False),
]
for n, e, cm, f in P: add("parameters.add", name=n, expression=e, comment=cm, favorite=f)
D = [
 ("bt", "6 mm", "Derived: lower jaw thickness, room for the 5.7 mm heat-set insert."),
 ("zj", "-desk_t - clamp_gap", "Derived: Z of the lower jaw's top."),
 ("z0", "zj - bt", "Derived: Z of the lower jaw's underside, where the knob seats."),
 ("zs", "z0 - drop", "Derived: Z of the hook's seat."),
 ("xb", "edge_c + wall", "Derived: X of the back's outer face."),
 ("xs", "-jaw_l/2", "Derived: X of the screw, halfway along the jaws."),
 ("insert_hole_d", "4 mm", "Derived: hole for the M3 x 5.7 heat-set insert (inventory m3x5.7-heat-set-insert)."),
 ("head_d", "5.5 mm", "Derived: M3 socket head diameter (inventory, ISO 4762)."),
 ("head_h", "3 mm", "Derived: M3 socket head height (inventory, ISO 4762)."),
 ("knob_h", "6 mm", "Derived: knob height, the head's 3 mm plus 3 mm of grip below it."),
 ("pocket_d", "head_d + 0.2 mm", "Derived: pocket in the knob for the screw head, a glue fit."),
]
for n, e, cm in D: add("parameters.add", name=n, expression=e, comment=cm)

# Side profile: upper jaw, back, lower jaw and the J hook in one closed polyline.
add("sketch.create", plane="XZ", name="Hanger Profile")
add("sketch.line", closed=True, points=[
    ["-jaw_l", "-jaw_t"], ["xb", "-jaw_t"], ["xb", "-(zs)"], ["xb + seat", "-(zs)"], ["xb + seat", "-(zs + hook_lip)"],
    ["xb + seat + wall", "-(zs + hook_lip)"], ["xb + seat + wall", "-(zs - wall)"], ["edge_c", "-(zs - wall)"], ["edge_c", "-(z0)"],
    ["-jaw_l", "-(z0)"], ["-jaw_l", "-(zj)"], ["edge_c", "-(zj)"], ["edge_c", "0 mm"], ["-jaw_l", "0 mm"]])
add("sketch.finish")
add("solid.extrude", sketch="Hanger Profile", distance="width", direction="symmetric", name="Hanger", body_name="Hanger")
# Heat-set insert hole through the lower jaw, from its underside
add("solid.hole", position=["xs", "0 mm", "z0"], diameter="insert_hole_d", depth="bt", type="simple", name="Insert Hole", targets=["Hanger"])
# M3 x 10 screw seated on the jaw's underside, shank up through the insert hole (fully driven)
add("parts.insert", family="socket_head_cap_screw", size="M3", length=10, at=[[-13, 0, -43]], name="M3 Screw")
# Thumb knob glued over the screw head, its top against the jaw
add("sketch.create", plane="XY", name="Knob Outline", offset="z0 - knob_h")
add("sketch.circle.center", center=["xs", "0 mm"], diameter="knob_d")
add("sketch.finish")
add("solid.extrude", sketch="Knob Outline", distance="knob_h", name="Knob", body_name="Knob")
add("sketch.create", plane="XY", name="Head Pocket Outline", offset="z0 - head_h")
add("sketch.circle.center", center=["xs", "0 mm"], diameter="pocket_d")
add("sketch.finish")
add("solid.extrude", sketch="Head Pocket Outline", distance="head_h", operation="cut", targets=["Knob"], name="Head Pocket")
# the hanger prints on its side so the layers run round the C; the knob prints on its grip end
add("body.print_face", body="Hanger", point=[-20, -15, 2])
add("body.print_face", body="Knob", point=[-15, 4, -49])
add("inspect.interference")
json.dump({"commands": c}, open(sys.argv[1] if len(sys.argv) > 1 else "build.json", "w"), indent=1)
