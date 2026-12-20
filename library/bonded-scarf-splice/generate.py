"""Writes build.json, exploded-build.json, cutaway-build.json, the subassembly scripts and the scarf-test scripts for
bonded-scarf-splice. Edit this, not those.

A long printed box shell, too long for the bed, made as Section A and Section B and glued for good at a scarf splice.
- The scarf: every wall's end is cut on a slope of 1 in k through its thickness, so the glued face is about k times
  the wall's section and the outside shows one fine line. Section A keeps the inside of each wall and Section B the
  outside, so A's end slides into B like a tapered spigot. Both feather edges stop at a land (land thick), because a
  print can't hold an edge that runs out to nothing.
- Glue relief: Section A is built held back from flush by delta = glue_gap * sqrt(k^2 + 1) along X, which leaves a
  glue line glue_gap thick on every sloped face, measured square to it, and a delta-wide channel at the outer and
  inner steps where the squeezed-out glue collects.
- Registration, kept apart from the glue faces: Section A carries two keys, on its floor and its ceiling, that ride
  on Section B's floor and ceiling (height), run between two rails in Section B with key_c each side (width), and end
  on a stop block in Section B (depth, which is what holds the glue line while it cures). The sloped faces never touch.

World: X along the shell, the outer seam line (Section B's outer tip) at X = 0, Section A at -X; Y across, Z up, the
shell standing on Z = 0. sep pulls Section A back along -X, the assembly direction reversed.
"""
import json, os, math, re

here = os.path.dirname(os.path.abspath(__file__))
c = []
PARAMS = []
SUB = {"section-a": [], "section-b": []}
cur = [None]
def add(cmd, **p):
    k = {"command": cmd, "params": p}; c.append(k)
    if cmd == "parameters.add": PARAMS.append(k)
    elif cur[0]: SUB[cur[0]].append(k)
def par(n, e, cm, unitless=False, fav=False):
    add("parameters.add", name=n, expression=e, comment=cm, **({"unit": ""} if unitless else {}), **({"favorite": True} if fav else {}))
def sk(name, z, plane="XY"): add("sketch.create", plane=plane, name=name, offset=z)
def ext(name, h, body=None, op="join", target=None):
    if body: add("solid.extrude", sketch=name, distance=h, name=name, body_name=body)
    else: add("solid.extrude", sketch=name, distance=h, operation=op, targets=[target], name=name)
def box(name, x0, x1, y0, y1, z0, h, body=None, op="join", target=None):
    sk(name, z0); add("sketch.rectangle.two_point", p0=[x0, y0], p1=[x1, y1]); add("sketch.finish"); ext(name, h, body, op, target)
def yz_rect(name, x, inset):
    """A rectangle on a YZ plane at X = x, inset from the shell's outside by `inset` all round."""
    sk(name, x, "YZ"); add("sketch.rectangle.two_point", p0=[f"-Wo/2 + {inset}", inset], p1=[f"Wo/2 - ({inset})", f"Ho - ({inset})"]); add("sketch.finish")
def loft(name, a, b, body=None, op="join", target=None):
    add("solid.loft", sections=[{"sketch": a}, {"sketch": b}], name=name, **({"body_name": body} if body else {"operation": op, "targets": [target]}))
def mv(bodies, t, name): add("solid.move", bodies=bodies, translate=t, name=name)
def num(e):
    P = {"sqrt": math.sqrt}
    for k in PARAMS:
        ex = k["params"]["expression"].replace(" mm", "")
        P[k["params"]["name"]] = eval(ex, {"sqrt": math.sqrt}, P)
    return round(eval(str(e).replace(" mm", ""), {"sqrt": math.sqrt}, P), 4)
def pf(body, pt): add("body.print_face", body=body, point=[num(v) for v in pt])

for n, e, cm, ul, fav in [
 ("k", "4", "Scarf slope, 1 in k: the sloped face runs k mm along X for each mm through the wall. Range 3 to 8.", True, True),
 ("glue_gap", "0.15 mm", "Glue line on the sloped faces, square to them. Range 0.1 to 0.2 mm (3M DP420's data sheet tests bond lines of 0.13 to 0.20 mm).", False, True),
 ("key_c", "0.1 mm", "Gap each side between a key and its rails. Range 0.05 to 0.15 mm; keep it at or under glue_gap so the side faces never touch.", False, False),
 ("sep", "0", "Section A pulled back along -X: 0 glued, 1 clear of Section B. Range 0 to 1.", True, True),
]:
    par(n, e, cm, ul, fav)
for n, e, cm in [
 ("Wo", "60 mm", "Shell width outside."), ("Ho", "40 mm", "Shell height outside."), ("t", "4 mm", "Wall thickness."),
 ("land", "0.6 mm", "Blunt end left on each feather edge: one and a half 0.4 mm extrusion widths."),
 ("La", "100 mm", "Section A's length from the outer seam line."), ("Lb", "100 mm", "Section B's length from the outer seam line."),
 ("kw", "8 mm", "Key width."), ("kh", "4 mm", "Key height."), ("kb", "20 mm", "Key's root inside Section A, behind its step."),
 ("kx", "10 mm", "Key's reach past Section A's tip."), ("rw", "3 mm", "Rail width."), ("st", "3 mm", "Stop block thickness."),
]:
    par(n, e, "Fixed constant: " + cm)
for n, e, cm in [
 ("S", "k*(t - 2*land)", "Length of the sloped face along X."),
 ("delta", "glue_gap*sqrt(k*k + 1)", "How far Section A is held back from flush, so the sloped faces are glue_gap apart."),
 ("xs", "S - delta + kx", "The stop face in Section B, where the keys' ends land."),
 ("travel", "S + kx + 10 mm", "Section A's travel at sep 1."),
]:
    par(n, e, "Derived: " + cm)

A, B = "Section A", "Section B"
# ---------------- Section A: the inside half of each wall's scarf, and the keys ----------------
cur[0] = "section-a"
box("A Block", "-La", "-delta", "-Wo/2", "Wo/2", "0 mm", "Ho", body=A)
yz_rect("A Scarf Start", "-delta", "land"); yz_rect("A Scarf End", "S - delta", "t - land")
loft("A Scarf", "A Scarf Start", "A Scarf End", target=A)
box("A Bore", "-La - 1 mm", "S + 1 mm", "-Wo/2 + t", "Wo/2 - t", "t", "Ho - 2*t", op="cut", target=A)
box("A Floor Key", "-kb", "S - delta + kx", "-kw/2", "kw/2", "t", "kh", target=A)
box("A Ceiling Key", "-kb", "S - delta + kx", "-kw/2", "kw/2", "Ho - t - kh", "kh", target=A)
pf(A, ["-La", "0 mm", "t/2"])
# ---------------- Section B: the outside half, rails and stops ----------------
cur[0] = "section-b"
box("B Block", "0 mm", "Lb", "-Wo/2", "Wo/2", "0 mm", "Ho", body=B)
yz_rect("B Scarf Start", "0 mm", "land"); yz_rect("B Scarf End", "S", "t - land")
loft("B Scarf", "B Scarf Start", "B Scarf End", op="cut", target=B)
box("B Bore", "S - 1 mm", "Lb + 1 mm", "-Wo/2 + t", "Wo/2 - t", "t", "Ho - 2*t", op="cut", target=B)
for wall, z0 in (("Floor", "t"), ("Ceiling", "Ho - t - kh")):
    for side, y0, y1 in (("Left", "kw/2 + key_c", "kw/2 + key_c + rw"), ("Right", "-kw/2 - key_c - rw", "-kw/2 - key_c")):
        box(f"B {wall} Rail {side}", "S", "xs", y0, y1, z0, "kh", target=B)
    box(f"B {wall} Stop", "xs", "xs + st", "-kw/2 - key_c - rw", "kw/2 + key_c + rw", z0, "kh", target=B)
pf(B, ["Lb", "0 mm", "t/2"])
cur[0] = None
mv([A], ["-sep*travel", "0 mm", "0 mm"], "Section A pulled back")
add("inspect.interference")

if __name__ == "__main__":
    json.dump({"commands": c}, open(os.path.join(here, "build.json"), "w"), indent=1)
    base = [k for k in c if k["command"] != "inspect.interference"]
    def ch(n, v): return {"command": "parameters.change", "params": {"name": n, "expression": v}}
    ex = list(base) + [{"command": "solid.move", "params": {"bodies": [A], "translate": [-60, 0, 0], "name": "Explode Section A"}}]
    json.dump({"commands": ex}, open(os.path.join(here, "exploded-build.json"), "w"), indent=1)
    cut = list(base) + [ch("sep", "0.5")]
    nm = "Assembly Direction"; b0, ln = [-60, 0, 52], 24
    cut += [{"command": "solid.cylinder", "params": {"base": b0, "axis": [1, 0, 0], "diameter": 2, "height": ln, "name": nm, "body_name": nm}},
            {"command": "solid.cone", "params": {"base": [b0[0] + ln, 0, 52], "axis": [1, 0, 0], "diameter": 5, "top_diameter": 0.01, "height": 6, "operation": "join", "targets": [nm], "name": nm + " Head"}}]
    json.dump({"commands": cut}, open(os.path.join(here, "cutaway-build.json"), "w"), indent=1)
    os.makedirs(os.path.join(here, "subassemblies"), exist_ok=True)
    for n, cmds in SUB.items():
        json.dump({"commands": PARAMS + cmds}, open(os.path.join(here, "subassemblies", f"{n}.build.json"), "w"), indent=1)
    os.makedirs(os.path.join(here, "scarf-test"), exist_ok=True)
    for n, v in (("before", "4"), ("after", "6")):
        json.dump({"commands": base + [ch("k", v), {"command": "inspect.interference", "params": {}}]}, open(os.path.join(here, "scarf-test", f"{n}.build.json"), "w"), indent=1)
