"""Writes build.json, exploded-build.json and the subassembly scripts for bayonet-twist-lock-mount. Edit this, not those.

A quick-release mount that locks by turning. The receiver is a square plate screwed to a panel from behind (M3 into
four heat-set inserts in its underside). Its top is a lip round a bore, with one notch per lug; under the lip, an
undercut groove opens to the plate's underside. The adapter is a flange with a spigot under it and n lugs on the
spigot. Push the lugs down through the notches until the flange sits on the plate, then turn the adapter by
lock_ang: the lugs run under the lip, each led in by a ramp on its leading top edge, until each meets a stop block
left in the groove. A detent holds the lock: a dome on a thin printed tongue in the plate springs into a hole in the
flange. A second hole in the flange sits over the dome when the lugs are in the notches, so the flange seats there
too. Two inserts in the flange's top take whatever the adapter carries.

  receiver  Receiver: the plate, lip, notches, groove, stops, detent tongue and dome.
  adapter   Adapter: flange, spigot and lugs, built with its lugs in the notches and turned by lock_ang.

World frame: Z up along the mount's axis, Z = 0 the receiver's underside (the panel face). The lugs are built about
the +X axis and patterned n times about Z; the receiver's notches are on the same angles. Every angular feature is
set from the lug frame: the stops sit at lock_ang from each notch, the detent dome at +Y and the flange's holes at
+Y and at +Y less lock_ang, so changing n or D moves them together.
"""
import json, sys, os

c = []
SUB = {"receiver": [], "adapter": []}
cur = [None]
PARAMS = []
def add(cmd, **p):
    k = {"command": cmd, "params": p}; c.append(k)
    if cur[0]: SUB[cur[0]].append(k)
def par(n, e, cm, **kw):
    k = {"command": "parameters.add", "params": dict(name=n, expression=e, comment=cm, **kw)}; c.append(k); PARAMS.append(k)

par("n", "3", "Number of lugs, notches and stops. Range 2 to 4.", unit="", favorite=True)
P = [
 ("D", "30 mm", "Bore diameter: the spigot's nominal size. Range 24 to 40 mm.", True),
 ("lock_ang", "35 deg", "Turn from unlocked to locked, set by the stops. Range 30 to 40 deg; past 40 the stops of four lugs on a 24 mm bore reach the next notch.", True),
 ("clamp_gap", "0.1 mm", "Axial gap between each lug's flat top and the lip's underside when locked: the play the lock allows. 0 is line to line. Range 0 to 0.3 mm.", True),
 ("fit_c", "0.2 mm", "Radial gap between spigot and bore. Set it from fit-test-coupon. Range 0.15 to 0.3 mm.", True),
]
for n, e, cm, f in P: par(n, e, cm, favorite=f)
F = [
 ("lug_w", "8 mm", "Fixed: lug width across."),
 ("lug_r", "3 mm", "Fixed: how far each lug stands out from the spigot."),
 ("lug_h", "3 mm", "Fixed: lug height."),
 ("ramp_l", "3 mm", "Fixed: ramp length along the lug's leading top edge."),
 ("ramp_h", "1 mm", "Fixed: ramp drop at the lug's leading face."),
 ("lip_t", "3 mm", "Fixed: lip thickness."),
 ("gb", "1 mm", "Fixed: room under the lugs, above the panel."),
 ("lug_c", "0.5 mm", "Fixed: gap round each lug in its notch and in the groove."),
 ("stop_w", "3 mm", "Fixed: stop block width."),
 ("fl_t", "7 mm", "Fixed: flange thickness; takes the 5.7 mm inserts with 1 mm under them."),
 ("tw", "6 mm", "Fixed: detent tongue width."),
 ("tl", "14 mm", "Fixed: detent tongue length."),
 ("det_t", "2 mm", "Fixed: detent tongue thickness."),
 ("slot_s", "1 mm", "Fixed: slot round the tongue."),
 ("dome_r", "1.25 mm", "Fixed: detent dome sphere radius."),
 ("dome_h", "0.6 mm", "Fixed: how far the dome stands above the plate."),
 ("det_c", "0.3 mm", "Fixed: radial gap round the dome in the flange's holes."),
 ("insert_d", "4 mm", "Fixed: hole for the M3 x 5.7 heat-set insert (inventory)."),
 ("insert_depth", "6 mm", "Fixed: insert hole depth."),
]
for n, e, cm in F: par(n, e, cm)
Dv = [
 ("r_b", "D / 2", "Derived: bore radius."),
 ("r_s", "D / 2 - fit_c", "Derived: spigot radius."),
 ("r_o", "r_s + lug_r", "Derived: lug outer face, from the axis."),
 ("r_g", "sqrt(r_o ^ 2 + (lug_w / 2) ^ 2) + lug_c", "Derived: groove radius, lug_c past the lugs' outer corners."),
 ("r_n", "r_o + lug_c", "Derived: notch length from the axis."),
 ("nw", "lug_w + 2 * lug_c", "Derived: notch width."),
 ("Pt", "gb + lug_h + clamp_gap + lip_t", "Derived: receiver plate thickness."),
 ("z_lu", "Pt - lip_t", "Derived: the lip's underside, top of the groove."),
 ("z_lt", "z_lu - clamp_gap", "Derived: the lugs' flat tops."),
 ("z_lb", "z_lt - lug_h", "Derived: the lugs' and spigot's bottom."),
 ("y_d", "r_g + 1.5 mm + slot_s + tw / 2", "Derived: the detent tongue's centre line and the dome's Y; 1.5 mm of wall outside the groove."),
 ("tx1", "2.5 mm", "Derived: the tongue's free end, X; the dome sits at X = 0."),
 ("tx0", "tx1 - tl", "Derived: the tongue's root, X."),
 ("Ph", "y_d + tw / 2 + slot_s + 3 mm", "Derived: half the receiver plate's side."),
 ("ec", "Ph - 5 mm", "Derived: the mounting inserts' X and Y."),
 ("dome_a", "sqrt(dome_h * (2 * dome_r - dome_h))", "Derived: radius of the dome where it leaves the plate."),
 ("dd", "2 * (dome_a + det_c)", "Derived: diameter of the flange's detent holes."),
 ("r_f", "y_d + dd / 2 + 2.5 mm", "Derived: flange radius, 2.5 mm past the detent holes."),
 ("ri", "r_f - 5 mm", "Derived: radius of the flange's two top inserts."),
]
for n, e, cm in Dv: par(n, e, cm)

def sk(name, off=None, plane="XY"): add("sketch.create", plane=plane, name=name, **({"offset": off} if off else {}))
def box(x0, x1, y0, y1): add("sketch.rectangle.two_point", p0=[x0, y0], p1=[x1, y1])
def circ(cx, cy, d): add("sketch.circle.center", center=[cx, cy], diameter=d)
def ext(sketch, dist, body=None, op="join", target=None, **kw):
    if body: add("solid.extrude", sketch=sketch, distance=dist, name=sketch, body_name=body, **kw)
    else: add("solid.extrude", sketch=sketch, distance=dist, operation=op, targets=[target], name=sketch, **kw)
def hole(name, pos, d, depth, target, direction=None, **kw):
    add("solid.hole", position=pos, diameter=d, depth=depth, type=kw.pop("type", "simple"), name=name, targets=[target], **({"direction": direction} if direction else {}), **kw)
def rot(u, v, a):
    return [f"({u}) * cos({a}) - ({v}) * sin({a})", f"({u}) * sin({a}) + ({v}) * cos({a})"]
ZAX = {"origin": ["0 mm", "0 mm", "0 mm"], "dir": [0, 0, 1]}

# ============ receiver ========================================================================================
cur[0] = "receiver"
sk("Plate", "0 mm"); box("-Ph", "Ph", "-Ph", "Ph"); add("sketch.finish"); ext("Plate", "Pt", body="Receiver")
sk("Groove", "0 mm"); circ("0 mm", "0 mm", "2 * r_g"); add("sketch.finish"); ext("Groove", "z_lu", op="cut", target="Receiver")
sk("Bore", "z_lu"); circ("0 mm", "0 mm", "2 * r_b"); add("sketch.finish"); ext("Bore", "lip_t", op="cut", target="Receiver")
# one notch through the lip on +X, patterned with the lugs
sk("Notch", "z_lu"); box("0 mm", "r_n", "-nw / 2", "nw / 2")
add("sketch.pattern.circular", entities=["l1", "l2", "l3", "l4"], center=[0, 0], count="n"); add("sketch.constraint.fix", entity="p5", fixed=True)
add("sketch.finish"); ext("Notch", "lip_t", op="cut", target="Receiver")
# stop blocks: material left in the groove, each against the leading face of a lug turned by lock_ang
sk("Stops", "0 mm")
add("sketch.line", closed=True, points=[rot("r_b", "lug_w / 2", "lock_ang"), rot("r_g + 1 mm", "lug_w / 2", "lock_ang"),
    rot("r_g + 1 mm", "lug_w / 2 + stop_w", "lock_ang"), rot("r_b", "lug_w / 2 + stop_w", "lock_ang")])
add("sketch.pattern.circular", entities=["l1", "l2", "l3", "l4"], center=[0, 0], count="n"); add("sketch.constraint.fix", entity="p5", fixed=True)
add("sketch.finish"); ext("Stops", "z_lu", target="Receiver")
# detent: a pocket from underneath leaves a det_t tongue, a U slot frees it, a dome on its free end
sk("Tongue Pocket", "0 mm"); box("tx0", "tx1 + slot_s", "y_d - tw / 2 - slot_s", "y_d + tw / 2 + slot_s"); add("sketch.finish")
ext("Tongue Pocket", "Pt - det_t", op="cut", target="Receiver")
sk("Tongue Slot", "Pt - det_t")
add("sketch.line", closed=True, points=[["tx0", "y_d - tw / 2 - slot_s"], ["tx1 + slot_s", "y_d - tw / 2 - slot_s"], ["tx1 + slot_s", "y_d + tw / 2 + slot_s"],
    ["tx0", "y_d + tw / 2 + slot_s"], ["tx0", "y_d + tw / 2"], ["tx1", "y_d + tw / 2"], ["tx1", "y_d - tw / 2"], ["tx0", "y_d - tw / 2"]])
add("sketch.finish"); ext("Tongue Slot", "det_t", op="cut", target="Receiver")
add("solid.sphere", center=["0 mm", "y_d", "Pt + dome_h - dome_r"], radius="dome_r", operation="join", targets=["Receiver"], name="Detent Dome")
for i, (sx, sy) in enumerate([("-", "-"), ("", "-"), ("", ""), ("-", "")]):
    hole(f"Mount Insert {i+1}", [f"{sx}ec", f"{sy}ec", "0 mm"], "insert_d", "insert_depth", "Receiver", direction=[0, 0, 1])
cur[0] = None

# ============ adapter =========================================================================================
cur[0] = "adapter"
sk("Flange", "Pt"); circ("0 mm", "0 mm", "2 * r_f"); add("sketch.finish"); ext("Flange", "fl_t", body="Adapter")
sk("Spigot", "z_lb"); circ("0 mm", "0 mm", "2 * r_s"); add("sketch.finish"); ext("Spigot", "Pt - z_lb", target="Adapter")
# lug on +X: its section across (Y) and up (Z), the ramp on its leading (+Y) top edge; YZ sketch: (Y, Z), offset X
sk("Lug", "r_s - 1 mm", plane="YZ")
add("sketch.line", closed=True, points=[["-lug_w / 2", "z_lb"], ["lug_w / 2", "z_lb"], ["lug_w / 2", "z_lt - ramp_h"],
    ["lug_w / 2 - ramp_l", "z_lt"], ["-lug_w / 2", "z_lt"]])
add("sketch.finish"); ext("Lug", "lug_r + 1 mm", target="Adapter")
add("solid.pattern.circular", features=["Lug"], axis=ZAX, count="n", name="Lug Pattern")
# detent holes: over the dome with the lugs in the notches (+Y) and once turned by lock_ang (+Y less lock_ang)
for nm, a in [("Entry", "90 deg"), ("Lock", "90 deg - lock_ang")]:
    hole(f"Detent Hole {nm}", [f"y_d * cos({a})", f"y_d * sin({a})", "Pt"], "dd", "fl_t", "Adapter", direction=[0, 0, 1])
for i, x in enumerate(["ri", "-ri"]):
    hole(f"Top Insert {i+1}", [x, "0 mm", "Pt + fl_t"], "insert_d", "insert_depth", "Adapter", direction=[0, 0, -1])
add("solid.move", bodies=["Adapter"], origin=["0 mm", "0 mm", "0 mm"], axis=[0, 0, 1], angle="lock_ang", name="Lock Turn")
cur[0] = None

PF = {"Receiver": [-20, -20, 0],      # underside down, the groove's open side
      "Adapter": [0, 0, 14.1]}        # flange top down, lugs up
for body, pt in PF.items(): add("body.print_face", body=body, point=pt)
add("inspect.interference")
out = sys.argv[1] if len(sys.argv) > 1 else "build.json"
here = os.path.dirname(os.path.abspath(out))
json.dump({"commands": c}, open(out, "w"), indent=1)
x = [k for k in c if k["command"] not in ("inspect.interference", "body.print_face")]
# turn the adapter back to its entry angle, flip it lugs up, and lift it clear
x.append({"command": "solid.move", "params": {"bodies": ["Adapter"], "origin": ["0 mm", "0 mm", "0 mm"], "axis": [0, 0, 1], "angle": "-lock_ang", "name": "Explode Unlock"}})
x.append({"command": "solid.move", "params": {"bodies": ["Adapter"], "origin": ["0 mm", "0 mm", "0 mm"], "axis": [1, 0, 0], "angle": "180 deg", "translate": ["0 mm", "0 mm", "45 mm"], "name": "Explode Flip"}})
json.dump({"commands": x}, open(out.replace("build.json", "exploded-build.json"), "w"), indent=1)
os.makedirs(os.path.join(here, "subassemblies"), exist_ok=True)
for name, cmds in SUB.items():
    json.dump({"commands": PARAMS + cmds}, open(os.path.join(here, "subassemblies", f"{name}.build.json"), "w"), indent=1)
