"""Writes build.json, exploded-build.json, the pose scripts and the subassembly scripts for ratchet-cable-winch.
Edit this, not those.

A hand-cranked cable winch: a printed spool (two flanges, a drum and a ratchet wheel in one part) keyed on a printed
shaft that runs in two 608 bearings in the frame's cheeks. A pawl pivots on an M3 screw in a boss on the right cheek
and sits in the ratchet's teeth, so the drum can wind (turn +X-positive, Y towards Z) but not unwind. A compression
spring under the pawl's lever holds it in; pressing the lever down swings the pawl out of the teeth: the release.

  frame  Frame (base, cheeks, bearing seats, pivot boss, spring ledge), Bearing Left, Bearing Right.
  spool  Shaft, Spool, Washer Left, Washer Right, Crank: everything that turns, turned by wheel_ang.
  pawl   Pawl, turned about its pivot by the release.

World frame: shaft on the X axis at height Hs, Z up, Z = 0 the frame's underside, X = 0 the middle between the
cheeks. Angles in the YZ plane are measured from +Y towards +Z. The tooth the pawl holds has its locking face on the
+Z axis (90 deg): a radial line from the root circle Rr to the tip circle Rt, with the tooth's material on the -Y side
and the gap on the +Y side. Each gap is the region between the locking face of one tooth and the straight back flank
of the tooth before it, running from that tooth's tip (at 90 deg - 360/N) down to the root at the face.
The pawl is built engaged: its left end lies on the locking face from c_p above the root to the tip, its underside
runs c_p above the back flank of the tooth before and then level, so it holds at every tooth count N.
"""
import json, sys, os

c = []
SUB = {"frame": [], "spool": [], "pawl": []}
cur = [None]
PARAMS = []
def add(cmd, **p):
    k = {"command": cmd, "params": p}; c.append(k)
    if cur[0]: SUB[cur[0]].append(k)
def par(n, e, cm, **kw):
    k = {"command": "parameters.add", "params": dict(name=n, expression=e, comment=cm, **kw)}; c.append(k); PARAMS.append(k)

par("N", "18", "Ratchet tooth count. Range 12 to 24.", unit="", favorite=True)
par("tooth_h", "4 mm", "Tooth height, tip circle to root circle. Range 3 to 5 mm.", favorite=True)
par("rel", "0", "Release: 0 the pawl in the teeth, 1 the lever pressed down and the pawl clear. Range 0 to 1.", unit="", favorite=True)
par("wheel_ang", "0 deg", "Spool and shaft turned from the held position, + winds. Range -5 to 5 deg.", favorite=True)
F = [
 ("Rt", "25 mm", "Fixed: ratchet tip circle radius."),
 ("Rf", "22 mm", "Fixed: spool flange radius."),
 ("Rd", "10 mm", "Fixed: drum radius."),
 ("lift_room", "3 mm", "Fixed: room under the ratchet to the base."),
 ("r_sh", "4 mm", "Fixed: shaft radius, the 608's 8 mm bore."),
 ("f_sh", "3.5 mm", "Fixed: shaft D-flat distance from the axis."),
 ("c_d", "0.15 mm", "Fixed: radial clearance of the spool's and crank's D-bores on the shaft."),
 ("r_hub", "5.5 mm", "Fixed: washer outer radius, inside the 608 inner ring's 11.2 mm shoulder."),
 ("xi", "20 mm", "Fixed: cheek inner faces; the bearings sit flush in them."),
 ("ct", "10 mm", "Fixed: cheek thickness: the 7 mm bearing seat and a 3 mm shoulder."),
 ("bt", "5 mm", "Fixed: base plate thickness."),
 ("y0", "-28 mm", "Fixed: frame's -Y edge."),
 ("y1", "38 mm", "Fixed: frame's +Y edge."),
 ("bore_d", "22.1 mm", "Fixed: bearing seat, the 608's 22 mm outer ring + 0.1 mm (bearing-pillow-block)."),
 ("brg_od", "22 mm", "Fixed: 608 outside diameter (bearing envelope)."),
 ("brg_w", "7 mm", "Fixed: bearing seat depth, the 608's width."),
 ("sh_d", "15 mm", "Fixed: shoulder hole behind each seat, between the inner ring's 11.2 mm and the 20 mm housing shoulder maximum."),
 ("wt", "1 mm", "Fixed: washer thickness, spool to bearing inner ring."),
 ("fl_t", "3 mm", "Fixed: flange thickness."),
 ("rt", "6 mm", "Fixed: ratchet wheel and pawl thickness."),
 ("c_p", "0.3 mm", "Fixed: pawl clearance above the root and above the back flank of the tooth before."),
 ("Lp", "20 mm", "Fixed: pivot's distance along +Y from the locking face."),
 ("pw", "8 mm", "Fixed: pawl height."),
 ("lev", "25 mm", "Fixed: lever length past the pivot."),
 ("piv_d", "3.4 mm", "Fixed: pivot hole in the pawl, on the M3 screw's 3 mm shank."),
 ("boss_r", "4 mm", "Fixed: pivot boss radius on the cheek."),
 ("ins_d", "4 mm", "Fixed: hole for the M3 x 5.7 heat-set insert (inventory)."),
 ("ins_depth", "10 mm", "Fixed: insert hole depth: the boss and 9 mm of cheek, room for an M3 x 16."),
 ("ys", "12 mm", "Fixed: spring axis distance past the pivot, on the lever."),
 ("pin_r", "1.75 mm", "Fixed: spring locating pin radius, inside the spring's 4.01 mm bore."),
 ("pin_l", "5 mm", "Fixed: spring locating pin length."),
 ("L_e", "23.4 mm", "Fixed: spring length with the pawl engaged, 2 mm preload (Lee Spring LC 026BC 09S, 25.4 mm free)."),
 ("ledge_t", "6 mm", "Fixed: spring ledge thickness."),
 ("ledge_w", "10 mm", "Fixed: spring ledge width along Y."),
 ("rel_a", "20 deg", "Fixed: pawl swing when the lever is pressed down."),
 ("col_r", "9 mm", "Fixed: shaft collar radius, larger than the shoulder hole."),
 ("col_t", "3 mm", "Fixed: shaft collar thickness."),
 ("gap_e", "0.5 mm", "Fixed: end play each side, collar to cheek and crank to cheek."),
 ("cr_t", "6 mm", "Fixed: crank thickness."),
 ("cr_r", "8 mm", "Fixed: crank half-width (its hub radius)."),
 ("cr_l", "20 mm", "Fixed: crank throw, axis to handle."),
 ("hd_r", "4 mm", "Fixed: crank handle radius."),
 ("hd_l", "20 mm", "Fixed: crank handle length."),
]
for n, e, cm in F: par(n, e, cm)
Dv = [
 ("Hs", "bt + Rt + lift_room", "Derived: shaft height."),
 ("Rr", "Rt - tooth_h", "Derived: root circle radius."),
 ("s_t", "360 deg / N", "Derived: tooth pitch angle."),
 ("zb_p", "Hs + Rt * cos(s_t) + c_p", "Derived: pawl underside, c_p over the tip of the tooth before the held one."),
 ("zp", "zb_p + pw / 2", "Derived: pivot height."),
 ("z_ct", "zp + pw / 2 + 8 mm", "Derived: cheek top."),
 ("x_w", "xi - wt - rt", "Derived: ratchet wheel's and pawl's -X face."),
 ("xo", "xi + ct", "Derived: cheek outer faces."),
 ("z_led", "zb_p - pin_l - (L_e - pin_l)", "Derived: spring ledge top: the spring's lower end, L_e below the lever's underside."),
 ("pa", "-rel_a * rel", "Derived: pawl turn about its pivot; negative lifts the tip."),
]
for n, e, cm in Dv: par(n, e, cm)

def sk(name, plane, off=None): add("sketch.create", plane=plane, name=name, **({"offset": off} if off is not None else {}))
def fin(): add("sketch.finish")
def circ(cx, cy, r): add("sketch.circle.center", center=[cx, cy], diameter=f"2 * ({r})")
def ext(sketch, dist, body=None, op="join", target=None):
    if body: add("solid.extrude", sketch=sketch, distance=dist, name=sketch, body_name=body)
    else: add("solid.extrude", sketch=sketch, distance=dist, operation=op, targets=[target], name=sketch)
def dprof(cx, cy, r, f):
    s = f"sqrt(({r}) ^ 2 - ({f}) ^ 2)"
    p1 = [f"{cx} - {s}", f"{cy} + {f}"]; p2 = [f"{cx} + {s}", f"{cy} + {f}"]
    add("sketch.arc.center_point", center=[cx, cy], start=p1, end=p2)
    add("sketch.line", points=[p2, p1])
def rect(name, plane, off, p0, p1, dist, body=None, op="join", target=None):
    sk(name, plane, off); add("sketch.rectangle.two_point", p0=p0, p1=p1); fin(); ext(name, dist, body=body, op=op, target=target)
AXIS = ["0 mm", "0 mm", "Hs"]

# ============ frame ===========================================================================================
cur[0] = "frame"
rect("Base Plate", "XY", None, ["-xo", "y0"], ["xo", "y1"], "bt", body="Frame")
sk("Cheeks", "XY", "bt")
add("sketch.rectangle.two_point", p0=["-xo", "y0"], p1=["-xi", "y1"])
add("sketch.rectangle.two_point", p0=["xi", "y0"], p1=["xo", "y1"]); fin()
ext("Cheeks", "z_ct - bt", target="Frame")
for s, side in (("Left", -1), ("Right", 1)):
    add("solid.hole", position=[f"{'-' if side < 0 else ''}xi", "0 mm", "Hs"], direction=[side, 0, 0], diameter="sh_d",
        type="counterbore", cb_diameter="bore_d", cb_depth="brg_w", depth="ct", name=f"{s} Bearing Seat", targets=["Frame"])
sk("Pivot Boss", "YZ", "xi - wt"); circ("Lp", "zp", "boss_r"); fin(); ext("Pivot Boss", "wt", target="Frame")
add("solid.hole", position=["xi - wt", "Lp", "zp"], direction=[1, 0, 0], diameter="ins_d", depth="ins_depth", type="simple",
    name="Pivot Insert Hole", targets=["Frame"])
rect("Spring Ledge", "XY", "z_led - ledge_t", ["x_w", "Lp + ys - ledge_w / 2"], ["xi", "Lp + ys + ledge_w / 2"], "ledge_t", target="Frame")
cur[0] = None

# ============ spool (built held, then turned by wheel_ang about the shaft axis) =================================
cur[0] = "spool"
sk("Shaft Collar", "YZ", "-(xo + gap_e + col_t)"); circ("0 mm", "Hs", "col_r"); fin(); ext("Shaft Collar", "col_t", body="Shaft")
sk("Shaft Rod", "YZ", "-(xo + gap_e)"); circ("0 mm", "Hs", "r_sh"); fin(); ext("Shaft Rod", "2 * (xo + gap_e) + cr_t", target="Shaft")
for nm, x0, L in (("Shaft Flat", "-(xi - wt)", "2 * (xi - wt)"), ("Crank Flat", "xo + gap_e", "cr_t")):
    rect(nm, "YZ", x0, ["-r_sh - 1 mm", "Hs + f_sh"], ["r_sh + 1 mm", "Hs + r_sh + 1 mm"], L, op="cut", target="Shaft")
sk("Left Flange", "YZ", "-(xi - wt)"); circ("0 mm", "Hs", "Rf"); fin(); ext("Left Flange", "fl_t", body="Spool")
sk("Drum", "YZ", "-(xi - wt) + fl_t"); circ("0 mm", "Hs", "Rd"); fin(); ext("Drum", "2 * (xi - wt) - 2 * fl_t - rt", target="Spool")
sk("Right Flange", "YZ", "x_w - fl_t"); circ("0 mm", "Hs", "Rf"); fin(); ext("Right Flange", "fl_t", target="Spool")
sk("Ratchet Blank", "YZ", "x_w"); circ("0 mm", "Hs", "Rt"); fin(); ext("Ratchet Blank", "rt", target="Spool")
# one gap: from the root at the locking face up the face to past the tip circle, round past the tip of the tooth before,
# in to that tip and down its back flank to the root
sk("Tooth Gap", "YZ", "x_w")
g = [["0 mm", "Hs + Rr"], ["0 mm", "Hs + Rt + 1 mm"]]
gA = ["(Rt + 1 mm) * sin(s_t)", "Hs + (Rt + 1 mm) * cos(s_t)"]; gT = ["Rt * sin(s_t)", "Hs + Rt * cos(s_t)"]
add("sketch.line", points=g)
add("sketch.arc.center_point", center=["0 mm", "Hs"], start=g[1], end=gA, clockwise=True)
add("sketch.line", points=[gA, gT]); add("sketch.line", points=[gT, g[0]]); fin()
ext("Tooth Gap", "rt", op="cut", target="Spool")
add("solid.pattern.circular", features=["Tooth Gap"], axis={"origin": AXIS, "dir": [1, 0, 0]}, count="N", name="Teeth")
sk("Spool Bore", "YZ", "-(xi - wt)"); dprof("0 mm", "Hs", "r_sh + c_d", "f_sh + c_d"); fin(); ext("Spool Bore", "2 * (xi - wt)", op="cut", target="Spool")
for L, x0 in (("Left", "-xi"), ("Right", "xi - wt")):
    sk(f"Washer {L}", "YZ", x0); circ("0 mm", "Hs", "r_hub"); circ("0 mm", "Hs", "r_sh + c_d"); fin(); ext(f"Washer {L}", "wt", body=f"Washer {L}")
sk("Crank Plate", "YZ", "xo + gap_e")
add("sketch.line", points=[["cr_r", "Hs"], ["cr_r", "Hs - cr_l"]])
add("sketch.arc.center_point", center=["0 mm", "Hs - cr_l"], start=["cr_r", "Hs - cr_l"], end=["-cr_r", "Hs - cr_l"], clockwise=True)
add("sketch.line", points=[["-cr_r", "Hs - cr_l"], ["-cr_r", "Hs"]])
add("sketch.arc.center_point", center=["0 mm", "Hs"], start=["-cr_r", "Hs"], end=["cr_r", "Hs"], clockwise=True); fin()
ext("Crank Plate", "cr_t", body="Crank")
sk("Crank Bore", "YZ", "xo + gap_e"); dprof("0 mm", "Hs", "r_sh + c_d", "f_sh + c_d"); fin(); ext("Crank Bore", "cr_t", op="cut", target="Crank")
sk("Crank Handle", "YZ", "xo + gap_e + cr_t"); circ("0 mm", "Hs - cr_l", "hd_r"); fin(); ext("Crank Handle", "hd_l", target="Crank")
add("solid.move", bodies=["Shaft", "Spool", "Washer Left", "Washer Right", "Crank"], origin=AXIS, axis=[1, 0, 0], angle="wheel_ang", name="Wheel Angle")
cur[0] = None

# ============ pawl (built engaged, then turned about its pivot by the release) ==================================
cur[0] = "pawl"
sk("Pawl Outline", "YZ", "x_w")
add("sketch.line", closed=True, points=[["0 mm", "Hs + Rr + c_p"], ["Rt * sin(s_t)", "zb_p"], ["Lp + lev", "zb_p"],
                                        ["Lp + lev", "zb_p + pw"], ["0 mm", "zb_p + pw"]])
fin(); ext("Pawl Outline", "rt", body="Pawl")
add("solid.hole", position=["x_w", "Lp", "zp"], direction=[1, 0, 0], diameter="piv_d", depth="rt", type="simple", name="Pawl Pivot Hole", targets=["Pawl"])
sk("Spring Pin", "XY", "zb_p - pin_l"); circ("x_w + rt / 2", "Lp + ys", "pin_r"); fin(); ext("Spring Pin", "pin_l", target="Pawl")
add("solid.move", bodies=["Pawl"], origin=["0 mm", "Lp", "zp"], axis=[1, 0, 0], angle="pa", name="Release")
cur[0] = None

# bearing envelopes (608: 8 x 22 x 7 mm), flush with the cheeks' inner faces
cur[0] = "frame"
for s, x0 in (("Left", "-(xi + brg_w)"), ("Right", "xi")):
    sk(f"Bearing {s}", "YZ", x0); circ("0 mm", "Hs", "brg_od / 2"); circ("0 mm", "Hs", "r_sh"); fin()
    ext(f"Bearing {s}", "brg_w", body=f"Bearing {s}")
cur[0] = None

# print faces, at the defaults
PF = {"Frame": [0, 0, 0], "Shaft": [-33.5, 6, 33], "Spool": [-19, 0, 18], "Washer Left": [-20, 0, 28], "Washer Right": [19, 0, 28],
      "Crank": [30.5, 0, 23], "Pawl": [13, 30, 58.8]}
for body, pt in PF.items(): add("body.print_face", body=body, point=pt)
add("inspect.interference")
out = sys.argv[1] if len(sys.argv) > 1 else "build.json"
here = os.path.dirname(os.path.abspath(out))
json.dump({"commands": c}, open(out, "w"), indent=1)
x = [k for k in c if k["command"] not in ("inspect.interference", "body.print_face")]
def mv(b, v): x.append({"command": "solid.move", "params": {"bodies": b, "translate": [f"{v[0]} mm", f"{v[1]} mm", f"{v[2]} mm"], "name": "Explode " + b[0]}})
mv(["Pawl"], (0, 25, 35)); mv(["Crank"], (30, 0, 0)); mv(["Washer Right", "Bearing Right"], (12, 0, 0)); mv(["Washer Left", "Bearing Left"], (-12, 0, 0))
mv(["Shaft", "Spool"], (0, -75, 0))
json.dump({"commands": x}, open(out.replace("build.json", "exploded-build.json"), "w"), indent=1)
os.makedirs(os.path.join(here, "subassemblies"), exist_ok=True)
for name, cmds in SUB.items():
    json.dump({"commands": PARAMS + cmds}, open(os.path.join(here, "subassemblies", f"{name}.build.json"), "w"), indent=1)
os.makedirs(os.path.join(here, "poses"), exist_ok=True)
base = [k for k in c if k["command"] not in ("body.print_face", "inspect.interference")]
for nm, v in (("held", "0"), ("released", "1")):
    json.dump({"commands": base + [{"command": "parameters.change", "params": {"name": "rel", "expression": v}}, {"command": "inspect.interference"}]},
              open(os.path.join(here, "poses", f"{nm}.build.json"), "w"), indent=1)
    json.dump({"commands": base + [{"command": "parameters.change", "params": {"name": "rel", "expression": v}},
               {"command": "browser.visibility", "params": {"visible": False, "items": ["Frame", "Bearing Right", "Washer Right", "Crank"]}}]},
              open(os.path.join("/tmp", f"win-pose-view-{nm}.json"), "w"), indent=1)
