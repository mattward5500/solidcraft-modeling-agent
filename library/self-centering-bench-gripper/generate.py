"""Writes build.json, exploded-build.json and the subassembly scripts for self-centering-bench-gripper. Edit this, not those.

A hand-turned self-centering gripper: one printed pinion between two opposed printed racks, both racks sliding on
the floor of a printed housing between its side walls and the pinion, under a screwed cover. Each rack carries a post
that rises through a slot in the cover; a replaceable jaw pad sits on each post, located by a pocket and held by one
M3 screw. A knob under the housing turns the pinion through a hex on its lower shaft.

The pinion axis is the datum: X = Y = 0 on it, Z = 0 on the housing floor (the racks' and pinion's underside). Rack A
lies at +Y with its teeth facing -Y; rack B is rack A turned half a turn about Z. When the pinion turns clockwise
(seen from +Z) rack A moves +X and rack B moves -X by the same distance, so the jaw faces stay at X = +opening/2 and
-opening/2: centred on X = 0 at any opening. The pinion's drawn angle follows the opening (-s/rp radians), so the
teeth are always drawn in mesh.

Gear: module 1.5, 20 teeth, 20 degree pressure angle, addendum 1.0 m and dedendum 1.25 m (the standard basic rack,
Cambridge gear notes; DIN 867). 20 teeth is the count that avoids undercut without profile shift (same notes).
Each pinion flank is drawn as a polyline through N_FL + 1 points on the true involute between the base and tip
circles, with a radial line from the base circle down to the root circle (the root is above the base circle's
generated fillet for 20 teeth). The tooth count and polyline resolution are generator constants: regenerate to change
them. The module and pressure angle are parameters and the whole gear and rack follow them.

World frame: X along the jaw travel, Y across it (+Y rack A), Z up.
"""
import json, sys, os

Z_T = 20          # pinion teeth (generator constant: the outline has a fixed number of points)
N_FL = 5          # involute flank segments per flank
J_LO, J_HI = -10, 2   # rack teeth j = J_LO..J_HI, centred at X = s + j*pp (rack A)

c = []
SUB = {"housing": [], "drive": [], "jaw-a": [], "jaw-b": []}
cur = [None]
PARAMS = []
def add(cmd, **p):
    k = {"command": cmd, "params": p}; c.append(k)
    if cur[0]: SUB[cur[0]].append(k)
def par(n, e, cm, **kw):
    k = {"command": "parameters.add", "params": dict(name=n, expression=e, comment=cm, **kw)}; c.append(k); PARAMS.append(k)

P = [
 ("opening", "40 mm", "Jaw opening: the pad faces sit at X = -opening/2 and +opening/2. Range 10 to 70 mm.", True),
 ("gear_bl", "0.3 mm", "Backlash per mesh on the pitch line, half taken off each rack tooth and half off each pinion tooth. Range 0.2 to 0.5 mm.", True),
 ("face_w", "8 mm", "Gear face width: rack and pinion height above the floor. Range 6 to 12 mm.", True),
 ("rack_back", "8 mm", "Rack body behind the tooth roots; also the post's width. Range 8 to 10 mm.", False),
 ("side_clear", "0.3 mm", "Gap from each rack's back to its side wall. Range 0.2 to 0.5 mm.", False),
 ("vgap", "0.3 mm", "Gap from the racks' and pinion's tops to the cover. Range 0.2 to 0.5 mm.", False),
 ("wall_t", "8 mm", "Side wall thickness: holds the cover inserts. Range 8 to 10 mm.", False),
 ("end_t", "8 mm", "End wall thickness; the end walls are the racks' travel stops. Range 8 to 10 mm.", False),
 ("base_t", "4 mm", "Housing floor thickness. Range 4 to 6 mm.", False),
 ("cover_t", "4 mm", "Cover thickness. Range 4 to 6 mm.", False),
 ("slot_clear", "0.3 mm", "Gap round each post in its cover slot. Range 0.2 to 0.5 mm.", False),
 ("pad_t", "10 mm", "Jaw pad thickness along X. Range 8 to 10 mm.", True),
 ("pad_w", "60 mm", "Jaw pad width along Y. Range 56 to 70 mm.", True),
 ("pad_h", "20 mm", "Jaw pad height. Range 15 to 30 mm.", True),
 ("pad_gap", "0.5 mm", "Gap from the cover's top to the pads' undersides. Range 0.5 to 1 mm.", False),
 ("post_clear", "0.15 mm", "Gap round the post in the pad's pocket. Range 0.1 to 0.3 mm.", False),
 ("shaft_clear", "0.2 mm", "Radial gap round the pinion's shafts in the floor and cover bores. Range 0.15 to 0.3 mm.", False),
 ("hex_clear", "0.15 mm", "Gap per flat round the pinion's hex in the knob. Range 0.1 to 0.3 mm.", False),
 ("knob_d", "64 mm", "Knob diameter. Range 40 to 70 mm.", True),
 ("knob_h", "14 mm", "Knob height. Range 14 to 16 mm.", False),
 ("foot_t", "6 mm", "Foot wall thickness under each end. Range 5 to 8 mm.", False),
]
for n, e, cm, f in P: par(n, e, cm, favorite=f)
for n, e, cm in [
 ("gm", "1.5 mm", "Gear module (pitch diameter / teeth). 20 teeth are a generator constant."),
 ("galpha", "20 deg", "Pressure angle of the standard basic rack (Cambridge gear notes; DIN 867)."),
 ("open_max", "70 mm", "Largest opening the housing is sized for: the top of the opening range."),
 ("end_clear", "1 mm", "Rack A's +X end to the end wall at open_max."),
 ("shaft_d", "10 mm", "Pinion shaft diameter above and below the gear."),
 ("hex_af", "8.5 mm", "Pinion hex across flats (across corners 9.81 mm, so it passes the floor bore)."),
 ("hex_l", "8 mm", "Pinion hex length, into the knob."),
 ("kgap", "0.5 mm", "Gap from the floor's underside to the knob's top (the knob seats on the shaft's shoulder)."),
 ("pk", "2 mm", "Depth of the pad's locating pocket over the post."),
 ("ins_hole", "4.0 mm", "M3 insert hole (hardware/INVENTORY.md)."), ("ins_len", "5.7 mm", "M3 insert length."),
 ("clear_d", "3.4 mm", "M3 clearance, normal (ISO 273)."), ("head_d", "5.5 mm", "M3 ISO 4762 head diameter."),
 ("cb_d", "6.1 mm", "Counterbore for an M3 head: head_d + 0.6 mm."),
]: par(n, e, "Fixed constant: " + cm)

D = [
 ("pp", "pi*gm", "Circular pitch."),
 ("rp", f"{Z_T}*gm/2", "Pinion pitch radius; also the racks' pitch lines at Y = +rp and -rp."),
 ("ra", "rp + gm", "Pinion tip radius (addendum 1.0 m)."), ("rf", "rp - 1.25*gm", "Pinion root radius (dedendum 1.25 m)."),
 ("rb", "rp*cos(galpha)", "Pinion base circle radius."),
 ("inv_al", "tan(galpha) - galpha/(1 rad)", "Involute function of the pressure angle."),
 ("bp", "(pp/2 - gear_bl/2)/(2*rp)", "Half the pinion tooth's angle on the pitch circle, radians."),
 ("s", "opening/2", "Rack travel from the centred position: each pad face is s from X = 0."),
 ("rot", "-s/rp", "Pinion angle, radians: clockwise as rack A moves +X."),
 ("y_tip", "rp - gm", "Rack A's tooth tips."), ("y_root", "rp + 1.25*gm", "Rack A's tooth roots."),
 ("y_back", "y_root + rack_back", "Rack A's back face."),
 ("hp", "pp/4 - gear_bl/4", "Half a rack tooth's thickness on the pitch line."),
 ("r_off", f"{J_HI + 0.5}*pp", "Rack A's +X end from s (half a gap past its last tooth)."),
 ("l_off", f"{-J_LO + 0.5}*pp", "Rack A's -X end before s."),
 ("hl", "open_max/2 + r_off + end_clear", "Inside half-length of the housing: the end walls stop the racks."),
 ("y_in", "y_back + side_clear", "Side walls' inner faces."), ("y_out", "y_in + wall_t", "Housing half-width."),
 ("x_out", "hl + end_t", "Housing half-length."),
 ("z_ct", "face_w + vgap", "Wall tops and the cover's underside."), ("z_tc", "z_ct + cover_t", "Cover top."),
 ("z_pb", "z_tc + pad_gap", "Pad undersides."), ("z_post", "z_pb + pk", "Post tops: the pads' pocket ceilings rest on them."),
 ("s_lo", "l_off - hl", "Smallest s the end walls allow (rack B's +X end on the +X wall)."),
 ("s_hi", "hl - r_off", "Largest s the end walls allow (rack A's +X end on the +X wall)."),
 ("z_kt", "-base_t - kgap", "Knob top: the shaft's shoulder."), ("z_kb", "z_kt - knob_h", "Knob underside."),
 ("z_foot", "z_kb - 2 mm", "Feet: 2 mm under the knob."),
 ("y_post", "(y_root + y_back)/2", "Post and pad screw centre, Y (rack A)."),
]
for n, e, cm in D: par(n, e, "Derived: " + cm)
# involute flank radii and angles: fr_i on the flank from rb to ra; fth_i the half-angle of the tooth there
for i in range(N_FL + 1):
    par(f"fr{i}", f"rb + {i}*(ra - rb)/{N_FL}", f"Derived: involute flank point {i} radius.")
    par(f"fth{i}", f"bp + inv_al - (tan(acos(rb/fr{i})) - acos(rb/fr{i})/(1 rad))", f"Derived: half-angle of the tooth at fr{i}, radians.")

def sk(name, z=None, plane="XY"): add("sketch.create", plane=plane, name=name, **({"offset": z} if z else {}))
def box(x0, x1, y0, y1): add("sketch.rectangle.two_point", p0=[x0, y0], p1=[x1, y1])
def hexagon(af):
    """Hexagon with across-flats `af` centred on the axis, two flats parallel to X, drawn with fixed points (0 dof)."""
    R = f"({af})/sqrt(3)"
    add("sketch.line", closed=True, points=[[R, "0 mm"], [f"{R}/2", f"({af})/2"], [f"-{R}/2", f"({af})/2"], [f"-{R}", "0 mm"],
                                            [f"-{R}/2", f"-({af})/2"], [f"{R}/2", f"-({af})/2"]])
def circ(cx, cy, d): add("sketch.circle.center", center=[cx, cy], diameter=d)
def ext(sketch, dist, name, body=None, op=None, target=None, **kw):
    p = dict(sketch=sketch, distance=dist, name=name, **kw)
    if body: p["body_name"] = body
    if op: p["operation"] = op; p["targets"] = [target]
    add("solid.extrude", **p)

def pinion_points():
    """CCW outline: per tooth, root midpoint, then up the lower flank, across the tip, down the upper flank."""
    pts = []
    for j in range(Z_T):
        cj = f"(90 deg + {(j * 360 + 180) / Z_T} deg + rot*(1 rad))"
        def pt(r, a): return [f"{r}*cos({a})", f"{r}*sin({a})"]
        pts.append(pt("rf", f"({cj} - {180 / Z_T} deg)"))           # root midpoint before tooth j
        pts.append(pt("rf", f"({cj} - fth0*(1 rad))"))
        for i in range(N_FL + 1): pts.append(pt(f"fr{i}", f"({cj} - fth{i}*(1 rad))"))
        pts.append(pt("ra", cj))                                    # tip midpoint
        for i in range(N_FL, -1, -1): pts.append(pt(f"fr{i}", f"({cj} + fth{i}*(1 rad))"))
        pts.append(pt("rf", f"({cj} + fth0*(1 rad))"))
    return pts

def rack_points(sign):
    """Rack A (sign +1) or rack B (sign -1, rack A turned half a turn about Z)."""
    tan = "tan(galpha)"
    pts = [["s - l_off", "y_back"], ["s + r_off", "y_back"], ["s + r_off", "y_root"]]
    for j in range(J_HI, J_LO - 1, -1):
        xj = f"(s + {j}*pp)"
        pts += [[f"{xj} + hp + 1.25*gm*{tan}", "y_root"], [f"{xj} + hp - gm*{tan}", "y_tip"],
                [f"{xj} - hp + gm*{tan}", "y_tip"], [f"{xj} - hp - 1.25*gm*{tan}", "y_root"]]
    pts.append(["s - l_off", "y_root"])
    if sign < 0: pts = [[f"-({x})", f"-({y})"] for x, y in pts]
    return pts

# ============ housing ===================================================================================
cur[0] = "housing"
sk("Floor", "-base_t"); box("-x_out", "x_out", "-y_out", "y_out"); add("sketch.finish")
ext("Floor", "base_t", "Floor", body="Base")
sk("Side Walls"); box("-x_out", "x_out", "y_in", "y_out"); box("-x_out", "x_out", "-y_out", "-y_in"); add("sketch.finish")
ext("Side Walls", "z_ct", "Side Walls", op="join", target="Base")
sk("End Walls"); box("hl", "x_out", "-y_in", "y_in"); box("-x_out", "-hl", "-y_in", "y_in"); add("sketch.finish")
ext("End Walls", "z_ct", "End Walls", op="join", target="Base")
sk("Feet", "-base_t"); box("x_out - foot_t", "x_out", "-y_out", "y_out"); box("-x_out", "-x_out + foot_t", "-y_out", "y_out"); add("sketch.finish")
ext("Feet", "kgap + knob_h + 2 mm", "Feet", op="join", target="Base", direction="negative")
add("solid.hole", position=["0 mm", "0 mm", "0 mm"], diameter="shaft_d + 2*shaft_clear", depth="base_t", type="simple", name="Floor Shaft Bore", targets=["Base"])
CORNERS = [(sx, sy) for sx in "+-" for sy in "+-"]
def cx(sx): return "hl + end_t/2" if sx == "+" else "-(hl + end_t/2)"
def cy(sy): return "y_in + wall_t/2" if sy == "+" else "-(y_in + wall_t/2)"
for i, (sx, sy) in enumerate(CORNERS):
    add("solid.hole", position=[cx(sx), cy(sy), "z_ct"], diameter="ins_hole", depth="ins_len + 0.5 mm", type="simple", name=f"Cover Insert Hole {i+1}", targets=["Base"])
sk("Cover Plate", "z_ct"); box("-x_out", "x_out", "-y_out", "y_out"); add("sketch.finish")
ext("Cover Plate", "cover_t", "Cover Plate", body="Cover")
sk("Cover Slots", "z_ct")
box("s_lo + 1 mm - slot_clear", "s_hi + pad_t - 1 mm + slot_clear", "y_root - slot_clear", "y_back + slot_clear")
box("-(s_hi + pad_t - 1 mm + slot_clear)", "-(s_lo + 1 mm - slot_clear)", "-(y_back + slot_clear)", "-(y_root - slot_clear)")
add("sketch.finish")
ext("Cover Slots", "cover_t", "Cover Slots", op="cut", target="Cover")
add("solid.hole", position=["0 mm", "0 mm", "z_tc"], diameter="shaft_d + 2*shaft_clear", depth="cover_t", type="simple", name="Cover Shaft Bore", targets=["Cover"])
for i, (sx, sy) in enumerate(CORNERS):
    add("solid.hole", position=[cx(sx), cy(sy), "z_tc"], diameter="clear_d", depth="cover_t", type="simple", name=f"Cover Screw Hole {i+1}", targets=["Cover"])

# ============ drive =====================================================================================
cur[0] = "drive"
sk("Pinion Teeth"); add("sketch.line", closed=True, points=pinion_points()); add("sketch.finish")
ext("Pinion Teeth", "face_w", "Pinion Teeth", body="Pinion")
sk("Upper Spigot", "face_w"); circ("0 mm", "0 mm", "shaft_d"); add("sketch.finish")
ext("Upper Spigot", "z_tc - 0.5 mm - face_w", "Upper Spigot", op="join", target="Pinion")
sk("Lower Shaft"); circ("0 mm", "0 mm", "shaft_d"); add("sketch.finish")
ext("Lower Shaft", "-z_kt", "Lower Shaft", op="join", target="Pinion", direction="negative")
sk("Pinion Hex", "z_kt"); hexagon("hex_af"); add("sketch.finish")
ext("Pinion Hex", "hex_l", "Pinion Hex", op="join", target="Pinion", direction="negative")
add("solid.hole", position=["0 mm", "0 mm", "z_kt - hex_l"], diameter="ins_hole", depth="ins_len + 0.5 mm", type="simple", direction=[0, 0, 1], name="Knob Insert Hole", targets=["Pinion"])
sk("Knob Body", "z_kb"); circ("0 mm", "0 mm", "knob_d"); add("sketch.finish")
ext("Knob Body", "knob_h", "Knob Body", body="Knob")
sk("Knob Socket", "z_kt"); hexagon("hex_af + 2*hex_clear"); add("sketch.finish")
ext("Knob Socket", "hex_l + 0.5 mm", "Knob Socket", op="cut", target="Knob", direction="negative")
add("solid.hole", position=["0 mm", "0 mm", "z_kb"], diameter="clear_d", depth="knob_h - hex_l - 0.5 mm", type="counterbore", cb_diameter="cb_d", cb_depth="3.3 mm",
    direction=[0, 0, 1], name="Knob Screw Hole", targets=["Knob"])

# ============ jaws ======================================================================================
for tag, sign in (("A", 1), ("B", -1)):
    cur[0] = f"jaw-{tag.lower()}"
    neg = (lambda e: e) if sign > 0 else (lambda e: f"-({e})")
    rk, pd = f"Rack {tag}", f"Pad {tag}"
    sk(f"{rk} Teeth"); add("sketch.line", closed=True, points=rack_points(sign)); add("sketch.finish")
    ext(f"{rk} Teeth", "face_w", f"{rk} Teeth", body=rk)
    sk(f"{rk} Post", "face_w")
    box(neg("s + 1 mm") if sign > 0 else neg("s + pad_t - 1 mm"), neg("s + pad_t - 1 mm") if sign > 0 else neg("s + 1 mm"),
        "y_root" if sign > 0 else "-y_back", "y_back" if sign > 0 else "-y_root")
    add("sketch.finish")
    ext(f"{rk} Post", "z_post - face_w", f"{rk} Post", op="join", target=rk)
    add("solid.hole", position=[neg("s + pad_t/2"), neg("y_post"), "z_post"], diameter="ins_hole", depth="ins_len + 0.5 mm", type="simple",
        name=f"{rk} Insert Hole", targets=[rk])
    sk(f"{pd} Block", "z_pb")
    box("s" if sign > 0 else "-(s + pad_t)", "s + pad_t" if sign > 0 else "-s", "-pad_w/2", "pad_w/2"); add("sketch.finish")
    ext(f"{pd} Block", "pad_h", f"{pd} Block", body=pd)
    sk(f"{pd} Pocket", "z_pb")
    box(neg("s + 1 mm - post_clear") if sign > 0 else neg("s + pad_t - 1 mm + post_clear"),
        neg("s + pad_t - 1 mm + post_clear") if sign > 0 else neg("s + 1 mm - post_clear"),
        "y_root - post_clear" if sign > 0 else "-(y_back + post_clear)", "y_back + post_clear" if sign > 0 else "-(y_root - post_clear)")
    add("sketch.finish")
    ext(f"{pd} Pocket", "pk", f"{pd} Pocket", op="cut", target=pd)
    add("solid.hole", position=[neg("s + pad_t/2"), neg("y_post"), "z_pb + pad_h"], diameter="clear_d", depth="pad_h - pk", type="counterbore",
        cb_diameter="cb_d", cb_depth="pad_h - pk - 3 mm", name=f"{pd} Screw Hole", targets=[pd])
cur[0] = None

add("body.print_face", body="Base", point=[-52, 0, -20.5])        # feet (points at the defaults)
add("body.print_face", body="Cover", point=[0, 20, 12.3])        # top, printed upside down
add("body.print_face", body="Pinion", point=[3, 0, -12.5])       # hex end
add("body.print_face", body="Knob", point=[25, 0, -18.5])         # underside
add("body.print_face", body="Rack A", point=[0, 20, 0])           # underside
add("body.print_face", body="Rack B", point=[0, -20, 0])
add("body.print_face", body="Pad A", point=[25, 0, 32.8])        # top
add("body.print_face", body="Pad B", point=[-25, 0, 32.8])
add("inspect.interference")
out = sys.argv[1] if len(sys.argv) > 1 else "build.json"
here = os.path.dirname(os.path.abspath(out))
json.dump({"commands": c}, open(out, "w"), indent=1)
x = [k for k in c if k["command"] != "inspect.interference"]
def mv(bodies, t): x.append({"command": "solid.move", "params": {"bodies": bodies, "translate": t, "name": "Explode " + bodies[0]}})
mv(["Cover"], [0, 0, 30]); mv(["Pad A"], [20, 0, 60]); mv(["Pad B"], [-20, 0, 60]); mv(["Rack A"], [0, 40, 12]); mv(["Rack B"], [0, -40, 12])
mv(["Knob"], [0, 0, -40]); mv(["Pinion"], [0, 0, 6])
json.dump({"commands": x}, open(out.replace("build.json", "exploded-build.json"), "w"), indent=1)
os.makedirs(os.path.join(here, "subassemblies"), exist_ok=True)
for name, cmds in SUB.items():
    json.dump({"commands": PARAMS + cmds}, open(os.path.join(here, "subassemblies", f"{name}.build.json"), "w"), indent=1)
