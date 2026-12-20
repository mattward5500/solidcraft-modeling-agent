"""Writes build.json, exploded-build.json and the subassembly scripts for kinematic-magnetic-mount. Edit this, not those.

A Maxwell kinematic coupling held shut by magnets. The Base Plate has three radial 90 degree V-grooves at 120 degrees;
the Top Plate carries three 8 mm 52100 steel balls (McMaster-Carr 9292K45), one over each groove. Each ball touches
its groove's two flanks, so the three balls make six contacts and fix all six degrees of freedom once. Three pairs of
6 x 2 mm N52 disc magnets sit in pockets in the two mating faces, between the grooves, and pull the plates together
across a set gap. The ball circle grows with the plate; the groove section, the ball seat and the gap do not.

World: Z up, the plate axis at X = Y = 0, the base's underside at Z 0, groove 1 along +X.
"""
import json, os
here = os.path.dirname(os.path.abspath(__file__))
c = []
SUB = {"base": [], "top": []}
cur = [None]
PARAMS = []
def add(cmd, **p):
    k = {"command": cmd, "params": p}; c.append(k)
    if cmd == "parameters.add": PARAMS.append(k)
    elif cur[0]: SUB[cur[0]].append(k)
def par(n, e, cm, **kw): add("parameters.add", name=n, expression=e, comment=cm, **kw)
for n, e, cm in [
 ("plate_d", "80 mm", "Both plates' diameter. Range 60 to 120 mm."),
 ("gap", "1.5 mm", "Gap between the mating faces when seated, which is the magnets' gap. Range 1 to 2 mm."),
 ("ball_clear", "0.1 mm", "Diametral gap round each ball in its pocket, for glue (fit-test-coupon slip fit). Range 0.05 to 0.2 mm."),
 ("mag_clear", "0.2 mm", "Diametral gap round each magnet in its pocket, for glue. Range 0.1 to 0.3 mm."),
]: par(n, e, cm, favorite=n in ("plate_d", "gap"))
for n, e, cm in [
 ("ball_d", "8 mm", "Steel ball: McMaster-Carr 9292K45, 8 mm 52100, -0.0025 to 0.0025 mm."),
 ("gd", "3.5 mm", "Groove depth. With 45 degree flanks each ball touches its groove 0.67 mm below the base's face, 0.67 mm in from the groove's edge."),
 ("lg", "14 mm", "Groove length along its radius."),
 ("edge", "12 mm", "Ball circle inset from the plates' edge: the groove's outer end stays 5 mm in."),
 ("tb", "8 mm", "Base Plate thickness."), ("tt", "8 mm", "Top Plate thickness."),
 ("mag_d", "6 mm", "Magnet: JC Magnetics JCN52-DSC6-2, 6 mm (hardware/INVENTORY.md)."), ("mag_t", "2 mm", "Magnet thickness, so its face sits flush."),
 ("ins_hole", "4.0 mm", "M3 x 5.7 insert hole (hardware/INVENTORY.md)."), ("ins_dp", "6.5 mm", "Insert hole depth: 5.7 mm insert and 0.8 mm."),
 ("clear_d", "3.4 mm", "M3 clearance (ISO 273)."), ("cb_d", "6 mm", "Counterbore for an M3 socket head (ISO 4762)."), ("cb_dp", "3.5 mm", "Counterbore depth: the 3 mm head sits 0.5 mm under the face."),
]: par(n, e, "Fixed constant: " + cm)
for n, e, cm in [
 ("R_b", "plate_d/2 - edge", "Ball circle radius, and the magnets' circle."), ("R_m", "R_b/2", "Mounting screws' circle."),
 ("Hc", "ball_d/2*sqrt(2) - gd", "Each ball's centre above the base's face: a 90 degree groove holds a ball's centre r*sqrt(2) above its root."),
 ("pb", "gap + ball_d/2 - Hc", "How far each ball stands out of the Top Plate's underside."),
 ("pd", "ball_d - pb", "Ball pocket depth: the ball's top meets the pocket's floor."),
 ("zt", "tb + gap", "Top Plate's underside."),
]: par(n, e, "Derived: " + cm)

def sk(name, z=None, plane="XY"): add("sketch.create", plane=plane, name=name, **({"offset": z} if z is not None else {}))
def hole(name, pos, d, depth, target, direction=None, **kw):
    add("solid.hole", position=pos, diameter=d, depth=depth, type=kw.pop("type", "simple"), name=name, targets=[target], **({"direction": direction} if direction else {}), **kw)
CS = {0: (1, 0), 60: (0.5, 0.8660254037844386), 120: (-0.5, 0.8660254037844386), 180: (-1, 0), 240: (-0.5, -0.8660254037844386), 300: (0.5, -0.8660254037844386)}
def at(r, t): cs, sn = CS[t]; return [f"({r})*({cs})", f"({r})*({sn})"]

# ---- Base Plate: three V-grooves, three magnet pockets, three counterbored mounting holes
cur[0] = "base"
sk("Base Plate"); add("sketch.circle.center", center=[0, 0], diameter="plate_d"); add("sketch.finish")
add("solid.extrude", sketch="Base Plate", distance="tb", name="Base Plate", body_name="Base Plate")
for i, t in enumerate((0, 120, 240)):
    cs, sn = CS[t]
    o = [f"(R_b - lg/2)*({cs})", f"(R_b - lg/2)*({sn})", "tb"]
    add("sketch.create", plane={"origin": o, "x_dir": [-sn, cs, 0], "y_dir": [0, 0, 1]}, name=f"Groove {i+1}")
    add("sketch.line", closed=True, points=[["-(gd + 1 mm)", "1 mm"], ["gd + 1 mm", "1 mm"], ["0 mm", "-gd"]])
    add("sketch.finish")
    add("solid.extrude", sketch=f"Groove {i+1}", distance="lg", operation="cut", targets=["Base Plate"], name=f"Groove {i+1}")
for i, t in enumerate((60, 180, 300)):
    hole(f"Base Magnet Pocket {i+1}", at("R_b", t) + ["tb"], "mag_d + mag_clear", "mag_t", "Base Plate")
    hole(f"Base Mounting Hole {i+1}", at("R_m", t) + ["tb"], "clear_d", "tb", "Base Plate", type="counterbore", cb_diameter="cb_d", cb_depth="cb_dp")
add("body.print_face", body="Base Plate", point=[0, 0, 0])

# ---- Top Plate: three ball pockets and three magnet pockets in its underside, three inserts in its top
cur[0] = "top"
# built with its underside at Z 0 so its print face holds at every gap, then moved up to sit over the balls
sk("Top Plate"); add("sketch.circle.center", center=[0, 0], diameter="plate_d"); add("sketch.finish")
add("solid.extrude", sketch="Top Plate", distance="tt", name="Top Plate", body_name="Top Plate")
for i, t in enumerate((0, 120, 240)):
    hole(f"Ball Pocket {i+1}", at("R_b", t) + ["0 mm"], "ball_d + ball_clear", "pd", "Top Plate", [0, 0, 1])
for i, t in enumerate((60, 180, 300)):
    hole(f"Top Magnet Pocket {i+1}", at("R_b", t) + ["0 mm"], "mag_d + mag_clear", "mag_t", "Top Plate", [0, 0, 1])
    hole(f"Payload Insert Hole {i+1}", at("R_m", t) + ["tt"], "ins_hole", "ins_dp", "Top Plate")
add("body.print_face", body="Top Plate", point=[0, 0, 0])
add("solid.move", bodies=["Top Plate"], translate=["0 mm", "0 mm", "zt"], name="Top Plate onto the balls")

add("inspect.interference")
json.dump({"commands": c}, open(os.path.join(here, "build.json"), "w"), indent=1)
x = [k for k in c if k["command"] not in ("inspect.interference", "body.print_face")]
x.append({"command": "solid.move", "params": {"bodies": ["Top Plate"], "translate": [0, 0, 30], "name": "Explode Top Plate"}})
json.dump({"commands": x}, open(os.path.join(here, "exploded-build.json"), "w"), indent=1)
os.makedirs(os.path.join(here, "subassemblies"), exist_ok=True)
for n, cmds in SUB.items():
    json.dump({"commands": PARAMS + cmds}, open(os.path.join(here, "subassemblies", f"{n}.build.json"), "w"), indent=1)
