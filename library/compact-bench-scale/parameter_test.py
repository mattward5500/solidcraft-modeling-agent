#!/usr/bin/env python3
"""Before/after parameter test for compact-bench-scale: resize the platform, show the mounting pattern holds.

Rebuilds build.json for each case, changes the parameters, then checks
  - the mounting pattern: the load cell, the fixed-end and platform screws, the electronics tray, the NAU7802
    board and the four stop posts' footprint keep exactly the same X/Y/Z extents as the first case,
  - the platform and its M4 screw holes: no interference between the platform and its two screws (the holes
    have 0.25 mm per side, so a moved hole would intersect),
  - no rub: the gap from the platform's edge to the shell wall is rim_gap on all four sides (from bounding boxes),
  - the force path: the closest distance from the platform to the base is min(stop_gap, rim_gap) and positive
    (so the platform touches only the load cell and its screws), the platform to the load cell is 0 (the seat),
    and the load cell to the base is 0 only at the pedestal (seat),
  - the platform clears the tray and the board's keep-out by the derived gap_tray (positive),
  - interference between all bodies: none.
Writes parameter-test-results.json and exits 1 if any rule fails.

  python3 parameter_test.py            (needs solidcraft on PATH)
"""
import json, subprocess, sys, tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
CASES = [
    ("before (100 x 100 platform)", {}),
    ("90 x 90", {"plat_w": "90 mm", "plat_d": "90 mm"}),
    ("140 x 140", {"plat_w": "140 mm", "plat_d": "140 mm"}),
    ("140 x 90", {"plat_w": "140 mm", "plat_d": "90 mm"}),
    ("90 x 140", {"plat_w": "90 mm", "plat_d": "140 mm"}),
    ("140 x 140, 8 mm plate, rim gap 1, stop gap 1.5", {"plat_w": "140 mm", "plat_d": "140 mm", "plat_t": "8 mm", "rim_gap": "1 mm", "stop_gap": "1.5 mm"}),
    ("90 x 90, 4 mm plate, rim gap 4, stop gap 0.4", {"plat_w": "90 mm", "plat_d": "90 mm", "plat_t": "4 mm", "rim_gap": "4 mm", "stop_gap": "0.4 mm"}),
]
FIXED = ["Ref Load Cell", "Electronics Tray", "Ref NAU7802 Board", "Ref NAU7802 Keepout", "Body1", "Body1 (Fixed End Screws:2)", "Body2", "Body2 (Platform Screws:2)", "Body3", "Body4"]
PAIRS = [["Base", "Platform"], ["Platform", "Ref Load Cell"], ["Base", "Ref Load Cell"], ["Electronics Tray", "Platform"],
         ["Platform", "Ref NAU7802 Keepout"], ["Body2", "Platform"], ["Body2 (Platform Screws:2)", "Platform"]]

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
    cmds += [{"command": "inspect.clearance", "params": {"pairs": [sorted(p) for p in PAIRS], "clearance": 300}},
             {"command": "inspect.interference", "params": {}},
             {"command": "document.inspect", "params": {"measure": True}}]
    res = run(build + cmds)[len(build) + len(case):]
    gaps = {" | ".join(sorted((x["a"], x["b"]))): round(x["distance_mm"], 3) for x in res[0].get("near", [])}
    inter = [f"{x['a']} | {x['b']} {x['volume_mm3']:.2f} mm3" for x in res[1].get("interferences", [])]
    ins = res[2]
    bodies = {b["name"]: b["bbox"] for b in ins["bodies"]}
    problems = [f["name"] for f in ins["timeline"] if f.get("error")] + [f"dof {s['name']}" for s in ins["sketches"] if s.get("dof")]
    num = lambda k, d: float(case.get(k, d).split()[0])
    pw, pd, rim, stop = num("plat_w", "100 mm"), num("plat_d", "100 mm"), num("rim_gap", "2 mm"), num("stop_gap", "0.8 mm")
    base, plat = bodies["Base"], bodies["Platform"]
    rims = [round(base["max"][0] - plat["max"][0] - 2.4, 3), round(plat["min"][0] - base["min"][0] - 2.4, 3),
            round(base["max"][1] - plat["max"][1] - 2.4, 3), round(plat["min"][1] - base["min"][1] - 2.4, 3)]
    fixed = {n: [round(v, 3) for v in bodies[n]["min"] + bodies[n]["max"]] for n in FIXED}
    row = {"case": label, "set": case, "platform_xy": [pw, pd], "rim_gaps_mm": rims, "fixed_extents": fixed, "gaps": gaps,
           "interference": inter, "problems": problems}
    out.append(row)
    if before is None: before = row
    gb = gaps.get("Base | Platform", -1)
    ok = (not inter and not problems and fixed == before["fixed_extents"]
          and all(abs(r - rim) < 1e-3 for r in rims)
          and abs(gb - min(stop, rim)) < 1e-3
          and gaps.get("Platform | Ref Load Cell", -1) == 0 and gaps.get("Base | Ref Load Cell", -1) == 0
          and gaps.get("Electronics Tray | Platform", 0) > 0 and gaps.get("Platform | Ref NAU7802 Keepout", 0) > 0)
    print(f"{'PASS' if ok else 'FAIL'}  {label}: rim gaps {rims} (expected {rim}), base-platform {gb} (expected {min(stop, rim)}), mounting pattern unchanged={fixed == before['fixed_extents']}, interference {inter or 'none'}")
    print("      gaps", gaps)
    if not ok: failed.append(label)
(HERE / "parameter-test-results.json").write_text(json.dumps(out, indent=1))
sys.exit(1 if failed else 0)
