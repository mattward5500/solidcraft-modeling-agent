"""Writes build.json, exploded-build.json and the three subassembly scripts for pi-timelapse-camera-pod.
Edit this, not the generated files.

A Raspberry Pi Zero 2 W timelapse pod in three subassemblies on one datum:
  tripod-mount   Tripod Plate: the datum. A captive 1/4-20 nut underneath, M3 inserts on top for the other two.
  enclosure      Base + Lid: the Pi on locating pins, trapped by posts under the lid (as raspberry-pi-4-case-with-fan).
  camera-carrier Camera Front + Camera Back: a Camera Module 3 on pins behind a lens window, trapped by the back.
The lens centreline (Y = 0, Z = lens_z above the tripod face) depends only on the carrier's own parameters,
so changing the enclosure (how high the Pi sits, standoff_h) leaves it in place; the ribbon from the camera's
bottom edge drops and runs back into the Pi's camera connector through a slot in the enclosure's end wall.

World frame: X along the Pi's long edge, +X towards the camera; Y across it; origin at the Pi's centre in plan;
Z = 0 at the tripod face (the plate's underside). Pi drawing coordinates (bx, by) run from its lower-left corner,
with the mini HDMI and USB edge at by = 0 (-Y), the micro SD at bx = 0 (-X) and the camera connector at bx = pcb_l (+X).
"""
import json, sys, os

c = []
SUB = {"tripod-mount": [], "enclosure": [], "camera-carrier": []}
cur = [None]
def add(cmd, **p):
    k = {"command": cmd, "params": p}; c.append(k)
    if cur[0]: SUB[cur[0]].append(k)
PARAMS = []
def par(n, e, cm, **kw):
    k = {"command": "parameters.add", "params": dict(name=n, expression=e, comment=cm, **kw)}; c.append(k); PARAMS.append(k)

# --- Raspberry Pi Zero 2 W: mechanical drawing RP-008358-DS-1 -------------------------------------------
for n, e, cm in [
 ("pcb_l", "65 mm", "Board length (drawing)."), ("pcb_w", "30 mm", "Board width (drawing)."),
 ("pcb_t", "1.4 mm", "Board thickness (assumed: not on the drawing)."), ("pcb_r", "3 mm", "Board corner radius (assumed, as the Pi 4: not printed)."),
 ("hole_x0", "3.5 mm", "Mounting hole centre from the left edge (drawing)."), ("hole_y0", "3.5 mm", "Mounting hole centre from the bottom edge (drawing)."),
 ("hole_px", "58 mm", "Mounting hole pitch along X: 65 - 2 x 3.5 (drawing)."), ("hole_py", "23 mm", "Mounting hole pitch along Y (drawing)."),
 ("pcb_hole_d", "2.75 mm", "Mounting hole diameter (assumed: not printed)."),
]: par(n, e, "Fixed board constant: " + cm)
# name, edge, centre along the edge, face width, face height above the board, overhang past the edge.
# Centres of the -Y connectors printed (12.4, 41.4, 54); widths, overhangs and the SD and camera connector positions scaled; heights assumed.
PORTS = [("hdmi", "-Y", 12.4, 11.2, 3.5, 0.5), ("usb0", "-Y", 41.4, 8.0, 3.0, 1.0), ("usb1", "-Y", 54.0, 8.0, 3.0, 1.0),
         ("sd", "-X", 16.85, 12.0, 1.5, 1.6), ("csi", "+X", 15.25, 16.0, 1.2, 0.5)]
for name, edge, pos, w, h, over in PORTS:
    for k, v, what in (("pos", pos, "centre along its edge"), ("w", w, "face width"), ("h", h, "height above the board"), ("over", over, "overhang past the edge")):
        par(f"{name}_{k}", f"{v} mm", f"Fixed board constant: {name} {what} (drawing, scaled or assumed: see README).")
# --- Raspberry Pi Camera Module 3: product brief physical specification ------------------------------------
for n, e, cm in [
 ("cb_w", "25 mm", "Camera board width (product brief)."), ("cb_h", "23.862 mm", "Camera board height (product brief)."),
 ("cb_t", "1.12 mm", "Camera board thickness (product brief)."), ("cam_hole_d", "2.2 mm", "Camera mounting hole diameter (product brief)."),
 ("cam_pad_d", "4.75 mm", "Pad round each camera hole (product brief)."),
 ("cam_hole_dy", "10.5 mm", "Camera holes either side of the centre (scaled: 21 mm pitch, the Camera Module 2 pattern the brief says is kept)."),
 ("cam_hole_z0", "2 mm", "Lower camera holes above the board's bottom edge (scaled)."),
 ("lens_up", "14.5 mm", "Lens axis and upper holes above the board's bottom edge (scaled)."),
 ("lens_d", "5.75 mm", "Lens diameter, standard lens (product brief)."), ("lens_front", "6.98 mm", "Lens front ahead of the board's front face (product brief)."),
 ("block_s", "10.8 mm", "Sensor block size (product brief)."), ("block_d", "3.875 mm", "Sensor block depth ahead of the board (product brief)."),
 ("conn_d", "3.2 mm", "Ribbon connector depth behind the board: 11.3 - 6.98 - 1.12 (product brief)."),
 ("conn_h", "5.71 mm", "Ribbon connector height (product brief), at the board's bottom edge (assumed)."),
 ("conn_w", "17 mm", "Ribbon connector width (assumed: it sits between the lower holes, whose pads leave 16.25 mm, and takes the 16 mm ribbon)."),
]: par(n, e, "Fixed camera constant: " + cm)
# --- Hardware ----------------------------------------------------------------------------------------------
for n, e, cm in [
 ("ins_hole", "4.0 mm", "M3 x 5.7 insert hole (hardware/INVENTORY.md)."), ("ins_len", "5.7 mm", "M3 x 5.7 insert length (hardware/INVENTORY.md)."),
 ("clear_d", "3.4 mm", "M3 clearance hole, normal fit (ISO 273)."), ("cb_depth", "3.3 mm", "M3 ISO 4762 head height 3 mm plus 0.3 mm."),
 ("nut_af", "11.1125 mm", "1/4-20 hex nut width across flats, 7/16 in (hardware/INVENTORY.md)."),
 ("nut_t", "5.556 mm", "1/4-20 hex nut thickness, 7/32 in (hardware/INVENTORY.md)."),
 ("tripod_hole", "6.6 mm", "Clearance for the tripod's 1/4-20 screw (6.35 mm)."),
]: par(n, e, "Fixed hardware constant: " + cm)

P = [
 ("lens_z", "40 mm", "Lens axis above the tripod face: the carrier's master dimension. Range 38 to 50 mm.", True),
 ("tp", "8 mm", "Tripod plate thickness. Range 7 to 10 mm.", True),
 ("wall", "2 mm", "Enclosure wall thickness. Range 1.6 to 3 mm.", False),
 ("floor_t", "2 mm", "Enclosure floor thickness. Range 1.6 to 3 mm.", False),
 ("board_gap", "1 mm", "Least gap from the Pi's long edges to the inside walls. Range 0.5 to 2 mm.", False),
 ("standoff_h", "5 mm", "How high the Pi sits above the floor (board depth in the case). Range 4 to 8 mm.", True),
 ("top_clear", "2 mm", "Space over the tallest connector. Range 1 to 4 mm.", False),
 ("port_clear", "0.5 mm", "Least gap from a connector's front to the inside wall. Range 0.2 to 1 mm.", False),
 ("plug_margin", "1.5 mm", "Room per side round each connector in its cutout. Range 0.5 to 3 mm.", True),
 ("lid_t", "5 mm", "Lid thickness: holds the counterbores. Range 4.5 to 6 mm.", False),
 ("boss_wall", "2 mm", "Wall round each M3 insert. Range 1.6 to 2.5 mm.", False),
 ("boss_clear", "0.5 mm", "Least gap from a corner boss to the Pi's corner. Range 0.3 to 1.5 mm.", False),
 ("tip_gap", "0.5 mm", "Space below each screw tip. Range 0.3 to 1.5 mm.", False),
 ("post_od", "5.5 mm", "Pi standoff and clamp post diameter. Range 5 to 6 mm.", False),
 ("pin_clear", "0.2 mm", "Radial gap round each locating pin, Pi and camera. Range 0.1 to 0.3 mm.", True),
 ("pin_proud", "1 mm", "How far each pin stands past its board. Range 0.8 to 1.5 mm.", False),
 ("clamp_gap", "0.2 mm", "Gap from each clamp post to its board. Range 0 to 0.5 mm.", True),
 ("cam_clear", "0.3 mm", "Gap round the camera board's edges in the carrier. Range 0.2 to 0.6 mm.", False),
 ("block_clear", "0.5 mm", "Gap from the sensor block to the window plate. Range 0.3 to 1 mm.", False),
 ("front_t", "2.5 mm", "Window plate thickness. Range 2 to 3 mm.", False),
 ("lens_hole_d", "8 mm", "Lens window diameter. Range 6.5 to 10 mm.", True),
 ("side_t", "7 mm", "Carrier side wall thickness: holds an insert. Range 7 to 9 mm.", False),
 ("cam_post_od", "4.5 mm", "Camera standoff and clamp post diameter, inside the 4.75 mm pad. Range 4 to 4.75 mm.", False),
 ("back_clear", "0.3 mm", "Gap from the camera's ribbon connector to the back cover. Range 0.2 to 0.6 mm.", False),
 ("back_t", "3 mm", "Camera back cover thickness. Range 2.5 to 4 mm.", False),
 ("ribbon_gap", "4 mm", "Gap between the enclosure and the camera back, where the ribbon turns. Range 3 to 8 mm.", True),
 ("foot_l", "10 mm", "Carrier foot length ahead of the window plate. Range 8 to 14 mm.", False),
 ("foot_t", "4 mm", "Carrier foot thickness. Range 3 to 5 mm.", False),
 ("nut_clear", "0.15 mm", "Gap per flat round the 1/4-20 nut. Range 0.1 to 0.3 mm.", False),
 ("nut_x", "0 mm", "Tripod nut position along X, to move the tripod point towards the camera. Range -5 to 5 mm (the base screw inserts sit at 15 mm).", True),
]
for n, e, cm, f in P: par(n, e, cm, favorite=f)

D = [
 ("boss_od", "ins_hole + 2*boss_wall", "Corner boss diameter, twice the outside corner radius."), ("corner_r", "boss_od/2", "Outside corner radius."),
 ("cav_r", "corner_r - wall", "Inside corner radius."),
 ("cav_hw", "pcb_w/2 + max(board_gap, max(hdmi_over, usb0_over, usb1_over) + port_clear)", "Cavity half-width."),
 ("boss_dy", "cav_hw - cav_r - (pcb_w/2 - pcb_r)", "Corner boss to board corner arc, along Y."),
 ("corner_hl", "pcb_l/2 - pcb_r + cav_r + sqrt((pcb_r + boss_clear + boss_od/2)^2 - boss_dy^2)", "Cavity half-length at which each corner boss clears the board's corner."),
 ("cav_xn", "max(corner_hl, pcb_l/2 + sd_over + port_clear)", "Cavity extent towards -X."),
 ("cav_xp", "max(corner_hl, pcb_l/2 + csi_over + port_clear)", "Cavity extent towards +X."),
 ("out_xn", "cav_xn + wall", "Outside extent towards -X."), ("out_xp", "cav_xp + wall", "Outside extent towards +X."), ("out_hw", "cav_hw + wall", "Outside half-width."),
 ("boss_xn", "cav_xn - cav_r", "-X corner boss centres."), ("boss_xp", "cav_xp - cav_r", "+X corner boss centres."), ("boss_y", "cav_hw - cav_r", "Corner boss centre Y."),
 ("z_floor", "tp + floor_t", "Enclosure floor top."), ("z_pcb_bot", "z_floor + standoff_h", "Pi underside."), ("z_pcb_top", "z_pcb_bot + pcb_t", "Pi top."),
 ("z_rim", "z_pcb_top + hdmi_h + top_clear", "Enclosure rim (the mini HDMI is the tallest part)."), ("z_lt", "z_rim + lid_t", "Lid top."),
 ("lid_reach", "10 mm - (lid_t - cb_depth)", "How far each M3 x 10 lid screw reaches below the lid."),
 ("ins_depth", "max(ins_len + 0.5 mm, lid_reach + tip_gap)", "Corner insert hole depth."),
 ("hx0", "-pcb_l/2 + hole_x0", "Left Pi holes X."), ("hx1", "-pcb_l/2 + hole_x0 + hole_px", "Right Pi holes X."),
 ("hy0", "-pcb_w/2 + hole_y0", "Lower Pi holes Y."), ("hy1", "-pcb_w/2 + hole_y0 + hole_py", "Upper Pi holes Y."),
 ("pin_d", "pcb_hole_d - 2*pin_clear", "Pi locating pin diameter."), ("pin_bore_d", "pin_d + 2*pin_clear", "Pin tip bore in each Pi clamp post."),
 ("z_post", "z_pcb_top + clamp_gap", "Pi clamp post ends."), ("pin_bore_depth", "pin_proud - clamp_gap + 0.5 mm", "Pin tip bore depth."),
 ("base_sx", "15 mm", "Base screws either side of the centre, under the Pi."),
 ("plate_ins_depth", "max(ins_len + 0.5 mm, 8 mm - floor_t + tip_gap)", "Plate insert hole depth for the M3 x 8 base screws."),
 ("z_cb", "lens_z - lens_up", "Camera board's bottom edge."), ("z_ct", "z_cb + cb_h", "Camera board's top edge."),
 ("cam_x", "out_xp + ribbon_gap + back_t + back_clear + conn_d + cb_t", "Camera board's front face X."),
 ("x_win", "cam_x + block_d + block_clear", "Window plate's back face X."), ("x_front", "x_win + front_t", "Window plate's front face X."),
 ("x_bc", "cam_x - cb_t - conn_d - back_clear", "Camera back cover's inner face X."),
 ("side_in", "cb_w/2 + cam_clear", "Carrier side walls' inner faces, Y."), ("side_out", "side_in + side_t", "Carrier side walls' outer faces, Y."),
 ("z_ctop", "z_ct + front_t", "Carrier top."),
 ("cam_pin_d", "cam_hole_d - 2*pin_clear", "Camera locating pin diameter."),
 ("side_ins_y", "side_in + side_t/2", "Side wall insert Y."), ("side_ins_z", "z_cb + cb_h/2", "Side wall insert Z."),
 ("foot_sy", "side_in", "Foot screws either side of the centre."),
 ("plate_xn", "-out_xn", "Tripod plate -X end."), ("plate_xp", "x_front + foot_l", "Tripod plate +X end."),
 ("plate_hw", "max(out_hw, side_out)", "Tripod plate half-width."),
 ("z_csi", "z_pcb_top + csi_h/2", "Ribbon height at the Pi's camera connector."),
]
for n, e, cm in D: par(n, e, "Derived: " + cm)

def rect(cx, cy, w, h):
    add("sketch.rectangle.two_point", p0=[f"({cx}) - ({w})/2", f"({cy}) - ({h})/2"], p1=[f"({cx}) + ({w})/2", f"({cy}) + ({h})/2"])
def box(x0, x1, y0, y1):
    add("sketch.rectangle.two_point", p0=[x0, y0], p1=[x1, y1])
def sk(name, z=None, plane="XY"): add("sketch.create", plane=plane, name=name, **({"offset": z} if z else {}))

CORNERS = [("-boss_xn", "-boss_y"), ("-boss_xn", "boss_y"), ("boss_xp", "-boss_y"), ("boss_xp", "boss_y")]
HOLES = [(x, y) for x in ("hx0", "hx1") for y in ("hy0", "hy1")]
CAMH = [(y, z) for y in ("-cam_hole_dy", "cam_hole_dy") for z in ("z_cb + cam_hole_z0", "lens_z")]

# ============ tripod-mount =============================================================================
cur[0] = "tripod-mount"
sk("Plate Outline")
add("sketch.rectangle.rounded", p0=["plate_xn", "-plate_hw"], p1=["plate_xp", "plate_hw"], radius="3 mm")
add("sketch.finish")
add("solid.extrude", sketch="Plate Outline", distance="tp", name="Tripod Plate Block", body_name="Tripod Plate")
sk("Nut Pocket", "tp")
# hexagon with its corners fixed by expressions (flats parallel to Y), so the sketch has no free rotation
HR = "(nut_af/2 + nut_clear)"
add("sketch.line", closed=True, points=[[f"nut_x + 2*{HR}/sqrt(3)", "0 mm"], [f"nut_x + {HR}/sqrt(3)", HR], [f"nut_x - {HR}/sqrt(3)", HR],
                                       [f"nut_x - 2*{HR}/sqrt(3)", "0 mm"], [f"nut_x - {HR}/sqrt(3)", f"-{HR}"], [f"nut_x + {HR}/sqrt(3)", f"-{HR}"]])
add("sketch.finish")
add("solid.extrude", sketch="Nut Pocket", distance="nut_t + 0.3 mm", direction="negative", operation="cut", targets=["Tripod Plate"], name="Nut Pocket")
add("solid.hole", position=["nut_x", "0 mm", "0 mm"], diameter="tripod_hole", depth="tp", type="simple", direction=[0, 0, 1], name="Tripod Screw Hole", targets=["Tripod Plate"])
for i, x in enumerate(("-base_sx", "base_sx")):
    add("solid.hole", position=[x, "0 mm", "tp"], diameter="ins_hole", depth="plate_ins_depth", type="simple", name=f"Base Insert Hole {i+1}", targets=["Tripod Plate"])
for i, y in enumerate(("-foot_sy", "foot_sy")):
    add("solid.hole", position=["x_front + foot_l/2", y, "tp"], diameter="ins_hole", depth="max(ins_len + 0.5 mm, 8 mm - foot_t + tip_gap)", type="simple",
        name=f"Foot Insert Hole {i+1}", targets=["Tripod Plate"])

# ============ enclosure ================================================================================
cur[0] = "enclosure"
sk("Base Outline", "tp")
add("sketch.rectangle.rounded", p0=["-out_xn", "-out_hw"], p1=["out_xp", "out_hw"], radius="corner_r")
add("sketch.finish")
add("solid.extrude", sketch="Base Outline", distance="z_rim - tp", name="Base Block", body_name="Base")
sk("Cavity Outline", "z_rim")
add("sketch.rectangle.rounded", p0=["-cav_xn", "-cav_hw"], p1=["cav_xp", "cav_hw"], radius="cav_r")
add("sketch.finish")
add("solid.extrude", sketch="Cavity Outline", distance="z_rim - z_floor", direction="negative", operation="cut", targets=["Base"], name="Cavity")
sk("Corner Boss Profiles", "z_floor")
for x, y in CORNERS: add("sketch.circle.center", center=[x, y], diameter="boss_od")
add("sketch.finish")
add("solid.extrude", sketch="Corner Boss Profiles", distance="z_rim - z_floor", operation="join", targets=["Base"], name="Corner Bosses")
for i, (x, y) in enumerate(CORNERS):
    add("solid.hole", position=[x, y, "z_rim"], diameter="ins_hole", depth="ins_depth", type="simple", name=f"Corner Insert Hole {i+1}", targets=["Base"])
sk("Standoff Profiles", "z_floor")
for x, y in HOLES: add("sketch.circle.center", center=[x, y], diameter="post_od")
add("sketch.finish")
add("solid.extrude", sketch="Standoff Profiles", distance="standoff_h", operation="join", targets=["Base"], name="Standoffs")
sk("Pin Profiles", "z_pcb_bot")
for x, y in HOLES: add("sketch.circle.center", center=[x, y], diameter="pin_d")
add("sketch.finish")
add("solid.extrude", sketch="Pin Profiles", distance="pcb_t + pin_proud", operation="join", targets=["Base"], name="Locating Pins")
for i, x in enumerate(("-base_sx", "base_sx")):
    add("solid.hole", position=[x, "0 mm", "z_floor"], diameter="clear_d", depth="floor_t", type="simple", name=f"Base Screw Hole {i+1}", targets=["Base"])
for name, edge, *_ in PORTS:
    cz = f"z_pcb_top + {name}_h/2"
    if edge == "-Y":
        sk(f"Cutout {name}", "-cav_hw", "XZ")
        rect(f"-pcb_l/2 + {name}_pos", f"-({cz})", f"{name}_w + 2*plug_margin", f"{name}_h + 2*plug_margin")
        add("sketch.finish")
        add("solid.extrude", sketch=f"Cutout {name}", distance="wall + 1 mm", direction="negative", operation="cut", targets=["Base"], name=f"Cutout {name}")
    else:
        off = "cav_xp" if edge == "+X" else "-cav_xn"
        sk(f"Cutout {name}", off, "YZ")
        rect(f"-pcb_w/2 + {name}_pos", cz, f"{name}_w + 2*plug_margin", f"{name}_h + 2*plug_margin")
        add("sketch.finish")
        add("solid.extrude", sketch=f"Cutout {name}", distance="wall + 1 mm", operation="cut", targets=["Base"], name=f"Cutout {name}",
            **({} if edge == "+X" else {"direction": "negative"}))
sk("Lid Outline", "z_rim")
add("sketch.rectangle.rounded", p0=["-out_xn", "-out_hw"], p1=["out_xp", "out_hw"], radius="corner_r")
add("sketch.finish")
add("solid.extrude", sketch="Lid Outline", distance="lid_t", name="Lid Plate", body_name="Lid")
sk("Clamp Post Profiles", "z_post")
for x, y in HOLES: add("sketch.circle.center", center=[x, y], diameter="post_od")
add("sketch.finish")
add("solid.extrude", sketch="Clamp Post Profiles", distance="z_rim - z_post", operation="join", targets=["Lid"], name="Clamp Posts")
for i, (x, y) in enumerate(HOLES):
    add("solid.hole", position=[x, y, "z_post"], diameter="pin_bore_d", depth="pin_bore_depth", type="simple", direction=[0, 0, 1], name=f"Pin Bore {i+1}", targets=["Lid"])
for i, (x, y) in enumerate(CORNERS):
    add("solid.hole", position=[x, y, "z_lt"], clearance="M3", fit="normal", head="ISO 4762", head_gap="0.3 mm", name=f"Lid Screw Hole {i+1}", targets=["Lid"])

# ============ camera-carrier ===========================================================================
cur[0] = "camera-carrier"
# Camera Front: window plate, side walls, foot
sk("Window Plate", "x_win", "YZ")
box("-side_out", "side_out", "tp", "z_ctop")
add("sketch.finish")
add("solid.extrude", sketch="Window Plate", distance="front_t", name="Window Plate", body_name="Camera Front")
sk("Side Walls", "x_bc", "YZ")
box("-side_out", "-side_in", "tp", "z_ctop"); box("side_in", "side_out", "tp", "z_ctop")
add("sketch.finish")
add("solid.extrude", sketch="Side Walls", distance="x_win - x_bc", operation="join", targets=["Camera Front"], name="Side Walls")
sk("Foot", "tp")
box("x_front", "x_front + foot_l", "-side_out", "side_out")
add("sketch.finish")
add("solid.extrude", sketch="Foot", distance="foot_t", operation="join", targets=["Camera Front"], name="Foot")
sk("Camera Standoffs", "cam_x", "YZ")
for y, z in CAMH: add("sketch.circle.center", center=[y, z], diameter="cam_post_od")
add("sketch.finish")
add("solid.extrude", sketch="Camera Standoffs", distance="x_win - cam_x", operation="join", targets=["Camera Front"], name="Camera Standoffs")
sk("Camera Pins", "cam_x", "YZ")
for y, z in CAMH: add("sketch.circle.center", center=[y, z], diameter="cam_pin_d")
add("sketch.finish")
add("solid.extrude", sketch="Camera Pins", distance="cb_t + pin_proud", direction="negative", operation="join", targets=["Camera Front"], name="Camera Pins")
sk("Lens Window", "x_front", "YZ")
add("sketch.circle.center", center=["0 mm", "lens_z"], diameter="lens_hole_d")
add("sketch.finish")
add("solid.extrude", sketch="Lens Window", distance="front_t + 1 mm", direction="negative", operation="cut", targets=["Camera Front"], name="Lens Window")
for i, y in enumerate(("-side_ins_y", "side_ins_y")):
    add("solid.hole", position=["x_bc", y, "side_ins_z"], diameter="ins_hole", depth="ins_len + 0.5 mm", type="simple", direction=[1, 0, 0],
        name=f"Side Insert Hole {i+1}", targets=["Camera Front"])
for i, y in enumerate(("-foot_sy", "foot_sy")):
    add("solid.hole", position=["x_front + foot_l/2", y, "tp + foot_t"], diameter="clear_d", depth="foot_t", type="simple", name=f"Foot Screw Hole {i+1}", targets=["Camera Front"])
# Camera Back: cover plate with two clamp posts at the upper holes
sk("Back Cover", "x_bc - back_t", "YZ")
box("-side_out", "side_out", "z_cb", "z_ctop")
add("sketch.finish")
add("solid.extrude", sketch="Back Cover", distance="back_t", name="Back Cover", body_name="Camera Back")
sk("Back Posts", "x_bc", "YZ")
for y in ("-cam_hole_dy", "cam_hole_dy"): add("sketch.circle.center", center=[y, "lens_z"], diameter="cam_post_od")
add("sketch.finish")
add("solid.extrude", sketch="Back Posts", distance="cam_x - cb_t - clamp_gap - x_bc", operation="join", targets=["Camera Back"], name="Back Posts")
for i, y in enumerate(("-cam_hole_dy", "cam_hole_dy")):
    add("solid.hole", position=["cam_x - cb_t - clamp_gap", y, "lens_z"], diameter="cam_hole_d", depth="pin_proud - clamp_gap + 0.5 mm", type="simple",
        direction=[-1, 0, 0], name=f"Camera Pin Bore {i+1}", targets=["Camera Back"])
for i, y in enumerate(("-side_ins_y", "side_ins_y")):
    add("solid.hole", position=["x_bc - back_t", y, "side_ins_z"], diameter="clear_d", depth="back_t", type="simple", direction=[1, 0, 0],
        name=f"Back Screw Hole {i+1}", targets=["Camera Back"])
cur[0] = None

add("body.print_face", body="Tripod Plate", point=[-20, 10, 0])
add("body.print_face", body="Base", point=[-20, 10, 8])
add("body.print_face", body="Lid", point=[-20, 10, 26.9])  # top face, printed upside down
add("body.print_face", body="Camera Front", point=[64, 0, 8])  # foot and walls, printed upright
add("body.print_face", body="Camera Back", point=[44.571, 0, 45])  # outer face
add("inspect.interference")
here = os.path.dirname(os.path.abspath(sys.argv[1])) if len(sys.argv) > 1 else "."
out = sys.argv[1] if len(sys.argv) > 1 else "build.json"
json.dump({"commands": c}, open(out, "w"), indent=1)
x = [k for k in c if k["command"] != "inspect.interference"]
def mv(bodies, t): x.append({"command": "solid.move", "params": {"bodies": bodies, "translate": t, "name": "Explode " + bodies[0]}})
mv(["Lid"], [0, 0, 30]); mv(["Base"], [0, 0, 12]); mv(["Camera Front"], [30, 0, 12]); mv(["Camera Back"], [10, 0, 30])
json.dump({"commands": x}, open(out.replace("build.json", "exploded-build.json"), "w"), indent=1)
os.makedirs(os.path.join(here, "subassemblies"), exist_ok=True)
for name, cmds in SUB.items():
    json.dump({"commands": PARAMS + cmds}, open(os.path.join(here, "subassemblies", f"{name}.build.json"), "w"), indent=1)
