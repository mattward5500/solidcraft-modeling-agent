"""Writes build.json (and exploded-build.json) for desk-fan. Edit this, not build.json.

A small desk fan on a tilting base: a motor housing around a hobby DC motor, a bladed hub on its
shaft, a rear and a front grille that clamp a shroud ring, and a base with a yoke and a switch pocket.

Coordinates: X is the fan axis (air leaves toward +X), Y across the fan, Z up. The fan axis is
at Y = 0, Z = 0 and the tilt pivot is on the Y axis at X = x_pivot. The motor housing front face is X = 0.
Angles for round features start at +Y and turn toward +Z.
"""
import json, sys
c = []
def add(cmd, **p): c.append({"command": cmd, "params": p})

# name, expression, comment (with range), favorite
P = [
 # ---- the fan
 ("blade_r", "50 mm", "Blade tip radius. Range 35 to 70 mm.", True),
 ("tip_gap", "4 mm", "Radial gap between blade tips and the shroud ring. Range 3 to 8 mm.", True),
 ("blade_n", "5", "Number of blades. Range 3 to 7.", True),
 ("blade_chord", "18 mm", "Blade chord before pitch. Range 12 to 24 mm.", False),
 ("blade_t", "2 mm", "Blade plate thickness. Range 1.6 to 3 mm.", False),
 ("blade_pitch", "25 deg", "Blade pitch angle about its radial axis. Range 10 to 40 deg.", True),
 ("ring_wall", "4 mm", "Shroud ring wall. Range 3 to 6 mm.", False),
 ("hub_gap", "2 mm", "Axial gap between the motor housing front face and the hub. Range 1 to 5 mm.", False),
 ("front_gap", "4 mm", "Axial gap between the blades and the front grille. Range 3 to 8 mm.", False),
 ("tilt_angle", "0 deg", "Pose: tilt of the fan up about the pivot. Range 0 to tilt_max.", True),
 ("tilt_max", "20 deg", "Largest tilt the base leaves room for. Range 10 to 30 deg.", True),
 # ---- the motor (ASSUMED: no datasheet could be read, see entry sources)
 ("motor_d", "20.4 mm", "ASSUMPTION: round envelope of a 130-size hobby DC motor. Measure yours. Range 20 to 24 mm.", True),
 ("motor_len", "25.1 mm", "ASSUMPTION: can length without boss or shaft. Measure yours. Range 24 to 30 mm.", True),
 ("boss_d", "6.15 mm", "ASSUMPTION: bearing boss diameter. Range 5 to 8 mm.", False),
 ("boss_h", "1.5 mm", "ASSUMPTION: bearing boss height. Keep below hwall. Range 1 to 2.5 mm.", False),
 ("shaft_d", "2 mm", "ASSUMPTION: motor shaft diameter. Range 2 to 3 mm.", True),
 ("shaft_len", "10 mm", "ASSUMPTION: shaft length beyond the boss face. Range 8 to 12 mm.", False),
 # ---- fits (take them from library/fit-test-coupon)
 ("motor_clear", "0.4 mm", "Diametral clearance of the motor in the housing bore. Range 0.2 to 0.8 mm.", True),
 ("boss_clear", "0.4 mm", "Diametral clearance around the motor boss in the front wall. Range 0.2 to 0.8 mm.", False),
 ("shaft_fit", "0.1 mm", "Diametral clearance of the hub bore on the shaft. Range 0.05 to 0.3 mm.", True),
 ("spig_clear", "0.2 mm", "Radial clearance of the rear grille spigot in the housing bore. Range 0.1 to 0.4 mm.", True),
 ("lap_fit", "0.3 mm", "Radial clearance between the two halves of the shroud lap joint. Range 0.15 to 0.5 mm.", True),
 ("pivot_gap", "0.5 mm", "Gap between each pivot pad and the yoke arm. Range 0.3 to 1 mm.", False),
 # ---- housing, hub, grilles
 ("hwall", "3 mm", "Housing front wall. Range 2.5 to 5 mm.", False),
 ("housing_side", "3 mm", "Housing side wall. Range 2.4 to 5 mm.", False),
 ("pcd_h", "30 mm", "Bolt circle of the three housing screws. Range 28 to 36 mm.", False),
 ("motor_end_gap", "0.5 mm", "Axial play of the motor between wall and spigot. Range 0.3 to 1.5 mm.", False),
 ("spig", "3 mm", "Spigot length of the rear grille hub plate. Range 2 to 4 mm.", False),
 ("plate_t", "5 mm", "Rear grille hub plate thickness. Range 4.5 to 8 mm.", False),
 ("collar_l", "8 mm", "Hub collar length (holds the set screw). Range 8 to 12 mm.", False),
 ("set_len", "8 mm", "Hub set screw length (M3 x 8, the screw is seated at this size). Keep at 8 mm.", False),
 ("shaft_end_gap", "1 mm", "Gap between the shaft tip and the hub bore floor. Range 0.5 to 1.5 mm.", False),
 ("spoke_n", "12", "Spokes in each grille. Range 8 to 24.", False),
 ("spoke_t", "2.4 mm", "Spoke width. Range 1.6 to 4 mm.", False),
 ("grille_rw", "2.4 mm", "Width of each concentric grille ring. Range 1.6 to 4 mm.", False),
 ("front_plate_t", "3 mm", "Front grille cage thickness. Range 2.4 to 5 mm.", False),
 ("front_len", "6 mm", "Front grille ring length. Range 5.5 to 10 mm.", False),
 ("lap_l", "4 mm", "Length of the shroud lap joint. Range 3 to 6 mm.", False),
 ("cap_r", "12 mm", "Front grille centre disc radius. Range 10 to 20 mm.", False),
 ("lug_out", "1.8 mm", "How far each screw lug's centre sits outside the ring. Range 0.5 to 3 mm.", False),
 ("pad_r", "6 mm", "Pivot pad radius. Range 5 to 8 mm.", False),
 ("pad_h", "8 mm", "How far the pivot pads stand off the ring. Range 7.5 to 12 mm.", False),
 ("x_pivot", "-1 mm", "Tilt pivot position along the fan axis; set it to the balance point. Range -8 to 6 mm.", True),
 # ---- hardware (CNC Kitchen M3 table)
 ("insert_hole_d", "4 mm", "Hole for the M3 x 5.7 heat-set insert, D3. Range 3.8 to 4.4 mm.", False),
 ("insert_len", "5.7 mm", "Insert length. Range 5.5 to 6 mm.", False),
 ("insert_d", "4.6 mm", "Insert outside diameter, D1.", False),
 ("boss_wall", "2 mm", "Wall around an insert hole; maker's minimum 1.6 mm. Range 1.6 to 3 mm.", False),
 # ---- base and yoke
 ("base_t", "24 mm", "Base thickness; must exceed sw_h + 6 mm. Range 22 to 32 mm.", True),
 ("base_l", "110 mm", "Base length along the fan axis. Range 90 to 160 mm.", True),
 ("base_margin", "10 mm", "Base outside the yoke arms. Range 6 to 20 mm.", False),
 ("base_r", "12 mm", "Base corner radius. Range 6 to 25 mm.", False),
 ("base_gap", "3 mm", "Clearance between the tilted shroud and the base top. Range 2 to 8 mm.", False),
 ("arm_t", "5 mm", "Yoke arm thickness. Range 4.5 to 8 mm.", False),
 ("arm_w", "26 mm", "Yoke arm width and top radius * 2. Range 22 to 40 mm.", False),
 ("sw_w", "21 mm", "ASSUMPTION: rocker switch panel cutout width (generic KCD1-style). Measure yours. Range 15 to 30 mm.", False),
 ("sw_h", "15 mm", "ASSUMPTION: rocker switch panel cutout height. Range 12 to 16 mm.", False),
 ("sw_depth", "25 mm", "ASSUMPTION: depth of the switch pocket. Range 20 to 35 mm.", False),
 ("cable_d", "5 mm", "Cable channel and passage diameter. Range 4 to 8 mm.", False),
]
COUNTS = ("blade_n", "spoke_n")
for n, e, cm, f in P: add("parameters.add", name=n, expression=e, comment=cm, favorite=f, **({"unit": ""} if n in COUNTS else {}))
D = [
 ("insert_depth", "insert_len + 0.5 mm", "Derived: insert hole depth."),
 ("boss_od", "insert_hole_d + 2*boss_wall", "Derived: screw lug diameter."),
 ("shroud_ir", "blade_r + tip_gap", "Derived: shroud ring inside radius."),
 ("shroud_or", "shroud_ir + ring_wall", "Derived: shroud ring outside radius."),
 ("bore", "motor_d + motor_clear", "Derived: housing bore diameter."),
 ("housing_r", "bore/2 + housing_side", "Derived: housing outside radius."),
 ("flange_r", "pcd_h/2 + insert_hole_d/2 + boss_wall", "Derived: housing rear flange radius."),
 ("flange_t", "insert_depth + 1 mm", "Derived: housing flange thickness."),
 ("housing_len", "hwall + motor_len + motor_end_gap + spig", "Derived: housing length."),
 ("x_plate0", "-(housing_len + plate_t)", "Derived: X of the rear grille's rear face."),
 ("hub_r", "set_len + 0.7 mm", "Derived: hub radius so the M3 x 8 set screw tip reaches 0.7 mm from the axis: it bites 0.3 mm into a 2 mm shaft."),
 ("collar_end", "hub_gap + collar_l", "Derived: X where the hub collar ends and the blades start."),
 ("x_ext", "blade_chord*cos(blade_pitch) + blade_t*sin(blade_pitch)", "Derived: blade extent along X."),
 ("x_b", "collar_end + x_ext/2", "Derived: X of the blade centre."),
 ("hub_end", "collar_end + x_ext", "Derived: X of the hub nose."),
 ("shaft_tip", "-hwall + boss_h + shaft_len", "Derived: X of the shaft tip."),
 ("bore_depth", "shaft_tip - hub_gap + shaft_end_gap", "Derived: hub bore depth."),
 ("x_set", "hub_gap + collar_l/2", "Derived: X of the set screw."),
 ("x_fg", "hub_end + front_gap", "Derived: X of the rear face of the front grille cage."),
 ("x_front", "x_fg + front_plate_t", "Derived: X of the fan's front face."),
 ("x_split", "x_front - front_len", "Derived: X of the seam between rear and front grille."),
 ("lap_t", "ring_wall/2", "Derived: thickness of each half of the lap joint."),
 ("lug_t", "front_len - 1 mm", "Derived: front lug thickness, 1 mm short of the ring so the counterbore face stays its own face (4.5 mm or more: counterbore 3.5 + 1 floor)."),
 ("lug_rc", "shroud_or + lug_out", "Derived: radius of the screw lug centres."),
 ("lug_rl", "insert_depth + 1.2 mm", "Derived: length of the rear lugs, holding the inserts."),
 ("arm_in", "shroud_or + pad_h + pivot_gap", "Derived: Y of the inner face of each yoke arm."),
 ("arm_out", "arm_in + arm_t", "Derived: Y of the outer face of each yoke arm."),
 ("far", "max(x_pivot - x_plate0, x_front - x_pivot)", "Derived: farthest shroud edge from the pivot along X."),
 ("clear_low", "max(shroud_or, shroud_or*cos(tilt_max) + far*sin(tilt_max)) + base_gap", "Derived: fan axis height above the base top."),
 ("axis_h", "clear_low + base_t", "Derived: fan axis height above the table."),
 ("base_w", "2*arm_out + 2*base_margin", "Derived: base width."),
 ("z_mid", "-axis_h + base_t/2", "Derived: Z of the base mid-plane (switch and cable channel)."),
 ("x_bfront", "x_pivot + base_l/2", "Derived: X of the base front face."),
 ("x_cab", "x_plate0 + plate_t/2", "Derived: X of the cable passage."),
 ("grille_r1", "cap_r + (shroud_ir - cap_r)/4", "Derived: radius of the first grille ring."),
 ("grille_r2", "cap_r + 2*(shroud_ir - cap_r)/4", "Derived: radius of the second grille ring."),
 ("grille_r3", "cap_r + 3*(shroud_ir - cap_r)/4", "Derived: radius of the third grille ring."),
]
for n, e, cm in D: add("parameters.add", name=n, expression=e, comment=cm)

def cyl(name, x0, r, L, op="new", targets=None, axis=(1, 0, 0), y="0 mm", z="0 mm"):
    kw = dict(base=[x0, y, z], axis=list(axis), radius=r, height=L, name=name)
    if op == "new": kw["body_name"] = name
    else:
        kw["operation"] = op; kw["targets"] = targets
    add("solid.cylinder", **kw)
def box(name, corner, l, w, h, op="new", targets=None):
    kw = dict(corner=corner, length=l, width=w, height=h, name=name)
    if op == "new": kw["body_name"] = name
    else:
        kw["operation"] = op; kw["targets"] = targets
    add("solid.box", **kw)
def ring(host, name, x0, rin, rout, L):
    cyl(name, x0, rout, L)
    cyl(name + " Hole", f"({x0}) - 1 mm", rin, f"({L}) + 2 mm", op="cut", targets=[name])
    add("solid.combine", target=host, tools=[name], operation="join", name=name + " Join")
def pat(features=None, bodies=None, count="spoke_n", name="Pattern", **kw):
    p = dict(axis="X", count=count, name=name)
    if features: p["features"] = features
    if bodies: p["bodies"] = bodies
    p.update(kw)
    add("solid.pattern.circular", **p)
def hole_in(host, name, pos, d, direction, depth):
    add("solid.hole", position=pos, diameter=d, depth=depth, direction=direction, type="simple", name=name, targets=[host])
def insert_body(name, pos, direction):
    """Heat-set insert envelope: D1 x length, 3 mm bore, flush with the hole mouth, pointing into the host."""
    cyl(name, pos[0], "insert_d/2", "insert_len", axis=direction, y=pos[1], z=pos[2])
    add("solid.hole", position=pos, diameter="3 mm", depth="insert_len", direction=direction, type="simple", name=name + " Bore", targets=[name])
def cbhole(host, name, pos, direction, depth):
    add("solid.hole", position=pos, clearance="M3", fit="normal", head="ISO 4762", type="counterbore", direction=direction,
        depth=depth, name=name, targets=[host])
ANG3 = ("90 deg", "210 deg", "330 deg")
ANG4 = ("45 deg", "135 deg", "225 deg", "315 deg")
def yz(r, a): return [f"({r})*cos({a})", f"({r})*sin({a})"]

# ================= motor (bought, envelope) =================
cyl("Motor", "-hwall - motor_len", "motor_d/2", "motor_len")
cyl("Motor Boss", "-hwall", "boss_d/2", "boss_h", op="join", targets=["Motor"])
cyl("Motor Shaft", "-hwall + boss_h", "shaft_d/2", "shaft_len", op="join", targets=["Motor"])

# ================= motor housing =================
cyl("Motor Housing", "-housing_len", "housing_r", "housing_len")
cyl("Housing Flange", "-housing_len", "flange_r", "flange_t", op="join", targets=["Motor Housing"])
cyl("Housing Bore", "-housing_len - 1 mm", "bore/2", "housing_len + 1 mm - hwall", op="cut", targets=["Motor Housing"])
cyl("Housing Boss Hole", "-hwall - 1 mm", "(boss_d + boss_clear)/2", "hwall + 2 mm", op="cut", targets=["Motor Housing"])
for i, a in enumerate(ANG3, 1):
    hole_in("Motor Housing", f"Housing Insert Hole {i}", ["-housing_len", *yz("pcd_h/2", a)], "insert_hole_d", [1, 0, 0], "insert_depth")

# ================= hub and blades =================
cyl("Hub", "hub_gap", "hub_r", "hub_end - hub_gap")
cyl("Hub Bore", "hub_gap - 1 mm", "(shaft_d + shaft_fit)/2", "bore_depth + 1 mm", op="cut", targets=["Hub"])
hole_in("Hub", "Set Screw Insert Hole", ["x_set", "0 mm", "hub_r"], "insert_hole_d", [0, 0, -1], "insert_depth")
add("solid.hole", position=["x_set", "0 mm", "hub_r - insert_depth"], clearance="M3", fit="normal", type="simple", direction=[0, 0, -1],
    depth="hub_r - insert_depth + 1 mm", name="Set Screw Pilot", targets=["Hub"])
box("Blade", ["x_b - blade_chord/2", "hub_r - 1 mm", "-blade_t/2"], "blade_chord", "blade_r - hub_r + 1 mm", "blade_t")
add("solid.move", bodies=["Blade"], origin=["x_b", "0 mm", "0 mm"], axis=[0, 1, 0], angle="blade_pitch", name="Pitch Blade")
add("solid.combine", target="Hub", tools=["Blade"], operation="join", name="Join Blades")
pat(features=["Join Blades"], count="blade_n", name="Blade Pattern")

# ================= rear grille =================
cyl("Rear Grille", "x_plate0", "shroud_or", "x_split - x_plate0")
cyl("Rear Grille Inside", "x_plate0 - 1 mm", "shroud_ir", "x_split - x_plate0 + 2 mm", op="cut", targets=["Rear Grille"])
# lap joint: the rear ring keeps its outer half for the last lap_l
cyl("Rear Lap Cut", "x_split - lap_l", "shroud_ir + lap_t", "lap_l + 1 mm", op="cut", targets=["Rear Grille"])
# spokes as a joined feature patterned about the axis, then the hub plate, spigot and rings
box("Rear Spoke", ["x_plate0", "flange_r - 1 mm", "-spoke_t/2"], "spoke_t + 1 mm", "shroud_ir - flange_r + 2 mm", "spoke_t", op="join", targets=["Rear Grille"])
pat(features=["Rear Spoke"], count="spoke_n", name="Rear Spoke Pattern")
cyl("Hub Plate", "x_plate0", "flange_r", "plate_t", op="join", targets=["Rear Grille"])
cyl("Spigot", "x_plate0 + plate_t", "bore/2 - spig_clear", "spig", op="join", targets=["Rear Grille"])
for k in (1, 2, 3):
    ring("Rear Grille", f"Rear Ring {k}", "x_plate0", f"grille_r{k} - grille_rw/2", f"grille_r{k} + grille_rw/2", "spoke_t + 1 mm")
# rear ears (insert lugs), pivot pads
for i, a in enumerate(ANG4, 1):
    y, z = yz("lug_rc", a)
    cyl(f"Rear Lug {i}", "x_split - lug_rl", "boss_od/2", "lug_rl", op="join", targets=["Rear Grille"], y=y, z=z)
for i, a in enumerate(ANG4, 1):
    y, z = yz("lug_rc", a)
    hole_in("Rear Grille", f"Rear Insert Hole {i}", ["x_split", y, z], "insert_hole_d", [-1, 0, 0], "insert_depth")
for s, sg in (("L", ""), ("R", "-")):
    cyl(f"Pivot Pad {s}", "x_pivot", "pad_r", "pad_h + 2 mm", op="join", targets=["Rear Grille"], axis=(0, 1 if not sg else -1, 0), y=f"{sg}(shroud_or - 2 mm)", z="0 mm")
    hole_in("Rear Grille", f"Pivot Insert Hole {s}", ["x_pivot", f"{sg}(shroud_or + pad_h)", "0 mm"], "insert_hole_d", [0, -1 if not sg else 1, 0], "insert_depth")
# housing screws through the hub plate, and the cable passage
for i, a in enumerate(ANG3, 1):
    cbhole("Rear Grille", f"Plate Screw Hole {i}", ["x_plate0", *yz("pcd_h/2", a)], [1, 0, 0], "plate_t")
cyl("Cable Passage", "x_plate0 - 1 mm", "cable_d/2", "plate_t + 2 mm", op="cut", targets=["Rear Grille"], y="0 mm", z="-(flange_r + cap_r)/2 + 3 mm")

# ================= front grille =================
cyl("Front Grille", "x_split", "shroud_or", "front_len")
cyl("Front Grille Inside", "x_split - 1 mm", "shroud_ir", "front_len + 2 mm", op="cut", targets=["Front Grille"])
# lap lip: the inner half, reaching back into the rear ring, lap_fit smaller than the rear ring's outer half
ring("Front Grille", "Front Lap Lip", "x_split - lap_l", "shroud_ir", "shroud_ir + lap_t - lap_fit", "lap_l + 1 mm")
# cage: spokes, centre disc, rings
box("Front Spoke", ["x_fg", "cap_r - 1 mm", "-spoke_t/2"], "front_plate_t", "shroud_ir - cap_r + 2 mm", "spoke_t", op="join", targets=["Front Grille"])
pat(features=["Front Spoke"], count="spoke_n", name="Front Spoke Pattern")
cyl("Front Cap", "x_fg", "cap_r", "front_plate_t", op="join", targets=["Front Grille"])
for k in (1, 2, 3):
    ring("Front Grille", f"Front Ring {k}", "x_fg", f"grille_r{k} - grille_rw/2", f"grille_r{k} + grille_rw/2", "front_plate_t")
for i, a in enumerate(ANG4, 1):
    y, z = yz("lug_rc", a)
    cyl(f"Front Lug {i}", "x_split", "boss_od/2", "lug_t", op="join", targets=["Front Grille"], y=y, z=z)
for i, a in enumerate(ANG4, 1):
    y, z = yz("lug_rc", a)
    cbhole("Front Grille", f"Front Screw Hole {i}", ["x_split + lug_t", y, z], [-1, 0, 0], "lug_t")

# ================= base with yoke =================
add("sketch.create", plane="XY", name="Base Outline", offset="-axis_h")
add("sketch.draw.dimensioned", command="sketch.rectangle.rounded", params={"p0": ["x_pivot - base_l/2", "-base_w/2"], "p1": ["x_pivot + base_l/2", "base_w/2"], "radius": "base_r"},
    dimensions={})
add("sketch.finish")
add("solid.extrude", sketch="Base Outline", distance="base_t", name="Base", body_name="Base")
# yoke arms, each with a counterbored pivot hole from the outside
for s, sg in (("L", ""), ("R", "-")):
    ya = f"{sg}arm_in" if not sg else "-arm_out"
    box(f"Yoke Arm {s}", ["x_pivot - arm_w/2", ya, "-clear_low - 1 mm"], "arm_w", "arm_t", "clear_low + 1 mm", op="join", targets=["Base"])
    cyl(f"Yoke Top {s}", "x_pivot", "arm_w/2", "arm_t", op="join", targets=["Base"], axis=(0, 1, 0), y=ya, z="0 mm")
for s, sg, d in (("L", "", -1), ("R", "-", 1)):
    cbhole("Base", f"Pivot Screw Hole {s}", ["x_pivot", f"{sg}arm_out", "0 mm"], [0, d, 0], "arm_t")
# switch pocket in the front face, cable channel from the pocket to a passage under the rear grille
box("Switch Pocket", ["x_bfront - sw_depth", "-sw_w/2", "z_mid - sw_h/2"], "sw_depth + 1 mm", "sw_w", "sw_h", op="cut", targets=["Base"])
box("Cable Channel", ["x_cab - cable_d/2", "-cable_d/2", "z_mid - cable_d/2"], "x_bfront - sw_depth - x_cab + cable_d/2 + 1 mm", "cable_d", "cable_d", op="cut", targets=["Base"])
add("solid.cylinder", base=["x_cab", "0 mm", "z_mid"], axis=[0, 0, 1], radius="cable_d/2", height="-clear_low - z_mid + 1 mm", operation="cut", targets=["Base"], name="Cable Rise")

# ================= heat-set inserts (bought, envelopes) =================
for i, a in enumerate(ANG3, 1):
    insert_body(f"Housing Insert {i}", ["-housing_len", *yz("pcd_h/2", a)], [1, 0, 0])
for i, a in enumerate(ANG4, 1):
    insert_body(f"Lug Insert {i}", ["x_split", *yz("lug_rc", a)], [-1, 0, 0])
insert_body("Pivot Insert L", ["x_pivot", "shroud_or + pad_h", "0 mm"], [0, -1, 0])
insert_body("Pivot Insert R", ["x_pivot", "-(shroud_or + pad_h)", "0 mm"], [0, 1, 0])
insert_body("Set Screw Insert", ["x_set", "0 mm", "hub_r"], [0, 0, -1])

# ================= screws: SolidCraft ISO 4762 standard parts seated on each hole =================
# `at` takes numbers: these are the default pose (tilt 0). Each pick is on the clearance bore wall just under
# the counterbore floor (counterbore 3.5 deep, bore radius 1.7), so the screw follows its hole afterwards.
import math
def numv(name, v): NUM[name] = v
NUM = dict(hwall=3, motor_len=25.1, motor_end_gap=0.5, spig=3, plate_t=5, pcd_h=30, hub_gap=2, collar_l=8, shaft_d=2,
           set_len=8, blade_r=50, tip_gap=4, ring_wall=4, boss_h=1.5, shaft_len=10, blade_chord=18, blade_t=2, pitch=25,
           front_gap=4, front_plate_t=3, front_len=6, lug_out=1.8, lug_t=5, pad_h=8, x_pivot=-1)
N = NUM
housing_len = N["hwall"] + N["motor_len"] + N["motor_end_gap"] + N["spig"]
x_plate0 = -(housing_len + N["plate_t"])
shroud_or = N["blade_r"] + N["tip_gap"] + N["ring_wall"]
hub_r = N["set_len"] + 0.7
collar_end = N["hub_gap"] + N["collar_l"]
x_ext = N["blade_chord"]*math.cos(math.radians(N["pitch"])) + N["blade_t"]*math.sin(math.radians(N["pitch"]))
x_front = collar_end + x_ext + N["front_gap"] + N["front_plate_t"]
x_split = x_front - N["front_len"]
lug_rc = shroud_or + N["lug_out"]
x_set = N["hub_gap"] + N["collar_l"]/2
BR = 1.7
def pol(r, a): return r*math.cos(math.radians(a)), r*math.sin(math.radians(a))
plate_at = [[round(x_plate0 + 3.5 + 0.5, 3), round(pol(N["pcd_h"]/2, a)[0] + BR, 3), round(pol(N["pcd_h"]/2, a)[1], 3)] for a in (90, 210, 330)]
add("parts.insert", family="socket_head_cap_screw", size="M3", length=6, name="Housing Screw", at=plate_at)
lug_at = [[round(x_split + N["lug_t"] - 3.5 - 0.5, 3), round(pol(lug_rc, a)[0] + BR, 3), round(pol(lug_rc, a)[1], 3)] for a in (45, 135, 225, 315)]
add("parts.insert", family="socket_head_cap_screw", size="M3", length=6, name="Shroud Screw", at=lug_at)
arm_out = shroud_or + N["pad_h"] + 0.5 + 5
add("parts.insert", family="socket_head_cap_screw", size="M3", length=8, name="Pivot Screw L", at=[[N["x_pivot"] + BR, round(arm_out - 3.5 - 0.5, 3), 0]])
add("parts.insert", family="socket_head_cap_screw", size="M3", length=8, name="Pivot Screw R", at=[[N["x_pivot"] + BR, -round(arm_out - 3.5 - 0.5, 3), 0]])
add("parts.insert", family="socket_head_cap_screw", size="M3", length=8, name="Set Screw", point=[round(x_set, 3), 0, round(hub_r, 3)], direction=[0, 0, -1], flip=True)

# ================= pose: tilt the fan about the pivot =================
FAN = ["Motor", "Motor Housing", "Hub", "Rear Grille", "Front Grille",
       *[f"Housing Insert {i}" for i in (1, 2, 3)], *[f"Lug Insert {i}" for i in (1, 2, 3, 4)],
       "Pivot Insert L", "Pivot Insert R", "Set Screw Insert",
       "Body1", "Body1 (Housing Screw:2)", "Body1 (Housing Screw:3)",
       "Body2", "Body2 (Shroud Screw:2)", "Body2 (Shroud Screw:3)", "Body2 (Shroud Screw:4)"]
add("solid.move", bodies=FAN, origin=["x_pivot", "0 mm", "0 mm"], axis=[0, 1, 0], angle="-tilt_angle", name="Tilt Fan")
add("solid.move", bodies=["Body5"], origin=["x_pivot", "0 mm", "0 mm"], axis=[0, 1, 0], angle="-tilt_angle", name="Tilt Set Screw")

# ================= print faces (numbers are the default, untilted pose) =================
hub_end = collar_end + x_ext
add("body.print_face", body="Motor Housing", point=[0, 8, 0])
add("body.print_face", body="Rear Grille", point=[round(x_plate0, 3), 17, 0])
add("body.print_face", body="Front Grille", point=[round(x_front, 3), 0, 5])
add("body.print_face", body="Hub", point=[round(hub_end, 3), 0, 4])
clear_low_n = max(shroud_or, shroud_or*math.cos(math.radians(20)) + max(-1 - x_plate0, x_front + 1)*math.sin(math.radians(20))) + 3
add("body.print_face", body="Base", point=[-1, 0, round(-(clear_low_n + 24), 3)])

# ================= interference: every overlap is declared =================
PRESS = [[h, f"{i}", "heat-set insert melts into its hole (D1 4.6 in D3 4.0)"] for h, i in
         [("Motor Housing", f"Housing Insert {k}") for k in (1, 2, 3)] + [("Rear Grille", f"Lug Insert {k}") for k in (1, 2, 3, 4)]
         + [("Rear Grille", "Pivot Insert L"), ("Rear Grille", "Pivot Insert R"), ("Hub", "Set Screw Insert")]]
PRESS.append(["Motor", "Body5", "set screw tip bites 0.3 mm into the 2 mm shaft (hub_r = set_len + 0.7)"])
add("inspect.interference", exclude_pairs=PRESS)
out = sys.argv[1] if len(sys.argv) > 1 else "build.json"
json.dump({"commands": c}, open(out, "w"), indent=1)

# ================= exploded preview: the same build, parts pulled apart along the fan axis =================
x = [k for k in c if k["command"] != "inspect.interference"]
def mv(bodies, t, nm): x.append({"command": "solid.move", "params": {"bodies": bodies, "translate": t, "name": "Explode " + nm}})
mv(["Front Grille"], [75, 0, 0], "Front Grille")
mv(["Body2", "Body2 (Shroud Screw:2)", "Body2 (Shroud Screw:3)", "Body2 (Shroud Screw:4)"], [100, 0, 0], "Shroud Screws")
mv(["Hub", "Set Screw Insert", "Body5"], [40, 0, 0], "Hub")
mv(["Motor"], [-45, 0, 0], "Motor")
mv(["Rear Grille", *[f"Lug Insert {k}" for k in (1, 2, 3, 4)], "Pivot Insert L", "Pivot Insert R"], [-80, 0, 0], "Rear Grille")
mv(["Body1", "Body1 (Housing Screw:2)", "Body1 (Housing Screw:3)"], [-105, 0, 0], "Housing Screws")
mv(["Base"], [0, 0, -30], "Base")
mv(["Body3"], [0, 25, -30], "Pivot Screw L")
mv(["Body4"], [0, -25, -30], "Pivot Screw R")
json.dump({"commands": x}, open(out.replace("build.json", "exploded-build.json"), "w"), indent=1)
