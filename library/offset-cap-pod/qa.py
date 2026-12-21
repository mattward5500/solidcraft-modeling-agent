"""Change test for offset-cap-pod (results in qa/results.json): rebuild at each cap_offset_y, slice the body between its two loft stations and
measure each flank (+X, -X, +Y, -Y) at every slice, the base and cap faces, the side seams' continuity and the
curvature combs on the flanks. Needs solidcraft on PATH.  python3 qa.py [build.json] [out.json]"""
import json, math, os, subprocess, sys, tempfile
here = os.path.dirname(os.path.abspath(__file__))
B = json.load(open(sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "build.json")))["commands"]
CASES = [  # (parameter, value); 'both' = cap_offset_y 8 mm with fullness 1
    ("cap_offset_y", "0 mm"), ("cap_offset_y", "4 mm"), ("cap_offset_y", "8 mm"), ("cap_offset_y", "10 mm"), ("fullness", "0"), ("fullness", "1"), ("both", "8 mm, 1")]
ZS = [round(0.5 + i, 2) for i in range(24)]          # 0.5 .. 23.5, all between the base and cap stations
T = 0.05
def cmd(c, **p): return {"command": c, "params": p}
def run(cmds, params=()):
    with tempfile.TemporaryDirectory() as t:
        p = os.path.join(t, "s.json"); json.dump({"commands": cmds}, open(p, "w"))
        a = ["solidcraft", "run", p, "--results", "--quiet"]
        for x in params: a += ["--param", x]
        d = subprocess.run(a, capture_output=True, text=True)
    if d.returncode: raise RuntimeError(d.stderr[-1500:])
    return [x.get("result", x) if isinstance(x, dict) else x for x in json.loads(d.stdout)]
def slices(zs, body="Pod"):
    k = []
    for i, z in enumerate(zs):
        n = f"Slice {i}"
        k.append(cmd("solid.box", corner=[-200, -200, z - T / 2], length=400, width=400, height=T, body_name=n, operation="new"))
        k.append(cmd("solid.combine", target=n, tools=[body], operation="intersect", keep_tools=True))
    return k
def ellipse_y(a, b, cy, y):  # half chord along x of an ellipse at height y (not used for flanks)
    return a * math.sqrt(max(0, 1 - ((y - cy) / b) ** 2))
res = []
for name, val in CASES:
    if name == "both": P = ["cap_offset_y=8 mm", "fullness=1"]
    else: P = [f"{name}={val}"]
    off = float(P[0].split("=")[1].split()[0]) if P[0].startswith("cap") else 4.0
    zs = [0.0 + T / 2] + ZS + [24 - T / 2]
    r = run(B + slices(zs) + [cmd("inspect.measure"), cmd("inspect.continuity", body="Pod", curvature_tolerance_per_mm=0.0005),
             cmd("inspect.curvature_comb", faces=[[0, 25.9, 3], [0, -25.9, 3], [39.9, 0, 3], [-39.9, 0, 3]], count=5, density=60),
             cmd("inspect.silhouette", view="left", rows=400)], P)
    meas, cont, comb = r[-4], r[-3], r[-2]
    bod = {b["name"]: b for b in meas["bodies"]}
    sl = [bod[f"Slice {i}"]["bbox"] for i in range(len(zs))]
    fl = {"+X": [s["max"][0] for s in sl], "-X": [-s["min"][0] for s in sl], "+Y": [s["max"][1] for s in sl], "-Y": [-s["min"][1] for s in sl]}
    flank = {}
    for k, v in fl.items():
        d1 = [v[i + 1] - v[i] for i in range(len(v) - 1)]          # change per step up (negative = leans in)
        u = v[1:-1]                                                 # the evenly spaced slices, 1 mm apart
        d2 = [u[i + 2] - 2 * u[i + 1] + u[i] for i in range(len(u) - 2)]   # convex flank: d2 <= 0
        flank[k] = {"base": round(v[0], 3), "cap": round(v[-1], 3), "max_outward_step_mm": round(max(d1), 4),
                    "max_d2_mm": round(max(d2), 4), "min_d2_mm": round(min(d2), 4), "profile": [round(x, 2) for x in v]}
    seams = []
    for b in cont["bodies"]:
        for e in b["edges"]:
            z = e["gap_mm"]["at"][2]
            kind = "base edge" if abs(z) < 1e-6 else "cap edge" if abs(z - 24) < 1e-6 else "side seam"
            seams.append({"edge": e["edge"], "kind": kind, "order": e.get("order"), "verdict": e.get("verdict"),
                          "angle_deg": round(e["normal_angle_deg"]["value"], 4), "k_jump": round(e["curvature_jump_per_mm"]["value"], 5)})
    flips, kmax = 0, 0.0
    for c in comb["combs"]:
        sgn = []
        for foot, tip in c["teeth"]:
            out = (foot[0], foot[1] - off * foot[2] / 24, 0)       # roughly outward, horizontal
            d = sum((tip[i] - foot[i]) * out[i] for i in range(3))
            sgn.append(d)
        kmax = max(kmax, c.get("max_curvature", 0))
        sc = comb.get("scale") or 1
        s = [x for x in sgn if abs(x) / sc > 1e-4]                  # ignore teeth under 0.0001 /mm (a straight line)
        flips += sum(1 for i in range(len(s) - 1) if (s[i] > 0) != (s[i + 1] > 0))
    row = {"case": P, "volume": round(bod["Pod"]["volume_mm3"], 3), "bbox": bod["Pod"]["bbox"],
           "base_slice": sl[0], "cap_slice": sl[-1], "flanks": flank, "seams": seams,
           "comb": {"combs": len(comb["combs"]), "sign_flips": flips, "max_curvature_per_mm": round(kmax, 5)}}
    res.append(row)
    print(json.dumps({k: v for k, v in row.items() if k != "flanks"}))
    for k, v in flank.items(): print("  ", k, {x: y for x, y in v.items() if x != "profile"})
    sys.stdout.flush()
if len(sys.argv) > 2: json.dump(res, open(sys.argv[2], "w"), indent=1)
