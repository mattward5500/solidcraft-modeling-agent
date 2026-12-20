"""Writes build.json, exploded-build.json and the subassembly scripts for undulating-catchall-tray. Edit this, not those.

A printed catchall tray whose rim rises and falls in three lobes. The rim has six driven heights: three high points
(hi_1, hi_2, hi_3) and three low points between them (lo_1, lo_2, lo_3), each its own parameter. The body is a
revolved wall that leaves a flat, upright foot band with curvature continuity (G2), shelled to an even wall, then cut
from above by two lofts through upright section rectangles: their bottom edges carry the rim heights round the tray.

  tray   Tray: the shelled bowl with the lobed rim and three bumper seats in its foot.
  feet   Bumper 1, 2, 3: 3M Bumpon SJ5302 clear bumpers, drawn as their 7.92 x 2.16 mm envelope.

World frame: Z up from the bench face of the foot, the tray's axis on Z. Node angles are fixed: hi_1 at 90 deg (+Y),
then every 60 deg anticlockwise seen from above: lo_1 150, hi_2 210, lo_2 270, hi_3 330, lo_3 30.

How the rim stays local: the rim cut is lofted through an upright section every 15 deg. A section at a node carries
that node's height exactly. A section between two nodes carries a blend of those two heights only, weighted by the
smootherstep 6s^5 - 15s^4 + 10s^3 (s the fraction of the way from one node to the next), whose slope and curvature are
zero at both nodes. So a high or low point is a flat top or bottom of the rim, a node's parameter changes the sections
within 60 deg of it and no others, and every other node's section stays exactly where it was. The two lofts meet at
the hi_1 and lo_2 sections, each leaving its end section curvature-continuous (g2) with the straight extrusion of that
section, so the rim's top has no crease at the joins.
"""
import json, math, os, sys

c = []
SUB = {"tray": [], "feet": []}
cur = [None]
PARAMS = []
def add(cmd, **p):
    k = {"command": cmd, "params": p}; c.append(k)
    if cur[0]: SUB[cur[0]].append(k)
def par(n, e, cm, **kw):
    k = {"command": "parameters.add", "params": dict(name=n, expression=e, comment=cm, **kw)}; c.append(k); PARAMS.append(k)

# ---- driving parameters -------------------------------------------------------------------------------------
par("hi_1", "40 mm", "Rim height at high point 1 (90 deg, +Y), from the bench. Range 24 to 52 mm.", favorite=True)
par("hi_2", "34 mm", "Rim height at high point 2 (210 deg). Range 24 to 52 mm.", favorite=True)
par("hi_3", "30 mm", "Rim height at high point 3 (330 deg). Range 24 to 52 mm.", favorite=True)
par("lo_1", "18 mm", "Rim height at low point 1 (150 deg, between high points 1 and 2). Range 15 to 26 mm.", favorite=True)
par("lo_2", "20 mm", "Rim height at low point 2 (270 deg, -Y, between high points 2 and 3). Range 15 to 26 mm.", favorite=True)
par("lo_3", "16 mm", "Rim height at low point 3 (30 deg, between high points 3 and 1). Range 15 to 26 mm.", favorite=True)
par("foot_r", "58 mm", "Footprint: outer radius of the flat foot band. Range 52 to 64 mm.", favorite=True)
par("foot_h", "4 mm", "Height of the upright foot band the wall leaves from; keep it above the wall so the band shows inside. Range 4 to 6 mm.")
par("rise", "10 mm", "Wall's upright run above the foot band: the first three control points of the wall curve stand on one vertical line this tall, so the wall leaves the band with zero curvature (G2). Range 6 to 14 mm.")
par("bowl_r", "80 mm", "Wall curve's middle control point, radius. Range 76 to 86 mm.", favorite=True)
par("bowl_z", "30 mm", "Wall curve's middle control point, height. Range 26 to 34 mm.")
par("top_r", "98 mm", "Wall curve's end point, radius (the wall continues past the highest rim and is cut there). Range 94 to 104 mm.")
par("wall", "2.4 mm", "Wall and floor thickness (shell inward). Range 2 to 3.2 mm.", favorite=True)
par("edge_r", "1 mm", "Round on the foot's outer bottom edge. Range 0.5 to 1.5 mm.")
par("pad_d", "8.4 mm", "Bumper seat diameter: SJ5302 is 7.92 mm (DigiKey), plus 0.24 mm a side. Range 8.2 to 8.8 mm.")
par("pad_depth", "0.8 mm", "Bumper seat depth into the floor; the 2.16 mm bumper stands 1.36 mm proud. Range 0.5 to 1 mm.")
F = [
    ("z_top", "60 mm", "Fixed: height of the wall curve's end point, above the highest rim (52 mm)."),
    ("pad_od", "7.92 mm", "Fixed: 3M Bumpon SJ5302 diameter, 0.312 in (DigiKey attribute table)."),
    ("pad_t", "2.16 mm", "Fixed: 3M Bumpon SJ5302 thickness, 0.085 in (DigiKey attribute table)."),
]
for n, e, cm in F: par(n, e, cm)
D = [
    ("pad_pcd", "foot_r - 9 mm", "Derived: radius of the three bumper seats, 9 mm in from the foot band's outer face."),
    ("r_in", "foot_r - 25 mm", "Derived: inner edge of the rim cut's sections, inside the inner wall everywhere."),
    ("r_out", "top_r + 15 mm", "Derived: outer edge of the rim cut's sections, outside the outer wall everywhere."),
    ("z_cap", "z_top + 10 mm", "Derived: top of the rim cut's sections, above the wall's end."),
]
for n, e, cm in D: par(n, e, cm)

V = ["hi_1", "lo_1", "hi_2", "lo_2", "hi_3", "lo_3"]          # nodes at 90 + 60 k deg
def h_at(th):
    """Rim height expression at th deg: the two nearest nodes, blended by smootherstep."""
    k = int(math.floor((th - 90) / 60)) % 6
    s = ((th - 90) % 60) / 60
    if s == 0: return V[k]
    S = s ** 3 * (10 - 15 * s + 6 * s * s)
    return f"{V[k]} * {1 - S:.12f} + {V[(k + 1) % 6]} * {S:.12f}"

# ============ tray ==========================================================================================
cur[0] = "tray"
add("sketch.create", plane={"origin": [0, 0, 0], "x_dir": [1, 0, 0], "y_dir": [0, 0, 1]}, name="Wall Profile")
add("sketch.line", points=[["0 mm", "0 mm"], ["foot_r", "0 mm"], ["foot_r", "foot_h"]])
add("sketch.spline.control_point", points=[["foot_r", "foot_h"], ["foot_r", "foot_h + rise / 2"], ["foot_r", "foot_h + rise"],
                                           ["bowl_r", "bowl_z"], ["top_r", "z_top"]])
add("sketch.line", points=[["top_r", "z_top"], ["0 mm", "z_top"], ["0 mm", "0 mm"]])
add("sketch.finish")
add("solid.revolve", sketch="Wall Profile", axis="Z", name="Bowl", body_name="Tray")
add("solid.fillet", edges=[[0, -58, 0]], radius="edge_r", body="Tray", name="Foot Edge Round")
add("solid.shell", faces=[[0, 0, 60]], thickness="wall", body="Tray", name="Shell")
for th in range(90, 450, 15):
    r = math.radians(th)
    add("sketch.create", plane={"origin": [0, 0, 0], "x_dir": [round(math.cos(r), 12), round(math.sin(r), 12), 0], "y_dir": [0, 0, 1]},
        name=f"Rim Section {th:03d}")
    hz = h_at(th)
    add("sketch.line", closed=True, points=[["r_in", hz], ["r_out", hz], ["r_out", "z_cap"], ["r_in", "z_cap"]])
    add("sketch.finish")
for i, (a, b) in enumerate([(90, 270), (270, 450)]):
    secs = [{"sketch": f"Rim Section {(th if th < 450 else 90):03d}"} for th in range(a, b + 1, 15)]
    add("solid.loft", sections=secs, continuity=["g2", "g2"], operation="cut", targets=["Tray"], name=f"Rim Cut {i + 1}")
add("sketch.create", plane="XY", name="Bumper Seats")
for k in range(3):
    a = 90 + 120 * k
    add("sketch.circle.center", center=[f"pad_pcd * cos({a} deg)", f"pad_pcd * sin({a} deg)"], diameter="pad_d")
add("sketch.finish")
add("solid.extrude", sketch="Bumper Seats", distance="pad_depth", operation="cut", targets=["Tray"], name="Bumper Seat Cut")
cur[0] = None

# ============ feet (bought) =================================================================================
cur[0] = "feet"
for k in range(3):
    a = 90 + 120 * k
    add("sketch.create", plane="XY", offset="pad_depth - pad_t", name=f"Bumper {k + 1} Outline")
    add("sketch.circle.center", center=[f"pad_pcd * cos({a} deg)", f"pad_pcd * sin({a} deg)"], diameter="pad_od")
    add("sketch.finish")
    add("solid.extrude", sketch=f"Bumper {k + 1} Outline", distance="pad_t", name=f"Bumper {k + 1}", body_name=f"Bumper {k + 1}")
cur[0] = None

add("browser.visibility", visible=False, folder="sketches")
add("body.print_face", body="Tray", point=[0, 0, 0])
add("inspect.interference")

out = sys.argv[1] if len(sys.argv) > 1 else "build.json"
here = os.path.dirname(os.path.abspath(out))
json.dump({"commands": c}, open(out, "w"), indent=1)
x = [k for k in c if k["command"] not in ("inspect.interference", "body.print_face")]
for k in range(3):
    x.append({"command": "solid.move", "params": {"bodies": [f"Bumper {k + 1}"], "translate": ["0 mm", "0 mm", "-25 mm"], "name": f"Explode Bumper {k + 1}"}})
json.dump({"commands": x}, open(os.path.join(here, "exploded-build.json"), "w"), indent=1)
os.makedirs(os.path.join(here, "subassemblies"), exist_ok=True)
for name, cmds in SUB.items():
    json.dump({"commands": PARAMS + cmds + [{"command": "browser.visibility", "params": {"visible": False, "folder": "sketches"}}]}, open(os.path.join(here, "subassemblies", f"{name}.build.json"), "w"), indent=1)
