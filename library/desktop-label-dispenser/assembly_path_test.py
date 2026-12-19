#!/usr/bin/env python3
"""Assembly-path test for desktop-label-dispenser: each part comes off along its removal path without touching anything.

From the assembled model, moves one part (or the roll cradle with its roll and cap) in 20 mm steps along its path
and runs inspect.interference at every step. Screws are left out of the check (they do not follow a move).
  - Roll cradle, cap and roll: straight up 120 mm out of the cheek slots.
  - Flange cap: +X 40 mm, off the spindle's end, with the cradle outside the base (the cap is too big for the cheek slot, so it goes on before the cradle is lowered).
  - Sensor clamp, feed guide: straight up 60 mm. Peel plate: straight up 60 mm.
Writes assembly-path-results.json and exits 1 if any step interferes.

  python3 assembly_path_test.py        (needs solidcraft on PATH)
"""
import json, subprocess, sys, tempfile
from pathlib import Path
HERE = Path(__file__).resolve().parent
PATHS = [("Roll cradle, cap and roll up", [], ["Roll Cradle", "Flange Cap", "Ref Label Roll"], [0, 0, 20], 6),
         ("Flange cap off +X (cradle outside the base: base moved down 200 mm first)", [("Base", [0, 0, -200])], ["Flange Cap"], [20, 0, 0], 2),
         ("Sensor clamp up", [], ["Sensor Clamp"], [0, 0, 20], 3),
         ("Feed guide up", [], ["Feed Guide"], [0, 0, 20], 3),
         ("Peel plate up", [], ["Peel Plate"], [0, 0, 20], 3)]
build = [c for c in json.loads((HERE / "build.json").read_text())["commands"] if c["command"] != "inspect.interference"]
out, failed = [], False
for label, setup, bodies, step, n in PATHS:
    cmds = [{"command": "solid.move", "params": {"bodies": [b], "translate": t, "name": "setup"}} for b, t in setup]
    ns = len(cmds)
    for _ in range(n):
        cmds += [{"command": "solid.move", "params": {"bodies": bodies, "translate": step, "name": "step"}},
                 {"command": "inspect.interference", "params": {}}]
    with tempfile.TemporaryDirectory() as tmp:
        f = Path(tmp) / "s.json"; f.write_text(json.dumps({"commands": build + cmds}))
        done = subprocess.run(["solidcraft", "run", str(f), "--results"], capture_output=True, text=True)
    if done.returncode: sys.exit(done.stderr[-2000:])
    res = json.loads(done.stdout)[len(build) + ns:]
    hits = []
    for i in range(n):
        for x in res[2*i + 1].get("interferences", []):
            if not (x["a"].startswith("Body") or x["b"].startswith("Body")):
                hits.append(f"step {i+1}: {x['a']} | {x['b']} {x['volume_mm3']:.2f} mm3")
    out.append({"path": label, "steps": n, "step_mm": step, "interference": hits})
    print(("PASS" if not hits else "FAIL"), label, hits or "no interference at any step", flush=True)
    failed |= bool(hits)
(HERE / "assembly-path-results.json").write_text(json.dumps(out, indent=1))
sys.exit(1 if failed else 0)
