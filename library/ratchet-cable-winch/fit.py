"""Pawl check at every tooth count 12 to 24 and tooth height 3, 4 and 5 mm (39 settings). At each:
  held (rel 0): interference 0; pawl-to-spool clearance (expect contact on the locking face);
  wheel turned back 1 deg (unwinding): the locking face overlaps the pawl (it holds);
  released (rel 1): interference 0 and the pawl's clearance to a reference disc on the tip circle (expect > 0),
  so the wheel turns freely both ways; plus the worked self-engaging margin and spring lengths."""
import json, subprocess, sys, tempfile, os
from math import cos, sin, radians, pi
build = sys.argv[1]
def ch(n, v): return {"command": "parameters.change", "params": {"name": n, "expression": v}}
cmds, sets = [], []
disc = [{"command": "sketch.create", "params": {"plane": "YZ", "name": "Tip Disc", "offset": "x_w"}},
        {"command": "sketch.circle.center", "params": {"center": ["0 mm", "Hs"], "diameter": "2 * Rt"}},
        {"command": "sketch.finish", "params": {}},
        {"command": "solid.extrude", "params": {"sketch": "Tip Disc", "distance": "rt", "name": "Tip Disc", "body_name": "Tip Disc"}}]
for N in range(12, 25):
    for h in (3, 4, 5):
        sets.append((N, h))
        cmds += [ch("N", str(N)), ch("tooth_h", f"{h} mm"), ch("rel", "0"), ch("wheel_ang", "0 deg"),
                 {"command": "inspect.interference", "params": {"bodies": ["Pawl"], "against": ["Spool", "Frame"]}},
                 {"command": "inspect.clearance", "params": {"pairs": [["Pawl", "Spool"]], "clearance": 1}},
                 ch("wheel_ang", "-1 deg"), {"command": "inspect.interference", "params": {"bodies": ["Pawl"], "against": ["Spool"]}},
                 ch("wheel_ang", "0 deg"), ch("rel", "1"),
                 {"command": "inspect.interference", "params": {"bodies": ["Pawl"], "against": ["Spool", "Frame"]}},
                 {"command": "inspect.clearance", "params": {"pairs": [["Pawl", "Tip Disc"]], "clearance": 10}}]
with tempfile.TemporaryDirectory() as t:
    d = os.path.join(t, "d.json"); s = os.path.join(t, "s.json"); b2 = os.path.join(t, "b.json")
    cm = json.load(open(build))["commands"]; json.dump({"commands": [k for k in cm if k["command"] != "inspect.interference"] + disc}, open(b2, "w"))
    r = subprocess.run(["solidcraft", "run", b2, "--save", d], capture_output=True, text=True)
    if r.returncode: sys.exit(r.stderr)
    json.dump({"commands": cmds}, open(s, "w"))
    r = subprocess.run(["solidcraft", "run", s, "--in", d, "--results"], capture_output=True, text=True)
    if r.returncode: sys.exit(r.stderr)
res = json.loads(r.stdout); out = [x for i, x in enumerate(res) if cmds[i]["command"].startswith("inspect")]
def gap(cl): 
    pr = cl.get("near", []) + cl.get("overlaps", [])
    return round(min(p.get("distance_mm", 0) for p in pr), 4) if pr else ">limit"
ok = True
for i, (N, h) in enumerate(sets):
    hi, hc, bi, ri, rc = out[5 * i: 5 * i + 5]
    Rt, Hs, cp, pw = 25, 33, 0.3, 8; s = 2 * pi / N
    zp = Hs + Rt * cos(s) + cp + pw / 2
    margin = zp - (Hs + Rt)                       # pivot above the top of the locking face: contact force turns the pawl in
    back = [round(x.get("volume_mm3", 0), 3) for x in bi.get("interferences", [])]
    line = (f"N {N:2d} h {h}: held interference {hi['count']}, pawl-spool gap {gap(hc)}; back 1 deg overlap {back}; "
            f"released interference {ri['count']}, gap to tip circle {gap(rc)}; pivot {margin:.2f} mm above the face")
    good = hi["count"] == 0 and isinstance(gap(hc), float) and gap(hc) < 0.02 and back and back[0] > 0 and ri["count"] == 0 and isinstance(gap(rc), float) and gap(rc) > 0 and margin > 0
    ok &= bool(good); print(("ok  " if good else "BAD ") + line)
spring_e = 23.4; drop = 12 * sin(radians(20)) + 4 * cos(radians(20)) - 4
print(f"spring: {spring_e} mm held, {spring_e - drop:.2f} mm released (solid 10.57, free 25.4)")
print("ALL OK" if ok else "PROBLEMS")
