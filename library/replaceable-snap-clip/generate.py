"""Writes build.json, exploded-build.json, cutaway-build.json, print-build.json, the subassembly scripts and the
rib-test scripts for replaceable-snap-clip. Edit this, not those.

Two printed shell walls meet edge to edge at a seam. Each carries half of a rib on its inner face, so the two halves
make one rib across the seam. A separate printed clip, a U turned upside down, straddles the rib:
- its bridge rests on the rib's top, which is the stop that takes the push when it goes on;
- its two legs run down either side of the rib and end in hooks that snap into notches at the rib's foot, one in
  each shell. The hooks' square tops sit under the notches' ceilings, so the clip can't be pulled off;
- pulling the shells apart presses each rib half against a leg, so the clip holds the seam closed;
- a tool slot through each wall opens under a hook's ramp. A small flat screwdriver pushed in from outside rides the
  ramp, bends the leg out of its notch and lifts that side of the clip. Release both sides and the clip comes off.
The clip is the sacrificial part: its legs bend every time, the shells never do, so a worn or cracked clip is
replaced and the shells are kept. Its section is one closed profile, every point an expression, as snap-fit-latch.

World: X along the seam, Y across it (Shell A at -Y, Shell B at +Y), Z up from the walls' inner faces.
The clip is drawn on the YZ plane and extruded both ways along X; it prints on its side, so its legs lie in the layers.
"""
import json, os, math, re

here = os.path.dirname(os.path.abspath(__file__))
c = []
SUB = {"shells": [], "clip": []}
cur = [None]
PARAMS = []
def add(cmd, **p):
    k = {"command": cmd, "params": p}; c.append(k)
    if cmd == "parameters.add": PARAMS.append(k)
    elif cur[0]: SUB[cur[0]].append(k)
def par(n, e, cm, **kw): add("parameters.add", name=n, expression=e, comment=cm, **kw)

UL = ("clip_up",)
for n, e, cm, f in [
 ("rib_h", "16 mm", "Rib height over the walls' inner faces; sets the legs' free length. Range 12 to 24 mm.", True),
 ("rib_t", "4 mm", "Each shell's half of the rib, across the seam. Range 3 to 8 mm.", True),
 ("leg_t", "1.6 mm", "Clip leg thickness, in the direction it bends. Range 1.2 to 2.4 mm.", True),
 ("clip_w", "6 mm", "Clip width along the seam. Range 4 to 10 mm.", True),
 ("hook_d", "0.8 mm", "How far each hook reaches into its notch past the rib's face. Range 0.5 to 1.2 mm.", True),
 ("lead_a", "30 deg", "Hook lead-in ramp angle from the leg. Range 20 to 45 deg.", True),
 ("fit_c", "0.3 mm", "Gap between the clip and the rib or notch, per side. Prusa's starting gap for moving parts; set it from the fit-test plate. Range 0.15 to 0.45 mm.", True),
 ("snap_g", "0.2 mm", "Play between a hook's top and its notch's ceiling, clip home. Range 0.1 to 0.4 mm.", False),
 ("bridge_t", "2.5 mm", "Clip bridge thickness. Range 1.5 to 4 mm.", False),
 ("wall_t", "3 mm", "Shell wall thickness, which the tool slots go through. Range 2 to 4 mm.", True),
 ("tool_w", "2.5 mm", "Tool slot width along the seam: a small flat screwdriver. Range 2 to 4 mm.", False),
 ("clip_up", "0", "Clip lifted off along +Z: 0 home, 1 clear of the rib. Range 0 to 1.", True),
]:
    par(n, e, cm, favorite=f, **({"unit": ""} if n in UL else {}))
for n, e, cm in [
 ("land", "0.5 mm", "Flat land on each hook."), ("leg_g", "0.6 mm", "Gap under the legs, over the walls."),
 ("rib_end", "3 mm", "Rib past the notch at each end along the seam."),
 ("pl", "25 mm", "Each shell's length across the seam."), ("sw", "30 mm", "Shells' length along the seam."),
]:
    par(n, e, "Fixed constant: " + cm)
for n, e, cm in [
 ("hp", "fit_c + hook_d", "Hook's reach out of the leg."), ("rl", "hp/tan(lead_a)", "Hook ramp height."),
 ("z_ret", "leg_g + rl + land", "Hooks' square tops."), ("n_h", "z_ret + snap_g", "Notch height: the ceiling the hooks catch under."),
 ("n_d", "hook_d + fit_c", "Notch depth into the rib."), ("n_w", "clip_w + 2*fit_c", "Notch width along the seam."),
 ("rib_x", "n_w + 2*rib_end", "Rib length along the seam."),
 ("y_li", "rib_t + fit_c", "Legs' inner faces, either side of the seam."), ("y_lo", "y_li + leg_t", "Legs' outer faces."),
 ("z_br", "rib_h + bridge_t", "Clip's top."), ("lift", "rib_h + 5 mm", "Clip travel from home to clear of the rib."),
 ("leg_l", "rib_h - z_ret", "Derived, for checking: a leg's free length, bridge to hook."),
 ("insert_deflection", "hook_d", "Derived, for checking: how far each leg bends out while its hook passes the rib's face."),
 ("insert_strain_pct", "150 * leg_t * insert_deflection / leg_l^2", "Derived, for checking: peak strain at a leg's root in percent, 1.5*t*y/L^2 for a straight cantilever."),
 ("ret_cover", "hook_d", "Derived, for checking: how far a hook's top overlaps its notch's ceiling, clip home."),
]:
    par(n, e, "Derived: " + cm)

def sk(name, z, plane="XY"): add("sketch.create", plane=plane, name=name, offset=z)
def rect(x0, x1, y0, y1): add("sketch.rectangle.two_point", p0=[x0, y0], p1=[x1, y1])
def ext(name, h, body=None, op="join", target=None):
    if body: add("solid.extrude", sketch=name, distance=h, name=name, body_name=body)
    else: add("solid.extrude", sketch=name, distance=h, operation=op, targets=[target], name=name)
def box(name, x0, x1, y0, y1, z0, h, body=None, op="join", target=None):
    sk(name, z0); rect(x0, x1, y0, y1); add("sketch.finish"); ext(name, h, body, op, target)
def num(e):
    P = {}
    f = {"pi": math.pi, "sqrt": math.sqrt, "tan": math.tan}
    for k in PARAMS:
        ex = re.sub(r"(\d) ?deg", r"\1*pi/180", k["params"]["expression"]).replace(" mm", "").replace("^", "**")
        P[k["params"]["name"]] = eval(ex, f, P)
    return round(eval(str(e).replace(" mm", "").replace("^", "**"), f, P), 4)
def pf(body, pt): add("body.print_face", body=body, point=[num(v) for v in pt])

# ---- Shells: a wall each, half the rib, a notch at the rib's foot and a tool slot through the wall under it
cur[0] = "shells"
for nm, s in (("Shell A", "-"), ("Shell B", "")):
    m = (lambda a: f"-({a})") if s else (lambda a: f"{a}")
    box(f"{nm} Wall", "-sw/2", "sw/2", m("pl") if s else "0 mm", "0 mm" if s else "pl", "-wall_t", "wall_t", body=nm)
    box(f"{nm} Rib", "-rib_x/2", "rib_x/2", m("rib_t") if s else "0 mm", "0 mm" if s else "rib_t", "0 mm", "rib_h", target=nm)
    box(f"{nm} Notch", "-n_w/2", "n_w/2", m("rib_t"), m("rib_t - n_d"), "0 mm", "n_h", op="cut", target=nm)
    box(f"{nm} Tool Slot", "-tool_w/2", "tool_w/2", m("y_li"), m("rib_t - n_d"), "-wall_t - 1 mm", "wall_t + 1 mm", op="cut", target=nm)
    pf(nm, [0, ("-" if s else "") + "(pl - 2 mm)", "-wall_t"])

# ---- Clip: one closed profile on YZ (sketch x = world Y, sketch y = world Z), extruded clip_w along X
cur[0] = "clip"
sk("Clip Profile", "0 mm", "YZ")
add("sketch.line", closed=True, points=[
    ["-y_lo", "z_br"], ["y_lo", "z_br"], ["y_lo", "leg_g"], ["y_li", "leg_g"],
    ["y_li - hp", "leg_g + rl"], ["y_li - hp", "z_ret"], ["y_li", "z_ret"], ["y_li", "rib_h"],
    ["-y_li", "rib_h"], ["-y_li", "z_ret"], ["-(y_li - hp)", "z_ret"], ["-(y_li - hp)", "leg_g + rl"],
    ["-y_li", "leg_g"], ["-y_lo", "leg_g"]])
add("sketch.finish")
add("solid.extrude", sketch="Clip Profile", distance="clip_w", direction="symmetric", name="Clip", body_name="Clip")
pf("Clip", ["clip_w/2", 0, "rib_h + bridge_t/2"])
add("solid.move", bodies=["Clip"], translate=["0 mm", "0 mm", "clip_up*lift"], name="Clip home")

cur[0] = None
add("inspect.interference")

out = lambda n: os.path.join(here, n)
json.dump({"commands": c}, open(out("build.json"), "w"), indent=1)
base = [k for k in c if k["command"] not in ("inspect.interference", "body.print_face")]
mv = lambda b, t, n: {"command": "solid.move", "params": {"bodies": [b], "translate": t, "name": n}}
json.dump({"commands": base + [
    mv("Clip", ["0 mm", "0 mm", "lift + 10 mm"], "Explode Clip"),
    mv("Shell A", ["0 mm", "-15 mm", "0 mm"], "Explode Shell A"),
    mv("Shell B", ["0 mm", "15 mm", "0 mm"], "Explode Shell B")]}, open(out("exploded-build.json"), "w"), indent=1)
json.dump({"commands": base + [
    mv("Clip", ["0 mm", "0 mm", "rib_h/2 + 4 mm"], "Clip partway on"),
    {"command": "sketch.create", "params": {"plane": "XY", "name": "Cutaway", "offset": "-wall_t - 2 mm"}},
    {"command": "sketch.rectangle.two_point", "params": {"p0": ["0 mm", "-pl - 2 mm"], "p1": ["sw", "pl + 2 mm"]}},
    {"command": "sketch.finish", "params": {}},
    {"command": "solid.extrude", "params": {"sketch": "Cutaway", "distance": "rib_h*2 + 20 mm", "operation": "cut", "targets": ["Shell A", "Shell B", "Clip"], "name": "Cutaway"}},
    {"command": "solid.cylinder", "params": {"base": ["0 mm", "0 mm", "z_br + rib_h/2 + 18 mm"], "axis": [0, 0, -1], "diameter": "1.5 mm", "height": "8 mm", "name": "Assembly Direction", "body_name": "Assembly Direction"}},
    {"command": "solid.cone", "params": {"base": ["0 mm", "0 mm", "z_br + rib_h/2 + 10 mm"], "axis": [0, 0, -1], "diameter": "4 mm", "top_diameter": "0.01 mm", "height": "5 mm", "operation": "join", "targets": ["Assembly Direction"], "name": "Assembly Direction Head"}},
]}, open(out("cutaway-build.json"), "w"), indent=1)
json.dump({"commands": [k for k in c if k["command"] != "inspect.interference"] + [
    {"command": "file.export_3mf", "params": {"path": "replaceable-snap-clip-print.3mf", "lay_on_print_faces": True}}]},
    open(out("print-build.json"), "w"), indent=1)
os.makedirs(out("rib-test"), exist_ok=True)
for n, h in (("before", "16 mm"), ("after", "22 mm")):
    json.dump({"commands": c + [{"command": "parameters.change", "params": {"name": "rib_h", "expression": h}}]},
              open(os.path.join(here, "rib-test", f"{n}.build.json"), "w"), indent=1)
os.makedirs(out("subassemblies"), exist_ok=True)
for n, cmds in SUB.items():
    json.dump({"commands": PARAMS + cmds}, open(os.path.join(here, "subassemblies", f"{n}.build.json"), "w"), indent=1)
print("defaults:", {k: num(k) for k in ("z_ret", "n_h", "n_d", "leg_l", "insert_strain_pct", "y_lo", "z_br", "rib_x")})
