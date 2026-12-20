"""Writes build.json, exploded-build.json and the subassembly scripts for lead-screw-z-axis. Edit this, not those.

A vertical axis: a NEMA 17 under the Bottom Mount turns a TR8x8 lead screw (8 mm per turn) through a 5 to 8 mm flexible
coupler; the screw's top runs in a 608 in the Top Block. Two 8 mm rods, pressed into the Bottom Mount's towers and the
Top Block, guide the Carriage on four LM8UU bearings. The Carriage hangs a small Delrin anti-backlash nut under its
bridge on two M3 x 8. travel sets the rods, the screw and where the Top Block sits; the rod spacing, the nut's place on
the Carriage and the motor interface stay fixed. pos (0 to 1) puts the Carriage between its two end stops, each 2 mm
short of a block.

World: Z up along the screw, X across the rods, the motor's face (the plate's underside) at Z 0, the screw on X = Y = 0.
"""
import json, os
here = os.path.dirname(os.path.abspath(__file__))
c = []
SUB = {"bottom": [], "carriage": [], "top": []}
cur = [None]
PARAMS = []
def add(cmd, **p):
    k = {"command": cmd, "params": p}; c.append(k)
    if cmd == "parameters.add": PARAMS.append(k)
    elif cur[0]: SUB[cur[0]].append(k)
def par(n, e, cm, **kw): add("parameters.add", name=n, expression=e, comment=cm, **kw)
par("travel", "150 mm", "Carriage travel between its end stops. Range 100 to 300 mm.", favorite=True)
par("pos", "0.5", "Carriage position: 0 at the lower end stop, 1 at the upper. Range 0 to 1.", unit="", favorite=True)
par("lm_c", "0.05 mm", "Diametral gap round each LM8UU in its bore, for glue. Range 0 to 0.15 mm.")
par("rod_c", "0 mm", "Diametral gap round each rod in its sockets (0 is a press fit, fit-test-coupon). Range -0.05 to 0.1 mm.")
for n, e, cm in [
 ("rx", "30 mm", "Rods' distance either side of the screw (fixed: the rod spacing is 60 mm)."),
 ("rod_d", "8 mm", "Rod: PBC Linear NIM08, 8 mm hardened carbon steel."), ("lm_d", "15 mm", "LM8UU outer diameter (Adafruit 1181: 24 x 15 x 8 mm)."), ("lm_l", "24 mm", "LM8UU length."),
 ("ms", "42.3 mm", "NEMA 17 body (Adafruit 324)."), ("mh", "31 mm", "NEMA 17 screw square (Adafruit 324)."), ("pil_d", "22.4 mm", "Hole for the 22 mm pilot (HT17-275), 0.2 mm each side."),
 ("cp_d", "18 mm", "Coupler: Adafruit 1176, 18 mm across, 25 mm long, 5 and 8 mm bores."), ("cp_l", "25 mm", "Coupler length."),
 ("sh_l", "24 mm", "Motor shaft length from its face (Adafruit 324)."),
 ("nf_d", "22 mm", "Anti-backlash nut flange: ZYLtech small Delrin, 22 mm across, M3 threaded holes 16 mm apart."), ("nf_p", "16 mm", "Nut's hole spacing."),
 ("nf_t", "4 mm", "Nut flange thickness (assumed)."), ("nb_d", "14 mm", "Nut body, spring and rear nut envelope diameter (assumed)."), ("nb_l", "28 mm", "Their length under the flange (assumed)."),
 ("tpl", "6 mm", "Bottom Mount plate."), ("twr", "40 mm", "Rod towers' top."), ("sock", "12 mm", "Rod socket depth."),
 ("hcar", "50 mm", "Carriage height: two LM8UU per rod, 48 mm, and 1 mm each end."), ("tbr", "8 mm", "Carriage bridge thickness, under which the nut hangs."),
 ("cy", "16 mm", "Carriage and Top Block half depth (Y): the payload inserts in the front face stop 2 mm short of the bearing bores."), ("hw", "41 mm", "Carriage and Top Block half width (X)."), ("htop", "16 mm", "Top Block height."),
 ("gap_e", "2 mm", "Clearance at each end stop."),
 ("brg_od", "22 mm", "608 (hardware/INVENTORY.md)."), ("brg_w", "7 mm", "608 width."), ("brg_clear", "0.1 mm", "608 seat: as bearing-pillow-block."),
 ("ins_hole", "4.0 mm", "M3 x 5.7 insert hole (hardware/INVENTORY.md)."), ("ins_dp", "6.5 mm", "Insert hole depth."),
 ("clear_d", "3.4 mm", "M3 clearance (ISO 273)."), ("cb_d", "6 mm", "Counterbore for an M3 socket head (ISO 4762)."),
]: par(n, e, "Fixed constant: " + cm)
for n, e, cm in [
 ("z_lo", "twr + gap_e", "Carriage's lowest underside."), ("z_car", "z_lo + pos*travel", "Carriage's underside now."),
 ("z_tb", "z_lo + hcar + travel + gap_e", "Top Block's underside."),
 ("cp_z", "sh_l - cp_l/2", "Coupler's bottom: the joint between shaft and screw at its middle."), ("sc_z", "sh_l + 1 mm", "Lead screw's bottom end, 1 mm over the motor shaft."),
 ("rod_len", "z_tb + sock - (twr - sock)", "Rod length: socket to socket."), ("screw_len", "z_tb + brg_w - sc_z", "Lead screw length: coupler to the top of the 608."),
]: par(n, e, "Derived: " + cm)

def sk(name, z=None, plane="XY"): add("sketch.create", plane=plane, name=name, **({"offset": z} if z is not None else {}))
def box(x0, x1, y0, y1): add("sketch.rectangle.two_point", p0=[x0, y0], p1=[x1, y1])
def ext(sketch, dist, body=None, op="join", target=None):
    if body: add("solid.extrude", sketch=sketch, distance=dist, name=sketch, body_name=body)
    else: add("solid.extrude", sketch=sketch, distance=dist, operation=op, targets=[target], name=sketch)
def hole(name, pos, d, depth, target, direction=None, **kw):
    add("solid.hole", position=pos, diameter=d, depth=depth, type=kw.pop("type", "simple"), name=name, targets=[target], **({"direction": direction} if direction else {}), **kw)

# ---- Bottom Mount: motor plate with the pilot hole and four motor screw holes; two rod towers; four mounting holes
cur[0] = "bottom"
sk("Bottom Plate", "0 mm"); box("-hw", "hw", "-25 mm", "25 mm"); add("sketch.finish"); ext("Bottom Plate", "tpl", body="Bottom Mount")
for i, s in enumerate((-1, 1)):
    sk(f"Rod Tower {i+1}", "tpl"); box(f"{s}*(rx - 8 mm)", f"{s}*(rx + 8 mm)", "-8 mm", "8 mm"); add("sketch.finish")
    ext(f"Rod Tower {i+1}", "twr - tpl", target="Bottom Mount")
    hole(f"Bottom Rod Socket {i+1}", [f"{s}*rx", "0 mm", "twr"], "rod_d + rod_c", "sock", "Bottom Mount")
hole("Pilot Hole", ["0 mm", "0 mm", "tpl"], "pil_d", "tpl", "Bottom Mount")
for i, (sx, sy) in enumerate([(a, b) for a in (-1, 1) for b in (-1, 1)]):
    hole(f"Motor Screw Hole {i+1}", [f"{sx}*mh/2", f"{sy}*mh/2", "tpl"], "clear_d", "tpl", "Bottom Mount")
    hole(f"Mounting Hole {i+1}", [f"{sx}*35 mm", f"{sy}*19 mm", "tpl"], "clear_d", "tpl", "Bottom Mount", type="counterbore", cb_diameter="cb_d", cb_depth="3.5 mm")
add("body.print_face", body="Bottom Mount", point=[0, 20, 0])

# ---- Carriage: two bearing housings joined by a bridge at the top; built at Z 0, then moved to z_car
cur[0] = "carriage"
def housing(i, s, first):
    sk(f"Bearing Housing {i+1}"); box(f"{s}*(rx - lm_d/2 - 3 mm)", f"{s}*hw", "-cy", "cy"); add("sketch.finish")
    if first: ext(f"Bearing Housing {i+1}", "hcar", body="Carriage")
    else: ext(f"Bearing Housing {i+1}", "hcar", target="Carriage")
housing(0, -1, True)
sk("Carriage Bridge", "hcar - tbr"); box("-(rx - lm_d/2 - 3 mm)", "rx - lm_d/2 - 3 mm", "-cy", "cy"); add("sketch.finish")
ext("Carriage Bridge", "tbr", target="Carriage")
housing(1, 1, False)
for i, s in enumerate((-1, 1)):
    hole(f"Bearing Bore {i+1}", [f"{s}*rx", "0 mm", "hcar"], "lm_d + lm_c", "hcar", "Carriage")
    for j, z in enumerate(("12 mm", "38 mm")):
        hole(f"Payload Insert {i+1}{j+1}", [f"{s}*(rx + 4 mm)", "-cy", z], "ins_hole", "ins_dp", "Carriage", [0, 1, 0])
hole("Screw Clearance", ["0 mm", "0 mm", "hcar"], "10 mm", "tbr", "Carriage")
for i, s in enumerate((-1, 1)):
    hole(f"Nut Screw Hole {i+1}", [f"{s}*nf_p/2", "0 mm", "hcar"], "clear_d", "tbr", "Carriage", type="counterbore", cb_diameter="cb_d", cb_depth="3.5 mm")
add("body.print_face", body="Carriage", point=[0, 10, 50])
add("solid.move", bodies=["Carriage"], translate=["0 mm", "0 mm", "z_car"], name="Carriage to pos")

# ---- Top Block: rod sockets and the 608 seat from underneath; built at Z 0, then moved to z_tb
cur[0] = "top"
sk("Top Block"); box("-hw", "hw", "-cy", "cy"); add("sketch.finish"); ext("Top Block", "htop", body="Top Block")
for i, s in enumerate((-1, 1)):
    hole(f"Top Rod Socket {i+1}", [f"{s}*rx", "0 mm", "0 mm"], "rod_d + rod_c", "sock", "Top Block", [0, 0, 1])
hole("Top Bearing Seat", ["0 mm", "0 mm", "0 mm"], "16 mm", "htop", "Top Block", [0, 0, 1], type="counterbore", cb_diameter="brg_od + brg_clear", cb_depth="brg_w")
for i, s in enumerate((-1, 1)):
    hole(f"Top Mounting Insert {i+1}", [f"{s}*(rx + 5 mm)", "-cy", "htop/2"], "ins_hole", "ins_dp", "Top Block", [0, 1, 0])
add("body.print_face", body="Top Block", point=[20, 0, 16])
add("solid.move", bodies=["Top Block"], translate=["0 mm", "0 mm", "z_tb"], name="Top Block to its place")

add("inspect.interference")
json.dump({"commands": c}, open(os.path.join(here, "build.json"), "w"), indent=1)
x = [k for k in c if k["command"] not in ("inspect.interference", "body.print_face")]
x += [{"command": "solid.move", "params": {"bodies": ["Top Block"], "translate": [0, 0, 40], "name": "Explode Top Block"}},
      {"command": "solid.move", "params": {"bodies": ["Carriage"], "translate": [0, -60, 0], "name": "Explode Carriage"}}]
json.dump({"commands": x}, open(os.path.join(here, "exploded-build.json"), "w"), indent=1)
os.makedirs(os.path.join(here, "subassemblies"), exist_ok=True)
for n, cmds in SUB.items():
    json.dump({"commands": PARAMS + cmds}, open(os.path.join(here, "subassemblies", f"{n}.build.json"), "w"), indent=1)
