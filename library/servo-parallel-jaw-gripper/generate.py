"""Writes build.json, exploded-build.json, the three pose designs' scripts and the subassembly scripts for
servo-parallel-jaw-gripper. Edit this, not those.

A servo-driven parallel-jaw gripper: each jaw rides on its own parallelogram four-bar, so it translates without
turning and its gripping face stays parallel to the other jaw's from open to closed. A Hitec HS-311 standard servo
hangs in a pocket under the palm; its 24 tooth output spline turns the Driver Gear, whose arm is the right
parallelogram's first link. The Driver Gear meshes with an equal Idler Gear, which turns the left side the other way,
so the two jaws move as mirror images. Printed posts on the palm are the motion limits: at full open each outer link
meets a post on its outer side, and at the closed limit each gear arm meets a post on its inner side.

  palm    Palm: the block the servo hangs in (pocket from below, tabs screwed up into inserts), the pivot screws'
          inserts, the stop posts and two wrist mounting holes.
  drive   Driver Gear, Idler Gear: equal module 1 gears with 24 teeth, each with the first link of its side's
          parallelogram; the Driver Gear has the spline socket and hub, the Idler Gear turns on an M3 pivot screw.
  links   Right Link, Left Link: the second link of each parallelogram, on an M3 pivot screw.
  jaws    Right Jaw, Left Jaw: a plate pinned to both links' far ends, and a finger with the gripping face.

World frame: Z up, Z = 0 the palm's top face, X across the jaws, Y along the fingers. The servo's axis is the Driver
Gear's centre at X = rp. The pose parameter sets the jaw gap: 0 full open (gap_open), 1 the closed limit (gap_closed),
0.5 half way in gap. Every link is built at angle 0 (pointing along +Y) and turned about its pivot by the angle that
gives the pose's gap; the jaws are moved by the same angle's offset, without turning.

The gears are a fixed pair (module 1, 24 teeth, 20 degree involute, 0.1 mm backlash) whose outlines gear.py computes.
"""
import json, sys, os
from math import pi, asin, sin, cos, radians
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gear

GM, ZG, BACKLASH = 1.0, 24, 0.1
R_PTS, _ = gear.outline(GM, ZG, backlash=BACKLASH)                   # a tooth faces -X, toward the mesh
L_PTS, _ = gear.outline(GM, ZG, backlash=BACKLASH, phase=pi / ZG)   # a gap faces +X, toward the mesh
r5 = lambda pts: [(round(x, 5), round(y, 5)) for x, y in pts]
R_PTS, L_PTS = r5(R_PTS), r5(L_PTS)

c = []
SUB = {"palm": [], "drive": [], "links": [], "jaws": []}
cur = [None]
PARAMS = []
def add(cmd, **p):
    k = {"command": cmd, "params": p}; c.append(k)
    if cur[0]: SUB[cur[0]].append(k)
def par(n, e, cm, **kw):
    k = {"command": "parameters.add", "params": dict(name=n, expression=e, comment=cm, **kw)}; c.append(k); PARAMS.append(k)

P = [
 ("gap_open", "50 mm", "Jaw gap at full open: the open stops are set from it. Range 40 to 56 mm.", True),
 ("gap_closed", "4 mm", "Jaw gap at the closed limit: the closed stops are set from it. Range 3 to 10 mm (the two inner pins' bosses clear each other by gap_closed - 2 mm).", True),
 ("fl", "35 mm", "Finger length past the jaw plate. Range 25 to 50 mm.", True),
]
for n, e, cm, f in P: par(n, e, cm, favorite=f)
par("pose", "0", "Where the jaws are set: 0 full open, 0.5 half way in gap, 1 the closed limit. Range 0 to 1.", unit="", favorite=True)
F = [
 ("gmod", f"{GM} mm", "Gear module (both gears; generator constant)."),
 ("lk", "30 mm", "Link length, pivot to pivot (all four links)."),
 ("wp", "20 mm", "Spacing of each side's two pivots, and of each jaw's two pins: the parallelogram's short side."),
 ("lw", "8 mm", "Link arm width."),
 ("rb", "5 mm", "Link boss radius at each pivot and pin."),
 ("tl", "5 mm", "Gear and link thickness."),
 ("tj", "4 mm", "Jaw plate thickness."),
 ("fx", "4 mm", "Gripping face's distance inside the inner pin (B1)."),
 ("jy", "6 mm", "Jaw plate half depth, along Y, about the pins."),
 ("jx", "6 mm", "Jaw plate's reach outside the outer pin."),
 ("fin_t", "6 mm", "Finger thickness, out from the gripping face."),
 ("pb", "14 mm", "Palm block thickness: its underside is level with the servo tabs' top."),
 ("tp", "6 mm", "Palm top plate thickness over the servo pocket."),
 ("palm_x", "52 mm", "Palm half width along X."),
 ("py0", "-14 mm", "Palm's -Y edge."),
 ("py1", "20 mm", "Palm's +Y edge."),
 ("st_r", "2 mm", "Stop post radius."),
 ("st_t", "16 mm", "Stop posts' distance along their link from its pivot."),
 ("wx", "44 mm", "Wrist mounting holes' X (either side)."),
 ("wy", "-8 mm", "Wrist mounting holes' Y."),
 ("sv_l", "40 mm", "HS-311 case length (Hitec drawing)."),
 ("sv_w", "20 mm", "HS-311 case width (Hitec drawing)."),
 ("sv_h", "36.5 mm", "HS-311 case height, base to case top (Hitec drawing)."),
 ("sv_tz", "26.5 mm", "HS-311 tab underside above the case base (Hitec drawing)."),
 ("sv_tt", "2.5 mm", "HS-311 tab thickness (Hitec drawing)."),
 ("sv_horn", "12 mm", "HS-311 horn seat above the tab top (Hitec drawing): the spline's top."),
 ("sv_hx0", "33.9 mm", "HS-311 far mounting holes to the output axis (Hitec drawing)."),
 ("sv_hx1", "13.9 mm", "HS-311 output axis to the near mounting holes (Hitec drawing)."),
 ("sv_hy", "10.2 mm", "HS-311 mounting holes across the case (Hitec drawing)."),
 ("sv_boss_d", "13.6 mm", "HS-311 output boss diameter: scaled from the Hitec drawing's side view, unconfirmed."),
 ("spl_d", "6 mm", "HS-311 output spline, 24 teeth, 6 mm (Hitec spec)."),
 ("spl_c", "0.05 mm", "Radial gap round the spline in the Driver Gear's socket."),
 ("sv_c", "0.25 mm", "Gap round the servo case in the palm pocket."),
 ("hub_d", "11 mm", "Driver Gear hub diameter."),
 ("insert_d", "4 mm", "Hole for an M3 heat-set insert (inventory)."),
 ("ins_depth", "6 mm", "Palm insert hole depth, M3 x 5.7 insert."),
 ("sins_depth", "4 mm", "Link insert hole depth, M3 x 3.4 short insert."),
 ("clear_d", "3.4 mm", "M3 clearance hole: pivots and pins turn on the 3 mm shank."),
 ("cb_d", "6 mm", "Counterbore for an M3 socket head (5.5 mm, ISO 4762)."),
 ("cb_depth", "3 mm", "Counterbore depth."),
]
for n, e, cm in F: par(n, e, "Fixed: " + cm)
par("z_g", f"{ZG}", "Fixed: gear teeth (generator constant).", unit="")
Dv = [
 ("rp", "gmod * z_g / 2", "Pitch radius; the gears' centres are at X = -rp and +rp."),
 ("xA1", "rp", "Right side's first pivot (the servo axis) X."),
 ("xA2", "rp + wp", "Right side's second pivot X."),
 ("ph_o", "asin((gap_open / 2 - rp + fx) / lk)", "Link angle at full open, from +Y toward +X."),
 ("ph_c", "asin((gap_closed / 2 - rp + fx) / lk)", "Link angle at the closed limit."),
 ("gap_p", "gap_open + (gap_closed - gap_open) * pose", "Jaw gap at this pose."),
 ("ph_p", "asin((gap_p / 2 - rp + fx) / lk)", "Link angle at this pose: the servo's turn from the links' straight-up angle."),
 ("zl0", "0.5 mm", "Gear and link layer's underside."),
 ("zl1", "zl0 + tl", "Gear and link layer's top."),
 ("zj0", "zl1 + 0.5 mm", "Jaw plate's underside."),
 ("zj1", "zj0 + tj", "Jaw plate's top."),
 ("sv_e", "(sv_hx0 + sv_hx1 - sv_l) / 2", "Mounting hole centres outside the case ends."),
 ("sp_far", "sv_hx0 - sv_e", "Output axis to the case's far end."),
 ("sp_near", "sv_hx1 - sv_e", "Output axis to the case's near end."),
 ("z_sb", "-tp - 0.5 mm - sv_h", "Servo case base: its top 0.5 mm under the pocket's ceiling."),
 ("z_sp", "z_sb + sv_tz + sv_tt + sv_horn", "Spline's top (the horn seat)."),
 ("z_hb", "z_sb + sv_h + 2.5 mm", "Driver Gear hub's underside: 0.5 mm over the output boss (2 mm tall, scaled)."),
 ("so", "lw / 2 + st_r", "Stop post centres' offset from their link's centre line."),
 ("pox", "xA2 + st_t * sin(ph_o) + so * cos(ph_o)", "Open stop X: touches the outer link's outer side at full open."),
 ("poy", "st_t * cos(ph_o) - so * sin(ph_o)", "Open stop Y."),
 ("pcx", "xA1 + st_t * sin(ph_c) - so * cos(ph_c)", "Closed stop X: touches the gear arm's inner side at the closed limit."),
 ("pcy", "st_t * cos(ph_c) + so * sin(ph_c)", "Closed stop Y."),
]
for n, e, cm in Dv: par(n, e, "Derived: " + cm)

def sk(name, off=None, plane="XY"): add("sketch.create", plane=plane, name=name, **({"offset": off} if off else {}))
def circ(cx, cy, d): add("sketch.circle.center", center=[cx, cy], diameter=d)
def box(x0, x1, y0, y1): add("sketch.rectangle.two_point", p0=[x0, y0], p1=[x1, y1])
def ext(sketch, dist, body=None, op="join", target=None, **kw):
    if body: add("solid.extrude", sketch=sketch, distance=dist, name=sketch, body_name=body, **kw)
    else: add("solid.extrude", sketch=sketch, distance=dist, operation=op, targets=[target], name=sketch, **kw)
def hole(name, pos, d, depth, target, direction, **kw):
    add("solid.hole", position=pos, diameter=d, depth=depth, type=kw.pop("type", "simple"), name=name, targets=[target], direction=direction, **kw)
DOWN, UP = [0, 0, -1], [0, 0, 1]
def neg(e): return f"-({e})"
def gear_sketch(name, cx, pts):
    sk(name, "zl0"); add("sketch.line", closed=True, points=[[f"{cx} + ({x} mm)", f"{y} mm"] for x, y in pts]); add("sketch.finish")

# ============ palm ============================================================================================
cur[0] = "palm"
sk("Palm Block", "-pb"); box("-palm_x", "palm_x", "py0", "py1"); add("sketch.finish"); ext("Palm Block", "pb", body="Palm")
sk("Servo Pocket", "-pb"); box("xA1 - sp_far - sv_c", "xA1 + sp_near + sv_c", "-(sv_w / 2 + sv_c)", "sv_w / 2 + sv_c"); add("sketch.finish")
ext("Servo Pocket", "pb - tp", op="cut", target="Palm")
hole("Spline Boss Hole", ["xA1", "0 mm", "0 mm"], "sv_boss_d + 1 mm", "tp", "Palm", DOWN)
for nm, x in [("Idler Pivot Insert", "-xA1"), ("Right Link Pivot Insert", "xA2"), ("Left Link Pivot Insert", "-xA2")]:
    hole(nm, [x, "0 mm", "0 mm"], "insert_d", "ins_depth", "Palm", DOWN)
for i, (x, y) in enumerate([("xA1 - sv_hx0", "-sv_hy / 2"), ("xA1 - sv_hx0", "sv_hy / 2"), ("xA1 + sv_hx1", "-sv_hy / 2"), ("xA1 + sv_hx1", "sv_hy / 2")]):
    hole(f"Servo Insert {i+1}", [x, y, "-pb"], "insert_d", "ins_depth", "Palm", UP)
for i, x in enumerate(["-wx", "wx"]):
    hole(f"Wrist Hole {i+1}", [x, "wy", "0 mm"], "clear_d", "pb", "Palm", DOWN)
sk("Stop Posts", "0 mm")
for x, y in [("pox", "poy"), ("-pox", "poy"), ("pcx", "pcy"), ("-pcx", "pcy")]: circ(x, y, "2 * st_r")
add("sketch.finish"); ext("Stop Posts", "zl1", target="Palm")
cur[0] = None

# ============ drive ===========================================================================================
cur[0] = "drive"
for side, body, x, pts in [(1, "Driver Gear", "xA1", R_PTS), (-1, "Idler Gear", "-xA1", L_PTS)]:
    gear_sketch(f"{body} Teeth", x, pts); ext(f"{body} Teeth", "tl", body=body)
    sk(f"{body} Arm", "zl0"); box(f"{x} - lw / 2", f"{x} + lw / 2", "0 mm", "lk"); circ(x, "lk", "2 * rb"); add("sketch.finish")
    ext(f"{body} Arm", "tl", target=body)
    hole(f"{body} Pin Insert", [x, "lk", "zl1"], "insert_d", "sins_depth", body, DOWN)
    if side == 1:
        sk("Hub", "z_hb"); circ(x, "0 mm", "hub_d"); add("sketch.finish"); ext("Hub", "zl0 - z_hb", target=body)
        hole("Spline Socket", [x, "0 mm", "z_hb"], "spl_d + 2 * spl_c", "z_sp + 0.5 mm - z_hb", body, UP)
        hole("Horn Screw Hole", [x, "0 mm", "zl1"], "clear_d", "zl1 - z_sp - 0.5 mm", body, DOWN,
             type="counterbore", cb_diameter="cb_d", cb_depth="cb_depth")
    else:
        hole(f"{body} Pivot Hole", [x, "0 mm", "zl1"], "clear_d", "tl", body, DOWN)
    add("solid.move", bodies=[body], origin=[x, "0 mm", "0 mm"], axis=[0, 0, 1], angle=("-ph_p" if side == 1 else "ph_p"), name=f"{body} Pose")
cur[0] = None

# ============ links ===========================================================================================
cur[0] = "links"
for side, body, x in [(1, "Right Link", "xA2"), (-1, "Left Link", "-xA2")]:
    sk(body, "zl0"); box(f"{x} - lw / 2", f"{x} + lw / 2", "0 mm", "lk"); circ(x, "0 mm", "2 * rb"); circ(x, "lk", "2 * rb"); add("sketch.finish")
    ext(body, "tl", body=body)
    hole(f"{body} Pivot Hole", [x, "0 mm", "zl1"], "clear_d", "tl", body, DOWN)
    hole(f"{body} Pin Insert", [x, "lk", "zl1"], "insert_d", "sins_depth", body, DOWN)
    add("solid.move", bodies=[body], origin=[x, "0 mm", "0 mm"], axis=[0, 0, 1], angle=("-ph_p" if side == 1 else "ph_p"), name=f"{body} Pose")
cur[0] = None

# ============ jaws ============================================================================================
cur[0] = "jaws"
for side, body in [(1, "Right Jaw"), (-1, "Left Jaw")]:
    s = "" if side == 1 else "-"
    xin, xout = f"{s}(xA1 - fx)", f"{s}(xA2 + jx)"
    sk(f"{body} Plate", "zj0"); box(xin, xout, "lk - jy", "lk + jy"); add("sketch.finish"); ext(f"{body} Plate", "tj", body=body)
    for i, x in enumerate(["xA1", "xA2"]):
        hole(f"{body} Pin Hole {i+1}", [f"{s}{x}", "lk", "zj1"], "clear_d", "tj", body, DOWN)
    sk(f"{body} Finger", "zl0"); box(xin, f"{s}(xA1 - fx + fin_t)", "lk + jy", "lk + jy + fl"); add("sketch.finish")
    ext(f"{body} Finger", "zj1 - zl0", target=body)
    add("solid.move", bodies=[body], translate=[f"{s}lk * sin(ph_p)", "lk * cos(ph_p) - lk", "0 mm"], name=f"{body} Pose")
cur[0] = None

# print faces: points on each body's face at the defaults (pose 0)
ph = asin((50 / 2 - 12 + 4) / 30); s_, c_ = sin(ph), cos(ph)
r4 = lambda v: round(v, 4)
PF = {"Palm": [0, 17, -14],
      "Driver Gear": [r4(12 + 15 * s_), r4(15 * c_), 5.5], "Idler Gear": [r4(-12 - 15 * s_), r4(15 * c_), 0.5],
      "Right Link": [r4(32 + 15 * s_), r4(15 * c_), 0.5], "Left Link": [r4(-32 - 15 * s_), r4(15 * c_), 0.5],
      "Right Jaw": [r4(22 + 30 * s_), r4(30 * c_ + 3), 10], "Left Jaw": [r4(-22 - 30 * s_), r4(30 * c_ + 3), 10]}
for body, pt in PF.items(): add("body.print_face", body=body, point=pt)
add("inspect.interference")
out = sys.argv[1] if len(sys.argv) > 1 else "build.json"
here = os.path.dirname(os.path.abspath(out))
json.dump({"commands": c}, open(out, "w"), indent=1)
x = [k for k in c if k["command"] not in ("inspect.interference", "body.print_face")]
def mv(b, z): x.append({"command": "solid.move", "params": {"bodies": b, "translate": ["0 mm", "0 mm", z], "name": "Explode " + b[0]}})
mv(["Right Jaw", "Left Jaw"], "40 mm"); mv(["Right Link", "Left Link"], "24 mm"); mv(["Driver Gear", "Idler Gear"], "12 mm")
json.dump({"commands": x}, open(out.replace("build.json", "exploded-build.json"), "w"), indent=1)
os.makedirs(os.path.join(here, "subassemblies"), exist_ok=True)
for name, cmds in SUB.items():
    json.dump({"commands": PARAMS + cmds}, open(os.path.join(here, "subassemblies", f"{name}.build.json"), "w"), indent=1)
os.makedirs(os.path.join(here, "poses"), exist_ok=True)
base = [k for k in c if k["command"] not in ("body.print_face",)]
for nm, v in [("open", "0"), ("midpoint", "0.5"), ("closed", "1")]:
    json.dump({"commands": base + [{"command": "parameters.change", "params": {"name": "pose", "expression": v}}, {"command": "inspect.interference"}]},
              open(os.path.join(here, "poses", f"{nm}.build.json"), "w"), indent=1)
