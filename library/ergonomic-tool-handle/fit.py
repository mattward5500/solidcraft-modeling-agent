"""Length test: grip_l 90 to 130 mm in 10 mm steps, each with the section round (flat_k 1) and flattest (0.75).
At each: interference across all bodies; the ferrule, bit and magnet's clearance to the handle; the handle's front
(min X) and the ferrule's box, which must not move."""
import json, subprocess, sys, tempfile, os
build = sys.argv[1]
def ch(n, v): return {"command": "parameters.change", "params": {"name": n, "expression": v}}
cmds, sets = [], []
for L in (90, 100, 110, 120, 130):
    for k in ("1", "0.75"):
        sets.append((L, k))
        cmds += [ch("grip_l", f"{L} mm"), ch("flat_k", k), {"command": "document.inspect", "params": {"measure": True}},
                 {"command": "inspect.interference", "params": {}},
                 {"command": "inspect.clearance", "params": {"pairs": [["Ferrule", "Handle"], ["Bit", "Handle"], ["Magnet", "Handle"]], "clearance": 2}}]
with tempfile.TemporaryDirectory() as t:
    d = os.path.join(t, "d.json"); s = os.path.join(t, "s.json")
    r = subprocess.run(["solidcraft", "run", build, "--save", d], capture_output=True, text=True)
    if r.returncode: sys.exit(r.stderr)
    json.dump({"commands": cmds}, open(s, "w"))
    r = subprocess.run(["solidcraft", "run", s, "--in", d, "--results"], capture_output=True, text=True)
    if r.returncode: sys.exit(r.stderr)
res = json.loads(r.stdout); out = [x for i, x in enumerate(res) if cmds[i]["command"] in ("document.inspect", "inspect.interference", "inspect.clearance")]
for i, (L, k) in enumerate(sets):
    ins, itf, cl = out[3 * i: 3 * i + 3]
    b = {x["name"]: x for x in ins["bodies"]}
    gaps = {tuple(sorted((p["a"], p["b"]))): round(p.get("distance_mm", 0), 4) for p in cl.get("near", []) + cl.get("overlaps", [])}
    h, f = b["Handle"]["bbox"], b["Ferrule"]["bbox"]
    print(f"grip_l {L} flat_k {k}: interference {itf['count']}; gaps {gaps}; handle x {h['min'][0]:.3f} to {h['max'][0]:.3f}; "
          f"ferrule x {f['min'][0]:.3f} to {f['max'][0]:.3f}, vol {b['Ferrule']['volume_mm3']:.3f}; handle vol {b['Handle']['volume_mm3']:.3f}")
