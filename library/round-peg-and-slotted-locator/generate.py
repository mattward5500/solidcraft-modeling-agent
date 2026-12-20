"""Writes build.json, exploded-build.json and cutaway-build.json for round-peg-and-slotted-locator. Edit this, not those.

Two printed parts meet at a flat seam. Part A carries two round pegs; Part B has a round hole for the first peg and a
slot for the second. The round hole sets Part B's position in X and Y; the slot runs along the line between the pegs,
so it stops rotation but lets the second peg sit anywhere within slot_ext of its nominal place. If the pegs' spacing
prints a little long or short, the slot takes it and nothing binds.

The joint only locates. Hold the parts with screws, a clip or glue.

World: X along the line of the pegs, Z up through the seam, Z = 0 at the seam. pitch_err moves Part A's second peg to
stand in for a printed spacing error; sep lifts Part B off along the assembly direction (+Z).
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
 ("pitch", "40 mm", "Peg spacing. Range 20 to 40 mm.", False, True),
 ("pitch_err", "0 mm", "Printed error in the second peg's position, to check the slot. Range -0.5 to 0.5 mm, inside the smallest slot_ext.", False, True),
 ("sep", "0", "Part B lifted off along +Z: 0 seated, 1 clear of the pegs. Range 0 to 1.", True, True),
 ("peg_d", "6 mm", "Peg diameter. Range 4 to 10 mm.", False, False),
 ("peg_l", "6 mm", "Peg length above the seam. Range 4 to 10 mm.", False, False),
 ("loc_c", "0.15 mm", "Diametral gap round the first peg in its hole: a locating fit. Range 0.1 to 0.4 mm.", False, False),
 ("slot_c", "0.15 mm", "Gap across the slot. Range 0.1 to 0.4 mm.", False, False),
 ("slot_ext", "1 mm", "Slot length each way past the second peg's nominal place. Range 0.5 to 2 mm.", False, False),
]:
    par(n, e, cm, ul, fav)
for n, e, cm in [("L", "60 mm", "Parts' length."), ("Wd", "20 mm", "Parts' width."), ("Ht", "12 mm", "Each part's height."),
                 ("ch", "0.6 mm", "Lead-in chamfer at each peg's tip."), ("bot", "0.5 mm", "Hole and slot depth past the peg's tip.")]:
    par(n, e, "Fixed constant: " + cm)
par("lift", "peg_l + 5 mm", "Derived: Part B's travel at sep 1.")

A, B = "Part A", "Part B"
box("Part A Block", "-L/2", "L/2", "-Wd/2", "Wd/2", "-Ht", "Ht", body=A)
for nm, x in (("Round", "-pitch/2"), ("Slotted", "pitch/2 + pitch_err")):
    cyl(f"{nm} Peg", [x, "0 mm", "0 mm"], [0, 0, 1], "peg_d", "peg_l - ch", target=A)
    cone(f"{nm} Peg Lead-in", [x, "0 mm", "peg_l - ch"], [0, 0, 1], "peg_d", "peg_d - 2*ch", "ch", target=A)
pf(A, ["0 mm", "0 mm", "-Ht"])
box("Part B Block", "-L/2", "L/2", "-Wd/2", "Wd/2", "0 mm", "Ht", body=B)
hole("Locating Hole", ["-pitch/2", "0 mm", "0 mm"], "peg_d + loc_c", "peg_l + bot", B, [0, 0, 1])
sk("Locating Slot", "0 mm")
add("sketch.slot.center_to_center", p0=["pitch/2 - slot_ext", "0 mm"], p1=["pitch/2 + slot_ext", "0 mm"], width="peg_d + slot_c")
add("sketch.finish")
ext("Locating Slot", "peg_l + bot", op="cut", target=B)
pf(B, ["0 mm", "0 mm", "0 mm"])
mv([B], ["0 mm", "0 mm", "sep*lift"], "Part B lifted")
add("inspect.interference")

if __name__ == "__main__":
    write([([B], [0, 0, 25])], (([-40, 40, -15, 0, -20, 45]), [A, B]), ([-45, 0, 14], [0, 0, 1], 14))
