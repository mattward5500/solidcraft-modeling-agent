"""Writes build.json, exploded-build.json and the subassembly scripts for peristaltic-dosing-pump. Edit this, not those.

A small peristaltic dosing pump: a NEMA 17 under a printed motor mount, a three-roller rotor on its shaft (each roller
two 623 bearings on an M3 x 16 axle), a removable tubing cassette that sits on the mount over the rotor, and a
separate box for an UNO-format controller with a stepper shield.

The motor's shaft axis and front face are the datum: X = Y = 0 on the shaft, Z = 0 on the motor's front face (the
mount plate's underside). The mount and the rotor are built from the motor and `roll_r` only. The tube's size
(`tube_od`, `tube_wall`) and the squeeze (`squeeze_k`) drive the cassette alone: its track radius, so a new tube
size changes the cassette and leaves the motor mount, the rotor and the cassette's pegs and screws where they are.

The cassette is a block with a U-shaped cavity open towards -X: a half circle round the rotor and two straight arms.
The tube lies in a band of the cavity, as wide as the rollers, against the track at radius `r_t`, between two lips
that keep it in the band; it leaves through the open end. Every rotor part stays inside the lips' radius, so the
cassette lifts straight off once its two screws are out.

World frame: Z up along the shaft. The controller box stands on the same desk plane as the mount's feet, beside it
at +X.
"""
import json, sys, os, math

c = []
SUB = {"pump-head": [], "cassette": [], "driver-box": []}
cur = [None]
PARAMS = []
def add(cmd, **p):
    k = {"command": cmd, "params": p}; c.append(k)
    if cur[0]: SUB[cur[0]].append(k)
def par(n, e, cm, **kw):
    k = {"command": "parameters.add", "params": dict(name=n, expression=e, comment=cm, **kw)}; c.append(k); PARAMS.append(k)

P = [
 ("tube_od", "4.7 mm", "Tube outside diameter: 4.7 for Adafruit 3659 (2.5 x 4.7), 4.0 for RS PRO 667-8432 (0.8 x 4.0). Range 4 to 4.7 mm.", True),
 ("tube_wall", "1.1 mm", "Tube wall: 1.1 for Adafruit 3659, 1.6 for RS PRO 667-8432. Range 1.1 to 1.6 mm.", True),
 ("squeeze_k", "0.8", "Gap between a roller and the track as a share of the tube's two walls: 1 just touches, lower squeezes harder. Untested. Range 0.7 to 0.9.", True),
 ("roll_r", "14 mm", "Roller axle radius on the rotor. Range 12 to 18 mm.", True),
 ("arm_l", "15 mm", "How far the cassette's arms reach past the shaft axis towards -X, where the tube leaves. Range 12 to 20 mm.", False),
 ("lip_d", "1.2 mm", "Radial depth of the lips above and below the tube's band. Range 1 to 1.4 mm.", False),
 ("band_clear", "0.3 mm", "The tube's band extends this far above and below the rollers. Range 0.2 to 0.6 mm.", False),
 ("lip_top", "2 mm", "Cassette top lip thickness above the band. Range 2 to 3 mm.", False),
 ("plate_t", "6 mm", "Motor mount plate thickness: holds the motor screws' 3.3 mm counterbores and the cassette's inserts. Range 6 to 8 mm.", False),
 ("foot_t", "4 mm", "Mount foot wall thickness. Range 3 to 6 mm.", False),
 ("rotor_gap", "1 mm", "Gap between the rotor's hub and the mount plate. Range 0.8 to 2 mm.", False),
 ("hub_h", "7 mm", "Rotor hub height: holds the radial insert for the shaft screw. Range 7 to 9 mm.", False),
 ("disc_t", "7 mm", "Rotor disc thickness: holds the three axle inserts. Range 7 to 8 mm.", False),
 ("top_t", "4 mm", "Rotor cap thickness: holds the axle screws' counterbores. Range 4 to 5 mm.", False),
 ("bearing_gap", "0.3 mm", "Axial gap at each end of a roller's bearing pair. Range 0.2 to 0.5 mm.", False),
 ("shaft_clear", "0.05 mm", "Radial gap round the motor shaft in the rotor's bore. Range 0 to 0.15 mm.", False),
 ("box_clear", "2 mm", "Gap round the controller board inside the box walls. Range 2 to 3 mm.", False),
 ("box_wall", "2 mm", "Controller box wall and floor thickness. Range 2 to 3 mm.", False),
 ("standoff_h", "6.5 mm", "Controller standoff height: holds an M3 x 5.7 insert hole. Range 6.5 to 8 mm.", False),
 ("stack_h", "20 mm", "Room above the board for a stepper shield and its headers. Measure yours. Range 15 to 30 mm.", True),
 ("box_top_clear", "1 mm", "Gap between the stack and the box lid. Range 0.5 to 3 mm.", False),
 ("conn_clear", "1 mm", "Gap round the USB-B and DC jack in their notches. Range 0.6 to 1.5 mm.", False),
 ("cable_d", "7 mm", "Motor cable hole in the box's far wall. Range 5 to 9 mm.", False),
 ("end_room", "10 mm", "Room past the board's far end for the motor cable. Range 6 to 16 mm.", False),
]
for n, e, cm, f in P: par(n, e, cm, favorite=f, **({"unit": ""} if n == "squeeze_k" else {}))
for n, e, cm in [
 ("motor_s", "42 mm", "NEMA 17 body (Adafruit 324: 42 mm square)."), ("motor_hole_p", "31 mm", "Motor M3 hole square (Adafruit 324)."),
 ("motor_len", "34 mm", "Motor body length (assumed, as motorized-camera-slider)."), ("boss_d", "22 mm", "Motor pilot boss diameter (NEMA 17, assumed, as motorized-camera-slider)."),
 ("shaft_d", "5 mm", "Motor shaft, 5 mm x 24 mm (Adafruit 324)."), ("shaft_l", "24 mm", "Motor shaft length from the front face (Adafruit 324)."),
 ("brg_od", "10 mm", "623 outer diameter (SNR 623ZZ, RS 146-089)."), ("brg_w", "4 mm", "623 width."), ("brg_id", "3 mm", "623 bore."),
 ("spacer_d", "4.5 mm", "Spacer bosses touching only the 623's inner ring (assumed: the inner ring's shoulder is not published)."),
 ("ins_hole", "4.0 mm", "M3 x 5.7 insert hole (hardware/INVENTORY.md)."), ("ins_len", "5.7 mm", "M3 x 5.7 insert length."),
 ("clear_d", "3.4 mm", "M3 clearance, normal (ISO 273)."), ("cb_d", "6.1 mm", "M3 ISO 4762 counterbore: head 5.5 mm plus 0.3 mm each side."),
 ("cb_k", "3.3 mm", "M3 ISO 4762 counterbore depth: head 3 mm plus 0.3 mm."),
 ("hub_hw", "8.5 mm", "Rotor hub half width: the radial M3 x 5.7 insert stops 0.25 mm short of the bore."),
 ("peg_d", "4 mm", "Cassette locating peg diameter."), ("peg_h", "3 mm", "Cassette locating peg length."),
 ("board_l", "68.6 mm", "UNO R3 board length (Arduino store tech specs, as arduino-uno-bumper)."),
 ("board_w", "53.4 mm", "UNO R3 board width (Arduino store tech specs)."), ("pcb_t", "1.6 mm", "Board thickness (proposed, as arduino-uno-bumper)."),
 ("hx_tl", "15.24 mm", "UNO hole by the USB, X (A000066 datasheet 5.4: 600 mil)."), ("hy_tl", "50.86 mm", "UNO hole by the USB, Y (datasheet: 100 mil from the header edge)."),
 ("hx_bl", "13.97 mm", "UNO hole by the DC jack, X (scaled from datasheet 5.4, 550 mil)."), ("hy_bl", "2.6 mm", "UNO hole by the DC jack, Y (datasheet: 2000 mil from the header edge)."),
 ("hx_r", "66.04 mm", "UNO far-end holes, X (datasheet: 2600 mil)."), ("hy_r1", "35.62 mm", "UNO upper far-end hole, Y (datasheet: 700 mil from the header edge)."),
 ("hy_r2", "7.68 mm", "UNO lower far-end hole, Y (datasheet: 1800 mil from the header edge)."),
 ("usb_y0", "31.8 mm", "USB-B body, near side (scaled from datasheet 5.4: 21.6 mm from the header edge)."), ("usb_y1", "44.1 mm", "USB-B body, far side (scaled: 9.3 mm from the header edge)."),
 ("jack_y0", "2.4 mm", "DC jack body, near side (scaled: 51.0 mm from the header edge)."), ("jack_y1", "11.6 mm", "DC jack body, far side (scaled: 41.8 mm from the header edge)."),
 ("so_d", "8 mm", "Controller standoff diameter: the 4.6 mm insert plus 1.6 mm wall each side (as arduino-uno-bumper)."),
 ("ear_w", "8 mm", "Lid ear length along the box."), ("ear_d", "7.6 mm", "Lid ear depth out from the wall: the insert hole with 1.6 mm to the outside."),
 ("lid_t", "3 mm", "Controller box lid thickness."),
]: par(n, e, "Fixed constant: " + cm)
D = [
 ("gap", "2*tube_wall*squeeze_k", "Roller to track gap: the tube's two walls, squeezed."),
 ("r_t", "roll_r + brg_od/2 + gap", "Track radius: the tube's outside presses here."),
 ("r_l", "r_t - lip_d", "Lip radius: above and below the band. Stays outside every rotor part, so the cassette lifts off."),
 ("r_p", "roll_r + 3.9 mm", "Rotor disc and cap radius: 1.6 mm of wall round the axle inserts, 1.1 mm inside the rollers."),
 ("cas_hw", "roll_r + 14 mm", "Cassette half width (and its +X end): fixed by the rotor, not the tube."),
 ("mount_hw", "roll_r + 16 mm", "Motor mount plate half size."),
 ("x_s", "roll_r + 9 mm", "Cassette screws, at (x_s, +/-x_s): fixed by the rotor, not the tube."),
 ("x_pg", "-arm_l + 4 mm", "Cassette pegs X."), ("y_pg", "roll_r + 11 mm", "Cassette pegs Y (either side)."),
 ("z_foot", "-motor_len - 2 mm", "Mount's feet: 2 mm under the motor."),
 ("z_h0", "plate_t + rotor_gap", "Rotor hub underside."), ("z_d0", "z_h0 + hub_h", "Rotor disc underside."), ("z_d1", "z_d0 + disc_t", "Rotor disc top."),
 ("z_r0", "z_d1 + bearing_gap", "Rollers' underside."), ("z_r1", "z_r0 + 2*brg_w", "Rollers' top: two 623 per roller."),
 ("z_t0", "z_r1 + bearing_gap", "Rotor cap underside."), ("z_t1", "z_t0 + top_t", "Rotor cap top."),
 ("z_b0", "z_r0 - band_clear", "Tube band bottom."), ("z_b1", "z_r1 + band_clear", "Tube band top."),
 ("z_ct", "z_b1 + lip_top", "Cassette top."),
 ("z_hm", "(z_h0 + z_d0)/2", "Shaft screw height in the hub."),
 ("bx0", "mount_hw + 25 mm + box_clear + box_wall", "Controller board's USB end X."), ("by0", "-board_w/2", "Controller board's header edge Y."),
 ("bxw", "box_clear + box_wall", "Board edge to box outside."),
 ("zbf", "z_foot + box_wall", "Box floor top."), ("zbb", "zbf + standoff_h", "Board underside."), ("zbt", "zbb + pcb_t", "Board top."),
 ("zbx", "zbt + stack_h + box_top_clear", "Box top (lid underside)."),
 ("bx1", "bx0 + board_l + box_clear + end_room", "Box far wall's inside face."),
 ("ex1", "bx0 + 10 mm", "Lid ears near the USB end."), ("ex2", "bx0 + board_l - 10 mm", "Lid ears near the far end."),
]
for n, e, cm in D: par(n, e, "Derived: " + cm)

def sk(name, off=None, plane="XY"): add("sketch.create", plane=plane, name=name, **({"offset": off} if off else {}))
def box(x0, x1, y0, y1): add("sketch.rectangle.two_point", p0=[x0, y0], p1=[x1, y1])
def rect(cx, cy, w, h): add("sketch.rectangle.two_point", p0=[f"({cx}) - ({w})/2", f"({cy}) - ({h})/2"], p1=[f"({cx}) + ({w})/2", f"({cy}) + ({h})/2"])
def circ(cx, cy, d): add("sketch.circle.center", center=[cx, cy], diameter=d)
def fin(): add("sketch.finish")
def ext(name, dist, op=None, body=None, target=None, **kw):
    p = dict(sketch=name, distance=dist, name=name, **kw)
    if body: p["body_name"] = body
    if op: p["operation"] = op; p["targets"] = [target]
    add("solid.extrude", **p)
def hole(name, pos, d, depth, target, **kw):
    add("solid.hole", position=pos, diameter=d, depth=depth, type=kw.pop("type", "simple"), name=name, targets=[target], **kw)
AX = [("0 mm", "roll_r"), ("-roll_r*cos(30 deg)", "-roll_r/2"), ("roll_r*cos(30 deg)", "-roll_r/2")]  # rollers at 90, 210, 330 deg

# ============ pump head: motor mount and rotor =============================================================
cur[0] = "pump-head"
sk("Mount Plate", "0 mm"); box("-mount_hw", "mount_hw", "-mount_hw", "mount_hw"); fin(); ext("Mount Plate", "plate_t", body="Motor Mount")
sk("Mount Feet", "z_foot"); box("-mount_hw", "-mount_hw + foot_t", "-mount_hw", "mount_hw"); box("mount_hw - foot_t", "mount_hw", "-mount_hw", "mount_hw"); fin()
ext("Mount Feet", "-z_foot", "join", target="Motor Mount")
sk("Motor Boss Hole", "0 mm"); circ("0 mm", "0 mm", "boss_d + 0.4 mm"); fin(); ext("Motor Boss Hole", "plate_t", "cut", target="Motor Mount")
for i, (sx, sy) in enumerate([(a, b) for a in "-+" for b in "-+"]):
    hole(f"Motor Screw Hole {i+1}", [f"{sx}motor_hole_p/2" if sx == "-" else "motor_hole_p/2", f"{sy}motor_hole_p/2" if sy == "-" else "motor_hole_p/2", "plate_t"],
         "clear_d", "plate_t", "Motor Mount", type="counterbore", cb_diameter="cb_d", cb_depth="cb_k")
for i, s in enumerate(("", "-")):
    hole(f"Cassette Insert Hole {i+1}", ["x_s", f"{s}x_s", "plate_t"], "ins_hole", "plate_t", "Motor Mount")
    hole(f"Cassette Peg Hole {i+1}", ["x_pg", f"{s}y_pg", "plate_t"], "peg_d + 0.4 mm", "peg_h + 0.5 mm", "Motor Mount")

sk("Rotor Hub", "z_h0"); box("-hub_hw", "hub_hw", "-hub_hw", "hub_hw"); fin(); ext("Rotor Hub", "hub_h", body="Rotor Base")
sk("Rotor Disc", "z_d0"); circ("0 mm", "0 mm", "2*r_p"); fin(); ext("Rotor Disc", "disc_t", "join", target="Rotor Base")
sk("Lower Spacers", "z_d1")
for x, y in AX: circ(x, y, "spacer_d")
fin(); ext("Lower Spacers", "bearing_gap", "join", target="Rotor Base")
sk("Shaft Bore", "z_h0"); circ("0 mm", "0 mm", "shaft_d + 2*shaft_clear"); fin(); ext("Shaft Bore", "hub_h + disc_t", "cut", target="Rotor Base")
hole("Shaft Screw Insert Hole", ["hub_hw", "0 mm", "z_hm"], "ins_hole", "hub_hw", "Rotor Base", direction=[-1, 0, 0])
for i, (x, y) in enumerate(AX):
    hole(f"Axle Insert Hole {i+1}", [x, y, "z_d1 + bearing_gap"], "ins_hole", "disc_t + bearing_gap", "Rotor Base")

sk("Rotor Cap", "z_t0"); circ("0 mm", "0 mm", "2*r_p"); fin(); ext("Rotor Cap", "top_t", body="Rotor Cap")
sk("Upper Spacers", "z_t0")
for x, y in AX: circ(x, y, "spacer_d")
fin(); ext("Upper Spacers", "-bearing_gap", "join", target="Rotor Cap")
sk("Cap Shaft Hole", "z_t0"); circ("0 mm", "0 mm", "shaft_d + 1 mm"); fin(); ext("Cap Shaft Hole", "top_t", "cut", target="Rotor Cap")
for i, (x, y) in enumerate(AX):
    hole(f"Axle Screw Hole {i+1}", [x, y, "z_t1"], "clear_d", "top_t + bearing_gap", "Rotor Cap", type="counterbore", cb_diameter="cb_d", cb_depth="cb_k")

# ============ cassette ===================================================================================
cur[0] = "cassette"
sk("Cassette Block", "plate_t"); box("-arm_l", "cas_hw", "-cas_hw", "cas_hw"); fin(); ext("Cassette Block", "z_ct - plate_t", body="Cassette")
for nm, z0, h, r in (("Lip Cavity", "plate_t", "z_ct - plate_t", "r_l"), ("Tube Band", "z_b0", "z_b1 - z_b0", "r_t")):
    sk(nm + " Round", z0); circ("0 mm", "0 mm", f"2*{r}"); fin(); ext(nm + " Round", h, "cut", target="Cassette")
    sk(nm + " Arms", z0); box("-arm_l", "0 mm", f"-{r}", r); fin(); ext(nm + " Arms", h, "cut", target="Cassette")
sk("Cassette Pegs", "plate_t"); circ("x_pg", "y_pg", "peg_d"); circ("x_pg", "-y_pg", "peg_d"); fin(); ext("Cassette Pegs", "-peg_h", "join", target="Cassette")
for i, s in enumerate(("", "-")):
    hole(f"Cassette Screw Well {i+1}", ["x_s", f"{s}x_s", "z_ct"], "clear_d", "z_ct - plate_t", "Cassette", type="counterbore", cb_diameter="cb_d", cb_depth="z_ct - plate_t - 5 mm")

# ============ driver box =================================================================================
cur[0] = "driver-box"
sk("Box Shell", "z_foot"); box("bx0 - bxw", "bx1 + box_wall", "by0 - bxw", "by0 + board_w + bxw"); fin(); ext("Box Shell", "zbx - z_foot", body="Driver Box")
sk("Box Cavity", "zbf"); box("bx0 - box_clear", "bx1", "by0 - box_clear", "by0 + board_w + box_clear"); fin(); ext("Box Cavity", "zbx - zbf", "cut", target="Driver Box")
SO = [("hx_tl", "hy_tl", True), ("hx_bl", "hy_bl", False), ("hx_r", "hy_r1", True), ("hx_r", "hy_r2", True)]
sk("Board Standoffs", "zbf")
for x, y, _ in SO: circ(f"bx0 + {x}", f"by0 + {y}", "so_d")
fin(); ext("Board Standoffs", "standoff_h", "join", target="Driver Box")
i = 0
for x, y, ins in SO:
    if ins:
        i += 1; hole(f"Board Insert Hole {i}", [f"bx0 + {x}", f"by0 + {y}", "zbb"], "ins_hole", "ins_len + 0.5 mm", "Driver Box")
sk("Lid Ears", "z_foot")
for x in ("ex1", "ex2"):
    box(f"{x} - ear_w/2", f"{x} + ear_w/2", "by0 + board_w + bxw", "by0 + board_w + bxw + ear_d")
    box(f"{x} - ear_w/2", f"{x} + ear_w/2", "by0 - bxw - ear_d", "by0 - bxw")
fin(); ext("Lid Ears", "zbx - z_foot", "join", target="Driver Box")
EARS = [(x, y) for x in ("ex1", "ex2") for y in ("by0 + board_w + bxw + ear_d/2", "by0 - bxw - ear_d/2")]
for i, (x, y) in enumerate(EARS):
    hole(f"Lid Insert Hole {i+1}", [x, y, "zbx"], "ins_hole", "ins_len + 0.5 mm", "Driver Box")
sk("USB-B Notch", "zbt - conn_clear"); box("bx0 - bxw - 1 mm", "bx0 - box_clear", "by0 + usb_y0 - conn_clear", "by0 + usb_y1 + conn_clear"); fin()
ext("USB-B Notch", "zbx - zbt + conn_clear", "cut", target="Driver Box")
sk("DC Jack Notch", "zbt - conn_clear"); box("bx0 - bxw - 1 mm", "bx0 - box_clear", "by0 + jack_y0 - conn_clear", "by0 + jack_y1 + conn_clear"); fin()
ext("DC Jack Notch", "zbx - zbt + conn_clear", "cut", target="Driver Box")
sk("Motor Cable Hole", "bx1 - 1 mm", "YZ"); circ("0 mm", "zbt + stack_h/2", "cable_d"); fin()
ext("Motor Cable Hole", "box_wall + 2 mm", "cut", target="Driver Box")
sk("Box Lid", "zbx"); box("bx0 - bxw", "bx1 + box_wall", "by0 - bxw - ear_d", "by0 + board_w + bxw + ear_d"); fin(); ext("Box Lid", "lid_t", body="Driver Lid")
for i, (x, y) in enumerate(EARS):
    hole(f"Lid Screw Hole {i+1}", [x, y, "zbx + lid_t"], "clear_d", "lid_t", "Driver Lid")
cur[0] = None

VALS = {}
def num(expr):
    s = expr.replace(" mm", "").replace(" deg", "*pi/180")
    return eval(s, {"sqrt": math.sqrt, "cos": math.cos, "pi": math.pi}, VALS)
for k in PARAMS: VALS[k["params"]["name"]] = num(k["params"]["expression"])
v = VALS
add("body.print_face", body="Motor Mount", point=[-v["mount_hw"] + 1, 0, v["z_foot"]])
add("body.print_face", body="Rotor Base", point=[0, v["r_p"] - 0.5, v["z_d1"]])          # disc top down, hub up
add("body.print_face", body="Rotor Cap", point=[0, v["r_p"] - 0.5, v["z_t1"]])           # top down
add("body.print_face", body="Cassette", point=[v["cas_hw"] - 1, 0, v["z_ct"]])            # top down, pegs up
add("body.print_face", body="Driver Box", point=[v["bx0"] + 20, 0, v["z_foot"]])
add("body.print_face", body="Driver Lid", point=[v["bx0"] + 20, 0, v["zbx"] + v["lid_t"]])
add("inspect.interference")
out = sys.argv[1] if len(sys.argv) > 1 else "build.json"
here = os.path.dirname(os.path.abspath(out))
json.dump({"commands": c}, open(out, "w"), indent=1)
x = [k for k in c if k["command"] not in ("inspect.interference", "body.print_face")]
def mv(bodies, t): x.append({"command": "solid.move", "params": {"bodies": bodies, "translate": t, "name": "Explode " + bodies[0]}})
mv(["Cassette"], [0, 0, 45]); mv(["Rotor Cap"], [0, 0, 30]); mv(["Rotor Base"], [0, 0, 12]); mv(["Driver Lid"], [0, 0, 25])
json.dump({"commands": x}, open(out.replace("build.json", "exploded-build.json"), "w"), indent=1)
os.makedirs(os.path.join(here, "subassemblies"), exist_ok=True)
for name, cmds in SUB.items():
    json.dump({"commands": PARAMS + cmds}, open(os.path.join(here, "subassemblies", f"{name}.build.json"), "w"), indent=1)
