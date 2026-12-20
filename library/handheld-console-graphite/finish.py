"""Appends to build.json what timeline.export_script leaves out: the standard screws, one
component per body, the assembly's rigid group, the exploded view and the colours.
Run once on a freshly exported build.json."""
import json, re, sys
from pathlib import Path

p = Path(__file__).with_name("build.json")
doc = json.loads(p.read_text())
cmds = doc["commands"]
# Battery and amplifiers sit 1.5 mm higher than first drawn, clear of the lofted back floor.
text = json.dumps(cmds)
for old, new in [("-back_c + 4.8 mm", "-back_c + 6.3 mm"), ("-back_c + 11.8 mm", "-back_c + 13.3 mm"),
                 ("-back_c + 7.8 mm", "-back_c + 9.3 mm")]:
    assert old in text, old
    text = text.replace(old, new)
cmds[:] = json.loads(text)

# Ranges narrowed to what the parameter walk (with interference) passed.
RANGES = {"x_mid": (50, 53), "x_lobe": (79, 81), "x_side": (99, 102), "face_z": (10, 12), "top_c": (36, 40),
          "bot_c": (39, 41), "bot_lobe": (50, 54), "back_c": (13.5, 15), "back_lobe": (22, 26),
          "r_face": (3, 4), "wall": (1.8, 2.2), "ctl_y": (3, 8), "scr_y": (1.8, 2), "ss_x": (8, 10.5),
          "ss_y": (-31.9, -31.5), "ss_d": (4, 4.6)}
for c in cmds:
    q = c["params"]
    if c["command"] == "parameters.add" and q["name"] in RANGES:
        lo, hi = RANGES[q["name"]]
        q["comment"] = re.sub(r"Range .*", "", q.get("comment", "")).strip() + f" Range {lo} to {hi}."

def add(command, **params):
    cmds.append({"command": command, "params": params})

front = ["Front Shell"] + [f"HW Insert {n}" for n in ["TL", "TR", "BL", "BR", "L1", "L2", "R1", "R2"]]
caps = ["DPad Cap", "X Cap", "B Cap", "Y Cap", "A Cap", "Select Cap", "Start Cap"]
shoulders = ["L Shoulder Cap", "R Shoulder Cap"]
display = ["REF Display 3.5in", "REF Speaker L", "REF Speaker R"]
controls = ["REF Button PCB L", "REF Button PCB R", "REF StartSelect PCB"] + [
    f"REF SW {n}" for n in ["Up", "Down", "Left", "Right", "X", "B", "Y", "A", "Select", "Start",
                            "Shoulder L", "Shoulder R"]]
core = ["REF Pico LiPo 2", "REF Battery 2000mAh", "REF Amp MAX98357A 1", "REF Amp MAX98357A 2",
        "REF SW Power", "Power Pin"]
back = ["Back Shell"]
groups = [(front, (0, 0, 45)), (caps, (0, 0, 75)), (shoulders, (0, 30, 45)), (display, (0, 0, 22)),
          (controls, (0, 0, 4)), (core, (0, 0, -20)), (back, (0, 0, -55))]
bodies = [b for g, _ in groups for b in g]
add("component.from_bodies", bodies=bodies)
add("joint.rigid_group", occurrences=[f"{b}:1" for b in bodies])
add("explode.create", name="Exploded",
    moves=[{"occurrence": f"{b}:1", "translate": list(t)} for g, t in groups for b in g])
add("parts.insert", family="socket_head_cap_screw", size="M3", length=10, name="Closure Screws M3x10",
    at=[[x + 1.7, y, -4] for x, y in [(-54, 27.5), (54, 27.5), (-54, -29), (54, -29)]])
add("parts.insert", family="socket_head_cap_screw", size="M2", length=6, name="PCB Screws M2x6",
    at=[[x + 1.2, y, 0] for x, y in [(-69, 17), (-91, -5), (91, 17), (69, -5)]])

add("parts.insert", family="socket_head_cap_screw", size="M2", length=4, name="Pico Screws M2x4",
    at=[[x + 1.05, 13.8, -7] for x in (-5.7, 5.7)])

for color, pick in [("#4a4d52", r"Shell$"), ("#1f2023", r"Cap$|^Power Pin$"), ("#2e7d4f", r"PCB|Pico|Amp"),
                    ("#10141c", r"Display"), ("#8b98a8", r"Battery"), ("#777777", r"Speaker"),
                    ("#b0b4b8", r"SW "), ("#c9a24b", r"Insert")]:
    add("appearance.assign", bodies=[b for b in bodies if re.search(pick, b)], color=color)
add("browser.visibility", folder="sketches", visible=False)
p.write_text(json.dumps(doc))
print(len(cmds), "commands,", len(bodies), "bodies")
