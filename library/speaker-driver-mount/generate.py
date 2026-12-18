"""Writes build.json for speaker-driver-mount. Edit this, not build.json."""
import json, sys
c = []
def add(cmd, **p): c.append({"command": cmd, "params": p})
P = [
 # driver: Dayton Audio DMA70-4, from the Parts Express listing (295-584), inches converted to mm
 ("drv_flange", "69.85 mm", "Driver square flange side, 2.75 in (Parts Express 295-584). Range 68 to 100 mm.", True),
 ("drv_cutout", "63.75 mm", "Baffle cutout diameter, 2.51 in (Parts Express 295-584). Range 45 to 66 mm (must stay inside the flange recess).", True),
 ("drv_depth", "38.35 mm", "Driver depth, 2.51 in listed as 1.51 in (Parts Express 295-584). Range 25 to 60 mm.", False),
 ("drv_bolt_circle", "83.82 mm", "Mounting hole circle, 3.3 in (Parts Express 295-584; unit not stated there, read as inches). Range 76 to 86 mm (holes must clear the cutout and stay on the recess floor).", True),
 ("drv_flange_t", "3 mm", "Driver flange thickness. NOT on the datasheet: measure your driver. Range 2 to 3.5 mm (the floor under the recess must stay at least 1 mm).", True),
 ("pocket_gap", "0.3 mm", "Clearance per side around the flange in its recess. Range 0.1 to 0.6 mm.", True),
 ("basket_gap", "0.5 mm", "Radial keep-out allowance used for the driver envelope inside the cutout. Range 0.3 to 1.5 mm.", False),
 ("baffle_t", "5 mm", "Baffle thickness. Range 4.5 to 8 mm.", True),
 ("baffle_margin", "8 mm", "Baffle material outside the mounting holes. Range 5 to 15 mm.", False),
 ("insert_hole_d", "4.0 mm", "Hole for the M3 x 5.7 heat-set insert, D3 (CNC Kitchen table). Range 3.8 to 4.4 mm.", False),
 ("insert_len", "5.7 mm", "Insert length (CNC Kitchen table). Range 3 to 6 mm.", False),
 ("boss_wall", "2 mm", "Wall around each insert hole; maker's minimum 1.6 mm. Range 1.6 to 3 mm.", False),
]
for n, e, cm, f in P: add("parameters.add", name=n, expression=e, comment=cm, favorite=f)
D = [
 ("hole_off", "drv_bolt_circle/2/sqrt(2)", "Derived: X and Y offset of each mounting hole on the 45 degree diagonals."),
 ("baffle_w", "max(drv_flange + 2*pocket_gap, 2*hole_off + 2*boss_wall + insert_hole_d) + 2*baffle_margin", "Derived: square baffle size."),
 ("floor_t", "baffle_t - drv_flange_t", "Derived: baffle left under the flange recess."),
 ("insert_depth", "insert_len + 0.5 mm", "Derived: insert hole depth from the recess floor."),
 ("boss_h", "max(0.5 mm, insert_depth + 1 mm - floor_t)", "Derived: boss height behind the baffle so 1 mm remains under each insert hole."),
 ("boss_od", "insert_hole_d + 2*boss_wall", "Derived: boss diameter."),
]
for n, e, cm in D: add("parameters.add", name=n, expression=e, comment=cm)
# baffle plate, front face at z = baffle_t
add("sketch.create", plane="XY", name="Baffle Outline")
add("sketch.draw.dimensioned", command="sketch.rectangle.center", params={"center": [0, 0], "corner": [40, 40]},
    dimensions={"width": "baffle_w", "height": "baffle_w"})
add("sketch.finish")
add("solid.extrude", distance="baffle_t", name="Baffle", body_name="Baffle")
# flush recess for the flange
add("sketch.create", plane="XY", name="Flange Recess", offset="baffle_t")
add("sketch.draw.dimensioned", command="sketch.rectangle.center", params={"center": [0, 0], "corner": [30, 30]},
    dimensions={"width": "drv_flange + 2*pocket_gap", "height": "drv_flange + 2*pocket_gap"})
add("sketch.finish")
add("solid.extrude", sketch="Flange Recess", operation="cut", distance="drv_flange_t", direction="negative", name="Flange Recess", targets=["Baffle"])
# driver cutout
add("sketch.create", plane="XY", name="Driver Cutout", offset="baffle_t")
add("sketch.circle.center", center=[0, 0], diameter="drv_cutout")
add("sketch.finish")
add("solid.extrude", sketch="Driver Cutout", operation="cut", through_all=True, direction="negative", name="Driver Cutout", targets=["Baffle"])
# insert bosses behind the baffle
add("sketch.create", plane="XY", name="Boss Profiles")
for sx, sy in ((1, 1), (-1, 1), (-1, -1), (1, -1)):
    add("sketch.circle.center", center=[f"{'' if sx > 0 else '-'}hole_off", f"{'' if sy > 0 else '-'}hole_off"], diameter="boss_od")
add("sketch.finish")
add("solid.extrude", sketch="Boss Profiles", distance="boss_h", direction="negative", operation="join", targets=["Baffle"], name="Insert Bosses")
for i, (sx, sy) in enumerate(((1, 1), (-1, 1), (-1, -1), (1, -1)), 1):
    add("solid.hole", position=[f"{'' if sx > 0 else '-'}hole_off", f"{'' if sy > 0 else '-'}hole_off", "floor_t"],
        diameter="insert_hole_d", depth="insert_depth", type="simple", name=f"Insert Hole {i}", targets=["Baffle"])
# driver envelope: flange plus a basket that passes through the cutout
add("sketch.create", plane="XY", name="Driver Flange Envelope", offset="floor_t")
add("sketch.draw.dimensioned", command="sketch.rectangle.center", params={"center": [0, 0], "corner": [30, 30]},
    dimensions={"width": "drv_flange", "height": "drv_flange"})
add("sketch.finish")
add("solid.extrude", sketch="Driver Flange Envelope", distance="drv_flange_t", name="Driver Flange", body_name="Driver Envelope")
add("sketch.create", plane="XY", name="Driver Basket Envelope", offset="floor_t")
add("sketch.circle.center", center=[0, 0], diameter="drv_cutout - 2*basket_gap")
add("sketch.finish")
add("solid.extrude", sketch="Driver Basket Envelope", distance="drv_depth - drv_flange_t", direction="negative",
    operation="join", targets=["Driver Envelope"], name="Driver Basket")
add("body.print_face", body="Baffle", point=[0, 40, 5])
add("inspect.interference")
json.dump({"commands": [x for x in c]}, open(sys.argv[1] if len(sys.argv) > 1 else "build.json", "w"), indent=1)
