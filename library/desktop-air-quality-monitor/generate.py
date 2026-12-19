"""Writes build.json, exploded-build.json and subassemblies/*.json for desktop-air-quality-monitor. Edit this, not those.

A desktop air-quality monitor in three printed parts and four reference bodies:
- Front Shell: a box open at the back. Vent slots in the bottom wall (air in) and the top wall (air out),
  two rail pairs with a front stop on each side wall that take the tray's tongues, and two insert pads
  at the back rim for the cover.
- Sensor Tray: a plate that slides in from the back along the rails. A cradle on its front face holds the
  particulate-sensor module by its edges (rails, lips, rests; its two air-port ends are left open); four
  standoffs with inserts on its back face carry the controller board.
- Rear Cover: closes the back, located by a lip, held by two M3 screws into the pads; a notch open to its
  bottom edge lets the USB cable pass without unplugging it.
Reference (bought or assumed) bodies, named "(ref)": the sensor module, the controller board, its tall
components, the USB plug and cable, and the two air-path keep-out boxes between the sensor ports and the vents.

Coordinates: front face of the shell is Y = 0 (+Y toward the back), Z up, X across, shell bottom is Z = 0.
Sketches on XZ map (x, y) to (X, -Z), normal +Y; on XY to (X, Y), normal +Z.

The sensor module is the swap: sm_l, sm_w, sm_h change the tray's cradle and nothing on the shell or cover.
"""
import json, os, sys

c = []          # (group, command)
grp = "common"
def add(cmd, **p): c.append((grp, {"command": cmd, "params": p}))

P = [
 ("in_w", "80 mm", "Inside width of the shell (X). Range 70 to 100 mm.", True),
 ("in_h", "100 mm", "Inside height of the shell (Z). Range 90 to 120 mm.", True),
 ("in_d", "52 mm", "Inside depth of the shell, front wall to the back rim (Y). Range 52 to 70 mm.", True),
 ("wall", "2.4 mm", "Shell wall thickness. Range 2 to 3.2 mm.", True),
 ("sm_l", "50 mm", "Sensor module length, port end to port end (Z). SWAP PARAMETER. Range 40 to 60 mm. Default is the PMS5003.", True),
 ("sm_w", "38 mm", "Sensor module width (X). SWAP PARAMETER. Range 30 to 45 mm. Default is the PMS5003.", True),
 ("sm_h", "21 mm", "Sensor module thickness (Y). SWAP PARAMETER. Range 15 to 25 mm. Default is the PMS5003.", True),
 ("sm_clear", "0.5 mm", "Clearance per side between the sensor module and its cradle rails. Range 0.3 to 1 mm.", True),
 ("carrier_clear", "0.3 mm", "Clearance between the tray's tongues and the shell's rail ribs. Take it from the fit-test-coupon. Range 0.15 to 0.5 mm.", True),
 ("cover_clear", "0.3 mm", "Clearance per side between the cover's lip and the shell opening. Take it from the fit-test-coupon. Range 0.15 to 0.5 mm.", True),
 ("usb_clear", "1 mm", "Clearance per side round the USB cable in the cover's notch. Range 0.5 to 2 mm.", True),
 ("vent_w", "2.4 mm", "Vent slot width. Range 1.5 to 3 mm.", False),
 ("vent_pitch", "7 mm", "Distance between vent slots (X). Five slots in each of the top and bottom walls. Range 5 to 9 mm.", False),
]
for n, e, cm, f in P: add("parameters.add", name=n, expression=e, comment=cm, favorite=f)
D = [
 # bought parts and assumed envelopes
 ("sm_h_max", "25 mm", "Fixed: the largest sm_h in its range. The tray sits this far behind the front wall so a swap never moves it."),
 ("port_w", "sm_w - 10 mm", "Assumed: air port opening width on each end face of the sensor module, centred. Not given by Plantower; check your module."),
 ("cb_l", "52 mm", "Assumed: controller board length (X). Replace with your board's drawing."),
 ("cb_w", "28 mm", "Assumed: controller board width (Z). Replace with your board's drawing."),
 ("cb_hx", "46 mm", "Assumed: controller board hole spacing (X)."),
 ("cb_hy", "22 mm", "Assumed: controller board hole spacing (Z)."),
 ("pcb_t", "1.6 mm", "Assumed: board thickness."),
 ("cb_comp", "6 mm", "Assumed: tallest component above the board face."),
 ("usb_plug_w", "12 mm", "Assumed: right-angle USB-C plug overmould width (X)."),
 ("usb_plug_t", "7 mm", "Assumed: plug overmould thickness (Y)."),
 ("usb_plug_l", "14 mm", "Assumed: plug overmould length, board edge down (Z)."),
 ("cable_d", "4.5 mm", "Assumed: USB cable diameter."),
 # hardware (inventory)
 ("head_d", "5.5 mm", "Fixed: ISO 4762 M3 head diameter (hardware/INVENTORY.md)."),
 ("insert_hole_d", "4 mm", "Fixed: hole for the M3 and M2.5 heat-set inserts (inventory)."),
 ("clear_d", "3.4 mm", "Fixed: M3 clearance hole."),
 ("cbore_d", "6.5 mm", "Fixed: counterbore for the M3 head, 5.5 mm plus 1 mm."),
 ("cbore_h", "3.5 mm", "Fixed: counterbore depth, the 3 mm head plus 0.5 mm."),
 ("m25_clear_d", "2.7 mm", "Fixed: M2.5 clearance hole in the board."),
 # layout constants
 ("front_gap", "2 mm", "Fixed: room between the largest sensor module and the front wall."),
 ("ct", "2.4 mm", "Fixed: tray plate thickness."),
 ("tongue_t", "3 mm", "Fixed: tray tongue thickness (Z)."),
 ("tongue_l", "10 mm", "Fixed: tray tongue length (Y)."),
 ("rib_t", "1.6 mm", "Fixed: thickness of each rail rib (Z)."),
 ("rib_p", "3 mm", "Fixed: how far each rail rib stands off the side wall."),
 ("stop_t", "1.6 mm", "Fixed: thickness of each rail stop block (Y)."),
 ("frame_t", "2 mm", "Fixed: sensor cradle rail wall thickness."),
 ("lip_over", "1.5 mm", "Fixed: how far each cradle lip reaches over the sensor's edge."),
 ("lip_tk", "1.6 mm", "Fixed: thickness of each cradle lip."),
 ("rest_h", "3 mm", "Fixed: height of the rests under the sensor."),
 ("so_h", "5 mm", "Fixed: standoff height: a 4 mm insert plus 1 mm of plastic."),
 ("so_od", "7.8 mm", "Fixed: standoff diameter, the 4.6 mm insert plus 1.6 mm wall each side, rounded up."),
 ("pad", "8 mm", "Fixed: cover screw pad size."),
 ("lip_t", "1.6 mm", "Fixed: cover lip wall thickness."),
 ("lip_h", "4 mm", "Fixed: cover lip height."),
 ("cover_t", "5 mm", "Fixed: cover plate thickness: the counterbore plus 1.5 mm."),
 # derived
 ("en_w", "in_w + 2*wall", "Derived: shell outside width."),
 ("en_h", "in_h + 2*wall", "Derived: shell outside height."),
 ("rim", "wall + in_d", "Derived: Y of the shell's back rim."),
 ("zc", "wall + in_h/2", "Derived: Z of the sensor module's centre, the air-path centreline."),
 ("ty", "wall + sm_h_max + front_gap", "Derived: Y of the tray's front face."),
 ("v_y0", "wall + 4 mm", "Derived: Y of the vent slots' front ends."),
 ("v_y1", "ty - 3 mm", "Derived: Y of the vent slots' back ends."),
 ("pad_z0", "zc - pad/2", "Derived: Z of the cover screw pads' lower face."),
 ("pad_x", "in_w/2 - pad/2", "Derived: X of the cover screws."),
 ("zb", "wall + 22 mm", "Derived: Z of the controller board's lower edge."),
 ("bz", "zb + cb_w/2", "Derived: Z of the controller board's centre."),
 ("by", "ty + ct + so_h", "Derived: Y of the controller board's back face (its underside)."),
 ("bd_mid", "by + pcb_t/2", "Derived: Y of the controller board's mid-plane, where the USB plug sits."),
 ("zp0", "zb - usb_plug_l", "Derived: Z of the USB plug's lower end."),
 ("z_cable", "zp0 + 4 mm", "Derived: Z of the USB cable's centreline."),
 ("rib_end", "rim - lip_h - 1 mm", "Derived: Y where the rail ribs end, short of the cover's lip."),
]
for n, e, cm in D: add("parameters.add", name=n, expression=e, comment=cm)

def sk(name, plane, offset=None):
    add("sketch.create", plane=plane, name=name, **({"offset": offset} if offset else {}))
def rect(x0, x1, y0, y1): add("sketch.rectangle.two_point", p0=[x0, y0], p1=[x1, y1])
def rz(x0, x1, z0, z1): rect(x0, x1, f"-({z0})", f"-({z1})")   # rectangle on an XZ sketch from Z values
def fin(): add("sketch.finish")
def ext(sketch, dist, name, body=None, op=None, targets=None, **kw):
    p = dict(sketch=sketch, distance=dist, name=name, **kw)
    if body: p["body_name"] = body
    if op: p["operation"] = op
    if targets: p["targets"] = targets
    add("solid.extrude", **p)

SIDES = (("-", "-"), ("", "+"))   # (expression sign, label)
LEVELS = ("0.25", "0.75")         # tongue heights as fractions of in_h

# ===== Front Shell
grp = "housing"
sk("Shell Outline", "XZ"); rz("-en_w/2", "en_w/2", "0 mm", "en_h"); fin()
ext("Shell Outline", "rim", "Shell Block", body="Front Shell")
sk("Cavity Outline", "XZ", "wall"); rz("-in_w/2", "in_w/2", "wall", "wall + in_h"); fin()
ext("Cavity Outline", "in_d", "Cavity", op="cut", targets=["Front Shell"])
# vents: five slots along Y in the bottom wall (air in) and in the top wall (air out)
sk("Inlet Vents", "XY", "-1 mm")
for i in (-2, -1, 0, 1, 2):
    add("sketch.slot.center_to_center", p0=[f"{i}*vent_pitch", "v_y0"], p1=[f"{i}*vent_pitch", "v_y1"], width="vent_w")
fin()
ext("Inlet Vents", "wall + 1.5 mm", "Inlet Vents", op="cut", targets=["Front Shell"], profiles="all")
sk("Outlet Vents", "XY", "en_h - wall - 0.5 mm")
for i in (-2, -1, 0, 1, 2):
    add("sketch.slot.center_to_center", p0=[f"{i}*vent_pitch", "v_y0"], p1=[f"{i}*vent_pitch", "v_y1"], width="vent_w")
fin()
ext("Outlet Vents", "wall + 1.5 mm", "Outlet Vents", op="cut", targets=["Front Shell"], profiles="all")
# rail ribs (two per tongue), stop blocks in front of them
def tz(f): return f"wall + in_h*{f}"
sk("Rail Ribs", "XZ", "ty")
for s, _ in SIDES:
    for f in LEVELS:
        xi, xo = f"{s}(in_w/2 - rib_p)", f"{s}(in_w/2)"
        rz(xi, xo, f"{tz(f)} - tongue_t/2 - carrier_clear - rib_t", f"{tz(f)} - tongue_t/2 - carrier_clear")
        rz(xi, xo, f"{tz(f)} + tongue_t/2 + carrier_clear", f"{tz(f)} + tongue_t/2 + carrier_clear + rib_t")
fin()
ext("Rail Ribs", "rib_end - ty", "Rail Ribs", op="join", targets=["Front Shell"], profiles="all")
sk("Rail Stops", "XZ", "ty - stop_t")
for s, _ in SIDES:
    for f in LEVELS:
        rz(f"{s}(in_w/2 - rib_p)", f"{s}(in_w/2)", f"{tz(f)} - tongue_t/2 - carrier_clear - rib_t", f"{tz(f)} + tongue_t/2 + carrier_clear + rib_t")
fin()
ext("Rail Stops", "stop_t", "Rail Stops", op="join", targets=["Front Shell"], profiles="all")
# cover screw pads at the back rim, each with an insert
sk("Cover Pads", "XZ", "rim - pad")
for s, _ in SIDES:
    rz(f"{s}(in_w/2 - pad)", f"{s}(in_w/2)", "pad_z0", "pad_z0 + pad")
fin()
ext("Cover Pads", "pad", "Cover Pads", op="join", targets=["Front Shell"], profiles="all")
for i, (s, _) in enumerate(SIDES):
    add("solid.hole", position=[f"{s}pad_x", "rim", "zc"], diameter="insert_hole_d", depth="7 mm", type="simple",
        name=f"Cover Insert Hole {i+1}", targets=["Front Shell"])

# ===== Sensor Tray
grp = "tray"
sk("Tray Plate", "XZ", "ty"); rz("-(in_w/2 - rib_p - carrier_clear)", "in_w/2 - rib_p - carrier_clear", "wall + carrier_clear", "wall + in_h - carrier_clear"); fin()
ext("Tray Plate", "ct", "Tray Plate", body="Sensor Tray")
sk("Tray Tongues", "XZ", "ty")
for s, _ in SIDES:
    for f in LEVELS:
        rz(f"{s}(in_w/2 - rib_p - carrier_clear - 0.5 mm)", f"{s}(in_w/2 - carrier_clear)", f"{tz(f)} - tongue_t/2", f"{tz(f)} + tongue_t/2")
fin()
ext("Tray Tongues", "tongue_l", "Tray Tongues", op="join", targets=["Sensor Tray"], profiles="all")
# cradle on the front face: rails along the sensor's edges, lips over its front face, rests under it
sk("Cradle Rails", "XZ", "ty - sm_h - lip_tk")
for s, _ in SIDES:
    rz(f"{s}(sm_w/2 + sm_clear)", f"{s}(sm_w/2 + sm_clear + frame_t)", "zc - sm_l/2 - rest_h", "zc + sm_l/2")
fin()
ext("Cradle Rails", "sm_h + lip_tk", "Cradle Rails", op="join", targets=["Sensor Tray"], profiles="all")
sk("Cradle Lips", "XZ", "ty - sm_h - lip_tk")
for s, _ in SIDES:
    rz(f"{s}(sm_w/2 - lip_over)", f"{s}(sm_w/2 + sm_clear + 0.5 mm)", "zc - sm_l/2", "zc + sm_l/2")
fin()
ext("Cradle Lips", "lip_tk", "Cradle Lips", op="join", targets=["Sensor Tray"], profiles="all")
sk("Cradle Rests", "XZ", "ty - sm_h")
for s, _ in SIDES:
    rz(f"{s}(sm_w/2 - 3 mm)", f"{s}(sm_w/2 + sm_clear + 0.5 mm)", "zc - sm_l/2 - rest_h", "zc - sm_l/2")
fin()
ext("Cradle Rests", "sm_h", "Cradle Rests", op="join", targets=["Sensor Tray"], profiles="all")
# controller standoffs on the back face, each with an M2.5 insert
sk("Standoffs", "XZ", "ty + ct")
for sx in ("-", ""):
    for sz in ("-", ""):
        add("sketch.circle.center", center=[f"{sx}cb_hx/2", f"-(bz {'-' if sz else '+'} cb_hy/2)"], diameter="so_od")
fin()
ext("Standoffs", "so_h", "Standoffs", op="join", targets=["Sensor Tray"], profiles="all")
k = 0
for sx in ("-", ""):
    for sz in ("-", "+"):
        k += 1
        add("solid.hole", position=[f"{sx}cb_hx/2", "by", f"bz {sz} cb_hy/2"], diameter="insert_hole_d", depth="4.4 mm", type="simple",
            name=f"Standoff Insert Hole {k}", targets=["Sensor Tray"])

# ===== Rear Cover
grp = "housing"
sk("Cover Outline", "XZ", "rim"); rz("-en_w/2", "en_w/2", "0 mm", "en_h"); fin()
ext("Cover Outline", "cover_t", "Cover Plate", body="Rear Cover")
sk("Cover Lip Outer", "XZ", "rim - lip_h"); rz("-(in_w/2 - cover_clear)", "in_w/2 - cover_clear", "wall + cover_clear", "wall + in_h - cover_clear"); fin()
ext("Cover Lip Outer", "lip_h", "Cover Lip", op="join", targets=["Rear Cover"])
sk("Cover Lip Inner", "XZ", "rim - lip_h"); rz("-(in_w/2 - cover_clear - lip_t)", "in_w/2 - cover_clear - lip_t", "wall + cover_clear + lip_t", "wall + in_h - cover_clear - lip_t"); fin()
ext("Cover Lip Inner", "lip_h", "Cover Lip Inner", op="cut", targets=["Rear Cover"])
sk("Pad Notches", "XZ", "rim - lip_h")
for s, _ in SIDES:
    rz(f"{s}(in_w/2 - pad - cover_clear)", f"{s}(in_w/2)", "pad_z0 - cover_clear", "pad_z0 + pad + cover_clear")
fin()
ext("Pad Notches", "lip_h", "Pad Notches", op="cut", targets=["Rear Cover"], profiles="all")
sk("USB Cable Notch", "XZ", "rim")
rect("-(cable_d/2 + usb_clear)", "cable_d/2 + usb_clear", "1 mm", "-(z_cable + cable_d/2 + usb_clear)"); fin()
ext("USB Cable Notch", "cover_t", "USB Cable Notch", op="cut", targets=["Rear Cover"])
for i, (s, _) in enumerate(SIDES):
    add("solid.hole", position=[f"{s}pad_x", "rim + cover_t", "zc"], diameter="clear_d", depth="cover_t", type="counterbore",
        cb_diameter="cbore_d", cb_depth="cbore_h", name=f"Cover Screw Hole {i+1}", targets=["Rear Cover"])

# ===== reference bodies (bought or assumed envelopes)
grp = "refs"
sk("Sensor Module", "XZ", "ty - sm_h"); rz("-sm_w/2", "sm_w/2", "zc - sm_l/2", "zc + sm_l/2"); fin()
ext("Sensor Module", "sm_h", "Sensor Module", body="Sensor Module (ref)")
sk("Controller Board", "XZ", "by"); rz("-cb_l/2", "cb_l/2", "zb", "zb + cb_w"); fin()
ext("Controller Board", "pcb_t", "Controller Board", body="Controller Board (ref)")
for sx in ("-", ""):
    for sz in ("-", "+"):
        add("solid.hole", position=[f"{sx}cb_hx/2", "by + pcb_t", f"bz {sz} cb_hy/2"], diameter="m25_clear_d", depth="pcb_t", type="simple",
            name=f"Board Hole {sx or '+'}{sz}", targets=["Controller Board (ref)"])
sk("Board Components", "XZ", "by + pcb_t"); rz("-(cb_l/2 - 6 mm)", "cb_l/2 - 6 mm", "zb + 4 mm", "zb + cb_w - 4 mm"); fin()
ext("Board Components", "cb_comp", "Board Components", body="Board Components (ref)")
sk("USB Plug", "XZ", "bd_mid - usb_plug_t/2"); rz("-usb_plug_w/2", "usb_plug_w/2", "zp0", "zb"); fin()
ext("USB Plug", "usb_plug_t", "USB Plug", body="USB Plug (ref)")
sk("USB Cable", "XZ", "bd_mid + usb_plug_t/2"); add("sketch.circle.center", center=["0 mm", "-z_cable"], diameter="cable_d"); fin()
ext("USB Cable", "rim + cover_t + 15 mm - (bd_mid + usb_plug_t/2)", "USB Cable", body="USB Cable (ref)")
# air-path keep-outs between each sensor port and its vent plane (the shell's inner floor and ceiling)
sk("Air Path In", "XZ", "ty - sm_h + 2 mm"); rz("-port_w/2", "port_w/2", "wall", "zc - sm_l/2"); fin()
ext("Air Path In", "sm_h - 4 mm", "Air Path In", body="Air Path In (ref)")
sk("Air Path Out", "XZ", "ty - sm_h + 2 mm"); rz("-port_w/2", "port_w/2", "zc + sm_l/2", "wall + in_h"); fin()
ext("Air Path Out", "sm_h - 4 mm", "Air Path Out", body="Air Path Out (ref)")

# ===== hardware, seated on its holes (positions are numbers at the defaults: change parameters after the build)
grp = "cover_screws"
add("parts.insert", family="socket_head_cap_screw", size="M3", length=8, at=[[-36, 55.9, 52.4], [36, 55.9, 52.4]], name="Cover Screws")
grp = "tray_screws"
for k, (sx, sz) in enumerate(((-23, 27.4), (-23, 49.4), (23, 27.4), (23, 49.4)), 1):
    add("parts.insert", family="socket_head_cap_screw", size="M2.5", length=6, point=[sx, 38.4, sz], direction=[0, 1, 0], name=f"Board Screw {k}")

grp = "end"
add("body.print_face", body="Front Shell", point=[0, 0, 50])
add("body.print_face", body="Sensor Tray", point=[0, 31.8, 5])
add("body.print_face", body="Rear Cover", point=[0, 59.4, 5])
add("inspect.interference")

ORDER = ["common", "housing", "tray", "refs", "cover_screws", "tray_screws", "end"]
def build(groups): return {"commands": [cmd for g, cmd in c if g in groups]}
out = sys.argv[1] if len(sys.argv) > 1 else "build.json"
d = os.path.dirname(os.path.abspath(out))
json.dump(build(ORDER), open(out, "w"), indent=1)

# editable subassemblies: each one rebuilds on its own from the same parameters
os.makedirs(os.path.join(d, "subassemblies"), exist_ok=True)
json.dump(build({"common", "housing", "cover_screws", "end"}), open(os.path.join(d, "subassemblies", "housing-build.json"), "w"), indent=1)
json.dump(build({"common", "tray", "refs", "tray_screws", "end"}), open(os.path.join(d, "subassemblies", "sensor-tray-build.json"), "w"), indent=1)

# exploded preview: cover and cable out the back, the tray and its screws out the back of the shell
x = [cmd for g, cmd in c if g in ORDER and cmd["command"] != "inspect.interference"]
def mv(b, t, n): x.append({"command": "solid.move", "params": {"bodies": b, "translate": t, "name": n}})
mv(["Rear Cover", "Body1"], [0, 90, 0], "Explode cover")
mv(["Sensor Tray", "Controller Board (ref)", "Board Components (ref)", "USB Plug (ref)", "USB Cable (ref)", "Body2", "Body3", "Body4", "Body5"], [0, 45, 0], "Explode tray")
mv(["Sensor Module (ref)"], [0, 45, 75], "Explode sensor")
mv(["Controller Board (ref)", "Board Components (ref)", "Body2", "Body3", "Body4", "Body5"], [0, 25, 0], "Explode board")
json.dump({"commands": x}, open(os.path.join(d, "exploded-build.json"), "w"), indent=1)
