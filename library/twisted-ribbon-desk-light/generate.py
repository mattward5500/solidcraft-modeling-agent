"""Writes build.json, exploded-build.json and the subassembly scripts for twisted-ribbon-desk-light. Edit this, not those.

A desk light whose arm is one ribbon: it rises from a weighted base, bends over and runs out as a head that twists
along its length. The ribbon is a loft through twelve elliptical sections of changing width and thickness, kept square
to a spine (a riser line, a 90 deg arc and a head line). The head's sections turn by `twist` in step, from 0 at the
head's start to `twist` at its tip. Under the head, a T-slot holds a 10 mm LED strip in its roof and a printed
translucent diffuser in its groove. The slot, the diffuser and the strip are sweeps of constant profiles along the head
line with the same twist rate, so the slot is a true helicoid: the diffuser leaves it by a screw motion out of the tip
(translate along the head, turn at the twist rate), and `dif_out` drives that motion. A 5 mm wire bore runs up the
riser and round the bend inside the ribbon, untwisted, into the slot's closed end.

  base      Base: printed block with the ribbon's socket, two counterbored M3 holes, a cable hole and an underside
            cable groove.
  ribbon    Back (the printed ribbon with its tenon, inserts' holes, wire bore and T-slot) and LED Strip (bought,
            drawn as its 10 x 3 mm envelope).
  diffuser  Diffuser: printed translucent T-section strip in the slot's groove.

World frame: Z up from the base's bottom face, the spine in the XZ plane (Y = 0). The riser stands at x = -55 mm, the
bend turns from +Z to +X, the head runs along +X. Section frames: u along +Y (the ribbon's width), v outward from the
bend (+Z on the head, -X on the riser): the lit face is -v, facing the desk under the head.
"""
import json, math, os, sys

c = []
SUB = {"base": [], "ribbon": [], "diffuser": []}
cur = [None]
PARAMS = []
def add(cmd, **p):
    k = {"command": cmd, "params": p}; c.append(k)
    if cur[0]: SUB[cur[0]].append(k)
def par(n, e, cm, **kw):
    k = {"command": "parameters.add", "params": dict(name=n, expression=e, comment=cm, **kw)}; c.append(k); PARAMS.append(k)

# ---- driving parameters ------------------------------------------------------------------------------------
par("twist", "45 deg", "Head twist, from the head's start to its tip, about the head line. Range 0 to 90 deg.", favorite=True)
par("dif_out", "0", "Diffuser screwed out of the slot along its helical path: 0 seated, 1 clear of the tip. Range 0 to 1.", unit="", favorite=True)
par("L_r", "170 mm", "Riser length, from the base's top to the start of the bend. Range 140 to 200 mm.", favorite=True)
par("R_b", "50 mm", "Bend radius of the spine. Range 40 to 70 mm.", favorite=True)
par("L_h", "150 mm", "Head length, from the end of the bend to the tip. Range 120 to 180 mm.", favorite=True)
par("w0", "40 mm", "Ribbon width at the foot. Range 36 to 44 mm.")
par("t0", "16 mm", "Ribbon thickness at the foot. Range 14 to 18 mm.")
par("w_m", "30 mm", "Ribbon width at the riser's waist (mid-height). Range 28 to 34 mm.", favorite=True)
par("t_m", "10 mm", "Ribbon thickness at the waist. Range 9 to 12 mm (the 5 mm wire bore needs 2 mm walls).")
par("w1", "32 mm", "Ribbon width at the top of the riser. Range 30 to 36 mm.")
par("t1", "11 mm", "Ribbon thickness at the top of the riser. Range 10 to 13 mm.")
par("w2", "32 mm", "Ribbon width at the head's start. Range 30 to 36 mm.")
par("t2", "13 mm", "Ribbon thickness at the head's start. Range 12.5 to 15 mm.")
par("w3", "26 mm", "Ribbon width at the tip. Range 25 to 30 mm (the slot's groove is 14 mm wide).", favorite=True)
par("t3", "12 mm", "Ribbon thickness at the tip. Range 12 to 14 mm.")
F = [
    ("base_l", "160 mm", "Fixed: base length along X."),
    ("base_w", "100 mm", "Fixed: base width along Y."),
    ("base_h", "16 mm", "Fixed: base height."),
    ("base_rc", "20 mm", "Fixed: base corner radius in plan."),
    ("x_r", "-55 mm", "Fixed: riser axis, 25 mm in from the base's back end."),
    ("ten_w", "24 mm", "Fixed: tenon width (Y), under the foot."),
    ("ten_t", "10 mm", "Fixed: tenon thickness (X)."),
    ("ten_d", "10 mm", "Fixed: tenon depth into the base."),
    ("sock_c", "0.2 mm", "Fixed: socket clearance per side round the tenon (fit-test-coupon range)."),
    ("ins_y", "7 mm", "Fixed: insert holes at y = +-ins_y in the tenon."),
    ("ins_hole", "4 mm", "Fixed: M3 x 5.7 heat-set insert hole (inventory)."),
    ("ins_depth", "8 mm", "Fixed: insert hole depth: the 5.7 mm insert, and room for an M3 x 10 tip, which reaches 7.2 mm into the tenon."),
    ("scr_clear", "3.4 mm", "Fixed: M3 clearance hole (modeling standards)."),
    ("cb_d", "6 mm", "Fixed: counterbore for the M3 head (5.5 mm, inventory) plus 0.25 a side."),
    ("cb_depth", "3.2 mm", "Fixed: counterbore depth for the 3 mm head."),
    ("bore_d", "5 mm", "Fixed: wire bore diameter (three 24 AWG leads or a 4 mm cable, assumed)."),
    ("cab_w", "5 mm", "Fixed: underside cable groove width and depth."),
    ("led_w", "10 mm", "Fixed: LED strip width with its sleeve removed (Adafruit 2541 product page: 10 mm)."),
    ("led_t", "3 mm", "Fixed: LED strip thickness envelope, PCB and LEDs (assumed: the product page gives 4 mm only with the sleeve)."),
    ("e_end", "4 mm", "Fixed: closed end of the slot, at the head's start."),
]
for n, e, cm in F: par(n, e, cm)
D = [
    ("z1", "base_h + L_r", "Derived: top of the riser, start of the bend."),
    ("x_h0", "x_r + R_b", "Derived: head start, x."),
    ("z_h", "z1 + R_b", "Derived: head line height."),
    ("x_tip", "x_h0 + L_h", "Derived: tip, x."),
]
for n, e, cm in D: par(n, e, cm)

def plane(o, xd, yd): return {"origin": o, "x_dir": xd, "y_dir": yd}
def ellipse(w, t, ang=None):
    if ang is None:
        add("sketch.ellipse", center=[f"0 * ({w})", f"0 * ({w})"], major=[f"({w}) / 2", f"0 * ({w})"], minor_radius=f"({t}) / 2")
    else:
        add("sketch.ellipse", center=[f"0 * ({w})", f"0 * ({w})"], major=[f"({w}) / 2 * cos({ang})", f"({w}) / 2 * sin({ang})"], minor_radius=f"({t}) / 2")
def rect(cx, cy, w, h):
    add("sketch.line", closed=True, points=[[f"{cx} - ({w}) / 2", f"{cy} - ({h}) / 2"], [f"{cx} + ({w}) / 2", f"{cy} - ({h}) / 2"],
                                            [f"{cx} + ({w}) / 2", f"{cy} + ({h}) / 2"], [f"{cx} - ({w}) / 2", f"{cy} + ({h}) / 2"]])
def rot(pts, ang):
    """Points (u, v) in mm, turned by the angle expression ang about the section's centre."""
    return [[f"({u} mm) * cos({ang}) - ({v} mm) * sin({ang})", f"({u} mm) * sin({ang}) + ({v} mm) * cos({ang})"] for u, v in pts]
XZ = plane([0, 0, 0], [1, 0, 0], [0, 0, 1])
SLOT = [(-5.5, -9), (5.5, -9), (5.5, -2.9), (7.0, -2.9), (7.0, -1.1), (5.4, -1.1), (5.4, 2.1), (-5.4, 2.1), (-5.4, -1.1), (-7.0, -1.1), (-7.0, -2.9), (-5.5, -2.9)]
DIFF = [(-5.3, -5.0), (5.3, -5.0), (5.3, -2.7), (6.8, -2.7), (6.8, -1.3), (-6.8, -1.3), (-6.8, -2.7), (-5.3, -2.7)]
LED = [(-5.0, -0.9), (5.0, -0.9), (5.0, 2.1), (-5.0, 2.1)]

# ============ ribbon ========================================================================================
cur[0] = "ribbon"
add("sketch.create", plane=XZ, name="Spine")
add("sketch.line", points=[["x_r", "base_h"], ["x_r", "z1"]])
add("sketch.arc.center_point", center=["x_r + R_b", "z1"], start=["x_r", "z1"], end=["x_r + R_b", "z1 + R_b"], clockwise=True)
add("sketch.line", points=[["x_r + R_b", "z1 + R_b"], ["x_tip", "z_h"]])
add("sketch.finish")
secs = []
def sec(name, origin, xd, yd, w, t, ang=None):
    add("sketch.create", plane=plane(origin, xd, yd), name=name); ellipse(w, t, ang); add("sketch.finish"); secs.append({"sketch": name})
RISER = ([0, 1, 0], [-1, 0, 0])            # u = +Y, v = -X (outward from the bend)
sec("Section Foot", ["x_r", "0 mm", "base_h"], *RISER, "w0", "t0")
sec("Section Waist", ["x_r", "0 mm", "base_h + L_r / 2"], *RISER, "w_m", "t_m")
sec("Section Riser Top", ["x_r", "0 mm", "z1"], *RISER, "w1", "t1")
for k, phi in ((1, 30), (2, 60)):
    f = k / 3; r = math.radians(phi)
    sec(f"Section Bend {phi}", [f"x_r + R_b - R_b * cos({phi} deg)", "0 mm", f"z1 + R_b * sin({phi} deg)"],
        [0, 1, 0], [round(-math.cos(r), 12), 0, round(math.sin(r), 12)], f"w1 + (w2 - w1) * {f:.12f}", f"t1 + (t2 - t1) * {f:.12f}")
HEAD = ([0, 1, 0], [0, 0, 1])              # u = +Y, v = +Z
sec("Section Head Start", ["x_h0", "0 mm", "z_h"], *HEAD, "w2", "t2", "0 * twist")
for k in range(1, 7):
    f = k / 6
    sec(f"Section Head {k}", [f"x_h0 + L_h * {f:.12f}", "0 mm", "z_h"], *HEAD,
        f"w2 + (w3 - w2) * {f:.12f}", f"t2 + (t3 - t2) * {f:.12f}", f"twist * {f:.12f}")
add("solid.loft", sections=secs, centerline={"sketch": "Spine", "curves": ["l1", "a1", "l2"]}, name="Ribbon Loft", body_name="Back")
add("sketch.create", plane="XY", offset="base_h - ten_d", name="Tenon")
rect("x_r", "0 mm", "ten_t", "ten_w")
add("sketch.finish")
add("solid.extrude", sketch="Tenon", distance="ten_d", operation="join", targets=["Back"], name="Tenon Join")
add("sketch.create", plane="XY", offset="base_h - ten_d", name="Insert Holes")
for s in (1, -1):
    add("sketch.circle.center", center=["x_r", f"{s} * ins_y"], diameter="ins_hole")
add("sketch.finish")
add("solid.extrude", sketch="Insert Holes", distance="ins_depth", operation="cut", targets=["Back"], name="Insert Hole Cut")
add("sketch.create", plane=XZ, name="Bore Path")
add("sketch.line", points=[["x_r", "base_h - ten_d"], ["x_r", "z1"]])
add("sketch.arc.center_point", center=["x_r + R_b", "z1"], start=["x_r", "z1"], end=["x_r + R_b", "z1 + R_b"], clockwise=True)
add("sketch.line", points=[["x_r + R_b", "z1 + R_b"], ["x_h0 + e_end + 2 mm", "z_h"]])
add("sketch.finish")
add("sketch.create", plane="XY", offset="base_h - ten_d", name="Bore Profile")
add("sketch.circle.center", center=["x_r", "0 mm"], diameter="bore_d")
add("sketch.finish")
add("solid.sweep", sketch="Bore Profile", path_sketch="Bore Path", path=["l1", "a1", "l2"], operation="cut", targets=["Back"], name="Wire Bore")
add("sketch.create", plane=XZ, name="Slot Path")
add("sketch.line", points=[["x_h0 + e_end", "z_h"], ["x_tip + 1 mm", "z_h"]])
add("sketch.finish")
add("sketch.create", plane=plane(["x_h0 + e_end", "0 mm", "z_h"], *HEAD), name="Slot Profile")
add("sketch.line", closed=True, points=rot(SLOT, "(twist / L_h) * e_end"))
add("sketch.finish")
add("solid.sweep", sketch="Slot Profile", path_sketch="Slot Path", path=["l1"], twist="(twist / L_h) * (L_h - e_end + 1 mm)", operation="cut", targets=["Back"], name="Diffuser Slot")
add("sketch.create", plane=XZ, name="Strip Path")
add("sketch.line", points=[["x_h0 + e_end", "z_h"], ["x_tip - 1 mm", "z_h"]])
add("sketch.finish")
add("sketch.create", plane=plane(["x_h0 + e_end", "0 mm", "z_h"], *HEAD), name="Strip Profile")
add("sketch.line", closed=True, points=rot(LED, "(twist / L_h) * e_end"))
add("sketch.finish")
add("solid.sweep", sketch="Strip Profile", path_sketch="Strip Path", path=["l1"], twist="(twist / L_h) * (L_h - e_end - 1 mm)", name="LED Strip", body_name="LED Strip")
cur[0] = None

# ============ diffuser =====================================================================================
cur[0] = "diffuser"
add("sketch.create", plane=XZ, name="Diffuser Path")
add("sketch.line", points=[["x_h0 + e_end + 0.3 mm", "z_h"], ["x_tip", "z_h"]])
add("sketch.finish")
add("sketch.create", plane=plane(["x_h0 + e_end + 0.3 mm", "0 mm", "z_h"], *HEAD), name="Diffuser Profile")
add("sketch.line", closed=True, points=rot(DIFF, "(twist / L_h) * (e_end + 0.3 mm)"))
add("sketch.finish")
add("solid.sweep", sketch="Diffuser Profile", path_sketch="Diffuser Path", path=["l1"], twist="(twist / L_h) * (L_h - e_end - 0.3 mm)", name="Diffuser Sweep", body_name="Diffuser")
add("solid.move", bodies=["Diffuser"], axis=[1, 0, 0], origin=["x_h0", "0 mm", "z_h"], angle="(twist / L_h) * dif_out * (L_h + 2 mm)",
    translate=["dif_out * (L_h + 2 mm)", "0 mm", "0 mm"], name="Diffuser Screw Path")
cur[0] = None

# ============ base ==========================================================================================
cur[0] = "base"
add("sketch.create", plane="XY", name="Base Outline")
rect("0 mm", "0 mm", "base_l", "base_w")
add("sketch.finish")
add("solid.extrude", sketch="Base Outline", distance="base_h", name="Base Block", body_name="Base")
add("solid.fillet", edges=[[80, 50, 8], [-80, 50, 8], [80, -50, 8], [-80, -50, 8]], radius="base_rc", body="Base", name="Base Corners")
add("sketch.create", plane="XY", offset="base_h", name="Socket")
rect("x_r", "0 mm", "ten_t + 2 * sock_c", "ten_w + 2 * sock_c")
add("sketch.finish")
add("solid.extrude", sketch="Socket", distance="-ten_d", operation="cut", targets=["Base"], name="Socket Cut")
add("sketch.create", plane="XY", name="Screw Holes")
for s in (1, -1):
    add("sketch.circle.center", center=["x_r", f"{s} * ins_y"], diameter="scr_clear")
add("sketch.finish")
add("solid.extrude", sketch="Screw Holes", distance="base_h", operation="cut", targets=["Base"], name="Screw Hole Cut")
add("sketch.create", plane="XY", name="Counterbores")
for s in (1, -1):
    add("sketch.circle.center", center=["x_r", f"{s} * ins_y"], diameter="cb_d")
add("sketch.finish")
add("solid.extrude", sketch="Counterbores", distance="cb_depth", operation="cut", targets=["Base"], name="Counterbore Cut")
add("sketch.create", plane="XY", name="Cable Hole")
add("sketch.circle.center", center=["x_r", "0 mm"], diameter="cab_w + 1 mm")
add("sketch.finish")
add("solid.extrude", sketch="Cable Hole", distance="base_h", operation="cut", targets=["Base"], name="Cable Hole Cut")
add("sketch.create", plane="XY", name="Cable Groove")
add("sketch.line", closed=True, points=[["x_r", "-cab_w / 2"], ["x_r", "cab_w / 2"], ["-base_l / 2 - 1 mm", "cab_w / 2"], ["-base_l / 2 - 1 mm", "-cab_w / 2"]])
add("sketch.finish")
add("solid.extrude", sketch="Cable Groove", distance="cab_w", operation="cut", targets=["Base"], name="Cable Groove Cut")
cur[0] = None

add("browser.visibility", visible=False, folder="sketches")
add("body.print_face", body="Base", point=[0, 0, 0])
add("body.print_face", body="Back", point=[-57, 10.5, 6])
add("body.print_face", body="Diffuser", point=[145, 2.83, 233.17])
add("inspect.interference")

out = sys.argv[1] if len(sys.argv) > 1 else "build.json"
here = os.path.dirname(os.path.abspath(out))
json.dump({"commands": c}, open(out, "w"), indent=1)
x = [k for k in c if k["command"] not in ("inspect.interference", "body.print_face")]
x.append({"command": "parameters.change", "params": {"name": "dif_out", "expression": "1"}})
x.append({"command": "solid.move", "params": {"bodies": ["Diffuser"], "translate": ["0 mm", "0 mm", "-40 mm"], "name": "Explode Diffuser"}})
x.append({"command": "solid.move", "params": {"bodies": ["LED Strip"], "translate": ["0 mm", "0 mm", "-20 mm"], "name": "Explode Strip"}})
x.append({"command": "solid.move", "params": {"bodies": ["Back", "LED Strip", "Diffuser"], "translate": ["0 mm", "0 mm", "40 mm"], "name": "Explode Ribbon"}})
json.dump({"commands": x}, open(os.path.join(here, "exploded-build.json"), "w"), indent=1)
os.makedirs(os.path.join(here, "subassemblies"), exist_ok=True)
vis = [{"command": "browser.visibility", "params": {"visible": False, "folder": "sketches"}}]
for name, cmds in SUB.items():
    json.dump({"commands": PARAMS + cmds + vis}, open(os.path.join(here, "subassemblies", f"{name}.build.json"), "w"), indent=1)
