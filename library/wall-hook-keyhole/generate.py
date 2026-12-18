"""Writes build.json for wall-hook-keyhole. Edit this, not build.json.

A wall hook that hangs on one M3 socket head screw through a keyhole in its back. The whole side
outline (back plate, gusset, arm and tip) is one closed profile extruded to the hook's width, so
the part prints on its side and the arm's bending stress runs along the layers. The keyhole is
cut from the back face: a round entry the head drops into, a shank slot through the thin lip,
and a head channel behind the lip that traps the head when the hook drops.
"""
import json, sys
c = []
def add(cmd, **p): c.append({"command": cmd, "params": p})

P = [
 # body
 ("hook_w", "20 mm", "Hook width (X), the extrusion length of the whole profile. Range 16 to 30 mm.", True),
 ("plate_h", "50 mm", "Back plate height. Range 40 to 80 mm.", True),
 ("back_t", "8 mm", "Back plate thickness, wall to front face; holds the keyhole. Range 8 to 12 mm.", True),
 # hook
 ("reach", "30 mm", "How far the arm reaches out from the plate's front face. Range 20 to 50 mm.", True),
 ("arm_t", "6 mm", "Arm thickness (Z). Range 4 to 7 mm.", True),
 ("tip_h", "14 mm", "Tip height above the arm's underside; keeps things from sliding off. Range 10 to 20 mm.", True),
 ("tip_t", "4 mm", "Tip thickness (Y). Range 3 to 6 mm.", False),
 ("rib_h", "12 mm", "Gusset height under the arm, from the plate's bottom to the arm's underside. Range 8 to 20 mm.", True),
 ("root_r", "2 mm", "Fillet where the arm's top meets the plate, the arm's highest-stress corner. Range 1 to 3 mm.", False),
 # keyhole
 ("lip_t", "2 mm", "Plastic between the wall and the screw head: the screw stands this far proud of the wall, plus a little. Range 1.5 to 3 mm.", True),
 ("head_clear", "0.6 mm", "Diametral clearance of the head channel over the 5.5 mm head. Take it from fit-test-coupon. Range 0.3 to 1 mm.", True),
 ("shank_clear", "0.4 mm", "Diametral clearance of the shank slot over the 3 mm shank. Take it from fit-test-coupon. Range 0.2 to 0.8 mm.", True),
 ("head_gap", "0.5 mm", "Head channel depth beyond the 3 mm head height. Range 0.3 to 1 mm.", False),
 ("travel", "8 mm", "Distance the hook drops from the entry to the slot's top end. Range 6 to 12 mm.", False),
 ("key_margin", "8 mm", "Plate top to the slot's top end, where the screw ends up. Range 6 to 15 mm.", False),
]
for n, e, cm, f in P: add("parameters.add", name=n, expression=e, comment=cm, favorite=f)
D = [
 ("head_d", "5.5 mm", "Fixed: ISO 4762 M3 head diameter (hardware/INVENTORY.md)."),
 ("head_h", "3 mm", "Fixed: ISO 4762 M3 head height (hardware/INVENTORY.md)."),
 ("shank_d", "3 mm", "Fixed: M3 nominal shank diameter."),
 ("channel_w", "head_d + head_clear", "Derived: head channel width."),
 ("entry_d", "channel_w + 1 mm", "Derived: round entry, 1 mm wider than the channel so the head drops in without hunting."),
 ("slot_w", "shank_d + shank_clear", "Derived: shank slot width."),
 ("key_depth", "lip_t + head_h + head_gap", "Derived: keyhole depth from the back face."),
 ("z_top", "plate_h - key_margin", "Derived: height of the slot's top end, where the screw sits when the hook hangs."),
 ("z_entry", "z_top - travel", "Derived: height of the entry's centre."),
 ("gusset_l", "0.6*(reach - tip_t)", "Derived: gusset length along the arm's underside."),
]
for n, e, cm in D: add("parameters.add", name=n, expression=e, comment=cm)

# Side outline on YZ (sketch x = world Y out from the wall, sketch y = world Z), extruded symmetric along X.
# Order: back bottom, front bottom, gusset end, arm end, tip top front, tip top back, arm top at the tip,
# arm root, plate top front, plate top back.
add("sketch.create", plane="YZ", name="Hook Side Profile")
add("sketch.line", closed=True, points=[
    ["0 mm", "0 mm"],
    ["back_t", "0 mm"],
    ["back_t + gusset_l", "rib_h"],
    ["back_t + reach", "rib_h"],
    ["back_t + reach", "rib_h + tip_h"],
    ["back_t + reach - tip_t", "rib_h + tip_h"],
    ["back_t + reach - tip_t", "rib_h + arm_t"],
    ["back_t", "rib_h + arm_t"],
    ["back_t", "plate_h"],
    ["0 mm", "plate_h"],
])
add("sketch.finish")
add("solid.extrude", sketch="Hook Side Profile", distance="hook_w", direction="symmetric", name="Hook Body", body_name="Wall Hook")
add("solid.fillet", edges=[[0, 8, 18]], radius="root_r", body="Wall Hook", name="Arm Root Fillet")

# Keyhole, cut from the back face into the plate. XZ sketches: sketch x = world X, sketch y = world -Z,
# normal +Y, so a positive cut goes from the wall side into the plate.
add("sketch.create", plane="XZ", name="Keyhole Entry")
add("sketch.circle.center", center=["0 mm", "-z_entry"], diameter="entry_d")
add("sketch.finish")
add("solid.extrude", sketch="Keyhole Entry", distance="key_depth", operation="cut", targets=["Wall Hook"], name="Keyhole Entry")
add("sketch.create", plane="XZ", name="Shank Slot")
add("sketch.slot.center_to_center", p0=["0 mm", "-z_entry"], p1=["0 mm", "-z_top"], width="slot_w")
add("sketch.finish")
add("solid.extrude", sketch="Shank Slot", distance="lip_t", operation="cut", targets=["Wall Hook"], name="Shank Slot")
add("sketch.create", plane="XZ", name="Head Channel", offset="lip_t")
add("sketch.slot.center_to_center", p0=["0 mm", "-z_entry"], p1=["0 mm", "-z_top"], width="channel_w")
add("sketch.finish")
add("solid.extrude", sketch="Head Channel", distance="head_h + head_gap", operation="cut", targets=["Wall Hook"], name="Head Channel")

# M3 x 10 socket head screw where it ends up when the hook hangs: head on the lip's inner face, at the
# slot's top end. Seated on the shank slot's round end, so it follows the keyhole.
add("parts.insert", family="socket_head_cap_screw", size="M3", length=10, at=[[0, 2, 43.7]], name="M3 Screw")
add("body.print_face", body="Wall Hook", point=[-10, 4, 25])
add("inspect.interference")
json.dump({"commands": c}, open(sys.argv[1] if len(sys.argv) > 1 else "build.json", "w"), indent=1)
