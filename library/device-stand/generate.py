"""Writes build.json for device-stand. Edit this, not build.json.

A stand that holds a phone or small tablet leaning back at a set angle. The whole side outline
(front lip, floor, slanted back support, rear leg and tail) is one closed profile extruded to the
stand's width, so the part prints on its side and the back support's bending stress runs along the
layers. A triangular window between the back support, rear leg and floor saves plastic, and a notch
through the lip lets a cable out the front.
"""
import json, sys
c = []
def add(cmd, **p): c.append({"command": cmd, "params": p})

P = [
 # device
 ("lean", "65 deg", "Lean of the device back from horizontal. Range 50 to 75 deg.", True),
 ("device_t", "12 mm", "Device thickness, case included. Range 6 to 20 mm.", True),
 ("slot_clear", "1 mm", "Gap between the device and the slot, across the slot. Loose on purpose so the device drops in; start from fit-test-coupon's slip fit. Range 0.4 to 3 mm.", True),
 ("back_h", "70 mm", "Height of the back support's top above the table. Range 50 to 120 mm.", True),
 # body
 ("stand_w", "70 mm", "Stand width (X), the extrusion length of the whole profile. Range 50 to 120 mm.", True),
 ("wall", "4 mm", "Thickness of the front lip, back support and rear leg. Range 3 to 6 mm.", True),
 ("base_t", "4 mm", "Floor thickness. Range 3 to 6 mm.", False),
 ("lip_h", "10 mm", "Front lip height above the floor. Keep it above device_t*cos(lean). Range 6 to 20 mm.", True),
 ("tail", "15 mm", "Base length behind the rear leg; resists tipping back. Range 5 to 40 mm.", True),
 ("notch_w", "14 mm", "Width of the cable notch through the lip and floor. Range 8 to 20 mm.", False),
]
for n, e, cm, f in P: add("parameters.add", name=n, expression=e, comment=cm, favorite=f)
D = [
 ("slot_w", "device_t + slot_clear", "Derived: slot width across the slot."),
 ("y0", "wall + slot_w / sin(lean)", "Derived: where the back support's front face meets the floor."),
 ("sup_l", "(back_h - base_t) / sin(lean)", "Derived: length of the back support's front face."),
 ("y_top", "y0 + sup_l * cos(lean)", "Derived: Y of the back support's top front corner."),
 ("y_leg", "y_top + wall * sin(lean)", "Derived: Y of the support's top back corner, the rear leg's back face."),
 ("z_leg", "back_h - wall * cos(lean)", "Derived: Z of the support's top back corner."),
 ("y_back", "y0 + wall / sin(lean)", "Derived: where the back support's back face meets the floor."),
 ("win_h", "(y_leg - wall - y_back) * tan(lean)", "Derived: height of the window against the rear leg."),
]
for n, e, cm in D: add("parameters.add", name=n, expression=e, comment=cm)

# Side outline on YZ (sketch x = world Y from the front, sketch y = world Z), extruded symmetric along X.
# Order: front bottom, tail bottom, tail top, rear leg foot, support top back, support top front,
# slot floor at the support, slot floor at the lip, lip top back, lip top front.
add("sketch.create", plane="YZ", name="Stand Side Profile")
add("sketch.line", closed=True, points=[
    ["0 mm", "0 mm"],
    ["y_leg + tail", "0 mm"],
    ["y_leg + tail", "base_t"],
    ["y_leg", "base_t"],
    ["y_leg", "z_leg"],
    ["y_top", "back_h"],
    ["y0", "base_t"],
    ["wall", "base_t"],
    ["wall", "base_t + lip_h"],
    ["0 mm", "base_t + lip_h"],
])
add("sketch.finish")
add("solid.extrude", sketch="Stand Side Profile", distance="stand_w", direction="symmetric", name="Stand Body", body_name="Device Stand")

# Window between the back support's back face, the rear leg's front face and the floor.
add("sketch.create", plane="YZ", name="Window")
add("sketch.line", closed=True, points=[
    ["y_back", "base_t"],
    ["y_leg - wall", "base_t"],
    ["y_leg - wall", "base_t + win_h"],
])
add("sketch.finish")
add("solid.extrude", sketch="Window", distance="stand_w + 2 mm", direction="symmetric", operation="cut", targets=["Device Stand"], name="Window")

# Cable notch through the lip and the floor in front of the back support. XY: sketch (x, y) = world (X, Y).
add("sketch.create", plane="XY", name="Cable Notch")
add("sketch.line", closed=True, points=[
    ["-notch_w / 2", "-1 mm"],
    ["notch_w / 2", "-1 mm"],
    ["notch_w / 2", "y0"],
    ["-notch_w / 2", "y0"],
])
add("sketch.finish")
add("solid.extrude", sketch="Cable Notch", distance="base_t + lip_h + 1 mm", operation="cut", targets=["Device Stand"], name="Cable Notch")

add("body.print_face", body="Device Stand", point=[-35, 20, 2])
add("inspect.interference")
json.dump({"commands": c}, open(sys.argv[1] if len(sys.argv) > 1 else "build.json", "w"), indent=1)
