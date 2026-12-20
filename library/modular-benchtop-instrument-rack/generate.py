"""Writes build.json, exploded-build.json and the subassembly scripts for modular-benchtop-instrument-rack. Edit this, not those.

A benchtop rack of n_b bays stacked 60 mm apart in a 2020 extrusion frame:
- four 2020 posts, n_b * bay pitch + 40 mm tall, joined at the bench and at the top by four 2020 cross beams and eight
  printed corner brackets (extrusion-corner-bracket's L, lying flat in the frame's inside corners);
- printed rack mounts, one pair per bay: each rail screws to the inner faces of a front and a rear post and carries a
  ledge the tray slides on, a stop behind the tray, and (on the left, from the second bay up) one storey of the shared
  cable channel at the rear: the stacked storeys make one channel from the top bay down to the power module;
- swappable trays, all the same part: a floor, sides, a rear wall with a cable notch and a front panel with a finger
  pull; any tray fits any bay;
- a removable rear power module: a printed box behind the bottom tray, on the bottom bay's ledges behind the stops,
  with a lid, ribs that locate a Mean Well LRS-50 power supply, an M16 cable gland for the mains lead, and two rear
  tabs screwed to the rear posts. With the two tab screws out it slides out of the back between the rear posts,
  under the cable channel and the second bay's rails, with every tray in place.

n_b is the bay count. It sets the posts' height and the number of rails and trays; the top brackets move up with it.
Every rail, tray, the power module and the bottom brackets stay identical.

World: X across the rack from its left outer face, Y from its front face (the posts' front faces) to the rear, Z up
from the bench. mod_out slides the power module (and its lid) out of the back, 0 in place to 1 fully clear.
"""
import json, os, math, re

here = os.path.dirname(os.path.abspath(__file__))
c = []
SUB = {"frame": [], "bays": [], "trays": [], "power-module": []}
cur = [None]
PARAMS = []
def add(cmd, **p):
    k = {"command": cmd, "params": p}; c.append(k)
    if cmd == "parameters.add": PARAMS.append(k)
    elif cur[0]: SUB[cur[0]].append(k)
def par(n, e, cm, **kw): add("parameters.add", name=n, expression=e, comment=cm, **kw)

for n, e, cm, f in [
 ("n_b", "3", "Bays. Range 2 to 6.", True),
 ("mod_out", "0", "Power module slid out of the back: 0 in place, 1 fully clear of the rack. Range 0 to 1.", True),
 ("tc", "0.5 mm", "Gap each side between a tray and its rails' plates. Range 0.3 to 1 mm.", True),
 ("mc", "0.5 mm", "Gap round the power module: to the rails' plates each side and to the stops in front. Range 0.3 to 1 mm.", True),
 ("cb_depth", "3.3 mm", "Counterbore depth for the rail screws' heads. Range 3.3 to 4 mm.", False),
]:
    par(n, e, cm, favorite=f, **({"unit": ""} if n in ("n_b", "mod_out") else {}))
for n, e, cm in [
 ("ext_s", "20 mm", "2020 extrusion (MISUMI HFS5-2020, 5 series, 6 mm slot), as extrusion-corner-bracket."),
 ("rw", "230 mm", "Rack width over the posts."), ("bp", "60 mm", "Bay pitch."),
 ("r_lo", "10 mm", "Rail plate below the ledge top: the bottom bay's rails clear the bottom cross beams."), ("r_hi", "30 mm", "Rail plate above the ledge top."),
 ("rt", "6 mm", "Rail plate thickness: room for a counterbored M3 x 6 head."), ("lw", "8 mm", "Ledge width under the tray."), ("ldg_t", "4 mm", "Ledge thickness."),
 ("st_h", "6 mm", "Stop height over the ledge."), ("st_l", "5 mm", "Stop length."),
 ("tray_d", "200 mm", "Tray depth behind its front panel."), ("th", "40 mm", "Tray wall height over the ledge top."), ("tf", "3 mm", "Tray floor."), ("twl", "2.5 mm", "Tray walls."),
 ("pan_t", "4 mm", "Tray front panel thickness."), ("pan_g", "1 mm", "Gap above and below each front panel, so stacked panels clear each other by 2 mm."),
 ("nt_w", "30 mm", "Tray rear cable notch width, at its left rear."), ("nt_d", "13 mm", "Tray rear notch bottom over the ledge top."),
 ("fp_w", "50 mm", "Finger pull slot width."), ("fp_h", "10 mm", "Finger pull slot height."),
 ("m_d", "90 mm", "Power module depth: the LRS-50's 82 mm inside with 1.5 mm each end."), ("m_h", "48 mm", "Power module height with its lid: 2 mm under the second bay's rails."),
 ("mw", "2.5 mm", "Power module walls and floor."), ("lid_t", "3 mm", "Lid thickness."), ("cp", "8 mm", "Lid screw posts in the module's corners."),
 ("psu_l", "99 mm", "Mean Well LRS-50 length (datasheet case 239A)."), ("psu_w", "82 mm", "LRS-50 width."), ("psu_h", "30 mm", "LRS-50 height."),
 ("gl_d", "16.3 mm", "M16 cable gland hole (hardware/INVENTORY.md)."), ("gl_x", "60 mm", "Gland axis X: clear of the supply's end."),
 ("tab_w", "28 mm", "Rear tab length across: from 1 mm inside the module wall to 2 mm inside the rack side."), ("tab_h", "20 mm", "Rear tab height."), ("tab_t", "4 mm", "Rear tab thickness."),
 ("dw", "30 mm", "Cable channel width across, from the rail plate's inner face."), ("dwt", "2.5 mm", "Cable channel walls."),
 ("ins_hole", "4.0 mm", "M3 x 5.7 insert hole (hardware/INVENTORY.md)."), ("ins_len", "5.7 mm", "M3 insert length."),
 ("clear_d", "3.4 mm", "M3 clearance, normal (ISO 273)."), ("head_d", "5.5 mm", "M3 socket head diameter (ISO 4762)."), ("head_h", "3 mm", "M3 socket head height (ISO 4762)."),
 ("cb_l", "25 mm", "Corner bracket leg (extrusion-corner-bracket)."), ("cb_t", "4 mm", "Corner bracket leg thickness (extrusion-corner-bracket)."), ("gus_t", "3 mm", "Corner bracket gusset (extrusion-corner-bracket)."),
]:
    par(n, e, "Fixed constant: " + cm)
for n, e, cm in [
 ("x_l", "ext_s", "Left posts' inner face."), ("x_r", "rw - ext_s", "Right posts' inner face."),
 ("zl0", "ext_s + r_lo", "Bottom bay's ledge top."), ("h_p", "ext_s + n_b*bp + ext_s", "Posts' height."),
 ("y_st", "tray_d + tc", "Stops' front face: a tray's rear clears it by tc when its panel is on the posts."),
 ("y_m0", "y_st + st_l + mc", "Power module's front face."), ("dpt", "y_m0 + m_d", "Rack depth over the posts: the module's rear face is flush with them."),
 ("x_t0", "x_l + rt + tc", "Trays' left side."), ("x_t1", "x_r - rt - tc", "Trays' right side."),
 ("x_m0", "x_l + rt + mc", "Power module's left side."), ("x_m1", "x_r - rt - mc", "Power module's right side."),
 ("z_lid", "zl0 + m_h - lid_t", "Lid's underside."), ("psu_x1", "x_m1 - mw - cp - 1 mm", "Supply's right end: 1 mm off the corner posts."),
 ("psu_x0", "psu_x1 - psu_l", "Supply's left end."), ("psu_y0", "y_m0 + mw + (m_d - 2*mw - psu_w)/2", "Supply's front face."),
 ("cb_x1", "cb_t + head_h + head_d/2 + 0.5 mm + (cb_l - cb_t - head_h - head_d/2 - 0.5 mm)/2", "Corner bracket hole from the outside corner (extrusion-corner-bracket, one screw)."),
 ("mv_out", "mod_out*(m_d + tab_t + 10 mm)", "How far the power module has slid out."),
]:
    par(n, e, "Derived: " + cm)

def num(e):
    P = {}
    for k in PARAMS:
        ex = k["params"]["expression"].replace(" mm", "")
        P[k["params"]["name"]] = eval(ex, {}, P)
    return round(eval(str(e).replace(" mm", ""), {}, P), 4)
def sk(name, z): add("sketch.create", plane="XY", name=name, offset=z)
def ext(name, h, body=None, op="join", target=None):
    if body: add("solid.extrude", sketch=name, distance=h, name=name, body_name=body)
    else: add("solid.extrude", sketch=name, distance=h, operation=op, targets=[target], name=name)
def box(name, x0, x1, y0, y1, z0, h, body=None, op="join", target=None):
    sk(name, z0); add("sketch.rectangle.two_point", p0=[x0, y0], p1=[x1, y1]); add("sketch.finish"); ext(name, h, body, op, target)
def hole(name, pos, d, depth, target, direction=None, **kw):
    add("solid.hole", position=pos, diameter=d, depth=depth, type=kw.pop("type", "simple"), name=name, targets=[target],
        **({"direction": direction} if direction else {}), **kw)
def pf(body, pt): add("body.print_face", body=body, point=[num(v) for v in pt])
def mv(bodies, t, name): add("solid.move", bodies=bodies, translate=t, name=name)
CB = dict(type="counterbore", cb_diameter="head_d + 0.6 mm", cb_depth="cb_depth")

# ---------------- bays: rails (rack mounts), one pair per bay ----------------
cur[0] = "bays"
def rail(name, side, zl, duct=False):
    """side L: plate on the left posts' inner face; R: on the right's. zl: ledge top."""
    if side == "L": px0, px1, lx0, lx1, into, xin = "x_l", "x_l + rt", "x_l + rt", "x_l + rt + lw", [-1, 0, 0], "x_l + rt"
    else: px0, px1, lx0, lx1, into, xin = "x_r - rt", "x_r", "x_r - rt - lw", "x_r - rt", [1, 0, 0], "x_r - rt"
    ly1 = "dpt - ext_s" if duct else "dpt"
    box(f"{name} Plate", px0, px1, "0 mm", "dpt", f"{zl} - r_lo", "r_lo + r_hi", body=name)
    box(f"{name} Ledge", lx0, lx1, "0 mm", ly1, f"{zl} - ldg_t", "ldg_t", target=name)
    box(f"{name} Stop", lx0, lx1, "y_st", "y_st + st_l", zl, "st_h", target=name)
    if duct:
        box(f"{name} Channel Side", px0, px1, "dpt - ext_s", "dpt", f"{zl} + r_hi", "bp - r_lo - r_hi", target=name)
        box(f"{name} Channel Back", "x_l + rt", "x_l + rt + dw", "dpt - dwt", "dpt", f"{zl} - r_lo", "bp", target=name)
        box(f"{name} Channel Wall", "x_l + rt + dw - dwt", "x_l + rt + dw", "dpt - ext_s", "dpt - dwt", f"{zl} - r_lo", "bp", target=name)
    for i, (y, dz) in enumerate([(a, b) for a in ("ext_s/2", "dpt - ext_s/2") for b in ("8 mm", "24 mm")]):
        hole(f"{name} Screw Hole {i+1}", [xin, y, f"{zl} + {dz}"], "clear_d", "rt", name, into, **CB)
rail("Left Rail 1", "L", "zl0")
pf("Left Rail 1", ["x_l", "ext_s + 10 mm", "zl0"])
rail("Left Rail 2", "L", "zl0 + bp", duct=True)
pf("Left Rail 2", ["x_l", "ext_s + 10 mm", "zl0 + bp"])
add("solid.pattern.rectangular", bodies=["Left Rail 2"], dir1=[0, 0, 1], count1="n_b - 1", spacing1="bp", body_name_template="Left Rail {i}", body_name_start=3, name="Left Rails")
rail("Right Rail 1", "R", "zl0")
pf("Right Rail 1", ["x_r", "ext_s + 10 mm", "zl0"])
add("solid.pattern.rectangular", bodies=["Right Rail 1"], dir1=[0, 0, 1], count1="n_b", spacing1="bp", body_name_template="Right Rail {i}", body_name_start=2, name="Right Rails")

# ---------------- trays: identical, one per bay ----------------
cur[0] = "trays"
T = "Tray 1"
box("Tray Floor", "x_t0", "x_t1", "0 mm", "tray_d", "zl0", "tf", body=T)
box("Tray Side Left", "x_t0", "x_t0 + twl", "0 mm", "tray_d", "zl0 + tf", "th - tf", target=T)
box("Tray Side Right", "x_t1 - twl", "x_t1", "0 mm", "tray_d", "zl0 + tf", "th - tf", target=T)
box("Tray Rear Wall", "x_t0 + twl", "x_t1 - twl", "tray_d - twl", "tray_d", "zl0 + tf", "th - tf", target=T)
box("Tray Panel", "x_l + 1 mm", "x_r - 1 mm", "-pan_t", "0 mm", "zl0 - r_lo + pan_g", "bp - 2*pan_g", target=T)
box("Tray Cable Notch", "x_t0 + twl + 4 mm", "x_t0 + twl + 4 mm + nt_w", "tray_d - twl", "tray_d", "zl0 + nt_d", "th - nt_d", op="cut", target=T)
box("Tray Finger Pull", "rw/2 - fp_w/2", "rw/2 + fp_w/2", "-pan_t", "0 mm", "zl0 + th - fp_h - 2 mm", "fp_h", op="cut", target=T)
pf(T, ["rw/2", "-pan_t", "zl0"])
add("solid.pattern.rectangular", bodies=[T], dir1=[0, 0, 1], count1="n_b", spacing1="bp", body_name_template="Tray {i}", body_name_start=2, name="Trays")

# ---------------- power module and lid ----------------
cur[0] = "power-module"
PM, LD = "Power Module", "Module Lid"
box("Module Floor", "x_m0", "x_m1", "y_m0", "dpt", "zl0", "mw", body=PM)
zw = "zl0 + mw"; hw = "z_lid - zl0 - mw"
box("Module Side Left", "x_m0", "x_m0 + mw", "y_m0", "dpt", zw, hw, target=PM)
box("Module Side Right", "x_m1 - mw", "x_m1", "y_m0", "dpt", zw, hw, target=PM)
box("Module Front", "x_m0 + mw", "x_m1 - mw", "y_m0", "y_m0 + mw", zw, hw, target=PM)
box("Module Back", "x_m0 + mw", "x_m1 - mw", "dpt - mw", "dpt", zw, hw, target=PM)
CP = [("x_m0 + mw", "y_m0 + mw"), ("x_m1 - mw - cp", "y_m0 + mw"), ("x_m0 + mw", "dpt - mw - cp"), ("x_m1 - mw - cp", "dpt - mw - cp")]
for i, (x, y) in enumerate(CP):
    box(f"Lid Post {i+1}", x, f"{x} + cp", y, f"{y} + cp", zw, hw, target=PM)
    hole(f"Lid Insert Hole {i+1}", [f"{x} + cp/2", f"{y} + cp/2", "z_lid"], "ins_hole", "ins_len + 0.8 mm", PM)
box("Supply Rib", "psu_x0 - 4 mm", "psu_x0 - 1 mm", "psu_y0 + psu_w/2 - 20 mm", "psu_y0 + psu_w/2 + 20 mm", zw, "4 mm", target=PM)
box("Module Front Notch", "x_m0 + mw + cp + 1 mm", "x_m0 + mw + cp + 1 mm + nt_w", "y_m0", "y_m0 + mw", "z_lid - 20 mm", "20 mm", op="cut", target=PM)
add("solid.hole", position=["gl_x", "dpt", "zl0 + mw + 18 mm"], diameter="gl_d", depth="mw", type="simple", direction=[0, -1, 0], name="Gland Hole", targets=[PM])
for s, (x0, x1) in (("Left", ("x_m0 + mw + 1 mm - tab_w", "x_m0 + mw + 1 mm")), ("Right", ("x_m1 - mw - 1 mm", "x_m1 - mw - 1 mm + tab_w"))):
    box(f"Module Tab {s}", x0, x1, "dpt", "dpt + tab_t", "zl0", "tab_h", target=PM)
for i, x in enumerate(("ext_s/2", "rw - ext_s/2")):
    hole(f"Tab Screw Hole {i+1}", [x, "dpt + tab_t", "zl0 + tab_h/2"], "clear_d", "tab_t", PM, [0, -1, 0])
pf(PM, ["rw/2", "y_m0 + 20 mm", "zl0"])
box("Lid Plate", "x_m0", "x_m1", "y_m0", "dpt", "z_lid", "lid_t", body=LD)
for i, x in enumerate(("rw/2 - 15 mm", "rw/2 + 25 mm")):
    box(f"Lid Hold-Down {i+1}", x, f"{x} + 5 mm", "psu_y0 + psu_w/2 - 10 mm", "psu_y0 + psu_w/2 + 10 mm", "zl0 + mw + psu_h + 1 mm", "z_lid - (zl0 + mw + psu_h + 1 mm)", target=LD)
for i, (x, y) in enumerate(CP):
    hole(f"Lid Screw Hole {i+1}", [f"{x} + cp/2", f"{y} + cp/2", "z_lid + lid_t"], "clear_d", "lid_t", LD)
box("Lid Cable Entry", "x_m0 + mw + cp + 1 mm", "x_l + rt + dw - dwt - 1 mm", "dpt - ext_s + 2 mm", "dpt - mw - cp - 1 mm", "z_lid", "lid_t", op="cut", target=LD)
pf(LD, ["rw/2", "y_m0 + 20 mm", "z_lid + lid_t"])
mv([PM, LD], ["0 mm", "mv_out", "0 mm"], "Power module slid out")

# ---------------- frame: eight corner brackets, lying flat in the inside corners at the bench and at the top ----------------
cur[0] = "frame"
def bracket(name, xi, yq, sx, sy, z0):
    X = lambda d: f"{xi} + {sx}*({d})"; Y = lambda d: f"{yq} + {sy}*({d})"
    pts = [[X("0 mm"), Y("0 mm")], [X("cb_l"), Y("0 mm")], [X("cb_l"), Y("cb_t")], [X("cb_t"), Y("cb_t")], [X("cb_t"), Y("cb_l")], [X("0 mm"), Y("cb_l")]]
    sk(f"{name} Profile", z0); add("sketch.line", closed=True, points=pts); add("sketch.finish"); ext(f"{name} Profile", "ext_s", body=name)
    for g, zz in (("Lower", z0), ("Upper", f"{z0} + ext_s - gus_t")):
        sk(f"{name} Gusset {g}", zz); add("sketch.line", closed=True, points=[[X("cb_t"), Y("cb_t")], [X("cb_l"), Y("cb_t")], [X("cb_t"), Y("cb_l")]]); add("sketch.finish")
        ext(f"{name} Gusset {g}", "gus_t", target=name)
    hole(f"{name} Hole Post", [X("cb_t"), Y("cb_x1"), f"{z0} + ext_s/2"], "clear_d", "cb_t", name, [-sx, 0, 0])
    hole(f"{name} Hole Beam", [X("cb_x1"), Y("cb_t"), f"{z0} + ext_s/2"], "clear_d", "cb_t", name, [0, -sy, 0])
    pf(name, [xi, Y("8 mm"), f"{z0} + ext_s/2"])
TOP = []
for lvl, z0 in (("Bottom", "0 mm"), ("Top", "ext_s + 3*bp")):
    for nm, xi, yq, sx, sy in (("Front Left", "x_l", "ext_s", 1, 1), ("Front Right", "x_r", "ext_s", -1, 1), ("Rear Left", "x_l", "dpt - ext_s", 1, -1), ("Rear Right", "x_r", "dpt - ext_s", -1, -1)):
        bracket(f"{lvl} {nm} Bracket", xi, yq, sx, sy, z0)
        if lvl == "Top": TOP.append(f"{lvl} {nm} Bracket")
cur[0] = None
mv(TOP, ["0 mm", "0 mm", "(n_b - 3)*bp"], "Top brackets to the posts' top")
add("inspect.interference")

if __name__ == "__main__":
    json.dump({"commands": c}, open(os.path.join(here, "build.json"), "w"), indent=1)
    x = [k for k in c if k["command"] != "inspect.interference"]
    def ctx(nm, x0_, x1_, y0_, y1_, z0_, h_):
        x.extend([{"command": "sketch.create", "params": {"plane": "XY", "name": nm, "offset": z0_}},
                  {"command": "sketch.rectangle.two_point", "params": {"p0": [x0_, y0_], "p1": [x1_, y1_]}},
                  {"command": "sketch.finish", "params": {}},
                  {"command": "solid.extrude", "params": {"sketch": nm, "distance": h_, "name": nm, "body_name": nm}}])
    for nm, x0_, y0_ in (("FL", "0 mm", "0 mm"), ("FR", "x_r", "0 mm"), ("RL", "0 mm", "dpt - ext_s"), ("RR", "x_r", "dpt - ext_s")):
        ctx(f"Context Post {nm}", x0_, f"{x0_} + ext_s", y0_, f"{y0_} + ext_s", "0 mm", "h_p")
    for nm, y0_, z0_ in (("Front Bottom", "0 mm", "0 mm"), ("Rear Bottom", "dpt - ext_s", "0 mm"), ("Front Top", "0 mm", "h_p - ext_s"), ("Rear Top", "dpt - ext_s", "h_p - ext_s")):
        ctx(f"Context Beam {nm}", "x_l", "x_r", y0_, f"{y0_} + ext_s", z0_, "ext_s")
    def X(bodies, t): x.append({"command": "solid.move", "params": {"bodies": bodies, "translate": t, "name": "Explode " + bodies[0]}})
    X(["Tray 1", "Tray 2", "Tray 3"], [0, -150, 0]); X(["Power Module"], [0, 150, 0]); X(["Module Lid"], [0, 150, 60])
    json.dump({"commands": x}, open(os.path.join(here, "exploded-build.json"), "w"), indent=1)
    os.makedirs(os.path.join(here, "subassemblies"), exist_ok=True)
    for n, cmds in SUB.items():
        json.dump({"commands": PARAMS + cmds}, open(os.path.join(here, "subassemblies", f"{n}.build.json"), "w"), indent=1)
