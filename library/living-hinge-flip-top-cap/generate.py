"""Writes build.json (the cap open, as printed), exploded-build.json, the closed pose's script and the subassembly
scripts for living-hinge-flip-top-cap. Edit this, not those.

A flip-top cap printed in one piece: the base stands upright on its bottom, the lid lies upside down beside it, and a
thin hinge web joins their back edges at the base's seat height. Closing folds the web 180 deg into a tight U: the
web's length is pi times its thickness over 2, so with no inner radius it folds into a half-disc of radius equal to
its thickness (same volume) and the lid's rim lands exactly on the base's seat. A bead on the lid's skirt rides over a
bead on the base's collar, past its crest, and the collar's bead then holds the lid shut; a plug in the lid closes the
base's orifice.

  base   Base: socket for the bottle's neck, seat ring, collar with its snap bead, deck with the orifice, hinge pad.
  lid    Lid: dome with the skirt and its snap bead, plug, hinge pad.
  hinge  Hinge: the web, flat as printed (build.json) or folded (poses/closed.build.json).

The base, the hinge and the lid print as one part; they are three bodies so each pose can be checked for clashes.
World frame: Z up, Z = 0 the base's underside, the cap's axis at X = Y = 0, the hinge at -X. Every part is drawn in
its closed position and the lid is then turned 180 deg about the fold axis to lie open, as printed.
"""
import json, sys, os

c = []
SUB = {"base": [], "lid": [], "hinge": []}
cur = [None]
PARAMS = []
def add(cmd, **p):
    k = {"command": cmd, "params": p}; c.append(k)
    if cur[0]: SUB[cur[0]].append(k)
    return k
def par(n, e, cm, **kw):
    k = {"command": "parameters.add", "params": dict(name=n, expression=e, comment=cm, **kw)}; c.append(k); PARAMS.append(k)

par("hinge_t", "0.5 mm", "Hinge web thickness: 0.4 to 0.8 mm (PP or PETG, printed flat). Range 0.4 to 0.8 mm.", favorite=True)
par("seat_h", "10 mm", "Base height to the seat, and the lid's height (they must match to print flat). Range 8 to 14 mm.", favorite=True)
par("cap_d", "30 mm", "Cap outside diameter. Range 30 to 36 mm.", favorite=True)
par("neck_d", "20 mm", "Socket for the bottle's neck (a press fit; match it to the neck). Range 16 to 22 mm.", favorite=True)
F = [
 ("hinge_w", "8 mm", "Hinge web width."),
 ("pad_l", "2 mm", "Hinge pads' depth into the wall from the back plane."),
 ("pad_h", "3 mm", "Hinge pads' height from the seat."),
 ("col_w", "2.5 mm", "Seat ring width: the collar is this far inside the rim."),
 ("col_h", "3 mm", "Collar height above the seat."),
 ("deck_t", "2 mm", "Deck thickness at the collar's top."),
 ("bead_p", "0.4 mm", "Snap beads' projection (both)."),
 ("bead_hh", "0.5 mm", "Snap beads' half height (both)."),
 ("col_bz", "2 mm", "Collar bead's crest above the seat."),
 ("lid_bz", "1.6 mm", "Lid bead's crest above its rim: its upper flank sits 0.025 mm under the collar bead's lower flank, so the closed lid has no play to speak of."),
 ("skirt_c", "0.5 mm", "Lid skirt's inner radius over the collar; 0.1 mm over the collar bead's crest."),
 ("top_t", "1.5 mm", "Lid top thickness."),
 ("orif_d", "4 mm", "Orifice through the deck."),
 ("plug_c", "0.05 mm", "Radial gap round the plug in the orifice."),
 ("plug_in", "1.5 mm", "How far the plug enters the orifice."),
]
for n, e, cm in F: par(n, e, "Fixed: " + cm)
Dv = [
 ("rr", "cap_d / 2", "Cap's outer radius."),
 ("r_col", "rr - col_w", "Collar's radius."),
 ("r_sk", "r_col + skirt_c", "Lid skirt's inner radius."),
 ("hinge_l", "pi * hinge_t / 2", "Hinge web's length: a 180 deg fold with no inner radius."),
 ("x_hb", "-rr", "Hinge back plane: the pads' faces, where the web joins."),
 ("x_ax", "-rr - hinge_l / 2", "Fold axis X, for the lid's 180 deg turn (at Z = seat_h)."),
 ("z_top", "seat_h + col_h", "Collar's top."),
 ("z_lid", "2 * seat_h", "Lid's top when closed."),
]
for n, e, cm in Dv: par(n, e, "Derived: " + cm)

def sk(name, off=None, plane="XY"): add("sketch.create", plane=plane, name=name, **({"offset": off} if off else {}))
def circ(cx, cy, d): add("sketch.circle.center", center=[cx, cy], diameter=d)
def box(x0, x1, y0, y1): add("sketch.rectangle.two_point", p0=[x0, y0], p1=[x1, y1])
def ext(sketch, dist, body=None, op="join", target=None, **kw):
    if body: add("solid.extrude", sketch=sketch, distance=dist, name=sketch, body_name=body, **kw)
    else: add("solid.extrude", sketch=sketch, distance=dist, operation=op, targets=[target], name=sketch, **kw)
def section(name, pts, body):
    """Profile in (radius, Z) on the YZ plane, turned 360 deg about Z."""
    sk(name, plane="YZ"); add("sketch.line", closed=True, points=pts); add("sketch.finish")
    add("solid.revolve", sketch=name, axis="Z", angle="360 deg", name=name, body_name=body)

# ============ base ============================================================================================
cur[0] = "base"
section("Base Section", [
    ["neck_d / 2", "0 mm"], ["rr", "0 mm"], ["rr", "seat_h"], ["r_col", "seat_h"],
    ["r_col", "seat_h + col_bz - bead_hh"], ["r_col + bead_p", "seat_h + col_bz"], ["r_col", "seat_h + col_bz + bead_hh"],
    ["r_col", "z_top"], ["0 mm", "z_top"], ["0 mm", "z_top - deck_t"], ["neck_d / 2", "z_top - deck_t"]], "Base")
add("solid.hole", position=["0 mm", "0 mm", "z_top"], diameter="orif_d", depth="deck_t", type="simple", name="Orifice", targets=["Base"], direction=[0, 0, -1])
sk("Base Hinge Pad", "seat_h - pad_h"); box("x_hb", "x_hb + pad_l", "-hinge_w / 2", "hinge_w / 2"); add("sketch.finish")
ext("Base Hinge Pad", "pad_h", target="Base")
cur[0] = None

# ============ lid (drawn closed, then turned open) ============================================================
cur[0] = "lid"
section("Lid Section", [
    ["rr", "seat_h"], ["rr", "z_lid"], ["0 mm", "z_lid"], ["0 mm", "z_lid - top_t"], ["r_sk", "z_lid - top_t"],
    ["r_sk", "seat_h + lid_bz + bead_hh"], ["r_sk - bead_p", "seat_h + lid_bz"], ["r_sk", "seat_h + lid_bz - bead_hh"], ["r_sk", "seat_h"]], "Lid")
sk("Plug", "z_top - plug_in"); circ("0 mm", "0 mm", "orif_d - 2 * plug_c"); add("sketch.finish")
ext("Plug", "z_lid - top_t - z_top + plug_in", target="Lid")
sk("Lid Hinge Pad", "seat_h"); box("x_hb", "x_hb + pad_l", "-hinge_w / 2", "hinge_w / 2"); add("sketch.finish")
ext("Lid Hinge Pad", "pad_h", target="Lid")
OPEN = add("solid.move", bodies=["Lid"], origin=["x_ax", "0 mm", "seat_h"], axis=[0, 1, 0], angle="180 deg", name="Lid Open")
cur[0] = None

# ============ hinge ===========================================================================================
cur[0] = "hinge"
FLAT = []
FLAT.append(add("sketch.create", plane="XY", name="Hinge Web", offset="seat_h - hinge_t"))
FLAT.append(add("sketch.rectangle.two_point", p0=["x_hb - hinge_l", "-hinge_w / 2"], p1=["x_hb", "hinge_w / 2"]))
FLAT.append(add("sketch.finish"))
FLAT.append(add("solid.extrude", sketch="Hinge Web", distance="hinge_t", name="Hinge Web", body_name="Hinge"))
cur[0] = None
# the web folded: a half-disc of radius hinge_t about the fold line at the back plane (XZ plane: sketch y is -Z)
FOLDED = [
 {"command": "sketch.create", "params": {"plane": "XZ", "name": "Hinge Web Folded", "offset": "-hinge_w / 2"}},
 {"command": "sketch.arc.three_point", "params": {"start": ["x_hb", "-(seat_h - hinge_t)"], "through": ["x_hb - hinge_t", "-seat_h"], "end": ["x_hb", "-(seat_h + hinge_t)"]}},
 {"command": "sketch.line", "params": {"points": [["x_hb", "-(seat_h + hinge_t)"], ["x_hb", "-(seat_h - hinge_t)"]]}},
 {"command": "sketch.finish", "params": {}},
 {"command": "solid.extrude", "params": {"sketch": "Hinge Web Folded", "distance": "hinge_w", "name": "Hinge Web Folded", "body_name": "Hinge"}},
]

PF = {"Base": [0, 13, 0], "Lid": [-30.785, 0, 0]}
for body, pt in PF.items(): add("body.print_face", body=body, point=pt)
add("inspect.interference")
out = sys.argv[1] if len(sys.argv) > 1 else "build.json"
here = os.path.dirname(os.path.abspath(out))
json.dump({"commands": c}, open(out, "w"), indent=1)
x = [k for k in c if k["command"] not in ("inspect.interference", "body.print_face")]
x.append({"command": "solid.move", "params": {"bodies": ["Lid"], "translate": ["-15 mm", "0 mm", "0 mm"], "name": "Explode Lid"}})
x.append({"command": "solid.move", "params": {"bodies": ["Hinge"], "translate": ["-7 mm", "0 mm", "8 mm"], "name": "Explode Hinge"}})
json.dump({"commands": x}, open(out.replace("build.json", "exploded-build.json"), "w"), indent=1)
os.makedirs(os.path.join(here, "subassemblies"), exist_ok=True)
for name, cmds in SUB.items():
    json.dump({"commands": PARAMS + cmds}, open(os.path.join(here, "subassemblies", f"{name}.build.json"), "w"), indent=1)
os.makedirs(os.path.join(here, "poses"), exist_ok=True)
base = [k for k in c if k["command"] not in ("body.print_face",)]
json.dump({"commands": base}, open(os.path.join(here, "poses", "open.build.json"), "w"), indent=1)
closed = [k for k in base if k is not OPEN and not any(k is f for f in FLAT) and k["command"] != "inspect.interference"] + FOLDED + [{"command": "inspect.interference", "params": {}}]
json.dump({"commands": closed}, open(os.path.join(here, "poses", "closed.build.json"), "w"), indent=1)
