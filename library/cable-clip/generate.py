"""Writes build.json for cable-clip. Edit this, not build.json.

A C-shaped ring that snaps over a cable bundle, on a flat foot with one M3 screw tab. The whole
clip is one side profile (YZ) extruded along the cable, so it prints on its side with the ring in
the layers and the arms bend along the layer lines, not across them.
"""
import json, sys
c = []
def add(cmd, **p): c.append({"command": cmd, "params": p})

P = [
 ("bundle_d", "8 mm", "Diameter of the cable bundle the clip holds. Measure the bundle. Range 3 to 20 mm.", True),
 ("fit_clear", "0.4 mm", "Diametral (total) clearance between the bundle and the bore. Take it from fit-test-coupon: the diametral clearance of a free hole. Range 0 to 1.5 mm.", True),
 ("mouth_squeeze", "1.5 mm", "How much narrower the mouth is than the bundle, so the clip snaps over it and holds. Range 0.5 to 2 mm.", True),
 ("clip_wall", "2 mm", "Ring wall thickness; thicker grips harder and flexes less. Keep it below base_t. Range 1.2 to 2.5 mm.", True),
 ("clip_w", "10 mm", "Clip width along the cable. Range 8 to 25 mm.", True),
 ("base_t", "3 mm", "Foot and screw tab thickness, also the floor under the bore. Keep it above clip_wall. Range 3 to 5 mm.", False),
 ("tab_l", "9 mm", "Screw tab length beyond the ring; the M3 hole sits in its middle. Range 8 to 14 mm.", False),
]
for n, e, cm, f in P: add("parameters.add", name=n, expression=e, comment=cm, favorite=f)
D = [
 ("bore_d", "bundle_d + fit_clear", "Derived: bore diameter."),
 ("ring_od", "bore_d + 2*clip_wall", "Derived: ring outside diameter."),
 ("ring_r", "ring_od/2", "Derived: ring outside radius."),
 ("mouth_w", "bundle_d - mouth_squeeze", "Derived: mouth width at the ring's centre height, narrower than the bundle."),
 ("z_c", "base_t + bore_d/2", "Derived: ring centre height; the bore's bottom sits on the foot's top face."),
 ("hole_y", "ring_r + tab_l/2", "Derived: screw hole position across the clip."),
]
for n, e, cm in D: add("parameters.add", name=n, expression=e, comment=cm)

# Profiles on YZ (sketch x = world Y, sketch y = world Z), every feature extruded symmetric along X.
add("sketch.create", plane="YZ", name="Foot Profile")
add("sketch.line", closed=True, points=[["-ring_r", "0 mm"], ["ring_r + tab_l", "0 mm"], ["ring_r + tab_l", "base_t"], ["-ring_r", "base_t"]])
add("sketch.finish")
add("solid.extrude", sketch="Foot Profile", distance="clip_w", direction="symmetric", name="Foot", body_name="Cable Clip")
add("sketch.create", plane="YZ", name="Ring Profile")
add("sketch.circle.center", center=["0 mm", "z_c"], diameter="ring_od")
add("sketch.finish")
add("solid.extrude", sketch="Ring Profile", distance="clip_w", direction="symmetric", operation="join", targets=["Cable Clip"], name="Ring")
add("sketch.create", plane="YZ", name="Bore Profile")
add("sketch.circle.center", center=["0 mm", "z_c"], diameter="bore_d")
add("sketch.finish")
add("solid.extrude", sketch="Bore Profile", distance="clip_w + 2 mm", direction="symmetric", operation="cut", targets=["Cable Clip"], name="Bore")
# mouth: straight-sided opening from the ring's centre height up, narrower than the bundle. The
# ring's round outside guides the bundle in and spreads the arms; no extra lead-in is needed.
add("sketch.create", plane="YZ", name="Mouth Profile")
add("sketch.line", closed=True, points=[["-mouth_w/2", "z_c"], ["mouth_w/2", "z_c"], ["mouth_w/2", "z_c + ring_r + 2 mm"], ["-mouth_w/2", "z_c + ring_r + 2 mm"]])
add("sketch.finish")
add("solid.extrude", sketch="Mouth Profile", distance="clip_w + 2 mm", direction="symmetric", operation="cut", targets=["Cable Clip"], name="Mouth")
# M3 clearance hole (ISO 273 normal) through the tab; an M3 x 8 socket head screw seated on it
add("solid.hole", position=["0 mm", "hole_y", "base_t"], clearance="M3", fit="normal", type="simple", name="Screw Hole", targets=["Cable Clip"])
add("parts.insert", family="socket_head_cap_screw", size="M3", length=8, at=[[1.7, 10.7, 3]], name="M3 Screw")
add("body.print_face", body="Cable Clip", point=[-5, -5.7, 1.5])
add("inspect.interference")
json.dump({"commands": c}, open(sys.argv[1] if len(sys.argv) > 1 else "build.json", "w"), indent=1)
