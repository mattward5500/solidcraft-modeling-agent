"""Writes build.json, exploded-build.json, the pose designs' scripts and the subassembly scripts for
detent-rotary-selector-knob. Edit this, not those.

A rotary selector knob with click stops. The knob is knob-on-shaft's (D-bore with a flat key joined back in, grip
flutes half a pitch off the pointer, a pointer groove over the flat), set on a skirt whose outside carries one V-notch
for each position. A detent plate, clamped to the panel under the control's nut, carries a curved flexure arm whose
V-nub drops into the notch facing it, so the knob clicks into each position. The notches are one feature patterned
npos times from the one under the nub, and the plate's position ticks are patterned the same way from the one under
the pointer, so changing the position count keeps every notch on the nub and every tick under the pointer.

  knob   Knob: skirt with the notches, fluted body, D-bore, pointer.
  plate  Detent Plate: the plate with the bushing hole, two M3 panel screw holes and the position ticks; the post and
         the arc-shaped flexure arm with its nub.

World frame: Z up along the shaft, Z = 0 the panel's front face (the plate's underside), the pointer toward +Y at
position 0 and the nub at -Y. The pos parameter turns the knob clockwise by whole positions.
"""
import json, sys, os

c = []
SUB = {"knob": [], "plate": []}
cur = [None]
PARAMS = []
def add(cmd, **p):
    k = {"command": cmd, "params": p}; c.append(k)
    if cur[0]: SUB[cur[0]].append(k)
def par(n, e, cm, **kw):
    k = {"command": "parameters.add", "params": dict(name=n, expression=e, comment=cm, **kw)}; c.append(k); PARAMS.append(k)

par("npos", "12", "Number of positions (click stops) round the turn, a whole number. Range 6 to 24.", unit="", favorite=True)
par("pos", "0", "Which position the knob is at, a whole number: 0 has the pointer at +Y; each step turns it clockwise by 360 deg / npos. Range 0 to 5.", unit="", favorite=True)
par("arm_ang", "50 deg", "Flexure arm's sweep from its post to the nub. Range 40 to 60 deg.", favorite=True)
F = [
 ("shaft_d", "6 mm", "Shaft diameter (knob-on-shaft default; measure yours)."),
 ("flat_depth", "1.5 mm", "D-flat depth (knob-on-shaft default; measure yours)."),
 ("bore_clear", "0.2 mm", "Bore clearance (knob-on-shaft, from fit-test-coupon)."),
 ("engage", "8 mm", "Shaft length inside the knob."),
 ("knob_d", "24 mm", "Knob diameter."),
 ("knob_h", "16 mm", "Knob body height above the skirt."),
 ("flute_d", "3 mm", "Grip flute diameter, centred on the rim."),
 ("ptr_w", "1.5 mm", "Pointer groove width."), ("ptr_l", "6 mm", "Pointer groove length."), ("ptr_d", "1 mm", "Pointer groove depth."),
 ("ptr_edge", "2 mm", "Pointer groove's outer end to the rim."),
 ("sk_ri", "7 mm", "Skirt inner radius: clears the panel nut and washer (14 mm, as knob-on-shaft's recess)."),
 ("sk_ro", "10 mm", "Skirt outer radius: the notches' land."),
 ("sk_h", "4 mm", "Skirt height."),
 ("nd", "0.6 mm", "Notch depth; the notches and the nub are 90 deg Vs."),
 ("nub_c", "0.02 mm", "Nub tip's radial gap to the notch's root when seated."),
 ("pl_t", "1.6 mm", "Detent plate thickness, clamped under the control's nut."),
 ("bush_d", "7.2 mm", "Hole for the control's threaded bushing (M7 assumed; match yours)."),
 ("pl_r", "18.5 mm", "Detent plate radius."),
 ("scr_r", "16.5 mm", "Panel screw holes' radius (at 0 and 180 deg)."),
 ("clear_d", "3.4 mm", "M3 clearance hole."),
 ("tick_r0", "12.8 mm", "Position ticks' inner end."), ("tick_r1", "14.6 mm", "Position ticks' outer end."),
 ("tick_w", "0.8 mm", "Position tick width."), ("tick_d", "0.4 mm", "Position tick depth."),
 ("arm_gap", "0.4 mm", "Flexure arm's inner face outside the skirt's land."),
 ("arm_t", "1.2 mm", "Flexure arm's radial thickness."),
 ("post_ang", "6 deg", "Post's angular width."),
 ("post_w", "2.2 mm", "Post's radial width."),
]
for n, e, cm in F: par(n, e, "Fixed: " + cm)
par("flutes", "12", "Fixed: grip flutes (knob-on-shaft default).", unit="")
Dv = [
 ("bore_r", "(shaft_d + bore_clear) / 2", "D-bore radius."),
 ("flat_y", "bore_r - flat_depth", "D-bore flat's distance from the axis, toward +Y and the pointer."),
 ("flute_a", "90 deg + 180 deg / flutes", "First flute's angle, half a flute pitch off the pointer."),
 ("pitch", "360 deg / npos", "Angle between positions."),
 ("z_s0", "pl_t + 0.5 mm", "Skirt's underside: 0.5 mm over the plate."),
 ("z_s1", "z_s0 + sk_h", "Skirt's top: the knob body's underside."),
 ("z_k1", "z_s1 + knob_h", "Knob's top."),
 ("r_a0", "sk_ro + arm_gap", "Arm's inner face."),
 ("r_a1", "r_a0 + arm_t", "Arm's outer face."),
 ("z_a0", "pl_t + 1 mm", "Arm's underside: 1 mm over the plate, so it flexes free."),
 ("z_a1", "z_s1 - 0.5 mm", "Arm's top: 0.5 mm under the knob body."),
 ("nub_h", "r_a0 - sk_ro + nd - nub_c", "Nub's height from the arm's face to its tip."),
]
for n, e, cm in Dv: par(n, e, "Derived: " + cm)

def sk(name, off=None, plane="XY"): add("sketch.create", plane=plane, name=name, **({"offset": off} if off else {}))
def circ(cx, cy, d): add("sketch.circle.center", center=[cx, cy], diameter=d)
def ext(sketch, dist, body=None, op="join", target=None, **kw):
    if body: add("solid.extrude", sketch=sketch, distance=dist, name=sketch, body_name=body, **kw)
    else: add("solid.extrude", sketch=sketch, distance=dist, operation=op, targets=[target], name=sketch, **kw)
def pol(r, a): return [f"({r}) * cos({a})", f"({r}) * sin({a})"]
def sector(r0, r1, a0, a1):
    add("sketch.line", points=[pol(r0, a0), pol(r1, a0)])
    add("sketch.arc.center_point", center=["0 mm", "0 mm"], start=pol(r1, a0), end=pol(r1, a1))
    add("sketch.line", points=[pol(r1, a1), pol(r0, a1)])
    add("sketch.arc.center_point", center=["0 mm", "0 mm"], start=pol(r0, a1), end=pol(r0, a0), clockwise=True)

# ============ knob (knob-on-shaft's features on a notched skirt) =============================================
cur[0] = "knob"
sk("Skirt", "z_s0"); circ("0 mm", "0 mm", "2 * sk_ro"); circ("0 mm", "0 mm", "2 * sk_ri"); add("sketch.finish"); ext("Skirt", "sk_h", body="Knob")
sk("Notch", "z_s0")
add("sketch.line", closed=True, points=[["0 mm", "-(sk_ro - nd)"], ["nd + 0.5 mm", "-(sk_ro + 0.5 mm)"], ["-(nd + 0.5 mm)", "-(sk_ro + 0.5 mm)"]])
add("sketch.finish"); ext("Notch", "sk_h", op="cut", target="Knob")
add("solid.pattern.circular", features=["Notch"], axis="Z", count="npos", name="Notches")
sk("Knob Outline", "z_s1"); circ("0 mm", "0 mm", "knob_d"); add("sketch.finish"); ext("Knob Outline", "knob_h", target="Knob")
sk("Grip Flute", "z_s1"); circ("knob_d / 2 * cos(flute_a)", "knob_d / 2 * sin(flute_a)", "flute_d"); add("sketch.finish")
ext("Grip Flute", "knob_h", op="cut", target="Knob")
add("solid.pattern.circular", features=["Grip Flute"], axis="Z", count="flutes", name="Grip Flutes")
sk("Shaft Bore", "z_s1"); add("sketch.circle.center", center=["0 mm", "0 mm"], radius="bore_r"); add("sketch.finish")
ext("Shaft Bore", "engage", op="cut", target="Knob")
sk("Flat Key Outline", "z_s1")
add("sketch.line", closed=True, points=[["-bore_r - 0.5 mm", "flat_y"], ["bore_r + 0.5 mm", "flat_y"], ["bore_r + 0.5 mm", "bore_r + 0.5 mm"], ["-bore_r - 0.5 mm", "bore_r + 0.5 mm"]])
add("sketch.finish"); ext("Flat Key Outline", "engage", target="Knob")
sk("Pointer", "z_k1 - ptr_d")
add("sketch.line", closed=True, points=[["-ptr_w / 2", "knob_d / 2 - ptr_edge - ptr_l"], ["ptr_w / 2", "knob_d / 2 - ptr_edge - ptr_l"],
                                        ["ptr_w / 2", "knob_d / 2 - ptr_edge"], ["-ptr_w / 2", "knob_d / 2 - ptr_edge"]])
add("sketch.finish"); ext("Pointer", "ptr_d", op="cut", target="Knob")
add("solid.move", bodies=["Knob"], origin=["0 mm", "0 mm", "0 mm"], axis=[0, 0, 1], angle="-pos * pitch", name="Knob Position")
cur[0] = None

# ============ detent plate ====================================================================================
cur[0] = "plate"
sk("Plate", "0 mm"); circ("0 mm", "0 mm", "2 * pl_r"); circ("0 mm", "0 mm", "bush_d"); add("sketch.finish"); ext("Plate", "pl_t", body="Detent Plate")
for i, a in enumerate(["0 deg", "180 deg"]):
    add("solid.hole", position=pol("scr_r", a) + ["pl_t"], diameter="clear_d", depth="pl_t", type="simple", name=f"Panel Screw Hole {i+1}", targets=["Detent Plate"], direction=[0, 0, -1])
sk("Tick", "pl_t - tick_d")
add("sketch.line", closed=True, points=[["-tick_w / 2", "tick_r0"], ["tick_w / 2", "tick_r0"], ["tick_w / 2", "tick_r1"], ["-tick_w / 2", "tick_r1"]])
add("sketch.finish"); ext("Tick", "tick_d", op="cut", target="Detent Plate")
add("solid.pattern.circular", features=["Tick"], axis="Z", count="npos", name="Ticks")
sk("Post", "pl_t"); sector("r_a0", "r_a0 + post_w", "-90 deg - arm_ang - post_ang", "-90 deg - arm_ang"); add("sketch.finish")
ext("Post", "z_a1 - pl_t", target="Detent Plate")
sk("Flexure Arm", "z_a0"); sector("r_a0", "r_a1", "-90 deg - arm_ang - 1 deg", "-90 deg + 8 deg"); add("sketch.finish")
ext("Flexure Arm", "z_a1 - z_a0", target="Detent Plate")
sk("Nub", "z_a0")
add("sketch.line", closed=True, points=[["0 mm", "-(r_a0 - nub_h)"], ["nub_h + 0.3 mm", "-(r_a0 + 0.3 mm)"], ["-(nub_h + 0.3 mm)", "-(r_a0 + 0.3 mm)"]])
add("sketch.finish"); ext("Nub", "z_a1 - z_a0", target="Detent Plate")
cur[0] = None

PF = {"Knob": [0, -5, 22.1], "Detent Plate": [0, -17, 0]}
for body, pt in PF.items(): add("body.print_face", body=body, point=pt)
add("inspect.interference")
out = sys.argv[1] if len(sys.argv) > 1 else "build.json"
here = os.path.dirname(os.path.abspath(out))
json.dump({"commands": c}, open(out, "w"), indent=1)
x = [k for k in c if k["command"] not in ("inspect.interference", "body.print_face")]
x.append({"command": "solid.move", "params": {"bodies": ["Knob"], "translate": ["0 mm", "0 mm", "20 mm"], "name": "Explode Knob"}})
json.dump({"commands": x}, open(out.replace("build.json", "exploded-build.json"), "w"), indent=1)
os.makedirs(os.path.join(here, "subassemblies"), exist_ok=True)
for name, cmds in SUB.items():
    json.dump({"commands": PARAMS + cmds}, open(os.path.join(here, "subassemblies", f"{name}.build.json"), "w"), indent=1)
os.makedirs(os.path.join(here, "poses"), exist_ok=True)
base = [k for k in c if k["command"] not in ("body.print_face",)]
for nm, v in [("position-0", "0"), ("position-3", "3")]:
    json.dump({"commands": base + [{"command": "parameters.change", "params": {"name": "pos", "expression": v}}, {"command": "inspect.interference"}]},
              open(os.path.join(here, "poses", f"{nm}.build.json"), "w"), indent=1)
