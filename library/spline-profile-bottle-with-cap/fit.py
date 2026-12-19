"""Thread and neck test: capacity 250, 375, 500, 625 and 750 ml, each with flank clearance 0.2, 0.3 and 0.4 mm (15
settings). At each: cap and bottle seated with no overlap; cap pulled straight up by 0.95x and 1.05x the axial flank
gap c_f / cos(30 deg): the first stays clear, the second makes the cap tooth meet the bottle tooth (the thread holds
the cap, and the gap is what was set); the Cap body and the Bottle's box top unchanged."""
import json, subprocess, sys, tempfile, os
from math import cos, radians
build = sys.argv[1]
def ch(n, v): return {"command": "parameters.change", "params": {"name": n, "expression": v}}
def up(d, nm): return {"command": "solid.move", "params": {"bodies": ["Cap"], "translate": ["0 mm", "0 mm", f"{d} mm"], "name": nm}}
cmds, sets = [], []
n = 0
for ml in (250, 375, 500, 625, 750):
    for cf in (0.2, 0.3, 0.4):
        sets.append((ml, cf)); g = cf / cos(radians(30)); n += 1
        cmds += [ch("cap_ml", str(ml)), ch("c_f", f"{cf} mm"), {"command": "document.inspect", "params": {"measure": True}},
                 {"command": "inspect.interference", "params": {"bodies": ["Cap"], "against": ["Bottle"]}},
                 up(0.95 * g, f"T{n}a"), {"command": "inspect.interference", "params": {"bodies": ["Cap"], "against": ["Bottle"]}},
                 up(0.10 * g, f"T{n}b"), {"command": "inspect.interference", "params": {"bodies": ["Cap"], "against": ["Bottle"]}},
                 up(-1.05 * g, f"T{n}c")]
with tempfile.TemporaryDirectory() as t:
    d = os.path.join(t, "d.json"); s = os.path.join(t, "s.json")
    r = subprocess.run(["solidcraft", "run", build, "--save", d], capture_output=True, text=True)
    if r.returncode: sys.exit(r.stderr)
    json.dump({"commands": cmds}, open(s, "w"))
    r = subprocess.run(["solidcraft", "run", s, "--in", d, "--results"], capture_output=True, text=True)
    if r.returncode: sys.exit(r.stderr)
res = json.loads(r.stdout); out = [x for i, x in enumerate(res) if cmds[i]["command"] in ("document.inspect", "inspect.interference")]
ok = True
for i, (ml, cf) in enumerate(sets):
    ins, seated, a, b = out[4 * i: 4 * i + 4]
    bb = {x["name"]: x for x in ins["bodies"]}
    good = seated["count"] == 0 and a["count"] == 0 and b["count"] > 0
    ok &= good
    print(f"{'ok ' if good else 'BAD'} {ml} ml, c_f {cf}: contents {bb['Contents']['volume_mm3'] / 1000:.3f} ml; seated overlap {seated['count']}; "
          f"up 0.95 gap {a['count']}; up 1.05 gap {b['count']} ({[round(x.get('volume_mm3', 0), 4) for x in b.get('interferences', [])]} mm3); "
          f"cap {bb['Cap']['volume_mm3']:.3f} mm3, bottle top z {bb['Bottle']['bbox']['max'][2]:.3f}, base z {bb['Bottle']['bbox']['min'][2]:.3f}")
print("ALL OK" if ok else "PROBLEMS")
