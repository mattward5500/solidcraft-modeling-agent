"""Writes build.json for knob-on-shaft. Edit this, not build.json.

A replacement knob that pushes onto a D-shaft, such as a potentiometer or rotary encoder shaft.
A fluted cylinder with a D-bore from below, a recess that clears the panel nut, and a pointer
groove on top aligned with the shaft's flat. The D is a round bore with a flat key joined back
into it, so no sketch arc ever meets a line at a tangent. The "Knurled shaft" row suppresses the
key for a knurled (splined) shaft.
"""
import json, sys
c = []
def add(cmd, **p): c.append({"command": cmd, "params": p})

P = [
 # shaft
 ("shaft_d", "6 mm", "Shaft diameter. Measure yours; 6 mm is common on hobby potentiometers and encoders. Range 4 to 8 mm.", True),
 ("flat_depth", "1.5 mm", "How much the D-flat takes off the shaft: shaft_d minus the across-flat size. 1.5 mm is a 6 mm shaft with a 4.5 mm flat. Range 0.5 to 2.5 mm.", True),
 ("bore_clear", "0.2 mm", "Clearance of the bore over the shaft, on the diameter and across the flat. Take a snug push fit from fit-test-coupon. Range 0.1 to 0.6 mm.", True),
 ("engage", "8 mm", "Length of shaft inside the knob above the nut recess. Range 6 to 10 mm.", True),
 ("nut_clear_d", "14 mm", "Recess diameter that clears the panel nut and washer. Range 10 to 18 mm.", False),
 ("nut_clear_h", "3 mm", "Recess depth that clears the panel nut. Range 1 to 6 mm.", False),
 # knob
 ("knob_d", "24 mm", "Knob diameter. Range 20 to 40 mm.", True),
 ("knob_h", "16 mm", "Knob height. Range 14 to 25 mm.", True),
 ("flutes", "12", "Number of grip flutes, a whole number. Range 8 to 16.", True),
 ("flute_d", "3 mm", "Flute diameter, centred on the rim. Range 2 to 4 mm.", False),
 ("ptr_w", "1.5 mm", "Pointer groove width. Range 1 to 2.5 mm.", False),
 ("ptr_l", "6 mm", "Pointer groove length. Range 3 to 8 mm.", False),
 ("ptr_d", "1 mm", "Pointer groove depth. Range 0.6 to 2 mm.", False),
 ("ptr_edge", "2 mm", "Pointer groove's outer end to the rim. Range 1.5 to 3 mm.", False),
]
for n, e, cm, f in P:
    if n == "flutes": add("parameters.add", name=n, expression=e, unit="", comment=cm, favorite=f)
    else: add("parameters.add", name=n, expression=e, comment=cm, favorite=f)
D = [
 ("bore_r", "(shaft_d + bore_clear) / 2", "Derived: bore radius."),
 ("flat_y", "bore_r - flat_depth", "Derived: distance from the axis to the bore's flat (the flat faces +Y, toward the pointer)."),
 ("bore_top", "nut_clear_h + engage", "Derived: height of the bore's end above the knob's bottom."),
 ("flute_a", "90 deg + 180 deg / flutes", "Derived: angle of the first flute, half a pitch off +Y so the pointer always sits between flutes."),
]
for n, e, cm in D: add("parameters.add", name=n, expression=e, comment=cm)

add("sketch.create", plane="XY", name="Knob Outline")
add("sketch.circle.center", center=["0 mm", "0 mm"], diameter="knob_d")
add("sketch.finish")
add("solid.extrude", sketch="Knob Outline", distance="knob_h", name="Knob Body", body_name="Knob")

add("sketch.create", plane="XY", name="Grip Flute")
add("sketch.circle.center", center=["knob_d / 2 * cos(flute_a)", "knob_d / 2 * sin(flute_a)"], diameter="flute_d")
add("sketch.finish")
add("solid.extrude", sketch="Grip Flute", distance="knob_h", operation="cut", targets=["Knob"], name="Grip Flute")
add("solid.pattern.circular", features=["Grip Flute"], axis="Z", count="flutes", name="Grip Flutes")

# D-bore: round bore from below, then the flat key joined back in. The key's rectangle runs
# past the bore on three sides into solid knob, so only the segment beyond the flat is added.
add("sketch.create", plane="XY", name="Shaft Bore")
add("sketch.circle.center", center=["0 mm", "0 mm"], radius="bore_r")
add("sketch.finish")
add("solid.extrude", sketch="Shaft Bore", distance="bore_top", operation="cut", targets=["Knob"], name="Shaft Bore")
add("sketch.create", plane="XY", name="Flat Key Outline")
add("sketch.line", closed=True, points=[
    ["-bore_r - 0.5 mm", "flat_y"],
    ["bore_r + 0.5 mm", "flat_y"],
    ["bore_r + 0.5 mm", "bore_r + 0.5 mm"],
    ["-bore_r - 0.5 mm", "bore_r + 0.5 mm"],
])
add("sketch.finish")
add("solid.extrude", sketch="Flat Key Outline", distance="bore_top", operation="join", targets=["Knob"], name="Flat Key")

# Panel nut recess, cut after the key so the key stops at the recess.
add("sketch.create", plane="XY", name="Nut Recess")
add("sketch.circle.center", center=["0 mm", "0 mm"], diameter="nut_clear_d")
add("sketch.finish")
add("solid.extrude", sketch="Nut Recess", distance="nut_clear_h", operation="cut", targets=["Knob"], name="Nut Recess")

# Pointer groove on the top face, along +Y over the shaft's flat.
add("sketch.create", plane="XY", name="Pointer", offset="knob_h")
add("sketch.line", closed=True, points=[
    ["-ptr_w / 2", "knob_d / 2 - ptr_edge - ptr_l"],
    ["ptr_w / 2", "knob_d / 2 - ptr_edge - ptr_l"],
    ["ptr_w / 2", "knob_d / 2 - ptr_edge"],
    ["-ptr_w / 2", "knob_d / 2 - ptr_edge"],
])
add("sketch.finish")
add("solid.extrude", sketch="Pointer", distance="ptr_d", direction="negative", operation="cut", targets=["Knob"], name="Pointer")

# Knurled shaft variant: the same knob with a round bore.
add("config.configure", features=["Flat Key"])
add("config.row", name="Knurled shaft", values={"Flat Key": True})
add("config.activate", row="Default")

add("body.print_face", body="Knob", point=[0, -5, 16])
add("inspect.interference")
json.dump({"commands": c}, open(sys.argv[1] if len(sys.argv) > 1 else "build.json", "w"), indent=1)
