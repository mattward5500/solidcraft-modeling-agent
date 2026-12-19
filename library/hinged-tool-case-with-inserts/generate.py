"""Writes build.json (and exploded-build.json) for hinged-tool-case-with-inserts. Edit this, not build.json.

A tool case: a shelled bottom shell and a shelled lid joined by a five-knuckle pin hinge behind the
back wall, closed by two cantilever snap latches at the front, located by a lip on the lid that drops
inside the bottom shell's rim, and holding three removable organizer inserts on a grid.

The hinge and latch are the ones in hinged-box-with-latch (same profiles and parameter names), and
the latch arm is the snap-fit-latch arm. Here the lid is a deep shell, so the hinge axis sits on
the parting plane (z_axis = box_h) behind the back wall and the lid swings up and back about it.

Coordinates: X along the case (the hinge runs along X), Y across it (hinge at +Y, latches at -Y),
Z up from the bottom shell's underside. Sketches on YZ map sketch (x, y) to world (Y, Z).
"""
import json, sys
c = []
def add(cmd, **p): c.append({"command": cmd, "params": p})

P = [
 # inside size and walls
 ("inner_l", "200 mm", "Inside length of the bottom shell. Range 120 to 300 mm.", True),
 ("inner_w", "120 mm", "Inside width of the bottom shell, front to back. Range 80 to 200 mm.", True),
 ("inner_h", "48 mm", "Inside depth of the bottom shell, floor to rim. Range 30 to 80 mm.", True),
 ("lid_h", "20 mm", "Outside height of the lid shell. Range 12 to 40 mm.", True),
 ("wall", "2.4 mm", "Wall and floor thickness of both shells. Range 2 to 4 mm.", True),
 ("corner_r", "8 mm", "Outside corner radius in plan. Range 8 to 15 mm.", False),
 # the lid lip: alignment only
 ("lip_h", "5 mm", "How far the lid's locating lip drops inside the bottom shell. Range 3 to 8 mm.", False),
 ("lip_clear", "0.3 mm", "Clearance per side between the lip and the bottom shell's inside wall. Take it from the fit-test-coupon. Range 0.15 to 0.5 mm.", True),
 # the hinge (hinged-box-with-latch)
 ("knuckle_od", "10 mm", "Hinge knuckle outside diameter. Range 8 to 12 mm.", True),
 ("pin_d", "4 mm", "Printed hinge pin diameter. Range 3 to 5 mm.", True),
 ("pin_clear", "0.2 mm", "Radial clearance between the pin and the lid knuckles, which turn on it. Take it from the fit-test-coupon. Range 0.1 to 0.4 mm.", True),
 ("pin_hold", "0.05 mm", "Radial clearance between the pin and the bottom shell's knuckles, which hold it. Range 0 to 0.15 mm.", False),
 ("knuckle_gap", "0.3 mm", "Axial gap between neighbouring knuckles. Range 0.2 to 0.6 mm.", True),
 ("hinge_gap", "0.4 mm", "Radial gap between the knuckle barrels and the back walls. Range 0.2 to 0.8 mm.", False),
 # the latches (snap-fit-latch arm, hinged-box-with-latch catch)
 ("latch_w", "12 mm", "Latch arm and catch width. Range 8 to 20 mm.", True),
 ("beam_len", "12 mm", "Free arm length, from the parting plane to the hook's retention face. Range 10 to 16 mm.", True),
 ("beam_t", "2 mm", "Arm thickness in the bending direction. Range 1.6 to 2.4 mm.", True),
 ("hook_depth", "1 mm", "How far the hook reaches in toward the case (the undercut). Range 0.6 to 1.5 mm.", True),
 ("lead_in_angle", "30 deg", "Hook lead-in face angle from the arm axis. Range 20 to 45 deg.", False),
 ("slot_clear", "0.3 mm", "Clearance between the arm and the catch ridge. Take it from the fit-test-coupon. Range 0.1 to 0.5 mm.", True),
 ("snap_gap", "0.2 mm", "Vertical play between hook and catch ridge when latched. Range 0.1 to 0.5 mm.", True),
 # the insert grid
 ("cols", "3", "Grid cells along the case. Range 2 to 5.", True),
 ("rows", "2", "Grid cells front to back. Range 2 to 4.", True),
 ("insert_clear", "0.6 mm", "Total gap between neighbouring inserts, and twice the gap to the shell wall. Take it from the fit-test-coupon. Range 0.3 to 1 mm.", True),
 ("insert_wall", "1.6 mm", "Insert wall thickness. Range 1.2 to 2.4 mm.", False),
]
for n, e, cm, f in P: add("parameters.add", name=n, expression=e, comment=cm, favorite=f)
D = [
 ("hook_land", "0.6 mm", "Fixed layout constant: flat land on the hook between its two faces."),
 ("shelf_h", "3 mm", "Fixed layout constant: height of the shelf that ties the lip to the lid's inside wall."),
 ("lip_t", "1.6 mm", "Fixed layout constant: lip wall thickness."),
 ("insert_floor", "1.2 mm", "Fixed layout constant: insert floor thickness."),
 ("top_clear", "1 mm", "Fixed layout constant: gap between the insert tops and the lid lip."),
 ("box_l", "inner_l + 2*wall", "Derived: outside length of both shells."),
 ("box_w", "inner_w + 2*wall", "Derived: outside width of both shells."),
 ("box_h", "inner_h + wall", "Derived: height of the bottom shell's rim, the parting plane."),
 ("half_w", "box_w/2", "Derived: Y of the back wall's outer face (and -half_w for the front)."),
 ("knuckle_r", "knuckle_od/2", "Derived: knuckle barrel radius."),
 ("hinge_y", "half_w + hinge_gap + knuckle_r", "Derived: hinge axis Y, behind the back wall."),
 ("z_axis", "box_h", "Derived: hinge axis Z, on the parting plane, so the deep lid swings up and back clear of the bottom shell."),
 ("hinge_len", "box_l - 2*corner_r", "Derived: hinge length, the straight part of the back wall."),
 ("knuckle_l", "(hinge_len - 4*knuckle_gap)/5", "Derived: length of each of the five knuckles (bottom 1, 3, 5; lid 2, 4)."),
 ("web_drop", "hinge_gap + knuckle_r", "Derived: depth of the 45 degree support under the bottom shell's knuckle web."),
 ("ridge_p", "hook_depth + 0.5 mm", "Derived: catch ridge projection from the front wall, so the hook tip clears the wall."),
 ("z_ret", "box_h - beam_len", "Derived: height of the hook's retention face."),
 ("z_tip", "z_ret - hook_land - hook_depth/tan(lead_in_angle)", "Derived: arm tip height."),
 ("arm_in", "-(half_w + ridge_p + slot_clear)", "Derived: Y of the arm's inner face."),
 ("latch_x", "box_l/4", "Derived: X of each latch, a quarter of the length in from each end."),
 ("engagement", "hook_depth - slot_clear", "Derived, for checking: how far the hook overlaps the catch ridge when latched."),
 ("insert_strain_pct", "150 * beam_t * engagement / beam_len^2", "Derived, for checking: peak bending strain at the arm root in percent while it snaps over, 1.5*t*y/L^2."),
 ("pitch_x", "inner_l/cols", "Derived: grid pitch along the case."),
 ("pitch_y", "inner_w/rows", "Derived: grid pitch front to back."),
 ("insert_h", "inner_h - lip_h - top_clear", "Derived: insert height, so the lid lip clears the inserts by top_clear."),
 ("insert_r", "corner_r - wall - insert_clear/2", "Derived: insert outside corner radius, so a corner insert keeps insert_clear/2 from the shell's rounded inside corner."),
 ("x0", "-inner_l/2", "Derived: X of the inside front-left corner."),
 ("y0", "-inner_w/2", "Derived: Y of the inside front-left corner."),
]
for n, e, cm in D: add("parameters.add", name=n, expression=e, comment=cm)

def rounded(name, z, o="0 mm"):
    add("sketch.create", plane="XY", name=name, **({"offset": z} if z else {}))
    add("sketch.rectangle.rounded", p0=[f"-box_l/2 + ({o})", f"-half_w + ({o})"], p1=[f"box_l/2 - ({o})", f"half_w - ({o})"], radius=f"corner_r - ({o})")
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

# ---- bottom shell: rounded outline, extruded, then the cavity cut down to the floor
rounded("Bottom Outline", None)
add("solid.extrude", sketch="Bottom Outline", distance="box_h", name="Bottom Block", body_name="Bottom Shell")
rounded("Bottom Cavity Outline", "wall", "wall")
add("solid.extrude", sketch="Bottom Cavity Outline", distance="inner_h", operation="cut", targets=["Bottom Shell"], name="Bottom Cavity")

# ---- bottom half of the hinge: web with a 45 degree underside and the barrel, full length, then the lid's slots cut out
AX = ["hinge_y", "z_axis"]
yz("Bottom Web Profile", points=[["half_w", "z_axis - knuckle_r - web_drop"], ["hinge_y", "z_axis - knuckle_r"],
                                 ["hinge_y", "box_h"], ["half_w", "box_h"]])
add("solid.extrude", sketch="Bottom Web Profile", distance="hinge_len", direction="symmetric", operation="join", targets=["Bottom Shell"], name="Bottom Web")
yz("Bottom Barrel Profile", circle=(AX, "knuckle_od"))
add("solid.extrude", sketch="Bottom Barrel Profile", distance="hinge_len", direction="symmetric", operation="join", targets=["Bottom Shell"], name="Bottom Barrel")
FAR = "hinge_y + 3*knuckle_od + 10 mm"
ZCUT = "z_axis - knuckle_r - web_drop - 1 mm"
xy_rects("Lid Knuckle Slots", ZCUT, [
    ("-hinge_len/2 + knuckle_l", "-hinge_len/2 + 2*knuckle_l + 2*knuckle_gap", "half_w", FAR),
    ("-hinge_len/2 + 3*knuckle_l + 2*knuckle_gap", "-hinge_len/2 + 4*knuckle_l + 4*knuckle_gap", "half_w", FAR)])
add("solid.extrude", sketch="Lid Knuckle Slots", operation="cut", through_all=True, targets=["Bottom Shell"], name="Bottom Knuckle Split")
yz("Bottom Pin Hole Profile", circle=(AX, "pin_d + 2*pin_hold"))
add("solid.extrude", sketch="Bottom Pin Hole Profile", distance="hinge_len + 2 mm", direction="symmetric", operation="cut", targets=["Bottom Shell"], name="Bottom Pin Hole")

# ---- latch catches: a ridge on the front wall at each latch; its square underside is the retention face
for i, s in enumerate(("-", "")):
    yz(f"Catch Ridge Profile {i+1}", offset=f"{s}latch_x", points=[["-half_w", "z_ret + snap_gap"], ["-half_w", "box_h"],
                                  ["-(half_w + ridge_p)", "box_h"], ["-(half_w + ridge_p)", "z_ret + snap_gap"]])
    add("solid.extrude", sketch=f"Catch Ridge Profile {i+1}", distance="latch_w", direction="symmetric", operation="join", targets=["Bottom Shell"], name=f"Catch Ridge {i+1}")

# ---- lid: rounded outline on the rim, then the cavity cut up to the top
rounded("Lid Outline", "box_h")
add("solid.extrude", sketch="Lid Outline", distance="lid_h", name="Lid Block", body_name="Lid")
rounded("Lid Cavity Outline", "box_h", "wall")
add("solid.extrude", sketch="Lid Cavity Outline", distance="lid_h - wall", operation="cut", targets=["Lid"], name="Lid Cavity")
# locating lip: a ring that drops lip_h inside the bottom shell with lip_clear, tied to the lid's inside wall by a shelf
rounded("Lip Shelf Outline", "box_h", "wall")
add("solid.extrude", sketch="Lip Shelf Outline", distance="shelf_h", operation="join", targets=["Lid"], name="Lip Shelf")
rounded("Lip Outer Outline", "box_h - lip_h", "wall + lip_clear")
add("solid.extrude", sketch="Lip Outer Outline", distance="lip_h + shelf_h", operation="join", targets=["Lid"], name="Lip Outer")
rounded("Lip Inner Outline", "box_h - lip_h", "wall + lip_clear + lip_t")
add("solid.extrude", sketch="Lip Inner Outline", distance="lip_h + shelf_h", operation="cut", targets=["Lid"], name="Lip Inner")
# lid half of the hinge
yz("Lid Web Profile", points=[["half_w", "box_h"], ["hinge_y", "box_h"], ["hinge_y", "box_h + knuckle_r"], ["half_w", "box_h + knuckle_r"]])
add("solid.extrude", sketch="Lid Web Profile", distance="hinge_len", direction="symmetric", operation="join", targets=["Lid"], name="Lid Web")
yz("Lid Barrel Profile", circle=(AX, "knuckle_od"))
add("solid.extrude", sketch="Lid Barrel Profile", distance="hinge_len", direction="symmetric", operation="join", targets=["Lid"], name="Lid Barrel")
xy_rects("Bottom Knuckle Slots", ZCUT, [
    ("-hinge_len/2 - 5 mm", "-hinge_len/2 + knuckle_l + knuckle_gap", "half_w", FAR),
    ("-hinge_len/2 + 2*knuckle_l + knuckle_gap", "-hinge_len/2 + 3*knuckle_l + 3*knuckle_gap", "half_w", FAR),
    ("-hinge_len/2 + 4*knuckle_l + 3*knuckle_gap", "hinge_len/2 + 5 mm", "half_w", FAR)])
add("solid.extrude", sketch="Bottom Knuckle Slots", operation="cut", through_all=True, targets=["Lid"], name="Lid Knuckle Split")
yz("Lid Pin Hole Profile", circle=(AX, "pin_d + 2*pin_clear"))
add("solid.extrude", sketch="Lid Pin Hole Profile", distance="hinge_len + 2 mm", direction="symmetric", operation="cut", targets=["Lid"], name="Lid Pin Hole")

# ---- latch arms on the lid: a tab down the lid front, then the snap-fit-latch arm-and-hook profile
for i, s in enumerate(("-", "")):
    yz(f"Latch Tab Profile {i+1}", offset=f"{s}latch_x", points=[["arm_in - beam_t", "box_h"], ["-half_w", "box_h"], ["-half_w", "box_h + lid_h"], ["arm_in - beam_t", "box_h + lid_h"]])
    add("solid.extrude", sketch=f"Latch Tab Profile {i+1}", distance="latch_w", direction="symmetric", operation="join", targets=["Lid"], name=f"Latch Tab {i+1}")
    yz(f"Latch Arm Profile {i+1}", offset=f"{s}latch_x", points=[
        ["arm_in - beam_t", "box_h"], ["arm_in", "box_h"], ["arm_in", "z_ret"], ["arm_in + hook_depth", "z_ret"],
        ["arm_in + hook_depth", "z_ret - hook_land"], ["arm_in", "z_tip"], ["arm_in - beam_t", "z_tip"]])
    add("solid.extrude", sketch=f"Latch Arm Profile {i+1}", distance="latch_w", direction="symmetric", operation="join", targets=["Lid"], name=f"Latch Arm {i+1}")

# ---- hinge pin, printed, the whole hinge length
yz("Pin Profile", circle=(AX, "pin_d"))
add("solid.extrude", sketch="Pin Profile", distance="hinge_len", direction="symmetric", name="Hinge Pin", body_name="Hinge Pin")

# ---- organizer inserts on the grid: open trays, rounded to clear the shell's inside corners
def insert(name, cx0, cx1, cy0, cy1):
    """cells cx0..cx1 along X and cy0..cy1 front to back, as expressions"""
    xa, xb = f"x0 + ({cx0})*pitch_x + insert_clear/2", f"x0 + ({cx1})*pitch_x - insert_clear/2"
    ya, yb = f"y0 + ({cy0})*pitch_y + insert_clear/2", f"y0 + ({cy1})*pitch_y - insert_clear/2"
    add("sketch.create", plane="XY", name=f"{name} Outline", offset="wall")
    add("sketch.rectangle.rounded", p0=[xa, ya], p1=[xb, yb], radius="insert_r")
    add("sketch.finish")
    add("solid.extrude", sketch=f"{name} Outline", distance="insert_h", name=f"{name} Block", body_name=name)
    add("sketch.create", plane="XY", name=f"{name} Pocket Outline", offset="wall + insert_floor")
    add("sketch.rectangle.rounded", p0=[f"{xa} + insert_wall", f"{ya} + insert_wall"], p1=[f"{xb} - insert_wall", f"{yb} - insert_wall"], radius="insert_r - insert_wall")
    add("sketch.finish")
    add("solid.extrude", sketch=f"{name} Pocket Outline", distance="insert_h", operation="cut", targets=[name], name=f"{name} Pocket")
insert("Insert Single", "0", "1", "0", "1")
insert("Insert Rest Of Row", "1", "cols", "0", "1")
insert("Insert Back Row", "0", "cols", "rows - 1", "rows")

add("body.print_face", body="Bottom Shell", point=[0, 0, 0])
add("body.print_face", body="Lid", point=[0, 0, 70.4])
add("body.print_face", body="Hinge Pin", point=[-94.4, 67.8, 50.4])
for b, p in [("Insert Single", [-67, -30, 2.4]), ("Insert Rest Of Row", [33, -30, 2.4]), ("Insert Back Row", [0, 30, 2.4])]:
    add("body.print_face", body=b, point=p)
add("inspect.interference")
out = sys.argv[1] if len(sys.argv) > 1 else "build.json"
json.dump({"commands": c}, open(out, "w"), indent=1)

# exploded preview: lid lifted, pin drawn out along the hinge, inserts lifted out of the shell
x = [k for k in c if k["command"] != "inspect.interference"]
def mv(bodies, t): x.append({"command": "solid.move", "params": {"bodies": bodies, "translate": t, "name": "Explode " + bodies[0]}})
mv(["Lid"], [0, 0, 120])
mv(["Hinge Pin"], [-230, 0, 0])
mv(["Insert Single", "Insert Rest Of Row", "Insert Back Row"], [0, 0, 60])
json.dump({"commands": x}, open(out.replace("build.json", "exploded-build.json"), "w"), indent=1)
