"""Asymmetric ergonomic mouse: a right-hand mouse whose shell is lofted through driven YZ sections that close into a pinpoint at each end, with a palm hump
(height, place, lean) and a thumb scoop (depth, place) driven on their own, split into a top shell, two buttons and a base round
cited internals (PixArt PMW3360 with its LM19-LSI lens, Omron D2F switches, an Alps EC10E encoder under the wheel, a Seeed XIAO
nRF52840). The hump and scoop sections are the only ones that move: the wheel axis, sensor opening and PCB mounts are fixed.

Run: python3 generate.py  (writes build.json, exploded-build.json and cutaway-build.json)."""
import json, os, math, re

here = os.path.dirname(os.path.abspath(__file__))
c = []
PARAMS = []
def add(cmd, **p):
    k = {"command": cmd, "params": p}; c.append(k)
    if cmd == "parameters.add": PARAMS.append(k)
def par(n, e, cm, unitless=False, fav=False):
    add("parameters.add", name=n, expression=e, comment=cm, **({"unit": ""} if unitless else {}), **({"favorite": True} if fav else {}))
def sk(name, z, plane="XY"): add("sketch.create", plane=plane, name=name, offset=z)
def ext(name, h, body=None, op="join", target=None):
    if body: add("solid.extrude", sketch=name, distance=h, name=name, body_name=body)
    else: add("solid.extrude", sketch=name, distance=h, operation=op, targets=[target], name=name)
def box(name, x0, x1, y0, y1, z0, h, body=None, op="join", target=None):
    sk(name, z0); add("sketch.rectangle.two_point", p0=[x0, y0], p1=[x1, y1]); add("sketch.finish"); ext(name, h, body, op, target)
def poly(name, plane, off, pts, h, body=None, op="join", target=None):
    sk(name, off, plane); add("sketch.line", closed=True, points=pts); add("sketch.finish"); ext(name, h, body, op, target)
def hole(name, pos, d, depth, target, direction=None, **kw):
    add("solid.hole", position=pos, diameter=d, depth=depth, type=kw.pop("type", "simple"), name=name, targets=[target],
        **({"direction": direction} if direction else {}), **kw)
def cyl(name, base, axis, d, h, body=None, op="join", target=None):
    add("solid.cylinder", base=base, axis=axis, diameter=d, height=h, name=name, **({"body_name": body} if body else {"operation": op, "targets": [target]}))
def cone(name, base, axis, d, d2, h, body=None, op="join", target=None):
    add("solid.cone", base=base, axis=axis, diameter=d, top_diameter=d2, height=h, name=name, **({"body_name": body} if body else {"operation": op, "targets": [target]}))
def mv(bodies, t, name): add("solid.move", bodies=bodies, translate=t, name=name)
def num(e):
    P = {}
    for k in PARAMS:
        ex = re.sub(r"(\d) ?deg", r"\1*pi/180", k["params"]["expression"]).replace(" mm", "").replace("^", "**")
        P[k["params"]["name"]] = eval(ex, {"pi": math.pi, "sqrt": math.sqrt, "sin": math.sin, "cos": math.cos, "tan": math.tan, "atan": math.atan, "max": max, "min": min}, P)
    return round(eval(str(e).replace(" mm", "").replace("^", "**"), {"pi": math.pi, "sqrt": math.sqrt, "tan": math.tan, "max": max, "min": min}, P), 4)
def pf(body, pt): add("body.print_face", body=body, point=[num(v) for v in pt])

def write(exploded_moves, cut_box, arrow):
    """build.json, exploded-build.json (parts apart along the assembly direction) and cutaway-build.json (the
    assembly cut in half by cut_box, the moving part partway out and an arrow along its assembly direction)."""
    json.dump({"commands": c}, open(os.path.join(here, "build.json"), "w"), indent=1)
    base = [k for k in c if k["command"] != "inspect.interference"]
    ex = list(base) + [{"command": "solid.move", "params": {"bodies": b, "translate": t, "name": "Explode " + b[0]}} for b, t in exploded_moves]
    json.dump({"commands": ex}, open(os.path.join(here, "exploded-build.json"), "w"), indent=1)
    cut = list(base) + [{"command": "solid.move", "params": {"bodies": b, "translate": [v*0.4 for v in t], "name": "Part out " + b[0]}} for b, t in exploded_moves]
    (x0, x1, y0, y1, z0, h), bodies = cut_box
    cut += [{"command": "sketch.create", "params": {"plane": "XY", "name": "Cutaway", "offset": z0}},
            {"command": "sketch.rectangle.two_point", "params": {"p0": [x0, y0], "p1": [x1, y1]}}, {"command": "sketch.finish", "params": {}},
            {"command": "solid.extrude", "params": {"sketch": "Cutaway", "distance": h, "operation": "cut", "targets": bodies, "name": "Cutaway"}}]
    base_pt, axis, length = arrow
    cut += [{"command": "solid.cylinder", "params": {"base": base_pt, "axis": axis, "diameter": 2, "height": length, "name": "Assembly Direction", "body_name": "Assembly Direction"}},
            {"command": "solid.cone", "params": {"base": [b + a*length for b, a in zip(base_pt, axis)], "axis": axis, "diameter": 5, "top_diameter": 0.01, "height": 6, "operation": "join", "targets": ["Assembly Direction"], "name": "Assembly Direction Head"}}]
    json.dump({"commands": cut}, open(os.path.join(here, "cutaway-build.json"), "w"), indent=1)





# ---------------------------------------------------------------- parameters
for n, e, cm, ul, fav in [
 ("palm_peak_z", "38 mm", "Crown height at the palm crest, the highest point of the side profile. Range 34 to 44 mm.", False, True),
 ("palm_peak_x", "-8 mm", "Where the palm crest sits along X (front +). Range -24 to 0 mm.", False, True),
 ("heel_full_z", "2.2", "How full the rear of the side profile is: 2 is a plain ellipse, higher squares the heel up. Range 1.8 to 3.", True, True),
 ("heel_full_w", "2.0", "How full the rear of the top outline is: 2 is a plain ellipse, higher squares the heel up. Range 1.8 to 3.", True, True),
 ("palm_width", "70 mm", "Full width across the palm in the top view, at x = -11. Range 66 to 72 mm.", False, True),
 ("shoulder", "0.62", "Shoulder fullness: how far out the upper shoulder sits as a fraction of the half-width, set apart from the crown height and the outline. Range 0.6 to 0.75.", True, False),
 ("hump_y", "1.5 mm", "Crown's offset towards the thumb (+Y) over the palm. Range 0 to 8 mm.", False, True),
 ("scoop_d", "2.5 mm", "Thumb scoop depth into the left side. Range 1 to 7 mm.", False, True),
 ("scoop_x", "-4 mm", "Thumb scoop's centre along X. Range -16 to 8 mm.", False, False),
 ("bgap", "0.5 mm", "Gap round each button. Range 0.3 to 0.8 mm.", False, False),
 ("open", "0", "Top and buttons lifted off the base along +Z: 0 closed, 1 clear. Range 0 to 1.", True, True),
]:
    par(n, e, cm, ul, fav)
for n, e, cm in [("heel_slope", "0.55", "Slope of the crown at the heel station, mm of height per mm along X."), ("front_slope", "-0.31", "Slope of the crown at x = 10 where the crest meets the fixed front profile."),
                 ("w_heel_slope", "0.3", "Slope of the half-width at the heel station."), ("thumb_bias", "2.5 mm", "How much wider the thumb (left) outline is than the right, each side of the centre line.")]:
    par(n, e, "Fixed constant: " + cm, unitless=(n != "thumb_bias"))
for n, e, cm in [
 ("wt", "2.4 mm", "Shell wall: the inner sections are drawn this far inside the outer ones; sampled square to the skin the wall comes out thinner, see the README."), ("tb", "4 mm", "Base thickness; the shell splits from the base here."),
 ("zlens", "2.4 mm", "PMW3360 lens reference plane to the desk (datasheet Table 3: 2.2 min, 2.4 typ, 2.6 max)."),
 ("zpcb", "9.8 mm", "Main PCB underside: lens reference plane plus an assumed 7.4 mm lens and sensor stack."),
 ("tpcb", "1.6 mm", "PCB thickness (assumed FR-4)."), ("plunger", "7.3 mm", "D2F plunger top above the PCB (assumed from the 5.5 mm operating position)."),
 ("pgap", "0.2 mm", "Button post to plunger at rest."),
 ("xw", "24 mm", "Scroll wheel axis along X."), ("zwo", "6.5 mm", "Wheel axis above the PCB top (EC10E, assumed)."), ("rw", "12 mm", "Wheel radius."), ("ww", "7 mm", "Wheel width."),
 ("xsw", "37 mm", "Switch plungers along X."), ("ysw", "9 mm", "Switch plungers either side of the middle."),
 ("xb", "8 mm", "Buttons' back edge."), ("zdrop", "2 mm", "The outer loft's sections start this far below the desk; the bottom is then cut flat, so the base's underside is a true plane."), ("big", "60 mm", "A length past the whole mouse, for cutting tools."),
 ("xsb_r", "-46 mm", "Rear shell screw along X."), ("ysb_l", "26 mm", "Left shell screw across."), ("ysb_r", "-24 mm", "Right shell screw across."),
]:
    par(n, e, "Fixed constant: " + cm)
for n, e, cm in [("zs", "tb", "Shell to base split."), ("zpt", "zpcb + tpcb", "PCB top."), ("zw", "zpt + zwo", "Wheel axis height."),
                 ("zbtn", "zpt + plunger + pgap", "Buttons' lower edge = button posts' feet, so buttons print standing on it."),
                 ("lift", "palm_peak_z + 10 mm", "Top and buttons' travel at open 1.")]:
    par(n, e, "Derived: " + cm)

# ---------------------------------------------------------------- sections
# The silhouette is drawn first, as two curves, and every section reads its numbers from them:
#   side profile: the crown height z(x) along the centre line, one dominant crest at palm_peak_x that tapers into the heel and
#                 runs down the fixed front profile (cubic Hermite pieces with zero slope at the crest, so there is one crest and no second bump);
#   top outline:  the half-width h(x), from heel_width through palm_width to the fixed front profile, with the thumb side
#                 thumb_bias wider than the right.
# Each station is then a section built from z(x) and h(x); the shoulder and the thumb scoop are separate terms in the section.
STATIONS = [-61, -60.1, -58.1, -54.8, -49.8, -43.5, -35, -26, -17, -8, 1, 10, 19, 28, 35, 41, 46, 50, 53, 55, 56.3, 57]
X_TAIL, X_NOSE, XW = -61, 57, -11
# Traced from the reference views: the crest sits a little behind the middle, the side profile is a flattened dome whose ends rise
# steeply from the desk, and the top outline is one egg, widest behind the middle, with no waist. Both ends are superellipses that
# reach the tip with a vertical tangent, so the shell closes as one curve with no flat cut. The front stays within the fixed wheel and
# PCB: its crown passes z 26.8 at x = 22, so the wheel (top 29.9) stands proud as before.
def clampu(v): return f"min(max({v}, 0), 0.9975)"
def herm(t, p0, p1, m0, m1):
    return f"(({p0})*(2*({t})^3-3*({t})^2+1) + ({p1})*(-2*({t})^3+3*({t})^2) + ({m0})*(({t})^3-2*({t})^2+({t})) + ({m1})*(({t})^3-({t})^2))"
def station(x):
    """(crown z, left half-width, right half-width) as expressions of the named controls"""
    qd = lambda t: 34.5 - 0.2639*(t - 10) - 0.000772*(t - 10)**2
    if x >= 10:   # the fixed front: one ramp, rolling over into the nose as a single fluid curve (the ramp's own height times a superellipse factor from x = 36)
        un = min(max((x - 36)/21, 0), 0.9975)
        z = f"({qd(x):.4f} mm*{0.12 + 0.88*(1 - un**3.0)**(1/3.0):.4f})"
    else:
        ur = clampu(f"(palm_peak_x - {x} mm)/(palm_peak_x - {X_TAIL} mm)")
        zr = f"palm_peak_z*(1 - ({ur})^heel_full_z)^(1/heel_full_z)"
        tf = f"min(max(({x} mm - palm_peak_x)/(10 mm - palm_peak_x), 0), 1)"
        zf = herm(tf, "palm_peak_z", "34.5 mm", "0 mm", "-0.2639*(10 mm - palm_peak_x)")
        z = f"max({zr} + {zf} - palm_peak_z, 1.5 mm)"
    wr_ = clampu(f"({XW} mm - {x} mm)/({XW} mm - {X_TAIL} mm)")
    wf = clampu(f"({x} mm - {XW} mm)/({X_NOSE} mm - {XW} mm)")
    h = f"(palm_width/2*(1 - ({wr_})^heel_full_w)^(1/heel_full_w)*(1 - ({wf})^2.8)^(1/2.8))"
    return z, f"({h} + thumb_bias*min(1, {h}/20 mm))", f"({h} - thumb_bias*min(1, {h}/20 mm))"
for i, x in enumerate(STATIONS):
    z, wl, wr = station(x)
    for tag, e in (("zc", z), ("wl", wl), ("wr", wr)):
        par(f"{tag}_{i}", e, "Derived: " + {"zc": "crown height", "wl": "left half-width", "wr": "right half-width"}[tag] + f" at station x = {x} mm, read off the silhouette curves.")
SEC = [(x, f"wl_{i}", f"wr_{i}", f"zc_{i}") for i, x in enumerate(STATIONS)]
def shape(x, wl, wr, hz, inner=False):
    g = lambda c, w: f"exp(-(({x} mm - {c})/({w} mm))^2)"
    fade = f"min(1, ({wl})/15 mm)"
    cy = f"{fade}*hump_y*{g('palm_peak_x', 18)}"
    s = f"{fade}*scoop_d*{g('scoop_x', 14)}"
    o = "wt" if inner else "0 mm"; z0 = "zs - 0.5 mm" if inner else "-zdrop"
    WL, WR = f"({wl} - {o})", f"({wr} - {o})"
    Hh = f"({hz} - {o})"
    return [[WL, z0], [f"{WL} - 1 mm - {s}", f"0.4*{Hh}"], [f"shoulder*{WL} + (1 - shoulder)*{cy}", f"0.84*{Hh}"], [cy, Hh],
            [f"-(shoulder - 0.02)*{WR} + (1.02 - shoulder)*{cy}", f"0.8*{Hh}"], [f"-{WR} - 0.5 mm", f"0.35*{Hh}"], [f"-{WR}", z0]]
SKN = []
def loft(tag, secs, body, inner=False):
    names = []

    for i, (x, wl, wr, hz) in enumerate(secs):
        nm = f"{tag} Section {i + 1}"; names.append(nm); SKN.append(nm)
        sk(nm, f"{x} mm", "YZ")
        pts = shape(x, wl, wr, hz, inner)
        add("sketch.spline.fit_point", points=pts)
        add("sketch.line", points=[pts[-1], pts[0]])
        add("sketch.constraint.fix", entities=["s1", "l1"], fixed=True)
        add("sketch.finish")
    add("solid.loft", sections=[{"sketch": n} for n in names], name=f"{tag} Loft", body_name=body)

TS, BS, LB, RB, WH = "Top Shell", "Base", "Left Button", "Right Button", "Scroll Wheel"
loft("Outer", SEC, TS)
box("Flat Bottom", "-big - 10 mm", "big + 10 mm", "-big", "big", "-zdrop - 1 mm", "zdrop + 1 mm", op="cut", target=TS)
# the cavity follows the same closing stations, stopping where the outer skin is thinner than twice the wall plus 8 mm
INNER = [q for q in SEC if min(num(q[1]), num(q[2]), num(q[3])) > 2*2.4 + 8]
loft("Inner", INNER, "Cavity", inner=True)
add("solid.split_body", body=TS, plane={"origin": [0, 0, "zs"], "normal": [0, 0, 1]}, keep_name_at=[0, 0, 30], name="Split Base")
add("body.rename", body=TS + " (1)", name=BS)
add("solid.combine", target=TS, tools=["Cavity"], operation="cut", keep_tools=True, name="Hollow")

# ---------------------------------------------------------------- buttons: the shell above zbtn and ahead of xb
KB, KL = [28, 0, 28.3], [28, 3, 28.3]   # points in the top skin of the fixed front region (x = 28: its crown does not follow the shape controls)
add("solid.split_body", body=TS, plane={"origin": [0, 0, "zbtn"], "normal": [0, 0, 1]}, keep_name_at=[-59, 0, 5], name="Split Button Line")
add("body.rename", body=TS + " (1)", name="Upper")
add("solid.split_body", body="Upper", plane={"origin": ["xb", 0, 0], "normal": [1, 0, 0]}, keep_name_at=KB, name="Split Button Back")
add("body.rename", body="Upper", name=LB)
add("solid.combine", target=TS, tools=["Upper (1)"], operation="join", name="Rejoin Top")
add("solid.split_body", body=LB, plane={"origin": [0, 0, 0], "normal": [0, 1, 0]}, keep_name_at=KL, name="Split Buttons")
add("body.rename", body=LB + " (1)", name=RB)
for nm, sgn in ((LB, 1), (RB, -1)):
    box(f"{nm} Middle Gap", "xb", "big", "-bgap/2", "bgap/2", "zbtn - 1 mm", "big", op="cut", target=nm)
    box(f"{nm} Back Gap", "xb", "xb + bgap", "-big", "big", "zbtn - 1 mm", "big", op="cut", target=nm)
    box(f"{nm} Rim Gap", "xb", "big", "-big", "big", "zbtn - 1 mm", "1 mm + bgap", op="cut", target=nm)
    box(f"{nm} Wheel Slot", "xw - rw - 2 mm", "xw + rw + 2 mm", "-ww/2 - 1.5 mm", "ww/2 + 1.5 mm", "zbtn - 1 mm", "big", op="cut", target=nm)

def trimmed(name, x0, x1, y0, y1, z0, target):
    """a block from z0 up to the shell's inner skin: drawn tall, cut back to the cavity, then joined"""
    box(name, x0, x1, y0, y1, z0, "big", body=name)
    add("solid.combine", target=name, tools=["Cavity"], operation="intersect", keep_tools=True, name=name + " Trim")
    add("solid.combine", target=target, tools=[name], operation="join", name=name + " Join")

for nm, sgn in ((LB, 1), (RB, -1)):
    ylo, yhi = (("5 mm", "17 mm") if sgn > 0 else ("-17 mm", "-5 mm"))
    yc = f"{sgn*11} mm"
    py0, py1 = (f"{sgn}*ysw - 2 mm", f"{sgn}*ysw + 2 mm")
    trimmed(f"{nm} Post", "xsw - 2 mm", "xsw + 2 mm", py0, py1, "zbtn + bgap + 1 mm", nm)
    box(f"{nm} Post Foot", "xsw - 2 mm", "xsw + 2 mm", py0, py1, "zbtn", "bgap + 1.2 mm", target=nm)
    trimmed(f"{nm} Web", "xb + bgap + 0.1 mm", "xb + 4.6 mm", ylo, yhi, "zbtn + bgap + 1 mm", nm)
    box(f"{nm} Web Foot", "xb + bgap + 0.1 mm", "xb + 4.6 mm", ylo, yhi, "zbtn", "bgap + 1.2 mm", target=nm)
    box(f"{nm} Tab", "xb - 9 mm", "xb + 4.6 mm", ylo, yhi, "zbtn", "1.6 mm", target=nm)
    hole(f"{nm} Tab Hole", ["xb - 5 mm", yc, "zbtn"], "2.4 mm", "1.6 mm", nm, [0, 0, 1])
    trimmed(f"{nm} Boss", "xb - 9 mm", "xb - 1 mm", ylo, yhi, "zbtn + 1.6 mm", TS)
    hole(f"{nm} Boss Insert", ["xb - 5 mm", yc, "zbtn + 1.6 mm"], "3.2 mm", "4 mm", TS, [0, 0, 1])

# ---------------------------------------------------------------- top shell to base: three bosses, M2 x 6 from below
SHB = [("Rear", "xsb_r", "0*ysb_l"), ("Left", "0*xsb_r", "ysb_l"), ("Right", "0*xsb_r", "ysb_r")]
for nm, x, y in SHB:
    cyl(f"Shell Boss {nm}", [x, y, "zs"], [0, 0, 1], "7 mm", "big", body=f"Shell Boss {nm}")
    add("solid.combine", target=f"Shell Boss {nm}", tools=["Cavity"], operation="intersect", keep_tools=True, name=f"Shell Boss {nm} Trim")
    add("solid.combine", target=TS, tools=[f"Shell Boss {nm}"], operation="join", name=f"Shell Boss {nm} Join")
    hole(f"Shell Boss {nm} Insert", [x, y, "zs"], "3.2 mm", "6 mm", TS, [0, 0, 1])
    hole(f"Base Screw {nm}", [x, y, "0 mm"], "2.4 mm", "tb", BS, [0, 0, 1], type="counterbore", cb_diameter="4.4 mm", cb_depth="2.1 mm")

# ---------------------------------------------------------------- base: sensor opening, PCB bosses, wheel bracket
for n, e, cm in [("xsen", "0 mm", "Sensor lens centre along X."), ("lens_l", "21.5 mm", "LM19-LSI lens envelope along X (assumed: check PixArt's lens drawing)."),
                 ("lens_w", "16.5 mm", "LM19-LSI lens envelope across (assumed)."), ("lens_c", "0.5 mm", "Gap round the lens in the base opening."),
                 ("pcb_x0", "-34 mm", "PCB's back edge."), ("pcb_x1", "46 mm", "PCB's front edge."), ("pcb_hw", "17 mm", "PCB's half width.")]:
    par(n, e, "Fixed constant: " + cm)
box("Sensor Opening", "xsen - lens_l/2 - lens_c", "xsen + lens_l/2 + lens_c", "-lens_w/2 - lens_c", "lens_w/2 + lens_c", "0*tb - 1 mm", "tb + 2 mm", op="cut", target=BS)
PCBB = [("Rear", "pcb_x0 + 4 mm", "0*pcb_hw"), ("Front Left", "pcb_x1 - 4 mm", "pcb_hw - 4 mm"), ("Front Right", "pcb_x1 - 4 mm", "4 mm - pcb_hw")]
for nm, x, y in PCBB:
    cyl(f"PCB Boss {nm}", [x, y, "tb"], [0, 0, 1], "6 mm", "zpcb - tb", target=BS)
    hole(f"PCB Boss {nm} Insert", [x, y, "zpcb"], "3.2 mm", "4 mm", BS, [0, 0, -1])
box("Wheel Bracket", "xw - 3 mm", "xw + 3 mm", "ww/2 + 1.5 mm", "ww/2 + 4.5 mm", "tb", "zw + 3 mm - tb", target=BS)
hole("Wheel Bracket Bore", ["xw", "ww/2 + 1.5 mm", "zw"], "3.2 mm", "3 mm", BS, [0, 1, 0])
pf(BS, ["-40 mm", "20 mm", "0 mm"])

# ---------------------------------------------------------------- scroll wheel (printed): rim, a 3 mm stub into the bracket, a 3.5 mm shaft into the encoder
cyl("Wheel Rim", ["xw", "-ww/2", "zw"], [0, 1, 0], "2*rw", "ww", body=WH)
cyl("Wheel Stub", ["xw", "ww/2", "zw"], [0, 1, 0], "3 mm", "ww/2 + 1.5 mm - ww/2 + 2.5 mm", target=WH)
cyl("Wheel Shaft", ["xw", "-ww/2", "zw"], [0, -1, 0], "3.5 mm", "6.5 mm", target=WH)

# ---------------------------------------------------------------- bought internals, drawn as reference envelopes (not printed)
for n, e, cm in [("sw_l", "12.8 mm", "D2F body length (Omron datasheet)."), ("sw_w", "5.8 mm", "D2F body width (datasheet)."), ("sw_h", "6.5 mm", "D2F body height (datasheet)."),
                 ("enc_l", "12 mm", "EC10E envelope along X (assumed)."), ("enc_w", "8 mm", "EC10E envelope across (assumed)."), ("enc_h", "9 mm", "EC10E envelope height (assumed): the 6.5 mm axis plus 2.5 mm."),
                 ("mcu_l", "21 mm", "XIAO nRF52840 length (Seeed wiki)."), ("mcu_w", "17.8 mm", "XIAO nRF52840 width (Seeed wiki)."), ("mcu_h", "3.5 mm", "XIAO height with its parts (assumed).")]:
    par(n, e, "Fixed constant: " + cm)
box("Ref PCB", "pcb_x0", "pcb_x1", "-pcb_hw", "pcb_hw", "zpcb", "tpcb", body="Ref PCB")
box("Ref PCB Wheel Slot", "xw - rw - 1 mm", "xw + rw + 1 mm", "-ww/2 - 1 mm", "ww/2 + 5 mm", "zpcb - 1 mm", "tpcb + 2 mm", op="cut", target="Ref PCB")
box("Ref Lens and Sensor", "xsen - lens_l/2", "xsen + lens_l/2", "-lens_w/2", "lens_w/2", "zlens", "zpcb - zlens", body="Ref Lens and Sensor")
for nm, sgn in (("Left", 1), ("Right", -1)):
    box(f"Ref Switch {nm}", "xsw - sw_l/2", "xsw + sw_l/2", f"{sgn}*ysw - sw_w/2", f"{sgn}*ysw + sw_w/2", "zpt", "sw_h", body=f"Ref Switch {nm}")
    cyl(f"Ref Plunger {nm}", ["xsw", f"{sgn}*ysw", "zpt + sw_h"], [0, 0, 1], "1.6 mm", "plunger - sw_h", target=f"Ref Switch {nm}")
box("Ref Encoder", "xw - enc_l/2", "xw + enc_l/2", "-ww/2 - 0.5 mm - enc_w", "-ww/2 - 0.5 mm", "zpt", "enc_h", body="Ref Encoder")
hole("Ref Encoder Hollow Shaft", ["xw", "-ww/2 - 0.5 mm", "zw"], "3.6 mm", "enc_w", "Ref Encoder", [0, -1, 0])
box("Ref XIAO", "pcb_x0 + 1 mm", "pcb_x0 + 1 mm + mcu_l", "-mcu_w/2", "mcu_w/2", "zpt", "mcu_h", body="Ref XIAO")
add("solid.remove", bodies=["Cavity"], name="Drop Cavity")
pf(TS, ["-58.5 mm", "0 mm", "zs"])
pf(LB, ["xb - 8 mm", "11 mm", "zbtn"]); pf(RB, ["xb - 8 mm", "-11 mm", "zbtn"])
pf(WH, ["xw + 8 mm", "ww/2", "zw"])
mv([TS, LB, RB], ["0 mm", "0 mm", "open*lift"], "Top and buttons lifted off")
add("browser.visibility", visible=False, items=SKN)   # the section sketches stay in the design, hidden in pictures
add("inspect.interference")

if __name__ == "__main__":
    write([([TS, LB, RB], [0, 0, 45]), ([LB, RB], [0, 0, 20]), ([WH], [0, 0, 25])], (([-70, 70, -50, 0, -5, 80]), [TS, LB, RB, BS, WH, "Ref PCB", "Ref Lens and Sensor", "Ref Switch Right", "Ref Encoder", "Ref XIAO"]), ([-72, 0, 75], [0, 0, -1], 22))
