"""Writes build.json for crown-wedge. Edit this, not build.json.

Silhouette first: the side profile z(x) (one crest, monotone either side, zero slope at the crest) and the plan outline h(x)
(a superellipse half-width) are drawn as functions of named controls. Each station is a YZ arch section whose crown comes from z(x)
and whose width comes from h(x). The loft closes at both ends in a pinpoint section, so no flat cut ends the body."""
import json, sys

c = []
def add(cmd, **p): c.append({"command": cmd, "params": p})
def par(n, e, cm, unitless=False, fav=False):
    add("parameters.add", name=n, expression=e, comment=cm, **({"unit": "none"} if unitless else {}), **({"favorite": True} if fav else {}))

par("L", "120 mm", "Overall length along X. Range 90 to 150 mm.", fav=True)
par("W", "56 mm", "Overall width of the base outline. Range 40 to 80 mm.", fav=True)
par("crest_h", "24 mm", "Height of the single crest above the base. Range 16 to 32 mm.", fav=True)
par("end_h", "8 mm", "Height of the profile at both ends. Range 4 to 12 mm.")
par("crest_x", "55.2 mm", "Crest position measured from the tail end (0.46 L at the defaults). Range 0.42 L to 0.54 L (50.4 to 64.8 mm at L = 120).", fav=True)
par("rise", "0.12", "Slope of the side profile at the tail end, as rise over run. Range 0 to 0.5.", unitless=True)
par("fall", "0.35", "Slope of the side profile at the nose end, as fall over run. Range 0 to 0.6.", unitless=True)
par("arch_n", "2.4", "Squareness of every arch section (2 is an ellipse). Range 2 to 3.5.", unitless=True)
par("plan_n", "2.8", "Squareness of the plan outline (2 is an ellipse). Range 2 to 4.", unitless=True)
par("tip_w", "0.5 mm", "Half-width of the pinpoint section that closes each end. Range 0.3 to 1 mm.")

OFFS = [0, 0.4, 1.2, 2.6, 5, 8.5, 13, 19, 27, 35, 43, 51]          # mm from each end at L = 120, as fractions of L/2
FR = [o/60 for o in OFFS]
S = sorted({round(-1 + f, 6) for f in FR} | {round(1 - f, 6) for f in FR} | {0.0})
def herm(t, p0, p1, m0, m1):
    return f"(({p0})*(2*({t})^3-3*({t})^2+1) + ({p1})*(-2*({t})^3+3*({t})^2) + ({m0})*(({t})^3-2*({t})^2+({t})) + ({m1})*(({t})^3-({t})^2))"
UA = [1, 0.9, 0.72, 0.45, 0.0]   # arch points across the half width, outer to centre
for i, s in enumerate(S):
    xr = f"L/2*(1 + {s})"                                        # station position from the tail end
    tl = f"min(max(({xr})/crest_x, 0), 1)"
    tr = f"min(max((({xr}) - crest_x)/(L - crest_x), 0), 1)"
    zl = herm(tl, "end_h", "crest_h", "rise*crest_x", "0 mm")
    zr = herm(tr, "crest_h", "end_h", "0 mm", "-fall*(L - crest_x)")
    par(f"z_{i}", f"{zl} + {zr} - crest_h", f"Derived: crown height at station {i}, x = {s} of the half length (left piece, then right piece; each is monotone, so there is one crest).")
    if abs(s) == 1:
        par(f"h_{i}", "tip_w", f"Derived: half-width of the pinpoint closing section at station {i}.")
    else:
        par(f"h_{i}", f"W/2*(1 - {abs(s)}^plan_n)^(1/plan_n)", f"Derived: half-width at station {i} from the superellipse plan outline.")
for i, s in enumerate(S):
    add("sketch.create", plane="YZ", name=f"Section {i + 1}", offset=f"L/2*{s}")
    pts = []
    for u in UA:
        z = "0 mm" if u == 1 else f"z_{i}*(1 - {u}^arch_n)^(1/arch_n)"
        pts.append([f"-h_{i}*{u}", z])
    for u in reversed(UA[:-1]):
        z = "0 mm" if u == 1 else f"z_{i}*(1 - {u}^arch_n)^(1/arch_n)"
        pts.append([f"h_{i}*{u}", z])
    add("sketch.spline.fit_point", points=pts)
    add("sketch.line", points=[pts[-1], pts[0]])
    add("sketch.constraint.fix", entities=["s1", "l1"], fixed=True)
    add("sketch.finish")
add("solid.loft", sections=[{"sketch": f"Section {i + 1}"} for i in range(len(S))], name="Wedge Loft", body_name="Wedge")
add("body.print_face", body="Wedge", point=[0, 0, 0])
json.dump({"commands": c}, open(sys.argv[1] if len(sys.argv) > 1 else "build.json", "w"), indent=1)
