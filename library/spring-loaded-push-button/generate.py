"""Writes build.json, exploded-build.json, the pose designs' scripts and the subassembly scripts for
spring-loaded-push-button. Edit this, not those.

A panel push button: a square printed plunger slides in a square housing whose flange sits on the panel. A Lee Spring
LC 022B 05 S compression spring pushes the plunger up; two snap hooks on flexing arms of the plunger catch the tops of
windows in the housing walls and hold it against the spring's preload. Pressing it down, two more flexing arms carry
small bumps over ridges in channels in the housing walls half way down, which gives the click. The travel stop is the
cap's underside landing on the flange's top, and the housing is sized from the travel so that the spring at the stop
is never shorter than its solid height plus a margin.

  housing  Housing: flange, square body with the bore, spring pedestal and guide post, hook windows, bump channels and
           detent ridges.
  plunger  Plunger: cap, square tube, spring guide post under the cap, slit-cut flexing arms with the snap hooks (+X, -X)
           and the detent bumps (+Y, -Y).

World frame: Z up along the button's axis, Z = 0 the flange's top (the panel's top face), the plunger at rest above it.
The press parameter sets how far it is pushed: 0 at rest, 1 on the stop, 0.5 where the bumps cross the ridges.
"""
import json, sys, os

c = []
SUB = {"housing": [], "plunger": []}
cur = [None]
PARAMS = []
def add(cmd, **p):
    k = {"command": cmd, "params": p}; c.append(k)
    if cur[0]: SUB[cur[0]].append(k)
def par(n, e, cm, **kw):
    k = {"command": "parameters.add", "params": dict(name=n, expression=e, comment=cm, **kw)}; c.append(k); PARAMS.append(k)

par("travel", "3 mm", "Plunger travel from rest to the stop. Range 2.5 to 5.5 mm (the spring at the stop stays at least sp_margin over its solid height up to 5.82 mm).", favorite=True)
par("cap_hw", "6.5 mm", "Cap half width. Range 5.8 to 8 mm.", favorite=True)
par("press", "0", "How far the button is pressed: 0 at rest, 0.5 where the bumps cross the ridges, 1 on the stop. Range 0 to 1.", unit="", favorite=True)
F = [
 ("sp_free", "12.7 mm", "Spring free length (Lee Spring LC 022B 05 S)."),
 ("sp_solid", "4.78 mm", "Spring solid height (LC 022B 05 S)."),
 ("sp_od", "4.57 mm", "Spring outside diameter (LC 022B 05 S); it works in a 4.78 mm hole."),
 ("sp_rod", "3.25 mm", "Largest rod the spring fits over (LC 022B 05 S)."),
 ("sp_pre", "0.5 mm", "Spring preload at rest: how much shorter than its free length it is installed."),
 ("sp_margin", "1.6 mm", "Smallest gap kept between the spring's length at the stop and its solid height: 80% of its full deflection."),
 ("guide_d", "3 mm", "Spring guide posts, under the 3.25 mm rod limit."),
 ("guide_h", "2 mm", "Spring guide post height."),
 ("ped_d", "6 mm", "Spring pedestal diameter, inside the plunger's tube."),
 ("ped_h", "4.5 mm", "Spring pedestal height above the housing floor: the tube's bottom drops round it."),
 ("floor_t", "1.5 mm", "Housing floor thickness under the pedestal."),
 ("hw_o", "7 mm", "Housing body half width."),
 ("bore_hw", "5.2 mm", "Housing bore half width: 0.2 mm round the tube."),
 ("fl_hw", "9 mm", "Flange half width."),
 ("fl_t", "1.5 mm", "Flange thickness."),
 ("tube_hw", "5 mm", "Plunger tube half width."),
 ("tube_wt", "1.6 mm", "Plunger tube wall."),
 ("cap_t", "3 mm", "Cap thickness."),
 ("arm_w", "5 mm", "Flexing arm width."),
 ("slit_w", "1 mm", "Slit width either side of each arm."),
 ("root_l", "2 mm", "Tube left whole above the slits."),
 ("hook_p", "0.6 mm", "Snap hook projection past the tube's face (0.4 mm past the bore)."),
 ("hook_lead", "0.8 mm", "Snap hook lead-in: the sloped face's rise."),
 ("hook_h", "1.6 mm", "Snap hook height."),
 ("win_hw", "3 mm", "Hook window half width: 0.5 mm each side of the arm."),
 ("bump_p", "0.45 mm", "Detent bump projection past the tube's face."),
 ("bump_hh", "0.5 mm", "Detent bump half height."),
 ("bump_z", "1 mm", "Detent bump centre above the tube's bottom."),
 ("ch_d", "0.4 mm", "Bump channel depth past the bore."),
 ("ch_hw", "3 mm", "Bump channel half width."),
 ("ridge_p", "0.45 mm", "Detent ridge projection from the channel's floor: it overlaps the bump by 0.3 mm."),
]
for n, e, cm in F: par(n, e, "Fixed: " + cm)
Dv = [
 ("l_inst", "sp_free - sp_pre", "Spring length at rest."),
 ("l_stop", "l_inst - travel", "Spring length on the stop: at least sp_solid + sp_margin over the travel range."),
 ("z_sb", "travel - l_inst", "Spring's bottom: the pedestal's top."),
 ("z_ft", "z_sb - ped_h", "Housing floor's top round the pedestal."),
 ("z_fb", "z_ft - floor_t", "Housing's underside."),
 ("tube_l", "l_inst - travel + ped_h - 1 mm", "Tube length: its bottom stops 1 mm over the floor on the stop."),
 ("z_tb", "travel - tube_l", "Tube's bottom at rest."),
 ("slit_l", "tube_l - root_l", "Slit length up from the tube's bottom."),
 ("z_wt", "z_tb + hook_h", "Hook window's top: the hooks' top faces rest against it."),
 ("z_wb", "z_tb - travel - 0.5 mm", "Hook window's bottom: 0.5 mm under the hooks on the stop."),
 ("z_bc", "z_tb + bump_z", "Detent bumps' centre at rest."),
 ("z_rc", "z_bc - travel / 2", "Detent ridges' centre: the bumps cross them half way down."),
 ("z_cb", "z_bc - travel - bump_hh - 0.5 mm", "Bump channels' bottom: 0.5 mm under the bumps on the stop."),
 ("ch_y", "bore_hw + ch_d", "Bump channel floor's distance from the axis."),
]
for n, e, cm in Dv: par(n, e, "Derived: " + cm)

def sk(name, off=None, plane="XY"): add("sketch.create", plane=plane, name=name, **({"offset": off} if off else {}))
def circ(cx, cy, d): add("sketch.circle.center", center=[cx, cy], diameter=d)
def box(x0, x1, y0, y1): add("sketch.rectangle.two_point", p0=[x0, y0], p1=[x1, y1])
def ext(sketch, dist, body=None, op="join", target=None, **kw):
    if body: add("solid.extrude", sketch=sketch, distance=dist, name=sketch, body_name=body, **kw)
    else: add("solid.extrude", sketch=sketch, distance=dist, operation=op, targets=[target], name=sketch, **kw)
def prism_xz(name, pts, y0, w, op, target):
    """Profile in X and world Z (sketch y is -Z), extruded from y0 along +Y by w."""
    sk(name, y0, "XZ"); add("sketch.line", closed=True, points=[[x, f"-({z})"] for x, z in pts]); add("sketch.finish")
    ext(name, w, op=op, target=target)
def prism_yz(name, pts, x0, w, op, target):
    """Profile in Y and Z, extruded from x0 along +X by w."""
    sk(name, x0, "YZ"); add("sketch.line", closed=True, points=[[y, z] for y, z in pts]); add("sketch.finish")
    ext(name, w, op=op, target=target)

# ============ housing =========================================================================================
cur[0] = "housing"
sk("Flange", "-fl_t"); box("-fl_hw", "fl_hw", "-fl_hw", "fl_hw"); add("sketch.finish"); ext("Flange", "fl_t", body="Housing")
sk("Body", "z_fb"); box("-hw_o", "hw_o", "-hw_o", "hw_o"); add("sketch.finish"); ext("Body", "-fl_t - z_fb", target="Housing")
sk("Bore", "z_ft"); box("-bore_hw", "bore_hw", "-bore_hw", "bore_hw"); add("sketch.finish"); ext("Bore", "-z_ft", op="cut", target="Housing")
sk("Pedestal", "z_ft"); circ("0 mm", "0 mm", "ped_d"); add("sketch.finish"); ext("Pedestal", "ped_h", target="Housing")
sk("Lower Guide", "z_sb"); circ("0 mm", "0 mm", "guide_d"); add("sketch.finish"); ext("Lower Guide", "guide_h", target="Housing")
for s, nm in [("", "+X"), ("-", "-X")]:
    x0, x1 = (f"bore_hw - 0.1 mm", "hw_o + 0.1 mm") if s == "" else ("-hw_o - 0.1 mm", "-bore_hw + 0.1 mm")
    sk(f"Hook Window {nm}", "z_wb"); box(x0, x1, "-win_hw", "win_hw"); add("sketch.finish")
    ext(f"Hook Window {nm}", "z_wt - z_wb", op="cut", target="Housing")
for s, nm in [("", "+Y"), ("-", "-Y")]:
    y0, y1 = ("bore_hw - 0.1 mm", "ch_y") if s == "" else ("-ch_y", "-bore_hw + 0.1 mm")
    sk(f"Bump Channel {nm}", "z_cb"); box("-ch_hw", "ch_hw", y0, y1); add("sketch.finish")
    ext(f"Bump Channel {nm}", "-z_cb", op="cut", target="Housing")
    yb, yt = (f"{s}ch_y", f"{s}(ch_y - ridge_p)")
    prism_yz(f"Detent Ridge {nm}", [[yb, "z_rc - bump_hh"], [yt, "z_rc"], [yb, "z_rc + bump_hh"]], "-ch_hw", "2 * ch_hw", "join", "Housing")
cur[0] = None

# ============ plunger =========================================================================================
cur[0] = "plunger"
sk("Cap", "travel"); box("-cap_hw", "cap_hw", "-cap_hw", "cap_hw"); add("sketch.finish"); ext("Cap", "cap_t", body="Plunger")
sk("Tube", "z_tb"); box("-tube_hw", "tube_hw", "-tube_hw", "tube_hw"); box("-(tube_hw - tube_wt)", "tube_hw - tube_wt", "-(tube_hw - tube_wt)", "tube_hw - tube_wt")
add("sketch.finish"); ext("Tube", "tube_l", target="Plunger")
sk("Upper Guide", "travel - guide_h"); circ("0 mm", "0 mm", "guide_d"); add("sketch.finish"); ext("Upper Guide", "guide_h", target="Plunger")
for wall in ("X", "Y"):
    sk(f"Slits {wall}", "z_tb")
    for s in ("", "-"):
        for a in ("", "-"):
            across = (f"{s}(tube_hw - tube_wt - 0.1 mm)", f"{s}(tube_hw + 0.1 mm)")
            along = (f"{a}(arm_w / 2)", f"{a}(arm_w / 2 + slit_w)")
            if wall == "X": box(*across, *along)   # beside the +/-X arms, through the X walls
            else: box(*along, *across)              # beside the +/-Y arms, through the Y walls
    add("sketch.finish"); ext(f"Slits {wall}", "slit_l", op="cut", target="Plunger")
for s, nm in [("", "+X"), ("-", "-X")]:
    xo, xp = f"{s}tube_hw", f"{s}(tube_hw + hook_p)"
    prism_xz(f"Snap Hook {nm}", [[xo, "z_tb"], [xp, "z_tb + hook_lead"], [xp, "z_tb + hook_h"], [xo, "z_tb + hook_h"]], "-arm_w / 2", "arm_w", "join", "Plunger")
for s, nm in [("", "+Y"), ("-", "-Y")]:
    yo, yp = f"{s}tube_hw", f"{s}(tube_hw + bump_p)"
    prism_yz(f"Detent Bump {nm}", [[yo, "z_bc - bump_hh"], [yp, "z_bc"], [yo, "z_bc + bump_hh"]], "-arm_w / 2", "arm_w", "join", "Plunger")
add("solid.move", bodies=["Plunger"], translate=["0 mm", "0 mm", "-press * travel"], name="Press")
cur[0] = None

PF = {"Housing": [8, 8, 0], "Plunger": [0, 6, 6]}
for body, pt in PF.items(): add("body.print_face", body=body, point=pt)
add("inspect.interference")
out = sys.argv[1] if len(sys.argv) > 1 else "build.json"
here = os.path.dirname(os.path.abspath(out))
json.dump({"commands": c}, open(out, "w"), indent=1)
x = [k for k in c if k["command"] not in ("inspect.interference", "body.print_face")]
x.append({"command": "solid.move", "params": {"bodies": ["Plunger"], "translate": ["0 mm", "0 mm", "20 mm"], "name": "Explode Plunger"}})
json.dump({"commands": x}, open(out.replace("build.json", "exploded-build.json"), "w"), indent=1)
os.makedirs(os.path.join(here, "subassemblies"), exist_ok=True)
for name, cmds in SUB.items():
    json.dump({"commands": PARAMS + cmds}, open(os.path.join(here, "subassemblies", f"{name}.build.json"), "w"), indent=1)
os.makedirs(os.path.join(here, "poses"), exist_ok=True)
base = [k for k in c if k["command"] not in ("body.print_face",)]
for nm, v in [("rest", "0"), ("click", "0.5"), ("stop", "1")]:
    json.dump({"commands": base + [{"command": "parameters.change", "params": {"name": "press", "expression": v}}, {"command": "inspect.interference"}]},
              open(os.path.join(here, "poses", f"{nm}.build.json"), "w"), indent=1)
