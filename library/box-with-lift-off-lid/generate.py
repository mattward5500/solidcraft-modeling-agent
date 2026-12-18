"""Writes build.json for box-with-lift-off-lid. Edit this, not build.json.

Every size comes from one section through the wall: the box wall, the fit gap, the lip and the
lid all sit at offsets from the outer outline, so the lip always clears the box by fit_gap.
"""
import json, sys
c = []
def add(cmd, **p): c.append({"command": cmd, "params": p})

P = [
 ("box_l", "80 mm", "Outside length of box and lid. Range 40 to 200 mm.", True),
 ("box_w", "60 mm", "Outside width of box and lid. Range 30 to 150 mm.", True),
 ("box_h", "40 mm", "Box height to the rim, lid not included. Range 20 to 120 mm.", True),
 ("wall", "2 mm", "Box wall and floor thickness. Range 1.2 to 4 mm.", True),
 ("corner_r", "6 mm", "Outside corner radius in plan. Keep it above wall + 1 mm and below box_w/2. Range 5 to 20 mm.", True),
 ("lid_t", "2.4 mm", "Lid plate thickness. Range 1.6 to 4 mm.", False),
 ("lip_h", "6 mm", "Depth the lid lip reaches into the box. Range 3 to 12 mm.", True),
 ("lip_t", "1.6 mm", "Lid lip wall thickness. Range 1.2 to 3 mm.", False),
 ("fit_gap", "0.2 mm", "Clearance per side between the lip and the box wall. Take it from fit-test-coupon (half its diametral slip-fit clearance). Range 0.05 to 0.5 mm.", True),
 ("lead_in", "0.5 mm", "45 degree chamfer on the lip's leading edge that guides the lid in. Range 0.2 to 1 mm.", False),
]
for n, e, cm, f in P: add("parameters.add", name=n, expression=e, comment=cm, favorite=f)
D = [
 ("lip_out", "wall + fit_gap", "Derived: inset of the lip's outer face from the outside outline."),
 ("lip_in", "lip_out + lip_t", "Derived: inset of the lip's inner face from the outside outline."),
 ("lip_out_r", "corner_r - lip_out", "Derived: lip outer corner radius, the box's inner radius less fit_gap, so the gap is even all round."),
 ("lip_in_r", "max(corner_r - lip_in, 0.5 mm)", "Derived: lip inner corner radius, kept at 0.5 mm or more."),
]
for n, e, cm in D: add("parameters.add", name=n, expression=e, comment=cm)

def outline(name, inset, radius, z):
    add("sketch.create", plane="XY", name=name, **({"offset": z} if z else {}))
    # corners placed by expressions and the radius dimensioned: the sketch is fully constrained
    add("sketch.rectangle.rounded", p0=[f"-box_l/2 + {inset}", f"-box_w/2 + {inset}"], p1=[f"box_l/2 - {inset}", f"box_w/2 - {inset}"], radius=radius)
    add("sketch.finish")

# box: rounded outline, extruded and shelled open at the top
outline("Box Outline", "0 mm", "corner_r", None)
add("solid.extrude", sketch="Box Outline", distance="box_h", name="Box Block", body_name="Box")
add("solid.shell", body="Box", faces=[[0, 0, 40]], thickness="wall", name="Box Shell")
# lid plate sitting on the rim
outline("Lid Outline", "0 mm", "corner_r", "box_h")
add("solid.extrude", sketch="Lid Outline", distance="lid_t", name="Lid Plate", body_name="Lid")
# lip hanging below the plate, inset from the box's inner wall by fit_gap
outline("Lip Outer", "lip_out", "lip_out_r", "box_h")
add("solid.extrude", sketch="Lip Outer", distance="lip_h", direction="negative", operation="join", targets=["Lid"], name="Lip")
outline("Lip Inner", "lip_in", "lip_in_r", "box_h")
add("solid.extrude", sketch="Lip Inner", distance="lip_h", direction="negative", operation="cut", targets=["Lid"], name="Lip Hollow")
add("solid.chamfer", body="Lid", edges=[[0, -27.8, 34]], distance="lead_in", name="Lip Lead-in")
add("body.print_face", body="Box", point=[0, 0, 0])
add("body.print_face", body="Lid", point=[0, 0, 42.4])
add("inspect.interference")
json.dump({"commands": c}, open(sys.argv[1] if len(sys.argv) > 1 else "build.json", "w"), indent=1)
