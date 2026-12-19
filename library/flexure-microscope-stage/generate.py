"""Writes build.json, exploded-build.json and the subassembly scripts for flexure-microscope-stage. Edit this, not those.

A small transmitted-light microscope built round a printed flexure XY stage:
  xy-stage      Stage, Sample Table: the stage is one printed plate. A fixed outer frame, an X frame hung from it on
                four leaf flexures, and the platform hung from the X frame on four more. Two M3 x 10 push screws in
                heat-set inserts move it: one in the outer frame pushes the X frame, one in a boss on the X frame pushes
                the platform. The sample table sits on the platform on two pins and two screws and lifts the sample clear
                of the frames.
  optics        Optics Bridge, Optics Tube, Camera Cover: a bridge screwed under the outer frame holds the tube in a
                sliding bore with a clamp screw (focus). The tube carries the camera's own lens, reversed, in a seat at
                its top and the camera board in a pocket under a plate at its foot; the cover traps the board.
  illumination  LED Arm: a 5 mm LED on the optical axis, pointing down, on an arm screwed to the outer frame's +Y face.
  stand         Stand: four corner legs and a floor plate under the outer frame.
  electronics   Electronics Box, Electronics Lid: a separate box for the Raspberry Pi 4, beside the stand.

The optical axis is the datum: X = Y = 0 on the axis, Z = 0 at the sample surface (the platform's top). The stage,
optics and LED are all placed from there; the stand hangs below the frame and the electronics box sits beside the
stand, so changing either moves nothing on the optical axis.

World frame: X along the X push screw's axis (the screw at +X pushes towards -X), Y along the Y push screw's (at -Y,
pushing towards +Y), Z up.
"""
import json, sys, os

c = []
SUB = {"xy-stage": [], "optics": [], "illumination": [], "stand": [], "electronics": []}
cur = [None]
PARAMS = []
def add(cmd, **p):
    k = {"command": cmd, "params": p}; c.append(k)
    if cur[0]: SUB[cur[0]].append(k)
def par(n, e, cm, **kw):
    k = {"command": "parameters.add", "params": dict(name=n, expression=e, comment=cm, **kw)}; c.append(k); PARAMS.append(k)

P = [
 # stage
 ("pl_w", "40 mm", "Sample platform and table size (square). Range 40 to 56 mm.", True),
 ("ap_d", "14 mm", "Light aperture through the sample table's top skin. Range 10 to 18 mm.", False),
 ("stage_t", "6 mm", "Thickness of the moving plate: platform, X frame and flexures. Range 5 to 8 mm.", False),
 ("flex_t", "0.8 mm", "Leaf flexure thickness. Stiffness is untested. Range 0.6 to 1.2 mm.", True),
 ("flex_l", "10 mm", "Leaf flexure length, and every gap between the moving frames. Range 8 to 14 mm.", True),
 ("flex_in", "4 mm", "Each flexure's inset from the end of the face it hangs from. Range 3 to 6 mm.", False),
 ("ring_w", "6 mm", "X frame ring width; carries the Y push screw's insert. Range 6 to 8 mm.", False),
 ("frame_w", "10 mm", "Outer frame ring width. Range 10 to 14 mm.", False),
 ("frame_h", "12 mm", "Outer frame height; the push screws run at half of it. Range 12 to 14 mm.", False),
 ("act_travel", "3 mm", "Push screw travel on each axis before the screw head seats. Range 2 to 4 mm.", True),
 # optics
 ("tube_l", "36 mm", "Camera board's front face to the lens seat's top (assumed optics, set by the lens used; under 36 mm the camera plate can reach the bridge). Range 36 to 50 mm.", True),
 ("tube_od", "16 mm", "Optics tube outside diameter. Range 14 to 20 mm.", False),
 ("tube_gap", "1 mm", "Gap from the tube's top to the sample table's skin at the top of the focus range. Range 0.5 to 2 mm.", False),
 ("focus", "1.5 mm", "How far the tube is lowered from the top of its focus range. Range 0 to 3 mm.", True),
 ("slide_clear", "0.15 mm", "Radial gap round the tube in the bridge's bore. Range 0.1 to 0.3 mm.", True),
 ("lens_clear", "0.1 mm", "Radial gap round the lens in its seat. Range 0.05 to 0.2 mm.", False),
 ("pin_clear", "0.2 mm", "Radial gap round each locating pin: sample table and Pi. Range 0.1 to 0.3 mm.", True),
 ("pocket_clear", "0.15 mm", "Gap round the camera board in its pocket. Range 0.1 to 0.3 mm.", False),
 # illumination
 ("led_z", "25 mm", "LED tip height above the sample surface. Range 15 to 40 mm.", True),
 # stand
 ("stand_h", "90 mm", "Sample surface height above the table. Range 85 to 130 mm.", True),
 ("stand_w", "160 mm", "Stand floor plate size (square). Range 150 to 200 mm.", True),
 # electronics
 ("box_gap", "20 mm", "Gap from the stand's floor plate to the electronics box. Range 10 to 60 mm.", True),
 ("box_margin", "3 mm", "Gap from the Pi's -X, -Y and +Y edges to the box's inside walls. Range 3 to 6 mm.", False),
 ("top_clear", "3 mm", "Room between the Pi's tallest connector and the lid. Range 2 to 10 mm.", True),
 ("clamp_gap", "0.2 mm", "Gap between each clamp post and the board it holds; less than pin_proud. Range 0 to 0.5 mm.", False),
]
for n, e, cm, f in P: par(n, e, cm, favorite=f)
for n, e, cm in [
 ("ins_hole", "4.0 mm", "M3 x 5.7 insert hole (hardware/INVENTORY.md)."), ("ins_len", "5.7 mm", "M3 x 5.7 insert length."),
 ("clear_d", "3.4 mm", "M3 clearance, normal (ISO 273)."), ("head_d", "5.5 mm", "M3 ISO 4762 head diameter."),
 ("scr10", "10 mm", "M3 x 10 socket head screw length."), ("scr8", "8 mm", "M3 x 8 socket head screw length."),
 ("eng", "5 mm", "Thread engagement each through-screw keeps in its insert (a little under the 5.7 mm insert)."),
 ("pin_proud", "1.5 mm", "Locating pins stand this far past the board they locate."),
 # Raspberry Pi Camera Module v2 board as the Camera Module 3 brief gives it (the brief says board and holes are unchanged)
 ("cb_w", "25 mm", "Camera board width."), ("cb_h", "23.862 mm", "Camera board height."), ("cb_t", "1.12 mm", "Camera board thickness."),
 ("cam_hole_d", "2.2 mm", "Camera mounting hole diameter."), ("cam_hole_dx", "10.5 mm", "Camera holes either side of the lens axis (21 mm pitch)."),
 ("cam_low", "12.5 mm", "Lower camera holes below the lens axis (12.5 mm pitch)."), ("lens_up", "14.5 mm", "Lens axis above the board's connector edge."),
 ("conn_d", "3.2 mm", "Ribbon connector depth behind the board."),
 ("blk_s", "8.5 mm", "Lens holder block on the board, square (assumed: Camera Module v2 holder, lens unscrewed)."),
 ("blk_h", "4.5 mm", "Lens holder block height above the board (assumed)."),
 ("lens_d", "6 mm", "Camera Module v2 lens outside diameter, used reversed (assumed)."), ("lens_seat", "3 mm", "Lens seat depth in the tube's top (assumed)."),
 ("chan_d", "5 mm", "Light channel down the tube."),
 # 5 mm LED (assumed typical through-hole LED)
 ("led_d", "5 mm", "LED body diameter (assumed typical 5 mm LED)."), ("led_fl_d", "5.8 mm", "LED flange diameter (assumed)."),
 ("led_fl_t", "1 mm", "LED flange thickness (assumed)."), ("led_len", "8.6 mm", "LED body below its flange (assumed)."),
 # Raspberry Pi 4 Model B (as raspberry-pi-4-case-with-fan: RP-008343-DS-1)
 ("pcb_l", "85 mm", "Pi 4 board length."), ("pcb_w", "56 mm", "Pi 4 board width."), ("pcb_t", "1.4 mm", "Pi 4 board thickness (assumed, as the Pi 4 case)."),
 ("hole_x0", "3.5 mm", "Pi 4 first hole from the left edge."), ("hole_y0", "3.5 mm", "Pi 4 first hole from the bottom edge."),
 ("hole_px", "58 mm", "Pi 4 hole pitch X."), ("hole_py", "49 mm", "Pi 4 hole pitch Y."), ("pcb_hole_d", "2.7 mm", "Pi 4 mounting hole diameter."),
 ("port_h", "16 mm", "Pi 4 tallest connector above the board (USB, as the Pi 4 case)."), ("port_over", "3 mm", "Pi 4 USB and Ethernet overhang past the +X edge."),
 ("side_over", "2.5 mm", "Pi 4 audio jack overhang past the -Y edge (the most on that edge)."),
 ("csi_bx", "45 mm", "Pi 4 camera connector centre from the left edge (drawing)."), ("csi_by", "11.5 mm", "Pi 4 camera connector centre from the bottom edge (scaled)."),
]: par(n, e, "Fixed constant: " + cm)

D = [
 # stage
 ("ph", "pl_w/2", "Platform half-size."), ("xi", "ph + flex_l", "X frame inner half-size."), ("xo", "xi + ring_w", "X frame outer half-size."),
 ("fi", "xo + flex_l", "Outer frame inner half-size."), ("fo", "fi + frame_w", "Outer frame outer half-size."),
 ("table_t", "ins_len + 1.3 mm", "Sample table thickness: holds its inserts, and lifts a 75 x 25 mm slide clear of the frames."),
 ("zf", "-table_t", "Top of the stage plate: frames, flexures and platform."), ("zs", "zf - stage_t", "Underside of the moving plate."),
 ("zfb", "zf - frame_h", "Outer frame's underside."),
 ("za", "zf - frame_h/2", "Push screw axis height."),
 ("p_max", "scr10 - ins_len", "How far a push screw stands past its insert when its head is seated."),
 ("pad_l", "flex_l - (p_max - act_travel)", "Push pad length from the moving face: the screw meets it after (p_max - act_travel)."),
 ("pad_w", "8 mm", "Push pad width."), ("boss_hw", "6 mm", "Y push screw boss half-width, on the X frame."),
 ("acc_d", "act_travel + 5 mm", "Key access hole for the Y push screw, through the outer frame: the screw rides with the X frame."),
 ("cb_d", "head_d + 0.6 mm", "Counterbore for an M3 head."),
 ("cs", "fo - frame_w/2", "Corner and bridge screws on the outer frame's centreline."),
 ("skin_t", "2 mm", "Sample table's top skin over the lens: the lens rises into a pocket under it."),
 ("plat_hole", "tube_od + 2*sqrt(2)*act_travel + 2 mm", "Hole through the platform and the pocket in the table for the tube's top: 1 mm clear of the tube when both push screws are fully in."),
 ("tq", "ph - 5 mm", "Sample table screws and pins at the platform's corners, this far from the axis each way."),
 ("tpin_d", "3 mm", "Sample table locating pin diameter."), ("tcb", "stage_t - (scr8 - eng)", "Counterbore depth under the platform for the M3 x 8 table screws."),
 ("fcb", "frame_h - (scr10 - eng)", "Counterbore depth in the outer frame for the M3 x 10 down screws."),
 # optics
 ("z_tt", "-skin_t - tube_gap - focus", "Tube top (the lens seat's top): just under the table's skin."),
 ("z_cf", "z_tt - tube_l", "Camera board's front face: the ceiling of its pocket."),
 ("z_pu", "z_cf - cb_t", "Camera plate's underside, flush with the board's back."),
 ("cp_t", "7 mm", "Camera plate thickness."),
 ("cam_clear", "0.3 mm", "Gap round the camera board's edges."),
 ("pil_r", "4 mm", "Camera cover pillar radius."),
 ("pil_x", "cb_w/2 + cam_clear + pil_r", "Camera cover pillars either side of the axis."),
 ("cy0", "-lens_up - cam_clear - 2 mm", "Camera plate -Y edge."), ("cy1", "cb_h - lens_up + cam_clear + 2 mm", "Camera plate +Y edge."),
 ("cx1", "pil_x + pil_r", "Camera plate half-width."),
 ("pil_y0", "cy0 + pil_r", "Lower cover pillars Y."), ("pil_y1", "cy1 - pil_r", "Upper cover pillars Y."),
 ("ccb", "cp_t - (scr8 - eng)", "Counterbore depth in the camera plate for the M3 x 8 cover screws."),
 ("z_cvt", "z_pu - conn_d - 0.5 mm", "Camera cover's top: 0.5 mm under the ribbon connector."),
 ("cov_t", "3 mm", "Camera cover thickness."),
 ("cpost_d", "4.5 mm", "Camera clamp post diameter, inside the 4.75 mm pad round each upper hole."),
 ("br_hw", "tube_od/2 + slide_clear + ins_len + 1 mm", "Bridge half-width: the clamp screw's wall on +X."),
 ("bs_x", "br_hw - 5 mm", "Bridge screws either side of the axis."),
 ("bar_gap", "2 mm", "Gap from the push pads' undersides to the bridge bar."),
 ("bar_t", "8 mm", "Bridge bar thickness."),
 ("z_bt", "zfb - bar_gap", "Bridge bar top."), ("z_bb", "z_bt - bar_t", "Bridge bar bottom."),
 # illumination
 ("z_top", "led_z + led_fl_t + led_len", "LED arm top: the LED's flange seats 1 mm below it."),
 ("arm_hw", "10 mm", "LED arm column and beam half-width."), ("arm_sy", "18 mm", "LED arm screws either side of the axis, along X: clear of the bridge screws."),
 ("foot_hw", "arm_sy + 4 mm", "LED arm foot half-width."),
 ("col_t", "6 mm", "LED arm column thickness, against the outer frame's +Y face."), ("beam_t", "6 mm", "LED arm beam thickness."),
 ("acb", "col_t - (scr10 - eng)", "Counterbore depth in the LED arm for its M3 x 10 screws."),
 # stand
 ("sh", "max(stand_w/2, fo)", "Stand floor half-size: never smaller than the outer frame."), ("floor_t", "3 mm", "Stand floor thickness."), ("leg_s", "14 mm", "Stand leg size."),
 ("z_ft", "-stand_h + floor_t", "Stand floor's top."),
 # electronics
 ("wall", "2.5 mm", "Box wall."), ("efloor", "2 mm", "Box floor."), ("so_h", "5 mm", "Box standoff height."), ("lid_t", "4 mm", "Lid thickness."),
 ("lug_d", "10 mm", "Corner lug diameter."), ("lug_in", "ins_hole/2 + 1.6 mm", "Corner lug centre beyond each cavity corner, along X and Y: 1.6 mm of wall between its insert and the cavity."), ("post_od", "5.5 mm", "Pi standoff and clamp post diameter."),
 ("cav_xn", "pcb_l/2 + box_margin", "Box cavity extent to -X."), ("cav_xp", "pcb_l/2 + port_over + 0.5 mm", "Box cavity extent to +X."),
 ("cav_hy", "pcb_w/2 + max(box_margin, side_over + 0.5 mm)", "Box cavity half-width."),
 ("out_hy", "cav_hy + wall", "Box outside half-width."),
 ("ey", "-(sh + box_gap + cav_hy + lug_in + lug_d/2)", "Electronics box centre Y (the board's centre)."),
 ("z_pb", "efloor + so_h - stand_h", "Pi board underside."), ("z_pt", "z_pb + pcb_t", "Pi board top."),
 ("z_rim", "z_pt + port_h + top_clear", "Box rim, the lid's underside."), ("z_e0", "-stand_h", "Box underside, on the table."),
 ("e_pin_d", "pcb_hole_d - 2*pin_clear", "Pi locating pin diameter."),
]
for n, e, cm in D: par(n, e, "Derived: " + cm)

def sk(name, z=None, plane="XY"): add("sketch.create", plane=plane, name=name, **({"offset": z} if z else {}))
def box(x0, x1, y0, y1): add("sketch.rectangle.two_point", p0=[x0, y0], p1=[x1, y1])
def rect(cx, cy, w, h): add("sketch.rectangle.two_point", p0=[f"({cx}) - ({w})/2", f"({cy}) - ({h})/2"], p1=[f"({cx}) + ({w})/2", f"({cy}) + ({h})/2"])
def circ(cx, cy, d): add("sketch.circle.center", center=[cx, cy], diameter=d)
def ext(sketch, dist, body=None, op="join", target=None, name=None, **kw):
    if body: add("solid.extrude", sketch=sketch, distance=dist, name=name or sketch, body_name=body, **kw)
    else: add("solid.extrude", sketch=sketch, distance=dist, operation=op, targets=[target], name=name or sketch, **kw)
def hole(name, pos, d, depth, target, direction=None, **kw):
    add("solid.hole", position=pos, diameter=d, depth=depth, type=kw.pop("type", "simple"), name=name, targets=[target], **({"direction": direction} if direction else {}), **kw)

CORN = [(f"{a}cs", f"{b}cs") for a in ("-", "") for b in ("-", "")]
BRS = [(f"{a}bs_x", f"{b}cs") for a in ("-", "") for b in ("-", "")]

# ============ xy-stage ==================================================================================
cur[0] = "xy-stage"
sk("Outer Frame", "zfb"); box("-fo", "fo", "-fo", "fo"); box("-fi", "fi", "-fi", "fi"); add("sketch.finish")
ext("Outer Frame", "frame_h", body="Stage")
# X flexures: on the X frame's +-Y faces, along Y, thin in X, so the X frame moves in X
sk("X Flexures", "zs")
for sx in ("-", ""):
    for sy in ("-", ""):
        xc = f"{sx}(xo - flex_in)"
        box(f"{xc} - flex_t/2", f"{xc} + flex_t/2", f"{sy}xo" if sy else "xo", f"{sy}fi" if sy else "fi")
add("sketch.finish"); ext("X Flexures", "stage_t", target="Stage")
sk("X Frame", "zs"); box("-xo", "xo", "-xo", "xo"); box("-xi", "xi", "-xi", "xi"); add("sketch.finish")
ext("X Frame", "stage_t", target="Stage")
# Y flexures: on the platform's +-X faces, along X, thin in Y, so the platform moves in Y
sk("Y Flexures", "zs")
for sx in ("-", ""):
    for sy in ("-", ""):
        yc = f"{sy}(ph - flex_in)"
        box(f"{sx}ph" if sx else "ph", f"{sx}xi" if sx else "xi", f"{yc} - flex_t/2", f"{yc} + flex_t/2")
add("sketch.finish"); ext("Y Flexures", "stage_t", target="Stage")
sk("Platform", "zs"); box("-ph", "ph", "-ph", "ph"); add("sketch.finish")
ext("Platform", "stage_t", target="Stage")
sk("Push Pads", "zfb")
box("xo", "xo + pad_l", "-pad_w/2", "pad_w/2")            # on the X frame, met by the X screw
box("-pad_w/2", "pad_w/2", "-ph - pad_l", "-ph")          # on the platform, met by the Y screw
add("sketch.finish"); ext("Push Pads", "frame_h", target="Stage")
sk("Y Screw Boss", "zfb"); box("-boss_hw", "boss_hw", "-xo", "-xi"); add("sketch.finish")
ext("Y Screw Boss", "frame_h - stage_t", target="Stage")
sk("Platform Hole", "zf"); circ("0 mm", "0 mm", "plat_hole"); add("sketch.finish")
ext("Platform Hole", "stage_t", op="cut", target="Stage", direction="negative")
hole("X Push Screw Insert", ["fo", "0 mm", "za"], "ins_hole", "frame_w", "Stage", [-1, 0, 0], type="counterbore", cb_diameter="cb_d", cb_depth="frame_w - ins_len")
hole("Y Key Access", ["0 mm", "-fo", "za"], "acc_d", "frame_w", "Stage", [0, 1, 0])
hole("Y Push Screw Insert", ["0 mm", "-xo", "za"], "ins_hole", "ring_w", "Stage", [0, 1, 0], type="counterbore", cb_diameter="cb_d", cb_depth="ring_w - ins_len")
for i, (x, y) in enumerate(CORN):
    hole(f"Stand Screw Hole {i+1}", [x, y, "zf"], "clear_d", "frame_h", "Stage", type="counterbore", cb_diameter="cb_d", cb_depth="fcb")
for i, (x, y) in enumerate(BRS):
    hole(f"Bridge Screw Hole {i+1}", [x, y, "zf"], "clear_d", "frame_h", "Stage", type="counterbore", cb_diameter="cb_d", cb_depth="fcb")
for i, s in enumerate(("-", "")):
    hole(f"LED Arm Insert Hole {i+1}", [f"{s}arm_sy" if s else "arm_sy", "fo", "za"], "ins_hole", "ins_len + 0.5 mm", "Stage", [0, -1, 0])
TS = [("-tq", "-tq"), ("tq", "tq")]; TP = [("-tq", "tq"), ("tq", "-tq")]
for i, (x, y) in enumerate(TS):
    hole(f"Table Screw Hole {i+1}", [x, y, "zs"], "clear_d", "stage_t", "Stage", [0, 0, 1], type="counterbore", cb_diameter="cb_d", cb_depth="tcb")
for i, (x, y) in enumerate(TP):
    hole(f"Table Pin Hole {i+1}", [x, y, "zf"], "tpin_d + 2*pin_clear", "3.5 mm", "Stage")
sk("Table Plate", "zf"); box("-ph", "ph", "-ph", "ph"); add("sketch.finish")
ext("Table Plate", "table_t", body="Sample Table")
hole("Table Aperture", ["0 mm", "0 mm", "0 mm"], "ap_d", "skin_t", "Sample Table")
hole("Table Pocket", ["0 mm", "0 mm", "zf"], "plat_hole", "table_t - skin_t", "Sample Table", [0, 0, 1])
for i, (x, y) in enumerate(TS):
    hole(f"Table Insert Hole {i+1}", [x, y, "zf"], "ins_hole", "ins_len + 0.5 mm", "Sample Table", [0, 0, 1])
sk("Table Pins", "zf")
for x, y in TP: circ(x, y, "tpin_d")
add("sketch.finish"); ext("Table Pins", "3 mm", target="Sample Table", direction="negative")

# ============ optics ====================================================================================
cur[0] = "optics"
sk("Bridge Bar", "z_bb"); box("-br_hw", "br_hw", "-fo", "fo"); add("sketch.finish")
ext("Bridge Bar", "bar_t", body="Optics Bridge")
sk("Bridge Posts", "z_bt"); box("-br_hw", "br_hw", "-fo", "-fi"); box("-br_hw", "br_hw", "fi", "fo"); add("sketch.finish")
ext("Bridge Posts", "bar_gap", target="Optics Bridge")
hole("Tube Bore", ["0 mm", "0 mm", "z_bt"], "tube_od + 2*slide_clear", "bar_t", "Optics Bridge")
hole("Focus Clamp Insert", ["br_hw", "0 mm", "z_bb + bar_t/2"], "ins_hole", "ins_len + 2 mm", "Optics Bridge", [-1, 0, 0])
for i, (x, y) in enumerate(BRS):
    hole(f"Bridge Insert Hole {i+1}", [x, y, "zfb"], "ins_hole", "ins_len + 0.5 mm", "Optics Bridge")
# Optics Tube: camera plate at its foot, the tube up through the bridge, the lens seat at its top
sk("Camera Plate", "z_pu"); box("-cx1", "cx1", "cy0", "cy1"); add("sketch.finish")
ext("Camera Plate", "cp_t", body="Optics Tube")
sk("Tube", "z_pu + cp_t"); circ("0 mm", "0 mm", "tube_od"); add("sketch.finish")
ext("Tube", "z_tt - z_pu - cp_t", target="Optics Tube")
sk("Board Pocket", "z_pu"); box("-cb_w/2 - pocket_clear", "cb_w/2 + pocket_clear", "-lens_up - pocket_clear", "cb_h - lens_up + pocket_clear"); add("sketch.finish")
ext("Board Pocket", "cb_t", op="cut", target="Optics Tube")
sk("Holder Pocket", "z_cf"); rect("0 mm", "0 mm", "blk_s + 0.4 mm", "blk_s + 0.4 mm"); add("sketch.finish")
ext("Holder Pocket", "blk_h + 0.5 mm", op="cut", target="Optics Tube")
hole("Light Channel", ["0 mm", "0 mm", "z_tt"], "chan_d", "tube_l - blk_h - 0.5 mm", "Optics Tube")
hole("Lens Seat", ["0 mm", "0 mm", "z_tt"], "lens_d + 2*lens_clear", "lens_seat", "Optics Tube")
PILS = [(f"{s}pil_x", y) for s in ("-", "") for y in ("pil_y0", "pil_y1")]
for i, (x, y) in enumerate(PILS):
    hole(f"Cover Screw Hole {i+1}", [x, y, "z_pu + cp_t"], "clear_d", "cp_t", "Optics Tube", type="counterbore", cb_diameter="cb_d", cb_depth="ccb")
# Camera Cover: a plate under the board, two clamp posts on the upper hole pads, four pillars with inserts
sk("Cover Plate", "z_cvt - cov_t"); box("-cx1", "cx1", "cy0", "cy1"); add("sketch.finish")
ext("Cover Plate", "cov_t", body="Camera Cover")
sk("Cover Pillars", "z_cvt")
for x, y in PILS: circ(x, y, "2*pil_r")
add("sketch.finish"); ext("Cover Pillars", "z_pu - z_cvt", target="Camera Cover")
sk("Clamp Posts", "z_cvt")
for s in ("-", ""): circ(f"{s}cam_hole_dx", "0 mm", "cpost_d")
add("sketch.finish"); ext("Clamp Posts", "z_pu - clamp_gap - z_cvt", target="Camera Cover")
for i, (x, y) in enumerate(PILS):
    hole(f"Cover Insert Hole {i+1}", [x, y, "z_pu"], "ins_hole", "ins_len + 0.5 mm", "Camera Cover")

# ============ illumination ==============================================================================
cur[0] = "illumination"
sk("Arm Foot", "zfb"); box("-foot_hw", "foot_hw", "fo", "fo + col_t"); add("sketch.finish")
ext("Arm Foot", "frame_h", body="LED Arm")
sk("Arm Column", "zf"); box("-arm_hw", "arm_hw", "fo", "fo + col_t"); add("sketch.finish")
ext("Arm Column", "z_top - zf", target="LED Arm")
sk("Arm Beam", "z_top - beam_t"); box("-arm_hw", "arm_hw", "-arm_hw", "fo"); add("sketch.finish")
ext("Arm Beam", "beam_t", target="LED Arm")
hole("LED Bore", ["0 mm", "0 mm", "z_top"], "led_d + 0.2 mm", "beam_t", "LED Arm", type="counterbore", cb_diameter="led_fl_d + 0.4 mm", cb_depth="led_fl_t")
for i, s in enumerate(("-", "")):
    hole(f"Arm Screw Hole {i+1}", [f"{s}arm_sy" if s else "arm_sy", "fo + col_t", "za"], "clear_d", "col_t", "LED Arm", [0, -1, 0], type="counterbore", cb_diameter="cb_d", cb_depth="acb")

# ============ stand =====================================================================================
cur[0] = "stand"
sk("Stand Floor", "-stand_h"); box("-sh", "sh", "-sh", "sh"); add("sketch.finish")
ext("Stand Floor", "floor_t", body="Stand")
sk("Stand Legs", "z_ft")
for sx in ("-", ""):
    for sy in ("-", ""):
        box(f"{sx}fo" if sx else "fo - leg_s", f"-fo + leg_s" if sx else "fo", f"{sy}fo" if sy else "fo - leg_s", f"-fo + leg_s" if sy else "fo")
add("sketch.finish"); ext("Stand Legs", "zfb - z_ft", target="Stand")
for i, (x, y) in enumerate(CORN):
    hole(f"Leg Insert Hole {i+1}", [x, y, "zfb"], "ins_hole", "ins_len + 0.5 mm", "Stand")

# ============ electronics ===============================================================================
cur[0] = "electronics"
EL = [("-cav_xn - lug_in", "-(cav_hy + lug_in)"), ("-cav_xn - lug_in", "cav_hy + lug_in"), ("cav_xp + lug_in", "-(cav_hy + lug_in)"), ("cav_xp + lug_in", "cav_hy + lug_in")]
def eoutline(z):
    sk(z[0], z[1]); box("-cav_xn - wall", "cav_xp + wall", "ey - out_hy", "ey + out_hy")
    for x, y in EL: circ(x, f"ey + ({y})", "lug_d")
    add("sketch.finish")
eoutline(("Box Outline", "z_e0")); ext("Box Outline", "z_rim - z_e0", body="Electronics Box")
sk("Box Cavity", "z_rim"); box("-cav_xn", "cav_xp", "ey - cav_hy", "ey + cav_hy"); add("sketch.finish")
ext("Box Cavity", "z_rim - z_e0 - efloor", op="cut", target="Electronics Box", direction="negative")
PH = [(f"-pcb_l/2 + hole_x0 + {i}*hole_px", f"ey - pcb_w/2 + hole_y0 + {j}*hole_py") for i in (0, 1) for j in (0, 1)]
sk("Pi Standoffs", "z_e0 + efloor")
for x, y in PH: circ(x, y, "post_od")
add("sketch.finish"); ext("Pi Standoffs", "so_h", target="Electronics Box")
sk("Pi Pins", "z_pb")
for x, y in PH: circ(x, y, "e_pin_d")
add("sketch.finish"); ext("Pi Pins", "pcb_t + pin_proud", target="Electronics Box")
# port windows: the -Y edge's USB-C, two micro HDMI and audio in one; the +X edge's USB and Ethernet in one
sk("Side Ports", "ey - cav_hy", "XZ"); box("-pcb_l/2 + 5.4 mm", "-pcb_l/2 + 59 mm", "-(z_pt - 0.5 mm)", "-(z_pt + 7.5 mm)"); add("sketch.finish")
ext("Side Ports", "wall + 1 mm", op="cut", target="Electronics Box", direction="negative")
sk("End Ports", "cav_xp", "YZ"); box("ey - pcb_w/2 + 0.9 mm", "ey - pcb_w/2 + 55.05 mm", "z_pt - 0.5 mm", "z_pt + port_h + 1.5 mm"); add("sketch.finish")
ext("End Ports", "wall + 1 mm", op="cut", target="Electronics Box")
for i, (x, y) in enumerate(EL):
    hole(f"Lug Insert Hole {i+1}", [x, f"ey + ({y})", "z_rim"], "ins_hole", "ins_len + 0.5 mm", "Electronics Box")
eoutline(("Lid Outline", "z_rim")); ext("Lid Outline", "lid_t", body="Electronics Lid")
sk("Lid Clamp Posts", "z_rim")
for x, y in PH: circ(x, y, "post_od")
add("sketch.finish"); ext("Lid Clamp Posts", "z_rim - z_pt - clamp_gap", target="Electronics Lid", direction="negative")
for i, (x, y) in enumerate(PH):
    hole(f"Lid Pin Bore {i+1}", [x, y, "z_pt + clamp_gap"], "pcb_hole_d", "pin_proud - clamp_gap + 0.5 mm", "Electronics Lid", [0, 0, 1])
sk("Ribbon Slot", "z_rim"); rect("-pcb_l/2 + csi_bx", "ey - pcb_w/2 + csi_by", "4 mm", "20 mm"); add("sketch.finish")
ext("Ribbon Slot", "lid_t", op="cut", target="Electronics Lid")
for i, (x, y) in enumerate(EL):
    hole(f"Lid Screw Hole {i+1}", [x, f"ey + ({y})", "z_rim + lid_t"], "clear_d", "lid_t", "Electronics Lid")
cur[0] = None

# print faces: points picked on each face at the defaults (numeric); the face keeps its name as parameters change
PF = {"Stage": [51, 20, -7],               # top: printed upside down, every flexure on the bed
      "Sample Table": [15, 0, 0],          # top: upside down, pins up
      "Optics Bridge": [0, 40, -29],       # underside
      "Optics Tube": [19, 0, -41.62],      # camera plate's underside; the tube stands up from it
      "Camera Cover": [0, 0, -48.32],      # underside
      "LED Arm": [0, 62, 10],              # back of the column: the beam stands up as a wall
      "Stand": [0, 0, -90],
      "Electronics Box": [-20, -139.6, -90],
      "Electronics Lid": [-20, -139.6, -58.6]}  # top: upside down, posts up
for body, pt in PF.items(): add("body.print_face", body=body, point=pt)
add("inspect.interference")
out = sys.argv[1] if len(sys.argv) > 1 else "build.json"
here = os.path.dirname(os.path.abspath(out))
json.dump({"commands": c}, open(out, "w"), indent=1)
x = [k for k in c if k["command"] != "inspect.interference"]
def mv(bodies, t): x.append({"command": "solid.move", "params": {"bodies": bodies, "translate": t, "name": "Explode " + bodies[0]}})
mv(["LED Arm"], [0, 40, 40]); mv(["Sample Table"], [0, 0, 25]); mv(["Optics Bridge"], [0, 0, -30]); mv(["Optics Tube"], [0, 0, -60]); mv(["Camera Cover"], [0, 0, -85])
mv(["Stand"], [0, 0, -140]); mv(["Electronics Box"], [0, -40, -140]); mv(["Electronics Lid"], [0, -40, -90])
json.dump({"commands": x}, open(out.replace("build.json", "exploded-build.json"), "w"), indent=1)
os.makedirs(os.path.join(here, "subassemblies"), exist_ok=True)
for name, cmds in SUB.items():
    json.dump({"commands": PARAMS + cmds}, open(os.path.join(here, "subassemblies", f"{name}.build.json"), "w"), indent=1)
