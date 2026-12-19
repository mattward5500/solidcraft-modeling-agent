"""Pose sweep: shaft angle 0 to 330 deg in 30 deg steps at lift 4, 8 and 10 mm (36 poses). At each pose: interference
across every body, the follower-to-cam clearance (expect contact, 0 mm), and analytic contact offset and spring length."""
import json, subprocess, sys, tempfile, os
from math import cos, sin, radians, acos, sqrt
build = sys.argv[1]
cmds, poses = [], []
for lift in (4, 8, 10):
    for ang in range(0, 360, 30):
        poses.append((lift, ang))
        cmds += [{"command": "parameters.change", "params": {"name": "lift", "expression": f"{lift} mm"}},
                 {"command": "parameters.change", "params": {"name": "ang", "expression": f"{ang} deg"}},
                 {"command": "inspect.interference", "params": {}},
                 {"command": "inspect.clearance", "params": {"pairs": [["Follower A", "Cam A"], ["Follower B", "Cam B"]], "clearance": 1}}]
with tempfile.TemporaryDirectory() as t:
    d = os.path.join(t, "d.json"); s = os.path.join(t, "s.json")
    r = subprocess.run(["solidcraft", "run", build, "--save", d], capture_output=True, text=True)
    if r.returncode: sys.exit(r.stderr)
    json.dump({"commands": cmds}, open(s, "w"))
    r = subprocess.run(["solidcraft", "run", s, "--in", d, "--results"], capture_output=True, text=True)
    if r.returncode: sys.exit(r.stderr)
res = json.loads(r.stdout)
out = [x for i, x in enumerate(res) if cmds[i]["command"].startswith("inspect")]
if os.environ.get("DUMP"): print(json.dumps(out[1])[:3000])
worst = {}
for i, (lift, ang) in enumerate(poses):
    itf, clr = out[2 * i], out[2 * i + 1]
    Rb, rn = 12, 5; d = Rb + lift - rn; a = radians(ang)
    hA = Rb + lift / 2 - lift / 2 * cos(a); hB = max(Rb, rn + d * cos(a))
    yA = abs(lift / 2 * sin(a)); yB = abs(d * sin(a)) if rn + d * cos(a) >= Rb else 0.0
    sA = 23.4 - (hA - Rb); sB = 23.4 - (hB - Rb)
    near = {tuple(sorted((p["a"], p["b"]))): p for p in clr.get("near", []) + clr.get("overlaps", [])}
    gaps = [round(p.get("distance_mm", p.get("distance", -1)), 4) for p in near.values()]
    print(f"lift {lift:2d} ang {ang:3d}: interference {itf['count']}, follower-cam gaps {gaps}, hA {hA:6.3f} hB {hB:6.3f}, "
          f"contact y A {yA:5.2f} B {yB:5.2f} (face 17), springs {sA:5.2f} {sB:5.2f} (solid 10.57, free 25.4)")
