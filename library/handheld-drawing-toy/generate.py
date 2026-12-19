"""Writes build.json, exploded-build.json and the subassembly scripts for handheld-drawing-toy. Edit this, not those.

A two-knob drawing toy held in landscape: a 2.4 in TFT FeatherWing in the middle of the face, a rotary encoder
under a knob at each lower corner, a pushbutton (clear) at the top left and a toggle (pen up or down) at the top
right. A LiPo battery lies in the bottom shell under the Feather. The two shells close with four cantilever snap
latches (the snap-fit-latch arm and hook), and the knobs are knob-on-shaft knobs.

Every control is placed from the display's size, and both the control and its opening in the face come from the
same placement parameters, so a bigger or smaller display moves each control and its opening together.

World frame: X across the face (landscape), Y up the face, Z through the toy; origin at the display's centre in
plan; Z = 0 at the bottom of the bottom shell, the face on top.
"""
import json, sys, os

c = []
SUB = {"top-shell": [], "bottom-shell": [], "knobs": []}
cur = [None]
PARAMS = []
def add(cmd, **p):
    k = {"command": cmd, "params": p}; c.append(k)
    if cur[0]: SUB[cur[0]].append(k)
def par(n, e, cm, **kw):
    k = {"command": "parameters.add", "params": dict(name=n, expression=e, comment=cm, **kw)}; c.append(k); PARAMS.append(k)

# --- display: the parameters the display-size test changes. Defaults: Adafruit 2.4 in TFT FeatherWing (3315) --------
P = [
 ("wing_l", "64.77 mm", "Display board length, landscape: 2.55 in on the TFT FeatherWing V2 fab print. The module and active area keep their margins from it. Range 58 to 75 mm.", True),
 ("wing_w", "52.58 mm", "Display board width, landscape: 2.07 in on the fab print. Range 46 to 60 mm.", True),
# --- the toy -------------------------------------------------------------------------------------------------
 ("wall", "2 mm", "Shell wall thickness. Range 1.8 to 3 mm.", False),
 ("floor_t", "2.5 mm", "Bottom shell floor thickness. Range 2 to 3 mm.", False),
 ("face_t", "2 mm", "Face thickness: the encoder's 5 mm bushing takes the face and its 2 mm nut. Range 1.6 to 2.5 mm.", True),
 ("corner_r", "8 mm", "Outside corner radius in plan. Range 5 to 12 mm.", True),
 ("side_gap", "4 mm", "Gap from the display board to each knob. Range 3 to 8 mm.", False),
 ("edge", "5 mm", "Face margin outside the knobs. Range 4 to 8 mm.", False),
 ("end_gap", "2.5 mm", "Gap from the display board's long edges to the inside walls. Range 1.5 to 4 mm.", False),
 ("win_margin", "1 mm", "Display window margin round the active area. Range 0.5 to 2 mm.", False),
 ("ctrl_clear", "0.2 mm", "Radial gap round each control's bushing in its hole. Range 0.1 to 0.4 mm.", True),
 ("batt_clear", "0.5 mm", "Gap round the battery in its cradle. Range 0.3 to 1 mm.", False),
 ("batt_gap", "1 mm", "Gap from the battery's top to the Feather above it. Range 0.5 to 2 mm.", False),
 ("post_od", "4.5 mm", "Display post diameter, kept off the display module. Range 4 to 4.75 mm.", False),
 ("pin_clear", "0.2 mm", "Radial gap round each display pin. Range 0.1 to 0.3 mm.", False),
 ("pin_proud", "1 mm", "How far each pin passes the display board. Range 0.8 to 1.5 mm.", False),
 ("clamp_gap", "0.2 mm", "Gap from each bottom post to the display board. Range 0 to 0.5 mm.", True),
 ("latch_w", "8 mm", "Latch arm width. Range 6 to 10 mm.", False),
 ("beam_len", "10 mm", "Free arm length, parting plane to the hook's retention face. Range 8 to 12 mm.", True),
 ("beam_t", "1.8 mm", "Arm thickness. Range 1.5 to 2.2 mm.", True),
 ("hook_depth", "0.8 mm", "Hook undercut, outward through the window. Range 0.6 to 1.2 mm.", True),
 ("lead_in_angle", "30 deg", "Hook lead-in face from the arm axis. Range 20 to 40 deg.", False),
 ("slot_clear", "0.3 mm", "Gap between each arm and the top shell's wall and window. Range 0.2 to 0.4 mm.", True),
 ("snap_gap", "0.2 mm", "Vertical play between the hook and the window's lower edge. Range 0.1 to 0.4 mm.", False),
]
for n, e, cm, f in P: par(n, e, cm, favorite=f)
for n, e, cm in [
 ("hole_in", "2.413 mm", "Display mounting holes in from each edge: (2.55 - 2.36)/2 and (2.07 - 1.88)/2 in on the fab print."),
 ("wing_t", "1.6 mm", "Display board thickness (assumed)."), ("wing_hole_d", "2.5 mm", "Display mounting hole diameter (assumed: not on the fab print)."),
 ("mod_margin_l", "4.51 mm", "Display board length less the module's: 64.77 - 60.26 (fab print, module spec 42.72 x 60.26 mm)."),
 ("mod_margin_w", "9.86 mm", "Display board width less the module's: 52.58 - 42.72."),
 ("act_margin_l", "11.3 mm", "Module length less the active area's: 60.26 - 48.96 (module spec)."),
 ("act_margin_w", "6 mm", "Module width less the active area's: 42.72 - 36.72 (module spec)."),
 ("mod_t", "4.5 mm", "Display module above the board: the module's 3.5 mm plus 1 mm (assumed)."),
 ("feather_h", "10 mm", "Feather and its headers below the display board (assumed)."),
 ("batt_l", "62 mm", "Battery length: Adafruit 258, 34 x 62 x 5 mm."), ("batt_w", "34 mm", "Battery width (Adafruit 258)."), ("batt_t", "5 mm", "Battery thickness (Adafruit 258)."),
 ("enc_bush", "7 mm", "Encoder bushing, M7 (Bourns PEC11R datasheet)."), ("enc_shaft", "6 mm", "Encoder shaft diameter (PEC11R)."),
 ("enc_shaft_l", "15 mm", "Encoder shaft length from the mounting face, 15 mm version (PEC11R; Adafruit 377 is PEC11-4215F)."),
 ("enc_body_x", "12.5 mm", "Encoder body (PEC11R drawing; which side is which is assumed)."), ("enc_body_y", "13.4 mm", "Encoder body (PEC11R drawing)."),
 ("enc_body_h", "6.5 mm", "Encoder body depth below the panel (assumed)."),
 ("btn_d", "16 mm", "Pushbutton panel size: Adafruit 1503, 16 mm panel mount."), ("btn_body_d", "15.56 mm", "Pushbutton body below the panel (Adafruit 1503 shaft dimensions)."),
 ("btn_body_h", "18.7 mm", "Pushbutton body length below the panel (Adafruit 1503)."), ("btn_bezel_d", "18 mm", "Pushbutton bezel (Adafruit 1503 max dimensions)."),
 ("tog_d", "6 mm", "Toggle bushing: Adafruit 3221 fits a 6 mm hole."), ("tog_body_x", "13.1 mm", "Toggle body (Adafruit 3221)."), ("tog_body_y", "12 mm", "Toggle body (Adafruit 3221)."),
 ("tog_body_h", "15 mm", "Toggle body below the panel (assumed)."),
 ("knob_d", "24 mm", "Knob diameter (knob-on-shaft default)."), ("knob_h", "16 mm", "Knob height (knob-on-shaft default)."),
 ("flutes", "12", "Knob grip flutes (knob-on-shaft default)."), ("flute_d", "3 mm", "Flute diameter (knob-on-shaft)."),
 ("flat_depth", "1.5 mm", "Shaft D-flat depth (knob-on-shaft; check your encoder)."), ("bore_clear", "0.2 mm", "Knob bore clearance (knob-on-shaft)."),
 ("engage", "8 mm", "Shaft inside the knob (knob-on-shaft)."), ("nut_clear_d", "14 mm", "Knob recess over the panel nut (knob-on-shaft)."),
 ("nut_clear_h", "3 mm", "Knob recess depth (knob-on-shaft)."), ("ptr_w", "1.5 mm", "Pointer groove (knob-on-shaft)."), ("ptr_l", "6 mm", "Pointer groove (knob-on-shaft)."),
 ("ptr_d", "1 mm", "Pointer groove (knob-on-shaft)."), ("ptr_edge", "2 mm", "Pointer groove (knob-on-shaft)."),
 ("hook_land", "0.6 mm", "Flat land on the hook (snap-fit-latch)."), ("rib_t", "1.2 mm", "Battery cradle rib thickness."), ("rib_h", "2.5 mm", "Battery cradle rib height."),
]: par(n, e, "Fixed constant: " + cm, **({"unit": ""} if n == "flutes" else {}))

D = [
 ("mod_l", "wing_l - mod_margin_l", "Display module length, centred on the board (assumed)."), ("mod_w", "wing_w - mod_margin_w", "Display module width."),
 ("act_l", "mod_l - act_margin_l", "Active area length, centred on the module (assumed)."), ("act_w", "mod_w - act_margin_w", "Active area width."),
 ("enc_x", "wing_l/2 + side_gap + knob_d/2", "Encoder and knob centres, either side."), ("enc_y", "-wing_w/2 + knob_d/2", "Encoder centres, level with the display board's lower edge."),
 ("btn_x", "-enc_x", "Pushbutton centre X, top left."), ("btn_y", "wing_w/2 - btn_bezel_d/2", "Pushbutton centre Y."),
 ("tog_x", "enc_x", "Toggle centre X, top right."), ("tog_y", "wing_w/2 - tog_body_y/2", "Toggle centre Y."),
 ("half_l", "enc_x + knob_d/2 + edge", "Outside half-length."), ("half_w", "wing_w/2 + end_gap + wall", "Outside half-width."),
 ("in_r", "corner_r - wall", "Inside corner radius."),
 
 ("z_wb", "floor_t + batt_t + batt_gap + feather_h", "Display board underside."), ("z_wt", "z_wb + wing_t", "Display board top."),
 ("z_fu", "z_wt + mod_t + 0.3 mm", "Face underside."), ("z_ft", "z_fu + face_t", "Face top."),
 ("hx", "wing_l/2 - hole_in", "Display holes X."), ("hy", "wing_w/2 - hole_in", "Display holes Y."),
 ("pin_d", "wing_hole_d - 2*pin_clear", "Display pin diameter."),
 ("bore_r", "(enc_shaft + bore_clear)/2", "Knob bore radius."), ("flat_y", "bore_r - flat_depth", "Knob bore flat."),
 ("bore_top", "nut_clear_h + engage", "Knob bore end above the knob's bottom."),
 ("knob_z", "z_fu + enc_shaft_l - bore_top + 0.5 mm", "Knob bottom: the shaft ends 0.5 mm short of the bore's end."),
 ("flute_a", "90 deg + 180 deg / flutes", "First flute angle (knob-on-shaft)."),
 ("y_in", "half_w - wall", "Inside long wall face, |Y|."), ("x_in", "half_l - wall", "Inside end wall face, |X|: the latches sit here, at Y = 0, clear of the controls."),
 ("z_part", "z_fu - (beam_len + hook_land + hook_depth/tan(lead_in_angle) + 0.3 mm) - 1 mm", "Parting plane, set so each latch arm and its window end 1 mm under the face."),
 ("bot_h", "z_part - floor_t", "Bottom shell wall height above the floor."),
 ("z_ret", "z_part + beam_len", "Hook retention face."), ("z_tip", "z_ret + hook_land + hook_depth/tan(lead_in_angle)", "Arm tip."),
 ("engagement", "hook_depth - slot_clear", "For checking: hook overlap on the window's lower edge."),
 ("insert_strain_pct", "150 * beam_t * hook_depth / beam_len^2", "For checking: peak root strain in percent as the wall rides over the hook, 1.5*t*y/L^2 (snap-fit-latch)."),
]
for n, e, cm in D: par(n, e, "Derived: " + cm)

def sk(name, z=None, plane="XY"): add("sketch.create", plane=plane, name=name, **({"offset": z} if z else {}))
def rrect(xh, yh, r): add("sketch.rectangle.rounded", p0=[f"-({xh})", f"-({yh})"], p1=[xh, yh], radius=r)
def rect(cx, cy, w, h): add("sketch.rectangle.two_point", p0=[f"({cx}) - ({w})/2", f"({cy}) - ({h})/2"], p1=[f"({cx}) + ({w})/2", f"({cy}) + ({h})/2"])
HOLES = [(x, y) for x in ("-hx", "hx") for y in ("-hy", "hy")]

# ============ bottom shell ==============================================================================
cur[0] = "bottom-shell"
sk("Bottom Outline"); rrect("half_l", "half_w", "corner_r"); add("sketch.finish")
add("solid.extrude", sketch="Bottom Outline", distance="z_part", name="Bottom Block", body_name="Bottom Shell")
sk("Bottom Cavity", "z_part"); rrect("half_l - wall", "y_in", "in_r"); add("sketch.finish")
add("solid.extrude", sketch="Bottom Cavity", distance="bot_h", direction="negative", operation="cut", targets=["Bottom Shell"], name="Bottom Cavity")
sk("Battery Cradle", "floor_t")
rect(0, 0, "batt_l + 2*batt_clear + 2*rib_t", "batt_w + 2*batt_clear + 2*rib_t")
add("sketch.finish")
add("solid.extrude", sketch="Battery Cradle", distance="rib_h", operation="join", targets=["Bottom Shell"], name="Battery Cradle")
sk("Battery Pocket", "floor_t + rib_h"); rect(0, 0, "batt_l + 2*batt_clear", "batt_w + 2*batt_clear"); add("sketch.finish")
add("solid.extrude", sketch="Battery Pocket", distance="rib_h", direction="negative", operation="cut", targets=["Bottom Shell"], name="Battery Pocket")
sk("Clamp Posts", "floor_t")
for x, y in HOLES: add("sketch.circle.center", center=[x, y], diameter="post_od")
add("sketch.finish")
add("solid.extrude", sketch="Clamp Posts", distance="z_wb - clamp_gap - floor_t", operation="join", targets=["Bottom Shell"], name="Clamp Posts")
for i, (x, y) in enumerate(HOLES):
    add("solid.hole", position=[x, y, "z_wb - clamp_gap"], diameter="wing_hole_d", depth="pin_proud - clamp_gap + 0.5 mm", type="simple", name=f"Pin Bore {i+1}", targets=["Bottom Shell"])
# latch arms (snap-fit-latch arm and hook), one on each end wall at Y = 0, rising from a tab inside the wall;
# each hook points outward through a window in the top shell's end wall
for i, sgn in enumerate((-1, 1)):
    o = (lambda v: f"-({v})") if sgn < 0 else (lambda v: f"({v})")
    sk(f"Latch Tab {i+1}", "z_part - 3 mm")
    add("sketch.rectangle.two_point", p0=[o("x_in"), "-latch_w/2"], p1=[o("x_in - slot_clear - beam_t"), "latch_w/2"])
    add("sketch.finish")
    add("solid.extrude", sketch=f"Latch Tab {i+1}", distance="3 mm", operation="join", targets=["Bottom Shell"], name=f"Latch Tab {i+1}")
    pts = [["x_in - slot_clear - beam_t", "z_part"], ["x_in - slot_clear", "z_part"], ["x_in - slot_clear", "z_ret"], ["x_in - slot_clear + hook_depth", "z_ret"],
           ["x_in - slot_clear + hook_depth", "z_ret + hook_land"], ["x_in - slot_clear", "z_tip"], ["x_in - slot_clear - beam_t", "z_tip"]]
    # XZ plane at Y = 0: sketch x = world X, sketch y = world -Z
    sk(f"Latch Arm {i+1}", None, "XZ")
    add("sketch.line", closed=True, points=[[o(x), f"-({z})"] for x, z in pts])
    add("sketch.finish")
    add("solid.extrude", sketch=f"Latch Arm {i+1}", distance="latch_w", direction="symmetric", operation="join", targets=["Bottom Shell"], name=f"Latch Arm {i+1}")

# ============ top shell =================================================================================
cur[0] = "top-shell"
sk("Top Outline", "z_part"); rrect("half_l", "half_w", "corner_r"); add("sketch.finish")
add("solid.extrude", sketch="Top Outline", distance="z_ft - z_part", name="Top Block", body_name="Top Shell")
sk("Top Cavity", "z_part"); rrect("half_l - wall", "y_in", "in_r"); add("sketch.finish")
add("solid.extrude", sketch="Top Cavity", distance="z_fu - z_part", operation="cut", targets=["Top Shell"], name="Top Cavity")
sk("Display Posts", "z_wt")
for x, y in HOLES: add("sketch.circle.center", center=[x, y], diameter="post_od")
add("sketch.finish")
add("solid.extrude", sketch="Display Posts", distance="z_fu - z_wt", operation="join", targets=["Top Shell"], name="Display Posts")
sk("Display Pins", "z_wt")
for x, y in HOLES: add("sketch.circle.center", center=[x, y], diameter="pin_d")
add("sketch.finish")
add("solid.extrude", sketch="Display Pins", distance="wing_t + pin_proud", direction="negative", operation="join", targets=["Top Shell"], name="Display Pins")
sk("Face Openings", "z_ft")
rect(0, 0, "act_l + 2*win_margin", "act_w + 2*win_margin")
add("sketch.circle.center", center=["-enc_x", "enc_y"], diameter="enc_bush + 2*ctrl_clear")
add("sketch.circle.center", center=["enc_x", "enc_y"], diameter="enc_bush + 2*ctrl_clear")
add("sketch.circle.center", center=["btn_x", "btn_y"], diameter="btn_d + 2*ctrl_clear")
add("sketch.circle.center", center=["tog_x", "tog_y"], diameter="tog_d + 2*ctrl_clear")
add("sketch.finish")
add("solid.extrude", sketch="Face Openings", distance="face_t + 1 mm", direction="negative", operation="cut", targets=["Top Shell"], name="Face Openings")
for i, sgn in enumerate((-1, 1)):
    # YZ plane: sketch x = world Y, sketch y = world Z, normal +X; cut in toward the end wall
    sk(f"Latch Window {i+1}", "-(half_l + 1 mm)" if sgn < 0 else "(half_l + 1 mm)", "YZ")
    rect("0 mm", "(z_ret - snap_gap + z_tip + 0.3 mm)/2", "latch_w + 2*slot_clear", "z_tip + 0.3 mm - (z_ret - snap_gap)")
    add("sketch.finish")
    add("solid.extrude", sketch=f"Latch Window {i+1}", distance="wall + 2 mm", operation="cut", targets=["Top Shell"], name=f"Latch Window {i+1}",
        **({"direction": "negative"} if sgn > 0 else {}))

# ============ knobs (knob-on-shaft) ======================================================================
cur[0] = "knobs"
for side, sx in (("Left", "-enc_x"), ("Right", "enc_x")):
    b = f"Knob {side}"
    X = lambda v: f"{sx} + ({v})"; Y = lambda v: f"enc_y + ({v})"
    sk(f"{b} Outline", "knob_z"); add("sketch.circle.center", center=[sx, "enc_y"], diameter="knob_d"); add("sketch.finish")
    add("solid.extrude", sketch=f"{b} Outline", distance="knob_h", name=f"{b} Body", body_name=b)
    sk(f"{b} Flute", "knob_z"); add("sketch.circle.center", center=[X("knob_d/2*cos(flute_a)"), Y("knob_d/2*sin(flute_a)")], diameter="flute_d"); add("sketch.finish")
    add("solid.extrude", sketch=f"{b} Flute", distance="knob_h", operation="cut", targets=[b], name=f"{b} Flute")
    add("solid.pattern.circular", features=[f"{b} Flute"], axis={"origin": [sx, "enc_y", "0 mm"], "dir": [0, 0, 1]}, count="flutes", name=f"{b} Flutes")
    sk(f"{b} Bore", "knob_z"); add("sketch.circle.center", center=[sx, "enc_y"], radius="bore_r"); add("sketch.finish")
    add("solid.extrude", sketch=f"{b} Bore", distance="bore_top", operation="cut", targets=[b], name=f"{b} Bore")
    sk(f"{b} Flat Key", "knob_z")
    add("sketch.line", closed=True, points=[[X("-bore_r - 0.5 mm"), Y("flat_y")], [X("bore_r + 0.5 mm"), Y("flat_y")], [X("bore_r + 0.5 mm"), Y("bore_r + 0.5 mm")], [X("-bore_r - 0.5 mm"), Y("bore_r + 0.5 mm")]])
    add("sketch.finish")
    add("solid.extrude", sketch=f"{b} Flat Key", distance="bore_top", operation="join", targets=[b], name=f"{b} Flat Key")
    sk(f"{b} Nut Recess", "knob_z"); add("sketch.circle.center", center=[sx, "enc_y"], diameter="nut_clear_d"); add("sketch.finish")
    add("solid.extrude", sketch=f"{b} Nut Recess", distance="nut_clear_h", operation="cut", targets=[b], name=f"{b} Nut Recess")
    sk(f"{b} Pointer", "knob_z + knob_h")
    add("sketch.line", closed=True, points=[[X("-ptr_w/2"), Y("knob_d/2 - ptr_edge - ptr_l")], [X("ptr_w/2"), Y("knob_d/2 - ptr_edge - ptr_l")], [X("ptr_w/2"), Y("knob_d/2 - ptr_edge")], [X("-ptr_w/2"), Y("knob_d/2 - ptr_edge")]])
    add("sketch.finish")
    add("solid.extrude", sketch=f"{b} Pointer", distance="ptr_d", direction="negative", operation="cut", targets=[b], name=f"{b} Pointer")
cur[0] = None

# print faces picked at the default positions; each keeps its face as parameters change
add("body.print_face", body="Bottom Shell", point=[0, 25, 0])               # floor
add("body.print_face", body="Top Shell", point=[0, 25, 26.9])               # face, printed face down
add("body.print_face", body="Knob Left", point=[-48.385, -20.29, 45.4])     # knob top, as knob-on-shaft
add("body.print_face", body="Knob Right", point=[48.385, -20.29, 45.4])
add("inspect.interference")
out = sys.argv[1] if len(sys.argv) > 1 else "build.json"
here = os.path.dirname(os.path.abspath(out))
json.dump({"commands": c}, open(out, "w"), indent=1)
x = [k for k in c if k["command"] != "inspect.interference"]
def mv(bodies, t): x.append({"command": "solid.move", "params": {"bodies": bodies, "translate": t, "name": "Explode " + bodies[0]}})
mv(["Top Shell"], [0, 0, 30]); mv(["Knob Left"], [0, 0, 55]); mv(["Knob Right"], [0, 0, 55])
json.dump({"commands": x}, open(out.replace("build.json", "exploded-build.json"), "w"), indent=1)
os.makedirs(os.path.join(here, "subassemblies"), exist_ok=True)
for name, cmds in SUB.items():
    json.dump({"commands": PARAMS + cmds}, open(os.path.join(here, "subassemblies", f"{name}.build.json"), "w"), indent=1)
