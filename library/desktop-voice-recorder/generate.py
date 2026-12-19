"""Writes build.json (and exploded-build.json) for desktop-voice-recorder. Edit this, not build.json.

A desktop voice recorder lying face-down on its faceplate, in three printed parts stacked along Z
(Z = 0 is the front face, +Z goes toward the back):
- Faceplate: front plate with a skirt that is the whole side wall. Speaker grille (seven slots over
  the speaker), a mic opening, two knob holes, a fader slot and two button holes. Behind the plate:
  a stadium ring that locates the speaker, a rectangular ring that locates the mic board, four
  corner posts with heat-set inserts.
- Electronics Carrier: a plate that sits on the posts inside the skirt. Its front carries a clamp
  ring that holds the speaker against the faceplate and a pillar that holds the mic board. Its back
  carries pegs for the Feather and the I2S amp, a slot for the mic wiring, and two pads with inserts.
- Battery Holder: the back cover. Posts press the boards onto their pegs, two saddles and two end
  walls hold an 18650 cell, four access holes reach the carrier screws, and two screws go into the pads.

Controls sit a fixed distance from the bottom edge; the speaker sits a fixed distance from the top
edge. Changing the speaker size changes the grille, the speaker ring and the clamp ring and nothing
else, so the controls and the mic wiring slot stay where they are.

Sketches on XY map (x, y) to (X, Y), normal +Z. Extrusions go +Z unless direction is "negative".
"""
import json, sys
c = []
def add(cmd, **p): c.append({"command": cmd, "params": p})

P = [
 ("W", "90 mm", "Outside width of the recorder (X). Range 90 to 110 mm.", True),
 ("L", "140 mm", "Outside length of the recorder (Y). Range 140 to 170 mm.", True),
 ("wall", "2.4 mm", "Skirt wall thickness. Range 2 to 3.2 mm.", True),
 ("face_t", "3 mm", "Faceplate thickness. Range 2.4 to 4 mm.", False),
 ("spk_d", "20 mm", "Speaker diameter (short axis). The default is the oval speaker's 20 mm width; raise it to fit a round speaker. Range 18 to 40 mm.", True),
 ("spk_l", "30 mm", "Speaker long axis. The slot is spk_d + 1 mm at least, so a round speaker is spk_l = spk_d. Range 30 to 45 mm.", True),
 ("spk_gap", "0.3 mm", "Clearance per side round the speaker in its ring. Take it from the fit-test-coupon. Range 0.15 to 0.5 mm.", True),
 ("car_clear", "0.3 mm", "Clearance per side between the carrier and the skirt. Take it from the fit-test-coupon. Range 0.15 to 0.5 mm.", True),
 ("hold_clear", "0.3 mm", "Clearance per side between the battery holder and the skirt. Take it from the fit-test-coupon. Range 0.15 to 0.5 mm.", True),
 ("board_clear", "0.3 mm", "Clearance per side round the mic board in its ring. Range 0.2 to 0.6 mm.", False),
 ("peg_clear", "0.3 mm", "Peg diameter is the board hole less this. Take it from the fit-test-coupon. Range 0.2 to 0.5 mm.", False),
 ("clamp_gap", "0.3 mm", "Gap between each clamp or hold-down post and the part it holds; must stay smaller than peg_proud. Range 0.2 to 0.5 mm.", False),
 ("bat_clear", "0.6 mm", "Clearance round the 18650 cell in its saddles and end walls. Range 0.4 to 1 mm.", False),
 ("wire_w", "5 mm", "Width of the mic wiring slot through the carrier. Range 4 to 8 mm.", False),
]
for n, e, cm, f in P: add("parameters.add", name=n, expression=e, comment=cm, favorite=f)
D = [
 # bought parts (see entry.json sources)
 ("spk_t", "5 mm", "Cited: Adafruit 3923 Mini Oval Speaker 30 x 20 x 5 mm. Which of the three is the depth is not stated; 5 mm is the smallest."),
 ("feather_l", "50.8 mm", "Assumed: Feather outline 2.0 in (Adafruit Feather specification); UNCONFIRMED against the RP2350 fab print."),
 ("feather_w", "22.86 mm", "Assumed: Feather outline 0.9 in; UNCONFIRMED against the RP2350 fab print."),
 ("feather_hx", "45.72 mm", "Assumed: Feather mounting holes 1.8 in apart along the board; UNCONFIRMED."),
 ("feather_hy", "17.78 mm", "Assumed: Feather mounting holes 0.7 in apart across the board; UNCONFIRMED."),
 ("feather_hd", "2.5 mm", "Assumed: Feather mounting hole diameter, for an M2.5; UNCONFIRMED."),
 ("pcb_t", "1.6 mm", "Assumed: board thickness of the Feather, the amp and the mic board."),
 ("amp_l", "19.4 mm", "Cited: Adafruit 3006 MAX98357A breakout 19.4 x 17.8 x 3.0 mm."),
 ("amp_w", "17.8 mm", "Cited: Adafruit 3006 breakout width."),
 ("amp_t", "3 mm", "Cited: Adafruit 3006 breakout height including its parts. Only the bare board (pcb_t) is modelled; the parts stand off the holes, so the hold-down posts at the holes never touch them."),
 ("amp_hs", "14 mm", "Assumed: the amp's two mounting holes 14 mm apart along its length; UNCONFIRMED (the product page gives only '2 mounting holes')."),
 ("mic_l", "15 mm", "Assumed: ICS-43434 breakout length; UNCONFIRMED (the product page gives no size)."),
 ("mic_w", "13 mm", "Assumed: ICS-43434 breakout width; UNCONFIRMED."),
 ("bat_l", "69 mm", "Cited: Adafruit 1781 18650 cell, 69 mm long."),
 ("bat_d", "18 mm", "Cited: Adafruit 1781 18650 cell, 18 mm diameter."),
 ("ctrl_depth", "12 mm", "Assumed: depth of the pots, fader and buttons behind the faceplate's inside face; UNCONFIRMED. The posts are this plus 2 mm."),
 # hardware (inventory)
 ("head_d", "5.5 mm", "Fixed: ISO 4762 M3 head diameter (hardware/INVENTORY.md)."),
 ("insert_hole_d", "4 mm", "Fixed: hole for the M3 x 5.7 heat-set insert (hardware/INVENTORY.md)."),
 ("insert_depth", "6.2 mm", "Fixed: insert hole depth, the 5.7 mm insert plus 0.5 mm."),
 ("clear_d", "3.4 mm", "Fixed: M3 clearance hole."),
 ("cbore_d", "6.5 mm", "Fixed: counterbore for the M3 head, 5.5 mm plus 1 mm."),
 ("cbore_h", "3.5 mm", "Fixed: counterbore depth, the 3 mm head plus 0.5 mm."),
 # layout constants
 ("pot_d", "7.4 mm", "Assumed: panel hole for a 7 mm pot bushing with 0.4 mm clearance; UNCONFIRMED (pot not chosen)."),
 ("btn_d", "8 mm", "Assumed: panel hole for a 6 mm tactile button's cap; UNCONFIRMED."),
 ("fader_l", "28 mm", "Assumed: fader slot length; UNCONFIRMED."),
 ("fader_w", "3.5 mm", "Assumed: fader slot width; UNCONFIRMED."),
 ("mic_d", "3 mm", "Assumed: mic opening in the faceplate; the board's port is about 1 mm, this leaves room to line up."),
 ("grille_w", "1.6 mm", "Fixed: grille slot width."),
 ("ring_t", "1.6 mm", "Fixed: wall of the speaker ring, the mic ring and the clamp ring."),
 ("post_d", "8 mm", "Fixed: corner post diameter, the 4 mm insert hole and 2 mm of wall."),
 ("post_in", "6 mm", "Fixed: post centre in from the skirt's inside faces."),
 ("car_t", "5 mm", "Fixed: carrier plate thickness, the 3.5 mm counterbore plus 1.5 mm."),
 ("hp_t", "5 mm", "Fixed: battery holder plate thickness, the 3.5 mm counterbore plus 1.5 mm."),
 ("stand_h", "3 mm", "Fixed: height of each board standoff on the carrier."),
 ("peg_proud", "0.8 mm", "Fixed: how far each peg stands above its board."),
 ("pad_s", "8 mm", "Fixed: carrier pad side, the 4.6 mm insert plus 1.6 mm wall each side, rounded up."),
 ("end_t", "2 mm", "Fixed: battery end wall thickness."),
 ("sad_t", "4 mm", "Fixed: battery saddle thickness along the cell."),
 ("tool_d", "8 mm", "Fixed: access hole through the holder over each carrier screw."),
 ("ctrl_y1", "22 mm", "Fixed: knob and fader row, up from the bottom outer edge."),
 ("ctrl_y2", "44 mm", "Fixed: button row, up from the bottom outer edge."),
 ("ctrl_dx", "28 mm", "Fixed: knob centres either side of the middle."),
 ("btn_dx", "14 mm", "Fixed: button centres either side of the middle."),
 ("spk_top", "24 mm", "Fixed: top edge of the speaker, down from the skirt's inside top; leaves room for the mic ring."),
 ("mic_x", "-16 mm", "Fixed: mic centre X."),
 ("mic_top", "9 mm", "Fixed: mic centre down from the skirt's inside top."),
 ("wire_x", "-30 mm", "Fixed: mic wiring slot centre X; clear of the largest speaker ring."),
 ("y_f", "20 mm", "Fixed: Feather centre Y."),
 ("y_a", "48 mm", "Fixed: amp centre Y."),
 # derived
 ("ix", "W/2 - wall", "Derived: half the inside width."),
 ("iy", "L/2 - wall", "Derived: half the inside length."),
 ("post_h", "ctrl_depth + 2 mm", "Derived: post height above the faceplate's inside face, so the carrier clears the controls."),
 ("z_car", "face_t + post_h", "Derived: Z of the carrier's front face, on the posts."),
 ("z_cb", "z_car + car_t", "Derived: Z of the carrier's back face."),
 ("pad_h", "bat_d + 2 mm", "Derived: pad height; room for the cell and its clearances between the carrier and the holder."),
 ("z_h", "z_cb + pad_h", "Derived: Z of the holder's front face, on the pads."),
 ("depth", "z_h + hp_t", "Derived: overall depth; the holder's back is flush with the skirt."),
 ("spk_len", "max(spk_l, spk_d + 1 mm)", "Derived: speaker long axis."),
 ("spk_y", "iy - spk_top - spk_d/2", "Derived: speaker centre Y."),
 ("spk_ring_h", "spk_t + spk_gap", "Derived: speaker ring height."),
 ("clamp_len", "z_car - (face_t + spk_t + clamp_gap)", "Derived: length of the carrier's clamp ring and pillar."),
 ("mic_y", "iy - mic_top", "Derived: mic centre Y."),
 ("mic_ring_h", "pcb_t + 1 mm", "Derived: mic ring height."),
 ("pad_x", "ix - 5 mm", "Derived: pad and holder screw X."),
 ("bat_y", "-L/2 + 40 mm", "Derived: cell centre Y, over the control zone."),
 ("bat_z", "z_h - bat_d/2 - 0.3 mm", "Derived: Z of the cell's axis, against the holder plate."),
 ("peg_d", "feather_hd - peg_clear", "Derived: peg diameter."),
 ("wire_y0", "10 mm", "Derived: wiring slot start Y."),
 ("wire_y1", "mic_y - 1 mm", "Derived: wiring slot end Y, just short of the mic centre line and clear of the corner post."),
]
for n, e, cm in D: add("parameters.add", name=n, expression=e, comment=cm)

SEC = {}
def sec(name): SEC[name] = len(c)

def sk(name, plane, offset=None):
    add("sketch.create", plane=plane, name=name, **({"offset": offset} if offset else {}))
def rect(x0, x1, y0, y1): add("sketch.rectangle.two_point", p0=[x0, y0], p1=[x1, y1])
def fin(): add("sketch.finish")
def ext(sketch, dist, name, body=None, op=None, targets=None, **kw):
    p = dict(sketch=sketch, distance=dist, name=name, **kw)
    if body: p["body_name"] = body
    if op: p["operation"] = op
    if targets: p["targets"] = targets
    add("solid.extrude", **p)
def circles(name, plane, offset, pts, dia):
    sk(name, plane, offset)
    for x, y in pts: add("sketch.circle.center", center=[x, y], diameter=dia)
    fin()
def stadium(width, y="spk_y"):
    add("sketch.slot.center_to_center", p0=["-(spk_len - spk_d)/2", y], p1=["(spk_len - spk_d)/2", y], width=width)

SX = ("-", "")
CORNERS = [(f"{sx}(ix - post_in)", f"{sy}(iy - post_in)") for sx in SX for sy in SX]
FEATHER = [(f"{sx}feather_hx/2", f"y_f {s} feather_hy/2") for sx in SX for s in ("-", "+")]
AMP = [(f"{sx}amp_hs/2", "y_a") for sx in SX]

sec("faceplate")
# ===== Faceplate: block, cavity, rings, posts, openings
sk("Faceplate Outline", "XY"); rect("-W/2", "W/2", "-L/2", "L/2"); fin()
ext("Faceplate Outline", "depth", "Faceplate Block", body="Faceplate")
sk("Faceplate Cavity", "XY", "face_t"); rect("-ix", "ix", "-iy", "iy"); fin()
ext("Faceplate Cavity", "depth - face_t", "Faceplate Cavity", op="cut", targets=["Faceplate"])
sk("Speaker Ring Outer", "XY", "face_t"); stadium("spk_d + 2*(spk_gap + ring_t)"); fin()
ext("Speaker Ring Outer", "spk_ring_h", "Speaker Ring", op="join", targets=["Faceplate"])
sk("Speaker Ring Inner", "XY", "face_t"); stadium("spk_d + 2*spk_gap"); fin()
ext("Speaker Ring Inner", "spk_ring_h", "Speaker Pocket", op="cut", targets=["Faceplate"])
sk("Mic Ring Outer", "XY", "face_t"); rect("mic_x - mic_l/2 - board_clear - ring_t", "mic_x + mic_l/2 + board_clear + ring_t", "mic_y - mic_w/2 - board_clear - ring_t", "mic_y + mic_w/2 + board_clear + ring_t"); fin()
ext("Mic Ring Outer", "mic_ring_h", "Mic Ring", op="join", targets=["Faceplate"])
sk("Mic Ring Inner", "XY", "face_t"); rect("mic_x - mic_l/2 - board_clear", "mic_x + mic_l/2 + board_clear", "mic_y - mic_w/2 - board_clear", "mic_y + mic_w/2 + board_clear"); fin()
ext("Mic Ring Inner", "mic_ring_h", "Mic Pocket", op="cut", targets=["Faceplate"])
circles("Corner Posts", "XY", "face_t", CORNERS, "post_d")
ext("Corner Posts", "post_h", "Corner Posts", op="join", targets=["Faceplate"], profiles="all")
for i, (x, y) in enumerate(CORNERS):
    add("solid.hole", position=[x, y, "z_car"], diameter="insert_hole_d", depth="insert_depth", type="simple", name=f"Post Insert Hole {i+1}", targets=["Faceplate"])
# openings through the plate: mic, knobs, buttons, fader
sk("Mic Opening", "XY"); add("sketch.circle.center", center=["mic_x", "mic_y"], diameter="mic_d"); fin()
ext("Mic Opening", "face_t", "Mic Opening", op="cut", targets=["Faceplate"])
sk("Control Holes", "XY")
for s in SX: add("sketch.circle.center", center=[f"{s}ctrl_dx", "-L/2 + ctrl_y1"], diameter="pot_d")
for s in SX: add("sketch.circle.center", center=[f"{s}btn_dx", "-L/2 + ctrl_y2"], diameter="btn_d")
add("sketch.slot.center_to_center", p0=["-(fader_l - fader_w)/2", "-L/2 + ctrl_y1"], p1=["(fader_l - fader_w)/2", "-L/2 + ctrl_y1"], width="fader_w")
fin()
ext("Control Holes", "face_t", "Control Holes", op="cut", targets=["Faceplate"])
sk("Grille Slots", "XY")
for i in range(7):
    y = f"spk_y + ({i} - 3)*(spk_d - grille_w)/6"
    add("sketch.slot.center_to_center", p0=["-(0.8*spk_len - grille_w)/2", y], p1=["(0.8*spk_len - grille_w)/2", y], width="grille_w")
fin()
ext("Grille Slots", "face_t", "Grille Slots", op="cut", targets=["Faceplate"])

sec("carrier")
# ===== Electronics Carrier
sk("Carrier Outline", "XY", "z_car"); rect("-(ix - car_clear)", "ix - car_clear", "-(iy - car_clear)", "iy - car_clear"); fin()
ext("Carrier Outline", "car_t", "Carrier Plate", body="Electronics Carrier")
for i, (x, y) in enumerate(CORNERS):
    add("solid.hole", position=[x, y, "z_cb"], diameter="clear_d", depth="car_t", type="counterbore", cb_diameter="cbore_d", cb_depth="cbore_h",
        name=f"Carrier Screw Hole {i+1}", targets=["Electronics Carrier"])
sk("Speaker Clamp Outer", "XY", "z_car"); stadium("spk_d"); fin()
ext("Speaker Clamp Outer", "clamp_len", "Speaker Clamp", op="join", targets=["Electronics Carrier"], direction="negative")
sk("Speaker Clamp Inner", "XY", "z_car"); stadium("spk_d - 2*ring_t"); fin()
ext("Speaker Clamp Inner", "clamp_len", "Speaker Clamp Opening", op="cut", targets=["Electronics Carrier"], direction="negative")
sk("Mic Clamp Pillar", "XY", "z_car"); rect("mic_x + mic_l/2 - 5 mm", "mic_x + mic_l/2 - 1 mm", "mic_y - 2 mm", "mic_y + 2 mm"); fin()
ext("Mic Clamp Pillar", "z_car - (face_t + pcb_t + clamp_gap)", "Mic Clamp", op="join", targets=["Electronics Carrier"], direction="negative")
sk("Wire Slot", "XY", "z_car"); rect("wire_x - wire_w/2", "wire_x + wire_w/2", "wire_y0", "wire_y1"); fin()
ext("Wire Slot", "car_t", "Wire Slot", op="cut", targets=["Electronics Carrier"])
circles("Board Standoffs", "XY", "z_cb", FEATHER + AMP, "feather_hd + 2.5 mm")
ext("Board Standoffs", "stand_h", "Board Standoffs", op="join", targets=["Electronics Carrier"], profiles="all")
circles("Feather Pegs", "XY", "z_cb + stand_h", FEATHER, "peg_d")
ext("Feather Pegs", "pcb_t + peg_proud", "Feather Pegs", op="join", targets=["Electronics Carrier"], profiles="all")
circles("Amp Pegs", "XY", "z_cb + stand_h", AMP, "peg_d")
ext("Amp Pegs", "pcb_t + peg_proud", "Amp Pegs", op="join", targets=["Electronics Carrier"], profiles="all")
sk("Carrier Pads", "XY", "z_cb")
for s in SX: rect(f"{s}pad_x - pad_s/2", f"{s}pad_x + pad_s/2", "-pad_s/2", "pad_s/2")
fin()
ext("Carrier Pads", "pad_h", "Carrier Pads", op="join", targets=["Electronics Carrier"], profiles="all")
for i, s in enumerate(SX):
    add("solid.hole", position=[f"{s}pad_x", "0 mm", "z_h"], diameter="insert_hole_d", depth="insert_depth", type="simple", name=f"Pad Insert Hole {i+1}", targets=["Electronics Carrier"])

sec("holder")
# ===== Battery Holder
sk("Holder Outline", "XY", "z_h"); rect("-(ix - hold_clear)", "ix - hold_clear", "-(iy - hold_clear)", "iy - hold_clear"); fin()
ext("Holder Outline", "hp_t", "Holder Plate", body="Battery Holder")
for i, s in enumerate(SX):
    add("solid.hole", position=[f"{s}pad_x", "0 mm", "z_h + hp_t"], diameter="clear_d", depth="hp_t", type="counterbore", cb_diameter="cbore_d", cb_depth="cbore_h",
        name=f"Holder Screw Hole {i+1}", targets=["Battery Holder"])
circles("Tool Access Holes", "XY", "z_h", CORNERS, "tool_d")
ext("Tool Access Holes", "hp_t", "Tool Access Holes", op="cut", targets=["Battery Holder"], profiles="all")
# hold-down posts over every peg, each with a cup for the peg's tip
circles("Feather Hold Posts", "XY", "z_h", FEATHER, "feather_hd + 2.5 mm")
ext("Feather Hold Posts", "z_h - (z_cb + stand_h + pcb_t + clamp_gap)", "Feather Hold Posts", op="join", targets=["Battery Holder"], direction="negative", profiles="all")
circles("Amp Hold Posts", "XY", "z_h", AMP, "feather_hd + 2.5 mm")
ext("Amp Hold Posts", "z_h - (z_cb + stand_h + pcb_t + clamp_gap)", "Amp Hold Posts", op="join", targets=["Battery Holder"], direction="negative", profiles="all")
for i, (x, y) in enumerate(FEATHER + AMP):
    add("solid.hole", position=[x, y, "z_cb + stand_h + pcb_t + clamp_gap"], diameter="peg_d + 0.6 mm", depth="peg_proud + 0.5 mm", type="simple", name=f"Peg Cup {i+1}", targets=["Battery Holder"])
# cell: two end walls and two saddles with a cylindrical notch
sk("Battery End Walls", "XY", "z_h")
for s in SX:
    rect(f"{s}(bat_l/2 + bat_clear)", f"{s}(bat_l/2 + bat_clear + end_t)", "bat_y - bat_d/2 - 2 mm", "bat_y + bat_d/2 + 2 mm")
fin()
ext("Battery End Walls", "pad_h - 0.5 mm", "Battery End Walls", op="join", targets=["Battery Holder"], direction="negative", profiles="all")
sk("Battery Saddles", "XY", "z_h")
for s in SX:
    rect(f"{s}12 mm - sad_t/2", f"{s}12 mm + sad_t/2", "bat_y - bat_d/2 - 2 mm", "bat_y + bat_d/2 + 2 mm")
fin()
ext("Battery Saddles", "z_h - bat_z", "Battery Saddles", op="join", targets=["Battery Holder"], direction="negative", profiles="all")
sk("Battery Notch", "YZ"); add("sketch.circle.center", center=["bat_y", "bat_z"], diameter="bat_d + 2*bat_clear"); fin()
ext("Battery Notch", "bat_l + 2*bat_clear + 2*end_t", "Battery Notch", op="cut", targets=["Battery Holder"], direction="symmetric")

sec("refs")
# ===== reference bodies (bought parts and the wiring path), for fit and interference checks
sk("Ref Speaker", "XY", "face_t"); stadium("spk_d"); fin()
ext("Ref Speaker", "spk_t", "Ref Speaker", body="Ref Speaker")
sk("Ref Mic", "XY", "face_t"); rect("mic_x - mic_l/2", "mic_x + mic_l/2", "mic_y - mic_w/2", "mic_y + mic_w/2"); fin()
ext("Ref Mic", "pcb_t", "Ref Mic", body="Ref Mic")
sk("Ref Feather", "XY", "z_cb + stand_h"); rect("-feather_l/2", "feather_l/2", "y_f - feather_w/2", "y_f + feather_w/2"); fin()
ext("Ref Feather", "pcb_t", "Ref Feather", body="Ref Feather")
sk("Ref Amp", "XY", "z_cb + stand_h"); rect("-amp_l/2", "amp_l/2", "y_a - amp_w/2", "y_a + amp_w/2"); fin()
ext("Ref Amp", "pcb_t", "Ref Amp", body="Ref Amp")
for i, (x, y) in enumerate(FEATHER):
    add("solid.hole", position=[x, y, "z_cb + stand_h + pcb_t"], diameter="feather_hd", depth="pcb_t", type="simple", name=f"Ref Feather Hole {i+1}", targets=["Ref Feather"])
for i, (x, y) in enumerate(AMP):
    add("solid.hole", position=[x, y, "z_cb + stand_h + pcb_t"], diameter="feather_hd", depth="pcb_t", type="simple", name=f"Ref Amp Hole {i+1}", targets=["Ref Amp"])
sk("Ref Battery", "YZ"); add("sketch.circle.center", center=["bat_y", "bat_z"], diameter="bat_d"); fin()
ext("Ref Battery", "bat_l", "Ref Battery", body="Ref Battery", direction="symmetric")
# wiring envelope: down from the mic board through the slot, then along the carrier's back to the Feather
sk("Ref Wire Vertical", "XY", "face_t + pcb_t"); rect("wire_x - 2 mm", "wire_x + 2 mm", "mic_y - 6 mm", "mic_y - 2 mm"); fin()
ext("Ref Wire Vertical", "z_cb + 4 mm - (face_t + pcb_t)", "Ref Wire Vertical", body="Ref Mic Wiring")
sk("Ref Wire Run", "XY", "z_cb"); rect("wire_x - 2 mm", "wire_x + 2 mm", "y_f", "mic_y - 2 mm"); fin()
ext("Ref Wire Run", "4 mm", "Ref Wire Run", op="join", targets=["Ref Mic Wiring"])

# ===== hardware: M3 x 6 screws, seated in each counterbore (carrier to posts, holder to pads)
sec("carrier_screws")
add("parts.insert", family="socket_head_cap_screw", size="M3", length=6,
    at=[[-36.6, -61.6, 18.5], [36.6, -61.6, 18.5], [-36.6, 61.6, 18.5], [36.6, 61.6, 18.5]], name="Carrier Screws")
sec("holder_screws")
add("parts.insert", family="socket_head_cap_screw", size="M3", length=6, at=[[-37.6, 0, 43.5], [37.6, 0, 43.5]], name="Holder Screws")

sec("print_faces")
add("body.print_face", body="Faceplate", point=[0, 0, 0])
add("body.print_face", body="Electronics Carrier", point=[0, 0, 22])
add("body.print_face", body="Battery Holder", point=[0, 0, 47])
sec("end")
add("inspect.interference")
out = sys.argv[1] if len(sys.argv) > 1 else "build.json"
json.dump({"commands": c}, open(out, "w"), indent=1)

# exploded preview: the stack pulled apart along Z, boards and cell with their parts
x = [k for k in c if k["command"] != "inspect.interference"]
def mv(bodies, t): x.append({"command": "solid.move", "params": {"bodies": bodies, "translate": t, "name": "Explode " + bodies[0]}})
mv(["Ref Speaker", "Ref Mic"], [0, 0, 30])
mv(["Electronics Carrier", "Ref Feather", "Ref Amp", "Ref Mic Wiring"], [0, 0, 60])
mv(["Ref Battery"], [0, 0, 90])
mv(["Battery Holder"], [0, 0, 120])
json.dump({"commands": x}, open(out.replace("build.json", "exploded-build.json"), "w"), indent=1)

# editable subassemblies: the same parameters with one printed part (and its screws) each, plus the bought-part references
import os
os.makedirs(os.path.join(os.path.dirname(os.path.abspath(out)), "subassemblies"), exist_ok=True)
params = c[:SEC["faceplate"]]
def part(name, ranges, face):
    cmds = params[:]
    for a, b in ranges: cmds += c[SEC[a]:SEC[b]]
    if face: cmds.append({"command": "body.print_face", "params": face})
    path = os.path.join(os.path.dirname(os.path.abspath(out)), "subassemblies", name + ".build.json")
    json.dump({"commands": cmds}, open(path, "w"), indent=1)
part("faceplate", [("faceplate", "carrier")], dict(body="Faceplate", point=[0, 0, 0]))
part("electronics-carrier", [("carrier", "holder"), ("carrier_screws", "holder_screws")], dict(body="Electronics Carrier", point=[0, 0, 22]))
part("battery-holder", [("holder", "refs"), ("holder_screws", "print_faces")], dict(body="Battery Holder", point=[0, 0, 47]))
part("bought-part-references", [("refs", "carrier_screws")], None)
