"""Writes build.json, exploded-build.json and the subassembly scripts for adjustable-friction-hinge. Edit this, not those.

A stand-style friction hinge that holds any angle. Leaf A's two cheeks clasp Leaf B's knuckle on a 4 mm shoulder screw
(20 mm shoulder, M3 thread). A stack of nsp disc springs (8 x 4.2 x 0.4 mm, DIN 2093 A) sits on the shoulder under
the screw's head; the Thumb Nut, with an M3 insert, runs on the thread against Leaf A's top cheek and draws the head
up, so the springs press the cheeks onto the knuckle: turning the nut sets the friction. The shoulder ends flush with
the top cheek, so the knuckle stack is 20 mm less the springs' free height; the cheeks take up the difference and the
8 mm knuckle stays the same.

Stops: a web on Leaf A, in Leaf B's knuckle band, meets Leaf B's faces at 45 degrees (closed) and 180 degrees (flat);
they do not move with the leaf width or the springs.

World: the pivot on Z, Leaf A along -X with its mid-plane at Y = 0, Z = 0 at Leaf A's bottom cheek's outer face (the
springs and the head below). ang is the angle between the leaves.
"""
import json, os
here = os.path.dirname(os.path.abspath(__file__))
c = []
SUB = {"leaf_a": [], "leaf_b": [], "nut": []}
cur = [None]
PARAMS = []
def add(cmd, **p):
    k = {"command": cmd, "params": p}; c.append(k)
    if cmd == "parameters.add": PARAMS.append(k)
    elif cur[0]: SUB[cur[0]].append(k)
def par(n, e, cm, **kw): add("parameters.add", name=n, expression=e, comment=cm, **kw)
par("w", "30 mm", "Leaf width along the pivot. Range 24 to 40 mm.", favorite=True)
par("nsp", "4", "Disc springs in the stack (in series, alternating). Range 2 to 6.", unit="", favorite=True)
par("ang", "110 deg", "Angle between the leaves: 45 closed (stop), 180 flat (stop). Range 45 to 180 deg.", favorite=True)
par("pc", "0.1 mm", "Pivot holes' diameter over the 4 mm shoulder. Range 0.05 to 0.3 mm.")
for n, e, cm in [
 ("sh_d", "4 mm", "Shoulder screw: 4 mm shoulder, 20 mm long, M3 x 4.5 thread, head 6 x 3 (Zoro STR601M4X20)."), ("sh_l", "20 mm", "Shoulder length."),
 ("ds_h0", "0.6 mm", "Disc spring free height: 8 x 4.2 x 0.4 mm, DIN 2093 A (Zoro M36300.084.0004)."), ("ds_od", "8 mm", "Disc spring outer diameter."),
 ("rk", "7 mm", "Knuckle and cheek radius (over the 8 mm springs and the 6 mm head)."), ("kb", "8 mm", "Leaf B's knuckle length."),
 ("tp", "6 mm", "Leaf thickness."), ("la", "40 mm", "Leaf length from the pivot."), ("clr", "1 mm", "Radial gap where a leaf passes the other's knuckle (at the closed stop Leaf B's face crosses Leaf A's at 7.84 mm from the pivot)."),
 ("wr", "4 mm", "Stop web's radial depth."), ("amin", "45 deg", "Closed stop: least angle between the leaves."),
 ("nut_d", "14 mm", "Thumb Nut diameter."), ("nut_h", "9 mm", "Thumb Nut height."), ("nut_cb", "1 mm", "Thumb Nut's bottom recess, for the shoulder's rise as the springs compress (at most 6 x 0.15 mm)."),
 ("ins_hole", "4.0 mm", "M3 x 5.7 insert hole (hardware/INVENTORY.md)."), ("ins_l", "5.7 mm", "M3 insert length."),
 ("clear_d", "3.4 mm", "M3 clearance (ISO 273)."), ("cb_d", "6 mm", "Counterbore for an M3 socket head (ISO 4762)."),
]: par(n, e, "Fixed constant: " + cm)
for n, e, cm in [
 ("stk", "nsp*ds_h0", "Spring stack's free height."), ("kk", "sh_l - stk", "Knuckle stack: cheek, knuckle, cheek (the shoulder ends flush with the top cheek)."),
 ("cw", "(kk - kb)/2", "Each cheek's length."), ("z0", "kk/2 - w/2", "Leaves' bottom edge."), ("r1", "rk + clr", "Inner radius where a leaf passes the other's knuckle."),
 ("r2", "r1 + wr", "Stop web's outer radius."), ("ac", "180 deg - amin", "Leaf B's direction at the closed stop."),
 ("bx0", "-(tp/2)*sin(ac) - (tp/2)*(1 + cos(ac))/sin(ac)*cos(ac)", "Stop wedge's apex (X)."),
]: par(n, e, "Derived: " + cm)

def sk(name, z=None): add("sketch.create", plane="XY", name=name, **({"offset": z} if z is not None else {}))
def box(x0, x1, y0, y1): add("sketch.rectangle.two_point", p0=[x0, y0], p1=[x1, y1])
def circ(d): add("sketch.circle.center", center=["0 mm", "0 mm"], diameter=d)
def ext(sketch, dist, body=None, op="join", target=None):
    if body: add("solid.extrude", sketch=sketch, distance=dist, name=sketch, body_name=body)
    else: add("solid.extrude", sketch=sketch, distance=dist, operation=op, targets=[target], name=sketch)
def cyl(name, z, d, h, target, op): add("solid.cylinder", base=["0 mm", "0 mm", z], diameter=d, height=h, operation=op, targets=[target], name=name)
def hole(name, pos, d, depth, target, direction=None, **kw):
    add("solid.hole", position=pos, diameter=d, depth=depth, type=kw.pop("type", "simple"), name=name, targets=[target], **({"direction": direction} if direction else {}), **kw)
def mount(body, x):
    for i, z in enumerate(("kk/2 - (w/2 - 6 mm)", "kk/2 + (w/2 - 6 mm)")):
        hole(f"{body} Mounting Hole {i+1}", [x, "tp/2", z], "clear_d", "tp", body, [0, -1, 0], type="counterbore", cb_diameter="cb_d", cb_depth="3.5 mm")

# ---- Leaf A: plate, stop web in the knuckle band, clear of the knuckle, springs and nut; two cheeks with the pivot hole
cur[0] = "leaf_a"
sk("Leaf A Plate", "z0"); box("-la", "0 mm", "-tp/2", "tp/2"); add("sketch.finish"); ext("Leaf A Plate", "w", body="Leaf A")
sk("Stop Web", "cw"); circ("2*r2"); add("sketch.finish"); ext("Stop Web", "kb", target="Leaf A")
cyl("Leaf A Clear Below", "z0", "2*r1", "-z0", "Leaf A", "cut")
cyl("Leaf A Clear Knuckle", "cw", "2*r1", "kb", "Leaf A", "cut")
cyl("Leaf A Clear Above", "kk", "2*r1", "w/2 - kk/2", "Leaf A", "cut")
cyl("Bottom Cheek", "0 mm", "2*rk", "cw", "Leaf A", "join")
cyl("Top Cheek", "kk - cw", "2*rk", "cw", "Leaf A", "join")
sk("Stop Wedge", "cw")
add("sketch.line", points=[["bx0", "-tp/2"], ["3*la", "-tp/2"], ["3*la", "3*la"], ["-3*la", "3*la"],
                           ["-(tp/2)*sin(ac) + (3*la - (tp/2)*cos(ac))/sin(ac)*cos(ac)", "3*la"]], closed=True)
add("sketch.finish"); ext("Stop Wedge", "kb", op="cut", target="Leaf A")
hole("Leaf A Pivot Hole", ["0 mm", "0 mm", "kk"], "sh_d + pc", "kk", "Leaf A")
mount("Leaf A", "-(la - 8 mm)")
add("body.print_face", body="Leaf A", point=[-15, 3, 15])

# ---- Leaf B: knuckle and plate, built along +X, clear of the cheeks, springs and nut; turned to 180 - ang
cur[0] = "leaf_b"
sk("Leaf B Plate", "z0"); box("0 mm", "la", "-tp/2", "tp/2"); add("sketch.finish"); ext("Leaf B Plate", "w", body="Leaf B")
cyl("Leaf B Clear Below", "z0", "2*r1", "cw - z0", "Leaf B", "cut")
cyl("Leaf B Clear Above", "kk - cw", "2*r1", "w/2 + kk/2 - (kk - cw)", "Leaf B", "cut")
cyl("Leaf B Knuckle", "cw", "2*rk", "kb", "Leaf B", "join")
hole("Leaf B Pivot Hole", ["0 mm", "0 mm", "kk - cw"], "sh_d + pc", "kb", "Leaf B")
mount("Leaf B", "la - 8 mm")
add("body.print_face", body="Leaf B", point=[15, 3, 15])
add("solid.move", bodies=["Leaf B"], origin=[0, 0, 0], axis=[0, 0, 1], angle="180 deg - ang", name="Leaf B to ang")

# ---- Thumb Nut: on the top cheek, an M3 insert from below and a recess for the shoulder
cur[0] = "nut"
sk("Thumb Nut", "0 mm"); circ("nut_d"); add("sketch.finish"); ext("Thumb Nut", "nut_h", body="Thumb Nut")
cyl("Thumb Nut Recess", "0 mm", "sh_d + 0.6 mm", "nut_cb", "Thumb Nut", "cut")
cyl("Thumb Nut Insert Hole", "nut_cb", "ins_hole", "ins_l", "Thumb Nut", "cut")
add("body.print_face", body="Thumb Nut", point=[5, 0, 0])
add("solid.move", bodies=["Thumb Nut"], translate=["0 mm", "0 mm", "kk"], name="Thumb Nut onto the top cheek")

add("inspect.interference")
json.dump({"commands": c}, open(os.path.join(here, "build.json"), "w"), indent=1)
x = [k for k in c if k["command"] not in ("inspect.interference", "body.print_face")]
x += [{"command": "solid.move", "params": {"bodies": ["Thumb Nut"], "translate": [0, 0, 40], "name": "Explode Thumb Nut"}},
      {"command": "solid.move", "params": {"bodies": ["Leaf B"], "translate": [25, 25, 0], "name": "Explode Leaf B"}}]
json.dump({"commands": x}, open(os.path.join(here, "exploded-build.json"), "w"), indent=1)
os.makedirs(os.path.join(here, "subassemblies"), exist_ok=True)
for n, cmds in SUB.items():
    json.dump({"commands": PARAMS + cmds}, open(os.path.join(here, "subassemblies", f"{n}.build.json"), "w"), indent=1)
