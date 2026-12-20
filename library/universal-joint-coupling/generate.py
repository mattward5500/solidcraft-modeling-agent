"""Writes build.json, exploded-build.json, the pose scripts and the subassembly scripts for universal-joint-coupling.
Edit this, not those.

A single Cardan joint. The Spider, a printed 14 mm cube, carries four 4 x 12 mm dowel pins pressed 6 mm into it, two
along X into the Input Yoke's ears and two along Y into the Output Yoke's ears. A printed clip over each ear covers the
pin's end. Each yoke has a hub for its own shaft (d1 and d2), held by an M3 cup-point set screw in an M3 insert.
Everything round the joint (the Spider, the ears, the bridges, the clips) is fixed, so the joint's centre and its
working angle (30 deg) stay the same for every shaft: only the hubs' bores change.

World: the Input Yoke's axis on -Z, the joint's centre at the origin. ax turns the Spider and the Output Yoke about X
(the input pins), ay turns the Output Yoke about the Spider's Y (the output pins).
"""
import json, os
here = os.path.dirname(os.path.abspath(__file__))
c = []
SUB = {"input": [], "spider": [], "output": []}
cur = [None]
PARAMS = []
def add(cmd, **p):
    k = {"command": cmd, "params": p}; c.append(k)
    if cmd == "parameters.add": PARAMS.append(k)
    elif cur[0]: SUB[cur[0]].append(k)
def par(n, e, cm, **kw): add("parameters.add", name=n, expression=e, comment=cm, **kw)
par("d1", "8 mm", "Input shaft diameter. Range 4 to 10 mm.", favorite=True)
par("d2", "5 mm", "Output shaft diameter. Range 4 to 10 mm.", favorite=True)
par("ax", "0 deg", "Bend about the input pins (X). Range -30 to 30 deg.", favorite=True)
par("ay", "0 deg", "Bend about the output pins (the Spider's Y). Range -30 to 30 deg.", favorite=True)
par("sc", "0.2 mm", "Bores' diameter over the shaft. Range 0.1 to 0.4 mm.")
par("ec", "0.2 mm", "Ear holes' diameter over the 4 mm pins (they turn there). Range 0.1 to 0.4 mm.")
par("pc", "0 mm", "Spider holes' diameter over the pins (0 is a press fit). Range -0.05 to 0.1 mm.")
for n, e, cm in [
 ("pin_d", "4 mm", "Dowel pin: 4 x 12 mm, DIN 6325 / ISO 8734 m6 (hardware/INVENTORY.md)."), ("pin_dp", "5 mm", "Pins' depth in the Spider: the X and Y holes meet only at a corner."),
 ("sp", "14 mm", "Spider cube."), ("ri", "7.5 mm", "Ears' inner face: 0.5 mm off the Spider."), ("ro", "14 mm", "Ears' outer face: flush with the pins' ends."),
 ("ew", "10 mm", "Ear and bridge width."), ("zb", "14 mm", "Bridges' inner face: the other yoke's ear tips clear it at 30 deg."), ("bt", "5 mm", "Bridge thickness."),
 ("hub_d", "22 mm", "Hub diameter: an M3 insert's 5.7 mm fits the wall for shafts up to 10 mm."), ("hub_l", "14 mm", "Hub length."),
 ("ins_hole", "4.0 mm", "M3 x 5.7 insert hole (hardware/INVENTORY.md)."),
 ("ct", "1.2 mm", "Clip thickness."), ("ch", "8 mm", "Clip height, over the pin."), ("ca", "4 mm", "Clip arms' length along the ear."),
 ("amax", "30 deg", "Working angle: the largest bend checked clear in every direction."),
]: par(n, e, "Fixed constant: " + cm)

def sk(name, z=None): add("sketch.create", plane="XY", name=name, **({"offset": z} if z is not None else {}))
def box(x0, x1, y0, y1): add("sketch.rectangle.two_point", p0=[x0, y0], p1=[x1, y1])
def blk(name, x0, x1, y0, y1, z0, dz, body=None, target=None, op="join"):
    sk(name, z0); box(x0, x1, y0, y1); add("sketch.finish")
    if body: add("solid.extrude", sketch=name, distance=dz, name=name, body_name=body)
    else: add("solid.extrude", sketch=name, distance=dz, operation=op, targets=[target], name=name)
def cyl(name, base, axis, d, h, target, op="join"): add("solid.cylinder", base=base, axis=axis, diameter=d, height=h, operation=op, targets=[target], name=name)
def hole(name, pos, d, depth, target, direction): add("solid.hole", position=pos, diameter=d, depth=depth, type="simple", name=name, targets=[target], direction=direction)
def yoke(body, sgn, along_y, shaft):
    """A yoke on the -Z side (sgn -1, ears along X) or the +Z side (sgn +1, ears along Y)."""
    X = (lambda a, b: (b, a)) if along_y else (lambda a, b: (a, b))      # swap X and Y for the output yoke
    zb0 = "-(zb + bt)" if sgn < 0 else "zb"
    x0, x1, y0, y1 = *X("-ro", "ro"), *X("-ew/2", "ew/2")[0:0], 0, 0
    (bx0, by0), (bx1, by1) = X("-ro", "-ew/2"), X("ro", "ew/2")
    blk(f"{body} Bridge", bx0, bx1, by0, by1, zb0, "bt", body=body)
    for i, s in enumerate((-1, 1)):
        (ex0, ey0), (ex1, ey1) = X(f"{s}*ri" if s > 0 else "-ro", "-ew/2"), X("ro" if s > 0 else "-ri", "ew/2")
        blk(f"{body} Ear {i+1}", ex0, ex1, ey0, ey1, "-zb" if sgn < 0 else "0 mm", "zb", target=body)
        ax_ = [0, 1, 0] if along_y else [1, 0, 0]
        base = ["0 mm", f"{s}*ri", "0 mm"] if along_y else [f"{s}*ri", "0 mm", "0 mm"]
        cyl(f"{body} Ear {i+1} Round", base, [a*s for a in ax_], "ew", "ro - ri", body)
        hpos = ["0 mm", f"{s}*ro", "0 mm"] if along_y else [f"{s}*ro", "0 mm", "0 mm"]
        hole(f"{body} Ear {i+1} Pin Hole", hpos, "pin_d + ec", "ro - ri", body, [a*-s for a in ax_])
    hz = "-(zb + bt + hub_l)" if sgn < 0 else "zb + bt"
    cyl(f"{body} Hub", ["0 mm", "0 mm", hz], "Z", "hub_d", "hub_l", body)
    hole(f"{body} Bore", ["0 mm", "0 mm", hz if sgn < 0 else "zb + bt + hub_l"], f"{shaft} + sc", "hub_l", body, [0, 0, 1 if sgn < 0 else -1])
    zm = "-(zb + bt + hub_l/2)" if sgn < 0 else "zb + bt + hub_l/2"
    if along_y: hole(f"{body} Set Screw Insert", ["hub_d/2", "0 mm", zm], "ins_hole", "hub_d/2", body, [-1, 0, 0])
    else: hole(f"{body} Set Screw Insert", ["0 mm", "-hub_d/2", zm], "ins_hole", "hub_d/2", body, [0, 1, 0])
def clip(body, s, along_y):
    """A U clip over an ear's outer face, its arms along the ear's sides."""
    X = (lambda a, b: (b, a)) if along_y else (lambda a, b: (a, b))
    out0, out1 = (f"{s}*ro", f"{s}*(ro + ct)") if s > 0 else (f"-(ro + ct)", "-ro")
    arm0, arm1 = (f"{s}*(ro - ca)", "ro") if s > 0 else ("-ro", "-(ro - ca)")
    (a, b), (cc, d) = X(out0, "-(ew/2 + ct)"), X(out1, "ew/2 + ct")
    blk(f"{body} Plate", a, cc, b, d, "-ch/2", "ch", body=body)
    for j, (y0, y1) in enumerate((("ew/2", "ew/2 + ct"), ("-(ew/2 + ct)", "-ew/2"))):
        (a, b), (cc, d) = X(arm0, y0), X(arm1, y1)
        blk(f"{body} Arm {j+1}", a, cc, b, d, "-ch/2", "ch", target=body)

# ---- Input Yoke, fixed, with its two clips
cur[0] = "input"
yoke("Input Yoke", -1, False, "d1")
add("body.print_face", body="Input Yoke", point=[9, 0, -33])
for i, s in enumerate((1, -1)):
    clip(f"Input Clip {i+1}", s, False)
    add("body.print_face", body=f"Input Clip {i+1}", point=[s*15.2, 0, 0])

# ---- Spider with its four pin holes, turned by ax
cur[0] = "spider"
blk("Spider", "-sp/2", "sp/2", "-sp/2", "sp/2", "-sp/2", "sp", body="Spider")
for i, (p, dr) in enumerate((([7, 0, 0], [-1, 0, 0]), ([-7, 0, 0], [1, 0, 0]), ([0, 7, 0], [0, -1, 0]), ([0, -7, 0], [0, 1, 0]))):
    hole(f"Spider Pin Hole {i+1}", [f"{v}*sp/14" if v else "0 mm" for v in p], "pin_d + pc", "pin_dp", "Spider", dr)
add("body.print_face", body="Spider", point=[0, 0, -7])
add("solid.move", bodies=["Spider"], origin=[0, 0, 0], axis=[1, 0, 0], angle="ax", name="Spider to ax")

# ---- Output Yoke and its clips: turned by ay about Y, then with the Spider by ax about X
cur[0] = "output"
yoke("Output Yoke", 1, True, "d2")
add("body.print_face", body="Output Yoke", point=[0, 9, 33])
OUT = ["Output Yoke"]
for i, s in enumerate((1, -1)):
    clip(f"Output Clip {i+1}", s, True)
    add("body.print_face", body=f"Output Clip {i+1}", point=[0, s*15.2, 0]); OUT.append(f"Output Clip {i+1}")
add("solid.move", bodies=OUT, origin=[0, 0, 0], axis=[0, 1, 0], angle="ay", name="Output Yoke to ay")
add("solid.move", bodies=OUT, origin=[0, 0, 0], axis=[1, 0, 0], angle="ax", name="Output Yoke to ax")

add("inspect.interference")
json.dump({"commands": c}, open(os.path.join(here, "build.json"), "w"), indent=1)
x = [k for k in c if k["command"] not in ("inspect.interference", "body.print_face")]
x += [{"command": "solid.move", "params": {"bodies": OUT, "translate": [0, 0, 40], "name": "Explode Output Yoke"}},
      {"command": "solid.move", "params": {"bodies": ["Input Yoke", "Input Clip 1", "Input Clip 2"], "translate": [0, 0, -40], "name": "Explode Input Yoke"}},
      {"command": "solid.move", "params": {"bodies": ["Input Clip 1"], "translate": [15, 0, 0], "name": "Explode Input Clip 1"}},
      {"command": "solid.move", "params": {"bodies": ["Input Clip 2"], "translate": [-15, 0, 0], "name": "Explode Input Clip 2"}},
      {"command": "solid.move", "params": {"bodies": ["Output Clip 1"], "translate": [0, 15, 0], "name": "Explode Output Clip 1"}},
      {"command": "solid.move", "params": {"bodies": ["Output Clip 2"], "translate": [0, -15, 0], "name": "Explode Output Clip 2"}}]
json.dump({"commands": x}, open(os.path.join(here, "exploded-build.json"), "w"), indent=1)
os.makedirs(os.path.join(here, "subassemblies"), exist_ok=True)
for n, cmds in SUB.items():
    json.dump({"commands": PARAMS + cmds}, open(os.path.join(here, "subassemblies", f"{n}.build.json"), "w"), indent=1)
