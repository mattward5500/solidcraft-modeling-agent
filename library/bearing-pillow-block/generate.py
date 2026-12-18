"""Writes build.json for bearing-pillow-block. Edit this, not build.json.

A one-piece pillow block for a 608 ball bearing (8 x 22 x 7 mm). The housing is one side profile
(YZ: square below the bearing axis, round above it, with a screw foot each side) extruded along
the bearing axis (X). The bearing seat is one counterbored hole: the counterbore is the bearing
bore (outer ring diameter plus a press-fit clearance, as deep as the bearing is wide) and the
through hole is the shoulder that stops the outer ring. Two M3 socket head screws hold it down
through the feet into heat-set inserts in the part it mounts on.
"""
import json, sys
c = []
def add(cmd, **p): c.append({"command": cmd, "params": p})

P = [
 ("bore_clear", "0.1 mm", "Diametral (total) clearance of the bearing bore over the outer ring, for a press fit. Take it from fit-test-coupon: the tightest hole the pin still goes into by hand. Range 0 to 0.3 mm.", True),
 ("shoulder_d", "16 mm", "Hole through the shoulder that stops the outer ring. Keep it above the inner ring's 11.2 mm outside diameter (d1) and at most the 20 mm housing shoulder maximum (Da max), both from the 608 datasheet. Range 12 to 20 mm.", True),
 ("shoulder_t", "1.5 mm", "Shoulder thickness behind the bearing. Range 1 to 3 mm.", False),
 ("wall", "4 mm", "Housing wall around the bearing bore. Range 3 to 6 mm.", True),
 ("base_t", "4 mm", "Foot thickness under the screw heads. With the M3 x 10 screws this leaves 6 mm of thread for the 5.7 mm inserts below. Range 3 to 4.3 mm.", False),
 ("tab_l", "8 mm", "Length of each screw foot beyond the housing; the M3 hole sits in its middle. Range 7 to 12 mm.", False),
]
for n, e, cm, f in P: add("parameters.add", name=n, expression=e, comment=cm, favorite=f)
D = [
 ("brg_od", "22 mm", "608 outer ring diameter D (datasheet). Not a user parameter."),
 ("brg_w", "7 mm", "608 width B (datasheet). Not a user parameter."),
 ("bore_d", "brg_od + bore_clear", "Derived: bearing bore diameter."),
 ("hous_od", "bore_d + 2*wall", "Derived: housing outside diameter."),
 ("hous_r", "hous_od/2", "Derived: housing outside radius, also the axis height, so the square lower half stands on the base plane."),
 ("block_l", "brg_w + shoulder_t", "Derived: housing length along the bearing axis."),
 ("screw_y", "hous_r + tab_l/2", "Derived: screw hole position each side of the axis."),
]
for n, e, cm in D: add("parameters.add", name=n, expression=e, comment=cm)

# Side profile on YZ (sketch x = world Y, sketch y = world Z), extruded symmetric along X.
add("sketch.create", plane="YZ", name="Housing Profile")
add("sketch.line", closed=True, points=[
    ["-(hous_r + tab_l)", "0 mm"], ["hous_r + tab_l", "0 mm"], ["hous_r + tab_l", "base_t"], ["hous_r", "base_t"],
    ["hous_r", "hous_r"], ["-hous_r", "hous_r"], ["-hous_r", "base_t"], ["-(hous_r + tab_l)", "base_t"]])
add("sketch.finish")
add("solid.extrude", sketch="Housing Profile", distance="block_l", direction="symmetric", name="Housing", body_name="Pillow Block")
add("sketch.create", plane="YZ", name="Crown Profile")
add("sketch.circle.center", center=["0 mm", "hous_r"], diameter="hous_od")
add("sketch.finish")
add("solid.extrude", sketch="Crown Profile", distance="block_l", direction="symmetric", operation="join", targets=["Pillow Block"], name="Crown")
# bearing seat: counterbore = bearing bore, as deep as the bearing; through hole = shoulder
add("solid.hole", position=["block_l/2", "0 mm", "hous_r"], diameter="shoulder_d", type="counterbore", cb_diameter="bore_d",
    cb_depth="brg_w", name="Bearing Seat", targets=["Pillow Block"])
# M3 clearance holes (ISO 273 normal) through the feet
for s, n in (("-", "Screw Hole Left"), ("", "Screw Hole Right")):
    add("solid.hole", position=["0 mm", f"{s}screw_y", "base_t"], clearance="M3", fit="normal", type="simple", name=n, targets=["Pillow Block"])
add("parts.insert", family="socket_head_cap_screw", size="M3", length=10, at=[[1.7, -19.05, 4], [1.7, 19.05, 4]], name="M3 Screw")
# the bearing itself, SolidCraft's standard 608 envelope, seated on the counterbore
add("parts.insert", family="bearing", size="608", at=[[4.25, 0, 26.1]], flip=True, name="608 Bearing")
# printed on the shoulder face, so the bearing bore is a vertical round pocket and holds its size
add("body.print_face", body="Pillow Block", point=[-4.25, -20, 2])
add("inspect.interference")
json.dump({"commands": c}, open(sys.argv[1] if len(sys.argv) > 1 else "build.json", "w"), indent=1)
