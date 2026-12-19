#!/usr/bin/env python3
"""Assembly-path test for quick-change-pcb-test-fixture: each part comes off along its removal path without touching anything.

From the assembled model, in 10 mm steps with inspect.interference at every step:
  - Clamp and its four screws: straight up 60 mm.
  - Probe plate and its four probes (clamp already off): straight up 60 mm, off the two pegs.
  - Nest and board (clamp and plate already off): straight up 60 mm, out of the base pocket.
  - Nest swap: the nest of board B (30 x 20 x 1.0 mm) goes in with the same move reversed: lowered from 60 mm above onto the base, with
    the board already in it, and the plate for board B lowered onto the pegs after it.
Writes assembly-path-results.json and exits 1 if any step interferes.

  python3 assembly_path_test.py        (needs solidcraft on PATH)
"""
import json, subprocess, sys, tempfile
from pathlib import Path
HERE = Path(__file__).resolve().parent
CLAMP = ["Clamp", "Body1", "Body1 (Clamp Screws:2)", "Body1 (Clamp Screws:3)", "Body1 (Clamp Screws:4)"]
PLATE = ["Probe Plate", "Ref Probe A", "Ref Probe B", "Ref Probe C", "Ref Probe D"]
NEST = ["Nest", "Ref Board", "Ref Pad A", "Ref Pad B", "Ref Pad C", "Ref Pad D"]
B = {"board_l": "30 mm", "board_w": "20 mm", "pcb_t": "1 mm", "pad_a_x": "-10 mm", "pad_a_y": "6 mm", "pad_b_x": "10 mm", "pad_b_y": "6 mm",
     "pad_c_x": "-10 mm", "pad_c_y": "-6 mm", "pad_d_x": "6 mm", "pad_d_y": "-8 mm"}
UP = lambda n: [0, 0, 10 * n]
PATHS = [("Clamp and screws up", {}, [], CLAMP, [0, 0, 10], 6),
         ("Probe plate and probes up, off the pegs (clamp off)", {}, [(CLAMP, UP(10))], PLATE, [0, 0, 10], 6),
         ("Nest and board up, out of the base pocket (clamp and plate off)", {}, [(CLAMP, UP(10)), (PLATE, UP(10))], NEST, [0, 0, 10], 6),
         ("Board B nest down into the base pocket (clamp and plate off), nest 60 mm up", B, [(CLAMP, UP(10)), (PLATE, UP(10)), (NEST, UP(6))], NEST, [0, 0, -10], 6),
         ("Board B plate down onto the pegs (clamp off), plate 60 mm up", B, [(CLAMP, UP(10)), (PLATE, UP(6))], PLATE, [0, 0, -10], 6)]
build = [c for c in json.loads((HERE / "build.json").read_text())["commands"] if c["command"] != "inspect.interference"]
out, failed = [], False
for label, case, setup, bodies, step, n in PATHS:
    cmds = [{"command": "parameters.change", "params": {"name": k, "expression": v}} for k, v in case.items()]
    cmds += [{"command": "solid.move", "params": {"bodies": b, "translate": t, "name": "setup"}} for b, t in setup]
    ns = len(cmds)
    for _ in range(n):
        cmds += [{"command": "solid.move", "params": {"bodies": bodies, "translate": step, "name": "step"}},
                 {"command": "inspect.interference", "params": {}}]
    with tempfile.TemporaryDirectory() as tmp:
        f = Path(tmp) / "s.json"; f.write_text(json.dumps({"commands": build + cmds}))
        done = subprocess.run(["solidcraft", "run", str(f), "--results"], capture_output=True, text=True)
    if done.returncode: sys.exit(done.stderr[-2000:])
    res = json.loads(done.stdout)[len(build) + ns:]
    hits = [f"step {i+1}: {x['a']} | {x['b']} {x['volume_mm3']:.2f} mm3" for i in range(n) for x in res[2*i + 1].get("interferences", [])]
    out.append({"path": label, "steps": n, "step_mm": step, "interference": hits})
    print(("PASS" if not hits else "FAIL"), label, hits or "no interference at any step", flush=True)
    failed |= bool(hits)
(HERE / "assembly-path-results.json").write_text(json.dumps(out, indent=1))
sys.exit(1 if failed else 0)
