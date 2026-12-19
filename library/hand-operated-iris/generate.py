"""Writes build.json, exploded-build.json, the three pose designs' scripts and the subassembly scripts for
hand-operated-iris. Edit this, not those.

A hand-operated iris with six identical printed blades. Each blade pivots on an M3 socket screw that stands up through
the housing's base, and carries a printed peg that runs in a radial slot in a control ring above the blades. Turning
the ring by its lever swings all six blades about their pivots at once; their straight inner edges form a regular
hexagon that stays centred because the six are the same part at 60 deg steps. The blades lie in two layers of three
(alternate blades), so no blade meets another in its own layer; each blade has an arc slot that lets the next blade's
pivot screw pass through it. The lever runs in a window in the housing wall, and the window's two ends are the
travel stops: they stop the ring at full open (the bore) and at the minimum opening.

  housing  Housing, Cover: base with the bore and six pivot screws' inserts, wall with the lever window, cover ring.
  blades   Blade 1 to Blade 6: identical; Blade 1 is built, Blade 2 is a copy turned 60 deg and lifted one blade
           thickness, and each is patterned three times.
  ring     Ring: the control ring with six radial peg slots and the lever.

World frame: Z up along the iris's axis, Z = 0 the housing's underside. The pose parameter sets the opening: 0 is full
open, 1 the minimum opening, 0.5 half way between in aperture. Each blade is built flat at the origin in its own frame
(its pivot at the origin, its aperture edge along +X at Y = e) and turned into place about its pivot by the angle that
puts its edge at the pose's aperture; the ring turns by the angle that keeps the pegs in its slots.
"""
import json, sys, os
from math import acos, atan2, cos, sin, radians, degrees, hypot

c = []
SUB = {"housing": [], "blades": [], "ring": []}
cur = [None]
PARAMS = []
def add(cmd, **p):
    k = {"command": cmd, "params": p}; c.append(k)
    if cur[0]: SUB[cur[0]].append(k)
def par(n, e, cm, **kw):
    k = {"command": "parameters.add", "params": dict(name=n, expression=e, comment=cm, **kw)}; c.append(k); PARAMS.append(k)

P = [
 ("ap_max", "30 mm", "Full-open aperture: the bore through the housing's base. Range 24 to 30 mm.", True),
 ("ap_min", "8 mm", "Minimum opening, across the hexagon's flats; the closing stop is set from it. Range 6 to 10 mm.", True),
]
for n, e, cm, f in P: par(n, e, cm, favorite=f)
par("pose", "0", "Where the iris is set: 0 full open, 0.5 half way in aperture, 1 the minimum opening. Range 0 to 1.", unit="", favorite=True)
F = [
 ("Rp", "26 mm", "Fixed: pivot circle radius."),
 ("e", "4 mm", "Fixed: how far each pivot sits behind its blade's aperture edge."),
 ("open_c", "0.5 mm", "Fixed: how far the blades' edges stand outside the bore at full open."),
 ("tb", "1.2 mm", "Fixed: blade thickness."),
 ("x_b", "-13.5 mm", "Fixed: blade back end, along the edge from the pivot."),
 ("x_t", "30 mm", "Fixed: where the blade's edge ends."),
 ("x_tip", "34.6 mm", "Fixed: blade tip."),
 ("y_tip", "4.6 mm", "Fixed: blade tip chamfer, behind the edge."),
 ("w_top", "10 mm", "Fixed: blade's back edge, behind the pivot."),
 ("px", "-10 mm", "Fixed: peg position along the blade's edge from the pivot."),
 ("py", "6 mm", "Fixed: peg position behind the pivot."),
 ("peg_d", "3 mm", "Fixed: peg diameter."),
 ("piv_d", "3.4 mm", "Fixed: pivot hole in each blade, on the M3 screw's 3 mm shank."),
 ("slot_w", "4 mm", "Fixed: arc slot width for the next blade's pivot screw, 0.5 mm each side."),
 ("slot_m", "4.5 deg", "Fixed: arc slot run-out past the screw at each end of travel."),
 ("hb", "10 mm", "Fixed: housing base thickness: 3.2 mm head counterbore, 0.8 mm, a 6 mm insert hole."),
 ("ring_gap", "1 mm", "Fixed: gap between the upper blades and the ring; the long pivot screws end 0.2 mm under it."),
 ("rt", "3 mm", "Fixed: ring thickness."),
 ("r_ri", "30 mm", "Fixed: ring inner radius."),
 ("r_ro", "47 mm", "Fixed: ring outer radius; its rim sits on the wall's ledge."),
 ("r_lev", "62 mm", "Fixed: lever's outer end."),
 ("lev_ang", "6 deg", "Fixed: lever half angle."),
 ("th_L", "30 deg", "Fixed: lever angle at full open."),
 ("R_wi", "44 mm", "Fixed: wall inner radius below the ring, outside the blades' 42.8 mm reach."),
 ("R_wu", "47.5 mm", "Fixed: wall inner radius round the ring."),
 ("R_wo", "55.5 mm", "Fixed: housing outer radius."),
 ("R_ci", "42 mm", "Fixed: cover inner radius, over the ring's rim."),
 ("ct", "3 mm", "Fixed: cover thickness."),
 ("r_ins", "51.5 mm", "Fixed: radius of the cover's three screws."),
 ("insert_d", "4 mm", "Fixed: hole for the M3 x 5.7 heat-set insert (inventory)."),
 ("insert_depth", "6 mm", "Fixed: insert hole depth."),
 ("clear_d", "3.4 mm", "Fixed: M3 clearance hole."),
 ("cb_d", "6 mm", "Fixed: counterbore for an M3 socket head (5.5 mm, ISO 4762)."),
 ("cb_depth", "3.2 mm", "Fixed: counterbore depth."),
]
for n, e, cm in F: par(n, e, cm)
Dv = [
 ("a_o", "ap_max / 2 + open_c", "Derived: blade edges' distance from the axis at full open."),
 ("a_c", "ap_min / 2", "Derived: blade edges' distance from the axis at the minimum opening."),
 ("a_p", "a_o + (a_c - a_o) * pose", "Derived: blade edges' distance from the axis at this pose."),
 ("al_o", "acos((a_o + e) / Rp)", "Derived: blade angle at full open: its edge's normal from the X axis."),
 ("al_c", "acos((a_c + e) / Rp)", "Derived: blade angle at the minimum opening."),
 ("al_p", "acos((a_p + e) / Rp)", "Derived: blade angle at this pose."),
 ("th_o", "atan2(py * sin(al_o) + px * cos(al_o), Rp + py * cos(al_o) - px * sin(al_o))", "Derived: Blade 1's peg angle at full open."),
 ("th_c", "atan2(py * sin(al_c) + px * cos(al_c), Rp + py * cos(al_c) - px * sin(al_c))", "Derived: Blade 1's peg angle at the minimum opening."),
 ("th_p", "atan2(py * sin(al_p) + px * cos(al_p), Rp + py * cos(al_p) - px * sin(al_p))", "Derived: Blade 1's peg angle at this pose."),
 ("psi_c", "th_c - th_o", "Derived: ring turn from full open to the minimum opening: the travel between the stops."),
 ("psi_p", "th_p - th_o", "Derived: ring turn at this pose."),
 ("r_po", "sqrt((Rp + py * cos(al_o) - px * sin(al_o)) ^ 2 + (py * sin(al_o) + px * cos(al_o)) ^ 2)", "Derived: the pegs' radius at full open; it moves under 0.4 mm over the travel."),
 ("zB", "hb + tb", "Derived: bottom of the upper blade layer."),
 ("z_rb", "hb + 2 * tb + ring_gap", "Derived: ring bottom and the wall's ledge."),
 ("z_rt", "z_rb + rt", "Derived: ring top."),
 ("hp", "tb + ring_gap + rt", "Derived: peg height, so the lower blades' pegs reach the ring's top."),
 ("z_cb", "z_rt + tb + 0.5 mm", "Derived: cover bottom, 0.5 mm over the upper blades' pegs."),
 ("s_a0", "-(al_c - 30 deg + slot_m)", "Derived: arc slot start angle in the blade's frame."),
 ("s_a1", "-(al_o - 30 deg - slot_m)", "Derived: arc slot end angle in the blade's frame."),
]
for n, e, cm in Dv: par(n, e, cm)

def sk(name, off=None, plane="XY"): add("sketch.create", plane=plane, name=name, **({"offset": off} if off else {}))
def circ(cx, cy, d): add("sketch.circle.center", center=[cx, cy], diameter=d)
def ext(sketch, dist, body=None, op="join", target=None, **kw):
    if body: add("solid.extrude", sketch=sketch, distance=dist, name=sketch, body_name=body, **kw)
    else: add("solid.extrude", sketch=sketch, distance=dist, operation=op, targets=[target], name=sketch, **kw)
def hole(name, pos, d, depth, target, direction=None, **kw):
    add("solid.hole", position=pos, diameter=d, depth=depth, type=kw.pop("type", "simple"), name=name, targets=[target], **({"direction": direction} if direction else {}), **kw)
def pol(r, a): return [f"({r}) * cos({a})", f"({r}) * sin({a})"]
def sector(r0, r1, a0, a1):
    """Annular sector between radii r0 and r1, angles a0 to a1, about the sketch origin."""
    add("sketch.line", points=[pol(r0, a0), pol(r1, a0)])
    add("sketch.arc.center_point", center=["0 mm", "0 mm"], start=pol(r1, a0), end=pol(r1, a1))
    add("sketch.line", points=[pol(r1, a1), pol(r0, a1)])
    add("sketch.arc.center_point", center=["0 mm", "0 mm"], start=pol(r0, a1), end=pol(r0, a0), clockwise=True)
def annulus(name, r0, r1, z0, h, body=None, op="join", target=None):
    sk(name, z0); circ("0 mm", "0 mm", f"2 * ({r1})"); circ("0 mm", "0 mm", f"2 * ({r0})"); add("sketch.finish")
    if body: add("solid.extrude", sketch=name, distance=h, name=name, body_name=body)
    else: add("solid.extrude", sketch=name, distance=h, operation=op, targets=[target], name=name)
ZO = ["0 mm", "0 mm", "0 mm"]

# ============ housing =========================================================================================
cur[0] = "housing"
sk("Base", "0 mm"); circ("0 mm", "0 mm", "2 * R_wo"); add("sketch.finish"); ext("Base", "hb", body="Housing")
sk("Bore", "0 mm"); circ("0 mm", "0 mm", "ap_max"); add("sketch.finish"); ext("Bore", "hb", op="cut", target="Housing")
for i in range(6):
    pos = pol("Rp", f"{60 * i} deg")
    hole(f"Pivot Screw Hole {i+1}", pos + ["0 mm"], "clear_d", "hb - insert_depth", "Housing", direction=[0, 0, 1],
         type="counterbore", cb_diameter="cb_d", cb_depth="cb_depth")
    hole(f"Pivot Insert {i+1}", pos + ["hb"], "insert_d", "insert_depth", "Housing", direction=[0, 0, -1])
annulus("Lower Wall", "R_wi", "R_wo", "hb", "z_rb - hb", target="Housing")
annulus("Upper Wall", "R_wu", "R_wo", "z_rb", "z_cb - z_rb", target="Housing")
sk("Lever Window", "z_rb"); sector("R_wu - 1 mm", "R_wo + 1 mm", "th_L - lev_ang", "th_L + lev_ang + psi_c"); add("sketch.finish")
ext("Lever Window", "z_cb - z_rb", op="cut", target="Housing")
for i, a in enumerate(["90 deg", "210 deg", "330 deg"]):
    hole(f"Cover Insert {i+1}", pol("r_ins", a) + ["z_cb"], "insert_d", "insert_depth", "Housing", direction=[0, 0, -1])
annulus("Cover", "R_ci", "R_wo", "z_cb", "ct", body="Cover")
for i, a in enumerate(["90 deg", "210 deg", "330 deg"]):
    hole(f"Cover Screw Hole {i+1}", pol("r_ins", a) + ["z_cb + ct"], "clear_d", "ct", "Cover", direction=[0, 0, -1])
cur[0] = None

# ============ blades ==========================================================================================
cur[0] = "blades"
# Blade 1 in its own frame: pivot at the origin, aperture edge along +X at Y = e, the blade behind it (Y below e)
sk("Blade Outline", "hb")
add("sketch.line", closed=True, points=[["x_b", "e"], ["x_t", "e"], ["x_tip", "-y_tip"], ["x_tip", "-w_top"], ["x_b", "-w_top"]])
add("sketch.finish"); ext("Blade Outline", "tb", body="Blade 1")
hole("Pivot Hole", ["0 mm", "0 mm", "hb + tb"], "piv_d", "tb", "Blade 1", direction=[0, 0, -1])
sk("Arc Slot", "hb"); sector("Rp - slot_w / 2", "Rp + slot_w / 2", "s_a0", "s_a1"); add("sketch.finish")
ext("Arc Slot", "tb", op="cut", target="Blade 1")
sk("Peg", "hb + tb"); circ("px", "-py", "peg_d"); add("sketch.finish"); ext("Peg", "hp", target="Blade 1")
# into place: turn about its pivot so its edge sits at a_p, then out to the pivot circle
add("solid.move", bodies=["Blade 1"], origin=ZO, axis=[0, 0, 1], angle="al_p + 90 deg", translate=["Rp", "0 mm", "0 mm"], name="Blade Pose")
add("solid.move", bodies=["Blade 1"], origin=ZO, axis=[0, 0, 1], angle="60 deg", translate=["0 mm", "0 mm", "tb"], copy=True, body_name="Blade 2", name="Upper Layer")
add("solid.pattern.circular", bodies=["Blade 1"], axis={"origin": ZO, "dir": [0, 0, 1]}, count=3, body_names=["Blade 3", "Blade 5"], name="Lower Blades")
add("solid.pattern.circular", bodies=["Blade 2"], axis={"origin": ZO, "dir": [0, 0, 1]}, count=3, body_names=["Blade 4", "Blade 6"], name="Upper Blades")
cur[0] = None

# ============ ring ============================================================================================
cur[0] = "ring"
annulus("Ring", "r_ri", "r_ro", "z_rb", "rt", body="Ring")
sk("Lever", "z_rb"); sector("r_ro - 1 mm", "r_lev", "th_L - lev_ang", "th_L + lev_ang"); add("sketch.finish")
ext("Lever", "rt", target="Ring")
sk("Peg Slots", "z_rb")
hw = "(peg_d / 2 + 0.2 mm)"
add("sketch.line", closed=True, points=[
    [f"(r_po - 2.5 mm) * cos(th_o) + {hw} * sin(th_o)", f"(r_po - 2.5 mm) * sin(th_o) - {hw} * cos(th_o)"],
    [f"(r_po + 2.5 mm) * cos(th_o) + {hw} * sin(th_o)", f"(r_po + 2.5 mm) * sin(th_o) - {hw} * cos(th_o)"],
    [f"(r_po + 2.5 mm) * cos(th_o) - {hw} * sin(th_o)", f"(r_po + 2.5 mm) * sin(th_o) + {hw} * cos(th_o)"],
    [f"(r_po - 2.5 mm) * cos(th_o) - {hw} * sin(th_o)", f"(r_po - 2.5 mm) * sin(th_o) + {hw} * cos(th_o)"]])
add("sketch.pattern.circular", entities=["l1", "l2", "l3", "l4"], center=[0, 0], count=6); add("sketch.constraint.fix", entity="p5", fixed=True)
add("sketch.finish"); ext("Peg Slots", "rt", op="cut", target="Ring")
add("solid.move", bodies=["Ring"], origin=ZO, axis=[0, 0, 1], angle="psi_p", name="Ring Pose")
cur[0] = None

# print faces: points on each body's face at the defaults (pose 0)
d = dict(Rp=26, e=4, ap_max=30, open_c=0.5)
al = acos((d["ap_max"] / 2 + d["open_c"] + d["e"]) / d["Rp"])
def blade_pt(i, x=5.0, y=-3.0):   # a point in Blade 1's own frame, then turned with blade i
    th = al + radians(90); X = d["Rp"] + x * cos(th) - y * sin(th); Y = x * sin(th) + y * cos(th)
    a = radians(60 * (i - 1)); return [round(X * cos(a) - Y * sin(a), 4), round(X * sin(a) + Y * cos(a), 4)]
PF = {"Housing": [0, -40, 0], "Cover": [0, -50, 18.1], "Ring": [0, -32, 13.4]}
for i in range(1, 7): PF[f"Blade {i}"] = blade_pt(i) + [10 if i % 2 else 11.2]
for body, pt in PF.items(): add("body.print_face", body=body, point=pt)
add("inspect.interference")
out = sys.argv[1] if len(sys.argv) > 1 else "build.json"
here = os.path.dirname(os.path.abspath(out))
json.dump({"commands": c}, open(out, "w"), indent=1)
x = [k for k in c if k["command"] not in ("inspect.interference", "body.print_face")]
def mv(b, z): x.append({"command": "solid.move", "params": {"bodies": b, "translate": ["0 mm", "0 mm", z], "name": "Explode " + b[0]}})
mv(["Cover"], "60 mm"); mv(["Ring"], "42 mm"); mv(["Blade 2", "Blade 4", "Blade 6"], "26 mm"); mv(["Blade 1", "Blade 3", "Blade 5"], "13 mm")
json.dump({"commands": x}, open(out.replace("build.json", "exploded-build.json"), "w"), indent=1)
os.makedirs(os.path.join(here, "subassemblies"), exist_ok=True)
for name, cmds in SUB.items():
    json.dump({"commands": PARAMS + cmds}, open(os.path.join(here, "subassemblies", f"{name}.build.json"), "w"), indent=1)
os.makedirs(os.path.join(here, "poses"), exist_ok=True)
base = [k for k in c if k["command"] not in ("body.print_face",)]
for nm, v in [("full-open", "0"), ("midpoint", "0.5"), ("minimum", "1")]:
    json.dump({"commands": base + [{"command": "parameters.change", "params": {"name": "pose", "expression": v}}, {"command": "inspect.interference"}]},
              open(os.path.join(here, "poses", f"{nm}.build.json"), "w"), indent=1)
