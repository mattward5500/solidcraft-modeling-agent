"""Writes build.json, exploded-build.json, cutaway-build.json and envelope-build.json for
sliding-dovetail-with-removable-stop. Edit this, not those.

A Panel slides into a Base along a dovetail groove, from the groove's open end at X = 0 to its blind end at X = 75 mm.
A Stop drops into a pocket across the groove's open end and is screwed down (M3 x 10 into an insert), so the Panel
can't slide out in use. The Stop stands 2 mm proud; its counterbore is dd - 1 mm deep so the M3 x 10
always reaches 5 mm into the insert. Take the Stop out and the Panel slides out the way it came.

The dovetail locates the Panel across and up and down; the Panel's plate floats 0.3 mm over the Base so only the flanks
bear. The groove's flanks lean at ang (15 degrees) and the Panel's tongue follows them dc inside.

slide moves the Panel out along -X (0 seated, 1 clear of the groove); stop_out lifts the Stop out along +Z. The
envelope script adds the space the Panel sweeps through on its way in, as a body, to check against the Base and the Stop.

World: X along the groove, Y across, Z up, Z = 0 at the Base's top face.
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
 ("slide", "0", "Panel slid out along -X: 0 seated, 1 clear of the groove. Range 0 to 1.", True, True),
 ("stop_out", "0", "Stop lifted out along +Z: 0 in place, 1 clear. Range 0 to 1.", True, True),
 ("ang", "15 deg", "Dovetail flank angle from vertical. Range 10 to 20 deg.", False, False),
 ("dd", "6 mm", "Dovetail depth. Range 4 to 8 mm.", False, False),
 ("dc", "0.2 mm", "Gap between the tongue and the groove, across each flank and at the bottom. Range 0.1 to 0.4 mm.", False, False),
 ("sc", "0.2 mm", "Gap round the Stop in its pocket and the groove's mouth. Range 0.1 to 0.4 mm.", False, False),
]:
    par(n, e, cm, ul, fav)
for n, e, cm in [("bl", "80 mm", "Base length."), ("bw", "50 mm", "Base and Panel width."), ("bh", "18 mm", "Base height: room under the deepest groove for the Stop's insert."), ("gl", "75 mm", "Groove length, to its blind end."),
                 ("wt", "10 mm", "Groove width at its mouth."), ("pt", "4 mm", "Panel plate thickness."), ("fl", "0.3 mm", "Panel plate's float over the Base."),
                 ("sx0", "1 mm", "Stop's upstream face."), ("sx1", "9 mm", "Stop's downstream face: 8 mm long round a 6 mm counterbore."), ("eg", "0.3 mm", "End gaps: tongue to Stop and to the groove's blind end."),
                 ("ins_hole", "4.0 mm", "M3 x 5.7 insert hole (hardware/INVENTORY.md)."), ("clear_d", "3.4 mm", "M3 clearance, normal (ISO 273)."),
                 ("head_d", "5.5 mm", "M3 socket head diameter (ISO 4762).")]:
    par(n, e, "Fixed constant: " + cm)
for n, e, cm in [("ta", "sin(ang)/cos(ang)", "Flank slope."), ("wb", "wt + 2*dd*ta", "Groove width at its floor."),
                 ("px0", "sx1 + eg", "Panel's upstream end, seated."), ("px1", "gl - eg", "Panel's downstream end, seated."),
                 ("trav", "gl", "Panel's travel at slide 1.")]:
    par(n, e, "Derived: " + cm)

BS, PN, ST = "Base", "Panel", "Stop"
box("Base Block", "0 mm", "bl", "-bw/2", "bw/2", "-bh", "bh", body=BS)
poly("Base Groove", "YZ", "0 mm", [["-wt/2", "0 mm"], ["wt/2", "0 mm"], ["wb/2", "-dd"], ["-wb/2", "-dd"]], "gl", op="cut", target=BS)
box("Base Stop Pocket", "sx0 - sc", "sx1 + sc", "-wt/2", "wt/2", "-dd - 2 mm", "2 mm", op="cut", target=BS)
hole("Base Stop Insert", ["(sx0 + sx1)/2", "0 mm", "-dd - 2 mm"], "ins_hole", "6.5 mm", BS)
pf(BS, ["bl/2", "bw/2 - 5 mm", "-bh"])
box("Panel Plate", "px0", "px1", "-bw/2", "bw/2", "fl", "pt", body=PN)
poly("Panel Tongue", "YZ", "px0", [["-(wt/2 - dc - fl*ta)", "fl"], ["wt/2 - dc - fl*ta", "fl"], ["wt/2 - dc + (dd - dc)*ta", "-dd + dc"], ["-(wt/2 - dc + (dd - dc)*ta)", "-dd + dc"]], "px1 - px0", target=PN)
pf(PN, ["(px0 + px1)/2", "0 mm", "fl + pt"])
box("Stop Block", "sx0", "sx1", "-wt/2 + sc", "wt/2 - sc", "-dd - 2 mm", "dd + 4 mm", body=ST)
hole("Stop Screw Hole", ["(sx0 + sx1)/2", "0 mm", "2 mm"], "clear_d", "dd + 4 mm", ST, type="counterbore", cb_diameter="head_d + 0.5 mm", cb_depth="dd - 1 mm")
pf(ST, ["sx0", "0 mm", "0 mm"])
mv([PN], ["-slide*trav", "0 mm", "0 mm"], "Panel slid out")
mv([ST], ["0 mm", "0 mm", "stop_out*(dd + 8 mm)"], "Stop lifted out")
add("inspect.interference")

if __name__ == "__main__":
    write([([ST], [0, 0, 30]), ([PN], [-90, 0, 0])], (([-100, 90, -40, 0, -20, 50]), [BS, PN, ST]), ([-10, -35, 10], [1, 0, 0], 20))
    # envelope: the Panel's cross-section swept from fully out to seated
    env = [k for k in c if k["command"] != "inspect.interference"]
    def E(cmd, **p): env.append({"command": cmd, "params": p})
    E("sketch.create", plane="XY", name="Envelope Plate", offset="fl"); E("sketch.rectangle.two_point", p0=["px0 - trav", "-bw/2"], p1=["px1", "bw/2"]); E("sketch.finish")
    E("solid.extrude", sketch="Envelope Plate", distance="pt", name="Envelope Plate", body_name="Slide Envelope")
    E("sketch.create", plane="YZ", name="Envelope Tongue", offset="px0 - trav")
    E("sketch.line", closed=True, points=[["-(wt/2 - dc - fl*ta)", "fl"], ["wt/2 - dc - fl*ta", "fl"], ["wt/2 - dc + (dd - dc)*ta", "-dd + dc"], ["-(wt/2 - dc + (dd - dc)*ta)", "-dd + dc"]])
    E("sketch.finish"); E("solid.extrude", sketch="Envelope Tongue", distance="px1 - px0 + trav", operation="join", targets=["Slide Envelope"], name="Envelope Tongue")
    E("inspect.interference")
    json.dump({"commands": env}, open(os.path.join(here, "envelope-build.json"), "w"), indent=1)
