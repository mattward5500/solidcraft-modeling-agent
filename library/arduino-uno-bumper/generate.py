"""Writes build.json for arduino-uno-bumper. Edit this, not build.json.

A printed bumper tray for an Arduino UNO R3 (A000066): a floor, a wall all round the board, and
four standoffs at the board's mounting holes. Three standoffs take M3 x 5.7 heat-set inserts and
M3 x 8 screws through the board; the fourth, next to the DC jack, is a plain support, because an
M3 socket head there would sit on the jack (see README). The wall has open-topped notches where
the USB-B and DC jack run out over the board's edge.

Frame: the board's corner at the USB/jack end and the edge away from the headers is X = 0, Y = 0;
the USB/jack edge is X = 0, the long edge with the digital header (the drawing's top edge) is
Y = board_w. The floor's underside is Z = 0. Hole positions are Arduino's A000066 datasheet
section 5.4, "Board Outline & Mounting Holes", measured from that top edge.
"""
import json, sys
c = []
def add(cmd, **p): c.append({"command": cmd, "params": p})

P = [
 ("pcb_t", "1.6 mm", "Board thickness. Proposed default; not given in Arduino's datasheet. Range 1.4 to 1.8 mm.", False),
 ("board_clear", "0.5 mm", "Gap all round the board inside the wall. Set it from fit-test-coupon. Range 0.3 to 1 mm.", True),
 ("conn_clear", "1 mm", "Gap round the USB-B and DC jack in the wall notches, and below them. Covers the 0.3 mm or so of scaling in their positions. Range 0.6 to 1.5 mm.", True),
 ("wall", "2 mm", "Wall thickness. Range 1.6 to 3 mm.", False),
 ("floor_t", "2 mm", "Floor thickness. Range 2 to 3 mm.", False),
 ("standoff_h", "4 mm", "Standoff height above the floor, room for the through-hole leads under the board. Range 4 to 8 mm.", True),
 ("lip", "1.5 mm", "How far the wall rises above the board's top face. Range 0.5 to 3 mm.", False),
]
for n, e, cm, f in P: add("parameters.add", name=n, expression=e, comment=cm, favorite=f)
D = [
 ("board_l", "68.6 mm", "Derived: board length, Arduino store tech specs for UNO R3."),
 ("board_w", "53.4 mm", "Derived: board width, Arduino store tech specs for UNO R3."),
 ("hx_tl", "15.24 mm", "Derived: hole by the USB, X. Datasheet 5.4: 600 mil from the USB edge."),
 ("hy_tl", "board_w - 2.54 mm", "Derived: hole by the USB, Y. Datasheet 5.4: 100 mil from the top edge."),
 ("hx_bl", "13.97 mm", "Derived: hole by the DC jack, X. Not dimensioned on the drawing; scaled from its 1:1 view (14.0 mm), 550 mil."),
 ("hy_bl", "board_w - 50.8 mm", "Derived: hole by the DC jack, Y. Datasheet 5.4: 2000 mil from the top edge."),
 ("hx_r", "66.04 mm", "Derived: the two far-end holes, X. Datasheet 5.4: 2600 mil from the USB edge."),
 ("hy_r1", "board_w - 17.78 mm", "Derived: upper far-end hole, Y. Datasheet 5.4: 700 mil from the top edge."),
 ("hy_r2", "board_w - 45.72 mm", "Derived: lower far-end hole, Y. Datasheet 5.4: 1800 mil from the top edge."),
 ("usb_y0", "board_w - 21.6 mm", "Derived: USB-B body, near side. Scaled from datasheet 5.4 (21.6 mm from the top edge)."),
 ("usb_y1", "board_w - 9.3 mm", "Derived: USB-B body, far side. Scaled from datasheet 5.4 (9.3 mm from the top edge)."),
 ("jack_y0", "board_w - 51 mm", "Derived: DC jack body, near side. Scaled from datasheet 5.4 (51.0 mm from the top edge)."),
 ("jack_y1", "board_w - 41.8 mm", "Derived: DC jack body, far side. Scaled from datasheet 5.4 (41.8 mm from the top edge)."),
 ("zs", "floor_t + standoff_h", "Derived: standoff tops, where the board's underside rests."),
 ("zb", "zs + pcb_t", "Derived: board top face."),
 ("ht", "zb + lip", "Derived: wall top."),
 ("standoff_d", "8 mm", "Derived: standoff diameter, the 4.6 mm insert plus 1.6 mm wall each side (inventory)."),
 ("insert_hole_d", "4 mm", "Derived: hole for the M3 x 5.7 heat-set insert (inventory m3x5.7-heat-set-insert)."),
]
for n, e, cm in D: add("parameters.add", name=n, expression=e, comment=cm)

# Tray: outer block, then the pocket cut down to the floor
add("sketch.create", plane="XY", name="Outer Outline")
add("sketch.line", closed=True, points=[["-board_clear - wall", "-board_clear - wall"], ["board_l + board_clear + wall", "-board_clear - wall"],
    ["board_l + board_clear + wall", "board_w + board_clear + wall"], ["-board_clear - wall", "board_w + board_clear + wall"]])
add("sketch.finish")
add("solid.extrude", sketch="Outer Outline", distance="ht", name="Tray", body_name="Bumper")
add("sketch.create", plane="XY", name="Pocket Outline", offset="floor_t")
add("sketch.line", closed=True, points=[["-board_clear", "-board_clear"], ["board_l + board_clear", "-board_clear"],
    ["board_l + board_clear", "board_w + board_clear"], ["-board_clear", "board_w + board_clear"]])
add("sketch.finish")
add("solid.extrude", sketch="Pocket Outline", distance="ht", operation="cut", targets=["Bumper"], name="Pocket")
# Standoffs at the four mounting holes
add("sketch.create", plane="XY", name="Standoff Outlines", offset="floor_t")
for x, y in [("hx_tl", "hy_tl"), ("hx_bl", "hy_bl"), ("hx_r", "hy_r1"), ("hx_r", "hy_r2")]:
    add("sketch.circle.center", center=[x, y], diameter="standoff_d")
add("sketch.finish")
add("solid.extrude", sketch="Standoff Outlines", distance="standoff_h", profiles="all", operation="join", targets=["Bumper"], name="Standoffs")
# Insert holes through three standoffs and the floor; the one by the DC jack stays plain
for nm, x, y in [("Insert Hole USB", "hx_tl", "hy_tl"), ("Insert Hole Far 1", "hx_r", "hy_r1"), ("Insert Hole Far 2", "hx_r", "hy_r2")]:
    add("solid.hole", position=[x, y, "zs"], diameter="insert_hole_d", depth="zs", type="simple", name=nm, targets=["Bumper"])
# Open-topped notches in the USB end wall for the USB-B and the DC jack (sketch on YZ: x = Y, y = Z)
add("sketch.create", plane="YZ", name="Connector Notches", offset="-board_clear - wall - 1 mm")
add("sketch.line", closed=True, points=[["usb_y0 - conn_clear", "zb - conn_clear"], ["usb_y1 + conn_clear", "zb - conn_clear"],
    ["usb_y1 + conn_clear", "ht + 1 mm"], ["usb_y0 - conn_clear", "ht + 1 mm"]])
add("sketch.line", closed=True, points=[["jack_y0 - conn_clear", "zb - conn_clear"], ["jack_y1 + conn_clear", "zb - conn_clear"],
    ["jack_y1 + conn_clear", "ht + 1 mm"], ["jack_y0 - conn_clear", "ht + 1 mm"]])
add("sketch.finish")
add("solid.extrude", sketch="Connector Notches", distance="wall + 2 mm", profiles="all", operation="cut", targets=["Bumper"], name="Connector Notches")
# M3 x 8 screws on the three insert standoffs (shown seated on the standoff; in use the board sits between)
add("parts.insert", family="socket_head_cap_screw", size="M3", length=8, at=[[17.24, 50.86, 6], [68.04, 35.62, 6], [68.04, 7.68, 6]], name="M3 Screw")
add("body.print_face", body="Bumper", point=[34, 26, 0])
add("inspect.interference")
json.dump({"commands": c}, open(sys.argv[1] if len(sys.argv) > 1 else "build.json", "w"), indent=1)
