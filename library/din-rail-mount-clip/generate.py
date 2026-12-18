"""Writes build.json for din-rail-mount-clip. Edit this, not build.json.

A clip that snaps onto 35 mm top-hat DIN rail (EN 60715 TH35) and carries a circuit board on two
M3 heat-set insert bosses. The rail runs along X; its flange tops are the plane Z = 0 and its
flanges span |Y| = 13.5 to 17.5 mm. The clip's cross-section is drawn once on YZ and extruded along
the rail. A fixed hook on -Y goes under one flange; on +Y a short latch lip sits in the middle of a
beam that a relief slot cuts free of the plate, so the lip moves outward as the clip is pushed on
and springs back under the other flange. The beam is held at both ends, so it bends like a beam
fixed at both ends with a load in the middle.
"""
import json, sys
c = []
def add(cmd, **p): c.append({"command": cmd, "params": p})

P = [
 ("hole_s", "73.7 mm", "Distance between the board's two mounting holes, along the rail. Default: the Adafruit Perma-Proto half-sized board. Range 40 to 100 mm.", True),
 ("rail_t", "1 mm", "Thickness of the rail's flanges: 1 mm on 7.5 mm deep rail, 1.5 mm on 15 mm deep rail. Range 1 to 1.5 mm.", True),
 ("fit_clear", "0.3 mm", "Total clearance of the hooks round the flange, across and through it. Take it from fit-test-coupon: a slot that slides freely. Range 0.1 to 0.6 mm.", True),
 ("lip", "1 mm", "How far the latch lip reaches under the flange, which is also how far the latch beam bends to snap on. Range 0.6 to 1.5 mm.", True),
 ("boss_h", "8 mm", "Height of the insert bosses above the plate; the board sits on them. Range 7 to 12 mm.", True),
 ("plate_t", "3 mm", "Plate thickness over the rail. Range 2.5 to 4 mm.", False),
 ("hook_t", "2 mm", "Thickness of the hook walls and of the latch beam. Range 1.6 to 2.5 mm.", False),
 ("lip_t", "2 mm", "Thickness of both hook lips under the flange. Range 1.5 to 3 mm.", False),
 ("latch_w", "10 mm", "Length of the latch lip along the rail, centred on the beam. Range 6 to 16 mm.", False),
 ("slot_w", "1.5 mm", "Width of the relief slot that frees the latch beam from the plate. Range 1 to 2 mm.", False),
]
for n, e, cm, f in P: add("parameters.add", name=n, expression=e, comment=cm, favorite=f)
D = [
 ("rail_w", "35 mm", "Derived: rail width over the flanges, EN 60715 TH35."),
 ("w2", "rail_w/2", "Derived: Y of each flange's outer edge."),
 ("yi", "w2 + fit_clear/2", "Derived: Y of each hook wall's inner face."),
 ("yo", "yi + hook_t", "Derived: Y of each hook wall's outer face, the clip's half-width."),
 ("zp", "fit_clear/2", "Derived: Z of the plate's underside, half the clearance above the flange tops."),
 ("ztop", "zp + plate_t", "Derived: Z of the plate's top."),
 ("zt", "-rail_t - fit_clear/2", "Derived: Z of the lips' tops, half the clearance under the flanges."),
 ("zb", "zt - lip_t", "Derived: Z of the lips' undersides, the bottom of the clip."),
 ("lip_f", "lip + 1 mm", "Derived: reach of the fixed hook's lip under its flange."),
 ("insert_hole_d", "4 mm", "Derived: hole for the M3 x 5.7 heat-set insert (inventory m3x5.7-heat-set-insert)."),
 ("boss_od", "insert_hole_d + 4 mm", "Derived: boss diameter, a 2 mm wall round the insert hole (maker's minimum 1.6 mm)."),
 ("insert_depth", "8.5 mm", "Derived: insert hole depth, deep enough that an M3 x 8 screw seated on the boss top never bottoms."),
 ("end_m", "6 mm", "Derived: solid plate kept beyond each end of the relief slot."),
 ("clip_l", "hole_s + boss_od + 2*end_m", "Derived: clip length along the rail."),
 ("arm_l", "clip_l - 2*end_m", "Derived: free length of the latch beam, the relief slot's length."),
]
for n, e, cm in D: add("parameters.add", name=n, expression=e, comment=cm)

# Cross-section on YZ (sketch x = world Y, sketch y = world Z): the plate and the fixed hook on -Y,
# extruded symmetric along the rail.
add("sketch.create", plane="YZ", name="Clip Section")
add("sketch.line", closed=True, points=[
    ["-yo", "zb"], ["-(w2 - lip_f)", "zb"], ["-(w2 - lip_f)", "zt"], ["-yi", "zt"], ["-yi", "zp"],
    ["yo", "zp"], ["yo", "ztop"], ["-yo", "ztop"]])
add("sketch.finish")
add("solid.extrude", sketch="Clip Section", distance="clip_l", direction="symmetric", name="Clip Plate", body_name="Clip")
# Latch on +Y: a wall from the plate down past the flange and a lip with a lead-in chamfer
# underneath, only latch_w long, in the middle of the beam.
add("sketch.create", plane="YZ", name="Latch Section")
add("sketch.line", closed=True, points=[
    ["yi", "ztop"], ["yi", "zt"], ["w2 - lip", "zt"], ["yi", "zb"], ["yo", "zb"], ["yo", "ztop"]])
add("sketch.finish")
add("solid.extrude", sketch="Latch Section", distance="latch_w", direction="symmetric", operation="join", targets=["Clip"], name="Latch")
# Relief slot through the plate just inside the latch wall, so the strip above the wall is a beam
# held only at its two ends.
add("sketch.create", plane="XY", name="Relief Slot Outline", offset="zp")
add("sketch.line", closed=True, points=[
    ["-arm_l/2", "yi - slot_w"], ["arm_l/2", "yi - slot_w"], ["arm_l/2", "yi"], ["-arm_l/2", "yi"]])
add("sketch.finish")
add("solid.extrude", sketch="Relief Slot Outline", distance="plate_t", operation="cut", targets=["Clip"], name="Relief Slot")
# Two bosses for M3 heat-set inserts, on the rail's centreline, hole_s apart.
add("sketch.create", plane="XY", name="Boss Profiles", offset="ztop")
add("sketch.circle.center", center=["-hole_s/2", "0 mm"], diameter="boss_od")
add("sketch.circle.center", center=["hole_s/2", "0 mm"], diameter="boss_od")
add("sketch.finish")
add("solid.extrude", sketch="Boss Profiles", distance="boss_h", operation="join", targets=["Clip"], name="Bosses")
add("solid.hole", position=["-hole_s/2", "0 mm", "ztop + boss_h"], diameter="insert_hole_d", depth="insert_depth", type="simple", name="Insert Hole", targets=["Clip"])
add("solid.pattern.rectangular", features=["Insert Hole"], dir1=[1, 0, 0], count1="2", spacing1="hole_s", name="Insert Holes")
# M3 x 8 screws seated on the boss tops (the board, not modelled, goes between head and boss)
add("parts.insert", family="socket_head_cap_screw", size="M3", length=8, at=[[-34.85, 0, 11.15], [38.85, 0, 11.15]], name="M3 Screw")
# printed upright on the hook lips: the plate bridges between the hooks, the beam bends in the layer plane
add("body.print_face", body="Clip", point=[0, -19, -3.15])
add("inspect.interference")
json.dump({"commands": c}, open(sys.argv[1] if len(sys.argv) > 1 else "build.json", "w"), indent=1)
