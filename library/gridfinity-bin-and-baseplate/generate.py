"""Writes build.json for gridfinity-bin-and-baseplate. Edit this, not build.json.

A Gridfinity-compatible bin sitting in a Gridfinity-compatible baseplate, both sized in grid
units (42 mm pitch) and the bin's height in height units (7 mm), from the open MIT-licensed
Gridfinity specification. Every profile is a stack of 45 degree tapers and straight walls on one
rounded-rectangle outline, so a taper's corner radius grows or shrinks with its inset and the
fit stays even all round.
"""
import json, sys
c = []
def add(cmd, **p): c.append({"command": cmd, "params": p})

P = [  # driving parameters: name, expression, comment, favorite
 ("grid_x", "2", "Bin size along X in grid units (42 mm each). Whole number. Range 1 to 4.", True),
 ("grid_y", "1", "Bin size along Y in grid units (42 mm each). Whole number. Range 1 to 4.", True),
 ("height_u", "3", "Bin height in height units (7 mm each), stacking lip not included. Whole number. Range 2 to 10.", True),
 ("plate_x", "3", "Baseplate size along X in grid units. Whole number. Range 2 to 6.", True),
 ("plate_y", "2", "Baseplate size along Y in grid units. Whole number. Range 2 to 6.", True),
 ("bin_gap", "0.25 mm", "Clearance per side between a bin's outline and its grid cell. Spec value 0.25 mm; adjust from fit-test-coupon. Range 0.1 to 0.5 mm.", True),
 ("magnet_d", "6.5 mm", "Magnet pocket diameter for 6 x 2 mm disc magnets (press or glue fit). Range 6.1 to 7 mm.", True),
 ("magnet_depth", "2.4 mm", "Magnet pocket depth: magnet thickness plus about two layers. Range 2.1 to 3 mm.", False),
]
for n, e, cm, f in P:
    unit = {"unit": ""} if "mm" not in e else {}  # counts are unitless
    add("parameters.add", name=n, expression=e, comment=cm, favorite=f, **unit)

K = [  # fixed constants of the Gridfinity specification: changing them breaks compatibility
 ("gf_pitch", "42 mm", "Fixed spec constant: grid pitch. Do not change."),
 ("gf_unit_h", "7 mm", "Fixed spec constant: height unit. Do not change."),
 ("gf_cell_r", "4 mm", "Fixed spec constant: corner radius of a grid cell and of the baseplate outline."),
 ("gf_c1", "0.8 mm", "Fixed spec constant: bin base, lower 45 degree chamfer height."),
 ("gf_s1", "1.8 mm", "Fixed spec constant: bin base and baseplate, straight wall height."),
 ("gf_c2", "2.15 mm", "Fixed spec constant: bin base and baseplate, upper 45 degree chamfer height."),
 ("gf_p1", "0.7 mm", "Fixed spec constant: baseplate and stacking lip, lower 45 degree chamfer height."),
 ("gf_l2", "1.9 mm", "Fixed spec constant: stacking lip, upper 45 degree chamfer height."),
 ("gf_mag_off", "13 mm", "Fixed spec constant: magnet pocket centres sit 13 mm from the cell centre on X and Y (26 mm apart, 8 mm in from the cell edge)."),
]
for n, e, cm in K: add("parameters.add", name=n, expression=e, comment=cm)

D = [  # derived
 ("cell0_x", "-(grid_x - 1)*gf_pitch/2", "Derived: X of the bin's first cell centre, so the bin is centred on the origin."),
 ("cell0_y", "-(grid_y - 1)*gf_pitch/2", "Derived: Y of the bin's first cell centre."),
 ("base_h", "gf_c1 + gf_s1 + gf_c2", "Derived: bin base profile height, 4.75 mm."),
 ("plate_h", "gf_p1 + gf_s1 + gf_c2", "Derived: baseplate height, 4.65 mm."),
 ("lip_h", "gf_p1 + gf_s1 + gf_l2", "Derived: stacking lip height, 4.4 mm."),
 ("lip_w", "gf_p1 + gf_l2", "Derived: stacking lip width, 2.6 mm, which is also the bin wall."),
 ("bin_r", "gf_cell_r - bin_gap", "Derived: bin outline corner radius, 3.75 mm at the spec gap."),
 ("foot_in", "bin_gap + gf_c1 + gf_c2", "Derived: inset of a foot's bottom face from its grid cell, per side."),
 ("bin_top", "height_u*gf_unit_h + lip_h", "Derived: height of the bin's lip edge above its bottom."),
 ("pocket_r", "max(bin_r - lip_w, 0.5 mm)", "Derived: corner radius of the bin's inside below the lip."),
]
for n, e, cm in D: add("parameters.add", name=n, expression=e, comment=cm)

def rrect(name, z, x0, y0, x1, y1, r):
    add("sketch.create", plane="XY", name=name, **({"offset": z} if z else {}))
    add("sketch.rectangle.rounded", p0=[x0, y0], p1=[x1, y1], radius=r)
    add("sketch.finish")

def cell_rrect(name, z, inset, r, cx="cell0_x", cy="cell0_y"):
    h = f"gf_pitch/2 - ({inset})"
    rrect(name, z, f"{cx} - ({h})", f"{cy} - ({h})", f"{cx} + ({h})", f"{cy} + ({h})", r)

# ---- bin: one foot on the first cell, three stacked profile features
cell_rrect("Foot Bottom", None, "foot_in", "bin_r - gf_c1 - gf_c2")
add("solid.extrude", sketch="Foot Bottom", distance="gf_c1", taper="45 deg", name="Foot Chamfer", body_name="Bin")
cell_rrect("Foot Wall", "gf_c1", "bin_gap + gf_c2", "bin_r - gf_c2")
add("solid.extrude", sketch="Foot Wall", distance="gf_s1", operation="join", targets=["Bin"], name="Foot Wall")
cell_rrect("Foot Top", "gf_c1 + gf_s1", "bin_gap + gf_c2", "bin_r - gf_c2")
add("solid.extrude", sketch="Foot Top", distance="gf_c2", taper="45 deg", operation="join", targets=["Bin"], name="Foot Flare")
# magnet pockets under the first foot
add("sketch.create", plane="XY", name="Magnet Pockets")
for sx in (-1, 1):
    for sy in (-1, 1):
        add("sketch.circle.center", center=[f"cell0_x {'+' if sx > 0 else '-'} gf_mag_off", f"cell0_y {'+' if sy > 0 else '-'} gf_mag_off"], radius="magnet_d/2")
add("sketch.finish")
add("solid.extrude", sketch="Magnet Pockets", distance="magnet_depth", operation="cut", targets=["Bin"], name="Magnet Pocket Cut")
# repeat the foot and its pockets over every cell
add("solid.pattern.rectangular", features=["Foot Chamfer", "Foot Wall", "Foot Flare", "Magnet Pocket Cut"],
    dir1=[1, 0, 0], count1="grid_x", spacing1="gf_pitch", dir2=[0, 1, 0], count2="grid_y", spacing2="gf_pitch",
    join=True, name="Foot Grid")
# body over all cells, from the top of the feet to the lip edge
rrect("Bin Outline", "base_h", "-grid_x*gf_pitch/2 + bin_gap", "-grid_y*gf_pitch/2 + bin_gap",
      "grid_x*gf_pitch/2 - bin_gap", "grid_y*gf_pitch/2 - bin_gap", "bin_r")
# the feet are 2*bin_gap apart, so the pattern leaves one body per foot: the body joins every one it touches
add("solid.extrude", sketch="Bin Outline", distance="bin_top - base_h", operation="join", all_bodies_touched=True, name="Bin Body")

def bin_rrect(name, z, inset, r):
    rrect(name, z, f"-grid_x*gf_pitch/2 + bin_gap + ({inset})", f"-grid_y*gf_pitch/2 + bin_gap + ({inset})",
          f"grid_x*gf_pitch/2 - bin_gap - ({inset})", f"grid_y*gf_pitch/2 - bin_gap - ({inset})", r)

# stacking lip: the baseplate's socket profile cut into the top, so bins stack on bins.
# The first cutter starts 0.5 mm above the edge and 0.5 mm outside it, so it meets the outline in an edge, not a face.
bin_rrect("Lip Top", "bin_top + 0.5 mm", "-0.5 mm", "bin_r + 0.5 mm")
add("solid.extrude", sketch="Lip Top", distance="gf_l2 + 0.5 mm", direction="negative", taper="-45 deg", operation="cut", targets=["Bin"], name="Lip Chamfer")
bin_rrect("Lip Wall", "bin_top - gf_l2", "gf_l2", "bin_r - gf_l2")
add("solid.extrude", sketch="Lip Wall", distance="gf_s1", direction="negative", operation="cut", targets=["Bin"], name="Lip Wall")
bin_rrect("Lip Bottom", "bin_top - gf_l2 - gf_s1", "gf_l2", "bin_r - gf_l2")
add("solid.extrude", sketch="Lip Bottom", distance="gf_p1", direction="negative", taper="-45 deg", operation="cut", targets=["Bin"], name="Lip Undercut")
bin_rrect("Pocket", "bin_top - lip_h", "lip_w", "pocket_r")
add("solid.extrude", sketch="Pocket", distance="bin_top - lip_h - gf_unit_h", direction="negative", operation="cut", targets=["Bin"], name="Pocket")

# ---- baseplate: block from the bin's first cell corner, sockets cut on every cell
rrect("Plate Outline", None, "cell0_x - gf_pitch/2", "cell0_y - gf_pitch/2",
      "cell0_x - gf_pitch/2 + plate_x*gf_pitch", "cell0_y - gf_pitch/2 + plate_y*gf_pitch", "gf_cell_r")
add("solid.extrude", sketch="Plate Outline", distance="plate_h", name="Plate Block", body_name="Baseplate")
cell_rrect("Socket Top", "plate_h + 0.5 mm", "-0.5 mm", "gf_cell_r + 0.5 mm")
add("solid.extrude", sketch="Socket Top", distance="gf_c2 + 0.5 mm", direction="negative", taper="-45 deg", operation="cut", targets=["Baseplate"], name="Socket Chamfer")
cell_rrect("Socket Wall", "gf_p1 + gf_s1", "gf_c2", "gf_cell_r - gf_c2")
add("solid.extrude", sketch="Socket Wall", distance="gf_s1", direction="negative", operation="cut", targets=["Baseplate"], name="Socket Wall")
cell_rrect("Socket Bottom", "gf_p1", "gf_c2", "gf_cell_r - gf_c2")
add("solid.extrude", sketch="Socket Bottom", distance="gf_p1", direction="negative", taper="-45 deg", operation="cut", targets=["Baseplate"], name="Socket Undercut")
add("solid.pattern.rectangular", features=["Socket Chamfer", "Socket Wall", "Socket Undercut"],
    dir1=[1, 0, 0], count1="plate_x", spacing1="gf_pitch", dir2=[0, 1, 0], count2="plate_y", spacing2="gf_pitch", name="Socket Grid")

add("body.print_face", body="Bin", point=[-21, 0, 0])
add("body.print_face", body="Baseplate", point=[-21 - 19.5, 0, 0])
add("inspect.interference")
json.dump({"commands": c}, open(sys.argv[1] if len(sys.argv) > 1 else "build.json", "w"), indent=1)
