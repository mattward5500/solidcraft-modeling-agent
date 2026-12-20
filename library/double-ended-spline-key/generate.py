"""Writes build.json, exploded-build.json and cutaway-build.json for double-ended-spline-key. Edit this, not those.

Two flat panels meet edge to edge at Y = 0. Each has a dovetail groove along its edge, mouth gm wide at the edge and gw
wide gd deep inside the panel. The Key is a printed bar, in nk short segments, whose section is two dovetails back to back (a bow tie): each
half fills one panel's groove kc inside it. Slid in from one end along X, it holds the panels flush and stops them
pulling apart, with no fastener showing on either face. A broken Key slides out and a new one slides in.

World: X along the seam, Y across it (Panel A at -Y, Panel B at +Y), Z up through the panels' thickness, Z = 0 at
their bottom faces. slide pulls the Key out along -X.
"""
import json, os, math, re

here = os.path.dirname(os.path.abspath(__file__))
c = []
PARAMS = []
def add(cmd, **p):
    k = {"command": cmd, "params": p}; c.append(k)
    if cmd == "parameters.add": PARAMS.append(k)
def par(n, e, cm, unitless=False, fav=False):
    add("parameters.add", name=n, expression=e, comment=cm, **({"unit": ""} if unitless else {}), **({"favorite": True} if fav else {}))
def sk(name, z, plane="XY"): add("sketch.create", plane=plane, name=name, offset=z)
def ext(name, h, body=None, op="join", target=None):
    if body: add("solid.extrude", sketch=name, distance=h, name=name, body_name=body)
    else: add("solid.extrude", sketch=name, distance=h, operation=op, targets=[target], name=name)
def box(name, x0, x1, y0, y1, z0, h, body=None, op="join", target=None):
    sk(name, z0); add("sketch.rectangle.two_point", p0=[x0, y0], p1=[x1, y1]); add("sketch.finish"); ext(name, h, body, op, target)
def poly(name, plane, off, pts, h, body=None, op="join", target=None):
    sk(name, off, plane); add("sketch.line", closed=True, points=pts); add("sketch.finish"); ext(name, h, body, op, target)
def hole(name, pos, d, depth, target, direction=None, **kw):
    add("solid.hole", position=pos, diameter=d, depth=depth, type=kw.pop("type", "simple"), name=name, targets=[target],
        **({"direction": direction} if direction else {}), **kw)
def cyl(name, base, axis, d, h, body=None, op="join", target=None):
    add("solid.cylinder", base=base, axis=axis, diameter=d, height=h, name=name, **({"body_name": body} if body else {"operation": op, "targets": [target]}))
def cone(name, base, axis, d, d2, h, body=None, op="join", target=None):
    add("solid.cone", base=base, axis=axis, diameter=d, top_diameter=d2, height=h, name=name, **({"body_name": body} if body else {"operation": op, "targets": [target]}))
def mv(bodies, t, name): add("solid.move", bodies=bodies, translate=t, name=name)
def num(e):
    P = {}
    for k in PARAMS:
        ex = re.sub(r"(\d) ?deg", r"\1*pi/180", k["params"]["expression"]).replace(" mm", "")
        P[k["params"]["name"]] = eval(ex, {"pi": math.pi, "sqrt": math.sqrt, "sin": math.sin, "cos": math.cos, "tan": math.tan, "atan": math.atan, "max": max, "min": min}, P)
    return round(eval(str(e).replace(" mm", ""), {"pi": math.pi, "sqrt": math.sqrt, "tan": math.tan, "max": max, "min": min}, P), 4)
def pf(body, pt): add("body.print_face", body=body, point=[num(v) for v in pt])

def write(exploded_moves, cut_box, arrow):
    """build.json, exploded-build.json (parts apart along the assembly direction) and cutaway-build.json (the
    assembly cut in half by cut_box, the moving part partway out and an arrow along its assembly direction)."""
    json.dump({"commands": c}, open(os.path.join(here, "build.json"), "w"), indent=1)
    base = [k for k in c if k["command"] != "inspect.interference"]
    ex = list(base) + [{"command": "solid.move", "params": {"bodies": b, "translate": t, "name": "Explode " + b[0]}} for b, t in exploded_moves]
    json.dump({"commands": ex}, open(os.path.join(here, "exploded-build.json"), "w"), indent=1)
    cut = list(base) + [{"command": "solid.move", "params": {"bodies": b, "translate": [v*0.4 for v in t], "name": "Part out " + b[0]}} for b, t in exploded_moves]
    (x0, x1, y0, y1, z0, h), bodies = cut_box
    cut += [{"command": "sketch.create", "params": {"plane": "XY", "name": "Cutaway", "offset": z0}},
            {"command": "sketch.rectangle.two_point", "params": {"p0": [x0, y0], "p1": [x1, y1]}}, {"command": "sketch.finish", "params": {}},
            {"command": "solid.extrude", "params": {"sketch": "Cutaway", "distance": h, "operation": "cut", "targets": bodies, "name": "Cutaway"}}]
    base_pt, axis, length = arrow
    cut += [{"command": "solid.cylinder", "params": {"base": base_pt, "axis": axis, "diameter": 2, "height": length, "name": "Assembly Direction", "body_name": "Assembly Direction"}},
            {"command": "solid.cone", "params": {"base": [b + a*length for b, a in zip(base_pt, axis)], "axis": axis, "diameter": 5, "top_diameter": 0.01, "height": 6, "operation": "join", "targets": ["Assembly Direction"], "name": "Assembly Direction Head"}}]
    json.dump({"commands": cut}, open(os.path.join(here, "cutaway-build.json"), "w"), indent=1)

for n, e, cm, ul, fav in [
 ("slide", "0", "Key slid out along -X: 0 home, 1 clear. Range 0 to 1.", True, True),
 ("gd", "6 mm", "Groove depth into each panel. Range 4 to 7 mm.", False, True),
 ("gm", "3 mm", "Groove width at the panel's edge (the dovetail's neck). Range 2.5 to 4 mm.", False, False),
 ("gw", "7 mm", "Groove width at its bottom. Range 5 to 7.5 mm (over gm). With gm 3 and gd 6, the flanks spread 1 in 3, so the panels can part only kc x 3 before the Key holds them.", False, False),
 ("kc", "0.15 mm", "Gap between the Key and each groove. Range 0.1 to 0.3 mm.", False, False),
]:
    par(n, e, cm, ul, fav)
for n, e, cm in [("L", "80 mm", "Seam length."), ("pw", "40 mm", "Each panel's width."), ("t", "10 mm", "Panel thickness: at least 1.25 mm of skin over the widest groove."), ("ke", "0.5 mm", "Keys' ends short of the panels' ends."), ("sg", "0.25 mm", "Gap between Key segments.")]:
    par(n, e, "Fixed constant: " + cm)
par("nk", "4", "Fixed constant: Key segments along the seam. Each is short enough to print standing on its end, with the neck's pull along the layers.", True)
for n, e, cm in [("zc", "t/2", "Groove's centre height."), ("kd", "gd - kc", "Key's reach into each groove."),
                 ("kh", "gm/2 + kd/gd*(gw - gm)/2 - kc", "Key's half-height at its ends."), ("trav", "L + 5 mm", "Keys' travel at slide 1."), ("kl", "(L - 2*ke - (nk - 1)*sg)/nk", "Each Key segment's length.")]:
    par(n, e, "Derived: " + cm)

PA, PB, K = "Panel A", "Panel B", "Key"
for P_, s in ((PA, -1), (PB, 1)):
    box(f"{P_} Plate", "0 mm", "L", "0 mm", f"{s}*pw", "0 mm", "t", body=P_)
    poly(f"{P_} Groove", "YZ", "0 mm", [["0 mm", "zc + gm/2"], [f"{s}*gd", "zc + gw/2"], [f"{s}*gd", "zc - gw/2"], ["0 mm", "zc - gm/2"]], "L", op="cut", target=P_)
    pf(P_, ["L/2", f"{s}*pw", "t/2"])
poly("Key Body", "YZ", "ke", [["-kd", "zc + kh"], ["0 mm", "zc + gm/2 - kc"], ["kd", "zc + kh"], ["kd", "zc - kh"], ["0 mm", "zc - gm/2 + kc"], ["-kd", "zc - kh"]], "kl", body="Key 1")
pf("Key 1", ["ke", "0 mm", "zc"])
add("solid.pattern.rectangular", bodies=["Key 1"], dir1=[1, 0, 0], count1="nk", spacing1="kl + sg", body_name_template="Key {i}", body_name_start=2, name="Key Segments")
mv([f"Key {i}" for i in range(1, 5)], ["-slide*trav", "0 mm", "0 mm"], "Keys slid out")
add("inspect.interference")

if __name__ == "__main__":
    write([([f"Key {i}" for i in range(1, 5)], [-95, 0, 0]), ([PA], [0, -25, 0]), ([PB], [0, 25, 0])], (([40, 120, -50, 50, -10, 20]), [PA, PB] + [f"Key {i}" for i in range(1, 5)]), ([-30, 0, 16], [1, 0, 0], 20))
