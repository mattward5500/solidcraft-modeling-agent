"""Writes build.json for screw-top-jar. Edit this, not build.json.

Jar and lid are revolved from closed half-sections on the YZ plane (sketch x = radius, sketch y = height),
and each thread is one tooth section swept along a helix with solid.coil. Every point of every
section is an expression of the parameters, so the sketches are fully constrained.

One master section sets the fit: the jar's thread crest sits neck_step inside the body radius, and
the lid's bore, tooth tip and flanks are the jar's surfaces moved out by thread_clr. Changing
thread_clr changes only the lid, so a loose or tight lid is reprinted without the jar. The lid's
helix starts half a pitch above the jar's, so its tooth always sits in the middle of the jar's groove.
"""
import json, sys
c = []
def add(cmd, **p): c.append({"command": cmd, "params": p})

P = [
 ("jar_d", "70 mm", "Outside diameter of jar body and lid. Range 40 to 120 mm.", True),
 ("body_h", "70 mm", "Height of the jar body from its base to the shoulder the neck rises from. Range 30 to 150 mm.", True),
 ("wall", "2 mm", "Jar side and neck wall thickness. Range 1.6 to 3 mm.", True),
 ("floor_t", "2 mm", "Jar floor thickness. Range 1.2 to 3 mm.", False),
 ("neck_step", "3 mm", "Radial step from the body's outside to the jar thread's crest; it holds the lid wall plus thread_clr, so the lid sits flush with the body. Range 2.4 to 6 mm.", True),
 ("thread_pitch", "5 mm", "Axial distance between thread turns (single start). Range 4.5 to 8 mm.", True),
 ("thread_depth", "1.5 mm", "Radial height of the jar's thread tooth, root to crest. Range 1 to 1.8 mm.", True),
 ("flank_angle", "45 deg", "Flank angle measured from the plane square to the axis (half the included angle). 45 deg prints upright without support. Range 30 to 45 deg.", True),
 ("crest_w", "0.6 mm", "Axial width of the flat on the jar tooth's crest. Range 0.4 to 1 mm.", False),
 ("thread_turns", "2", "Turns of the jar thread; the lid gets half a turn less. Range 1.5 to 4.", True),
 ("thread_clr", "0.3 mm", "Clearance between jar and lid threads, square to every thread surface (radial at crest and root, normal on the flanks). Lid only. Take it from fit-test-coupon (half its diametral slip-fit clearance) plus about 0.1 mm. Range 0.1 to 0.5 mm.", True),
 ("thread_margin", "1.5 mm", "Plain neck left below and above the jar thread. Range 1 to 4 mm.", False),
 ("shoulder_gap", "1 mm", "Gap between the lid skirt's bottom edge and the jar shoulder when the lid is seated on the rim. Range 0.5 to 3 mm.", False),
 ("lid_t", "2 mm", "Lid top plate thickness. Range 1.6 to 4 mm.", True),
]
for n, e, cm, f in P:
    add("parameters.add", name=n, expression=e, comment=cm, favorite=f, **({"unit": ""} if n == "thread_turns" else {}))
D = [
 ("root_ovl", "0.2 mm", "Fixed: how far each thread tooth's root reaches into the wall it is joined to, so the join is a solid overlap, not touching faces."),
 ("r_body", "jar_d / 2", "Derived: body and lid outside radius."),
 ("r_crest", "r_body - neck_step", "Derived: jar thread crest (major) radius."),
 ("r_neck", "r_crest - thread_depth", "Derived: jar thread root radius, the neck's outside surface."),
 ("r_neck_in", "r_neck - wall", "Derived: neck bore radius, the jar opening."),
 ("r_body_in", "r_body - wall", "Derived: body inside radius."),
 ("r_lid_bore", "r_crest + thread_clr", "Derived: lid bore radius, the lid thread's root."),
 ("jar_root_w", "crest_w + 2 * (thread_depth + root_ovl) * tan(flank_angle)", "Derived: axial width of the jar tooth section at its overlapped root. Must stay below thread_pitch."),
 ("lid_tip_hw", "thread_pitch / 2 - crest_w / 2 - (thread_depth - thread_clr) * tan(flank_angle) - thread_clr / cos(flank_angle)", "Derived: half the axial width of the lid tooth's tip: the jar groove at radius r_neck + thread_clr less the flank clearance."),
 ("lid_root_hw", "lid_tip_hw + (thread_depth + root_ovl) * tan(flank_angle)", "Derived: half the axial width of the lid tooth section at its overlapped root."),
 ("thread_z0", "body_h + thread_margin + jar_root_w / 2", "Derived: height of the centre of the jar tooth section where the helix starts."),
 ("neck_top", "thread_z0 + thread_turns * thread_pitch + jar_root_w / 2 + thread_margin", "Derived: height of the jar rim."),
 ("seat_gap", "thread_clr / cos(flank_angle) / 2", "Derived: axial gap between rim and lid in the modelled position, half the flank clearance, so the lid seats on the rim before the flanks bind."),
 ("lid_z", "neck_top + seat_gap", "Derived: height of the underside of the lid's top plate."),
]
for n, e, cm in D: add("parameters.add", name=n, expression=e, comment=cm)

def section(name, pts):
    add("sketch.create", plane="YZ", name=name)
    add("sketch.line", points=[[x, y] for x, y in pts], closed=True)
    add("sketch.finish")

# Jar: body, 45 degree inner shoulder (prints without support), neck and floor in one half-section.
section("Jar Section", [
 ("0 mm + 0 * r_body", "0 mm + 0 * body_h"),
 ("r_body", "0 mm + 0 * body_h"),
 ("r_body", "body_h"),
 ("r_neck", "body_h"),
 ("r_neck", "neck_top"),
 ("r_neck_in", "neck_top"),
 ("r_neck_in", "body_h - wall"),
 ("r_body_in", "body_h - wall - (r_body_in - r_neck_in)"),
 ("r_body_in", "floor_t"),
 ("0 mm + 0 * r_body", "floor_t"),
])
add("solid.revolve", sketch="Jar Section", axis="Z", angle="360 deg", name="Jar Body", body_name="Jar")

# Jar thread: trapezoid tooth, root overlapping the neck by root_ovl, swept up a helix.
section("Jar Tooth", [
 ("r_neck - root_ovl", "thread_z0 - jar_root_w / 2"),
 ("r_crest", "thread_z0 - crest_w / 2"),
 ("r_crest", "thread_z0 + crest_w / 2"),
 ("r_neck - root_ovl", "thread_z0 + jar_root_w / 2"),
])
add("solid.coil", sketch="Jar Tooth", axis="Z", pitch="thread_pitch", revolutions="thread_turns",
    operation="join", targets=["Jar"], name="Jar Thread")

# Lid: top plate on the rim and a skirt whose bore clears the jar crest by thread_clr.
section("Lid Section", [
 ("0 mm + 0 * r_body", "lid_z"),
 ("r_lid_bore", "lid_z"),
 ("r_lid_bore", "body_h + shoulder_gap"),
 ("r_body", "body_h + shoulder_gap"),
 ("r_body", "lid_z + lid_t"),
 ("0 mm + 0 * r_body", "lid_z + lid_t"),
])
add("solid.revolve", sketch="Lid Section", axis="Z", angle="360 deg", name="Lid Body", body_name="Lid")

# Lid thread: the jar groove less thread_clr on every face, half a pitch above the jar tooth.
section("Lid Tooth", [
 ("r_neck + thread_clr", "thread_z0 + thread_pitch / 2 - lid_tip_hw"),
 ("r_lid_bore + root_ovl", "thread_z0 + thread_pitch / 2 - lid_root_hw"),
 ("r_lid_bore + root_ovl", "thread_z0 + thread_pitch / 2 + lid_root_hw"),
 ("r_neck + thread_clr", "thread_z0 + thread_pitch / 2 + lid_tip_hw"),
])
add("solid.coil", sketch="Lid Tooth", axis="Z", pitch="thread_pitch", revolutions="thread_turns - 0.5",
    operation="join", targets=["Lid"], name="Lid Thread")

add("body.print_face", body="Jar", point=[0, 0, 0])
add("body.print_face", body="Lid", point=[0, 0, 89.212])
add("inspect.interference")
json.dump({"commands": c}, open(sys.argv[1] if len(sys.argv) > 1 else "build.json", "w"), indent=1)
