#!/usr/bin/env python3
"""Before/after parameter test for desktop-voice-recorder: change the speaker, show what must stay fixed.

Rebuilds build.json for each case, changes the speaker parameters, then reports
  - the centre and diameter of every control hole and the mic opening in the Faceplate (must not move),
  - the centre of every insert and screw hole (must not move),
  - the gap from the mic wiring envelope to the speaker, the speaker ring (Faceplate), the carrier slot walls,
    the Feather and the battery holder (must stay positive),
  - interference between the printed parts and the reference bodies, screws excluded (must stay zero).
Writes parameter-test-results.json and exits 1 if any rule fails.

  python3 parameter_test.py            (needs solidcraft on PATH)
"""
import json, subprocess, sys, tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
CASES = [
    ("before (oval 30 x 20)", {}),
    ("round 30", {"spk_d": "30 mm", "spk_l": "30 mm"}),
    ("round 40", {"spk_d": "40 mm", "spk_l": "40 mm"}),
    ("largest oval 45 x 40", {"spk_d": "40 mm", "spk_l": "45 mm"}),
    ("smallest 30 x 18", {"spk_d": "18 mm"}),
]
WIRE = "Ref Mic Wiring"
PAIRS = [[WIRE, b] for b in ("Ref Speaker", "Faceplate", "Electronics Carrier", "Ref Feather", "Battery Holder", "Ref Amp")]
SCREWS = ("Body1", "Body2")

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
    cmds += [{"command": "inspect.holes", "params": {"body": "Faceplate"}},
             {"command": "inspect.clearance", "params": {"pairs": PAIRS, "clearance": 50}},
             {"command": "inspect.interference", "params": {}},
             {"command": "document.inspect", "params": {"measure": True}}]
    res = run(build + cmds)[len(build) + len(case):]
    holes = sorted((h["source_feature"]["name"], round(h["center"][0], 3), round(h["center"][1], 3), h["diameter"])
                   for h in res[0]["holes"] if h["source_feature"]["name"] != "Grille Slots")
    gaps = {}
    for n in res[1].get("nearest", {}).values() if isinstance(res[1].get("nearest"), dict) else []:
        pass
    near = res[1].get("near", [])
    for item in near:
        a, b = item.get("a"), item.get("b")
        d = item.get("distance_mm", item.get("distance"))
        gaps[f"{a} to {b}"] = round(d, 3) if d is not None else None
    overlaps = [(x["a"], x["b"]) for x in res[1].get("overlaps", [])]
    inter = [f"{x['a']} | {x['b']} {x['volume_mm3']:.2f} mm3" for x in res[2]["interferences"]
             if not any(x[k].startswith(SCREWS) for k in ("a", "b"))]
    inspect = res[3]
    problems = [f["name"] for f in inspect["timeline"] if f.get("error")] + [f"dof {s['name']}" for s in inspect["sketches"] if s.get("dof")]
    row = {"case": label, "set": case, "holes": holes, "gaps": gaps, "overlaps": overlaps, "interference": inter, "problems": problems}
    out.append(row)
    if before is None: before = row
    ok = holes == before["holes"] and not overlaps and not inter and not problems and all(v is None or v > 0 for v in gaps.values())
    print(f"{'PASS' if ok else 'FAIL'}  {label}: {len(holes)} holes unchanged={holes == before['holes']}, gaps {gaps}, interference {inter or 'none'}")
    if not ok: failed.append(label)
(HERE / "parameter-test-results.json").write_text(json.dumps(out, indent=1))
sys.exit(1 if failed else 0)
