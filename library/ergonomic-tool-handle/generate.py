"""Writes build.json, exploded-build.json and the subassembly scripts for ergonomic-tool-handle. Edit this, not those.

A screwdriver handle for 1/4 in hex bits. The grip is one sweep: an elliptical section swept along the handle's axis,
scaled by a spline rail through three points (neck, belly, end) that gives its side outline. A copper ferrule (a
12 mm length of 1/2 in Type L copper tube) presses onto a seat at the front; a 1/4 in hex bore holds the bit and a
6 x 2 mm magnet at its bottom holds the bit in.

  grip     Handle: the swept grip, the ferrule seat, the hex bore and the magnet pocket.
  ferrule  Ferrule, Bit, Magnet: the bought parts, placed in their seats.

World frame: the handle's axis on +X, X = 0 the front face of the ferrule seat (and the ferrule's front), Z up.
The ferrule seat, hex bore and magnet pocket are all measured from X = 0, so changing the grip's length moves only the
back end: the seat stays where it is.
"""
import json, sys, os

c = []
SUB = {"grip": [], "ferrule": []}
cur = [None]
PARAMS = []
def add(cmd, **p):
    k = {"command": cmd, "params": p}; c.append(k)
    if cur[0]: SUB[cur[0]].append(k)
def par(n, e, cm, **kw):
    k = {"command": "parameters.add", "params": dict(name=n, expression=e, comment=cm, **kw)}; c.append(k); PARAMS.append(k)

par("grip_l", "110 mm", "Grip length, the shoulder behind the ferrule to the back end. Range 90 to 130 mm.", favorite=True)
par("r_neck", "10 mm", "Grip half-width at the neck, behind the ferrule. Range 9 to 12 mm.", favorite=True)
par("r_belly", "15 mm", "Grip half-width at the belly, its widest point. Range 12 to 17 mm.", favorite=True)
par("r_end", "12 mm", "Grip half-width at the back end. Range 10 to 14 mm.", favorite=True)
par("belly_f", "0.65", "Belly position as a share of the grip length from the neck. Range 0.5 to 0.75.", unit="", favorite=True)
par("flat_k", "0.85", "Section depth (Z) as a share of its width (Y): below 1 flattens the grip so it doesn't roll. Range 0.75 to 1.", unit="", favorite=True)
F = [
 ("fer_od", "15.875 mm", "Fixed: ferrule outside diameter, 1/2 in Type L copper tube (0.625 in, CDA table 14.2b)."),
 ("fer_id", "13.843 mm", "Fixed: ferrule inside diameter, 1/2 in Type L copper tube (0.545 in, CDA table 14.2b); the seat's diameter."),
 ("fer_l", "12 mm", "Fixed: ferrule length, cut from the tube; the seat's length."),
 ("hex_af", "6.35 mm", "Fixed: 1/4 in hex bit across flats (DIN ISO 1173, 6.3 drive)."),
 ("hex_c", "0.1 mm", "Fixed: hex bore clearance across flats."),
 ("hex_depth", "15 mm", "Fixed: hex bore depth from the front."),
 ("bit_l", "25 mm", "Fixed: bit length (Wera 1/4 in bits, 25 mm overall)."),
 ("mag_d", "6 mm", "Fixed: magnet diameter (6 x 2 mm disc, inventory)."),
 ("mag_t", "2 mm", "Fixed: magnet thickness."),
 ("mag_c", "0.1 mm", "Fixed: magnet pocket clearance on the diameter."),
 ("r_round", "4 mm", "Fixed: round on the back end's edge."),
]
for n, e, cm in F: par(n, e, cm)
Dv = [
 ("x0", "fer_l", "Derived: the shoulder, where the grip starts."),
 ("x1", "fer_l + grip_l", "Derived: the back end."),
 ("xb", "fer_l + grip_l * belly_f", "Derived: the belly."),
 ("hex_r", "(hex_af + hex_c) / sqrt(3)", "Derived: hex bore's corner radius."),
]
for n, e, cm in Dv: par(n, e, cm)

def sk(name, plane, off=None): add("sketch.create", plane=plane, name=name, **({"offset": off} if off is not None else {}))
def fin(): add("sketch.finish")
def circ(cx, cy, r): add("sketch.circle.center", center=[cx, cy], diameter=f"2 * ({r})")
def ext(sketch, dist, body=None, op="join", target=None):
    if body: add("solid.extrude", sketch=sketch, distance=dist, name=sketch, body_name=body)
    else: add("solid.extrude", sketch=sketch, distance=dist, operation=op, targets=[target], name=sketch)
def hexagon(r):
    """Regular hexagon about the YZ sketch origin, corners at +-Y (flats top and bottom), corner radius r."""
    pts = [[f"({r}) * cos({60 * i} deg)", f"({r}) * sin({60 * i} deg)"] for i in range(6)]
    add("sketch.line", closed=True, points=pts)

# ============ grip ==========================================================================================
cur[0] = "grip"
sk("Grip Path", "XY"); add("sketch.line", points=[["x0", "0 mm"], ["x1", "0 mm"]]); fin()
sk("Grip Rail", "XY"); add("sketch.spline.fit_point", points=[["x0", "r_neck"], ["xb", "r_belly"], ["x1", "r_end"]]); fin()
sk("Grip Section", "YZ", "x0"); add("sketch.ellipse", center=["0 * r_neck", "0 * r_neck"], major=["r_neck", "0 * r_neck"], minor_radius="r_neck * flat_k"); fin()
add("solid.sweep", sketch="Grip Section", path_sketch="Grip Path", path=["l1"], rails=[{"sketch": "Grip Rail", "curves": ["s1"]}],
    name="Grip Sweep", body_name="Handle")
sk("Ferrule Seat", "YZ", "0 mm"); circ("0 mm", "0 mm", "fer_id / 2"); fin(); ext("Ferrule Seat", "fer_l", target="Handle")
add("solid.fillet", edges=[[122, 0, 10.2]], radius="r_round", body="Handle", name="Back Round")
sk("Hex Bore", "YZ", "0 mm"); hexagon("hex_r"); fin(); ext("Hex Bore", "hex_depth", op="cut", target="Handle")
sk("Magnet Pocket", "YZ", "hex_depth"); circ("0 mm", "0 mm", "(mag_d + mag_c) / 2"); fin(); ext("Magnet Pocket", "mag_t", op="cut", target="Handle")
cur[0] = None

# ============ bought parts ==================================================================================
cur[0] = "ferrule"
sk("Ferrule", "YZ", "0 mm"); circ("0 mm", "0 mm", "fer_od / 2"); circ("0 mm", "0 mm", "fer_id / 2"); fin(); ext("Ferrule", "fer_l", body="Ferrule")
sk("Bit", "YZ", "hex_depth - bit_l"); hexagon("hex_af / sqrt(3)"); fin(); ext("Bit", "bit_l", body="Bit")
sk("Magnet", "YZ", "hex_depth"); circ("0 mm", "0 mm", "mag_d / 2"); fin(); ext("Magnet", "mag_t", body="Magnet")
cur[0] = None

add("body.print_face", body="Handle", point=[122, 0, 0])
add("inspect.interference")
out = sys.argv[1] if len(sys.argv) > 1 else "build.json"
here = os.path.dirname(os.path.abspath(out))
json.dump({"commands": c}, open(out, "w"), indent=1)
x = [k for k in c if k["command"] not in ("inspect.interference", "body.print_face")]
def mv(b, v): x.append({"command": "solid.move", "params": {"bodies": b, "translate": [f"{v[0]} mm", f"{v[1]} mm", f"{v[2]} mm"], "name": "Explode " + b[0]}})
mv(["Ferrule"], (-30, 0, 0)); mv(["Bit"], (-60, 0, 0)); mv(["Magnet"], (-45, 0, 0))
json.dump({"commands": x}, open(out.replace("build.json", "exploded-build.json"), "w"), indent=1)
os.makedirs(os.path.join(here, "subassemblies"), exist_ok=True)
for name, cmds in SUB.items():
    json.dump({"commands": PARAMS + cmds}, open(os.path.join(here, "subassemblies", f"{name}.build.json"), "w"), indent=1)
