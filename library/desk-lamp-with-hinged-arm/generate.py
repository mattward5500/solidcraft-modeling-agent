"""Writes build.json for desk-lamp-with-hinged-arm. Edit this, not build.json.

Coordinates: X along the three pivot axes, Y forward (the lamp reaches toward +Y), Z up.
Link sketches are on YZ (sketch x, y -> world Y, Z) and extruded along X in three layers:
  base tab    x in [-arm_t, 0]
  layer 1     x in [hinge_gap, hinge_gap + arm_t]        arm 1 and the head tab
  layer 2     x in [2*hinge_gap + arm_t, 2*hinge_gap + 2*arm_t]   arm 2
Every joint is a lap joint clamped by one M3 x 10 screw from +X into a heat-set insert in the
part on the lower layer, so each joint's friction is set by the screw.
"""
import json, math, sys
c = []
def add(cmd, **p): c.append({"command": cmd, "params": p})

P = [
 ("base_d", "110 mm", "Weighted base diameter. Range 106 to 140 mm (the cover recess must keep 4 mm of wall).", True),
 ("base_h", "16 mm", "Base height. Range 14 to 22 mm.", True),
 ("pocket_d", "80 mm", "Weight pocket diameter, open at the underside. Range 60 to 80 mm.", True),
 ("weight_h", "12 mm", "Pocket ceiling height above the underside. Range 8 to 12 mm (the base keeps at least 4 mm above it).", True),
 ("cover_t", "5 mm", "Base cover plate thickness; holds the screw counterbores. Range 4.5 to 6 mm.", False),
 ("cover_clear", "0.3 mm", "Clearance per side between the cover and its recess. Take it from the fit-test-coupon. Range 0.1 to 0.5 mm.", False),
 ("arm_w", "14 mm", "Link width, equal to the hinge boss diameter. Range 12 to 20 mm.", True),
 ("arm_t", "8 mm", "Thickness of each link, tab and head tab layer. Range 7.5 to 10 mm (insert hole and screw reach assume 8).", False),
 ("hinge_gap", "0.2 mm", "Axial gap between neighbouring layers at each friction hinge; the screw preload closes it. Take it from the fit-test-coupon. Range 0.1 to 0.4 mm.", True),
 ("pivot_h", "30 mm", "Height of the base pivot axis above the base top. Range 20 to 50 mm.", False),
 ("link1_len", "120 mm", "Arm 1 length, pivot to pivot. Range 80 to 200 mm.", True),
 ("link2_len", "110 mm", "Arm 2 length, pivot to pivot. Range 80 to 200 mm.", True),
 ("a1", "20 deg", "Arm 1 angle from vertical, leaning toward +Y. Range 0 to 60 deg.", True),
 ("a2", "60 deg", "Arm 2 angle from vertical (absolute), measured the same way. Range 45 to 100 deg. Keep a3 - a2 at or below 90 deg or the head hits arm 2.", True),
 ("a3", "150 deg", "Head axis angle from vertical (absolute); 180 deg points straight down. Range 120 to 170 deg. Keep a3 - a2 at or below 90 deg or the head hits arm 2.", True),
 ("head_d", "56 mm", "Lamp head outside diameter. Range 44 to 70 mm.", True),
 ("head_len", "40 mm", "Lamp head length along its axis. Range 30 to 55 mm.", True),
 ("head_wall", "2.4 mm", "Head side wall thickness. Range 1.6 to 3.2 mm.", False),
 ("head_back", "8 mm", "Head back wall thickness; holds the LED insert holes. Range 8 to 10 mm.", False),
 ("head_off", "14 mm", "Distance from the head pivot to the back face of the head. Range 12 to 20 mm.", False),
 ("vent_d", "5 mm", "Vent hole diameter in the head back wall. Range 3 to 7 mm.", False),
 ("cable_w", "5 mm", "Cable channel width. Range 3 to 6 mm.", False),
 ("cable_d", "3 mm", "Cable channel depth into each link (links keep arm_t - cable_d). Range 2 to 3.5 mm.", False),
 ("vent_r", "20 mm", "Radius of the ring of six vent holes in the head back wall. Range 16 to 24 mm.", False),
 ("cable_x", "15 mm", "Offset of the cable hole from the head axis. Range 12 to 20 mm.", False),
 ("cable_hole_d", "5 mm", "Cable hole through the head back wall. Range 3 to 6 mm.", False),
 # LED module: generic 20 mm star MCPCB. UNCONFIRMED: no datasheet could be read, measure the module bought.
 ("led_d", "20 mm", "ASSUMPTION, unconfirmed: LED star MCPCB diameter (generic 20 mm star). Range 16 to 22 mm.", True),
 ("led_t", "1.6 mm", "ASSUMPTION, unconfirmed: LED star board thickness. Range 1.0 to 2.0 mm.", False),
 ("led_pitch", "12 mm", "ASSUMPTION, unconfirmed: distance between the two star mounting holes. Range 10 to 14 mm.", False),
 ("led_hole_d", "3.4 mm", "ASSUMPTION, unconfirmed: star mounting hole diameter (M3 clearance). Range 3.2 to 3.6 mm.", False),
 ("led_pocket_clear", "0.3 mm", "Radial clearance between the star and its pocket in the head floor. Take it from the fit-test-coupon. Range 0.1 to 0.5 mm.", False),
 # inserts
 ("insert_hole_d", "4.0 mm", "Hole for the M3 x 5.7 heat-set insert, D3 (CNC Kitchen table). Range 3.8 to 4.4 mm.", False),
 ("insert_d", "4.6 mm", "Insert outer diameter D1 (CNC Kitchen table).", False),
 ("insert_len", "5.7 mm", "Insert length (CNC Kitchen table, 5.7 mm). Range 5.5 to 6 mm: the M3 x 10 and x 6 screw tips need this much hole.", False),
 ("boss_wall", "2 mm", "Wall around insert holes; maker's minimum 1.6 mm. Range 1.6 to 3 mm.", False),
]
for n, e, cm, f in P: add("parameters.add", name=n, expression=e, comment=cm, favorite=f)
D = [
 ("boss_r", "arm_w/2", "Derived: hinge boss radius."),
 ("cb_depth", "3 mm + 0.3 mm", "Derived: ISO 4762 M3 head height plus head gap."),
 ("insert_depth", "insert_len + 0.5 mm", "Derived: insert hole depth."),
 ("insert_od", "insert_hole_d + 2*boss_wall", "Derived: smallest boss diameter around an insert hole."),
 ("x1", "hinge_gap", "Derived: inner face of layer 1."),
 ("x1o", "hinge_gap + arm_t", "Derived: outer face of layer 1."),
 ("x2", "2*hinge_gap + arm_t", "Derived: inner face of layer 2."),
 ("x2o", "2*hinge_gap + 2*arm_t", "Derived: outer face of layer 2."),
 ("xc", "hinge_gap + arm_t/2", "Derived: X of the head axis, centred on layer 1."),
 ("xb", "-arm_t/2", "Derived: X of the base disc axis, centred on the base tab."),
 ("p1z", "base_h + pivot_h", "Derived: base pivot height (pivot 1 is at y = 0)."),
 ("p2y", "link1_len*sin(a1)", "Derived: elbow pivot Y."),
 ("p2z", "p1z + link1_len*cos(a1)", "Derived: elbow pivot Z."),
 ("p3y", "p2y + link2_len*sin(a2)", "Derived: head pivot Y."),
 ("p3z", "p2z + link2_len*cos(a2)", "Derived: head pivot Z."),
 ("tab_len", "head_off + 3 mm", "Derived: head tab length from the head pivot, ending 3 mm inside the back wall."),
 ("bolt_r", "pocket_d/2 + insert_hole_d/2 + boss_wall + 1 mm", "Derived: radius of the four cover screws."),
 ("cover_d", "2*bolt_r + 10 mm", "Derived: cover plate diameter."),
 ("led_screw_x", "led_pitch/2", "Derived: offset of each LED screw from the head axis."),
 ("channel_end", "boss_r + 3 mm", "Derived: cable channel stops this far from each pivot."),
 ("weight_vol", "pi*(pocket_d/2)^2*(weight_h - cover_t)", "Derived, for checking: volume of the weight pocket above the cover, mm3."),
]
for n, e, cm in D: add("parameters.add", name=n, expression=e, comment=cm)

def yz(name, off=None):
    add("sketch.create", plane="YZ", name=name, **({"offset": off} if off else {}))
def slot(a, b, w):
    add("sketch.slot.center_to_center", p0=a, p1=b, width=w)

# ---- base: disc with underside recess for the cover, pocket above it, tab
add("sketch.create", plane="XY", name="Base Outline")
add("sketch.circle.center", center=["xb", 0], diameter="base_d")
add("sketch.finish")
add("solid.extrude", sketch="Base Outline", distance="base_h", name="Base Disc", body_name="Base")
yz("Base Tab Profile", "-arm_t")
slot([0, "base_h"], [0, "p1z"], "arm_w")
add("sketch.finish")
add("solid.extrude", sketch="Base Tab Profile", distance="arm_t", operation="join", targets=["Base"], name="Base Tab")
add("sketch.create", plane="XY", name="Cover Recess")
add("sketch.circle.center", center=["xb", 0], diameter="cover_d + 2*cover_clear")
add("sketch.finish")
add("solid.extrude", sketch="Cover Recess", distance="cover_t", operation="cut", targets=["Base"], name="Cover Recess Cut")
add("sketch.create", plane="XY", name="Weight Pocket")
add("sketch.circle.center", center=["xb", 0], diameter="pocket_d")
add("sketch.finish")
add("solid.extrude", sketch="Weight Pocket", distance="weight_h", operation="cut", targets=["Base"], name="Weight Pocket Cut")
CS = [(1, 0), (0, 1), (-1, 0), (0, -1)]
def bolt(sx, sy):
    return [f"xb + {sx}*bolt_r", f"{sy}*bolt_r"]
for i, (sx, sy) in enumerate(CS, 1):
    x, y = bolt(sx, sy)
    add("solid.hole", position=[x, y, "cover_t"], direction=[0, 0, 1], diameter="insert_hole_d", depth="insert_depth", type="simple", name=f"Cover Insert Hole {i}", targets=["Base"])
# insert hole in the tab for hinge 1 (opens on the +X face of the tab)
add("solid.hole", position=[0, 0, "p1z"], direction=[-1, 0, 0], diameter="insert_hole_d", depth="insert_depth", type="simple", name="Hinge 1 Insert Hole", targets=["Base"])
# cable channel in the base top, from behind the tab to the rim
add("sketch.create", plane="XY", name="Base Cable Channel", offset="base_h - cable_d")
add("sketch.rectangle.two_point", p0=["xb - cable_w/2", "-base_d/2 - 1 mm"], p1=["xb + cable_w/2", "-arm_w/2"])
add("sketch.finish")
add("solid.extrude", sketch="Base Cable Channel", distance="cable_d + 1 mm", operation="cut", targets=["Base"], name="Base Cable Cut")

# ---- cover plate
add("sketch.create", plane="XY", name="Cover Outline")
add("sketch.circle.center", center=["xb", 0], diameter="cover_d")
add("sketch.finish")
add("solid.extrude", sketch="Cover Outline", distance="cover_t", name="Cover Disc", body_name="Base Cover")
for i, (sx, sy) in enumerate(CS, 1):
    x, y = bolt(sx, sy)
    add("solid.hole", position=[x, y, 0], direction=[0, 0, 1], clearance="M3", fit="normal", head="ISO 4762", head_gap="0.3 mm", name=f"Cover Screw Hole {i}", targets=["Base Cover"])

# ---- arm 1 (layer 1) and arm 2 (layer 2)
def link(name, body, off, a, b, outer_expr, join_to=None):
    yz(name + " Profile", off)
    slot(a, b, "arm_w")
    add("sketch.finish")
    if body:
        add("solid.extrude", sketch=name + " Profile", distance="arm_t", name=name, body_name=body)
link("Arm 1", "Arm 1", "x1", [0, "p1z"], ["p2y", "p2z"], "x1o")
link("Arm 2", "Arm 2", "x2", ["p2y", "p2z"], ["p3y", "p3z"], "x2o")
# friction hinge screw holes: counterbore from the +X face of the upper layer; insert holes in the layer below
add("solid.hole", position=["x1o", 0, "p1z"], clearance="M3", fit="normal", head="ISO 4762", head_gap="0.3 mm", name="Hinge 1 Screw Hole", targets=["Arm 1"])
add("solid.hole", position=["x2o", "p2y", "p2z"], clearance="M3", fit="normal", head="ISO 4762", head_gap="0.3 mm", name="Hinge 2 Screw Hole", targets=["Arm 2"])
add("solid.hole", position=["x2o", "p3y", "p3z"], clearance="M3", fit="normal", head="ISO 4762", head_gap="0.3 mm", name="Hinge 3 Screw Hole", targets=["Arm 2"])
add("solid.hole", position=["x1o", "p2y", "p2z"], direction=[-1, 0, 0], diameter="insert_hole_d", depth="insert_depth", type="simple", name="Hinge 2 Insert Hole", targets=["Arm 1"])
# cable channels along the outer faces
def channel(name, off_expr, a, b, target, dy, dz):
    # dy, dz: unit direction expressions from a to b
    yz(name + " Sketch", off_expr)
    slot([f"{a[0]} + channel_end*({dy})", f"{a[1]} + channel_end*({dz})"], [f"{b[0]} - channel_end*({dy})", f"{b[1]} - channel_end*({dz})"], "cable_w")
    add("sketch.finish")
    add("solid.extrude", sketch=name + " Sketch", distance="cable_d + 1 mm", operation="cut", targets=[target], name=name)
channel("Arm 1 Cable Channel", "x1o - cable_d", [0, "p1z"], ["p2y", "p2z"], "Arm 1", "sin(a1)", "cos(a1)")
channel("Arm 2 Cable Channel", "x2o - cable_d", ["p2y", "p2z"], ["p3y", "p3z"], "Arm 2", "sin(a2)", "cos(a2)")

# ---- lamp head: built hanging straight down from the head pivot (a3 = 180 deg), then turned about the
# pivot axis by 180 deg - a3, so a3 drives its tilt. Sketch planes only take numeric directions.
yz("Head Tab Profile", "x1")
slot(["p3y", "p3z"], ["p3y", "p3z - tab_len"], "arm_w")
add("sketch.finish")
add("solid.extrude", sketch="Head Tab Profile", distance="arm_t", name="Head Tab", body_name="Lamp Head")
def head_plane(name, back_off):
    add("sketch.create", name=name,
        plane={"origin": ["xc", "p3y", f"p3z - ({back_off})"], "x_dir": [1, 0, 0], "y_dir": [0, -1, 0]})
head_plane("Head Outer", "head_off")
add("sketch.circle.center", center=[0, 0], diameter="head_d")
add("sketch.finish")
add("solid.extrude", sketch="Head Outer", distance="head_len", operation="join", targets=["Lamp Head"], name="Head Cup")
head_plane("Head Cavity", "head_off + head_back")
add("sketch.circle.center", center=[0, 0], diameter="head_d - 2*head_wall")
add("sketch.finish")
add("solid.extrude", sketch="Head Cavity", distance="head_len", operation="cut", targets=["Lamp Head"], name="Head Cavity Cut")
head_plane("LED Pocket", "head_off + head_back")
add("sketch.circle.center", center=[0, 0], diameter="led_d + 2*led_pocket_clear")
add("sketch.finish")
add("solid.extrude", sketch="LED Pocket", distance="led_t", direction="negative", operation="cut", targets=["Lamp Head"], name="LED Pocket Cut")
head_plane("Head Vents", "head_off")
for k in range(6):
    add("sketch.circle.center", center=[f"vent_r*cos({30 + 60*k} deg)", f"vent_r*sin({30 + 60*k} deg)"], diameter="vent_d")
add("sketch.circle.center", center=["cable_x", 0], diameter="cable_hole_d")
add("sketch.finish")
add("solid.extrude", sketch="Head Vents", distance="head_back", operation="cut", targets=["Lamp Head"], name="Vents And Cable Hole")
add("solid.hole", position=["x1o", "p3y", "p3z"], direction=[-1, 0, 0], diameter="insert_hole_d", depth="insert_depth", type="simple", name="Hinge 3 Insert Hole", targets=["Lamp Head"])
# ---- LED star envelope (assumed dimensions) in its pocket, bottom face flush with the cavity floor
ZF = "p3z - head_off - head_back"
add("sketch.create", plane="XY", name="LED Star Profile", offset=ZF)
add("sketch.circle.center", center=["xc", "p3y"], diameter="led_d")
add("sketch.finish")
add("solid.extrude", sketch="LED Star Profile", distance="led_t", name="LED Star", body_name="LED Star")
for i, sg in enumerate(("-", "+"), 1):
    xx = f"xc {sg} led_screw_x"
    add("solid.hole", position=[xx, "p3y", ZF], direction=[0, 0, 1], diameter="led_hole_d", type="simple", through_all=True, name=f"LED Star Hole {i}", targets=["LED Star"])
    add("solid.hole", position=[xx, "p3y", f"{ZF} + led_t"], direction=[0, 0, 1], diameter="insert_hole_d", depth="insert_depth", type="simple", name=f"LED Insert Hole {i}", targets=["Lamp Head"])

# ---- heat-set insert envelopes: D1 x L cylinders with a 3 mm bore, one body each, seated at the bottom of their holes
def insert_xy(name, cx, cy, z0):
    add("sketch.create", plane="XY", name=name + " Profile", offset=z0)
    add("sketch.circle.center", center=[cx, cy], diameter="insert_d")
    add("sketch.finish")
    add("solid.extrude", sketch=name + " Profile", distance="insert_len", name=name, body_name=name)
    add("solid.hole", position=[cx, cy, f"({z0}) + insert_len"], direction=[0, 0, -1], diameter="3 mm", type="simple", name=name + " Bore", targets=[name])
def insert_yz(name, cy, cz, x1):
    yz(name + " Profile", f"({x1}) - insert_len")
    add("sketch.circle.center", center=[cy, cz], diameter="insert_d")
    add("sketch.finish")
    add("solid.extrude", sketch=name + " Profile", distance="insert_len", name=name, body_name=name)
    add("solid.hole", position=[x1, cy, cz], direction=[-1, 0, 0], diameter="3 mm", type="simple", name=name + " Bore", targets=[name])
for i, (sx, sy) in enumerate(CS, 1):
    x, y = bolt(sx, sy)
    insert_xy(f"Cover Insert {i}", x, y, "cover_t")
insert_yz("Hinge 1 Insert", 0, "p1z", "0 mm")
insert_yz("Hinge 2 Insert", "p2y", "p2z", "x1o")
insert_yz("Hinge 3 Insert", "p3y", "p3z", "x1o")
for i, sg in enumerate(("-", "+"), 1):
    insert_xy(f"LED Insert {i}", f"xc {sg} led_screw_x", "p3y", f"{ZF} + led_t")

add("solid.move", bodies=["Lamp Head", "LED Star", "Hinge 3 Insert", "LED Insert 1", "LED Insert 2"],
    origin=["xc", "p3y", "p3z"], axis=[1, 0, 0], angle="180 deg - a3", name="Tilt Head")

# ---- screws: SolidCraft ISO 4762 standard parts seated on each clearance bore by a rigid joint picked on
# the bore wall (numbers below are the default pose; the joints keep the screws on their holes after that)
r = lambda d: math.radians(d)
A1, A2, A3 = r(20), r(60), r(150)
P2 = (120*math.sin(A1), 46 + 120*math.cos(A1))
P3 = (P2[0] + 110*math.sin(A2), P2[1] + 110*math.cos(A2))
G, T = 0.2, 8.0
X1O, X2O = G + T, 2*G + 2*T
CB = 3.3
bore = 1.7   # M3 normal clearance bore radius, 3.4 mm
add("parts.insert", family="socket_head_cap_screw", size="M3", length=10, name="Hinge 1 Screw",
    at=[[X1O - CB - 0.5, 0 + bore, 46]])
add("parts.insert", family="socket_head_cap_screw", size="M3", length=10, name="Hinge 2 Screw",
    at=[[X2O - CB - 0.5, P2[0] + bore, P2[1]]])
add("parts.insert", family="socket_head_cap_screw", size="M3", length=10, name="Hinge 3 Screw",
    at=[[X2O - CB - 0.5, P3[0] + bore, P3[1]]])
BOLT = 40 + 2 + 2 + 1
add("parts.insert", family="socket_head_cap_screw", size="M3", length=6, name="Cover Screws",
    at=[[-T/2 + sx*BOLT + bore, sy*BOLT, CB + 0.5] for sx, sy in CS])
# LED screws: bore wall in the head frame, rotated about the head pivot by 180 - a3
def tilt(y, z):
    th = r(180) - A3
    dy, dz = y - P3[0], z - P3[1]
    return P3[0] + dy*math.cos(th) - dz*math.sin(th), P3[1] + dy*math.sin(th) + dz*math.cos(th)
zf = P3[1] - 14 - 8
pts = []
for sg in (-1, 1):
    y, z = tilt(P3[0], zf)
    pts.append([G + T/2 + sg*6 + bore, y, z])
add("parts.insert", family="socket_head_cap_screw", size="M3", length=6, name="LED Screws", at=pts)

add("body.print_face", body="Base", point=[-T/2, 52.5, 0.0])
add("body.print_face", body="Base Cover", point=[-T/2, 10, 0.0])
add("body.print_face", body="Arm 1", point=[G, P2[0]/2, (46 + P2[1])/2])
add("body.print_face", body="Arm 2", point=[2*G + T, (P2[0] + P3[0])/2, (P2[1] + P3[1])/2])
yr, zr = tilt(P3[0], P3[1] - 14 - 40)
add("body.print_face", body="Lamp Head", point=[G + T/2 + 27, yr, zr])
PRESS = [["Base", f"Cover Insert {i}", "heat-set insert melts into its hole (D1 4.6 in D3 4.0)"] for i in range(1, 5)] + [
    ["Base", "Hinge 1 Insert", "heat-set insert melts into its hole"],
    ["Arm 1", "Hinge 2 Insert", "heat-set insert melts into its hole"],
    ["Lamp Head", "Hinge 3 Insert", "heat-set insert melts into its hole"],
    ["Lamp Head", "LED Insert 1", "heat-set insert melts into its hole"],
    ["Lamp Head", "LED Insert 2", "heat-set insert melts into its hole"]]
add("inspect.interference", exclude_pairs=PRESS)
out = sys.argv[1] if len(sys.argv) > 1 else "build.json"
json.dump({"commands": c}, open(out, "w"), indent=1)

# exploded preview: the same build with every part pulled apart along its own assembly axis
x = [k for k in c if k["command"] != "inspect.interference"]
def mv(bodies, t): x.append({"command": "solid.move", "params": {"bodies": bodies, "translate": t, "name": "Explode " + bodies[0]}})
mv(["Base Cover"], [0, 0, -35])
mv(["Body4", "Body4 (Cover Screws:2)", "Body4 (Cover Screws:3)", "Body4 (Cover Screws:4)"], [0, 0, -70])
mv(["Arm 1"], [30, 0, 0]); mv(["Body1"], [75, 0, 0])
mv(["Arm 2"], [60, 0, 0]); mv(["Body2", "Body3"], [105, 0, 0])
mv(["Lamp Head", "Hinge 3 Insert", "LED Insert 1", "LED Insert 2"], [30, 0, 0])
dy, dz = math.sin(A3), math.cos(A3)
mv(["LED Star"], [30, 50*dy, 50*dz]); mv(["Body5", "Body5 (LED Screws:2)"], [30, 100*dy, 100*dz])
json.dump({"commands": x}, open(out.replace("build.json", "exploded-build.json"), "w"), indent=1)
