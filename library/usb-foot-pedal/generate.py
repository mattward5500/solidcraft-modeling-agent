"""Writes build.json, exploded-build.json and the subassembly scripts for usb-foot-pedal. Edit this, not those.

A Hall-effect USB foot pedal. A pedal arm pivots at its heel on two printed stub axles in slots in the base's cheeks,
held down by two pivot caps. A compression spring between the arm and the base lifts the toe until the arm's tail
rests on a post behind the pivot (the rest angle). Pressing the toe down swings a 6 x 2 mm magnet in a carrier under
the arm towards an Allegro A1324 linear Hall sensor on a bracket on the floor, until the arm meets the head of an
M3 stop screw. The stop screw turns in an insert: its height sets the stop angle. A QT Py RP2040 in a pocket at the
back reads the sensor and talks USB.

  pivot     Base, Pivot Cap L, Pivot Cap R: floor, cheeks, rest post, stop boss, spring seat, board block; the caps
            over the axle slots.
  pedal     Pedal Arm, Magnet Carrier: the arm with its stub axles and spring post; the carrier with the magnet.
  sensing   Sensor Bracket, Board Cover: the sensor's post, and the lid over the QT Py.

World frame: X forward from the pivot axis (heel to toe), Y across, Z up from the table. The pivot axis is X = 0,
Z = zp. The arm is built flat and turned up by rest_angle about the pivot axis. Every fixed part that meets the arm
is placed from the arm's geometry at a named angle: the rest post at rest_angle, the stop boss, sensor and spring
seat at stop_lo, the lowest stop the base allows. The stop screw is the adjustment: stop_angle only says how far it
stands out, so changing it moves nothing that is printed.
"""
import json, sys, os

c = []
SUB = {"pivot": [], "pedal": [], "sensing": []}
cur = [None]
PARAMS = []
def add(cmd, **p):
    k = {"command": cmd, "params": p}; c.append(k)
    if cur[0]: SUB[cur[0]].append(k)
def par(n, e, cm, **kw):
    k = {"command": "parameters.add", "params": dict(name=n, expression=e, comment=cm, **kw)}; c.append(k); PARAMS.append(k)

P = [
 ("arm_l", "200 mm", "Pedal arm length from the pivot to the toe. Range 160 to 240 mm.", True),
 ("aw", "70 mm", "Pedal arm width. Range 60 to 90 mm.", True),
 ("at", "8 mm", "Pedal arm thickness; also the stub axles' diameter. Range 8 to 10 mm.", False),
 ("rest_angle", "15 deg", "Arm angle at rest, held by the spring against the rest post. Range 12 to 18 deg.", True),
 ("stop_angle", "4.5 deg", "Arm angle at full press, set by turning the stop screw. Range 3 to 6 deg.", True),
 ("sensor_gap", "1.5 mm", "Magnet to sensor face at the lowest stop (stop_lo). Range 1 to 3 mm.", True),
 ("ax_clear", "0.15 mm", "Radial gap round each stub axle in its cheek. Range 0.1 to 0.3 mm.", True),
 ("pin_clear", "0.2 mm", "Radial gap round each locating pin. Range 0.1 to 0.3 mm.", False),
]
for n, e, cm, f in P: par(n, e, cm, favorite=f)
for n, e, cm in [
 ("floor_t", "5 mm", "Base floor thickness."), ("zp", "30 mm", "Pivot axis height above the table."),
 ("stop_lo", "3 deg", "Lowest stop the base allows: the stop boss, sensor and spring seat are placed for it."),
 ("tail_l", "15 mm", "Arm tail behind the pivot, to the rest post."),
 ("cheek_t", "8 mm", "Cheek thickness (Y)."), ("cheek_hl", "12 mm", "Cheek half-length (X)."), ("pg", "0.5 mm", "Gap between the arm and each cheek."),
 ("cap_t", "4 mm", "Pivot cap thickness."), ("cap_sx", "8 mm", "Pivot cap screws either side of the axis, along X."),
 ("x_m", "30 mm", "Magnet centre from the pivot, along the arm."), ("car_h", "6 mm", "Magnet carrier height."),
 ("x_s", "70 mm", "Stop screw's contact point from the pivot, along the arm."),
 ("x_k", "120 mm", "Spring post from the pivot, along the arm."), ("kpost_d", "6 mm", "Spring posts' diameter."), ("kpost_h", "6 mm", "Spring posts' height."),
 ("mag_d", "6 mm", "Magnet diameter (hardware/INVENTORY.md 6x2-disc-magnet)."), ("mag_t", "2 mm", "Magnet thickness."),
 ("hs_w", "3.02 mm", "A1324 UA package width (Allegro datasheet)."), ("hs_l", "4.09 mm", "A1324 UA package height."),
 ("hs_t", "1.52 mm", "A1324 UA package thickness."), ("hs_depth", "0.5 mm", "A1324 Hall element below its branded face."),
 ("qt_l", "21.8 mm", "QT Py RP2040 length (Adafruit 4900)."), ("qt_w", "17.8 mm", "QT Py RP2040 width."), ("qt_h", "5.8 mm", "QT Py RP2040 height with its USB-C."),
 ("ins_hole", "4.0 mm", "M3 x 5.7 insert hole (hardware/INVENTORY.md)."), ("ins_len", "5.7 mm", "M3 x 5.7 insert length."),
 ("clear_d", "3.4 mm", "M3 clearance, normal (ISO 273)."), ("head_d", "5.5 mm", "M3 ISO 4762 head diameter."), ("head_h", "3 mm", "M3 ISO 4762 head height."),
]: par(n, e, "Fixed constant: " + cm)
D = [
 ("h", "at/2", "Half the arm's thickness."),
 ("ax_r", "at/2", "Stub axle radius."), ("cy0", "aw/2 + pg", "Cheeks' inner faces (Y)."), ("cy1", "cy0 + cheek_t", "Cheeks' outer faces (Y)."),
 ("zc", "zp + 10 mm", "Cheek tops."), ("fy", "cy1 + 2 mm", "Floor half-width."), ("fx0", "-65 mm", "Floor's back end."), ("fx1", "arm_l + 10 mm", "Floor's front end."),
 ("cb_d", "head_d + 0.6 mm", "Counterbore for an M3 head."),
 # rest post: under the tail's back corner at rest_angle
 ("rp_x", "-tail_l*cos(rest_angle) + h*sin(rest_angle)", "Rest post's front edge: under the tail's back corner at rest."),
 ("rp_z", "zp - tail_l*sin(rest_angle) - h*cos(rest_angle)", "Rest post's top: the tail's back corner at rest."),
 # stop: the arm's underside at x_s, at the lowest stop
 ("xs_w", "x_s", "Stop screw's world X."),
 ("zu_lo", "zp + (xs_w - head_d/2)*tan(stop_lo) - h/cos(stop_lo)", "Arm underside over the stop head's back edge (nearest the pivot) at stop_lo."),
 ("z_sb", "zu_lo - head_h - 0.5 mm", "Stop boss top: at stop_lo the screw stands 0.5 mm out."),
 ("stop_p", "zp + (xs_w - head_d/2)*tan(stop_angle) - h/cos(stop_angle) - head_h - z_sb", "How far the stop screw's head stands above the boss for stop_angle: the arm meets the head's back edge."),
 # sensor: the magnet's face at the lowest stop, less sensor_gap
 ("zm_lo", "zp + x_m*sin(stop_lo) - (h + car_h)*cos(stop_lo)", "Magnet face's height at stop_lo."),
 ("z_hs", "zm_lo - sensor_gap", "Sensor's branded face: the bracket's top."),
 ("xm_w", "x_m*cos(stop_lo) + (h + car_h)*sin(stop_lo)", "Magnet's world X at stop_lo: the sensor's X."),
 # spring seat: 3 mm below the arm post's tip at the lowest stop
 ("zk_tip", "zp + x_k*sin(stop_lo) - (h + kpost_h)*cos(stop_lo)", "Arm spring post's tip at stop_lo."),
 ("z_kb", "zk_tip - 3 mm - kpost_h", "Spring seat boss's top."),
 ("xk_w", "x_k*cos((rest_angle + stop_lo)/2) + h*sin((rest_angle + stop_lo)/2)", "Spring seat's world X: under the arm post at mid travel."),
 # board block
 ("bb_x0", "-62 mm", "Board block's back end."), ("bb_x1", "-28 mm", "Board block's front end."), ("bb_hy", "18 mm", "Board block half-width."),
 ("bb_h", "qt_h + 2 mm", "Board pocket depth: 2 mm over the board's top."), ("bc_t", "3 mm", "Board cover thickness."),
 ("bb_sx", "-45 mm", "Board cover screws' X."), ("bb_sy", "14 mm", "Board cover screws either side of the centre."),
 ("qt_x0", "bb_x0 + 2 mm", "Board pocket's back end, 2 mm in from the block's back wall."),
 ("br_hw", "5 mm", "Sensor bracket post half-size."), ("brf_hx", "12 mm", "Sensor bracket foot half-length (X)."), ("brf_hy", "8 mm", "Sensor bracket foot half-width."),
 ("brf_t", "3 mm", "Sensor bracket foot thickness."), ("brp_dx", "9 mm", "Sensor bracket pins either side of the post, along X."),
 ("sb_d", "10 mm", "Stop boss diameter."), ("seat_d", "12 mm", "Spring seat boss diameter."), ("pin_d", "3 mm", "Locating pin diameter."),
 ("fcb", "3.3 mm", "Counterbore under the floor for the bracket screw's head."),
 ("car_x0", "x_m - 6 mm", "Carrier's back end (arm frame)."), ("car_x1", "x_m + 11 mm", "Carrier's front end."), ("car_hy", "8 mm", "Carrier half-width."),
 ("car_sx", "x_m + 7 mm", "Carrier screw and pin X (arm frame)."), ("car_cb", "car_h - (8 mm - 5 mm)", "Carrier counterbore: an M3 x 8 keeps 5 mm in the arm."),
]
for n, e, cm in D: par(n, e, "Derived: " + cm)

def sk(name, z=None, plane="XY"): add("sketch.create", plane=plane, name=name, **({"offset": z} if z else {}))
def box(x0, x1, y0, y1): add("sketch.rectangle.two_point", p0=[x0, y0], p1=[x1, y1])
def rect(cx, cy, w, h_): add("sketch.rectangle.two_point", p0=[f"({cx}) - ({w})/2", f"({cy}) - ({h_})/2"], p1=[f"({cx}) + ({w})/2", f"({cy}) + ({h_})/2"])
def circ(cx, cy, d): add("sketch.circle.center", center=[cx, cy], diameter=d)
def ext(sketch, dist, body=None, op="join", target=None, **kw):
    if body: add("solid.extrude", sketch=sketch, distance=dist, name=sketch, body_name=body, **kw)
    else: add("solid.extrude", sketch=sketch, distance=dist, operation=op, targets=[target], name=sketch, **kw)
def hole(name, pos, d, depth, target, direction=None, **kw):
    add("solid.hole", position=pos, diameter=d, depth=depth, type=kw.pop("type", "simple"), name=name, targets=[target], **({"direction": direction} if direction else {}), **kw)

SIDES = [("L", "-"), ("R", "")]
def ysgn(s, v): return f"-({v})" if s == "-" else v

# ============ pivot =====================================================================================
cur[0] = "pivot"
sk("Floor", "0 mm"); box("fx0", "fx1", "-fy", "fy"); add("sketch.finish"); ext("Floor", "floor_t", body="Base")
sk("Cheeks", "floor_t")
for _, s in SIDES: box("-cheek_hl", "cheek_hl", ysgn(s, "cy0"), ysgn(s, "cy1"))
add("sketch.finish"); ext("Cheeks", "zc - floor_t", target="Base")
# axle hole and the slot above it, through each cheek (XZ sketch: sketch y is -Z, offset along Y)
for _, s in SIDES:
    sk(f"Axle Slot {s or '+'}", ysgn(s, "cy0") if s else "cy0", "XZ")
    circ("0 mm", "-zp", "2*(ax_r + ax_clear)")
    box("-(ax_r + ax_clear)", "ax_r + ax_clear", "-zp", "-zc - 1 mm")
    add("sketch.finish")
    ext(f"Axle Slot {s or '+'}", "cheek_t", op="cut", target="Base", direction="negative" if s else "positive")
for _, s in SIDES:
    for sx in ("-", ""):
        hole(f"Cap Insert Hole {s or '+'}{sx or '+'}", [f"{sx}cap_sx" if sx else "cap_sx", ysgn(s, "(cy0 + cy1)/2"), "zc"], "ins_hole", "ins_len + 0.8 mm", "Base")
sk("Rest Post", "floor_t"); box("rp_x", "rp_x + 6 mm", "-10 mm", "10 mm"); add("sketch.finish"); ext("Rest Post", "rp_z - floor_t", target="Base")
sk("Stop Boss", "floor_t"); circ("xs_w", "0 mm", "sb_d"); add("sketch.finish"); ext("Stop Boss", "z_sb - floor_t", target="Base")
hole("Stop Insert Hole", ["xs_w", "0 mm", "z_sb"], "ins_hole", "ins_len + 0.3 mm", "Base")
hole("Stop Screw Clearance", ["xs_w", "0 mm", "z_sb - ins_len - 0.3 mm"], "clear_d", "6 mm", "Base")
sk("Spring Seat", "floor_t"); circ("xk_w", "0 mm", "seat_d"); add("sketch.finish"); ext("Spring Seat", "z_kb - floor_t", target="Base")
sk("Seat Post", "z_kb"); circ("xk_w", "0 mm", "kpost_d"); add("sketch.finish"); ext("Seat Post", "kpost_h", target="Base")
# bracket: pins up from the floor, a counterbored screw hole up through it
sk("Bracket Pins", "floor_t")
for sx in ("-", ""): circ(f"xm_w {sx if sx else '+'} brp_dx", "0 mm", "pin_d")
add("sketch.finish"); ext("Bracket Pins", "2 mm", target="Base")
hole("Bracket Screw Hole", ["xm_w", "0 mm", "0 mm"], "clear_d", "floor_t", "Base", [0, 0, 1], type="counterbore", cb_diameter="cb_d", cb_depth="fcb")
# board block with the QT Py pocket, a USB-C opening at the back and a wire slot at the front
sk("Board Block", "floor_t"); box("bb_x0", "bb_x1", "-bb_hy", "bb_hy"); add("sketch.finish"); ext("Board Block", "bb_h", target="Base")
sk("Board Pocket", "floor_t + bb_h"); box("qt_x0", "qt_x0 + qt_l + 0.4 mm", "-(qt_w/2 + 0.2 mm)", "qt_w/2 + 0.2 mm"); add("sketch.finish")
ext("Board Pocket", "bb_h", op="cut", target="Base", direction="negative")
sk("USB Opening", "bb_x0", "YZ"); rect("0 mm", "floor_t + 3 mm", "11 mm", "5 mm"); add("sketch.finish")
ext("USB Opening", "2 mm", op="cut", target="Base")
sk("Wire Slot", "qt_x0 + qt_l + 0.4 mm", "YZ"); box("-4 mm", "4 mm", "floor_t + bb_h - 4 mm", "floor_t + bb_h"); add("sketch.finish")
ext("Wire Slot", "bb_x1 - qt_x0 - qt_l - 0.4 mm", op="cut", target="Base")
for i, s in enumerate(("-", "")):
    hole(f"Cover Insert Hole {i+1}", ["bb_sx", ysgn(s, "bb_sy"), "floor_t + bb_h"], "ins_hole", "ins_len + 0.3 mm", "Base")
# Pivot caps: over each cheek, a tongue down the slot to just above the axle
for nm, s in SIDES:
    b = f"Pivot Cap {nm}"
    sk(f"{b} Plate", "zc"); box("-cheek_hl", "cheek_hl", ysgn(s, "cy0"), ysgn(s, "cy1")); add("sketch.finish"); ext(f"{b} Plate", "cap_t", body=b)
    sk(f"{b} Tongue", "zp + ax_r + 0.3 mm"); box("-(ax_r + ax_clear) + 0.1 mm", "ax_r + ax_clear - 0.1 mm", ysgn(s, "cy0"), ysgn(s, "cy1")); add("sketch.finish")
    ext(f"{b} Tongue", "zc - zp - ax_r - 0.3 mm", target=b)
    for sx in ("-", ""):
        hole(f"{b} Screw Hole {sx or '+'}", [f"{sx}cap_sx" if sx else "cap_sx", ysgn(s, "(cy0 + cy1)/2"), "zc + cap_t"], "clear_d", "cap_t", b)

# ============ pedal =====================================================================================
cur[0] = "pedal"
sk("Arm Plate", "zp - h"); box("-tail_l", "arm_l", "-aw/2", "aw/2"); add("sketch.finish"); ext("Arm Plate", "at", body="Pedal Arm")
for _, s in SIDES:
    sk(f"Stub Axle {s or '+'}", ysgn(s, "aw/2") if s else "aw/2", "XZ"); circ("0 mm", "-zp", "2*ax_r"); add("sketch.finish")
    ext(f"Stub Axle {s or '+'}", "pg + cheek_t", target="Pedal Arm", direction="negative" if s else "positive")
sk("Arm Spring Post", "zp - h"); circ("x_k", "0 mm", "kpost_d"); add("sketch.finish")
ext("Arm Spring Post", "kpost_h", target="Pedal Arm", direction="negative")
hole("Carrier Insert Hole", ["car_sx", "-4 mm", "zp - h"], "ins_hole", "ins_len + 0.3 mm", "Pedal Arm", [0, 0, 1])
hole("Carrier Pin Hole", ["car_sx", "4 mm", "zp - h"], "pin_d + 2*pin_clear", "2.5 mm", "Pedal Arm", [0, 0, 1])
# Magnet Carrier, built under the flat arm
sk("Carrier Block", "zp - h - car_h"); box("car_x0", "car_x1", "-car_hy", "car_hy"); add("sketch.finish")
ext("Carrier Block", "car_h", body="Magnet Carrier")
hole("Magnet Pocket", ["x_m", "0 mm", "zp - h - car_h"], "mag_d + 0.2 mm", "mag_t + 0.1 mm", "Magnet Carrier", [0, 0, 1])
hole("Carrier Screw Hole", ["car_sx", "-4 mm", "zp - h - car_h"], "clear_d", "car_h", "Magnet Carrier", [0, 0, 1], type="counterbore", cb_diameter="cb_d", cb_depth="car_cb")
sk("Carrier Pin", "zp - h"); circ("car_sx", "4 mm", "pin_d"); add("sketch.finish"); ext("Carrier Pin", "2 mm", target="Magnet Carrier")
add("solid.move", bodies=["Pedal Arm", "Magnet Carrier"], origin=["0 mm", "0 mm", "zp"], axis=[0, -1, 0], angle="rest_angle", name="Rest Angle")

# ============ sensing ===================================================================================
cur[0] = "sensing"
sk("Bracket Foot", "floor_t"); box("xm_w - brf_hx", "xm_w + brf_hx", "-brf_hy", "brf_hy"); add("sketch.finish")
ext("Bracket Foot", "brf_t", body="Sensor Bracket")
sk("Bracket Post", "floor_t + brf_t"); box("xm_w - br_hw", "xm_w + br_hw", "-br_hw", "br_hw"); add("sketch.finish")
ext("Bracket Post", "z_hs - floor_t - brf_t", target="Sensor Bracket")
sk("Sensor Pocket", "z_hs"); rect("xm_w", "0 mm", "hs_l + 0.3 mm", "hs_w + 0.3 mm"); add("sketch.finish")
ext("Sensor Pocket", "hs_t", op="cut", target="Sensor Bracket", direction="negative")
sk("Lead Slot", "z_hs"); box("xm_w - (hs_l + 0.3 mm)/2 - 1.6 mm", "xm_w - (hs_l + 0.3 mm)/2", "-(hs_w + 0.3 mm)/2", "(hs_w + 0.3 mm)/2"); add("sketch.finish")
ext("Lead Slot", "z_hs - floor_t", op="cut", target="Sensor Bracket", direction="negative")
hole("Bracket Insert Hole", ["xm_w", "0 mm", "floor_t"], "ins_hole", "ins_len + 0.8 mm", "Sensor Bracket", [0, 0, 1])
for sx in ("-", ""):
    hole(f"Bracket Pin Hole {sx or '+'}", [f"xm_w {sx if sx else '+'} brp_dx", "0 mm", "floor_t"], "pin_d + 2*pin_clear", "2.5 mm", "Sensor Bracket", [0, 0, 1])
sk("Cover Plate", "floor_t + bb_h"); box("bb_x0", "bb_x1", "-bb_hy", "bb_hy"); add("sketch.finish")
ext("Cover Plate", "bc_t", body="Board Cover")
for i, s in enumerate(("-", "")):
    hole(f"Cover Screw Hole {i+1}", ["bb_sx", ysgn(s, "bb_sy"), "floor_t + bb_h + bc_t"], "clear_d", "bc_t", "Board Cover")
cur[0] = None

# print faces: numeric points on each face at the defaults; the face keeps its name as parameters change
PF = {"Base": [100, 20, 0], "Pivot Cap L": [0, -39.5, 44], "Pivot Cap R": [0, 39.5, 44],
      "Pedal Arm": [95.557, 0, 59.746],          # top face: printed upside down
      "Magnet Carrier": [40.259, 5, 30.435],     # bottom face, the magnet pocket's side
      "Sensor Bracket": [35.482, 5, 5], "Board Cover": [-40, 0, 15.8]}
for body, pt in PF.items(): add("body.print_face", body=body, point=pt)
add("inspect.interference")
out = sys.argv[1] if len(sys.argv) > 1 else "build.json"
here = os.path.dirname(os.path.abspath(out))
json.dump({"commands": c}, open(out, "w"), indent=1)
x = [k for k in c if k["command"] not in ("inspect.interference", "body.print_face")]
def mv(bodies, t): x.append({"command": "solid.move", "params": {"bodies": bodies, "translate": t, "name": "Explode " + bodies[0]}})
mv(["Pedal Arm"], [0, 0, 60]); mv(["Magnet Carrier"], [0, 0, 35]); mv(["Pivot Cap L"], [0, -30, 30]); mv(["Pivot Cap R"], [0, 30, 30])
mv(["Board Cover"], [0, 0, 25]); mv(["Sensor Bracket"], [0, 0, 12])
json.dump({"commands": x}, open(out.replace("build.json", "exploded-build.json"), "w"), indent=1)
os.makedirs(os.path.join(here, "subassemblies"), exist_ok=True)
for name, cmds in SUB.items():
    json.dump({"commands": PARAMS + cmds}, open(os.path.join(here, "subassemblies", f"{name}.build.json"), "w"), indent=1)
