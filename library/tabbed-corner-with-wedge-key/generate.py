"""Writes build.json, exploded-build.json and cutaway-build.json for tabbed-corner-with-wedge-key. Edit this, not those.

A flat-pack 90 degree corner. Panel A stands upright; Panel B lies flat against its inside face, and B's two tabs pass
through slots in A and stand out past A's outside face. Each tab has a slot through it, and a tapered Wedge (1 in 6)
dropped into that slot bears on A's outside face and on the slot's sloped outer face. Driving the Wedge down pulls the
tab outwards, which pulls B's shoulder tight against A's inside face (a tusk tenon). The slot's inner face sits 0.5 mm
inside A's outside face, so the Wedge never bears on it and the pull always comes through.

World: X across A's thickness (A from X = 0 to t, its outside face at X = 0), Y along the corner, Z up. drive lowers
the Wedges: 1 driven home (bearing on both faces), 0 raised 6 mm (loose, 1 mm short of bearing).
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
 ("drive", "1", "Wedges driven: 1 home, bearing on both faces; 0 raised 6 mm. Range 0 to 1.", True, True),
 ("tc", "0.3 mm", "Gap round each tab in Panel A's slot (total). Range 0.2 to 0.5 mm.", False, False),
 ("wc", "0.3 mm", "Gap each side of a Wedge across its tab's slot (total). Range 0.2 to 0.5 mm.", False, False),
 ("ext", "18 mm", "Tabs' reach past Panel A's outside face. Range 14 to 24 mm.", False, False),
 ("w0", "5 mm", "Wedge thickness at the tab's mid-height when driven. Range 4 to 6 mm.", False, False),
]:
    par(n, e, cm, ul, fav)
for n, e, cm in [("t", "6 mm", "Panel thickness."), ("pw", "60 mm", "Panel width along the corner."), ("ph", "60 mm", "Panel A's height and Panel B's depth."),
                 ("zb", "10 mm", "Panel B's underside above Panel A's foot."), ("ty", "15 mm", "Tabs' centres either side of the middle."), ("tw", "12 mm", "Tab width."),
                 ("ww", "6 mm", "Wedge width."), ("kw", "1/6", "Wedge taper: 1 mm thicker per 6 mm up."), ("wl", "22 mm", "Wedge length."), ("dr", "0.5 mm", "Tab slot's inner face inside A's outside face.")]:
    par(n, e, "Fixed constant: " + cm, unitless=(n == "kw"))
for n, e, cm in [("zc", "zb + t/2", "Tabs' mid-height."), ("zw0", "zc - wl/2", "Wedge's lower end when driven."),
                 ("rise", "(1 - drive)*6 mm", "Wedge raised by.")]:
    par(n, e, "Derived: " + cm)

PA, PB = "Panel A", "Panel B"
WD = ["Wedge Left", "Wedge Right"]
box("Panel A Plate", "0 mm", "t", "-pw/2", "pw/2", "0 mm", "ph", body=PA)
for nm, s in (("Left", -1), ("Right", 1)):
    box(f"Panel A Slot {nm}", "0 mm", "t", f"{s}*ty - (tw + tc)/2", f"{s}*ty + (tw + tc)/2", "zb - tc/2", "t + tc", op="cut", target=PA)
pf(PA, ["0 mm", "0 mm", "ph - 5 mm"])
box("Panel B Plate", "t", "t + ph", "-pw/2", "pw/2", "zb", "t", body=PB)
for nm, s in (("Left", -1), ("Right", 1)):
    box(f"Panel B Tab {nm}", "-ext", "t", f"{s}*ty - tw/2", f"{s}*ty + tw/2", "zb", "t", target=PB)
    # XZ sketch: (X, -Z), extruded along +Y from its offset
    poly(f"Panel B Wedge Slot {nm}", "XZ", f"{s}*ty - (ww + wc)/2",
         [["dr", "-(zb - 1 mm)"], ["dr", "-(zb + t + 1 mm)"], ["-(w0 + (zb + t + 1 mm - zc)*kw)", "-(zb + t + 1 mm)"], ["-(w0 + (zb - 1 mm - zc)*kw)", "-(zb - 1 mm)"]],
         "ww + wc", op="cut", target=PB)
pf(PB, ["t + ph/2", "0 mm", "zb"])
for (nm, s), W in zip((("Left", -1), ("Right", 1)), WD):
    poly(f"{W} Body", "XZ", f"{s}*ty - ww/2",
         [["0 mm", "-zw0"], ["0 mm", "-(zw0 + wl)"], ["-(w0 + wl/2*kw)", "-(zw0 + wl)"], ["-(w0 - wl/2*kw)", "-zw0"]], "ww", body=W)
    pf(W, ["-2 mm", f"{s}*ty - ww/2", "zc"])
mv(WD, ["0 mm", "0 mm", "rise"], "Wedges raised")
add("inspect.interference")

if __name__ == "__main__":
    write([(WD, [0, 0, 40]), ([PB], [40, 0, 0])], (([-40, 80, -40, -15, -5, 80]), [PA, PB] + WD), ([-12, -15, 75], [0, 0, -1], 16))
