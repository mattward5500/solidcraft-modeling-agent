"""Change test for saddle-rest (results in qa/results.json): rebuilds build.json at each case (saddle_depth 4 -> 7, both ends of every range) and measures
what must hold and what must move: thin slabs across the length at the three stations and BETWEEN them (crown height, base,
width, area, against hand.py), the shoulder lines and the arch iso curves from curvature combs (heights along the length and
curvature sign changes), the front silhouette's top line (interior peaks and dips), the seams' continuity and the volume.
Needs solidcraft on PATH.  python3 qa.py [out.json]"""
import json, math, os, subprocess, sys, tempfile
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
import hand
B = json.load(open(os.path.join(here, "build.json")))["commands"]
D = {"len": 100.0, "wid": 44.0, "end_h": 22.0, "arch_rise": 8.0, "saddle_depth": 4.0}
CASES = [("defaults", {}), ("saddle_depth 7 (change test)", {"saddle_depth": 7}), ("saddle_depth 2", {"saddle_depth": 2}),
         ("saddle_depth 8", {"saddle_depth": 8}), ("len 80", {"len": 80}), ("len 120", {"len": 120}), ("wid 36", {"wid": 36}),
         ("wid 56", {"wid": 56}), ("end_h 18", {"end_h": 18}), ("end_h 28", {"end_h": 28}), ("arch_rise 4", {"arch_rise": 4}),
         ("arch_rise 12", {"arch_rise": 12})]
FR = (-0.5, -0.4, -0.3, -0.2, -0.1, 0, 0.125, 0.25, 0.375, 0.5)   # slab places as shares of len; 0 and the ends are stations
def cmd(c, **p): return {"command": c, "params": p}
def run(cmds, params):
    with tempfile.TemporaryDirectory() as t:
        p = os.path.join(t, "s.json"); json.dump({"commands": cmds}, open(p, "w"))
        a = ["solidcraft", "run", p, "--results", "--quiet"]
        for k, v in params.items(): a += ["--param", f"{k}={v} mm"]
        d = subprocess.run(a, capture_output=True, text=True)
    if d.returncode: raise RuntimeError(d.stderr[-2000:])
    r = json.loads(d.stdout); return r["results"] if isinstance(r, dict) else r
def envelope(res):
    mask, box, mm = res["mask"], res["box_mm"], res["mm_per_px"]
    width = max((r[-1][1] for r in mask if r), default=0); out = []
    for col in range(width):
        hit = [i for i, r in enumerate(mask) if any(a <= col < b for a, b in r)]
        if hit: out.append((box[0][0] + (col + 0.5) * mm, box[1][1] - (min(hit) + 0.5) * mm))
    return out
def turns(env, prom=0.15):
    """interior local maxima and minima of the top line with a prominence of at least prom mm (plateau centres)"""
    v = [y for _, y in env]; out = {"peaks": [], "dips": []}
    for sign, key in ((1, "peaks"), (-1, "dips")):
        w = [sign * y for y in v]; i = 1
        while i < len(w) - 1:
            j = i
            while j + 1 < len(w) and w[j+1] == w[i]: j += 1
            if w[i] > w[i-1] and j + 1 < len(w) and w[i] > w[j+1]:
                l = next((k for k in range(i-1, -1, -1) if w[k] > w[i]), None); r = next((k for k in range(j+1, len(w)) if w[k] > w[i]), None)
                lo = max(min(w[(l or 0):i]), min(w[j+1:(r if r is not None else len(w))]))
                if w[i] - lo >= prom: out[key].append([round((env[i][0] + env[j][0]) / 2, 2), round(v[i], 2)])
            i = j + 1
    return out
def flips(comb):
    """curvature sign changes along one comb: each curve here lies in a plane (x, y or z constant), so the side of the
    direction of travel each tooth points to is a 2D cross product in that plane; zero-length teeth are skipped"""
    t = comb["teeth"]; feet = [f for f, _ in t]
    drop = min(range(3), key=lambda j: max(f[j] for f in feet) - min(f[j] for f in feet)); a, b = [j for j in range(3) if j != drop]
    s = []
    for i in range(1, len(t) - 1):
        f0, f1, (f, p) = t[i-1][0], t[i+1][0], t[i]
        tx, ty = f1[a] - f0[a], f1[b] - f0[b]; nx, ny = p[a] - f[a], p[b] - f[b]
        if math.hypot(tx, ty) > 1e-9 and math.hypot(nx, ny) > 1e-6: s.append(1 if tx * ny - ty * nx > 0 else -1)
    return sum(1 for u, v in zip(s, s[1:]) if u != v)
res = []
for name, ch in CASES:
    P = dict(D, **ch); L, W, E, R, d = P["len"], P["wid"], P["end_h"], P["arch_rise"], P["saddle_depth"]
    xs = [round(f * L - (0.05 if f == 0.5 else -0.05 if f == -0.5 else 0), 3) for f in FR]   # end slabs sit just inside the end faces
    h = hand.values(L, W, E, R, d, xs)
    sh_w = E - R - d
    k = []
    for j, x in enumerate(xs):
        k += [cmd("solid.box", corner=[x - 0.05, -500, -500], length=0.1, width=1000, height=1000, body_name=f"Slab {j}", name=f"Slab {j}"),
              cmd("solid.combine", target=f"Slab {j}", tools=["Saddle"], operation="intersect", keep_tools=True, name=f"Slab {j} Cut")]
    r = run(B + [cmd("document.inspect", measure=True),
                 cmd("inspect.curvature_comb", edges=[[0, W / 2, sh_w], [0, -W / 2, sh_w]], density=200),
                 cmd("inspect.curvature_comb", faces=[[0, 0, E - d]], count=5, density=120),
                 cmd("inspect.continuity", body="Saddle"), cmd("inspect.silhouette", view="front", rows=800),
                 cmd("inspect.minimum_radius")] + k + [cmd("document.inspect", measure=True)], ch)
    n = len(B); ins, sc, fc, ct, sil, mr, ins2 = r[n], r[n+1], r[n+2], r[n+3], r[n+4], r[n+5], r[-1]
    body = next(b for b in ins["bodies"] if b["name"] == "Saddle")
    sl = {b["name"]: b for b in ins2["bodies"] if b["name"].startswith("Slab")}
    secs = []
    for j, x in enumerate(xs):
        b = sl[f"Slab {j}"]
        secs.append({"x": x, "crown": round(b["bbox"]["max"][2], 3), "crown_hand": h["crown"][x], "base": round(b["bbox"]["min"][2], 4),
                     "y": [round(b["bbox"]["min"][1], 3), round(b["bbox"]["max"][1], 3)], "area": round(b["volume_mm3"] / 0.1, 2), "area_hand": h["area"][x]})
    # shoulder lines: the edge comb's feet are points on each shoulder edge
    shoulders = []
    for c in sc["combs"]:
        feet = [t[0] for t in c["teeth"]]
        dev = max(abs(z - (E - R - d * (1 - (2 * x / L) ** 2))) for x, _, z in feet)
        shoulders.append({"y": round(feet[0][1], 2), "max_dev_from_parabola": round(dev, 4), "sign_changes": flips(c)})
    iso = [{"from": [round(v, 2) for v in c["teeth"][0][0]], "to": [round(v, 2) for v in c["teeth"][-1][0]], "sign_changes": flips(c),
            "max_curvature": round(c["max_curvature"], 4)} for c in fc["combs"]]
    edges = {}
    for b in ct["bodies"]:
        for e in b["edges"]:
            key = e["verdict"] + "/" + str(e.get("order")); edges[key] = edges.get(key, 0) + 1
    row = {"case": name, "errors": [t["name"] for t in ins["timeline"] if t.get("error")],
           "volume": round(body["volume_mm3"], 3), "volume_hand": h["volume"],
           "area_end": secs[0]["area"], "area_end_hand": h["area_end"], "area_waist": secs[5]["area"], "area_waist_hand": h["area_waist"],
           "bbox": [[round(v, 3) for v in body["bbox"]["min"]], [round(v, 3) for v in body["bbox"]["max"]]],
           "top_line": turns(envelope(sil)), "sections": secs, "shoulders": shoulders,
           "iso_curves": iso, "surface_min_radius": round(mr["min_radius"], 3), "edges": edges}
    res.append(row); print(json.dumps(row)); sys.stdout.flush()
json.dump(res, open(sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "qa", "results.json"), "w"), indent=1)
