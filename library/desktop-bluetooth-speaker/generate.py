"""Writes build.json (and exploded-build.json) for desktop-bluetooth-speaker. Edit this, not build.json.

An upward-firing desktop Bluetooth speaker, about 5 in across and 10 in tall, in four PETG parts
stacked on one axis:
- Base: tapered foot, closed floor; holds the Dayton KABM-30M amp board on four insert standoffs,
  with a hole for the volume pot and an opening for a USB-C power port in its wall.
- Grille Frame: the tall middle tube, with a shallow band the fabric mesh wraps into flush.
- Top Connector Ring: a short band that joins the grille frame to the top.
- Top: tapered cap whose top face is the baffle for a Dayton DMA70-4 driver facing up, with the
  flush flange recess, cutout and insert bosses of speaker-driver-mount.

Each joint is located by a spigot ring on the lower part (or on the ring) inside the part above,
with joint_clear, and held by three radial M3 x 6 screws through the outer wall into heat-set
inserts in the spigot. Each part is a half-section on YZ (sketch x = radius, sketch y = Z)
revolved about Z, so the outer surface is a smooth revolved profile: tapered foot, straight body,
tapered top.
"""
import json, sys
c = []
def add(cmd, **p): c.append({"command": cmd, "params": p})

P = [
 ("D", "127 mm", "Body diameter, about 5 in. Range 115 to 140 mm.", True),
 ("H", "254 mm", "Overall height, about 10 in. Range 230 to 280 mm.", True),
 ("d_foot", "118 mm", "Diameter at the foot, where the base tapers to. Range 110 to 127 mm.", True),
 ("d_top", "110 mm", "Diameter of the top face. Range 100 to 120 mm.", True),
 ("base_h", "45 mm", "Base height. Range 40 to 60 mm.", True),
 ("top_h", "40 mm", "Top height. Range 30 to 50 mm.", True),
 ("ring_h", "15 mm", "Connector ring height; at least the top spigot plus the ledge plus 1 mm. Range 14 to 20 mm.", False),
 ("wall", "3 mm", "Wall thickness of every part. Range 2.4 to 4 mm.", True),
 ("joint_clear", "0.3 mm", "Radial clearance of each spigot inside the part above. Take it from the fit-test-coupon. Range 0.15 to 0.5 mm.", True),
 ("fabric_t", "0.8 mm", "Depth of the band the fabric mesh wraps into. Range 0.5 to 1.2 mm.", True),
 # driver, as speaker-driver-mount (two values unconfirmed)
 ("drv_bolt_circle", "83.82 mm", "DMA70-4 mounting hole circle, 3.3 in on the Parts Express listing with no unit stated. UNCONFIRMED: measure. Range 76 to 86 mm.", True),
 ("drv_flange_t", "3 mm", "DMA70-4 flange thickness. UNCONFIRMED: not on the listing, measure. Range 2 to 3.5 mm.", True),
 ("pocket_gap", "0.3 mm", "Clearance per side round the driver flange in its recess. Range 0.1 to 0.6 mm.", False),
 ("baffle_t", "5 mm", "Baffle (top face) thickness. Range 4.5 to 8 mm.", False),
]
for n, e, cm, f in P: add("parameters.add", name=n, expression=e, comment=cm, favorite=f)
D = [
 ("drv_flange", "69.85 mm", "Cited: DMA70-4 square flange, 2.75 in (Parts Express 295-584), as speaker-driver-mount."),
 ("drv_cutout", "63.75 mm", "Cited: DMA70-4 baffle cutout, 2.51 in (Parts Express 295-584)."),
 ("drv_depth", "38.35 mm", "Cited: DMA70-4 depth (Parts Express 295-584, as speaker-driver-mount reads it)."),
 ("amp_l", "95.25 mm", "Cited: KABM-30M board length, 3.75 in (Parts Express 325-530)."),
 ("amp_w", "31.75 mm", "Cited: KABM-30M board width, 1.25 in (Parts Express 325-530)."),
 ("amp_hx", "89.66 mm", "Cited: KABM-30M mounting holes centre to centre along the board (Parts Express 325-530)."),
 ("amp_hy", "26.16 mm", "Cited: KABM-30M mounting holes centre to centre across the board (Parts Express 325-530)."),
 ("pot_d", "7.4 mm", "Assumed: panel hole for the volume pot's bushing (an M7 bushing with 0.4 mm clearance); the listing gives no pot size."),
 ("usb_w", "10 mm", "Assumed: opening for a panel USB-C port (a USB-C power board's receptacle with clearance)."),
 ("usb_h", "4.5 mm", "Assumed: opening height for the USB-C port."),
 ("sp_h", "10 mm", "Fixed: spigot height into the part above."),
 ("sp_t", "8 mm", "Fixed: spigot radial thickness, room for an M3 x 5.7 insert (4 mm hole) 6 mm deep."),
 ("collar_h", "6 mm", "Fixed: solid collar at the base's rim that carries the spigot."),
 ("ledge_h", "3 mm", "Fixed: ledge in the ring and the top that carries the spigot or band."),
 ("standoff_h", "6 mm", "Fixed: amp board standoff height above the floor."),
 ("insert_hole_d", "4 mm", "Fixed: hole for the M3 x 5.7 heat-set insert (hardware/INVENTORY.md)."),
 ("insert_depth", "6.2 mm", "Fixed: insert hole depth, the 5.7 mm insert plus 0.5 mm (as speaker-driver-mount)."),
 ("clear_d", "3.4 mm", "Fixed: M3 clearance hole."),
 ("R", "D/2", "Derived: body radius."),
 ("r_foot", "d_foot/2", "Derived: foot radius."),
 ("r_top", "d_top/2", "Derived: top face radius."),
 ("zb", "base_h", "Derived: Z of the base's rim, where the grille frame sits."),
 ("zt", "H - top_h", "Derived: Z where the top sits on the ring."),
 ("zg", "zt - ring_h", "Derived: Z of the grille frame's top, where the ring sits."),
 ("rc", "R - wall - joint_clear", "Derived: spigot outside radius."),
 ("ri", "rc - sp_t", "Derived: spigot inside radius."),
 ("band_m", "sp_h + 4 mm", "Derived: plain grille wall above and below the fabric band, room for the joint screws."),
 ("z_ctrl", "base_h/2 + 2 mm", "Derived: Z of the pot hole and the USB-C opening."),
 ("hole_off", "drv_bolt_circle/2/sqrt(2)", "Derived: X and Y of each driver mounting hole on the diagonals (speaker-driver-mount)."),
 ("floor_t", "baffle_t - drv_flange_t", "Derived: baffle left under the flange recess."),
 ("boss_h", "max(0.5 mm, insert_depth + 1 mm - floor_t)", "Derived: driver insert boss height below the baffle (speaker-driver-mount)."),
]
for n, e, cm in D: add("parameters.add", name=n, expression=e, comment=cm)

def section(name, pts, body):
    add("sketch.create", plane="YZ", name=name)
    add("sketch.line", closed=True, points=pts)
    add("sketch.finish")
    add("solid.revolve", sketch=name, axis="Z", angle="360 deg", name=body, body_name=body)

def ro_base(z): return f"(r_foot + (R - r_foot)*({z})/zb)"
def ro_top(z): return f"(R + (r_top - R)*(({z}) - zt)/top_h)"

# ---- Base: tapered foot, floor, collar with the spigot on top
section("Base Section", [["0 mm", "0 mm"], ["r_foot", "0 mm"], ["R", "zb"], ["rc", "zb"], ["rc", "zb + sp_h"], ["ri", "zb + sp_h"],
    ["ri", "zb - collar_h"], [ro_base("zb - collar_h") + " - wall", "zb - collar_h"], [ro_base("wall") + " - wall", "wall"], ["0 mm", "wall"]], "Base")
# ---- Grille Frame: tube with the fabric band
section("Grille Section", [["R - wall", "zb"], ["R", "zb"], ["R", "zb + band_m"], ["R - fabric_t", "zb + band_m"], ["R - fabric_t", "zg - band_m"],
    ["R", "zg - band_m"], ["R", "zg"], ["R - wall", "zg"]], "Grille Frame")
# ---- Top Connector Ring: band, ledge, spigot down into the grille frame
section("Ring Section", [["ri", "zg - sp_h"], ["rc", "zg - sp_h"], ["rc", "zg"], ["R", "zg"], ["R", "zt"], ["R - wall", "zt"],
    ["R - wall", "zg + ledge_h"], ["ri", "zg + ledge_h"]], "Top Connector Ring")
# ---- Top: tapered cap, baffle, ledge, spigot down into the ring
section("Top Section", [["rc", "zt"], ["R", "zt"], ["r_top", "H"], ["0 mm", "H"], ["0 mm", "H - baffle_t"], [ro_top("H - baffle_t") + " - wall", "H - baffle_t"],
    [ro_top("zt + ledge_h") + " - wall", "zt + ledge_h"], ["ri", "zt + ledge_h"], ["ri", "zt - sp_h"], ["rc", "zt - sp_h"]], "Top")

# ---- joint screws: one radial hole each, patterned three times about Z
def radial(name, r_plane, z, d, depth, target):
    add("sketch.create", plane="YZ", name=name + " Sketch", offset=r_plane)
    add("sketch.circle.center", center=["0 mm", z], diameter=d)
    add("sketch.finish")
    add("solid.extrude", sketch=name + " Sketch", distance=depth, direction="negative", operation="cut", targets=[target], name=name)
    add("solid.pattern.circular", features=[name], axis="Z", count=3, name=name + " Pattern")
radial("Base Insert Hole", "rc", "zb + sp_h/2", "insert_hole_d", "insert_depth", "Base")
radial("Grille Lower Screw Hole", "R + 1 mm", "zb + sp_h/2", "clear_d", "wall + 2 mm", "Grille Frame")
radial("Ring Insert Hole", "rc", "zg - sp_h/2", "insert_hole_d", "insert_depth", "Top Connector Ring")
radial("Grille Upper Screw Hole", "R + 1 mm", "zg - sp_h/2", "clear_d", "wall + 2 mm", "Grille Frame")
radial("Top Insert Hole", "rc", "zt - sp_h/2", "insert_hole_d", "insert_depth", "Top")
radial("Ring Screw Hole", "R + 1 mm", "zt - sp_h/2", "clear_d", "wall + 2 mm", "Top Connector Ring")

# ---- amp board standoffs on the base floor, inserts in their tops
add("sketch.create", plane="XY", name="Amp Standoffs", offset="wall")
for sx in ("-", ""):
    for sy in ("-", ""):
        add("sketch.circle.center", center=[f"{sx}amp_hx/2", f"{sy}amp_hy/2"], diameter="insert_hole_d + 4 mm")
add("sketch.finish")
add("solid.extrude", sketch="Amp Standoffs", distance="standoff_h", operation="join", targets=["Base"], name="Amp Standoffs")
i = 0
for sx in ("-", ""):
    for sy in ("-", ""):
        i += 1
        add("solid.hole", position=[f"{sx}amp_hx/2", f"{sy}amp_hy/2", "wall + standoff_h"], diameter="insert_hole_d", depth="standoff_h",
            type="simple", name=f"Amp Insert Hole {i}", targets=["Base"])
# ---- volume pot hole at the front (-Y), USB-C opening at the back (+Y), cut out from the axis
add("sketch.create", plane="XZ", name="Pot Hole")
add("sketch.circle.center", center=["0 mm", "-z_ctrl"], diameter="pot_d")
add("sketch.finish")
add("solid.extrude", sketch="Pot Hole", distance="R + 2 mm", direction="negative", operation="cut", targets=["Base"], name="Pot Hole")
add("sketch.create", plane="XZ", name="USB-C Opening")
add("sketch.line", closed=True, points=[["-usb_w/2", "-(z_ctrl - usb_h/2)"], ["usb_w/2", "-(z_ctrl - usb_h/2)"], ["usb_w/2", "-(z_ctrl + usb_h/2)"], ["-usb_w/2", "-(z_ctrl + usb_h/2)"]])
add("sketch.finish")
add("solid.extrude", sketch="USB-C Opening", distance="R + 2 mm", operation="cut", targets=["Base"], name="USB-C Opening")

# ---- driver mount in the top face (speaker-driver-mount): flush flange recess, cutout, insert bosses
add("sketch.create", plane="XY", name="Flange Recess", offset="H")
add("sketch.line", closed=True, points=[["-(drv_flange/2 + pocket_gap)", "-(drv_flange/2 + pocket_gap)"], ["drv_flange/2 + pocket_gap", "-(drv_flange/2 + pocket_gap)"],
    ["drv_flange/2 + pocket_gap", "drv_flange/2 + pocket_gap"], ["-(drv_flange/2 + pocket_gap)", "drv_flange/2 + pocket_gap"]])
add("sketch.finish")
add("solid.extrude", sketch="Flange Recess", distance="drv_flange_t", direction="negative", operation="cut", targets=["Top"], name="Flange Recess")
add("sketch.create", plane="XY", name="Driver Cutout", offset="H")
add("sketch.circle.center", center=["0 mm", "0 mm"], diameter="drv_cutout")
add("sketch.finish")
add("solid.extrude", sketch="Driver Cutout", distance="baffle_t", direction="negative", operation="cut", targets=["Top"], name="Driver Cutout")
add("sketch.create", plane="XY", name="Driver Bosses", offset="H - baffle_t")
for sx in ("-", ""):
    for sy in ("-", ""):
        add("sketch.circle.center", center=[f"{sx}hole_off", f"{sy}hole_off"], diameter="insert_hole_d + 4 mm")
add("sketch.finish")
add("solid.extrude", sketch="Driver Bosses", distance="boss_h", direction="negative", operation="join", targets=["Top"], name="Driver Bosses")
i = 0
for sx in ("-", ""):
    for sy in ("-", ""):
        i += 1
        add("solid.hole", position=[f"{sx}hole_off", f"{sy}hole_off", "H - drv_flange_t"], diameter="insert_hole_d", depth="insert_depth",
            type="simple", name=f"Driver Insert Hole {i}", targets=["Top"])

add("body.print_face", body="Base", point=[0, 0, 0])
add("body.print_face", body="Grille Frame", point=[0, 62, 45])
add("body.print_face", body="Top Connector Ring", point=[0, 62, 214])
add("body.print_face", body="Top", point=[0, 50, 254])
add("inspect.interference")
out = sys.argv[1] if len(sys.argv) > 1 else "build.json"
json.dump({"commands": c}, open(out, "w"), indent=1)

# exploded preview: the stack pulled apart along Z
x = [k for k in c if k["command"] != "inspect.interference"]
def mv(bodies, t): x.append({"command": "solid.move", "params": {"bodies": bodies, "translate": t, "name": "Explode " + bodies[0]}})
mv(["Grille Frame"], [0, 0, 40]); mv(["Top Connector Ring"], [0, 0, 80]); mv(["Top"], [0, 0, 120])
json.dump({"commands": x}, open(out.replace("build.json", "exploded-build.json"), "w"), indent=1)
