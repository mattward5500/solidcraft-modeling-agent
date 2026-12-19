"""Writes build.json, exploded-build.json and subassemblies/*.build.json for desktop-label-dispenser.
Edit this, not the generated files.

A manual peel-off dispenser for a roll of backed labels, in seven printed parts:
- Base: deck plate, two cheeks with open-top U slots that take the roll cradle's journals, and six
  insert holes (guide, peel plate, sensor bracket).
- Roll Cradle: the spindle with a fixed flange and a journal on the left; the Flange Cap slides onto
  its right end and is held by one screw.
- Flange Cap: the right flange and journal, one M3 x 10 into an insert in the spindle's end.
- Sensor Bracket + Sensor Clamp: a pocket for the Omron EE-SX670 slot sensor, which straddles the web's
  left edge so its optical axis is inside the label; the clamp holds it down and has a hook in
  front of the sensor body.
- Feed Guide: two edge rails set guide_clear from the web and a bridge over it, two feet screwed down.
- Peel Plate: a wedge whose flat top carries the web, ends in a nose of radius peel_r where the liner
  turns away and the label goes straight on; two screws into the base.

Feed path: the web leaves the bottom of the roll horizontally at height web_z, passes the sensor
slot, the guide, and the peel nose. Everything on the path hangs from web_z, the roll's lowest point,
and the web's centre line (X = 0), so a different label width moves only the X positions of the
cheeks, the sensor, the guide rails and the base width, never the heights or Y positions.

Coordinates: X across the web (0 on its centre), Y along the feed (0 at the rear of the base, +Y to the
front), Z up (0 under the base). Sketches on XY map (x, y) to (X, Y), normal +Z; on YZ to (Y, Z),
normal +X.
"""
import json, sys
from pathlib import Path

c = []          # every command, in order
marks = []      # (group, start index, end index) so subassemblies can be cut out
def add(cmd, **p): c.append({"command": cmd, "params": p})
class group:
    def __init__(self, name): self.name = name
    def __enter__(self): self.start = len(c)
    def __exit__(self, *a): marks.append((self.name, self.start, len(c)))

P = [
 ("lab_w", "40 mm", "Label width (the printed face), across the web. The Zebra desktop range is 15 to 108 mm; this model is checked from 20 to 100 mm. Range 20 to 100 mm.", True),
 ("liner_m", "1 mm", "Liner margin: how far the backing liner sticks out past each side of the label. ASSUMED, varies by stock. Range 0.5 to 2 mm.", True),
 ("roll_od", "76 mm", "Roll outside diameter. ASSUMED 3 in; Zebra's desktop maximum is 127 mm. Range 60 to 100 mm.", True),
 ("core_fit", "0.5 mm", "Clearance between the 25.4 mm core and the spindle (diameter). Take it from the fit-test-coupon. Range 0.3 to 0.8 mm.", True),
 ("side_clear", "1 mm", "Clearance per side between the roll and the cradle flanges. Range 0.5 to 2 mm.", True),
 ("guide_clear", "0.6 mm", "Clearance per side between the web and each feed guide rail. Range 0.3 to 1 mm.", True),
 ("edge_gap", "1 mm", "Gap between the web's left edge and the floor of the sensor slot. The optical axis stays axis_in = 4.8 - edge_gap - liner_m inside the label edge, so keep it at least 1 mm. Range 0.5 to 1.5 mm.", True),
 ("peel_r", "1 mm", "Radius of the peel nose. ASSUMED: a small radius turns a thin liner sharply; not tested. Range 0.5 to 2 mm.", True),
 ("peel_gap", "0.2 mm", "Gap between the web and the peel plate's flat top. Range 0.1 to 0.5 mm.", False),
 ("mount_clear", "0.3 mm", "Clearance per side for the cap's bore, the journals in the cheek slots and the sensor in its pocket. Take it from the fit-test-coupon. Range 0.15 to 0.5 mm.", True),
 ("wall", "2.4 mm", "Wall thickness. Range 2 to 3.2 mm.", False),
]
for n, e, cm, f in P: add("parameters.add", name=n, expression=e, comment=cm, favorite=f)
D = [
 # cited or assumed bought-part sizes
 ("core_id", "25.4 mm", "Cited: 1 in core, a standard core of Zebra's ZD421 desktop media (docs.zebra.com General Media and Print Specifications)."),
 ("web_t", "0.2 mm", "Cited as a ceiling: Zebra's maximum media thickness is 0.1905 mm; the reference web is 0.2 mm."),
 ("sens_bw", "8.4 mm", "Read off the Omron EE-SX670 dimension drawing: the body block's length along the arms (the 8.4 mm callout). Scaled by eye from a PDF view."),
 ("sens_bz", "19 mm", "Read off the same drawing: the body block's width across the slot (19 mm)."),
 ("sens_d", "6.4 mm", "Read off the same drawing: the body's depth (6.4 mm in the side view). UNCONFIRMED against the full drawing."),
 ("arm_len", "13.8 mm", "Read off the same drawing: arm length from the tip to the slot floor (13.8 mm)."),
 ("arm_z", "13.4 mm", "Read off the same drawing: overall width across both arms (13.4 mm)."),
 ("slot_w", "5 mm", "Cited: Omron EE-SX670 slot width 5 mm (Ratings table)."),
 ("axis_d", "9 mm", "Read off the same drawing: optical axis 9 mm from the arm tips."),
 # hardware (inventory)
 ("insert_hole_d", "4 mm", "Fixed: hole for the M3 x 5.7 heat-set insert (inventory)."),
 ("clear_d", "3.4 mm", "Fixed: M3 clearance hole."),
 ("cbore_d", "6.5 mm", "Fixed: counterbore for the M3 head, 5.5 mm plus 1 mm."),
 ("cbore_h", "3.5 mm", "Fixed: counterbore depth, the 3 mm head plus 0.5 mm."),
 # layout constants
 ("base_t", "8 mm", "Fixed: base thickness, room for a 7 mm insert hole."),
 ("web_lift", "14 mm", "Fixed: height of the web above the base's top: room for the peel plate's screw pockets."),
 ("flange_t", "3 mm", "Fixed: flange thickness."),
 ("jn_d", "10 mm", "Fixed: journal diameter, room for the cap's counterbore."),
 ("cheek_t", "5 mm", "Fixed: cheek thickness."),
 ("cheek_gap", "1 mm", "Fixed: gap between a flange (or the cap's back web) and its cheek."),
 ("cap_web", "2 mm", "Fixed: thickness of the flange cap's back web behind its bore."),
 ("bw", "8 mm", "Fixed: width of a screw pad: the 4.6 mm insert plus 1.6 mm wall each side, rounded up."),
 ("foot", "9 mm", "Fixed: width of a screw foot."),
 ("foot_t", "5 mm", "Fixed: thickness of a screw foot."),
 ("rail_t", "2.4 mm", "Fixed: feed guide rail thickness."),
 ("guide_top_gap", "2.5 mm", "Fixed: gap from the web to the underside of the guide bridge."),
 ("bridge_t", "4 mm", "Fixed: guide bridge thickness."),
 ("guide_l", "30 mm", "Fixed: feed guide length."),
 ("peel_l", "30 mm", "Fixed: peel plate length including the nose."),
 ("peel_run", "12 mm", "Fixed: how far the peel plate's sloping front face runs back from the nose."),
 ("clamp_t", "5 mm", "Fixed: sensor clamp thickness, the counterbore plus 1.5 mm."),
 # derived
 ("web_w", "lab_w + 2*liner_m", "Derived: web (liner) width. The roll is assumed as wide as the web."),
 ("web_z", "base_t + web_lift", "Derived: Z of the web's underside, which is the lowest point of the roll."),
 ("sz", "web_z + web_t/2", "Derived: Z of the web's centre, which is the sensor slot's centre."),
 ("spin_d", "core_id - core_fit", "Derived: spindle diameter."),
 ("flange_d", "core_id + 16 mm", "Derived: flange diameter."),
 ("x_s", "web_w/2 + side_clear", "Derived: half-length of the spindle's roll section; where the flanges start."),
 ("x_f", "x_s + flange_t", "Derived: where the flanges end; the spindle's right end face."),
 ("x_ci", "x_f + cap_web + cheek_gap", "Derived: X of each cheek's inner face."),
 ("x_co", "x_ci + cheek_t", "Derived: X of each cheek's outer face."),
 ("spindle_z", "web_z + roll_od/2", "Derived: Z of the spindle's axis."),
 ("spindle_y", "roll_od/2 + 6 mm", "Derived: Y of the spindle's axis."),
 ("cheek_top", "spindle_z + jn_d/2 + 8 mm", "Derived: Z of the cheeks' top."),
 ("cheek_hy", "flange_d/2 + 5 mm", "Derived: half the cheeks' length (Y)."),
 ("slot_wd", "jn_d + 2*mount_clear", "Derived: width of the cheek slots."),
 ("xb", "-(web_w/2) - edge_gap", "Derived: X of the sensor slot's floor, to the left of the web's edge."),
 ("axis_x", "xb + arm_len - axis_d", "Derived: X of the sensor's optical axis."),
 ("axis_in", "axis_x + lab_w/2", "Derived: how far the optical axis is inside the label's left edge. Must stay at least 1 mm."),
 ("sy", "spindle_y + roll_od/2 + 14 mm", "Derived: Y of the sensor's centre, ahead of the roll and its cheeks."),
 ("ywall_in", "sens_d/2 + mount_clear", "Derived: half the sensor pocket's length (Y)."),
 ("ywall_out", "ywall_in + bw", "Derived: half the sensor bracket's length (Y)."),
 ("x0", "xb - sens_bw - mount_clear - wall", "Derived: X of the sensor bracket's back wall."),
 ("floor_z", "sz - sens_bz/2 - mount_clear", "Derived: Z of the sensor pocket's floor."),
 ("zc_top", "sz + sens_bz/2 + mount_clear", "Derived: Z of the sensor bracket's top and the clamp's underside."),
 ("xs", "xb - sens_bw/2", "Derived: X of the sensor clamp screws."),
 ("gw_half", "web_w/2 + guide_clear + rail_t", "Derived: half the feed guide's outside width."),
 ("guide_y0", "sy + ywall_out + 4 mm", "Derived: Y of the feed guide's rear end."),
 ("guide_y1", "guide_y0 + guide_l", "Derived: Y of the feed guide's front end."),
 ("ym", "(guide_y0 + guide_y1)/2", "Derived: Y of the guide screws."),
 ("p0", "guide_y1 + 3 mm", "Derived: Y of the peel plate's rear end."),
 ("p1", "p0 + peel_l", "Derived: Y of the peel nose's front."),
 ("zp", "web_z - peel_gap", "Derived: Z of the peel plate's flat top."),
 ("pw_half", "gw_half + 8 mm", "Derived: half the peel plate's width."),
 ("scr_x", "gw_half + 4.5 mm", "Derived: X of the guide and peel screws."),
 ("deck_l", "p1 - peel_r - peel_run", "Derived: length of the base; the peel plate's flat bottom ends here."),
 ("bhw", "web_w/2 + edge_gap + sens_bw + mount_clear + wall + foot + 4 mm", "Derived: half the base's width, to the outside of the sensor bracket's foot."),
]
for n, e, cm in D: add("parameters.add", name=n, expression=e, comment=cm)

def sk(name, plane, offset=None):
    add("sketch.create", plane=plane, name=name, **({"offset": offset} if offset else {}))
def rect(x0, x1, y0, y1): add("sketch.rectangle.two_point", p0=[x0, y0], p1=[x1, y1])
def fin(): add("sketch.finish")
def ext(sketch, dist, name, body=None, op=None, targets=None, **kw):
    p = dict(sketch=sketch, distance=dist, name=name, **kw)
    if body: p["body_name"] = body
    if op: p["operation"] = op
    if targets: p["targets"] = targets
    add("solid.extrude", **p)
def cbhole(pos, body, name, depth):
    add("solid.hole", position=pos, diameter="clear_d", depth=depth, type="counterbore", cb_diameter="cbore_d", cb_depth="cbore_h", name=name, targets=[body])
def insert_hole(pos, body, name):
    add("solid.hole", position=pos, diameter="insert_hole_d", depth="7 mm", type="simple", name=name, targets=[body])

# ===== Base
with group("base"):
    sk("Base Plate", "XY"); rect("-bhw", "bhw", "0 mm", "deck_l"); fin()
    ext("Base Plate", "base_t", "Base Plate", body="Base")
    sk("Cheeks", "XY", "base_t")
    for s in ("-", ""):
        a, b = (f"{s}x_ci", f"{s}x_co")
        rect(a, b, "spindle_y - cheek_hy", "spindle_y + cheek_hy")
    fin()
    ext("Cheeks", "cheek_top - base_t", "Cheeks", op="join", targets=["Base"], profiles="all")
    # U slots for the journals, open at the top (YZ: x = Y, y = Z), cut through both cheeks
    sk("Journal Slots", "YZ")
    add("sketch.slot.center_to_center", p0=["spindle_y", "spindle_z"], p1=["spindle_y", "cheek_top + 2 mm"], width="slot_wd")
    fin()
    ext("Journal Slots", "2*(x_co + 5 mm)", "Journal Slots", op="cut", targets=["Base"], direction="symmetric")
    for i, s in enumerate(("-", "")):
        insert_hole([f"{s}scr_x", "ym", "base_t"], "Base", f"Guide Insert Hole {i+1}")
        insert_hole([f"{s}scr_x", "p0 + 6 mm", "base_t"], "Base", f"Peel Insert Hole {i+1}")
    for i, s in enumerate(("-", "+")):
        insert_hole(["x0 - 4.5 mm", f"sy {s} (ywall_in + bw/2)", "base_t"], "Base", f"Bracket Insert Hole {i+1}")

# ===== Roll Cradle (the spindle): journal, fixed flange, spindle, on a common X axis (YZ sketches)
with group("roll-cradle"):
    sk("Left Journal", "YZ", "-(x_co + 1 mm)"); add("sketch.circle.center", center=["spindle_y", "spindle_z"], diameter="jn_d"); fin()
    ext("Left Journal", "x_co + 1 mm - x_f", "Left Journal", body="Roll Cradle")
    sk("Fixed Flange", "YZ", "-x_f"); add("sketch.circle.center", center=["spindle_y", "spindle_z"], diameter="flange_d"); fin()
    ext("Fixed Flange", "flange_t", "Fixed Flange", op="join", targets=["Roll Cradle"])
    sk("Spindle Body", "YZ", "-x_s"); add("sketch.circle.center", center=["spindle_y", "spindle_z"], diameter="spin_d"); fin()
    ext("Spindle Body", "x_s + x_f", "Spindle Body", op="join", targets=["Roll Cradle"])
    sk("Spindle End Insert Hole", "YZ", "x_f"); add("sketch.circle.center", center=["spindle_y", "spindle_z"], diameter="insert_hole_d"); fin()
    ext("Spindle End Insert Hole", "7 mm", "Spindle End Insert Hole", op="cut", targets=["Roll Cradle"], direction="negative")

# ===== Flange Cap: disk with a bore over the spindle, boss through the right cheek, counterbored screw hole
with group("flange-cap"):
    sk("Cap Disk", "YZ", "x_s"); add("sketch.circle.center", center=["spindle_y", "spindle_z"], diameter="flange_d"); fin()
    ext("Cap Disk", "flange_t + cap_web", "Cap Disk", body="Flange Cap")
    sk("Cap Bore", "YZ", "x_s"); add("sketch.circle.center", center=["spindle_y", "spindle_z"], diameter="spin_d + 2*mount_clear"); fin()
    ext("Cap Bore", "flange_t", "Cap Bore", op="cut", targets=["Flange Cap"])
    sk("Cap Boss", "YZ", "x_f + cap_web"); add("sketch.circle.center", center=["spindle_y", "spindle_z"], diameter="jn_d"); fin()
    ext("Cap Boss", "x_co + 1 mm - x_f - cap_web", "Cap Boss", op="join", targets=["Flange Cap"])
    sk("Cap Screw Hole", "YZ", "x_co + 1 mm"); add("sketch.circle.center", center=["spindle_y", "spindle_z"], diameter="clear_d"); fin()
    ext("Cap Screw Hole", "x_co + 1 mm - x_f", "Cap Screw Hole", op="cut", targets=["Flange Cap"], direction="negative")
    sk("Cap Counterbore", "YZ", "x_co + 1 mm"); add("sketch.circle.center", center=["spindle_y", "spindle_z"], diameter="cbore_d"); fin()
    ext("Cap Counterbore", "cbore_h", "Cap Counterbore", op="cut", targets=["Flange Cap"], direction="negative")

# ===== Sensor Bracket: block on the base, pocket for the sensor (open at the top and toward the web), two screw feet
with group("sensor-bracket"):
    sk("Bracket Block", "XY", "base_t"); rect("x0", "xb", "sy - ywall_out", "sy + ywall_out"); fin()
    ext("Bracket Block", "zc_top - base_t", "Bracket Block", body="Sensor Bracket")
    sk("Sensor Pocket", "XY", "floor_z"); rect("xb - sens_bw - mount_clear", "xb + 1 mm", "sy - ywall_in", "sy + ywall_in"); fin()
    ext("Sensor Pocket", "zc_top - floor_z + 1 mm", "Sensor Pocket", op="cut", targets=["Sensor Bracket"])
    sk("Bracket Feet", "XY", "base_t"); rect("x0 - foot", "x0", "sy - ywall_out", "sy + ywall_out"); fin()
    ext("Bracket Feet", "foot_t", "Bracket Feet", op="join", targets=["Sensor Bracket"])
    for i, s in enumerate(("-", "+")):
        cbhole(["x0 - 4.5 mm", f"sy {s} (ywall_in + bw/2)", "base_t + foot_t"], "Sensor Bracket", f"Bracket Screw Hole {i+1}", "foot_t")
        insert_hole(["xs", f"sy {s} (ywall_in + bw/2)", "zc_top"], "Sensor Bracket", f"Clamp Insert Hole {i+1}")

# ===== Sensor Clamp: plate on the bracket, hook in front of the sensor body's top shoulder
with group("sensor-clamp"):
    sk("Clamp Plate", "XY", "zc_top"); rect("x0", "xb + mount_clear + 2.4 mm", "sy - ywall_out", "sy + ywall_out"); fin()
    ext("Clamp Plate", "clamp_t", "Clamp Plate", body="Sensor Clamp")
    sk("Clamp Hook", "XY", "sz + arm_z/2 + mount_clear"); rect("xb + mount_clear", "xb + mount_clear + 2.4 mm", "sy - ywall_out", "sy + ywall_out"); fin()
    ext("Clamp Hook", "zc_top - (sz + arm_z/2 + mount_clear)", "Clamp Hook", op="join", targets=["Sensor Clamp"])
    for i, s in enumerate(("-", "+")):
        cbhole(["xs", f"sy {s} (ywall_in + bw/2)", "zc_top + clamp_t"], "Sensor Clamp", f"Clamp Screw Hole {i+1}", "clamp_t")

# ===== Feed Guide: two rails, a bridge over the web at the rear, two feet
with group("feed-guide"):
    sk("Guide Block", "XY", "base_t"); rect("-gw_half", "gw_half", "guide_y0", "guide_y1"); fin()
    ext("Guide Block", "web_z + guide_top_gap + bridge_t - base_t", "Guide Block", body="Feed Guide")
    sk("Guide Channel", "XY", "base_t"); rect("-(web_w/2 + guide_clear)", "web_w/2 + guide_clear", "guide_y0 - 1 mm", "guide_y1 + 1 mm"); fin()
    ext("Guide Channel", "web_z + guide_top_gap - base_t", "Guide Channel", op="cut", targets=["Feed Guide"])
    sk("Guide Open Top", "XY", "web_z + guide_top_gap"); rect("-(web_w/2 + guide_clear)", "web_w/2 + guide_clear", "guide_y0 + 8 mm", "guide_y1 + 1 mm"); fin()
    ext("Guide Open Top", "bridge_t + 1 mm", "Guide Open Top", op="cut", targets=["Feed Guide"])
    sk("Guide Feet", "XY", "base_t")
    for s in ("-", ""):
        rect(f"{s}gw_half", f"{s}(gw_half + foot)", "ym - 6 mm", "ym + 6 mm")
    fin()
    ext("Guide Feet", "foot_t", "Guide Feet", op="join", targets=["Feed Guide"], profiles="all")
    for i, s in enumerate(("-", "")):
        cbhole([f"{s}scr_x", "ym", "base_t + foot_t"], "Feed Guide", f"Guide Screw Hole {i+1}", "foot_t")

# ===== Peel Plate: wedge profile (YZ), a nose cylinder of radius peel_r, two deep counterbores
with group("peel-plate"):
    sk("Peel Profile", "YZ", "-pw_half")
    add("sketch.line", closed=True, points=[["p0", "base_t"], ["p0", "zp"], ["p1 - peel_r", "zp"], ["p1 - peel_r", "zp - peel_r"], ["p1 - peel_r - peel_run", "base_t"]])
    fin()
    ext("Peel Profile", "2*pw_half", "Peel Wedge", body="Peel Plate")
    sk("Peel Nose", "YZ", "-pw_half"); add("sketch.circle.center", center=["p1 - peel_r", "zp - peel_r"], diameter="2*peel_r"); fin()
    ext("Peel Nose", "2*pw_half", "Peel Nose", op="join", targets=["Peel Plate"])
    for i, s in enumerate(("-", "")):
        add("solid.hole", position=[f"{s}scr_x", "p0 + 6 mm", "zp"], diameter="clear_d", depth="zp - base_t", type="counterbore",
            cb_diameter="cbore_d", cb_depth="zp - base_t - 1.5 mm", name=f"Peel Screw Hole {i+1}", targets=["Peel Plate"])

# ===== Reference bodies: the bought sensor, the roll, the web
with group("references"):
    sk("Ref Sensor Block", "XY", "sz - sens_bz/2"); rect("xb - sens_bw", "xb", "sy - sens_d/2", "sy + sens_d/2"); fin()
    ext("Ref Sensor Block", "sens_bz", "Ref Sensor Block", body="Ref Sensor")
    sk("Ref Sensor Arm Upper", "XY", "sz + slot_w/2"); rect("xb", "xb + arm_len", "sy - sens_d/2", "sy + sens_d/2"); fin()
    ext("Ref Sensor Arm Upper", "(arm_z - slot_w)/2", "Ref Sensor Arm Upper", op="join", targets=["Ref Sensor"])
    sk("Ref Sensor Arm Lower", "XY", "sz - arm_z/2"); rect("xb", "xb + arm_len", "sy - sens_d/2", "sy + sens_d/2"); fin()
    ext("Ref Sensor Arm Lower", "(arm_z - slot_w)/2", "Ref Sensor Arm Lower", op="join", targets=["Ref Sensor"])
    sk("Ref Roll", "YZ", "-web_w/2"); add("sketch.circle.center", center=["spindle_y", "spindle_z"], diameter="roll_od")
    add("sketch.circle.center", center=["spindle_y", "spindle_z"], diameter="core_id"); fin()
    ext("Ref Roll", "web_w", "Ref Roll", body="Ref Label Roll")
    sk("Ref Web", "XY", "web_z"); rect("-web_w/2", "web_w/2", "spindle_y + 5 mm", "p1"); fin()
    ext("Ref Web", "web_t", "Ref Web", body="Ref Web")

# ===== hardware: screw positions are numeric (parts.insert takes points), worked out from the defaults
DEFAULTS = dict(lab_w=40, liner_m=1, roll_od=76, wall=2.4, mount_clear=0.3, guide_clear=0.6, edge_gap=1, peel_r=1, peel_gap=0.2, core_fit=0.5, side_clear=1)
def derive(d):
    v = dict(d)
    v["web_w"] = v["lab_w"] + 2*v["liner_m"]; v["base_t"] = 8; v["web_z"] = 22; v["sz"] = v["web_z"] + 0.1
    v["x_s"] = v["web_w"]/2 + v["side_clear"]; v["x_f"] = v["x_s"] + 3; v["x_ci"] = v["x_f"] + 2 + 1; v["x_co"] = v["x_ci"] + 5
    v["spindle_z"] = v["web_z"] + v["roll_od"]/2; v["spindle_y"] = v["roll_od"]/2 + 6
    v["xb"] = -(v["web_w"]/2) - v["edge_gap"]; v["sy"] = v["spindle_y"] + v["roll_od"]/2 + 14
    v["ywall_in"] = 3.2 + v["mount_clear"]; v["ywall_out"] = v["ywall_in"] + 8
    v["x0"] = v["xb"] - 8.4 - v["mount_clear"] - v["wall"]
    v["zc_top"] = v["sz"] + 9.5 + v["mount_clear"]
    v["xs"] = v["xb"] - 4.2
    v["gw_half"] = v["web_w"]/2 + v["guide_clear"] + 2.4
    v["guide_y0"] = v["sy"] + v["ywall_out"] + 4; v["guide_y1"] = v["guide_y0"] + 30; v["ym"] = (v["guide_y0"] + v["guide_y1"])/2
    v["p0"] = v["guide_y1"] + 3; v["scr_x"] = v["gw_half"] + 4.5
    v["zp"] = v["web_z"] - v["peel_gap"]
    return v
V = derive(DEFAULTS)
sx, sp = V["ym"], V["p0"] + 6
add("parts.insert", family="socket_head_cap_screw", size="M3", length=8, name="Guide Screws",
    at=[[-V["scr_x"], V["ym"], V["base_t"] + 5 - 3.5], [V["scr_x"], V["ym"], V["base_t"] + 5 - 3.5]])
add("parts.insert", family="socket_head_cap_screw", size="M3", length=8, name="Peel Screws",
    at=[[-V["scr_x"], sp, V["zp"] - (V["zp"] - 8 - 1.5)], [V["scr_x"], sp, V["zp"] - (V["zp"] - 8 - 1.5)]])
bz = V["base_t"] + 5 - 3.5
add("parts.insert", family="socket_head_cap_screw", size="M3", length=8, name="Bracket Screws",
    at=[[V["x0"] - 4.5, V["sy"] - (V["ywall_in"] + 4), bz], [V["x0"] - 4.5, V["sy"] + (V["ywall_in"] + 4), bz]])
cz = V["zc_top"] + 5 - 3.5
add("parts.insert", family="socket_head_cap_screw", size="M3", length=8, name="Clamp Screws",
    at=[[V["xs"], V["sy"] - (V["ywall_in"] + 4), cz], [V["xs"], V["sy"] + (V["ywall_in"] + 4), cz]])
add("parts.insert", family="socket_head_cap_screw", size="M3", length=10, name="Cap Screw",
    point=[V["x_co"] + 1 - 3.5, V["spindle_y"], V["spindle_z"]], direction=[-1, 0, 0], flip=True)

add("inspect.interference")

root = Path(sys.argv[1] if len(sys.argv) > 1 else "build.json")
json.dump({"commands": c}, open(root, "w"), indent=1)
here = root.parent

# subassemblies: parameters plus a group of features each; the feed path also takes the reference sensor and web
(here / "subassemblies").mkdir(exist_ok=True)
nparams = next(i for i, k in enumerate(c) if k["command"] != "parameters.add" and not k["command"].startswith("parameters"))
params = c[:nparams]
seg = {m[0]: c[m[1]:m[2]] for m in marks}
refs = seg["references"]
def sub(name, groups, extra=()):
    cmds = list(params)
    for g in groups: cmds += seg[g]
    cmds += list(extra)
    cmds.append({"command": "inspect.interference", "params": {}})
    json.dump({"commands": cmds}, open(here / "subassemblies" / f"{name}.build.json", "w"), indent=1)
sub("base", ["base"])
sub("roll-cradle", ["roll-cradle", "flange-cap", "references"])
sub("feed-path", ["feed-guide", "peel-plate", "sensor-bracket", "sensor-clamp", "references"])

# exploded preview: cap out to the right, roll cradle lifted, clamp lifted, guide and peel plate lifted
x = [k for k in c if k["command"] != "inspect.interference"]
def mv(bodies, t): x.append({"command": "solid.move", "params": {"bodies": bodies, "translate": t, "name": "Explode " + bodies[0]}})
mv(["Ref Web"], [0, 0, 105])
mv(["Ref Sensor"], [0, 0, 70])
mv(["Ref Label Roll"], [0, 0, 175])
mv(["Roll Cradle"], [0, 0, 110])
mv(["Flange Cap"], [60, 0, 110])
mv(["Sensor Clamp"], [0, 0, 50])
mv(["Feed Guide"], [0, 0, 60])
mv(["Peel Plate"], [0, 0, 40])
json.dump({"commands": x}, open(here / "exploded-build.json", "w"), indent=1)
