"""Writes build.json, exploded-build.json and the subassembly scripts for four-axis-desktop-robot-arm. Edit this, not those.

A four-axis desktop arm built from four library entries, brought in whole with importer.py (every parameter, sketch,
feature and body gets a prefix, so each keeps working from its own parameters), plus the arm's own parts:

  base       worm-drive-turntable (tt_, "Turntable "): J1, yaw. The platter carries the arm.
  shoulder   nema17-planetary-gearbox (sg_, "Shoulder "): J2. Its housing bolts to the Shoulder Tower; its output
             stub turns the upper arm through the Shoulder Hub.
  upper arm  gt2-belt-pulley-tensioner (ua_, "Upper Arm "), C 84.5 mm for a 232 mm belt: its plates are the upper
             arm, its drive axis is the shoulder axis and its driven axis is the elbow.
  elbow      nema17-planetary-gearbox again (eg_, "Elbow "): J3. It rides on the upper arm on the Elbow Mount and
             turns the belt's drive shaft through the Elbow Coupler; the 20:40 belt halves its turn at the elbow.
  forearm    Forearm (hub on the driven shaft, bar, wrist servo mount) with a Hitec HS-311 for J4, wrist roll, and
             the Forearm Duct for cables.
  gripper    servo-parallel-jaw-gripper (gr_, "Gripper ") on the Wrist Bracket, which sits on the wrist servo's spline.
  covers     Upper Arm Cover (a swept channel over the belt's open edge, with a cable groove) and two Cable Clips.

The arm adds features to some imported parts, each named "Arm ...": insert holes in the shoulder and elbow housings'
motor faces, in the upper arm's back plate (Shoulder Hub) and front plate (Elbow Mount), the platter's four tower
screw holes, and the gripper palm's wrist holes opened to inserts from below.

Zero pose: the upper arm straight up, the forearm and gripper pointing along +X. Every module is built in its own frame,
given its print faces there, and placed with a fixed move; the joints j1 to j4 then turn their groups, the distal joints
first, with each gear train's internal parts (planets, suns, worm) turned by its ratio so meshes stay true. World: Z
up, the turntable axis X = Y = 0, the floor's underside Z = 0; the shoulder axis runs along Y at X 0, Z 115.
"""
import json, sys, os
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
from importer import load, namespace
LIB = os.path.dirname(here)

c = []
SUB = {k: [] for k in ("base", "shoulder", "upper-arm", "elbow", "forearm", "gripper", "covers")}
cur = [None]
PARAMS = []
def add(cmd, **p):
    k = {"command": cmd, "params": p}; c.append(k)
    if cmd == "parameters.add": PARAMS.append(k)
    elif cur[0]: SUB[cur[0]].append(k)
def par(n, e, cm, **kw): add("parameters.add", name=n, expression=e, comment=cm, **kw)

HSV = 115   # shoulder axis height (mm); the print-face points below are numeric, so they follow it here
P = [
 ("j1", "0 deg", "J1, base yaw: the platter's turn about Z. Range -90 to 90 deg.", True),
 ("j2", "0 deg", "J2, shoulder: the upper arm's tilt from vertical, positive forward (+X). Range -30 to 45 deg.", True),
 ("j3", "0 deg", "J3, elbow: the forearm's turn from horizontal, positive down. Range -60 to 60 deg.", True),
 ("j4", "0 deg", "J4, wrist roll: the gripper's turn about the forearm. Range -90 to 90 deg.", True),
]
for n, e, cm, f in P: par(n, e, cm, favorite=f)
F = [
 ("Hs", f"{HSV} mm", "Shoulder axis height: the elbow gearbox and its mount swing round the shoulder axis, their lowest corners 56.6 mm from it, so the axis stands 59 mm over the platter."), ("yA", "-60 mm", "Shoulder gearbox's motor face, along Y."),
 ("yU", "-14.5 mm", "Upper arm's back plate outer face, along Y: the shoulder gearbox's stub end."),
 ("yB", "73 mm", "Elbow gearbox's motor face, along Y: its stub ends 1 mm short of the drive shaft's."),
 ("Lf", "100 mm", "Elbow axis to the wrist servo's mounting plate."),
 ("yr", "20.75 mm", "Forearm's mid-plane and the wrist roll axis, along Y."),
 ("zr_o", "22 mm", "Wrist roll axis above the elbow axis."),
 ("ins_hole", "4.0 mm", "M3 x 5.7 insert hole (hardware/INVENTORY.md)."), ("ins_dp", "6.5 mm", "Insert hole depth: 5.7 mm insert and 0.8 mm."),
 ("clear_d", "3.4 mm", "M3 clearance (ISO 273)."), ("cb_d", "6 mm", "Counterbore for an M3 socket head (ISO 4762)."),
 ("sc", "0.05 mm", "Radial gap round shafts in D bores (press fit, fit-test-coupon)."),
 ("sv_c", "0.25 mm", "Gap round the wrist servo's case, as servo-parallel-jaw-gripper."),
 ("spl_d", "6 mm", "HS-311 spline, 24 teeth (Hitec spec)."), ("spl_c", "0.05 mm", "Radial gap round the spline in its socket."),
 ("ear_t", "4 mm", "Wrist Bracket ears under the palm."),
 ("tw_hw", "45 mm", "Shoulder Tower flange half width: its inserts at x 25 mm clear the roller heads."),
 ("hub_d", "40 mm", "Shoulder Hub: covers the back plate screws on 15 mm radius with cb_d heads."),
 ("coup_d", "16 mm", "Elbow Coupler: 4 mm wall round the 8 mm shafts."),
 ("fh_d", "24 mm", "Forearm hub round the driven shaft."),
 ("boss_d", "7 mm", "Forearm Duct screw bosses."),
 ("wh_d", "11 mm", "Wrist Bracket hub round the spline socket."),
]
for n, e, cm in F: par(n, e, "Fixed constant: " + cm)
Dv = [
 ("ze", "Hs + ua_C", "Elbow axis height."), ("zr", "ze + zr_o", "Wrist roll axis height."),
 ("xs0", "Lf - 20.5 mm", "Wrist servo case base, along X (its tabs' underside on the mount plate at Lf + 6)."),
 ("xp0", "xs0 + 49 mm", "Gripper palm's back edge: hub 2.5 mm over the case top, 4 mm hub, 6 mm back plate."),
]

def sk(name, z=None, plane="XY"): add("sketch.create", plane=plane, name=name, **({"offset": z} if z is not None else {}))
def box(x0, x1, y0, y1): add("sketch.rectangle.two_point", p0=[x0, y0], p1=[x1, y1])
def circ(cx, cy, d): add("sketch.circle.center", center=[cx, cy], diameter=d)
def ext(sketch, dist, body=None, op="join", target=None):
    if body: add("solid.extrude", sketch=sketch, distance=dist, name=sketch, body_name=body)
    else: add("solid.extrude", sketch=sketch, distance=dist, operation=op, targets=[target], name=sketch)
def hole(name, pos, d, depth, target, direction=None, **kw):
    add("solid.hole", position=pos, diameter=d, depth=depth, type=kw.pop("type", "simple"), name=name, targets=[target], **({"direction": direction} if direction else {}), **kw)
def dpro(cu, cv, r, f, ang=0):
    """D profile in the current sketch: flat at distance f from (cu, cv), its normal at ang (0: +u, 90: +v)"""
    import math
    cs, sn = round(math.cos(math.radians(ang)), 9), round(math.sin(math.radians(ang)), 9)
    P = lambda a, b: [f"{cu} + ({a})*({cs}) - ({b})*({sn})", f"{cv} + ({a})*({sn}) + ({b})*({cs})"]
    h = f"sqrt(({r})^2 - ({f})^2)"
    add("sketch.arc.three_point", start=P(f, h), end=P(f, f"-{h}"), through=P(f"-({r})", "0 mm"))
    add("sketch.line", points=[P(f, f"-{h}"), P(f, h)])
def mv(name, bodies, **kw): add("solid.move", bodies=bodies, name=name, **kw)

# ============ imported modules, each in its own frame ==============================================
MODS = {}
def imp(sub, entry, pp, npf, ov=None):
    cur[0] = sub
    cmds, bodies = namespace(load(os.path.join(LIB, entry, "build.json")), pp, npf, ov)
    for k in cmds: add(k["command"], **k["params"])
    MODS[pp] = bodies
imp("base", "worm-drive-turntable", "tt_", "Turntable ")
imp("shoulder", "nema17-planetary-gearbox", "sg_", "Shoulder ")
imp("elbow", "nema17-planetary-gearbox", "eg_", "Elbow ")
imp("upper-arm", "gt2-belt-pulley-tensioner", "ua_", "Upper Arm ", {"C": "84.5 mm", "slack": "2.520146 mm"})
imp("gripper", "servo-parallel-jaw-gripper", "gr_", "Gripper ")
cur[0] = None
for n, e, cm in Dv: par(n, e, "Derived: " + cm)

# ---- the arm's features on imported parts, in their own frames -------------------------------------
cur[0] = "base"
for i, (x, y) in enumerate([("-25 mm", "-46 mm"), ("25 mm", "-46 mm"), ("-25 mm", "-24 mm"), ("25 mm", "-24 mm")]):
    hole(f"Arm Tower Screw Hole {i+1}", [x, y, "tt_z_pl + tt_platter_t"], "clear_d", "tt_platter_t", "Turntable Platter")
for pre, nm in (("sg_", "Shoulder"), ("eg_", "Elbow")):
    cur[0] = "shoulder" if pre == "sg_" else "elbow"
    for i, (sx, sy) in enumerate([(a, b) for a in "-+" for b in "-+"]):
        hole(f"Arm {nm} Mount Insert {i+1}", [f"{sx}{pre}ins_o", f"{sy}{pre}ins_o", "0 mm"], "ins_hole", "ins_dp", f"{nm} Ring Housing", [0, 0, 1])
cur[0] = "upper-arm"
for i, (x, y) in enumerate([(a, b) for a in (-10.607, 10.607) for b in (-10.607, 10.607)]):
    hole(f"Arm Hub Insert {i+1}", [f"{x} mm", f"{y} mm", "0 mm"], "ins_hole", "ins_dp", "Upper Arm Back Plate", [0, 0, 1])
for i, y in enumerate(("-26 mm", "-8 mm")):
    hole(f"Arm Mount Insert {i+1}", ["52 mm", y, "ua_z_fo"], "ins_hole", "ins_dp", "Upper Arm Front Plate")
for i, x in enumerate(("20 mm", "60 mm")):   # into the back plate's edge, for the Upper Arm Cover
    hole(f"Arm Cover Insert {i+1}", [x, "ua_yt", "4.5 mm"], "ins_hole", "ins_dp", "Upper Arm Back Plate", [0, -1, 0])
cur[0] = "gripper"
for i, s in enumerate("-+"):
    hole(f"Arm Wrist Insert {i+1}", [f"{s}gr_wx", "gr_wy", "-gr_pb"], "ins_hole", "ins_dp", "Gripper Palm", [0, 0, 1])

# ---- placing the modules (fixed moves) -------------------------------------------------------------
def place(sub, bodies, rows, t, name):
    cur[0] = sub; mv(name + " Turn", bodies, matrix=[rows[0] + [0], rows[1] + [0], rows[2] + [0]]); mv(name, bodies, translate=t)
place("shoulder", MODS["sg_"], [[1, 0, 0], [0, 0, 1], [0, -1, 0]], ["0 mm", "yA", "Hs"], "Place Shoulder Gearbox")     # x->x, y->-z, z->y
place("elbow", MODS["eg_"], [[1, 0, 0], [0, 0, -1], [0, 1, 0]], ["0 mm", "yB", "Hs"], "Place Elbow Gearbox")        # x->x, y->z, z->-y
place("upper-arm", MODS["ua_"], [[0, 1, 0], [0, 0, 1], [1, 0, 0]], ["0 mm", "yU", "Hs"], "Place Upper Arm")            # x->z, y->x, z->y
place("gripper", MODS["gr_"], [[0, 1, 0], [-1, 0, 0], [0, 0, 1]], ["xp0 + 14 mm", "yr", "zr + 24 mm"], "Place Gripper")  # x->-y, y->x, z->z

# ============ the arm's own parts, in the world at the zero pose ====================================
# Shoulder Tower: a flange on the platter (four M3 x 10 up through the platter into its inserts), an upright plate the
# shoulder housing's motor face screws to (four M3 x 10 from behind into the housing's new inserts), two gussets.
cur[0] = "shoulder"
sk("Tower Flange", "tt_z_pl + tt_platter_t"); box("-tw_hw", "tw_hw", "yA - 12 mm", "yA + 42 mm"); add("sketch.finish"); ext("Tower Flange", "8 mm", body="Shoulder Tower")
for i, (x, y) in enumerate([("-25 mm", "-46 mm"), ("25 mm", "-46 mm"), ("-25 mm", "-24 mm"), ("25 mm", "-24 mm")]):
    hole(f"Tower Insert Hole {i+1}", [x, y, "tt_z_pl + tt_platter_t"], "ins_hole", "ins_dp", "Shoulder Tower", [0, 0, 1])
sk("Tower Plate", "tt_z_pl + tt_platter_t + 8 mm"); box("-40 mm", "40 mm", "yA - 6 mm", "yA"); add("sketch.finish")
ext("Tower Plate", "Hs + 40 mm - (tt_z_pl + tt_platter_t + 8 mm)", target="Shoulder Tower")
sk("Tower Motor Window", "yA - 6 mm", plane="XZ"); box("-21.5 mm", "21.5 mm", "-(Hs - 21.5 mm)", "-(Hs + 21.5 mm)"); add("sketch.finish")
ext("Tower Motor Window", "6 mm", op="cut", target="Shoulder Tower")
for i, (sx, sz) in enumerate([(a, b) for a in "-+" for b in "-+"]):
    add("solid.hole", position=[f"{sx}sg_ins_o", "yA - 6 mm", f"Hs {sz} sg_ins_o"], diameter="clear_d", depth="6 mm", type="simple",
        direction=[0, 1, 0], name=f"Tower Screw Hole {i+1}", targets=["Shoulder Tower"])
for i, x in enumerate(("36 mm", "-40 mm")):
    sk(f"Tower Gusset {i+1}", x, plane="YZ")
    add("sketch.line", closed=True, points=[["yA", "tt_z_pl + tt_platter_t + 8 mm"], ["-20 mm", "tt_z_pl + tt_platter_t + 8 mm"], ["yA", "Hs - 30 mm"]])
    add("sketch.finish"); ext(f"Tower Gusset {i+1}", "4 mm", target="Shoulder Tower")
add("body.print_face", body="Shoulder Tower", point=[0, -30, 56])
# Cable clips on the tower plate's back: a bridge over a 6 x 4 mm channel, one M3 x 6 (counterbored) into a short insert in
# the plate, on the clip's outer side
for i, s in enumerate((-1, 1)):
    nm = f"Cable Clip {i+1}"; x = f"{s*28} mm"; xs = f"{s*35} mm"
    add("sketch.create", plane="XZ", name=nm, offset="yA - 6 mm")
    box(f"{s*22} mm", f"{s*39} mm", "-(Hs + 30 mm)", "-(Hs + 38 mm)"); add("sketch.finish")
    add("solid.extrude", sketch=nm, distance="-6 mm", name=nm, body_name=nm)
    add("sketch.create", plane="XZ", name=nm + " Channel", offset="yA - 6 mm"); box(f"{s*25} mm", f"{s*31} mm", "-(Hs + 30 mm)", "-(Hs + 38 mm)"); add("sketch.finish")
    add("solid.extrude", sketch=nm + " Channel", distance="-4 mm", operation="cut", targets=[nm], name=nm + " Channel")
    add("solid.hole", position=[xs, "yA - 12 mm", "Hs + 34 mm"], diameter="clear_d", depth="6 mm", type="counterbore", cb_diameter="cb_d",
        cb_depth="3.5 mm", direction=[0, 1, 0], name=nm + " Screw Hole", targets=[nm])
    add("solid.hole", position=[xs, "yA - 6 mm", "Hs + 34 mm"], diameter="ins_hole", depth="4 mm", type="simple", direction=[0, 1, 0],
        name=nm + " Insert Hole", targets=["Shoulder Tower"])
    add("body.print_face", body=nm, point=[s*24, -72, HSV + 34])
# Shoulder Hub: on the shoulder gearbox's stub (D bore), four M3 x 10 into the upper arm's back plate
sk("Shoulder Hub", "-25.5 mm", plane="XZ"); circ("0 mm", "-Hs", "hub_d"); add("sketch.finish"); ext("Shoulder Hub", "11 mm", body="Shoulder Hub")
sk("Shoulder Hub Bore", "-25.5 mm", plane="XZ"); dpro("0 mm", "-Hs", "4 mm + sc", "3.5 mm + sc", 0); add("sketch.finish")
ext("Shoulder Hub Bore", "11 mm", op="cut", target="Shoulder Hub")
for i, (x, z) in enumerate([(a, b) for a in (-10.607, 10.607) for b in (-10.607, 10.607)]):
    add("solid.hole", position=[f"{x} mm", "-25.5 mm", f"Hs + {z} mm"], diameter="clear_d", depth="11 mm", type="counterbore", cb_diameter="cb_d",
        cb_depth="7.5 mm", direction=[0, 1, 0], name=f"Shoulder Hub Screw Hole {i+1}", targets=["Shoulder Hub"])
add("body.print_face", body="Shoulder Hub", point=[0, -25.5, HSV + 16])

# ============ elbow drive: coupler and mount ========================================================
cur[0] = "elbow"
sk("Elbow Coupler", "15 mm", plane="XZ"); circ("0 mm", "-Hs", "coup_d"); add("sketch.finish"); ext("Elbow Coupler", "23.5 mm", body="Elbow Coupler")
sk("Coupler Shaft Bore", "15 mm", plane="XZ"); dpro("0 mm", "-Hs", "4 mm + sc", "3.5 mm + sc", -90); add("sketch.finish")   # flat toward +Z
ext("Coupler Shaft Bore", "11.5 mm", op="cut", target="Elbow Coupler")
sk("Coupler Gearbox Bore", "27.5 mm", plane="XZ"); dpro("0 mm", "-Hs", "4 mm + sc", "3.5 mm + sc", 0); add("sketch.finish")  # flat toward +X
ext("Coupler Gearbox Bore", "11 mm", op="cut", target="Elbow Coupler")
add("body.print_face", body="Elbow Coupler", point=[0, 15, HSV + 6])
sk("Elbow Mount Plate", "yB", plane="XZ"); box("-40 mm", "40 mm", "-(Hs - 40 mm)", "-(Hs + 44 mm)"); add("sketch.finish")
ext("Elbow Mount Plate", "6 mm", body="Elbow Mount")
sk("Elbow Mount Window", "yB", plane="XZ"); box("-21.5 mm", "21.5 mm", "-(Hs - 21.5 mm)", "-(Hs + 21.5 mm)"); add("sketch.finish")
ext("Elbow Mount Window", "6 mm", op="cut", target="Elbow Mount")
for i, (sx, sz) in enumerate([(a, b) for a in "-+" for b in "-+"]):
    add("solid.hole", position=[f"{sx}eg_ins_o", "yB + 6 mm", f"Hs {sz} eg_ins_o"], diameter="clear_d", depth="6 mm", type="simple",
        direction=[0, -1, 0], name=f"Elbow Mount Screw Hole {i+1}", targets=["Elbow Mount"])
sk("Elbow Mount Wall", "ua_z_fo + yU", plane="XZ"); box("-34 mm", "0 mm", "-(Hs + 36 mm)", "-(Hs + 44 mm)"); add("sketch.finish")
ext("Elbow Mount Wall", "yB - (ua_z_fo + yU)", target="Elbow Mount")
sk("Elbow Mount Foot", "ua_z_fo + yU", plane="XZ"); box("-34 mm", "0 mm", "-(Hs + 44 mm)", "-(Hs + 60 mm)"); add("sketch.finish")
ext("Elbow Mount Foot", "6 mm", target="Elbow Mount")
for i, x in enumerate(("-26 mm", "-8 mm")):
    add("solid.hole", position=[x, "ua_z_fo + yU + 6 mm", "Hs + 52 mm"], diameter="clear_d", depth="6 mm", type="counterbore", cb_diameter="cb_d",
        cb_depth="2 mm", direction=[0, -1, 0], name=f"Elbow Mount Foot Hole {i+1}", targets=["Elbow Mount"])
add("body.print_face", body="Elbow Mount", point=[0, 79, HSV + 40])

# ============ forearm ===============================================================================
cur[0] = "forearm"
sk("Forearm Hub", "ua_z_fo + yU + 0.5 mm", plane="XZ"); circ("0 mm", "-ze", "fh_d"); add("sketch.finish")
ext("Forearm Hub", "11.5 mm", body="Forearm")
sk("Forearm Bar", "ua_z_fo + yU + 0.5 mm", plane="XZ"); box("0 mm", "Lf - 0.5 mm", "-(ze - 10 mm)", "-(ze + 10 mm)"); add("sketch.finish")
ext("Forearm Bar", "11.5 mm", target="Forearm")
sk("Forearm Bore", "ua_z_fo + yU + 0.5 mm", plane="XZ"); dpro("0 mm", "-ze", "4 mm + sc", "3.5 mm + sc", -90); add("sketch.finish")
ext("Forearm Bore", "11.5 mm", op="cut", target="Forearm")
# wrist servo mount plate: the HS-311's tabs on its +X face, the case through a window
sk("Wrist Mount Plate", "Lf - 0.5 mm", plane="YZ"); box("yr - 16 mm", "yr + 16 mm", "ze - 10 mm", "zr + 42 mm"); add("sketch.finish")
ext("Wrist Mount Plate", "6.5 mm", target="Forearm")
sk("Wrist Servo Window", "Lf - 0.5 mm", plane="YZ"); box("yr - (10 mm + sv_c)", "yr + 10 mm + sv_c", "zr - (10 mm + sv_c)", "zr + 30 mm + sv_c"); add("sketch.finish")
ext("Wrist Servo Window", "6.5 mm", op="cut", target="Forearm")
for i, (dy, dz) in enumerate([(-5.1, -13.9), (5.1, -13.9), (-5.1, 33.9), (5.1, 33.9)]):
    hole(f"Wrist Servo Insert {i+1}", ["Lf + 6 mm", f"yr + {dy} mm", f"zr + {dz} mm"], "ins_hole", "6.5 mm", "Forearm", [-1, 0, 0])
for i, x in enumerate(("30 mm", "60 mm")):
    hole(f"Duct Insert Hole {i+1}", [x, "ua_z_fo + yU + 12 mm", "ze"], "ins_hole", "ins_dp", "Forearm", [0, -1, 0])
add("body.print_face", body="Forearm", point=[50, 15, HSV + 84.5])
# Forearm Duct: a channel swept along the bar's +Y face, two bosses for M3 x 10 into the bar's inserts
yd = "ua_z_fo + yU + 12 mm"
sk("Forearm Duct Section", "14 mm", plane="YZ")
add("sketch.line", closed=True, points=[[yd, "ze - 8 mm"], [f"{yd} + 6 mm", "ze - 8 mm"], [f"{yd} + 6 mm", "ze + 8 mm"], [yd, "ze + 8 mm"],
    [yd, "ze + 6.5 mm"], [f"{yd} + 4.5 mm", "ze + 6.5 mm"], [f"{yd} + 4.5 mm", "ze - 6.5 mm"], [yd, "ze - 6.5 mm"]])
add("sketch.finish")
sk("Forearm Duct Path", "0 mm", plane="XZ"); add("sketch.line", points=[["14 mm", "-ze"], ["75 mm", "-ze"]])
add("sketch.constraint.fix", entity="l1.start", fixed=True); add("sketch.constraint.fix", entity="l1.end", fixed=True); add("sketch.finish")
add("solid.sweep", sketch="Forearm Duct Section", path_sketch="Forearm Duct Path", path=["l1"], body_name="Forearm Duct", name="Forearm Duct")
for i, x in enumerate(("30 mm", "60 mm")):
    sk(f"Duct Boss {i+1}", yd, plane="XZ"); circ(x, "-ze", "boss_d"); add("sketch.finish"); ext(f"Duct Boss {i+1}", "4.5 mm", target="Forearm Duct")
    add("solid.hole", position=[x, f"{yd} + 6 mm", "ze"], diameter="clear_d", depth="6 mm", type="simple", direction=[0, -1, 0],
        name=f"Duct Screw Hole {i+1}", targets=["Forearm Duct"])
add("body.print_face", body="Forearm Duct", point=[45, 32.5, HSV + 84.5])
# Wrist Bracket: back plate with the spline hub, ears under the palm
cur[0] = "gripper"
sk("Wrist Back Plate", "xp0 - 6 mm", plane="YZ"); box("yr - 52 mm", "yr + 52 mm", "zr - 10 mm", "zr + 10 mm"); add("sketch.finish")
ext("Wrist Back Plate", "6 mm", body="Wrist Bracket")
sk("Wrist Hub", "xp0 - 10 mm", plane="YZ"); circ("yr", "zr", "wh_d"); add("sketch.finish"); ext("Wrist Hub", "4 mm", target="Wrist Bracket")
hole("Wrist Spline Socket", ["xp0 - 10 mm", "yr", "zr"], "spl_d + 2*spl_c", "2.5 mm", "Wrist Bracket", [1, 0, 0])
add("solid.hole", position=["xp0", "yr", "zr"], diameter="clear_d", depth="7.5 mm", type="counterbore", cb_diameter="cb_d", cb_depth="3 mm",
    direction=[-1, 0, 0], name="Wrist Horn Screw Hole", targets=["Wrist Bracket"])
for i, s in enumerate((-1, 1)):
    sk(f"Wrist Ear {i+1}", "zr + 10 mm - ear_t"); box("xp0", "xp0 + 12 mm", f"yr + {s*36} mm", f"yr + {s*52} mm"); add("sketch.finish")
    ext(f"Wrist Ear {i+1}", "ear_t", target="Wrist Bracket")
    hole(f"Wrist Ear Hole {i+1}", ["xp0 + 6 mm", f"yr + {s*44} mm", "zr + 10 mm - ear_t"], "clear_d", "ear_t", "Wrist Bracket", [0, 0, 1])
add("body.print_face", body="Wrist Bracket", point=[125, 50.75, HSV + 116.5])

# ============ covers ================================================================================
# Upper Arm Cover: a channel swept along the upper arm's +X edge, closing the belt's open side. Its lip sits on the back
# plate's outer face; two M3 x 10 into inserts in the back plate's edge hold it. A groove in its face carries cables.
cur[0] = "covers"
xe = "ua_yt"
sk("Upper Arm Cover Section", "Hs - 14.05 mm + 0.5 mm")
add("sketch.line", closed=True, points=[[f"{xe} - 4 mm", "yU - 2 mm"], [f"{xe} + 4 mm", "yU - 2 mm"], [f"{xe} + 4 mm", "-2.5 mm"], [f"{xe} + 2 mm", "-2.5 mm"],
    [f"{xe} + 2 mm", "2.5 mm"], [f"{xe} + 4 mm", "2.5 mm"], [f"{xe} + 4 mm", "-yU"], [xe, "-yU"], [xe, "yU"], [f"{xe} - 4 mm", "yU"]])
add("sketch.finish")
sk("Upper Arm Cover Path", "0 mm", plane="XZ"); add("sketch.line", points=[[xe, "-(Hs - 14.05 mm + 0.5 mm)"], [xe, "-(ze + ua_yt - 8 mm - 0.5 mm)"]])
add("sketch.constraint.fix", entity="l1.start", fixed=True); add("sketch.constraint.fix", entity="l1.end", fixed=True); add("sketch.finish")
add("solid.sweep", sketch="Upper Arm Cover Section", path_sketch="Upper Arm Cover Path", path=["l1"], body_name="Upper Arm Cover", name="Upper Arm Cover")
for i, z in enumerate(("Hs + 20 mm", "Hs + 60 mm")):
    hole(f"Cover Screw Hole {i+1}", [f"{xe} + 4 mm", "yU + 4.5 mm", z], "clear_d", "4 mm", "Upper Arm Cover", [-1, 0, 0])
add("body.print_face", body="Upper Arm Cover", point=[29.232, 10, HSV + 40])

# ============ joints: distal first ==================================================================
cur[0] = None
GR = MODS["gr_"] + ["Wrist Bracket"]
DRIVEN = ["Upper Arm Driven Shaft", "Upper Arm Driven Pulley", "Upper Arm Driven Back Washer", "Upper Arm Driven Front Washer"]
DRIVE = ["Upper Arm Drive Shaft", "Upper Arm Drive Pulley", "Upper Arm Drive Back Washer", "Upper Arm Drive Front Washer", "Elbow Coupler"]
def train(pre, nm, ang, sgn_z):
    """turn a gearbox's internals for a carrier turn `ang` about +Y (its axis on the shoulder line): each planet spins
    about its pin by -ang z_r/z_p, then carrier, pins and planets turn by ang, and the sun by ang (1 + z_r/z_s)"""
    for i, t in enumerate((0, 120, 240)):
        mv(f"{nm} Planet {i+1} Spin", [f"{nm} Planet {i+1}"], origin=[f"{pre}a_c*cos({t} deg)", "0 mm", f"Hs + ({sgn_z})*{pre}a_c*sin({t} deg)"],
           axis=[0, 1, 0], angle=f"-({ang})*{pre}z_r/{pre}z_p")
    mv(f"{nm} Carrier Turn", [f"{nm} Carrier", f"{nm} Planet Pin 1", f"{nm} Planet Pin 2", f"{nm} Planet Pin 3", f"{nm} Planet 1", f"{nm} Planet 2", f"{nm} Planet 3"]
       + (DRIVE if nm == "Elbow" else []), origin=["0 mm", "0 mm", "Hs"], axis=[0, 1, 0], angle=ang)
    mv(f"{nm} Sun Turn", [f"{nm} Sun"], origin=["0 mm", "0 mm", "Hs"], axis=[0, 1, 0], angle=f"({ang})*(1 + {pre}z_r/{pre}z_s)")
mv("J4 Wrist Roll", GR, origin=["0 mm", "yr", "zr"], axis=[1, 0, 0], angle="j4")
train("eg_", "Elbow", "2*j3", "+1")
ELBOW = GR + DRIVEN + ["Forearm", "Forearm Duct"]
mv("J3 Elbow", ELBOW, origin=["0 mm", "0 mm", "ze"], axis=[0, 1, 0], angle="j3")
train("sg_", "Shoulder", "j2", "-1")
SH = sorted(set(MODS["ua_"] + MODS["eg_"] + ELBOW + ["Shoulder Hub", "Elbow Mount", "Elbow Coupler", "Upper Arm Cover"]))
mv("J2 Shoulder", SH, origin=["0 mm", "0 mm", "Hs"], axis=[0, 1, 0], angle="j2")
YAW = sorted(set(SH + MODS["sg_"] + ["Turntable Platter", "Turntable Wheel", "Shoulder Tower", "Cable Clip 1", "Cable Clip 2"]))
mv("J1 Worm", ["Turntable Worm", "Turntable Coupler"], origin=["tt_a", "0 mm", "tt_z_m"], axis=[0, 1, 0], angle="-j1*tt_z_w")
mv("J1 Yaw", YAW, origin=["0 mm", "0 mm", "0 mm"], axis=[0, 0, 1], angle="j1")

# each module's own parts were checked in its entry; here the arm's parts against everything
OWN = ["Shoulder Tower", "Cable Clip 1", "Cable Clip 2", "Shoulder Hub", "Elbow Coupler", "Elbow Mount", "Forearm", "Forearm Duct", "Wrist Bracket", "Upper Arm Cover"]
add("inspect.interference", bodies=OWN, against="*")
out = sys.argv[1] if len(sys.argv) > 1 else "build.json"
json.dump({"commands": c}, open(out, "w"), indent=1)
x = [k for k in c if k["command"] not in ("inspect.interference", "body.print_face")]
def xmv(bodies, t): x.append({"command": "solid.move", "params": {"bodies": bodies, "translate": t, "name": "Explode " + bodies[0]}})
xmv(GR, [90, 0, 0]); xmv(["Wrist Bracket"], [-30, 0, 0]); xmv(["Forearm", "Forearm Duct"], [0, 70, 0]); xmv(["Forearm Duct"], [0, 25, 0])
xmv(sorted(set(MODS["eg_"] + ["Elbow Mount"])), [0, 110, 0]); xmv(["Elbow Coupler"], [0, 60, 0]); xmv(["Upper Arm Cover"], [60, 0, 0])
xmv(sorted(set(MODS["ua_"] + ["Upper Arm Cover"] + DRIVEN)), [0, 0, 60]); xmv(["Shoulder Hub"], [0, 0, 60])
xmv(sorted(set(MODS["sg_"] + ["Shoulder Tower", "Cable Clip 1", "Cable Clip 2"])), [0, 0, 70])
json.dump({"commands": x}, open(os.path.join(os.path.dirname(os.path.abspath(out)), "exploded-build.json"), "w"), indent=1)
os.makedirs(os.path.join(here, "subassemblies"), exist_ok=True)
for name, cmds in SUB.items():
    json.dump({"commands": PARAMS + cmds}, open(os.path.join(here, "subassemblies", f"{name}.build.json"), "w"), indent=1)
