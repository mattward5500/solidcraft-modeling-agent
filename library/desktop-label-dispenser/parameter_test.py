#!/usr/bin/env python3
"""Before/after parameter test for desktop-label-dispenser: change the label width, show the feed path holds.

Rebuilds build.json for each case, changes the parameters, then checks
  - the Y and Z extents of the feed guide, peel plate, sensor bracket, clamp, sensor and web (must not
    change with the label width: only X moves),
  - the X extents of the sensor and the guide against the label edge: the optical axis stays axis_in
    (expected 4.8 - edge_gap - liner_m) inside the label's edge, and at least 1 mm,
  - the clearance from the web to each feed path part: the guide rails (guide_clear), the peel plate (peel_gap),
    the sensor body's slot floor (edge_gap) and the roll to the base, cheeks and cradle flanges (must stay positive),
  - interference between all bodies, screws excluded (must stay zero).
Writes parameter-test-results.json and exits 1 if any rule fails.

  python3 parameter_test.py            (needs solidcraft on PATH)
"""
import json, subprocess, sys, tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
CASES = [
    ("before (40 mm labels)", {}),
    ("20 mm labels", {"lab_w": "20 mm"}),
    ("60 mm labels", {"lab_w": "60 mm"}),
    ("100 mm labels", {"lab_w": "100 mm"}),
    ("100 mm labels, liner 2 mm, edge gap 1.5 mm", {"lab_w": "100 mm", "liner_m": "2 mm", "edge_gap": "1.5 mm"}),
    ("20 mm labels, liner 0.5 mm, edge gap 0.5 mm", {"lab_w": "20 mm", "liner_m": "0.5 mm", "edge_gap": "0.5 mm"}),
]
FEED = ["Feed Guide", "Peel Plate", "Sensor Bracket", "Sensor Clamp", "Ref Sensor", "Ref Web"]
PAIRS = [["Ref Web", b] for b in ("Feed Guide", "Peel Plate", "Ref Sensor", "Sensor Bracket", "Sensor Clamp", "Base")] + \
        [["Ref Label Roll", b] for b in ("Base", "Roll Cradle", "Flange Cap", "Feed Guide", "Sensor Bracket", "Sensor Clamp", "Peel Plate")]

def run(cmds):
    with tempfile.TemporaryDirectory() as tmp:
        f = Path(tmp) / "s.json"
        f.write_text(json.dumps({"commands": cmds}))
        done = subprocess.run(["solidcraft", "run", str(f), "--results"], capture_output=True, text=True)
    if done.returncode:
        sys.exit(done.stderr[-2000:])
    return json.loads(done.stdout)

build = [c for c in json.loads((HERE / "build.json").read_text())["commands"] if c["command"] != "inspect.interference"]
out, before, failed = [], None, []
for label, case in CASES:
    cmds = [{"command": "parameters.change", "params": {"name": n, "expression": v}} for n, v in case.items()]
    cmds += [{"command": "inspect.clearance", "params": {"pairs": PAIRS, "clearance": 200}},
             {"command": "inspect.interference", "params": {}},
             {"command": "document.inspect", "params": {"measure": True}}]
    res = run(build + cmds)[len(build) + len(case):]
    near = res[0].get("near", [])
    gaps = {" to ".join(sorted((x["a"], x["b"]))): round(x["distance_mm"], 3) for x in near}
    inter = [f"{x['a']} | {x['b']} {x['volume_mm3']:.2f} mm3" for x in res[1].get("interferences", [])
             if not (x["a"].startswith("Body") or x["b"].startswith("Body"))]
    ins = res[2]
    bodies = {b["name"]: b["bbox"] for b in ins["bodies"]}
    problems = [f["name"] for f in ins["timeline"] if f.get("error")] + [f"dof {s['name']}" for s in ins["sketches"] if s.get("dof")]
    lab = float(case.get("lab_w", "40 mm").split()[0]); liner = float(case.get("liner_m", "1 mm").split()[0]); edge = float(case.get("edge_gap", "1 mm").split()[0])
    sens = bodies["Ref Sensor"]
    axis_x = sens["max"][0] - 9.0          # arm tip less the 9 mm to the optical axis
    axis_in = round(axis_x + lab / 2, 3)
    yz = {n: [round(v, 3) for v in (bodies[n]["min"][1], bodies[n]["max"][1], bodies[n]["min"][2], bodies[n]["max"][2])] for n in FEED}
    row = {"case": label, "set": case, "axis_in_mm": axis_in, "axis_in_expected": round(4.8 - edge - liner, 3), "feed_path_yz": yz, "gaps": gaps,
           "interference": inter, "problems": problems, "base_x": [round(bodies["Base"]["min"][0], 3), round(bodies["Base"]["max"][0], 3)]}
    out.append(row)
    if before is None: before = row
    ok = (not inter and not problems and yz == before["feed_path_yz"] and abs(axis_in - row["axis_in_expected"]) < 1e-3 and axis_in >= 1
          and all(v > 0 for v in gaps.values())
          and abs(gaps.get("Feed Guide to Ref Web", -1) - float(case.get("guide_clear", "0.6").split()[0])) < 1e-3
          and abs(gaps.get("Peel Plate to Ref Web", -1) - 0.2) < 1e-3
          and abs(gaps.get("Ref Sensor to Ref Web", -1) - edge) < 1e-3)
    print(f"{'PASS' if ok else 'FAIL'}  {label}: axis {axis_in} mm inside the label edge (expected {row['axis_in_expected']}), feed path Y/Z unchanged={yz == before['feed_path_yz']}, interference {inter or 'none'}")
    print("      gaps", gaps)
    if not ok: failed.append(label)
(HERE / "parameter-test-results.json").write_text(json.dumps(out, indent=1))
sys.exit(1 if failed else 0)
