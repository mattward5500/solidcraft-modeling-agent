#!/usr/bin/env python3
"""Before/after test: swap the sensor module and see what must stay fixed.

  python3 swap-test.py            (needs `solidcraft` on PATH; builds build.json first)

Cases: the PMS5003 defaults, the largest module in the range, the smallest. For each it records
  - the shell's and cover's bounding box and volume (the exterior silhouette: must not change),
  - the sensor module's centre (the air path centreline: must not change),
  - the tray's volume (the part that is meant to change),
  - interference across every body, including the two air-path keep-out boxes (must be none),
  - the open vent area under each air path, from probe bodies that run the port's footprint through the wall
    (the shell's interference volume with the probe is the wall left in the way).
"""
import json, subprocess, sys, tempfile
from pathlib import Path

here = Path(__file__).resolve().parent
CASES = {
    "default (PMS5003 50 x 38 x 21)": {},
    "largest module (60 x 45 x 25)": {"sm_l": "60 mm", "sm_w": "45 mm", "sm_h": "25 mm"},
    "smallest module (40 x 30 x 15)": {"sm_l": "40 mm", "sm_w": "30 mm", "sm_h": "15 mm"},
}

def cli(args):
    r = subprocess.run(["solidcraft", *args], capture_output=True, text=True)
    if r.returncode: sys.exit(r.stderr or r.stdout)
    return r.stdout

def run(cmds, design):
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as f:
        json.dump({"commands": cmds}, f)
    return json.loads(cli(["run", f.name, "--in", str(design), "--results"]))

def probe(name, z0, z1):
    # a box through the wall under one air path: sensor port width, same Y span as the air path
    return [
        {"command": "sketch.create", "params": {"plane": "XZ", "name": name, "offset": "ty - sm_h + 2 mm"}},
        {"command": "sketch.rectangle.two_point", "params": {"p0": ["-port_w/2", f"-({z0})"], "p1": ["port_w/2", f"-({z1})"]}},
        {"command": "sketch.finish", "params": {}},
        {"command": "solid.extrude", "params": {"sketch": name, "distance": "sm_h - 4 mm", "name": name, "body_name": name}},
    ]

with tempfile.TemporaryDirectory() as tmp:
    design = Path(tmp) / "m.json"
    cli(["run", str(here / "build.json"), "--save", str(design)])
    for label, case in CASES.items():
        steps = [{"command": "parameters.change", "params": {"name": n, "expression": v}} for n, v in case.items()]
        steps += [{"command": "document.inspect", "params": {"measure": True}}, {"command": "inspect.interference", "params": {}}]
        out = run(steps, design)
        ins, inter = out[-2], out[-1]
        bodies = {b["name"]: b for b in ins["bodies"]}
        print(f"== {label}")
        for n in ("Front Shell", "Rear Cover"):
            b = bodies[n]
            print(f"   {n}: volume {b['volume_mm3']:.3f}  bbox {[round(v, 3) for v in b['bbox']['min']]} .. {[round(v, 3) for v in b['bbox']['max']]}")
        sm = bodies["Sensor Module (ref)"]["bbox"]
        print(f"   Sensor Module centre Z {(sm['min'][2] + sm['max'][2]) / 2:.3f}  X {(sm['min'][0] + sm['max'][0]) / 2:.3f}  back face Y {sm['max'][1]:.3f}")
        print(f"   Sensor Tray: volume {bodies['Sensor Tray']['volume_mm3']:.3f}")
        print(f"   interference pairs across all bodies: {inter['count']}")
        for n, z0, z1 in (("Inlet Probe", "0 mm", "wall"), ("Outlet Probe", "en_h - wall", "en_h")):
            r = run([*steps[:-2], *probe(n, z0, z1), {"command": "inspect.interference", "params": {}}], design)[-1]
            blocked = sum(i["volume_mm3"] for i in r["interferences"] if n in (i["a"], i["b"]) and "Front Shell" in (i["a"], i["b"]))
            wall = bodies["Front Shell"]
            # probe footprint = port_w x (sm_h - 4); open area = footprint - blocked / wall thickness
            port_w = (sm["max"][0] - sm["min"][0]) - 10
            span = (sm["max"][1] - sm["min"][1]) - 4
            wallt = 2.4
            print(f"   {n}: wall left in the way {blocked:.2f} mm3 of {port_w * span * wallt:.2f}; open area {port_w * span - blocked / wallt:.1f} mm2 of {port_w * span:.1f}")

# ---- assembly and service paths, at the defaults and with the largest module
TRAY = ["Sensor Tray", "Sensor Module (ref)", "Controller Board (ref)", "Board Components (ref)", "USB Plug (ref)", "USB Cable (ref)",
        "Body2", "Body3", "Body4", "Body5"]
COVER = ["Rear Cover", "Body1"]   # Body1 is the cover screws component (its two screws move together)
def mv(bodies, t): return {"command": "solid.move", "params": {"bodies": bodies, "translate": t, "name": "move " + bodies[0]}}
PATHS = [
    ("cover 10 mm off the shell (cable stays)", [mv(COVER, [0, 10, 0])]),
    ("cover 70 mm off, tray 0 mm out", [mv(COVER, [0, 70, 0])]),
    ("cover off, tray 10 mm out along its rails", [mv(COVER, [0, 70, 0]), mv(TRAY, [0, 10, 0])]),
    ("cover off, tray 25 mm out", [mv(COVER, [0, 70, 0]), mv(TRAY, [0, 25, 0])]),
    ("cover off, tray 70 mm out (clear)", [mv(COVER, [0, 70, 0]), mv(TRAY, [0, 70, 0])]),
    ("cover off, tray 70 mm out, sensor module 80 mm up out of its cradle", [mv(COVER, [0, 70, 0]), mv(TRAY, [0, 70, 0]), mv(["Sensor Module (ref)"], [0, 0, 80])]),
    ("CONTROL: tray 2 mm too far forward", [mv(TRAY, [0, -2, 0])]),
    ("CONTROL: sensor module 1 mm wider each side", [{"command": "parameters.change", "params": {"name": "sm_clear", "expression": "-0.5 mm"}}]),
]
print("\n== assembly paths, defaults")
with tempfile.TemporaryDirectory() as tmp:
    design = Path(tmp) / "m.json"
    cli(["run", str(here / "build.json"), "--save", str(design)])
    for label, cmds in PATHS:
        r = run([*cmds, {"command": "inspect.interference", "params": {}}], design)[-1]
        pairs = [f"{i['a']} / {i['b']}" for i in r["interferences"]]
        print(f"   {label}: {r['count']} interfering pairs {pairs if pairs else ''}")
