"""Writes build.json, exploded-build.json and the subassembly scripts for arca-quick-release-plate. Edit this, not those.

An Arca-Swiss-type dovetail plate and a screw clamp. The plate's section is the published profile: 38.1 mm across its
underside (RRS's 1.5 in), vertical for 1.5 mm, then a 45 degree bevel in to 35 mm, then straight up to its top. The
clamp's two jaws have 45 degree faces that hook over the bevels: the fixed jaw is part of the Clamp Body, the Moving Jaw
is pulled in by a 1/4-20 x 3/4 in socket head screw into a captive 1/4-20 nut, which wedges the plate down onto the body.
Two M3 x 6 screws in inserts under the plate's ends are its safety stops: their heads stand below the plate and catch on
the clamp's end faces, so a loose plate can slide but not fall out. A second captive 1/4-20 nut under the body takes a
tripod screw. plate_l changes the plate's length; the profile, the jaws and the clamp stay the same.

World: the plate runs along X, Z up, the clamp's top (the plate's underside) at Z 0, the plate centred on X 0, Y 0.
"""
import json, os
here = os.path.dirname(os.path.abspath(__file__))
c = []
SUB = {"plate": [], "clamp": []}
cur = [None]
PARAMS = []
def add(cmd, **p):
    k = {"command": cmd, "params": p}; c.append(k)
    if cmd == "parameters.add": PARAMS.append(k)
    elif cur[0]: SUB[cur[0]].append(k)
def par(n, e, cm, **kw): add("parameters.add", name=n, expression=e, comment=cm, **kw)
par("plate_l", "60 mm", "Plate length. Range 50 to 120 mm.", favorite=True)
par("jaw_c", "0.2 mm", "Gap between each jaw's straight faces and the plate's sides, beside the 45 degree contact. Range 0.1 to 0.4 mm.", favorite=True)
for n, e, cm in [
 ("wb", "38.1 mm", "Profile width across the plate's underside: RRS's 1.5 in, the Arca-Swiss-type standard."),
 ("hv", "1.5 mm", "Profile's straight edge under the bevel (RRS-type plates, per IDS's comparison; traditional Arca 1.905 mm)."),
 ("wt", "35 mm", "Profile width above the bevel: RRS's 35 mm base width (assumed to be the width at the bevel's top)."),
 ("tp", "10 mm", "Plate thickness (assumed)."), ("Lc", "34 mm", "Clamp length along the plate (fixed: the plate's stops at plate_l/2 - 4 mm must clear it)."),
 ("hb", "16 mm", "Clamp Body height under the plate."), ("hj", "5.5 mm", "Jaws' height above the clamp's top."),
 ("yf", "-30 mm", "Fixed jaw's outer face."), ("ye", "20 mm", "Clamp Body's +Y end face."), ("jg", "0.2 mm", "Gap between the Moving Jaw and the body's end face, its clamping travel."),
 ("jt", "5.8 mm", "Moving Jaw's thickness below the clamp's top, which the screw passes through."),
 ("zs", "-8 mm", "Clamp screw's axis height."),
 ("q_d", "6.6 mm", "1/4-20 clearance hole."), ("nut_f", "11.11 mm", "1/4-20 hex nut across flats, 7/16 in (hardware/INVENTORY.md)."),
 ("nut_t", "5.56 mm", "1/4-20 hex nut thickness, 7/32 in."), ("nut_c", "0.2 mm", "Gap round each nut in its pocket."),
 ("ny", "12 mm", "Clamp nut pocket's -Y face."), ("cam_hd", "10.2 mm", "Counterbore for a 1/4-20 camera screw's 3/8 in head."), ("cam_hh", "6.85 mm", "Its depth: the 1/4 in head and 0.5 mm."),
 ("ins_hole", "4.0 mm", "M3 x 5.7 insert hole (hardware/INVENTORY.md)."), ("ins_dp", "6.5 mm", "Insert hole depth: 5.7 mm insert and 0.8 mm."),
]: par(n, e, "Fixed constant: " + cm)
for n, e, cm in [("hbv", "(wb - wt)/2", "Bevel height, from its 45 degrees."), ("zt", "hv + hbv", "Bevel's top."),
                 ("xs", "plate_l/2 - 4 mm", "Safety stops' distance from the plate's centre."), ("sl", "plate_l/2 - 14 mm", "Camera slot's half length, to its end centres.")]:
    par(n, e, "Derived: " + cm)

def poly(name, plane, off, pts):
    add("sketch.create", plane=plane, name=name, offset=off); add("sketch.line", closed=True, points=pts); add("sketch.finish")
def ext(name, d, body=None, op="join", target=None):
    if body: add("solid.extrude", sketch=name, distance=d, name=name, body_name=body)
    else: add("solid.extrude", sketch=name, distance=d, operation=op, targets=[target], name=name)
def hole(name, pos, d, depth, target, direction=None, **kw):
    add("solid.hole", position=pos, diameter=d, depth=depth, type=kw.pop("type", "simple"), name=name, targets=[target], **({"direction": direction} if direction else {}), **kw)

# ---- Dovetail Plate: the profile on a YZ plane at its -X end, extruded plate_l; built top down for its print face
cur[0] = "plate"
poly("Plate Profile", "YZ", "-plate_l/2", [["-wb/2", "0 mm"], ["wb/2", "0 mm"], ["wb/2", "hv"], ["wt/2", "zt"], ["wt/2", "tp"], ["-wt/2", "tp"], ["-wt/2", "zt"], ["-wb/2", "hv"]])
ext("Plate Profile", "plate_l", body="Dovetail Plate")
# camera slot: counterbored from underneath, 1/4-20 clearance through
for nm, w, d in (("Camera Slot Counterbore", "cam_hd", "cam_hh"), ("Camera Slot", "q_d", "tp")):
    add("sketch.create", plane="XY", name=nm, offset="0 mm")
    add("sketch.line", points=[["-sl", f"-{w}/2"], ["sl", f"-{w}/2"]])
    add("sketch.arc.three_point", start=["sl", f"-{w}/2"], end=["sl", f"{w}/2"], through=[f"sl + {w}/2", "0 mm"])
    add("sketch.line", points=[["sl", f"{w}/2"], ["-sl", f"{w}/2"]])
    add("sketch.arc.three_point", start=["-sl", f"{w}/2"], end=["-sl", f"-{w}/2"], through=[f"-sl - {w}/2", "0 mm"])
    add("sketch.finish"); ext(nm, d, op="cut", target="Dovetail Plate")
for i, s in enumerate("-+"):
    hole(f"Safety Stop Insert {i+1}", [f"{s}xs", "0 mm", "0 mm"], "ins_hole", "ins_dp", "Dovetail Plate", [0, 0, 1])
add("body.print_face", body="Dovetail Plate", point=[0, 12, 10])

# ---- Clamp Body with the fixed jaw, the clamp nut's pocket and the tripod nut's pocket
cur[0] = "clamp"
J = lambda s: [  # a jaw's inner profile on side s (+1 / -1), from the clamp's top up, the 45 degree face on the plate's bevel
    [f"{s}*(wb/2 + jaw_c)", "0 mm"], [f"{s}*(wb/2 + jaw_c)", "hv - jaw_c"], [f"{s}*(wt/2 + jaw_c)", "zt - jaw_c"], [f"{s}*(wt/2 + jaw_c)", "hj"]]
poly("Clamp Body Section", "YZ", "-Lc/2", [["yf", "-hb"], ["ye", "-hb"], ["ye", "0 mm"], J(-1)[0], J(-1)[1], J(-1)[2], J(-1)[3], ["yf", "hj"]])
ext("Clamp Body Section", "Lc", body="Clamp Body")
add("sketch.create", plane="XZ", name="Clamp Nut Pocket", offset="ny")
add("sketch.rectangle.two_point", p0=["-(nut_f + nut_c)/2", "hb"], p1=["(nut_f + nut_c)/2", "-(zs + (nut_f + nut_c)/sqrt(3))"])
add("sketch.finish"); ext("Clamp Nut Pocket", "nut_t + nut_c", op="cut", target="Clamp Body")
hole("Clamp Screw Hole", ["0 mm", "ye", "zs"], "q_d", "ye - ny + 7 mm", "Clamp Body", [0, -1, 0])
add("sketch.create", plane="XY", name="Tripod Nut Pocket", offset="-hb")
R = "(nut_f + nut_c)/sqrt(3)"
pts = [[f"({R})*cos({a} deg)", f"-12 mm + ({R})*sin({a} deg)"] for a in (0, 60, 120, 180, 240, 300)]
add("sketch.line", closed=True, points=pts); add("sketch.finish"); ext("Tripod Nut Pocket", "nut_t + nut_c", op="cut", target="Clamp Body")
hole("Tripod Screw Hole", ["0 mm", "-12 mm", "-hb + nut_t + nut_c"], "q_d", "8 mm", "Clamp Body", [0, 0, 1])
add("body.print_face", body="Clamp Body", point=[0, -25, -16])

# ---- Moving Jaw: lip over the plate's +Y bevel, a leg down the body's end face; built clamped, then the screw pulls it in
poly("Moving Jaw Section", "YZ", "-Lc/2", [J(1)[0], J(1)[1], J(1)[2], J(1)[3], ["ye + jg + jt", "hj"], ["ye + jg + jt", "-hb"], ["ye + jg", "-hb"], ["ye + jg", "0 mm"]])
ext("Moving Jaw Section", "Lc", body="Moving Jaw")
hole("Moving Jaw Screw Hole", ["0 mm", "ye + jg + jt", "zs"], "q_d", "jt", "Moving Jaw", [0, -1, 0])
add("body.print_face", body="Moving Jaw", point=[10, 26, -10])

add("inspect.interference")
json.dump({"commands": c}, open(os.path.join(here, "build.json"), "w"), indent=1)
x = [k for k in c if k["command"] not in ("inspect.interference", "body.print_face")]
x += [{"command": "solid.move", "params": {"bodies": ["Dovetail Plate"], "translate": [0, 0, 30], "name": "Explode Plate"}},
      {"command": "solid.move", "params": {"bodies": ["Moving Jaw"], "translate": [0, 25, 0], "name": "Explode Moving Jaw"}}]
json.dump({"commands": x}, open(os.path.join(here, "exploded-build.json"), "w"), indent=1)
os.makedirs(os.path.join(here, "subassemblies"), exist_ok=True)
for n, cmds in SUB.items():
    json.dump({"commands": PARAMS + cmds}, open(os.path.join(here, "subassemblies", f"{n}.build.json"), "w"), indent=1)
