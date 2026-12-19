"""Writes build.json for electronics-enclosure. Edit this, not build.json.

A two-part printed case for a Raspberry Pi 4 Model B. Every board position comes from the
manufacturer's mechanical drawing and is held in the BOARD block below as fixed parameters; the
enclosure is derived from them, so another board needs only a new BOARD block.

World frame: X along the board's long edge, Y across it, origin at the board's centre in plan,
Z = 0 at the underside of the base. Board drawing coordinates (bx, by) run from the board's
lower-left corner, with the USB-C / micro HDMI / audio edge at by = 0 (the -Y wall) and the USB /
Ethernet edge at bx = pcb_l (the +X wall).
"""
import json, sys

c = []
def add(cmd, **p): c.append({"command": cmd, "params": p})

# --- Board data: Raspberry Pi 4 Model B mechanical drawing (see entry.json sources) ---------------
BOARD = [
 ("pcb_l", "85 mm", "Board length (drawing)."),
 ("pcb_w", "56 mm", "Board width (drawing)."),
 ("pcb_t", "1.4 mm", "Board thickness (drawing)."),
 ("pcb_r", "3 mm", "Board corner radius (drawing)."),
 ("hole_x0", "3.5 mm", "First mounting hole centre from the board's left edge (drawing)."),
 ("hole_y0", "3.5 mm", "First mounting hole centre from the board's bottom edge (drawing)."),
 ("hole_px", "58 mm", "Mounting hole pitch along X (drawing)."),
 ("hole_py", "49 mm", "Mounting hole pitch along Y (drawing)."),
 ("pcb_hole_d", "2.7 mm", "Mounting hole diameter, for M2.5 (drawing)."),
]
# Connectors on the board edges. Source: Raspberry Pi 4 Model B mechanical drawing (RP-008343-DS-1).
# Printed dimensions: positions 11.2 (3.5 + 7.7), 26.0 (+14.8), 39.5 (+13.5), audio 7.5 from the camera
# connector centreline (= 54.0 from the left edge, by the hole-to-jack distance), USB 9 and 27, Ethernet 45.75,
# heights Z = 3.2 / 3.0 / 6.0 / 16.0 / 13.5. Face widths, overhangs and total depths are not printed:
# they are scaled from the drawing's outlines at 160 % zoom (about 0.1 mm per pixel, so +/-0.2 mm) and rounded.
# Columns: name, edge, position along the edge from the board corner, face width, face height above the
# board's top, overhang past the board edge, total depth from the outer face inward.
PORTS = [
 # name            edge   pos     w      h      over   depth
 ("usbc",          "-Y", 11.2,   8.6,   3.2,   1.2,   7.4),
 ("hdmi0",         "-Y", 26.0,   7.2,   3.0,   1.4,   7.9),
 ("hdmi1",         "-Y", 39.5,   7.2,   3.0,   1.4,   7.9),
 ("audio",         "-Y", 54.0,   7.0,   6.0,   2.5,  15.0),
 ("usb2",          "+X",  9.0,  13.2,  16.0,   3.0,  17.7),
 ("usb3",          "+X", 27.0,  13.2,  16.0,   3.0,  17.7),
 ("ethernet",      "+X", 45.75, 15.6,  13.5,   3.0,  21.4),
]
TALLEST = "usb2_h"  # tallest part above the board, which sets the inside height

# --- Enclosure parameters (walked by check_entry.py) -----------------------------------------------
P = [
 ("wall", "2 mm", "Side wall thickness. Range 1.6 to 3 mm.", True),
 ("floor_t", "2 mm", "Base floor thickness. Range 1.6 to 3 mm.", False),
 ("board_gap", "1 mm", "Least gap from the board's -Y and +Y edges to the inside walls; grows when a -Y connector overhangs further. Range 0.5 to 2 mm.", True),
 ("standoff_h", "5 mm", "Standoff height: room under the board for its underside parts. Range 4 to 8 mm.", True),
 ("top_clear", "2 mm", "Space between the tallest connector and the lid. Range 1 to 5 mm.", False),
 ("port_clear", "0.5 mm", "Least gap between a connector's front and the inside wall, so the board drops straight in. Range 0.2 to 1 mm.", False),
 ("plug_margin", "1.5 mm", "Room per side round each connector face in its cutout, for the mating plug's moulding. Measure your cables. Range 0.5 to 3 mm.", True),
 ("lid_t", "5 mm", "Lid thickness; holds the 3.3 mm counterbores. Range 4.5 to 7 mm.", True),
 ("boss_wall", "2 mm", "Wall round each M3 insert in the lid bosses; the maker's minimum is 1.6 mm. Range 1.6 to 2.5 mm.", False),
 ("boss_clear", "0.5 mm", "Least gap between a lid boss and the board's corner. Range 0.3 to 1.5 mm.", False),
 ("standoff_wall", "1.6 mm", "Wall round each M2.5 insert in the standoffs; the maker's minimum is 1.6 mm. Range 1.6 to 2.2 mm.", False),
 ("tip_gap", "0.5 mm", "Space below each screw tip. Range 0.3 to 1.5 mm.", False),
 ("vent_count", "7", "Vent slots in the floor and the lid (each). Range 3 to 9.", True),
 ("vent_w", "2 mm", "Vent slot width; keep under 2.5 mm against fingers and tools. Range 1.5 to 2.5 mm.", True),
 ("vent_pitch", "5 mm", "Vent slot pitch. Range 4 to 6 mm.", False),
 ("vent_len", "30 mm", "Vent slot length, across the board. Range 15 to 34 mm.", True),
]

# --- Hardware data from the maker's tables ----------------------------------------------------------
HW = [
 ("ins3_d", "4.6 mm", "M3 x 5.7 insert outer diameter D1 (CNC Kitchen table)."),
 ("ins3_len", "5.7 mm", "M3 x 5.7 insert length L (CNC Kitchen table)."),
 ("ins3_hole_d", "4.0 mm", "M3 x 5.7 insert hole D3 (CNC Kitchen table)."),
 ("ins25_d", "4.6 mm", "M2.5 x 4.0 insert outer diameter D1 (CNC Kitchen table)."),
 ("ins25_len", "4.0 mm", "M2.5 x 4.0 insert length L (CNC Kitchen table)."),
 ("ins25_hole_d", "4.0 mm", "M2.5 x 4.0 insert hole D3 (CNC Kitchen table)."),
 ("lid_screw_len", "10 mm", "M3 x 10 socket head screw (ISO 4762)."),
 ("pcb_screw_len", "6 mm", "M2.5 x 6 socket head screw (ISO 4762)."),
 ("cb_depth", "3.3 mm", "M3 ISO 4762 head height k 3 mm plus the 0.3 mm head gap."),
]

for n, e, cm in BOARD: add("parameters.add", name=n, expression=e, comment="Fixed board constant: " + cm)
for name, edge, pos, w, h, over, depth in PORTS:
    for k, v, what in (("pos", pos, "centre along the edge from the board corner"), ("w", w, "face width"),
                       ("h", h, "face height above the board"), ("over", over, "overhang past the board edge"),
                       ("depth", depth, "body depth into the board")):
        add("parameters.add", name=f"{name}_{k}", expression=f"{v} mm", comment=f"Fixed board constant: {name} {what} (drawing).")
for n, e, cm, f in P:
    add("parameters.add", name=n, expression=e, comment=cm, favorite=f, **({"unit": ""} if n == "vent_count" else {}))
for n, e, cm in HW: add("parameters.add", name=n, expression=e, comment="Fixed hardware constant: " + cm)

D = [
 ("boss_od", "ins3_hole_d + 2*boss_wall", "Derived: lid boss diameter; also the outside corner radius x 2, so each boss is concentric with its corner."),
 ("corner_r", "boss_od/2", "Derived: outside corner radius."),
 ("cav_r", "corner_r - wall", "Derived: inside corner radius, concentric with the boss."),
 ("cav_hw", "pcb_w/2 + max(board_gap, max(usbc_over, hdmi0_over, hdmi1_over, audio_over) + port_clear)", "Derived: cavity half-width (Y): board_gap, or more so every -Y connector clears the wall by port_clear."),
 ("boss_dy", "cav_hw - cav_r - (pcb_w/2 - pcb_r)", "Derived: boss centre to board corner arc centre, along Y."),
 ("corner_hl", "pcb_l/2 - pcb_r + cav_r + sqrt((pcb_r + boss_clear + boss_od/2)^2 - boss_dy^2)",
  "Derived: cavity half-length at which a corner boss clears the board's rounded corner by boss_clear."),
 ("conn_x", "pcb_l/2 + max(usb2_over, usb3_over, ethernet_over)", "Derived: furthest +X connector face."),
 ("cav_xn", "corner_hl", "Derived: cavity extent towards -X, where the board edge has no connectors."),
 ("cav_xp", "max(corner_hl, conn_x + boss_clear + boss_od/2 + cav_r)",
  "Derived: cavity extent towards +X: the +X connectors span nearly the whole edge, so the bosses there sit beyond them, boss_clear clear."),
 ("out_xn", "cav_xn + wall", "Derived: outside extent towards -X."),
 ("out_xp", "cav_xp + wall", "Derived: outside extent towards +X."),
 ("out_hw", "cav_hw + wall", "Derived: outside half-width."),
 ("boss_xn", "cav_xn - cav_r", "Derived: -X lid boss centres, distance from the board centre."),
 ("boss_xp", "cav_xp - cav_r", "Derived: +X lid boss centres."),
 ("boss_y", "cav_hw - cav_r", "Derived: lid boss centre Y."),
 ("z_pcb_bot", "floor_t + standoff_h", "Derived: board underside."),
 ("z_pcb_top", "z_pcb_bot + pcb_t", "Derived: board top."),
 ("z_rim", f"z_pcb_top + {TALLEST} + top_clear", "Derived: base rim, where the lid sits."),
 ("standoff_od", "ins25_hole_d + 2*standoff_wall", "Derived: standoff diameter."),
 ("pcb_reach", "pcb_screw_len - pcb_t", "Derived: how far each board screw reaches below the board."),
 ("ins25_depth", "max(ins25_len + 0.5 mm, pcb_reach + tip_gap)", "Derived: standoff insert hole depth."),
 ("lid_reach", "lid_screw_len - (lid_t - cb_depth)", "Derived: how far each lid screw reaches below the lid."),
 ("ins3_depth", "max(ins3_len + 0.5 mm, lid_reach + tip_gap)", "Derived: lid boss insert hole depth."),
 ("hx0", "-pcb_l/2 + hole_x0", "Derived: left mounting holes, world X."),
 ("hx1", "-pcb_l/2 + hole_x0 + hole_px", "Derived: right mounting holes, world X."),
 ("hy0", "-pcb_w/2 + hole_y0", "Derived: lower mounting holes, world Y."),
 ("hy1", "-pcb_w/2 + hole_y0 + hole_py", "Derived: upper mounting holes, world Y."),
 ("vent_x0", "-(vent_count - 1)*vent_pitch/2", "Derived: first vent slot centre X."),
]
for n, e, cm in D: add("parameters.add", name=n, expression=e, comment=cm)

def rect(cx, cy, w, h):
    """A rectangle with both corners fixed by expressions, so the sketch is fully constrained."""
    add("sketch.rectangle.two_point", p0=[f"({cx}) - ({w})/2", f"({cy}) - ({h})/2"], p1=[f"({cx}) + ({w})/2", f"({cy}) + ({h})/2"])

def rounded(name, xn, xp, hw, r, z=None):
    add("sketch.create", plane="XY", name=name, **({"offset": z} if z else {}))
    add("sketch.rectangle.rounded", p0=[f"-{xn}", f"-{hw}"], p1=[xp, hw], radius=r)
    add("sketch.finish")

# --- Base ---------------------------------------------------------------------------------------
rounded("Base Outline", "out_xn", "out_xp", "out_hw", "corner_r")
add("solid.extrude", sketch="Base Outline", distance="z_rim", name="Base Block", body_name="Base")
rounded("Cavity Outline", "cav_xn", "cav_xp", "cav_hw", "cav_r", "z_rim")
add("solid.extrude", sketch="Cavity Outline", distance="z_rim - floor_t", direction="negative", operation="cut",
    targets=["Base"], name="Cavity")
# lid bosses: concentric with the outside corners, full height, merged into the walls
add("sketch.create", plane="XY", name="Lid Boss Profiles", offset="floor_t")
for sx in ("-boss_xn", "boss_xp"):
    for sy in ("-", ""):
        add("sketch.circle.center", center=[sx, f"{sy}boss_y"], diameter="boss_od")
add("sketch.finish")
add("solid.extrude", sketch="Lid Boss Profiles", distance="z_rim - floor_t", operation="join", targets=["Base"], name="Lid Bosses")
# board standoffs on the drawing's hole pattern
add("sketch.create", plane="XY", name="Standoff Profiles", offset="floor_t")
for x in ("hx0", "hx1"):
    for y in ("hy0", "hy1"):
        add("sketch.circle.center", center=[x, y], diameter="standoff_od")
add("sketch.finish")
add("solid.extrude", sketch="Standoff Profiles", distance="standoff_h", operation="join", targets=["Base"], name="Standoffs")
for x in ("hx0", "hx1"):
    for y in ("hy0", "hy1"):
        add("solid.hole", position=[x, y, "z_pcb_bot"], diameter="ins25_hole_d", depth="ins25_depth", type="simple",
            name=f"Standoff Insert Hole {x}{y}", targets=["Base"])
for sx in ("-boss_xn", "boss_xp"):
    for sy in ("-", ""):
        add("solid.hole", position=[sx, f"{sy}boss_y", "z_rim"], diameter="ins3_hole_d", depth="ins3_depth",
            type="simple", name=f"Lid Boss Insert Hole {'-' if sx[0] == '-' else '+'}x{sy or '+'}y", targets=["Base"])
# connector cutouts: each one the connector face plus plug_margin per side for the plug moulding, centred on the face
for name, edge, *_ in PORTS:
    cz = f"z_pcb_top + {name}_h/2"
    if edge == "-Y":
        # XZ: sketch x = world X, sketch y = world -Z, normal +Y; the plane sits on the inside face
        add("sketch.create", plane="XZ", name=f"Cutout {name}", offset="-cav_hw")
        rect(f"-pcb_l/2 + {name}_pos", f"-({cz})", f"{name}_w + 2*plug_margin", f"{name}_h + 2*plug_margin")
        add("sketch.finish")
        add("solid.extrude", sketch=f"Cutout {name}", distance="wall + 1 mm", direction="negative", operation="cut",
            targets=["Base"], name=f"Cutout {name}")
    else:
        # YZ: sketch x = world Y, sketch y = world Z, normal +X
        add("sketch.create", plane="YZ", name=f"Cutout {name}", offset="cav_xp")
        rect(f"-pcb_w/2 + {name}_pos", cz, f"{name}_w + 2*plug_margin", f"{name}_h + 2*plug_margin")
        add("sketch.finish")
        add("solid.extrude", sketch=f"Cutout {name}", distance="wall + 1 mm", operation="cut",
            targets=["Base"], name=f"Cutout {name}")

def vents(name, body, z, direction):
    add("sketch.create", plane="XY", name=name, offset=z)
    rect("vent_x0", 0, "vent_w", "vent_len")
    add("sketch.finish")
    add("solid.extrude", sketch=name, through_all=False, distance="floor_t + lid_t", direction=direction, operation="cut",
        targets=[body], name=name)
    add("solid.pattern.rectangular", features=[name], dir1=[1, 0, 0], count1="vent_count", spacing1="vent_pitch",
        name=f"{name} Pattern")

# inlet vents in the floor under the board
vents("Floor Vents", "Base", "floor_t", "negative")

# --- Lid ----------------------------------------------------------------------------------------
rounded("Lid Outline", "out_xn", "out_xp", "out_hw", "corner_r", "z_rim")
add("solid.extrude", sketch="Lid Outline", distance="lid_t", name="Lid Plate", body_name="Lid")
for sx in ("-boss_xn", "boss_xp"):
    for sy in ("-", ""):
        add("solid.hole", position=[sx, f"{sy}boss_y", "z_rim + lid_t"], clearance="M3", fit="normal",
            head="ISO 4762", head_gap="0.3 mm", name=f"Lid Screw Hole {'-' if sx[0] == '-' else '+'}x{sy or '+'}y", targets=["Lid"])
# outlet vents in the lid over the board, so warm air rises through the case
vents("Lid Vents", "Lid", "z_rim + lid_t", "negative")

# --- Board envelope, drawing-based ---------------------------------------------------------------
rounded("PCB Outline", "pcb_l/2", "pcb_l/2", "pcb_w/2", "pcb_r", "z_pcb_bot")
add("solid.extrude", sketch="PCB Outline", distance="pcb_t", name="PCB", body_name="Board Envelope")
for x in ("hx0", "hx1"):
    for y in ("hy0", "hy1"):
        add("solid.hole", position=[x, y, "z_pcb_top"], diameter="pcb_hole_d", type="simple", name=f"PCB Hole {x}{y}",
            targets=["Board Envelope"])
for name, edge, *_ in PORTS:
    add("sketch.create", plane="XY", name=f"Connector {name}", offset="z_pcb_top")
    if edge == "-Y":
        cx, cy = f"-pcb_l/2 + {name}_pos", f"-pcb_w/2 - {name}_over + {name}_depth/2"
        wd, ht = f"{name}_w", f"{name}_depth"
    else:
        cx, cy = f"pcb_l/2 + {name}_over - {name}_depth/2", f"-pcb_w/2 + {name}_pos"
        wd, ht = f"{name}_depth", f"{name}_w"
    rect(cx, cy, wd, ht)
    add("sketch.finish")
    add("solid.extrude", sketch=f"Connector {name}", distance=f"{name}_h", operation="join", targets=["Board Envelope"],
        name=f"Connector {name}")

# --- Inserts, drawing-based envelopes from the maker's table --------------------------------------
add("sketch.create", plane="XY", name="M2.5 Insert Profiles", offset="z_pcb_bot - ins25_len")
for x in ("hx0", "hx1"):
    for y in ("hy0", "hy1"):
        add("sketch.circle.center", center=[x, y], diameter="ins25_d")
add("sketch.finish")
add("solid.extrude", sketch="M2.5 Insert Profiles", distance="ins25_len", name="M2.5 Inserts", body_name="M2.5 Insert")
add("sketch.create", plane="XY", name="M3 Insert Profiles", offset="z_rim - ins3_len")
for sx in ("-boss_xn", "boss_xp"):
    for sy in ("-", ""):
        add("sketch.circle.center", center=[sx, f"{sy}boss_y"], diameter="ins3_d")
add("sketch.finish")
add("solid.extrude", sketch="M3 Insert Profiles", distance="ins3_len", name="M3 Inserts", body_name="M3 Insert")

# bores through the insert envelopes, so the screws pass
for x in ("hx0", "hx1"):
    for y in ("hy0", "hy1"):
        add("solid.hole", position=[x, y, "z_pcb_bot"], diameter="2.5 mm", type="simple", name=f"M2.5 Insert Bore {x}{y}",
            targets=["M2.5 Insert", "M2.5 Insert (2)", "M2.5 Insert (3)", "M2.5 Insert (4)"])
for sx in ("-boss_xn", "boss_xp"):
    for sy in ("-", ""):
        add("solid.hole", position=[sx, f"{sy}boss_y", "z_rim"], diameter="3 mm", type="simple",
            name=f"M3 Insert Bore {'-' if sx[0] == '-' else '+'}x{sy or '+'}y",
            targets=["M3 Insert", "M3 Insert (2)", "M3 Insert (3)", "M3 Insert (4)"])

# --- Screws: SolidCraft ISO 4762 standard parts, each picked on the bore wall it seats on, so a rigid
# joint holds it on that hole's rim and it follows the holes when parameters change -------------------
# board screws: picked on the PCB mounting hole wall just under its top rim (a pick seats on the nearest rim), heads on the board
add("parts.insert", family="socket_head_cap_screw", size="M2.5", length=6,
    at=[[-39 + 1.35, -24.5, 8.2], [-39 + 1.35, 24.5, 8.2], [19 + 1.35, -24.5, 8.2], [19 + 1.35, 24.5, 8.2]], name="M2.5 Board Screw")
# lid screws: picked on the clearance bore wall just under the counterbore floor, heads on that floor
add("parts.insert", family="socket_head_cap_screw", size="M3", length=10,
    at=[[-45.844 + 1.7, -29, 27.9], [-45.844 + 1.7, 29, 27.9], [50 + 1.7, -29, 27.9], [50 + 1.7, 29, 27.9]], name="M3 Lid Screw")

add("body.print_face", body="Base", point=[-20, 0, 0])
add("body.print_face", body="Lid", point=[-20, 0, 31.4])
# intended overlaps only: each brass insert melts into its printed hole
pairs = [["Base", f"M2.5 Insert{s}", "heat-set insert melts into its standoff hole"] for s in ("", " (2)", " (3)", " (4)")]
pairs += [["Base", f"M3 Insert{s}", "heat-set insert melts into its lid boss hole"] for s in ("", " (2)", " (3)", " (4)")]
add("inspect.interference", exclude_pairs=pairs)

json.dump({"commands": c}, open(sys.argv[1] if len(sys.argv) > 1 else "build.json", "w"), indent=1)
