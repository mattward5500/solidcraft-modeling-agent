"""Writes build.json, exploded-build.json and the subassembly scripts for motorized-display-turntable. Edit this, not those.

A slow display turntable: a NEMA 17 under a motor mount drives a printed 14 tooth pinion, which turns a 70 tooth gear
on a hub. The hub carries a 608 bearing in a pocket in its underside and rides on a printed stub axle on the base's
centre column. The platter lifts off the hub: a spigot locates it, a drive pin turns it, and gravity holds it.

  drive     Base, Motor Mount, Pinion: the base's floor, centre column, stub axle and two motor posts; the mount plate the
            motor hangs from; the pinion on the motor's D shaft.
  hub       Hub: the 70 tooth gear, the bearing pocket, the riser, the spigot and the drive pin.
  platter   Platter: a disc with the spigot pocket and the drive pin's hole in its underside.

The gears are a fixed pair (module 1.5, 14 and 70 teeth, 20 degree involute, 0.1 mm backlash) whose outlines
gear.py computes; to change them, change the constants below and rerun. The turntable axis is X = Y = 0 and the
table is Z = 0. The platter sits on the hub above everything else, so platter_d and platter_t move nothing below it:
the gear mesh, the hub, the motor mount and the base stay as they are.
"""
import json, sys, os
from math import pi
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gear

GM, Z_HUB, Z_PIN, BACKLASH = 1.5, 70, 14, 0.1
HUB_PTS, _ = gear.outline(GM, Z_HUB, backlash=BACKLASH)
PIN_PTS, _ = gear.outline(GM, Z_PIN, backlash=BACKLASH, phase=pi / Z_PIN)   # a gap faces the hub
r5 = lambda pts: [(round(x, 5), round(y, 5)) for x, y in pts]
HUB_PTS, PIN_PTS = r5(HUB_PTS), r5(PIN_PTS)

c = []
SUB = {"drive": [], "hub": [], "platter": []}
cur = [None]
PARAMS = []
def add(cmd, **p):
    k = {"command": cmd, "params": p}; c.append(k)
    if cur[0]: SUB[cur[0]].append(k)
def par(n, e, cm, **kw):
    k = {"command": "parameters.add", "params": dict(name=n, expression=e, comment=cm, **kw)}; c.append(k); PARAMS.append(k)

P = [
 ("platter_d", "160 mm", "Platter diameter. Range 100 to 250 mm.", True),
 ("platter_t", "6 mm", "Platter thickness: 3 mm of skin over the spigot pocket at the least. Range 6 to 10 mm.", True),
 ("base_w", "150 mm", "Base floor size across Y, and its -X half-length. Range 120 to 200 mm.", True),
 ("floor_t", "4 mm", "Base floor thickness. Range 3 to 6 mm.", False),
 ("mp_t", "4 mm", "Motor mount plate thickness. Range 4 to 6 mm.", False),
 ("brg_clear", "0.05 mm", "Radial gap round the 608 in the hub's pocket (a snug push fit). Range 0 to 0.15 mm.", True),
 ("axle_clear", "0.05 mm", "Radial gap between the stub axle and the 608's bore. Range 0 to 0.15 mm.", False),
 ("shaft_clear", "0.05 mm", "Gap round the motor's D shaft in the pinion (a press fit). Range 0 to 0.15 mm.", True),
 ("spig_clear", "0.15 mm", "Radial gap round the hub's spigot in the platter. Range 0.1 to 0.3 mm.", False),
 ("pin_clear", "0.2 mm", "Radial gap round each locating pin: the platter's drive pin and the motor mount's pins. Range 0.1 to 0.3 mm.", False),
]
for n, e, cm, f in P: par(n, e, cm, favorite=f)
for n, e, cm in [
 ("gm", f"{GM} mm", f"Gear module (both gears; generator constant)."), ("z_hub", f"{Z_HUB}", "Hub gear teeth (generator constant)."),
 ("z_pin", f"{Z_PIN}", "Pinion teeth (generator constant)."), ("gf", "8 mm", "Gear face width."),
 ("motor_s", "42 mm", "NEMA 17 body (Adafruit 324: 42 mm square)."), ("motor_hole_p", "31 mm", "Motor hole square, M3 (Adafruit 324)."),
 ("motor_len", "34 mm", "Motor body length (assumed, as motorized-camera-slider)."), ("boss_d", "22 mm", "Motor pilot boss diameter (NEMA 17, assumed)."),
 ("shaft_d", "5 mm", "Motor shaft diameter (Adafruit 324)."), ("shaft_l", "24 mm", "Motor shaft length from its front face (Adafruit 324)."),
 ("flat_d", "4.5 mm", "Across the shaft's flat (assumed: a 0.5 mm flat)."),
 ("brg_od", "22 mm", "608 outer diameter (hardware/INVENTORY.md)."), ("brg_id", "8 mm", "608 bore."), ("brg_w", "7 mm", "608 width."),
 ("brg_d1", "11.2 mm", "608 inner ring shoulder (hardware/INVENTORY.md): the spacer stays inside it."),
 ("ins_hole", "4.0 mm", "M3 x 5.7 insert hole (hardware/INVENTORY.md)."), ("ins_len", "5.7 mm", "M3 x 5.7 insert length."),
 ("clear_d", "3.4 mm", "M3 clearance, normal (ISO 273)."),
]: par(n, e, "Fixed constant: " + cm, **({"unit": ""} if n.startswith("z_") else {}))
D = [
 ("cd", "gm*(z_hub + z_pin)/2", "Gear centre distance: the motor axis X."),
 ("gx0", "0 mm", "Turntable axis X (the hub gear's centre)."),
 ("col_r", "15 mm", "Centre column radius."), ("riser_r", "15 mm", "Hub riser radius."),
 ("z_ft", "floor_t", "Floor top."),
 ("z_mpb", "z_ft + 2 mm + motor_len", "Motor mount plate's underside, the motor's front face: 2 mm of room under the motor."),
 ("z_mp", "z_mpb + mp_t", "Motor mount plate's top."),
 ("z_st", "z_mpb + shaft_l", "Motor shaft's top."),
 ("z_g0", "z_st - gf", "Gear zone bottom: the pinion's top is level with the shaft's top."),
 ("z_p0", "z_mp + 1 mm", "Pinion's underside, 1 mm over the mount plate."),
 ("pin_hub_d", "14 mm", "Pinion hub diameter below its teeth."),
 ("z_bb", "z_g0", "608 bottom: flush with the hub's underside."),
 ("z_ct", "z_bb - 0.5 mm", "Centre column's top: the 0.5 mm spacer lifts the bearing's inner ring off it."),
 ("z_pl", "z_st + 2 mm", "Platter's underside: 2 mm above the shaft's top."),
 ("spig_d", "20 mm", "Hub spigot diameter."), ("spig_h", "2.5 mm", "Hub spigot and drive pin height."),
 ("dpin_d", "4 mm", "Drive pin diameter."), ("dpin_r", "12.5 mm", "Drive pin's distance from the axis."),
 ("post_s", "12 mm", "Motor post size."), ("post_y", "motor_s/2 + 2 mm + post_s/2", "Motor posts either side of the motor axis."),
 ("mpin_d", "3 mm", "Motor mount locating pin diameter."), ("mpin_dx", "3 mm", "Locating pins' offset from the post centre, along +X."),
 ("mscr_dx", "-2.5 mm", "Post screws' offset from the post centre, along X."),
 ("fx1", "max(base_w/2, cd + motor_s/2 + 6 mm)", "Floor's +X end: past the motor."),
 ("mp_x0", "cd - motor_s/2 - 2 mm", "Motor mount plate -X edge."), ("mp_x1", "cd + motor_s/2 + 2 mm", "Motor mount plate +X edge."),
 ("mp_hy", "post_y + post_s/2", "Motor mount plate half-width."),
 ("fr", "shaft_d/2 + shaft_clear", "Pinion bore radius."), ("ff", "flat_d - shaft_d/2 + shaft_clear", "Pinion bore flat's distance from the axis."),
]
for n, e, cm in D: par(n, e, "Derived: " + cm)

def sk(name, z=None, plane="XY"): add("sketch.create", plane=plane, name=name, **({"offset": z} if z else {}))
def box(x0, x1, y0, y1): add("sketch.rectangle.two_point", p0=[x0, y0], p1=[x1, y1])
def circ(cx, cy, d): add("sketch.circle.center", center=[cx, cy], diameter=d)
def ext(sketch, dist, body=None, op="join", target=None, **kw):
    if body: add("solid.extrude", sketch=sketch, distance=dist, name=sketch, body_name=body, **kw)
    else: add("solid.extrude", sketch=sketch, distance=dist, operation=op, targets=[target], name=sketch, **kw)
def hole(name, pos, d, depth, target, direction=None, **kw):
    add("solid.hole", position=pos, diameter=d, depth=depth, type="simple", name=name, targets=[target], **({"direction": direction} if direction else {}), **kw)
def gear_sketch(name, z, cx, pts):
    sk(name, z); add("sketch.line", closed=True, points=[[f"{cx} + ({x} mm)", f"gx0 + ({y} mm)"] for x, y in pts]); add("sketch.finish")

POSTS = [("cd", "-post_y"), ("cd", "post_y")]
MSCR = [(f"cd + ({a}motor_hole_p/2)", f"{b}motor_hole_p/2") for a in ("-", "") for b in ("-", "")]

# ============ drive =====================================================================================
cur[0] = "drive"
sk("Floor", "0 mm"); box("-base_w/2", "fx1", "-base_w/2", "base_w/2"); add("sketch.finish")
ext("Floor", "floor_t", body="Base")
sk("Centre Column", "z_ft"); circ("0 mm", "0 mm", "2*col_r"); add("sketch.finish")
ext("Centre Column", "z_ct - z_ft", target="Base")
sk("Inner Race Spacer", "z_ct"); circ("0 mm", "0 mm", "brg_d1 - 0.2 mm"); add("sketch.finish")
ext("Inner Race Spacer", "z_bb - z_ct", target="Base")
sk("Stub Axle", "z_bb"); circ("0 mm", "0 mm", "brg_id - 2*axle_clear"); add("sketch.finish")
ext("Stub Axle", "brg_w - 0.5 mm", target="Base")
sk("Motor Posts", "z_ft")
for x, y in POSTS: box(f"{x} - post_s/2", f"{x} + post_s/2", f"{y} - post_s/2", f"{y} + post_s/2")
add("sketch.finish"); ext("Motor Posts", "z_mpb - z_ft", target="Base")
sk("Post Pins", "z_mpb")
for x, y in POSTS: circ(f"{x} + mpin_dx", y, "mpin_d")
add("sketch.finish"); ext("Post Pins", "2 mm", target="Base")
for i, (x, y) in enumerate(POSTS):
    hole(f"Post Insert Hole {i+1}", [f"{x} + mscr_dx", y, "z_mpb"], "ins_hole", "ins_len + 0.8 mm", "Base")
# Motor Mount: the plate the motor hangs from, on the two posts
sk("Mount Plate", "z_mpb"); box("mp_x0", "mp_x1", "-mp_hy", "mp_hy"); add("sketch.finish")
ext("Mount Plate", "mp_t", body="Motor Mount")
hole("Boss Hole", ["cd", "0 mm", "z_mp"], "boss_d + 0.4 mm", "mp_t", "Motor Mount")
for i, (x, y) in enumerate(MSCR): hole(f"Motor Screw Hole {i+1}", [x, y, "z_mp"], "clear_d", "mp_t", "Motor Mount")
for i, (x, y) in enumerate(POSTS):
    hole(f"Post Screw Hole {i+1}", [f"{x} + mscr_dx", y, "z_mp"], "clear_d", "mp_t", "Motor Mount")
    hole(f"Post Pin Hole {i+1}", [f"{x} + mpin_dx", y, "z_mp"], "mpin_d + 2*pin_clear", "mp_t", "Motor Mount")
# Pinion: teeth level with the shaft's top, a hub below them, a D bore
gear_sketch("Pinion Teeth", "z_g0", "cd", PIN_PTS); ext("Pinion Teeth", "gf", body="Pinion")
sk("Pinion Hub", "z_p0"); circ("cd", "0 mm", "pin_hub_d"); add("sketch.finish")
ext("Pinion Hub", "z_g0 - z_p0", target="Pinion")
sk("Pinion Bore", "z_p0")
add("sketch.arc.three_point", start=["cd + ff", "sqrt(fr^2 - ff^2)"], end=["cd + ff", "-sqrt(fr^2 - ff^2)"], through=["cd - fr", "0 mm"])
add("sketch.line", points=[["cd + ff", "-sqrt(fr^2 - ff^2)"], ["cd + ff", "sqrt(fr^2 - ff^2)"]])
add("sketch.finish"); ext("Pinion Bore", "z_st - z_p0", op="cut", target="Pinion")

# ============ hub =======================================================================================
cur[0] = "hub"
gear_sketch("Hub Gear", "z_g0", "gx0", HUB_PTS); ext("Hub Gear", "gf", body="Hub")
hole("Bearing Pocket", ["0 mm", "0 mm", "z_g0"], "brg_od + 2*brg_clear", "brg_w", "Hub", [0, 0, 1])
sk("Hub Riser", "z_st"); circ("0 mm", "0 mm", "2*riser_r"); add("sketch.finish")
ext("Hub Riser", "z_pl - z_st", target="Hub")
sk("Spigot", "z_pl"); circ("0 mm", "0 mm", "spig_d"); circ("dpin_r", "0 mm", "dpin_d"); add("sketch.finish")
ext("Spigot", "spig_h", target="Hub")

# ============ platter ===================================================================================
cur[0] = "platter"
sk("Platter Disc", "z_pl"); circ("0 mm", "0 mm", "platter_d"); add("sketch.finish")
ext("Platter Disc", "platter_t", body="Platter")
hole("Spigot Pocket", ["0 mm", "0 mm", "z_pl"], "spig_d + 2*spig_clear", "spig_h + 0.5 mm", "Platter", [0, 0, 1])
hole("Drive Pin Hole", ["dpin_r", "0 mm", "z_pl"], "dpin_d + 2*pin_clear", "spig_h + 0.5 mm", "Platter", [0, 0, 1])
cur[0] = None

PF = {"Base": [-50, 0, 0], "Motor Mount": [42, 0, 40], "Pinion": [63, 6.5, 45], "Hub": [0, 30, 56], "Platter": [0, 50, 72]}
for body, pt in PF.items(): add("body.print_face", body=body, point=pt)
add("inspect.interference")
out = sys.argv[1] if len(sys.argv) > 1 else "build.json"
here = os.path.dirname(os.path.abspath(out))
json.dump({"commands": c}, open(out, "w"), indent=1)
x = [k for k in c if k["command"] not in ("inspect.interference", "body.print_face")]
def mv(bodies, t): x.append({"command": "solid.move", "params": {"bodies": bodies, "translate": t, "name": "Explode " + bodies[0]}})
mv(["Platter"], [0, 0, 70]); mv(["Hub"], [0, 0, 35]); mv(["Pinion"], [0, 0, 25]); mv(["Motor Mount"], [0, 0, 10])
json.dump({"commands": x}, open(out.replace("build.json", "exploded-build.json"), "w"), indent=1)
os.makedirs(os.path.join(here, "subassemblies"), exist_ok=True)
for name, cmds in SUB.items():
    json.dump({"commands": PARAMS + cmds}, open(os.path.join(here, "subassemblies", f"{name}.build.json"), "w"), indent=1)
