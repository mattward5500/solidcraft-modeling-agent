"""Writes build.json, exploded-build.json and the subassembly scripts for worm-drive-turntable. Edit this, not those.

A lazy-Susan turntable driven by a worm. The platter rides on three 623 rollers at its rim; a helical worm wheel hangs
from it on three screws, with a 608 in its hub on a stub axle for radial location only. The worm lies along Y with its
own 8 mm stubs in two 608s, each held in a split block (a lower half on the base, a cap on two screws); a coupler joins
it to a NEMA 17 on the base's bracket. At a lead angle of about 4.3 degrees the worm should not be back-driven by the
platter (self-locking is untested).

  base     Base: floor, centre column and stub axle, three roller posts, the worm blocks' lower halves, the motor bracket.
  worm     Worm, two Block Caps and the Coupler.
  platter  Wheel (helical teeth, bearing pocket, hub riser with a spigot) and Platter.

The worm (module 1.5, 20 mm pitch diameter, single start) is a trapezoid thread coiled round its core; the wheel's teeth
are one involute tooth outline patterned in the sketch and swept up the axis with the worm's lead angle as a twist, so
z_w (the wheel's teeth) is a real parameter. The centre distance a = (20 mm + 1.5 mm x z_w)/2 follows it, and the worm,
its blocks, the coupler and the motor bracket move with it, while the platter, the rollers and the heights stay. The
turntable axis is X = Y = 0, the floor's underside is Z = 0, and the worm's axis is at Z 27.
"""
import json, sys, os

c = []
SUB = {"base": [], "worm": [], "platter": []}
cur = [None]
PARAMS = []
def add(cmd, **p):
    k = {"command": cmd, "params": p}; c.append(k)
    if cur[0]: SUB[cur[0]].append(k)
    return len(c) - 1
def par(n, e, cm, **kw):
    k = {"command": "parameters.add", "params": dict(name=n, expression=e, comment=cm, **kw)}; c.append(k); PARAMS.append(k)

P = [
 ("z_w", "40", "Wheel teeth: sets the ratio z_w:1 and, with it, the centre distance. Range 30 to 50.", True, ""),
 ("platter_d", "200 mm", "Platter diameter: it must reach past the rollers. Range 170 to 260 mm.", True, None),
 ("bl", "0.1 mm", "Backlash: the worm's thread and the wheel's teeth are each thinned by this at the pitch line. Range 0.05 to 0.2 mm.", True, None),
 ("brg_clear", "0.1 mm", "Diametral clearance of every 608 seat over the outer ring, as bearing-pillow-block. Range 0.05 to 0.15 mm.", True, None),
 ("axle_clear", "0.05 mm", "Radial gap between the worm's stubs and the stub axle and their 608s' bores. Range 0 to 0.15 mm.", False, None),
 ("shaft_clear", "0.05 mm", "Radial gap round each shaft in the coupler's D bores (a press fit). Range 0 to 0.15 mm.", True, None),
 ("spig_clear", "0.15 mm", "Radial gap round the wheel's spigot in the platter. Range 0.1 to 0.3 mm.", False, None),
]
for n, e, cm, f, u in P: par(n, e, cm, favorite=f, **({"unit": u} if u is not None else {}))
for n, e, cm, u in [
 ("gm", "1.5 mm", "Module: the worm's axial module and the wheel's transverse module.", None), ("r1", "10 mm", "Worm pitch radius.", None),
 ("alpha", "20 deg", "Pressure angle.", None), ("b", "10 mm", "Wheel face width.", None), ("revs", "6", "Worm thread turns.", ""),
 ("z_m", "27 mm", "Worm axis and wheel mid-plane height: the motor body clears the floor by 2 mm.", None),
 ("floor_t", "4 mm", "Floor thickness.", None), ("z_pl", "50 mm", "Platter underside: over the motor and the worm's caps.", None),
 ("platter_t", "6 mm", "Platter thickness.", None), ("R_r", "69.5 mm", "Rollers' radius from the axis, to their middle.", None),
 ("z_ro", "45 mm", "Rollers' axis height: their tops meet the platter.", None),
 ("motor_s", "42 mm", "NEMA 17 body (Adafruit 324: 42 mm square).", None), ("motor_hole_p", "31 mm", "Motor screw square (Adafruit 324).", None),
 ("motor_len", "34 mm", "Motor body length (assumed, as motorized-display-turntable).", None), ("boss_d", "22 mm", "Pilot boss (HT17-275 drawing).", None),
 ("shaft_d", "5 mm", "Motor shaft (Adafruit 324).", None), ("shaft_l", "24 mm", "Motor shaft length (Adafruit 324).", None), ("flat_d", "4.5 mm", "Across the motor shaft's flat (assumed).", None),
 ("brg_od", "22 mm", "608 outer diameter (hardware/INVENTORY.md).", None), ("brg_id", "8 mm", "608 bore.", None), ("brg_w", "7 mm", "608 width.", None),
 ("brg_d1", "11.2 mm", "608 inner ring shoulder.", None), ("shoulder_d", "16 mm", "Hole through each worm block's shoulder, as bearing-pillow-block.", None),
 ("rol_od", "10 mm", "623 outer diameter (hardware/INVENTORY.md).", None), ("rol_w", "4 mm", "623 width.", None),
 ("ins_hole", "4.0 mm", "M3 x 5.7 insert hole (hardware/INVENTORY.md).", None), ("ins_len", "5.7 mm", "M3 x 5.7 insert length.", None),
 ("clear_d", "3.4 mm", "M3 clearance (ISO 273).", None),
 ("hub_d", "36 mm", "Wheel hub riser diameter.", None), ("spig_d", "20 mm", "Spigot diameter.", None), ("col_d", "30 mm", "Centre column diameter.", None),
 ("coup_d", "16 mm", "Coupler diameter.", None), ("rboss_d", "5 mm", "Roller boss, under the 623's inner ring.", None),
 ("blk_hw", "18 mm", "Worm blocks' half width along X.", None), ("blk_t", "9 mm", "Worm blocks' thickness along Y: a 608 and a 2 mm shoulder.", None),
 ("cap_h", "15 mm", "Block caps' height over the worm's axis.", None), ("cb_d", "6 mm", "Counterbore for an M3 socket head (ISO 4762).", None),
]: par(n, e, "Fixed constant: " + cm, **({"unit": u} if u is not None else {}))
D = [
 ("p_ax", "pi*gm", "Worm axial pitch and lead (single start)."), ("gamma", "atan(gm/(2*r1))", "Worm lead angle."),
 ("rf1", "r1 - 1.25*gm", "Worm root radius."), ("ra1", "r1 + gm", "Worm tip radius."),
 ("s0", "(pi*gm/2 - bl)/2", "Half the thread's thickness at the pitch line."), ("tn", "tan(alpha)", "Flank slope."),
 ("r2", "gm*z_w/2", "Wheel pitch radius."), ("ra2", "r2 + gm", "Wheel tip radius."), ("a", "r1 + r2", "Centre distance: the worm's axis X."),
 ("tw", "b*tan(gamma)/r2*1 rad", "Wheel teeth's twist over the face width: the worm's lead angle at the pitch circle."),
 ("invA", "tan(alpha) - alpha/(1 rad)", "Involute function of the pressure angle."),
 ("z_g0", "z_m - b/2", "Wheel underside."), ("z_g1", "z_m + b/2", "Wheel top."),
 ("y_blk", "sqrt(ra2^2 - (a - 18 mm)^2) + 1.5 mm", "Worm blocks' inner faces: 1.5 mm clear of the wheel's tips."),
 ("y_c", "y_blk + brg_w", "Worm's centre in its own frame (its -Y end at 0)."),
 ("y_se", "y_blk + 21 mm", "Worm's +Y stub end."), ("y_mf", "y_se + 25 mm", "Motor face: the motor shaft's tip 1 mm short of the worm's stub."),
 ("ax", "brg_id/2 - axle_clear", "Worm stub and stub axle radius."),
 ("x0", "-(R_r + 15.5 mm)", "Floor's -X and -Y edge."), ("x1", "max(R_r + 15.5 mm, a + 30 mm)", "Floor's +X edge."),
 ("y1", "max(R_r + 15.5 mm, y_mf + motor_len + 5 mm)", "Floor's +Y edge."),
 ("cr", "shaft_d/2 + shaft_clear", "Coupler's motor bore radius."), ("cf", "flat_d - shaft_d/2 + shaft_clear", "Coupler motor bore's flat."),
 ("wr", "brg_id/2 + shaft_clear", "Coupler's worm bore radius."), ("wf", "3.5 mm + shaft_clear", "Coupler worm bore's flat."),
]
for n, e, cm in D: par(n, e, "Derived: " + cm, **({"unit": ""} if n in ("tn", "invA") else {}))

def sk(name, z=None, plane="XY"): return add("sketch.create", plane=plane, name=name, **({"offset": z} if z else {}))
def box(x0, x1, y0, y1): add("sketch.rectangle.two_point", p0=[x0, y0], p1=[x1, y1])
def circ(cx, cy, d): add("sketch.circle.center", center=[cx, cy], diameter=d)
def ext(sketch, dist, body=None, op="join", target=None, **kw):
    if body: add("solid.extrude", sketch=sketch, distance=dist, name=sketch, body_name=body, **kw)
    else: add("solid.extrude", sketch=sketch, distance=dist, operation=op, targets=[target] if isinstance(target, str) else target, name=sketch, **kw)
def hole(name, pos, d, depth, target, direction=None, **kw):
    add("solid.hole", position=pos, diameter=d, depth=depth, type="simple", name=name, targets=[target], **({"direction": direction} if direction else {}), **kw)
def dpro(cx, cy, r, f):
    """D profile in the current sketch, flat on +first axis"""
    add("sketch.arc.three_point", start=[f"{cx} + {f}", f"{cy} + sqrt({r}^2 - {f}^2)"], end=[f"{cx} + {f}", f"{cy} - sqrt({r}^2 - {f}^2)"], through=[f"{cx} - {r}", cy])
    add("sketch.line", points=[[f"{cx} + {f}", f"{cy} - sqrt({r}^2 - {f}^2)"], [f"{cx} + {f}", f"{cy} + sqrt({r}^2 - {f}^2)"]])

# XZ sketches: sketch (u, v) = (X, -Z), offset = Y, extrude along +Y
def xz(name, y): return sk(name, y, plane="XZ")

# ============ platter: wheel and platter at the turntable axis ======================================
cur[0] = "platter"
N = 6
z, ph = "z_w", "(pi/z_w - tw/(2 rad))"   # a space faces the worm (+X) at the mid-plane
rp, rb, ra, rf = f"(gm*{z}/2)", f"(gm*{z}/2*cos(alpha))", f"(gm*{z}/2 + gm)", f"(gm*{z}/2 - 1.25*gm)"
r0 = f"max({rb}, {rf})"; psi = f"((pi*gm/2 - bl)/(2*{rp}))"
half = lambda r: f"({psi} + invA - (tan(acos({rb}/({r}))) - acos({rb}/({r}))/(1 rad)))"
rs = [f"({r0} + ({ra} - {r0})*{i}/{N})" for i in range(N + 1)]
# from the root circle straight to the first flank point up (r0 is skipped: where the root lies outside the base
# circle it is the root itself, and a zero-length line would stop the sketch)
fl = [(rf, f"(-{half(r0)})")] + [(r, f"(-{half(r)})") for r in rs[1:]]
tip = [(ra, f"((-1 + 2*{j}/4)*{half(ra)})") for j in range(1, 4)]
left = [(r, f"(-{t})") for r, t in reversed(fl)]
PT = lambda r, t: [f"{r}*cos(({t} + {ph})*1 rad)", f"{r}*sin(({t} + {ph})*1 rad)"]
pts = [PT(r, t) for r, t in fl + tip + left]
sk("Wheel Outline", "z_g0")
add("sketch.line", points=pts)
add("sketch.arc.center_point", center=["0 mm", "0 mm"], start=PT(rf, half(r0)), end=PT(rf, f"(2*pi/{z} - {half(r0)})"))
nl = len(pts) - 1
add("sketch.pattern.circular", entities=[f"l{i}" for i in range(1, nl + 1)] + ["a1"], center=[0, 0], count="z_w")
add("sketch.constraint.fix", entity=f"p{nl + 1 + 3}", fixed=True)
add("sketch.finish")
xz("Wheel Axis", "0 mm"); add("sketch.line", points=[["0 mm", "-z_g0"], ["0 mm", "-z_g1"]])
add("sketch.constraint.fix", entity="l1.start", fixed=True); add("sketch.constraint.fix", entity="l1.end", fixed=True); add("sketch.finish")
add("solid.sweep", sketch="Wheel Outline", path_sketch="Wheel Axis", path=["l1"], twist="tw", body_name="Wheel", name="Wheel Teeth")
hole("Bearing Pocket", ["0 mm", "0 mm", "z_g0"], "brg_od + brg_clear", "brg_w", "Wheel", [0, 0, 1])
sk("Hub Riser", "z_g1"); circ("0 mm", "0 mm", "hub_d"); add("sketch.finish"); ext("Hub Riser", "z_pl - z_g1", target="Wheel")
sk("Spigot", "z_pl"); circ("0 mm", "0 mm", "spig_d"); add("sketch.finish"); ext("Spigot", "2.5 mm", target="Wheel")
for i, t in enumerate((0, 120, 240)): hole(f"Hub Insert Hole {i+1}", [f"15 mm*cos({t} deg)", f"15 mm*sin({t} deg)", "z_pl"], "ins_hole", "ins_len + 0.8 mm", "Wheel")
add("body.print_face", body="Wheel", point=[14, 0, 22])
sk("Platter Disc", "z_pl"); circ("0 mm", "0 mm", "platter_d"); add("sketch.finish"); ext("Platter Disc", "platter_t", body="Platter")
hole("Spigot Pocket", ["0 mm", "0 mm", "z_pl"], "spig_d + 2*spig_clear", "3 mm", "Platter", [0, 0, 1])
for i, t in enumerate((0, 120, 240)):
    add("solid.hole", position=[f"15 mm*cos({t} deg)", f"15 mm*sin({t} deg)", "z_pl + platter_t"], diameter="clear_d", depth="platter_t", type="counterbore",
        cb_diameter="cb_d", cb_depth="3.2 mm", name=f"Platter Screw Hole {i+1}", targets=["Platter"])
add("body.print_face", body="Platter", point=[40, 0, 50])

# ============ worm: worm, caps and coupler, built at the origin then moved ===========================
cur[0] = "worm"
# worm along +Y from Y 0 (its -Y stub end), axis X = Z = 0
def wcyl(name, y0, d, l, body=None, op="join"):
    xz(name, y0); circ("0 mm", "0 mm", d); add("sketch.finish"); ext(name, l, body=body, op=op, target=None if body else "Worm")
wcyl("Worm Stub 1", "0 mm", "2*ax", "brg_w", body="Worm")
wcyl("Worm Spacer 1", "brg_w", "brg_d1 - 0.2 mm", "0.5 mm")
wcyl("Worm Core", "brg_w + 0.5 mm", "2*rf1", "2*y_blk - 1 mm")
wcyl("Worm Spacer 2", "2*y_blk + brg_w - 0.5 mm", "brg_d1 - 0.2 mm", "0.5 mm")
wcyl("Worm Stub 2", "2*y_blk + brg_w", "2*ax", "y_se - y_blk")
xz("Worm Flat", "2*y_blk + 17 mm"); box("3.5 mm", "ax + 1 mm", "-ax - 1 mm", "ax + 1 mm"); add("sketch.finish")
ext("Worm Flat", "y_se - y_blk - 10 mm", op="cut", target="Worm")
# thread section in the plane Z = 0 on the -X side, centred 3 pitches before the worm's middle; coiled 6 turns about +Y
w = lambda r: f"(s0 - ({r} - r1)*tn)"
yt = "(y_c - 3*p_ax)"
sk("Thread Section", "0 mm")
add("sketch.line", closed=True, points=[["-rf1", f"{yt} - {w('rf1')}"], ["-ra1", f"{yt} - {w('ra1')}"], ["-ra1", f"{yt} + {w('ra1')}"], ["-rf1", f"{yt} + {w('rf1')}"]])
add("sketch.finish")
add("solid.coil", sketch="Thread Section", axis=[0, 1, 0], base=["0 mm", yt, "0 mm"], pitch="p_ax", revolutions="revs", operation="join", targets=["Worm"], name="Worm Thread")
add("body.print_face", body="Worm", point=[0, 0, 0])
add("solid.move", bodies=["Worm"], translate=["a", "-y_c", "z_m"], name="Worm to its axis")
# caps: built with the axis at the origin, the +Y cap on Y 0 to 9, the -Y cap mirrored
for name, y0 in (("Block Cap 1", "0 mm"), ("Block Cap 2", "-blk_t")):
    sk(name, "0 mm"); box("-blk_hw", "blk_hw", y0, f"{y0} + blk_t"); add("sketch.finish"); ext(name, "cap_h", body=name)
    for i, s in enumerate((-1, 1)):
        add("solid.hole", position=[f"{14.5*s} mm", f"{y0} + blk_t/2", "cap_h"], diameter="clear_d", depth="cap_h", type="counterbore",
            cb_diameter="cb_d", cb_depth="4 mm", name=f"{name} Screw Hole {i+1}", targets=[name])
    add("body.print_face", body=name, point=[0, 1 if y0 == "0 mm" else -1, 15])
add("solid.move", bodies=["Block Cap 1"], translate=["a", "y_blk", "z_m"], name="Cap 1 to its block")
add("solid.move", bodies=["Block Cap 2"], translate=["a", "-y_blk", "z_m"], name="Cap 2 to its block")
# coupler along +Y from Y 0
xz("Coupler Body", "0 mm"); circ("0 mm", "0 mm", "coup_d"); add("sketch.finish"); ext("Coupler Body", "33 mm", body="Coupler")
xz("Coupler Worm Bore", "0 mm"); dpro("0 mm", "0 mm", "wr", "wf"); add("sketch.finish"); ext("Coupler Worm Bore", "11.5 mm", op="cut", target="Coupler")
xz("Coupler Motor Bore", "11.5 mm"); dpro("0 mm", "0 mm", "cr", "cf"); add("sketch.finish"); ext("Coupler Motor Bore", "21.5 mm", op="cut", target="Coupler")
add("body.print_face", body="Coupler", point=[0, 0, 6.5])
add("solid.move", bodies=["Coupler"], translate=["a", "y_blk + 10 mm", "z_m"], name="Coupler to the worm")

# ============ base ====================================================================================
cur[0] = "base"
sk("Floor", "0 mm"); box("x0", "x1", "x0", "y1"); add("sketch.finish"); ext("Floor", "floor_t", body="Base")
sk("Centre Column", "floor_t"); circ("0 mm", "0 mm", "col_d"); add("sketch.finish"); ext("Centre Column", "z_g0 - 1 mm - floor_t", target="Base")
sk("Stub Axle", "z_g0 - 1 mm"); circ("0 mm", "0 mm", "2*ax"); add("sketch.finish"); ext("Stub Axle", "brg_w + 0.5 mm", target="Base")
# worm blocks' lower halves, seats cut through them and the caps together
sk("Lower Blocks", "floor_t")
box("a - 18 mm", "a + 18 mm", "y_blk", "y_blk + 9 mm"); box("a - 18 mm", "a + 18 mm", "-y_blk - 9 mm", "-y_blk"); add("sketch.finish")
ext("Lower Blocks", "z_m - floor_t", target="Base")
for i, (yf, yi) in enumerate((("y_blk", "y_blk + brg_w"), ("-y_blk - brg_w", "-y_blk"))):
    cap = f"Block Cap {i+1}"
    ys = "y_blk + brg_w" if i == 0 else "-y_blk - 9 mm"
    for sub, tgt in (("base", "Base"), ("worm", cap)):   # the same seat cut in the lower block and in its cap
        cur[0] = sub; tag = "" if tgt == "Base" else " Cap"
        xz(f"Worm Seat {i+1}{tag}", yf); circ("a", "-z_m", "brg_od + brg_clear"); add("sketch.finish")
        ext(f"Worm Seat {i+1}{tag}", "brg_w", op="cut", target=tgt)
        xz(f"Worm Shoulder {i+1}{tag}", ys); circ("a", "-z_m", "shoulder_d"); add("sketch.finish")
        ext(f"Worm Shoulder {i+1}{tag}", "2 mm", op="cut", target=tgt)
    cur[0] = "base"
    for j, s in enumerate((-1, 1)):
        hole(f"Block Insert Hole {i+1}{j+1}", [f"a + {14.5*s} mm", f"{'y_blk' if i == 0 else '-y_blk - 9 mm'} + 4.5 mm", "z_m"], "ins_hole", "ins_len + 0.8 mm", "Base")
# motor bracket
sk("Motor Bracket", "floor_t"); box("a - 25 mm", "a + 25 mm", "y_mf - 5 mm", "y_mf"); add("sketch.finish")
ext("Motor Bracket", "z_pl - 1 mm - floor_t", target="Base")
xz("Pilot Hole", "y_mf - 5 mm"); circ("a", "-z_m", "boss_d + 0.4 mm"); add("sketch.finish"); ext("Pilot Hole", "5 mm", op="cut", target="Base")
xz("Motor Screw Holes", "y_mf - 5 mm")
for sx in (-1, 1):
    for sz in (-1, 1): circ(f"a + {sx}*motor_hole_p/2", f"-z_m + {sz}*motor_hole_p/2", "clear_d")
add("sketch.finish"); ext("Motor Screw Holes", "5 mm", op="cut", target="Base")
# roller posts: radial blocks with a boss for the 623's inner ring and a radial insert hole
for i, t in enumerate((0, 120, 240)):
    from math import cos, sin, radians
    C_, S_ = cos(radians(t)), sin(radians(t))
    P = lambda u, v: [f"{round(u*C_ - v*S_, 9)} mm", f"{round(u*S_ + v*C_, 9)} mm"]
    Q = lambda u, v: [f"({u})*cos({t} deg) - ({v})*sin({t} deg)", f"({u})*sin({t} deg) + ({v})*cos({t} deg)"]
    sk(f"Roller Post {i+1}", "floor_t")
    add("sketch.line", closed=True, points=[Q("R_r + 3 mm", "-5 mm"), Q("R_r + 15 mm", "-5 mm"), Q("R_r + 15 mm", "5 mm"), Q("R_r + 3 mm", "5 mm")])
    add("sketch.finish"); ext(f"Roller Post {i+1}", "z_ro + 4 mm - floor_t", target="Base")
    # boss on the post's inner face, then the insert hole and the clearance hole, radial
    add("sketch.create", plane={"origin": [f"{round(72.5*C_, 9)} mm", f"{round(72.5*S_, 9)} mm", "z_ro"], "x_dir": [round(S_, 9), round(-C_, 9), 0], "y_dir": [0, 0, 1]}, name=f"Roller Boss {i+1}")
    circ("0 mm", "0 mm", "rboss_d"); add("sketch.finish"); ext(f"Roller Boss {i+1}", "0.5 mm", target="Base")
    hole(f"Roller Insert Hole {i+1}", [f"{round(72*C_, 9)} mm", f"{round(72*S_, 9)} mm", "z_ro"], "ins_hole", "ins_len + 0.8 mm", "Base", [round(C_, 9), round(S_, 9), 0])
    hole(f"Roller Screw Hole {i+1}", [f"{round(78.5*C_, 9)} mm", f"{round(78.5*S_, 9)} mm", "z_ro"], "clear_d", "6 mm", "Base", [round(C_, 9), round(S_, 9), 0])
add("body.print_face", body="Base", point=[-30, -30, 0])
cur[0] = None

add("inspect.interference")
out = sys.argv[1] if len(sys.argv) > 1 else "build.json"
here = os.path.dirname(os.path.abspath(out))
json.dump({"commands": c}, open(out, "w"), indent=1)
x = [k for k in c if k["command"] not in ("inspect.interference", "body.print_face")]
def mv(bodies, t): x.append({"command": "solid.move", "params": {"bodies": bodies, "translate": t, "name": "Explode " + bodies[0]}})
mv(["Platter"], [0, 0, 80]); mv(["Wheel"], [0, 0, 45]); mv(["Block Cap 1", "Block Cap 2"], [0, 0, 30]); mv(["Worm"], [0, 0, 15]); mv(["Coupler"], [0, 25, 15])
json.dump({"commands": x}, open(out.replace("build.json", "exploded-build.json"), "w"), indent=1)
os.makedirs(os.path.join(here, "subassemblies"), exist_ok=True)
for name, cmds in SUB.items():
    json.dump({"commands": PARAMS + cmds}, open(os.path.join(here, "subassemblies", f"{name}.build.json"), "w"), indent=1)
