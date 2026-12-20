"""Writes build.json, exploded-build.json and the subassembly scripts for modular-parts-sorting-conveyor. Edit this, not those.

A small flat-belt sorting conveyor that grows by bolt-on bed sections:
- Drive Module: two side plates with 608 seats, a base, and a NEMA 17 standing off on the right through a 5 to 8 mm
  flexible coupler to an 8 mm shaft; the crowned Drive Roller is set-screwed to the shaft;
- n_s Bed Sections, all the same part: a 4 mm bed the belt slides on between two 8 mm walls that stand on the table
  and rise 6 mm above the bed as fences; lugs at each section's upstream end screw into inserts at the downstream end
  of the section (or Drive Module) before it;
- Exit Module: a 90 mm deck whose right fence stays and whose left side is flush with the deck, so a part pushed left
  falls off into the Side Chute; slots in both walls for the Idler Roller's fixed 8 mm shaft, pushed downstream by one
  M3 x 16 per side to tension and track the belt; the End Chute catches parts that ride off the end;
- Diverter: a Paddle on an HS-311 servo hanging from the Servo Bracket over the deck; parked along the right edge, it
  swings up to 45 degrees across the belt and steers parts off the left edge;
- Sensor Gate: an arch that clamps over the two fences anywhere along the bed sections with two set screws and holds an
  IR break-beam pair facing across the belt.

n_s and g_pos are the test: adding a section moves the Exit Module, Idler Roller, Diverter, chutes and their belt and
lengthens the belt by two section lengths; g_pos slides the Sensor Gate along the bed. The Drive Module and Drive
Roller never change.

World: X along the belt in the direction of travel, X = 0 at the first section's upstream end; Y across, +Y to the
right looking downstream; Z up, Z = 0 at the bed's top face (the belt's underside); the table is at z_t.
Parts that move with n_s, g_pos, tens or swing are built at n_s = 3, g_pos = 0.5, tens = 0.5, swing = 0, given their
print faces there, then moved.
"""
import json, os

here = os.path.dirname(os.path.abspath(__file__))
c = []
SUB = {"drive": [], "bed": [], "exit": [], "diverter": [], "gate": []}
cur = [None]
PARAMS = []
def add(cmd, **p):
    k = {"command": cmd, "params": p}; c.append(k)
    if cmd == "parameters.add": PARAMS.append(k)
    elif cur[0]: SUB[cur[0]].append(k)
def par(n, e, cm, **kw): add("parameters.add", name=n, expression=e, comment=cm, **kw)
UL = ("n_s", "g_pos", "tens", "swing")
for n, e, cm, f in [
 ("n_s", "3", "Bed sections. Range 2 to 6.", True),
 ("g_pos", "0.5", "Sensor Gate along the bed sections: 0 at the upstream end, 1 at the downstream end. Range 0 to 1.", True),
 ("swing", "0", "Diverter swing: 0 parked along the right edge, 1 at sw_max across the belt. Range 0 to 1.", True),
 ("tens", "0.5", "Idler shaft in its slot: 0 fully upstream, 1 fully downstream (belt tension). Range 0 to 1.", True),
 ("brg_c", "0.1 mm", "Diametral gap round each 608 in its seat. Range 0 to 0.2 mm.", False),
 ("sl_c", "0.2 mm", "Gap round the idler shaft in its slots. Range 0.1 to 0.4 mm.", False),
 ("gate_c", "0.3 mm", "Gap between the Sensor Gate's cheeks and a fence. Range 0.2 to 0.5 mm.", False),
 ("spl_c", "0.05 mm", "Radial gap round the servo spline in the Paddle. Range 0 to 0.1 mm.", False),
 ("sv_c", "0.25 mm", "Gap round the servo case in the bracket. Range 0.15 to 0.4 mm.", False),
]:
    par(n, e, cm, favorite=f, **({"unit": ""} if n in UL else {}))
for n, e, cm in [
 ("ls", "150 mm", "Bed section length."), ("bw", "60 mm", "Belt width (assumed flat PVC belt)."), ("bt", "1.5 mm", "Belt thickness (assumed)."),
 ("rd", "30 mm", "Roller diameter at the crown."), ("crown", "0.5 mm", "Roller crown: radius drop from the middle to each end."), ("rl", "64 mm", "Roller length: 2 mm past each belt edge."),
 ("w_in", "33 mm", "Walls' inner faces from the belt's centreline: 3 mm past each belt edge."), ("wt", "8 mm", "Wall thickness: room for an insert."),
 ("f_h", "6 mm", "Fence top over the bed."), ("bed_t", "4 mm", "Bed thickness."), ("z_t", "-40 mm", "Table under the bed's top face."),
 ("lug_l", "12 mm", "Lug length each side of a joint."), ("lug_t", "4 mm", "Lug thickness."),
 ("brg_od", "22 mm", "608 outer diameter (hardware/INVENTORY.md)."), ("brg_w", "7 mm", "608 width."), ("sh_d", "8 mm", "8 mm shaft (hardware/INVENTORY.md)."),
 ("cp_d", "18 mm", "5 to 8 mm coupler: Adafruit 1176, 18 mm across, 25 mm long (hardware/INVENTORY.md)."), ("cp_l", "25 mm", "Coupler length."),
 ("motor_s", "42 mm", "NEMA 17 (Adafruit 324: 42 mm square)."), ("motor_hole_p", "31 mm", "NEMA 17 M3 square."), ("boss_d", "22 mm", "NEMA 17 boss (assumed, as motorized-camera-slider)."),
 ("motor_len", "34 mm", "NEMA 17 body length (assumed)."), ("shaft_l", "24 mm", "NEMA 17 shaft length (Adafruit 324)."),
 ("x_d", "-30 mm", "Drive Roller's axis: 15 mm of gap to the first section."), ("d_x0", "-50 mm", "Drive Module's upstream face."),
 ("l_d", "90 mm", "Exit deck length."), ("i_off", "25 mm", "Idler slot's middle past the deck's end."), ("i_tr", "4 mm", "Idler shaft travel each side of the slot's middle."),
 ("pe", "15 mm", "Diverter pivot past the Exit Module's upstream end."), ("y_pv", "24 mm", "Diverter pivot right of the centreline."), ("l_p", "70 mm", "Paddle length."),
 ("sw_max", "45 deg", "Diverter's full swing: the tip stays 4.5 mm inside the belt's left edge."), ("p_t", "3 mm", "Paddle blade thickness."), ("p_z0", "3 mm", "Paddle blade's underside: 1.5 mm over the belt."),
 ("hub_d", "12 mm", "Paddle hub diameter."), ("hub_t", "8 mm", "Paddle hub height."),
 ("sv_l", "40 mm", "HS-311 case length (Hitec drawing)."), ("sv_w", "20 mm", "HS-311 case width."), ("sv_h", "36.5 mm", "HS-311 case height, base to case top."),
 ("sv_tz", "26.5 mm", "HS-311 tab underside above the base."), ("sv_tt", "2.5 mm", "HS-311 tab thickness."), ("sv_horn", "12 mm", "HS-311 spline top over the tab top."),
 ("sv_hx0", "33.9 mm", "HS-311 far tab holes to the output axis."), ("sv_hx1", "13.9 mm", "HS-311 output axis to the near tab holes."), ("sv_hy", "10.2 mm", "HS-311 tab holes across."),
 ("spl_d", "6 mm", "HS-311 spline (Hitec spec)."), ("sb_t", "7 mm", "Servo plate thickness: room for the tab inserts."),
 ("bb_l", "20 mm", "IR break-beam housing length (Adafruit 2167: 20 x 10 x 8 mm)."), ("bb_h", "10 mm", "Break-beam housing height."), ("bb_w", "8 mm", "Break-beam housing depth."),
 ("g_w", "20 mm", "Sensor Gate's width along the belt."), ("g_h", "40 mm", "Sensor Gate's bridge underside over the bed: 38 mm over the belt, more than the 32.5 mm that pass under the Servo Bracket."),
 ("ch_s", "35 mm", "Chute drop over its 80 mm run."), ("ch_t", "3 mm", "Chute floor and walls."), ("ch_wh", "20 mm", "Chute walls over the floor."),
 ("ins_hole", "4.0 mm", "M3 x 5.7 insert hole (hardware/INVENTORY.md)."), ("ins_len", "5.7 mm", "M3 insert length."),
 ("clear_d", "3.4 mm", "M3 clearance, normal (ISO 273)."), ("head_d", "5.5 mm", "M3 socket head diameter (ISO 4762)."), ("head_h", "3 mm", "M3 socket head height (ISO 4762)."),
]:
    par(n, e, "Fixed constant: " + cm)
for n, e, cm in [
 ("w_o", "w_in + wt", "Walls' outer faces."), ("z_r", "-rd/2", "Rollers' axis height: the crown at the bed's top."),
 ("x_e", "n_s*ls", "Exit Module's upstream end."), ("x_e0", "3*ls", "Exit Module's upstream end at n_s 3, where it is built."),
 ("x_i0", "x_e0 + l_d + i_off", "Idler slot's middle at n_s 3."), ("x_i", "x_e + l_d + i_off + (2*tens - 1)*i_tr", "Idler Roller's axis now."),
 ("x_w1", "x_e0 + l_d + i_off + 2*i_tr + sh_d/2 + 5 mm", "Exit Module walls' downstream end at n_s 3."),
 ("x_g", "lug_l + 10 mm + g_pos*(n_s*ls - 2*lug_l - 20 mm)", "Sensor Gate's middle: clear of the joints' lugs at each end of the bed."),
 ("x_g0", "lug_l + 10 mm + 0.5*(3*ls - 2*lug_l - 20 mm)", "Sensor Gate's middle at n_s 3, g_pos 0.5."),
 ("x_pv0", "x_e0 + pe", "Diverter pivot X at n_s 3."), ("s_hb", "sv_h + 2.5 mm", "Paddle hub's top below the servo base: 0.5 mm under the output boss (2 mm, scaled), as servo-parallel-jaw-gripper."),
 ("z_hb", "p_z0 + 28 mm - hub_t", "Paddle hub's underside."), ("z_sb", "z_hb + hub_t + s_hb", "Servo base (top, the servo hangs output down)."),
 ("z_tab", "z_sb - sv_tz - sv_tt", "Servo tabs' output-side face: the bracket plate's top."),
 ("sock_dp", "sv_tz + sv_tt + sv_horn - s_hb", "Spline socket depth."),
 ("y_m", "w_o + 1 mm + cp_l + shaft_l - cp_l/2", "Drive motor's face: the motor shaft in the coupler's far half."),
 ("belt_l", "2*(x_i - x_d) + pi*(rd + bt)", "Belt loop length on its mid-thickness line."),
]:
    par(n, e, "Derived: " + cm)

def sk(name, z, plane="XY"): add("sketch.create", plane=plane, name=name, offset=z)
def ext(name, h, body=None, op="join", target=None):
    if body: add("solid.extrude", sketch=name, distance=h, name=name, body_name=body)
    else: add("solid.extrude", sketch=name, distance=h, operation=op, targets=[target], name=name)
def box(name, x0, x1, y0, y1, z0, h, body=None, op="join", target=None):
    sk(name, z0); add("sketch.rectangle.two_point", p0=[x0, y0], p1=[x1, y1]); add("sketch.finish"); ext(name, h, body, op, target)
def poly(name, plane, off, pts, h, body=None, op="join", target=None):
    sk(name, off, plane); add("sketch.line", closed=True, points=pts); add("sketch.finish"); ext(name, h, body, op, target)
def hole(name, pos, d, depth, target, direction=None, **kw):
    add("solid.hole", position=pos, diameter=d, depth=depth, type=kw.pop("type", "simple"), name=name, targets=[target],
        **({"direction": direction} if direction else {}), **kw)
def cyl(name, base, axis, d, h, body=None, op="join", target=None):
    add("solid.cylinder", base=base, axis=axis, diameter=d, height=h, name=name, **({"body_name": body} if body else {"operation": op, "targets": [target]}))
def mv(bodies, t, name): add("solid.move", bodies=bodies, translate=t, name=name)
import math, re
def num(e):
    P = {}
    for k in PARAMS:
        ex = re.sub(r"(\d) ?deg", r"\1*pi/180", k["params"]["expression"]).replace(" mm", "")
        P[k["params"]["name"]] = eval(ex, {"pi": math.pi}, P)
    return round(eval(str(e).replace(" mm", ""), {"pi": math.pi}, P), 4)
def pf(body, pt): add("body.print_face", body=body, point=[num(v) for v in pt])
SIDES = (("Right", 1), ("Left", -1))
Yo = lambda s, a: f"{s}*({a})"   # mirror a Y expression to a side

def lugs(body, x0):
    """Lugs at an upstream end x0, both sides, overlapping the part before by lug_l; holes into its inserts."""
    for nm, s in SIDES:
        box(f"{body} Lug {nm}", f"{x0} - lug_l", f"{x0} + lug_l", Yo(s, "w_o"), Yo(s, "w_o + lug_t"), "-18 mm", "16 mm", target=body)
        for j, z in enumerate(("-13 mm", "-7 mm")):
            hole(f"{body} Lug Hole {nm} {j+1}", [f"{x0} - lug_l/2", Yo(s, "w_o + lug_t"), z], "clear_d", "lug_t", body, [0, -s, 0])
def inserts(body, x1):
    """Insert holes in both walls' outer faces near a downstream end x1, for the next part's lugs."""
    for nm, s in SIDES:
        for j, z in enumerate(("-13 mm", "-7 mm")):
            hole(f"{body} Joint Insert {nm} {j+1}", [f"{x1} - lug_l/2", Yo(s, "w_o"), z], "ins_hole", "ins_len + 0.8 mm", body, [0, -s, 0])

# ---------------- Drive Module and Drive Roller ----------------
cur[0] = "drive"
DM = "Drive Module"
box("Drive Base", "d_x0", "0 mm", "-w_o", "w_o", "z_t", "4 mm", body=DM)
for nm, s in SIDES:
    box(f"Drive Plate {nm}", "d_x0", "0 mm", Yo(s, "w_in"), Yo(s, "w_o"), "z_t + 4 mm", "f_h - z_t - 4 mm", target=DM)
    cyl(f"Drive Bearing Seat {nm}", ["x_d", Yo(s, "w_o"), "z_r"], [0, -s, 0], "brg_od + brg_c", "brg_w", op="cut", target=DM)
    cyl(f"Drive Shaft Hole {nm}", ["x_d", Yo(s, "w_in"), "z_r"], [0, s, 0], "12 mm", "wt - brg_w", op="cut", target=DM)
box("Motor Bottom Wall", "x_d - motor_s/2", "x_d + motor_s/2", "w_o", "y_m", "z_t", "4 mm", target=DM)
box("Motor Plate", "x_d - motor_s/2", "x_d + motor_s/2", "y_m - 4 mm", "y_m", "z_t", "f_h + 4 mm - z_t", target=DM)
box("Motor Top Wall", "x_d - motor_s/2", "x_d + motor_s/2", "w_in", "y_m", "f_h", "4 mm", target=DM)
cyl("Motor Boss Hole", ["x_d", "y_m - 4 mm", "z_r"], [0, 1, 0], "boss_d + 0.4 mm", "4 mm", op="cut", target=DM)
for i, (sx, sz) in enumerate([(a, b) for a in "-+" for b in "-+"]):
    hole(f"Motor Screw Hole {i+1}", [f"x_d {sx} motor_hole_p/2", "y_m", f"z_r {sz} motor_hole_p/2"], "clear_d", "4 mm", DM, [0, -1, 0])
inserts(DM, "0 mm")
pf(DM, ["d_x0 + 10 mm", "0 mm", "z_t"])
DR = "Drive Roller"
def roller(name, x, seats):
    add("solid.cone", base=[x, "-rl/2", "z_r"], axis=[0, 1, 0], height="rl/2", diameter="rd - 2*crown", top_diameter="rd", name=f"{name} Taper Left", body_name=name)
    add("solid.cone", base=[x, "0 mm", "z_r"], axis=[0, 1, 0], height="rl/2", diameter="rd", top_diameter="rd - 2*crown", operation="join", targets=[name], name=f"{name} Taper Right")
    if seats:
        for nm, s in SIDES:
            cyl(f"{name} Bearing Seat {nm}", [x, Yo(s, "rl/2"), "z_r"], [0, -s, 0], "brg_od + brg_c", "brg_w", op="cut", target=name)
        cyl(f"{name} Bore", [x, "-rl/2 + brg_w", "z_r"], [0, 1, 0], "sh_d + 2 mm", "rl - 2*brg_w", op="cut", target=name)
    else:
        cyl(f"{name} Bore", [x, "-rl/2", "z_r"], [0, 1, 0], "sh_d + 0.05 mm", "rl", op="cut", target=name)
        hole(f"{name} Set Screw Insert", [x, "0 mm", "z_r + rd/2"], "ins_hole", "rd/2 - sh_d/2 + 1 mm", name)
roller(DR, "x_d", False)
pf(DR, ["x_d + 9 mm", "-rl/2", "z_r"])

# ---------------- Bed Sections ----------------
cur[0] = "bed"
BS = "Bed Section 1"
box("Section Bed", "0 mm", "ls", "-w_in", "w_in", "-bed_t", "bed_t", body=BS)
for nm, s in SIDES:
    box(f"Section Wall {nm}", "0 mm", "ls", Yo(s, "w_in"), Yo(s, "w_o"), "z_t", "f_h - z_t", target=BS)
lugs(BS, "0 mm"); inserts(BS, "ls")
pf(BS, ["ls/2", "w_in + wt/2", "z_t"])
add("solid.pattern.rectangular", bodies=[BS], dir1=[1, 0, 0], count1="n_s", spacing1="ls", body_name_template="Bed Section {i}", body_name_start=2, name="Bed Sections")

# ---------------- Exit Module, Idler Roller, chutes (built at n_s 3) ----------------
cur[0] = "exit"
EM = "Exit Module"
box("Exit Deck", "x_e0", "x_e0 + l_d", "-w_in", "w_in", "-bed_t", "bed_t", body=EM)
box("Exit Wall Right", "x_e0", "x_w1", "w_in", "w_o", "z_t", "f_h - z_t", target=EM)
box("Exit Wall Left", "x_e0", "x_w1", "-w_o", "-w_in", "z_t", "-z_t", target=EM)
lugs(EM, "x_e0")
for nm, s in SIDES:
    box(f"Idler Slot {nm}", "x_i0 - i_tr - sh_d/2 - sl_c", "x_i0 + i_tr + sh_d/2 + sl_c", Yo(s, "w_in"), Yo(s, "w_o"), "z_r - sh_d/2 - sl_c", "sh_d + 2*sl_c", op="cut", target=EM)
    box(f"Tension Boss {nm}", "x_i0 - 16 mm", "x_i0 - i_tr - sh_d/2 - 1.5 mm", Yo(s, "w_o"), Yo(s, "w_o + 8 mm"), "z_r - 6 mm", "12 mm", target=EM)
    hole(f"Tension Insert Hole {nm}", ["x_i0 - 16 mm", Yo(s, "w_o + 3 mm"), "z_r"], "ins_hole", "16 mm - i_tr - sh_d/2 - 1.5 mm", EM, [1, 0, 0])
    hole(f"End Chute Insert Hole {nm}", ["x_w1", Yo(s, "w_in + wt/2"), "z_r - 9 mm"], "ins_hole", "ins_len + 3 mm", EM, [-1, 0, 0])
for j, x in enumerate(("x_e0 + 30 mm", "x_e0 + 72 mm")):
    hole(f"Side Chute Insert Hole {j+1}", [x, "-w_o", "-20 mm"], "ins_hole", "ins_len + 0.8 mm", EM, [0, 1, 0])
for j, x in enumerate(("x_pv0 + 8 mm", "x_pv0 + 26 mm")):
    hole(f"Bracket Insert Hole {j+1}", [x, "w_in + wt/2", "f_h"], "ins_hole", "ins_len + 0.8 mm", EM)
pf(EM, ["x_e0 + 40 mm", "w_in + wt/2", "z_t"])
IR = "Idler Roller"
roller(IR, "x_i0", True)
pf(IR, ["x_i0 + 13 mm", "-rl/2", "z_r"])
SC = "Side Chute"
xa, xb = "x_e0 + 14 mm", "x_e0 + 88 mm"
# YZ sketch: (Y, Z), extruded along +X
poly("Side Chute Floor", "YZ", xa, [["-w_o", "-1 mm"], ["-w_o - 80 mm", "-1 mm - ch_s"], ["-w_o - 80 mm", "-1 mm - ch_s - ch_t"], ["-w_o - 4 mm", "-1 mm - ch_t - 4 mm*ch_s/80 mm"],
                                       ["-w_o - 4 mm", "-30 mm"], ["-w_o", "-30 mm"]], f"{xb} - ({xa})", body=SC)
for j, x in enumerate((xa, f"{xb} - ch_t")):
    poly(f"Side Chute Wall {j+1}", "YZ", x, [["-w_o", "-1 mm"], ["-w_o", "-1 mm + ch_wh"], ["-w_o - 80 mm", "-1 mm - ch_s + ch_wh"], ["-w_o - 80 mm", "-1 mm - ch_s"]], "ch_t", target=SC)
for j, x in enumerate(("x_e0 + 30 mm", "x_e0 + 72 mm")):
    hole(f"Side Chute Hole {j+1}", [x, "-w_o - 4 mm", "-20 mm"], "clear_d", "4 mm", SC, [0, 1, 0])
pf(SC, [xa, "-w_o - 40 mm", "-1 mm - ch_s/2 - 2 mm"])
EC = "End Chute"
xf0, xf1, xs = "x_w1", "x_w1 + 4 mm", "x_w1 + 9 mm"
# XZ sketch: (X, -Z), extruded along +Y from -w_o
poly("End Chute Floor", "XZ", "-w_o", [[xs, "3 mm"], [f"{xs} + 80 mm", "3 mm + ch_s - 2 mm"], [f"{xs} + 80 mm", "3 mm + ch_s - 2 mm + ch_t"], [xs, "3 mm + ch_t"]], "2*w_o", body=EC)
for nm, s in SIDES:
    y0 = "w_in + wt/2 - 2 mm" if s > 0 else "-w_o"
    poly(f"End Chute Wall {nm}", "XZ", y0, [[xf0, "35 mm"], [xf0, "-17 mm"], [xs, "-17 mm"], [f"{xs} + 80 mm", "-17 mm + ch_s - 2 mm"], [f"{xs} + 80 mm", "3 mm + ch_s - 2 mm + ch_t"], [xs, "3 mm + ch_t"], [xs, "35 mm"]],
         "w_o - (w_in + wt/2 - 2 mm)" if s > 0 else "w_o - (w_in + wt/2 - 2 mm)", target=EC)
    hole(f"End Chute Hole {nm}", [xs, Yo(s, "w_in + wt/2"), "z_r - 9 mm"], "clear_d", "9 mm", EC, [-1, 0, 0])
pf(EC, [xs, "-w_o", "-20 mm"])

# ---------------- Diverter: Servo Bracket and Paddle ----------------
cur[0] = "diverter"
SB = "Servo Bracket"
xp = "x_pv0"
box("Bracket Foot", f"{xp} + 4 mm", f"{xp} + 30 mm", "w_in", "w_o", "f_h", "4 mm", body=SB)
box("Bracket Post", f"{xp} + 12 mm", f"{xp} + 22 mm", "w_in", "w_o", "f_h + 4 mm", "z_tab - sb_t - f_h - 4 mm", target=SB)
e_ = "(sv_hx0 + sv_hx1 - sv_l)/2"
box("Bracket Plate", f"{xp} - 12 mm", f"{xp} + 22 mm", "y_pv - sv_hx1 - 4.5 mm", "y_pv + sv_hx0 + 4.5 mm", "z_tab - sb_t", "sb_t", target=SB)
box("Bracket Servo Opening", f"{xp} - sv_w/2 - sv_c", f"{xp} + sv_w/2 + sv_c", f"y_pv - (sv_hx1 - {e_}) - sv_c", f"y_pv + sv_hx0 - {e_} + sv_c", "z_tab - sb_t", "sb_t", op="cut", target=SB)
for i, (y, sx) in enumerate([(a, b) for a in ("y_pv - sv_hx1", "y_pv + sv_hx0") for b in "-+"]):
    hole(f"Bracket Tab Insert Hole {i+1}", [f"{xp} {sx} sv_hy/2", y, "z_tab"], "ins_hole", "ins_len + 0.8 mm", SB)
for j, x in enumerate((f"{xp} + 8 mm", f"{xp} + 26 mm")):
    hole(f"Bracket Foot Hole {j+1}", [x, "w_in + wt/2", "f_h + 4 mm"], "clear_d", "4 mm", SB)
pf(SB, [f"{xp} + 17 mm", "y_pv + 30 mm", "z_tab"])
PD = "Paddle"
cyl("Paddle Hub", ["0 mm", "0 mm", "z_hb"], [0, 0, 1], "hub_d", "hub_t", body=PD)
box("Paddle Blade", "hub_d/2 - 2 mm", "l_p", "-p_t/2", "p_t/2", "p_z0", "z_hb + hub_t - p_z0", target=PD)
hole("Paddle Spline Socket", ["0 mm", "0 mm", "z_hb + hub_t"], "spl_d + 2*spl_c", "sock_dp", PD)
hole("Paddle Horn Screw Hole", ["0 mm", "0 mm", "z_hb"], "clear_d", "hub_t - sock_dp", PD, [0, 0, 1], type="counterbore", cb_diameter="head_d + 0.5 mm", cb_depth="head_h")
pf(PD, ["l_p/2", "0 mm", "z_hb + hub_t"])
add("solid.move", bodies=[PD], origin=["0 mm", "0 mm", "0 mm"], axis=[0, 0, -1], angle="swing*sw_max", name="Paddle to its swing")
mv([PD], ["x_pv0 + (n_s - 3)*ls", "y_pv", "0 mm"], "Paddle to its pivot")

# ---------------- Sensor Gate (built at x_g0) ----------------
cur[0] = "gate"
SG = "Sensor Gate"
gx0, gx1 = "x_g0 - g_w/2", "x_g0 + g_w/2"
box("Gate Bridge", gx0, gx1, "-(w_o + 4 mm + gate_c)", "w_o + 4 mm + gate_c", "g_h", "6 mm", body=SG)
for nm, s in SIDES:
    box(f"Gate Upright {nm}", gx0, gx1, Yo(s, "w_in - 2 mm - gate_c"), Yo(s, "w_o + 4 mm + gate_c"), "f_h + 4 mm", "g_h - f_h - 4 mm", target=SG)
    box(f"Gate Top {nm}", gx0, gx1, Yo(s, "w_in - 2 mm - gate_c"), Yo(s, "w_o + 7 mm + gate_c"), "f_h", "4 mm", target=SG)
    box(f"Gate Inner Cheek {nm}", gx0, gx1, Yo(s, "w_in - 2 mm - gate_c"), Yo(s, "w_in - gate_c"), "f_h - 4 mm", "4 mm", target=SG)
    box(f"Gate Outer Cheek {nm}", gx0, gx1, Yo(s, "w_o + gate_c"), Yo(s, "w_o + 7 mm + gate_c"), "-1 mm", "f_h + 1 mm", target=SG)
    box(f"Gate Sensor Pocket {nm}", gx0, gx1, Yo(s, "w_in - 2 mm - gate_c"), Yo(s, "w_in - 2 mm - gate_c + bb_w + 0.2 mm"), "f_h + 4 mm", "bb_h + 0.2 mm", op="cut", target=SG)
    hole(f"Gate Set Screw Insert {nm}", ["x_g0", Yo(s, "w_o + 7 mm + gate_c"), "f_h/2 - 0.5 mm"], "ins_hole", "7 mm", SG, [0, -s, 0])
pf(SG, [gx0, "0 mm", "g_h + 3 mm"])
cur[0] = None

# ---------------- moves that follow n_s, g_pos and tens ----------------
mv([EM, SC, EC, SB], ["(n_s - 3)*ls", "0 mm", "0 mm"], "Exit parts to the last section")
mv([IR], ["x_i - x_i0", "0 mm", "0 mm"], "Idler Roller to its slot position")
mv([SG], ["x_g - x_g0", "0 mm", "0 mm"], "Sensor Gate to g_pos")
add("inspect.interference")

if __name__ == "__main__":
    json.dump({"commands": c}, open(os.path.join(here, "build.json"), "w"), indent=1)
    x = [k for k in c if k["command"] != "inspect.interference"]
    def X(bodies, t): x.append({"command": "solid.move", "params": {"bodies": bodies, "translate": t, "name": "Explode " + bodies[0]}})
    X(["Drive Module"], [-60, 0, 0]); X(["Drive Roller"], [-60, 0, 60]); X(["Bed Section 2"], [0, 0, -30]); X(["Bed Section 3"], [30, 0, -60])
    X(["Exit Module", "Side Chute", "End Chute", "Servo Bracket", "Paddle", "Idler Roller"], [90, 0, 0]); X(["Idler Roller"], [0, 0, 60])
    X(["Side Chute"], [0, -50, 0]); X(["End Chute"], [50, 0, 0]); X(["Servo Bracket", "Paddle"], [0, 0, 50]); X(["Paddle"], [0, 0, -30]); X(["Sensor Gate"], [0, 0, 80])
    json.dump({"commands": x}, open(os.path.join(here, "exploded-build.json"), "w"), indent=1)
    def ctx():
        """Bought parts drawn in for context: the belt (a 1.5 mm shell round both rollers), the NEMA 17 and the HS-311."""
        k = []
        def C(cmd, **p): k.append({"command": cmd, "params": p})
        def blk(nm, x0, x1, y0, y1, z0, h, op=None):
            C("sketch.create", plane="XY", name=nm, offset=z0); C("sketch.rectangle.two_point", p0=[x0, y0], p1=[x1, y1]); C("sketch.finish")
            C("solid.extrude", sketch=nm, distance=h, name=nm, **({"operation": op, "targets": ["Context Belt"]} if op else {"body_name": nm}))
        blk("Context Belt", "x_d", "x_i", "-bw/2", "bw/2", "z_r - rd/2 - bt", "rd + 2*bt")
        for x in ("x_d", "x_i"):
            C("solid.cylinder", base=[x, "-bw/2", "z_r"], axis=[0, 1, 0], diameter="rd + 2*bt", height="bw", operation="join", targets=["Context Belt"], name=f"Context Belt Wrap {x}")
        blk("Context Belt Inside", "x_d", "x_i", "-bw/2 - 1 mm", "bw/2 + 1 mm", "z_r - rd/2", "rd", op="cut")
        for x in ("x_d", "x_i"):
            C("solid.cylinder", base=[x, "-bw/2 - 1 mm", "z_r"], axis=[0, 1, 0], diameter="rd", height="bw + 2 mm", operation="cut", targets=["Context Belt"], name=f"Context Belt Core {x}")
        blk("Context Motor", "x_d - motor_s/2", "x_d + motor_s/2", "y_m", "y_m + motor_len", "z_r - motor_s/2", "motor_s")
        e_ = "(sv_hx0 + sv_hx1 - sv_l)/2"; xp = "x_pv0 + (n_s - 3)*ls"
        blk("Context Servo", f"{xp} - sv_w/2", f"{xp} + sv_w/2", f"y_pv - sv_hx1 + {e_}", f"y_pv + sv_hx0 - {e_}", "z_sb - sv_h", "sv_h")
        return k
    os.makedirs(os.path.join(here, "sort-test"), exist_ok=True)
    base = [k for k in c if k["command"] != "inspect.interference"]
    for nm, ch in (("before", {"n_s": "3", "g_pos": "0.5", "swing": "0"}), ("after", {"n_s": "4", "g_pos": "0.25", "swing": "1"})):
        t = base + [{"command": "parameters.change", "params": {"name": k, "expression": v}} for k, v in ch.items()] + ctx() + [{"command": "inspect.interference"}]
        json.dump({"commands": t}, open(os.path.join(here, "sort-test", f"{nm}.build.json"), "w"), indent=1)
    os.makedirs(os.path.join(here, "subassemblies"), exist_ok=True)
    for n, cmds in SUB.items():
        json.dump({"commands": PARAMS + cmds}, open(os.path.join(here, "subassemblies", f"{n}.build.json"), "w"), indent=1)
