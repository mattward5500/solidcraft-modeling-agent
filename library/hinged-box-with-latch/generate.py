"""Writes build.json for hinged-box-with-latch. Edit this, not build.json.

A shelled box and a flat lid joined by a five-knuckle pin hinge on one axis behind the back wall,
with an opening stop on the box knuckles and a cantilever snap latch at the front.

Coordinates: X along the box length, Y across it (the hinge is at +Y, the latch at -Y), Z up.
Sketches on YZ map sketch (x, y) to world (Y, Z) and are extruded along X.

The hinge axis sits behind the back wall at hinge_y and low enough (z_axis) that both knuckle
barrels come out flush with the lid's top face, so the lid prints flat, top face down.
"""
import json, sys
c = []
def add(cmd, **p): c.append({"command": cmd, "params": p})

P = [
 # the box and lid
 ("box_l", "80 mm", "Outside length of box and lid, along the hinge. Range 60 to 200 mm.", True),
 ("box_w", "60 mm", "Outside width of box and lid, front to back. Range 40 to 150 mm.", True),
 ("box_h", "40 mm", "Box height to the rim, lid not included. Range 25 to 120 mm.", True),
 ("wall", "2 mm", "Box wall and floor thickness. Range 1.6 to 4 mm.", True),
 ("corner_r", "6 mm", "Outside corner radius in plan. The hinge and latch sit on the straight sides between the corners. Range 5 to 15 mm.", False),
 ("lid_t", "3 mm", "Lid plate thickness. Keep it below knuckle_od/2. Range 2 to 3.4 mm.", True),
 # the hinge
 ("knuckle_od", "8 mm", "Hinge knuckle outside diameter. Range 7 to 12 mm.", True),
 ("pin_d", "3 mm", "Hinge pin diameter: a printed pin, a 3 mm steel rod, or 1.75 mm filament. Range 1.75 to 4 mm.", True),
 ("pin_clear", "0.2 mm", "Radial clearance between the pin and the lid knuckles, which turn on it. Take it from the fit-test-coupon. Range 0.1 to 0.4 mm.", True),
 ("pin_hold", "0.05 mm", "Radial clearance between the pin and the box knuckles, which hold it: tight so the pin stays put. Range 0 to 0.15 mm.", False),
 ("knuckle_gap", "0.3 mm", "Axial gap between neighbouring knuckles. Range 0.2 to 0.6 mm.", True),
 ("hinge_gap", "0.4 mm", "Radial gap between the knuckle barrels and the box back wall. Range 0.2 to 0.8 mm.", False),
 ("open_angle", "105 deg", "Angle the lid opens to before it lands on the stops. Range 95 to 135 deg.", True),
 ("stop_t", "2.5 mm", "Thickness of each opening stop. Range 2 to 4 mm.", False),
 # the latch
 ("latch_w", "12 mm", "Latch arm and catch width. Range 8 to 20 mm.", True),
 ("beam_len", "10 mm", "Free arm length, from the lid underside to the hook's retention face. Range 8 to 14 mm.", True),
 ("beam_t", "1.6 mm", "Arm thickness in the bending direction. Range 1.2 to 2.4 mm.", True),
 ("hook_depth", "1 mm", "How far the hook reaches in toward the box (the undercut). Range 0.6 to 1.5 mm.", True),
 ("lead_in_angle", "30 deg", "Hook lead-in face angle from the arm axis. Range 20 to 45 deg.", False),
 ("slot_clear", "0.3 mm", "Clearance between the arm and the catch ridge. Take it from the fit-test-coupon. Range 0.1 to 0.5 mm.", True),
 ("snap_gap", "0.2 mm", "Vertical play between hook and catch ridge when latched. Range 0.1 to 0.5 mm.", True),
]
for n, e, cm, f in P: add("parameters.add", name=n, expression=e, comment=cm, favorite=f)
D = [
 ("hook_land", "0.6 mm", "Fixed layout constant: flat land on the hook between its two faces."),
 ("stop_land", "4 mm", "Fixed layout constant: length of lid edge that rests on each stop."),
 ("stop_ov", "0.5 mm", "Fixed layout constant: how far each stop's root pad sinks into its knuckle barrel."),
 ("half_w", "box_w/2", "Derived: Y of the back wall's outer face (and -half_w for the front)."),
 ("knuckle_r", "knuckle_od/2", "Derived: knuckle barrel radius."),
 ("hinge_y", "half_w + hinge_gap + knuckle_r", "Derived: hinge axis Y, behind the back wall."),
 ("z_axis", "box_h + lid_t - knuckle_r", "Derived: hinge axis Z, so the barrel tops are flush with the lid top."),
 ("hinge_len", "box_l - 2*corner_r", "Derived: hinge length, the straight part of the back wall."),
 ("knuckle_l", "(hinge_len - 4*knuckle_gap)/5", "Derived: length of each of the five knuckles (box 1, 3, 5; lid 2, 4)."),
 ("web_drop", "hinge_gap + knuckle_r", "Derived: depth of the 45 degree support under the box knuckle web."),
 ("stop_h", "hinge_gap + knuckle_r + stop_land", "Derived: length of each stop face, from its root to past the lid edge."),
 ("ridge_p", "hook_depth + 0.5 mm", "Derived: catch ridge projection from the front wall, so the hook tip clears the wall by 0.5 mm + slot_clear."),
 ("z_ret", "box_h - beam_len", "Derived: height of the hook's retention face."),
 ("z_tip", "z_ret - hook_land - hook_depth/tan(lead_in_angle)", "Derived: arm tip height."),
 ("arm_in", "-(half_w + ridge_p + slot_clear)", "Derived: Y of the arm's inner face."),
 ("engagement", "hook_depth - slot_clear", "Derived, for checking: how far the hook overlaps the catch ridge when latched."),
 ("insert_strain_pct", "150 * beam_t * engagement / beam_len^2", "Derived, for checking: peak bending strain at the arm root in percent while it snaps over, 1.5*t*y/L^2."),
]
for n, e, cm in D: add("parameters.add", name=n, expression=e, comment=cm)

def rounded(name, z):
    add("sketch.create", plane="XY", name=name, **({"offset": z} if z else {}))
    add("sketch.rectangle.rounded", p0=["-box_l/2", "-half_w"], p1=["box_l/2", "half_w"], radius="corner_r")
    add("sketch.finish")

def yz(name, points=None, circle=None, offset=None):
    add("sketch.create", plane="YZ", name=name, **({"offset": offset} if offset else {}))
    if points:
        add("sketch.line", closed=True, points=points)
    if circle:
        add("sketch.circle.center", center=circle[0], diameter=circle[1])
    add("sketch.finish")

def xy_rects(name, z, rects):
    add("sketch.create", plane="XY", name=name, offset=z)
    for x0, x1, y0, y1 in rects:
        add("sketch.rectangle.two_point", p0=[x0, y0], p1=[x1, y1])
    add("sketch.finish")

# ---- box: rounded outline, extruded and shelled open at the top
rounded("Box Outline", None)
add("solid.extrude", sketch="Box Outline", distance="box_h", name="Box Block", body_name="Box")
add("solid.shell", body="Box", faces=[[0, 0, 40]], thickness="wall", name="Box Shell")

# ---- box half of the hinge: barrel, web to the back wall with a 45 degree underside, opening stop.
# All three run the full hinge length; the lid's knuckle slots are cut out of them afterwards.
AX = ["hinge_y", "z_axis"]
yz("Box Web Profile", points=[["half_w", "z_axis - knuckle_r - web_drop"], ["hinge_y", "z_axis - knuckle_r"],
                              ["hinge_y", "box_h"], ["half_w", "box_h"]])
add("solid.extrude", sketch="Box Web Profile", distance="hinge_len", direction="symmetric", operation="join", targets=["Box"], name="Box Web")
yz("Box Barrel Profile", circle=(AX, "knuckle_od"))
add("solid.extrude", sketch="Box Barrel Profile", distance="hinge_len", direction="symmetric", operation="join", targets=["Box"], name="Box Barrel")
# Opening stop: its face is where the lid's top face lies when the lid has turned open_angle about the
# axis, so the lid's back edge lands flat on it. In (s along the face, r out from it) with the unit
# vectors n = (sin, cos)(open_angle) and t = (-cos, sin)(open_angle), the profile is the strip
# s in [-stop_ov, stop_h], r in [0, stop_t] plus a root pad s in [-stop_ov, stop_ov], r in [-stop_ov, 0]
# sunk inside the barrel. Every point stays behind the axis, clear of the closed lid.
def sp(s, r):
    return [f"hinge_y + (knuckle_r + {r})*sin(open_angle) - ({s})*cos(open_angle)",
            f"z_axis + (knuckle_r + {r})*cos(open_angle) + ({s})*sin(open_angle)"]
yz("Opening Stop Profile", points=[sp("-stop_ov", "-stop_ov"), sp("stop_ov", "-stop_ov"), sp("stop_ov", "0 mm"),
                                   sp("stop_h", "0 mm"), sp("stop_h", "stop_t"), sp("-stop_ov", "stop_t")])
add("solid.extrude", sketch="Opening Stop Profile", distance="hinge_len", direction="symmetric", operation="join", targets=["Box"], name="Opening Stop")
FAR = "hinge_y + 3*knuckle_od + 10 mm"
ZCUT = "z_axis - knuckle_r - web_drop - 1 mm"
xy_rects("Lid Knuckle Slots", ZCUT, [
    ("-hinge_len/2 + knuckle_l", "-hinge_len/2 + 2*knuckle_l + 2*knuckle_gap", "half_w", FAR),
    ("-hinge_len/2 + 3*knuckle_l + 2*knuckle_gap", "-hinge_len/2 + 4*knuckle_l + 4*knuckle_gap", "half_w", FAR)])
add("solid.extrude", sketch="Lid Knuckle Slots", operation="cut", through_all=True, targets=["Box"], name="Box Knuckle Split")
yz("Box Pin Hole Profile", circle=(AX, "pin_d + 2*pin_hold"))
add("solid.extrude", sketch="Box Pin Hole Profile", distance="hinge_len + 2 mm", direction="symmetric", operation="cut", targets=["Box"], name="Box Pin Hole")

# ---- latch catch: a ridge on the front wall under the rim; its square underside is the retention face
yz("Catch Ridge Profile", points=[["-half_w", "z_ret + snap_gap"], ["-half_w", "box_h"],
                                  ["-(half_w + ridge_p)", "box_h"], ["-(half_w + ridge_p)", "z_ret + snap_gap"]])
add("solid.extrude", sketch="Catch Ridge Profile", distance="latch_w", direction="symmetric", operation="join", targets=["Box"], name="Catch Ridge")

# ---- lid: plate on the rim, then its two knuckles
rounded("Lid Outline", "box_h")
add("solid.extrude", sketch="Lid Outline", distance="lid_t", name="Lid Plate", body_name="Lid")
yz("Lid Web Profile", points=[["half_w", "box_h"], ["hinge_y", "box_h"], ["hinge_y", "box_h + lid_t"], ["half_w", "box_h + lid_t"]])
add("solid.extrude", sketch="Lid Web Profile", distance="hinge_len", direction="symmetric", operation="join", targets=["Lid"], name="Lid Web")
yz("Lid Barrel Profile", circle=(AX, "knuckle_od"))
add("solid.extrude", sketch="Lid Barrel Profile", distance="hinge_len", direction="symmetric", operation="join", targets=["Lid"], name="Lid Barrel")
xy_rects("Box Knuckle Slots", ZCUT, [
    ("-hinge_len/2 - 5 mm", "-hinge_len/2 + knuckle_l + knuckle_gap", "half_w", FAR),
    ("-hinge_len/2 + 2*knuckle_l + knuckle_gap", "-hinge_len/2 + 3*knuckle_l + 3*knuckle_gap", "half_w", FAR),
    ("-hinge_len/2 + 4*knuckle_l + 3*knuckle_gap", "hinge_len/2 + 5 mm", "half_w", FAR)])
add("solid.extrude", sketch="Box Knuckle Slots", operation="cut", through_all=True, targets=["Lid"], name="Lid Knuckle Split")
yz("Lid Pin Hole Profile", circle=(AX, "pin_d + 2*pin_clear"))
add("solid.extrude", sketch="Lid Pin Hole Profile", distance="hinge_len + 2 mm", direction="symmetric", operation="cut", targets=["Lid"], name="Lid Pin Hole")

# ---- latch arm on the lid: a tab out past the front edge, then one closed arm-and-hook profile
yz("Latch Tab Profile", points=[["arm_in - beam_t", "box_h"], ["-half_w", "box_h"], ["-half_w", "box_h + lid_t"], ["arm_in - beam_t", "box_h + lid_t"]])
add("solid.extrude", sketch="Latch Tab Profile", distance="latch_w", direction="symmetric", operation="join", targets=["Lid"], name="Latch Tab")
yz("Latch Arm Profile", points=[
    ["arm_in - beam_t", "box_h"],
    ["arm_in", "box_h"],
    ["arm_in", "z_ret"],
    ["arm_in + hook_depth", "z_ret"],
    ["arm_in + hook_depth", "z_ret - hook_land"],
    ["arm_in", "z_tip"],
    ["arm_in - beam_t", "z_tip"],
])
add("solid.extrude", sketch="Latch Arm Profile", distance="latch_w", direction="symmetric", operation="join", targets=["Lid"], name="Latch Arm")

# ---- hinge pin, one length of the whole hinge
yz("Pin Profile", circle=(AX, "pin_d"))
add("solid.extrude", sketch="Pin Profile", distance="hinge_len", direction="symmetric", name="Hinge Pin", body_name="Hinge Pin")

add("body.print_face", body="Box", point=[0, 0, 0])
add("body.print_face", body="Lid", point=[0, 0, 43])
add("inspect.interference")
json.dump({"commands": c}, open(sys.argv[1] if len(sys.argv) > 1 else "build.json", "w"), indent=1)
