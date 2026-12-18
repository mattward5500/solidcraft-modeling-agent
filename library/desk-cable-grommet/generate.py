"""Writes build.json for desk-cable-grommet. Edit this, not build.json.

A two-part desk grommet for the common 60 mm and 80 mm desk holes: a sleeve that lines the hole
with a flange on the desk top, and a cap that drops into a counterbore in the flange, flush with
it, with a slot for the cables. The sleeve is one profile revolved about Z; the cap is a disc
with a slot cut from its rim to its centre. The desk's top face is the plane Z = 0.
"""
import json, sys
c = []
def add(cmd, **p): c.append({"command": cmd, "params": p})

P = [
 ("hole_d", "60 mm", "Desk hole diameter. Grommets are sold for 60 mm and 80 mm holes (Hafele two-piece round grommet). Range 60 to 80 mm.", True),
 ("hole_clear", "0.5 mm", "Diametral (total) clearance of the sleeve in the desk hole. Measure the drilled hole; a hole saw cuts slightly oversize. Range 0.2 to 1.5 mm.", True),
 ("desk_t", "19 mm", "Thickest desk top the sleeve lines; the sleeve is this long. Range 19 to 64 mm, the panel range Hafele gives for its grommets.", True),
 ("cap_clear", "0.4 mm", "Diametral (total) clearance of the cap in the flange's counterbore, so it lifts out and turns freely. Take it from fit-test-coupon: a hole that slides freely. Range 0.1 to 0.6 mm.", True),
 ("slot_w", "22 mm", "Width of the cable slot in the cap. 22 mm is the opening on Hafele's grommet drawing; set it to the largest plug that must pass. Range 10 to 30 mm.", True),
 ("flange_lap", "5 mm", "How far the flange reaches past the hole on the desk top: Hafele's flanges are 70 mm on a 60 mm hole and 88 mm on an 80 mm hole. Range 4 to 6 mm.", False),
 ("flange_t", "4 mm", "Flange thickness above the desk. Keep it at least cap_t. Range 3 to 6 mm.", False),
 ("cap_t", "3 mm", "Cap thickness; the counterbore is as deep, so the cap sits flush. Range 2 to 3 mm.", False),
 ("wall", "2.5 mm", "Sleeve wall thickness. Range 2 to 4 mm.", False),
 ("ledge", "2 mm", "Width of the ledge the cap rests on inside the flange. Range 1.5 to 3 mm.", False),
]
for n, e, cm, f in P: add("parameters.add", name=n, expression=e, comment=cm, favorite=f)
D = [
 ("r_out", "(hole_d - hole_clear)/2", "Derived: sleeve outside radius."),
 ("r_in", "r_out - wall", "Derived: sleeve bore radius."),
 ("r_flange", "hole_d/2 + flange_lap", "Derived: flange outside radius."),
 ("r_seat", "r_in + ledge", "Derived: counterbore radius the cap drops into."),
 ("z_seat", "flange_t - cap_t", "Derived: height of the ledge the cap rests on."),
 ("cap_r", "r_seat - cap_clear/2", "Derived: cap radius."),
]
for n, e, cm in D: add("parameters.add", name=n, expression=e, comment=cm)

# Sleeve: half-section on YZ (sketch x = world Y = radius, sketch y = world Z), revolved about Z.
add("sketch.create", plane="YZ", name="Sleeve Section")
add("sketch.line", closed=True, points=[
    ["r_in", "-desk_t"], ["r_out", "-desk_t"], ["r_out", "0 mm"], ["r_flange", "0 mm"], ["r_flange", "flange_t"],
    ["r_seat", "flange_t"], ["r_seat", "z_seat"], ["r_in", "z_seat"]])
add("sketch.finish")
add("solid.revolve", sketch="Sleeve Section", axis="Z", name="Sleeve", body_name="Sleeve")
# Cap: a disc on the ledge, flush with the flange top, with a slot from its rim to its centre.
add("sketch.create", plane="XY", name="Cap Outline", offset="z_seat")
add("sketch.circle.center", center=["0 mm", "0 mm"], diameter="2*cap_r")
add("sketch.finish")
add("solid.extrude", sketch="Cap Outline", distance="cap_t", name="Cap Disc", body_name="Cap")
add("sketch.create", plane="XY", name="Cable Slot Outline", offset="z_seat")
add("sketch.slot.center_to_center", p0=["0 mm", "0 mm"], p1=["cap_r + slot_w/2 + 1 mm", "0 mm"], width="slot_w")
add("sketch.finish")
add("solid.extrude", sketch="Cable Slot Outline", distance="cap_t", operation="cut", targets=["Cap"], name="Cable Slot")
# both print flange-top or cap-top down: the flat faces that show on the desk
add("body.print_face", body="Sleeve", point=[0, 32, 4])
add("body.print_face", body="Cap", point=[0, -20, 4])
add("inspect.interference")
json.dump({"commands": c}, open(sys.argv[1] if len(sys.argv) > 1 else "build.json", "w"), indent=1)
