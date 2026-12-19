"""Writes build.json, exploded-build.json and the subassembly scripts for mug-with-swept-handle. Edit this, not those.

A mug: a body revolved from a half-section (rounded foot, straight wall, full-round lip), and a handle swept along a
path in the mug's mid-plane (a short straight run out of the wall, a spline loop, a straight run back in) with an
elliptical section. The handle is joined to the body and both joints are blended with a fillet. The path's straight runs start d_in inside the
wall, short of the inside, so the handle's ends stay buried in the wall at every diameter.

Why it rebuilds at every diameter: the model is built with the handle side of the wall at X = 0 (the body's axis at
X = -R), so the handle, its path and both blend edges stay where they are when the diameter changes; only the far
side of the body moves. Each blend edge is picked at the top of its joint on the mid-plane, (0, 0, z + section
half-height), which lies exactly on the joint's edge at every diameter. At the end everything moves +R in X, so the
finished mug's axis is the Z axis.

  One printed part, Mug (body, handle and blends in one body), and Contents, a reference body: the inside, brimful
  to the top of the wall, hidden.

World frame (finished): Z up, Z = 0 the base, the mug's axis on Z, the handle on +X.
"""
import json, sys, os

c = []
SUB = {}
cur = [None]
PARAMS = []
def add(cmd, **p):
    k = {"command": cmd, "params": p}; c.append(k)
    if cur[0]: SUB[cur[0]].append(k)
def par(n, e, cm, **kw):
    k = {"command": "parameters.add", "params": dict(name=n, expression=e, comment=cm, **kw)}; c.append(k); PARAMS.append(k)

par("dia", "82 mm", "Body outside diameter. Range 70 to 95 mm.", favorite=True)
par("r_blend", "3 mm", "Blend radius where the handle meets the body. Range 2 to 4 mm.", favorite=True)
F = [
 ("H", "95 mm", "Fixed: height to the top of the wall; the lip's full round rises wall / 2 above it."),
 ("wall", "3.5 mm", "Fixed: wall thickness."),
 ("base_t", "6 mm", "Fixed: base thickness."),
 ("r_foot", "4 mm", "Fixed: outside radius at the foot."),
 ("r_in", "6 mm", "Fixed: inside radius where the wall meets the base."),
 ("z_up", "77 mm", "Fixed: height of the handle's upper joint (its path's centre)."),
 ("z_lo", "27 mm", "Fixed: height of the handle's lower joint."),
 ("d_in", "2 mm", "Fixed: how far the handle's path reaches into the wall at each joint, so the join overlaps."),
 ("x_a", "6 mm", "Fixed: straight run of the path out of the wall before the loop."),
 ("reach", "30 mm", "Fixed: the loop's reach past the straight runs."),
 ("hw", "6 mm", "Fixed: handle section half-width, across the handle."),
 ("hh", "4.5 mm", "Fixed: handle section half-height, in the plane of the loop."),
]
for n, e, cm in F: par(n, e, cm)
Dv = [("R", "dia / 2", "Derived: body outside radius."), ("Ri", "dia / 2 - wall", "Derived: body inside radius.")]
for n, e, cm in Dv: par(n, e, cm)

def sk(name, plane, off=None): add("sketch.create", plane=plane, name=name, **({"offset": off} if off is not None else {}))
def fin(): add("sketch.finish")
# XZ sketches: sketch x is world X, sketch y is world -Z. Body axis at world X = -R.
def P(r, z): return [f"-R + ({r})", f"-({z})"]
AX = {"origin": ["-R", "0 mm", "0 mm"], "dir": [0, 0, 1]}

sk("Body Section", "XZ")
add("sketch.line", points=[P("0 * R", "0 * R"), P("R - r_foot", "0 * R")])
add("sketch.arc.center_point", center=P("R - r_foot", "r_foot"), start=P("R - r_foot", "0 * R"), end=P("R", "r_foot"), clockwise=True)
add("sketch.line", points=[P("R", "r_foot"), P("R", "H")])
add("sketch.arc.center_point", center=P("R - wall / 2", "H"), start=P("R", "H"), end=P("Ri", "H"), clockwise=True)
add("sketch.line", points=[P("Ri", "H"), P("Ri", "base_t + r_in")])
add("sketch.arc.center_point", center=P("Ri - r_in", "base_t + r_in"), start=P("Ri", "base_t + r_in"), end=P("Ri - r_in", "base_t"))
add("sketch.line", points=[P("Ri - r_in", "base_t"), P("0 * R", "base_t")])
add("sketch.line", points=[P("0 * R", "base_t"), P("0 * R", "0 * R")]); fin()
add("solid.revolve", sketch="Body Section", axis=AX, angle="360 deg", name="Body", body_name="Mug")

sk("Handle Path", "XZ")
add("sketch.line", points=[["-d_in", "-z_up"], ["x_a", "-z_up"]])
add("sketch.spline.fit_point", points=[["x_a", "-z_up"], ["x_a + reach * 0.7", "-(z_up - 3 mm)"], ["x_a + reach", "-(z_up + z_lo) / 2"],
                                       ["x_a + reach * 0.7", "-(z_lo + 3 mm)"], ["x_a", "-z_lo"]])
add("sketch.line", points=[["x_a", "-z_lo"], ["-d_in", "-z_lo"]])
add("sketch.constraint.tangent", a="l1", b="s1")
add("sketch.constraint.tangent", a="s1", b="l2")
fin()
sk("Handle Section", "YZ", "-d_in"); add("sketch.ellipse", center=["0 * hw", "z_up"], major=["hw", "z_up"], minor_radius="hh"); fin()
add("solid.sweep", sketch="Handle Section", path_sketch="Handle Path", path=["l1", "s1", "l2"], name="Handle", body_name="Handle")
add("solid.combine", target="Mug", tools=["Handle"], operation="join", name="Join Handle")
add("solid.fillet", edges=[[0, 0, 81.5], [0, 0, 31.5]], radius="r_blend", body="Mug", name="Blend")

sk("Inside Section", "XZ")
add("sketch.line", points=[P("0 * R", "base_t"), P("Ri - r_in", "base_t")])
add("sketch.arc.center_point", center=P("Ri - r_in", "base_t + r_in"), start=P("Ri - r_in", "base_t"), end=P("Ri", "base_t + r_in"), clockwise=True)
add("sketch.line", points=[P("Ri", "base_t + r_in"), P("Ri", "H")])
add("sketch.line", points=[P("Ri", "H"), P("0 * R", "H")])
add("sketch.line", points=[P("0 * R", "H"), P("0 * R", "base_t")]); fin()
add("solid.revolve", sketch="Inside Section", axis=AX, angle="360 deg", name="Inside", body_name="Contents")
add("solid.move", bodies=["Mug", "Contents"], translate=["R", "0 mm", "0 mm"], name="Centre")

add("browser.visibility", visible=False, items=["Contents"])
add("browser.visibility", visible=False, folder="sketches")
add("body.print_face", body="Mug", point=[0, 0, 0])
add("inspect.interference")
out = sys.argv[1] if len(sys.argv) > 1 else "build.json"
json.dump({"commands": c}, open(out, "w"), indent=1)
