"""Writes build.json for parametric-planter-with-reservoir. Edit this, not build.json.

A self-watering planter of five printed parts and one purchased wick. Everything is axisymmetric about world Z
and starts from half-sections on the YZ plane (sketch x = radius, sketch y = height), so each section is a list
of expression points and stays fully constrained.

  Outer Pot    reservoir: tapered cup, overflow hole
  Inner Pot    planting pot: nests in the outer pot at the same taper, hangs from a flange on the outer rim
  Wick Sleeve  wicking channel: tube dropped through the inner pot floor into the water
  Fill Tower   filler tube with a float window above the rim, dropped through the floor (built on the axis, moved out to fill_x)
  Float        sealed ring-cavity float with a long stem and a flag that shows in the window (same: built on the axis, moved)
  Wick         cotton cord envelope (purchased, assumed size), a reference body

Alignment: the shared taper and nest_gap centre the inner pot; the sleeve and tower are located by holes in the
inner pot floor. Retention: gravity and the soil load, no fasteners.
"""
import json, math, sys
c = []
def add(cmd, **p): c.append({"command": cmd, "params": p})

P = [
 # pot shape
 ("pot_d", "150 mm", "Outside diameter of the outer pot at its rim. Keep tower_room above 2 mm. Range 140 to 200 mm.", True),
 ("pot_h", "120 mm", "Outer pot height. Keep it at least res_h + 70 mm. Range 100 to 200 mm.", True),
 ("taper", "4 deg", "Wall draft from vertical, shared by the outer and inner pot so they nest. Range 0 to 8 deg.", True),
 ("wall", "2.4 mm", "Outer pot wall and floor thickness (6 perimeters of a 0.4 mm line is about 2.4). Range 1.6 to 4 mm.", True),
 ("floor_t", "2.4 mm", "Outer pot floor thickness. Range 1.6 to 4 mm.", False),
 ("res_h", "45 mm", "Reservoir depth: the underside of the inner pot floor above the outer floor. Range 35 to 80 mm.", True),
 # inner pot
 ("ip_wall", "2 mm", "Inner pot wall thickness, measured level. Range 1.6 to 3 mm.", False),
 ("ip_floor", "3.2 mm", "Inner pot floor thickness. Must exceed collar_t + 1.2 mm. Range 2.8 to 5 mm.", False),
 ("flange_t", "3 mm", "Thickness of the flange on the outer rim. Range 2 to 5 mm.", False),
 ("rim_lip", "6 mm", "How far the flange reaches past the outer pot's outside. Range 4 to 12 mm.", False),
 ("nest_gap", "0.4 mm", "Radial gap between the nested pots. Take it from fit-test-coupon (a sliding fit between two cones). Range 0.3 to 1 mm.", True),
 ("plug_clear", "0.3 mm", "Radial clearance of the sleeve and tower in their floor holes. Take it from fit-test-coupon. Range 0.2 to 0.5 mm.", True),
 # wick channel
 ("wick_d", "6 mm", "Diameter of the cotton wick cord. ASSUMPTION: measure the cord you buy. Range 4 to 10 mm.", True),
 ("wick_clear", "0.5 mm", "Radial clearance of the wick in the sleeve bore. Range 0.3 to 1 mm.", False),
 ("sleeve_wall", "2 mm", "Wick sleeve wall thickness. Range 1.6 to 3 mm.", False),
 ("sleeve_foot", "3 mm", "Gap from the outer pot floor to the bottom of the sleeve. Range 2 to 8 mm.", False),
 ("sleeve_rise", "8 mm", "Sleeve height above the inner pot floor, so soil cannot fall in. Range 4 to 20 mm.", False),
 ("collar_w", "4 mm", "Width of the sleeve's seating collar. Range 3 to 6 mm.", False),
 ("collar_t", "1.6 mm", "Depth of the collar recess in the inner pot floor. Range 1.2 to 2 mm.", False),
 ("wick_rise", "25 mm", "Height of the wick above the inner pot floor, buried in the soil. Range 10 to 50 mm.", False),
 # fill tower and float
 ("float_r", "16 mm", "Float disc radius. Sets the tower bore. Keep tower_room above 2 mm. Range 14 to 20 mm.", True),
 ("float_clear", "0.6 mm", "Radial clearance of the float in the tower bore. Take it from fit-test-coupon. Range 0.4 to 1 mm.", True),
 ("float_h", "24 mm", "Float disc height. Range 18 to 32 mm.", False),
 ("shell_t", "1.2 mm", "Wall of the float's sealed cavity (three 0.4 mm perimeters). Range 0.8 to 2 mm.", False),
 ("core_r", "6.8 mm", "Radius of the solid core inside the cavity ring, which keeps the cavity roof bridge to float_r - shell_t - core_r. Range 5 to 10 mm.", False),
 ("stem_d", "4 mm", "Float stem diameter. Range 3 to 6 mm.", False),
 ("flag_r", "8 mm", "Radius of the flag at the stem top. Range 6 to 12 mm.", False),
 ("flag_h", "12 mm", "Flag height, a 45 degree cone plus a short cylinder. Must exceed flag_r - stem_d/2. Range 10 to 16 mm.", False),
 ("petg_rho", "1.27", "ASSUMPTION: PETG density in g/cm3, a typical datasheet value; the float is only as good as this and the cavity seal. Range 1.2 to 1.35.", False),
 ("tube_wall", "2 mm", "Fill tower wall thickness. Range 1.6 to 3 mm.", False),
 ("lip_t", "2.4 mm", "Thickness of the stop plate at the tower foot. Range 1.6 to 4 mm.", False),
 ("stop_w", "6 mm", "How far the foot plate reaches under the float's edge. Range 4 to 8 mm.", False),
 ("foot_gap", "5 mm", "Gap from the outer pot floor to the tower foot. Range 3 to 10 mm.", False),
 ("full_gap", "8 mm", "Distance from the full water line down from the underside of the inner pot floor. Must exceed overflow_d + 3 mm. Range 6 to 15 mm.", True),
 ("tower_gap", "1.5 mm", "Clearance from the tower to the outer pot wall. Range 1 to 4 mm.", False),
 ("guide_h", "12 mm", "Height of the guide ring that the tower passes through and rests on. Range 8 to 20 mm.", False),
 ("guide_w", "3 mm", "Radial width of the guide ring and of the collar resting on it. Range 2.4 to 5 mm.", False),
 ("win_w", "10 mm", "Float window width. Range 6 to 14 mm.", True),
 ("win_rim", "6 mm", "Height of the window's bottom edge above the flange top. Range 4 to 15 mm.", False),
 ("top_margin", "5 mm", "Tower wall left above the window. Range 3 to 10 mm.", False),
 ("overflow_d", "5 mm", "Overflow hole diameter in the outer pot wall. Range 3 to 8 mm.", False),
]
for n, e, cm, f in P:
    add("parameters.add", name=n, expression=e, comment=cm, favorite=f, **({"unit": ""} if n == "petg_rho" else {}))

D = [
 ("ovl", "0.2 mm", "Fixed: overlap of a joined feature into its base."),
 ("r_top", "pot_d / 2", "Derived: outer pot outside radius at the rim."),
 ("r_base", "r_top - pot_h * tan(taper)", "Derived: outer pot outside radius at the bottom."),
 ("r_in_top", "r_top - wall", "Derived: outer pot inside radius at the rim."),
 ("r_in_floor", "r_in_top - (pot_h - floor_t) * tan(taper)", "Derived: outer pot inside radius at the floor."),
 ("z_ipb", "floor_t + res_h", "Derived: height of the underside of the inner pot floor."),
 ("z_ift", "z_ipb + ip_floor", "Derived: height of the top of the inner pot floor."),
 ("z_full", "z_ipb - full_gap", "Derived: full water line."),
 ("r_o_ipb", "r_in_top - (pot_h - z_ipb) * tan(taper) - nest_gap", "Derived: inner pot outside radius at its floor."),
 ("r_o_top", "r_in_top - nest_gap", "Derived: inner pot outside radius at the rim."),
 ("r_flange", "r_top + rim_lip", "Derived: flange outside radius."),
 ("sl_bi", "wick_d / 2 + wick_clear", "Derived: sleeve bore radius."),
 ("sl_ro", "sl_bi + sleeve_wall", "Derived: sleeve outside radius."),
 ("collar_r", "sl_ro + collar_w", "Derived: sleeve collar radius."),
 ("z_sl_bot", "floor_t + sleeve_foot", "Derived: sleeve bottom."),
 ("z_seat", "z_ift - collar_t", "Derived: height of the collar recess floor, where the sleeve collar sits."),
 ("tube_ri", "float_r + float_clear", "Derived: tower bore radius."),
 ("tube_ro", "tube_ri + tube_wall", "Derived: tower outside radius."),
 ("guide_ro", "tube_ro + plug_clear + guide_w", "Derived: guide ring and tower collar radius."),
 ("z_gt", "z_ift + guide_h", "Derived: top of the guide ring, where the tower collar sits."),
 ("fill_x", "min(r_in_top - (pot_h - z_gt) * tan(taper) - nest_gap - ip_wall - guide_ro - tower_gap, r_in_floor - tube_ro - tower_gap)", "Derived: tower axis distance from the pot axis: the smaller of the position that clears the inner pot wall at the guide ring (tower_gap) and the one that clears the outer pot wall at the tower foot."),
 ("tower_room", "fill_x - guide_ro - collar_r", "Derived, for checking: radial gap between the tower collar and the sleeve collar. Keep above 2 mm."),
 ("z_tb", "floor_t + foot_gap", "Derived: tower foot."),
 ("z_empty", "z_tb + lip_t", "Derived: height of the float's underside resting on the foot plate."),
 ("win_z0", "pot_h + flange_t + win_rim", "Derived: bottom edge of the float window."),
 ("float_len", "win_z0 - z_empty + flag_h", "Derived: float length from its underside to the flag top, so the flag sits at the window bottom when the float rests."),
 ("rc_out", "float_r - shell_t", "Derived: outer radius of the float cavity ring."),
 ("cav_h", "float_h - 2 * shell_t", "Derived: float cavity height."),
 ("flag_c", "flag_r - stem_d / 2", "Derived: height of the flag's 45 degree cone."),
 ("stem_len", "float_len - flag_h - float_h", "Derived: stem length between disc and flag."),
 ("float_vol", "pi * float_r^2 * float_h - pi * (rc_out^2 - core_r^2) * cav_h + pi * (stem_d / 2)^2 * stem_len + pi * flag_c / 3 * ((stem_d / 2)^2 + (stem_d / 2) * flag_r + flag_r^2) + pi * flag_r^2 * (flag_h - flag_c)",
  "Derived, for checking: float solid volume in mm3 (disc less the sealed ring cavity, stem, flag)."),
 ("float_draft", "petg_rho * float_vol / (pi * float_r^2)", "Derived, for checking: depth the float disc sinks to carry its own weight, mass = petg_rho * float_vol, ignoring the stem. Must stay below float_h."),
 ("float_rise", "z_full - z_empty - float_draft", "Derived, for checking: how far the float rises between its resting level and a full reservoir. Must be positive; below it the flag shows empty."),
 ("win_z1", "win_z0 + flag_h + float_rise", "Derived: top edge of the float window."),
 ("z_tt", "win_z1 + top_margin", "Derived: tower top."),
 ("ovf_z", "z_full + overflow_d / 2 + 1 mm", "Derived: overflow hole axis height, its bottom 1 mm above the full line."),
]
for n, e, cm in D: add("parameters.add", name=n, expression=e, comment=cm)
Z0 = "0 mm + 0 * pot_d"

def section(name, pts, plane="YZ"):
    add("sketch.create", plane=plane, name=name)
    add("sketch.line", points=[[x, y] for x, y in pts], closed=True)
    add("sketch.finish")

def rin(z): return f"r_in_top - (pot_h - ({z})) * tan(taper)"

# ---- Outer Pot
section("Outer Pot Section", [
 (Z0, Z0), ("r_base", Z0), ("r_top", "pot_h"), ("r_in_top", "pot_h"), ("r_in_floor", "floor_t"), (Z0, "floor_t")])
add("solid.revolve", sketch="Outer Pot Section", axis="Z", angle="360 deg", name="Outer Pot Body", body_name="Outer Pot")
# overflow hole through the -Y wall (sketch on XZ: sketch y = -world Z)
add("sketch.create", plane="XZ", name="Overflow Sketch", offset="-pot_d / 4")
add("sketch.circle.center", center=[Z0, "-ovf_z"], diameter="overflow_d")
add("sketch.finish")
add("solid.extrude", sketch="Overflow Sketch", distance="pot_d / 2", direction="negative", operation="cut", targets=["Outer Pot"], name="Overflow Hole")

# ---- Inner Pot: nested at the same taper, flange on the rim, flat floor so it prints floor down
section("Inner Pot Section", [
 (Z0, "z_ipb"), ("r_o_ipb", "z_ipb"), ("r_o_top", "pot_h"), ("r_flange", "pot_h"), ("r_flange", "pot_h + flange_t"),
 ("r_o_top - ip_wall", "pot_h + flange_t"), (f"r_o_ipb - ip_wall", "z_ift"), (Z0, "z_ift")])
add("solid.revolve", sketch="Inner Pot Section", axis="Z", angle="360 deg", name="Inner Pot Body", body_name="Inner Pot")
# guide ring for the tower, joined to the floor, then the tower hole through ring and floor
add("sketch.create", plane="XY", name="Guide Ring Sketch", offset="z_ift - ovl")
add("sketch.circle.center", center=["fill_x", Z0 + " + 0 * fill_x"], diameter="2 * guide_ro")
add("sketch.finish")
add("solid.extrude", sketch="Guide Ring Sketch", distance="guide_h + ovl", operation="join", targets=["Inner Pot"], name="Guide Ring")
add("sketch.create", plane="XY", name="Tower Hole Sketch", offset="z_ipb - 1 mm")
add("sketch.circle.center", center=["fill_x", Z0 + " + 0 * fill_x"], diameter="2 * (tube_ro + plug_clear)")
add("sketch.finish")
add("solid.extrude", sketch="Tower Hole Sketch", distance="ip_floor + guide_h + 2 mm", operation="cut", targets=["Inner Pot"], name="Tower Hole")
# sleeve hole and collar recess in the centre of the floor
add("sketch.create", plane="XY", name="Sleeve Hole Sketch", offset="z_ipb - 1 mm")
add("sketch.circle.center", center=[Z0, Z0], diameter="2 * (sl_ro + plug_clear)")
add("sketch.finish")
add("solid.extrude", sketch="Sleeve Hole Sketch", distance="ip_floor + 2 mm", operation="cut", targets=["Inner Pot"], name="Sleeve Hole")
add("sketch.create", plane="XY", name="Collar Recess Sketch", offset="z_seat")
add("sketch.circle.center", center=[Z0, Z0], diameter="2 * (collar_r + plug_clear)")
add("sketch.finish")
add("solid.extrude", sketch="Collar Recess Sketch", distance="collar_t + 1 mm", operation="cut", targets=["Inner Pot"], name="Collar Recess")

# ---- Wick Sleeve: tube, 45 degree collar cone on top (prints top end down), flat seat underneath
section("Sleeve Section", [
 ("sl_bi", "z_sl_bot"), ("sl_ro", "z_sl_bot"), ("sl_ro", "z_seat"), ("collar_r", "z_seat"), ("collar_r", "z_seat + 0.8 mm"),
 ("sl_ro", "z_seat + 0.8 mm + collar_w"), ("sl_ro", "z_ift + sleeve_rise"), ("sl_bi", "z_ift + sleeve_rise")])
add("solid.revolve", sketch="Sleeve Section", axis="Z", angle="360 deg", name="Sleeve Body", body_name="Wick Sleeve")

# ---- Fill Tower on the axis: tube, collar seat on the guide ring, foot plate with the float stop, window
section("Tower Section", [
 ("float_r - stop_w", "z_tb"), ("tube_ro", "z_tb"), ("tube_ro", "z_gt"), ("guide_ro", "z_gt"), ("guide_ro", "z_gt + 0.8 mm"),
 ("tube_ro", "z_gt + 0.8 mm + guide_ro - tube_ro"), ("tube_ro", "z_tt"), ("tube_ri", "z_tt"), ("tube_ri", "z_empty"),
 ("float_r - stop_w", "z_empty")])
add("solid.revolve", sketch="Tower Section", axis="Z", angle="360 deg", name="Tower Body", body_name="Fill Tower")
add("sketch.create", plane="YZ", name="Window Sketch")
add("sketch.rectangle.two_point", p0=["-win_w / 2", "win_z0"], p1=["win_w / 2", "win_z1"])
add("sketch.finish")
add("solid.extrude", sketch="Window Sketch", distance="tube_ro + 2 mm", operation="cut", targets=["Fill Tower"], name="Float Window")
add("solid.move", bodies=["Fill Tower"], translate=["fill_x", "0 mm", "0 mm"], name="Place Tower")

# ---- Float on the axis: disc with a sealed ring cavity, long stem, flag with a 45 degree underside
section("Float Section", [
 (Z0, "z_empty"), ("float_r", "z_empty"), ("float_r", "z_empty + float_h"), ("stem_d / 2", "z_empty + float_h"),
 ("stem_d / 2", "z_empty + float_len - flag_h"), ("flag_r", "z_empty + float_len - flag_h + flag_c"),
 ("flag_r", "z_empty + float_len"), (Z0, "z_empty + float_len")])
add("solid.revolve", sketch="Float Section", axis="Z", angle="360 deg", name="Float Body", body_name="Float")
section("Float Cavity Section", [
 ("core_r", "z_empty + shell_t"), ("rc_out", "z_empty + shell_t"), ("rc_out", "z_empty + float_h - shell_t"),
 ("core_r", "z_empty + float_h - shell_t")])
add("solid.revolve", sketch="Float Cavity Section", axis="Z", angle="360 deg", operation="cut", targets=["Float"], name="Float Cavity")
add("solid.move", bodies=["Float"], translate=["fill_x", "0 mm", "0 mm"], name="Place Float")

# ---- Wick: purchased cord, envelope only
section("Wick Section", [
 (Z0, "floor_t + 1 mm"), ("wick_d / 2", "floor_t + 1 mm"), ("wick_d / 2", "z_ift + wick_rise"), (Z0, "z_ift + wick_rise")])
add("solid.revolve", sketch="Wick Section", axis="Z", angle="360 deg", name="Wick Body", body_name="Wick")

add("body.print_face", body="Outer Pot", point=[0, 0, 0])
add("body.print_face", body="Inner Pot", point=[0, 0, 47.4])
add("inspect.interference")
out = sys.argv[1] if len(sys.argv) > 1 else "build.json"
json.dump({"commands": c}, open(out, "w"), indent=1)

# exploded preview: the same build with every part pulled out along its own assembly path
x = [k for k in c if k["command"] != "inspect.interference"]
def mv(body, t): x.append({"command": "solid.move", "params": {"bodies": [body], "translate": t, "name": "Explode " + body}})
mv("Inner Pot", [0, 0, 70])
mv("Wick Sleeve", [0, 0, 150])
mv("Wick", [0, 0, 240])
mv("Fill Tower", [120, 0, 70])
mv("Float", [190, 0, 70])
json.dump({"commands": x}, open(out.replace("build.json", "exploded-build.json"), "w"), indent=1)
