"""Writes build.json, exploded-build.json and the subassembly scripts for benchtop-electronics-dock. Edit this, not those.

A benchtop dock for an Arduino UNO R3. A bent aluminium chassis (5052-H32, 0.080 in) is one contour flange: a floor,
two side walls and an inward lip along the top of each wall. A printed faceplate closes the front and a printed
rear connector panel closes the back; each is held by one M3 x 8 through each side wall into a heat-set insert in
a boss on its side edge. The board sits on a printed sled, screwed to its standoffs. The sled carries two bars at
its back, and the rear panel is screwed to them, so the sled and the rear panel come out of the back together
once the two rear wall screws are out.

  chassis   Chassis, Faceplate: the bent shell and the front panel that stays in it.
  sled      Sled, Rear Panel: the board carrier and the panel with the board's port cut-outs.

World frame: X across the chassis, centred on the board; Y from the front edge (Y = 0) to the back; Z up from the
underside of the floor. Two datums: the chassis is built from cw (inner width) about X = 0; the board, its standoffs,
the sled's bars and the rear panel's port cut-outs are built from the board's centre line (X = 0) and its rear edge
(Y = y_be). Changing cw moves the walls, the side bosses and the wall holes, and nothing that is set from the board.
"""
import json, sys, os

c = []
SUB = {"chassis": [], "sled": []}
cur = [None]
PARAMS = []
def add(cmd, **p):
    k = {"command": cmd, "params": p}; c.append(k)
    if cur[0]: SUB[cur[0]].append(k)
def par(n, e, cm, **kw):
    k = {"command": "parameters.add", "params": dict(name=n, expression=e, comment=cm, **kw)}; c.append(k); PARAMS.append(k)

P = [
 ("cw", "110 mm", "Chassis inner width, wall to wall. Range 90 to 160 mm.", True),
 ("dk", "140 mm", "Chassis depth, front edge to back edge. Range 130 to 180 mm.", True),
 ("H", "45 mm", "Chassis height over the outside of the floor and lips. Range 40 to 60 mm.", True),
 ("side_clear", "0.5 mm", "Gap each side between a printed panel and the wall. Covers the bend angle tolerance (assumed). Range 0.3 to 1 mm.", True),
 ("conn_clear", "1 mm", "Gap round the USB-B and DC jack in the rear panel cut-outs. Range 0.6 to 1.5 mm.", True),
]
for n, e, cm, f in P: par(n, e, cm, favorite=f)
F = [
 ("sheet_t", "2.032 mm", "Fixed: sheet thickness, 0.080 in 5052-H32 aluminium (SendCutSend lists 0.080 in, 2.03 mm)."),
 ("bend_r", "2.286 mm", "Fixed: inside bend radius, Protolabs' 0.090 in option; above SendCutSend's 1 x thickness minimum for 5052."),
 ("lip", "12 mm", "Fixed: top lip width, outside. Protolabs: a flange at least 4 x thickness (8 mm)."),
 ("bend_clr", "0.5 mm", "Fixed: how far printed parts keep off the inside of each bend."),
 ("top_clear", "0.5 mm", "Fixed: gap between the printed panels' top edge and the underside of the lips."),
 ("fp_t", "4 mm", "Fixed: faceplate thickness."),
 ("rp_t", "5 mm", "Fixed: rear panel thickness; the USB-B face ends 0.8 mm past it."),
 ("sled_t", "3 mm", "Fixed: sled plate thickness."),
 ("standoff_h", "4 mm", "Fixed: standoff height above the sled, room for through-hole leads (as arduino-uno-bumper)."),
 ("pcb_t", "1.6 mm", "Fixed: board thickness. Assumed; Arduino gives none (as arduino-uno-bumper)."),
 ("conn_h", "11 mm", "Fixed: USB-B and DC jack height above the board. Assumed; measure your board."),
 ("zf", "25 mm", "Fixed: height of the side screws and their bosses."),
 ("boss", "9 mm", "Fixed: side boss and sled bar width; the 4.6 mm insert plus 2.2 mm each side."),
 ("clear_d", "3.4 mm", "Fixed: M3 clearance hole."),
 ("insert_d", "4 mm", "Fixed: hole for the M3 x 5.7 heat-set insert (inventory)."),
 ("cb_d", "6 mm", "Fixed: counterbore for an M3 socket head (5.5 mm, ISO 4762)."),
 ("cb_depth", "3.2 mm", "Fixed: counterbore depth, head height 3.0 mm plus 0.2."),
 ("led_d", "5.2 mm", "Fixed: faceplate holes for two 5 mm LEDs. Assumed; the front is yours to lay out."),
 ("board_l", "68.6 mm", "Fixed: board length, Arduino store tech specs for UNO R3."),
 ("board_w", "53.4 mm", "Fixed: board width, Arduino store tech specs for UNO R3."),
]
for n, e, cm in F: par(n, e, cm)
D = [
 ("R", "bend_r + sheet_t", "Derived: outside bend radius; each bend takes R off the straight next to it."),
 ("xi", "cw / 2", "Derived: inner face of each wall."),
 ("xo", "cw / 2 + sheet_t", "Derived: outer face of each wall."),
 ("zt", "sheet_t", "Derived: top of the floor, where the printed parts stand."),
 ("zl", "H - sheet_t", "Derived: underside of the lips."),
 ("ph", "zl - top_clear", "Derived: top edge of both printed panels."),
 ("pw", "xi - side_clear", "Derived: half width of both printed panels."),
 ("nx", "xi - bend_r - bend_clr", "Derived: where the panels' corner notches start across, clear of the bends."),
 ("nzb", "zt + bend_r + bend_clr", "Derived: top of the panels' lower corner notches."),
 ("nzt", "zl - bend_r - bend_clr", "Derived: bottom of the panels' upper corner notches."),
 ("y_be", "dk - rp_t - 1 mm", "Derived: the board's rear edge (USB-B and jack side), 1 mm in front of the rear panel."),
 ("y_ri", "dk - rp_t", "Derived: inner face of the rear panel; the sled and its bars end here."),
 ("sx", "xi - bend_r - bend_clr", "Derived: half width of the sled, clear of the floor bends."),
 ("sy0", "y_be - board_l - 4 mm", "Derived: front of the sled, 4 mm ahead of the board."),
 ("zs", "zt + sled_t", "Derived: top of the sled plate."),
 ("zbu", "zs + standoff_h", "Derived: underside of the board."),
 ("zb", "zbu + pcb_t", "Derived: top of the board."),
 ("bx0", "board_w / 2 + 1 mm", "Derived: inner side of the sled bars, 1 mm outside the board."),
 ("bx1", "bx0 + boss", "Derived: outer side of the sled bars."),
 ("bxc", "(bx0 + bx1) / 2", "Derived: the panel screws' X, centre of each bar."),
 ("bar_h", "10 mm", "Derived: sled bar height above the plate."),
 ("zbar", "zs + bar_h / 2", "Derived: the panel screws' height."),
 ("yf", "fp_t + boss / 2", "Derived: Y of the faceplate's side screws."),
 ("yr", "y_ri - boss / 2", "Derived: Y of the rear panel's side screws."),
 # board holes and connectors, Arduino A000066 datasheet 5.4, measured from the board's header edge (bumper's frame)
 ("h1x", "board_w - 2.54 mm - board_w / 2", "Derived: hole by the USB, X. Datasheet 5.4: 100 mil from the header edge."),
 ("h1y", "y_be - 15.24 mm", "Derived: hole by the USB, Y. Datasheet 5.4: 600 mil from the USB edge."),
 ("h2x", "board_w - 50.8 mm - board_w / 2", "Derived: hole by the DC jack, X. Datasheet 5.4: 2000 mil from the header edge."),
 ("h2y", "y_be - 13.97 mm", "Derived: hole by the DC jack, Y. Scaled from the datasheet's 1:1 view, 550 mil (as arduino-uno-bumper)."),
 ("h3x", "board_w - 17.78 mm - board_w / 2", "Derived: far hole 1, X. Datasheet 5.4: 700 mil from the header edge."),
 ("h4x", "board_w - 45.72 mm - board_w / 2", "Derived: far hole 2, X. Datasheet 5.4: 1800 mil from the header edge."),
 ("h3y", "y_be - 66.04 mm", "Derived: far holes, Y. Datasheet 5.4: 2600 mil from the USB edge."),
 ("ux0", "board_w - 21.6 mm - board_w / 2", "Derived: USB-B body, one side. Scaled from datasheet 5.4 (as arduino-uno-bumper)."),
 ("ux1", "board_w - 9.3 mm - board_w / 2", "Derived: USB-B body, other side."),
 ("jx0", "board_w - 51 mm - board_w / 2", "Derived: DC jack body, one side."),
 ("jx1", "board_w - 41.8 mm - board_w / 2", "Derived: DC jack body, other side."),
 ("standoff_d", "8 mm", "Derived: standoff diameter, the 4.6 mm insert plus 1.7 mm each side."),
]
for n, e, cm in D: par(n, e, cm)

def sk(name, off=None, plane="XY"): add("sketch.create", plane=plane, name=name, **({"offset": off} if off else {}))
def box(x0, x1, y0, y1): add("sketch.rectangle.two_point", p0=[x0, y0], p1=[x1, y1])
def circ(cx, cy, d): add("sketch.circle.center", center=[cx, cy], diameter=d)
def ext(sketch, dist, body=None, op="join", target=None, **kw):
    if body: add("solid.extrude", sketch=sketch, distance=dist, name=sketch, body_name=body, **kw)
    else: add("solid.extrude", sketch=sketch, distance=dist, operation=op, targets=[target], name=sketch, **kw)
def hole(name, pos, d, depth, target, direction=None, **kw):
    add("solid.hole", position=pos, diameter=d, depth=depth, type=kw.pop("type", "simple"), name=name, targets=[target], **({"direction": direction} if direction else {}), **kw)
def neg(v): return f"-({v})"
SIDES = [("L", "-"), ("R", "")]
def sx_(s, v): return neg(v) if s == "-" else v
def panel_outline():
    # XZ plane: sketch x = X, sketch y = -Z. Twelve corners: the full width between the walls, with a notch at
    # each corner where the bends are.
    z = lambda e: neg(e)
    pts = [["-nx", z("zt")], ["nx", z("zt")], ["nx", z("nzb")], ["pw", z("nzb")], ["pw", z("nzt")], ["nx", z("nzt")],
           ["nx", z("ph")], ["-nx", z("ph")], ["-nx", z("nzt")], ["-pw", z("nzt")], ["-pw", z("nzb")], ["-nx", z("nzb")]]
    add("sketch.line", closed=True, points=pts)

# ============ chassis =====================================================================================
cur[0] = "chassis"
add("sheet.manage_rules", name="5052-H32 0.080 in", thickness="sheet_t", bend_radius="bend_r", k_factor=0.4,
    material="Aluminium 5052-H32", active=True)
sk("Chassis Profile", plane="XZ")
# the outside of the shell, as an open chain; the material lies inside it
add("sketch.line", closed=False, points=[["-xo + lip", "-H"], ["-xo", "-H"], ["-xo", "0 mm"], ["xo", "0 mm"], ["xo", "-H"], ["xo - lip", "-H"]])
add("sketch.finish")
add("sheet.flange", type="contour", sketch="Chassis Profile", curves=["l1", "l2", "l3", "l4", "l5"], distance="dk",
    rule="5052-H32 0.080 in", name="Chassis Shell", body_name="Chassis")
for side, s in SIDES:
    d = [-1, 0, 0] if s == "" else [1, 0, 0]
    hole(f"Wall Hole Front {side}", [sx_(s, "xo"), "yf", "zf"], "clear_d", "sheet_t", "Chassis", direction=d)
    hole(f"Wall Hole Rear {side}", [sx_(s, "xo"), "yr", "zf"], "clear_d", "sheet_t", "Chassis", direction=d)

sk("Faceplate Outline", plane="XZ"); panel_outline(); add("sketch.finish")
ext("Faceplate Outline", "fp_t", body="Faceplate")
for side, s in SIDES:
    sk(f"Faceplate Boss {side}", "zf - boss / 2"); box(sx_(s, "pw"), sx_(s, "pw - boss"), "fp_t", "fp_t + boss"); add("sketch.finish")
    ext(f"Faceplate Boss {side}", "boss", target="Faceplate")
    hole(f"Faceplate Insert {side}", [sx_(s, "pw"), "yf", "zf"], "insert_d", "7 mm", "Faceplate", direction=[-1, 0, 0] if s == "" else [1, 0, 0])
for i, x in enumerate(["-12 mm", "12 mm"]):
    hole(f"LED Hole {i+1}", [x, "0 mm", "30 mm"], "led_d", "fp_t", "Faceplate", direction=[0, 1, 0])
cur[0] = None

# ============ sled =========================================================================================
cur[0] = "sled"
sk("Sled Plate", "zt"); box("-sx", "sx", "sy0", "y_ri"); add("sketch.finish"); ext("Sled Plate", "sled_t", body="Sled")
sk("Standoffs", "zs")
for hx, hy in [("h1x", "h1y"), ("h2x", "h2y"), ("h3x", "h3y"), ("h4x", "h3y")]: circ(hx, hy, "standoff_d")
add("sketch.finish"); ext("Standoffs", "standoff_h", target="Sled")
for nm, hx, hy in [("USB", "h1x", "h1y"), ("Far 1", "h3x", "h3y"), ("Far 2", "h4x", "h3y")]:
    hole(f"Board Insert {nm}", [hx, hy, "zbu"], "insert_d", "standoff_h + sled_t", "Sled")
for side, s in SIDES:
    sk(f"Sled Bar {side}", "zs"); box(sx_(s, "bx0"), sx_(s, "bx1"), "y_ri - 10 mm", "y_ri"); add("sketch.finish")
    ext(f"Sled Bar {side}", "bar_h", target="Sled")
    hole(f"Bar Insert {side}", [sx_(s, "bxc"), "y_ri", "zbar"], "insert_d", "9 mm", "Sled", direction=[0, -1, 0])

sk("Rear Panel Outline", "y_ri", plane="XZ"); panel_outline(); add("sketch.finish")
ext("Rear Panel Outline", "rp_t", body="Rear Panel")
for side, s in SIDES:
    sk(f"Rear Panel Boss {side}", "zf - boss / 2"); box(sx_(s, "pw"), sx_(s, "pw - boss"), "y_ri - boss", "y_ri"); add("sketch.finish")
    ext(f"Rear Panel Boss {side}", "boss", target="Rear Panel")
    hole(f"Rear Panel Insert {side}", [sx_(s, "pw"), "yr", "zf"], "insert_d", "7 mm", "Rear Panel", direction=[-1, 0, 0] if s == "" else [1, 0, 0])
    hole(f"Panel Screw Hole {side}", [sx_(s, "bxc"), "dk", "zbar"], "clear_d", "rp_t", "Rear Panel", direction=[0, -1, 0],
         type="counterbore", cb_diameter="cb_d", cb_depth="cb_depth")
sk("Port Cut-outs", "y_ri", plane="XZ")
box("ux0 - conn_clear", "ux1 + conn_clear", "-(zb - conn_clear)", "-(zb + conn_h + conn_clear)")
box("jx0 - conn_clear", "jx1 + conn_clear", "-(zb - conn_clear)", "-(zb + conn_h + conn_clear)")
add("sketch.finish")
ext("Port Cut-outs", "rp_t", op="cut", target="Rear Panel")
cur[0] = None

# print faces: numeric points at the defaults (faces keep their names as parameters change)
PF = {"Faceplate": [0, 0, 20],          # front face down
      "Sled": [0, 100, 2],              # underside down
      "Rear Panel": [0, 140, 35]}       # outside face down
for body, pt in PF.items(): add("body.print_face", body=body, point=pt)
add("inspect.interference")
out = sys.argv[1] if len(sys.argv) > 1 else "build.json"
here = os.path.dirname(os.path.abspath(out))
json.dump({"commands": c}, open(out, "w"), indent=1)
x = [k for k in c if k["command"] not in ("inspect.interference", "body.print_face")]
def mv(bodies, t): x.append({"command": "solid.move", "params": {"bodies": bodies, "translate": t, "name": "Explode " + bodies[0]}})
mv(["Sled", "Rear Panel"], [0, 110, 0]); mv(["Rear Panel"], [0, 40, 0]); mv(["Faceplate"], [0, -60, 0])
json.dump({"commands": x}, open(out.replace("build.json", "exploded-build.json"), "w"), indent=1)
os.makedirs(os.path.join(here, "subassemblies"), exist_ok=True)
for name, cmds in SUB.items():
    json.dump({"commands": PARAMS + cmds}, open(os.path.join(here, "subassemblies", f"{name}.build.json"), "w"), indent=1)
