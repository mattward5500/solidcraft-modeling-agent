"""Writes build.json for screw-and-insert-bosses. Edit this, not build.json."""
import json, sys
c = []
def add(cmd, **p): c.append({"command": cmd, "params": p})
P = [
 # insert, from the CNC Kitchen M3 Standard (M3 x 5.7) table
 ("insert_d", "4.6 mm", "Insert outer diameter D1 (CNC Kitchen M3 x 5.7 table). Range 4.6 to 5.6 mm.", False),
 ("insert_len", "5.7 mm", "Insert length L (CNC Kitchen M3 x 5.7 table). Range 3 to 6 mm.", False),
 ("insert_hole_d", "4.0 mm", "Hole for the insert, D3 (CNC Kitchen M3 x 5.7 table). Range 3.8 to 4.4 mm.", True),
 ("boss_wall", "2.0 mm", "Wall around the insert hole; the insert maker's minimum is 1.6 mm. Range 1.6 to 3 mm.", True),
 ("pilot_d", "2.5 mm", "Pilot for an M3 screw threaded straight into the print. Proposed default; tune with a test print. Range 2.3 to 2.8 mm.", True),
 ("screw_len", "10 mm", "Length of the M3 socket head screws used (ISO 4762 standard lengths). Range 8 to 12 mm.", True),
 ("tip_gap", "0.5 mm", "Space left below the screw tip so it never bottoms out. Range 0.3 to 1.5 mm.", False),
 ("boss_h", "10 mm", "Boss height above the base. Range 9 to 16 mm.", True),
 ("lid_t", "5 mm", "Lid thickness, which must hold the counterbore. Range 4.5 to 8 mm.", True),
 ("base_t", "3 mm", "Base plate thickness. Range 2 to 5 mm.", False),
 ("pitch", "24 mm", "Distance between the two bosses. Range 16 to 40 mm.", False),
 ("root_r", "1 mm", "Fillet where each boss meets the base. Range 0.5 to 1.5 mm.", False),
]
for n, e, cm, f in P: add("parameters.add", name=n, expression=e, comment=cm, favorite=f)
D = [
 ("boss_od", "insert_hole_d + 2*boss_wall", "Derived: boss outer diameter."),
 ("cb_depth", "3 mm + 0.3 mm", "Derived: counterbore depth, ISO 4762 M3 head height k plus 0.3 mm head gap."),
 ("screw_reach", "screw_len - (lid_t - cb_depth)", "Derived: how far the screw reaches below the lid."),
 ("insert_hole_depth", "max(insert_len + 0.5 mm, screw_reach + tip_gap)", "Derived: insert hole depth, deep enough for the insert and the screw tip."),
 ("pilot_depth", "screw_reach + tip_gap", "Derived: pilot hole depth."),
 ("engagement", "min(insert_len, screw_reach)", "Derived, for checking: thread length engaged in the insert."),
 ("plate_l", "pitch + boss_od + 8 mm", "Derived: base and lid length."),
 ("plate_w", "boss_od + 8 mm", "Derived: base and lid width."),
 ("z_top", "base_t + boss_h", "Derived: height of the boss tops, where the lid sits."),
]
for n, e, cm in D: add("parameters.add", name=n, expression=e, comment=cm)

# base
add("sketch.create", plane="XY", name="Base Outline")
add("sketch.draw.dimensioned", command="sketch.rectangle.center", params={"center": [0, 0], "corner": [20, 8]},
    dimensions={"width": "plate_l", "height": "plate_w"})
add("sketch.finish")
add("solid.extrude", distance="base_t", name="Base", body_name="Base")
# bosses
add("sketch.create", plane="XY", name="Boss Profiles", offset="base_t")
add("sketch.circle.center", center=["-pitch/2", 0], diameter="boss_od")
add("sketch.circle.center", center=["pitch/2", 0], diameter="boss_od")
add("sketch.finish")
add("solid.extrude", sketch="Boss Profiles", distance="boss_h", operation="join", targets=["Base"], name="Bosses")
add("solid.fillet", edges=[[-12 + 4, 0, 3], [12 + 4, 0, 3]], radius="root_r", name="Boss Root Fillets")
# insert hole (left) and pilot hole (right)
add("solid.hole", position=["-pitch/2", 0, "z_top"], diameter="insert_hole_d", depth="insert_hole_depth", type="simple", name="Insert Hole", targets=["Base"])
add("solid.hole", position=["pitch/2", 0, "z_top"], diameter="pilot_d", depth="pilot_depth", type="simple", name="Pilot Hole", targets=["Base"])
# lid with ISO 273 normal clearance holes and ISO 4762 counterbores
add("sketch.create", plane="XY", name="Lid Outline", offset="z_top")
add("sketch.draw.dimensioned", command="sketch.rectangle.center", params={"center": [0, 0], "corner": [20, 8]},
    dimensions={"width": "plate_l", "height": "plate_w"})
add("sketch.finish")
add("solid.extrude", sketch="Lid Outline", distance="lid_t", name="Lid", body_name="Lid")
for side, name in (("-", "Lid Hole Insert Side"), ("", "Lid Hole Pilot Side")):
    add("solid.hole", position=[f"{side}pitch/2", 0, "z_top + lid_t"], clearance="M3", fit="normal", head="ISO 4762",
        head_gap="0.3 mm", name=name, targets=["Lid"])
# heat-set insert, modelled from the maker's table as a plain D1 envelope
add("sketch.create", plane="XY", name="Insert Profile", offset="z_top - insert_len")
add("sketch.circle.center", center=["-pitch/2", 0], diameter="insert_d")
add("sketch.finish")
add("solid.extrude", sketch="Insert Profile", distance="insert_len", name="Insert", body_name="M3 Insert")
add("solid.hole", position=["-pitch/2", 0, "z_top"], diameter="3 mm", type="simple", name="Insert Bore", targets=["M3 Insert"])
# M3 x 10 socket head screws from SolidCraft's ISO 4762 standard parts, seated on each counterbore by a
# rigid joint picked on the clearance bore wall, so they follow the holes when parameters change
add("parts.insert", family="socket_head_cap_screw", size="M3", length=10, at=[[-10.3, 0, 14], [13.7, 0, 14]], name="M3 Screw")
add("body.print_face", body="Base", point=[0, 6, 0])
add("body.print_face", body="Lid", point=[0, 6, 18])
# only the two press fits may overlap: the insert in its hole and the screw threading the pilot
add("inspect.interference", exclude_pairs=[["Base", "M3 Insert", "heat-set insert melts into its hole"],
    ["Base", "Body1 (M3 Screw:2)", "screw cuts its own thread in the pilot hole"]])
json.dump({"commands": c}, open(sys.argv[1] if len(sys.argv) > 1 else "build.json", "w"), indent=1)
