"""Writes build.json for filament-spool-holder. Edit this, not build.json.

A stand for one filament spool: a base plate with two uprights, each with a U-shaped cradle at
the top, and a separate tube axle that lies in the cradles. The spool slides onto the tube and
turns on it; lift the tube out to change spools. The axle runs along X, centred on X = 0 and
Y = 0, at height axle_z; the base's underside is Z = 0.
"""
import json, sys
c = []
def add(cmd, **p): c.append({"command": cmd, "params": p})

P = [
 ("bore_d", "52.1 mm", "Spool centre hole diameter. Default: 3DFuel 1 kg spool. Range 52 to 58 mm, the 1 kg bores Snapmaker lists.", True),
 ("spool_w", "68 mm", "Spool outside width. Default: 3DFuel 1 kg spool. Range 50 to 70 mm, the widths Snapmaker lists.", True),
 ("flange_d", "200 mm", "Spool flange (outside) diameter; sets the axle height. Default: 3DFuel 1 kg spool. Range 190 to 210 mm.", True),
 ("spool_clear", "2 mm", "Diametral clearance of the spool's bore on the axle, so it turns freely. Range 1 to 4 mm.", True),
 ("cradle_clear", "0.4 mm", "Diametral clearance of the axle in the cradles. Take it from fit-test-coupon: a hole that slides freely. Range 0.2 to 0.6 mm.", False),
 ("gap", "5 mm", "Gap between each spool face and an upright. Range 3 to 10 mm.", False),
 ("floor_gap", "10 mm", "Gap under the spool's flange. Range 5 to 20 mm.", False),
 ("up_t", "6 mm", "Upright thickness. Range 5 to 10 mm.", False),
 ("base_t", "5 mm", "Base plate thickness. Range 4 to 8 mm.", False),
 ("axle_wall", "3 mm", "Axle tube wall. Range 2 to 4 mm.", False),
 ("side", "8 mm", "Upright material each side of the cradle. Range 6 to 12 mm.", False),
]
for n, e, cm, f in P: add("parameters.add", name=n, expression=e, comment=cm, favorite=f)
D = [
 ("axle_od", "bore_d - spool_clear", "Derived: axle tube outside diameter."),
 ("axle_id", "axle_od - 2*axle_wall", "Derived: axle tube bore."),
 ("n_w", "axle_od + cradle_clear", "Derived: cradle width and diameter."),
 ("axle_z", "base_t + flange_d/2 + floor_gap", "Derived: axle centre height."),
 ("up_top", "axle_z + n_w/2", "Derived: top of the uprights."),
 ("up_w", "n_w + 2*side", "Derived: upright width across Y."),
 ("x_in", "spool_w/2 + gap", "Derived: X of each upright's inner face."),
 ("axle_len", "2*(x_in + up_t + 3 mm)", "Derived: axle length, 3 mm past each upright."),
 ("base_y", "0.6*flange_d", "Derived: base depth across Y, for stability."),
]
for n, e, cm in D: add("parameters.add", name=n, expression=e, comment=cm)

# Base plate under both uprights
add("sketch.create", plane="XY", name="Base Outline")
add("sketch.line", closed=True, points=[["-(x_in + up_t)", "-base_y/2"], ["x_in + up_t", "-base_y/2"], ["x_in + up_t", "base_y/2"], ["-(x_in + up_t)", "base_y/2"]])
add("sketch.finish")
add("solid.extrude", sketch="Base Outline", distance="base_t", name="Base", body_name="Stand")
# Uprights on YZ (sketch x = world Y, sketch y = world Z), one each side of the spool
for side, off in (("Right", "x_in"), ("Left", "-(x_in + up_t)")):
    add("sketch.create", plane="YZ", name=f"Upright {side} Profile", offset=off)
    add("sketch.line", closed=True, points=[["-up_w/2", "base_t"], ["up_w/2", "base_t"], ["up_w/2", "up_top"], ["-up_w/2", "up_top"]])
    add("sketch.finish")
    add("solid.extrude", sketch=f"Upright {side} Profile", distance="up_t", operation="join", targets=["Stand"], name=f"Upright {side}")
# Cradles: a U from the top of both uprights, its round bottom centred on the axle
add("sketch.create", plane="YZ", name="Cradle Outline")
add("sketch.circle.center", center=["0 mm", "axle_z"], diameter="n_w")
add("sketch.line", closed=True, points=[["-n_w/2", "axle_z"], ["n_w/2", "axle_z"], ["n_w/2", "up_top + 1 mm"], ["-n_w/2", "up_top + 1 mm"]])
add("sketch.finish")
add("solid.extrude", sketch="Cradle Outline", distance="axle_len + 10 mm", direction="symmetric", operation="cut", targets=["Stand"], profiles="all", name="Cradles")
# Axle: a tube lying in the cradles
add("sketch.create", plane="YZ", name="Axle Section", offset="-axle_len/2")
add("sketch.circle.center", center=["0 mm", "axle_z"], diameter="axle_od")
add("sketch.circle.center", center=["0 mm", "axle_z"], diameter="axle_id")
add("sketch.finish")
add("solid.extrude", sketch="Axle Section", distance="axle_len", name="Axle", body_name="Axle")
# the stand prints on its base; the axle prints standing on one end
add("body.print_face", body="Stand", point=[0, 0, 0])
add("body.print_face", body="Axle", point=[-48, 0, 138.55])
add("inspect.interference")
json.dump({"commands": c}, open(sys.argv[1] if len(sys.argv) > 1 else "build.json", "w"), indent=1)
