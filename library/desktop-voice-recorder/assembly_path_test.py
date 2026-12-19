#!/usr/bin/env python3
"""Assembly-path test for desktop-voice-recorder: each part is moved along its removal path and the design checked for interference.

Rebuilds build.json for each case, applies solid.move steps, runs inspect.interference. A case passes when the
number of interferences equals the expected one ("free" cases 0, "control" cases at least 1). Writes
assembly-path-results.json and exits 1 on any failure.

  python3 assembly_path_test.py        (needs solidcraft on PATH)
"""
import json, subprocess, sys, tempfile
from pathlib import Path
HERE = Path(__file__).resolve().parent
CARRIER = ["Electronics Carrier", "Ref Feather", "Ref Amp", "Ref Mic Wiring"]
HOLDER = ["Battery Holder", "Ref Battery"]
SCREWS = ("Body1", "Body2")   # the screws are components that solid.move does not carry: they are taken out first, so pairs with them are ignored
CASES = [
    ("Holder up 1 mm (screws out, cell with it)", [(HOLDER, 1)], "free"),
    ("Holder up 40 mm", [(HOLDER, 40)], "free"),
    ("Holder up 40 mm, carrier up 1 mm (posts and boards clear)", [(HOLDER, 40), (CARRIER, 1)], "free"),
    ("Holder up 40 mm, carrier up 40 mm", [(HOLDER, 40), (CARRIER, 40)], "free"),
    ("Holder and carrier up 40 mm, speaker and mic up 20 mm", [(HOLDER, 40), (CARRIER, 40), (["Ref Speaker", "Ref Mic"], 20)], "free"),
    ("Control: speaker up 1 mm with the carrier still on (clamp ring holds it)", [(["Ref Speaker"], 1)], "blocked"),
    ("Control: carrier and boards up 1 mm with the holder still on (hold-down posts hold the boards)", [(CARRIER, 1)], "blocked"),
]
build = [c for c in json.loads((HERE / "build.json").read_text())["commands"] if c["command"] != "inspect.interference"]
out, failed = [], []
for label, moves, kind in CASES:
    cmds = [{"command": "solid.move", "params": {"bodies": b, "translate": [0, 0, z], "name": f"Move {i}"}} for i, (b, z) in enumerate(moves)]
    cmds.append({"command": "inspect.interference", "params": {}})
    with tempfile.TemporaryDirectory() as t:
        f = Path(t) / "s.json"; f.write_text(json.dumps({"commands": build + cmds}))
        done = subprocess.run(["solidcraft", "run", str(f), "--results"], capture_output=True, text=True)
    if done.returncode: sys.exit(done.stderr[-1500:])
    hits = [f"{x['a']} | {x['b']} {x['volume_mm3']:.2f} mm3" for x in json.loads(done.stdout)[-1]["interferences"]
            if not any(x[k].startswith(SCREWS) for k in ("a", "b"))]
    ok = (not hits) if kind == "free" else bool(hits)
    out.append({"case": label, "expected": kind, "interferences": hits, "pass": ok})
    print(("PASS " if ok else "FAIL ") + f"{label}: {len(hits)} interference(s) {hits[:3]}")
    if not ok: failed.append(label)
(HERE / "assembly-path-results.json").write_text(json.dumps(out, indent=1))
sys.exit(1 if failed else 0)
