"""Writes build.json for snap-fit-latch. Edit this, not build.json."""
import json, sys
c = []
def add(cmd, **p): c.append({"command": cmd, "params": p})
P = [
 # the arm
 ("beam_len", "16 mm", "Free length of the arm, from the base to the hook's retention face. Longer arms flex more easily. Range 10 to 30 mm.", True),
 ("beam_t", "2 mm", "Arm thickness in the direction it flexes. Strain rises with it. Range 1.2 to 3 mm.", True),
 ("beam_w", "6 mm", "Arm width, which is also the width of the whole latch base. Range 4 to 12 mm.", True),
 ("root_r", "0.8 mm", "Fillet at the arm's root, where bending stress peaks. Range 0.5 to 1.5 mm.", False),
 # the hook
 ("hook_depth", "1 mm", "How far the hook sticks out of the arm (the undercut). Range 0.6 to 1.6 mm.", True),
 ("lead_in_angle", "30 deg", "Lead-in face angle from the arm's axis. Smaller is easier to push in. Range 20 to 45 deg.", True),
 ("retention_angle", "0 deg", "Retention face tilt from square. 0 locks until the arm is pushed back; larger lets the lid pull off. Range 0 to 45 deg.", True),
 ("hook_land", "0.6 mm", "Flat top of the hook between the two faces. Range 0.4 to 1.5 mm.", False),
 # fit, set from the fit-test-coupon rather than any one printer
 ("slot_clear", "0.3 mm", "Clearance per side between the arm and the lid slot. Take it from the fit-test-coupon. Range 0.1 to 0.4 mm.", True),
 ("snap_gap", "0.2 mm", "Axial play between the hook and the lid when latched. Range 0.1 to 0.5 mm.", True),
 # the mating parts
 ("lid_t", "3 mm", "Thickness of the lid panel the hook catches on. Range 2 to 5 mm.", True),
 ("base_t", "3 mm", "Base plate thickness. Range 2 to 5 mm.", False),
]
for n, e, cm, f in P: add("parameters.add", name=n, expression=e, comment=cm, favorite=f)
D = [
 ("stop_l", "4 mm", "Fixed layout constant: length of each travel-stop pad along the latch."),
 ("lid_wall", "3 mm", "Fixed layout constant: lid material beside the slot."),
 ("engagement", "hook_depth - slot_clear", "Derived, for checking: how far the hook overlaps the lid when latched."),
 ("insert_deflection", "hook_depth - slot_clear", "Derived, for checking: how far the arm bends at the hook while the lid goes on."),
 ("insert_strain_pct", "150 * beam_t * insert_deflection / beam_len^2", "Derived, for checking: peak bending strain at the root in percent, 1.5*t*y/L^2 for a straight rectangular cantilever."),
 ("z_ret", "base_t + beam_len", "Derived: height of the retention face where it meets the arm."),
 ("z_land", "z_ret + hook_depth * tan(retention_angle)", "Derived: bottom of the hook's flat land."),
 ("z_lead", "z_land + hook_land", "Derived: top of the land, where the lead-in face starts."),
 ("z_tip", "z_lead + hook_depth / tan(lead_in_angle)", "Derived: arm tip height."),
 ("stop_h", "beam_len - snap_gap - lid_t", "Derived: travel-stop pad height, so the lid lands snap_gap below the hook."),
 ("z_lid", "base_t + stop_h", "Derived: lid underside when latched, on the stops."),
 ("plate_l", "beam_t + 2*hook_depth + 2*slot_clear + 2*stop_l + 8 mm", "Derived: base and lid length, leaving 4 mm of lid between the slot and each stop."),
 ("lid_w", "beam_w + 2*slot_clear + 2*lid_wall", "Derived: lid width."),
]
for n, e, cm in D: add("parameters.add", name=n, expression=e, comment=cm)

# The latch base is drawn on the YZ plane (sketch x = world Y, sketch y = world Z) and every feature is
# extruded symmetric by beam_w, so the part is one prism: it prints on its side with the arm's length
# in the layers, which is how a printed snap arm survives bending.
add("sketch.create", plane="YZ", name="Base Plate Profile")
add("sketch.draw.dimensioned", command="sketch.rectangle.center", params={"center": [0, "base_t/2"], "corner": [10.3, 3]},
    dimensions={"width": "plate_l", "height": "base_t"})
add("sketch.finish")
add("solid.extrude", sketch="Base Plate Profile", distance="beam_w", direction="symmetric", name="Base Plate", body_name="Latch Base")
# travel stops: the lid lands on these, so pushing harder never loads the hook
add("sketch.create", plane="YZ", name="Travel Stop Profiles")
for s in ("-", ""):
    add("sketch.draw.dimensioned", command="sketch.rectangle.center",
        params={"center": [f"{s}(plate_l/2 - stop_l/2)", "base_t + stop_h/2"], "corner": [(-1 if s else 1) * 10.3, 15.8]},
        dimensions={"width": "stop_l", "height": "stop_h"})
add("sketch.finish")
add("solid.extrude", sketch="Travel Stop Profiles", distance="beam_w", direction="symmetric", operation="join",
    targets=["Latch Base"], name="Travel Stops")
# the arm and hook in one closed profile; every point is an expression, so the sketch is fully defined.
# Order: root back, root front, retention face, land, lead-in face, tip.
add("sketch.create", plane="YZ", name="Arm And Hook Profile")
add("sketch.line", closed=True, points=[
    ["-beam_t/2", "base_t"],
    ["beam_t/2", "base_t"],
    ["beam_t/2", "z_ret"],
    ["beam_t/2 + hook_depth", "z_land"],
    ["beam_t/2 + hook_depth", "z_lead"],
    ["beam_t/2", "z_tip"],
    ["-beam_t/2", "z_tip"],
])
add("sketch.finish")
add("solid.extrude", sketch="Arm And Hook Profile", distance="beam_w", direction="symmetric", operation="join",
    targets=["Latch Base"], name="Arm And Hook")
add("solid.fillet", edges=[[0, 1, 3], [0, -1, 3]], radius="root_r", body="Latch Base", tangent_chain=False, name="Arm Root Fillets")

# lid panel: rests on the stops, the hook catches its top face
add("sketch.create", plane="XY", name="Lid Outline", offset="z_lid")
add("sketch.draw.dimensioned", command="sketch.rectangle.center", params={"center": [0, 0], "corner": [6.3, 10.3]},
    dimensions={"width": "lid_w", "height": "plate_l"})
add("sketch.finish")
add("solid.extrude", sketch="Lid Outline", distance="lid_t", name="Lid", body_name="Lid")
# slot: slot_clear round the arm, plus room behind it for the arm to bend back by the hook depth,
# which is also the release path (push the tip back to unlatch)
add("sketch.create", plane="XY", name="Lid Slot", offset="z_lid + lid_t")
add("sketch.line", closed=True, points=[
    ["-(beam_w/2 + slot_clear)", "-(beam_t/2 + hook_depth + slot_clear)"],
    ["beam_w/2 + slot_clear", "-(beam_t/2 + hook_depth + slot_clear)"],
    ["beam_w/2 + slot_clear", "beam_t/2 + slot_clear"],
    ["-(beam_w/2 + slot_clear)", "beam_t/2 + slot_clear"],
])
add("sketch.finish")
add("solid.extrude", sketch="Lid Slot", operation="cut", through_all=True, direction="negative", targets=["Lid"], name="Slot")

add("body.print_face", body="Latch Base", point=[-3, 5, 1.5])
add("body.print_face", body="Lid", point=[0, 5, 15.8])
add("inspect.interference")
json.dump({"commands": c}, open(sys.argv[1] if len(sys.argv) > 1 else "build.json", "w"), indent=1)
