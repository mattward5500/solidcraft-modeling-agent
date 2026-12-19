"""Writes build.json, exploded-build.json and the three subassembly scripts for quick-change-pcb-test-fixture.
Edit this, not the generated files.

A bed-of-nails style test fixture in four printed parts and six reference bodies:
  base-and-clamp  Base: the fixed datum. A pocket for the board nest, two locating pegs, four stop pads (the probe plate rests on
                  them) with M3 inserts. Clamp: a frame over the probe plate, four M3 x 10 into the stop pads.
  board-nest      Nest: swaps with the board. Same outside size for every board, so it drops into the base pocket; its own
                  pocket takes the board. Ref Board: the board under test (with its test pads) for the check.
  probe-plate     Probe Plate: swaps with the board. Same outside size and peg and screw holes for every board; its holes put
                  four spring probes over the board's pads. Ref Probe 1 to 4: the probes, at their working compression.

World frame: origin at the centre of the nest pocket in plan, Z up, Z = 0 at the base's top face (the nest's top stands nest_up above it).
The board is centred in its pocket and its pads are given from the board's centre, so the probes (same X, Y) land on the pads
whatever the board's size. Probe plate underside z_stop = pad top - compression + free tip projection, so the board's thickness
(which only changes the pocket depth) never changes the probes' compression.
"""
import json, sys, os

c = []
SUB = {"base-and-clamp": [], "board-nest": [], "probe-plate": []}
cur = [None]
PARAMS = []
P = []   # (name, default, unit, comment, min, max, source) for entry.json: user parameters only
def add(cmd, **p):
    k = {"command": cmd, "params": p}; c.append(k)
    if cur[0]: SUB[cur[0]].append(k)
def par(n, e, cm, lo=None, hi=None, src=None, fav=False):
    k = {"command": "parameters.add", "params": dict(name=n, expression=e, comment=cm, favorite=fav)}; c.append(k); PARAMS.append(k)
    if lo is not None:
        v, u = e.split()
        P.append((n, float(v), u, cm, lo, hi, src))

# --- the board under test: the parameters a second nest changes ------------------------------------------
par("board_l", "40 mm", "Board length (X). Range 30 to 44 mm. Board A default; board B is 30.", 30, 44, "Proposed board A: a generic 40 x 28 x 1.6 mm module", True)
par("board_w", "28 mm", "Board width (Y). Range 20 to 32 mm. Board B is 20.", 20, 32, "Proposed board A", True)
par("pcb_t", "1.6 mm", "Board thickness. Range 0.8 to 2.4 mm (the nest floor is 5 - pcb_t thick). Board B is 1.0.", 0.8, 2.4, "Proposed: 1.6 mm is the common FR-4 thickness", True)
PADS = [("a", -13, 8, (-13, -3), (3, 8)), ("b", 13, 8, (3, 13), (3, 8)), ("c", -13, -8, (-13, -3), (-8, -3)), ("d", 13, -8, (3, 13), (-8, -3))]
for n, x, y, (x0, x1), (y0, y1) in PADS:
    par(f"pad_{n}_x", f"{x} mm", f"Pad {n.upper()} X from the board's centre, which is also probe {n.upper()}'s X. Range {x0} to {x1} mm (its own quadrant, at least 3 mm from the centre lines, so pads stay apart and 0.75 mm in from the edge of the smallest board).", x0, x1, "Proposed pad pattern", True)
    par(f"pad_{n}_y", f"{y} mm", f"Pad {n.upper()} Y from the board's centre, also probe {n.upper()}'s Y. Range {y0} to {y1} mm.", y0, y1, "Proposed pad pattern", True)
par("pad_d", "2.5 mm", "Test pad diameter. Range 2 to 4 mm. Must be at least head_d + 2 x pos_err (see the margin check in the README).", 2, 4, "Proposed; sized from the error budget")
par("cu_t", "0.035 mm", "Pad copper height above the board face (1 oz copper: assumed).")
# --- spring probe: Adafruit P75-B1 listing ------------------------------------------------------------------
for n, e, cm in [
 ("probe_free_len", "16 mm", "Cited: P75-B1 total length uncompressed (Adafruit product 2430)."),
 ("probe_comp_len", "13 mm", "Cited: P75-B1 total length compressed (Adafruit product 2430)."),
 ("stroke", "probe_free_len - probe_comp_len", "Derived: working stroke, 3 mm (the listing does not state it directly)."),
 ("barrel_d", "1 mm", "Cited: P75-B1 body diameter (Adafruit product 2430)."),
 ("head_d", "0.7 mm", "Cited: P75-B1 contact head diameter (Adafruit product 2430)."),
 ("barrel_len", "12.5 mm", "ASSUMED: barrel length, not on the listing. Measure with calipers; head_free follows."),
 ("head_free", "probe_free_len - barrel_len", "Derived: plunger length out of the barrel when free, 3.5 mm."),
 ("c_lo", "0.5 mm", "Fixed: least compression accepted (contact force and board flatness margin)."),
 ("c_hi", "stroke - 0.5 mm", "Derived: largest compression accepted, leaves 0.5 mm before the plunger bottoms out."),
]: par(n, e, cm)
par("c_nom", "1.5 mm", "Probe compression at the pads. Range 0.8 to 2.2 mm (inside c_lo to c_hi with margin for pcb_tol).", 0.8, 2.2, "Proposed: the middle of the 3 mm stroke", True)
par("pcb_tol", "0.15 mm", "Board thickness tolerance. Range 0 to 0.3 mm.", 0, 0.3, "Assumed: typical FR-4 +-10 percent")
par("b_below", "1 mm", "Barrel end below the plate's underside. Range 0.5 to 2 mm.", 0.5, 2, "Proposed default")
# --- clearances (printer-agnostic: set from fit-test-coupon) --------------------------------------------------
par("nest_clear", "0.2 mm", "Clearance per side, nest in the base pocket. Take it from the fit-test-coupon. Range 0.1 to 0.4 mm.", 0.1, 0.4, "Set from fit-test-coupon", True)
par("board_clear", "0.3 mm", "Clearance per side, board in the nest pocket. Range 0.15 to 0.6 mm.", 0.15, 0.6, "Proposed default", True)
par("peg_clear", "0.2 mm", "Clearance per side, peg in the probe plate's hole. Take it from the fit-test-coupon. Range 0.1 to 0.4 mm.", 0.1, 0.4, "Set from fit-test-coupon", True)
par("probe_clear", "0.05 mm", "Probe hole diameter over the barrel. Range 0 to 0.15 mm. The probe is held by friction and its wire: bench test.", 0, 0.15, "Set from fit-test-coupon")
# --- fixture layout -------------------------------------------------------------------------------------------
for n, e, cm in [
 ("nest_l", "50 mm", "Fixed: nest length (X), the same for every board."), ("nest_w", "40 mm", "Fixed: nest width (Y), the same for every board."),
 ("seat_d", "4 mm", "Fixed: depth of the base pocket."), ("nest_up", "1 mm", "Fixed: how far the nest's top stands above the base's top."),
 ("nest_t", "seat_d + nest_up", "Derived: nest height."),
 ("base_t", "8 mm", "Fixed: base plate thickness."), ("base_l", "92 mm", "Fixed: base length (X)."), ("base_w", "72 mm", "Fixed: base width (Y)."),
 ("stop_x", "38 mm", "Fixed: stop pads and screws at +-stop_x (X)."), ("stop_y", "28 mm", "Fixed: stop pads and screws at +-stop_y (Y)."),
 ("stop_d", "8 mm", "Fixed: stop pad diameter: insert 4 mm hole plus 2 mm wall each side."),
 ("peg_x", "30 mm", "Fixed: locating pegs at +-peg_x on the X axis."), ("peg_d", "4 mm", "Fixed: peg diameter."),
 ("plate_l", "86 mm", "Fixed: probe plate and clamp length (X)."), ("plate_w", "66 mm", "Fixed: probe plate and clamp width (Y)."),
 ("plate_t", "5 mm", "Fixed: probe plate thickness, 5 x the probe's diameter to hold it upright."),
 ("clamp_t", "4.5 mm", "Fixed: clamp frame thickness (3.5 mm counterbore plus 1 mm)."),
 ("win_l", "52 mm", "Fixed: clamp window length (X), over the probes' tails."), ("win_w", "42 mm", "Fixed: clamp window width (Y)."),
 ("ins_hole", "4 mm", "Fixed: hole for the M3 x 5.7 heat-set insert (hardware/INVENTORY.md)."), ("ins_deep", "6.5 mm", "Fixed: insert hole depth."),
 ("clear_d", "3.4 mm", "Fixed: M3 clearance hole."), ("cbore_d", "6.5 mm", "Fixed: counterbore for the M3 head, 5.5 mm plus 1 mm."),
 ("cbore_h", "3.5 mm", "Fixed: counterbore depth, the 3 mm head plus 0.5 mm."),
 ("notch_w", "16 mm", "Fixed: width of the two thumb notches that let the nest be lifted out."),
 # derived heights
 ("z_pad", "nest_up + cu_t", "Derived: Z of the pad tops, where the probe tips land. The board's face is flush with the nest's top."),
 ("tip_out", "b_below + head_free", "Derived: how far a free plunger sticks out below the plate."),
 ("z_stop", "z_pad - c_nom + tip_out", "Derived: Z of the stop pads' top and the probe plate's underside."),
 ("z_clamp", "z_stop + plate_t", "Derived: Z of the plate's top and the clamp's underside."),
 ("z_screw", "z_clamp + clamp_t - cbore_h", "Derived: Z of the screw head's seat in the counterbore."),
 ("peg_h", "z_clamp - 0.5 mm", "Derived: peg height: it ends 0.5 mm below the plate's top, clear of the clamp."),
 ("hole_d", "barrel_d + probe_clear", "Derived: probe hole diameter."),
 ("peg_hole_d", "peg_d + 2*peg_clear", "Derived: peg hole diameter."),
 ("pos_err", "nest_clear + board_clear + peg_clear + probe_clear/2", "Derived: worst-case offset of a probe from its pad's centre along one axis."),
]: par(n, e, "Fixed layout constant: " + cm if not cm.startswith(("Derived", "Fixed")) else cm)

def sk(name, z=None, plane="XY"): add("sketch.create", plane=plane, name=name, **({"offset": z} if z else {}))
def rect(x, y): add("sketch.rectangle.two_point", p0=[f"-({x})", f"-({y})"], p1=[x, y])
def fin(): add("sketch.finish")
def ext(sketch, dist, name, body=None, op=None, targets=None, **kw):
    p = dict(sketch=sketch, distance=dist, name=name, **kw)
    if body: p["body_name"] = body
    if op: p["operation"] = op
    if targets: p["targets"] = targets
    add("solid.extrude", **p)
CORNERS = [("-stop_x", "-stop_y"), ("stop_x", "-stop_y"), ("-stop_x", "stop_y"), ("stop_x", "stop_y")]
PAD = [(n, f"pad_{n}_x", f"pad_{n}_y") for n, *_ in PADS]

# ===== Base ==================================================================================================
cur[0] = "base-and-clamp"
sk("Base Outline", "-base_t"); rect("base_l/2", "base_w/2"); fin()
ext("Base Outline", "base_t", "Base Plate", body="Base")
sk("Nest Pocket", "0 mm"); rect("nest_l/2 + nest_clear", "nest_w/2 + nest_clear"); fin()
ext("Nest Pocket", "seat_d", "Nest Pocket", op="cut", targets=["Base"], direction="negative")
sk("Thumb Notches", "0 mm")
add("sketch.rectangle.two_point", p0=["-notch_w/2", "nest_w/2 + nest_clear - 1 mm"], p1=["notch_w/2", "nest_w/2 + nest_clear + 7 mm"])
add("sketch.rectangle.two_point", p0=["-notch_w/2", "-(nest_w/2 + nest_clear - 1 mm)"], p1=["notch_w/2", "-(nest_w/2 + nest_clear + 7 mm)"])
fin()
ext("Thumb Notches", "seat_d", "Thumb Notches", op="cut", targets=["Base"], direction="negative", profiles="all")
sk("Stop Pads", "0 mm")
for x, y in CORNERS: add("sketch.circle.center", center=[x, y], diameter="stop_d")
fin()
ext("Stop Pads", "z_stop", "Stop Pads", op="join", targets=["Base"], profiles="all")
sk("Locating Pegs", "0 mm")
for x in ("-peg_x", "peg_x"): add("sketch.circle.center", center=[x, "0 mm"], diameter="peg_d")
fin()
ext("Locating Pegs", "peg_h", "Locating Pegs", op="join", targets=["Base"], profiles="all")
for i, (x, y) in enumerate(CORNERS):
    add("solid.hole", position=[x, y, "z_stop"], diameter="ins_hole", depth="ins_deep", type="simple", name=f"Insert Hole {i+1}", targets=["Base"])

# ===== Clamp =================================================================================================
sk("Clamp Outline", "z_clamp"); rect("plate_l/2", "plate_w/2"); fin()
ext("Clamp Outline", "clamp_t", "Clamp Frame", body="Clamp")
sk("Clamp Window", "z_clamp"); rect("win_l/2", "win_w/2"); fin()
ext("Clamp Window", "clamp_t", "Clamp Window", op="cut", targets=["Clamp"])
for i, (x, y) in enumerate(CORNERS):
    add("solid.hole", position=[x, y, "z_clamp + clamp_t"], diameter="clear_d", depth="clamp_t", type="counterbore", cb_diameter="cbore_d", cb_depth="cbore_h",
        name=f"Clamp Screw Hole {i+1}", targets=["Clamp"])

# ===== Nest and board ========================================================================================
cur[0] = "board-nest"
sk("Nest Outline", "-seat_d"); rect("nest_l/2", "nest_w/2"); fin()
ext("Nest Outline", "nest_t", "Nest Block", body="Nest")
sk("Board Pocket", "nest_up"); rect("board_l/2 + board_clear", "board_w/2 + board_clear"); fin()
ext("Board Pocket", "pcb_t", "Board Pocket", op="cut", targets=["Nest"], direction="negative")
sk("Board Outline", "nest_up - pcb_t"); rect("board_l/2", "board_w/2"); fin()
ext("Board Outline", "pcb_t", "Board", body="Ref Board")
for n, x, y in PAD:
    sk(f"Pad {n.upper()}", "nest_up"); add("sketch.circle.center", center=[x, y], diameter="pad_d"); fin()
    ext(f"Pad {n.upper()}", "cu_t", f"Pad {n.upper()}", body=f"Ref Pad {n.upper()}")

# ===== Probe plate and probes ================================================================================
cur[0] = "probe-plate"
sk("Plate Outline", "z_stop"); rect("plate_l/2", "plate_w/2"); fin()
ext("Plate Outline", "plate_t", "Plate Block", body="Probe Plate")
for n, x, y in PAD:
    add("solid.hole", position=[x, y, "z_clamp"], diameter="hole_d", depth="plate_t", type="simple", name=f"Probe Hole {n.upper()}", targets=["Probe Plate"])
for i, x in enumerate(("-peg_x", "peg_x")):
    add("solid.hole", position=[x, "0 mm", "z_clamp"], diameter="peg_hole_d", depth="plate_t", type="simple", name=f"Peg Hole {i+1}", targets=["Probe Plate"])
for i, (x, y) in enumerate(CORNERS):
    add("solid.hole", position=[x, y, "z_clamp"], diameter="clear_d", depth="plate_t", type="simple", name=f"Plate Screw Hole {i+1}", targets=["Probe Plate"])
for n, x, y in PAD:
    sk(f"Probe {n.upper()} Barrel", "z_stop - b_below"); add("sketch.circle.center", center=[x, y], diameter="barrel_d"); fin()
    ext(f"Probe {n.upper()} Barrel", "barrel_len", f"Probe {n.upper()} Barrel", body=f"Ref Probe {n.upper()}")
    sk(f"Probe {n.upper()} Head", "z_pad"); add("sketch.circle.center", center=[x, y], diameter="head_d"); fin()
    ext(f"Probe {n.upper()} Head", "z_stop - b_below - z_pad + 1 mm", f"Probe {n.upper()} Head", op="join", targets=[f"Ref Probe {n.upper()}"])
cur[0] = None

# ===== hardware: four M3 x 10 through the clamp and plate into the stop pad inserts =============================
cur[0] = "base-and-clamp"
add("parts.insert", family="socket_head_cap_screw", size="M3", length=10, name="Clamp Screws", at=[[round(sx * 38 + 1.7, 4), sy * 28, 10.035] for sx, sy in ((-1, -1), (1, -1), (-1, 1), (1, 1))])

cur[0] = None

# ===== print faces and interference ===============================================================================
add("body.print_face", body="Base", point=[0, 30, -8])
add("body.print_face", body="Nest", point=[20, 10, -4])
add("body.print_face", body="Probe Plate", point=[35, 0, 4.035])
add("body.print_face", body="Clamp", point=[35, 0, 9.035])
add("inspect.interference")

here = os.path.dirname(os.path.abspath(sys.argv[1])) if len(sys.argv) > 1 else "."
out = sys.argv[1] if len(sys.argv) > 1 else "build.json"
json.dump({"commands": c}, open(out, "w"), indent=1)
x = [k for k in c if k["command"] != "inspect.interference"]
def mv(bodies, t): x.append({"command": "solid.move", "params": {"bodies": bodies, "translate": t, "name": "Explode " + bodies[0]}})
EXPLODE = json.loads(os.environ.get("EXPLODE", "null"))
if EXPLODE:
    for bodies, t in EXPLODE: mv(bodies, t)
json.dump({"commands": x}, open(out.replace("build.json", "exploded-build.json"), "w"), indent=1)
os.makedirs(os.path.join(here, "subassemblies"), exist_ok=True)
for name, cmds in SUB.items():
    json.dump({"commands": PARAMS + cmds}, open(os.path.join(here, "subassemblies", f"{name}.build.json"), "w"), indent=1)
