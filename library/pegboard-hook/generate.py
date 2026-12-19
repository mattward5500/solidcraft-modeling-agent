"""Writes build.json for pegboard-hook. Edit this, not build.json.

A printed hook for standard 1/4 in pegboard: 1/4 in holes on a 1 in grid. The top pin goes
through the board and turns down behind it (an L-hook); any pins below it are straight pegs that
fill their holes and stop the hook rocking. The plate and arm are one side profile (YZ) extruded
`hook_w` wide, and the round pins are cut to the same width, so the whole hook lies flat on its
side to print with no supports.
"""
import json, sys
c = []
def add(cmd, **p): c.append({"command": cmd, "params": p})

P = [
 ("pin_clear", "0.4 mm", "Diametral (total) clearance of each pin in the 1/4 in hole. Take it from fit-test-coupon: the diametral clearance of a hole that slides freely. Range 0.1 to 0.6 mm.", True),
 ("board_t", "6.35 mm", "Pegboard thickness: 1/4 in hardboard is 6.35 mm, 3/16 in is 4.76 mm. Range 4.76 to 6.35 mm.", True),
 ("pins_n", "2", "Number of pins in a column, 1 in apart: the top one hooks behind the board, the rest are straight pegs. Range 1 to 3.", True),
 ("reach", "50 mm", "Arm length out from the plate. Range 25 to 100 mm.", True),
 ("angle", "15 deg", "Arm angle above horizontal, so things hung on it slide back to the board. Range 0 to 45 deg.", True),
 ("hook_w", "5 mm", "Width of the whole hook. The round pins are cut to this width, so it must stay below the pin diameter. Range 4 to 5.5 mm.", False),
 ("arm_t", "6 mm", "Arm thickness, square to the arm. Range 4 to 8 mm.", False),
 ("plate_t", "4 mm", "Back plate thickness. Range 3 to 6 mm.", False),
 ("plate_edge", "3 mm", "Plate above the top pin and below the bottom pin. Range 2 to 6 mm.", False),
 ("hook_drop", "8 mm", "How far the hook turns down behind the board, from the pin's centre. Range 6 to 12 mm.", False),
 ("back_clear", "0.5 mm", "Gap between the turned-down hook and the back of the board. Range 0.3 to 1.5 mm.", False),
]
for n, e, cm, f in P:
    add("parameters.add", name=n, expression=e, comment=cm, favorite=f, **({"unit": ""} if n == "pins_n" else {}))
D = [
 ("hole_d", "6.35 mm", "Pegboard hole, nominal 1/4 in (board makers' listings). Not a user parameter."),
 ("pitch", "25.4 mm", "Pegboard hole spacing, 1 in on centre (board makers' listings). Not a user parameter."),
 ("pin_d", "hole_d - pin_clear", "Derived: pin diameter."),
 ("pin_r", "pin_d/2", "Derived: pin radius."),
 ("y_leg", "-(board_t + back_clear + pin_r)", "Derived: the turned-down leg's axis, behind the board."),
 ("z_top", "pin_r + plate_edge", "Derived: top of the plate. The top pin's axis is at z = 0."),
 ("z_bot", "-((pins_n - 1)*pitch + pin_r + plate_edge)", "Derived: bottom of the plate, where the arm starts."),
]
for n, e, cm in D: add("parameters.add", name=n, expression=e, comment=cm)

# Plate and arm: side profiles on YZ (sketch x = world Y, out from the board; sketch y = world Z),
# extruded hook_w symmetric along X. The board's front face is the plane Y = 0.
add("sketch.create", plane="YZ", name="Plate Profile")
add("sketch.line", closed=True, points=[["0 mm", "z_bot"], ["plate_t", "z_bot"], ["plate_t", "z_top"], ["0 mm", "z_top"]])
add("sketch.finish")
add("solid.extrude", sketch="Plate Profile", distance="hook_w", direction="symmetric", name="Plate", body_name="Pegboard Hook")
add("sketch.create", plane="YZ", name="Arm Profile")
add("sketch.line", closed=True, points=[
    ["plate_t", "z_bot"],
    ["plate_t + reach*cos(angle)", "z_bot + reach*sin(angle)"],
    ["plate_t + reach*cos(angle) - arm_t*sin(angle)", "z_bot + reach*sin(angle) + arm_t*cos(angle)"],
    ["plate_t", "z_bot + arm_t/cos(angle)"]])
add("sketch.finish")
add("solid.extrude", sketch="Arm Profile", distance="hook_w", direction="symmetric", operation="join", targets=["Pegboard Hook"], name="Arm")
# Pins through the board: XZ sketch (sketch x = world X, sketch y = world -Z, normal +Y) on the
# board's back face, extruded the board's thickness forward to the plate; patterned down the grid.
add("sketch.create", plane="XZ", name="Pin Profile", offset="-board_t")
add("sketch.circle.center", center=["0 mm", "0 mm"], diameter="pin_d")
add("sketch.finish")
add("solid.extrude", sketch="Pin Profile", distance="board_t", operation="join", targets=["Pegboard Hook"], name="Pins")
add("solid.pattern.rectangular", features=["Pins"], dir1=[0, 0, -1], count1="pins_n", spacing1="pitch", name="Pin Column")
# The top pin carries on behind the board and turns down.
add("sketch.create", plane="XZ", name="Hook Shank Profile", offset="y_leg")
add("sketch.circle.center", center=["0 mm", "0 mm"], diameter="pin_d")
add("sketch.finish")
add("solid.extrude", sketch="Hook Shank Profile", distance="back_clear + pin_r", operation="join", targets=["Pegboard Hook"], name="Hook Shank")
add("sketch.create", plane="XY", name="Hook Leg Profile", offset="-hook_drop")
add("sketch.circle.center", center=["0 mm", "y_leg"], diameter="pin_d")
add("sketch.finish")
add("solid.extrude", sketch="Hook Leg Profile", distance="hook_drop + pin_r", operation="join", targets=["Pegboard Hook"], name="Hook Leg")
# Cut the round pins to the hook's width: flat sides that lie on the bed, so nothing needs support.
for side, off, d, n in (("Right", "hook_w/2", "positive", "Pin Flat Right"), ("Left", "-hook_w/2", "negative", "Pin Flat Left")):
    add("sketch.create", plane="YZ", name=f"Pin Flat {side} Profile", offset=off)
    add("sketch.line", closed=True, points=[
        ["y_leg - pin_r - 1 mm", "-(hook_drop + (pins_n - 1)*pitch + pin_r + 1 mm)"], ["0 mm", "-(hook_drop + (pins_n - 1)*pitch + pin_r + 1 mm)"],
        ["0 mm", "pin_r + 1 mm"], ["y_leg - pin_r - 1 mm", "pin_r + 1 mm"]])
    add("sketch.finish")
    add("solid.extrude", sketch=f"Pin Flat {side} Profile", distance="pin_r + 1 mm", **({"direction": "negative"} if d == "negative" else {}),
        operation="cut", targets=["Pegboard Hook"], name=n)
# printed on its side: every face of the hook reaches the plane X = -hook_w/2
add("body.print_face", body="Pegboard Hook", point=[-2.5, 2, 0])
add("inspect.interference")
json.dump({"commands": c}, open(sys.argv[1] if len(sys.argv) > 1 else "build.json", "w"), indent=1)
