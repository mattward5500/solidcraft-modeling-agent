"""Writes build.json, exploded-build.json, the pose scripts and the subassembly scripts for cam-follower-mechanism.
Edit this, not those.

One printed shaft turns two cams between a pair of 608 bearings; each cam lifts a flat-faced follower that slides in
a D-shaped guide in a bridge across the frame, and a compression spring round each follower's stem pushes it back
down onto its cam. Cam A is an eccentric disc (a smooth rise and fall); Cam B is a tangent cam (a base circle and a
nose circle joined by straight flanks: a dwell on the base circle, then a rise and fall). Both have the same base
circle and the same lift, set by one parameter, and they are half a turn apart.

  frame      Frame (base and two cheeks with the bearing seats), Bridge (the follower guides), two M3 screws and the
             two 608 bearings.
  camshaft   Shaft, Cam A, Cam B, Crank: everything that turns, posed by the shaft angle.
  followers  Follower A, Follower B, Spring A, Spring B: posed from the cams' lift at the shaft angle.

World frame: the shaft on the X axis at height Hs, Z up, Z = 0 the frame's underside, X = 0 the middle of the shaft
between the bearings. ang = 0 puts Follower A at its lowest and Follower B at its highest.
Each follower's height is worked out from its cam's support function (the height of the cam's highest point at the
shaft angle), so the follower's flat face touches its cam at every angle:
  Cam A, a disc of radius Ra whose centre is e below the axis at ang 0:  hA = Ra - e cos(ang)
  Cam B, the hull of the base circle Rb and a nose circle rn at d above the axis at ang 0:  hB = max(Rb, rn + d cos(ang))
"""
import json, sys, os

c = []
SUB = {"frame": [], "camshaft": [], "followers": []}
cur = [None]
PARAMS = []
def add(cmd, **p):
    k = {"command": cmd, "params": p}; c.append(k)
    if cur[0]: SUB[cur[0]].append(k)
def par(n, e, cm, **kw):
    k = {"command": "parameters.add", "params": dict(name=n, expression=e, comment=cm, **kw)}; c.append(k); PARAMS.append(k)

par("lift", "8 mm", "Follower lift of both cams, base circle to top. Range 4 to 10 mm.", favorite=True)
par("ang", "0 deg", "Shaft angle: 0 puts Follower A at its lowest and Follower B at its highest. Range 0 to 360 deg.", favorite=True)
par("cam_t", "6 mm", "Cam disc thickness, and the follower face's width less 4 mm. Range 5 to 8 mm.", favorite=True)
F = [
 ("Rb", "12 mm", "Fixed: base circle radius of both cams."),
 ("rn", "5 mm", "Fixed: Cam B's nose circle radius."),
 ("lift_max", "10 mm", "Fixed: the top of the lift range; the shaft height and the follower faces are sized for it."),
 ("r_sh", "4 mm", "Fixed: shaft radius, the 608's 8 mm bore."),
 ("f_sh", "3.5 mm", "Fixed: shaft D-flat distance from the axis."),
 ("c_d", "0.15 mm", "Fixed: radial clearance of the cams' and crank's D-bores on the shaft."),
 ("r_hub", "5.5 mm", "Fixed: cam hub radius, inside the 608 inner ring's 11.2 mm shoulder."),
 ("xa", "19 mm", "Fixed: distance of each cam and follower from the middle."),
 ("xi", "25 mm", "Fixed: cheek inner faces; the bearings sit flush in them."),
 ("ct", "10 mm", "Fixed: cheek thickness: the 7 mm bearing seat and a 3 mm shoulder."),
 ("wy", "34 mm", "Fixed: cheek width across Y."),
 ("bt", "5 mm", "Fixed: base plate thickness."),
 ("by", "50 mm", "Fixed: base plate width across Y."),
 ("bore_d", "22.1 mm", "Fixed: bearing seat, the 608's 22 mm outer ring + 0.1 mm (bearing-pillow-block)."),
 ("brg_od", "22 mm", "Fixed: 608 outside diameter (bearing envelope)."),
 ("brg_w", "7 mm", "Fixed: bearing seat depth, the 608's width."),
 ("sh_d", "15 mm", "Fixed: shoulder hole behind each seat, between the inner ring's 11.2 mm and the 20 mm housing shoulder maximum."),
 ("foot_t", "2.5 mm", "Fixed: follower foot thickness."),
 ("fy", "17 mm", "Fixed: follower face half-length across Y; covers Cam B's widest contact at the top of the lift range."),
 ("fr", "3 mm", "Fixed: follower face corner radius."),
 ("r_st", "1.75 mm", "Fixed: follower stem radius, inside the spring's 4.01 mm bore."),
 ("f_st", "1.25 mm", "Fixed: follower stem D-flat distance from the axis; keeps the follower from turning."),
 ("c_g", "0.1 mm", "Fixed: radial clearance of the stem in its guide (0.2 mm diametral, fit-test-coupon)."),
 ("spr_od", "5.33 mm", "Fixed: spring outside diameter (Lee Spring LC 026BC 09S)."),
 ("spr_id", "4.01 mm", "Fixed: spring inside diameter (Lee Spring LC 026BC 09S)."),
 ("spr_free", "25.4 mm", "Fixed: spring free length (Lee Spring LC 026BC 09S)."),
 ("L_inst", "23.4 mm", "Fixed: spring length with its follower on the base circle, 2 mm preload."),
 ("bb", "8 mm", "Fixed: bridge thickness, the guide length."),
 ("bw", "12 mm", "Fixed: bridge width across Y."),
 ("st_top", "4 mm", "Fixed: stem above the bridge with the follower on the base circle."),
 ("ins_d", "4 mm", "Fixed: hole for the M3 x 5.7 heat-set insert (inventory)."),
 ("ins_depth", "6 mm", "Fixed: insert hole depth."),
 ("clear_d", "3.4 mm", "Fixed: M3 clearance hole."),
 ("cb_d", "6 mm", "Fixed: counterbore for an M3 socket head (5.5 mm, ISO 4762)."),
 ("cb_depth", "3.2 mm", "Fixed: counterbore depth."),
 ("col_r", "9 mm", "Fixed: shaft collar radius, larger than the shoulder hole."),
 ("col_t", "3 mm", "Fixed: shaft collar thickness."),
 ("gap_e", "0.5 mm", "Fixed: end play each side, collar to cheek and crank to cheek."),
 ("cr_t", "6 mm", "Fixed: crank thickness."),
 ("cr_r", "8 mm", "Fixed: crank half-width (its hub radius)."),
 ("cr_l", "18 mm", "Fixed: crank throw, axis to handle."),
 ("hd_r", "4 mm", "Fixed: crank handle radius."),
 ("hd_l", "20 mm", "Fixed: crank handle length."),
]
for n, e, cm in F: par(n, e, cm)
Dv = [
 ("Hs", "bt + Rb + lift_max + 3 mm", "Derived: shaft height, 3 mm over the base at the largest lift."),
 ("Ra", "Rb + lift / 2", "Derived: Cam A's disc radius."),
 ("ecc", "lift / 2", "Derived: Cam A's eccentricity."),
 ("d_n", "Rb + lift - rn", "Derived: Cam B's nose circle centre from the axis."),
 ("hA", "Ra - ecc * cos(ang)", "Derived: Follower A's face above the axis at this angle (Cam A's support function)."),
 ("hB", "max(Rb, rn + d_n * cos(ang))", "Derived: Follower B's face above the axis at this angle (Cam B's support function)."),
 ("zb", "Hs + Rb + foot_t + L_inst", "Derived: the bridge's underside, where the springs bear."),
 ("xo", "xi + ct", "Derived: cheek outer faces."),
 ("st_l", "L_inst + bb + st_top", "Derived: stem length above the foot."),
 ("ta", "acos((Rb - rn) / d_n)", "Derived: Cam B's flank tangent angle at the base circle centre, from the nose direction."),
]
for n, e, cm in Dv: par(n, e, cm)

def sk(name, plane, off=None): add("sketch.create", plane=plane, name=name, **({"offset": off} if off is not None else {}))
def fin(): add("sketch.finish")
def circ(cx, cy, r): add("sketch.circle.center", center=[cx, cy], diameter=f"2 * ({r})")
def ext(sketch, dist, body=None, op="join", target=None):
    if body: add("solid.extrude", sketch=sketch, distance=dist, name=sketch, body_name=body)
    else: add("solid.extrude", sketch=sketch, distance=dist, operation=op, targets=[target], name=sketch)
def dprof(cx, cy, r, f):
    """D profile: circle radius r about (cx, cy) less the part beyond the flat at +f along the sketch's y."""
    s = f"sqrt(({r}) ^ 2 - ({f}) ^ 2)"
    p1 = [f"{cx} - {s}", f"{cy} + {f}"]; p2 = [f"{cx} + {s}", f"{cy} + {f}"]
    add("sketch.arc.center_point", center=[cx, cy], start=p1, end=p2)
    add("sketch.line", points=[p2, p1])
def rrect(x0, y0, x1, y1, r):
    """Rectangle with all four corners rounded by r, from expressions."""
    add("sketch.line", points=[[f"{x0} + {r}", y0], [f"{x1} - {r}", y0]])
    add("sketch.arc.center_point", center=[f"{x1} - {r}", f"{y0} + {r}"], start=[f"{x1} - {r}", y0], end=[x1, f"{y0} + {r}"])
    add("sketch.line", points=[[x1, f"{y0} + {r}"], [x1, f"{y1} - {r}"]])
    add("sketch.arc.center_point", center=[f"{x1} - {r}", f"{y1} - {r}"], start=[x1, f"{y1} - {r}"], end=[f"{x1} - {r}", y1])
    add("sketch.line", points=[[f"{x1} - {r}", y1], [f"{x0} + {r}", y1]])
    add("sketch.arc.center_point", center=[f"{x0} + {r}", f"{y1} - {r}"], start=[f"{x0} + {r}", y1], end=[x0, f"{y1} - {r}"])
    add("sketch.line", points=[[x0, f"{y1} - {r}"], [x0, f"{y0} + {r}"]])
    add("sketch.arc.center_point", center=[f"{x0} + {r}", f"{y0} + {r}"], start=[x0, f"{y0} + {r}"], end=[f"{x0} + {r}", y0])
AXIS = ["0 mm", "0 mm", "Hs"]

# ============ frame ===========================================================================================
cur[0] = "frame"
sk("Base Plate", "XY"); add("sketch.rectangle.two_point", p0=["-xo", "-by / 2"], p1=["xo", "by / 2"]); fin()
ext("Base Plate", "bt", body="Frame")
sk("Cheeks", "XY", "bt")
add("sketch.rectangle.two_point", p0=["-xo", "-wy / 2"], p1=["-xi", "wy / 2"])
add("sketch.rectangle.two_point", p0=["xi", "-wy / 2"], p1=["xo", "wy / 2"]); fin()
ext("Cheeks", "zb - bt", target="Frame")
for s, side in (("Left", -1), ("Right", 1)):
    add("solid.hole", position=[f"{'-' if side < 0 else ''}xi", "0 mm", "Hs"], direction=[side, 0, 0], diameter="sh_d",
        type="counterbore", cb_diameter="bore_d", cb_depth="brg_w", depth="ct", name=f"{s} Bearing Seat", targets=["Frame"])
    add("solid.hole", position=[f"{'-' if side < 0 else ''}(xi + ct / 2)", "0 mm", "zb"], direction=[0, 0, -1], diameter="ins_d",
        depth="ins_depth", type="simple", name=f"{s} Insert Hole", targets=["Frame"])
sk("Bridge", "XY", "zb"); add("sketch.rectangle.two_point", p0=["-xo", "-bw / 2"], p1=["xo", "bw / 2"]); fin()
ext("Bridge", "bb", body="Bridge")
sk("Guide Bores", "XY", "zb"); dprof("-xa", "0 mm", "r_st + c_g", "f_st + c_g"); dprof("xa", "0 mm", "r_st + c_g", "f_st + c_g"); fin()
ext("Guide Bores", "bb", op="cut", target="Bridge")
for s, side in (("Left", -1), ("Right", 1)):
    add("solid.hole", position=[f"{'-' if side < 0 else ''}(xi + ct / 2)", "0 mm", "zb + bb"], direction=[0, 0, -1], diameter="clear_d",
        type="counterbore", cb_diameter="cb_d", cb_depth="cb_depth", depth="bb", name=f"{s} Bridge Screw Hole", targets=["Bridge"])
cur[0] = None

# ============ camshaft (built at ang = 0, then turned by ang about the shaft axis) ==============================
cur[0] = "camshaft"
sk("Shaft Collar", "YZ", "-(xo + gap_e + col_t)"); circ("0 mm", "Hs", "col_r"); fin(); ext("Shaft Collar", "col_t", body="Shaft")
sk("Shaft Rod", "YZ", "-(xo + gap_e)"); circ("0 mm", "Hs", "r_sh"); fin(); ext("Shaft Rod", "2 * (xo + gap_e) + cr_t", target="Shaft")
for nm, x0, L in (("Shaft Flat", "-xi", "2 * xi"), ("Crank Flat", "xo + gap_e", "cr_t")):
    sk(nm, "YZ", x0); add("sketch.rectangle.two_point", p0=["-r_sh - 1 mm", "Hs + f_sh"], p1=["r_sh + 1 mm", "Hs + r_sh + 1 mm"]); fin()
    ext(nm, L, op="cut", target="Shaft")
# Cam A: eccentric disc, its centre ecc below the axis at ang 0, on a hub from the left bearing to the middle
sk("Cam A Disc", "YZ", "-xa - cam_t / 2"); circ("0 mm", "Hs - ecc", "Ra"); fin(); ext("Cam A Disc", "cam_t", body="Cam A")
sk("Cam A Hub", "YZ", "-xa + cam_t / 2"); circ("0 mm", "Hs", "r_hub"); fin(); ext("Cam A Hub", "xa - cam_t / 2", target="Cam A")
sk("Cam A Bore", "YZ", "-xa - cam_t / 2"); dprof("0 mm", "Hs", "r_sh + c_d", "f_sh + c_d"); fin(); ext("Cam A Bore", "xa + cam_t / 2", op="cut", target="Cam A")
# Cam B: tangent cam, nose d_n above the axis at ang 0; the flanks touch both circles at angle ta from the nose line
sk("Cam B Profile", "YZ", "xa - cam_t / 2")
pb1 = ["Rb * sin(ta)", "Hs + Rb * cos(ta)"]; pn1 = ["rn * sin(ta)", "Hs + d_n + rn * cos(ta)"]
pb2 = ["-Rb * sin(ta)", "Hs + Rb * cos(ta)"]; pn2 = ["-rn * sin(ta)", "Hs + d_n + rn * cos(ta)"]
add("sketch.arc.center_point", center=["0 mm", "Hs + d_n"], start=pn1, end=pn2)
add("sketch.line", points=[pn2, pb2])
add("sketch.arc.center_point", center=["0 mm", "Hs"], start=pb2, end=pb1)
add("sketch.line", points=[pb1, pn1]); fin()
ext("Cam B Profile", "cam_t", body="Cam B")
sk("Cam B Hub", "YZ", "0 mm"); circ("0 mm", "Hs", "r_hub"); fin(); ext("Cam B Hub", "xa - cam_t / 2", target="Cam B")
sk("Cam B Bore", "YZ", "0 mm"); dprof("0 mm", "Hs", "r_sh + c_d", "f_sh + c_d"); fin(); ext("Cam B Bore", "xa + cam_t / 2", op="cut", target="Cam B")
# spacers: from each cam's outer face to its bearing's inner ring, printed apart so each cam prints on its outer face
for L, x0 in (("A", "-xi"), ("B", "xa + cam_t / 2")):
    sk(f"Spacer {L}", "YZ", x0); circ("0 mm", "Hs", "r_hub"); circ("0 mm", "Hs", "r_sh + c_d"); fin()
    ext(f"Spacer {L}", "xi - xa - cam_t / 2", body=f"Spacer {L}")
# Crank: a slotted plate from the shaft to the handle (handle below the axis at ang 0)
sk("Crank Plate", "YZ", "xo + gap_e")
add("sketch.line", points=[["cr_r", "Hs"], ["cr_r", "Hs - cr_l"]])
add("sketch.arc.center_point", center=["0 mm", "Hs - cr_l"], start=["cr_r", "Hs - cr_l"], end=["-cr_r", "Hs - cr_l"], clockwise=True)
add("sketch.line", points=[["-cr_r", "Hs - cr_l"], ["-cr_r", "Hs"]])
add("sketch.arc.center_point", center=["0 mm", "Hs"], start=["-cr_r", "Hs"], end=["cr_r", "Hs"], clockwise=True); fin()
ext("Crank Plate", "cr_t", body="Crank")
sk("Crank Bore", "YZ", "xo + gap_e"); dprof("0 mm", "Hs", "r_sh + c_d", "f_sh + c_d"); fin(); ext("Crank Bore", "cr_t", op="cut", target="Crank")
sk("Crank Handle", "YZ", "xo + gap_e + cr_t"); circ("0 mm", "Hs - cr_l", "hd_r"); fin(); ext("Crank Handle", "hd_l", target="Crank")
add("solid.move", bodies=["Shaft", "Cam A", "Cam B", "Spacer A", "Spacer B", "Crank"], origin=AXIS, axis=[1, 0, 0], angle="ang", name="Shaft Angle")
cur[0] = None

# ============ followers (built in place from the support functions) ============================================
cur[0] = "followers"
for L, x, h in (("A", "-xa", "hA"), ("B", "xa", "hB")):
    sk(f"Follower {L} Face", "XY", f"Hs + {h}")
    rrect(f"({x} - cam_t / 2 - 2 mm)", "(-fy)", f"({x} + cam_t / 2 + 2 mm)", "fy", "fr"); fin()
    ext(f"Follower {L} Face", "foot_t", body=f"Follower {L}")
    sk(f"Follower {L} Stem", "XY", f"Hs + {h} + foot_t"); dprof(x, "0 mm", "r_st", "f_st"); fin()
    ext(f"Follower {L} Stem", "st_l", target=f"Follower {L}")
    sk(f"Spring {L}", "XY", f"Hs + {h} + foot_t"); circ(x, "0 mm", "spr_od / 2"); circ(x, "0 mm", "spr_id / 2"); fin()
    ext(f"Spring {L}", f"zb - Hs - {h} - foot_t", body=f"Spring {L}")
cur[0] = None

# bearing envelopes (608: 8 x 22 x 7 mm), flush with the cheeks' inner faces (frame subassembly)
cur[0] = "frame"
for s, x0 in (("Left", "-(xi + brg_w)"), ("Right", "xi")):
    sk(f"Bearing {s}", "YZ", x0); circ("0 mm", "Hs", "brg_od / 2"); circ("0 mm", "Hs", "r_sh"); fin()
    ext(f"Bearing {s}", "brg_w", body=f"Bearing {s}")
cur[0] = None

# print faces, at the defaults (ang 0)
PF = {"Frame": [0, 0, 0], "Bridge": [0, 0, 67.9], "Shaft": [-38.5, 6, 30], "Cam A": [-22, 0, 16], "Cam B": [22, 0, 20],
      "Spacer A": [-25, 0, 25], "Spacer B": [22, 0, 25], "Crank": [35.5, 0, 20], "Follower A": [-19, 10, 42], "Follower B": [19, 10, 50]}
for body, pt in PF.items(): add("body.print_face", body=body, point=pt)
add("inspect.interference")
out = sys.argv[1] if len(sys.argv) > 1 else "build.json"
here = os.path.dirname(os.path.abspath(out))
json.dump({"commands": c}, open(out, "w"), indent=1)
x = [k for k in c if k["command"] not in ("inspect.interference", "body.print_face")]
def mv(b, v): x.append({"command": "solid.move", "params": {"bodies": b, "translate": [f"{v[0]} mm", f"{v[1]} mm", f"{v[2]} mm"], "name": "Explode " + b[0]}})
mv(["Bridge"], (0, 0, 70)); mv(["Follower A", "Spring A", "Follower B", "Spring B"], (0, 0, 40))
mv(["Crank"], (30, 0, 0)); mv(["Spacer B", "Bearing Right"], (15, 0, 0)); mv(["Spacer A", "Bearing Left"], (-15, 0, 0))
mv(["Shaft", "Cam A", "Cam B"], (0, -60, 0))
json.dump({"commands": x}, open(out.replace("build.json", "exploded-build.json"), "w"), indent=1)
os.makedirs(os.path.join(here, "subassemblies"), exist_ok=True)
for name, cmds in SUB.items():
    json.dump({"commands": PARAMS + cmds}, open(os.path.join(here, "subassemblies", f"{name}.build.json"), "w"), indent=1)
os.makedirs(os.path.join(here, "poses"), exist_ok=True)
base = [k for k in c if k["command"] not in ("body.print_face", "inspect.interference")]
for v in (0, 90, 180, 270):
    json.dump({"commands": base + [{"command": "parameters.change", "params": {"name": "ang", "expression": f"{v} deg"}}, {"command": "inspect.interference"}]},
              open(os.path.join(here, "poses", f"shaft-{v}.build.json"), "w"), indent=1)
    # picture: seen from -X with the frame, bridge, left spacer and bearing hidden, so both cams and followers show
    json.dump({"commands": base + [{"command": "parameters.change", "params": {"name": "ang", "expression": f"{v} deg"}},
               {"command": "browser.visibility", "params": {"visible": False, "items": ["Frame", "Bridge", "Bearing Left", "Spacer A"]}}]},
              open(os.path.join("/tmp", f"cam-pose-view-{v}.json"), "w"), indent=1)
