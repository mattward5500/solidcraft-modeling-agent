"""Writes build.json, exploded-build.json and the subassembly scripts for flip-up-desk-display. Edit this, not those.

A desk display that folds flat and flips up: a Raspberry Pi Touch Display 2 (5 inch) in a printed carrier under a
screwed bezel, hinged by two lap hinges to a base that holds a Raspberry Pi 4 Model B. The 15-way FFC from the
display to the Pi's DSI connector crosses the hinge line between the two hinges, so its length hardly changes as the
carrier swings and it never passes between two faces that close on each other.

The hinge axis is the datum: X along the axis, Y = 0 and Z = 0 on it. Z = 0 is also the plane the ribbon lies in
inside the carrier (on the display panel's back), so the ribbon crosses the axis itself. The carrier is built lying
closed on the base, screen up, reaching towards -Y, and turned about the axis by `swing` (0 closed, 90 upright).
The ribbon leaves the carrier through its end wall at Z = 0, bends round the axis and drops straight down at Y = 0
through a slot in the lid into the Pi's DSI connector, which sits directly under the axis.

World frame: X along the hinge axis; Y towards the user is +Y (the base lies behind the upright display, at -Y);
Z up.
"""
import json, sys, os

c = []
SUB = {"carrier": [], "base": []}
cur = [None]
PARAMS = []
def add(cmd, **p):
    k = {"command": cmd, "params": p}; c.append(k)
    if cur[0]: SUB[cur[0]].append(k)
def par(n, e, cm, **kw):
    k = {"command": "parameters.add", "params": dict(name=n, expression=e, comment=cm, **kw)}; c.append(k); PARAMS.append(k)

P = [
 ("swing", "75 deg", "Carrier angle about the hinge: 0 lies closed on the base, screen up; 90 stands upright against its stop. Range 0 to 90 deg.", True),
 ("bend_r", "5 mm", "Least bend radius the ribbon is given where it turns at the hinge: the carrier's end wall stays bend_r + 1.5 mm from the axis. Range 4 to 8 mm.", True),
 ("slot_clear", "0.75 mm", "Gap round the ribbon in the end wall and lid slots, per side. Range 0.5 to 1.5 mm.", True),
 ("disp_clear", "0.3 mm", "Gap round the display in its pocket, per side. Range 0.2 to 0.6 mm.", True),
 ("wall", "2.4 mm", "Carrier wall thickness. Range 2 to 3.2 mm.", False),
 ("floor_t", "2 mm", "Carrier back plate thickness. Range 2 to 3 mm.", False),
 ("floor_gap", "0.5 mm", "Gap between the display's deepest rear part and the carrier's back plate. Range 0.3 to 1.5 mm.", False),
 ("ledge_clear", "0.5 mm", "Gap between the display's rear frame and the two ledges its panel rests on. Range 0.3 to 1 mm.", False),
 ("bezel_t", "2.5 mm", "Bezel thickness. Range 2 to 3.5 mm.", False),
 ("bezel_margin", "2 mm", "Bezel window beyond the display's viewing area, per side. Range 1 to 4 mm.", False),
 ("boss_w", "5.4 mm", "How far the four bezel screw bosses stand out from the carrier's side walls. Range 5.4 to 7 mm.", False),
 ("tab_t", "7 mm", "Hinge tab thickness along the axis: holds the M3 x 5.7 insert. Range 7 to 8 mm.", False),
 ("knuckle_r", "5 mm", "Hinge knuckle radius round the axis. Range 5 to 6 mm.", True),
 ("hinge_gap", "0.2 mm", "Gap between each carrier tab and its base cheek along the axis. Range 0.1 to 0.4 mm.", False),
 ("cheek_t", "4 mm", "Base cheek thickness along the axis. Range 4 to 6 mm.", False),
 ("lid_t", "5 mm", "Base lid thickness: holds the 3.3 mm counterbores. Range 4.8 to 6 mm.", False),
 ("top_clear", "0.5 mm", "Gap between the Pi's USB and Ethernet tops and the lid. Range 0.5 to 2 mm.", False),
 ("standoff_h", "6 mm", "Pi standoff height above the base floor: holds the M2.5 insert and the screw's 0.5 mm tip gap. Range 5.5 to 8 mm.", True),
 ("base_wall", "2 mm", "Base tray wall thickness. Range 2 to 3 mm.", False),
 ("base_floor", "2 mm", "Base tray floor thickness. Range 2 to 3 mm.", False),
 ("plug_margin", "1.5 mm", "Room per side round each port in its cutout, for the plug's moulding. Range 0.5 to 3 mm.", False),
 ("port_clear", "0.5 mm", "Gap between the Pi's USB and Ethernet fronts and the rear wall. Range 0.3 to 1 mm.", False),
]
for n, e, cm, f in P: par(n, e, cm, favorite=f)
for n, e, cm in [
 ("d_w", "91.46 mm", "Touch Display 2 (5 inch) outline width (product brief RP-010430-MM drawing)."),
 ("d_h", "143.4 mm", "Display outline height (drawing)."),
 ("d_t1", "3 mm", "Display front face to the panel's back, outside the rear frame (drawing, side view)."),
 ("d_t3", "14.92 mm", "Display front face to its deepest rear part, without the protective film (drawing)."),
 ("fr_w", "72.96 mm", "Display rear frame width (drawing; 9.25 mm in from each side)."),
 ("view_w", "63.1 mm", "Display viewing area width (drawing)."),
 ("view_h", "111.4 mm", "Display viewing area height (drawing; assumed centred, as drawn)."),
 ("cable_w", "16 mm", "15-way 1 mm pitch FFC width: (15 + 1) x 1 mm, assumed (not published for the Pi's cable)."),
 ("cable_t", "0.3 mm", "FFC thickness: Molex Premo-Flex 1.00 mm parts are 0.27 mm insulated, rounded up."),
 ("cable_x", "-5 mm", "Ribbon centreline X: the centre of the display's rear cable channel, 22.6 mm wide with its edge 29.43 mm from the outline's side (drawing, read from the rear)."),
 ("pcb_l", "85 mm", "Raspberry Pi 4 board length (mechanical drawing)."), ("pcb_w", "56 mm", "Pi 4 board width."),
 ("pcb_t", "1.4 mm", "Pi 4 board thickness (assumed, as raspberry-pi-4-case-with-fan)."),
 ("pi_hole_d", "2.7 mm", "Pi 4 mounting hole diameter (drawing)."),
 ("usb_h", "16 mm", "Pi 4 USB 2 stack height above the board, its tallest part (drawing)."),
 ("dsi_bx", "3.5 mm", "Pi 4 DSI connector centre from the board's left edge (scaled from the drawing: its body 2.3 to 5.4 mm in)."),
 ("dsi_by", "30 mm", "Pi 4 DSI connector centre along the left edge: its body runs from 20.5 mm (drawing) to about 39.3 mm (scaled) from the USB-C edge."),
 ("ins_hole", "4.0 mm", "M3 x 5.7 insert hole (hardware/INVENTORY.md)."), ("ins_len", "5.7 mm", "M3 x 5.7 insert length."),
 ("clear_d", "3.4 mm", "M3 clearance, normal (ISO 273)."), ("head_d", "5.5 mm", "M3 ISO 4762 head diameter."),
 ("ins25_hole", "4.0 mm", "M2.5 x 4.0 insert hole (hardware/INVENTORY.md)."),
 ("ins25_depth", "5.1 mm", "M2.5 insert hole depth: an M2.5 x 6 through the 1.4 mm board reaches 4.6 mm, plus a 0.5 mm tip gap (as electronics-enclosure)."),
 ("post_d", "7.2 mm", "Pi standoff diameter: the M2.5 insert hole with 1.6 mm round it (as electronics-enclosure)."),
 ("blk", "8 mm", "Base corner block size: an M3 x 5.7 insert with 2 mm round it."),
]: par(n, e, "Fixed constant: " + cm)
D = [
 ("e", "bend_r + 1.5 mm", "Carrier end wall's outer face from the axis."),
 ("z_pb", "cable_t/2 + 0.1 mm", "Display panel's back: 0.1 mm above the ribbon lying under it."),
 ("z_f", "z_pb + d_t1", "Display front face, flush with the carrier's rim (closed)."),
 ("z_ft", "z_f - d_t3 - floor_gap", "Carrier back plate's inside face (closed)."),
 ("z_cb", "z_ft - floor_t", "Carrier's outside back face (closed): it rests on the lid here."),
 ("wi", "d_w/2 + disp_clear", "Display pocket half width."), ("wc", "wi + wall", "Carrier half width."),
 ("y_p1", "-e - wall", "Pocket end at the hinge."), ("y_p0", "y_p1 - d_h - 2*disp_clear", "Pocket's far end."),
 ("y_c0", "y_p0 - wall", "Carrier's far end."),
 ("y_dc", "y_p1 - disp_clear - d_h/2", "Display centre."),
 ("yb1", "y_p1 - 15 mm", "Bezel bosses near the hinge."), ("yb0", "y_p0 + 15 mm", "Bezel bosses at the far end."),
 ("xb_h", "wc + boss_w - 3.6 mm", "Bezel insert centre: 1.6 mm wall and the 2 mm hole radius in from the boss's outside."),
 ("tail_l", "-z_cb", "Hinge stop tail: at swing 90 its end face lands on the lid's top."),
 ("x_ch", "wc + hinge_gap", "Cheek's inner face."), ("wb", "x_ch + cheek_t", "Base half width (cheeks' outer faces)."),
 ("y_b0", "knuckle_r + 2 mm", "Base front."),
 ("z_lu", "z_cb - lid_t", "Lid underside."),
 ("z_bt", "z_lu - top_clear - usb_h", "Pi board top face."), ("z_bb", "z_bt - pcb_t", "Pi board underside."),
 ("z_flt", "z_bb - standoff_h", "Base floor top."), ("z_bot", "z_flt - base_floor", "Base underside."),
 ("y_e", "dsi_bx", "Pi board's left edge: the DSI connector centre falls on Y = 0, under the axis."),
 ("y_be", "y_e - pcb_l", "Pi board's USB and Ethernet edge."),
 ("x_b0", "cable_x - dsi_by", "Pi board's USB-C edge: the DSI connector centre falls on the ribbon's centreline."),
 ("y_h1", "y_e - 3.5 mm", "Pi holes next to the DSI connector."), ("y_h2", "y_e - 61.5 mm", "Pi holes at the far pair."),
 ("x_h1", "x_b0 + 3.5 mm", "Pi holes on the USB-C side."), ("x_h2", "x_b0 + 52.5 mm", "Pi holes on the header side."),
 ("y_b1", "y_be - 3 mm - port_clear - base_wall", "Base rear: the USB and Ethernet overhang the board by 3 mm (drawing)."),
 ("xk", "wb - base_wall - blk/2", "Lid screw blocks X."), ("yk0", "-knuckle_r - 7 mm", "Front lid screw blocks Y: clear of the cheeks."),
 ("yk1", "y_b1 + base_wall + blk/2", "Rear lid screw blocks Y."),
 ("y_usbc", "y_e - 11.2 mm", "USB-C centre along the board (drawing: 3.5 + 7.7)."),
 ("z_usbc", "z_bt + 1.6 mm", "USB-C centre height: 3.2 mm tall (drawing)."),
 ("x_n0", "x_b0 + 2.4 mm - plug_margin", "Rear port notch start: USB 2 at 9 mm, 13.2 mm wide (drawing)."),
 ("x_n1", "x_b0 + 53.55 mm + plug_margin", "Rear port notch end: Ethernet at 45.75 mm, 15.6 mm wide (drawing)."),
]
for n, e, cm in D: par(n, e, "Derived: " + cm)

def sk(name, off=None, plane="XY"): add("sketch.create", plane=plane, name=name, **({"offset": off} if off else {}))
def box(x0, x1, y0, y1): add("sketch.rectangle.two_point", p0=[x0, y0], p1=[x1, y1])
def rect(cx, cy, w, h): add("sketch.rectangle.two_point", p0=[f"({cx}) - ({w})/2", f"({cy}) - ({h})/2"], p1=[f"({cx}) + ({w})/2", f"({cy}) + ({h})/2"])
def circ(cx, cy, d): add("sketch.circle.center", center=[cx, cy], diameter=d)
def ext(name, dist, op=None, body=None, target=None, **kw):
    p = dict(sketch=name, distance=dist, name=name, **kw)
    if body: p["body_name"] = body
    if op: p["operation"] = op; p["targets"] = [target]
    add("solid.extrude", **p)
def fin(): add("sketch.finish")

# ============ carrier (built closed, screen up) ===========================================================
cur[0] = "carrier"
sk("Carrier Shell", "z_cb"); box("-wc", "wc", "y_c0", "-e"); fin(); ext("Carrier Shell", "z_f - z_cb", body="Carrier")
sk("Display Pocket", "z_ft"); box("-wi", "wi", "y_p0", "y_p1"); fin(); ext("Display Pocket", "z_f - z_ft", "cut", target="Carrier")
sk("Display Ledges", "z_ft"); box("fr_w/2 + ledge_clear", "wi", "y_p0", "y_p1"); box("-wi", "-fr_w/2 - ledge_clear", "y_p0", "y_p1"); fin()
ext("Display Ledges", "z_pb - z_ft", "join", target="Carrier")
sk("Bezel Bosses", "z_cb")
for s in ("", "-"):
    for yb in ("yb1", "yb0"):
        box(f"{s}wc" if s == "" else "-wc - boss_w", "wc + boss_w" if s == "" else "-wc", f"{yb} - 4 mm", f"{yb} + 4 mm")
fin(); ext("Bezel Bosses", "z_f - z_cb", "join", target="Carrier")
i = 0
for s in ("", "-"):
    for yb in ("yb1", "yb0"):
        i += 1
        add("solid.hole", position=[f"{s}xb_h", yb, "z_f"], diameter="ins_hole", depth="ins_len + 0.5 mm", type="simple", name=f"Bezel Insert Hole {i}", targets=["Carrier"])
sk("Ribbon Slot", "-cable_t/2 - slot_clear"); box("cable_x - cable_w/2 - slot_clear", "cable_x + cable_w/2 + slot_clear", "-e - wall - 0.5 mm", "-e + 0.5 mm"); fin()
ext("Ribbon Slot", "z_f + cable_t/2 + slot_clear", "cut", target="Carrier")
# hinge tabs: an arm from the end wall to the axis, the knuckle round it, and a stop tail beyond it on the screen side
for side, x0 in (("Right", "wc - tab_t"), ("Left", "-wc")):
    sk(f"{side} Tab Arm", x0, "YZ"); box("-e", "0 mm", "-knuckle_r", "knuckle_r"); fin(); ext(f"{side} Tab Arm", "tab_t", "join", target="Carrier")
    sk(f"{side} Tab Knuckle", x0, "YZ"); circ("0 mm", "0 mm", "2*knuckle_r"); fin(); ext(f"{side} Tab Knuckle", "tab_t", "join", target="Carrier")
    sk(f"{side} Tab Stop", x0, "YZ"); box("0 mm", "tail_l", "0 mm", "knuckle_r"); fin(); ext(f"{side} Tab Stop", "tab_t", "join", target="Carrier")
add("solid.hole", position=["wc", "0 mm", "0 mm"], direction=[-1, 0, 0], diameter="ins_hole", depth="ins_len + 0.5 mm", type="simple", name="Right Hinge Insert Hole", targets=["Carrier"])
add("solid.hole", position=["-wc", "0 mm", "0 mm"], direction=[1, 0, 0], diameter="ins_hole", depth="ins_len + 0.5 mm", type="simple", name="Left Hinge Insert Hole", targets=["Carrier"])
# bezel: clamps the display's glass rim, four M3 x 8 into the bosses
sk("Bezel Plate", "z_f"); box("-wc - boss_w", "wc + boss_w", "y_c0", "-e"); fin(); ext("Bezel Plate", "bezel_t", body="Bezel")
sk("Bezel Window", "z_f"); rect("0 mm", "y_dc", "view_w + 2*bezel_margin", "view_h + 2*bezel_margin"); fin(); ext("Bezel Window", "bezel_t", "cut", target="Bezel")
i = 0
for s in ("", "-"):
    for yb in ("yb1", "yb0"):
        i += 1
        add("solid.hole", position=[f"{s}xb_h", yb, "z_f + bezel_t"], diameter="clear_d", depth="bezel_t", type="simple", name=f"Bezel Screw Hole {i}", targets=["Bezel"])

# ============ base ========================================================================================
cur[0] = "base"
sk("Tray Shell", "z_bot"); box("-wb", "wb", "y_b1", "y_b0"); fin(); ext("Tray Shell", "z_lu - z_bot", body="Base Tray")
sk("Tray Cavity", "z_flt"); box("-wb + base_wall", "wb - base_wall", "y_b1 + base_wall", "y_b0 - base_wall"); fin()
ext("Tray Cavity", "z_lu - z_flt", "cut", target="Base Tray")
sk("Lid Screw Blocks", "z_flt")
for x in ("xk", "-xk"):
    for y in ("yk0", "yk1"): rect(x, y, "blk", "blk")
fin(); ext("Lid Screw Blocks", "z_lu - z_flt", "join", target="Base Tray")
i = 0
for x in ("xk", "-xk"):
    for y in ("yk0", "yk1"):
        i += 1
        add("solid.hole", position=[x, y, "z_lu"], diameter="ins_hole", depth="ins_len + 0.5 mm", type="simple", name=f"Lid Insert Hole {i}", targets=["Base Tray"])
sk("Pi Standoffs", "z_flt")
for x in ("x_h1", "x_h2"):
    for y in ("y_h1", "y_h2"): circ(x, y, "post_d")
fin(); ext("Pi Standoffs", "standoff_h", "join", target="Base Tray")
i = 0
for x in ("x_h1", "x_h2"):
    for y in ("y_h1", "y_h2"):
        i += 1
        add("solid.hole", position=[x, y, "z_bb"], diameter="ins25_hole", depth="ins25_depth", type="simple", name=f"Pi Insert Hole {i}", targets=["Base Tray"])
sk("USB-C Cutout", "-wb - 1 mm", "YZ"); rect("y_usbc", "z_usbc", "8.6 mm + 2*plug_margin", "3.2 mm + 2*plug_margin"); fin()
ext("USB-C Cutout", "base_wall + 1 mm", "cut", target="Base Tray")
sk("Rear Port Notch", "z_bt - plug_margin"); box("x_n0", "x_n1", "y_b1 - 1 mm", "y_b1 + base_wall"); fin()
ext("Rear Port Notch", "z_lu - z_bt + plug_margin", "cut", target="Base Tray")

sk("Lid Plate", "z_lu"); box("-wb", "wb", "y_b1", "y_b0"); fin(); ext("Lid Plate", "lid_t", body="Base Lid")
for side, x0 in (("Right", "x_ch"), ("Left", "-wb")):
    sk(f"{side} Cheek Web", x0, "YZ"); box("-knuckle_r", "knuckle_r", "z_cb", "0 mm"); fin(); ext(f"{side} Cheek Web", "cheek_t", "join", target="Base Lid")
    sk(f"{side} Cheek Knuckle", x0, "YZ"); circ("0 mm", "0 mm", "2*knuckle_r"); fin(); ext(f"{side} Cheek Knuckle", "cheek_t", "join", target="Base Lid")
add("solid.hole", position=["wb", "0 mm", "0 mm"], direction=[-1, 0, 0], diameter="clear_d", depth="cheek_t", type="simple", name="Right Hinge Screw Hole", targets=["Base Lid"])
add("solid.hole", position=["-wb", "0 mm", "0 mm"], direction=[1, 0, 0], diameter="clear_d", depth="cheek_t", type="simple", name="Left Hinge Screw Hole", targets=["Base Lid"])
sk("Lid Ribbon Slot", "z_lu"); rect("cable_x", "0 mm", "cable_w + 2*slot_clear", "cable_t + 2*slot_clear"); fin()
ext("Lid Ribbon Slot", "lid_t", "cut", target="Base Lid")
i = 0
for x in ("xk", "-xk"):
    for y in ("yk0", "yk1"):
        i += 1
        add("solid.hole", position=[x, y, "z_cb"], diameter="clear_d", depth="lid_t", type="counterbore", cb_diameter="head_d + 0.6 mm", cb_depth="3.3 mm",
            name=f"Lid Screw Hole {i}", targets=["Base Lid"])
cur[0] = None

add("solid.move", bodies=["Carrier", "Bezel"], origin=[0, 0, 0], axis=[1, 0, 0], angle="-swing", name="Swing Carrier")
SWING = c[-1]
PF = [("Carrier", "back"), ("Bezel", "back"), ("Base Tray", [0, -40, None]), ("Base Lid", [0, -40, None])]
out = sys.argv[1] if len(sys.argv) > 1 else "build.json"
here = os.path.dirname(os.path.abspath(out))

def print_faces(cmds, swing_deg):
    # carrier and bezel faces are picked in the closed pose and turned by swing
    import math
    a = math.radians(swing_deg)
    def turn(y, z): return [y * math.cos(a) + z * math.sin(a), -y * math.sin(a) + z * math.cos(a)]
    v = VALS
    cmds.append({"command": "body.print_face", "params": {"body": "Carrier", "point": [0] + turn(v["y_c0"] + 1, v["z_cb"])}})  # back face down
    cmds.append({"command": "body.print_face", "params": {"body": "Bezel", "point": [v["wc"] + 1] + turn(v["y_c0"] + 1, v["z_f"] + v["bezel_t"])}})  # front face down
    cmds.append({"command": "body.print_face", "params": {"body": "Base Tray", "point": [v["wb"] - 1, v["y_b1"] + 1, v["z_bot"]]}})
    cmds.append({"command": "body.print_face", "params": {"body": "Base Lid", "point": [v["wb"] - 1, v["y_b1"] + 1, v["z_cb"]]}})  # top face down

# numeric defaults, for the print-face pick points only
VALS = dict(swing=75)
import re
def num(expr, env):
    s = expr.replace(" mm", "").replace(" deg", "")
    return eval(s, {"sqrt": __import__("math").sqrt}, env)
for k in PARAMS:
    VALS[k["params"]["name"]] = num(k["params"]["expression"], VALS)
print_faces(c, VALS["swing"])
add("inspect.interference")
json.dump({"commands": c}, open(out, "w"), indent=1)

x = [k for k in c if k["command"] not in ("inspect.interference", "body.print_face")]
x.append({"command": "parameters.change", "params": {"name": "swing", "expression": "90 deg"}})
def mv(bodies, t): x.append({"command": "solid.move", "params": {"bodies": bodies, "translate": t, "name": "Explode " + bodies[0]}})
mv(["Bezel"], [0, 30, 0]); mv(["Base Lid"], [0, 0, 25]); mv(["Carrier"], [0, 0, 25])
json.dump({"commands": x}, open(out.replace("build.json", "exploded-build.json"), "w"), indent=1)
os.makedirs(os.path.join(here, "subassemblies"), exist_ok=True)
for name, cmds in SUB.items():
    json.dump({"commands": PARAMS + cmds}, open(os.path.join(here, "subassemblies", f"{name}.build.json"), "w"), indent=1)
