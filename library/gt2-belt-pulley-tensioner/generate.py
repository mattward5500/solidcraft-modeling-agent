"""Writes build.json, exploded-build.json and the subassembly scripts for gt2-belt-pulley-tensioner. Edit this, not those.

A GT2 belt drive between two plates: a 20 tooth drive pulley and a 40 tooth driven pulley, each pressed on a printed
D shaft that runs in a 608 in each plate, and a 608 idler on a sliding block that presses on the back of the slack span.
The block slides in a pocket in the back plate, along the span's normal, and one M3 screw from outside clamps it.

  frame    Back Plate (pocket, slot, four posts with inserts) and Front Plate (four counterbored screw holes).
  drive    Drive Shaft, Drive Pulley and two washers, at X = 0.
  driven   Driven Shaft, Driven Pulley and two washers, at X = C.
  idler    Idler Block with its post for the 608.

C sets the centre distance and slack how much longer the belt is than the open belt over the two pulleys; belt_len is
derived from both. The slot runs from where the idler just clears the belt (to fit it) to past the deflection that
takes up slack + belt_tol, the belt's length tolerance and stretch, so the slot covers the tension range at every C. The
pulley axes are along Z, the drive pulley's axis is X = Y = 0, the back plate's outer face is Z = 0 and the belt runs in
the plane Z = 14.5. The driven and idler parts are built at the origin, given their print faces there, then moved.
"""
import json, sys, os

c = []
SUB = {"frame": [], "drive": [], "driven": [], "idler": []}
cur = [None]
PARAMS = []
def add(cmd, **p):
    k = {"command": cmd, "params": p}; c.append(k)
    if cur[0]: SUB[cur[0]].append(k)
def par(n, e, cm, **kw):
    k = {"command": "parameters.add", "params": dict(name=n, expression=e, comment=cm, **kw)}; c.append(k); PARAMS.append(k)

P = [
 ("C", "80 mm", "Centre distance between the pulley axes. Range 60 to 100 mm.", True),
 ("slack", "2.5 mm", "Belt length over the open belt (no idler) at this centre distance: the idler takes it up. Range 1.5 to 3 mm.", True),
 ("axle_clear", "0.05 mm", "Radial gap between each shaft and its 608's bore. Range 0 to 0.15 mm.", False),
 ("bore_clear", "0.05 mm", "Radial gap round the shaft in each pulley's D bore (a press fit). Range 0 to 0.15 mm.", True),
 ("brg_clear", "0.1 mm", "Diametral clearance of each 608 seat over the outer ring, as bearing-pillow-block. Range 0.05 to 0.15 mm.", True),
 ("slide_clear", "0.2 mm", "Gap each side of the idler block in its pocket. Range 0.1 to 0.3 mm.", True),
 ("washer_clear", "0.2 mm", "Radial gap round the shaft in each washer. Range 0.1 to 0.3 mm.", False),
]
for n, e, cm, f in P: par(n, e, cm, favorite=f)
for n, e, cm, u in [
 ("z1", "20", "Drive pulley teeth.", ""), ("z2", "40", "Driven pulley teeth.", ""),
 ("pitch", "2 mm", "GT2 belt pitch (naylamp GT2 belt sheet).", None), ("belt_t", "1.38 mm", "GT2 belt height (naylamp GT2 belt sheet).", None),
 ("tooth_h", "0.75 mm", "GT2 belt tooth height (naylamp GT2 belt sheet).", None), ("belt_w", "6 mm", "Belt width (naylamp GT2 belt sheet).", None),
 ("pld", "0.254 mm", "Pitch line to the pulley's outside diameter (GT2 standard, assumed).", None),
 ("groove_r", "0.555 mm", "Groove radius in the pulleys (assumed round groove, as common printed GT2 pulleys).", None),
 ("belt_tol", "1 mm", "Belt length tolerance and stretch the slot covers, each way (assumed).", None),
 ("brg_od", "22 mm", "608 outer diameter (hardware/INVENTORY.md).", None), ("brg_id", "8 mm", "608 bore.", None), ("brg_w", "7 mm", "608 width.", None),
 ("brg_d1", "11.2 mm", "608 inner ring shoulder (hardware/INVENTORY.md).", None), ("shoulder_d", "16 mm", "Hole through each seat's shoulder, as bearing-pillow-block.", None),
 ("ins_hole", "4.0 mm", "M3 x 5.7 insert hole (hardware/INVENTORY.md).", None), ("ins_len", "5.7 mm", "M3 x 5.7 insert length.", None),
 ("clear_d", "3.4 mm", "M3 clearance, normal (ISO 273).", None), ("cb_d", "6 mm", "Counterbore for an M3 socket head (5.5 mm, ISO 4762).", None),
 ("tp", "9 mm", "Plate thickness: a 608 and a 2 mm shoulder.", None), ("gap", "11 mm", "Between the plates: two 1 mm washers and a 9 mm pulley.", None),
 ("flat", "3.5 mm", "Shafts' flat, from the axis: it keys the pulleys and is the face each shaft prints on.", None),
 ("out_l", "12 mm", "Shaft stub beyond the front plate.", None), ("blk", "14 mm", "Idler block size.", None),
]: par(n, e, "Fixed constant: " + cm, **({"unit": u} if u is not None else {}))
D = [
 ("r1", "z1*pitch/(2*pi)", "Drive pulley pitch radius."), ("r2", "z2*pitch/(2*pi)", "Driven pulley pitch radius."),
 ("ro1", "r1 - pld", "Drive pulley outside radius."), ("ro2", "r2 - pld", "Driven pulley outside radius."),
 ("rf1", "r1 + 1.5 mm", "Drive pulley flange radius."), ("rf2", "r2 + 1.5 mm", "Driven pulley flange radius."),
 ("beta", "asin((r2 - r1)/C)", "Tilt of the belt's straight spans."),
 ("Ls", "sqrt(C^2 - (r2 - r1)^2)", "Length of each straight span."),
 ("L0", "2*Ls + r1*(pi - 2*beta/(1 rad)) + r2*(pi + 2*beta/(1 rad))", "Open belt length over the pitch circles."),
 ("belt_len", "L0 + slack", "Belt length this drive takes: round it to a belt you can buy and set slack to match."),
 ("y_n", "sqrt(((Ls + slack)/2)^2 - (Ls/2)^2)", "Idler deflection of the slack span at the belt's length (point contact)."),
 ("y_hi", "sqrt(((Ls + slack + belt_tol)/2)^2 - (Ls/2)^2)", "Deflection for a belt belt_tol longer."),
 ("y_out", "y_hi + 1.5 mm", "Slot's inner end: 1.5 mm past y_hi."), ("y_in", "-1 mm", "Slot's outer end: the idler 1 mm clear of the straight span, to fit the belt."),
 ("pb", "belt_t - tooth_h - pld", "Belt's back, out from its pitch line."), ("ri", "brg_od/2 + pb", "Idler's pitch radius."),
 ("Mx", "(C - (r1 + r2)*sin(beta))/2", "Slack span's midpoint X."), ("My", "-(r1 + r2)*cos(beta)/2", "Slack span's midpoint Y."),
 ("Qx", "Mx - (ri - y_n)*sin(beta)", "Idler axis X at the belt's length."), ("Qy", "My - (ri - y_n)*cos(beta)", "Idler axis Y."),
 ("hw", "blk/2 + slide_clear", "Pocket half width."),
 ("x0", "-(max(rf1, brg_od/2 + 0.05 mm) + 3 mm)", "Plates' -X edge."), ("x1", "C + max(rf2, brg_od/2 + 0.05 mm) + 3 mm", "Plates' +X edge."),
 ("yt", "max(rf2, brg_od/2 + 0.05 mm) + 11 mm", "Plates' +Y edge: room for the posts above the flanges."),
 ("yb", "My - ri - 14.2 mm", "Plates' -Y edge: past the pocket's outer end."),
 ("z_fi", "tp + gap", "Front plate's inner face."), ("z_fo", "z_fi + tp", "Front plate's outer face."),
 ("rs", "brg_id/2 - axle_clear", "Shaft radius."), ("z_s0", "tp - brg_w", "Shaft's back end, flush with the back 608."),
 ("z_p0", "tp + 1 mm", "Pulley's back face, over a 1 mm washer."), ("z_bk", "tp - 5.5 mm", "Pocket floor and the idler block's underside."),
 ("pr", "brg_id/2 + bore_clear", "Pulley bore radius."), ("pf", "flat + bore_clear", "Pulley bore flat, from the axis."),
]
for n, e, cm in D: par(n, e, "Derived: " + cm)

def sk(name, z=None): add("sketch.create", plane="XY", name=name, **({"offset": z} if z else {}))
def box(x0, x1, y0, y1): add("sketch.rectangle.two_point", p0=[x0, y0], p1=[x1, y1])
def circ(cx, cy, d): add("sketch.circle.center", center=[cx, cy], diameter=d)
def ext(sketch, dist, body=None, op="join", target=None, **kw):
    if body: add("solid.extrude", sketch=sketch, distance=dist, name=sketch, body_name=body, **kw)
    else: add("solid.extrude", sketch=sketch, distance=dist, operation=op, targets=[target], name=sketch, **kw)
def hole(name, pos, d, depth, target, direction=None, **kw):
    add("solid.hole", position=pos, diameter=d, depth=depth, type="simple", name=name, targets=[target], **({"direction": direction} if direction else {}), **kw)
def dshape(name, z, r, f, body=None, h=None, op="join", target=None):
    sk(name, z)
    add("sketch.arc.three_point", start=[f, f"sqrt({r}^2 - {f}^2)"], end=[f, f"-sqrt({r}^2 - {f}^2)"], through=[f"-{r}", "0 mm"])
    add("sketch.line", points=[[f, f"-sqrt({r}^2 - {f}^2)"], [f, f"sqrt({r}^2 - {f}^2)"]])
    add("sketch.finish"); ext(name, h, body=body, op=op, target=target)
def pt(u, w): return [f"Mx - ({u})*sin(beta) + ({w})*cos(beta)", f"My - ({u})*cos(beta) - ({w})*sin(beta)"]
def strip(name, z, u0, u1, w, h, target):
    sk(name, z); add("sketch.line", closed=True, points=[pt(u0, f"-{w}"), pt(u1, f"-{w}"), pt(u1, w), pt(u0, w)]); add("sketch.finish")
    ext(name, h, op="cut", target=target)

# ============ drive and driven (built at the origin; the driven set then moves to X = C) =======================
PF = []
def shaft_set(tag, z, ro, rf):
    dshape(f"{tag} Shaft", "z_s0", "rs", "flat", body=f"{tag} Shaft", h="z_fo + out_l - z_s0")
    PF.append((f"{tag} Shaft", [3.5, 0, 20]))
    sk(f"{tag} Back Flange", "z_p0"); circ("0 mm", "0 mm", f"2*{rf}"); add("sketch.finish"); ext(f"{tag} Back Flange", "1 mm", body=f"{tag} Pulley")
    sk(f"{tag} Teeth", "z_p0 + 1 mm"); circ("0 mm", "0 mm", f"2*{ro}"); add("sketch.finish"); ext(f"{tag} Teeth", "7 mm", target=f"{tag} Pulley")
    sk(f"{tag} Groove", "z_p0 + 1 mm"); circ(f"{ro} - tooth_h + groove_r", "0 mm", "2*groove_r"); add("sketch.finish")
    ext(f"{tag} Groove", "7 mm", op="cut", target=f"{tag} Pulley")
    add("solid.pattern.circular", features=[f"{tag} Groove"], axis={"origin": [0, 0, 0], "dir": [0, 0, 1]}, count=z, name=f"{tag} Grooves")
    sk(f"{tag} Front Flange", "z_p0 + 8 mm"); circ("0 mm", "0 mm", f"2*{rf}"); add("sketch.finish"); ext(f"{tag} Front Flange", "1 mm", target=f"{tag} Pulley")
    dshape(f"{tag} Bore", "z_p0", "pr", "pf", h="9 mm", op="cut", target=f"{tag} Pulley")
    PF.append((f"{tag} Pulley", [0, 7.5, 10]))
    for side, z0 in (("Back", "tp"), ("Front", "z_fi - 1 mm")):
        w = f"{tag} {side} Washer"
        sk(w, z0); circ("0 mm", "0 mm", "brg_d1 - 0.2 mm"); circ("0 mm", "0 mm", "brg_id + 2*washer_clear"); add("sketch.finish"); ext(w, "1 mm", body=w)
        PF.append((w, [0, 5, 9 if side == "Back" else 19]))
    for body, p in PF:
        if body.startswith(tag): add("body.print_face", body=body, point=p)
cur[0] = "drive"; shaft_set("Drive", "z1", "ro1", "rf1")
cur[0] = "driven"; shaft_set("Driven", "z2", "ro2", "rf2")
add("solid.move", bodies=["Driven Shaft", "Driven Pulley", "Driven Back Washer", "Driven Front Washer"], translate=["C", "0 mm", "0 mm"], name="Driven to C")

# ============ idler ==================================================================================
cur[0] = "idler"
sk("Idler Block", "z_bk"); box("-blk/2", "blk/2", "-blk/2", "blk/2"); add("sketch.finish"); ext("Idler Block", "tp + 1.5 mm - z_bk", body="Idler Block")
hole("Clamp Insert Hole", ["0 mm", "0 mm", "z_bk"], "ins_hole", "ins_len + 0.8 mm", "Idler Block", [0, 0, 1])
sk("Idler Collar", "tp + 1.5 mm"); circ("0 mm", "0 mm", "brg_d1 - 0.2 mm"); add("sketch.finish"); ext("Idler Collar", "0.5 mm", target="Idler Block")
sk("Idler Post", "tp + 2 mm"); circ("0 mm", "0 mm", "2*rs"); add("sketch.finish"); ext("Idler Post", "brg_w", target="Idler Block")
add("body.print_face", body="Idler Block", point=[5, 0, 3.5])
add("solid.move", bodies=["Idler Block"], origin=["0 mm", "0 mm", "0 mm"], axis=[0, 0, 1], angle="-beta", translate=["Qx", "Qy", "0 mm"], name="Idler to the slot")

# ============ frame ==================================================================================
cur[0] = "frame"
POSTS = [("x0 + 4 mm", "yb + 4 mm"), ("x1 - 4 mm", "yb + 4 mm"), ("x0 + 4 mm", "yt - 4 mm"), ("x1 - 4 mm", "yt - 4 mm")]
sk("Back Plate", "0 mm"); box("x0", "x1", "yb", "yt"); add("sketch.finish"); ext("Back Plate", "tp", body="Back Plate")
for i, x in enumerate(("0 mm", "C")):
    add("solid.hole", position=[x, "0 mm", "tp"], diameter="shoulder_d", type="counterbore", cb_diameter="brg_od + brg_clear", cb_depth="brg_w",
        name=f"Back Seat {i+1}", targets=["Back Plate"])
strip("Idler Pocket", "z_bk", "ri - y_out - hw", "ri - y_in + hw", "hw", "tp - z_bk", "Back Plate")
strip("Clamp Slot", "0 mm", "ri - y_out - clear_d/2", "ri - y_in + clear_d/2", "clear_d/2", "z_bk", "Back Plate")
sk("Posts", "tp")
for x, y in POSTS: box(f"{x} - 4 mm", f"{x} + 4 mm", f"{y} - 4 mm", f"{y} + 4 mm")
add("sketch.finish"); ext("Posts", "gap", target="Back Plate")
for i, (x, y) in enumerate(POSTS): hole(f"Post Insert Hole {i+1}", [x, y, "z_fi"], "ins_hole", "ins_len + 0.8 mm", "Back Plate")
sk("Front Plate", "z_fi"); box("x0", "x1", "yb", "yt"); add("sketch.finish"); ext("Front Plate", "tp", body="Front Plate")
for i, x in enumerate(("0 mm", "C")):
    add("solid.hole", position=[x, "0 mm", "z_fi"], direction=[0, 0, 1], diameter="shoulder_d", type="counterbore", cb_diameter="brg_od + brg_clear",
        cb_depth="brg_w", name=f"Front Seat {i+1}", targets=["Front Plate"])
for i, (x, y) in enumerate(POSTS):
    add("solid.hole", position=[x, y, "z_fo"], diameter="clear_d", depth="tp", type="counterbore", cb_diameter="cb_d", cb_depth="3.2 mm",
        name=f"Front Screw Hole {i+1}", targets=["Front Plate"])
add("body.print_face", body="Back Plate", point=[0, 20, 0])
add("body.print_face", body="Front Plate", point=[0, 20, 20])
cur[0] = None

add("inspect.interference")
out = sys.argv[1] if len(sys.argv) > 1 else "build.json"
here = os.path.dirname(os.path.abspath(out))
json.dump({"commands": c}, open(out, "w"), indent=1)
x = [k for k in c if k["command"] not in ("inspect.interference", "body.print_face")]
def mv(bodies, t): x.append({"command": "solid.move", "params": {"bodies": bodies, "translate": t, "name": "Explode " + bodies[0]}})
mv(["Front Plate"], [0, 0, 60]); mv(["Drive Front Washer", "Driven Front Washer"], [0, 0, 42])
mv(["Drive Shaft", "Driven Shaft"], [0, 0, 28]); mv(["Drive Pulley", "Driven Pulley"], [0, 0, 18]); mv(["Idler Block"], [0, 0, 12])
json.dump({"commands": x}, open(out.replace("build.json", "exploded-build.json"), "w"), indent=1)
os.makedirs(os.path.join(here, "subassemblies"), exist_ok=True)
for name, cmds in SUB.items():
    json.dump({"commands": PARAMS + cmds}, open(os.path.join(here, "subassemblies", f"{name}.build.json"), "w"), indent=1)
