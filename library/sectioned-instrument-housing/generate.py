import json, os, math, re

here = os.path.dirname(os.path.abspath(__file__))
c = []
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
 ("L", "300 mm", "Housing length, end to end. Range 240 to 400 mm; the seam stays at the middle.", False, True),
 ("sep", "0", "Section B (with its panel) pulled off along +X: 0 seated, 1 clear of the tongue and pegs. Range 0 to 1.", True, True),
 ("slide", "0", "Service Panel slid out of Section B's end along +X: 0 seated, 1 clear. Range 0 to 1.", True, True),
 ("sc", "0.2 mm", "Seam gap: tongue to rebate face, and round the panel's tab in its pocket. Range 0.1 to 0.4 mm.", False, False),
 ("eg", "0.3 mm", "End gaps: tongue end, peg bosses, panel ends. Range 0.2 to 0.6 mm.", False, False),
 ("loc_c", "0.15 mm", "Diametral gap round the round peg in its hole. Range 0.1 to 0.4 mm.", False, False),
 ("slot_c", "0.15 mm", "Gap across the peg slot. Range 0.1 to 0.4 mm.", False, False),
 ("dc", "0.2 mm", "Gap across each dovetail flank, measured square to the flank. Range 0.1 to 0.4 mm.", False, False),
]:
    par(n, e, cm, ul, fav)
for n, e, cm in [
 ("Wo", "80 mm", "Outer width."), ("Ho", "60 mm", "Outer height."), ("t", "3 mm", "Wall thickness."), ("te", "16 mm", "End plate thickness: tab pocket plus the insert's hole plus a 1.5 mm skin."),
 ("lap", "8 mm", "Seam overlap (stepped-lap-seam)."),
 ("peg_d", "6 mm", "Peg diameter (round-peg-and-slotted-locator)."), ("peg_l", "6 mm", "Peg length."), ("ch", "0.6 mm", "Peg lead-in chamfer."),
 ("bot", "0.5 mm", "Hole depth past the peg's tip."), ("slot_ext", "1 mm", "Slot length each way past the peg's nominal place."),
 ("bw", "12 mm", "Peg boss width."), ("bh", "12 mm", "Peg boss height."), ("bl", "18 mm", "Peg boss length, with a 45 degree back so it prints standing."),
 ("pln", "100 mm", "Service Panel length."), ("wt", "40 mm", "Dovetail groove width at the top face."), ("dd", "4 mm", "Groove depth = panel thickness, so the panel sits flush."),
 ("td", "8 mm", "Deck depth under the top face round the service opening."), ("ang", "15 deg", "Dovetail flank angle from vertical (sliding-dovetail-with-removable-stop)."),
 ("ow", "32 mm", "Service opening width under the panel: leaves a ledge each side."), ("wm", "6 mm", "Deck left before the opening at the groove's closed end."),
 ("tw", "12 mm", "Panel tab width."), ("tl", "8 mm", "Panel tab length along X."), ("th", "12 mm", "Panel tab depth below the groove floor."),
 ("ins_hole", "4.0 mm", "M3 x 5.7 insert hole (hardware/INVENTORY.md)."), ("clear_d", "3.4 mm", "M3 clearance, normal (ISO 273)."),
 ("cb_d", "6 mm", "Counterbore for an M3 socket head (5.5 mm, ISO 4762) plus 0.5."), ("cb_h", "3.5 mm", "Counterbore depth: the 3 mm head sits 0.5 below the end face."),
]:
    par(n, e, "Fixed constant: " + cm)
for n, e, cm in [
 ("xs", "L/2", "Seam plane."), ("s_t", "t/2 + sc/2", "Tongue's outer face, in from the outside."), ("s_r", "t/2 - sc/2", "Rebate face: Section B's skin over the tongue."),
 ("xa", "xs + lap - eg", "Section A's peg face (end of its bosses)."), ("xb", "xs + lap", "Section B's boss face."),
 ("yp", "Wo/2 - t - bw/2", "Peg centres, either side of the middle."), ("zp", "t + bh/2", "Peg centre height."),
 ("ta", "sin(ang)/cos(ang)", "Flank slope."), ("wb", "wt + 2*dd*ta", "Groove width at its floor."), ("fo", "dc/cos(ang)", "Flank gap measured across."),
 ("xg", "L - pln - eg", "Groove's closed end."), ("xd", "L - pln - 6 mm", "Deck's start."),
 ("btrav", "lap + peg_l + 5 mm", "Section B's travel at sep 1."), ("ptrav", "pln + 5 mm", "Panel's travel at slide 1."),
]:
    par(n, e, "Derived: " + cm)

A, B, PN = "Section A", "Section B", "Service Panel"
# Section A: closed end plate at x = 0, tongue past the seam, two peg bosses on the floor
box("Section A Wall", "0 mm", "xs", "-Wo/2", "Wo/2", "0 mm", "Ho", body=A)
box("Section A Tongue", "xs", "xa", "-Wo/2 + s_t", "Wo/2 - s_t", "s_t", "Ho - 2*s_t", target=A)
box("Section A Hollow", "te", "xa", "-Wo/2 + t", "Wo/2 - t", "t", "Ho - 2*t", op="cut", target=A)
for nm, y0 in (("Left", "-Wo/2 + t"), ("Right", "Wo/2 - t - bw")):
    poly(f"Section A {nm} Boss", "XZ", y0, [["xa - bl", "-t"], ["xa", "-t"], ["xa", "-(t + bh)"], ["xa - bl + bh", "-(t + bh)"]], "bw", target=A)
for nm, y in (("Round", "-yp"), ("Slotted", "yp")):
    cyl(f"{nm} Peg", ["xa", y, "zp"], [1, 0, 0], "peg_d", "peg_l - ch", target=A)
    cone(f"{nm} Peg Lead-in", ["xa + peg_l - ch", y, "zp"], [1, 0, 0], "peg_d", "peg_d - 2*ch", "ch", target=A)
pf(A, ["0 mm", "0 mm", "Ho/2"])

# Section B: rebate over the tongue, peg hole and slot, closed end plate at x = L, deck, dovetail groove, opening, tab pocket
box("Section B Wall", "xs", "L", "-Wo/2", "Wo/2", "0 mm", "Ho", body=B)
box("Section B Hollow", "xs", "L - te", "-Wo/2 + t", "Wo/2 - t", "t", "Ho - 2*t", op="cut", target=B)
box("Section B Rebate", "xs", "xb", "-Wo/2 + s_r", "Wo/2 - s_r", "s_r", "Ho - 2*s_r", op="cut", target=B)
for nm, y0 in (("Left", "-Wo/2 + t"), ("Right", "Wo/2 - t - bw")):
    poly(f"Section B {nm} Boss", "XZ", y0, [["xb", "-t"], ["xb + bl", "-t"], ["xb + bl - bh", "-(t + bh)"], ["xb", "-(t + bh)"]], "bw", target=B)
hole("Locating Hole", ["xb", "-yp", "zp"], "peg_d + loc_c", "peg_l + bot", B, [1, 0, 0])
sk("Locating Slot", "xb", "YZ")
add("sketch.slot.center_to_center", p0=["yp - slot_ext", "zp"], p1=["yp + slot_ext", "zp"], width="peg_d + slot_c")
add("sketch.finish")
ext("Locating Slot", "peg_l + bot", op="cut", target=B)
box("Section B Deck", "xd", "L - te", "-Wo/2 + t", "Wo/2 - t", "Ho - td", "td - t", target=B)
poly("Panel Groove", "YZ", "xg", [["-wt/2", "Ho"], ["wt/2", "Ho"], ["wb/2", "Ho - dd"], ["-wb/2", "Ho - dd"]], "L - xg", op="cut", target=B)
box("Service Opening", "xg + wm", "L - te", "-ow/2", "ow/2", "Ho - td", "td - dd", op="cut", target=B)
box("Tab Pocket", "L - tl - eg", "L", "-tw/2 - sc", "tw/2 + sc", "Ho - dd - th - sc", "th + sc", op="cut", target=B)
hole("Panel Insert Hole", ["L - tl - eg", "0 mm", "Ho - dd - th/2"], "ins_hole", "6.5 mm", B, [-1, 0, 0])

# Service Panel: dovetail plate flush with the top, a tab down into the end plate's pocket, one counterbored M3 hole
poly("Panel Plate", "YZ", "L - pln", [["-(wt/2 - fo)", "Ho"], ["wt/2 - fo", "Ho"], ["wb/2 - fo", "Ho - dd"], ["-(wb/2 - fo)", "Ho - dd"]], "pln", body=PN)
box("Panel Tab", "L - tl", "L", "-tw/2", "tw/2", "Ho - dd - th", "th", target=PN)
hole("Panel Screw Hole", ["L", "0 mm", "Ho - dd - th/2"], "clear_d", "tl", PN, [-1, 0, 0], type="counterbore", cb_diameter="cb_d", cb_depth="cb_h")
# print faces are marked with both parts moved so Section B's end sits at x = 0, so the marked points hold at any length
mv([B, PN], ["-L", "0 mm", "0 mm"], "Section B to its end frame")
pf(B, ["0 mm", "0 mm", "10 mm"])
pf(PN, ["-pln/2", "0 mm", "Ho"])
mv([B, PN], ["L", "0 mm", "0 mm"], "Section B back in place")

mv([PN], ["slide*ptrav", "0 mm", "0 mm"], "Panel slid out")
mv([B, PN], ["sep*btrav", "0 mm", "0 mm"], "Section B pulled off")
add("inspect.interference")

if __name__ == "__main__":
    write([([B, PN], [45, 0, 0]), ([PN], [70, 0, 0])], (([-10, 520, -60, 0, -10, 80]), [A, B, PN]), ([310, -30, 70], [1, 0, 0], 30))
    # envelope: the panel's section and tab swept from seated to clear of the end (screw out)
    env = [k for k in c if k["command"] != "inspect.interference"]
    def E(cmd, **p): env.append({"command": cmd, "params": p})
    E("sketch.create", plane="YZ", name="Envelope Plate", offset="L - pln")
    E("sketch.line", closed=True, points=[["-(wt/2 - fo)", "Ho"], ["wt/2 - fo", "Ho"], ["wb/2 - fo", "Ho - dd"], ["-(wb/2 - fo)", "Ho - dd"]])
    E("sketch.finish"); E("solid.extrude", sketch="Envelope Plate", distance="pln + ptrav", name="Envelope Plate", body_name="Slide Envelope")
    E("sketch.create", plane="XY", name="Envelope Tab", offset="Ho - dd - th"); E("sketch.rectangle.two_point", p0=["L - tl", "-tw/2"], p1=["L + ptrav", "tw/2"]); E("sketch.finish")
    E("solid.extrude", sketch="Envelope Tab", distance="th", operation="join", targets=["Slide Envelope"], name="Envelope Tab")
    E("inspect.interference")
    json.dump({"commands": env}, open(os.path.join(here, "envelope-build.json"), "w"), indent=1)
