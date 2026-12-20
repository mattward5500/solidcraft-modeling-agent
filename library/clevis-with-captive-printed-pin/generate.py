"""Writes build.json, exploded-build.json, the subassembly scripts and the test scripts for
clevis-with-captive-printed-pin. Edit this, not those.

A printed clevis joint whose pin is its own replaceable part:
- Clevis: a base and two cheeks with the pin holes, screwed down to a Host Plate (standing in for the part it
  mounts on) by two M3 x 8 into M3 x 5.7 heat-set inserts.
- Link: the tongue between the cheeks. It turns about the pin axis (`swing`) and carries a second eye at its far end.
- Pin: printed. A head on the near side; the far end is split along its axis into two prongs, each with a barb. Pushed
  in from the head side, the barbs' lead-in ramps squeeze the prongs together through the holes, and the barbs spring
  out past the far cheek, where their square faces hold the pin in. To take it out, squeeze the barbs and push it back.
  The split runs from the near cheek's inner face to the tip, in the plane of the link at swing 0, so the main load
  (along the link) is shared by both prongs.
- The pin prints lying on its side, on a flat cut along its underside, so its length is in the layers.

World: X along the pin axis, Y across, Z up from the Host Plate's top face. The pin axis is at Y 0, Z zp.
The pin is built on the X axis and moved up to zp (and out along -X by pin_out); the link is built upright and turned.
"""
import json, os, math, re

here = os.path.dirname(os.path.abspath(__file__))
c = []
SUB = {"fixed": [], "link": [], "pin": []}
cur = [None]
PARAMS = []
def add(cmd, **p):
    k = {"command": cmd, "params": p}; c.append(k)
    if cmd == "parameters.add": PARAMS.append(k)
    elif cur[0]: SUB[cur[0]].append(k)
def par(n, e, cm, **kw): add("parameters.add", name=n, expression=e, comment=cm, **kw)

UL = ("pin_out",)
for n, e, cm, f in [
 ("pin_d", "5 mm", "Pin diameter. Range 4 to 8 mm.", True),
 ("pin_c", "0.3 mm", "Gap round the pin in every hole, per side (radial). Prusa's starting gap for moving parts; set it from the fit-test plate. Range 0.15 to 0.45 mm.", True),
 ("tongue_t", "6 mm", "Link (tongue) thickness along the pin. Range 4 to 12 mm.", True),
 ("side_c", "0.3 mm", "Axial gap each side between the link and a cheek. Range 0.2 to 0.6 mm.", True),
 ("cheek_t", "4 mm", "Cheek thickness along the pin. Range 3 to 6 mm.", True),
 ("barb_h", "0.7 mm", "How far each barb stands out of the pin. Holds by barb_h - pin_c. Range 0.5 to 0.9 mm.", True),
 ("barb_w", "2 mm", "Barb width across the split (along Z). Range 1.5 to 3 mm.", False),
 ("lead_a", "30 deg", "Barb lead-in ramp angle from the pin axis. Range 20 to 45 deg.", False),
 ("pin_play", "0.3 mm", "Axial play between a barb's square face and the far cheek. Range 0.1 to 0.6 mm.", False),
 ("pin_flat", "0.3 mm", "Depth of the flat the pin prints on. Range 0.2 to 0.5 mm.", False),
 ("link_l", "30 mm", "Link length, eye to eye. Range 20 to 60 mm.", True),
 ("swing", "0 deg", "Link angle from upright about the pin. Range -90 to 90 deg.", True),
 ("pin_out", "0", "Pin drawn back along -X: 0 home, 1 clear of the near cheek. Range 0 to 1.", True),
]:
    par(n, e, cm, favorite=f, **({"unit": ""} if n in UL else {}))
for n, e, cm in [
 ("head_l", "2.5 mm", "Pin head length."), ("head_dd", "4 mm", "Pin head diameter over the pin."),
 ("land", "0.4 mm", "Flat land on each barb."), ("slot_m", "0.2 mm", "Room left in the split, each side, with the barbs squeezed in."),
 ("eye_w", "3 mm", "Link wall round its eyes."), ("ck_w", "3.5 mm", "Cheek wall round the pin hole."),
 ("swing_c", "1 mm", "Gap under the link's eye, over the base, at every swing."),
 ("base_t", "5 mm", "Clevis base thickness."), ("sc_off", "5 mm", "Screw holes out from the cheeks' edge, and base end past them."),
 ("hp_t", "10 mm", "Host Plate thickness."), ("hp_m", "5 mm", "Host Plate margin round the clevis base."),
 ("ins_hole", "4.0 mm", "M3 x 5.7 insert hole (hardware/INVENTORY.md, CNC Kitchen table)."), ("ins_dp", "7 mm", "Insert hole depth: 5.7 mm insert and room for the screw tip."),
 ("clear_d", "3.4 mm", "M3 clearance, normal (ISO 273)."), ("cb_d", "6 mm", "Counterbore for an M3 socket head (5.5 mm, ISO 4762)."), ("cb_h", "3.2 mm", "Counterbore depth: 3 mm head (ISO 4762) and 0.2 mm."),
]:
    par(n, e, "Fixed constant: " + cm)
for n, e, cm in [
 ("pr", "pin_d/2", "Pin radius."), ("hr", "pin_c + pin_d/2", "Hole radius in the cheeks and the link."),
 ("gap", "tongue_t + 2*side_c", "Room between the cheeks."), ("xo", "gap/2 + cheek_t", "Cheeks' outer faces, either side of X 0."),
 ("eye_r", "hr + eye_w", "Link eye radius."), ("ck_r", "hr + ck_w", "Cheek top radius round the pin hole."),
 ("zp", "base_t + eye_r + swing_c", "Pin axis height over the Host Plate."),
 ("ys", "ck_r + sc_off", "Mounting screws either side of Y 0."), ("base_l", "2*(ys + sc_off)", "Clevis base length along Y."),
 ("x_r", "xo + pin_play", "Barbs' square faces, with the pin home."), ("rl", "barb_h/tan(lead_a)", "Barb ramp length."),
 ("x_tip", "x_r + land + rl", "Pin tip."), ("x_s0", "-gap/2", "Split root: the near cheek's inner face."),
 ("y_in", "pr - 1 mm", "Barbs' inner edge, inside the prong."),
 ("insert_deflection", "pr + barb_h - sqrt(hr^2 - (barb_w/2)^2)", "Derived, for checking: how far each prong bends in while a barb's corner passes through a hole."),
 ("slot_w", "2*(insert_deflection + slot_m)", "Width of the split, so the prongs never meet while the barbs pass."),
 ("prong_t", "pr - slot_w/2", "Derived, for checking: prong thickness in the direction it bends."),
 ("prong_l", "x_r - x_s0", "Derived, for checking: free length of a prong, split root to barb."),
 ("insert_strain_pct", "150 * prong_t * insert_deflection / prong_l^2", "Derived, for checking: peak strain at the prong root in percent, 1.5*t*y/L^2 for a straight cantilever."),
 ("engagement", "barb_h - pin_c", "Derived, for checking: how far each barb overlaps the far cheek when home."),
 ("ins_len", "x_tip + xo + 2 mm", "Pin travel from home to clear of the near cheek."),
]:
    par(n, e, "Derived: " + cm)

def sk(name, z, plane="XY"): add("sketch.create", plane=plane, name=name, offset=z)
def rect(x0, x1, y0, y1): add("sketch.rectangle.two_point", p0=[x0, y0], p1=[x1, y1])
def ext(name, h, body=None, op="join", target=None, **kw):
    if body: add("solid.extrude", sketch=name, distance=h, name=name, body_name=body, **kw)
    else: add("solid.extrude", sketch=name, distance=h, operation=op, targets=[target], name=name, **kw)
def box(name, x0, x1, y0, y1, z0, h, body=None, op="join", target=None):
    sk(name, z0); rect(x0, x1, y0, y1); add("sketch.finish"); ext(name, h, body, op, target)
def cyl(name, base, axis, d, h, body=None, op="join", target=None):
    add("solid.cylinder", base=base, axis=axis, diameter=d, height=h, name=name, **({"body_name": body} if body else {"operation": op, "targets": [target]}))
def num(e):
    P = {}
    for k in PARAMS:
        ex = k["params"]["expression"]
        ex = re.sub(r"(\d) ?deg", r"\1*pi/180", ex).replace(" mm", "").replace("^", "**")
        P[k["params"]["name"]] = eval(ex, {"pi": math.pi, "sqrt": math.sqrt, "tan": math.tan}, P)
    return round(eval(str(e).replace(" mm", "").replace("^", "**"), {"pi": math.pi, "sqrt": math.sqrt, "tan": math.tan}, P), 4)
def pf(body, pt): add("body.print_face", body=body, point=[num(v) for v in pt])

# ---- Host Plate and Clevis (the fixed side)
cur[0] = "fixed"
box("Host Plate", "-(xo + hp_m)", "xo + hp_m", "-(base_l/2 + hp_m)", "base_l/2 + hp_m", "-hp_t", "hp_t", body="Host Plate")
for j, s in enumerate(("", "-")):
    cyl(f"Host Plate Insert Hole {j+1}", ["0 mm", f"{s}ys", "-ins_dp"], "Z", "ins_hole", "ins_dp + 1 mm", op="cut", target="Host Plate")
pf("Host Plate", [0, 0, "-hp_t"])
box("Clevis Base", "-xo", "xo", "-base_l/2", "base_l/2", "0 mm", "base_t", body="Clevis")
for j, s in enumerate(("", "-")):
    cyl(f"Clevis Screw Counterbore {j+1}", ["0 mm", f"{s}ys", "base_t - cb_h"], "Z", "cb_d", "cb_h + 1 mm", op="cut", target="Clevis")
    cyl(f"Clevis Screw Clearance {j+1}", ["0 mm", f"{s}ys", "-1 mm"], "Z", "clear_d", "base_t + 1 mm", op="cut", target="Clevis")
for nm, x0, x1 in (("Near", "-xo", "-gap/2"), ("Far", "gap/2", "xo")):
    box(f"{nm} Cheek", x0, x1, "-ck_r", "ck_r", "base_t", "zp - base_t", op="join", target="Clevis")
    cyl(f"{nm} Cheek Top", [x0, "0 mm", "zp"], "X", "2*ck_r", "cheek_t", op="join", target="Clevis")
cyl("Clevis Pin Holes", ["-xo - 1 mm", "0 mm", "zp"], "X", "2*hr", "2*xo + 2 mm", op="cut", target="Clevis")
pf("Clevis", [0, 0, 0])

# ---- Link: built upright between the cheeks, then turned to swing about the pin axis
cur[0] = "link"
sk("Link Bar", "-tongue_t/2", "YZ"); rect("-eye_r", "eye_r", "zp", "zp + link_l"); add("sketch.finish")
ext("Link Bar", "tongue_t", body="Link")
cyl("Link Pin Eye", ["-tongue_t/2", "0 mm", "zp"], "X", "2*eye_r", "tongue_t", op="join", target="Link")
cyl("Link Far Eye", ["-tongue_t/2", "0 mm", "zp + link_l"], "X", "2*eye_r", "tongue_t", op="join", target="Link")
cyl("Link Pin Hole", ["-tongue_t/2 - 1 mm", "0 mm", "zp"], "X", "2*hr", "tongue_t + 2 mm", op="cut", target="Link")
cyl("Link Far Hole", ["-tongue_t/2 - 1 mm", "0 mm", "zp + link_l"], "X", "2*hr", "tongue_t + 2 mm", op="cut", target="Link")
pf("Link", ["tongue_t/2", 0, "zp + link_l/2"])
add("solid.move", bodies=["Link"], origin=["0 mm", "0 mm", "zp"], axis=[1, 0, 0], angle="swing", name="Link to swing")

# ---- Pin: head, shank and tip revolved about X, the print flat, the split, then the two barbs
cur[0] = "pin"
sk("Pin Profile", "0 mm")
add("sketch.line", closed=True, points=[
    ["-xo - head_l", "0 mm"], ["x_tip", "0 mm"], ["x_tip", "pr"], ["-xo", "pr"],
    ["-xo", "pr + head_dd/2"], ["-xo - head_l", "pr + head_dd/2"]])
add("sketch.finish")
add("solid.revolve", sketch="Pin Profile", axis="X", body_name="Pin", name="Pin")
box("Pin Print Flat", "-xo - head_l - 1 mm", "x_tip + 1 mm", "-(pr + head_dd/2 + 1 mm)", "pr + head_dd/2 + 1 mm",
    "-(pr + head_dd/2 + 1 mm)", "head_dd/2 + 1 mm + pin_flat", op="cut", target="Pin")
box("Pin Split", "x_s0", "x_tip + 1 mm", "-slot_w/2", "slot_w/2", "-(pr + head_dd/2 + 1 mm)", "2*pr + head_dd + 2 mm", op="cut", target="Pin")
sk("Pin Barbs", "0 mm")
for s in ("", "-"):
    add("sketch.line", closed=True, points=[
        ["x_r", f"{s}y_in"], ["x_r", f"{s}(pr + barb_h)"], ["x_r + land", f"{s}(pr + barb_h)"],
        ["x_tip", f"{s}pr"], ["x_tip", f"{s}y_in"]])
add("sketch.finish")
add("solid.extrude", sketch="Pin Barbs", distance="barb_w", direction="symmetric", operation="join", targets=["Pin"], name="Pin Barbs")
pf("Pin", ["-(xo + gap/2)/2", 0, "-(pr - pin_flat)"])
add("solid.move", bodies=["Pin"], translate=["-pin_out*ins_len", "0 mm", "zp"], name="Pin home")

cur[0] = None
add("inspect.interference")

out = lambda n: os.path.join(here, n)
json.dump({"commands": c}, open(out("build.json"), "w"), indent=1)
base = [k for k in c if k["command"] not in ("inspect.interference", "body.print_face")]
x = base + [
    {"command": "solid.move", "params": {"bodies": ["Pin"], "translate": ["-(ins_len + 15 mm)", "0 mm", "0 mm"], "name": "Explode Pin"}},
    {"command": "solid.move", "params": {"bodies": ["Link"], "translate": ["0 mm", "0 mm", "25 mm"], "name": "Explode Link"}},
    {"command": "solid.move", "params": {"bodies": ["Clevis"], "translate": ["0 mm", "0 mm", "12 mm"], "name": "Explode Clevis"}},
    {"command": "solid.move", "params": {"bodies": ["Link"], "translate": ["0 mm", "0 mm", "12 mm"], "name": "Explode Link with Clevis"}},
    {"command": "solid.move", "params": {"bodies": ["Pin"], "translate": ["0 mm", "0 mm", "37 mm"], "name": "Explode Pin with Link"}},
]
json.dump({"commands": x}, open(out("exploded-build.json"), "w"), indent=1)
cut = base + [
    {"command": "solid.move", "params": {"bodies": ["Pin"], "translate": ["-ins_len", "0 mm", "0 mm"], "name": "Pin drawn out"}},
    {"command": "solid.move", "params": {"bodies": ["Link"], "origin": ["0 mm", "0 mm", "zp"], "axis": [1, 0, 0], "angle": "-60 deg", "name": "Link turned clear"}},
    {"command": "sketch.create", "params": {"plane": "XY", "name": "Cutaway", "offset": "zp"}},
    {"command": "sketch.rectangle.two_point", "params": {"p0": ["-xo - head_l - ins_len - 5 mm", "-60 mm"], "p1": ["xo + 5 mm", "60 mm"]}},
    {"command": "sketch.finish", "params": {}},
    {"command": "solid.extrude", "params": {"sketch": "Cutaway", "distance": "60 mm", "operation": "cut", "targets": ["Clevis", "Link", "Pin"], "name": "Cutaway"}},
    {"command": "solid.cylinder", "params": {"base": ["-xo - head_l - ins_len - 18 mm", "0 mm", "zp"], "axis": "X", "diameter": "1.5 mm", "height": "10 mm", "name": "Assembly Direction", "body_name": "Assembly Direction"}},
    {"command": "solid.cone", "params": {"base": ["-xo - head_l - ins_len - 8 mm", "0 mm", "zp"], "axis": [1, 0, 0], "diameter": "4 mm", "top_diameter": "0.01 mm", "height": "5 mm", "operation": "join", "targets": ["Assembly Direction"], "name": "Assembly Direction Head"}},
]
json.dump({"commands": cut}, open(out("cutaway-build.json"), "w"), indent=1)
pr_ = [k for k in c if k["command"] != "inspect.interference"] + [
    {"command": "file.export_3mf", "params": {"path": "clevis-with-captive-printed-pin-print.3mf", "lay_on_print_faces": True}}]
json.dump({"commands": pr_}, open(out("print-build.json"), "w"), indent=1)
os.makedirs(out("subassemblies"), exist_ok=True)
for n, cmds in SUB.items():
    json.dump({"commands": PARAMS + cmds}, open(os.path.join(here, "subassemblies", f"{n}.build.json"), "w"), indent=1)
print("defaults:", {k: num(k) for k in ("hr", "xo", "zp", "x_tip", "slot_w", "insert_deflection", "insert_strain_pct", "engagement", "prong_l", "prong_t", "base_l")})
