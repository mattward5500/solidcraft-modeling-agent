"""Writes build.json, exploded-build.json and the subassembly scripts for spline-profile-bottle-with-cap.
Edit this, not those.

A printed bottle with a 28-400 neck finish and a printed screw cap. The body is revolved from a spline side profile
(shoulder, waist, base); the shoulder is a loft between the body's top circle and the neck, tangent to both, so it
blends without a crease; the neck carries a one-turn thread at the 28-400 finish's sizes. The cap's thread is the
bottle's groove less a flank clearance, half a pitch below the bottle's tooth over the top 0.6 turn,
so it sits mid-groove and holds the cap down.

  bottle  Bottle: body, shoulder, neck finish and thread, hollowed by the Contents body.
  cap     Cap: skirt, top and internal thread.
  (Contents is a reference body: the bottle's inside, brimful to the finish top. It measures the capacity.)

World frame: Z up, Z = 0 the top of the neck finish (where the cap seats), the bottle below. The neck, thread and cap
are all placed from Z = 0, so changing the capacity moves only the body's length and base: the finish stays fixed.
The capacity parameter sets the body's length through its linear relation to the inside volume: the body's inside
profile is a spline whose points sit at fixed shares of the inside height, so its volume is (inside area per mm) x
(inside height) exactly; the shoulder and neck inside are a fixed volume.
"""
import json, sys, os

c = []
SUB = {"bottle": [], "cap": []}
cur = [None]
PARAMS = []
def add(cmd, **p):
    k = {"command": cmd, "params": p}; c.append(k)
    if cur[0]: SUB[cur[0]].append(k)
def par(n, e, cm, **kw):
    k = {"command": "parameters.add", "params": dict(name=n, expression=e, comment=cm, **kw)}; c.append(k); PARAMS.append(k)

par("cap_ml", "500", "Brimful capacity in millilitres (to the finish top); sets the body's length. Range 250 to 750.", unit="", favorite=True)
par("c_f", "0.3 mm", "Cap thread flank clearance, square to the flanks; changes the cap only. Range 0.2 to 0.4 mm.", favorite=True)
F = [
 ("fin_T", "27.38 mm", "Fixed: 28-400 bottle finish thread outside diameter T (Cary 67BH28 sheet, 1.078 in)."),
 ("fin_E", "24.99 mm", "Fixed: 28-400 bottle finish neck diameter E, the thread root (0.984 in)."),
 ("fin_I", "21.69 mm", "Fixed: 28-400 finish bore I, the sheet's minimum (0.854 in)."),
 ("fin_S", "1.17 mm", "Fixed: 28-400 finish top to the top of the thread S (0.046 in)."),
 ("fin_H", "11.33 mm", "Fixed: 28-400 finish height H, top to the shoulder (0.446 in)."),
 ("pitch", "4.233 mm", "Fixed: thread pitch, 6 threads per inch."),
 ("cap_T", "27.81 mm", "Fixed: cap thread root diameter T (Cary 67BH28 cap, 1.095 in)."),
 ("cap_E", "25.65 mm", "Fixed: cap thread crest diameter E (1.010 in)."),
 ("cap_od", "30.61 mm", "Fixed: cap outside diameter (1.205 in)."),
 ("cap_h", "11.3 mm", "Fixed: cap overall height (0.445 in)."),
 ("cap_ih", "9.91 mm", "Fixed: cap inside depth H (0.390 in)."),
 ("flank", "30 deg", "Fixed: thread flank angle from the plane square to the axis (simplified symmetric tooth)."),
 ("crest_w", "0.6 mm", "Fixed: axial width of the bottle tooth's crest flat."),
 ("root_ovl", "0.2 mm", "Fixed: how far each tooth's root reaches into its wall, so the join overlaps."),
 ("R_body", "35 mm", "Fixed: body radius at the shoulder."),
 ("R_waist", "31 mm", "Fixed: body radius at the waist, half way down."),
 ("R_base", "34 mm", "Fixed: body radius at the base."),
 ("sh_h", "28 mm", "Fixed: shoulder height, neck to body."),
 ("wall", "1.6 mm", "Fixed: nominal side wall, four 0.4 mm perimeters."),
 ("base_t", "2 mm", "Fixed: base thickness."),
 ("k_body", "2967.253602 mm^2", "Fixed: inside volume per mm of inside height, from the reviewed build (README: Capacity)."),
 ("v_top", "53262.6054 mm^3", "Fixed: inside volume of the shoulder and neck, from the reviewed build (README: Capacity)."),
]
for n, e, cm in F: par(n, e, cm)
Dv = [
 ("r_crest", "fin_T / 2", "Derived: bottle thread crest radius."),
 ("r_root", "fin_E / 2", "Derived: bottle thread root radius, the neck's outside."),
 ("r_bore", "fin_I / 2", "Derived: neck bore radius."),
 ("t_d", "r_crest - r_root", "Derived: bottle tooth depth."),
 ("root_w", "crest_w + 2 * (t_d + root_ovl) * tan(flank)", "Derived: bottle tooth's axial width at its overlapped root."),
 ("z_t0", "-fin_S - root_w / 2 - pitch", "Derived: centre of the bottle tooth section where its one-turn helix starts; it ends with the tooth's top at -fin_S."),
 ("cap_tip", "cap_E / 2", "Derived: cap tooth tip radius."),
 ("cap_rt", "cap_T / 2", "Derived: cap bore, the cap thread's root."),
 ("cap_tip_hw", "pitch / 2 - crest_w / 2 - (r_crest - cap_tip) * tan(flank) - c_f / cos(flank)", "Derived: half the cap tooth's axial width at its tip: the bottle groove at the tip radius less the flank clearance."),
 ("cap_root_hw", "cap_tip_hw + (cap_rt + root_ovl - cap_tip) * tan(flank)", "Derived: half the cap tooth's width at its overlapped root."),
 ("z_sh", "-fin_H", "Derived: where the neck meets the shoulder."),
 ("z_b1", "-fin_H - sh_h", "Derived: the body's top, where the shoulder meets it."),
 ("in_h", "(cap_ml * 1000 mm^3 - v_top) / k_body", "Derived: inside height of the body for the capacity."),
 ("body_h", "in_h + base_t", "Derived: body length, shoulder to base."),
 ("z_b2", "z_b1 - body_h", "Derived: the base."),
]
for n, e, cm in Dv: par(n, e, cm)

def sk(name, plane, off=None): add("sketch.create", plane=plane, name=name, **({"offset": off} if off is not None else {}))
def fin(): add("sketch.finish")
def circ(cx, cy, r): add("sketch.circle.center", center=[cx, cy], diameter=f"2 * ({r})")
def section(name, pts):
    sk(name, "YZ"); add("sketch.line", points=[[x, y] for x, y in pts], closed=True); fin()
Z0 = "0 * R_body"

# ============ bottle ========================================================================================
cur[0] = "bottle"
# body: spline side from the shoulder through the waist to the base, revolved about Z (sketch x = radius, y = height)
sk("Body Section", "YZ")
add("sketch.line", points=[[Z0, "z_b1"], ["R_body", "z_b1"]])
add("sketch.spline.fit_point", points=[["R_body", "z_b1"], ["R_waist", "z_b1 - body_h / 2"], ["R_base", "z_b2"]])
add("sketch.line", points=[["R_base", "z_b2"], [Z0, "z_b2"]])
add("sketch.line", points=[[Z0, "z_b2"], [Z0, "z_b1"]]); fin()
add("solid.revolve", sketch="Body Section", axis="Z", angle="360 deg", name="Body", body_name="Bottle")
# shoulder: loft from the body's top circle to the neck's base circle, tangent to both
sk("Shoulder Base", "XY", "z_b1"); circ(Z0, Z0, "R_body"); fin()
sk("Shoulder Top", "XY", "z_sh"); circ(Z0, Z0, "r_root"); fin()
add("solid.loft", sections=[{"sketch": "Shoulder Base"}, {"sketch": "Shoulder Top"}], continuity=["g1", "g1"], operation="join",
    targets=["Bottle"], name="Shoulder")
sk("Neck", "XY", "z_sh"); circ(Z0, Z0, "r_root"); fin()
add("solid.extrude", sketch="Neck", distance="fin_H", operation="join", targets=["Bottle"], name="Neck")
section("Bottle Tooth", [("r_root - root_ovl", "z_t0 - root_w / 2"), ("r_crest", "z_t0 - crest_w / 2"),
                         ("r_crest", "z_t0 + crest_w / 2"), ("r_root - root_ovl", "z_t0 + root_w / 2")])
add("solid.coil", sketch="Bottle Tooth", axis="Z", pitch="pitch", revolutions="1", operation="join", targets=["Bottle"], name="Bottle Thread")
# inside: the same spline at the wall's offset, over the inside height; shoulder loft to the bore; the bore
sk("Inside Section", "YZ")
add("sketch.line", points=[[Z0, "z_b1"], ["R_body - wall", "z_b1"]])
add("sketch.spline.fit_point", points=[["R_body - wall", "z_b1"], ["R_waist - wall", "z_b1 - in_h / 2"], ["R_base - wall", "z_b1 - in_h"]])
add("sketch.line", points=[["R_base - wall", "z_b1 - in_h"], [Z0, "z_b1 - in_h"]])
add("sketch.line", points=[[Z0, "z_b1 - in_h"], [Z0, "z_b1"]]); fin()
add("solid.revolve", sketch="Inside Section", axis="Z", angle="360 deg", name="Inside Body", body_name="Contents")
sk("Inside Shoulder Base", "XY", "z_b1"); circ(Z0, Z0, "R_body - wall"); fin()
sk("Inside Shoulder Top", "XY", "z_sh"); circ(Z0, Z0, "r_bore"); fin()
add("solid.loft", sections=[{"sketch": "Inside Shoulder Base"}, {"sketch": "Inside Shoulder Top"}], continuity=["g1", "g1"],
    operation="join", targets=["Contents"], name="Inside Shoulder")
sk("Bore", "XY", "z_sh"); circ(Z0, Z0, "r_bore"); fin()
add("solid.extrude", sketch="Bore", distance="fin_H", operation="join", targets=["Contents"], name="Bore")
add("solid.combine", target="Bottle", tools=["Contents"], operation="cut", keep_tools=True, name="Hollow")
cur[0] = None

# ============ cap ===========================================================================================
cur[0] = "cap"
section("Cap Section", [(Z0, "0 mm + 0 * cap_h"), ("cap_rt", "0 mm + 0 * cap_h"), ("cap_rt", "-cap_ih"), ("cap_od / 2", "-cap_ih"),
                        ("cap_od / 2", "cap_h - cap_ih"), (Z0, "cap_h - cap_ih")])
add("solid.revolve", sketch="Cap Section", axis="Z", angle="360 deg", name="Cap Body", body_name="Cap")
# Cap tooth: half a pitch below the bottle tooth, over the top 0.6 turn of the bottle's helix: the section sits at
# azimuth 234 deg (the bottle's starts at 90 deg, on +Y) and 0.4 pitch higher less half a pitch
from math import cos, sin, radians
az = radians(234)
add("sketch.create", plane={"origin": [0, 0, 0], "x_dir": [round(cos(az), 12), round(sin(az), 12), 0], "y_dir": [0, 0, 1]}, name="Cap Tooth")
zc = "z_t0 - 0.1 * pitch"
add("sketch.line", closed=True, points=[["cap_tip", f"{zc} - cap_tip_hw"], ["cap_rt + root_ovl", f"{zc} - cap_root_hw"],
                                        ["cap_rt + root_ovl", f"{zc} + cap_root_hw"], ["cap_tip", f"{zc} + cap_tip_hw"]])
fin()
add("solid.coil", sketch="Cap Tooth", axis="Z", pitch="pitch", revolutions="0.6", operation="join", targets=["Cap"], name="Cap Thread")
cur[0] = None

add("browser.visibility", visible=False, items=["Contents"])
add("body.print_face", body="Bottle", point=[0, 0, -191.886])
add("body.print_face", body="Cap", point=[0, 0, 1.39])
add("inspect.interference")
out = sys.argv[1] if len(sys.argv) > 1 else "build.json"
here = os.path.dirname(os.path.abspath(out))
json.dump({"commands": c}, open(out, "w"), indent=1)
x = [k for k in c if k["command"] not in ("inspect.interference", "body.print_face")]
x.append({"command": "solid.move", "params": {"bodies": ["Cap"], "translate": ["0 mm", "0 mm", "35 mm"], "name": "Explode Cap"}})
x.append({"command": "browser.visibility", "params": {"visible": False, "items": ["Contents"]}})
json.dump({"commands": x}, open(out.replace("build.json", "exploded-build.json"), "w"), indent=1)
os.makedirs(os.path.join(here, "subassemblies"), exist_ok=True)
for name, cmds in SUB.items():
    json.dump({"commands": PARAMS + cmds}, open(os.path.join(here, "subassemblies", f"{name}.build.json"), "w"), indent=1)
