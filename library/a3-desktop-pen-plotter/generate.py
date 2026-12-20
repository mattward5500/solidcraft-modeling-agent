"""Writes build.json, exploded-build.json and the subassembly scripts for a3-desktop-pen-plotter. Edit this, not those.

An A3 pen plotter built from three motorized-camera-slider axes on a 2020 extrusion frame:
- two Y axes, one per side: a 2020 extrusion with an MGN12 rail on top, a NEMA 17 with a GT2 20 tooth pulley hanging
  under a motor mount at the rear end, a 608 idler under a cap at the front end, and the belt along the outboard side;
  the motor and idler mounts stand on their feet, which are the plotter's feet;
- a front and a rear 2020 cross beam between the Y extrusions, held by four printed corner brackets
  (the extrusion-corner-bracket L and gussets, standing on edge);
- a gantry: the Left Carriage and Right Carriage on the two Y blocks, the X extrusion and its MGN12 rail lying on them,
  the X Motor Mount (a box over the Left Carriage with the motor standing on top, shaft down) and the X Idler Mount
  and Cap on the Right Carriage;
- the Pen Carriage on the X block: the X belt clamp, a guide for the Pen Holder, and a wall that holds an HS-311
  servo whose Lift Arm lifts the Pen Holder's collar; the pen rests on the paper by its own weight;
- cable routing: a cable-drag-chain (from that entry, cw 20, bend_r 50) whose lower run lies on the table outboard of
  the left Y axis, fixed to the Chain Anchor under the left Y extrusion, its moving end on the X Motor Mount.

Wd is the drawing width. It sets the X extrusion, X rail, X belt and cross beams; the right-hand Y axis, the Right
Carriage, the X idler parts and the right corner brackets move with it. The left Y axis, both motor mounts, the X
Motor Mount and every part of the pen head stay identical. The drawing depth is A3's 297 mm, fixed.

World: X along the drawing width, Y along its depth (+Y to the rear), Z up. The pen's axis at pos_x = pos_y = 0 is
X = Y = 0 (the paper's front left corner); Z = 0 is the top face of the Y extrusions; the table is at z_foot.
Every part that moves with Wd, pos_x, pos_y or pen_up is built at Wd = w0 and pos_x = pos_y = 0, given its print face
there, then moved.
"""
import json, os, sys

here = os.path.dirname(os.path.abspath(__file__))
c = []
SUB = {"frame": [], "y-left": [], "y-right": [], "gantry-left": [], "gantry-right": [], "pen-head": []}
cur = [None]
PARAMS = []
def add(cmd, **p):
    k = {"command": cmd, "params": p}; c.append(k)
    if cmd == "parameters.add": PARAMS.append(k)
    elif cur[0]: SUB[cur[0]].append(k)
def par(n, e, cm, **kw): add("parameters.add", name=n, expression=e, comment=cm, **kw)

for n, e, cm, f in [
 ("Wd", "420 mm", "Drawing width: A3 long side 420 mm (ISO 216). Range 300 to 450 mm.", True),
 ("pos_x", "0.5", "Pen position across the paper: 0 at X = 0, 1 at X = Wd. Range 0 to 1.", True),
 ("pos_y", "0.5", "Pen position along the paper: 0 at the front edge, 1 at Y = dd. Range 0 to 1.", True),
 ("pen_up", "0", "Pen lift: 0 down on the paper, 1 lifted by lift_h. Range 0 to 1.", True),
 ("belt_clear", "0.2 mm", "Gap round the belt in each clamp channel. Range 0.1 to 0.4 mm.", True),
 ("guide_c", "0.3 mm", "Diametral gap round the Pen Holder's tube in its guide. Range 0.2 to 0.5 mm.", True),
 ("bearing_gap", "0.3 mm", "Axial gap each side of each idler 608 between its flanges. Range 0.2 to 0.5 mm.", False),
 ("axle_clear", "0.05 mm", "Radial gap between each printed axle and its 608's bore. Range 0 to 0.15 mm.", False),
 ("spl_c", "0.05 mm", "Radial gap round the servo spline in the Lift Arm's socket. Range 0 to 0.1 mm.", False),
 ("sv_c", "0.25 mm", "Gap round the servo case in the wall's opening. Range 0.15 to 0.4 mm.", False),
 ("cb_depth", "3.3 mm", "Counterbore depth for the M3 heads over each MGN12H block. Range 3.3 to 4 mm.", False),
]:
    par(n, e, cm, favorite=f, **({"unit": ""} if n in ("pos_x", "pos_y", "pen_up") else {}))
for n, e, cm in [
 ("dd", "297 mm", "Drawing depth: A3 short side (ISO 216)."), ("w0", "420 mm", "Drawing width at which the right-hand parts are built before they are moved."),
 ("ext_s", "20 mm", "2020 extrusion (MISUMI HFS5-2020, 5 series, 6 mm slot), as extrusion-corner-bracket."),
 ("rail_w", "12 mm", "MGN12 rail width WR (HIWIN MGN12H)."), ("rail_h", "8 mm", "MGN12 rail height HR."),
 ("blk_h", "13 mm", "MGN12H assembly height H, rail bottom to block top."), ("blk_h1", "3 mm", "MGN12H block bottom above the rail bottom, H1."),
 ("blk_w", "27 mm", "MGN12H block width W."), ("blk_l", "47.6 mm", "MGN12H block length L."), ("blk_b", "20 mm", "MGN12H hole spacing across, B."), ("blk_c", "20 mm", "MGN12H hole spacing along, C."),
 ("motor_s", "42 mm", "NEMA 17 body (Adafruit 324: 42 mm square)."), ("motor_hole_p", "31 mm", "NEMA 17 M3 hole square (Adafruit 324)."),
 ("motor_len", "34 mm", "NEMA 17 body length (assumed, as motorized-camera-slider)."), ("boss_d", "22 mm", "NEMA 17 pilot boss (assumed 22 mm, as motorized-camera-slider)."),
 ("shaft_d", "5 mm", "Motor shaft, 5 x 24 mm (Adafruit 324)."), ("shaft_l", "24 mm", "Motor shaft length (Adafruit 324)."),
 ("pulley_d", "16 mm", "GT2 20 tooth pulley outer edge (Adafruit 1251)."), ("pulley_l", "16 mm", "GT2 pulley length (Adafruit 1251)."),
 ("pulley_pd", "12.732 mm", "GT2 20 tooth pitch diameter: 20 x 2 mm / pi."), ("teeth_up", "11.25 mm", "Pulley's tooth band centre from its hub end (assumed, as motorized-camera-slider)."),
 ("belt_w", "6 mm", "GT2 belt width."), ("belt_t", "1.38 mm", "GT2 belt thickness (naylamp GT2 sheet, as gt2-belt-pulley-tensioner)."),
 ("brg_od", "22 mm", "608 outer diameter (hardware/INVENTORY.md)."), ("brg_id", "8 mm", "608 bore."), ("brg_w", "7 mm", "608 width."),
 ("ins_hole", "4.0 mm", "M3 x 5.7 insert hole (hardware/INVENTORY.md)."), ("ins_len", "5.7 mm", "M3 insert length."),
 ("clear_d", "3.4 mm", "M3 clearance, normal (ISO 273)."), ("head_d", "5.5 mm", "M3 socket head diameter (ISO 4762)."), ("head_h", "3 mm", "M3 socket head height (ISO 4762)."),
 ("carr_l", "60 mm", "Carriage length along its rail (motorized-camera-slider)."), ("carr_t", "8 mm", "Carriage plate thickness (motorized-camera-slider)."),
 ("carr_hw", "20 mm", "Carriage half width (motorized-camera-slider)."), ("clamp_l", "30 mm", "Belt clamp length (motorized-camera-slider)."),
 ("plate_t", "4 mm", "Motor and idler plate thickness (motorized-camera-slider)."), ("leg_l", "30 mm", "Mount length under its extrusion (motorized-camera-slider)."),
 ("foot_t", "4 mm", "Foot wall thickness (motorized-camera-slider)."), ("motor_gap", "3 mm", "Y motor body to its extrusion's end (motorized-camera-slider)."),
 ("idler_gap", "3 mm", "Idler pedestal to its extrusion's end (motorized-camera-slider)."), ("cap_t", "3 mm", "Idler cap thickness (motorized-camera-slider)."),
 ("xmg", "8 mm", "X motor body to the X extrusion's end: the Pen Carriage at pos_x 0 stays 3.8 mm clear of the X motor."),
 ("tw", "3 mm", "X Motor Mount wall thickness."), ("fl_t", "4 mm", "X Motor Mount and X Idler Mount base thickness."),
 ("pen_v", "55 mm", "Pen axis in front of the X extrusion's axis: clear of the X belt's outer strand by 2.6 mm at the collar."),
 ("pen_bore", "11 mm", "Pen Holder bore: a pen up to 10.6 mm across (assumed 10 mm pen)."), ("tube_od", "14 mm", "Pen Holder tube."),
 ("coll_d", "26 mm", "Pen Holder collar diameter."), ("coll_t", "8 mm", "Pen Holder collar thickness: room for a radial M3 insert."), ("tube_l", "50 mm", "Pen Holder overall height."),
 ("lift_h", "6 mm", "Pen lift."), ("gap_up", "2 mm", "Collar to the guide's underside with the pen lifted."), ("gap_dn", "2 mm", "Lift Arm pin under the collar with the pen down."),
 ("r_a", "20 mm", "Lift Arm radius, servo axis to pin axis."), ("pin_d", "5 mm", "Lift Arm pin diameter."), ("pin_off", "10.5 mm", "Pin axis from the pen axis with the arm level: under the collar, clear of the tube."),
 ("a_d", "-10 deg", "Lift Arm angle with the pen down (from level, up positive)."),
 ("hub_d", "12 mm", "Lift Arm hub diameter."), ("hub_t", "8 mm", "Lift Arm hub and bar thickness along the servo axis."), ("bar_w", "8 mm", "Lift Arm bar height."),
 ("sv_l", "40 mm", "HS-311 case length (Hitec drawing)."), ("sv_w", "20 mm", "HS-311 case width (Hitec drawing)."), ("sv_h", "36.5 mm", "HS-311 case height, base to case top (Hitec drawing)."),
 ("sv_tz", "26.5 mm", "HS-311 tab underside above the base (Hitec drawing)."), ("sv_tt", "2.5 mm", "HS-311 tab thickness (Hitec drawing)."), ("sv_horn", "12 mm", "HS-311 spline top over the tab top (Hitec drawing)."),
 ("sv_hx0", "33.9 mm", "HS-311 far tab holes to the output axis (Hitec drawing)."), ("sv_hx1", "13.9 mm", "HS-311 output axis to the near tab holes (Hitec drawing)."),
 ("sv_hy", "10.2 mm", "HS-311 tab holes across the case (Hitec drawing)."), ("spl_d", "6 mm", "HS-311 output spline, 24 teeth (Hitec spec)."),
 ("wall_t", "7 mm", "Servo wall thickness: room for the tab inserts."),
 ("ch_hw", "15 mm", "Drag chain half width at cw 20: cw/2 + 2 x 2.5 mm (cable-drag-chain)."), ("ch_rr", "8.5 mm", "Drag chain side plates' half height (cable-drag-chain)."),
 ("ch_br", "50 mm", "Drag chain bend radius (cable-drag-chain default)."), ("ch_mlen", "24 mm", "Drag chain mount: pivot to end face (cable-drag-chain)."),
 ("ch_fi", "8.8 mm", "Fixed Mount inserts either side of its centreline at cw 20 (cable-drag-chain)."), ("ch_mi", "11.5 mm", "Moving Mount inserts either side (cable-drag-chain)."),
 ("ch_out", "65 mm", "Drag chain's centreline outboard of the left Y rail: clear of the Y motor and mounts."),
 ("cb_l", "25 mm", "Corner bracket leg (extrusion-corner-bracket)."), ("cb_t", "4 mm", "Corner bracket leg thickness (extrusion-corner-bracket)."), ("gus_t", "3 mm", "Corner bracket gusset (extrusion-corner-bracket)."),
]:
    par(n, e, "Fixed constant: " + cm)
for n, e, cm in [
 ("x0", "blk_l/2 + 2 mm", "Carriage centre at the end of its travel: the block stays 2 mm inside its rail (motorized-camera-slider)."),
 ("xe", "-x0", "X extrusion's left end."), ("l_x", "Wd + 2*x0", "X extrusion and X rail length."),
 ("x_yl", "xe - xmg - motor_s/2", "Left Y rail axis, also the X motor axis."), ("x_yr", "Wd - x_yl", "Right Y rail axis."), ("x_yr0", "w0 - x_yl", "Right Y rail axis at w0."),
 ("y_r", "dd + pen_v + x0", "Rear end of the Y extrusions (their motor end)."),
 ("y_cf", "-(ext_s/2 + 10 mm)", "Front cross beam axis: its rear face 10 mm in front of the paper, 5 mm clear of the pen."),
 ("y_f", "y_cf - ext_s/2 - 5 mm - leg_l", "Front end of the Y extrusions: the idler mounts' legs 5 mm clear of the cross beam."),
 ("l_y", "y_r - y_f", "Y extrusions and Y rails length."), ("y_cr", "y_r - leg_l - 5 mm - ext_s/2", "Rear cross beam axis."),
 ("l_c", "x_yr - x_yl - ext_s", "Cross beams' length, inner face to inner face."),
 ("z_b", "-ext_s/2", "Y belt plane: the middle of each Y extrusion's side."), ("ys", "ext_s/2 + 6 mm", "Belt's inner strand from its rail axis, the one the carriage clamps."),
 ("y_p", "ys + pulley_pd/2", "Pulley axis from its rail axis."), ("x_m", "-(motor_s/2 + motor_gap)", "Y pulley and motor axis along the Y extrusion, from its rear end."),
 ("z_mf", "z_b - teeth_up - 0.5 mm - plate_t", "Y motors' front face (the plate's underside)."), ("z_pl", "z_mf + plate_t", "Y motor plate top."),
 ("z_foot", "z_mf - motor_len - 2 mm", "Feet and table: 2 mm under the Y motors."),
 ("y_i", "ys + brg_od/2", "Idler axis from its rail axis: the 608's near side on the inner strand."), ("x_i", "l_y + idler_gap + brg_od/2 + 3 mm", "Y idler axis along the Y extrusion, from its rear end."),
 ("ped_d", "brg_od + 6 mm", "Idler flange diameter."), ("z_bb", "z_b - brg_w/2", "Y idler 608 bottom."), ("z_bt", "z_b + brg_w/2", "Y idler 608 top."), ("z_cap", "z_bt + bearing_gap", "Y idler cap underside."),
 ("pil_x", "x_i + ped_d/2 + 4 mm", "Y idler cap pillars along the extrusion."), ("pil_dy", "8 mm", "Cap pillars either side of the idler axis."), ("pil_d", "ins_hole + 4 mm", "Cap pillar diameter."),
 ("mm_xn", "x_m - motor_s/2 - 1 mm - foot_t", "Motor mount's far end."), ("mm_yn", "-ext_s/2 - 2 mm", "Mount's inner edge."), ("mm_yp", "y_p + motor_s/2 + 2 mm", "Motor mount's outer edge."),
 ("im_xp", "pil_x + pil_d/2 + 2 mm", "Idler mount's far end."), ("im_yp", "y_i + ped_d/2 + 2 mm", "Idler mount's outer edge."),
 ("leg_s1", "8 mm", "First slot screw from the extrusion's end."), ("leg_s2", "leg_l - 8 mm", "Second slot screw."),
 ("clamp_y0", "ext_s/2 + 4 mm", "Belt clamp's inner face from its rail axis."),
 ("z_cl", "z_b - belt_w/2 - 2 mm", "Y belt clamp's lower end."),
 ("yb0", "pen_v", "X extrusion's axis with pos_y 0."), ("z_xb0", "blk_h + carr_t", "X extrusion's underside (on the carriages)."), ("z_xt", "z_xb0 + ext_s", "X extrusion's top face (the X rail's underside)."),
 ("zx_b", "z_xb0 + ext_s/2", "X belt plane."), ("y_xm", "yb0 - y_p", "X motor axis Y with pos_y 0."),
 ("zx_pl", "zx_b + teeth_up + 0.5 mm", "X motor plate underside: the pulley hangs, hub up, 0.5 mm under it."), ("zx_mf", "zx_pl + plate_t", "X motor face."),
 ("tx0", "x_yl - motor_s/2 - 1 mm - tw", "X Motor Mount's outer X face."), ("tx1", "x_yl + motor_s/2 + 1 mm", "X Motor Mount's inner X face, open towards the belt."),
 ("ty0", "y_xm - motor_s/2 - 1 mm - tw", "X Motor Mount's front face."), ("ty1", "y_xm + motor_s/2 + 1 mm + tw", "X Motor Mount's rear face."),
 ("fx1", "tx0 + tw + head_d/2 + 0.5 mm", "X Motor Mount base screws, outer X."), ("fx2", "tx1 - head_d/2 - 1 mm", "Base screws, inner X."),
 ("fy1", "ty0 + tw + head_d/2 + 0.5 mm", "Base screws, front Y."), ("fy2", "ty1 - tw - head_d/2 - 0.5 mm", "Base screws, rear Y."),
 ("x_xi0", "w0 + x0 + idler_gap + brg_od/2 + 3 mm", "X idler axis at w0."), ("y_xi", "yb0 - y_i", "X idler axis Y with pos_y 0."),
 ("zx_bb", "zx_b - brg_w/2", "X idler 608 bottom."), ("zx_cap", "zx_b + brg_w/2 + bearing_gap", "X idler cap underside."),
 ("xi_x0", "w0 + x0 + 1 mm", "X Idler Mount's inner X face: 1 mm off the X extrusion's end."), ("xi_x1", "x_yr0 + carr_hw", "X Idler Mount's outer X face."),
 ("xi_y0", "y_xi - ped_d/2 - 2 mm", "X Idler Mount's front face."), ("xi_y1", "y_xi + ped_d/2 + 2 mm", "X Idler Mount's rear face."),
 ("xpil", "x_xi0 + ped_d/2 + 4 mm", "X idler cap pillars X."),
 ("z_gb", "z_xt - 2 mm", "Pen guide's underside."), ("z_cd", "z_gb - gap_up - lift_h - coll_t", "Collar's underside with the pen down."),
 ("z_ax", "z_cd - gap_dn - pin_d/2 - r_a*sin(a_d)", "Servo axis height: the pin gap_dn under the collar at a_d."),
 ("a_u", "asin((z_cd + lift_h - pin_d/2 - z_ax)/r_a)", "Lift Arm angle with the pen lifted by lift_h."),
 ("a_l", "a_d + pen_up*(a_u - a_d)", "Lift Arm angle now."),
 ("lift", "max(0 mm, z_ax + r_a*sin(a_l) + pin_d/2 - z_cd)", "Pen Holder's rise now: it rests on the pen until the pin reaches the collar."),
 ("x_ax", "pin_off - r_a", "Servo axis X from the pen axis."),
 ("v_hf", "pen_v + coll_d/2 + 1.5 mm", "Lift Arm hub's face (the pin side) in front of the X extrusion's axis."),
 ("s_hb", "sv_h + 2.5 mm", "Lift Arm hub's underside above the servo base: 0.5 mm over the output boss (2 mm, scaled), as servo-parallel-jaw-gripper."),
 ("v_sb", "v_hf + s_hb + hub_t", "Servo base in front of the X extrusion's axis."),
 ("v_w0", "v_sb - sv_tz", "Servo wall's face under the tabs."), ("v_w1", "v_w0 + wall_t", "Servo wall's front face."),
 ("sock_dp", "sv_tz + sv_tt + sv_horn - s_hb", "Spline socket depth: from the hub's underside to the spline's top."),
 ("pin_l", "v_hf - pen_v + 6 mm", "Pin length: 6 mm past the pen axis."),
 ("ch_x", "x_yl - ch_out", "Drag chain centreline X."), ("z_ch", "z_foot + ch_rr + 2*ch_br", "Drag chain's upper run pivot line: the lower run lies on the table."),
 ("y_mp0", "ty1 - tw - ch_mlen", "Moving Mount pivot Y with pos_y 0."), ("y_aw", "y_mp0 + dd/2 + ch_mlen", "Chain Anchor wall's front face: Fixed Mount pivot at mid travel."),
 ("cb_x1", "cb_t + head_h + head_d/2 + 0.5 mm + (cb_l - cb_t - head_h - head_d/2 - 0.5 mm)/2", "Corner bracket hole from the outside corner (extrusion-corner-bracket, one screw)."),
]:
    par(n, e, "Derived: " + cm)

def sk(name, z): add("sketch.create", plane="XY", name=name, offset=z)
def rect(x0, x1, y0, y1): add("sketch.rectangle.two_point", p0=[x0, y0], p1=[x1, y1])
def circ(cx, cy, d): add("sketch.circle.center", center=[cx, cy], diameter=d)
def ext(name, h, body=None, op="join", target=None):
    if body: add("solid.extrude", sketch=name, distance=h, name=name, body_name=body)
    else: add("solid.extrude", sketch=name, distance=h, operation=op, targets=[target], name=name)
def box(name, x0, x1, y0, y1, z0, h, body=None, op="join", target=None):
    sk(name, z0); rect(x0, x1, y0, y1); add("sketch.finish"); ext(name, h, body, op, target)
def cyl(name, cx, cy, d, z0, h, body=None, op="join", target=None):
    sk(name, z0); circ(cx, cy, d); add("sketch.finish"); ext(name, h, body, op, target)
def hole(name, pos, d, depth, target, direction=None, **kw):
    add("solid.hole", position=pos, diameter=d, depth=depth, type=kw.pop("type", "simple"), name=name, targets=[target],
        **({"direction": direction} if direction else {}), **kw)
def mv(bodies, t, name): add("solid.move", bodies=bodies, translate=t, name=name)
import math, re
def num(e):
    """The value of an expression at the default parameters (mm and radians), for print-face points."""
    P = {}
    for k in PARAMS:
        ex = re.sub(r"(\d) ?deg", r"\1*pi/180", k["params"]["expression"]).replace(" mm", "")
        P[k["params"]["name"]] = eval(ex, {"sin": math.sin, "asin": math.asin, "max": max, "pi": math.pi}, P)
    return round(eval(re.sub(r"(\d) ?mm", r"\1", str(e)), {"sin": math.sin, "max": max}, P), 4)
def pf(body, pt): add("body.print_face", body=body, point=[num(v) for v in pt])

# ---------------- Y axes: motorized-camera-slider's motor end and idler end, in each axis's own frame ----------------
# u along the Y extrusion from its rear end (world Y = y_r - u), v across it towards its belt (outboard), z as world.
def yaxis(side, P):
    X = (lambda v: f"x_yl - ({v})") if side == "L" else (lambda v: f"x_yr0 + ({v})")
    Y = lambda u: f"y_r - ({u})"
    def b(name, u0, u1, v0, v1, z0, h, body=None, op="join", target=None): box(name, X(v0), X(v1), Y(u0), Y(u1), z0, h, body, op, target)
    def cy_(name, u, v, d, z0, h, body=None, op="join", target=None): cyl(name, X(v), Y(u), d, z0, h, body, op, target)
    def h_(name, u, v, z, d, depth, target, up=False):
        hole(name, [X(v), Y(u), z], d, depth, target, [0, 0, 1] if up else None)
    mm, im, ic = f"{P} Motor Mount", f"{P} Idler Mount", f"{P} Idler Cap"
    b(f"{P} Motor Plate", "mm_xn", "leg_l", "mm_yn", "mm_yp", "z_mf", "plate_t", body=mm)
    b(f"{P} Motor Saddle", "0 mm", "leg_l", "mm_yn", "-mm_yn", "z_pl", "-ext_s - z_pl", target=mm)
    b(f"{P} Motor Foot Rear", "mm_xn", "mm_xn + foot_t", "mm_yn", "mm_yp", "z_foot", "z_mf - z_foot", target=mm)
    b(f"{P} Motor Foot Front", "leg_l - foot_t", "leg_l", "mm_yn", "mm_yp", "z_foot", "z_mf - z_foot", target=mm)
    cy_(f"{P} Motor Boss Hole", "x_m", "y_p", "boss_d + 0.4 mm", "z_mf", "plate_t", op="cut", target=mm)
    for i, (su, sv) in enumerate([(a, b_) for a in "-+" for b_ in "-+"]):
        h_(f"{P} Motor Screw Hole {i+1}", f"x_m {su} motor_hole_p/2", f"y_p {sv} motor_hole_p/2", "z_pl", "clear_d", "plate_t", mm)
    for i, u in enumerate(("leg_s1", "leg_s2")):
        h_(f"{P} Motor Slot Screw Hole {i+1}", u, "0 mm", "z_mf", "clear_d", "-ext_s - z_mf", mm, up=True)
    b(f"{P} Idler Plate", "l_y - leg_l", "im_xp", "mm_yn", "im_yp", "z_mf", "plate_t", body=im)
    b(f"{P} Idler Saddle", "l_y - leg_l", "l_y", "mm_yn", "-mm_yn", "z_pl", "-ext_s - z_pl", target=im)
    b(f"{P} Idler Foot Inner", "l_y - leg_l", "l_y - leg_l + foot_t", "mm_yn", "im_yp", "z_foot", "z_mf - z_foot", target=im)
    b(f"{P} Idler Foot Outer", "im_xp - foot_t", "im_xp", "mm_yn", "im_yp", "z_foot", "z_mf - z_foot", target=im)
    cy_(f"{P} Idler Pedestal", "x_i", "y_i", "ped_d", "z_pl", "z_bb - bearing_gap - z_pl", target=im)
    cy_(f"{P} Inner Race Spacer", "x_i", "y_i", "brg_id + 2 mm", "z_bb - bearing_gap", "bearing_gap", target=im)
    cy_(f"{P} Idler Axle", "x_i", "y_i", "brg_id - 2*axle_clear", "z_bb", "brg_w + bearing_gap + cap_t/2", target=im)
    for s in "-+":
        cy_(f"{P} Cap Pillar {'AB'[s == '+']}", "pil_x", f"y_i {s} pil_dy", "pil_d", "z_pl", "z_cap - z_pl", target=im)
    for i, s in enumerate("-+"):
        h_(f"{P} Cap Insert Hole {i+1}", "pil_x", f"y_i {s} pil_dy", "z_cap", "ins_hole", "ins_len + 0.5 mm", im)
    for i, u in enumerate(("l_y - leg_s1", "l_y - leg_s2")):
        h_(f"{P} Idler Slot Screw Hole {i+1}", u, "0 mm", "z_mf", "clear_d", "-ext_s - z_mf", im, up=True)
    b(f"{P} Cap Plate", "x_i - ped_d/2", "pil_x + pil_d/2", "y_i - ped_d/2", "y_i + ped_d/2", "z_cap", "cap_t", body=ic)
    cy_(f"{P} Cap Spacer", "x_i", "y_i", "brg_id + 2 mm", "z_cap - bearing_gap", "bearing_gap", target=ic)
    h_(f"{P} Cap Axle Bore", "x_i", "y_i", "z_cap + cap_t", "brg_id + 0.2 mm", "cap_t + bearing_gap", ic)
    for i, s in enumerate("-+"):
        h_(f"{P} Cap Screw Hole {i+1}", "pil_x", f"y_i {s} pil_dy", "z_cap + cap_t", "clear_d", "cap_t", ic)
    pf(mm, [X("0 mm"), Y("mm_xn + 2 mm"), "z_foot"]); pf(im, [X("0 mm"), Y("l_y - leg_l + 2 mm"), "z_foot"]); pf(ic, [X("y_i"), Y("x_i + 9 mm"), "z_cap + cap_t"])
    return mm, im, ic

cur[0] = "y-left"
LMM, LIM, LIC = yaxis("L", "Left")
cur[0] = "y-right"
RMM, RIM, RIC = yaxis("R", "Right")

# ---------------- frame: four corner brackets (extrusion-corner-bracket's L standing on edge) and the Chain Anchor ----------------
cur[0] = "frame"
def bracket(name, xi, yq, sx, sy):
    """xi: Y extrusion's inner face; yq: cross beam's inner face; sx, sy: +1/-1, the directions into the frame."""
    X = lambda d: f"{xi} + {sx}*({d})"; Y = lambda d: f"{yq} + {sy}*({d})"
    pts = [[X("0 mm"), Y("0 mm")], [X("cb_l"), Y("0 mm")], [X("cb_l"), Y("cb_t")], [X("cb_t"), Y("cb_t")], [X("cb_t"), Y("cb_l")], [X("0 mm"), Y("cb_l")]]
    sk(f"{name} Profile", "-ext_s"); add("sketch.line", closed=True, points=pts); add("sketch.finish"); ext(f"{name} Profile", "ext_s", body=name)
    for g, z0 in (("Lower", "-ext_s"), ("Upper", "-gus_t")):
        sk(f"{name} Gusset {g}", z0); add("sketch.line", closed=True, points=[[X("cb_t"), Y("cb_t")], [X("cb_l"), Y("cb_t")], [X("cb_t"), Y("cb_l")]]); add("sketch.finish")
        ext(f"{name} Gusset {g}", "gus_t", target=name)
    hole(f"{name} Hole Y", [X("cb_t"), Y("cb_x1"), "-ext_s/2"], "clear_d", "cb_t", name, [-sx, 0, 0])
    hole(f"{name} Hole X", [X("cb_x1"), Y("cb_t"), "-ext_s/2"], "clear_d", "cb_t", name, [0, -sy, 0])
    pf(name, [xi, Y("8 mm"), "-ext_s/2"])
BR = [("Front Left Bracket", "x_yl + ext_s/2", "y_cf + ext_s/2", 1, 1), ("Rear Left Bracket", "x_yl + ext_s/2", "y_cr - ext_s/2", 1, -1),
      ("Front Right Bracket", "x_yr0 - ext_s/2", "y_cf + ext_s/2", -1, 1), ("Rear Right Bracket", "x_yr0 - ext_s/2", "y_cr - ext_s/2", -1, -1)]
for a in BR: bracket(*a)
CA = "Chain Anchor"
box("Anchor Arm", "ch_x - ch_hw - 2 mm", "x_yl + 8 mm", "y_aw", "y_aw + 30 mm", "-ext_s - 4 mm", "4 mm", body=CA)
box("Anchor Wall", "ch_x - ch_hw - 2 mm", "ch_x + ch_hw + 2 mm", "y_aw", "y_aw + 4 mm", "z_foot + 0.5 mm", "-ext_s - 4 mm - (z_foot + 0.5 mm)", target=CA)
for i, y in enumerate(("y_aw + 8 mm", "y_aw + 22 mm")):
    hole(f"Anchor Slot Screw Hole {i+1}", ["x_yl", y, "-ext_s - 4 mm"], "clear_d", "4 mm", CA, [0, 0, 1])
for i, s in enumerate("-+"):
    hole(f"Anchor Chain Hole {i+1}", [f"ch_x {s} ch_fi", "y_aw", "z_foot + ch_rr"], "clear_d", "4 mm", CA, [0, 1, 0])
pf(CA, ["x_yl - 30 mm", "y_aw + 15 mm", "-ext_s"])

# ---------------- gantry, left: Left Carriage (on the left Y block) and the X Motor Mount ----------------
cur[0] = "gantry-left"
LC = "Left Carriage"
box("Left Carriage Plate", "x_yl - carr_hw", "x_yl + carr_hw", "yb0 - carr_l/2", "yb0 + carr_l/2", "blk_h", "carr_t", body=LC)
box("Left Tower Base", "tx0", "tx1", "ty0", "ty1", "blk_h", "carr_t", target=LC)
box("Left Beam Support", "x_yl + carr_hw", "xe + leg_l", "yb0 - 16 mm", "yb0 + 16 mm", "blk_h", "carr_t", target=LC)
box("Left Belt Clamp", "x_yl - carr_hw", "x_yl - clamp_y0", "yb0 - clamp_l/2", "yb0 + clamp_l/2", "z_cl", "blk_h - z_cl", target=LC)
box("Left Belt Channel", "x_yl - ys - belt_t/2 - belt_clear", "x_yl - ys + belt_t/2 + belt_clear", "yb0 - clamp_l/2 - 1 mm", "yb0 + clamp_l/2 + 1 mm",
    "z_b - belt_w/2 - belt_clear", "belt_w + 2*belt_clear", op="cut", target=LC)
CB = dict(type="counterbore", cb_diameter="head_d + 0.6 mm", cb_depth="cb_depth")
for i, (sx, sy) in enumerate([(a, b_) for a in "-+" for b_ in "-+"]):
    hole(f"Left Block Screw Hole {i+1}", [f"x_yl {sx} blk_b/2", f"yb0 {sy} blk_c/2", "blk_h + carr_t"], "clear_d", "carr_t", LC, **CB)
for i, x in enumerate(("xe + 8 mm", "xe + 22 mm")):
    hole(f"Left Beam Screw Hole {i+1}", [x, "yb0", "blk_h"], "clear_d", "carr_t", LC, [0, 0, 1], type="counterbore", cb_diameter="head_d + 0.6 mm", cb_depth="3 mm")
for i, (x, y) in enumerate([(a, b_) for a in ("fx1", "fx2") for b_ in ("fy1", "fy2")]):
    hole(f"Left Tower Insert Hole {i+1}", [x, y, "blk_h + carr_t"], "ins_hole", "ins_len + 0.8 mm", LC)
pf(LC, ["x_yl", "yb0", "blk_h + carr_t"])
XM = "X Motor Mount"
box("X Motor Base", "tx0", "tx1", "ty0", "ty1", "z_xb0", "fl_t", body=XM)
box("X Motor Outer Wall", "tx0", "tx0 + tw", "ty0", "ty1", "z_xb0 + fl_t", "zx_pl - z_xb0 - fl_t", target=XM)
box("X Motor Front Wall", "tx0 + tw", "tx1", "ty0", "ty0 + tw", "z_xb0 + fl_t", "zx_pl - z_xb0 - fl_t", target=XM)
box("X Motor Rear Wall", "tx0 + tw", "tx1", "ty1 - tw", "ty1", "z_xb0 + fl_t", "zx_pl - z_xb0 - fl_t", target=XM)
box("X Motor Plate", "tx0", "tx1", "ty0", "ty1", "zx_pl", "plate_t", body=None, target=XM)
box("Chain Wall", "ch_x - ch_hw - 2 mm", "tx0", "ty1 - tw", "ty1", "z_ch - ch_rr", "2*ch_rr", target=XM)
cyl("X Motor Boss Hole", "x_yl", "y_xm", "boss_d + 0.4 mm", "zx_pl", "plate_t", op="cut", target=XM)
for i, (sx, sy) in enumerate([(a, b_) for a in "-+" for b_ in "-+"]):
    hole(f"X Motor Screw Hole {i+1}", [f"x_yl {sx} motor_hole_p/2", f"y_xm {sy} motor_hole_p/2", "zx_mf"], "clear_d", "plate_t", XM)
hole("X Motor Shaft Hole", ["x_yl", "y_xm", "z_xb0 + fl_t"], "8 mm", "fl_t", XM)
for i, (x, y) in enumerate([(a, b_) for a in ("fx1", "fx2") for b_ in ("fy1", "fy2")]):
    hole(f"X Motor Base Screw Hole {i+1}", [x, y, "z_xb0 + fl_t"], "clear_d", "fl_t", XM)
for i, s in enumerate("-+"):
    hole(f"Chain Wall Hole {i+1}", [f"ch_x {s} ch_mi", "ty1 - tw", "z_ch"], "clear_d", "tw", XM, [0, 1, 0])
pf(XM, ["x_yl", "ty1", "z_xb0 + fl_t + 5 mm"])

# ---------------- gantry, right: Right Carriage, X Idler Mount and X Idler Cap (built at w0) ----------------
cur[0] = "gantry-right"
RC = "Right Carriage"
box("Right Carriage Plate", "x_yr0 - carr_hw", "x_yr0 + carr_hw", "yb0 - carr_l/2", "yb0 + carr_l/2", "blk_h", "carr_t", body=RC)
box("Right Idler Base", "xi_x0", "xi_x1", "xi_y0", "xi_y1", "blk_h", "carr_t", target=RC)
box("Right Beam Support", "w0 - xe - leg_l", "x_yr0 - carr_hw", "yb0 - 16 mm", "yb0 + 16 mm", "blk_h", "carr_t", target=RC)
box("Right Belt Clamp", "x_yr0 + clamp_y0", "x_yr0 + carr_hw", "yb0 - clamp_l/2", "yb0 + clamp_l/2", "z_cl", "blk_h - z_cl", target=RC)
box("Right Belt Channel", "x_yr0 + ys - belt_t/2 - belt_clear", "x_yr0 + ys + belt_t/2 + belt_clear", "yb0 - clamp_l/2 - 1 mm", "yb0 + clamp_l/2 + 1 mm",
    "z_b - belt_w/2 - belt_clear", "belt_w + 2*belt_clear", op="cut", target=RC)
for i, (sx, sy) in enumerate([(a, b_) for a in "-+" for b_ in "-+"]):
    hole(f"Right Block Screw Hole {i+1}", [f"x_yr0 {sx} blk_b/2", f"yb0 {sy} blk_c/2", "blk_h + carr_t"], "clear_d", "carr_t", RC, **CB)
for i, x in enumerate(("w0 - xe - 8 mm", "w0 - xe - 22 mm")):
    hole(f"Right Beam Screw Hole {i+1}", [x, "yb0", "blk_h"], "clear_d", "carr_t", RC, [0, 0, 1], type="counterbore", cb_diameter="head_d + 0.6 mm", cb_depth="3 mm")
for i, s in enumerate("-+"):
    hole(f"Right Idler Insert Hole {i+1}", ["xi_x1 - 4 mm", f"y_xi {s} 12 mm", "blk_h + carr_t"], "ins_hole", "ins_len + 0.8 mm", RC)
pf(RC, ["x_yr0", "yb0", "blk_h + carr_t"])
XI, XC = "X Idler Mount", "X Idler Cap"
box("X Idler Base", "xi_x0", "xi_x1", "xi_y0", "xi_y1", "z_xb0", "fl_t", body=XI)
cyl("X Idler Pedestal", "x_xi0", "y_xi", "ped_d", "z_xb0 + fl_t", "zx_bb - bearing_gap - z_xb0 - fl_t", target=XI)
cyl("X Inner Race Spacer", "x_xi0", "y_xi", "brg_id + 2 mm", "zx_bb - bearing_gap", "bearing_gap", target=XI)
cyl("X Idler Axle", "x_xi0", "y_xi", "brg_id - 2*axle_clear", "zx_bb", "brg_w + bearing_gap + cap_t/2", target=XI)
for s in "-+":
    cyl(f"X Cap Pillar {'AB'[s == '+']}", "xpil", f"y_xi {s} pil_dy", "pil_d", "z_xb0 + fl_t", "zx_cap - z_xb0 - fl_t", target=XI)
for i, s in enumerate("-+"):
    hole(f"X Cap Insert Hole {i+1}", ["xpil", f"y_xi {s} pil_dy", "zx_cap"], "ins_hole", "ins_len + 0.5 mm", XI)
    hole(f"X Idler Base Screw Hole {i+1}", ["xi_x1 - 4 mm", f"y_xi {s} 12 mm", "z_xb0 + fl_t"], "clear_d", "fl_t", XI)
pf(XI, ["x_xi0", "y_xi", "z_xb0"])
box("X Cap Plate", "x_xi0 - ped_d/2", "xpil + pil_d/2", "y_xi - ped_d/2", "y_xi + ped_d/2", "zx_cap", "cap_t", body=XC)
cyl("X Cap Spacer", "x_xi0", "y_xi", "brg_id + 2 mm", "zx_cap - bearing_gap", "bearing_gap", target=XC)
hole("X Cap Axle Bore", ["x_xi0", "y_xi", "zx_cap + cap_t"], "brg_id + 0.2 mm", "cap_t + bearing_gap", XC)
for i, s in enumerate("-+"):
    hole(f"X Cap Screw Hole {i+1}", ["xpil", f"y_xi {s} pil_dy", "zx_cap + cap_t"], "clear_d", "cap_t", XC)
pf(XC, ["x_xi0", "y_xi + 8 mm", "zx_cap + cap_t"])

# ---------------- pen head: Pen Carriage, Pen Holder, Lift Arm (built at pos_x = pos_y = 0) ----------------
cur[0] = "pen-head"
PC = "Pen Carriage"
zp0, zp1 = "z_xt + blk_h", "z_xt + blk_h + carr_t"
box("Pen Carriage Plate", "-carr_l/2", "carr_l/2", "yb0 - v_w1", "yb0 + carr_hw", zp0, "carr_t", body=PC)
box("X Belt Clamp", "-clamp_l/2", "clamp_l/2", "yb0 - carr_hw", "yb0 - clamp_y0", "zx_b - belt_w/2 - 2 mm", f"{zp0} - (zx_b - belt_w/2 - 2 mm)", target=PC)
box("X Belt Channel", "-clamp_l/2 - 1 mm", "clamp_l/2 + 1 mm", "yb0 - ys - belt_t/2 - belt_clear", "yb0 - ys + belt_t/2 + belt_clear",
    "zx_b - belt_w/2 - belt_clear", "belt_w + 2*belt_clear", op="cut", target=PC)
for i, (sx, sy) in enumerate([(a, b_) for a in "-+" for b_ in "-+"]):
    hole(f"X Block Screw Hole {i+1}", [f"{sx}blk_c/2" if sx == "-" else "blk_c/2", f"yb0 {sy} blk_b/2", zp1], "clear_d", "carr_t", PC, **CB)
box("Pen Guide", "-(tube_od/2 + 4 mm)", "tube_od/2 + 4 mm", "-(tube_od/2 + 4 mm)", "tube_od/2 + 4 mm", "z_gb", f"{zp0} - z_gb", target=PC)
for s, (x0, x1) in (("Left", ("-carr_l/2", "-carr_l/2 + 4 mm")), ("Right", ("carr_l/2 - 4 mm", "carr_l/2"))):
    box(f"Servo Rib {s}", x0, x1, "yb0 - v_w0", "yb0 - carr_hw", "z_gb", f"{zp0} - z_gb", target=PC)
box("Servo Wall", "-carr_l/2", "carr_l/2", "yb0 - v_w1", "yb0 - v_w0", "z_ax - sv_w/2 - 4 mm", f"{zp0} - (z_ax - sv_w/2 - 4 mm)", target=PC)
box("Servo Opening", "x_ax - (sv_hx1 - (sv_hx0 + sv_hx1 - sv_l)/2) - sv_c", "x_ax + sv_hx0 - (sv_hx0 + sv_hx1 - sv_l)/2 + sv_c", "yb0 - v_w1", "yb0 - v_w0",
    "z_ax - sv_w/2 - sv_c", "sv_w + 2*sv_c", op="cut", target=PC)
hole("Guide Bore", ["0 mm", "0 mm", zp1], "tube_od + guide_c", f"{zp1} - z_gb", PC)
for i, (x, sz) in enumerate([(a, b_) for a in ("x_ax - sv_hx1", "x_ax + sv_hx0") for b_ in "-+"]):
    hole(f"Servo Tab Insert Hole {i+1}", [x, "yb0 - v_w0", f"z_ax {sz} sv_hy/2"], "ins_hole", "ins_len + 0.8 mm", PC, [0, -1, 0])
pf(PC, ["0 mm", "yb0 - 5 mm", zp1])
mv([PC], ["pos_x*Wd", "pos_y*dd", "0 mm"], "Pen Carriage to its place")
PH = "Pen Holder"
cyl("Collar", "0 mm", "0 mm", "coll_d", "0 mm", "coll_t", body=PH)
cyl("Tube", "0 mm", "0 mm", "tube_od", "coll_t", "tube_l - coll_t", target=PH)
hole("Pen Bore", ["0 mm", "0 mm", "tube_l"], "pen_bore", "tube_l", PH)
hole("Pen Clamp Insert Hole", ["-coll_d/2", "0 mm", "coll_t/2"], "ins_hole", "(coll_d - pen_bore)/2 + 1 mm", PH, [1, 0, 0])
pf(PH, ["coll_d/2 - 3 mm", "0 mm", "0 mm"])
mv([PH], ["pos_x*Wd", "pos_y*dd", "z_cd + lift"], "Pen Holder to its place")
LA = "Lift Arm"
add("solid.cylinder", base=["0 mm", "-hub_t", "0 mm"], axis=[0, 1, 0], diameter="hub_d", height="hub_t", name="Arm Hub", body_name=LA)
box("Arm Bar", "0 mm", "r_a + pin_d/2", "-hub_t", "0 mm", "-bar_w/2", "bar_w", target=LA)
add("solid.cylinder", base=["r_a", "0 mm", "0 mm"], axis=[0, 1, 0], diameter="pin_d", height="pin_l", operation="join", targets=[LA], name="Arm Pin")
hole("Spline Socket", ["0 mm", "-hub_t", "0 mm"], "spl_d + 2*spl_c", "sock_dp", LA, [0, 1, 0])
hole("Horn Screw Hole", ["0 mm", "0 mm", "0 mm"], "clear_d", "hub_t - sock_dp", LA, [0, -1, 0], type="counterbore", cb_diameter="head_d + 0.5 mm", cb_depth="head_h")
pf(LA, ["r_a/2", "-hub_t", "0 mm"])
add("solid.move", bodies=[LA], origin=["0 mm", "0 mm", "0 mm"], axis=[0, -1, 0], angle="a_l", name="Lift Arm to its angle")
mv([LA], ["x_ax + pos_x*Wd", "yb0 - v_hf + pos_y*dd", "z_ax"], "Lift Arm to its place")
cur[0] = None

# ---------------- moves that follow Wd and pos_y ----------------
RIGHT = [RMM, RIM, RIC, "Front Right Bracket", "Rear Right Bracket"]
mv(RIGHT, ["Wd - w0", "0 mm", "0 mm"], "Right side to Wd")
mv([LC, XM], ["0 mm", "pos_y*dd", "0 mm"], "Left gantry to pos_y")
mv([RC, XI, XC], ["Wd - w0", "pos_y*dd", "0 mm"], "Right gantry to Wd and pos_y")
add("inspect.interference")

if __name__ == "__main__":
    json.dump({"commands": c}, open(os.path.join(here, "build.json"), "w"), indent=1)
    x = [k for k in c if k["command"] not in ("inspect.interference",)]
    def X(bodies, t): x.append({"command": "solid.move", "params": {"bodies": bodies, "translate": t, "name": "Explode " + bodies[0]}})
    # for the picture only: the extrusions and rails drawn in (bought parts, not bodies of this entry), the parts lifted off them
    def ctx(nm, x0_, x1_, y0_, y1_, z0_, h_):
        x.extend([{"command": "sketch.create", "params": {"plane": "XY", "name": nm, "offset": z0_}},
                  {"command": "sketch.rectangle.two_point", "params": {"p0": [x0_, y0_], "p1": [x1_, y1_]}},
                  {"command": "sketch.finish", "params": {}},
                  {"command": "solid.extrude", "params": {"sketch": nm, "distance": h_, "name": nm, "body_name": nm}}])
    YB = "(yb0 + pos_y*dd)"
    for s_, xr in (("L", "x_yl"), ("R", "x_yr")):
        ctx(f"Context Y Extrusion {s_}", f"{xr} - ext_s/2", f"{xr} + ext_s/2", "y_f", "y_r", "-ext_s", "ext_s")
        ctx(f"Context Y Rail {s_}", f"{xr} - rail_w/2", f"{xr} + rail_w/2", "y_f", "y_r", "0 mm", "rail_h")
    ctx("Context Cross Front", "x_yl + ext_s/2", "x_yr - ext_s/2", "y_cf - ext_s/2", "y_cf + ext_s/2", "-ext_s", "ext_s")
    ctx("Context Cross Rear", "x_yl + ext_s/2", "x_yr - ext_s/2", "y_cr - ext_s/2", "y_cr + ext_s/2", "-ext_s", "ext_s")
    ctx("Context X Extrusion", "xe", "xe + l_x", f"{YB} - ext_s/2", f"{YB} + ext_s/2", "z_xb0 + 50 mm", "ext_s")
    ctx("Context X Rail", "xe", "xe + l_x", f"{YB} - rail_w/2", f"{YB} + rail_w/2", "z_xt + 50 mm", "rail_h")
    X([LMM, RMM, LIM, RIM], [0, 0, -40]); X([LIC, RIC], [0, 0, 25])
    X([LC, RC], [0, 0, 25]); X([XM, XI], [0, 0, 110]); X([XC], [0, 0, 135])
    X([PC], [0, 0, 120]); X([PH], [0, 0, 190]); X([LA], [0, -40, 120])
    X(["Front Left Bracket", "Front Right Bracket", "Rear Left Bracket", "Rear Right Bracket"], [0, 0, 30]); X([CA], [0, 0, -30])
    json.dump({"commands": x}, open(os.path.join(here, "exploded-build.json"), "w"), indent=1)
    os.makedirs(os.path.join(here, "subassemblies"), exist_ok=True)
    for n, cmds in SUB.items():
        json.dump({"commands": PARAMS + cmds}, open(os.path.join(here, "subassemblies", f"{n}.build.json"), "w"), indent=1)
