"""Writes build.json (and exploded-build.json) for over-ear-headphones. Edit this, not build.json.

Coordinates: X across the head (right ear at +X), Y front to back (+Y forward), Z up. Z = 0 is the
ear-canal height and the cup pivot axis; X = 0 is the head centre plane. Every cup-side part is built
twice with a side sign (R = +1, L = -1), so the two sides share every parameter.
"""
import json, math, sys
c = []
def add(cmd, **p): c.append({"command": cmd, "params": p})

# name, expression, comment (with range), favorite
P = [
 # ---- the head and ear (sizes the product must fit)
 ("head_w", "152 mm", "Head breadth at ear height. ANSUR II head breadth runs 140 (5th, women) to 163 (95th, men). Range 138 to 165 mm.", True),
 ("head_h", "125 mm", "ASSUMPTION: height of the crown above the ear canal. No sourced value was read. Range 110 to 140 mm.", True),
 ("ear_len", "72 mm", "Ear length the cup is sized for: ANSUR II men 95th percentile 72 mm. Range 60 to 76 mm.", True),
 ("ear_br", "41 mm", "Ear breadth the cup is sized for: ANSUR II men 95th percentile 41 mm. Range 36 to 45 mm.", True),
 ("ear_clear", "5 mm", "Clear space around the ear on every side. ASSUMPTION. Range 4 to 8 mm.", False),
 ("top_clear", "8 mm", "Gap between the crown and the underside of the headband. ASSUMPTION. Range 5 to 15 mm.", False),
 # ---- the driver (bought): Ole Wolff OWR-4009T-38E, 40.00 mm round, 9.10 mm max seated height
 ("drv_d", "40 mm", "Driver diameter. Ole Wolff OWR-4009T-38E, 40.00 mm. Range 38 to 42 mm.", True),
 ("drv_h", "9.1 mm", "Driver seated height, maximum. Ole Wolff OWR-4009T-38E, 9.10 mm. Range 8 to 11 mm.", True),
 ("drv_clear", "0.3 mm", "Diametral clearance of the driver in its pocket. Take it from the fit-test-coupon. Range 0.2 to 0.5 mm.", True),
 ("drv_lip", "2 mm", "How far the retainer ring covers the driver rim. Range 1.5 to 3 mm.", False),
 # ---- cup and pad
 ("cup_wall", "4.5 mm", "Cup wall; must hold the pad groove. Range 4 to 6 mm.", False),
 ("cav_d", "10 mm", "Depth of the ear cavity in the cup, behind the pad. ASSUMPTION. Range 8 to 16 mm.", True),
 ("back_t", "3 mm", "Cup back wall behind the driver. Range 2.4 to 5 mm.", False),
 ("pad_t", "14 mm", "Pad thickness, head to cup rim. Range 10 to 22 mm.", True),
 ("tong_w", "1.6 mm", "Width of the pad tongue ring. Range 1.2 to 2.4 mm.", False),
 ("pad_lip", "3 mm", "Length of the pad tongue in the cup groove. Range 2.5 to 4 mm.", False),
 ("pad_fit", "0.1 mm", "Radial clearance of the pad tongue in the cup groove (use 0 or a little negative for TPU). Take it from the fit-test-coupon. Range -0.1 to 0.3 mm.", True),
 ("vent_d", "6 mm", "Vent hole in the cup back. Range 3 to 8 mm.", False),
 ("cable_d", "3.5 mm", "Driver wire passage through the cup top. Range 3 to 5 mm.", False),
 ("ret_t", "5 mm", "Retainer ring thickness (holds a counterbored M3 screw). Range 4.5 to 7 mm.", False),
 ("swivel_angle", "0 deg", "Pose: cup swivel about the pivot axis (Y). Range -swivel_max to swivel_max.", True),
 ("swivel_max", "12 deg", "Swivel the yoke leaves room for. Range 8 to 15 deg.", False),
 # ---- headband and slider
 ("band_t", "4 mm", "Headband thickness. Range 3 to 6 mm.", True),
 ("slider_off", "10 mm", "How far the slider axis sits outside the head. Range 8 to 16 mm.", True),
 ("slide_out", "8 mm", "Pose: slider length showing between the yoke and the headband block. Range 4 to 14 mm.", True),
 ("sl_w", "12 mm", "Slider width (Y). Range 10 to 16 mm.", False),
 ("sl_t", "4 mm", "Slider thickness (X). Range 3.5 to 5 mm.", False),
 ("sl_len", "36 mm", "Slider length above the yoke crossbar. Range 30 to 36 mm; keep sl_len - slide_out below blk_h - 2.4 mm - 1 mm.", False),
 ("sl_fit", "0.4 mm", "Diametral clearance of the slider in the headband channel. Take it from the fit-test-coupon. Range 0.2 to 0.6 mm.", True),
 ("blk_h", "36 mm", "Headband end block height. Range 36 to 45 mm.", False),
 ("blk_wall", "3 mm", "Block wall beside the channel (X). Range 2.4 to 5 mm.", False),
 # ---- yoke
 ("yoke_gap", "6 mm", "Gap between the cup top and the crossbar; at swivel_max the pad corner rises 4.3 mm, so keep it above 5 mm. Range 5 to 8 mm.", False),
 ("cross_t", "5 mm", "Crossbar thickness. Range 4.5 to 8 mm.", False),
 ("arm_t", "5 mm", "Yoke arm thickness. Range 4.5 to 8 mm.", False),
 ("arm_w", "24 mm", "Yoke arm width. Range 20 to 32 mm.", False),
 ("pad_h", "7 mm", "How far each pivot boss stands off the cup side. Range 7 to 10 mm.", False),
 ("pivot_gap", "0.5 mm", "Gap between a pivot boss and its yoke arm. Range 0.3 to 1 mm.", False),
 # ---- hardware (CNC Kitchen M3 table)
 ("insert_hole_d", "4 mm", "Hole for the M3 x 5.7 heat-set insert, D3. Range 3.8 to 4.4 mm.", False),
 ("insert_len", "5.7 mm", "Insert length. Range 5.5 to 6 mm.", False),
 ("insert_d", "4.6 mm", "Insert outside diameter, D1.", False),
 ("boss_wall", "2 mm", "Wall around an insert hole; maker's minimum 1.6 mm. Range 1.6 to 3 mm.", False),
 ("set_len", "8 mm", "Clamp screw length (M3 x 8). Keep at 8 mm.", False),
]
for n, e, cm, f in P: add("parameters.add", name=n, expression=e, comment=cm, favorite=f)
D = [
 ("insert_depth", "insert_len + 0.5 mm", "Derived: insert hole depth."),
 ("boss_od", "insert_hole_d + 2*boss_wall", "Derived: pivot boss diameter."),
 ("cav_l", "ear_len + 2*ear_clear", "Derived: ear cavity length (Z)."),
 ("cav_w", "ear_br + 2*ear_clear", "Derived: ear cavity width (Y)."),
 ("cup_l", "cav_l + 2*cup_wall", "Derived: cup outside length (Z)."),
 ("cup_w", "cav_w + 2*cup_wall", "Derived: cup outside width (Y)."),
 ("pocket_d", "drv_d + drv_clear", "Derived: driver pocket diameter."),
 ("pocket_depth", "drv_h + 0.2 mm", "Derived: driver pocket depth."),
 ("cup_ext", "cav_d + pocket_depth + back_t", "Derived: cup depth from rim to back."),
 ("x_head", "head_w/2", "Derived: X of the head surface at ear height."),
 ("x_rim", "x_head + pad_t", "Derived: X of the cup rim."),
 ("x_baf", "x_rim + cav_d", "Derived: X of the baffle face (driver front face)."),
 ("x_back", "x_rim + cup_ext", "Derived: X of the cup back."),
 ("x_c", "x_rim + cup_ext/2", "Derived: X of the cup pivot axis."),
 ("x_s", "x_head + slider_off", "Derived: X of the slider axis."),
 ("ret_pcd", "pocket_d/2 + 1.6 mm + insert_hole_d/2", "Derived: retainer screw radius from the driver axis."),
 ("ret_r", "pocket_d/2 + 1 mm", "Derived: retainer ring radius."),
 ("ret_ap", "drv_d/2 - drv_lip", "Derived: retainer aperture radius."),
 ("lug_r", "4 mm", "Retainer screw lug radius."),
 ("t_i", "(cup_wall - tong_w)/2", "Derived: offset of the pad tongue inner face from the cavity."),
 ("t_o", "t_i + tong_w", "Derived: offset of the pad tongue outer face from the cavity."),
 ("z_ct", "cup_l/2", "Derived: Z of the cup top."),
 ("z_yb", "z_ct + yoke_gap", "Derived: Z of the crossbar underside."),
 ("z_yt", "z_yb + cross_t", "Derived: Z of the crossbar top."),
 ("z_blk0", "z_yt + slide_out", "Derived: Z of the underside of the headband block."),
 ("z_end", "z_blk0 + blk_h", "Derived: Z where the headband ends."),
 ("chan_d", "blk_h - 2.4 mm", "Derived: depth of the slider channel in the block."),
 ("clamp_wall", "set_len", "Derived: block wall carrying the clamp screw (screw tip just reaches the slider)."),
 ("band_w", "sl_w + sl_fit + 2*clamp_wall", "Derived: headband width (Y)."),
 ("arm_in", "cup_w/2 + pad_h + pivot_gap", "Derived: Y of the inner face of each yoke arm."),
 ("arm_out", "arm_in + arm_t", "Derived: Y of the outer face of each yoke arm."),
 ("band_top", "head_h + top_clear + band_t/2", "Derived: height of the headband centre line at the crown."),
 ("band_R", "(x_s^2 + (band_top - z_end)^2)/(2*(band_top - z_end))", "Derived: headband centre-line radius: the arc through the crown and the slider axis at z_end."),
 ("band_zc", "band_top - band_R", "Derived: Z of the headband arc centre."),
 ("eng", "sl_len - slide_out", "Derived: how far the slider enters the channel."),
]
for n, e, cm in D: add("parameters.add", name=n, expression=e, comment=cm)

# ---------------------------------------------------------------- helpers
def X(sg, e): return f"({e})" if sg > 0 else f"-({e})"
def cyl(name, x0, r, L, axis, y="0 mm", z="0 mm", op="new", targets=None):
    kw = dict(base=[x0, y, z], axis=list(axis), radius=r, height=L, name=name)
    if op == "new": kw["body_name"] = name
    else: kw["operation"] = op; kw["targets"] = targets
    add("solid.cylinder", **kw)
def box(name, corner, l, w, h, op="new", targets=None):
    kw = dict(corner=corner, length=l, width=w, height=h, name=name)
    if op == "new": kw["body_name"] = name
    else: kw["operation"] = op; kw["targets"] = targets
    add("solid.box", **kw)
def xbox(name, sg, xa, xb, ya, yb, za, zb, op="new", targets=None):
    """Box over the X interval [xa, xb] on the + side, mirrored for sg = -1."""
    lo, hi = (xa, xb) if sg > 0 else (f"-({xb})", f"-({xa})")
    box(name, [lo, ya, za], f"({hi}) - ({lo})", f"({yb}) - ({ya})", f"({zb}) - ({za})", op, targets)
def xcyl(name, sg, xa, xb, r, y="0 mm", z="0 mm", op="new", targets=None):
    """Cylinder along X over [xa, xb], mirrored for sg = -1."""
    cyl(name, X(sg, xa), r, f"({xb}) - ({xa})", (sg, 0, 0), y, z, op, targets)
def stad(name, sg, xa, xb, l, w, off="0 mm"):
    """New body `name`: a stadium prism along X, length l (Z) and width w (Y), each grown by 2*off."""
    L, W = f"({l}) + 2*({off})", f"({w}) + 2*({off})"
    hl = f"(({L}) - ({W}))/2"
    xbox(name, sg, xa, xb, f"-({W})/2", f"({W})/2", f"-{hl}", hl)
    xcyl(name + " End Top", sg, xa, xb, f"({W})/2", z=hl, op="join", targets=[name])
    xcyl(name + " End Bottom", sg, xa, xb, f"({W})/2", z=f"-{hl}", op="join", targets=[name])
def stad_op(host, name, sg, xa, xb, l, w, off, op):
    stad(name, sg, xa, xb, l, w, off)
    add("solid.combine", target=host, tools=[name], operation=op, name=name + " " + op.title())
def hole_in(host, name, pos, d, direction, depth):
    add("solid.hole", position=pos, diameter=d, depth=depth, direction=direction, type="simple", name=name, targets=[host])
def cbhole(host, name, pos, direction, depth):
    add("solid.hole", position=pos, clearance="M3", fit="normal", head="ISO 4762", type="counterbore", direction=direction, depth=depth, name=name, targets=[host])
def insert_body(name, pos, direction):
    cyl(name, pos[0], "insert_d/2", "insert_len", direction, y=pos[1], z=pos[2])
    add("solid.hole", position=pos, diameter="3 mm", depth="insert_len", direction=direction, type="simple", name=name + " Bore", targets=[name])

SIDES = ((1, "R"), (-1, "L"))

# ================= headband: an arc (ring cut at z_end) with an end block on each side =================
cyl("Headband", "0 mm", "band_R + band_t/2", "band_w", (0, 1, 0), y="-band_w/2", z="band_zc")
cyl("Headband Inside", "0 mm", "band_R - band_t/2", "band_w + 2 mm", (0, 1, 0), y="-band_w/2 - 1 mm", z="band_zc", op="cut", targets=["Headband"])
box("Headband Trim", ["-(band_R + band_t) - 5 mm", "-band_w/2 - 1 mm", "band_zc - band_R - band_t - 5 mm"], "2*(band_R + band_t) + 10 mm", "band_w + 2 mm", "z_end - (band_zc - band_R - band_t - 5 mm)", op="cut", targets=["Headband"])
for sg, s in SIDES:
    xbox(f"Block {s}", sg, "x_s - (sl_t + sl_fit)/2 - blk_wall", "x_s + (sl_t + sl_fit)/2 + blk_wall", "-band_w/2", "band_w/2", "z_blk0", "z_end + 3 mm", op="join", targets=["Headband"])
for sg, s in SIDES:
    xbox(f"Channel {s}", sg, "x_s - (sl_t + sl_fit)/2", "x_s + (sl_t + sl_fit)/2", "-(sl_w + sl_fit)/2", "(sl_w + sl_fit)/2", "z_blk0 - 1 mm", "z_blk0 + chan_d", op="cut", targets=["Headband"])
    # clamp screw: insert in the +Y wall, pilot through to the channel
    hole_in("Headband", f"Clamp Insert Hole {s}", [X(sg, "x_s"), "band_w/2", "z_blk0 + blk_h/2"], "insert_hole_d", [0, -1, 0], "insert_depth")
    hole_in("Headband", f"Clamp Pilot {s}", [X(sg, "x_s"), "band_w/2 - insert_depth", "z_blk0 + blk_h/2"], "3.4 mm", [0, -1, 0], "clamp_wall - insert_depth + 1 mm")

# ================= cups, retainers, pads, drivers, yokes =================
for sg, s in SIDES:
    # ---- cup
    stad(f"Cup {s}", sg, "x_rim", "x_back", "cup_l", "cup_w")
    stad_op(f"Cup {s}", f"Ear Cavity {s}", sg, "x_rim - 1 mm", "x_baf", "cav_l", "cav_w", "0 mm", "cut")
    xcyl(f"Driver Pocket {s}", sg, "x_baf - 1 mm", "x_baf + pocket_depth", "pocket_d/2", op="cut", targets=[f"Cup {s}"])
    # pad groove in the rim: ring between offsets (t_i - pad_fit) and (t_o + pad_fit) from the cavity
    stad(f"Groove Outer {s}", sg, "x_rim - 1 mm", "x_rim + pad_lip", "cav_l", "cav_w", "t_o + pad_fit")
    stad(f"Groove Inner {s}", sg, "x_rim - 2 mm", "x_rim + pad_lip + 1 mm", "cav_l", "cav_w", "t_i - pad_fit")
    add("solid.combine", target=f"Groove Outer {s}", tools=[f"Groove Inner {s}"], operation="cut", name=f"Groove Ring {s}")
    add("solid.combine", target=f"Cup {s}", tools=[f"Groove Outer {s}"], operation="cut", name=f"Groove Cut {s}")
    # pivot bosses on the +Y and -Y sides, each with an insert hole in its end face
    for ys, yn in ((1, "F"), (-1, "B")):
        y0, y1 = (f"{'-' if ys < 0 else ''}(cup_w/2 - 1 mm)", f"{'-' if ys < 0 else ''}(cup_w/2 + pad_h)")
        cyl(f"Pivot Boss {s}{yn}", X(sg, "x_c"), "boss_od/2", "pad_h + 1 mm", (0, ys, 0), y=y0, op="join", targets=[f"Cup {s}"])
        hole_in(f"Cup {s}", f"Pivot Insert Hole {s}{yn}", [X(sg, "x_c"), y1, "0 mm"], "insert_hole_d", [0, -ys, 0], "insert_depth")
    # retainer insert holes in the baffle (top and bottom of the driver)
    for zs, zn in ((1, "T"), (-1, "B")):
        hole_in(f"Cup {s}", f"Retainer Insert Hole {s}{zn}", [X(sg, "x_baf"), "0 mm", f"{'-' if zs < 0 else ''}ret_pcd"], "insert_hole_d", [sg, 0, 0], "insert_depth")
    # vent through the back, wire passage out of the top
    xcyl(f"Vent {s}", sg, "x_baf + pocket_depth - 1 mm", "x_back + 1 mm", "vent_d/2", op="cut", targets=[f"Cup {s}"])
    cyl(f"Wire Passage {s}", X(sg, "x_baf + pocket_depth/2"), "cable_d/2", "z_ct + 1 mm - 14 mm", (0, 0, 1), y="10 mm", z="14 mm", op="cut", targets=[f"Cup {s}"])

    # ---- driver (bought, envelope)
    xcyl(f"Driver {s}", sg, "x_baf", "x_baf + drv_h", "drv_d/2")

    # ---- retainer ring: disc, two screw lugs, aperture
    xcyl(f"Retainer {s}", sg, "x_baf - ret_t", "x_baf", "ret_r")
    for zs, zn in ((1, "T"), (-1, "B")):
        xcyl(f"Retainer Lug {s}{zn}", sg, "x_baf - ret_t", "x_baf", "lug_r", z=f"{'-' if zs < 0 else ''}ret_pcd", op="join", targets=[f"Retainer {s}"])
    xcyl(f"Retainer Aperture {s}", sg, "x_baf - ret_t - 1 mm", "x_baf + 1 mm", "ret_ap", op="cut", targets=[f"Retainer {s}"])
    for zs, zn in ((1, "T"), (-1, "B")):
        cbhole(f"Retainer {s}", f"Retainer Screw Hole {s}{zn}", [X(sg, "x_baf - ret_t"), "0 mm", f"{'-' if zs < 0 else ''}ret_pcd"], [sg, 0, 0], "ret_t")

    # ---- pad: stadium cushion with the open ear cavity and a tongue into the cup groove
    stad(f"Pad {s}", sg, "x_head", "x_rim", "cup_l", "cup_w")
    stad_op(f"Pad {s}", f"Pad Opening {s}", sg, "x_head - 1 mm", "x_rim + 1 mm", "cav_l", "cav_w", "0 mm", "cut")
    stad(f"Tongue Outer {s}", sg, "x_rim - 1 mm", "x_rim + pad_lip", "cav_l", "cav_w", "t_o")
    stad(f"Tongue Inner {s}", sg, "x_rim - 2 mm", "x_rim + pad_lip + 1 mm", "cav_l", "cav_w", "t_i")
    add("solid.combine", target=f"Tongue Outer {s}", tools=[f"Tongue Inner {s}"], operation="cut", name=f"Tongue Ring {s}")
    add("solid.combine", target=f"Pad {s}", tools=[f"Tongue Outer {s}"], operation="join", name=f"Tongue Join {s}")

    # ---- yoke with its slider: crossbar, two arms with pivot holes, slider bar
    yoke = f"Yoke {s}"
    xbox(yoke, sg, "x_s - sl_t/2 - 3 mm", "x_c + arm_w/2", "-arm_out", "arm_out", "z_yb", "z_yt")
    xbox(f"Slider {s}", sg, "x_s - sl_t/2", "x_s + sl_t/2", "-sl_w/2", "sl_w/2", "z_yt - 1 mm", "z_yt + sl_len", op="join", targets=[yoke])
    for ys, yn in ((1, "F"), (-1, "B")):
        ya, yb = ("arm_in", "arm_out") if ys > 0 else ("-arm_out", "-arm_in")
        xbox(f"Arm {s}{yn}", sg, "x_c - arm_w/2", "x_c + arm_w/2", ya, yb, "0 mm", "z_yb + 1 mm", op="join", targets=[yoke])
        cyl(f"Arm End {s}{yn}", X(sg, "x_c"), "arm_w/2", "arm_t", (0, 1, 0), y=ya, op="join", targets=[yoke])
        cbhole(yoke, f"Pivot Screw Hole {s}{yn}", [X(sg, "x_c"), f"{'-' if ys < 0 else ''}arm_out", "0 mm"], [0, -ys, 0], "arm_t")

# ================= heat-set inserts (bought, envelopes) =================
for sg, s in SIDES:
    for ys, yn in ((1, "F"), (-1, "B")):
        insert_body(f"Pivot Insert {s}{yn}", [X(sg, "x_c"), f"{'-' if ys < 0 else ''}(cup_w/2 + pad_h)", "0 mm"], [0, -ys, 0])
    for zs, zn in ((1, "T"), (-1, "B")):
        insert_body(f"Retainer Insert {s}{zn}", [X(sg, "x_baf"), "0 mm", f"{'-' if zs < 0 else ''}ret_pcd"], [sg, 0, 0])
    insert_body(f"Clamp Insert {s}", [X(sg, "x_s"), "band_w/2", "z_blk0 + blk_h/2"], [0, -1, 0])

# ================= screws: SolidCraft ISO 4762 parts seated on each hole =================
# `at` takes numbers, so these are the default pose. Each pick sits on the clearance bore wall just under the
# counterbore floor (3.5 deep, bore radius 1.7), so the screw follows its hole afterwards.
N = dict(head_w=152, head_h=125, ear_len=72, ear_br=41, ear_clear=5, top_clear=8, drv_d=40, drv_h=9.1, drv_clear=0.3,
         cup_wall=4.5, cav_d=10, back_t=3, pad_t=14, ret_t=5, band_t=4, slider_off=10, slide_out=8, sl_w=12, sl_t=4,
         sl_len=36, sl_fit=0.4, blk_h=36, yoke_gap=6, cross_t=5, arm_t=5, arm_w=24, pad_h=7, pivot_gap=0.5, insert_len=5.7,
         insert_hole_d=4, set_len=8)
n = N
cav_l = n["ear_len"] + 2*n["ear_clear"]; cav_w = n["ear_br"] + 2*n["ear_clear"]
cup_l = cav_l + 2*n["cup_wall"]; cup_w = cav_w + 2*n["cup_wall"]
pocket_d = n["drv_d"] + n["drv_clear"]; pocket_depth = n["drv_h"] + 0.2
cup_ext = n["cav_d"] + pocket_depth + n["back_t"]
x_head = n["head_w"]/2; x_rim = x_head + n["pad_t"]; x_baf = x_rim + n["cav_d"]; x_back = x_rim + cup_ext
x_c = x_rim + cup_ext/2; x_s = x_head + n["slider_off"]
ret_pcd = pocket_d/2 + 1.6 + n["insert_hole_d"]/2
z_ct = cup_l/2; z_yb = z_ct + n["yoke_gap"]; z_yt = z_yb + n["cross_t"]; z_blk0 = z_yt + n["slide_out"]; z_end = z_blk0 + n["blk_h"]
clamp_wall = n["set_len"]; band_w = n["sl_w"] + n["sl_fit"] + 2*clamp_wall
arm_in = cup_w/2 + n["pad_h"] + n["pivot_gap"]; arm_out = arm_in + n["arm_t"]
BR = 1.7
for sg, s in SIDES:
    add("parts.insert", family="socket_head_cap_screw", size="M3", length=6, name=f"Retainer Screw {s}",
        at=[[round(sg*(x_baf - n["ret_t"] + 3.5 + 0.5), 4), round(BR, 3), round(z, 3)] for z in (ret_pcd, -ret_pcd)])
for sg, s in SIDES:
    add("parts.insert", family="socket_head_cap_screw", size="M3", length=8, name=f"Pivot Screw {s}",
        at=[[round(sg*x_c + BR, 4), round(arm_out - 3.5 - 0.5, 3), 0], [round(sg*x_c + BR, 4), -round(arm_out - 3.5 - 0.5, 3), 0]])
for sg, s in SIDES:
    add("parts.insert", family="socket_head_cap_screw", size="M3", length=8, name=f"Clamp Screw {s}",
        point=[round(sg*x_s, 4), round(band_w/2, 4), round(z_blk0 + n["blk_h"]/2, 4)], direction=[0, -1, 0], flip=True)

# ================= pose: cup swivel about the pivot axis (Y) =================
SCREWS = {"R": ["Body1", "Body1 (Retainer Screw R:2)"], "L": ["Body2", "Body2 (Retainer Screw L:2)"]}
CUPSET = lambda s: [f"Cup {s}", f"Driver {s}", f"Retainer {s}", f"Pad {s}", f"Retainer Insert {s}T", f"Retainer Insert {s}B", f"Pivot Insert {s}F", f"Pivot Insert {s}B", *SCREWS[s]]
for sg, s in SIDES:
    add("solid.move", bodies=CUPSET(s), origin=[X(sg, "x_c"), "0 mm", "0 mm"], axis=[0, 1, 0], angle=("-swivel_angle" if sg > 0 else "swivel_angle"), name=f"Swivel Cup {s}")

# the clamp screws are placed by point, so they do not follow the holes: move them with the slider axis and block
CLAMP = {"R": "Body5", "L": "Body6"}
for sg, s in SIDES:
    add("solid.move", bodies=[CLAMP[s]], translate=[X(sg, f"x_s - {x_s} mm"), "0 mm", f"z_blk0 + blk_h/2 - {round(z_blk0 + n['blk_h']/2, 4)} mm"], name=f"Follow Clamp Screw {s}")

# ================= print faces (default pose) =================
add("body.print_face", body="Headband", point=[0, round(-band_w/2, 3), n["head_h"] + n["top_clear"] + n["band_t"]/2])
for sg, s in SIDES:
    add("body.print_face", body=f"Cup {s}", point=[round(sg*x_back, 3), 0, -15])
    add("body.print_face", body=f"Retainer {s}", point=[round(sg*(x_baf - n["ret_t"]), 3), 0, 19.5])
    add("body.print_face", body=f"Pad {s}", point=[round(sg*x_head, 3), 0, round(cav_l/2 + 2, 3)])
    add("body.print_face", body=f"Yoke {s}", point=[round(sg*(x_c), 3), 0, round(z_yb, 3)])

# ================= interference: every overlap is declared =================
PRESS = []
for sg, s in SIDES:
    for yn in "FB": PRESS.append([f"Cup {s}", f"Pivot Insert {s}{yn}", "heat-set insert melts into its boss hole (D1 4.6 in D3 4.0)"])
    for zn in "TB": PRESS.append([f"Cup {s}", f"Retainer Insert {s}{zn}", "heat-set insert melts into its baffle hole (D1 4.6 in D3 4.0)"])
    PRESS.append(["Headband", f"Clamp Insert {s}", "heat-set insert melts into its block hole (D1 4.6 in D3 4.0)"])
add("inspect.interference", exclude_pairs=PRESS)
out = sys.argv[1] if len(sys.argv) > 1 else "build.json"
json.dump({"commands": c}, open(out, "w"), indent=1)

# ================= exploded preview: the same build, parts pulled apart =================
x = [k for k in c if k["command"] != "inspect.interference"]
def mv(bodies, t, nm): x.append({"command": "solid.move", "params": {"bodies": bodies, "translate": t, "name": "Explode " + nm}})
mv(["Headband", "Clamp Insert R", "Clamp Insert L", "Body5", "Body6"], [0, 0, 45], "Headband")
for sg, s in SIDES:
    mv([f"Pad {s}"], [-sg*50, 0, 0], f"Pad {s}")
    mv([f"Retainer {s}", *SCREWS[s]], [-sg*32, 0, 0], f"Retainer {s}")
    mv([f"Driver {s}"], [-sg*16, 0, 0], f"Driver {s}")
mv(["Yoke R", "Body3", "Body3 (Pivot Screw R:2)"], [28, 0, 40], "Yoke R")
mv(["Yoke L", "Body4", "Body4 (Pivot Screw L:2)"], [-28, 0, 40], "Yoke L")
json.dump({"commands": x}, open(out.replace("build.json", "exploded-build.json"), "w"), indent=1)
