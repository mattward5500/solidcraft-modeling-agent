"""Writes build.json (and exploded-build.json) for smart-sensor-node. Edit this, not build.json.

A battery sensor node for an ESP32-DevKitC V4 and a 2 x AA holder, in four printed parts:
- Wall Plate: screws to the wall through two keyholes (the wall-hook-keyhole keyhole) and carries
  a tongue on its front face.
- Enclosure: a box open at the bottom. Its thick back wall has a pocket, open toward the wall, that
  is pushed straight onto the tongue; the tongue rests on the heel under the pocket, and one M3 screw
  from below through the heel into an insert in the tongue holds it. Sensor window in the front, vent slots in both sides, two rails pairs on the
  side walls for the board carrier, and two insert pads for the battery door.
- Board Carrier: a plate that slides up into the rails. The DevKitC slides down onto it from the
  top before it goes in: its header bodies rest on the plate, the pins run in two slots open at the
  top, side rails with lips locate the board, and a stop takes its weight.
- Battery Door: closes the bottom, located by a lip, held by two M3 screws into the pads; a frame
  on it holds the 2 x AA holder, and its top face holds the carrier up.

Coordinates: the wall is the plane Y = 0 (+Y out of the wall), Z up, X across. The enclosure's
bottom edge and the door's top face are Z = 0. Sketches on XZ map (x, y) to (X, -Z), normal +Y;
on YZ (x, y) to (Y, Z), normal +X.
"""
import json, sys
c = []
def add(cmd, **p): c.append({"command": cmd, "params": p})

P = [
 ("in_w", "80 mm", "Inside width of the enclosure (X). Range 80 to 110 mm.", True),
 ("in_d", "48 mm", "Inside depth of the enclosure, back wall to front wall (Y). Range 48 to 70 mm.", True),
 ("in_h", "100 mm", "Inside height of the enclosure (Z). Range 100 to 140 mm.", True),
 ("en_wall", "2.4 mm", "Enclosure wall thickness. Range 2 to 3.2 mm.", True),
 ("mount_clear", "0.3 mm", "Clearance per side between the tongue and the enclosure's pocket. Take it from the fit-test-coupon. Range 0.15 to 0.5 mm.", True),
 ("tongue_w", "30 mm", "Tongue width (X). Range 20 to 40 mm.", False),
 ("tongue_h", "30 mm", "Tongue height (Z). Range 20 to 40 mm.", False),
 ("carrier_clear", "0.3 mm", "Clearance between the board carrier and its rails. Take it from the fit-test-coupon. Range 0.15 to 0.5 mm.", True),
 ("board_clear", "0.4 mm", "Clearance round the DevKitC's board and pins on the carrier. Range 0.2 to 0.8 mm.", True),
 ("door_clear", "0.3 mm", "Clearance per side between the door's lip and the enclosure opening. Take it from the fit-test-coupon. Range 0.15 to 0.5 mm.", True),
 ("holder_clear", "0.5 mm", "Clearance per side round the 2 x AA holder in its frame. Range 0.3 to 1 mm.", True),
 ("win_w", "14 mm", "Sensor window width. Range 10 to 25 mm.", True),
 ("win_h", "14 mm", "Sensor window height. Range 10 to 25 mm.", True),
 ("vent_w", "2 mm", "Vent slot width. Range 1.5 to 3 mm.", False),
 ("vent_l", "24 mm", "Vent slot length between end centres. Range 16 to 30 mm.", False),
 # keyhole, as wall-hook-keyhole
 ("head_clear", "0.6 mm", "Keyhole head channel clearance over the 5.5 mm head. Take it from fit-test-coupon. Range 0.3 to 1 mm.", False),
 ("shank_clear", "0.4 mm", "Keyhole shank slot clearance over the 3 mm shank. Take it from fit-test-coupon. Range 0.2 to 0.8 mm.", False),
]
for n, e, cm, f in P: add("parameters.add", name=n, expression=e, comment=cm, favorite=f)
D = [
 # bought parts
 ("board_l", "48.2 mm", "Cited: ESP32-DevKitC V4 board length along its headers (Espressif, Board Dimensions)."),
 ("board_ol", "54.4 mm", "Cited: ESP32-DevKitC V4 overall length with the module's overhang (Espressif)."),
 ("board_w", "27.9 mm", "Cited: ESP32-DevKitC V4 board width (Espressif)."),
 ("row_pitch", "25.4 mm", "Scaled from Espressif's Board Dimensions image (27.9 mm wide, rows about 1.27 mm in from each edge): header row spacing."),
 ("pcb_t", "1.6 mm", "Assumed: DevKitC board thickness, not given by Espressif."),
 ("hb", "2.5 mm", "Assumed: header plastic body height under the board."),
 ("pin_below", "6 mm", "Assumed: header pin length below the plastic body."),
 ("front_gap", "3 mm", "Assumed: room above the board's front face for solder joints and pin ends under the carrier lips."),
 ("holder_l", "58.2 mm", "Cited: Adafruit 4194 2 x AA holder length."),
 ("holder_d", "32 mm", "Cited: Adafruit 4194 2 x AA holder width."),
 ("holder_h", "13.6 mm", "Cited: Adafruit 4194 2 x AA holder height."),
 # hardware (inventory)
 ("head_d", "5.5 mm", "Fixed: ISO 4762 M3 head diameter (hardware/INVENTORY.md)."),
 ("head_h", "3 mm", "Fixed: ISO 4762 M3 head height (hardware/INVENTORY.md)."),
 ("shank_d", "3 mm", "Fixed: M3 nominal shank diameter."),
 ("insert_hole_d", "4 mm", "Fixed: hole for the M3 x 5.7 heat-set insert (inventory)."),
 ("clear_d", "3.4 mm", "Fixed: M3 clearance hole."),
 ("cbore_d", "6.5 mm", "Fixed: counterbore for the M3 head, 5.5 mm plus 1 mm."),
 ("cbore_h", "3.5 mm", "Fixed: counterbore depth, the 3 mm head plus 0.5 mm."),
 # layout constants
 ("back_t", "8 mm", "Fixed: wall plate thickness, the keyhole depth plus front skin (wall-hook-keyhole's back_t)."),
 ("tongue_d", "8 mm", "Fixed: tongue depth, room for the insert (4 mm hole and 1.6 mm wall each side, plus 0.4 mm)."),
 ("heel_h", "6 mm", "Fixed: heel under the pocket: the counterbore plus 2.5 mm of plastic the screw passes."),
 ("pin_room", "5 mm", "Fixed: room behind the carrier for the pins that pass through it."),
 ("ct", "2.4 mm", "Fixed: carrier plate thickness."),
 ("rib_t", "1.6 mm", "Fixed: thickness of each carrier rail rib."),
 ("rib_p", "2 mm", "Fixed: how far each carrier rail rib stands off the side wall."),
 ("rail_w", "2 mm", "Fixed: width of the board rails on the carrier."),
 ("lip_over", "1.5 mm", "Fixed: how far each board rail's lip reaches over the board's edge."),
 ("lip_tk", "1.6 mm", "Fixed: thickness of each board rail's lip."),
 ("lip_t", "1.6 mm", "Fixed: door lip wall thickness."),
 ("lip_h", "4 mm", "Fixed: door lip height."),
 ("door_t", "5 mm", "Fixed: door plate thickness: the counterbore plus 1.5 mm."),
 ("frame_t", "1.6 mm", "Fixed: battery frame wall thickness."),
 ("frame_h", "5 mm", "Fixed: battery frame height."),
 ("pad", "8 mm", "Fixed: door screw pad size, the 4.6 mm insert plus 1.6 mm wall each side, rounded up."),
 ("lip_t_key", "2 mm", "Fixed: keyhole lip, wall-hook-keyhole's lip_t."),
 ("head_gap", "0.5 mm", "Fixed: keyhole head channel depth beyond the head, wall-hook-keyhole's default."),
 ("travel", "8 mm", "Fixed: keyhole drop, wall-hook-keyhole's default."),
 ("key_margin", "10 mm", "Fixed: wall plate top to each keyhole's slot top."),
 ("key_in", "15 mm", "Fixed: keyhole centre in from each side of the wall plate."),
 # derived
 ("bw", "tongue_d + mount_clear + en_wall", "Derived: enclosure back wall thickness, the pocket plus a wall."),
 ("en_w", "in_w + 2*en_wall", "Derived: enclosure outside width; also the wall plate's width."),
 ("en_h", "in_h + en_wall", "Derived: enclosure outside height; also the wall plate's height."),
 ("back_in", "back_t + bw", "Derived: Y of the enclosure's inside back face."),
 ("front_in", "back_in + in_d", "Derived: Y of the enclosure's inside front face."),
 ("front_out", "front_in + en_wall", "Derived: Y of the enclosure's front face."),
 ("tz0", "heel_h", "Derived: Z of the tongue's underside, which rests on the heel."),
 ("ty", "back_t + tongue_d/2", "Derived: Y of the tongue's insert and the heel screw."),
 ("cpy", "back_in + pin_room", "Derived: Y of the carrier plate's back face."),
 ("cf", "cpy + ct", "Derived: Y of the carrier plate's front face, where the header bodies rest."),
 ("z1", "lip_h + 0.5 mm", "Derived: top of the carrier's narrow foot, clear of the door lip."),
 ("foot_x", "in_w/2 - door_clear - lip_t - 0.5 mm", "Derived: half-width of the carrier's foot, inside the door lip."),
 ("bz0", "holder_h + 6.4 mm", "Derived: Z of the board's lower end, above the battery holder."),
 ("bx", "board_w/2 + board_clear", "Derived: half the gap between the board rails."),
 ("pcb_y", "cf + hb", "Derived: Y of the board's back face."),
 ("lip_y", "pcb_y + pcb_t + front_gap", "Derived: Y of the board rail lips' back face."),
 ("hy0", "cf + 1 mm + frame_t + holder_clear", "Derived: Y of the battery holder's back face, its frame 1 mm in front of the carrier."),
 ("pad_y", "back_in + in_d/2 - pad/2", "Derived: Y of the door screw pads' back face."),
 ("pad_x", "in_w/2 - pad/2", "Derived: X of the door screws."),
 ("channel_w", "head_d + head_clear", "Derived: keyhole head channel width."),
 ("entry_d", "channel_w + 1 mm", "Derived: keyhole round entry."),
 ("slot_w", "shank_d + shank_clear", "Derived: keyhole shank slot width."),
 ("key_depth", "lip_t_key + head_h + head_gap", "Derived: keyhole depth from the wall plate's back face."),
 ("z_top", "en_h - key_margin", "Derived: Z of each keyhole's slot top, where the wall screw ends up."),
 ("z_entry", "z_top - travel", "Derived: Z of each keyhole's entry."),
 ("win_z", "in_h - 15 mm", "Derived: Z of the sensor window's centre."),
]
for n, e, cm in D: add("parameters.add", name=n, expression=e, comment=cm)

def sk(name, plane, offset=None):
    add("sketch.create", plane=plane, name=name, **({"offset": offset} if offset else {}))
def rect(x0, x1, y0, y1):
    add("sketch.rectangle.two_point", p0=[x0, y0], p1=[x1, y1])
def fin(): add("sketch.finish")
def ext(sketch, dist, name, body=None, op=None, targets=None, **kw):
    p = dict(sketch=sketch, distance=dist, name=name, **kw)
    if body: p["body_name"] = body
    if op: p["operation"] = op
    if targets: p["targets"] = targets
    add("solid.extrude", **p)

# ===== Wall Plate: XZ sketch (x = X, y = -Z), extruded +Y from the wall
sk("Wall Plate Outline", "XZ"); rect("-en_w/2", "en_w/2", "0 mm", "-en_h"); fin()
ext("Wall Plate Outline", "back_t", "Wall Plate Block", body="Wall Plate")
sk("Tongue Outline", "XZ", "back_t"); rect("-tongue_w/2", "tongue_w/2", "-tz0", "-(tz0 + tongue_h)"); fin()
ext("Tongue Outline", "tongue_d", "Tongue", op="join", targets=["Wall Plate"])
add("solid.hole", position=["0 mm", "ty", "tz0"], diameter="insert_hole_d", depth="6.5 mm", type="simple", name="Tongue Insert Hole", targets=["Wall Plate"])
# two keyholes, wall-hook-keyhole's: entry, shank slot through the lip, head channel behind it
for i, s in enumerate(("-", "")):
    kx = f"{s}(en_w/2 - key_in)"
    sk(f"Keyhole Entry {i+1}", "XZ"); add("sketch.circle.center", center=[kx, "-z_entry"], diameter="entry_d"); fin()
    ext(f"Keyhole Entry {i+1}", "key_depth", f"Keyhole Entry {i+1}", op="cut", targets=["Wall Plate"])
    sk(f"Shank Slot {i+1}", "XZ"); add("sketch.slot.center_to_center", p0=[kx, "-z_entry"], p1=[kx, "-z_top"], width="slot_w"); fin()
    ext(f"Shank Slot {i+1}", "lip_t_key", f"Shank Slot {i+1}", op="cut", targets=["Wall Plate"])
    sk(f"Head Channel {i+1}", "XZ", "lip_t_key"); add("sketch.slot.center_to_center", p0=[kx, "-z_entry"], p1=[kx, "-z_top"], width="channel_w"); fin()
    ext(f"Head Channel {i+1}", "head_h + head_gap", f"Head Channel {i+1}", op="cut", targets=["Wall Plate"])

# ===== Enclosure: block, cavity open at the bottom, pocket for the tongue open at the top
sk("Enclosure Outline", "XY"); rect("-en_w/2", "en_w/2", "back_t", "front_out"); fin()
ext("Enclosure Outline", "en_h", "Enclosure Block", body="Enclosure")
sk("Cavity Outline", "XY"); rect("-in_w/2", "in_w/2", "back_in", "front_in"); fin()
ext("Cavity Outline", "in_h", "Cavity", op="cut", targets=["Enclosure"])
sk("Pocket Outline", "XY", "tz0"); rect("-(tongue_w/2 + mount_clear)", "tongue_w/2 + mount_clear", "back_t", "back_t + tongue_d + mount_clear"); fin()
ext("Pocket Outline", "tongue_h + mount_clear", "Tongue Pocket", op="cut", targets=["Enclosure"])
add("solid.hole", position=["0 mm", "ty", "0 mm"], diameter="clear_d", depth="heel_h", type="counterbore",
    cb_diameter="cbore_d", cb_depth="cbore_h", name="Heel Screw Hole", targets=["Enclosure"])
# sensor window in the front wall (XZ, offset to the front wall's inner face)
sk("Sensor Window", "XZ", "front_in"); rect("-win_w/2", "win_w/2", "-(win_z - win_h/2)", "-(win_z + win_h/2)"); fin()
ext("Sensor Window", "en_wall", "Sensor Window", op="cut", targets=["Enclosure"])
# vents: three slots low and three high in both side walls, ahead of the carrier (YZ: x = Y, y = Z)
sk("Vent Slots", "YZ")
for z in ("12 mm", "17 mm", "22 mm", "in_h - 22 mm", "in_h - 27 mm", "in_h - 32 mm"):
    add("sketch.slot.center_to_center", p0=["front_in - 6 mm - vent_l", z], p1=["front_in - 6 mm", z], width="vent_w")
fin()
ext("Vent Slots", "en_w + 2 mm", "Vents", op="cut", targets=["Enclosure"], direction="symmetric")
# carrier rails: two ribs on each side wall, the carrier plate between them
sk("Carrier Rail Ribs", "XY", "z1")
for s in ("-", ""):
    xo, xi = f"{s}(in_w/2)", f"{s}(in_w/2 - rib_p)"
    rect(xi, xo, "cpy - carrier_clear - rib_t", "cpy - carrier_clear")
    rect(xi, xo, "cf + carrier_clear", "cf + carrier_clear + rib_t")
fin()
ext("Carrier Rail Ribs", "in_h - z1", "Carrier Rails", op="join", targets=["Enclosure"], profiles="all")
# door screw pads on the side walls, each with an insert
sk("Door Pads", "XY")
for s in ("-", ""):
    rect(f"{s}(in_w/2 - pad)", f"{s}(in_w/2)", "pad_y", "pad_y + pad")
fin()
ext("Door Pads", "pad", "Door Pads", op="join", targets=["Enclosure"], profiles="all")
for i, s in enumerate(("-", "")):
    add("solid.hole", position=[f"{s}pad_x", "pad_y + pad/2", "0 mm"], diameter="insert_hole_d", depth="7 mm", type="simple", name=f"Door Insert Hole {i+1}", targets=["Enclosure"])

# ===== Board Carrier: plate (XZ profile with a narrow foot), pin slots, board rails with lips, stop
sk("Carrier Profile", "XZ", "cpy")
add("sketch.line", closed=True, points=[["-foot_x", "0 mm"], ["foot_x", "0 mm"], ["foot_x", "-z1"], ["in_w/2 - carrier_clear", "-z1"],
    ["in_w/2 - carrier_clear", "-(in_h - carrier_clear)"], ["-(in_w/2 - carrier_clear)", "-(in_h - carrier_clear)"], ["-(in_w/2 - carrier_clear)", "-z1"], ["-foot_x", "-z1"]])
fin()
ext("Carrier Profile", "ct", "Carrier Plate", body="Board Carrier")
sk("Pin Slots", "XZ", "cpy")
for s in ("-", ""):
    rect(f"{s}row_pitch/2 - 1.27 mm - board_clear", f"{s}row_pitch/2 + 1.27 mm + board_clear", "-(bz0 - 1 mm)", "-in_h")
fin()
ext("Pin Slots", "ct", "Pin Slots", op="cut", targets=["Board Carrier"], profiles="all")
sk("Board Rails", "XZ", "cf")
for s in ("-", ""):
    rect(f"{s}bx", f"{s}(bx + rail_w)", "-bz0", "-(bz0 + board_l)")
fin()
ext("Board Rails", "lip_y + lip_tk - cf", "Board Rails", op="join", targets=["Board Carrier"], profiles="all")
sk("Board Rail Lips", "XZ", "lip_y")
for s in ("-", ""):
    rect(f"{s}(board_w/2 - lip_over)", f"{s}bx", "-bz0", "-(bz0 + board_l)")
fin()
ext("Board Rail Lips", "lip_tk", "Board Rail Lips", op="join", targets=["Board Carrier"], profiles="all")
sk("Board Stop", "XZ", "cf"); rect("-(bx + rail_w)", "bx + rail_w", "-(bz0 - 3 mm)", "-bz0"); fin()
ext("Board Stop", "hb + pcb_t + 1 mm", "Board Stop", op="join", targets=["Board Carrier"])

# ===== Battery Door: plate under the opening, lip, battery frame, two counterbored screw holes
sk("Door Outline", "XY", "-door_t"); rect("-en_w/2", "en_w/2", "back_in", "front_out"); fin()
ext("Door Outline", "door_t", "Door Plate", body="Battery Door")
sk("Door Lip Outer", "XY"); rect("-(in_w/2 - door_clear)", "in_w/2 - door_clear", "back_in + door_clear", "front_in - door_clear"); fin()
ext("Door Lip Outer", "lip_h", "Door Lip", op="join", targets=["Battery Door"])
sk("Door Lip Inner", "XY"); rect("-(in_w/2 - door_clear - lip_t)", "in_w/2 - door_clear - lip_t", "back_in + door_clear + lip_t", "front_in - door_clear - lip_t"); fin()
ext("Door Lip Inner", "lip_h", "Door Lip Inner", op="cut", targets=["Battery Door"])
sk("Pad Notches", "XY")
for s in ("-", ""):
    rect(f"{s}(in_w/2 - pad - door_clear)", f"{s}(in_w/2)", "pad_y - door_clear", "pad_y + pad + door_clear")
fin()
ext("Pad Notches", "lip_h", "Pad Notches", op="cut", targets=["Battery Door"], profiles="all")
sk("Battery Frame Outer", "XY"); rect("-(holder_l/2 + holder_clear + frame_t)", "holder_l/2 + holder_clear + frame_t", "hy0 - holder_clear - frame_t", "hy0 + holder_d + holder_clear + frame_t"); fin()
ext("Battery Frame Outer", "frame_h", "Battery Frame", op="join", targets=["Battery Door"])
sk("Battery Frame Inner", "XY"); rect("-(holder_l/2 + holder_clear)", "holder_l/2 + holder_clear", "hy0 - holder_clear", "hy0 + holder_d + holder_clear"); fin()
ext("Battery Frame Inner", "frame_h", "Battery Pocket", op="cut", targets=["Battery Door"])
for i, s in enumerate(("-", "")):
    add("solid.hole", position=[f"{s}pad_x", "pad_y + pad/2", "-door_t"], diameter="clear_d", depth="door_t", type="counterbore",
        cb_diameter="cbore_d", cb_depth="cbore_h", name=f"Door Screw Hole {i+1}", targets=["Battery Door"])

# ===== hardware: M3 x 8 socket heads, seated in each counterbore (heel and door)
add("parts.insert", family="socket_head_cap_screw", size="M3", length=8, at=[[1.7, 12, 3.5]], name="Heel Screw")
add("parts.insert", family="socket_head_cap_screw", size="M3", length=8, at=[[-34.3, 42.7, -1.5], [37.7, 42.7, -1.5]], name="Door Screws")

add("body.print_face", body="Wall Plate", point=[0, 0, 50])
add("body.print_face", body="Enclosure", point=[0, 69.1, 50])
add("body.print_face", body="Board Carrier", point=[0, 23.7, 90])
add("body.print_face", body="Battery Door", point=[0, 40, -5])
add("inspect.interference")
out = sys.argv[1] if len(sys.argv) > 1 else "build.json"
json.dump({"commands": c}, open(out, "w"), indent=1)

# exploded preview: the enclosure off the wall plate, the carrier and the door pulled down out of it
x = [k for k in c if k["command"] != "inspect.interference"]
def mv(bodies, t): x.append({"command": "solid.move", "params": {"bodies": bodies, "translate": t, "name": "Explode " + bodies[0]}})
mv(["Body1"], [0, 0, -40])
mv(["Enclosure"], [0, 90, 0])
mv(["Board Carrier"], [0, 90, -130])
mv(["Battery Door", "Body2", "Body2 (Door Screws:2)"], [0, 170, -50])
json.dump({"commands": x}, open(out.replace("build.json", "exploded-build.json"), "w"), indent=1)
