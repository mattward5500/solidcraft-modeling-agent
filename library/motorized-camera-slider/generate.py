"""Writes build.json, exploded-build.json and the subassembly scripts for motorized-camera-slider. Edit this, not those.

A belt-driven camera slider on one 2020 extrusion: an MGN12 rail screwed to the extrusion's top slot, a printed
carriage on its MGN12H block with a belt clamp and a captive 1/4-20 nut, a NEMA 17 with a GT2 20 tooth pulley under
a motor mount at one end, and a 608 bearing idler under a cap at the other. Both mounts hold the extrusion by its
bottom slot with M3 screws into slot nuts (as extrusion-corner-bracket) and stand on their own feet.

The motor end is the datum: X = 0 at the extrusion's motor end. Everything about the motor interface is placed from
there, so changing `travel` lengthens the extrusion, the rail and the belt and moves only the idler end.

World frame: X along the extrusion from its motor end; Y across it, +Y towards the belt; Z up, Z = 0 at the
extrusion's top face (the rail's underside).
"""
import json, sys, os

c = []
SUB = {"carriage": [], "motor-end": [], "idler-end": []}
cur = [None]
PARAMS = []
def add(cmd, **p):
    k = {"command": cmd, "params": p}; c.append(k)
    if cur[0]: SUB[cur[0]].append(k)
def par(n, e, cm, **kw):
    k = {"command": "parameters.add", "params": dict(name=n, expression=e, comment=cm, **kw)}; c.append(k); PARAMS.append(k)

P = [
 ("travel", "400 mm", "Carriage travel. The extrusion and rail are travel + 2*x0 long. Range 200 to 800 mm.", True),
 ("carriage_pos", "0.5", "Where the carriage sits along its travel, 0 at the motor end to 1 at the idler end. Range 0 to 1.", True),
 ("carr_l", "60 mm", "Carriage length along the rail. Range 50 to 80 mm.", True),
 ("carr_t", "8 mm", "Carriage plate thickness: holds the 1/4-20 nut. Range 8 to 10 mm.", False),
 ("carr_hw", "20 mm", "Carriage half-width; its +Y edge carries the belt clamp. Range 20 to 26 mm.", False),
 ("clamp_l", "30 mm", "Belt clamp length along X. Range 20 to 40 mm.", False),
 ("belt_clear", "0.2 mm", "Gap round the belt in the clamp's channel. Range 0.1 to 0.4 mm.", True),
 ("plate_t", "4 mm", "Mount plate thickness under the motor and idler. Range 4 to 6 mm.", True),
 ("leg_l", "30 mm", "Length of each mount under the extrusion. Range 25 to 40 mm.", False),
 ("foot_t", "4 mm", "Foot wall thickness. Range 3 to 6 mm.", False),
 ("motor_gap", "3 mm", "Gap from the motor body to the extrusion's end. Range 2 to 6 mm.", False),
 ("idler_gap", "3 mm", "Gap from the idler pedestal to the extrusion's end. Range 2 to 6 mm.", False),
 ("cap_t", "3 mm", "Idler cap thickness. Range 3 to 4 mm.", False),
 ("bearing_gap", "0.3 mm", "Axial gap each side of the 608 between its flanges. Range 0.2 to 0.5 mm.", True),
 ("axle_clear", "0.05 mm", "Radial gap between the printed axle and the 608's bore. Range 0 to 0.15 mm.", False),
 ("nut_clear", "0.15 mm", "Gap per flat round the 1/4-20 nut. Range 0.1 to 0.3 mm.", False),
 ("cb_depth", "3.3 mm", "Counterbore depth for the M3 heads in the carriage: an M3 x 8 then reaches 3.3 mm into the block's 3.5 mm thread. Range 3.3 to 4 mm.", False),
]
for n, e, cm, f in P: par(n, e, cm, favorite=f, **({"unit": ""} if n == "carriage_pos" else {}))
for n, e, cm in [
 ("ext_s", "20 mm", "2020 extrusion size (MISUMI 5 series, as extrusion-corner-bracket)."),
 ("rail_w", "12 mm", "MGN12 rail width WR (HIWIN MGN12H listing)."), ("rail_h", "8 mm", "MGN12 rail height HR."),
 ("blk_h", "13 mm", "Assembly height H, rail bottom to block top (MGN12H)."), ("blk_h1", "3 mm", "Block bottom above the rail bottom, H1 (MGN12H)."),
 ("blk_w", "27 mm", "Block width W (MGN12H)."), ("blk_l", "47.6 mm", "Block length L (MGN12H)."), ("blk_b", "20 mm", "Block hole spacing across, B (MGN12H)."),
 ("blk_c", "20 mm", "Block hole spacing along, C (MGN12H)."),
 ("motor_s", "42 mm", "NEMA 17 body (Adafruit 324: 42 mm square)."), ("motor_hole_p", "31 mm", "Motor hole square, M3 (Adafruit 324)."),
 ("motor_len", "34 mm", "Motor body length (assumed: not on the listing)."), ("boss_d", "22 mm", "Motor pilot boss diameter (NEMA 17, assumed)."),
 ("shaft_d", "5 mm", "Motor shaft, 5 mm x 24 mm (Adafruit 324)."), ("shaft_l", "24 mm", "Motor shaft length (Adafruit 324)."),
 ("pulley_d", "16 mm", "GT2 20 tooth pulley outer edge (Adafruit 1251)."), ("pulley_l", "16 mm", "GT2 pulley length (Adafruit 1251)."),
 ("pulley_pd", "12.732 mm", "GT2 20 tooth pitch diameter: 20 x 2 mm / pi."),
 ("teeth_up", "11.25 mm", "Pulley's tooth band centre above its lower end (assumed: hub below, teeth and flanges above)."),
 ("belt_w", "6 mm", "GT2 belt width (6 mm belt, Adafruit 1251)."), ("belt_t", "1.38 mm", "GT2 belt thickness (assumed)."),
 ("brg_od", "22 mm", "608 outer diameter (hardware/INVENTORY.md)."), ("brg_id", "8 mm", "608 bore."), ("brg_w", "7 mm", "608 width."),
 ("brg_d1", "11.2 mm", "608 inner ring shoulder (hardware/INVENTORY.md): spacers stay inside it."),
 ("nut_af", "11.1125 mm", "1/4-20 nut across flats (hardware/INVENTORY.md)."), ("nut_t", "5.556 mm", "1/4-20 nut thickness."),
 ("ins_hole", "4.0 mm", "M3 insert hole (hardware/INVENTORY.md)."), ("ins_len", "5.7 mm", "M3 insert length."), ("clear_d", "3.4 mm", "M3 clearance, normal (ISO 273)."),
 ("head_d", "5.5 mm", "M3 ISO 4762 head diameter."),
]: par(n, e, "Fixed constant: " + cm)

D = [
 ("x0", "blk_l/2 + 2 mm", "Carriage centre at the motor end of its travel: the block stays 2 mm inside the rail."),
 ("ext_l", "travel + 2*x0", "Extrusion and rail length."),
 ("cx", "x0 + carriage_pos*travel", "Carriage centre X."),
 ("z_b", "-ext_s/2", "Belt plane: the middle of the extrusion's side."),
 ("ys", "ext_s/2 + 6 mm", "Belt's inner strand, the one the carriage clamps."),
 ("y_p", "ys + pulley_pd/2", "Pulley axis Y."), ("x_m", "-(motor_s/2 + motor_gap)", "Pulley and motor axis X."),
 ("z_mf", "z_b - teeth_up - 0.5 mm - plate_t", "Motor's front face (the mount plate's underside)."),
 ("z_pl", "z_mf + plate_t", "Mount plate top."), ("z_foot", "z_mf - motor_len - 2 mm", "Feet: 2 mm under the motor."),
 ("y_i", "ys + brg_od/2", "Idler axis Y: the 608's near side on the inner strand."),
 ("x_i", "ext_l + idler_gap + brg_od/2 + 3 mm", "Idler axis X."),
 ("ped_d", "brg_od + 6 mm", "Idler flange diameter: 3 mm of flange round the bearing."),
 ("z_bb", "z_b - brg_w/2", "608 bottom."), ("z_bt", "z_b + brg_w/2", "608 top."),
 ("z_cap", "z_bt + bearing_gap", "Idler cap underside."),
 ("pil_x", "x_i + ped_d/2 + 4 mm", "Idler cap pillars X, beyond the bearing."), ("pil_dy", "8 mm", "Idler cap pillars either side of the idler axis."),
 ("pil_d", "ins_hole + 4 mm", "Idler cap pillar diameter."),
 ("mm_xn", "x_m - motor_s/2 - 1 mm - foot_t", "Motor mount -X end."), ("mm_yn", "-ext_s/2 - 2 mm", "Mount -Y edge."), ("mm_yp", "y_p + motor_s/2 + 2 mm", "Motor mount +Y edge."),
 ("im_xp", "pil_x + pil_d/2 + 2 mm", "Idler mount +X end."), ("im_yp", "y_i + ped_d/2 + 2 mm", "Idler mount +Y edge."),
 ("leg_s1", "8 mm", "First slot screw from the extrusion's end."), ("leg_s2", "leg_l - 8 mm", "Second slot screw from the extrusion's end."),
 ("clamp_y0", "ext_s/2 + 4 mm", "Belt clamp's inner face: clear of the extrusion and the MGN12H block (13.5 mm)."),
 ("clamp_y1", "carr_hw", "Belt clamp's outer face."),
]
for n, e, cm in D: par(n, e, "Derived: " + cm)

def sk(name, z=None, plane="XY"): add("sketch.create", plane=plane, name=name, **({"offset": z} if z else {}))
def box(x0, x1, y0, y1): add("sketch.rectangle.two_point", p0=[x0, y0], p1=[x1, y1])
def rect(cx, cy, w, h): add("sketch.rectangle.two_point", p0=[f"({cx}) - ({w})/2", f"({cy}) - ({h})/2"], p1=[f"({cx}) + ({w})/2", f"({cy}) + ({h})/2"])
def circ(cx, cy, d): add("sketch.circle.center", center=[cx, cy], diameter=d)

# ============ carriage ==================================================================================
cur[0] = "carriage"
sk("Carriage Plate", "blk_h"); box("cx - carr_l/2", "cx + carr_l/2", "-carr_hw", "carr_hw"); add("sketch.finish")
add("solid.extrude", sketch="Carriage Plate", distance="carr_t", name="Carriage Plate", body_name="Carriage")
sk("Belt Clamp", "blk_h"); box("cx - clamp_l/2", "cx + clamp_l/2", "clamp_y0", "clamp_y1"); add("sketch.finish")
add("solid.extrude", sketch="Belt Clamp", distance="blk_h - (z_b - belt_w/2 - 2 mm)", direction="negative", operation="join", targets=["Carriage"], name="Belt Clamp")
# belt channel along X through the clamp, at the inner strand
sk("Belt Channel", "cx - clamp_l/2 - 1 mm", "YZ"); rect("ys", "z_b", "belt_t + 2*belt_clear", "belt_w + 2*belt_clear"); add("sketch.finish")
add("solid.extrude", sketch="Belt Channel", distance="clamp_l + 2 mm", operation="cut", targets=["Carriage"], name="Belt Channel")
for i, (sx, sy) in enumerate([(a, b) for a in "-+" for b in "-+"]):
    add("solid.hole", position=[f"cx {sx} blk_c/2", f"{sy}blk_b/2" if sy == "-" else "blk_b/2", "blk_h + carr_t"], diameter="clear_d", depth="carr_t", type="counterbore",
        cb_diameter="head_d + 0.6 mm", cb_depth="cb_depth", name=f"Block Screw Hole {i+1}", targets=["Carriage"])
HR = "(nut_af/2 + nut_clear)"
sk("Nut Pocket", "blk_h")
add("sketch.line", closed=True, points=[[f"cx + 2*{HR}/sqrt(3)", "0 mm"], [f"cx + {HR}/sqrt(3)", HR], [f"cx - {HR}/sqrt(3)", HR],
                                       [f"cx - 2*{HR}/sqrt(3)", "0 mm"], [f"cx - {HR}/sqrt(3)", f"-{HR}"], [f"cx + {HR}/sqrt(3)", f"-{HR}"]])
add("sketch.finish")
add("solid.extrude", sketch="Nut Pocket", distance="nut_t + 0.3 mm", operation="cut", targets=["Carriage"], name="Nut Pocket")
add("solid.hole", position=["cx", "0 mm", "blk_h + carr_t"], diameter="6.6 mm", depth="carr_t", type="simple", name="Camera Screw Hole", targets=["Carriage"])

# ============ motor end =================================================================================
cur[0] = "motor-end"
sk("Motor Plate", "z_mf"); box("mm_xn", "leg_l", "mm_yn", "mm_yp"); add("sketch.finish")
add("solid.extrude", sketch="Motor Plate", distance="plate_t", name="Motor Plate", body_name="Motor Mount")
sk("Motor Saddle", "z_pl"); box("0 mm", "leg_l", "mm_yn", "-mm_yn"); add("sketch.finish")
add("solid.extrude", sketch="Motor Saddle", distance="-ext_s - z_pl", operation="join", targets=["Motor Mount"], name="Motor Saddle")
sk("Motor Feet", "z_foot"); box("mm_xn", "mm_xn + foot_t", "mm_yn", "mm_yp"); box("leg_l - foot_t", "leg_l", "mm_yn", "mm_yp"); add("sketch.finish")
add("solid.extrude", sketch="Motor Feet", distance="z_mf - z_foot", operation="join", targets=["Motor Mount"], name="Motor Feet")
sk("Motor Boss Hole", "z_pl"); circ("x_m", "y_p", "boss_d + 0.4 mm"); add("sketch.finish")
add("solid.extrude", sketch="Motor Boss Hole", distance="plate_t", direction="negative", operation="cut", targets=["Motor Mount"], name="Motor Boss Hole")
for i, (sx, sy) in enumerate([(a, b) for a in "-+" for b in "-+"]):
    add("solid.hole", position=[f"x_m {sx} motor_hole_p/2", f"y_p {sy} motor_hole_p/2", "z_pl"], diameter="clear_d", depth="plate_t", type="simple",
        name=f"Motor Screw Hole {i+1}", targets=["Motor Mount"])
for i, x in enumerate(("leg_s1", "leg_s2")):
    add("solid.hole", position=[x, "0 mm", "z_mf"], diameter="clear_d", depth="-ext_s - z_mf", type="simple", direction=[0, 0, 1], name=f"Motor Slot Screw Hole {i+1}", targets=["Motor Mount"])

# ============ idler end =================================================================================
cur[0] = "idler-end"
sk("Idler Plate", "z_mf"); box("ext_l - leg_l", "im_xp", "mm_yn", "im_yp"); add("sketch.finish")
add("solid.extrude", sketch="Idler Plate", distance="plate_t", name="Idler Plate", body_name="Idler Mount")
sk("Idler Saddle", "z_pl"); box("ext_l - leg_l", "ext_l", "mm_yn", "-mm_yn"); add("sketch.finish")
add("solid.extrude", sketch="Idler Saddle", distance="-ext_s - z_pl", operation="join", targets=["Idler Mount"], name="Idler Saddle")
sk("Idler Feet", "z_foot"); box("ext_l - leg_l", "ext_l - leg_l + foot_t", "mm_yn", "im_yp"); box("im_xp - foot_t", "im_xp", "mm_yn", "im_yp"); add("sketch.finish")
add("solid.extrude", sketch="Idler Feet", distance="z_mf - z_foot", operation="join", targets=["Idler Mount"], name="Idler Feet")
sk("Idler Pedestal", "z_pl"); circ("x_i", "y_i", "ped_d"); add("sketch.finish")
add("solid.extrude", sketch="Idler Pedestal", distance="z_bb - bearing_gap - z_pl", operation="join", targets=["Idler Mount"], name="Idler Pedestal")
sk("Inner Race Spacer", "z_bb - bearing_gap"); circ("x_i", "y_i", "brg_id + 2 mm"); add("sketch.finish")
add("solid.extrude", sketch="Inner Race Spacer", distance="bearing_gap", operation="join", targets=["Idler Mount"], name="Inner Race Spacer")
sk("Idler Axle", "z_bb"); circ("x_i", "y_i", "brg_id - 2*axle_clear"); add("sketch.finish")
add("solid.extrude", sketch="Idler Axle", distance="brg_w + bearing_gap + cap_t/2", operation="join", targets=["Idler Mount"], name="Idler Axle")
sk("Cap Pillars", "z_pl"); circ("pil_x", "y_i - pil_dy", "pil_d"); circ("pil_x", "y_i + pil_dy", "pil_d"); add("sketch.finish")
add("solid.extrude", sketch="Cap Pillars", distance="z_cap - z_pl", operation="join", targets=["Idler Mount"], name="Cap Pillars")
for i, s in enumerate("-+"):
    add("solid.hole", position=["pil_x", f"y_i {s} pil_dy", "z_cap"], diameter="ins_hole", depth="ins_len + 0.5 mm", type="simple", name=f"Cap Insert Hole {i+1}", targets=["Idler Mount"])
for i, x in enumerate(("ext_l - leg_s1", "ext_l - leg_s2")):
    add("solid.hole", position=[x, "0 mm", "z_mf"], diameter="clear_d", depth="-ext_s - z_mf", type="simple", direction=[0, 0, 1], name=f"Idler Slot Screw Hole {i+1}", targets=["Idler Mount"])
# Idler Cap: the top flange over the 608, with an inner race spacer and the axle's top in its bore, screwed to the pillars
sk("Cap Plate", "z_cap"); box("x_i - ped_d/2", "pil_x + pil_d/2", "y_i - ped_d/2", "y_i + ped_d/2"); add("sketch.finish")
add("solid.extrude", sketch="Cap Plate", distance="cap_t", name="Cap Plate", body_name="Idler Cap")
sk("Cap Spacer", "z_cap"); circ("x_i", "y_i", "brg_id + 2 mm"); add("sketch.finish")
add("solid.extrude", sketch="Cap Spacer", distance="bearing_gap", direction="negative", operation="join", targets=["Idler Cap"], name="Cap Spacer")
add("solid.hole", position=["x_i", "y_i", "z_cap + cap_t"], diameter="brg_id + 0.2 mm", depth="cap_t + bearing_gap", type="simple", name="Cap Axle Bore", targets=["Idler Cap"])
for i, s in enumerate("-+"):
    add("solid.hole", position=["pil_x", f"y_i {s} pil_dy", "z_cap + cap_t"], diameter="clear_d", depth="cap_t", type="simple", name=f"Cap Screw Hole {i+1}", targets=["Idler Cap"])
cur[0] = None

add("body.print_face", body="Carriage", point=[245, -15, 21])      # top, printed upside down
add("body.print_face", body="Motor Mount", point=[-48, 0, -61.75])  # feet
add("body.print_face", body="Idler Mount", point=[423.6, 0, -61.75])
add("body.print_face", body="Idler Cap", point=[490, 30, -2.2])      # top
add("inspect.interference")
out = sys.argv[1] if len(sys.argv) > 1 else "build.json"
here = os.path.dirname(os.path.abspath(out))
json.dump({"commands": c}, open(out, "w"), indent=1)
x = [k for k in c if k["command"] != "inspect.interference"]
def mv(bodies, t): x.append({"command": "solid.move", "params": {"bodies": bodies, "translate": t, "name": "Explode " + bodies[0]}})
# for the preview only: a 200 mm travel, and the extrusion and rail drawn in for context (not parts of the entry)
x.append({"command": "parameters.change", "params": {"name": "travel", "expression": "200 mm"}})
for nm, z0, h, w in (("Context Extrusion", "-ext_s", "ext_s", "ext_s"), ("Context Rail", "0 mm", "rail_h", "rail_w")):
    x += [{"command": "sketch.create", "params": {"plane": "XY", "name": nm, "offset": z0}},
          {"command": "sketch.rectangle.two_point", "params": {"p0": ["0 mm", f"-{w}/2"], "p1": ["ext_l", f"{w}/2"]}},
          {"command": "sketch.finish", "params": {}},
          {"command": "solid.extrude", "params": {"sketch": nm, "distance": h, "name": nm, "body_name": nm}}]
mv(["Carriage"], [0, 0, 40]); mv(["Motor Mount"], [-40, 0, -20]); mv(["Idler Mount"], [40, 0, -20]); mv(["Idler Cap"], [40, 0, 20])
json.dump({"commands": x}, open(out.replace("build.json", "exploded-build.json"), "w"), indent=1)
os.makedirs(os.path.join(here, "subassemblies"), exist_ok=True)
for name, cmds in SUB.items():
    json.dump({"commands": PARAMS + cmds}, open(os.path.join(here, "subassemblies", f"{name}.build.json"), "w"), indent=1)
