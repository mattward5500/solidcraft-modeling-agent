"""Writes build.json, exploded-build.json and cutaway-build.json for stepped-lap-seam. Edit this, not those.

A rectangular housing printed in two sections meets at a stepped lap. Section A's wall carries an inner lip (the
tongue) past the seam; Section B's wall is thinned on the inside (the rebate) to take it. Each is half the wall less
half the gap, so the two overlap by lap with gap sc between them and the seam shows only as a line on the outside.

The outer size (Wo x Ho) is set on its own and the wall thickness t is measured inwards from it, so changing t moves
only the inside faces, the tongue and the rebate: the exterior profile stays the same.

World: X along the housing, X = 0 at the seam, the housing's outside from -Wo/2 to Wo/2 in Y and from 0 to Ho in Z. sep
pulls Section B off along +X.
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
        P[k["params"]["name"]] = eval(ex, {"pi": math.pi, "sqrt": math.sqrt, "tan": math.tan, "atan": math.atan, "max": max, "min": min}, P)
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
 ("t", "2.5 mm", "Wall thickness, measured inwards from the outer size. Range 1.6 to 4 mm.", False, True),
 ("sep", "0", "Section B pulled off along +X: 0 seated, 1 clear of the tongue. Range 0 to 1.", True, True),
 ("lap", "8 mm", "Overlap of tongue and rebate. Range 4 to 15 mm.", False, False),
 ("sc", "0.2 mm", "Gap between the tongue and the rebate's face. Range 0.1 to 0.4 mm.", False, False),
 ("eg", "0.3 mm", "Gap at the tongue's end. Range 0.2 to 0.6 mm.", False, False),
]:
    par(n, e, cm, ul, fav)
for n, e, cm in [("Wo", "60 mm", "Outer width."), ("Ho", "40 mm", "Outer height."), ("ls", "50 mm", "Each section's length.")]:
    par(n, e, "Fixed constant: " + cm)
par("s_t", "t/2 + sc/2", "Derived: the tongue's outer face, in from the outside.")
par("s_r", "t/2 - sc/2", "Derived: the rebate's face, in from the outside: Section B's skin over the tongue.")
par("travel", "lap + 5 mm", "Derived: Section B's travel at sep 1.")

A, B = "Section A", "Section B"
box("Section A Wall", "-ls", "0 mm", "-Wo/2", "Wo/2", "0 mm", "Ho", body=A)
box("Section A Tongue", "0 mm", "lap - eg", "-Wo/2 + s_t", "Wo/2 - s_t", "s_t", "Ho - 2*s_t", target=A)
box("Section A Hollow", "-ls", "lap - eg", "-Wo/2 + t", "Wo/2 - t", "t", "Ho - 2*t", op="cut", target=A)
pf(A, ["-ls", "-Wo/2 + t/2", "Ho/2"])
box("Section B Wall", "0 mm", "ls", "-Wo/2", "Wo/2", "0 mm", "Ho", body=B)
box("Section B Hollow", "0 mm", "ls", "-Wo/2 + t", "Wo/2 - t", "t", "Ho - 2*t", op="cut", target=B)
box("Section B Rebate", "0 mm", "lap", "-Wo/2 + s_r", "Wo/2 - s_r", "s_r", "Ho - 2*s_r", op="cut", target=B)
pf(B, ["ls", "-Wo/2 + t/2", "Ho/2"])
mv([B], ["sep*travel", "0 mm", "0 mm"], "Section B pulled off")
add("inspect.interference")

if __name__ == "__main__":
    write([([B], [30, 0, 0])], (([-60, 70, -40, 0, -5, 50]), [A, B]), ([20, -45, 20], [-1, 0, 0], 14))
