"""Writes build.json, exploded-build.json, the subassembly scripts and the opening-test scripts for
soft-square-to-round-lamp-diffuser. Edit this, not those.

A printed pendant lamp diffuser whose rounded-square opening blends into a circular mounting collar, built twice
from the same parameters so the two kinds of smooth transition can be compared:
- Diffuser (the part to print): every joint curvature continuous (G2). The opening's corners are degree-5 Bezier
  corners whose first three and last three control points lie on the straight sides, so the curvature runs to zero
  where they meet the sides, and the loft meets the collar and the rim with continuity g2.
- Diffuser Tangent (a study body beside it, study_dx along X): every joint tangent only (G1). The corners are arcs
  of radius corner_s, and the loft meets the collar and the rim with continuity g1.
Each body: a straight collar with an inward flange at the top, a loft from the collar's circle to the opening's
rounded square, and a short straight rim at the opening. The inside is the same construction moved in by the wall
and cut away. The collar's circle is drawn as eight arcs whose joints sit at the same angles as the opening's eight
joints, so the loft's walls pair the joints and its seams run straight down.

The Diffuser hangs from a printed Mounting Plate by three M3 x 8 screws up through its flange into heat-set inserts.
The plate is clamped onto an E27 lampholder's 40 x 2.5 shade thread by the lampholder's shade ring (reference bodies,
from the cited sheets).

World: Z up, Z = 0 the flange's top face (where the Diffuser meets the plate), the lamp hanging below.
open_w and corner_s change only the opening and the transition: the collar, flange, holes and plate are placed from
Z = 0 by fixed constants, so they are the same at every setting.
"""
import json, os, math, re

here = os.path.dirname(os.path.abspath(__file__))
c = []
SUB = {"plate": [], "diffuser": [], "tangent-study": []}
cur = [None]
PARAMS = []
def add(cmd, **p):
    k = {"command": cmd, "params": p}; c.append(k)
    if cmd == "parameters.add": PARAMS.append(k)
    elif cur[0]: SUB[cur[0]].append(k)
def par(n, e, cm, **kw): add("parameters.add", name=n, expression=e, comment=cm, **kw)

for n, e, cm in [
 ("open_w", "130 mm", "Opening width across the flats, outside. Range 100 to 160 mm."),
 ("corner_s", "25 mm", "Corner softness: how far each corner's curve runs along the sides from the sharp corner it replaces (the arc radius on the tangent study). Range 10 to 40 mm."),
 ("trans_h", "110 mm", "Transition height, collar to opening rim. Range 90 to 140 mm."),
 ("wall", "1.6 mm", "Wall thickness (four 0.4 mm perimeters). Range 1.2 to 2.4 mm."),
]:
    par(n, e, cm, favorite=True)
for n, e, cm in [
 ("Rc", "42 mm", "Collar outside radius (84 mm collar)."),
 ("collar_h", "12 mm", "Straight collar height, flange included."),
 ("flange_t", "3 mm", "Flange thickness."),
 ("flange_id", "63 mm", "Flange hole: clears the 60 mm A60 bulb and the 55 mm shade ring as the Diffuser goes on."),
 ("rim_h", "6 mm", "Straight rim at the opening."),
 ("bolt_r", "36 mm", "Radius of the three M3 screws."),
 ("plate_t", "8 mm", "Mounting Plate thickness."),
 ("plate_hole", "41 mm", "Mounting Plate hole over the 40 mm shade thread (0.5 mm a side)."),
 ("thread_d", "40 mm", "E27 lampholder shade thread, 40 x 2.5 IEC 60399 (Vossloh-Schwabe 64601 sheet)."),
 ("ring_d", "55 mm", "E27 shade ring diameter (Vimar 02109 sheet)."),
 ("ring_h", "15 mm", "E27 shade ring height (Vimar 02109 sheet)."),
 ("ins_hole", "4.0 mm", "M3 x 5.7 insert hole (hardware/INVENTORY.md)."),
 ("ins_len", "5.7 mm", "M3 insert length."),
 ("clear_d", "3.4 mm", "M3 clearance, normal (ISO 273)."),
 ("f1", "0.3", "G2 corner: first inner control point's place along the side, as a share of corner_s."),
 ("f2", "0.62", "G2 corner: second inner control point's place along the side, as a share of corner_s."),
 ("study_dx", "220 mm", "Tangent study's offset along X."),
]:
    par(n, e, "Fixed constant: " + cm, **({"unit": ""} if n in ("f1", "f2") else {}))
for n, e, cm in [
 ("hw", "open_w / 2", "Half the opening, outside."),
 ("hwi", "open_w / 2 - wall", "Half the opening, inside."),
 ("csi", "corner_s - wall", "Corner softness, inside (the inside arc's radius on the tangent study)."),
 ("z_c", "-collar_h", "Collar's lower end, where the transition starts."),
 ("z_o", "-collar_h - trans_h", "Opening rim's top, where the transition ends."),
 ("phi", "atan((open_w / 2 - corner_s) / (open_w / 2))", "Angle of the outside opening's side-to-corner joints from the axes."),
 ("phii", "atan((open_w / 2 - corner_s) / (open_w / 2 - wall))", "Same, inside."),
 ("Rci", "Rc - wall", "Collar inside radius."),
]:
    par(n, e, "Derived: " + cm)

def neg(e): return f"-({e})"
def rot(p, k):
    x, y = p
    for _ in range(k): x, y = neg(y), x
    return [x, y]
def circle8(name, z, R, ph):
    """A circle of radius R as eight arcs, joints at +-ph from the axes and +-(90 - ph) to them."""
    add("sketch.create", plane="XY", name=name, offset=z)
    cx, sy, q = f"{R} * cos({ph})", f"{R} * sin({ph})", f"{R} * cos(45 deg)"
    side = ([cx, neg(sy)], [R, "0 mm"], [cx, sy]); corner = ([cx, sy], [q, q], [sy, cx])
    for k in range(4):
        for a, m, b in (side, corner):
            add("sketch.arc.three_point", start=rot(a, k), through=rot(m, k), end=rot(b, k))
    add("sketch.finish")
def square(name, z, h, s, g):
    """Rounded square, sides at +-h, corners replacing the last s of each side: G2 Bezier or G1 arc."""
    add("sketch.create", plane="XY", name=name, offset=z)
    hs = f"({h} - {s})"
    for k in range(4):
        add("sketch.line", points=[rot([h, neg(hs)], k), rot([h, hs], k)])
        if g == "g2":
            P = [[h, hs], [h, f"{hs} + f1 * {s}"], [h, f"{hs} + f2 * {s}"], [f"{hs} + f2 * {s}", h], [f"{hs} + f1 * {s}", h], [hs, h]]
            add("sketch.spline.control_point", points=[rot(p, k) for p in P], degree=5)
        else:
            q = f"{s} * cos(45 deg)"
            add("sketch.arc.three_point", start=rot([h, hs], k), through=rot([f"{hs} + {q}", f"{hs} + {q}"], k), end=rot([hs, h], k))
    add("sketch.finish")

def diffuser(B, g, sx):
    """Outer body B, inside cut, flange hole and screw holes. sx: suffix for unique feature names."""
    circle8(f"Collar{sx}", "z_c", "Rc", "phi")
    square(f"Opening{sx}", "z_o", "hw", "corner_s", g)
    add("solid.extrude", sketch=f"Collar{sx}", distance="collar_h", name=f"Collar{sx}", body_name=B)
    add("solid.loft", sections=[{"sketch": f"Collar{sx}"}, {"sketch": f"Opening{sx}"}], continuity=[g, g], operation="join",
        targets=[B], name=f"Transition{sx}")
    add("solid.extrude", sketch=f"Opening{sx}", distance="-rim_h", operation="join", targets=[B], name=f"Rim{sx}")
    I = f"Inside{sx}"
    circle8(f"Inside Collar{sx}", "z_c", "Rci", "phii")
    square(f"Inside Opening{sx}", "z_o", "hwi", "csi", g)
    add("solid.extrude", sketch=f"Inside Collar{sx}", distance="collar_h - flange_t", name=f"Inside Collar{sx}", body_name=I)
    add("solid.loft", sections=[{"sketch": f"Inside Collar{sx}"}, {"sketch": f"Inside Opening{sx}"}], continuity=[g, g],
        operation="join", targets=[I], name=f"Inside Transition{sx}")
    add("solid.extrude", sketch=f"Inside Opening{sx}", distance="-rim_h - 1 mm", operation="join", targets=[I], name=f"Inside Rim{sx}")
    add("solid.combine", target=B, tools=[I], operation="cut", name=f"Hollow{sx}")
    add("solid.cylinder", base=["0 mm", "0 mm", "-flange_t - 1 mm"], axis="Z", diameter="flange_id", height="flange_t + 2 mm",
        operation="cut", targets=[B], name=f"Flange Hole{sx}")
    for j, a in enumerate(ANG):
        add("solid.hole", position=[f"bolt_r * cos({a} deg)", f"bolt_r * sin({a} deg)", "0 mm"], direction=[0, 0, -1],
            diameter="clear_d", depth="flange_t", type="simple", name=f"Screw Hole {j+1}{sx}", targets=[B])
ANG = (90, 210, 330)
BR = 36.0

# ---------------- Tangent study (G1), built at the origin, then moved beside ----------------
cur[0] = "tangent-study"
diffuser("Diffuser Tangent", "g1", " T")
add("solid.move", bodies=["Diffuser Tangent"], translate=["study_dx", "0 mm", "0 mm"], name="Place Tangent Study")
add("body.print_face", body="Diffuser Tangent", point=[220 + 38.0, 0.0, 0.0])

# ---------------- Diffuser (G2) ----------------
cur[0] = "diffuser"
diffuser("Diffuser", "g2", "")
add("body.print_face", body="Diffuser", point=[38.0, 0.0, 0.0])
cur[0] = "diffuser"
add("parts.insert", family="socket_head_cap_screw", size="M3", length=8, name="Flange Screw 90",
    point=[0.0, 36.0, -3.0], direction=[0, 0, -1])
for a in ANG[1:]:
    add("parts.insert", family="socket_head_cap_screw", size="M3", length=8, name=f"Flange Screw {a}",
        point=[round(BR * math.cos(math.radians(a)), 4), round(BR * math.sin(math.radians(a)), 4), -3.0], direction=[0, 0, -1])
for j in range(3): add("body.rename", body=f"Body{j+1}", name=f"Flange Screw {j+1}")

# ---------------- Mounting Plate ----------------
cur[0] = "plate"
add("solid.cylinder", base=["0 mm", "0 mm", "0 mm"], axis="Z", diameter="2 * Rc", height="plate_t", name="Mounting Plate", body_name="Mounting Plate")
add("solid.cylinder", base=["0 mm", "0 mm", "-1 mm"], axis="Z", diameter="plate_hole", height="plate_t + 2 mm", operation="cut",
    targets=["Mounting Plate"], name="Thread Hole")
for j, a in enumerate(ANG):
    add("solid.hole", position=[f"bolt_r * cos({a} deg)", f"bolt_r * sin({a} deg)", "0 mm"], direction=[0, 0, 1],
        diameter="ins_hole", depth="ins_len + 0.8 mm", type="simple", name=f"Insert Hole {j+1}", targets=["Mounting Plate"])
add("body.print_face", body="Mounting Plate", point=[38.0, 0.0, 8.0])
cur[0] = None

# ---------------- Reference bodies: the E27 lampholder's shade thread and shade ring ----------------
add("solid.cylinder", base=["0 mm", "0 mm", "-ring_h"], axis="Z", diameter="ring_d", height="ring_h", name="Ref Shade Ring", body_name="Ref Shade Ring")
add("solid.cylinder", base=["0 mm", "0 mm", "-ring_h - 1 mm"], axis="Z", diameter="thread_d", height="ring_h + 2 mm", operation="cut",
    targets=["Ref Shade Ring"], name="Ref Shade Ring Bore")
add("solid.cylinder", base=["0 mm", "0 mm", "-ring_h + 0.5 mm"], axis="Z", diameter="thread_d", height="ring_h + plate_t + 3 mm",
    name="Ref Lampholder Thread", body_name="Ref Lampholder Thread")

def tool_paths():
    """2.5 mm hex key keep-outs (6 mm across, for a ball driver's shank) from each screw head straight down past the rim."""
    k = []
    for j, a in enumerate(ANG):
        k.append({"command": "solid.cylinder", "params": {"base": [round(BR * math.cos(math.radians(a)), 4), round(BR * math.sin(math.radians(a)), 4), -6.0],
                  "axis": [0, 0, -1], "diameter": "6 mm", "height": "collar_h + trans_h + rim_h + 30 mm", "name": f"Tool Path {j+1}", "body_name": f"Tool Path {j+1}"}})
    return k

if __name__ == "__main__":
    json.dump({"commands": c}, open(os.path.join(here, "build.json"), "w"), indent=1)
    x = list(c)
    def Xp(bodies, t): x.append({"command": "solid.move", "params": {"bodies": bodies, "translate": t, "name": "Explode " + bodies[0]}})
    Xp(["Mounting Plate"], [0, 0, 45]); Xp(["Diffuser"], [0, 0, -70])
    json.dump({"commands": x}, open(os.path.join(here, "exploded-build.json"), "w"), indent=1)
    os.makedirs(os.path.join(here, "opening-test"), exist_ok=True)
    for nm, ch in (("before", {}), ("after", {"open_w": "150 mm", "corner_s": "35 mm"})):
        t = list(c) + [{"command": "parameters.change", "params": {"name": k, "expression": v}} for k, v in ch.items()] + tool_paths() \
            + [{"command": "inspect.interference"}]
        json.dump({"commands": t}, open(os.path.join(here, "opening-test", f"{nm}.build.json"), "w"), indent=1)
        # zebra view of both versions alone (no plate, screws or reference bodies): snapshot this with a GPU or Mesa's
        # llvmpipe; the CPU rasterizer draws no surface analysis
        z = PARAMS + SUB["tangent-study"] + [k for k in SUB["diffuser"] if k["command"] not in ("parts.insert", "body.rename")] \
            + [{"command": "parameters.change", "params": {"name": k, "expression": v}} for k, v in ch.items()] \
            + [{"command": "inspect.zebra", "params": {"stripes": 20}}]
        json.dump({"commands": z}, open(os.path.join(here, "opening-test", f"zebra-{nm}.build.json"), "w"), indent=1)
    os.makedirs(os.path.join(here, "subassemblies"), exist_ok=True)
    for n, cmds in SUB.items():
        json.dump({"commands": PARAMS + cmds}, open(os.path.join(here, "subassemblies", f"{n}.build.json"), "w"), indent=1)
