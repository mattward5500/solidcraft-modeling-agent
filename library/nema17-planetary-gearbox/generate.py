"""Writes build.json, exploded-build.json and the subassembly scripts for nema17-planetary-gearbox. Edit this, not those.

A printed planetary gearbox that bolts to the face of a NEMA 17. The sun gear presses onto the motor's D shaft, three
planets ride on printed pins in the carrier, and the ring gear is cut into the housing, which is also the motor flange.
The carrier's output stub runs in a 608 seated in the output cover. The ring is held, the sun drives and the carrier is
the output, so the ratio is 1 + z_r / z_s.

  flange      Ring Housing: the floor that takes the motor's pilot and four M3 screws, and the 60 tooth ring above it.
  gear-train  Sun and three Planets.
  output      Carrier, three Planet Pins and the Output Cover with its 608 seat.

The gears are drawn from expressions, one tooth at a time, then patterned z times, so z_s (the sun's teeth) is a real
parameter. The ring has a fixed 60 teeth, so the planets take z_p = (z_r - z_s)/2 and only the sun, planets, pins and
carrier change with the ratio. z_s must be 18, 24 or 30: three planets need z_s + z_r divisible by 3 and z_r - z_s even.
The motor axis is X = Y = 0 and the motor's front face is Z = 0.
"""
import json, sys, os

c = []
SUB = {"flange": [], "gear-train": [], "output": []}
cur = [None]
PARAMS = []
def add(cmd, **p):
    k = {"command": cmd, "params": p}; c.append(k)
    if cur[0]: SUB[cur[0]].append(k)
def par(n, e, cm, **kw):
    k = {"command": "parameters.add", "params": dict(name=n, expression=e, comment=cm, **kw)}; c.append(k); PARAMS.append(k)

P = [
 ("z_s", "18", "Sun gear teeth: sets the ratio 1 + z_r/z_s (18 gives 4.33:1, 24 gives 3.5:1, 30 gives 3:1). Range 18 to 30, in steps of 6.", True, ""),
 ("bl", "0.1 mm", "Backlash: each gear's teeth are thinned by this at the pitch circle, and the ring's spaces widened by it. Range 0.05 to 0.2 mm.", True, None),
 ("planet_clear", "0.15 mm", "Radial gap between each planet's bore and its pin (a running fit). Range 0.1 to 0.3 mm.", True, None),
 ("pin_fit", "0 mm", "Radial gap round each planet pin in the carrier: 0 is a press fit. Range 0 to 0.1 mm.", False, None),
 ("shaft_clear", "0.05 mm", "Gap round the motor's D shaft in the sun (a press fit). Range 0 to 0.15 mm.", True, None),
 ("pilot_clear", "0.2 mm", "Radial gap round the motor's pilot boss in the housing's recess. Range 0.1 to 0.3 mm.", False, None),
 ("brg_clear", "0.1 mm", "Diametral clearance of the 608 seat over the outer ring, as bearing-pillow-block. Range 0.05 to 0.15 mm.", True, None),
 ("axle_clear", "0.05 mm", "Radial gap between the output stub and the 608's bore. Range 0 to 0.15 mm.", False, None),
 ("wall", "3 mm", "Housing wall outside the ring's root circle, at its thinnest. Range 3 to 6 mm.", False, None),
]
for n, e, cm, f, u in P: par(n, e, cm, favorite=f, **({"unit": u} if u is not None else {}))
for n, e, cm, u in [
 ("gm", "1 mm", "Gear module, all gears.", None), ("z_r", "60", "Ring gear teeth.", ""), ("alpha", "20 deg", "Pressure angle.", None),
 ("gf", "12 mm", "Gear face width.", None),
 ("motor_s", "42 mm", "NEMA 17 body (Adafruit 324: 42 mm square).", None), ("motor_hole_p", "31 mm", "Motor screw square (Adafruit 324; HT17-275 drawing 31 +-0.1 mm).", None),
 ("motor_len", "34 mm", "Motor body length (assumed, as motorized-display-turntable).", None),
 ("boss_d", "22 mm", "Motor pilot boss diameter (HT17-275 drawing: 22 mm).", None), ("boss_h", "2 mm", "Pilot boss height (HT17-275 drawing: 2 +-0.2 mm).", None),
 ("shaft_d", "5 mm", "Motor shaft diameter (Adafruit 324).", None), ("shaft_l", "24 mm", "Motor shaft length from its front face (Adafruit 324).", None),
 ("flat_d", "4.5 mm", "Across the shaft's flat (assumed: a 0.5 mm flat).", None),
 ("brg_od", "22 mm", "608 outer diameter (hardware/INVENTORY.md).", None), ("brg_id", "8 mm", "608 bore.", None), ("brg_w", "7 mm", "608 width.", None),
 ("brg_d1", "11.2 mm", "608 inner ring shoulder (hardware/INVENTORY.md).", None), ("shoulder_d", "16 mm", "Hole through the cover's shoulder, as bearing-pillow-block.", None),
 ("ins_hole", "4.0 mm", "M3 x 5.7 insert hole (hardware/INVENTORY.md).", None), ("ins_len", "5.7 mm", "M3 x 5.7 insert length.", None),
 ("clear_d", "3.4 mm", "M3 clearance, normal (ISO 273).", None), ("cb_d", "6 mm", "Counterbore for an M3 socket head (5.5 mm head, ISO 4762).", None),
 ("hb", "6 mm", "Housing floor thickness.", None), ("clamp", "2.5 mm", "Floor left under the motor screws' heads: an M3 x 6 then goes 3.5 mm into the motor.", None),
 ("pin_d", "5 mm", "Planet pin diameter.", None),
]: par(n, e, "Fixed constant: " + cm, **({"unit": u} if u is not None else {}))
D = [
 ("z_p", "(z_r - z_s)/2", "Planet teeth."),
 ("ratio", "1 + z_r/z_s", "Reduction, sun in, carrier out, ring held."),
 ("a_c", "gm*(z_s + z_p)/2", "Planet orbit radius: the sun-planet centre distance."),
 ("ph_s", "(1 - cos(z_p*pi*1 rad))/2*pi/z_s", "Sun phase: a tooth faces each planet when z_p is even, a gap when it's odd."),
 ("ph_p", "pi/z_p", "Planet phase: a gap faces the ring's tooth at +X."),
 ("ph_r", "pi/z_r", "Ring phase: a tooth at +X, so a space at half a pitch."),
 ("invA", "tan(alpha) - alpha/(1 rad)", "Involute function of the pressure angle."),
 ("rr_root", "gm*z_r/2 + 1.25*gm", "Ring root radius."), ("rr_tip", "gm*z_r/2 - gm", "Ring tip radius."),
 ("hw", "2*(rr_root + wall)", "Housing square size."),
 ("ins_o", "hw/2 - 5 mm", "Cover screws at the housing's corners, this far along X and Y."),
 ("z_g0", "hb + 0.5 mm", "Gear zone bottom: 0.5 mm over the floor."), ("z_g1", "z_g0 + gf", "Gear zone top."),
 ("z_cb", "z_g1 + 0.5 mm", "Carrier underside."), ("ct", "5 mm", "Carrier plate thickness."), ("z_ct", "z_cb + ct", "Carrier plate top."),
 ("z_ht", "z_ct + 0.5 mm", "Housing top, the cover's underside and the 608's bottom face: the spacer lifts the inner ring 0.5 mm off the plate."),
 ("cvt", "brg_w + 2 mm", "Cover thickness: the 608 and a 2 mm shoulder."), ("z_cv", "z_ht + cvt", "Cover top."),
 ("out_l", "12 mm", "Output stub length above the cover."), ("z_out", "z_cv + out_l", "Output stub top."),
 ("flat_o", "7.5 mm", "Across the output stub's flat."),
 ("rc", "rr_tip - 1.5 mm", "Carrier plate radius: 1.5 mm inside the ring's tips."),
 ("pin_in", "4 mm", "Planet pins' depth in the carrier."), ("z_pin0", "z_g0 + 0.5 mm", "Planet pins' bottom end."),
 ("fr", "shaft_d/2 + shaft_clear", "Sun bore radius."), ("ff", "flat_d - shaft_d/2 + shaft_clear", "Sun bore flat's distance from the axis."),
 ("orr", "brg_id/2 - axle_clear", "Output stub radius."), ("off", "flat_o - brg_id/2", "Output flat's distance from the axis."),
]
for n, e, cm in D: par(n, e, "Derived: " + cm, **({"unit": ""} if n in ("z_p", "ratio", "ph_s", "ph_p", "ph_r", "invA") else {}))

def sk(name, z=None, plane="XY"): add("sketch.create", plane=plane, name=name, **({"offset": z} if z else {}))
def box(x0, x1, y0, y1): add("sketch.rectangle.two_point", p0=[x0, y0], p1=[x1, y1])
def circ(cx, cy, d): add("sketch.circle.center", center=[cx, cy], diameter=d)
def ext(sketch, dist, body=None, op="join", target=None, **kw):
    if body: add("solid.extrude", sketch=sketch, distance=dist, name=sketch, body_name=body, **kw)
    else: add("solid.extrude", sketch=sketch, distance=dist, operation=op, targets=[target], name=sketch, **kw)
def hole(name, pos, d, depth, target, direction=None, **kw):
    add("solid.hole", position=pos, diameter=d, depth=depth, type="simple", name=name, targets=[target], **({"direction": direction} if direction else {}), **kw)
def dbore(name, cx, r, f, z0, h, target):
    sk(name, z0)
    add("sketch.arc.three_point", start=[f"{cx} + {f}", f"sqrt({r}^2 - {f}^2)"], end=[f"{cx} + {f}", f"-sqrt({r}^2 - {f}^2)"], through=[f"{cx} - {r}", "0 mm"])
    add("sketch.line", points=[[f"{cx} + {f}", f"-sqrt({r}^2 - {f}^2)"], [f"{cx} + {f}", f"sqrt({r}^2 - {f}^2)"]])
    add("sketch.finish"); ext(name, h, op="cut", target=target)

N = 6   # points up each flank
def tooth(name, z0, cx, z, ph, b, add_, ded, h, body=None, op="join", target=None):
    """One tooth (or, for the ring, one space) as a closed outline, then extruded and patterned z times about (cx, 0)."""
    rp, rb, ra, rf = f"(gm*{z}/2)", f"(gm*{z}/2*cos(alpha))", f"(gm*{z}/2 + {add_}*gm)", f"(gm*{z}/2 - {ded}*gm)"
    r0 = f"max({rb}, {rf})"
    psi = f"((pi*gm/2 - ({b}))/(2*{rp}))"
    half = lambda r: f"({psi} + invA - (tan(acos({rb}/({r}))) - acos({rb}/({r}))/(1 rad)))"
    rs = [f"({r0} + ({ra} - {r0})*{i}/{N})" for i in range(N + 1)]
    # below r0 the flank is radial, down to 0.5 mm inside the root circle; where the root is outside the base circle
    # (the ring's spaces) r0 is the root circle itself and that point is the flank's first
    low = [(f"({rf} - 0.5 mm)", f"(-{half(r0)})")] + ([(rf, f"(-{half(r0)})")] if z != "z_r" else [])
    fl = low + [(r, f"(-{half(r)})") for r in rs]
    tip = [(ra, f"((-1 + 2*{j}/4)*{half(ra)})") for j in range(1, 4)]
    left = [(r, f"(-{t})") for r, t in reversed(fl)]
    pts = [[f"{cx} + {r}*cos(({t} + {ph})*1 rad)", f"{r}*sin(({t} + {ph})*1 rad)"] for r, t in fl + tip + left]
    sk(name, z0); add("sketch.line", closed=True, points=pts); add("sketch.finish")
    ext(name, h, body=body, op=op, target=target)
    add("solid.pattern.circular", features=[name], axis={"origin": [cx, "0 mm", "0 mm"], "dir": [0, 0, 1]}, count=z, name=name + " Pattern")

MSCR = [(f"{a}motor_hole_p/2", f"{b}motor_hole_p/2") for a in ("-", "") for b in ("-", "")]
CSCR = [(f"{a}ins_o", f"{b}ins_o") for a in ("-", "") for b in ("-", "")]

# ============ flange ====================================================================================
cur[0] = "flange"
sk("Housing Block", "0 mm"); box("-hw/2", "hw/2", "-hw/2", "hw/2"); add("sketch.finish")
ext("Housing Block", "z_ht", body="Ring Housing")
hole("Pilot Recess", ["0 mm", "0 mm", "0 mm"], "boss_d + 2*pilot_clear", "boss_h + 0.2 mm", "Ring Housing", [0, 0, 1])
sk("Ring Bore", "hb"); circ("0 mm", "0 mm", "2*rr_tip"); add("sketch.finish")
ext("Ring Bore", "z_ht - hb", op="cut", target="Ring Housing")
tooth("Ring Space", "hb", "0 mm", "z_r", "ph_r", "-bl", "1.25", "1", "z_ht - hb", op="cut", target="Ring Housing")
hole("Shaft Hole", ["0 mm", "0 mm", "hb"], "8 mm", "hb", "Ring Housing")
for i, (x, y) in enumerate(MSCR):
    add("solid.hole", position=[x, y, "hb"], diameter="clear_d", depth="hb", type="counterbore", cb_diameter="cb_d", cb_depth="hb - clamp",
        name=f"Motor Screw Hole {i+1}", targets=["Ring Housing"])
for i, (x, y) in enumerate(CSCR): hole(f"Cover Insert Hole {i+1}", [x, y, "z_ht"], "ins_hole", "ins_len + 0.8 mm", "Ring Housing")

# ============ gear-train ================================================================================
cur[0] = "gear-train"
sk("Sun Root", "z_g0"); circ("0 mm", "0 mm", "2*(gm*z_s/2 - 1.25*gm)"); add("sketch.finish")
ext("Sun Root", "gf", body="Sun")
tooth("Sun Tooth", "z_g0", "0 mm", "z_s", "ph_s", "bl", "1", "1.25", "gf", target="Sun")
dbore("Sun Bore", "0 mm", "fr", "ff", "z_g0", "gf", "Sun")
sk("Planet Root", "z_g0"); circ("a_c", "0 mm", "2*(gm*z_p/2 - 1.25*gm)"); add("sketch.finish")
ext("Planet Root", "gf", body="Planet 1")
tooth("Planet Tooth", "z_g0", "a_c", "z_p", "ph_p", "bl", "1", "1.25", "gf", target="Planet 1")
hole("Planet Bore", ["a_c", "0 mm", "z_g1"], "pin_d + 2*planet_clear", "gf", "Planet 1")
add("solid.pattern.circular", bodies=["Planet 1"], axis={"origin": [0, 0, 0], "dir": [0, 0, 1]}, count=3, body_names=["Planet 2", "Planet 3"], name="Planets")

# ============ output ====================================================================================
cur[0] = "output"
sk("Carrier Plate", "z_cb"); circ("0 mm", "0 mm", "2*rc"); add("sketch.finish")
ext("Carrier Plate", "ct", body="Carrier")
sk("Inner Race Spacer", "z_ct"); circ("0 mm", "0 mm", "brg_d1 - 0.2 mm"); add("sketch.finish")
ext("Inner Race Spacer", "z_ht - z_ct", target="Carrier")
sk("Output Stub", "z_ht"); circ("0 mm", "0 mm", "2*orr"); add("sketch.finish")
ext("Output Stub", "z_out - z_ht", target="Carrier")
sk("Output Flat", "z_cv + 1 mm"); box("off", "orr + 1 mm", "-orr - 1 mm", "orr + 1 mm"); add("sketch.finish")
ext("Output Flat", "z_out - z_cv - 1 mm", op="cut", target="Carrier")
hole("Shaft Tip Pocket", ["0 mm", "0 mm", "z_cb"], "shaft_d + 1 mm", "z_ht - z_cb", "Carrier", [0, 0, 1])
for i in range(3):
    ang = f"{120*i} deg"
    hole(f"Pin Hole {i+1}", [f"a_c*cos({ang})", f"a_c*sin({ang})", "z_cb"], "pin_d + 2*pin_fit", "pin_in", "Carrier", [0, 0, 1])
    sk(f"Planet Pin {i+1}", "z_pin0"); circ(f"a_c*cos({ang})", f"a_c*sin({ang})", "pin_d"); add("sketch.finish")
    ext(f"Planet Pin {i+1}", "z_cb + pin_in - z_pin0", body=f"Planet Pin {i+1}")
sk("Cover Plate", "z_ht"); box("-hw/2", "hw/2", "-hw/2", "hw/2"); add("sketch.finish")
ext("Cover Plate", "cvt", body="Output Cover")
add("solid.hole", position=["0 mm", "0 mm", "z_ht"], direction=[0, 0, 1], diameter="shoulder_d", type="counterbore", cb_diameter="brg_od + brg_clear",
    cb_depth="brg_w", name="Bearing Seat", targets=["Output Cover"])
for i, (x, y) in enumerate(CSCR):
    add("solid.hole", position=[x, y, "z_cv"], diameter="clear_d", depth="cvt", type="counterbore", cb_diameter="cb_d", cb_depth="3.2 mm",
        name=f"Cover Screw Hole {i+1}", targets=["Output Cover"])
cur[0] = None

# print faces: numbers only, so each point is picked to stay on its face for every z_s. Planet points are 4.5 to 4.8 mm
# from the planet's axis at every orbit (19.5 to 22.5 mm), between the bore and the root; pin points are within 1.5 mm
# of each pin's axis at every orbit.
PF = {"Ring Housing": [0, -30, 0], "Sun": [0, 4.5, 6.5], "Planet 1": [21, 4.5, 6.5], "Planet 2": [-14.397, 15.937, 6.5],
      "Planet 3": [-6.603, -20.437, 6.5], "Carrier": [0, 20, 19], "Planet Pin 1": [21, 0, 7], "Planet Pin 2": [-10.5, 18.187, 7],
      "Planet Pin 3": [-10.5, -18.187, 7], "Output Cover": [0, -30, 24.5]}
for body, pt in PF.items(): add("body.print_face", body=body, point=pt)
add("inspect.interference")
out = sys.argv[1] if len(sys.argv) > 1 else "build.json"
here = os.path.dirname(os.path.abspath(out))
json.dump({"commands": c}, open(out, "w"), indent=1)
x = [k for k in c if k["command"] not in ("inspect.interference", "body.print_face")]
def mv(bodies, t): x.append({"command": "solid.move", "params": {"bodies": bodies, "translate": t, "name": "Explode " + bodies[0]}})
mv(["Output Cover"], [0, 0, 75]); mv(["Carrier"], [0, 0, 50]); mv(["Planet Pin 1", "Planet Pin 2", "Planet Pin 3"], [0, 0, 35])
mv(["Planet 1", "Planet 2", "Planet 3"], [0, 0, 20]); mv(["Sun"], [0, 0, 10])
json.dump({"commands": x}, open(out.replace("build.json", "exploded-build.json"), "w"), indent=1)
os.makedirs(os.path.join(here, "subassemblies"), exist_ok=True)
for name, cmds in SUB.items():
    json.dump({"commands": PARAMS + cmds}, open(os.path.join(here, "subassemblies", f"{name}.build.json"), "w"), indent=1)
