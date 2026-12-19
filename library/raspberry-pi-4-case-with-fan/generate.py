"""Writes build.json (and exploded-build.json) for raspberry-pi-4-case-with-fan. Edit this, not build.json.

Extends electronics-enclosure (same board constants, cavity, corner bosses and connector cutouts) into a
four-part case: Base, Lid, Fan Guard and Light Pipe. The board drops onto locating pins and is trapped by
posts under the lid, so the only screws are M3: four lid screws and four fan guard screws, all into inserts.

World frame (as electronics-enclosure): X along the board's long edge, Y across it, origin at the board's
centre in plan, Z = 0 at the underside of the base. Board drawing coordinates (bx, by) run from the board's
lower-left corner, with the USB-C / micro HDMI / audio edge at by = 0 (-Y) and the USB / Ethernet edge at
bx = pcb_l (+X).
"""
import json, sys

c = []
def add(cmd, **p): c.append({"command": cmd, "params": p})

# --- Board data: Raspberry Pi 4 Model B mechanical drawing RP-008343-DS-1 (see README) -----------------
BOARD = [
 ("pcb_l", "85 mm", "Board length (drawing)."),
 ("pcb_w", "56 mm", "Board width (drawing)."),
 ("pcb_t", "1.4 mm", "Board thickness (assumed: not on the drawing)."),
 ("pcb_r", "3 mm", "Board corner radius (drawing)."),
 ("hole_x0", "3.5 mm", "First mounting hole centre from the board's left edge (drawing)."),
 ("hole_y0", "3.5 mm", "First mounting hole centre from the board's bottom edge (drawing)."),
 ("hole_px", "58 mm", "Mounting hole pitch along X (drawing)."),
 ("hole_py", "49 mm", "Mounting hole pitch along Y (drawing)."),
 ("pcb_hole_d", "2.7 mm", "Mounting hole diameter (drawing)."),
 ("soc_bx", "29.25 mm", "SoC centre from the board's left edge: 3.5 + 25.75 (drawing)."),
 ("soc_by", "32.5 mm", "SoC centre from the board's bottom edge (drawing)."),
 ("led_bx", "2.5 mm", "Light pipe centre from the board's left edge: the two LEDs at the left edge are scaled at about 0.7 mm in, and a 5 mm pipe centred 2.5 mm in covers them."),
 ("led_by", "9.85 mm", "Light pipe centre from the board's bottom edge: midway between the two LEDs, scaled at 8.1 and 11.6 mm."),
]
# Edge connectors, as electronics-enclosure: name, edge, position along the edge, face width, height above the
# board, overhang past the edge, depth. Positions and heights printed on the drawing; widths, overhangs, depths scaled.
PORTS = [
 ("usbc",     "-Y", 11.2,   8.6,  3.2, 1.2,  7.4),
 ("hdmi0",    "-Y", 26.0,   7.2,  3.0, 1.4,  7.9),
 ("hdmi1",    "-Y", 39.5,   7.2,  3.0, 1.4,  7.9),
 ("audio",    "-Y", 54.0,   7.0,  6.0, 2.5, 15.0),
 ("usb2",     "+X",  9.0,  13.2, 16.0, 3.0, 17.7),
 ("usb3",     "+X", 27.0,  13.2, 16.0, 3.0, 17.7),
 ("ethernet", "+X", 45.75, 15.6, 13.5, 3.0, 21.4),
]
TALLEST = "usb2_h"

P = [
 ("wall", "2 mm", "Side wall thickness. Range 1.6 to 3 mm.", True),
 ("floor_t", "2 mm", "Base floor thickness. Range 1.6 to 3 mm.", False),
 ("board_gap", "1 mm", "Least gap from the board's -Y and +Y edges to the inside walls. Range 0.5 to 2 mm.", False),
 ("standoff_h", "5 mm", "Standoff height: room under the board for its underside parts. Range 4 to 8 mm.", True),
 ("top_clear", "2 mm", "Space between the tallest connector and the lid. Range 1 to 5 mm.", False),
 ("port_clear", "0.5 mm", "Least gap between a connector's front and the inside wall. Range 0.2 to 1 mm.", False),
 ("plug_margin", "1.5 mm", "Room per side round each connector face in its cutout, for the plug moulding. Range 0.5 to 3 mm.", True),
 ("lid_t", "5 mm", "Lid thickness. Range 4.5 to 7 mm.", True),
 ("boss_wall", "2 mm", "Wall round each M3 insert; the maker's minimum is 1.6 mm. Range 1.6 to 2.5 mm.", False),
 ("boss_clear", "0.5 mm", "Least gap between a corner boss and the board's corner. Range 0.3 to 1.5 mm.", False),
 ("tip_gap", "0.5 mm", "Space below each screw tip. Range 0.3 to 1.5 mm.", False),
 ("vent_count", "7", "Vent slots in the floor. Range 3 to 9.", False),
 ("vent_w", "2 mm", "Floor vent slot width. Range 1.5 to 2.5 mm.", False),
 ("vent_pitch", "5 mm", "Floor vent slot pitch. Range 4 to 6 mm.", False),
 ("vent_len", "30 mm", "Floor vent slot length. Range 15 to 34 mm.", False),
 ("post_od", "5.5 mm", "Standoff and clamp post diameter; the drawing's keep-out pad round each hole is 6 mm. Range 5 to 6 mm.", True),
 ("pin_clear", "0.2 mm", "Radial gap between a locating pin and the board hole, and between the pin tip and its bore in the clamp post. Range 0.1 to 0.3 mm.", True),
 ("pin_proud", "1.5 mm", "How far each pin stands above the board's top. Range 1 to 2 mm.", False),
 ("clamp_gap", "0.2 mm", "Gap between a clamp post and the board's top; less than pin_proud, so the board can't leave its pins. Range 0 to 0.5 mm.", True),
 ("fan_clear", "0.2 mm", "Gap per side round the fan in its pocket and in the guard. Range 0.1 to 0.5 mm.", True),
 ("pocket_d", "2 mm", "Fan pocket depth in the lid. Range 1.5 to 2.5 mm.", False),
 ("fan_open_d", "28 mm", "Air opening through the lid under the fan. Range 24 to 29 mm.", True),
 ("fan_clamp", "0.2 mm", "Gap between the fan's top and the guard; the fan is held loosely, not crushed. Range 0.1 to 0.4 mm.", False),
 ("guard_wall", "2 mm", "Guard wall round the fan. Range 1.6 to 3 mm.", False),
 ("guard_flange_t", "3 mm", "Guard flange thickness under the screw heads. Range 2.5 to 4 mm.", False),
 ("guard_top_t", "2 mm", "Guard grille plate thickness. Range 1.6 to 3 mm.", False),
 ("slot_w", "2 mm", "Guard grille slot width; under 2.5 mm against fingers. Range 1.5 to 2.5 mm.", True),
 ("pipe_d", "5 mm", "Light pipe diameter. Range 4 to 5 mm.", True),
 ("pipe_clear", "0.15 mm", "Radial gap round the light pipe in its lid bore. Range 0.1 to 0.3 mm.", False),
 ("pipe_gap", "1 mm", "Gap from the light pipe's end down to the board's top, above the LEDs. Range 0.5 to 2 mm.", False),
]
HW = [
 ("ins3_d", "4.6 mm", "M3 x 5.7 insert outer diameter D1 (hardware/INVENTORY.md)."),
 ("ins3_len", "5.7 mm", "M3 x 5.7 insert length L (hardware/INVENTORY.md)."),
 ("ins3_hole_d", "4.0 mm", "M3 x 5.7 insert hole D3 (hardware/INVENTORY.md)."),
 ("lid_screw_len", "10 mm", "M3 x 10 socket head screw (ISO 4762)."),
 ("guard_screw_len", "8 mm", "M3 x 8 socket head screw (ISO 4762)."),
 ("cb_depth", "3.3 mm", "M3 ISO 4762 head height k 3 mm plus the 0.3 mm head gap."),
 ("head_r", "2.75 mm", "M3 ISO 4762 head radius (dk 5.5 mm)."),
 ("clear_d", "3.4 mm", "M3 clearance hole, normal fit (ISO 273)."),
 ("fan_s", "30 mm", "Fan frame size: Adafruit 3368, 30 x 30 x 8 mm."),
 ("fan_h", "8 mm", "Fan frame thickness: Adafruit 3368, 30 x 30 x 8 mm."),
 ("slot_count", "6", "Guard grille slots (fixed)."),
 ("slot_pitch", "4 mm", "Guard grille slot pitch (fixed)."),
 ("slot_len", "24 mm", "Guard grille slot length (fixed)."),
 ("flange_extra", "1.5 mm", "Light pipe flange diameter over the pipe (fixed)."),
 ("flange_t", "1.5 mm", "Light pipe flange thickness (fixed)."),
 ("pipe_proud", "0.5 mm", "Light pipe end above the lid's top (fixed)."),
]
for n, e, cm in BOARD: add("parameters.add", name=n, expression=e, comment="Fixed board constant: " + cm)
for name, edge, pos, w, h, over, depth in PORTS:
    for k, v, what in (("pos", pos, "centre along the edge"), ("w", w, "face width"), ("h", h, "face height above the board"),
                       ("over", over, "overhang past the board edge"), ("depth", depth, "body depth into the board")):
        add("parameters.add", name=f"{name}_{k}", expression=f"{v} mm", comment=f"Fixed board constant: {name} {what} (drawing).")
for n, e, cm, f in P:
    add("parameters.add", name=n, expression=e, comment=cm, favorite=f, **({"unit": ""} if n == "vent_count" else {}))
for n, e, cm in HW:
    add("parameters.add", name=n, expression=e, comment="Fixed constant: " + cm, **({"unit": ""} if n == "slot_count" else {}))

D = [
 ("boss_od", "ins3_hole_d + 2*boss_wall", "Derived: corner boss diameter; also twice the outside corner radius."),
 ("corner_r", "boss_od/2", "Derived: outside corner radius."),
 ("cav_r", "corner_r - wall", "Derived: inside corner radius."),
 ("cav_hw", "pcb_w/2 + max(board_gap, max(usbc_over, hdmi0_over, hdmi1_over, audio_over) + port_clear)", "Derived: cavity half-width."),
 ("boss_dy", "cav_hw - cav_r - (pcb_w/2 - pcb_r)", "Derived: corner boss centre to board corner arc centre, along Y."),
 ("corner_hl", "pcb_l/2 - pcb_r + cav_r + sqrt((pcb_r + boss_clear + boss_od/2)^2 - boss_dy^2)", "Derived: cavity half-length at which a corner boss clears the board's corner."),
 ("conn_x", "pcb_l/2 + max(usb2_over, usb3_over, ethernet_over)", "Derived: furthest +X connector face."),
 ("cav_xn", "corner_hl", "Derived: cavity extent towards -X."),
 ("cav_xp", "max(corner_hl, conn_x + boss_clear + boss_od/2 + cav_r)", "Derived: cavity extent towards +X."),
 ("out_xn", "cav_xn + wall", "Derived: outside extent towards -X."),
 ("out_xp", "cav_xp + wall", "Derived: outside extent towards +X."),
 ("out_hw", "cav_hw + wall", "Derived: outside half-width."),
 ("boss_xn", "cav_xn - cav_r", "Derived: -X corner boss centres."),
 ("boss_xp", "cav_xp - cav_r", "Derived: +X corner boss centres."),
 ("boss_y", "cav_hw - cav_r", "Derived: corner boss centre Y."),
 ("z_pcb_bot", "floor_t + standoff_h", "Derived: board underside."),
 ("z_pcb_top", "z_pcb_bot + pcb_t", "Derived: board top."),
 ("z_rim", f"z_pcb_top + {TALLEST} + top_clear", "Derived: base rim, where the lid sits."),
 ("z_lt", "z_rim + lid_t", "Derived: lid top."),
 ("lid_reach", "lid_screw_len - (lid_t - cb_depth)", "Derived: how far each lid screw reaches below the lid."),
 ("ins3_depth", "max(ins3_len + 0.5 mm, lid_reach + tip_gap)", "Derived: corner boss insert hole depth."),
 ("hx0", "-pcb_l/2 + hole_x0", "Derived: left mounting holes, world X."),
 ("hx1", "-pcb_l/2 + hole_x0 + hole_px", "Derived: right mounting holes, world X."),
 ("hy0", "-pcb_w/2 + hole_y0", "Derived: lower mounting holes, world Y."),
 ("hy1", "-pcb_w/2 + hole_y0 + hole_py", "Derived: upper mounting holes, world Y."),
 ("vent_x0", "-(vent_count - 1)*vent_pitch/2", "Derived: first floor vent slot centre X."),
 ("pin_d", "pcb_hole_d - 2*pin_clear", "Derived: locating pin diameter."),
 ("pin_bore_d", "pin_d + 2*pin_clear", "Derived: bore for the pin tip in each clamp post."),
 ("z_post", "z_pcb_top + clamp_gap", "Derived: clamp post ends, just above the board."),
 ("pin_bore_depth", "pin_proud - clamp_gap + 0.5 mm", "Derived: pin bore depth, 0.5 mm past the pin tip."),
 ("fx", "-pcb_l/2 + soc_bx", "Derived: fan centre X, over the SoC."),
 ("fy", "-pcb_w/2 + soc_by", "Derived: fan centre Y, over the SoC."),
 ("fp", "fan_s/2 + fan_clear", "Derived: fan pocket half-size."),
 ("gin", "fp + guard_wall", "Derived: guard wall outside half-size."),
 ("gs", "gin + head_r + 0.5 mm", "Derived: guard screw offset from the fan centre, at the middle of each side, so each head clears the guard wall by 0.5 mm."),
 ("ear_r", "clear_d/2 + 1.8 mm", "Derived: guard flange arm half-width and end radius, round each screw."),
 ("g_pocket_h", "fan_h - pocket_d + fan_clamp", "Derived: guard pocket height above the lid's top."),
 ("g_h", "g_pocket_h + guard_top_t", "Derived: guard height."),
 ("g_reach", "guard_screw_len - guard_flange_t", "Derived: how far each guard screw reaches into the lid."),
 ("gins_depth", "max(ins3_len + 0.5 mm, g_reach + tip_gap)", "Derived: guard insert hole depth from the lid's top."),
 ("gboss_h", "max(1 mm, gins_depth + 1 mm - lid_t)", "Derived: guard insert boss height below the lid, so 1 mm stays under each insert hole."),
 ("slot_x0", "fx - (slot_count - 1)*slot_pitch/2", "Derived: first grille slot centre X."),
 ("px", "-pcb_l/2 + led_bx", "Derived: light pipe centre X."),
 ("py", "-pcb_w/2 + led_by", "Derived: light pipe centre Y."),
 ("flange_d", "pipe_d + flange_extra", "Derived: light pipe flange diameter."),
 ("z_pipe", "z_pcb_top + pipe_gap", "Derived: light pipe's lower end."),
]
for n, e, cm in D: add("parameters.add", name=n, expression=e, comment=cm)

def rect(cx, cy, w, h):
    add("sketch.rectangle.two_point", p0=[f"({cx}) - ({w})/2", f"({cy}) - ({h})/2"], p1=[f"({cx}) + ({w})/2", f"({cy}) + ({h})/2"])

def sk(name, z=None, plane="XY"):
    add("sketch.create", plane=plane, name=name, **({"offset": z} if z else {}))

def rounded(name, xn, xp, hw, r, z=None):
    sk(name, z)
    add("sketch.rectangle.rounded", p0=[f"-{xn}", f"-{hw}"], p1=[xp, hw], radius=r)
    add("sketch.finish")

CORNERS = [("-boss_xn", "-boss_y"), ("-boss_xn", "boss_y"), ("boss_xp", "-boss_y"), ("boss_xp", "boss_y")]
HOLES = [(x, y) for x in ("hx0", "hx1") for y in ("hy0", "hy1")]
GUARD = [("fx - gs", "fy"), ("fx + gs", "fy"), ("fx", "fy - gs"), ("fx", "fy + gs")]  # mid-sides, clear of the light pipe

# --- Base ---------------------------------------------------------------------------------------
rounded("Base Outline", "out_xn", "out_xp", "out_hw", "corner_r")
add("solid.extrude", sketch="Base Outline", distance="z_rim", name="Base Block", body_name="Base")
rounded("Cavity Outline", "cav_xn", "cav_xp", "cav_hw", "cav_r", "z_rim")
add("solid.extrude", sketch="Cavity Outline", distance="z_rim - floor_t", direction="negative", operation="cut", targets=["Base"], name="Cavity")
sk("Corner Boss Profiles", "floor_t")
for x, y in CORNERS: add("sketch.circle.center", center=[x, y], diameter="boss_od")
add("sketch.finish")
add("solid.extrude", sketch="Corner Boss Profiles", distance="z_rim - floor_t", operation="join", targets=["Base"], name="Corner Bosses")
for i, (x, y) in enumerate(CORNERS):
    add("solid.hole", position=[x, y, "z_rim"], diameter="ins3_hole_d", depth="ins3_depth", type="simple", name=f"Corner Insert Hole {i+1}", targets=["Base"])
sk("Standoff Profiles", "floor_t")
for x, y in HOLES: add("sketch.circle.center", center=[x, y], diameter="post_od")
add("sketch.finish")
add("solid.extrude", sketch="Standoff Profiles", distance="standoff_h", operation="join", targets=["Base"], name="Standoffs")
sk("Pin Profiles", "z_pcb_bot")
for x, y in HOLES: add("sketch.circle.center", center=[x, y], diameter="pin_d")
add("sketch.finish")
add("solid.extrude", sketch="Pin Profiles", distance="pcb_t + pin_proud", operation="join", targets=["Base"], name="Locating Pins")
for name, edge, *_ in PORTS:
    cz = f"z_pcb_top + {name}_h/2"
    if edge == "-Y":
        sk(f"Cutout {name}", "-cav_hw", "XZ")
        rect(f"-pcb_l/2 + {name}_pos", f"-({cz})", f"{name}_w + 2*plug_margin", f"{name}_h + 2*plug_margin")
        add("sketch.finish")
        add("solid.extrude", sketch=f"Cutout {name}", distance="wall + 1 mm", direction="negative", operation="cut", targets=["Base"], name=f"Cutout {name}")
    else:
        sk(f"Cutout {name}", "cav_xp", "YZ")
        rect(f"-pcb_w/2 + {name}_pos", cz, f"{name}_w + 2*plug_margin", f"{name}_h + 2*plug_margin")
        add("sketch.finish")
        add("solid.extrude", sketch=f"Cutout {name}", distance="wall + 1 mm", operation="cut", targets=["Base"], name=f"Cutout {name}")
sk("Floor Vents", "floor_t")
rect("vent_x0", 0, "vent_w", "vent_len")
add("sketch.finish")
add("solid.extrude", sketch="Floor Vents", distance="floor_t + 1 mm", direction="negative", operation="cut", targets=["Base"], name="Floor Vents")
add("solid.pattern.rectangular", features=["Floor Vents"], dir1=[1, 0, 0], count1="vent_count", spacing1="vent_pitch", name="Floor Vents Pattern")

# --- Lid ----------------------------------------------------------------------------------------
rounded("Lid Outline", "out_xn", "out_xp", "out_hw", "corner_r", "z_rim")
add("solid.extrude", sketch="Lid Outline", distance="lid_t", name="Lid Plate", body_name="Lid")
sk("Clamp Post Profiles", "z_post")
for x, y in HOLES: add("sketch.circle.center", center=[x, y], diameter="post_od")
add("sketch.finish")
add("solid.extrude", sketch="Clamp Post Profiles", distance="z_rim - z_post", operation="join", targets=["Lid"], name="Clamp Posts")
for i, (x, y) in enumerate(HOLES):
    add("solid.hole", position=[x, y, "z_post"], diameter="pin_bore_d", depth="pin_bore_depth", type="simple", direction=[0, 0, 1],
        name=f"Pin Bore {i+1}", targets=["Lid"])
sk("Guard Boss Profiles", "z_rim - gboss_h")
for x, y in GUARD: add("sketch.circle.center", center=[x, y], diameter="boss_od")
add("sketch.finish")
add("solid.extrude", sketch="Guard Boss Profiles", distance="gboss_h", operation="join", targets=["Lid"], name="Guard Bosses")
sk("Fan Pocket", "z_lt")
rect("fx", "fy", "2*fp", "2*fp")
add("sketch.finish")
add("solid.extrude", sketch="Fan Pocket", distance="pocket_d", direction="negative", operation="cut", targets=["Lid"], name="Fan Pocket")
sk("Fan Opening", "z_lt")
add("sketch.circle.center", center=["fx", "fy"], diameter="fan_open_d")
add("sketch.finish")
add("solid.extrude", sketch="Fan Opening", distance="lid_t + 1 mm", direction="negative", operation="cut", targets=["Lid"], name="Fan Opening")
for i, (x, y) in enumerate(GUARD):
    add("solid.hole", position=[x, y, "z_lt"], diameter="ins3_hole_d", depth="gins_depth", type="simple", name=f"Guard Insert Hole {i+1}", targets=["Lid"])
for i, (x, y) in enumerate(CORNERS):
    add("solid.hole", position=[x, y, "z_lt"], clearance="M3", fit="normal", head="ISO 4762", head_gap="0.3 mm", name=f"Lid Screw Hole {i+1}", targets=["Lid"])
sk("Light Pipe Bore", "z_lt")
add("sketch.circle.center", center=["px", "py"], diameter="pipe_d + 2*pipe_clear")
add("sketch.finish")
add("solid.extrude", sketch="Light Pipe Bore", distance="lid_t + 1 mm", direction="negative", operation="cut", targets=["Lid"], name="Light Pipe Bore")

# --- Fan Guard ----------------------------------------------------------------------------------
# the flange is two crossing arms with round ends concentric with the screws, so its corners stay clear of the light pipe
sk("Guard Flange X", "z_lt")
add("sketch.slot.center_to_center", p0=["fx - gs", "fy"], p1=["fx + gs", "fy"], width="2*ear_r")
add("sketch.finish")
add("solid.extrude", sketch="Guard Flange X", distance="guard_flange_t", name="Guard Flange X", body_name="Fan Guard")
sk("Guard Flange Y", "z_lt")
add("sketch.slot.center_to_center", p0=["fx", "fy - gs"], p1=["fx", "fy + gs"], width="2*ear_r")
add("sketch.finish")
add("solid.extrude", sketch="Guard Flange Y", distance="guard_flange_t", operation="join", targets=["Fan Guard"], name="Guard Flange Y")
sk("Guard Wall", "z_lt")
rect("fx", "fy", "2*gin", "2*gin")
add("sketch.finish")
add("solid.extrude", sketch="Guard Wall", distance="g_h", operation="join", targets=["Fan Guard"], name="Guard Wall")
sk("Guard Pocket", "z_lt")
rect("fx", "fy", "2*fp", "2*fp")
add("sketch.finish")
add("solid.extrude", sketch="Guard Pocket", distance="g_pocket_h", operation="cut", targets=["Fan Guard"], name="Guard Pocket")
sk("Grille Slot", "z_lt + g_h")
rect("slot_x0", "fy", "slot_w", "slot_len")
add("sketch.finish")
add("solid.extrude", sketch="Grille Slot", distance="guard_top_t + 1 mm", direction="negative", operation="cut", targets=["Fan Guard"], name="Grille Slot")
add("solid.pattern.rectangular", features=["Grille Slot"], dir1=[1, 0, 0], count1="slot_count", spacing1="slot_pitch", name="Grille Slots")
for i, (x, y) in enumerate(GUARD):
    add("solid.hole", position=[x, y, "z_lt + guard_flange_t"], diameter="clear_d", depth="guard_flange_t", type="simple", name=f"Guard Screw Hole {i+1}", targets=["Fan Guard"])

# --- Light Pipe ---------------------------------------------------------------------------------
sk("Pipe Flange", "z_rim - flange_t")
add("sketch.circle.center", center=["px", "py"], diameter="flange_d")
add("sketch.finish")
add("solid.extrude", sketch="Pipe Flange", distance="flange_t", name="Pipe Flange", body_name="Light Pipe")
sk("Pipe Shaft", "z_pipe")
add("sketch.circle.center", center=["px", "py"], diameter="pipe_d")
add("sketch.finish")
add("solid.extrude", sketch="Pipe Shaft", distance="z_lt + pipe_proud - z_pipe", operation="join", targets=["Light Pipe"], name="Pipe Shaft")

# print faces are picked at the default positions; each keeps its face as parameters change
add("body.print_face", body="Base", point=[-46, 0, 0])           # floor
add("body.print_face", body="Lid", point=[40, 0, 31.4])          # top face, printed upside down
add("body.print_face", body="Fan Guard", point=[-13.25, -13.325, 31.4])  # flange underside
add("body.print_face", body="Light Pipe", point=[-40, -18.15, 9.4])      # lower end
add("inspect.interference")
out = sys.argv[1] if len(sys.argv) > 1 else "build.json"
json.dump({"commands": c}, open(out, "w"), indent=1)

x = [k for k in c if k["command"] != "inspect.interference"]
def mv(bodies, t): x.append({"command": "solid.move", "params": {"bodies": bodies, "translate": t, "name": "Explode " + bodies[0]}})
mv(["Light Pipe"], [0, 0, 25]); mv(["Lid"], [0, 0, 45]); mv(["Fan Guard"], [0, 0, 80])
json.dump({"commands": x}, open(out.replace("build.json", "exploded-build.json"), "w"), indent=1)
