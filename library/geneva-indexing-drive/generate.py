"""Writes build.json, exploded-build.json, the pose scripts and the subassembly scripts for geneva-indexing-drive.
Edit this, not those.

An external Geneva drive: a hand crank turns the Drive Wheel, whose 4 mm steel dowel pin enters one of the Geneva
Wheel's nn radial slots and turns it one station (360/nn degrees) per crank turn; between steps the Drive Wheel's
locking disc sits in a concave arc on the Geneva Wheel and holds it still. The pin enters and leaves each slot
tangentially because the crank radius a = C sin(180/nn) puts the crank at right angles to the slot at entry. Both
wheels hang on printed 8 mm stubs, each running in two 608 bearings in the Frame's top plate; the Crank Arm and the
Output Collar clamp onto the stubs' D flats above the Frame with an M2 screw into an insert in each stub's end.

World: Geneva Wheel's axis on Z through the origin, the Drive Wheel's at X = C; the Frame's top plate from Z 0 (its
underside, where the wheels hang) to Z 16. crank is the pin's angle from the line toward the Geneva Wheel: 0 is
mid-index, -(90 - 180/nn) is where the pin enters a slot, 180 is locked.
"""
import json, os
here = os.path.dirname(os.path.abspath(__file__))
c = []
SUB = {"frame": [], "drive": [], "geneva": []}
cur = [None]
PARAMS = []
def add(cmd, **p):
    k = {"command": cmd, "params": p}; c.append(k)
    if cmd == "parameters.add": PARAMS.append(k)
    elif cur[0]: SUB[cur[0]].append(k)
def par(n, e, cm, **kw): add("parameters.add", name=n, expression=e, comment=cm, **kw)
par("nn", "4", "Stations: slots on the Geneva Wheel, so the output turns 360/nn degrees per crank turn. Range 4 to 6.", unit="", favorite=True)
par("C", "60 mm", "Centre distance between the two wheels' axes. Range 50 to 80 mm.", favorite=True)
par("crank", "180 deg", "Crank angle: the pin's angle from the line toward the Geneva Wheel (0 mid-index, 180 locked). Range -180 to 180 deg.", favorite=True)
par("slot_c", "0.3 mm", "Slot width over the pin's 4 mm. Range 0.2 to 0.6 mm.")
par("lk_c", "0.3 mm", "Radial gap between the locking disc and the Geneva Wheel's concave arcs. Range 0.2 to 0.6 mm.")
par("pin_c", "0 mm", "Diametral gap round the dowel pin in its hole (0 is a press fit, fit-test-coupon). Range -0.05 to 0.1 mm.")
par("stub_c", "0 mm", "Diametral gap round each printed stub in the 608 bores (0 is a press fit). Range -0.05 to 0.1 mm.")
for n, e, cm in [
 ("pin_d", "4 mm", "Dowel pin: 4 x 12 mm, DIN 6325 / ISO 8734 m6 (Zoro DP5004012-100P1)."), ("pin_l", "12 mm", "Dowel pin length."),
 ("brg_od", "22 mm", "608 outer diameter (hardware/INVENTORY.md)."), ("brg_w", "7 mm", "608 width."), ("brg_clear", "0.1 mm", "608 seat: as bearing-pillow-block."),
 ("brg_id", "8 mm", "608 bore."), ("boss_d", "11 mm", "Boss on the inner ring only (608 inner ring OD 11.2 mm)."), ("lip_d", "16 mm", "Seat's lip hole (608 housing shoulder 20 mm at most)."),
 ("fp", "16 mm", "Frame top plate: two 608s (14 mm) and a 2 mm lip."), ("tw", "6 mm", "Geneva Wheel and locking disc thickness."), ("tcp", "6 mm", "Crank plate thickness (holds the pin 6 mm)."),
 ("gz", "0.5 mm", "Axial gap between the crank plate and the Geneva Wheel."), ("bz", "2 mm", "Boss height under the lower 608."),
 ("leg", "10 mm", "Frame leg square."), ("hleg", "20 mm", "Legs: from the plate's underside to the table."), ("marg", "8 mm", "Frame plate beyond each wheel's sweep."),
 ("stub_top", "22 mm", "Stub's top end: 6 mm above the Frame, for the D flat."), ("dz", "17 mm", "Bottom of the Crank Arm's and Output Collar's hubs (1 mm above the Frame)."),
 ("hub_top", "24.5 mm", "Top of both hubs: a 2.5 mm cap over the stub."), ("dflat", "3 mm", "D flat's distance from the axis (1 mm deep on the 8 mm stub)."), ("dc", "0.2 mm", "Diametral gap of the hubs' D bores."),
 ("arm_l", "30 mm", "Crank radius to the knob's axis."), ("arm_w", "12 mm", "Crank Arm width."), ("knob_d", "12 mm", "Crank Knob diameter."), ("knob_h", "12 mm", "Crank Knob height."),
 ("col_d", "24 mm", "Output Collar diameter."), ("arm_hub_d", "18 mm", "Crank Arm's hub diameter."),
 ("m2_hole", "3.2 mm", "M2 x 3 insert hole (hardware/INVENTORY.md)."), ("m2_dp", "5 mm", "M2 insert hole depth: the insert and 1 mm for the screw's tip."), ("m2_clear", "2.4 mm", "M2 clearance (ISO 273)."),
 ("ins_hole", "4.0 mm", "M3 x 5.7 insert hole (hardware/INVENTORY.md)."), ("ins_dp", "6.5 mm", "M3 insert hole depth."), ("knob_bore", "3.6 mm", "Crank Knob's bore: turns freely on the M3 screw."),
]: par(n, e, "Fixed constant: " + cm)
for n, e, cm in [
 ("th", "180 deg / nn", "Half the angle between slots."), ("al", "90 deg - th", "Crank angle at which the pin enters (or leaves) a slot."),
 ("a", "C*sin(th)", "Crank radius: the pin meets each slot at right angles, so it enters tangentially."), ("b", "C*cos(th)", "Geneva Wheel radius at the slot's mouth."),
 ("Rg", "sqrt(b^2 + (pin_d/2)^2)", "Geneva Wheel's outer radius: the pin's edge reaches it at entry."),
 ("rl", "a - pin_d/2 - 3 mm", "Locking disc radius: 3 mm inside the pin's inner edge."), ("rpl", "a + pin_d/2 + 3 mm", "Crank plate radius: 3 mm beyond the pin."),
 ("zg", "-(bz + tw)", "Geneva Wheel's and the locking disc's underside."), ("zc", "zg - gz - tcp", "Crank plate's underside."),
 ("half", "max(Rg, rpl) + marg", "Frame plate's half depth (Y)."),
 ("ins", "max(0, min(1, (al - abs(crank))/(0.001 deg) + 1))", "1 while the pin is in a slot, 0 while locked."),
 ("psi", "ins*atan2(a*sin(crank), C - a*cos(crank)) + (1 - ins)*th", "Geneva Wheel's angle: the slot follows the pin while indexing; a concave arc faces the Drive Wheel while locked."),
]: par(n, e, "Derived: " + cm)

def sk(name, z=None): add("sketch.create", plane="XY", name=name, **({"offset": z} if z is not None else {}))
def box(x0, x1, y0, y1): add("sketch.rectangle.two_point", p0=[x0, y0], p1=[x1, y1])
def circ(cx, cy, d): add("sketch.circle.center", center=[cx, cy], diameter=d)
def ext(sketch, dist, body=None, op="join", target=None):
    if body: add("solid.extrude", sketch=sketch, distance=dist, name=sketch, body_name=body)
    else: add("solid.extrude", sketch=sketch, distance=dist, operation=op, targets=[target], name=sketch)
def cyl(name, base, d, h, target, op="join"): add("solid.cylinder", base=base, diameter=d, height=h, operation=op, targets=[target], name=name)
def hole(name, pos, d, depth, target, direction=None, **kw):
    add("solid.hole", position=pos, diameter=d, depth=depth, type=kw.pop("type", "simple"), name=name, targets=[target], **({"direction": direction} if direction else {}), **kw)
def stub(body, pre):
    """Boss on the lower 608's inner ring, the 8 mm stub through both 608s, its D flat and its M2 insert."""
    cyl(f"{pre} Boss", ["0 mm", "0 mm", "-bz"], "boss_d", "bz", body)
    cyl(f"{pre} Stub", ["0 mm", "0 mm", "0 mm"], "brg_id - stub_c", "stub_top", body)
    sk(f"{pre} D Flat", "dz"); box("dflat", "dflat + 3 mm", "-5 mm", "5 mm"); add("sketch.finish")
    ext(f"{pre} D Flat", "stub_top - dz", op="cut", target=body)
    hole(f"{pre} Stub Insert", ["0 mm", "0 mm", "stub_top"], "m2_hole", "m2_dp", body)
def hub(body, pre, d, extra=None):
    """Boss on the upper 608's inner ring, a hub with a D bore over the stub's flat and a cap for the M2 screw."""
    sk(f"{pre} Hub", "dz"); circ("0 mm", "0 mm", d); add("sketch.finish"); ext(f"{pre} Hub", "hub_top - dz", body=body)
    if extra: extra()
    cyl(f"{pre} Boss", ["0 mm", "0 mm", "fp - 2 mm"], "boss_d", "dz - fp + 2 mm", body)
    cyl(f"{pre} Bore", ["0 mm", "0 mm", "fp - 2 mm"], "brg_id + dc", "stub_top - fp + 2 mm", body, op="cut")
    sk(f"{pre} Bore Flat", "dz"); box("dflat + dc/2", "dflat + 2 mm", "-5 mm", "5 mm"); add("sketch.finish")
    ext(f"{pre} Bore Flat", "stub_top - dz", target=body)
    hole(f"{pre} Screw Hole", ["0 mm", "0 mm", "hub_top"], "m2_clear", "hub_top - stub_top", body)

# ---- Frame: top plate with two 608 seats (two bearings each, from underneath), four legs with M3 inserts in their feet
cur[0] = "frame"
sk("Frame Plate", "0 mm"); box("-(Rg + marg)", "C + rpl + marg", "-half", "half"); add("sketch.finish"); ext("Frame Plate", "fp", body="Frame")
for i, (xs, ys) in enumerate([(x, y) for x in ("-(Rg + marg)", "C + rpl + marg - leg") for y in ("-half", "half - leg")]):
    sk(f"Leg {i+1}", "-hleg"); box(xs, f"{xs} + leg", ys, f"{ys} + leg"); add("sketch.finish"); ext(f"Leg {i+1}", "hleg", target="Frame")
    hole(f"Leg Insert {i+1}", [f"{xs} + leg/2", f"{ys} + leg/2", "-hleg"], "ins_hole", "ins_dp", "Frame", [0, 0, 1])
for nm, x in (("Geneva", "0 mm"), ("Drive", "C")):
    hole(f"{nm} Bearing Seat", [x, "0 mm", "0 mm"], "lip_d", "fp", "Frame", [0, 0, 1], type="counterbore", cb_diameter="brg_od + brg_clear", cb_depth="2*brg_w")
add("body.print_face", body="Frame", point=[25, 0, 16])

# ---- Geneva Wheel: a disc with nn slots and nn concave locking arcs; built with a slot on +X, then turned by psi
cur[0] = "geneva"
sk("Geneva Disc", "zg"); circ("0 mm", "0 mm", "2*Rg"); add("sketch.finish"); ext("Geneva Disc", "tw", body="Geneva Wheel")
sk("Slot", "zg"); add("sketch.slot.center_to_center", p0=["C - a", "0 mm"], p1=["Rg + 5 mm", "0 mm"], width="pin_d + slot_c"); add("sketch.finish")
ext("Slot", "tw", op="cut", target="Geneva Wheel")
sk("Locking Arc", "zg"); circ("C*cos(th)", "C*sin(th)", "2*(rl + lk_c)"); add("sketch.finish")
ext("Locking Arc", "tw", op="cut", target="Geneva Wheel")
add("solid.pattern.circular", features=["Slot", "Locking Arc"], axis="Z", count="nn", name="Stations")
stub("Geneva Wheel", "Geneva")
add("body.print_face", body="Geneva Wheel", point=[0, 7, -8])
hub("Output Collar", "Output", "col_d")
add("body.print_face", body="Output Collar", point=[0, 7, 24.5])
add("solid.move", bodies=["Geneva Wheel", "Output Collar"], origin=[0, 0, 0], axis=[0, 0, 1], angle="psi", name="Geneva Wheel to psi")

# ---- Drive Wheel: crank plate with the pin hole, locking disc with its relief; built at the origin with the pin on -X
cur[0] = "drive"
sk("Crank Plate", "zc"); circ("0 mm", "0 mm", "2*rpl"); add("sketch.finish"); ext("Crank Plate", "tcp", body="Drive Wheel")
sk("Locking Disc", "zg - gz"); circ("0 mm", "0 mm", "2*rl"); add("sketch.finish"); ext("Locking Disc", "tw + gz", target="Drive Wheel")
sk("Locking Relief", "zg - gz"); circ("-C", "0 mm", "2*(Rg + lk_c)"); add("sketch.finish"); ext("Locking Relief", "tw + gz", op="cut", target="Drive Wheel")
hole("Pin Hole", ["-a", "0 mm", "zg - gz"], "pin_d + pin_c", "tcp", "Drive Wheel")
stub("Drive Wheel", "Drive")
add("body.print_face", body="Drive Wheel", point=[0, 10, -14.5])
def bar():
    sk("Crank Bar", "dz"); box("0 mm", "arm_l + arm_w/2", "-arm_w/2", "arm_w/2"); add("sketch.finish"); ext("Crank Bar", "hub_top - dz", target="Crank Arm")
hub("Crank Arm", "Crank", "arm_hub_d", bar)
hole("Knob Insert", ["arm_l", "0 mm", "hub_top"], "ins_hole", "ins_dp", "Crank Arm")
add("body.print_face", body="Crank Arm", point=[20, 0, 24.5])
sk("Crank Knob", "hub_top"); circ("arm_l", "0 mm", "knob_d"); add("sketch.finish"); ext("Crank Knob", "knob_h", body="Crank Knob")
hole("Knob Bore", ["arm_l", "0 mm", "hub_top + knob_h"], "knob_bore", "knob_h", "Crank Knob")
add("body.print_face", body="Crank Knob", point=[30, 5, 24.5])
DRV = ["Drive Wheel", "Crank Arm", "Crank Knob"]
add("solid.move", bodies=DRV, origin=[0, 0, 0], axis=[0, 0, 1], angle="-crank", name="Drive Wheel to crank")
add("solid.move", bodies=DRV, translate=["C", "0 mm", "0 mm"], name="Drive Wheel to its axis")

add("inspect.interference")
json.dump({"commands": c}, open(os.path.join(here, "build.json"), "w"), indent=1)
x = [k for k in c if k["command"] not in ("inspect.interference", "body.print_face")]
x += [{"command": "solid.move", "params": {"bodies": ["Crank Knob"], "translate": [0, 0, 70], "name": "Explode Crank Knob"}},
      {"command": "solid.move", "params": {"bodies": ["Crank Arm", "Output Collar"], "translate": [0, 0, 45], "name": "Explode hubs"}},
      {"command": "solid.move", "params": {"bodies": ["Drive Wheel", "Geneva Wheel"], "translate": [0, -130, -40], "name": "Explode wheels"}}]
json.dump({"commands": x}, open(os.path.join(here, "exploded-build.json"), "w"), indent=1)
os.makedirs(os.path.join(here, "subassemblies"), exist_ok=True)
for n, cmds in SUB.items():
    json.dump({"commands": PARAMS + cmds}, open(os.path.join(here, "subassemblies", f"{n}.build.json"), "w"), indent=1)
