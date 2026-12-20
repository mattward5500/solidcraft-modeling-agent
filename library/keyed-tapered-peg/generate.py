"""Writes build.json, exploded-build.json and cutaway-build.json for keyed-tapered-peg. Edit this, not those.

Part A, a plate, carries one tapered peg under a seating shoulder. Part B, a block, has the matching tapered socket.
- The taper (7 mm to 5 mm over 10 mm) centres the peg as it goes in, with gap all round once seated.
- A flat on one side of the peg, 2 mm off its axis, and the matching flat in the socket make it asymmetric: the peg goes
  in one way only, and turned 180 degrees it can't enter.
- The shoulder, a 12 mm collar 1.5 mm tall, lands on Part B's top face and sets the depth, so the taper never wedges
  and the plate's own face never has to match.
- A 3.5 mm push-out hole from Part B's underside reaches the socket's bottom: push a rod through it to free the peg.

World: Z up, Z = 0 at Part B's top face, the peg's axis at X = Y = 0, the flat on the +X side. sep lifts Part A along
+Z, the assembly direction reversed.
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
 ("sep", "0", "Part A lifted along +Z: 0 seated, 1 clear of the socket. Range 0 to 1.", True, True),
 ("d1", "7 mm", "Peg diameter at the shoulder. Range 6 to 10 mm.", False, True),
 ("d2", "5 mm", "Peg diameter at the tip. Range 4.5 to 6 mm, under d1 and over 2 x fa.", False, False),
 ("tl", "10 mm", "Peg length below the shoulder. Range 8 to 14 mm.", False, False),
 ("fa", "2 mm", "Key flat's distance from the peg's axis. Range 1.5 to 2.2 mm (inside the tip's radius).", False, False),
 ("tc", "0.2 mm", "Diametral gap round the taper, and twice the gap at the flat. Range 0.1 to 0.4 mm.", False, False),
]:
    par(n, e, cm, ul, fav)
for n, e, cm in [("L", "40 mm", "Parts' length."), ("Wd", "30 mm", "Parts' width."), ("bh", "16 mm", "Part B's height."), ("pt", "4 mm", "Part A's plate thickness."),
                 ("sh_d", "12 mm", "Seating shoulder diameter."), ("sh_h", "1.5 mm", "Seating shoulder height: the gap it leaves between the plate and Part B."),
                 ("bot", "0.5 mm", "Socket depth past the peg's tip."), ("po_d", "3.5 mm", "Push-out hole diameter.")]:
    par(n, e, "Fixed constant: " + cm)
par("lift", "tl + 5 mm", "Derived: Part A's travel at sep 1.")
par("ds_bot", "d2 + tc - (d1 - d2)*bot/tl", "Derived: socket diameter at its bottom, on the same taper.")

A, B = "Part A", "Part B"
box("Part A Plate", "-L/2", "L/2", "-Wd/2", "Wd/2", "sh_h", "pt", body=A)
cyl("Part A Shoulder", ["0 mm", "0 mm", "0 mm"], [0, 0, 1], "sh_d", "sh_h", target=A)
cone("Part A Peg", ["0 mm", "0 mm", "0 mm"], [0, 0, -1], "d1", "d2", "tl", target=A)
box("Part A Key Flat", "fa", "d1/2 + 1 mm", "-d1/2 - 1 mm", "d1/2 + 1 mm", "-tl", "tl", op="cut", target=A)
pf(A, ["0 mm", "0 mm", "sh_h + pt"])
box("Part B Block", "-L/2", "L/2", "-Wd/2", "Wd/2", "-bh", "bh", body=B)
cone("Part B Socket", ["0 mm", "0 mm", "0 mm"], [0, 0, -1], "d1 + tc", "ds_bot", "tl + bot", op="cut", target=B)
box("Part B Key Flat", "fa + tc/2", "d1/2 + 2 mm", "-d1/2 - 2 mm", "d1/2 + 2 mm", "-tl - bot", "tl + bot", target=B)
hole("Push-out Hole", ["0 mm", "0 mm", "-bh"], "po_d", "bh - tl - bot", B, [0, 0, 1])
pf(B, ["-L/2 + 5 mm", "0 mm", "-bh"])
mv([A], ["0 mm", "0 mm", "sep*lift"], "Part A lifted")
add("inspect.interference")

if __name__ == "__main__":
    write([([A], [0, 0, 22])], (([-30, 30, -20, 0, -20, 40]), [A, B]), ([-25, 0, 12], [0, 0, -1], 14))
