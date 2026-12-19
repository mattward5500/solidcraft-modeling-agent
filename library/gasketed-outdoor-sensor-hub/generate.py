"""Writes build.json, exploded-build.json and the subassembly scripts for gasketed-outdoor-sensor-hub. Edit this, not those.

A printed sensor housing whose lid seals on a cord gasket: a box with a flanged rim carrying a gasket channel, a lid
that is located by a lip inside the cavity and screwed down through ears outside the seal line, an M16 x 1.5 cable
gland through the box's +X end wall, and a removable sensor tray screwed to four floor pillars.

The seal: 0.139 in (3.53 mm) round silicone cord lies in a channel cut into the rim's top. The channel's depth and
width come from a static axial (face) seal gland table for that cord, so tightening the lid down until it bears on the
rim's two lands (the compression stops) squeezes the cord by cord_d - groove_d every time. The channel and its lands
are offsets from the cavity wall, so they keep their section when the housing is resized. No weather resistance is
claimed: the seal has not been tested.

The cavity is the datum: X and Y centred on it, Z = 0 on the box's underside. The gland's axis is a fixed height above
the floor, so resizing the housing moves it with the +X wall and leaves its height alone.

World frame: X along the housing (+X gland end), Y across it, Z up.
"""
import json, sys, os

c = []
SUB = {"box": [], "lid": [], "tray": []}
cur = [None]
PARAMS = []
def add(cmd, **p):
    k = {"command": cmd, "params": p}; c.append(k)
    if cur[0]: SUB[cur[0]].append(k)
def par(n, e, cm, **kw):
    k = {"command": "parameters.add", "params": dict(name=n, expression=e, comment=cm, **kw)}; c.append(k); PARAMS.append(k)

P = [
 ("in_l", "100 mm", "Cavity length along X. Range 80 to 160 mm.", True),
 ("in_w", "70 mm", "Cavity width along Y. Range 60 to 120 mm.", True),
 ("in_h", "50 mm", "Cavity depth, floor top to rim top. Range 45 to 90 mm.", True),
 ("floor_t", "3 mm", "Floor thickness. Range 3 to 5 mm.", False),
 ("land", "2 mm", "Rim land each side of the gasket channel: the lid's compression stops. Range 2 to 3 mm.", True),
 ("rim_h", "8 mm", "Height of the rim flange below its top. Range 8 to 10 mm.", False),
 ("lid_t", "4 mm", "Lid plate thickness. Range 4 to 6 mm.", False),
 ("lip_h", "3 mm", "Depth of the lid's locating lip inside the cavity. Range 3 to 5 mm.", False),
 ("lip_clear", "0.3 mm", "Gap from the lid's lip to the cavity wall. Range 0.2 to 0.5 mm.", False),
 ("tray_z", "8 mm", "Pillar height: the tray's underside above the floor. Range 8 to 12 mm.", True),
 ("tray_t", "3 mm", "Tray thickness. Range 3 to 4 mm.", False),
 ("bp_x", "40 mm", "Board hole spacing along X on the tray (set to your sensor board). Range 20 to 50 mm.", True),
 ("bp_y", "25 mm", "Board hole spacing along Y on the tray (set to your sensor board). Range 15 to 30 mm.", True),
]
for n, e, cm, f in P: par(n, e, cm, favorite=f)
for n, e, cm in [
 ("wall_t", "3 mm", "Wall thickness: the gland's 8 mm thread holds the wall and its lock nut (assumed 5 mm) together."),
 ("r_in", "6 mm", "Cavity corner radius."),
 ("cord_d", "3.53 mm", "Gasket cord diameter: 0.139 in silicone cord (hardware/INVENTORY.md)."),
 ("groove_d", "2.642 mm", "Gasket channel depth: 0.104 in, the middle of the 0.100 to 0.108 in axial gland depth for 0.139 in cord (Apple Rubber static gland table)."),
 ("groove_w", "4.953 mm", "Gasket channel width: 0.195 in, no backup ring (same table)."),
 ("gl_hole", "16.3 mm", "M16 x 1.5 gland's hole (LAPP T21 table)."),
 ("gl_z", "16 mm", "Gland axis above the floor's top: the lock nut (22 mm across flats, 25.4 across corners) clears the floor."),
 ("gland_keep", "18 mm", "Space kept clear between the tray's +X end and the gland wall, for the lock nut and the cable's bend."),
 ("ear_l", "12 mm", "Screw ear length along X."), ("ear_w", "10 mm", "Screw ear width out from the rim."),
 ("ear_x", "14 mm", "Screw ears' centres in from the cavity's ends."),
 ("pil_d", "8 mm", "Tray pillar diameter."), ("pil_in", "7 mm", "Tray pillars' centres in from the cavity walls."),
 ("tray_in", "2 mm", "Tray edges in from the cavity walls."),
 ("boss_d", "8 mm", "Board boss diameter (M2.5 insert, 1.6 mm wall)."), ("boss_h", "5 mm", "Board boss height above the tray."),
 ("ins_hole", "4.0 mm", "M3 insert hole (hardware/INVENTORY.md)."), ("ins_len", "5.7 mm", "M3 insert length."),
 ("ins25_hole", "4.0 mm", "M2.5 insert hole (hardware/INVENTORY.md)."), ("ins25_len", "4.0 mm", "M2.5 insert length."),
 ("clear_d", "3.4 mm", "M3 clearance, normal (ISO 273)."),
]: par(n, e, "Fixed constant: " + cm)
D = [
 ("z_top", "floor_t + in_h", "Rim top: the lid's underside."),
 ("rim_w", "land + groove_w + land", "Rim width from the cavity wall: land, channel, land."),
 ("z_g", "floor_t + gl_z", "Gland axis height."),
 ("ear_y", "in_w/2 + rim_w", "Ears' inner edge: the rim's outer face."),
 ("tx0", "-in_l/2 + tray_in", "Tray -X edge."), ("tx1", "in_l/2 - gland_keep", "Tray +X edge."),
 ("tcx", "(tx0 + tx1)/2", "Tray centre X: the board pattern's centre."),
 ("px0", "-in_l/2 + pil_in", "Pillars at the -X end."), ("px1", "tx1 - 5 mm", "Pillars at the tray's +X end."),
 ("py", "in_w/2 - pil_in", "Pillars either side of Y = 0."),
 ("z_tray", "floor_t + tray_z", "Tray underside."),
]
for n, e, cm in D: par(n, e, "Derived: " + cm)

def sk(name, z=None, plane="XY"): add("sketch.create", plane=plane, name=name, **({"offset": z} if z else {}))
def box(x0, x1, y0, y1): add("sketch.rectangle.two_point", p0=[x0, y0], p1=[x1, y1])
def rbox(off, r):
    """Rounded rectangle offset `off` outward from the cavity, corner radius `r`."""
    add("sketch.rectangle.rounded", p0=[f"-in_l/2 - ({off})", f"-in_w/2 - ({off})"], p1=[f"in_l/2 + ({off})", f"in_w/2 + ({off})"], radius=r)
def circ(cx, cy, d): add("sketch.circle.center", center=[cx, cy], diameter=d)
def ext(sketch, dist, name, body=None, op=None, target=None, **kw):
    p = dict(sketch=sketch, distance=dist, name=name, **kw)
    if body: p["body_name"] = body
    if op: p["operation"] = op; p["targets"] = [target]
    add("solid.extrude", **p)
EARS = [(sx, sy) for sx in "+-" for sy in "+-"]
def ex(sx): return "in_l/2 - ear_x" if sx == "+" else "-(in_l/2 - ear_x)"
def ey(sy): return "ear_y + ear_w/2" if sy == "+" else "-(ear_y + ear_w/2)"

# ============ box =======================================================================================
cur[0] = "box"
sk("Box Outline"); rbox("wall_t", "r_in + wall_t"); add("sketch.finish")
ext("Box Outline", "z_top", "Box Block", body="Box")
sk("Cavity", "z_top"); rbox("0 mm", "r_in"); add("sketch.finish")
ext("Cavity", "in_h", "Cavity", op="cut", target="Box", direction="negative")
sk("Rim Flange", "z_top"); rbox("rim_w", "r_in + rim_w"); rbox("wall_t", "r_in + wall_t"); add("sketch.finish")
ext("Rim Flange", "rim_h", "Rim Flange", op="join", target="Box", direction="negative")
sk("Gasket Channel", "z_top"); rbox("land + groove_w", "r_in + land + groove_w"); rbox("land", "r_in + land"); add("sketch.finish")
ext("Gasket Channel", "groove_d", "Gasket Channel", op="cut", target="Box", direction="negative")
sk("Box Ears", "z_top")
for sx in "+-":
    box(f"({ex(sx)}) - ear_l/2", f"({ex(sx)}) + ear_l/2", "ear_y", "ear_y + ear_w")
    box(f"({ex(sx)}) - ear_l/2", f"({ex(sx)}) + ear_l/2", "-(ear_y + ear_w)", "-ear_y")
add("sketch.finish")
ext("Box Ears", "rim_h", "Box Ears", op="join", target="Box", direction="negative")
for i, (sx, sy) in enumerate(EARS):
    add("solid.hole", position=[ex(sx), ey(sy), "z_top"], diameter="ins_hole", depth="ins_len + 0.5 mm", type="simple", name=f"Lid Insert Hole {i+1}", targets=["Box"])
add("solid.hole", position=["in_l/2 + wall_t", "0 mm", "z_g"], diameter="gl_hole", depth="wall_t", type="simple", direction=[-1, 0, 0], name="Gland Hole", targets=["Box"])
sk("Tray Pillars", "floor_t")
for x in ("px0", "px1"):
    for y in ("py", "-py"): circ(x, y, "pil_d")
add("sketch.finish")
ext("Tray Pillars", "tray_z", "Tray Pillars", op="join", target="Box")
PIL = [(x, y) for x in ("px0", "px1") for y in ("py", "-py")]
for i, (x, y) in enumerate(PIL):
    add("solid.hole", position=[x, y, "z_tray"], diameter="ins_hole", depth="ins_len + 0.5 mm", type="simple", name=f"Tray Insert Hole {i+1}", targets=["Box"])

# ============ lid =======================================================================================
cur[0] = "lid"
sk("Lid Outline", "z_top"); rbox("rim_w", "r_in + rim_w"); add("sketch.finish")
ext("Lid Outline", "lid_t", "Lid Plate", body="Lid")
sk("Lid Ears", "z_top")
for sx in "+-":
    box(f"({ex(sx)}) - ear_l/2", f"({ex(sx)}) + ear_l/2", "ear_y", "ear_y + ear_w")
    box(f"({ex(sx)}) - ear_l/2", f"({ex(sx)}) + ear_l/2", "-(ear_y + ear_w)", "-ear_y")
add("sketch.finish")
ext("Lid Ears", "lid_t", "Lid Ears", op="join", target="Lid")
sk("Lid Lip", "z_top"); rbox("-lip_clear", "r_in - lip_clear"); rbox("-lip_clear - 2 mm", "r_in - lip_clear - 2 mm"); add("sketch.finish")
ext("Lid Lip", "lip_h", "Lid Lip", op="join", target="Lid", direction="negative")
for i, (sx, sy) in enumerate(EARS):
    add("solid.hole", position=[ex(sx), ey(sy), "z_top + lid_t"], diameter="clear_d", depth="lid_t", type="simple", name=f"Lid Screw Hole {i+1}", targets=["Lid"])

# ============ tray ======================================================================================
cur[0] = "tray"
sk("Tray Plate", "z_tray"); box("tx0", "tx1", "-(in_w/2 - tray_in)", "in_w/2 - tray_in"); add("sketch.finish")
ext("Tray Plate", "tray_t", "Tray Plate", body="Tray")
for i, (x, y) in enumerate(PIL):
    add("solid.hole", position=[x, y, "z_tray + tray_t"], diameter="clear_d", depth="tray_t", type="simple", name=f"Tray Screw Hole {i+1}", targets=["Tray"])
BOSS = [(f"tcx {sx} bp_x/2", f"{sy}bp_y/2" if sy == "-" else "bp_y/2") for sx in "+-" for sy in "+-"]
sk("Board Bosses", "z_tray + tray_t")
for x, y in BOSS: circ(x, y, "boss_d")
add("sketch.finish")
ext("Board Bosses", "boss_h", "Board Bosses", op="join", target="Tray")
for i, (x, y) in enumerate(BOSS):
    add("solid.hole", position=[x, y, "z_tray + tray_t + boss_h"], diameter="ins25_hole", depth="ins25_len + 0.5 mm", type="simple", name=f"Board Insert Hole {i+1}", targets=["Tray"])
cur[0] = None

add("body.print_face", body="Box", point=[0, 0, 0])            # underside
add("body.print_face", body="Lid", point=[0, 0, 57])           # top, printed upside down (defaults)
add("body.print_face", body="Tray", point=[0, 0, 11])          # underside (defaults)
add("inspect.interference")
out = sys.argv[1] if len(sys.argv) > 1 else "build.json"
here = os.path.dirname(os.path.abspath(out))
json.dump({"commands": c}, open(out, "w"), indent=1)
x = [k for k in c if k["command"] != "inspect.interference"]
def mv(bodies, t): x.append({"command": "solid.move", "params": {"bodies": bodies, "translate": t, "name": "Explode " + bodies[0]}})
mv(["Lid"], [0, 0, 75]); mv(["Tray"], [0, 0, 50])
json.dump({"commands": x}, open(out.replace("build.json", "exploded-build.json"), "w"), indent=1)
os.makedirs(os.path.join(here, "subassemblies"), exist_ok=True)
for name, cmds in SUB.items():
    json.dump({"commands": PARAMS + cmds}, open(os.path.join(here, "subassemblies", f"{name}.build.json"), "w"), indent=1)
