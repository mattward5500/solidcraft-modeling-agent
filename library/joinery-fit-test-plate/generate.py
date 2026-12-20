"""Joinery fit-test plate: one plate with three rows of test openings (round, flat, dovetail), each six steps looser,
labelled by notches, and three test keys at nominal size. Print it once per printer, material and orientation to pick
the gaps for the printed joinery kit.

Run: python3 generate.py  (writes build.json, exploded-build.json and cutaway-build.json)."""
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
 ("col", "3", "Column the three keys sit in, 1 to 6.", True, True),
 ("key_out", "0", "Keys drawn out: peg and tab up along +Z, dovetail key out the back along +Y. 0 in, 1 clear.", True, True),
] + [(f"c{k}", v, f"Column {k}'s gap per side (radial for the round hole, square to each flank for the dovetail). Range 0 to 0.6 mm.", False, False)
     for k, v in zip(range(1, 7), ("0.05 mm", "0.1 mm", "0.15 mm", "0.2 mm", "0.3 mm", "0.45 mm"))]:
    par(n, e, cm, ul, fav)
for n, e, cm in [
 ("pl", "104 mm", "Plate length (X)."), ("pdp", "60 mm", "Plate depth (Y)."), ("pt", "8 mm", "Plate thickness: the length of fit each key tests."),
 ("x0", "12 mm", "First column's centre."), ("pitch", "16 mm", "Column pitch."),
 ("ya", "12 mm", "Round row's centre line."), ("yb", "30 mm", "Flat row's centre line."), ("yc", "42 mm", "Dovetail row's blind end; the grooves open at the back edge."),
 ("pd", "6 mm", "Round test peg diameter (round-peg-and-slotted-locator's peg)."), ("fd", "10 mm", "Peg's grip flange diameter."),
 ("tb", "4 mm", "Flat test tab thickness."), ("tlen", "12 mm", "Flat test tab length."),
 ("wk", "8 mm", "Dovetail key width at the top face."), ("dd", "4 mm", "Dovetail depth."), ("ang", "15 deg", "Dovetail flank angle from vertical (sliding-dovetail-with-removable-stop)."),
 ("kl", "16 mm", "Dovetail key length."), ("ins", "7 mm", "How far the peg and tab go in, leaving 1 mm below."), ("gh", "3 mm", "Grip height on the peg and tab."),
 ("nw", "1 mm", "Label notch width."), ("nd", "1.5 mm", "Label notch depth into the edge."), ("ns", "2 mm", "Label notch spacing."),
]:
    par(n, e, "Fixed constant: " + cm)
for n, e, cm in [("ta", "sin(ang)/cos(ang)", "Flank slope."), ("xk", "x0 + pitch*(col - 1)", "Keys' column centre."), ("lift", "pt + 6 mm", "Peg and tab lift at key_out 1."), ("ktrav", "kl + 4 mm", "Dovetail key travel at key_out 1.")]:
    par(n, e, "Derived: " + cm)

PL, PG, TB, DK = "Test Plate", "Round Test Peg", "Flat Test Tab", "Dovetail Test Key"
box("Plate Block", "0 mm", "pl", "0 mm", "pdp", "0 mm", "pt", body=PL)
for k in range(1, 7):
    x = f"x0 + {k - 1}*pitch"; g = f"c{k}"; fo = f"{g}/cos(ang)"
    hole(f"Round Hole {k}", [x, "ya", "0 mm"], f"pd + 2*{g}", "pt", PL, [0, 0, 1])
    box(f"Flat Slot {k}", f"{x} - tb/2 - {g}", f"{x} + tb/2 + {g}", f"yb - tlen/2 - {g}", f"yb + tlen/2 + {g}", "0 mm", "pt", op="cut", target=PL)
    poly(f"Dovetail Groove {k}", "XZ", "yc", [[f"{x} - wk/2 - {fo}", "-pt"], [f"{x} + wk/2 + {fo}", "-pt"],
                                               [f"{x} + wk/2 + (dd + {g})*ta + {fo}", f"-(pt - dd - {g})"], [f"{x} - wk/2 - (dd + {g})*ta - {fo}", f"-(pt - dd - {g})"]], "pdp - yc", op="cut", target=PL)
    for i in range(k):   # column label: k notches in the front edge
        nx = f"{x} + ({i} - {(k - 1)/2})*ns"
        box(f"Column {k} Notch {i + 1}", f"{nx} - nw/2", f"{nx} + nw/2", "-1 mm", "nd", "-1 mm", "pt + 2 mm", op="cut", target=PL)
for r, (nm, y) in enumerate((("Round", "ya"), ("Flat", "yb"), ("Dovetail", "(yc + pdp)/2")), start=1):
    for i in range(r):   # row label: 1, 2 or 3 notches in the left edge
        ny = f"{y} + ({i} - {(r - 1)/2})*ns"
        box(f"{nm} Row Notch {i + 1}", "-1 mm", "nd", f"{ny} - nw/2", f"{ny} + nw/2", "-1 mm", "pt + 2 mm", op="cut", target=PL)
pf(PL, ["pl/2", "pdp/2", "0 mm"])

# the keys are drawn at x = 0, where their print faces are marked, then moved to their column
cyl("Peg Shaft", ["0 mm", "ya", "pt - ins"], [0, 0, 1], "pd", "ins", body=PG)
cyl("Peg Grip", ["0 mm", "ya", "pt"], [0, 0, 1], "fd", "gh", target=PG)
pf(PG, ["0 mm", "ya", "pt + gh"])
box("Tab Blade", "-tb/2", "tb/2", "yb - tlen/2", "yb + tlen/2", "pt - ins", "ins", body=TB)
box("Tab Grip", "-4 mm", "4 mm", "yb - 8 mm", "yb + 8 mm", "pt", "gh", target=TB)
pf(TB, ["0 mm", "yb", "pt + gh"])
poly("Key Section", "XZ", "pdp - kl", [["-wk/2", "-pt"], ["wk/2", "-pt"], ["wk/2 + dd*ta", "-(pt - dd)"], ["-wk/2 - dd*ta", "-(pt - dd)"]], "kl", body=DK)
box("Key Grip", "-2 mm", "2 mm", "pdp - 8 mm", "pdp", "pt", "4 mm", target=DK)
pf(DK, ["0 mm", "pdp - 8 mm", "pt - dd"])
mv([PG, TB, DK], ["xk", "0 mm", "0 mm"], "Keys to their column")
mv([PG, TB], ["0 mm", "0 mm", "key_out*lift"], "Peg and tab drawn out")
mv([DK], ["0 mm", "key_out*ktrav", "0 mm"], "Dovetail key drawn out")
add("inspect.interference")

if __name__ == "__main__":
    write([([PG, TB], [0, 0, 25]), ([DK], [0, 30, 0])], (([44, 130, -10, 70, -5, 40]), [PL, PG, TB, DK]), ([30, -8, 4], [0, 0, 1], 20))
