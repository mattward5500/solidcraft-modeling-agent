import json, sys
N = 6
c = []
def add(cmd, **p): c.append({"command": cmd, "params": p})
P = [
 ("peg_d","5 mm","Nominal pin diameter the holes are tested against. Range 3 to 10 mm.",True),
 ("tab_w","4 mm","Nominal tab thickness the slots are tested against. Range 2 to 8 mm.",True),
 ("tab_len","10 mm","Nominal tab width across the slot. Range 6 to 16 mm.",False),
 ("clearance_start","0.1 mm","Diametral (total) clearance of the tightest hole and slot. Range 0 to 0.3 mm.",True),
 ("clearance_step","0.1 mm","Clearance added at each of the 6 steps. Range 0.05 to 0.2 mm.",True),
 ("plate_t","4 mm","Coupon thickness, the length of fit tested. Range 3 to 8 mm.",False),
 ("gap","4 mm","Material between neighbouring openings and to the edge. Range 3 to 8 mm.",False),
]
for n,e,cm,f in P: add("parameters.add", name=n, expression=e, comment=cm, favorite=f)
add("parameters.add", name="clearance_max", expression="clearance_start + 5*clearance_step", comment="Derived: clearance of the loosest step.")
add("parameters.add", name="pitch", expression="max(peg_d, tab_w) + clearance_max + gap", comment="Derived: spacing between steps along the coupon.")
add("parameters.add", name="row_pitch", expression="max(peg_d, tab_len) + clearance_max + gap", comment="Derived: spacing between the hole row and the slot row.")
add("parameters.add", name="plate_l", expression="6*pitch + gap", comment="Derived: coupon length.")
add("parameters.add", name="plate_w", expression="2*row_pitch + gap", comment="Derived: coupon width.")
# plate
add("sketch.create", plane="XY", name="Coupon Outline")
add("sketch.draw.dimensioned", command="sketch.rectangle.center", params={"center":[0,0],"corner":[30,20]}, dimensions={"width":"plate_l","height":"plate_w"})
add("sketch.finish")
add("solid.extrude", distance="plate_t", name="Coupon", body_name="Coupon")
add("solid.fillet", edges=[[30.8,16.6,2],[-30.8,16.6,2],[30.8,-16.6,2],[-30.8,-16.6,2]], radius="2 mm", name="Coupon Corners")
# holes
add("sketch.create", plane="XY", name="Hole Ladder", offset="plate_t")
for k in range(N):
    add("sketch.circle.center", center=[f"({k} - 2.5)*pitch", "row_pitch/2"], diameter=f"peg_d + clearance_start + {k}*clearance_step")
add("sketch.finish")
add("solid.extrude", sketch="Hole Ladder", operation="cut", through_all=True, direction="negative", name="Holes", targets=["Coupon"])
# slots
add("sketch.create", plane="XY", name="Slot Ladder", offset="plate_t")
for k in range(N):
    add("sketch.draw.dimensioned", command="sketch.rectangle.center",
        params={"center":[f"({k} - 2.5)*pitch", "-row_pitch/2"], "corner":[(k - 2.5)*9.6 + 2, -7.3 + 5]},
        dimensions={"width":f"tab_w + clearance_start + {k}*clearance_step","height":f"tab_len + clearance_start + {k}*clearance_step"})
add("sketch.finish")
add("solid.extrude", sketch="Slot Ladder", operation="cut", through_all=True, direction="negative", name="Slots", targets=["Coupon"])
# index mark at the tightest end
add("sketch.create", plane="XY", name="Tight End Mark", offset="plate_t")
add("sketch.circle.center", center=["-2.5*pitch", 0], diameter=2)
add("sketch.dimension", entities=["c1"], type="diameter", value="2 mm")
add("sketch.finish")
add("solid.extrude", sketch="Tight End Mark", operation="cut", distance="0.6 mm", direction="negative", name="Tight End Mark", targets=["Coupon"])
# test pin and tab, beside the coupon
add("sketch.create", plane="XY", name="Test Pin Profile")
add("sketch.circle.center", center=["-plate_l/2 + peg_d/2", "-plate_w/2 - gap - peg_d/2"], diameter="peg_d")
add("sketch.finish")
add("solid.extrude", sketch="Test Pin Profile", distance="plate_t + 6 mm", name="Test Pin", body_name="Test Pin")
add("sketch.create", plane="XY", name="Test Tab Profile")
add("sketch.draw.dimensioned", command="sketch.rectangle.center",
    params={"center":["-plate_l/2 + peg_d + gap + tab_w/2", "-plate_w/2 - gap - tab_len/2"], "corner":[-23, -20]},
    dimensions={"width":"tab_w","height":"tab_len"})
add("sketch.finish")
add("solid.extrude", sketch="Test Tab Profile", distance="plate_t + 6 mm", name="Test Tab", body_name="Test Tab")
add("body.print_face", body="Coupon", point=[0, 0, 0])
add("body.print_face", body="Test Pin", point=[-28.3, -23.1, 0])
add("body.print_face", body="Test Tab", point=[-19.8, -25.6, 0])
json.dump({"commands": c}, open(sys.argv[1], "w"), indent=1)
