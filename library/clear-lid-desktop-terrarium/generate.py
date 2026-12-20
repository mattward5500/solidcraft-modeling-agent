"""Writes build.json, exploded-build.json, the subassembly scripts and the width-test scripts for
clear-lid-desktop-terrarium. Edit this, not those.

A desktop terrarium of bought clear acrylic panels held by printed corners, on a printed service base:
- Panels: 1/8 in clear cast acrylic cut from 12 x 24 in sheets (McMaster-Carr 8560K257): a floor, front, back, two
  sides and a loose lid. They are reference bodies here, not parts of the entry.
- Bottom Corners (four): stand on the floor panel at the corners and hold the four upright panels in slots; one M3 x 16
  each, through the corner and a drilled hole in the floor panel, into an insert in the base.
- Top Corners (four): sit on the upright panels' top edges and carry the lid, which rests on them inside small lips.
- Service base, W wide: a Wet Bay at the left and an Electronics Bay at the right, the same 120 mm frame each with its
  own walls, joined by a Spacer whose width is W - 240 mm. The Reservoir slides into the Wet Bay from the front; the
  Electronics Tray (an Arduino Uno on standoffs) slides into the Electronics Bay. A groove along the base's back,
  outside both bays' back walls, carries the pump's wires from the left to the Electronics Bay.
- Misting Module: hooks over the back panel's top edge at the left. A peristaltic pump stands on its shelf outside the
  enclosure; its outlet tube passes through the hook's bridge to a nozzle inside, and its suction tube runs down the
  back into the Wet Bay through a port in its back wall and dips into the Reservoir's fill port.

W is the test: it changes only the floor, lid, front and back panels and the Spacer, and moves everything at the right
(the Electronics Bay and Tray and the right-hand corners). The Reservoir, the Tray, both bays, the corners and the
Misting Module are the same parts at every width.

World: X across from the base's left face, Y from its front face to the back, Z up from the bench.
Parts at the right are built at W = W0 (330 mm), given their print faces there, then moved by W - W0.
"""
import json, os, math, re

here = os.path.dirname(os.path.abspath(__file__))
c = []
SUB = {"base": [], "wet": [], "electronics": [], "frame": [], "mister": []}
cur = [None]
PARAMS = []
def add(cmd, **p):
    k = {"command": cmd, "params": p}; c.append(k)
    if cmd == "parameters.add": PARAMS.append(k)
    elif cur[0]: SUB[cur[0]].append(k)
def par(n, e, cm, **kw): add("parameters.add", name=n, expression=e, comment=cm, **kw)
UL = ("res_out", "tray_out")
for n, e, cm, f in [
 ("W", "330 mm", "Enclosure and base width. Range 280 to 450 mm (a 24 in sheet takes a 430 mm front panel).", True),
 ("res_out", "0", "Reservoir slid out of the Wet Bay: 0 in, 1 clear of the bay. Range 0 to 1.", True),
 ("tray_out", "0", "Electronics Tray slid out: 0 in, 1 clear of the bay. Range 0 to 1.", True),
 ("rc", "0.5 mm", "Gap each side round the Reservoir in its bay. Range 0.3 to 1 mm.", False),
 ("tc", "0.5 mm", "Gap each side round the Electronics Tray in its bay. Range 0.3 to 1 mm.", False),
 ("slot_c", "0.25 mm", "Slot width over the panel's thickest (3.556 mm). Range 0.1 to 0.5 mm.", False),
 ("lid_c", "0.5 mm", "Gap each side between the lid and the Top Corners' lips. Range 0.3 to 1 mm.", False),
]:
    par(n, e, cm, favorite=f, **({"unit": ""} if n in UL else {}))
for n, e, cm in [
 ("t_n", "3.175 mm", "Panel thickness, 1/8 in nominal (McMaster-Carr 8560K257)."), ("t_x", "3.556 mm", "Panel thickness at its maximum: 1/8 in + 0.015 in (8560K257 tolerance)."),
 ("D", "200 mm", "Enclosure and base depth."), ("H_p", "250 mm", "Upright panels' height (cut)."), ("W0", "330 mm", "Width the right-hand parts are built at."),
 ("hb", "70 mm", "Base height."), ("wb", "120 mm", "Each bay's width."), ("w_s", "8 mm", "Bays' side walls: room for inserts."), ("w_t", "3 mm", "Bays' floors and thin back walls."),
 ("dk", "4 mm", "Bays' and Spacer's deck."), ("gr", "10 mm", "Rear wiring groove, square."), ("bk", "13 mm", "Bays' back wall over the groove, from the base's back face."),
 ("cw", "20 mm", "Corner block size."), ("off", "5 mm", "Panel slots in from the outer faces."), ("s_end", "10 mm", "Panels' ends in from the outer corner."),
 ("cb_h", "24 mm", "Top Corner height."), ("lip_t", "2 mm", "Top Corner lip thickness."), ("lip_h", "4 mm", "Top Corner lip height over the lid seat."),
 ("r_h", "49 mm", "Reservoir height: 14 mm under the deck for the suction tube."), ("r_w", "2.5 mm", "Reservoir wall."), ("port_d", "10 mm", "Reservoir fill and suction port."),
 ("tr_t", "2.5 mm", "Tray floor and rails."), ("tr_l", "180 mm", "Tray floor length."), ("so_d", "7 mm", "Uno standoff diameter."), ("so_h", "6 mm", "Uno standoff height."),
 ("ub_l", "68.58 mm", "Arduino Uno R3 board length (datasheet A000066, 2700 mil)."), ("ub_w", "53.34 mm", "Arduino Uno R3 board width (2100 mil)."),
 ("mx0", "25 mm", "Misting Module's left end."), ("m_w", "70 mm", "Misting Module's width."), ("sh_l", "46 mm", "Pump shelf's reach behind the module."), ("sh_t", "8 mm", "Pump shelf thickness: room for inserts."),
 ("p_hp", "50 mm", "Pump flange holes, centre to centre (Adafruit 3910: 3.7 mm holes 50 mm apart)."), ("p_md", "27.8 mm", "Pump motor diameter (Adafruit 3910)."),
 ("tube_od", "5 mm", "Pump tubing outer diameter (Adafruit 3910: 3.5 mm bore, 5 mm outside)."),
 ("ins_hole", "4.0 mm", "M3 x 5.7 insert hole (hardware/INVENTORY.md)."), ("ins_len", "5.7 mm", "M3 insert length."),
 ("clear_d", "3.4 mm", "M3 clearance, normal (ISO 273)."), ("head_d", "5.5 mm", "M3 socket head diameter (ISO 4762)."), ("head_h", "3 mm", "M3 socket head height (ISO 4762)."),
]:
    par(n, e, "Fixed constant: " + cm)
for n, e, cm in [
 ("sw", "t_x + slot_c", "Panel slot width."), ("z_f", "hb + t_n", "Floor panel's top face: where the corners and upright panels stand."),
 ("zt", "z_f + H_p", "Upright panels' top edges."), ("z_l", "zt + 9 mm", "Lid seat: 9 mm over the panels, room for the Misting Module's bridge and the vent gap."),
 ("r_d", "D - bk - rc", "Reservoir depth."), ("r_trav", "D - bk", "Reservoir travel to clear its bay."), ("t_trav", "D - bk - 2 mm", "Tray travel to clear its bay."),
 ("xu", "W0 - wb/2 - ub_w/2", "Uno's edge nearest the Wet Bay, at W0."), ("yu", "170 mm", "Uno's USB edge, towards the back."),
]:
    par(n, e, "Derived: " + cm)

def sk(name, z, plane="XY"): add("sketch.create", plane=plane, name=name, offset=z)
def ext(name, h, body=None, op="join", target=None):
    if body: add("solid.extrude", sketch=name, distance=h, name=name, body_name=body)
    else: add("solid.extrude", sketch=name, distance=h, operation=op, targets=[target], name=name)
def box(name, x0, x1, y0, y1, z0, h, body=None, op="join", target=None):
    sk(name, z0); add("sketch.rectangle.two_point", p0=[x0, y0], p1=[x1, y1]); add("sketch.finish"); ext(name, h, body, op, target)
def hole(name, pos, d, depth, target, direction=None, **kw):
    add("solid.hole", position=pos, diameter=d, depth=depth, type=kw.pop("type", "simple"), name=name, targets=[target],
        **({"direction": direction} if direction else {}), **kw)
def cyl(name, base, axis, d, h, body=None, op="join", target=None):
    add("solid.cylinder", base=base, axis=axis, diameter=d, height=h, name=name, **({"body_name": body} if body else {"operation": op, "targets": [target]}))
def mv(bodies, t, name): add("solid.move", bodies=bodies, translate=t, name=name)
def num(e):
    P = {}
    for k in PARAMS:
        ex = re.sub(r"(\d) ?deg", r"\1*pi/180", k["params"]["expression"]).replace(" mm", "")
        P[k["params"]["name"]] = eval(ex, {"pi": math.pi}, P)
    return round(eval(str(e).replace(" mm", ""), {"pi": math.pi}, P), 4)
def pf(body, pt): add("body.print_face", body=body, point=[num(v) for v in pt])
# corner placement: left/right at W0, front/back
CORN = (("Front Left", 1, 1), ("Front Right", -1, 1), ("Rear Left", 1, -1), ("Rear Right", -1, -1))
def X(sx, a): return f"{a}" if sx > 0 else f"W0 - ({a})"
def Y(sy, b): return f"{b}" if sy > 0 else f"D - ({b})"

# ---------------- Service base ----------------
cur[0] = "base"
def bay(name, x0, wet):
    box(f"{name} Block", x0, f"{x0} + wb", "0 mm", "D", "0 mm", "hb", body=name)
    box(f"{name} Groove", x0, f"{x0} + wb", "D - gr", "D", "w_t", "gr", op="cut", target=name)
    box(f"{name} Cavity", f"{x0} + w_s", f"{x0} + wb - w_s", "0 mm", "D - bk", "w_t", "hb - dk - w_t", op="cut", target=name)
    xo, xi, di = (f"{x0} + w_s/2", f"{x0} + wb", [-1, 0, 0]) if wet else (f"{x0} + wb - w_s/2", x0, [1, 0, 0])
    for j, y in enumerate(("w_s/2", "D - w_s/2")):
        hole(f"{name} Corner Insert {j+1}", [xo, y, "hb"], "ins_hole", "ins_len + 0.8 mm", name)
    for j, y in enumerate(("15 mm", "D - 25 mm")):
        hole(f"{name} Spacer Insert {j+1}", [xi, y, "hb - 14 mm"], "ins_hole", "ins_len + 0.8 mm", name, di)
    if wet:
        hole("Wet Bay Tube Port", [f"{x0} + wb/2", "D", "60 mm"], "tube_od + 2 mm", "bk", name, [0, -1, 0])
    else:
        hole("Electronics Bay Wire Hole", [f"{x0} + wb/2", "D - gr", "w_t + gr/2"], "8 mm", "bk - gr", name, [0, -1, 0])
    pf(name, [f"{x0} + wb/2", "D/2", "hb"])
bay("Wet Bay", "0 mm", True)
bay("Electronics Bay", "W0 - wb", False)
SP = "Spacer"
box("Spacer Block", "wb", "W - wb", "0 mm", "D", "0 mm", "hb", body=SP)
box("Spacer Groove", "wb", "W - wb", "D - gr", "D", "w_t", "gr", op="cut", target=SP)
box("Spacer Cavity", "wb", "W - wb", "w_s", "D - gr - w_s", "0 mm", "hb - dk", op="cut", target=SP)
for nm, xa, xb, di in (("Left", "wb", "wb + 6 mm", [-1, 0, 0]), ("Right", "W - wb - 6 mm", "W - wb", [1, 0, 0])):
    for j, (ya, yb, yh) in enumerate((("w_s", "w_s + 14 mm", "15 mm"), ("D - gr - w_s - 14 mm", "D - gr - w_s", "D - 25 mm"))):
        box(f"Spacer Tab {nm} {j+1}", xa, xb, ya, yb, "hb - dk - 20 mm", "20 mm", target=SP)
        hole(f"Spacer Tab Hole {nm} {j+1}", [xb if di[0] < 0 else xa, yh, "hb - 14 mm"], "clear_d", "6 mm", SP, di)
pf(SP, ["wb + 3 mm", "D/2", "hb"])

# ---------------- Reservoir ----------------
cur[0] = "wet"
RS = "Reservoir"
box("Reservoir Block", "w_s + rc", "wb - w_s - rc", "0 mm", "r_d", "w_t", "r_h", body=RS)
box("Reservoir Hollow", "w_s + rc + r_w", "wb - w_s - rc - r_w", "r_w", "r_d - r_w", "w_t + r_w", "r_h - r_w", op="cut", target=RS)
box("Reservoir Top", "w_s + rc", "wb - w_s - rc", "0 mm", "r_d", "w_t + r_h - r_w", "r_w", target=RS)
hole("Reservoir Port", ["wb/2", "r_d - 12 mm", "w_t + r_h"], "port_d", "r_w", RS)
box("Reservoir Handle", "wb/2 - 15 mm", "wb/2 + 15 mm", "-10 mm", "0 mm", "20 mm", "15 mm", target=RS)
pf(RS, ["wb/2", "r_d/2", "w_t"])

# ---------------- Electronics Tray (built at W0) ----------------
cur[0] = "electronics"
TR = "Electronics Tray"
xa, xb = "W0 - wb + w_s + tc", "W0 - w_s - tc"
box("Tray Floor", xa, xb, "0 mm", "tr_l", "w_t", "tr_t", body=TR)
for nm, a, b in (("Left", xa, f"{xa} + tr_t"), ("Right", f"{xb} - tr_t", xb)):
    box(f"Tray Rail {nm}", a, b, "0 mm", "tr_l", "w_t + tr_t", "15 mm", target=TR)
box("Tray Face", xa, xb, "-3 mm", "0 mm", "w_t", "hb - dk - w_t - tc", target=TR)
box("Tray Handle", "W0 - wb/2 - 15 mm", "W0 - wb/2 + 15 mm", "-10 mm", "-3 mm", "30 mm", "15 mm", target=TR)
# Uno R3 holes (datasheet 5.4): (from the USB edge, from the board's lower edge)
UNO = (("USB", "15.24 mm", "50.8 mm", True), ("Jack", "13.97 mm", "2.54 mm", False), ("Far 1", "66.04 mm", "35.56 mm", True), ("Far 2", "66.04 mm", "7.62 mm", True))
for nm, bx, by, ins in UNO:
    cyl(f"Tray Standoff {nm}", [f"xu + {by}", f"yu - {bx}", "w_t + tr_t"], [0, 0, 1], "so_d", "so_h", target=TR)
for nm, bx, by, ins in UNO:
    if ins: hole(f"Tray Standoff Insert {nm}", [f"xu + {by}", f"yu - {bx}", "w_t + tr_t + so_h"], "ins_hole", "ins_len + 0.8 mm", TR)
pf(TR, ["W0 - wb/2", "tr_l/2", "w_t"])

# ---------------- Corners ----------------
cur[0] = "frame"
for nm, sx, sy in CORN:
    B = f"Bottom Corner {nm}"
    box(f"{B} Block", X(sx, "0 mm"), X(sx, "cw"), Y(sy, "0 mm"), Y(sy, "cw"), "z_f", "cw", body=B)
    box(f"{B} Front Slot", X(sx, "s_end"), X(sx, "cw"), Y(sy, "off"), Y(sy, "off + sw"), "z_f", "cw", op="cut", target=B)
    box(f"{B} Side Slot", X(sx, "off"), X(sx, "off + sw"), Y(sy, "s_end"), Y(sy, "cw"), "z_f", "cw", op="cut", target=B)
    hole(f"{B} Screw Hole", [X(sx, "w_s/2"), Y(sy, "w_s/2"), "z_f + cw"], "clear_d", "cw", B, type="counterbore", cb_diameter="head_d + 0.5 mm", cb_depth="10 mm")
    pf(B, [X(sx, "15 mm"), Y(sy, "15 mm"), "z_f"])
for nm, sx, sy in CORN:
    T = f"Top Corner {nm}"
    box(f"{T} Block", X(sx, "0 mm"), X(sx, "cw"), Y(sy, "0 mm"), Y(sy, "cw"), "zt - 15 mm", "cb_h", body=T)
    box(f"{T} Front Slot", X(sx, "s_end"), X(sx, "cw"), Y(sy, "off"), Y(sy, "off + sw"), "zt - 15 mm", "15 mm", op="cut", target=T)
    box(f"{T} Side Slot", X(sx, "off"), X(sx, "off + sw"), Y(sy, "s_end"), Y(sy, "cw"), "zt - 15 mm", "15 mm", op="cut", target=T)
    box(f"{T} Front Lip", X(sx, "0 mm"), X(sx, "cw"), Y(sy, "0 mm"), Y(sy, "lip_t"), "z_l", "lip_h", target=T)
    box(f"{T} Side Lip", X(sx, "0 mm"), X(sx, "lip_t"), Y(sy, "lip_t"), Y(sy, "cw"), "z_l", "lip_h", target=T)
    pf(T, [X(sx, "15 mm"), Y(sy, "15 mm"), "zt - 15 mm"])

# ---------------- Misting Module ----------------
cur[0] = "mister"
MM = "Misting Module"
m0, m1 = "mx0", "mx0 + m_w"
box("Mister Bridge", m0, m1, "D - off - sw - 4 mm", "D - off + 4 mm", "zt", "8 mm", body=MM)
box("Mister Inner Lip", m0, m1, "D - off - sw - 4 mm", "D - off - sw", "zt - 20 mm", "20 mm", target=MM)
box("Mister Outer Plate", m0, m1, "D - off", "D - off + 4 mm", "zt - 80 mm", "80 mm", target=MM)
box("Mister Shelf", m0, m1, "D - off + 4 mm", "D - off + 4 mm + sh_l", "zt - 60 mm", "sh_t", target=MM)
cyl("Mister Motor Hole", ["mx0 + m_w/2", "D + 22 mm", "zt - 60 mm"], [0, 0, 1], "p_md + 0.8 mm", "sh_t", op="cut", target=MM)
for j, dx in enumerate(("- p_hp/2", "+ p_hp/2")):
    hole(f"Mister Pump Insert {j+1}", [f"mx0 + m_w/2 {dx}", "D + 22 mm", "zt - 60 mm + sh_t"], "ins_hole", "ins_len + 0.8 mm", MM)
hole("Mister Tube Hole", ["mx0 + m_w/2", "D - off + 4 mm", "zt + 4 mm"], "tube_od + 0.4 mm", "sw + 8 mm", MM, [0, -1, 0])
pf(MM, ["mx0", "D + 20 mm", "zt - 56 mm"])
cur[0] = None

# ---------------- moves that follow W, res_out and tray_out ----------------
RIGHT = ["Electronics Bay", TR] + [f"{k} Corner {nm}" for k in ("Bottom", "Top") for nm, sx, sy in CORN if sx < 0]
mv(RIGHT, ["W - W0", "0 mm", "0 mm"], "Right-hand parts to W")
mv([RS], ["0 mm", "-res_out*r_trav", "0 mm"], "Reservoir out")
mv([TR], ["0 mm", "-tray_out*t_trav", "0 mm"], "Tray out")
add("inspect.interference")

def ctx(lifted=True):
    """Bought parts for context: the five panels and the lid, the pump, both tubes and the wire run."""
    k = []
    def C(cmd, **p): k.append({"command": cmd, "params": p})
    def blk(nm, x0, x1, y0, y1, z0, h):
        C("sketch.create", plane="XY", name=nm, offset=z0); C("sketch.rectangle.two_point", p0=[x0, y0], p1=[x1, y1]); C("sketch.finish")
        C("solid.extrude", sketch=nm, distance=h, name=nm, body_name=nm)
    pm = "off + (sw - t_n)/2"
    blk("Context Floor Panel", "0 mm", "W", "0 mm", "D", "hb", "t_n")
    blk("Context Front Panel", "s_end", "W - s_end", pm, f"{pm} + t_n", "z_f", "H_p")
    blk("Context Back Panel", "s_end", "W - s_end", f"D - ({pm})", f"D - ({pm}) - t_n", "z_f", "H_p")
    blk("Context Left Panel", pm, f"{pm} + t_n", "s_end", "D - s_end", "z_f", "H_p")
    blk("Context Right Panel", f"W - ({pm})", f"W - ({pm}) - t_n", "s_end", "D - s_end", "z_f", "H_p")
    blk("Context Lid", "lip_t + lid_c", "W - lip_t - lid_c", "lip_t + lid_c", "D - lip_t - lid_c", "z_l", "t_n")
    blk("Context Pump Flange", "mx0 + m_w/2 - 30 mm", "mx0 + m_w/2 + 30 mm", "D + 7 mm", "D + 37 mm", "zt - 52 mm", "3 mm")
    blk("Context Pump Head", "mx0 + m_w/2 - 17 mm", "mx0 + m_w/2 + 17 mm", "D + 7 mm", "D + 37 mm", "zt - 49 mm", "22 mm")
    C("solid.cylinder", base=["mx0 + m_w/2", "D + 22 mm", "zt - 52 mm"], axis=[0, 0, -1], diameter="p_md", height="41.8 mm", name="Context Pump Motor", body_name="Context Pump Motor")
    C("solid.cylinder", base=["mx0 - 10 mm", "D + 4 mm", "60 mm"], axis=[0, 0, 1], diameter="tube_od", height="zt - 80 mm", name="Context Suction Riser", body_name="Context Suction Riser")
    C("solid.cylinder", base=["mx0 - 10 mm", "D + 4 mm", "60 mm"], axis=[1, 0, 0], diameter="tube_od", height="m_w/2 + 10 mm", name="Context Suction Foot", body_name="Context Suction Foot")
    C("solid.cylinder", base=["mx0 + m_w/2", "D + 4 mm", "60 mm"], axis=[0, -1, 0], diameter="tube_od", height="bk + rc + 16 mm", name="Context Suction Run", body_name="Context Suction Run")
    if not lifted:
        C("solid.cylinder", base=["mx0 + m_w/2", "D - bk - rc - 12 mm", "60 mm"], axis=[0, 0, -1], diameter="tube_od", height="45 mm", name="Context Dip Tube", body_name="Context Dip Tube")
    blk("Context Wire Riser", "mx0 + m_w - 8 mm", "mx0 + m_w - 4 mm", "D + 1 mm", "D + 5 mm", "w_t + 3 mm", "zt - 60 mm - w_t - 3 mm")
    blk("Context Wire Bend", "mx0 + m_w - 8 mm", "mx0 + m_w - 4 mm", "D - 7 mm", "D + 5 mm", "w_t + 3 mm", "4 mm")
    blk("Context Wire Run", "mx0 + m_w - 8 mm", "W - wb/2 + 2 mm", "D - 7 mm", "D - 3 mm", "w_t + 3 mm", "4 mm")
    blk("Context Wire Drop", "W - wb/2 - 2 mm", "W - wb/2 + 2 mm", "D - bk - 4 mm", "D - 3 mm", "w_t + 3 mm", "4 mm")
    return k

if __name__ == "__main__":
    json.dump({"commands": c}, open(os.path.join(here, "build.json"), "w"), indent=1)
    base = [k for k in c if k["command"] != "inspect.interference"]
    x = list(base)
    def Xp(bodies, t): x.append({"command": "solid.move", "params": {"bodies": bodies, "translate": t, "name": "Explode " + bodies[0]}})
    Xp([f"Top Corner {nm}" for nm, *_ in CORN], [0, 0, 120]); Xp([f"Bottom Corner {nm}" for nm, *_ in CORN], [0, 0, 60])
    Xp(["Misting Module"], [0, 80, 120]); Xp(["Reservoir"], [0, -220, 0]); Xp(["Electronics Tray"], [0, -220, 0])
    Xp(["Wet Bay"], [-40, 0, 0]); Xp(["Electronics Bay"], [40, 0, 0])
    json.dump({"commands": x}, open(os.path.join(here, "exploded-build.json"), "w"), indent=1)
    os.makedirs(os.path.join(here, "width-test"), exist_ok=True)
    for nm, ch, lifted in (("before", {"W": "330 mm"}, False), ("after", {"W": "420 mm", "res_out": "1", "tray_out": "0"}, True)):
        t = base + [{"command": "parameters.change", "params": {"name": k, "expression": v}} for k, v in ch.items()] + ctx(lifted) + [{"command": "inspect.interference"}]
        json.dump({"commands": t}, open(os.path.join(here, "width-test", f"{nm}.build.json"), "w"), indent=1)
    os.makedirs(os.path.join(here, "subassemblies"), exist_ok=True)
    for n, cmds in SUB.items():
        json.dump({"commands": PARAMS + cmds}, open(os.path.join(here, "subassemblies", f"{n}.build.json"), "w"), indent=1)
