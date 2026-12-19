"""Writes build.json for modular-drawer-unit. Edit this, not build.json.

A stackable three-drawer unit, printed in nine kinds of part:
  Frame        open-front box: caps, two shelves, side and back walls, a slide rail on each side wall
               of each bay, a pull-out stop bump under each bay ceiling, key sockets top and bottom
  Drawer 1..3  open tray with a stopped groove each side that rides on the frame's rails
  Handle 1..3  D-handle bolted to each drawer front with two M3 x 10 screws into heat-set inserts
  Key Left/Right  stacking keys: half in this unit's top sockets, half in the next unit's bottom sockets
World frame: X across the unit (centred on 0), Y front (0) to back (unit_d), Z up from the bottom.
Drawers are drawn at `pull` mm out; `explode` spreads the parts for the exploded view.
"""
import json, sys
c = []
def add(cmd, **p): c.append({"command": cmd, "params": p})

P = [
 ("unit_w", "140 mm", "Outside width of the frame. Range 120 to 200 mm.", True),
 ("unit_d", "160 mm", "Outside depth of the frame, front to back. Range 130 to 220 mm.", True),
 ("drawer_h", "32 mm", "Outside height of each drawer; the bay is this plus 2*gap_z. Range 24 to 48 mm.", True),
 ("wall", "4 mm", "Frame side and back wall thickness. Range 3 to 6 mm.", False),
 ("cap_t", "7 mm", "Frame top and bottom plate thickness; it holds the key sockets, so keep it at least key_h + 3 mm. Range 6 to 10 mm.", False),
 ("shelf_t", "3 mm", "Shelf thickness between drawers. Range 2.4 to 5 mm.", False),
 ("gap_z", "1 mm", "Vertical gap above and below each drawer in its bay. Keep it below bump_h. Range 0.6 to 1.6 mm.", False),
 ("side_clear", "0.5 mm", "Gap between each drawer side and the frame wall. Range 0.3 to 1 mm.", False),
 ("back_gap", "1 mm", "Gap between the drawer back and the frame back wall. Range 0.5 to 2 mm.", False),
 ("slide_clear", "0.4 mm", "Diametral clearance of each rail in its groove (width and depth). Take it from fit-test-coupon: a slot the tab slides freely in. Range 0.2 to 0.6 mm.", True),
 ("rail_h", "2.5 mm", "How far each rail stands out of the frame wall. Range 2 to 3.5 mm.", False),
 ("rail_w", "4 mm", "Rail height (across Z). Range 3 to 6 mm.", False),
 ("drawer_wall", "5 mm", "Drawer side and back wall thickness; it must exceed the groove depth by 1.6 mm. Range 4.5 to 8 mm.", False),
 ("floor_t", "3 mm", "Drawer floor thickness. Range 2.4 to 5 mm.", False),
 ("front_t", "7 mm", "Drawer front panel thickness; it holds the screw counterbores and stops the drawer on the rail ends. Range 6 to 10 mm.", False),
 ("stop_y", "40 mm", "Distance from the frame front to the start of each stop bump's ramp; larger means a shorter pull-out. Range 30 to 70 mm.", True),
 ("bump_h", "1.5 mm", "How far the stop bump hangs below the bay ceiling; it overlaps the drawer back wall by bump_h - gap_z. Range 1.2 to 2 mm.", False),
 ("bump_w", "30 mm", "Stop bump width across X. Range 20 to 60 mm.", False),
 ("ramp_l", "6 mm", "Length of the bump's insertion ramp. Range 4 to 10 mm.", False),
 ("bump_flat", "3 mm", "Length of the bump's flat, ending in the square stop face. Range 2 to 6 mm.", False),
 ("handle_pitch", "40 mm", "Distance between the two handle screws. Range 30 to 70 mm.", False),
 ("post_d", "11 mm", "Handle post diameter; around the 4.0 mm insert hole this leaves a wall of at least 1.6 mm. Range 9 to 14 mm.", False),
 ("bar_h", "10 mm", "Handle bar height across Z. Range 8 to 14 mm.", False),
 ("bar_t", "8 mm", "Handle bar thickness across Y. Range 6 to 12 mm.", False),
 ("handle_reach", "24 mm", "How far the handle bar's far face stands out of the drawer front; the finger gap is this less bar_t. Range 20 to 35 mm.", False),
 ("bar_end", "6 mm", "Handle bar overhang past each post. Range 4 to 10 mm.", False),
 ("insert_d", "4.6 mm", "Heat-set insert outer diameter D1 (CNC Kitchen M3 x 5.7 table). Range 4.6 to 5.6 mm.", False),
 ("insert_len", "5.7 mm", "Heat-set insert length L (CNC Kitchen M3 x 5.7 table). Range 5.7 mm.", False),
 ("insert_bore_d", "3 mm", "Bore of the insert envelope, the M3 thread's nominal diameter. Range 3 mm.", False),
 ("insert_hole_d", "4 mm", "Hole for the insert, D3 (CNC Kitchen M3 x 5.7 table). Range 3.8 to 4.4 mm.", False),
 ("key_l", "20 mm", "Stacking key length, along Y. Range 14 to 30 mm.", False),
 ("key_w", "8 mm", "Stacking key width, along X. Range 6 to 12 mm.", False),
 ("key_h", "4 mm", "How far a key stands into each unit (half of its height). Range 3 to 5 mm.", False),
 ("key_lead", "0.8 mm", "Lead-in chamfer on each long edge of a stacking key, so it finds its socket. Range 0.4 to 1.5 mm.", False),
 ("key_clear", "0.4 mm", "Diametral clearance of a key in its socket. Take it from fit-test-coupon: a slot the tab slides freely in. Range 0.2 to 0.6 mm.", True),
 ("key_x", "45 mm", "Distance of each stacking key from the centre line. Range 30 to 55 mm.", False),
 ("pull", "0 mm", "How far every drawer is pulled out; the model is built with this offset. Range 0 to 100 mm, and no more than pull_max.", True),
 ("explode", "0 mm", "Exploded-view spread: drawers move out by this, handles by twice it, keys up by it. Range 0 to 60 mm.", True),
]
for n, e, cm, f in P: add("parameters.add", name=n, expression=e, comment=cm, favorite=f)
D = [
 ("bay_w", "unit_w - 2*wall", "Derived: width between the side walls."),
 ("bay_h", "drawer_h + 2*gap_z", "Derived: height of each bay."),
 ("pitch_z", "bay_h + shelf_t", "Derived: height of one bay plus one shelf."),
 ("unit_h", "2*cap_t + 3*bay_h + 2*shelf_t", "Derived: frame height."),
 ("drawer_w", "bay_w - 2*side_clear", "Derived: drawer outside width."),
 ("drawer_len", "unit_d - wall - back_gap", "Derived: drawer outside length."),
 ("groove_d", "rail_h - side_clear + slide_clear", "Derived: depth of the groove in each drawer side."),
 ("groove_h", "rail_w + slide_clear", "Derived: height of the groove (across Z)."),
 ("bump_rear", "stop_y + ramp_l + bump_flat", "Derived: Y of the bump's square stop face."),
 ("pull_max", "drawer_len - drawer_wall - bump_rear", "Derived: how far a drawer comes out before its back wall meets the bump stop face."),
 ("drawer_off", "pull + explode", "Derived: how far each drawer's front sits in front of the frame front."),
 ("handle_y", "pull + 2*explode", "Derived: how far each handle's screw face sits in front of the frame front."),
 ("handle_l", "handle_pitch + post_d + 2*bar_end", "Derived: handle bar length."),
 ("insert_depth", "insert_len + 1 mm", "Derived: depth of the insert hole, 1 mm deeper than the insert so the screw tip never bottoms."),
 ("socket_l", "key_l + key_clear", "Derived: key socket length (Y)."),
 ("socket_w", "key_w + key_clear", "Derived: key socket width (X)."),
 ("socket_d", "key_h + 0.5 mm", "Derived: key socket depth; the 0.5 mm lets the two units' faces meet with the key floating."),
 ("cb_d", "5.5 mm + 2*0.3 mm", "Derived: counterbore diameter, ISO 4762 M3 head dk 5.5 mm plus 0.3 mm each side."),
 ("cb_depth", "3 mm + 0.3 mm", "Derived: counterbore depth, ISO 4762 M3 head height k 3.0 mm plus 0.3 mm."),
]
for n, e, cm in D: add("parameters.add", name=n, expression=e, comment=cm)

def zk(k): return f"(cap_t + {k}*pitch_z)"          # bottom of bay k (k = 0, 1, 2)
def zmid(k): return f"({zk(k)} + bay_h/2)"          # centre of bay k, also of drawer k

def rect(x0, y0, x1, y1):
    return [[x0, y0], [x1, y0], [x1, y1], [x0, y1]]

# ---------------------------------------------------------------- Frame
add("sketch.create", plane="XY", name="Frame Walls Profile", offset="cap_t")
add("sketch.line", closed=True, points=[
    ["-unit_w/2", "0 mm"], ["-unit_w/2", "unit_d"], ["unit_w/2", "unit_d"], ["unit_w/2", "0 mm"],
    ["unit_w/2 - wall", "0 mm"], ["unit_w/2 - wall", "unit_d - wall"], ["-unit_w/2 + wall", "unit_d - wall"], ["-unit_w/2 + wall", "0 mm"]])
add("sketch.finish")
add("solid.extrude", sketch="Frame Walls Profile", distance="unit_h - 2*cap_t", name="Frame Walls", body_name="Frame")
plates = [("Bottom Cap", "0 mm", "cap_t")] + \
         [(f"Shelf {j}", f"cap_t + {j}*bay_h + {j - 1}*shelf_t", "shelf_t") for j in (1, 2)] + \
         [("Top Cap", "unit_h - cap_t", "cap_t")]
for name, off, t in plates:
    add("sketch.create", plane="XY", name=f"{name} Profile", offset=off)
    add("sketch.line", closed=True, points=rect("-unit_w/2", "0 mm", "unit_w/2", "unit_d"))
    add("sketch.finish")
    add("solid.extrude", sketch=f"{name} Profile", distance=t, operation="join", targets=["Frame"], name=name)
# Slide rails: a rail on each side wall of each bay, standing out rail_h, from the drawer front
# stop (front_t) back into the back wall. The 0.5 mm run-in to the wall makes the join solid.
for side, off in (("Left", "-(unit_w/2 - wall) - 0.5 mm"), ("Right", "(unit_w/2 - wall) - rail_h")):
    add("sketch.create", plane="YZ", name=f"Rails {side} Profile", offset=off)
    for k in range(3):
        add("sketch.line", closed=True, points=rect("front_t", f"{zmid(k)} - rail_w/2", "unit_d - wall + 0.5 mm", f"{zmid(k)} + rail_w/2"))
    add("sketch.finish")
    add("solid.extrude", sketch=f"Rails {side} Profile", distance="rail_h + 0.5 mm", operation="join", targets=["Frame"], profiles="all", name=f"Rails {side}")
# Stop bumps: hang under each bay ceiling, ramp on the front, square stop face on the back.
add("sketch.create", plane="YZ", name="Stop Bumps Profile", offset="-bump_w/2")
for k in range(3):
    zc = f"({zk(k)} + bay_h)"
    add("sketch.line", closed=True, points=[["stop_y", zc], ["stop_y + ramp_l", f"{zc} - bump_h"], ["bump_rear", f"{zc} - bump_h"], ["bump_rear", zc]])
add("sketch.finish")
add("solid.extrude", sketch="Stop Bumps Profile", distance="bump_w", operation="join", targets=["Frame"], profiles="all", name="Stop Bumps")
# Key sockets, bottom (cut up from Z = 0) and top (cut up through the top face).
for name, off in (("Bottom", "0 mm"), ("Top", "unit_h - socket_d")):
    add("sketch.create", plane="XY", name=f"Key Sockets {name} Profile", offset=off)
    for sx in ("-", ""):
        add("sketch.line", closed=True, points=rect(f"{sx}key_x - socket_w/2", "unit_d/2 - socket_l/2", f"{sx}key_x + socket_w/2", "unit_d/2 + socket_l/2"))
    add("sketch.finish")
    add("solid.extrude", sketch=f"Key Sockets {name} Profile", distance="socket_d + 1 mm" if name == "Top" else "socket_d",
        operation="cut", targets=["Frame"], profiles="all", name=f"Key Sockets {name}")

# ---------------------------------------------------------------- Drawers, handles, hardware
for k in range(3):
    n = k + 1
    zb = f"({zk(k)} + gap_z)"                       # drawer bottom
    dn = f"Drawer {n}"
    add("sketch.create", plane="XY", name=f"{dn} Outline", offset=zb)
    add("sketch.line", closed=True, points=rect("-drawer_w/2", "-drawer_off", "drawer_w/2", "drawer_len - drawer_off"))
    add("sketch.finish")
    add("solid.extrude", sketch=f"{dn} Outline", distance="drawer_h", name=f"{dn} Body", body_name=dn)
    add("sketch.create", plane="XY", name=f"{dn} Cavity Profile", offset=f"{zb} + floor_t")
    add("sketch.line", closed=True, points=rect("-drawer_w/2 + drawer_wall", "front_t - drawer_off", "drawer_w/2 - drawer_wall", "drawer_len - drawer_wall - drawer_off"))
    add("sketch.finish")
    add("solid.extrude", sketch=f"{dn} Cavity Profile", distance="drawer_h", operation="cut", targets=[dn], name=f"{dn} Cavity")
    # grooves: stopped by the front panel, open at the back so the drawer slides onto the rails
    for side, off in (("Left", "-drawer_w/2 - 0.5 mm"), ("Right", "drawer_w/2 - groove_d")):
        add("sketch.create", plane="YZ", name=f"{dn} Groove {side} Profile", offset=off)
        add("sketch.line", closed=True, points=rect("front_t - drawer_off", f"{zmid(k)} - groove_h/2", "drawer_len - drawer_off + 1 mm", f"{zmid(k)} + groove_h/2"))
        add("sketch.finish")
        add("solid.extrude", sketch=f"{dn} Groove {side} Profile", distance="groove_d + 0.5 mm", operation="cut", targets=[dn], name=f"{dn} Groove {side}")
    # handle screw holes: M3 clearance, counterbored from the inside of the front panel
    for side, sx in (("Left", "-"), ("Right", "")):
        add("solid.hole", position=[f"{sx}handle_pitch/2", "front_t - drawer_off", zmid(k)], direction=[0, -1, 0], clearance="M3", fit="normal",
            head="ISO 4762", head_gap="0.3 mm", name=f"{dn} Screw Hole {side}", targets=[dn])
    # handle: bar and two posts, insert holes in the post ends
    hn = f"Handle {n}"
    add("sketch.create", plane="XZ", name=f"{hn} Bar Profile", offset="-(handle_y + handle_reach)")
    add("sketch.line", closed=True, points=rect("-handle_l/2", f"-({zmid(k)} + bar_h/2)", "handle_l/2", f"-({zmid(k)} - bar_h/2)"))
    add("sketch.finish")
    add("solid.extrude", sketch=f"{hn} Bar Profile", distance="bar_t", name=f"{hn} Bar", body_name=hn)
    add("sketch.create", plane="XZ", name=f"{hn} Posts Profile", offset="-(handle_y + handle_reach) + bar_t")
    add("sketch.circle.center", center=["-handle_pitch/2", f"-{zmid(k)}"], diameter="post_d")
    add("sketch.circle.center", center=["handle_pitch/2", f"-{zmid(k)}"], diameter="post_d")
    add("sketch.finish")
    add("solid.extrude", sketch=f"{hn} Posts Profile", distance="handle_reach - bar_t", operation="join", targets=[hn], profiles="all", name=f"{hn} Posts")
    add("sketch.create", plane="XZ", name=f"{hn} Insert Holes Profile", offset="-handle_y")
    add("sketch.circle.center", center=["-handle_pitch/2", f"-{zmid(k)}"], diameter="insert_hole_d")
    add("sketch.circle.center", center=["handle_pitch/2", f"-{zmid(k)}"], diameter="insert_hole_d")
    add("sketch.finish")
    add("solid.extrude", sketch=f"{hn} Insert Holes Profile", distance="insert_depth", direction="negative", operation="cut", targets=[hn], profiles="all", name=f"{hn} Insert Holes")
    # heat-set inserts from the maker's table: plain D1 envelopes with a 3 mm bore, flush with the post ends
    for side, sx in (("Left", "-"), ("Right", "")):
        inn = f"Insert {n} {side}"
        add("sketch.create", plane="XZ", name=f"{inn} Profile", offset="-handle_y - insert_len")
        add("sketch.circle.center", center=[f"{sx}handle_pitch/2", f"-{zmid(k)}"], diameter="insert_d")
        add("sketch.circle.center", center=[f"{sx}handle_pitch/2", f"-{zmid(k)}"], diameter="insert_bore_d")
        add("sketch.finish")
        add("solid.extrude", sketch=f"{inn} Profile", distance="insert_len", name=inn, body_name=inn)
    # M3 x 10 socket head screws seated on each clearance hole, so they follow it
    for side, sx in (("Left", -1), ("Right", 1)):
        add("parts.insert", family="socket_head_cap_screw", size="M3", length=10,
            at=[[sx * 20 + 3.05, 5, 8 + 16 + 37 * k]], flip=True, name=f"M3 Screw {n} {side}")

# ---------------------------------------------------------------- Stacking keys
# Cross-section (X by Z) with a lead-in chamfer on each long edge, extruded along Y.
zlo, zhi = "(unit_h - socket_d + explode)", "(unit_h - socket_d + explode + 2*key_h)"
for side, sx in (("Left", "-"), ("Right", "")):
    kn = f"Key {side}"
    cx = f"{sx}key_x"
    add("sketch.create", plane="XZ", name=f"{kn} Profile", offset="unit_d/2 - key_l/2")
    pts = [(f"{cx} - key_w/2 + key_lead", zlo), (f"{cx} + key_w/2 - key_lead", zlo), (f"{cx} + key_w/2", f"{zlo} + key_lead"),
           (f"{cx} + key_w/2", f"{zhi} - key_lead"), (f"{cx} + key_w/2 - key_lead", zhi), (f"{cx} - key_w/2 + key_lead", zhi),
           (f"{cx} - key_w/2", f"{zhi} - key_lead"), (f"{cx} - key_w/2", f"{zlo} + key_lead")]
    add("sketch.line", closed=True, points=[[x, f"-({z})"] for x, z in pts])
    add("sketch.finish")
    add("solid.extrude", sketch=f"{kn} Profile", distance="key_l", name=kn, body_name=kn)

# print faces: frame on its back, drawers on their floor, handles on the bar's far face, keys on their bottom end
add("body.print_face", body="Frame", point=[0, 160, 61])
for n, zd in ((1, 8), (2, 45), (3, 82)):
    add("body.print_face", body=f"Drawer {n}", point=[0, 70, zd])
    add("body.print_face", body=f"Handle {n}", point=[0, -24, zd + 16])
for side, x in (("Left", -45), ("Right", 45)):
    add("body.print_face", body=f"Key {side}", point=[x, 80, 117.5])
# only the six heat-set inserts may overlap anything: each is pressed into its handle post hole
add("inspect.interference", exclude_pairs=[[f"Handle {n}", f"Insert {n} {side}", "heat-set insert melts into its hole"]
                                           for n in (1, 2, 3) for side in ("Left", "Right")])
json.dump({"commands": c}, open(sys.argv[1] if len(sys.argv) > 1 else "build.json", "w"), indent=1)
