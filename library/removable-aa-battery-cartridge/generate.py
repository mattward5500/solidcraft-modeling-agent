"""Writes build.json, exploded-build.json and the subassembly scripts for removable-aa-battery-cartridge. Edit this, not those.

A service module: a printed cartridge that carries an off-the-shelf enclosed 2 x AA holder (MPD SBH-321AS, with a
cover and a slide switch) and slides into a printed bay built into a product. The cartridge has one rail on each
side, of different widths at different heights, so it only goes in one way up and one way round. A cantilever tongue
cut from the cartridge's front block carries a hook that springs up into a window in the bay's ceiling just inside
the mouth; its catch face meets the lip in front of the window, so the cartridge can't be pulled out. The tongue runs
on out of the mouth as a fingertip pad: press it down and the hook drops under the lip, and the cartridge slides out
without opening the product. The holder sits in a pocket with room for its switch tab at the front, two snap ledges
hold it down, and its leads coil in a bay at the back and leave through a slot in the rear wall.

  cartridge  Cartridge: tray, pocket, lead bay, rails, latch tongue, hook and pad.
  bay        Bay: the tunnel with keyed grooves, the lip and latch window, the end stop with a lead hole, four
             insert bosses underneath to screw it into the product.

World frame: X is the insertion axis, into the product; X = 0 is the bay's mouth and the cartridge's front face when
it's home. Y across, Z up; Z = 0 the bay's floor and the cartridge's underside. Everything at the mouth (rails'
heights, the latch, the lip and window, the holder's pocket) is set from X = 0; only the lead bay, the rear wall
and the bay's end stop move with the cartridge's depth cd.
"""
import json, sys, os

c = []
SUB = {"cartridge": [], "bay": []}
cur = [None]
PARAMS = []
def add(cmd, **p):
    k = {"command": cmd, "params": p}; c.append(k)
    if cur[0]: SUB[cur[0]].append(k)
def par(n, e, cm, **kw):
    k = {"command": "parameters.add", "params": dict(name=n, expression=e, comment=cm, **kw)}; c.append(k); PARAMS.append(k)

P = [
 ("cd", "110 mm", "Cartridge depth along the insertion axis, front face to back. Range 100 to 130 mm.", True),
 ("rail_c", "0.3 mm", "Gap round the cartridge and its rails in the bay. Set it from fit-test-coupon. Range 0.2 to 0.5 mm.", True),
]
for n, e, cm, f in P: par(n, e, cm, favorite=f)
F = [
 ("hl", "68.5 mm", "Fixed: holder length. MPD SBH-321AS drawing."),
 ("hw", "33.5 mm", "Fixed: holder width. MPD SBH-321AS drawing."),
 ("hh", "18.5 mm", "Fixed: holder height with its cover. MPD SBH-321AS drawing."),
 ("sw_room", "3 mm", "Fixed: room for the holder's slide switch tab at its front end; the tab is about 2.5 mm, scaled from the drawing."),
 ("pc", "0.5 mm", "Fixed: gap round the holder in its pocket."),
 ("wall", "2 mm", "Fixed: cartridge side wall."),
 ("floor_t", "2 mm", "Fixed: cartridge floor."),
 ("rear_t", "2 mm", "Fixed: cartridge rear wall."),
 ("blk_l", "14 mm", "Fixed: cartridge front block, which carries the latch."),
 ("snap_l", "10 mm", "Fixed: snap ledge length."),
 ("snap_in", "1.3 mm", "Fixed: how far each snap ledge reaches in from the pocket wall; 0.8 mm over the holder."),
 ("snap_c", "0.1 mm", "Fixed: gap between the holder's top and the snap ledges."),
 ("snap_t", "1.4 mm", "Fixed: snap ledge thickness."),
 ("rail_d", "2 mm", "Fixed: how far each rail stands out."),
 ("rw_l", "4 mm", "Fixed: left rail (-Y) height."),
 ("rz_l", "7 mm", "Fixed: left rail centre height."),
 ("rw_r", "6 mm", "Fixed: right rail (+Y) height."),
 ("rz_r", "13 mm", "Fixed: right rail centre height."),
 ("aw", "8 mm", "Fixed: latch tongue and pad width."),
 ("arm_t", "2 mm", "Fixed: latch tongue thickness."),
 ("root_x", "11 mm", "Fixed: where the tongue joins the front block."),
 ("pad_l", "10 mm", "Fixed: fingertip pad length, out of the mouth."),
 ("hook_h", "1.5 mm", "Fixed: hook height above the cartridge's top."),
 ("hook_l", "3 mm", "Fixed: hook length, catch face to ramp foot."),
 ("lip_l", "3 mm", "Fixed: the bay ceiling's lip in front of the latch window."),
 ("latch_c", "0.2 mm", "Fixed: gap between the hook's catch face and the lip when the cartridge is home."),
 ("bt", "2.5 mm", "Fixed: bay floor, ceiling and end wall."),
 ("slot_w", "6 mm", "Fixed: lead slot width. Assumed: two #26 AWG UL 1007 leads, or a small plug on them."),
 ("slot_h", "4 mm", "Fixed: lead slot height. Assumed."),
 ("boss", "9 mm", "Fixed: bay insert boss size; the 4.6 mm insert plus 2.2 mm each side."),
 ("boss_h", "7 mm", "Fixed: bay insert boss height under the floor."),
 ("insert_d", "4 mm", "Fixed: hole for the M3 x 5.7 heat-set insert (inventory)."),
 ("insert_depth", "6 mm", "Fixed: insert hole depth."),
]
for n, e, cm in F: par(n, e, cm)
Dv = [
 ("ph", "hw / 2 + pc", "Derived: half the pocket's width."),
 ("cw2", "ph + wall", "Derived: half the cartridge's width, rails aside."),
 ("ch", "floor_t + hh + snap_c + snap_t", "Derived: cartridge height."),
 ("pl", "hl + 2 * pc + sw_room", "Derived: pocket length."),
 ("px1", "blk_l + pl", "Derived: back of the pocket, front of the lead bay."),
 ("lead_l", "cd - rear_t - px1", "Derived: lead bay length; 10 mm at the smallest cd."),
 ("sx0", "blk_l + pl / 2 - snap_l / 2", "Derived: snap ledges' front."),
 ("void_h", "hook_h + 0.5 mm", "Derived: room under the tongue to press it down."),
 ("hx0", "lip_l + latch_c", "Derived: the hook's catch face, from the mouth."),
 ("bw2", "cw2 + rail_c", "Derived: half the bay's inner width."),
 ("bay_h", "ch + rail_c", "Derived: the bay's inner height."),
 ("bwall", "rail_d + rail_c + 2 mm", "Derived: bay side wall, 2 mm behind the grooves."),
 ("bay_l", "cd", "Derived: the bay's inner length; its end wall is the stop."),
 ("win_l", "hook_l + latch_c + 1 mm", "Derived: latch window length."),
 ("bmx", "boss / 2 + 1 mm", "Derived: front bosses' X."),
 ("bmy", "bw2 + bwall - boss / 2", "Derived: bosses' Y."),
]
for n, e, cm in Dv: par(n, e, cm)

def sk(name, off=None, plane="XY"): add("sketch.create", plane=plane, name=name, **({"offset": off} if off else {}))
def box(x0, x1, y0, y1): add("sketch.rectangle.two_point", p0=[x0, y0], p1=[x1, y1])
def ext(sketch, dist, body=None, op="join", target=None, **kw):
    if body: add("solid.extrude", sketch=sketch, distance=dist, name=sketch, body_name=body, **kw)
    else: add("solid.extrude", sketch=sketch, distance=dist, operation=op, targets=[target], name=sketch, **kw)
def blk(name, x0, x1, y0, y1, z0, h, op="join", target=None, body=None):
    sk(name, z0); box(x0, x1, y0, y1); add("sketch.finish"); ext(name, h, body=body, op=op, target=target)
def hole(name, pos, d, depth, target, direction=None, **kw):
    add("solid.hole", position=pos, diameter=d, depth=depth, type=kw.pop("type", "simple"), name=name, targets=[target], **({"direction": direction} if direction else {}), **kw)

# ============ cartridge =======================================================================================
cur[0] = "cartridge"
blk("Tray", "0 mm", "cd", "-cw2", "cw2", "0 mm", "ch", body="Cartridge")
blk("Pocket", "blk_l", "cd - rear_t", "-ph", "ph", "floor_t", "ch - floor_t", op="cut", target="Cartridge")
for s, (y0, y1) in [("L", ("-ph", "-ph + snap_in")), ("R", ("ph - snap_in", "ph"))]:
    blk(f"Snap Ledge {s}", "sx0", "sx0 + snap_l", y0, y1, "floor_t + hh + snap_c", "snap_t", target="Cartridge")
blk("Lead Slot", "cd - rear_t", "cd", "-slot_w / 2", "slot_w / 2", "floor_t", "slot_h", op="cut", target="Cartridge")
blk("Rail L", "0 mm", "cd", "-cw2 - rail_d", "-cw2", "rz_l - rw_l / 2", "rw_l", target="Cartridge")
blk("Rail R", "0 mm", "cd", "cw2", "cw2 + rail_d", "rz_r - rw_r / 2", "rw_r", target="Cartridge")
blk("Tongue Void", "0 mm", "root_x", "-aw / 2 - 1 mm", "aw / 2 + 1 mm", "ch - arm_t - void_h", "void_h", op="cut", target="Cartridge")
for s, (y0, y1) in [("L", ("-aw / 2 - 1 mm", "-aw / 2")), ("R", ("aw / 2", "aw / 2 + 1 mm"))]:
    blk(f"Tongue Slot {s}", "0 mm", "root_x", y0, y1, "ch - arm_t", "arm_t", op="cut", target="Cartridge")
blk("Finger Pad", "-pad_l", "0 mm", "-aw / 2", "aw / 2", "ch - arm_t", "arm_t", target="Cartridge")
# hook: catch face toward the mouth, ramp toward the back; XZ sketch: sketch y = -Z, offset = Y, normal +Y
sk("Hook", "-aw / 2", plane="XZ")
add("sketch.line", closed=True, points=[["hx0", "-ch"], ["hx0 + hook_l", "-ch"], ["hx0 + 1 mm", "-(ch + hook_h)"], ["hx0", "-(ch + hook_h)"]])
add("sketch.finish"); ext("Hook", "aw", target="Cartridge")
cur[0] = None

# ============ bay =============================================================================================
cur[0] = "bay"
blk("Bay Shell", "0 mm", "bay_l + bt", "-bw2 - bwall", "bw2 + bwall", "-bt", "bay_h + 2 * bt", body="Bay")
blk("Tunnel", "0 mm", "bay_l", "-bw2", "bw2", "0 mm", "bay_h", op="cut", target="Bay")
blk("Groove L", "0 mm", "bay_l", "-bw2 - rail_d - rail_c", "-bw2", "rz_l - rw_l / 2 - rail_c", "rw_l + 2 * rail_c", op="cut", target="Bay")
blk("Groove R", "0 mm", "bay_l", "bw2", "bw2 + rail_d + rail_c", "rz_r - rw_r / 2 - rail_c", "rw_r + 2 * rail_c", op="cut", target="Bay")
blk("Latch Window", "lip_l", "lip_l + win_l", "-aw / 2 - 0.5 mm", "aw / 2 + 0.5 mm", "bay_h", "bt", op="cut", target="Bay")
blk("Lead Hole", "bay_l", "bay_l + bt", "-slot_w / 2 - 0.5 mm", "slot_w / 2 + 0.5 mm", "floor_t - 0.5 mm", "slot_h + 1 mm", op="cut", target="Bay")
for i, (x, y) in enumerate([("bmx", "-bmy"), ("bmx", "bmy"), ("bay_l + bt - bmx", "-bmy"), ("bay_l + bt - bmx", "bmy")]):
    blk(f"Boss {i+1}", f"{x} - boss / 2", f"{x} + boss / 2", f"{y} - boss / 2", f"{y} + boss / 2", "-bt - boss_h", "boss_h", target="Bay")
    hole(f"Bay Insert {i+1}", [x, y, "-bt - boss_h"], "insert_d", "insert_depth", "Bay", direction=[0, 0, 1])
cur[0] = None

PF = {"Cartridge": [60, 0, 0],      # underside down
      "Bay": [60, 0, 24.8]}         # top down: the tunnel prints as a channel with its floor as the roof
for body, pt in PF.items(): add("body.print_face", body=body, point=pt)
add("inspect.interference")
out = sys.argv[1] if len(sys.argv) > 1 else "build.json"
here = os.path.dirname(os.path.abspath(out))
json.dump({"commands": c}, open(out, "w"), indent=1)
x = [k for k in c if k["command"] not in ("inspect.interference", "body.print_face")]
x.append({"command": "solid.move", "params": {"bodies": ["Cartridge"], "translate": ["-cd - 30 mm", "0 mm", "0 mm"], "name": "Explode Cartridge"}})
json.dump({"commands": x}, open(out.replace("build.json", "exploded-build.json"), "w"), indent=1)
os.makedirs(os.path.join(here, "subassemblies"), exist_ok=True)
for name, cmds in SUB.items():
    json.dump({"commands": PARAMS + cmds}, open(os.path.join(here, "subassemblies", f"{name}.build.json"), "w"), indent=1)
