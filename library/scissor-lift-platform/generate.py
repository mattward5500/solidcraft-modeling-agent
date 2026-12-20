"""Writes build.json, exploded-build.json and the subassembly scripts for scissor-lift-platform. Edit this, not those.

A single-stage scissor lift. Each side has two crossed links of length L: Link A (inner) from a fixed pivot on the Base
at X = 0 to the Top Slider, Link B (outer) from the Base Slider to a fixed pivot on the Platform at X = 0, pinned to
each other at their middles. The two sliders run along X in through-slots in the Base and the Platform, guided by a
tongue. An M5 rod, turned by the Knob outside the Base's end block, drives the Base Slider through a captive M5 nut, so
the slider's X (the span s = L cos th) sets the height h = L sin th. ht (0 to 1) takes th from 15 to 55 degrees; the
slots are as long as the stroke L (cos 15 - cos 55) plus the slider. Every pivot is an M3 x 10 through a link into an
M3 insert.

World: X along the lift from the fixed pivots, Y across (Link A at |Y| 27 to 33, Link B at 33.5 to 39.5), Z up from the
Base's underside; the bottom pivots at Z = zb, the top pivots at zb + h.
"""
import json, os
here = os.path.dirname(os.path.abspath(__file__))
c = []
SUB = {"base": [], "platform": [], "links": []}
cur = [None]
PARAMS = []
def add(cmd, **p):
    k = {"command": cmd, "params": p}; c.append(k)
    if cmd == "parameters.add": PARAMS.append(k)
    elif cur[0]: SUB[cur[0]].append(k)
def par(n, e, cm, **kw): add("parameters.add", name=n, expression=e, comment=cm, **kw)
par("L", "120 mm", "Link length, pivot to pivot. Range 80 to 160 mm.", favorite=True)
par("ht", "0.5", "Height: 0 lowest (links at 15 deg), 1 highest (55 deg). Range 0 to 1.", unit="", favorite=True)
par("piv_c", "0.4 mm", "Pivot holes' diameter over the M3 screw's 3 mm. Range 0.2 to 0.6 mm.")
par("tg_c", "0.3 mm", "Slots' width over the sliders' 10 mm tongues. Range 0.2 to 0.6 mm.")
for n, e, cm in [
 ("th0", "15 deg", "Links' angle at the lowest position."), ("th1", "55 deg", "Links' angle at the highest position."),
 ("lw", "12 mm", "Link width."), ("lth", "6 mm", "Link thickness: holds an M3 x 5.7 insert at its middle."), ("gp", "0.5 mm", "Gap between neighbours along Y."),
 ("ya", "27 mm", "Link A's inner face (|Y|)."), ("tb", "6 mm", "Base and Platform plate thickness."), ("zb", "14 mm", "Bottom pivots' height."),
 ("ew", "8 mm", "Ears' thickness (Y)."), ("sh", "8 mm", "Sliders' half length (X)."), ("tgw", "10 mm", "Sliders' tongue width."), ("tgh", "5 mm", "Tongue height into the slot."),
 ("wb", "45 mm", "Base and Platform half width (Y)."),
 ("ins_hole", "4.0 mm", "M3 x 5.7 insert hole (hardware/INVENTORY.md)."), ("ins_dp", "6.5 mm", "Insert hole depth."), ("sins_dp", "4.2 mm", "Short M3 x 3.4 insert hole depth (hardware/INVENTORY.md)."),
 ("clear_d", "3.4 mm", "M3 clearance (ISO 273)."), ("cb_d", "6 mm", "Counterbore for an M3 socket head (ISO 4762)."),
 ("rod_hole", "5.5 mm", "Clearance for the M5 rod."), ("nut_af", "8.1 mm", "Pocket for an M5 nut, 8 mm across flats (DIN 934)."), ("nut_h", "4.2 mm", "Pocket for the nut's 4 mm height."),
 ("hxr", "nut_af/sqrt(3)", "Knob's hex pocket: corner radius."), ("knob_d", "24 mm", "Knob diameter."), ("knob_l", "12 mm", "Knob length."),
]: par(n, e, "Fixed constant: " + cm)
for n, e, cm in [
 ("th", "th0 + ht*(th1 - th0)", "Links' angle now."), ("s", "L*cos(th)", "Span: the sliding pivots' X."), ("h", "L*sin(th)", "Height between the pivot rows."),
 ("s0", "L*cos(th0)", "Span at the lowest position (the sliders' far end)."), ("s1", "L*cos(th1)", "Span at the highest position (their near end)."),
 ("zpt", "zb + h", "Top pivots' height."), ("yb", "ya + lth + gp", "Link B's inner face."),
 ("xe", "s0 + sh + 6 mm", "End block's inner face: the slider's far end, a 4 mm jam nut and 2 mm."),
 ("rod_len", "xe + 10 mm + 0.5 mm + knob_l + 1 mm - (s1 - sh - 2 mm)", "M5 rod length: 2 mm behind the slider at its near end to 1 mm beyond the Knob."),
]: par(n, e, "Derived: " + cm)

def sk(name, z=None): add("sketch.create", plane="XY", name=name, **({"offset": z} if z is not None else {}))
def box(x0, x1, y0, y1): add("sketch.rectangle.two_point", p0=[x0, y0], p1=[x1, y1])
def ext(sketch, dist, body=None, op="join", target=None):
    if body: add("solid.extrude", sketch=sketch, distance=dist, name=sketch, body_name=body)
    else: add("solid.extrude", sketch=sketch, distance=dist, operation=op, targets=[target], name=sketch)
def blk(name, x0, x1, y0, y1, z0, dz, body=None, target=None, op="join"):
    sk(name, z0); box(x0, x1, y0, y1); add("sketch.finish"); ext(name, dz, body=body, target=target, op=op)
def hole(name, pos, d, depth, target, direction=None, **kw):
    add("solid.hole", position=pos, diameter=d, depth=depth, type=kw.pop("type", "simple"), name=name, targets=[target], **({"direction": direction} if direction else {}), **kw)

# ---- Base: plate with the slider's slot, two ears for Link A, the end block for the rod, four mounting holes
cur[0] = "base"
blk("Base Plate", "-10 mm", "xe + 10 mm", "-wb", "wb", "0 mm", "tb", body="Base")
blk("Base Slot", "s1 - sh - 1 mm", "s0 + sh + 1 mm", "-(tgw + tg_c)/2", "(tgw + tg_c)/2", "0 mm", "tb", target="Base", op="cut")
for i, s in enumerate((-1, 1)):
    blk(f"Base Ear {i+1}", "-6 mm", "6 mm", f"{s}*(ya - gp - ew)" if s > 0 else f"-(ya - gp)", f"ya - gp" if s > 0 else f"-(ya - gp - ew)", "tb", "zb + 6 mm - tb", target="Base")
    hole(f"Base Ear Insert {i+1}", ["0 mm", f"{s}*(ya - gp)", "zb"], "ins_hole", "ins_dp", "Base", [0, -s, 0])
blk("End Block", "xe", "xe + 10 mm", "-12 mm", "12 mm", "tb", "zb + 8 mm - tb", target="Base")
hole("Rod Hole", ["xe + 10 mm", "0 mm", "zb"], "rod_hole", "10 mm", "Base", [-1, 0, 0])
for i, (x, y) in enumerate([(x, y) for x in ("-4 mm", "xe + 4 mm") for y in ("-39 mm", "39 mm")]):
    hole(f"Base Mounting Hole {i+1}", [x, y, "tb"], "clear_d", "tb", "Base", type="counterbore", cb_diameter="cb_d", cb_depth="3.5 mm")
add("body.print_face", body="Base", point=[20, 20, 0])

# ---- Base Slider: crossbar on the plate, tongue in the slot, inserts for Link B, the rod's hole and a drop-in nut pocket
blk("Base Slider", "-sh", "sh", "-(yb - gp)", "yb - gp", "tb", "zb + 6 mm - tb", body="Base Slider")
blk("Base Tongue", "-6 mm", "6 mm", "-tgw/2", "tgw/2", "1 mm", "tb - 1 mm", target="Base Slider")
for i, s in enumerate((-1, 1)):
    hole(f"Base Slider Insert {i+1}", ["0 mm", f"{s}*(yb - gp)", "zb"], "ins_hole", "ins_dp", "Base Slider", [0, -s, 0])
hole("Slider Rod Hole", ["sh", "0 mm", "zb"], "rod_hole", "2*sh", "Base Slider", [-1, 0, 0])
blk("Nut Pocket", "-nut_h/2", "nut_h/2", "-nut_af/2", "nut_af/2", "zb - 4.7 mm", "6 mm + 4.7 mm", target="Base Slider", op="cut")
add("body.print_face", body="Base Slider", point=[0, 20, 20])
add("solid.move", bodies=["Base Slider"], translate=["s", "0 mm", "0 mm"], name="Base Slider to s")

# ---- Knob: built on Z at the origin with a hex pocket for an M5 nut, then laid along X outside the end block
add("sketch.create", plane="XY", name="Knob"); add("sketch.circle.center", center=["0 mm", "0 mm"], diameter="knob_d"); add("sketch.finish")
ext("Knob", "knob_l", body="Knob")
hole("Knob Bore", ["0 mm", "0 mm", "knob_l"], "rod_hole", "knob_l", "Knob")
add("sketch.create", plane="XY", name="Knob Nut Pocket", offset="knob_l - nut_h")
add("sketch.line", points=[["hxr", "0 mm"], ["hxr/2", "nut_af/2"], ["-hxr/2", "nut_af/2"], ["-hxr", "0 mm"], ["-hxr/2", "-nut_af/2"], ["hxr/2", "-nut_af/2"]], closed=True)
add("sketch.finish"); ext("Knob Nut Pocket", "nut_h", op="cut", target="Knob")
add("body.print_face", body="Knob", point=[8, 0, 0])
add("solid.move", bodies=["Knob"], origin=[0, 0, 0], axis=[0, 1, 0], angle="90 deg", name="Knob along X")
add("solid.move", bodies=["Knob"], translate=["xe + 10.5 mm", "0 mm", "zb"], name="Knob to the end block")

# ---- Platform: built with its pivots at Z 0, plate above, two ears for Link B, the Top Slider's slot, payload inserts
cur[0] = "platform"
blk("Platform Plate", "-10 mm", "s0 + sh + 10 mm", "-wb", "wb", "8 mm", "tb", body="Platform")
blk("Platform Slot", "s1 - sh - 1 mm", "s0 + sh + 1 mm", "-(tgw + tg_c)/2", "(tgw + tg_c)/2", "8 mm", "tb", target="Platform", op="cut")
for i, s in enumerate((-1, 1)):
    blk(f"Platform Ear {i+1}", "-6 mm", "6 mm", f"{s}*(yb - gp - ew)" if s > 0 else "-(yb - gp)", "yb - gp" if s > 0 else "-(yb - gp - ew)", "-6 mm", "14 mm", target="Platform")
    hole(f"Platform Ear Insert {i+1}", ["0 mm", f"{s}*(yb - gp)", "0 mm"], "ins_hole", "ins_dp", "Platform", [0, -s, 0])
for i, (x, y) in enumerate([(x, y) for x in ("10 mm", "s0 + sh") for y in ("-35 mm", "35 mm")]):
    hole(f"Payload Insert {i+1}", [x, y, "8 mm + tb"], "ins_hole", "sins_dp", "Platform")
add("body.print_face", body="Platform", point=[20, 20, 14])
add("solid.move", bodies=["Platform"], translate=["0 mm", "0 mm", "zpt"], name="Platform to zpt")

# ---- Top Slider: under the plate, tongue up in its slot, inserts for Link A
blk("Top Slider", "-sh", "sh", "-(ya - gp)", "ya - gp", "-6 mm", "14 mm", body="Top Slider")
blk("Top Tongue", "-6 mm", "6 mm", "-tgw/2", "tgw/2", "8 mm", "tgh", target="Top Slider")
for i, s in enumerate((-1, 1)):
    hole(f"Top Slider Insert {i+1}", ["0 mm", f"{s}*(ya - gp)", "0 mm"], "ins_hole", "ins_dp", "Top Slider", [0, -s, 0])
add("body.print_face", body="Top Slider", point=[0, 20, -6])
add("solid.move", bodies=["Top Slider"], translate=["s", "0 mm", "zpt"], name="Top Slider to s")

# ---- Links: a capsule L long, laid flat, then stood up (about X) and tilted (about Y) into place
cur[0] = "links"
def link(name, centre_d, angle, at):
    add("sketch.create", plane="XY", name=name)
    add("sketch.slot.center_to_center", p0=["0 mm", "0 mm"], p1=["L", "0 mm"], width="lw"); add("sketch.finish")
    ext(name, "lth", body=name)
    for j, (x, d) in enumerate((("0 mm", "3 mm + piv_c"), ("L", "3 mm + piv_c"), ("L/2", centre_d))):
        hole(f"{name} Hole {j+1}", [x, "0 mm", "lth"], d, "lth", name)
    add("body.print_face", body=name, point=[20, 0, 0])
    add("solid.move", bodies=[name], origin=[0, 0, 0], axis=[1, 0, 0], angle="90 deg", name=f"{name} stood up")
    add("solid.move", bodies=[name], origin=[0, 0, 0], axis=[0, 1, 0], angle=angle, name=f"{name} tilted")
    add("solid.move", bodies=[name], translate=at, name=f"{name} to its pivot")
link("Link A1", "ins_hole", "-th", ["0 mm", "ya + lth", "zb"])
link("Link A2", "ins_hole", "-th", ["0 mm", "-ya", "zb"])
link("Link B1", "3 mm + piv_c", "th - 180 deg", ["s", "yb + lth", "zb"])
link("Link B2", "3 mm + piv_c", "th - 180 deg", ["s", "-yb", "zb"])

add("inspect.interference")
json.dump({"commands": c}, open(os.path.join(here, "build.json"), "w"), indent=1)
x = [k for k in c if k["command"] not in ("inspect.interference", "body.print_face")]
x += [{"command": "solid.move", "params": {"bodies": ["Platform"], "translate": [0, 0, 60], "name": "Explode Platform"}},
      {"command": "solid.move", "params": {"bodies": ["Top Slider"], "translate": [0, 0, 35], "name": "Explode Top Slider"}},
      {"command": "solid.move", "params": {"bodies": ["Link A1", "Link B1"], "translate": [0, 40, 0], "name": "Explode links +Y"}},
      {"command": "solid.move", "params": {"bodies": ["Link A2", "Link B2"], "translate": [0, -40, 0], "name": "Explode links -Y"}},
      {"command": "solid.move", "params": {"bodies": ["Knob"], "translate": [30, 0, 0], "name": "Explode Knob"}}]
json.dump({"commands": x}, open(os.path.join(here, "exploded-build.json"), "w"), indent=1)
os.makedirs(os.path.join(here, "subassemblies"), exist_ok=True)
for n, cmds in SUB.items():
    json.dump({"commands": PARAMS + cmds}, open(os.path.join(here, "subassemblies", f"{n}.build.json"), "w"), indent=1)
