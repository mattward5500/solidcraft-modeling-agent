"""Writes build.json, exploded-build.json, cutaway-build.json, the subassembly scripts and the seam-test scripts for
split-shell-seam-with-captive-screws. Edit this, not those.

A printed box split into a Base Shell and a Top Shell, closed by four M3 x 16 screws into heat-set inserts, with a
Raspberry Pi 4 already installed on M2.5 standoffs in the base. Built on screw-and-insert-bosses: the same insert boss,
clearance hole and counterbore, and hole depths derived from the screw. What this entry adds:
- Seam alignment kept apart from retention. A lip on the Base Shell rises lip_h above the seam inside the wall; the Top
  Shell's cavity is lip_c bigger each side, so the lip locates the Top Shell before any screw reaches its insert. The
  screws only clamp.
- Screw reach that doesn't depend on where the seam is. Each M3 insert sits flush with its boss top at the seam, and
  each screw's head seat in the Top Shell is at seam_z + scr_len - reach. Move the seam and the counterbore deepens or
  shortens; the same screw still reaches `reach` into the same insert.
- Captive screws. A printed washer, bore washer_id (under the M3 thread), is threaded onto each screw's tip from the
  seam side and lives in a pocket at the bottom of the Top Shell's boss. The pocket is wfloat taller than the washer,
  more than one thread pitch, so the washer never fights the insert's thread phase. Undone, each screw stays threaded
  through its washer, and the Top Shell lifts off with its four screws.
- Driver access with the internals in: the seam screws are driven from outside the Top Shell down their counterbores,
  and the board's M2.5 screws from above the open Base Shell; neither path crosses the board or a boss.

World: X along the box, Y across, Z up from the bench; the box is centred on X = Y = 0. sep opens the joint: the
screws back off first (sep 0 to 0.25), then the Top Shell lifts with them (0.25 to 1).
"""
import json, os, math, re

here = os.path.dirname(os.path.abspath(__file__))
c = []
PARAMS = []
SUB = {"base": [], "top": []}
cur = [None]
def add(cmd, **p):
    k = {"command": cmd, "params": p}; c.append(k)
    if cmd == "parameters.add": PARAMS.append(k)
    elif cur[0]: SUB[cur[0]].append(k)
def par(n, e, cm, unitless=False, fav=False):
    add("parameters.add", name=n, expression=e, comment=cm, **({"unit": ""} if unitless else {}), **({"favorite": True} if fav else {}))
def sk(name, z, plane="XY"): add("sketch.create", plane=plane, name=name, offset=z)
def ext(name, h, body=None, op="join", target=None):
    if body: add("solid.extrude", sketch=name, distance=h, name=name, body_name=body)
    else: add("solid.extrude", sketch=name, distance=h, operation=op, targets=[target], name=name)
def box(name, x0, x1, y0, y1, z0, h, body=None, op="join", target=None):
    sk(name, z0); add("sketch.rectangle.two_point", p0=[x0, y0], p1=[x1, y1]); add("sketch.finish"); ext(name, h, body, op, target)
def cyl(name, base, d, h, body=None, op="join", target=None, axis=(0, 0, 1)):
    add("solid.cylinder", base=base, axis=list(axis), diameter=d, height=h, name=name, **({"body_name": body} if body else {"operation": op, "targets": [target]}))
def mv(bodies, t, name): add("solid.move", bodies=bodies, translate=t, name=name)
def num(e):
    P = {"max": max, "min": min}
    for k in PARAMS:
        ex = re.sub(r"(\d) ?deg", r"\1*pi/180", k["params"]["expression"]).replace(" mm", "")
        P[k["params"]["name"]] = eval(ex, {"pi": math.pi, "max": max, "min": min}, P)
    return round(eval(str(e).replace(" mm", ""), {"pi": math.pi, "max": max, "min": min}, P), 4)
def pf(body, pt): add("body.print_face", body=body, point=[num(v) for v in pt])

for n, e, cm, ul, fav in [
 ("seam_z", "30 mm", "Seam height above the bench: where the Base Shell ends and the Top Shell starts. Range 24 to 41 mm (the screw head must stay under the Top Shell's top face).", False, True),
 ("sep", "0", "Opening the joint: 0 closed; 0 to 0.25 the four screws back off out of their inserts; 0.25 to 1 the Top Shell lifts clear with them. Range 0 to 1.", True, True),
 ("lip_c", "0.2 mm", "Gap each side between the Base Shell's lip and the Top Shell's inside wall. Range 0.1 to 0.3 mm; set from fit-test-coupon. Above 0.2 mm the screws, not the lip, set the position (their holes give 0.2 mm each side).", False, False),
 ("reach", "5 mm", "How far each M3 screw reaches below the seam into its insert: at least 1.5 d, at most the 5.7 mm insert. Range 4.5 to 5.5 mm.", False, False),
 ("wfloat", "0.6 mm", "Washer pocket's height over the washer: more than one M3 thread pitch (0.5 mm). Range 0.5 to 1 mm.", False, False),
 ("washer_id", "2.5 mm", "Captive washer's bore, under the M3 thread so the screw cuts its way through. Range 2.3 to 2.7 mm; tune with a test print.", False, False),
]:
    par(n, e, cm, ul, fav)
for n, e, cm in [
 ("L", "122 mm", "Box length."), ("W", "74 mm", "Box width."), ("H", "56 mm", "Box height."),
 ("wall", "3 mm", "Base Shell wall."), ("floor_t", "2.5 mm", "Base Shell floor."), ("roof_t", "2.5 mm", "Top Shell roof."),
 ("lip_t", "1.4 mm", "Locating lip thickness."), ("lip_h", "4 mm", "Locating lip height above the seam."),
 ("boss_od", "9 mm", "Seam boss diameter: the 6.1 mm counterbore with 1.45 mm wall."),
 ("scr_len", "16 mm", "M3 x 16 socket head screw length (DIN 912, hardware/INVENTORY.md)."),
 ("head_h", "3 mm", "M3 socket head height (ISO 4762 / DIN 912)."), ("cb_d", "6.1 mm", "Counterbore: M3 head 5.5 mm + 0.3 mm each side (screw-and-insert-bosses)."),
 ("clear_d", "3.4 mm", "M3 clearance, normal (ISO 273)."),
 ("ins_d", "4.6 mm", "M3 x 5.7 insert outer diameter D1 (CNC Kitchen M3 Standard table)."), ("ins_len", "5.7 mm", "M3 insert length L."),
 ("ins_hole", "4.0 mm", "M3 insert hole D3."), ("tip_gap", "0.5 mm", "Space below the screw tip and past the insert."),
 ("washer_od", "6 mm", "Captive washer outer diameter."), ("washer_t", "1.5 mm", "Captive washer thickness: three M3 thread pitches."),
 ("pocket_d", "6.6 mm", "Washer pocket diameter: 0.3 mm round the washer."),
 ("bl", "85 mm", "Raspberry Pi 4 board length (mechanical drawing RP-008343-DS-1)."), ("bw", "56 mm", "Raspberry Pi 4 board width."),
 ("bt", "1.4 mm", "Board thickness (assumed, as electronics-enclosure)."), ("h_in", "3.5 mm", "Board mounting holes in from the edges."),
 ("h_px", "58 mm", "Board mounting holes' pitch along X."), ("h_py", "49 mm", "Board mounting holes' pitch along Y."),
 ("so_h", "6 mm", "Board standoff height."), ("so_od", "7.2 mm", "Board standoff diameter: M2.5 insert hole 4.0 mm + 1.6 mm wall each side."),
 ("i25_d", "4.6 mm", "M2.5 x 4 insert outer diameter D1 (CNC Kitchen M2.5 Standard table)."), ("i25_len", "4.0 mm", "M2.5 insert length L."),
 ("so_hd", "5.1 mm", "Standoff hole depth: M2.5 x 6 screw less the 1.4 mm board, plus 0.5 mm."),
]:
    par(n, e, "Fixed constant: " + cm)
for n, e, cm in [
 ("Li", "L/2 - wall", "Half the Base Shell's inside length."), ("Wi", "W/2 - wall", "Half the Base Shell's inside width."),
 ("bx", "Li - lip_t - 1 mm - boss_od/2", "Seam bosses' X: 1 mm inside the lip."), ("by", "Wi - lip_t - 1 mm - boss_od/2", "Seam bosses' Y."),
 ("ihd", "max(ins_len + 0.5 mm, reach + tip_gap)", "M3 insert hole depth below the seam."),
 ("pocket_h", "washer_t + wfloat", "Washer pocket height above the seam."),
 ("z_hs", "seam_z + scr_len - reach", "Head seat: the counterbore's floor, where each screw head lands."),
 ("lift", "lip_h + 20 mm", "Top Shell's travel at sep 1."), ("back", "reach + tip_gap", "How far each screw backs off: its tip ends 0.5 mm above the insert."),
 ("hx0", "-bl/2 + h_in", "Board's first hole column, X."), ("hy", "bw/2 - h_in", "Board's hole rows, Y (plus and minus)."),
 ("z_so", "floor_t + so_h", "Standoff tops: the board's underside."),
]:
    par(n, e, "Derived: " + cm)

CORN = (("Front Left", -1, -1), ("Front Right", 1, -1), ("Rear Left", -1, 1), ("Rear Right", 1, 1))
def X(s, a="bx"): return f"-{a}" if s < 0 else a
HOLES = (("Front Left", "hx0", "-hy"), ("Front Right", "hx0 + h_px", "-hy"), ("Rear Left", "hx0", "hy"), ("Rear Right", "hx0 + h_px", "hy"))

# ---------------- Base Shell ----------------
cur[0] = "base"
BS, TS = "Base Shell", "Top Shell"
box("Base Block", "-L/2", "L/2", "-W/2", "W/2", "0 mm", "seam_z", body=BS)
box("Base Cavity", "-Li", "Li", "-Wi", "Wi", "floor_t", "seam_z - floor_t + 1 mm", op="cut", target=BS)
# the lip starts 1 mm below the seam, on the wall's inside face, so it grows out of the wall as one body
box("Locating Lip", "-Li", "Li", "-Wi", "Wi", "seam_z - 1 mm", "lip_h + 1 mm", target=BS)
box("Locating Lip Inside", "-Li + lip_t", "Li - lip_t", "-Wi + lip_t", "Wi - lip_t", "seam_z - 2 mm", "lip_h + 3 mm", op="cut", target=BS)
for nm, sx, sy in CORN:
    cyl(f"Base Boss {nm}", [X(sx), X(sy, "by"), "floor_t"], "boss_od", "seam_z - floor_t", target=BS)
    cyl(f"Insert Hole {nm}", [X(sx), X(sy, "by"), "seam_z - ihd"], "ins_hole", "ihd + 1 mm", op="cut", target=BS)
for nm, hx, hy in HOLES:
    cyl(f"Standoff {nm}", [hx, hy, "floor_t"], "so_od", "so_h", target=BS)
    cyl(f"Standoff Hole {nm}", [hx, hy, "z_so - so_hd"], "ins_hole", "so_hd + 1 mm", op="cut", target=BS)
pf(BS, ["0 mm", "0 mm", "0 mm"])
M3I = [f"M3 Insert {nm}" for nm, *_ in CORN]
for nm, sx, sy in CORN:
    cyl(f"M3 Insert {nm}", [X(sx), X(sy, "by"), "seam_z - ins_len"], "ins_d", "ins_len", body=f"M3 Insert {nm}")
    cyl(f"M3 Insert Bore {nm}", [X(sx), X(sy, "by"), "seam_z - ins_len - 1 mm"], "3 mm", "ins_len + 2 mm", op="cut", target=f"M3 Insert {nm}")
M25I = [f"M2.5 Insert {nm}" for nm, *_ in HOLES]
for nm, hx, hy in HOLES:
    cyl(f"M2.5 Insert {nm}", [hx, hy, "z_so - i25_len"], "i25_d", "i25_len", body=f"M2.5 Insert {nm}")
    cyl(f"M2.5 Insert Bore {nm}", [hx, hy, "z_so - i25_len - 1 mm"], "2.5 mm", "i25_len + 2 mm", op="cut", target=f"M2.5 Insert {nm}")

# ---------------- Top Shell with its captive screws ----------------
cur[0] = "top"
box("Top Block", "-L/2", "L/2", "-W/2", "W/2", "seam_z", "H - seam_z", body=TS)
box("Top Cavity", "-Li - lip_c", "Li + lip_c", "-Wi - lip_c", "Wi + lip_c", "seam_z - 1 mm", "H - roof_t - seam_z + 1 mm", op="cut", target=TS)
for nm, sx, sy in CORN:
    p = [X(sx), X(sy, "by")]
    cyl(f"Top Boss {nm}", p + ["seam_z"], "boss_od", "H - roof_t - seam_z", target=TS)
    cyl(f"Counterbore {nm}", p + ["z_hs"], "cb_d", "H - z_hs + 1 mm", op="cut", target=TS)
    cyl(f"Clearance Hole {nm}", p + ["seam_z - 1 mm"], "clear_d", "z_hs - seam_z + 1 mm", op="cut", target=TS)
    cyl(f"Washer Pocket {nm}", p + ["seam_z - 1 mm"], "pocket_d", "pocket_h + 1 mm", op="cut", target=TS)
pf(TS, ["0 mm", "0 mm", "H"])
WS = [f"Captive Washer {nm}" for nm, *_ in CORN]
for nm, sx, sy in CORN:
    p = [X(sx), X(sy, "by")]
    cyl(f"Captive Washer {nm}", p + ["seam_z"], "washer_od", "washer_t", body=f"Captive Washer {nm}")
    cyl(f"Captive Washer Bore {nm}", p + ["seam_z - 1 mm"], "washer_id", "washer_t + 2 mm", op="cut", target=f"Captive Washer {nm}")
    pf(f"Captive Washer {nm}", [X(sx), num(X(sy, "by")) + 2.5, "seam_z"])
# four M3 x 16 from SolidCraft's ISO 4762 parts, each picked on its clearance hole's wall so a rigid joint seats its
# head on the counterbore's floor and it follows the hole when the seam moves
zp = num("z_hs - 0.5 mm")
add("parts.insert", family="socket_head_cap_screw", size="M3", length=16,
    at=[[num(X(sx)) + num("clear_d/2"), num(X(sy, "by")), zp] for nm, sx, sy in CORN], name="M3 Screw")
add("body.rename", body="Body1", name="M3 Screw")   # one body, placed four times
cur[0] = None
SCR = ["M3 Screw"] + [f"M3 Screw (M3 Screw:{i})" for i in range(2, 5)]   # in CORN's order

# ---------------- opening: screws back off, then the Top Shell lifts with them ----------------
mv([TS] + WS, ["0 mm", "0 mm", "lift*max(0, sep - 0.25)/0.75"], "Top Shell lifted")
# backing off is the screws' seat joints' offset, an expression the joints follow (a move of a placed part isn't kept
# in the timeline, so it can't follow sep)
for j in ["M3 Screw seat"] + [f"M3 Screw seat {i}" for i in range(2, 5)]:
    add("joint.edit", joint=j, offset="back*min(1, 4*sep)")
EXCL = [[BS, i, "heat-set insert melted into its hole"] for i in M3I + M25I] + \
       [[s, w, "screw cuts its own thread through the captive washer"] for s, w in zip(SCR, WS)]
add("inspect.interference", exclude_pairs=EXCL)

def ctx(seam_label=""):
    """Internals for the fit checks: the Raspberry Pi 4 board with its four 2.7 mm holes, an envelope over it for
    its parts and connectors (16 mm tall, 3 mm past every edge), its four M2.5 x 6 screws, and the driver paths."""
    k = []
    def C(cmd, **p): k.append({"command": cmd, "params": p})
    C("sketch.create", plane="XY", name="Context Board", offset="z_so"); C("sketch.rectangle.two_point", p0=["-bl/2", "-bw/2"], p1=["bl/2", "bw/2"]); C("sketch.finish")
    C("solid.extrude", sketch="Context Board", distance="bt", name="Context Board", body_name="Context Board")
    for nm, hx, hy in HOLES:
        C("solid.cylinder", base=[hx, hy, "z_so - 1 mm"], axis=[0, 0, 1], diameter="2.7 mm", height="bt + 2 mm", operation="cut", targets=["Context Board"], name=f"Context Board Hole {nm}")
    C("sketch.create", plane="XY", name="Context Parts Envelope", offset="z_so + bt"); C("sketch.rectangle.two_point", p0=["-bl/2 - 3 mm", "-bw/2 - 3 mm"], p1=["bl/2 + 3 mm", "bw/2 + 3 mm"]); C("sketch.finish")
    C("solid.extrude", sketch="Context Parts Envelope", distance="16 mm", name="Context Parts Envelope", body_name="Context Parts Envelope")
    for nm, hx, hy in HOLES:   # the envelope stands clear of the screw heads, as the board's 6 mm pads keep parts away
        C("solid.cylinder", base=[hx, hy, "z_so + bt - 1 mm"], axis=[0, 0, 1], diameter="6 mm", height="18 mm", operation="cut", targets=["Context Parts Envelope"], name=f"Context Pad Keep-out {nm}")
    return k

def ctx_screws():
    """The board's four M2.5 x 6 screws, standing on the board's top face over each hole (no joint: the board doesn't
    move)."""
    z = num("z_so + bt")
    return [{"command": "parts.insert", "params": {"family": "socket_head_cap_screw", "size": "M2.5", "length": 6,
             "point": [num(hx), num(hy), z], "direction": [0, 0, 1], "name": f"Board Screw {nm}"}} for nm, hx, hy in HOLES]

if __name__ == "__main__":
    json.dump({"commands": c}, open(os.path.join(here, "build.json"), "w"), indent=1)
    base = [k for k in c if k["command"] != "inspect.interference"]
    def ch(n, v): return {"command": "parameters.change", "params": {"name": n, "expression": v}}
    def mvk(b, t, n): return {"command": "solid.move", "params": {"bodies": b, "translate": t, "name": n}}
    ex = list(base) + [mvk([TS] + WS + SCR, [0, 0, 70], "Explode Top Shell"), mvk(WS, [0, 0, -14], "Explode Captive Washers"),
                       mvk(M3I, [0, 0, 16], "Explode M3 Inserts"), mvk(M25I, [0, 0, 14], "Explode M2.5 Inserts")]
    ex += [{"command": "joint.edit", "params": {"joint": j, "offset": "30 mm"}} for j in ["M3 Screw seat"] + [f"M3 Screw seat {i}" for i in range(2, 5)]]
    json.dump({"commands": ex}, open(os.path.join(here, "exploded-build.json"), "w"), indent=1)
    # cutaway: half open (screws backed off, Top Shell partway up with them), an arrow down each screw and one down the
    # Top Shell's assembly direction. The picture is cut on the front bosses' axis plane with snapshot --section.
    cut = list(base) + [ch("sep", "0.55")]
    for i, (b, a, ln) in enumerate((([num("-bx"), num("-by"), 74], [0, 0, -1], 10), ([0, num("-by"), 82], [0, 0, -1], 18))):
        nm = "Assembly Direction" + ("" if i == 0 else " Top Shell")
        cut += [{"command": "solid.cylinder", "params": {"base": b, "axis": a, "diameter": 2, "height": ln, "name": nm, "body_name": nm}},
                {"command": "solid.cone", "params": {"base": [p + q*ln for p, q in zip(b, a)], "axis": a, "diameter": 5, "top_diameter": 0.01, "height": 6, "operation": "join", "targets": [nm], "name": nm + " Head"}}]
    json.dump({"commands": cut}, open(os.path.join(here, "cutaway-build.json"), "w"), indent=1)
    os.makedirs(os.path.join(here, "subassemblies"), exist_ok=True)
    for n, cmds in SUB.items():
        json.dump({"commands": PARAMS + cmds}, open(os.path.join(here, "subassemblies", f"{n}.build.json"), "w"), indent=1)
    os.makedirs(os.path.join(here, "seam-test"), exist_ok=True)
    for nm, v in (("before", "30 mm"), ("after", "40 mm")):
        t = base + [ch("seam_z", v)] + ctx() + ctx_screws() + [{"command": "inspect.interference", "params": {"exclude_pairs": EXCL}}]
        json.dump({"commands": t}, open(os.path.join(here, "seam-test", f"{nm}.build.json"), "w"), indent=1)
