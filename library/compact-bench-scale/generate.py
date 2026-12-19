"""Writes build.json, exploded-build.json and subassemblies/*.build.json for compact-bench-scale. Edit this, not build.json.

A compact bench scale in four printed parts around a bar load cell:
- Base: floor, a shell wall `rim_gap` outside the platform, a pedestal that carries the load cell's fixed
  end (pocket locates it, two M4 screws from underneath hold it), four overload stop posts, a tray pocket
  with two insert holes and a cable slot.
- Platform: a plate that floats `rim_gap` inside the shell. A boss under its right end sits on the load
  cell's free end (pocket locates it, two M4 screws from above hold it).
- Electronics Tray: carries an Adafruit NAU7802 board on two M2.5 inserts; screwed to the base (M3 x 6).
- Load cell (reference body, bought) and the NAU7802 envelope (reference body).
The only path from the platform to the base is Platform -> boss -> load cell -> pedestal -> base. The stop posts
stop `stop_gap` under the platform and are never touched in normal weighing.

Coordinates: X along the cell, Y across it, Z up; the base's underside is Z = 0, the cell's centre is X = 0, Y = 0.
Sketches on XY map (x, y) to (X, Y), normal +Z.
"""
import json, sys
from pathlib import Path
c = []
marks = []
def add(cmd, **p): c.append({"command": cmd, "params": p})
class group:
    def __init__(self, name): self.name = name
    def __enter__(self): self.start = len(c)
    def __exit__(self, *a): marks.append((self.name, self.start, len(c)))

# name, expression, comment, favorite (user parameters: the ones you change)
P = [
 ("plat_w", "100 mm", "Platform width (X, along the load cell). Range 90 to 140 mm. The mounting pattern does not depend on it.", True),
 ("plat_d", "100 mm", "Platform depth (Y). Range 90 to 140 mm. The mounting pattern does not depend on it.", True),
 ("plat_t", "6 mm", "Platform plate thickness; its top stays where it is and the boss under it changes length. Range 4 to 8 mm.", True),
 ("rim_gap", "2 mm", "Gap per side between the platform's edge and the shell wall (the no-rub clearance). Range 1 to 4 mm.", True),
 ("stop_gap", "0.8 mm", "Gap from the stop posts to the platform's underside: the downward travel before the posts take over. PROPOSED; the cited drawing gives no overload deflection, set it from a bench test. Range 0.4 to 1.5 mm.", True),
 ("wall", "2.4 mm", "Shell wall thickness. Range 2 to 3.2 mm.", True),
 ("loc_clear", "0.3 mm", "Clearance per side between the load cell and the pocket that locates it (pedestal and platform boss). Take it from the fit-test-coupon. Range 0.15 to 0.5 mm.", True),
 ("tray_clear", "0.3 mm", "Clearance per side between the electronics tray and its pocket in the base. Take it from the fit-test-coupon. Range 0.15 to 0.5 mm.", True),
 ("cab_w", "12 mm", "Width of the cable slot in the shell wall. Range 8 to 16 mm.", False),
 ("cab_h", "7 mm", "Height of the cable slot in the shell wall. Range 5 to 10 mm.", False),
]
for n, e, cm, f in P: add("parameters.add", name=n, expression=e, comment=cm, favorite=f)
D = [
 # bought parts, cited
 ("cell_l", "75 mm", "Cited: bar load cell length (Adafruit 4543 diagram, 75 +/- 0.15)."),
 ("cell_w", "12.7 mm", "Cited: bar load cell width (Adafruit 4543 diagram)."),
 ("cell_h", "12.7 mm", "Cited: bar load cell height (Adafruit 4543 diagram)."),
 ("hole_end", "5.5 mm", "Scaled from the Adafruit 4543 diagram: end of the cell to the nearest mounting hole (the diagram gives 75, 44 and 10; 5.5 = (75 - 44 - 2 x 10) / 2)."),
 ("hole_pitch", "10 mm", "Cited: spacing of the two mounting holes at each end (Adafruit 4543 diagram, 10 +/- 0.15)."),
 ("m4_tap", "4 mm", "Cited: the cell's four mounting holes are M4 (Adafruit 4543 diagram, '4-M4'); modelled as a plain 4 mm hole."),
 ("nau_w", "25.4 mm", "Cited: NAU7802 breakout board width, 1.00 in (Adafruit fab print Rev C)."),
 ("nau_d", "22.86 mm", "Cited: NAU7802 breakout board depth, 0.90 in (Adafruit fab print Rev C)."),
 ("nau_hole_x", "10.16 mm", "Cited: half the mounting hole spacing, 0.8 in / 2 (Adafruit fab print Rev C)."),
 ("nau_hole_in", "2.54 mm", "Cited: mounting holes 0.1 in from the board's top edge (Adafruit fab print Rev C)."),
 ("nau_h", "4.5 mm", "Cited: overall thickness including the connector (Adafruit product 4538 page, 4.5 mm)."),
 ("pcb_t", "1.6 mm", "ASSUMED: board thickness, not stated by Adafruit."),
 ("nau_hole_d", "2.7 mm", "ASSUMED: board mounting hole diameter (M2.5 clearance); the fab print shows pads, not a drill size."),
 # hardware (inventory)
 ("m4_clear", "4.5 mm", "Fixed: M4 clearance hole (4 mm screw, medium fit 4.5)."),
 ("m4_cb_d", "8 mm", "Fixed: counterbore for the M4 head (ISO 4762: 7 mm head diameter + 1 mm)."),
 ("m4_cb_h", "4.5 mm", "Fixed: counterbore depth (ISO 4762 head height 4 mm + 0.5 mm)."),
 ("m3_clear", "3.4 mm", "Fixed: M3 clearance hole."),
 ("insert_d", "4 mm", "Fixed: hole for an M3 x 5.7 or an M2.5 x 4 heat-set insert (inventory)."),
 ("m25_ins_h", "4.5 mm", "Fixed: depth of an M2.5 x 4 insert hole (4 mm insert + 0.5 mm)."),
 ("m3_ins_h", "6.2 mm", "Fixed: depth of an M3 x 5.7 insert hole (5.7 mm insert + 0.5 mm)."),
 # layout, proposed
 ("base_t", "8 mm", "Proposed: base floor thickness; carries the M3 insert under the tray pocket and the M4 counterbores."),
 ("ped_h", "6 mm", "Proposed: pedestal height above the floor: the room under the cell's free end, with loc_d."),
 ("loc_d", "1.5 mm", "Proposed: depth of the pocket that locates the cell."),
 ("pk_wall", "2 mm", "Proposed: wall of the cell's locating pocket."),
 ("pk_open", "1 mm", "Proposed: how far the pocket cut runs past the pad's inner edge so the pocket is open toward the cell's middle."),
 ("plat_top_h", "14 mm", "Proposed: height of the platform's top face above the boss's underside. Fixed, so the screw seats do not move when the plate thickness changes (the boss gets shorter as the plate gets thicker)."),
 ("stop_x", "30 mm", "Proposed: X of the stop posts, fixed, not tied to the platform size."),
 ("stop_y", "24 mm", "Proposed: Y of the stop posts, fixed."),
 ("stop_d", "8 mm", "Proposed: stop post diameter."),
 ("tray_w", "40 mm", "Proposed: electronics tray width (X)."),
 ("tray_d", "30 mm", "Proposed: electronics tray depth (Y)."),
 ("tray_t", "2.5 mm", "Proposed: electronics tray plate thickness."),
 ("tray_y", "28 mm", "Proposed: Y of the tray's centre, beside the load cell."),
 ("tray_pk", "1 mm", "Proposed: depth of the tray pocket in the base floor."),
 ("tray_scr_x", "17 mm", "Proposed: X of the tray's two M3 screws, outside the board."),
 ("stand_h", "3 mm", "Proposed: standoff height under the board (room for solder joints and the connector's legs)."),
 ("stand_d", "7.2 mm", "Derived from the insert table: 4 mm hole + 2 x 1.6 mm minimum wall."),
 # derived
 ("hx_out", "cell_l/2 - hole_end", "Derived: X of the outer mounting hole at each end."),
 ("hx_in", "hx_out - hole_pitch", "Derived: X of the inner mounting hole at each end."),
 ("pad_in", "hx_in - 4.5 mm", "Derived: X of the pedestal's and the boss's inner edge."),
 ("pad_out", "cell_l/2 + loc_clear + pk_wall", "Derived: X of the pedestal's and the boss's outer edge."),
 ("pad_hw", "cell_w/2 + loc_clear + pk_wall", "Derived: half the pedestal's and the boss's width (Y)."),
 ("ped_top", "base_t + ped_h", "Derived: Z of the pedestal's top."),
 ("cell_z0", "ped_top - loc_d", "Derived: Z of the load cell's underside."),
 ("cell_z1", "cell_z0 + cell_h", "Derived: Z of the load cell's top."),
 ("boss_z0", "cell_z1 - loc_d", "Derived: Z of the boss's underside."),
 ("plat_z1", "boss_z0 + plat_top_h", "Derived: Z of the platform plate's top, flush with the shell's rim. Does not depend on the plate thickness."),
 ("plat_z0", "plat_z1 - plat_t", "Derived: Z of the platform plate's underside."),
 ("boss_h", "plat_z0 - boss_z0", "Derived: height of the platform's boss below its plate (14 mm less the plate thickness)."),
 ("stop_top", "plat_z0 - stop_gap", "Derived: Z of the stop posts' top."),
 ("in_hx", "plat_w/2 + rim_gap", "Derived: half the shell's inside width (X)."),
 ("in_hy", "plat_d/2 + rim_gap", "Derived: half the shell's inside depth (Y)."),
 ("out_hx", "in_hx + wall", "Derived: half the shell's outside width (X)."),
 ("out_hy", "in_hy + wall", "Derived: half the shell's outside depth (Y)."),
 ("tray_z1", "base_t - tray_pk + tray_t", "Derived: Z of the tray plate's top."),
 ("stand_z1", "tray_z1 + stand_h", "Derived: Z of the standoffs' top = the board's underside."),
 ("nau_y", "tray_y", "Derived: Y of the board's centre."),
 ("nau_hy", "nau_y + nau_d/2 - nau_hole_in", "Derived: Y of the board's two mounting holes."),
 ("gap_tray", "plat_z0 - (stand_z1 + nau_h)", "Derived: room between the board's highest part and the platform's underside. Must stay positive."),
]
for n, e, cm in D: add("parameters.add", name=n, expression=e, comment=cm)

def sk(name, plane, offset=None):
    add("sketch.create", plane=plane, name=name, **({"offset": offset} if offset else {}))
def rect(x0, x1, y0, y1): add("sketch.rectangle.two_point", p0=[x0, y0], p1=[x1, y1])
def circ(x, y, d): add("sketch.circle.center", center=[x, y], diameter=d)
def fin(): add("sketch.finish")
def ext(sketch, dist, name, body=None, op=None, targets=None, **kw):
    p = dict(sketch=sketch, distance=dist, name=name, **kw)
    if body: p["body_name"] = body
    if op: p["operation"] = op
    if targets: p["targets"] = targets
    add("solid.extrude", **p)

# ===== Base: floor and shell, pedestal with locating pocket, stop posts, tray pocket, holes, cable slot
with group("base"):
    sk("Shell Block", "XY"); rect("-out_hx", "out_hx", "-out_hy", "out_hy"); fin()
    ext("Shell Block", "plat_z1", "Shell Block", body="Base")
    sk("Shell Cavity", "XY", "base_t"); rect("-in_hx", "in_hx", "-in_hy", "in_hy"); fin()
    ext("Shell Cavity", "plat_z1 - base_t + 1 mm", "Shell Cavity", op="cut", targets=["Base"])
    sk("Pedestal", "XY", "base_t"); rect("-pad_out", "-pad_in", "-pad_hw", "pad_hw"); fin()
    ext("Pedestal", "ped_h", "Pedestal", op="join", targets=["Base"])
    sk("Stop Posts", "XY", "base_t")
    for sx in ("-", ""):
        for sy in ("-", ""):
            circ(f"{sx}stop_x", f"{sy}stop_y", "stop_d")
    fin()
    ext("Stop Posts", "stop_top - base_t", "Stop Posts", op="join", targets=["Base"], profiles="all")
    sk("Cell Pocket", "XY", "ped_top"); rect("-(cell_l/2 + loc_clear)", "-pad_in + pk_open", "-(cell_w/2 + loc_clear)", "cell_w/2 + loc_clear"); fin()
    ext("Cell Pocket", "loc_d", "Cell Pocket", op="cut", targets=["Base"], direction="negative")
    sk("Tray Pocket", "XY", "base_t"); rect("-(tray_w/2 + tray_clear)", "tray_w/2 + tray_clear", "tray_y - tray_d/2 - tray_clear", "tray_y + tray_d/2 + tray_clear"); fin()
    ext("Tray Pocket", "tray_pk", "Tray Pocket", op="cut", targets=["Base"], direction="negative")
    sk("Cell Screw Holes", "XY"); circ("-hx_in", "0 mm", "m4_clear"); circ("-hx_out", "0 mm", "m4_clear"); fin()
    ext("Cell Screw Holes", "cell_z0", "Cell Screw Holes", op="cut", targets=["Base"], profiles="all")
    sk("Cell Screw Counterbores", "XY"); circ("-hx_in", "0 mm", "m4_cb_d"); circ("-hx_out", "0 mm", "m4_cb_d"); fin()
    ext("Cell Screw Counterbores", "m4_cb_h", "Cell Screw Counterbores", op="cut", targets=["Base"], profiles="all")
    sk("Tray Insert Holes", "XY", "base_t - tray_pk"); circ("-tray_scr_x", "tray_y", "insert_d"); circ("tray_scr_x", "tray_y", "insert_d"); fin()
    ext("Tray Insert Holes", "m3_ins_h", "Tray Insert Holes", op="cut", targets=["Base"], direction="negative", profiles="all")
    sk("Cable Slot", "XY", "base_t + 1 mm"); rect("-cab_w/2", "cab_w/2", "in_hy - 1 mm", "out_hy + 1 mm"); fin()
    ext("Cable Slot", "cab_h", "Cable Slot", op="cut", targets=["Base"])

# ===== Platform: floating plate, a boss over the cell's free end with a locating pocket, screw holes from above
with group("platform"):
    sk("Platform Plate", "XY", "plat_z0"); rect("-plat_w/2", "plat_w/2", "-plat_d/2", "plat_d/2"); fin()
    ext("Platform Plate", "plat_t", "Platform Plate", body="Platform")
    sk("Platform Boss", "XY", "boss_z0"); rect("pad_in", "pad_out", "-pad_hw", "pad_hw"); fin()
    ext("Platform Boss", "boss_h + 1 mm", "Platform Boss", op="join", targets=["Platform"])
    sk("Boss Pocket", "XY", "boss_z0"); rect("pad_in - pk_open", "cell_l/2 + loc_clear", "-(cell_w/2 + loc_clear)", "cell_w/2 + loc_clear"); fin()
    ext("Boss Pocket", "loc_d", "Boss Pocket", op="cut", targets=["Platform"])
    sk("Platform Screw Holes", "XY", "plat_z1"); circ("hx_in", "0 mm", "m4_clear"); circ("hx_out", "0 mm", "m4_clear"); fin()
    ext("Platform Screw Holes", "plat_z1 - boss_z0", "Platform Screw Holes", op="cut", targets=["Platform"], direction="negative", profiles="all")
    sk("Platform Counterbores", "XY", "plat_z1"); circ("hx_in", "0 mm", "m4_cb_d"); circ("hx_out", "0 mm", "m4_cb_d"); fin()
    ext("Platform Counterbores", "m4_cb_h", "Platform Counterbores", op="cut", targets=["Platform"], direction="negative", profiles="all")

# ===== Electronics Tray: plate in the base's pocket, two standoffs with M2.5 insert holes, two M3 screw holes
with group("electronics-tray"):
    sk("Tray Plate", "XY", "base_t - tray_pk"); rect("-tray_w/2", "tray_w/2", "tray_y - tray_d/2", "tray_y + tray_d/2"); fin()
    ext("Tray Plate", "tray_t", "Tray Plate", body="Electronics Tray")
    sk("Standoffs", "XY", "tray_z1"); circ("-nau_hole_x", "nau_hy", "stand_d"); circ("nau_hole_x", "nau_hy", "stand_d"); fin()
    ext("Standoffs", "stand_h", "Standoffs", op="join", targets=["Electronics Tray"], profiles="all")
    sk("Standoff Insert Holes", "XY", "stand_z1"); circ("-nau_hole_x", "nau_hy", "insert_d"); circ("nau_hole_x", "nau_hy", "insert_d"); fin()
    ext("Standoff Insert Holes", "m25_ins_h", "Standoff Insert Holes", op="cut", targets=["Electronics Tray"], direction="negative", profiles="all")
    sk("Tray Screw Holes", "XY", "tray_z1"); circ("-tray_scr_x", "tray_y", "m3_clear"); circ("tray_scr_x", "tray_y", "m3_clear"); fin()
    ext("Tray Screw Holes", "tray_t", "Tray Screw Holes", op="cut", targets=["Electronics Tray"], direction="negative", profiles="all")

# ===== Reference bodies: the load cell and the NAU7802 envelope
with group("references"):
    sk("Ref Cell", "XY", "cell_z0"); rect("-cell_l/2", "cell_l/2", "-cell_w/2", "cell_w/2"); fin()
    ext("Ref Cell", "cell_h", "Ref Cell", body="Ref Load Cell")
    sk("Ref Cell Holes", "XY", "cell_z0")
    for h in ("-hx_in", "-hx_out", "hx_in", "hx_out"): circ(h, "0 mm", "m4_tap")
    fin()
    ext("Ref Cell Holes", "cell_h", "Ref Cell Holes", op="cut", targets=["Ref Load Cell"], profiles="all")
    sk("Ref Board", "XY", "stand_z1"); rect("-nau_w/2", "nau_w/2", "nau_y - nau_d/2", "nau_y + nau_d/2"); fin()
    ext("Ref Board", "pcb_t", "Ref Board", body="Ref NAU7802 Board")
    sk("Ref Board Holes", "XY", "stand_z1"); circ("-nau_hole_x", "nau_hy", "nau_hole_d"); circ("nau_hole_x", "nau_hy", "nau_hole_d"); fin()
    ext("Ref Board Holes", "pcb_t", "Ref Board Holes", op="cut", targets=["Ref NAU7802 Board"], profiles="all")

# ===== Hardware: screws by parts.insert, positions worked out from the default values
V = dict(cell_l=75, hole_end=5.5, hole_pitch=10, base_t=8, ped_h=6, loc_d=1.5, cell_h=12.7, plat_top_h=14, plat_t=6,
         m4_cb_h=4.5, tray_pk=1, tray_t=2.5, stand_h=3, pcb_t=1.6, tray_y=28, nau_d=22.86, nau_hole_in=2.54, nau_hole_x=10.16, tray_scr_x=17)
V["hx_out"] = V["cell_l"]/2 - V["hole_end"]; V["hx_in"] = V["hx_out"] - V["hole_pitch"]
V["cell_z0"] = V["base_t"] + V["ped_h"] - V["loc_d"]; V["cell_z1"] = V["cell_z0"] + V["cell_h"]
V["plat_z1"] = V["cell_z1"] - V["loc_d"] + V["plat_top_h"]
V["tray_z1"] = V["base_t"] - V["tray_pk"] + V["tray_t"]; V["stand_z1"] = V["tray_z1"] + V["stand_h"]
V["nau_hy"] = V["tray_y"] + V["nau_d"]/2 - V["nau_hole_in"]
with group("screws"):
    # fixed end: from underneath, heads in the base's counterbores, going up (head seat = base_t - m4_cb_h)
    seat = V["m4_cb_h"]
    add("parts.insert", family="socket_head_cap_screw", size="M4", length=16, name="Fixed End Screws",
        at=[[-V["hx_in"], 0, seat], [-V["hx_out"], 0, seat]], direction=[0, 0, 1])
    seat_p = V["plat_z1"] - V["m4_cb_h"]
    add("parts.insert", family="socket_head_cap_screw", size="M4", length=16, name="Platform Screws",
        at=[[V["hx_in"], 0, seat_p], [V["hx_out"], 0, seat_p]])
    add("parts.insert", family="socket_head_cap_screw", size="M3", length=6, name="Tray Screws",
        at=[[-V["tray_scr_x"], V["tray_y"], V["tray_z1"]], [V["tray_scr_x"], V["tray_y"], V["tray_z1"]]])
    add("parts.insert", family="socket_head_cap_screw", size="M2.5", length=6, name="Board Screws",
        at=[[-V["nau_hole_x"], V["nau_hy"], V["stand_z1"] + V["pcb_t"]], [V["nau_hole_x"], V["nau_hy"], V["stand_z1"] + V["pcb_t"]]])

# keep-out envelope after the screws: a body with no round face keeps parts.insert from snapping to it
with group("keepout"):
    sk("Ref Board Keepout", "XY", "stand_z1 + pcb_t"); rect("-(nau_hole_x - 3.5 mm)", "nau_hole_x - 3.5 mm", "nau_y - nau_d/2", "nau_y + nau_d/2"); fin()
    ext("Ref Board Keepout", "nau_h - pcb_t", "Ref Board Keepout", body="Ref NAU7802 Keepout")

add("inspect.interference")
root = Path(sys.argv[1] if len(sys.argv) > 1 else "build.json")
json.dump({"commands": c}, open(root, "w"), indent=1)
here = root.parent

(here / "subassemblies").mkdir(exist_ok=True)
nparams = next(i for i, k in enumerate(c) if not k["command"].startswith("parameters"))
params = c[:nparams]
seg = {m[0]: c[m[1]:m[2]] for m in marks}
def sub(name, groups):
    cmds = list(params)
    for g in groups: cmds += seg[g]
    cmds.append({"command": "inspect.interference", "params": {}})
    json.dump({"commands": cmds}, open(here / "subassemblies" / f"{name}.build.json", "w"), indent=1)
sub("base", ["base"])
sub("platform", ["platform"])
sub("electronics-tray", ["electronics-tray", "references", "keepout"])

# exploded preview
x = [k for k in c if k["command"] != "inspect.interference"]
def mv(bodies, t): x.append({"command": "solid.move", "params": {"bodies": bodies, "translate": t, "name": "Explode " + bodies[0]}})
S1, S2, S3, S4 = ["Body1", "Body1 (Fixed End Screws:2)"], ["Body2", "Body2 (Platform Screws:2)"], ["Body3", "Body3 (Tray Screws:2)"], ["Body4", "Body4 (Board Screws:2)"]
mv(S2, [0, 0, 110]); mv(["Platform"], [0, 0, 75]); mv(["Ref Load Cell"], [0, 0, 40]); mv(S1, [0, 0, -30])
mv(S4, [0, 0, 80]); mv(["Ref NAU7802 Board", "Ref NAU7802 Keepout"], [0, 0, 55]); mv(["Electronics Tray"], [0, 0, 30]); mv(S3, [0, 0, 55])
json.dump({"commands": x}, open(here / "exploded-build.json", "w"), indent=1)
